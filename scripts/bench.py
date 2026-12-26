"""Speed and health check, run before every push to main.

    python scripts/bench.py                       checks the latest commit
    python scripts/bench.py --page some.html      checks that page as concepts/voyage.html, before it is committed

Builds the live version (origin/main) and the candidate, then scrolls through both in turn, three rounds each, on a
desktop screen and on a phone screen with the processor slowed four times. One run says little: the numbers move with
whatever else the computer is doing, so the medians are compared with the live version measured in the same minutes.
A pass is remembered in .git/bench-pass, and .githooks/pre-push refuses to push a site that has no pass.

Turn the hook on once per clone:  git config core.hooksPath .githooks
Needs: Python with playwright, Google Chrome, and `npm install` done in site/. Takes about six minutes.
Close other tabs that show 3D pages first; they share the graphics chip.
"""
import argparse, functools, gzip, http.server, io, pathlib, shutil, statistics, subprocess, sys, tarfile, threading, time
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / 'dist' / '_bench'
sys.stdout.reconfigure(encoding='utf-8', line_buffering=True)

def git(*a, raw=False):
    out = subprocess.run(['git', *a], cwd=ROOT, check=True, capture_output=True).stdout
    return out if raw else out.decode().strip()

def build(name, commit, page=None):
    src = WORK / name
    tarfile.open(fileobj=io.BytesIO(git('archive', commit, raw=True))).extractall(src, filter='data')
    if page: shutil.copyfile(page, src / 'concepts' / 'voyage.html')
    site = src / 'site'
    subprocess.run(['node', 'scripts/sync.mjs'], cwd=site, check=True, capture_output=True)
    subprocess.run(['node', str(WORK / 'node_modules/vite/bin/vite.js'), 'build'], cwd=site, check=True, capture_output=True)
    return site / 'dist'

class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 64
    daemon_threads = True

