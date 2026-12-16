import json,re,html as H
menu=json.load(open('../data/menu.json'))
def num(p):
    v=[int(x.replace(',','')) for x in re.findall(r'[\d,]+',p)]; return min(v) if v else 0
def slug(t): return re.sub(r'[^a-z0-9]+','-',t.lower().replace('ō','o')).strip('-')
CH='<svg viewBox="0 0 12 12" width="11" height="11" aria-hidden="true"><path d="M2.5,9.5 C6,10.5 9.5,7.5 9.5,3.5 M9.5,3.5 l1.5,-1.8" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg>'
def letters(t):
    k=0;out=[]
    for w in t.split(' '):
        cs=''.join(f'<span class="ch" style="--i:{(k:=k+1)-1}">{H.escape(c)}</span>' for c in w)
        out.append(f'<span class="wd" aria-hidden="true">{cs}</span>')
    return ' '.join(out)
secs=[];SEEN=set()
for si,s in enumerate(menu):
    items=[dict(n=b['name'],p=b['price'],d=b['contents'],k=int(b.get('pick',0)),v=0,s=int(b.get('sharing',0)),h=0,set=1) for b in s['sets']]+\
          [dict(n=d['name'],p=d['price'],d=d['description'],k=int(d['pick']),v=int(d['vegetarian']),s=int(d['sharing']),h=int(d['heat']),set=0) for d in s['dishes']]
    items.sort(key=lambda x:-x['k'])
    rows=[]
    for d in items:
        sl=slug(d['n']);
        while sl in SEEN: sl+='-2'
        SEEN.add(sl)
        pkh='<span class="pk" aria-hidden="true">推</span><span class="sr">Chef’s pick</span>' if d['k'] else ''
        marks=('<span class="t">TO SHARE</span>' if d['set'] and d['s'] else '')+('<span class="t" aria-hidden="true">V</span><span class="sr">Vegetarian</span>' if d['v'] and s['id']!='beverages' else '')+\
           (f'<span class="t ht" aria-hidden="true">{CH*d["h"]}</span><span class="sr">{["","Mildly spicy","Spicy","Very spicy"][min(d["h"],3)]}</span>' if d['h'] else '')
        price=f'<span class="p"><span class="pv" data-money>{H.escape(d["p"].lstrip("৳")).replace(" / ","\u2009/\u2009")}</span>{'<span class="sr"> taka</span>' if any(c.isdigit() for c in d["p"]) else ''}</span>'
        dl=f'<span class="dl">{marks+" " if marks else ""}{H.escape(d["d"])+"&nbsp;&nbsp;" if d["d"] else ""}{price}</span>'
        hay=(d['n']+' '+d['d']+' '+s['title']).lower()
        rows.append(f'''<div class="dr" id="dish-{sl}" data-k="{d['k']}" data-v="{d['v']}" data-s="{d['s']}" data-h="{d['h']}" data-p="{num(d['p'])}" data-n="{H.escape(hay)}">
<span class="bl" aria-hidden="true"></span><button class="dh" aria-expanded="false"><span class="nl"><span class="n">{H.escape(d['n'])}</span>{pkh}</span>{dl}</button>
<div class="dd"><div>{f'<button class="shr por" type="button" data-por="{sl}">SEE THE PORTRAIT</button> ' if d['k'] and d['d'] and not d['set'] else ''}<button class="shr" data-slug="{sl}" data-name="{H.escape(d['n'])}">SHARE THIS DISH</button></div></div></div>''')
    hf='<p class="rn">Rolls with two prices come in two portion sizes.</p>' if any('/' in d['p'] for d in items if not d['set']) else ''
    lo=min([num(d['p']) for d in items if not d['set'] and num(d['p'])] or [0])
    secs.append(f'''<section class="bs" id="{s['id']}" data-i="{si}"><div class="hd"><h2>{H.escape(s['title'])}</h2><p class="kn" lang="ja">{s['kana']}</p><p class="m"><span class="cn">{len(items)}</span> DISHES</p></div>{hf}{''.join(rows)}</section>''')
NAMES=json.dumps([s['title'] for s in menu],ensure_ascii=False)
schema={"@context":"https://schema.org","@type":"Menu","name":"Yōkoso","hasMenuSection":[{"@type":"MenuSection","name":s['title'],
  "hasMenuItem":[dict({"@type":"MenuItem","name":d['name']},**({"description":d['description']} if d['description'] else {}),
   **({"offers":{"@type":"Offer","price":str(num(d['price'])),"priceCurrency":"BDT"}} if num(d['price']) else {})) for d in s['dishes']]} for s in menu]}
