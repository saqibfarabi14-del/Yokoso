import sys,os,html as H;sys.path.insert(0,'.');import shell as S
D='../dist'
FAV="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%23EDE6D6'/%3E%3Crect x='18' y='10' width='28' height='4' fill='%237C1D2B'/%3E%3Ccircle cx='32' cy='38' r='15' fill='none' stroke='%237C1D2B' stroke-width='5'/%3E%3C/svg%3E"
CSS=r''':root{--paper:#EDE6D6;--paper2:#E4DBC8;--wine:#7C1D2B;--ink:#171410;--ink50:rgba(23,20,16,.68);--hair:rgba(23,20,16,.15);--e:cubic-bezier(.16,1,.3,1);--gut:clamp(22px,6vw,64px)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font-family:"Zen Kaku Gothic New",sans-serif;font-weight:300;font-size:15px;line-height:1.8;-webkit-font-smoothing:antialiased}
a{color:inherit}::selection{background:var(--wine);color:var(--paper)}:focus-visible{outline:1px solid var(--wine);outline-offset:4px}
.skip{position:absolute;left:-9999px}.skip:focus{left:8px;top:8px;z-index:99;background:var(--wine);color:var(--paper);padding:10px 16px}
.bar{position:sticky;top:0;z-index:30;background:var(--paper);border-bottom:1px solid var(--hair)}
.bar-in{max-width:1320px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:14px;padding:max(12px,env(safe-area-inset-top)) var(--gut) 12px}
.wm{display:inline-block;padding:12px 0;font-family:"Shippori Mincho",serif;font-weight:600;letter-spacing:.22em;font-size:14px;color:var(--wine);text-decoration:none}
.nav{display:none;gap:26px;font-size:11px;letter-spacing:.2em}.nav a{text-decoration:none;color:var(--ink50)}.nav a:hover,.nav a[aria-current]{color:var(--wine)}
@media(min-width:900px){.nav{display:flex}}
.res{display:inline-flex;align-items:center;min-height:40px;font-size:11px;letter-spacing:.22em;padding:0 16px;border:1px solid var(--wine);color:var(--wine);text-decoration:none;white-space:nowrap;transition:background .3s,color .3s}
.res:hover{background:var(--wine);color:var(--paper)}
.pg{max-width:760px;margin:0 auto;padding:clamp(64px,12vw,140px) var(--gut) clamp(56px,9vw,104px);text-align:center}
.eb{font-size:11px;letter-spacing:.36em;color:var(--wine);margin:0}
.pg h1{font-family:"Shippori Mincho",serif;font-weight:800;color:var(--wine);font-size:clamp(40px,10vw,88px);line-height:1.05;margin:20px 0 0}
.ja{font-family:"Shippori Mincho",serif;font-size:13px;letter-spacing:.42em;color:var(--wine);margin:12px 0 0}
.rule{width:44px;height:1px;background:var(--wine);margin:24px auto 0}
.lede{font-family:"Shippori Mincho",serif;font-size:clamp(18px,3.2vw,22px);line-height:1.65;color:var(--ink);margin:40px auto 0;max-width:34em}
.prose{text-align:left;margin-top:40px}.prose a{color:var(--wine);display:inline-block;padding:10px 0;margin:-10px 0}
.prose p{margin:0 0 1.2em;color:var(--ink50);font-family:"Shippori Mincho",serif;font-size:17px;line-height:1.9}
.prose p:first-child{font-family:"Shippori Mincho",serif;color:var(--ink);font-size:clamp(19px,3.4vw,24px);line-height:1.6}
.block{margin:40px 0 0;border-top:1px solid var(--hair);text-align:left}
.block .r{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:18px 0;border-bottom:1px solid var(--hair)}
.block dt{font-size:11px;letter-spacing:.2em;color:var(--ink50);flex:none}
.block dd{margin:0;font-family:"Shippori Mincho",serif;font-size:17px;text-align:right;line-height:1.6}
.block dd a{color:var(--wine);text-decoration:none;display:inline-block;padding:12px 0;margin:-12px 0}
.map{display:block;margin-top:40px;aspect-ratio:16/10;border:1px solid var(--hair);width:100%}
.acts{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;margin-top:40px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;min-width:min(240px,100%);padding:0 26px;border:1px solid var(--wine);color:var(--wine);background:none;font:inherit;font-size:11px;letter-spacing:.24em;text-decoration:none;cursor:pointer;transition:background .3s,color .3s}
.btn:hover{background:var(--wine);color:var(--paper)}.btn.fill{background:var(--wine);color:var(--paper)}.btn.fill:hover{background:#651624}
.enq{margin:40px 0 0;text-align:left;display:grid;gap:18px}
.enq label{display:grid;gap:8px;font-size:11px;letter-spacing:.2em;color:var(--ink50)}.enq label span{letter-spacing:.08em;text-transform:none}
.enq label{min-width:0}
.enq input,.enq textarea{width:100%;min-width:0;font:inherit;font-family:"Shippori Mincho",serif;font-size:17px;color:var(--ink);background:transparent;border:0;border-bottom:1px solid rgba(23,20,16,.3);padding:10px 0;border-radius:0;letter-spacing:0;min-height:44px}
.enq input:focus,.enq textarea:focus{outline:none;border-color:var(--wine)}
.enq [aria-invalid=true]{border-color:var(--wine);background:rgba(124,29,43,.04)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.enq .btn{justify-self:center;margin-top:10px}
.msg{min-height:1.6em;margin:0;text-align:center;font-family:"Shippori Mincho",serif;color:var(--wine)}
.note{margin:0;text-align:center;font-size:11px;letter-spacing:.14em;color:var(--ink50)}
.lost{font-family:"Shippori Mincho",serif;font-weight:800;font-size:clamp(64px,18vw,140px);color:var(--wine);line-height:1;margin:0}
'''+S.FOOTER_CSS
def page(path,title,desc,main,current='',script=''):
    nav=''.join(f'<a href="{u}"{" aria-current=\"page\"" if u==current else ""}>{t}</a>' for u,t in [('/menu/','MENU'),('/story/','STORY'),('/visit/','VISIT')])
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{H.escape(desc)}"><meta name="theme-color" content="#EDE6D6"><link rel="icon" href="{FAV}">
{S.share_meta(title,desc,path) if path else '<meta name="robots" content="noindex">'}
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@400;600;800&family=Zen+Kaku+Gothic+New:wght@300;400&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar"><div class="bar-in"><a class="wm" href="/" aria-label="Yōkoso home">YŌKOSO</a>
  <nav class="nav" aria-label="Main">{nav}</nav>
  <a class="res" href="{S.WA}" rel="noopener" data-ev="Reserve · {H.escape(title.split(' — ')[0])} header">RESERVE</a></div></header>
