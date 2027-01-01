#!/usr/bin/env python3
"""Gargey Codes laptop judge.

Compiles the C++ you write in the app with your own g++ and runs it on the test cases the app sends,
like the NQT coding round. run.sh starts it automatically when g++ and python3 are installed.

Safety:
- listens only on 127.0.0.1 (nothing outside this computer can reach it);
- answers only requests carrying the random token that run.sh hands to the app, so other web pages cannot use it;
- every run has a time limit, a memory limit and an output limit, and runs in a throw-away folder;
- shuts itself down after a few hours without requests.
"""
import argparse, http.server, json, os, resource, secrets, shutil, subprocess, sys, tempfile, threading, time

ap = argparse.ArgumentParser()
ap.add_argument('--port', type=int, required=True)
ap.add_argument('--token', required=True)
ap.add_argument('--idle', type=int, default=4 * 3600, help='exit after this many idle seconds')
A = ap.parse_args()
LAST = [time.time()]
GPP = shutil.which('g++')


def limits(tl):
    def f():
        resource.setrlimit(resource.RLIMIT_CPU, (tl + 1, tl + 2))
        resource.setrlimit(resource.RLIMIT_AS, (768 << 20, 768 << 20))
        resource.setrlimit(resource.RLIMIT_FSIZE, (16 << 20, 16 << 20))
    return f


def norm(s):
    return '\n'.join(l.rstrip() for l in s.replace('\r\n', '\n').strip().split('\n'))


def judge(code, tests, tl):
    d = tempfile.mkdtemp(prefix='gcjudge-')
    try:
        src, exe = os.path.join(d, 'main.cpp'), os.path.join(d, 'main')
        open(src, 'w').write(code)
        c = subprocess.run([GPP, '-std=c++17', '-O2', '-o', exe, src], capture_output=True, text=True, timeout=60)
        if c.returncode:
            return {'compile': c.stderr[-4000:]}
        out = []
        for inp, want in tests:
            of = os.path.join(d, 'out.txt')
            t0 = time.time()
            with open(of, 'w') as fo:
                p = subprocess.Popen([exe], stdin=subprocess.PIPE, stdout=fo, stderr=subprocess.DEVNULL, cwd=d, preexec_fn=limits(tl))
                try:
                    p.communicate(inp.encode(), timeout=tl)
                    st = 'ok' if p.returncode == 0 else 're'
                except subprocess.TimeoutExpired:
                    p.kill(); p.wait(); st = 'tle'
            got = open(of, errors='replace').read(65536)
            ok = st == 'ok' and norm(got) == norm(want)
            out.append({'pass': ok, 'status': st if st != 'ok' else ('ok' if ok else 'wa'), 'got': got[:400], 'ms': int((time.time() - t0) * 1000)})
        return {'results': out}
    finally:
        shutil.rmtree(d, ignore_errors=True)


class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, obj):
        b = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Private-Network', 'true')
        self.send_header('Content-Length', str(len(b)))
        self.end_headers(); self.wfile.write(b)

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Access-Control-Allow-Private-Network', 'true')
        self.end_headers()

    def ok_token(self, t):
        return isinstance(t, str) and secrets.compare_digest(t, A.token)

    def do_GET(self):
        LAST[0] = time.time()
        from urllib.parse import urlparse, parse_qs
        u = urlparse(self.path)
        if u.path == '/ping' and self.ok_token(parse_qs(u.query).get('t', [''])[0]):
            ver = subprocess.run([GPP, '--version'], capture_output=True, text=True).stdout.split('\n')[0] if GPP else ''
            return self.send(200, {'ok': bool(GPP), 'gpp': ver})
        self.send(403, {'error': 'forbidden'})

    def do_POST(self):
        LAST[0] = time.time()
        n = int(self.headers.get('Content-Length', 0))
        if self.path != '/run' or n > 4 << 20:
            return self.send(413, {'error': 'too large'})
        try:
            req = json.loads(self.rfile.read(n))
        except Exception:
            return self.send(400, {'error': 'bad json'})
        if not self.ok_token(req.get('t')):
            return self.send(403, {'error': 'forbidden'})
        code, tests, tl = req.get('code', ''), req.get('tests', []), min(5, max(1, int(req.get('tl', 2))))
        if not GPP:
            return self.send(200, {'compile': 'g++ is not installed. On Arch: sudo pacman -S gcc'})
        if len(code) > 200000 or not isinstance(tests, list) or len(tests) > 40:
            return self.send(413, {'error': 'too large'})
        self.send(200, judge(code, [(str(i), str(o)) for i, o in tests], tl))


def idle_watch(srv):
    while True:
        time.sleep(60)
        if time.time() - LAST[0] > A.idle:
            srv.shutdown(); return


srv = http.server.HTTPServer(('127.0.0.1', A.port), H)
threading.Thread(target=idle_watch, args=(srv,), daemon=True).start()
srv.serve_forever()