FAV="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%23EDE6D6'/%3E%3Crect x='18' y='10' width='28' height='4' fill='%237C1D2B'/%3E%3Ccircle cx='32' cy='38' r='15' fill='none' stroke='%237C1D2B' stroke-width='5'/%3E%3C/svg%3E"
page=r'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>The Menu — Yōkoso, Sylhet</title>
<meta name="description" content="The full Yōkoso card: sushi and sushi boats, dim sum, small plates, soup and noodles, rice and bento, the wok, sweets and drinks.">
<meta name="theme-color" content="#EDE6D6"><link rel="icon" href="__FAV__">
__SHARE__
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@400;600;800&family=Zen+Kaku+Gothic+New:wght@300;400&display=swap" rel="stylesheet">
<script type="application/ld+json">__SCHEMA__</script>
<style>
:root{--paper:#EDE6D6;--wine:#7C1D2B;--ink:#171410;--ink50:rgba(23,20,16,.66);--ink30:rgba(23,20,16,.42);--hair:rgba(23,20,16,.14);--e:cubic-bezier(.16,1,.3,1);--gut:clamp(18px,6vw,48px)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font-family:"Zen Kaku Gothic New",sans-serif;font-weight:300;font-size:15px;line-height:1.65;-webkit-font-smoothing:antialiased;overflow-x:hidden}
button{font:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent}a{color:inherit}
::selection{background:var(--wine);color:var(--paper)}:focus-visible{outline:1px solid var(--wine);outline-offset:3px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.skip{position:absolute;left:-9999px}.skip:focus{left:8px;top:8px;z-index:99;background:var(--wine);color:var(--paper);padding:8px 14px}
/* header */
.bar{position:sticky;top:0;z-index:30;background:var(--paper)}
.bar-in{max-width:1320px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:max(12px,env(safe-area-inset-top)) var(--gut) 12px}
.wm{display:inline-block;padding:12px 0;font-family:"Shippori Mincho",serif;font-weight:600;letter-spacing:.22em;font-size:14px;color:var(--wine);text-decoration:none}
.nav{display:none;gap:26px;font-size:11px;letter-spacing:.2em}.nav a{text-decoration:none;color:var(--ink50)}.nav a[aria-current]{color:var(--wine)}
@media(min-width:900px){.nav{display:flex}}
.right{display:flex;gap:10px;align-items:center}
.cur{display:flex;border:1px solid var(--hair)}
.curl{display:flex;align-items:center;justify-content:center;gap:12px;margin:6px auto 0;max-width:820px;padding:0 var(--gut);justify-content:flex-start;font-size:11px;letter-spacing:.2em;color:var(--ink50)}
.curl .cur{border:0;gap:2px}.curl .cur button{min-width:36px;min-height:36px;border-radius:999px;font-family:"Shippori Mincho",serif;font-size:15px}
.curl .cur button[aria-pressed=true]{background:none;color:var(--wine);box-shadow:inset 0 0 0 1px rgba(124,29,43,.45)}
.cur button{background:none;border:0;font-size:12px;min-width:34px;min-height:34px;padding:0 8px;color:var(--ink50)}
.cur button[aria-pressed=true]{background:var(--wine);color:var(--paper)}
.res{display:inline-flex;align-items:center;min-height:40px;font-size:11px;letter-spacing:.22em;padding:0 16px;border:1px solid var(--wine);color:var(--wine);text-decoration:none;white-space:nowrap}
/* the bezel band */
.bz{position:sticky;top:var(--hh,52px);z-index:20;height:118px;background:var(--paper);border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);overflow:hidden;touch-action:none;cursor:grab;user-select:none;-webkit-user-select:none}
.bz>svg{position:absolute;inset:0;width:100%;height:100%;-webkit-mask:linear-gradient(90deg,transparent 2%,#000 24%,#000 76%,transparent 98%);mask:linear-gradient(90deg,transparent 2%,#000 24%,#000 76%,transparent 98%)}
.l1{fill:none;stroke:rgba(124,29,43,.55);stroke-width:.9}.l2{fill:none;stroke:rgba(124,29,43,.25);stroke-width:.6}
.tk{stroke:rgba(124,29,43,.35);stroke-width:.6}.tk.m{stroke:rgba(124,29,43,.5);stroke-width:.7}.tk.b{stroke:rgba(124,29,43,.85);stroke-width:1}
.num{font-family:"Shippori Mincho",serif;font-size:11px;fill:var(--ink30);letter-spacing:.1em}
.nmA{font-family:"Shippori Mincho",serif;font-size:15px;fill:var(--ink30);letter-spacing:.06em;transition:fill .3s}.nmA.on{fill:var(--wine);font-weight:600}
.prog{fill:none;stroke:var(--wine);stroke-width:2;stroke-linecap:round}
.notch{position:absolute;left:50%;top:3px;transform:translateX(-50%);width:0;height:0;border-left:5px solid transparent;border-right:5px solid transparent;border-top:7px solid var(--wine)}
.meta{position:absolute;left:0;right:0;bottom:9px;text-align:center;font-size:11px;letter-spacing:.18em;text-indent:.18em;color:var(--ink50);transition:opacity .25s}
.meta button{background:none;border:0;border-bottom:1px solid var(--wine);color:var(--wine);font-size:11px;letter-spacing:.18em;padding:0 0 1px;margin-left:8px}
.sb{position:absolute;right:calc(var(--gut) - 8px);top:10px;width:36px;height:36px;border:0;background:none;color:var(--wine);display:grid;place-items:center;z-index:3}
.sq{position:absolute;inset:0 0 auto 0;height:52px;display:flex;align-items:center;gap:10px;padding:0 var(--gut);background:var(--paper);z-index:4;
  transform:translateY(-100%);transition:transform .45s var(--e);border-bottom:1px solid var(--hair)}
.bz.ask .sq{transform:none}
.sq input{flex:1;min-width:0;border:0;background:none;font-family:"Shippori Mincho",serif;font-size:17px;color:var(--ink);padding:8px 0;outline:none}
.sq input::placeholder{color:var(--ink30)}
.sq input::-webkit-search-cancel-button,.sq input::-webkit-search-decoration{-webkit-appearance:none;appearance:none;display:none}
.sq button{background:none;border:0;color:var(--wine);font-size:11px;letter-spacing:.2em;min-height:44px;padding:0 4px}
.fadeb{position:sticky;top:calc(var(--hh,52px) + 118px);z-index:19;height:24px;margin-bottom:-24px;background:linear-gradient(var(--paper),rgba(237,230,214,0));pointer-events:none}
/* first-visit key */
.key{max-width:820px;margin:16px auto 0;padding:0 var(--gut);display:flex;justify-content:space-between;align-items:center;gap:12px;font-size:12px;letter-spacing:.02em;line-height:1.7;color:var(--ink50)}
.key[hidden]{display:none}.key .kc{display:inline-flex;vertical-align:-1px}.key b{font-weight:400;color:var(--wine)}.key button{background:none;border:0;color:var(--wine);font-size:18px;line-height:1;min-width:44px;min-height:44px;margin:-12px -14px -12px 0}
/* filters */
.flt{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;padding:16px var(--gut) 0;max-width:880px;margin:0 auto}.flt::-webkit-scrollbar{display:none}
.flt button{flex:none;background:none;border:1px solid rgba(124,29,43,.3);color:var(--ink50);min-height:38px;padding:0 14px;font-size:11px;letter-spacing:.18em;border-radius:999px}
.flt button[aria-pressed=true]{background:var(--wine);border-color:var(--wine);color:var(--paper)}
/* sections and dishes */
.bs{padding:40px var(--gut) 0;max-width:820px;margin:0 auto}.bs.gone{display:none}
.bs h2{font-family:"Shippori Mincho",serif;font-weight:600;color:var(--wine);font-size:clamp(30px,7.6vw,40px);line-height:1;margin:0}
.kn{margin:8px 0 0;font-family:"Shippori Mincho",serif;font-size:13px;letter-spacing:.42em;color:var(--wine)}
.bs .m{font-size:11px;letter-spacing:.2em;color:var(--ink50);margin:10px 0 6px}
.rn{margin:4px 0 6px;font-size:12px;letter-spacing:.02em;line-height:1.7;color:var(--ink50)}
.hf{text-align:right;font-size:11px;letter-spacing:.18em;color:var(--ink50);margin:10px 0 0}.hf b{font-weight:400;color:var(--wine)}
.dr{position:relative;overflow:hidden;isolation:isolate}.dr.off{display:none}
.dr::before{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;background:var(--hair)}
.dr::after{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;z-index:1;background:var(--wine);transform:scaleX(0);transform-origin:left;transition:transform .7s var(--e)}
.bl{position:absolute;left:var(--x,50%);top:var(--y,50%);width:320px;height:320px;margin:-160px 0 0 -160px;border-radius:50%;z-index:-1;pointer-events:none;
  background:radial-gradient(closest-side,rgba(124,29,43,.085),rgba(124,29,43,.03) 55%,rgba(124,29,43,0));transform:scale(.2);opacity:0;transition:transform .8s var(--e),opacity .6s ease,left .25s linear,top .25s linear}
.dh{display:block;width:100%;background:none;border:0;padding:16px 0 17px;text-align:left;color:var(--ink)}
.dh .nl{display:block}
.dh .pk{margin-left:9px;vertical-align:3px}
.dl{display:block;margin-top:5px;max-width:46ch;font-family:"Shippori Mincho",serif;font-size:15px;line-height:1.65;color:var(--ink50);text-wrap:balance}
.dl .t{display:inline-block;margin-right:6px;padding:0 5px;font-family:"Zen Kaku Gothic New",sans-serif;font-size:11px;letter-spacing:.18em;line-height:1.5;vertical-align:1px}
.dl .t.ht{border:0;padding:0;display:inline-flex;gap:1px;vertical-align:-1px}
.dh .n{font-family:"Shippori Mincho",serif;font-size:18px;font-weight:500;line-height:1.35}
.dh .n .wd{display:inline-block;white-space:nowrap}.dh .n .ch{display:inline-block;transition:color .4s}
.dh .p{display:inline;white-space:nowrap;color:rgba(23,20,16,.8)}.dh .p .pv{display:inline-block}
.dh .tg{grid-column:1/-1;display:flex;gap:6px;flex-wrap:wrap;align-items:center}
.pk{display:inline-grid;place-items:center;width:18px;height:18px;background:var(--wine);color:var(--paper);font-family:"Shippori Mincho",serif;font-weight:800;font-size:11px;border-radius:2px;transform:rotate(-4deg)}
.t{font-size:11px;letter-spacing:.12em;color:var(--wine);border:1px solid rgba(124,29,43,.35);padding:0 6px}.t.ht{border:0;padding:0;display:inline-flex;gap:1px}
.dd{display:grid;grid-template-rows:0fr;transition:grid-template-rows .45s var(--e)}.dd>div{overflow:hidden}
.dd p{margin:0 0 10px;font-family:"Shippori Mincho",serif;color:var(--ink50);font-size:14.5px;max-width:44ch}
.shr.por{margin-right:18px}
.shr{background:none;border:0;border-bottom:1px solid rgba(124,29,43,.45);color:var(--wine);font-size:11px;letter-spacing:.2em;padding:12px 0 2px;margin:0 0 14px}
.dr.open .dd{grid-template-rows:1fr}.dr.open::after{transform:scaleX(1)}
@keyframes lift{0%,100%{transform:none}40%{transform:translateY(-.16em)}}
@keyframes roll{0%{transform:none;opacity:1}40%{transform:translateY(-105%);opacity:0}41%{transform:translateY(105%);opacity:0}100%{transform:none;opacity:1}}
@keyframes restamp{0%{transform:rotate(-4deg) scale(1.45);opacity:.3}55%{transform:rotate(-4deg) scale(.92);opacity:1}100%{transform:rotate(-4deg) scale(1)}}
@keyframes flame{0%,100%{transform:none}25%{transform:rotate(-9deg) translateY(-1px)}50%{transform:rotate(7deg)}75%{transform:rotate(-5deg) translateY(-1px)}}
@media(hover:hover) and (pointer:fine){.dr:hover .bl{transform:scale(1);opacity:1}.dr:hover::after{transform:scaleX(1)}
  .dr:hover .ch{animation:lift .6s cubic-bezier(.3,.7,.3,1) calc(var(--i) * 22ms) both;color:var(--wine)}
  .dr:hover .pv{animation:roll .55s cubic-bezier(.5,0,.2,1) .05s}.dr:hover .pk{animation:restamp .5s cubic-bezier(.3,.9,.3,1) .1s}.dr:hover .ht svg{animation:flame .7s ease-in-out .08s 2}}
.dr.lv .bl{transform:scale(1);opacity:1}.dr.lv::after{transform:scaleX(1)}
.dr.lv .ch{animation:lift .6s cubic-bezier(.3,.7,.3,1) calc(var(--i) * 22ms) both;color:var(--wine)}
.dr.lv .pv{animation:roll .55s cubic-bezier(.5,0,.2,1) .05s}.dr.lv .pk{animation:restamp .5s cubic-bezier(.3,.9,.3,1) .1s}.dr.lv .ht svg{animation:flame .7s ease-in-out .08s 2}
.pnote{max-width:820px;margin:14px auto 0;padding:0 var(--gut);font-size:12px;letter-spacing:.02em;line-height:1.7;color:var(--ink50)}
.none{display:none;max-width:820px;margin:60px auto 0;padding:0 var(--gut);text-align:center;font-family:"Shippori Mincho",serif;color:var(--ink50)}.none.on{display:block}
/* colophon, footer, toast */
.colo{text-align:center;padding:12svh var(--gut) 12svh}
.seal{display:inline-grid;place-items:center;width:72px;height:72px;background:var(--wine);border-radius:6px;transform:rotate(-2deg)}
.colo h2{font-family:"Shippori Mincho",serif;font-weight:600;color:var(--wine);font-size:clamp(30px,6vw,46px);margin:24px 0 0}
.colo p{font-size:11px;letter-spacing:.24em;color:var(--ink50);margin:12px 0 0}
.cta{display:inline-block;margin-top:28px;background:var(--wine);color:var(--paper);text-decoration:none;font-size:11px;letter-spacing:.26em;padding:16px 30px}
__FOOTER_CSS__
.toast{position:fixed;left:50%;bottom:calc(22px + env(safe-area-inset-bottom));transform:translate(-50%,20px);background:var(--wine);color:var(--paper);font-size:11px;letter-spacing:.2em;padding:12px 20px;opacity:0;pointer-events:none;transition:all .4s var(--e);z-index:80}
.toast.on{opacity:1;transform:translate(-50%,0)}
@media(prefers-reduced-motion:reduce){.dr .ch,.dr .pv,.dr .pk,.dr .ht svg{animation:none!important}}
</style></head><body>
<a class="skip" href="#list">Skip to the dishes</a>
<h1 class="sr">The Menu — Yōkoso, Sylhet</h1>
<header class="bar" id="bar"><div class="bar-in"><a class="wm" href="/" aria-label="Yōkoso home">YŌKOSO</a>
  <nav class="nav" aria-label="Main"><a href="/menu/" aria-current="page">MENU</a><a href="/story/">STORY</a><a href="/visit/">VISIT</a></nav>
  <div class="right">
  <a class="res" href="https://wa.me/8801841965676?text=Hello%20Y%C5%8Dkoso%2C%20I%27d%20like%20to%20reserve%20a%20table." rel="noopener" data-ev="Reserve · menu header">RESERVE</a></div></div></header>
<div class="bz" id="bz" role="slider" aria-label="Menu sections — drag to move through the menu" aria-valuemin="1" aria-valuemax="7" tabindex="0">
  <svg id="sv" aria-hidden="true"></svg><span class="notch"></span><p class="meta" id="meta"></p>
  <button class="sb" id="sb" aria-label="Ask the menu"><svg width="17" height="17" viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="6" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M13 13 L18 18" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg></button>
  <form class="sq" id="sq" role="search" onsubmit="return false"><input id="q" type="search" autocomplete="off" enterkeyhint="search" aria-label="Ask the menu" placeholder="Ask — something spicy with prawn"><button type="button" id="qx">CLOSE</button></form></div>
<div class="fadeb" aria-hidden="true"></div>
<p class="key" id="key" hidden><span><b>推</b> chef’s pick · <b class="kc">'+CHK+'</b> heat · tap a dish · drag the dial</span><button id="kx" aria-label="Dismiss">×</button></p>
<div class="flt" id="flt" role="group" aria-label="Filter the menu"><button data-f="all" aria-pressed="true">ALL</button><button data-f="pick" aria-pressed="false">推 PICKS</button><button data-f="veg" aria-pressed="false">VEGETARIAN</button><button data-f="share" aria-pressed="false">SHARING</button><button data-f="spicy" aria-pressed="false">SPICY</button></div>
<p class="pnote">All prices in taka, including VAT and service charge · Allergies or dietary needs? Tell us when you order.</p>
<div class="curl">SHOW PRICES IN <div class="cur" role="group" aria-label="Show prices in"><button data-c="BDT" aria-pressed="true">৳</button><button data-c="GBP" aria-pressed="false">£</button><button data-c="USD" aria-pressed="false">$</button></div></div>
<main id="list">__SECTIONS__<p class="none" id="none">Nothing on the menu matches that. Try fewer words, or clear the search.</p></main>
<section class="colo"><span class="seal" aria-hidden="true"><svg width="40" height="40" viewBox="0 0 40 40"><circle cx="20" cy="24" r="9" fill="none" stroke="#EDE6D6" stroke-width="4"/><rect x="11" y="7" width="18" height="3.5" fill="#EDE6D6"/></svg></span>
  <h2>A table is waiting</h2><p>AL MADANI TOWER, 2ND FLOOR · SYLHET</p>
  <a class="cta" href="https://wa.me/8801841965676?text=Hello%20Y%C5%8Dkoso%2C%20I%27d%20like%20to%20reserve%20a%20table." rel="noopener" data-ev="Reserve · menu close">RESERVE A TABLE</a></section>
__FOOTER__
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>
(function(){
var NM=__NAMES__,N=NM.length,SA=12.5,cur=-1,pos=0,raw=0,shown=0,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
function $(s){return document.querySelector(s)}function $$(s){return [].slice.call(document.querySelectorAll(s))}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function tick(){if(navigator.vibrate)try{navigator.vibrate(5)}catch(e){}}
var bar=$('#bar'),bz=$('#bz'),SECS=$$('.bs');
function hh(){document.documentElement.style.setProperty('--hh',bar.offsetHeight+'px')}requestAnimationFrame(hh);
function toast(t){var el=$('#toast');el.textContent=t;el.classList.add('on');clearTimeout(el._t);el._t=setTimeout(function(){el.classList.remove('on')},2200)}
/* ── the bezel ── */
var sv=$('#sv'),g=null,pr=null,RA=0,CX=0,CY=0;
function P(a,r){a=a*Math.PI/180;return [CX+r*Math.sin(a),CY-r*Math.cos(a)]}
function build(){var W=bz.clientWidth;RA=Math.max(720,Math.min(W*1.9,1500));CX=W/2;CY=RA+38;sv.setAttribute('viewBox','0 0 '+W+' 118');
  var t='<g id="g"><path class="l1" d="M'+P(-60,RA).join(',')+' A'+RA+','+RA+' 0 0,1 '+P((N-1)*SA+60,RA).join(',')+'"/>'+
    '<path class="l2" d="M'+P(-60,RA-6).join(',')+' A'+(RA-6)+','+(RA-6)+' 0 0,1 '+P((N-1)*SA+60,RA-6).join(',')+'"/><path class="prog" id="pr" d=""/>';
  for(var a=-40;a<=(N-1)*SA+40.01;a+=1.25){var r=((a%SA)+SA)%SA,big=r<.01||SA-r<.01,mid=Math.abs(r-SA/2)<.01,L=big?11:mid?7:4,p1=P(a,RA),p2=P(a,RA-L);
    t+='<line class="tk'+(big?' b':mid?' m':'')+'" x1="'+p1[0].toFixed(1)+'" y1="'+p1[1].toFixed(1)+'" x2="'+p2[0].toFixed(1)+'" y2="'+p2[1].toFixed(1)+'"/>'}
  NM.forEach(function(n,i){var a=i*SA;
    t+='<text class="num" text-anchor="middle" transform="rotate('+a+' '+CX+' '+CY+') translate('+CX+' '+(CY-RA-7)+')">'+String(i+1).padStart(2,'0')+'</text>';
    t+='<text class="nmA" data-i="'+i+'" text-anchor="middle" transform="rotate('+a+' '+CX+' '+CY+') translate('+CX+' '+(CY-RA+33)+')">'+esc(n)+'</text>'});
  sv.innerHTML=t+'</g>';g=$('#g');pr=$('#pr')}
function metaText(i){var s=SECS[i],c=s.querySelectorAll('.dr:not(.off)').length;return (Q||F!=='all')?(c===VIS?(c+(c===1?' DISH MATCHES':' DISHES MATCH')):(c+' HERE · '+VIS+' IN ALL')):s.querySelector('.m').textContent}
function draw(){g.setAttribute('transform','rotate('+(-shown*SA)+' '+CX+' '+CY+')');
  var i=Math.floor(raw+1e-6),f=raw-i;if(i>N-1){i=N-1;f=0}
  if(f>.004){var a0=P(i*SA,RA),a1=P((i+Math.min(f,.999))*SA,RA);pr.setAttribute('d','M'+a0[0].toFixed(1)+','+a0[1].toFixed(1)+' A'+RA+','+RA+' 0 0,1 '+a1[0].toFixed(1)+','+a1[1].toFixed(1))}else pr.setAttribute('d','');
  var c=Math.max(0,Math.min(N-1,Math.round(shown)));
  if(c!==cur){if(cur>=0)tick();cur=c;$$('.nmA').forEach(function(t){t.classList.toggle('on',+t.getAttribute('data-i')===c)});setMeta();
    bz.setAttribute('aria-valuenow',c+1);bz.setAttribute('aria-valuetext',NM[c])}}
function setMeta(){var me=$('#meta');me.style.opacity=0;setTimeout(function(){me.innerHTML=esc(metaText(cur))+((Q||F!=='all')?'<button id="clr">CLEAR</button>':'');me.style.opacity=1;
  var b=$('#clr');if(b)b.onclick=function(e){e.stopPropagation();clearAll()}},120)}
function read(){var y=bz.getBoundingClientRect().bottom+24,i=-1,f=0;
  for(var k=0;k<N;k++){var s=SECS[k];if(s.classList.contains('gone'))continue;var r=s.getBoundingClientRect();if(r.top<=y||i<0){if(r.top<=y||i<0){i=k;f=r.top<=y?Math.min(1,(y-r.top)/Math.max(1,r.height)):0}}}
  if(i<0)i=0;raw=Math.min(N-1,i+f*.999);var nx=i+1;while(nx<N&&SECS[nx].classList.contains('gone'))nx++;
  var gg=Math.max(0,Math.min(1,(f-.72)/.28));gg=gg*gg*(3-2*gg);pos=nx<N?i+(nx-i)*gg*.999:i}
var winding=!RM,w0=0,drag=false,x0=0,s0=0,last=-1;
function loop(now){requestAnimationFrame(loop);if(document.hidden)return;
  if(winding){if(!w0)w0=now;var k=Math.min(1,(now-w0)/1500),e=1-Math.pow(1-k,3);shown=(N-1)*(1-e)+pos*e;if(k>=1)winding=false}
  else if(!drag)shown+=(pos-shown)*.22;draw()}
function secY(p){var i=Math.max(0,Math.min(N-1,Math.floor(p))),f=p-i;while(i>0&&SECS[i].classList.contains('gone'))i--;var r=SECS[i].getBoundingClientRect();
  return r.top+scrollY+f*r.height-bar.offsetHeight-bz.offsetHeight-20}
bz.addEventListener('pointerdown',function(e){if(e.target.closest('.sb,.sq,#clr'))return;drag=true;winding=false;x0=e.clientX;s0=shown;last=Math.round(shown);bz.setPointerCapture(e.pointerId)});
bz.addEventListener('pointermove',function(e){if(!drag)return;var per=RA*SA*Math.PI/180,p=Math.max(0,Math.min(N-1,s0-(e.clientX-x0)/per));
  shown=p;pos=p;raw=p;scrollTo(0,secY(p));var c=Math.round(p);if(c!==last){last=c;tick()}});
function release(){if(!drag)return;drag=false;var c=Math.max(0,Math.min(N-1,Math.round(shown)));scrollTo({top:secY(c)+2,behavior:RM?'auto':'smooth'})}
bz.addEventListener('pointerup',release);bz.addEventListener('pointercancel',release);
bz.addEventListener('keydown',function(e){if(e.target.id==='q')return;var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!d)return;e.preventDefault();scrollTo({top:secY(Math.max(0,Math.min(N-1,cur+d)))+2,behavior:'smooth'})});
var tk=false;addEventListener('scroll',function(){if(drag)return;if(!tk){tk=true;requestAnimationFrame(function(){read();tk=false})}},{passive:true});
addEventListener('resize',function(){hh();build();read()});
/* ── dishes: lively on touch and hover; open to read and share ── */
function at(r,x,y){var q=r.getBoundingClientRect();r.style.setProperty('--x',(x-q.left)+'px');r.style.setProperty('--y',(y-q.top)+'px')}
document.addEventListener('pointermove',function(e){var r=e.target.closest&&e.target.closest('.dr');if(r)at(r,e.clientX,e.clientY)},{passive:true});
function split(r){if(r._sp)return;r._sp=1;var n=r.querySelector('.dh .n');if(!n)return;var t=n.textContent,k=0;
  n.innerHTML='<span class="sr">'+esc(t)+'</span><span aria-hidden="true">'+t.split(' ').map(function(w){return '<span class="wd">'+Array.from(w).map(function(c){return '<span class="ch" style="--i:'+(k++)+'">'+esc(c)+'</span>'}).join('')+'</span>'}).join(' ')+'</span>'}
document.addEventListener('pointerover',function(e){var r=e.target.closest&&e.target.closest('.dr');if(r)split(r)},{passive:true});
function flash(r){split(r);r.classList.remove('lv');void r.offsetWidth;r.classList.add('lv');clearTimeout(r._t);r._t=setTimeout(function(){r.classList.remove('lv')},1100)}
document.addEventListener('touchstart',function(e){var t=e.touches[0],r=t&&e.target.closest&&e.target.closest('.dr');if(!r)return;at(r,t.clientX,t.clientY);flash(r)},{passive:true});
document.addEventListener('click',function(e){var sh=e.target.closest('.shr');if(sh&&sh.hasAttribute('data-por'))return;if(sh){share(sh);return}
  var b=e.target.closest('.dh');if(!b)return;var r=b.parentNode,o=r.classList.toggle('open');b.setAttribute('aria-expanded',String(o));seen()});
function share(b){var url=location.origin+location.pathname+'#dish-'+b.getAttribute('data-slug'),t='Yōkoso — '+b.getAttribute('data-name');
  if(navigator.share){navigator.share({title:t,text:b.getAttribute('data-name')+' at Yōkoso, Sylhet',url:url}).catch(function(){})}
  else if(navigator.clipboard){navigator.clipboard.writeText(url).then(function(){toast('LINK COPIED')},function(){toast(url)})}else toast(url)}
/* ── first-visit key ── */
function seen(){try{localStorage.setItem('yk_key','1')}catch(e){}$('#key').hidden=true}
try{if(!localStorage.getItem('yk_key'))$('#key').hidden=false}catch(e){$('#key').hidden=false}
$('#kx').onclick=seen;
/* ── filters and Ask the menu, applied together ── */
var F='all',Q='',VIS=0;
var SECW={sushi:['sushi','maki','nigiri','sashimi','uramaki','roll','rolls'],platters:['platter','platters','boat','boats','voyage'],
  dimsum:['dimsum','dim','sum','dumpling','dumplings','bao','hargao','siu','mai','potsticker'],appetizers:['appetizer','appetizers','starter','starters','snack','snacks'],
  soup:['soup','soups'],salad:['salad','salads'],ramen:['ramen'],noodles:['noodle','noodles','udon'],rice:['rice'],bento:['bento','bentos'],
  chicken:[],beef:[],fish:['bass','whole'],seafood:['seafood'],vegetable:['vegetable','vegetables','greens'],wok:['wok','stir','curry','curries']};
var DESSERT=/ice cream|sticky rice|cake|pudding|brownie|mochi|chocolate|custard|sundae|tart|crepe|dessert/;
var STOP='a an and the with for of to in on at is are me i we us our want something some any please dish dishes that which good like under below over above less more than max upto up tk taka bdt two three four five six people person table order get have has'.split(' ');
function parse(q){q=q.toLowerCase().replace(/[৳,]/g,' ৳ ').replace(/\s+/g,' ');var o={max:0,min:0,veg:0,spicy:0,mild:0,pick:0,share:0,dessert:0,drink:0,secs:[],w:[]},m;
  if((m=q.match(/(?:under|below|less than|max|upto|up to|<)\s*৳?\s*(\d+)/)))o.max=+m[1];
  if((m=q.match(/(?:over|above|more than|>)\s*৳?\s*(\d+)/)))o.min=+m[1];
  if(!o.max&&!o.min&&(m=q.match(/৳\s*(\d+)|(\d{3,})\s*(?:tk|taka)?/)))o.max=+(m[1]||m[2]);
  if(/\b(not spicy|no spice|mild|non spicy)\b/.test(q)){o.mild=1;q=q.replace(/not spicy|no spice|non spicy|mild/g,' ')}
  q.split(' ').forEach(function(t){if(!t||/^\d+$/.test(t)||t==='৳'||STOP.indexOf(t)>=0)return;
    if(/^(veg|vegetarian|vegan|veggie)$/.test(t)){o.veg=1;return}if(/^(spicy|hot|heat|fiery)$/.test(t)){o.spicy=1;return}
    if(/^(pick|picks|recommended|chef|chefs|signature|best|popular)$/.test(t)){o.pick=1;return}if(/^(share|sharing|group|family)$/.test(t)){o.share=1;return}
    if(/^(dessert|desserts|sweet|sweets|pudding)$/.test(t)){o.dessert=1;if(o.secs.indexOf('dessert')<0)o.secs.push('dessert');return}
    if(/^(drink|drinks|beverage|beverages|cocktail|cocktails|mocktail|mocktails)$/.test(t)){o.drink=1;if(o.secs.indexOf('beverages')<0)o.secs.push('beverages');return}
    for(var k in SECW)if(SECW[k].indexOf(t)>=0){if(k==='wok'){['chicken','beef','seafood','vegetable'].forEach(function(x){if(o.secs.indexOf(x)<0)o.secs.push(x)});continue}if(o.secs.indexOf(k)<0)o.secs.push(k);if(k!=='wok'&&k!=='noodles'&&k!=='fish'&&k!=='rice')return}
    o.w.push(t.length>4?t.replace(/(es|s)$/,''):t)});return o}
function apply(scrollToFirst){var o=Q?parse(Q):null;VIS=0;
  SECS.forEach(function(s){var n=0;var inSec=!o||!o.secs.length||o.secs.indexOf(s.id)>=0;
    [].forEach.call(s.querySelectorAll('.dr'),function(r){var d=r.dataset,p=+d.p,ok=F==='all'||(F==='pick'&&d.k==='1')||(F==='veg'&&d.v==='1')||(F==='share'&&d.s==='1')||(F==='spicy'&&+d.h>0)||(F==='under'&&p>0&&p<500);
      if(ok&&o){ok=inSec&&(!o.max||p<=o.max)&&(!o.min||p>=o.min)&&(!o.veg||d.v==='1')&&(!o.spicy||+d.h>0)&&(!o.mild||+d.h===0)&&(!o.pick||d.k==='1')&&(!o.share||d.s==='1')&&(!o.dessert||o.drink||DESSERT.test(d.n))&&(!o.drink||o.dessert||!DESSERT.test(d.n))&&
        o.w.every(function(w){return d.n.indexOf(w)>=0})}
      r.classList.toggle('off',!ok);if(ok)n++});
    s.classList.toggle('gone',n===0);VIS+=n});
  $('#none').classList.toggle('on',VIS===0);read();cur=-1;
  if(scrollToFirst&&VIS){var first=SECS.filter(function(s){return !s.classList.contains('gone')})[0];if(first)scrollTo({top:first.getBoundingClientRect().top+scrollY-bar.offsetHeight-bz.offsetHeight-8,behavior:RM?'auto':'smooth'})}}
$$('#flt button').forEach(function(b){b.onclick=function(){F=b.getAttribute('data-f');$$('#flt button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});apply(true)}});
var qt=0;$('#q').addEventListener('input',function(e){Q=e.target.value.trim();clearTimeout(qt);qt=setTimeout(function(){apply(true)},260)});
$('#sb').onclick=function(){bz.classList.add('ask');setTimeout(function(){$('#q').focus()},200)};
$('#qx').onclick=function(){bz.classList.remove('ask');$('#q').blur();if(Q){Q='';$('#q').value='';apply(false)}};
function clearAll(){Q='';$('#q').value='';bz.classList.remove('ask');F='all';$$('#flt button').forEach(function(x){x.setAttribute('aria-pressed',String(x.getAttribute('data-f')==='all'))});apply(true)}
/* ── currency, with the odometer roll ── */
var RATE={BDT:1,GBP:163,USD:123},SYM={BDT:'৳',GBP:'£',USD:'$'};
$$('[data-money]').forEach(function(el){el.setAttribute('data-o',el.textContent)});
function roll(el,txt,d){if(el.textContent===txt)return;if(!el.animate||RM){el.textContent=txt;return}
  el.animate([{transform:'translateY(0)',opacity:1},{transform:'translateY(-60%)',opacity:0}],{duration:160,delay:d,easing:'ease-in',fill:'forwards'}).onfinish=function(){
    el.textContent=txt;el.animate([{transform:'translateY(60%)',opacity:0},{transform:'none',opacity:1}],{duration:280,easing:'cubic-bezier(.16,1,.3,1)'})}}
$$('.cur button').forEach(function(b){b.onclick=function(){var c=b.getAttribute('data-c');$$('.cur button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});
  var vis=$$('[data-money]').filter(function(el){var r=el.getBoundingClientRect();return r.bottom>0&&r.top<innerHeight});
  $$('[data-money]').forEach(function(el){var o=el.getAttribute('data-o'),v=c==='BDT'?o:'≈ '+o.replace(/৳?([\d,]+)/g,function(m,n){var x=parseInt(n.replace(/,/g,''),10)/RATE[c];
    return SYM[c]+Math.max(1,Math.round(x))});var i=vis.indexOf(el);if(i>=0)roll(el,v,i*18);else el.textContent=v})}});
/* ── arriving from a link: a section, or a single dish ── */
function arrive(){var h=decodeURIComponent((location.hash||'').slice(1));if(!h)return;h=({small:'appetizers',wok:'chicken',sweet:'dessert'})[h]||h;var el=document.getElementById(h);if(!el)return;
  var y=el.getBoundingClientRect().top+scrollY-bar.offsetHeight-bz.offsetHeight-(el.classList.contains('dr')?40:8);scrollTo(0,y);
  if(el.classList.contains('dr')){el.classList.add('open');setTimeout(function(){flash(el)},450)}}
addEventListener('hashchange',arrive);
/* ── works offline once opened ── */
if('serviceWorker' in navigator&&location.protocol==='https:')addEventListener('load',function(){navigator.serviceWorker.register('/sw.js').catch(function(){})});
build();read();shown=RM?pos:N-1;requestAnimationFrame(loop);
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(function(){hh();build()});
setTimeout(arrive,60);
(function(){var q=new URLSearchParams(location.search).get('q');if(!q)return;q=q.trim().slice(0,120);if(!q)return;
  $('#q').value=q;Q=q;bz.classList.add('ask');apply(true)})();
})();
</script></body></html>'''
page=page.replace("'+CHK+'",CH)
page=(page.replace('__SECTIONS__',''.join(secs)).replace('__NAMES__',NAMES).replace('__FAV__',FAV)
      .replace('__SCHEMA__',json.dumps(schema,ensure_ascii=False)))
import sys;sys.path.insert(0,'.');import shell
page=(page.replace('__FOOTER__',shell.FOOTER).replace('__FOOTER_CSS__',shell.FOOTER_CSS)
      .replace('__SHARE__',shell.share_meta('The Menu — Yōkoso, Sylhet','Sushi and sushi boats, dim sum, small plates, noodles, the wok — the whole card, with prices.','/menu/')))
page=page.replace('\n})();\n</script></body>','\n})();\n'+shell.TRACK+'\n</script></body>',1)
_ph,_pc,_pj,_pp=shell.portrait_parts()
page=page.replace('</body>','<style>'+_pc+'</style>\n'+_ph+'\n<script>'+_pj+'</script>\n</body>',1)
page=shell.finish(page)
open('../dist/menu/index.html','w').write(page)
print("kb:",len(page)//1024,"| dishes:",page.count('class="dr"'),"| sections:",page.count('class="bs"'))
