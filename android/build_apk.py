#!/usr/bin/env python3
"""Builds Gargey Codes as an Android APK with no Android SDK:
binary manifest, resource table, classes.dex, aligned zip, v2 signature."""
import struct, zlib, hashlib, zipfile, io, os, sys, datetime
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding

PKG = 'com.izumi.gargeycodes'
ACT = PKG + '.MainActivity'
HERE = os.path.dirname(os.path.abspath(__file__))
u8 = lambda v: struct.pack('<B', v); u16 = lambda v: struct.pack('<H', v); u32 = lambda v: struct.pack('<I', v & 0xffffffff)
def pad4(b): return b + b'\0' * (-len(b) % 4)

# ---------- string pool (UTF-16) ----------
def string_pool(strings):
    offs, data = [], b''
    for s in strings:
        offs.append(len(data)); e = s.encode('utf-16-le')
        assert len(s) < 0x8000
        data += u16(len(s)) + e + b'\0\0'
    data = pad4(data)
    hs = 28; start = hs + 4 * len(strings)
    body = b''.join(u32(o) for o in offs) + data
    return u16(1) + u16(hs) + u32(hs + len(body)) + u32(len(strings)) + u32(0) + u32(0) + u32(start) + u32(0) + body

# ---------- binary XML manifest ----------
ANDROID = 'http://schemas.android.com/apk/res/android'
ATTR = {'theme': 0x1010000, 'label': 0x1010001, 'icon': 0x1010002, 'name': 0x1010003, 'exported': 0x1010010,
        'configChanges': 0x101001f, 'minSdkVersion': 0x101020c, 'versionCode': 0x101021b, 'versionName': 0x101021c,
        'windowSoftInputMode': 0x101022b, 'targetSdkVersion': 0x1010270, 'allowBackup': 0x1010280,
        'hardwareAccelerated': 0x10102d3}
T_REF, T_STR, T_DEC, T_HEX, T_BOOL = 0x01, 0x03, 0x10, 0x11, 0x12
ICON_ID = 0x7f010000
THEME_MATERIAL_NOACTIONBAR = 0x0103022e

tree = ('manifest', [(None, 'package', T_STR, PKG), ('a', 'versionCode', T_DEC, 61), ('a', 'versionName', T_STR, '1.60')], [
    ('uses-sdk', [('a', 'minSdkVersion', T_DEC, 24), ('a', 'targetSdkVersion', T_DEC, 34)], []),
    ('application', [('a', 'theme', T_REF, THEME_MATERIAL_NOACTIONBAR), ('a', 'label', T_STR, 'Gargey Codes'),
                     ('a', 'icon', T_REF, ICON_ID), ('a', 'allowBackup', T_BOOL, True), ('a', 'hardwareAccelerated', T_BOOL, True)], [
        ('activity', [('a', 'name', T_STR, ACT), ('a', 'exported', T_BOOL, True), ('a', 'configChanges', T_HEX, 0xdf0),
                      ('a', 'windowSoftInputMode', T_HEX, 0x10)], [
            ('intent-filter', [], [
                ('action', [('a', 'name', T_STR, 'android.intent.action.MAIN')], []),
                ('category', [('a', 'name', T_STR, 'android.intent.category.LAUNCHER')], [])])])])])

def build_axml():
    attr_names = sorted({a[1] for a in walk_attrs(tree) if a[0] == 'a'}, key=lambda n: ATTR[n])
    strings = list(attr_names)
    def si(s):
        if s not in strings: strings.append(s)
        return strings.index(s)
    for s in ['android', ANDROID]: si(s)
    def collect(n):
        si(n[0])
        for ns, name, t, v in n[1]:
            si(name)
            if t == T_STR: si(v)
        for c in n[2]: collect(c)
    collect(tree)
    body = b''
    NONE = 0xffffffff
    def node(n, line=[1]):
        nonlocal body
        attrs = sorted(n[1], key=lambda a: ATTR.get(a[1], 0) if a[0] else 0)
        ab = b''
        for ns, name, t, v in attrs:
            raw = si(v) if t == T_STR else NONE
            data = si(v) if t == T_STR else (0xffffffff if (t == T_BOOL and v) else (0 if t == T_BOOL else v))
            ab += u32(si(ANDROID) if ns else NONE) + u32(si(name)) + u32(raw) + u16(8) + u8(0) + u8(t) + u32(data)
        ext = u32(NONE) + u32(si(n[0])) + u16(20) + u16(20) + u16(len(attrs)) + u16(0) + u16(0) + u16(0) + ab
        body += u16(0x0102) + u16(16) + u32(16 + len(ext)) + u32(line[0]) + u32(NONE) + ext; line[0] += 1
        for c in n[2]: node(c)
        body += u16(0x0103) + u16(16) + u32(24) + u32(line[0]) + u32(NONE) + u32(NONE) + u32(si(n[0])); line[0] += 1
    ns_start = u16(0x0100) + u16(16) + u32(24) + u32(1) + u32(NONE) + u32(si('android')) + u32(si(ANDROID))
    node(tree)
    ns_end = u16(0x0101) + u16(16) + u32(24) + u32(1) + u32(NONE) + u32(si('android')) + u32(si(ANDROID))
    pool = string_pool(strings)
    rmap = b''.join(u32(ATTR[n]) for n in attr_names)
    rmap = u16(0x0180) + u16(8) + u32(8 + len(rmap)) + rmap
    content = pool + rmap + ns_start + body + ns_end
    return u16(0x0003) + u16(8) + u32(8 + len(content)) + content