class Files(http.server.SimpleHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2'}
    def log_message(self, *a): pass

def serve(folder):
    s = Server(('127.0.0.1', 0), functools.partial(Files, directory=str(folder)))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{s.server_port}'

SCROLL = """([a, b, ms]) => new Promise(done => { const H = document.documentElement.scrollHeight - innerHeight, F = []; let t0, l;
  const f = t => { if (t0 === undefined) t0 = l = t; else { F.push(t - l); l = t; } const q = Math.min(1, (t - t0) / ms);
    if (a !== b) scrollTo(0, H * (a + (b - a) * q)); q < 1 ? requestAnimationFrame(f) : done(F); }; requestAnimationFrame(f); })"""
NAMES = "[...document.querySelectorAll('.plabel')].filter(e => +e.style.opacity > .05).length"
SHIFTS = """window.CLS = 0; new PerformanceObserver(l => l.getEntries().forEach(e => { if (!e.hadRecentInput) CLS += e.value }))
  .observe({ type: 'layout-shift', buffered: true });"""

def open_page(p, url, phone):
    b = p.chromium.launch(channel='chrome', headless=True, args=['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] if sys.platform == 'win32' else ['--enable-gpu'])
    c = b.new_context(viewport={'width': 390, 'height': 844} if phone else {'width': 1440, 'height': 900}, device_scale_factor=2 if phone else 1, has_touch=phone, is_mobile=phone)
    pg, errors = c.new_page(), []
    pg.on('console', lambda m: errors.append(m.text[:160]) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: errors.append(str(e)[:160]))
    s = c.new_cdp_session(pg); s.send('Performance.enable')
    if phone: s.send('Emulation.setCPUThrottlingRate', {'rate': 4})
    pg.add_init_script(SHIFTS); t = time.time(); pg.goto(url)
    pg.wait_for_function("!document.documentElement.classList.contains('loading')", timeout=60000)
    return b, pg, s, errors, time.time() - t

def to_projects(pg):
    pg.evaluate('scrollTo(0, 1e9)'); pg.wait_for_timeout(2500)
    for i in range(60, 100, 2):                      # a version with something after the projects: go back to them
        if pg.evaluate("[...document.querySelectorAll('.plabel')].length") == 0 or pg.evaluate("+getComputedStyle(document.getElementById('projText')).opacity") > .5: return
        pg.evaluate('f => scrollTo(0, f * (document.documentElement.scrollHeight - innerHeight))', i / 100); pg.wait_for_timeout(700)

def measure(p, url, phone):
    b, pg, s, errors, ready = open_page(p, url, phone); pg.wait_for_timeout(2500)
    count = lambda: {x['name']: x['value'] for x in s.send('Performance.getMetrics')['metrics']}
    def part(a, z, ms):
        g0 = count(); F = sorted(pg.evaluate(SCROLL, [a, z, ms])); g1 = count(); n = len(F)
        return {'fps': 1000 * n / sum(F), 'worst': F[-1], 'slow': 100 * sum(x > 34 for x in F) / n, 'cpu': 1000 * (g1['TaskDuration'] - g0['TaskDuration']) / n, 'layouts': (g1['LayoutCount'] - g0['LayoutCount']) / n}
    whole = part(0, 1, 12000); to_projects(pg); rest = part(1, 1, 5000)
    out = {'ready': ready, 'shift': pg.evaluate('CLS'), **{f'scroll {k}': v for k, v in whole.items()}, **{f'projects {k}': v for k, v in rest.items()}}
    b.close(); return out, errors

def stars(p, url):
    """Every star can be found by its name, clicked, and opens its own panel."""
    b, pg, _, errors, _ = open_page(p, url, False); pg.wait_for_timeout(2500); to_projects(pg); pg.wait_for_timeout(3000)
    names = pg.evaluate("[...document.querySelectorAll('.plabel b')].map(e => e.textContent)"); opened, t0 = {}, time.time()
    while len(opened) < len(names) and time.time() - t0 < 60:
        for n in names:
            if n in opened: continue
            for d in (30, 45, -45, 65, -65, 90):
                x, y = pg.evaluate("n => { const r = [...document.querySelectorAll('.plabel b')].find(e => e.textContent === n).getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }", n)
                pg.mouse.move(x, y + d); pg.wait_for_timeout(50)
                if pg.evaluate("(document.querySelector('.plabel.hot b') || {}).textContent") != n: continue
                pg.mouse.down(); pg.mouse.up(); pg.wait_for_timeout(350)
                if pg.evaluate("document.body.classList.contains('following')"):
                    opened[pg.inner_text('#pfName')] = pg.get_attribute('#pfOpen', 'href'); pg.keyboard.press('Escape'); pg.wait_for_timeout(1300)
                break
    b.close(); return names, opened, errors

def code_kb(folder):
    return sum(len(gzip.compress(f.read_bytes(), 9)) for f in folder.rglob('*') if f.suffix in ('.html', '.js', '.css')) / 1024

def main():
    a = argparse.ArgumentParser(); a.add_argument('--page'); a.add_argument('--rounds', type=int, default=3); a = a.parse_args()
    page = pathlib.Path(a.page).resolve() if a.page else None
    if page is None and git('status', '--porcelain', '--', 'site', 'concepts/voyage.html'): print('Note: uncommitted changes to the site are not part of this check; it tests the latest commit.')
    blob = git('hash-object', '--path', 'concepts/voyage.html', str(page)) if page else git('rev-parse', 'HEAD:concepts/voyage.html')
    key = git('rev-parse', 'HEAD:site') + ':' + blob
    if WORK.exists(): shutil.rmtree(WORK)
    WORK.mkdir(parents=True); shutil.copytree(ROOT / 'site/node_modules', WORK / 'node_modules')
    dirs = {'live': build('live', 'origin/main'), 'new': build('new', 'HEAD', page)}; url = {k: serve(d) for k, d in dirs.items()}
    runs, errors = {}, []
    with sync_playwright() as p:
        names, opened, e = stars(p, url['new']); errors += e; print(f'stars: {len(opened)} of {len(names)} open')
        for r in range(a.rounds):
            for screen in ('desktop', 'slow phone'):
                for v in (('live', 'new') if r % 2 == 0 else ('new', 'live')):
                    m, e = measure(p, url[v], screen == 'slow phone'); runs.setdefault((screen, v), []).append(m); errors += e if v == 'new' else []
            print(f'round {r + 1} of {a.rounds} done')
    kb = {k: code_kb(d) for k, d in dirs.items()}; mid = {k: {m: statistics.median(x[m] for x in v) for m in v[0]} for k, v in runs.items()}
    rows = [('Every star opens', f'{len(opened)} of {len(names)}', '', 'all', len(names) > 0 and len(opened) == len(names)), ('Errors on the page', str(len(errors)), '', 'none', not errors),
            ('Code to download', f"{kb['new']:.0f} KB", f"{kb['live']:.0f} KB", '200 KB at most', kb['new'] <= 200)]
    for screen, floor in (('desktop', 55), ('slow phone', 50)):
        n, l = mid[(screen, 'new')], mid[(screen, 'live')]; S = screen.capitalize()
        def row(label, k, unit, rule, ok, f='.0f'): rows.append((f'{S}: {label}', f'{n[k]:{f}}{unit}', f'{l[k]:{f}}{unit}', rule, ok))
        row('ready after', 'ready', ' s', 'live + 20% + 0.5 s', n['ready'] <= l['ready'] * 1.2 + .5, '.1f')
        for part, title in (('scroll', 'full scroll'), ('projects', 'at the projects')):
            k = f'{part} fps'; row(f'{title}, frames a second', k, '', f'{floor}, or 95% of live', n[k] >= min(floor, l[k] * .95))
            k = f'{part} worst'; row(f'{title}, longest frame', k, ' ms', '100 ms, or live + 25%', n[k] <= max(100, l[k] * 1.25))
            k = f'{part} cpu'; row(f'{title}, work per frame', k, ' ms', 'live + 25% + 1 ms', n[k] <= l[k] * 1.25 + 1, '.1f')
        row('layouts a frame at the projects', 'projects layouts', '', '1.5 at most', n['projects layouts'] <= 1.5, '.1f')
    w = max(len(r[0]) for r in rows); print(f"\n{'':{w}}  {'new':>9} {'live':>9}   needed"); [print(f"{r[0]:{w}}  {r[1]:>9} {r[2]:>9}   {r[3]:24}{'ok' if r[4] else 'FAIL'}") for r in rows]
    spread = lambda s, v, k: '-'.join(f'{f([x[k] for x in runs[(s, v)]]):.0f}' for f in (min, max)); print('\nspread of full-scroll fps:', ', '.join(f'{s} {v} {spread(s, v, "scroll fps")}' for s, v in runs))
    for e in dict.fromkeys(errors): print('error:', e)
    shutil.rmtree(WORK, ignore_errors=True); ok = all(r[4] for r in rows)
    if ok and a.rounds >= 3:
        f = ROOT / git('rev-parse', '--git-path', 'bench-pass'); f.open('a').write(key + '\n')
    print('\nPASSED' + ('' if a.rounds >= 3 else ' (not recorded: fewer than three rounds)') if ok else '\nFAILED: do not push this.'); return 0 if ok else 1

if __name__ == '__main__': sys.exit(main())