<main id="main" class="pg">{main}</main>
{S.FOOTER}
<script>(function(){{{script}}})();
{S.TRACK}</script>
</body></html>'''
MAP=S.MAPS
pages={}
pages['story/index.html']=page('/story/','Story — Yōkoso, Sylhet','Yōkoso means welcome. Sushi rolled to order on the 2nd floor of Al Madani Tower, Sylhet.',f'''
  <p class="eb">STORY</p><h1>Yōkoso</h1><p class="ja">ようこそ</p><div class="rule"></div>
  <div class="prose">
    <p>Yōkoso means welcome in Japanese. It is the word we built the house around.</p>
    <p>We are on the 2nd floor of Al Madani Tower in Sylhet, rolling sushi to order — made here, eaten here, at a table that stays long after the plates are cleared.</p>
    <p>The boats became the thing people come back for. Six rolls, built to be taken apart by a table of friends. Everything else on the menu grew from the same idea: food that is better shared.</p>
  </div>
  <div class="acts"><a class="btn" href="/menu/" data-ev="Open menu · story">SEE THE MENU</a><a class="btn fill" href="{S.WA}" rel="noopener" data-ev="Reserve · story">RESERVE A TABLE</a></div>''','/story/')
pages['visit/index.html']=page('/visit/','Visit — Yōkoso, Sylhet',f'Al Madani Tower, 2nd floor, Mirboxtula, Ambarkhana, Sylhet. Open every day, 12:30 pm until 11 pm. {S.PHONE_TXT}.',f'''
  <p class="eb">VISIT</p><h1>Find us</h1><p class="ja">御案内</p><div class="rule"></div>
  <dl class="block">
    <div class="r"><dt>ADDRESS</dt><dd>{S.ADDR1}<br>{S.ADDR2}</dd></div>
    <div class="r"><dt>HOURS</dt><dd>Every day<br>12:30 pm — 11 pm</dd></div>
    <div class="r"><dt>PHONE</dt><dd><a href="tel:{S.PHONE_TEL}" data-ev="Call · visit page">{S.PHONE_TXT}</a></dd></div>
    <div class="r"><dt>PRICES</dt><dd>৳150 — 1,980 a dish</dd></div>
  </dl>
  <iframe class="map" title="Map showing Yōkoso at Al Madani Tower, Sylhet" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
    src="https://www.google.com/maps?q=Al+Madani+Tower+Mirboxtula+Sylhet&amp;output=embed"></iframe>
  <div class="acts"><a class="btn fill" href="{S.WA}" rel="noopener" data-ev="Reserve · visit page">RESERVE A TABLE</a><a class="btn" href="{MAP}" rel="noopener" data-ev="Maps · visit page">OPEN IN MAPS</a></div>''','/visit/')
FORMJS=r'''var f=document.getElementById('enq'),m=document.getElementById('msg');if(!f)return;
  f.addEventListener('submit',function(e){e.preventDefault();var bad=false;
    Array.prototype.forEach.call(f.querySelectorAll('[required]'),function(i){var ok=i.value.trim()!=='';i.setAttribute('aria-invalid',String(!ok));if(!ok)bad=true});
    if(bad){m.textContent='Please fill in the highlighted fields.';var first=f.querySelector('[aria-invalid=true]');if(first)first.focus();return}
    var d={};new FormData(f).forEach(function(v,k){d[k]=String(v).trim()});
    var dt=d.date?new Date(d.date+'T12:00').toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long',year:'numeric'}):'';
    var t='Hello Yōkoso, a private dining enquiry:\n\nName: '+d.name+'\nPhone: '+d.phone+'\nDate: '+dt+'\nGuests: '+d.guests+(d.note?'\nOccasion: '+d.note:'');
    var hook=f.getAttribute('data-hook');if(hook){try{fetch(hook,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d),keepalive:true})}catch(_){}}
    try{if(window.plausible)plausible('Private dining enquiry');if(window.gtag)gtag('event','action',{label:'Private dining enquiry'})}catch(_){}
    m.textContent='Opening WhatsApp with your enquiry — just press send.';
    location.href='https://wa.me/'''+S.PHONE_TEL.lstrip('+')+r'''?text='+encodeURIComponent(t)});
  var di=f.querySelector('[name=date]');if(di){var n=new Date();di.min=n.toISOString().slice(0,10)}'''