def walk_attrs(n):
    for a in n[1]: yield a
    for c in n[2]: yield from walk_attrs(c)

# ---------- resources.arsc (one mipmap: ic_launcher at 5 densities) ----------
DENS = [('mdpi', 160), ('hdpi', 240), ('xhdpi', 320), ('xxhdpi', 480), ('xxxhdpi', 640)]
def build_arsc():
    paths = ['res/mipmap-%s-v4/ic_launcher.png' % d for d, _ in DENS]
    gpool = string_pool(paths)
    tpool = string_pool(['mipmap']); kpool = string_pool(['ic_launcher'])
    spec = u16(0x0202) + u16(16) + u32(20) + u8(1) + u8(0) + u16(0) + u32(1) + u32(0x0100)
    types = b''
    for i, (d, dpi) in enumerate(DENS):
        cfg = bytearray(64); struct.pack_into('<I', cfg, 0, 64); struct.pack_into('<H', cfg, 14, dpi); struct.pack_into('<H', cfg, 24, 4)
        hs = 20 + 64; start = hs + 4
        entry = u16(8) + u16(0) + u32(0) + u16(8) + u8(0) + u8(T_STR) + u32(i)
        types += u16(0x0201) + u16(hs) + u32(start + len(entry)) + u8(1) + u8(0) + u16(0) + u32(1) + u32(start) + bytes(cfg) + u32(0) + entry
    name = PKG.encode('utf-16-le').ljust(256, b'\0')
    phs = 288
    pkg_body = tpool + kpool + spec + types
    pkg = u16(0x0200) + u16(phs) + u32(phs + len(pkg_body)) + u32(0x7f) + name + u32(phs) + u32(1) + u32(phs + len(tpool)) + u32(1) + u32(0) + pkg_body
    content = gpool + pkg
    return u16(0x0002) + u16(12) + u32(12 + len(content)) + u32(1) + content

# ---------- classes.dex ----------
def uleb(v):
    out = b''
    while True:
        b = v & 0x7f; v >>= 7
        if v: out += bytes([b | 0x80])
        else: return out + bytes([b])

C_ACT, C_MAIN = 'Landroid/app/Activity;', 'Lcom/izumi/gargeycodes/MainActivity;'
C_WV, C_WS, C_WVC = 'Landroid/webkit/WebView;', 'Landroid/webkit/WebSettings;', 'Landroid/webkit/WebViewClient;'
C_BUNDLE, C_CTX, C_VIEW, C_STR = 'Landroid/os/Bundle;', 'Landroid/content/Context;', 'Landroid/view/View;', 'Ljava/lang/String;'
URL = 'file:///android_asset/index.html'
FIELD = (C_MAIN, 'w', C_WV)

