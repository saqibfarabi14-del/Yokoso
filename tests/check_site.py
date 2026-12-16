#!/usr/bin/env python3
"""End-to-end checks for the built site.  Usage:  python3 make.py && python3 tests/check_site.py
Needs:  pip install playwright && python3 -m playwright install chromium"""
import asyncio, functools, http.server, os, sys, threading, urllib.parse
from playwright.async_api import async_playwright
DIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dist')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=DIST))
threading.Thread(target=srv.serve_forever, daemon=True).start(); B = f'http://127.0.0.1:{srv.server_port}'
fails = []
def check(ok, what):
    print(('  ✓ ' if ok else '  ✗ ') + what)
    if not ok: fails.append(what)
PAGE = """(()=>{let small=0,tiny=0;document.querySelectorAll('body *').forEach(el=>{const cs=getComputedStyle(el);if(cs.display==='none'||cs.visibility==='hidden'||el.closest('.pk,.po,.rv,.rv-stamp'))return;
  if([...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())&&parseFloat(cs.fontSize)<11)small++});
  document.querySelectorAll('a,button,input,textarea').forEach(el=>{const r=el.getBoundingClientRect();if(r.width&&r.height&&(r.width<24||r.height<24)&&!el.closest('.po,.rv'))tiny++});
  return {h1:document.querySelectorAll('h1').length,small,tiny,links:[...new Set([...document.querySelectorAll('a[href^="/"]')].map(a=>a.getAttribute('href').split(/[#?]/)[0]))]}})()"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--disable-webgl'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.route('https://wa.me/**', lambda r: r.abort())
        for host in ('**/fonts.g*/**', '**/api.open-meteo.com/**', '**/www.google.com/**'): await pg.route(host, lambda r: r.abort())
        print('Pages'); links = set()
        for u in ['/', '/menu/', '/story/', '/visit/', '/privacy/']:
            r = await pg.goto(B + u); await pg.wait_for_timeout(600); a = await pg.evaluate(PAGE); links |= set(a['links'])
            check(r.status == 200 and a['h1'] == 1 and a['small'] == 0 and a['tiny'] == 0, f'{u}: loads, one h1, no text under 11px, no tap target under 24px')
        r = await pg.goto(B + '/nope'); check(r.status == 404, 'unknown address shows the 404 page')
        bad = [l for l in links if (await pg.request.get(B + l)).status != 200]; check(not bad, f'all {len(links)} internal links resolve')
        print('Reservation'); got = {}
        async def cap(route): got['u'] = route.request.url; await route.abort()
        await pg.route('https://wa.me/**', cap)
        await pg.goto(B + '/'); await pg.wait_for_timeout(600); await pg.click('.bar .res'); await pg.wait_for_timeout(500)
        check(await pg.evaluate("document.getElementById('rv').classList.contains('on')"), 'Reserve opens the sheet')
        await pg.fill('#rv-name', 'Test Guest'); await pg.click('.rv-go'); await pg.wait_for_timeout(1200)
        msg = urllib.parse.unquote(got.get('u', '').split('text=')[-1])
        check('Date:' in msg and 'Time:' in msg and 'Guests: 2' in msg and 'Test Guest' in msg, 'the sheet sends a complete WhatsApp request')
        print('Portraits & menu')
        await pg.goto(B + '/'); await pg.wait_for_timeout(600); await pg.evaluate("document.querySelector('.pkc').click()"); await pg.wait_for_timeout(900)
        check(await pg.evaluate("document.getElementById('po').classList.contains('on')"), 'a chef’s pick opens its portrait')
        await pg.goto(B + '/menu/'); await pg.wait_for_timeout(700)
        tree = await pg.locator('#list').aria_snapshot()
        check(any('Sushi Voyage' in ln and 'taka' in ln for ln in tree.splitlines()), 'screen readers hear dish names and prices in taka')
        await pg.goto(B + '/?'); await pg.fill('#askq', 'dessert'); await pg.press('#askq', 'Enter'); await pg.wait_for_timeout(1500)
        check(await pg.evaluate("document.querySelectorAll('.dr:not(.off)').length") == 3, 'Ask the menu hands a question to the menu, answered')
        await pg.goto(B + '/menu/'); await pg.wait_for_timeout(500); await pg.click('.curl .cur button[data-c="GBP"]'); await pg.wait_for_timeout(700)
        check((await pg.evaluate("document.querySelector('[data-money]').textContent")).startswith('≈ £'), 'currency converts, marked approximate')
        await pg.goto(B + '/?sky=evening'); await pg.wait_for_timeout(500)
        check(await pg.evaluate("document.documentElement.dataset.light") == 'evening', 'evening light can be previewed with ?sky=evening')
        check(not errs, 'no script errors on any page' + ('' if not errs else f': {errs[:2]}'))
        await b.close()
asyncio.run(main()); srv.shutdown()
print(f'\n{"All checks passed." if not fails else str(len(fails)) + " check(s) failed."}'); sys.exit(1 if fails else 0)