pages['privacy/index.html']=page('/privacy/','Privacy — Yōkoso, Sylhet','How Yōkoso handles the little information this site receives: reservation and enquiry details sent through WhatsApp, and nothing more.',f'''
  <p class="eb">PRIVACY</p><h1>Your information</h1><div class="rule"></div>
  <div class="prose">
    <p>We collect only what you send us, and use it only to answer you.</p>
    <p>A reservation request reaches us through WhatsApp, with your name, the date, time and party size, and any note you add. We use it to reply and to prepare your table, and we do not sell or share it.</p>
    <p>This site sets no cookies of its own and uses no advertising trackers. The map on the Visit page is provided by Google Maps, and the typefaces are served by Google Fonts.</p>
    <p>To see or delete anything we hold about you, call or message us on <a href="tel:{S.PHONE_TEL}">{S.PHONE_TXT}</a>, or visit us at Al Madani Tower, 2nd floor, Mirboxtula, Ambarkhana, Sylhet.</p>
  </div>''')
pages['404.html']=page('','Not found — Yōkoso, Sylhet','This page has wandered off.','''
  <p class="lost" aria-hidden="true">迷子</p><p class="eb" style="margin-top:22px">THIS PAGE HAS WANDERED OFF</p>
  <div class="acts"><a class="btn fill" href="/">RETURN HOME</a><a class="btn" href="/menu/">SEE THE MENU</a></div>''')
for p,h in pages.items():
    os.makedirs(os.path.dirname(f'{D}/{p}') or D,exist_ok=True);open(f'{D}/{p}','w').write(S.finish(h))
# sitemap and robots follow the one domain setting
urls=[('/','1.0'),('/menu/','0.9'),('/visit/','0.8'),('/story/','0.5'),('/privacy/','0.2')]
open(f'{D}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{S.SITE}{u}</loc><priority>{p}</priority></url>\n' for u,p in urls)+'</urlset>\n')
open(f'{D}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {S.SITE}/sitemap.xml\n')
print('built:',list(pages))