def build_dex():
    # method refs: (class, name, ret, params)
    M = {
        'act_init': (C_ACT, '<init>', 'V', ()), 'act_onCreate': (C_ACT, 'onCreate', 'V', (C_BUNDLE,)),
        'act_onPause': (C_ACT, 'onPause', 'V', ()), 'act_onResume': (C_ACT, 'onResume', 'V', ()),
        'act_setContentView': (C_ACT, 'setContentView', 'V', (C_VIEW,)),
        'main_init': (C_MAIN, '<init>', 'V', ()), 'main_onCreate': (C_MAIN, 'onCreate', 'V', (C_BUNDLE,)),
        'main_onPause': (C_MAIN, 'onPause', 'V', ()), 'main_onResume': (C_MAIN, 'onResume', 'V', ()),
        'ws_js': (C_WS, 'setJavaScriptEnabled', 'V', ('Z',)), 'ws_dom': (C_WS, 'setDomStorageEnabled', 'V', ('Z',)),
        'ws_media': (C_WS, 'setMediaPlaybackRequiresUserGesture', 'V', ('Z',)),
        'wv_init': (C_WV, '<init>', 'V', (C_CTX,)), 'wv_settings': (C_WV, 'getSettings', C_WS, ()),
        'wv_load': (C_WV, 'loadUrl', 'V', (C_STR,)), 'wv_pause': (C_WV, 'onPause', 'V', ()),
        'wv_resume': (C_WV, 'onResume', 'V', ()), 'wv_client': (C_WV, 'setWebViewClient', 'V', (C_WVC,)),
        'wvc_init': (C_WVC, '<init>', 'V', ()),
        'act_back': (C_ACT, 'onBackPressed', 'V', ()), 'main_back': (C_MAIN, 'onBackPressed', 'V', ()),
        'wv_canback': (C_WV, 'canGoBack', 'Z', ()), 'wv_goback': (C_WV, 'goBack', 'V', ()),
    }
    shorty = lambda r, p: ''.join('L' if t.startswith('L') else t for t in (r,) + p)
    strings = set([URL, FIELD[1], FIELD[2], FIELD[0]])
    for c, n, r, p in M.values():
        strings |= {c, n, r, shorty(r, p)} | set(p)
    strings = sorted(strings, key=lambda s: s.encode('utf-16-be'))
    S = {s: i for i, s in enumerate(strings)}
    tset = set([FIELD[0], FIELD[2]])
    for c, n, r, p in M.values(): tset |= {c, r} | set(p)
    types = sorted(tset, key=lambda t: S[t]); T = {t: i for i, t in enumerate(types)}
    protos = sorted({(r, p) for c, n, r, p in M.values()}, key=lambda rp: (T[rp[0]], [T[x] for x in rp[1]]))
    P = {rp: i for i, rp in enumerate(protos)}
    mlist = sorted(set(M.values()), key=lambda m: (T[m[0]], S[m[1]], P[(m[2], m[3])]))
    MI = {m: i for i, m in enumerate(mlist)}; mi = lambda k: MI[M[k]]
    fidx = 0

    def i35c(op, meth, *regs):
        r = list(regs) + [0] * (5 - len(regs))
        return [(len(regs) << 12) | (r[4] << 8) | op, meth, (r[3] << 12) | (r[2] << 8) | (r[1] << 4) | r[0]]
    IV, IS, ID = 0x6e, 0x6f, 0x70
    RET = [0x000e]
    code_init = (1, 1, 1, i35c(ID, mi('act_init'), 0) + RET)
    # onCreate: v0 webview, v1 settings, v2 tmp, v3 this, v4 bundle
    oc = []
    oc += i35c(IS, mi('act_onCreate'), 3, 4)
    oc += [(0 << 8) | 0x22, T[C_WV]]                       # new-instance v0, WebView
    oc += i35c(ID, mi('wv_init'), 0, 3)
    oc += [(0 << 12) | (3 << 12) | (0 << 8) | 0x5b, fidx] if False else [(3 << 12) | (0 << 8) | 0x5b, fidx]  # iput-object v0, v3, w
    oc += i35c(IV, mi('wv_settings'), 0)
    oc += [(1 << 8) | 0x0c]                                # move-result-object v1
    oc += [(1 << 12) | (2 << 8) | 0x12]                    # const/4 v2, 1
    oc += i35c(IV, mi('ws_js'), 1, 2)
    oc += i35c(IV, mi('ws_dom'), 1, 2)
    oc += [(0 << 12) | (2 << 8) | 0x12]                    # const/4 v2, 0
    oc += i35c(IV, mi('ws_media'), 1, 2)
    oc += [(2 << 8) | 0x22, T[C_WVC]]                      # new-instance v2, WebViewClient
    oc += i35c(ID, mi('wvc_init'), 2)
    oc += i35c(IV, mi('wv_client'), 0, 2)
    oc += i35c(IV, mi('act_setContentView'), 3, 0)
    oc += [(2 << 8) | 0x1a, S[URL]]                        # const-string v2, URL
    oc += i35c(IV, mi('wv_load'), 0, 2)
    oc += RET
    code_oc = (5, 2, 2, oc)
    def pr(sup, wv):  # v0 webview, v1 this
        return (2, 1, 1, i35c(IS, mi(sup), 1) + [(1 << 12) | (0 << 8) | 0x54, fidx] + i35c(IV, mi(wv), 0) + RET)
    code_pause = pr('act_onPause', 'wv_pause'); code_resume = pr('act_onResume', 'wv_resume')
    # onBackPressed: v0 webview, v1 bool, v2 this.  if (w.canGoBack()) { w.goBack(); return; } super.onBackPressed();
    bk = [(2 << 12) | (0 << 8) | 0x54, fidx]            # 0: iget-object v0, v2, w
    bk += i35c(IV, mi('wv_canback'), 0)                  # 2: invoke-virtual {v0}, canGoBack
    bk += [(1 << 8) | 0x0a]                              # 5: move-result v1
    bk += [(1 << 8) | 0x38, 6]                           # 6: if-eqz v1, +6 -> 12
    bk += i35c(IV, mi('wv_goback'), 0)                   # 8: invoke-virtual {v0}, goBack
    bk += RET                                            # 11: return-void
    bk += i35c(IS, mi('act_back'), 2)                    # 12: invoke-super {v2}, Activity.onBackPressed
    bk += RET                                            # 15: return-void
    code_back = (3, 1, 1, bk)

    n_s, n_t, n_p, n_f, n_m, n_c = len(strings), len(types), len(protos), 1, len(mlist), 1
    off = 0x70
    o_s = off; off += 4 * n_s
    o_t = off; off += 4 * n_t
    o_p = off; off += 12 * n_p
    o_f = off; off += 8 * n_f
    o_m = off; off += 8 * n_m
    o_c = off; off += 32 * n_c
    data_off = off
    data = bytearray()
    def place(b, align):
        nonlocal data
        while (data_off + len(data)) % align: data += b'\0'
        o = data_off + len(data); data += b; return o
    codes = {}
    for name, (regs, ins, outs, insns) in [('init', code_init), ('oc', code_oc), ('pause', code_pause), ('resume', code_resume), ('back', code_back)]:
        b = u16(regs) + u16(ins) + u16(outs) + u16(0) + u32(0) + u32(len(insns)) + b''.join(u16(x) for x in insns)
        codes[name] = place(b, 4)
    o_code = codes['init']
    tl = {}
    first_tl = None
    for rp in protos:
        if rp[1] and rp[1] not in tl:
            o = place(u32(len(rp[1])) + b''.join(u16(T[x]) for x in rp[1]), 4)
            tl[rp[1]] = o; first_tl = first_tl or o
    first_sd = None; sd = []
    for s in strings:
        o = place(uleb(len(s)) + s.encode() + b'\0', 1); sd.append(o); first_sd = first_sd or o
    vm = [('main_onCreate', 0x4, 'oc'), ('main_onPause', 0x4, 'pause'), ('main_onResume', 0x4, 'resume'), ('main_back', 0x1, 'back')]
    vm.sort(key=lambda x: mi(x[0]))
    cd = uleb(0) + uleb(1) + uleb(1) + uleb(len(vm))
    cd += uleb(0) + uleb(0x2)
    cd += uleb(mi('main_init')) + uleb(0x10001) + uleb(codes['init'])
    prev = 0
    for k, acc, c in vm:
        cd += uleb(mi(k) - prev) + uleb(acc) + uleb(codes[c]); prev = mi(k)
    o_cd = place(cd, 1)
    items = [(0x0000, 1, 0), (0x0001, n_s, o_s), (0x0002, n_t, o_t), (0x0003, n_p, o_p), (0x0004, n_f, o_f),
             (0x0005, n_m, o_m), (0x0006, n_c, o_c), (0x2001, 5, o_code), (0x1001, len(tl), first_tl),
             (0x2002, n_s, first_sd), (0x2000, 1, o_cd)]
    while (data_off + len(data)) % 4: data += b'\0'
    o_map = data_off + len(data)
    items.append((0x1000, 1, o_map))
    items.sort(key=lambda x: x[2])
    data += u32(len(items)) + b''.join(u16(t) + u16(0) + u32(n) + u32(o) for t, n, o in items)
    while len(data) % 4: data += b'\0'
    idx = b''.join(u32(o) for o in sd)
    idx += b''.join(u32(S[t]) for t in types)
    idx += b''.join(u32(S[shorty(r, p)]) + u32(T[r]) + u32(tl[p] if p else 0) for r, p in protos)
    idx += u16(T[FIELD[0]]) + u16(T[FIELD[2]]) + u32(S[FIELD[1]])
    idx += b''.join(u16(T[c]) + u16(P[(r, p)]) + u32(S[n]) for c, n, r, p in mlist)
    idx += u32(T[C_MAIN]) + u32(0x1) + u32(T[C_ACT]) + u32(0) + u32(0xffffffff) + u32(0) + u32(o_cd) + u32(0)
    assert 0x70 + len(idx) == data_off
    fsize = data_off + len(data)
    hdr = bytearray(b'dex\n035\0' + bytes(24) + u32(fsize) + u32(0x70) + u32(0x12345678) + u32(0) + u32(0) + u32(o_map) +
                    u32(n_s) + u32(o_s) + u32(n_t) + u32(o_t) + u32(n_p) + u32(o_p) + u32(n_f) + u32(o_f) +
                    u32(n_m) + u32(o_m) + u32(n_c) + u32(o_c) + u32(len(data)) + u32(data_off))
    dex = bytearray(hdr + idx + data)
    dex[12:32] = hashlib.sha1(dex[32:]).digest()
    dex[8:12] = u32(zlib.adler32(bytes(dex[12:])))
    return bytes(dex)

