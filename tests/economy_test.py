#!/usr/bin/env python3
"""Economy, migration, transaction and theme tests for Gargey Codes.

Runs the built app (dist/index.html) in headless Chrome with Playwright and drives it through window.__t.
Usage:  python3 build.py && python3 tests/economy_test.py
Needs:  pip install playwright, and Chrome/Chromium (set CHROME=/path/to/chrome if it is not /usr/bin/google-chrome).
"""
import json, os, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'file://' + os.path.join(ROOT, 'dist', 'index.html')
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')

# a real v1.14 save: no wallet, existing XP and Dhoomby Coins, some progress
V114 = {"u": {"p1": {"lvl": 3, "run": 0, "miss": 0, "seen": 30, "ok": 28, "mastered": True, "read": True}},
        "cards": {"p1:0": {"box": 1, "due": 0}}, "xp": 12345, "dc": 77, "streak": 4, "last": "2026-12-12",
        "day": {"d": "2026-12-12", "n": 5}, "blitz": 9, "path": "py", "q": {}, "iv": {}, "ivLang": "", "closed": False,
        "bk": {}, "tk": {}, "dsa": {"hm1": {"done": True, "shown": False, "hints": 0, "code": {}}}, "dsaLang": ""}

fails, passed = [], 0
def check(name, cond, info=''):
    global passed
    if cond: passed += 1
    else: fails.append(f'{name} {info}')

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 390, 'height': 844})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    def load(save):
        pg.goto(URL)
        pg.evaluate("s=>{localStorage.clear(); if(s) localStorage.setItem('gcodes', s)}", json.dumps(save) if save else None)
        pg.reload(); pg.wait_for_function('window.__t && window.__t.eco')
    E = lambda js: pg.evaluate(js)

    # ---------- catalogue rules ----------
    load(None)
    check('catalogue valid', E('__t.validateShop()') == [], E('__t.validateShop()'))
    check('DC items are DC-only and DC pricing is only in the DC shop',
          E("__t.SHOP.every(i=>(i.cat==='dc')===(i.mode==='dc'))"))
    check('all four XP/GP pricing modes exist', set(E("__t.SHOP.filter(i=>i.cat!=='dc').map(i=>i.mode)")) == {'xp', 'gp', 'either', 'combo'})

    # ---------- migration from v1.14 ----------
    load(V114)
    s = E("({xp:__t.S.xp,dc:__t.S.dc,bal:__t.bal(),tx:__t.eco.tx,u:__t.S.u.p1,dsa:__t.S.dsa.hm1,v:__t.eco.v})")
    check('migration keeps lifetime XP', s['xp'] == 12345)
    check('migration keeps Dhoomby Coins', s['dc'] == 77 and s['bal']['dc'] == 77)
    check('migration: spendable XP equals lifetime XP', s['bal']['xp'] == 12345 and s['bal']['gp'] == 0)
    check('migration writes one opening transaction', len(s['tx']) == 1 and s['tx'][0]['kind'] == 'open' and s['tx'][0]['xp'] == 12345 and s['tx'][0]['dc'] == 77)
    check('migration keeps progress', s['u']['mastered'] and s['dsa']['done'] and s['v'] == 1)
    pg.reload(); pg.wait_for_function('window.__t && window.__t.eco')
    check('migration runs once (no second opening tx after reload)', E('__t.eco.tx.length') == 1)

    # ---------- conversions + remainders ----------
    r = E("__t.convert('gp',12,__t.mkNonce())")
    s = E("({bal:__t.bal(),xp:__t.S.xp,e:__t.eco})")
    check('XP→GP conversion ok', r['ok'] and s['bal']['gp'] == 12 and s['bal']['xp'] == 345, (r, s['bal']))
    check('conversion keeps the XP remainder', s['bal']['xp'] == 12345 - 12000)
    check('conversion never lowers lifetime XP', s['xp'] == 12345 and s['e']['gpEarned'] == 12 and s['e']['xpConv'] == 12000)
    r = E("__t.convert('gp',1,__t.mkNonce())")
    check('cannot convert more XP than spendable', not r['ok'] and E('__t.bal().xp') == 345)
    for bad in ['0', '-3', '1.5', 'NaN', "'7'"]:
        r = E(f"__t.convert('gp',{bad},__t.mkNonce())")
        check('rejects bad amount ' + bad, not r['ok'])
    E("__t.S.xp+=300000; __t.save()")          # earned XP (simulated activity)
    E("__t.convert('gp',250,__t.mkNonce())")
    r = E("__t.convert('dc',2,__t.mkNonce())")
    s = E("({bal:__t.bal(),e:__t.eco,dc:__t.S.dc})")
    check('GP→DC conversion keeps the GP remainder', r['ok'] and s['bal']['dc'] == 79 and s['bal']['gp'] == 12 + 250 - 200, s['bal'])
    check('DC from GP is tracked', s['e']['dcConv'] == 2 and s['e']['gpConv'] == 200)
    check('every conversion has a transaction', [t['kind'] for t in s['e']['tx']].count('convert') == 3)

    # ---------- duplicate protection ----------
    n = E("__t.mkNonce()")
    r1 = E(f"__t.convert('gp',1,'{n}')"); r2 = E(f"__t.convert('gp',1,'{n}')")
    check('duplicate request is rejected', r1['ok'] and not r2['ok'] and r2.get('dup'))
    check('no request id → rejected', not E("__t.convert('gp',1,'')")['ok'])

    # ---------- purchases in every pricing mode ----------
    def buy(item, method):
        return E(f"__t.buy('{item}','{method}',__t.mkNonce())")
    before = E("({b:__t.bal(),xp:__t.S.xp})")
    r = buy('x_sheet_all', 'xp')
    after = E("({b:__t.bal(),xp:__t.S.xp})")
    check('XP-only purchase', r['ok'] and after['b']['xp'] == before['b']['xp'] - 3000)
    check('spending XP keeps lifetime XP', after['xp'] == before['xp'])
    check('XP-only item cannot be paid in GP', not buy('x_weak', 'gp')['ok'])
    check('GP-only purchase', buy('g_frame_bronze', 'gp')['ok'] and E('__t.eco.gpSpent') == 2)
    b0 = E('__t.bal()'); r = buy('x_mix_all', 'gp'); b1 = E('__t.bal()')
    check('either item paid with GP', r['ok'] and b1['gp'] == b0['gp'] - 4 and b1['xp'] == b0['xp'])
    b0 = E('__t.bal()'); r = buy('g_iv_rapid', 'xp'); b1 = E('__t.bal()')
    check('either item paid with XP', r['ok'] and b1['xp'] == b0['xp'] - 4000 and b1['gp'] == b0['gp'])
    b0 = E('__t.bal()'); r = buy('g_pack_top20', 'combo'); b1 = E('__t.bal()')
    check('combined XP + GP purchase', r['ok'] and b1['xp'] == b0['xp'] - 3000 and b1['gp'] == b0['gp'] - 3)
    check('buying an owned item is rejected', not buy('x_sheet_all', 'xp')['ok'])
    check('unknown item is rejected', not buy('nope', 'xp')['ok'])
    check('DC item cannot be paid in XP or GP', not buy('d_cinema', 'xp')['ok'] and not buy('d_cinema', 'gp')['ok'])

    # ---------- no negative balances, atomic ----------
    E("__t.S.dc=10;__t.save()")
    snap = E("JSON.stringify(__t.eco)")
    r = buy('d_theme_neon', 'dc')
    check('cannot overspend DC', not r['ok'] and E('__t.S.dc') == 10 and E("JSON.stringify(__t.eco)") == snap)
    E("__t.S.dc=500;__t.save()")
    E("window.__realSet=Storage.prototype.setItem; Storage.prototype.setItem=function(){throw new Error('QuotaExceededError')};0")
    snap = E("JSON.stringify({e:__t.eco,dc:__t.S.dc})")
    r = buy('d_theme_neon', 'dc')
    E("Storage.prototype.setItem=window.__realSet;0")
    check('failed save rolls the purchase back (atomic)', not r['ok'] and E("JSON.stringify({e:__t.eco,dc:__t.S.dc})") == snap and not E("__t.owned('d_theme_neon')"), r)
    r = buy('d_theme_neon', 'dc')
    check('DC purchase works once storage is back', r['ok'] and E('__t.S.dc') == 350 and E('__t.eco.dcSpent') == 150)
    check('lifetime DC = balance + spent', E('__t.S.dc+__t.eco.dcSpent') == 500)
    E("__t.eco.xpSpent=-5")
    r = buy('g_mock40', 'gp')
    check('corrupted counters block a purchase', not r['ok'] and E('__t.eco.xpSpent') == -5)
    E("__t.eco.xpSpent=Math.abs(__t.eco.xpSpent)"); pg.reload(); pg.wait_for_function('window.__t && window.__t.eco')

    # ---------- bundles ----------
    E("__t.S.dc=1000;__t.save()")
    price = E("__t.priceOptions(__t.SHOPMAP.d_bundle_neon)[0].dc")
    check('bundle price = 75% of the parts not owned yet', price == round((40 + 35 + 25 + 25 + 45) * 0.75 + 0.49))
    r = buy('d_bundle_neon', 'dc')
    check('bundle grants all parts', r['ok'] and E("__t.SHOPMAP.d_bundle_neon.parts.every(p=>__t.owned(p))"))

    # ---------- fairness ----------
    s = E("({u:__t.S.u,dsa:__t.S.dsa,xp:__t.S.xp,cards:__t.S.cards})")
    check('purchases never grant mastery or solved bosses', {k: v for k, v in s['u'].items() if v.get('mastered') or v.get('lvl')} == {'p1': V114['u']['p1']} and [k for k, v in s['dsa'].items() if v.get('done')] == ['hm1'], (s['u'], s['dsa']))
    check('purchases never add XP', s['xp'] == 12345 + 300000)
    check('pack only counts bosses really slain', E("__t.packIds('g_pack_top20').length") == 20)
    tx = E('__t.eco.tx'); ids = [t['id'] for t in tx]
    check('every purchase has a transaction', sum(1 for t in tx if t['kind'] == 'buy') == 7)  # 7 successful buys above
    check('transaction ids are unique and sequential', len(set(ids)) == len(ids) and ids == [f'T{i+1}' for i in range(len(ids))])
    check('balances after each transaction are never negative', all(min(t['bal'].values()) >= 0 for t in tx))

    # ---------- themes: equip, persist, default ----------
    check('equip refuses an item you do not own', not E("__t.equip('theme','d_theme_ashen')"))
    E("__t.equip('theme','d_theme_neon')")
    check('theme applied to the whole page', E("document.documentElement.dataset.skin") == 'neon' and E("getComputedStyle(document.documentElement).getPropertyValue('--gold').trim()") == '#25f4ee')
    pg.reload(); pg.wait_for_function('window.__t && window.__t.eco')
    check('theme persists after restart', E("document.documentElement.dataset.theme") == 'neon')
    check('premium theme runs light particles', E("!!document.getElementById('fxbg')"))
    E("__t.equip('theme',null)")
    check('switch back to the default theme', E("document.documentElement.dataset.theme") is None and E("!document.getElementById('fxbg')"))
    check('default theme has no particle canvas', E("!document.getElementById('fxbg')"))
    check('owned themes stay unlocked after unequip', E("__t.owned('d_theme_neon')"))
    E("__t.equip('frame','d_frame_neon')")
    check('frame equipped', E("document.documentElement.dataset.frame") == 'neon')

    # ---------- every screen still renders ----------
    for v in ['home', 'path', 'cram', 'exam', 'iv', 'dsa', 'timed', 'nqt', 'tasks', 'blocks', 'project', 'sheet', 'blitz', 'shop', 'pack', 'cinema']:
        E(f"__t.go('{v}', {json.dumps({'pack': 'g_pack_top20', 'cinema': 'movie'}.get(v))})")
    check('all screens render without errors', not errs, errs[:3])
    b.close()

    # ---------- reduced motion: no particles ----------
    b = p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
    ctx = b.new_context(reduced_motion='reduce'); pg = ctx.new_page()
    pg.goto(URL); pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_function('window.__t && window.__t.eco')
    pg.evaluate("__t.S.dc=500;__t.buy('d_theme_ashen','dc',__t.mkNonce());__t.equip('theme','d_theme_ashen')")
    check('reduced motion: theme applies but no particles', pg.evaluate("document.documentElement.dataset.skin==='ashen' && !document.getElementById('fxbg')"))
    b.close()

print(f'{passed} passed, {len(fails)} failed')
for f in fails: print('FAIL', f)
sys.exit(1 if fails else 0)