# ---------- zip with 4-byte alignment of stored entries ----------
FIXED = (2008, 1, 1, 0, 0, 0)
def build_zip(entries):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as z:
        for name, data, stored in entries:
            zi = zipfile.ZipInfo(name, FIXED)
            zi.compress_type = zipfile.ZIP_STORED if stored else zipfile.ZIP_DEFLATED
            zi.create_system = 0
            if stored:
                hdr_off = buf.tell(); base = hdr_off + 30 + len(name.encode())
                pad = (-base) % 4
                zi.extra = b'' if pad == 0 else (b'\0' * pad)
            z.writestr(zi, data)
    return buf.getvalue()

# ---------- APK Signature Scheme v2 ----------
def lp(b): return u32(len(b)) + b
def chunk_digest(parts):
    chunks = []
    for p in parts:
        for i in range(0, len(p), 1 << 20):
            c = p[i:i + (1 << 20)]
            chunks.append(hashlib.sha256(b'\xa5' + u32(len(c)) + c).digest())
    return hashlib.sha256(b'\x5a' + u32(len(chunks)) + b''.join(chunks)).digest()

def sign_v2(apk, key, cert_der):
    eocd = apk.rfind(b'PK\x05\x06'); assert eocd > 0
    cd_off = struct.unpack_from('<I', apk, eocd + 16)[0]
    entries, cd, eo = apk[:cd_off], apk[cd_off:eocd], apk[eocd:]
    digest = chunk_digest([entries, cd, eo])
    ALG = 0x0103
    signed = lp(lp(u32(ALG) + lp(digest))) + lp(lp(cert_der)) + lp(b'')
    sig = key.sign(signed, padding.PKCS1v15(), hashes.SHA256())
    pub = key.public_key().public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    signer = lp(signed) + lp(lp(u32(ALG) + lp(sig))) + lp(pub)
    value = lp(lp(signer))
    pair = struct.pack('<Q', 4 + len(value)) + u32(0x7109871a) + value
    size = len(pair) + 8 + 16
    block = struct.pack('<Q', size) + pair + struct.pack('<Q', size) + b'APK Sig Block 42'
    new_eo = bytearray(eo); struct.pack_into('<I', new_eo, 16, cd_off + len(block))
    return entries + block + cd + bytes(new_eo)

def load_key():
    kp = os.path.join(HERE, 'codes-key.pem'); cp = os.path.join(HERE, 'codes-cert.der')
    if not os.path.exists(kp):
        key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, 'Gargey Codes')])
        now = datetime.datetime(2026, 12, 1)
        cert = (x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key())
                .serial_number(x509.random_serial_number()).not_valid_before(now)
                .not_valid_after(now + datetime.timedelta(days=365 * 30)).sign(key, hashes.SHA256()))
        open(kp, 'wb').write(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
        open(cp, 'wb').write(cert.public_bytes(serialization.Encoding.DER))
    key = serialization.load_pem_private_key(open(kp, 'rb').read(), None)
    return key, open(cp, 'rb').read()

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out', 'GargeyCodes.apk')
    entries = [('AndroidManifest.xml', build_axml(), False), ('classes.dex', build_dex(), False),
               ('resources.arsc', build_arsc(), True)]
    for d, _ in DENS:
        p = 'res/mipmap-%s-v4/ic_launcher.png' % d
        entries.append((p, open(os.path.join(HERE, p), 'rb').read(), True))
    entries.append(('assets/index.html', open(os.path.join(HERE, 'assets', 'index.html'), 'rb').read(), False))
    unsigned = build_zip(entries)
    key, cert = load_key()
    open(out, 'wb').write(sign_v2(unsigned, key, cert))
    print('wrote', out, os.path.getsize(out))
