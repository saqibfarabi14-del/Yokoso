# One source of truth for every page: the facts, the footer, the tracking hook.
SITE  = 'https://yokosobd.com'          # the live domain; everything absolute derives from this
PHONE_TEL = '+8801841965676'
PHONE_TXT = '+880 1841 965676'
WA    = 'https://wa.me/8801841965676?text=Hello%20Y%C5%8Dkoso%2C%20I%27d%20like%20to%20reserve%20a%20table.'
HOURS_TXT = 'Every day, 12:30 pm until 11 pm'
ADDR1, ADDR2 = 'Al Madani Tower, 2nd floor', 'Mirboxtula, Ambarkhana, Sylhet'
MAPS  = 'https://www.google.com/maps/search/?api=1&query=Al+Madani+Tower+Mirboxtula+Sylhet'

FOOTER = f'''<footer class="sf">
  <p class="sf-a">YŌKOSO · AL MADANI TOWER, 2ND FLOOR</p>
  <p class="sf-a">MIRBOXTULA · AMBARKHANA · SYLHET</p>
  <p class="sf-a sf-h">EVERY DAY · 12:30 PM — 11 PM</p>
  <p class="sf-a"><a href="tel:{PHONE_TEL}" data-ev="Call · footer">{PHONE_TXT}</a></p>
  <nav class="sf-n" aria-label="Footer"><a href="/menu/">MENU</a><a href="/story/">STORY</a><a href="/visit/">VISIT</a></nav>
  <p class="sf-c">© 2026 YŌKOSO · <a href="/privacy/">PRIVACY</a></p>
</footer>'''
FOOTER_CSS = '''.sf{border-top:1px solid var(--hair);padding:30px var(--gut) calc(34px + env(safe-area-inset-bottom));text-align:center;font-size:11px;letter-spacing:.18em;color:var(--ink50);line-height:1.9}
.sf p{margin:0}.sf a{color:inherit}.sf-a{white-space:nowrap}.sf-h{margin-top:10px!important}.sf-a a{color:var(--wine);text-decoration:none;display:inline-block;padding:12px 2px;margin:-12px 0}
.sf-n{display:flex;flex-wrap:wrap;justify-content:center;gap:0 6px;margin-top:14px}
.sf-n a{text-decoration:none;padding:12px 8px;min-height:44px;display:inline-flex;align-items:center}
.sf-n a:hover,.sf-a a:hover{color:var(--wine)}
.sf-c{margin-top:8px!important;font-size:11px;letter-spacing:.16em;color:rgba(23,20,16,.5)}.sf-c a{text-decoration:none;display:inline-block;padding:12px 2px;margin:-12px 0}.sf-c a:hover{color:var(--wine)}'''

# Key actions are tagged data-ev. This forwards them to whichever analytics is installed (Plausible or GA4);
# with none installed it does nothing. Enabling analytics = pasting the provider's snippet into <head>.
TRACK = '''document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-ev]');if(!a)return;var ev=a.getAttribute('data-ev');
  try{if(window.plausible)window.plausible(ev);if(window.gtag)window.gtag('event','action',{label:ev});}catch(_){}},{capture:true});'''

import json
def restaurant_ld():
    return json.dumps({"@context":"https://schema.org","@type":"Restaurant","name":"Yōkoso","url":SITE+"/",
      "image":SITE+"/media/og-yokoso.png","logo":SITE+"/icons/icon-512.png","telephone":PHONE_TEL,
      "address":{"@type":"PostalAddress","streetAddress":"Al Madani Tower, 2nd floor, Mirboxtula, Ambarkhana","addressLocality":"Sylhet","addressRegion":"Sylhet","addressCountry":"BD"},
      "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"12:30","closes":"23:00"}],
      "servesCuisine":["Sushi","Japanese","Pan-Asian"],"priceRange":"৳150 – ৳3,695","hasMenu":SITE+"/menu/","acceptsReservations":True},ensure_ascii=False)

def share_meta(title,desc,path):
    u=SITE+path
    return f'''<link rel="canonical" href="{u}">
<meta property="og:type" content="restaurant"><meta property="og:site_name" content="Yōkoso"><meta property="og:url" content="{u}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/media/og-yokoso.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="YŌKOSO — Sushi, Pan-Asian, Sylhet">
<meta name="twitter:card" content="summary_large_image"><link rel="manifest" href="/manifest.webmanifest"><link rel="icon" type="image/png" sizes="48x48" href="/icons/favicon-48.png"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/icons/apple-touch-icon.png">'''

# ─────────────────────────────────────────────────────────────────────────────
# The reservation sheet — one component for every page. Every Reserve link still
# works as a plain WhatsApp link without JavaScript; with it, Reserve opens this.
RESV_CSS = r'''
.rv{position:fixed;inset:0;z-index:200;display:grid;align-items:end;justify-items:center;visibility:hidden;pointer-events:none}
.rv.on{visibility:visible;pointer-events:auto}
.rv-bg{position:absolute;inset:0;background:rgba(23,20,16,.34);opacity:0;transition:opacity .45s cubic-bezier(.16,1,.3,1)}
.rv.on .rv-bg{opacity:1}
.rv-p{position:relative;width:100%;max-width:560px;max-height:92svh;overflow:auto;overscroll-behavior:contain;background:#EDE6D6;color:#171410;overflow-x:hidden;
  padding:26px clamp(20px,5vw,40px) calc(26px + env(safe-area-inset-bottom));transform:translateY(104%);transition:transform .6s cubic-bezier(.16,1,.3,1);
  box-shadow:0 -18px 50px rgba(23,20,16,.12)}
.rv.on .rv-p{transform:none}
@media(min-width:700px){.rv{align-items:center}.rv-p{transform:translateY(24px);opacity:0;transition:transform .6s cubic-bezier(.16,1,.3,1),opacity .4s}.rv.on .rv-p{opacity:1}}
.rv-h{display:flex;justify-content:space-between;align-items:flex-start;gap:16px}
.rv-h h2{font-family:"Shippori Mincho","Noto Serif Bengali",serif;font-weight:600;color:#7C1D2B;font-size:clamp(26px,6vw,32px);line-height:1.1;margin:0}
.rv-h p{font-family:"Shippori Mincho",serif;font-size:12px;letter-spacing:.42em;color:#7C1D2B;margin:8px 0 0}
.rv-x{flex:none;width:44px;height:44px;margin:-8px -10px 0 0;border:0;background:none;color:#7C1D2B;font-size:22px;cursor:pointer}
.rv-f{margin:22px 0 0;border:0;padding:0;min-width:0;min-inline-size:0;max-width:100%}
.rv-l{display:block;font-family:"Zen Kaku Gothic New",sans-serif;font-size:11px;letter-spacing:.2em;color:rgba(23,20,16,.68);margin:0 0 10px}
.rv-row{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;padding:2px 28px 4px 2px;margin:0 -2px;scroll-behavior:smooth;
  -webkit-mask:linear-gradient(90deg,#000 calc(100% - 44px),transparent);mask:linear-gradient(90deg,#000 calc(100% - 44px),transparent)}.rv-row::-webkit-scrollbar{display:none}
.rv-c{flex:none;min-height:44px;min-width:44px;padding:0 14px;border:1px solid rgba(124,29,43,.3);background:none;color:#171410;border-radius:999px;
  font-family:"Shippori Mincho","Noto Serif Bengali",serif;font-size:15px;cursor:pointer;display:inline-flex;flex-direction:column;align-items:center;justify-content:center;line-height:1.15;transition:background .25s,color .25s,border-color .25s}
.rv-c small{font-family:"Zen Kaku Gothic New",sans-serif;font-size:11px;letter-spacing:.1em;color:rgba(23,20,16,.6)}
.rv-c.d{border-radius:14px;padding:6px 12px;min-width:62px}
.rv-c[aria-pressed=true]{background:#7C1D2B;border-color:#7C1D2B;color:#EDE6D6}.rv-c[aria-pressed=true] small{color:rgba(237,230,214,.8)}
.rv-c:disabled{opacity:.3;cursor:default}
.rv-st{display:flex;align-items:center;gap:18px}
.rv-st button{width:44px;height:44px;border-radius:50%;border:1px solid rgba(124,29,43,.4);background:none;color:#7C1D2B;font-size:20px;cursor:pointer}
.rv-st output{font-family:"Shippori Mincho",serif;font-size:26px;min-width:2.2ch;text-align:center;font-variant-numeric:tabular-nums}
.rv-st span{font-family:"Zen Kaku Gothic New",sans-serif;font-size:12px;color:rgba(23,20,16,.6);letter-spacing:.04em}
.rv-in{width:100%;min-height:44px;border:0;border-bottom:1px solid rgba(23,20,16,.3);background:none;border-radius:0;padding:8px 0;font-family:"Shippori Mincho",serif;font-size:17px;color:#171410}
.rv-in:focus{outline:none;border-color:#7C1D2B}.rv-in[aria-invalid=true]{border-color:#7C1D2B;background:rgba(124,29,43,.04)}
.rv-go{display:flex;width:100%;min-height:52px;align-items:center;justify-content:center;margin:26px 0 0;border:0;background:#7C1D2B;color:#EDE6D6;
  font-family:"Zen Kaku Gothic New",sans-serif;font-size:11px;letter-spacing:.26em;cursor:pointer}
.rv-go:hover{background:#651624}
.rv-n{margin:12px 0 0;text-align:center;font-family:"Zen Kaku Gothic New",sans-serif;font-size:11px;letter-spacing:.1em;color:rgba(23,20,16,.6)}
.rv-m{min-height:1.4em;margin:8px 0 0;text-align:center;font-family:"Shippori Mincho",serif;color:#7C1D2B}
.rv-stamp{position:fixed;left:50%;top:46%;width:128px;height:128px;margin:-64px 0 0 -64px;z-index:3;display:grid;place-items:center;pointer-events:none;
  background:#7C1D2B;color:#EDE6D6;border-radius:8px;box-shadow:inset 0 0 0 5px #7C1D2B,inset 0 0 0 7px rgba(237,230,214,.85),0 10px 30px rgba(60,10,20,.18);
  font-family:"Shippori Mincho",serif;font-weight:800;font-size:40px;line-height:1;opacity:0;transform:scale(1.8) rotate(-9deg)}
.rv-stamp{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px}.rv-stamp span{display:block}
.rv-stamp.on{animation:rvstamp .6s cubic-bezier(.3,.9,.3,1) forwards}
@keyframes rvstamp{0%{opacity:0;transform:scale(1.8) rotate(-9deg)}55%{opacity:1;transform:scale(.93) rotate(-4deg)}100%{opacity:.97;transform:scale(1) rotate(-4deg)}}
@media(prefers-reduced-motion:reduce){.rv-stamp.on{animation:none;opacity:.97;transform:rotate(-4deg)}}
.rv-big{margin:10px 0 0;font-family:"Shippori Mincho",serif;font-size:14px;color:rgba(23,20,16,.7)}.rv-big a{color:#7C1D2B}
@media(prefers-reduced-motion:reduce){.rv-p,.rv-bg{transition:none}}
'''
RESV_HTML = r'''<div class="rv" id="rv" role="dialog" aria-modal="true" aria-labelledby="rv-t" aria-hidden="true">
  <div class="rv-bg" data-close></div>
  <form class="rv-p" id="rv-form" novalidate>
    <div class="rv-h"><div><h2 id="rv-t">Reserve a table</h2><p lang="ja">ご予約</p></div><button class="rv-x" type="button" data-close aria-label="Close">×</button></div>
    <fieldset class="rv-f"><legend class="rv-l">DATE</legend><div class="rv-row" id="rv-d"></div></fieldset>
    <fieldset class="rv-f"><legend class="rv-l">TIME</legend><div class="rv-row" id="rv-t2"></div></fieldset>
    <fieldset class="rv-f"><legend class="rv-l">GUESTS</legend><div class="rv-st"><button type="button" id="rv-minus" aria-label="Fewer guests">−</button><output id="rv-g" aria-live="polite">2</output><button type="button" id="rv-plus" aria-label="More guests">+</button><span id="rv-gn"></span></div>
      <p class="rv-big" id="rv-big" hidden>For a party this size, please call us on <a href="tel:''' + PHONE_TEL + r'''" style="color:#7C1D2B">''' + PHONE_TXT + r'''</a> so we can plan the table.</p></fieldset>
    <fieldset class="rv-f"><legend class="rv-l">OCCASION <span style="letter-spacing:.06em">(optional)</span></legend><div class="rv-row" id="rv-o"></div></fieldset>
    <label class="rv-f" style="display:block"><span class="rv-l">NAME</span><input class="rv-in" id="rv-name" autocomplete="name" required></label>
    <label class="rv-f" style="display:block"><span class="rv-l">DIETARY NEEDS OR NOTES <span style="letter-spacing:.06em">(optional)</span></span><input class="rv-in" id="rv-note"></label>
    <button class="rv-go" type="submit">SEND REQUEST ON WHATSAPP</button>
    <p class="rv-n">Opens WhatsApp, ready to send to ''' + PHONE_TXT + r'''.</p>
    <p class="rv-n">Prefer to call? <a href="tel:''' + PHONE_TEL + r'''" style="color:#7C1D2B;text-decoration:none;display:inline-block;padding:10px 2px;margin:-10px 0" data-ev="Call · reservation sheet">''' + PHONE_TXT + r'''</a></p>
    <p class="rv-m" id="rv-m" role="status" aria-live="polite"></p>
  </form>
  <div class="rv-stamp" id="rv-stamp" aria-hidden="true" lang="ja"><span>予</span><span>約</span></div>
</div>'''
RESV_JS = r'''(function(){var rv=document.getElementById('rv');if(!rv)return;var f=document.getElementById('rv-form'),last=null,st={d:null,t:null,g:2,o:null};
function dhaka(){var p=new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Dhaka',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date()),o={};
  p.forEach(function(x){o[x.type]=x.value});return {y:+o.year,m:+o.month,d:+o.day,min:(+o.hour%24)*60+(+o.minute)}}
var now=dhaka(),DAYS=[],WD=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'],MO=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
for(var i=0;i<21;i++){var x=new Date(Date.UTC(now.y,now.m-1,now.d+i));DAYS.push({i:i,dt:x,lab:i===0?'Today':i===1?'Tomorrow':WD[x.getUTCDay()],sub:x.getUTCDate()+' '+MO[x.getUTCMonth()]})}
var SL=[];for(var m=750;m<=1350;m+=30)SL.push(m);
function tl(m){var h=Math.floor(m/60),mm=m%60,ap=h>=12?'pm':'am',hh=h%12||12;return hh+(mm?':'+String(mm).padStart(2,'0'):'')+' '+ap}
function chips(el,items,key,cls){el.innerHTML=items.map(function(it){return '<button type="button" class="rv-c '+(cls||'')+'" data-v="'+it.v+'" aria-pressed="false">'+it.h+'</button>'}).join('');
  [].forEach.call(el.children,function(b){b.onclick=function(){var v=b.getAttribute('data-v');st[key]=(key==='o'&&st.o===v)?null:(isNaN(+v)?v:+v);sync()}})}
function slots(d){return SL.filter(function(m){return d!==0||m>=now.min+60})}
function times(){var ok=slots(st.d);chips(document.getElementById('rv-t2'),ok.map(function(m){return {v:m,h:tl(m)}}),'t');
  if(st.t===null||ok.indexOf(st.t)<0)st.t=ok.length?ok[0]:null}
function reveal(){['rv-d','rv-t2'].forEach(function(id){var r=document.getElementById(id),b=r.querySelector('[aria-pressed=true]');if(b)r.scrollLeft=Math.max(0,b.offsetLeft-r.offsetLeft-24)})}
chips(document.getElementById('rv-d'),DAYS.filter(function(d){return d.i>0||slots(0).length}).map(function(d){return {v:d.i,h:d.lab+'<small>'+d.sub+'</small>'}}),'d','d');
chips(document.getElementById('rv-o'),['Birthday','Anniversary','Business','Date night'].map(function(o){return {v:o,h:o}}),'o');
function sync(){var lastD=sync._d;if(lastD!==st.d){sync._d=st.d;times()}
  [['rv-d','d'],['rv-t2','t'],['rv-o','o']].forEach(function(p){[].forEach.call(document.getElementById(p[0]).children,function(b){var v=b.getAttribute('data-v');b.setAttribute('aria-pressed',String(String(st[p[1]])===v))})});
  if(lastD!==st.d)setTimeout(reveal,0);document.getElementById('rv-g').textContent=st.g;document.getElementById('rv-gn').textContent=st.g===1?'guest':'guests';document.getElementById('rv-big').hidden=st.g<13}
document.getElementById('rv-minus').onclick=function(){st.g=Math.max(1,st.g-1);sync()};document.getElementById('rv-plus').onclick=function(){st.g=Math.min(40,st.g+1);sync()};
function open(e){if(e){e.preventDefault()}last=document.activeElement;now=dhaka();
  if(st.d===null||(st.d===0&&!slots(0).length)){st.d=slots(0).length?0:1}sync._d=null;sync();rv.classList.add('on');rv.setAttribute('aria-hidden','false');document.documentElement.style.overflow='hidden';
  setTimeout(function(){var b=rv.querySelector('#rv-d [aria-pressed=true]');if(b)b.focus({preventScroll:true});rv.querySelector('.rv-p').scrollLeft=0},80)}
function close(){rv.classList.remove('on');rv.setAttribute('aria-hidden','true');document.documentElement.style.overflow='';if(last&&last.focus)last.focus()}
[].forEach.call(rv.querySelectorAll('[data-close]'),function(b){b.onclick=close});
document.addEventListener('keydown',function(e){if(!rv.classList.contains('on'))return;if(e.key==='Escape')close();
  if(e.key==='Tab'){var fs=[].filter.call(rv.querySelectorAll('button,input,a'),function(x){return !x.disabled&&x.offsetParent!==null}),a=fs[0],z=fs[fs.length-1];
    if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}});
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-ev^="Reserve"]');if(a)open(e)},true);
f.addEventListener('submit',function(e){e.preventDefault();var n=document.getElementById('rv-name');var ok=n.value.trim()!=='';n.setAttribute('aria-invalid',String(!ok));
  var m=document.getElementById('rv-m');if(!ok){m.textContent='Please add a name for the reservation.';n.focus();return}
  if(st.t===null){m.textContent='Please choose a time.';return}
  var d=DAYS[st.d].dt,ds=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'][d.getUTCDay()]+' '+d.getUTCDate()+' '+['January','February','March','April','May','June','July','August','September','October','November','December'][d.getUTCMonth()];
  var note=document.getElementById('rv-note').value.trim();
  var t='Hello Yōkoso, I would like to reserve a table.\n\nDate: '+ds+'\nTime: '+tl(st.t)+'\nGuests: '+st.g+'\nName: '+n.value.trim()+(st.o?'\nOccasion: '+st.o:'')+(note?'\nNotes: '+note:'');
  try{if(window.plausible)plausible('Reservation request');if(window.gtag)gtag('event','action',{label:'Reservation request'})}catch(_){}
  m.textContent='Opening WhatsApp — just press send.';var u='https://wa.me/'''+PHONE_TEL.lstrip('+')+r'''?text='+encodeURIComponent(t);
  var sp=document.getElementById('rv-stamp');if(sp){sp.classList.remove('on');void sp.offsetWidth;sp.classList.add('on');setTimeout(function(){sp.classList.remove('on')},2600)}
  if(matchMedia('(pointer:fine)').matches){window.open(u,'_blank','noopener')}else{setTimeout(function(){location.href=u},matchMedia('(prefers-reduced-motion: reduce)').matches?150:720)}});
})();'''

RATES = {'USD':123,'GBP':163}   # checked 25 September 2026: USD 123 BDT, GBP 163 BDT (mid-market)

def finish(h):
    """The last step for every page: fonts, language, colour scheme, dashes, links, reservation sheet."""
    import re
    # ৳ drawn by a serif (or sans) Bengali face that matches the brand fonts, loaded as a single-glyph subset
    h=h.replace('"Shippori Mincho",serif','"Shippori Mincho","Noto Serif Bengali",serif').replace('"Zen Kaku Gothic New",sans-serif','"Zen Kaku Gothic New","Noto Sans Bengali",sans-serif')
    head='''<meta name="color-scheme" content="light only">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+Bengali:wght@400;600&family=Noto+Sans+Bengali:wght@300;400&text=%E0%A7%B3&display=swap" rel="stylesheet">'''
    h=h.replace('<meta charset="utf-8">','<meta charset="utf-8">\n'+head,1)
    h=h.replace('<style>',"<style>:root{color-scheme:light only}\n",1)
    # Japanese runs are labelled as Japanese
    h=re.sub(r'<(p|span|small|b|em)((?:(?!lang=)[^>])*)>([\u3040-\u30ff\u4e00-\u9fff・ ]+)</\1>',lambda m:f'<{m.group(1)}{m.group(2)} lang="ja">{m.group(3)}</{m.group(1)}>',h)
    h=h.replace('>推 PICKS<','><span lang="ja">推</span> PICKS<')
    # ranges take an en dash
    for a,b in [('12:30 PM — 11 PM','12:30 PM – 11 PM'),('12:30 pm — 11 pm','12:30 pm – 11 pm'),('৳150 — 1,980','৳150–1,980')]: h=h.replace(a,b)
    # WhatsApp opens beside the site on a computer
    h=re.sub(r'<a ([^>]*href="https://wa\.me[^"]*")(?![^>]*target=)',r'<a \1 target="_blank"',h)
    # the reservation sheet, on every page
    h=h.replace('</body>',f'<style>{RESV_CSS}</style>\n{RESV_HTML}\n<script>{RESV_JS}</script>\n</body>',1)
    return h

# ─────────────────────────────────────────────────────────────────────────────
# The light follows the day in Sylhet. Decided in <head>, before the first paint,
# from Sylhet time and Sylhet's sunrise/sunset by month; the homepage refines it
# with the live sunset. ?sky=evening | day | rain previews any condition.
LIGHT_HEAD = r'''<script>(function(){var R=document.documentElement,q=((location.search.match(/[?&]sky=([^&]*)/)||[])[1]||'').toLowerCase();
var o={};new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Dhaka',month:'numeric',hour:'numeric',minute:'numeric',hourCycle:'h23'}).formatToParts(new Date()).forEach(function(x){o[x.type]=x.value});
var m=+o.month,n=(+o.hour%24)*60+(+o.minute);
var SS=[1045,1065,1080,1090,1105,1120,1120,1105,1070,1050,1030,1030],SR=[390,380,355,325,305,300,310,325,335,345,360,380];
var ev=/evening|night/.test(q)?true:/day/.test(q)?false:(n>=SS[m-1]-15||n<SR[m-1]);
window.YKSKY=q;window.YKENV={ev:ev?1:0,evT:ev?1:0,rn:0,rnT:0};
window.YKLIGHT=function(e){R.setAttribute('data-light',e?'evening':'day');var t=document.querySelector('meta[name=theme-color]');if(t)t.setAttribute('content',e?'#E5D7BD':'#EDE6D6');window.YKENV.evT=e?1:0};
R.setAttribute('data-light',ev?'evening':'day');document.addEventListener('DOMContentLoaded',function(){window.YKLIGHT(R.getAttribute('data-light')==='evening')});
})();</script>'''
LIGHT_CSS = '''@view-transition{navigation:auto}
@property --yk-r{syntax:'<percentage>';inherits:false;initial-value:0%}
::view-transition-old(root){animation:yk-out .5s cubic-bezier(.4,0,.2,1) both}
::view-transition-new(root){animation:yk-ink .95s cubic-bezier(.16,1,.3,1) both;
  -webkit-mask-image:radial-gradient(circle at 50% 42%,#000 calc(var(--yk-r) - 14%),transparent var(--yk-r));mask-image:radial-gradient(circle at 50% 42%,#000 calc(var(--yk-r) - 14%),transparent var(--yk-r))}
@keyframes yk-out{to{opacity:.35;filter:blur(3px)}}
@keyframes yk-ink{from{--yk-r:0%}to{--yk-r:170%}}
@media(prefers-reduced-motion:reduce){::view-transition-old(root),::view-transition-new(root){animation:none}}
:root{--paper-rgb:237,230,214}
html[data-light=evening]{--paper:#E5D7BD;--paper2:#DCCDB1;--paper-rgb:229,215,189}
body,.bar,.bz,.fadeb,.card,.rv-p{transition:background-color 2.4s ease}
'''
_finish_base = finish
def finish(h):
    h=_finish_base(h)
    h=h.replace('<meta name="color-scheme" content="light only">','<meta name="color-scheme" content="light only">\n'+LIGHT_HEAD,1)
    h=h.replace('<style>:root{color-scheme:light only}\n','<style>:root{color-scheme:light only}\n'+LIGHT_CSS,1)
    # hard-coded paper colours follow the light too
    h=h.replace('rgba(237,230,214,','rgba(var(--paper-rgb),').replace('background:#EDE6D6;color:#171410;','background:var(--paper,#EDE6D6);color:#171410;')
    return h

# ─────────────────────────────────────────────────────────────────────────────
# Dish portraits — every chef's pick as a full-screen typographic page.
def portrait_parts():
    import json as _j,re as _r,html as _h
    menu=_j.load(open('../data/menu.json'))
    P=[]
    for s in menu:
        for d in s['dishes']:
            if d['pick'] and d['description']:
                sl=_r.sub(r'[^a-z0-9]+','-',d['name'].lower().replace('ō','o')).strip('-')
                P.append({'n':d['name'],'d':d['description'],'p':d['price'],'s':s['title'],'k':s['kana'],'sl':sl})
    css=r'''
.po{position:fixed;inset:0;z-index:150;background:var(--paper,#EDE6D6);color:var(--ink,#171410);display:grid;grid-template-rows:auto 1fr auto;overflow:hidden;
  padding:max(14px,env(safe-area-inset-top)) var(--gut,24px) max(16px,env(safe-area-inset-bottom));visibility:hidden;opacity:0;transition:opacity .5s ease,visibility 0s linear .5s}
.po.on{visibility:visible;opacity:1;transition:opacity .5s ease}
.po-wm{position:absolute;right:-.06em;bottom:-.12em;font-family:"Shippori Mincho",serif;font-weight:800;font-size:min(62vh,80vw);line-height:.9;color:#7C1D2B;opacity:.05;writing-mode:vertical-rl;pointer-events:none;white-space:nowrap}
.po-top{position:relative;display:flex;justify-content:space-between;align-items:center;gap:12px;font-size:11px;letter-spacing:.24em;color:#7C1D2B}
.po-top .po-seal{display:inline-grid;place-items:center;width:18px;height:18px;margin-right:10px;background:#7C1D2B;color:#EDE6D6;font-family:"Shippori Mincho",serif;font-weight:800;font-size:11px;letter-spacing:0;border-radius:2px;transform:rotate(-4deg);vertical-align:-5px}
.po-x{width:44px;height:44px;margin-right:-10px;border:0;background:none;color:#7C1D2B;font-size:24px;cursor:pointer}
.po-b{position:relative;align-self:center;max-width:980px;width:100%;margin:0 auto;transition:opacity .35s ease,transform .45s cubic-bezier(.16,1,.3,1)}
.po-b.out{opacity:0;transform:translateX(var(--dx,-24px))}
.po-sec{margin:0;font-size:11px;letter-spacing:.3em;color:rgba(23,20,16,.66)}.po-sec span{font-family:"Shippori Mincho",serif;color:#7C1D2B;letter-spacing:.4em;margin-right:10px;font-size:13px}
.po-n{margin:22px 0 0;font-family:"Shippori Mincho",serif;font-weight:800;color:#7C1D2B;font-size:clamp(42px,12.5vw,118px);line-height:1.02;letter-spacing:-.005em;text-wrap:balance}
.po-n .w{display:inline-block;white-space:nowrap}.po-n .c{display:inline-block;opacity:0;transform:translateY(.42em);animation:porise .8s cubic-bezier(.16,1,.3,1) forwards;animation-delay:calc(var(--i) * 26ms)}
@keyframes porise{to{opacity:1;transform:none}}
.po-l{margin:30px 0 0;padding:0;list-style:none;font-family:"Shippori Mincho",serif;font-size:clamp(17px,3.6vw,22px);line-height:1.75;color:rgba(23,20,16,.72)}
.po-l li{opacity:0;transform:translateY(8px);animation:porise .7s cubic-bezier(.16,1,.3,1) forwards;animation-delay:calc(260ms + var(--j) * 90ms)}
.po-p{margin:26px 0 0;font-family:"Shippori Mincho",serif;font-size:20px;color:#7C1D2B;opacity:0;animation:porise .7s ease forwards .7s}.po-p small{font-family:"Zen Kaku Gothic New",sans-serif;font-size:11px;letter-spacing:.16em;color:rgba(23,20,16,.6);margin-left:10px}
.po-f{position:relative;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
.po-nav{display:flex;gap:6px}.po-nav button{width:48px;height:48px;border-radius:50%;border:1px solid rgba(124,29,43,.4);background:none;color:#7C1D2B;font-size:18px;cursor:pointer}
.po-acts{display:flex;gap:10px;flex-wrap:wrap}
.po-acts a{display:inline-flex;align-items:center;min-height:48px;padding:0 18px;font-size:11px;letter-spacing:.22em;text-decoration:none;border:1px solid #7C1D2B;color:#7C1D2B}
.po-acts a.fill{background:#7C1D2B;color:#EDE6D6}
@media(prefers-reduced-motion:reduce){.po-n .c,.po-l li,.po-p{animation:none;opacity:1;transform:none}.po-b{transition:none}}
'''
    html=f'''<div class="po" id="po" role="dialog" aria-modal="true" aria-label="Chef’s pick" aria-hidden="true">
  <div class="po-wm" id="po-wm" aria-hidden="true" lang="ja"></div>
  <div class="po-top"><p style="margin:0" id="po-k"></p><button class="po-x" id="po-x" type="button" aria-label="Close">×</button></div>
  <div class="po-b" id="po-b" aria-live="polite"></div>
  <div class="po-f"><div class="po-nav"><button type="button" id="po-prev" aria-label="Previous dish">←</button><button type="button" id="po-next" aria-label="Next dish">→</button></div>
    <div class="po-acts"><a id="po-card" href="/menu/">SEE IT ON THE MENU</a><a class="fill" href="{WA}" rel="noopener" target="_blank" data-ev="Reserve · portrait">RESERVE</a></div></div>
</div>'''
    js=r'''(function(){var P=__P__,po=document.getElementById('po');if(!po)return;var b=document.getElementById('po-b'),cur=0,last=null,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
function e(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function lines(d){var p=d.replace(/\.$/,'').split(/\.\s+|,\s+|\s+and\s+/).map(function(x){return x.trim()}).filter(Boolean);
  return p.map(function(x,j){return '<li style="--j:'+j+'">'+e(x)+'</li>'}).join('')}
function draw(i){var d=P[i],k=0,pad=function(n){return String(n).padStart(2,'0')};
  document.getElementById('po-k').innerHTML='<span class="po-seal" aria-hidden="true" lang="ja">推</span>CHEF’S PICK · '+pad(i+1)+' / '+pad(P.length);
  document.getElementById('po-wm').textContent=d.k;document.getElementById('po-card').href='/menu/#dish-'+d.sl;
  var nm=d.n.split(' ').map(function(w){return '<span class="w">'+Array.from(w).map(function(c){return '<span class="c" style="--i:'+(k++)+'">'+e(c)+'</span>'}).join('')+'</span>'}).join(' ');
  b.innerHTML='<p class="po-sec"><span lang="ja">'+e(d.k)+'</span>'+e(d.s.toUpperCase())+'</p><h2 class="po-n"><span class="sr">'+e(d.n)+'</span><span aria-hidden="true">'+nm+'</span></h2>'+
    '<ul class="po-l">'+lines(d.d)+'</ul><p class="po-p">৳'+e(d.p).replace(' / ','\u2009/\u2009')+(d.p.indexOf('/')>=0?'<small>TWO PORTION SIZES</small>':'')+'</p>'}
function go(i,dir){cur=(i+P.length)%P.length;if(RM||!po.classList.contains('on')){draw(cur);return}
  b.style.setProperty('--dx',(dir>0?-24:24)+'px');b.classList.add('out');setTimeout(function(){draw(cur);b.style.setProperty('--dx',(dir>0?24:-24)+'px');void b.offsetWidth;b.classList.remove('out')},230)}
function open(i){last=document.activeElement;go(i,1);po.classList.add('on');po.setAttribute('aria-hidden','false');document.documentElement.style.overflow='hidden';setTimeout(function(){document.getElementById('po-x').focus({preventScroll:true})},60)}
function close(){po.classList.remove('on');po.setAttribute('aria-hidden','true');document.documentElement.style.overflow='';if(last&&last.focus)last.focus({preventScroll:true})}
function idx(sl){for(var i=0;i<P.length;i++)if(P[i].sl===sl)return i;return -1}
document.getElementById('po-x').onclick=close;document.getElementById('po-prev').onclick=function(){go(cur-1,-1)};document.getElementById('po-next').onclick=function(){go(cur+1,1)};
document.addEventListener('keydown',function(ev){if(!po.classList.contains('on')||document.getElementById('rv')&&document.getElementById('rv').classList.contains('on'))return;
  if(ev.key==='Escape')close();if(ev.key==='ArrowRight')go(cur+1,1);if(ev.key==='ArrowLeft')go(cur-1,-1)});
var x0=null;po.addEventListener('touchstart',function(ev){x0=ev.touches[0].clientX},{passive:true});
po.addEventListener('touchend',function(ev){if(x0===null)return;var dx=ev.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)>50)go(cur+(dx<0?1:-1),dx<0?1:-1)},{passive:true});
document.addEventListener('click',function(ev){var t=ev.target.closest&&ev.target.closest('[data-por]');if(!t)return;var i=idx(t.getAttribute('data-por'));if(i<0)return;ev.preventDefault();open(i)});
window.YKPORTRAIT=open;})();'''.replace('__P__',_j.dumps(P,ensure_ascii=False))
    return html,css,js,P


# ─────────────────────────────────────────────────────────────────────────────
# One tracking scale for the whole site. Every letter-spacing and matching indent
# snaps to the nearest of six steps, so labels, eyebrows and caps share one rhythm.
TRACK_TOKENS = ':root{--tr-1:.06em;--tr-2:.12em;--tr-3:.18em;--tr-4:.24em;--tr-5:.3em;--tr-6:.42em}\n'
_STEPS = [(1,.06),(2,.12),(3,.18),(4,.24),(5,.3),(6,.42)]
def _step(v):
    return min(_STEPS,key=lambda s:abs(s[1]-v))[0]
_finish_tokens_base = finish
def finish(h):
    import re as _re
    h=_finish_tokens_base(h)
    h=h.replace('<style>:root{color-scheme:light only}\n','<style>:root{color-scheme:light only}\n'+TRACK_TOKENS,1)
    h=_re.sub(r'(letter-spacing|text-indent):(0?\.\d+)em',lambda m:f'{m.group(1)}:var(--tr-{_step(float(m.group(2)))})',h)
    return h


# ─────────────────────────────────────────────────────────────────────────────
# Optical centring: letter-spacing adds a gap after the last letter too, so
# centred or boxed tracked text sits left. This balances it with an equal indent.
OC_JS=r"""(function(){function oc(){var a=document.body.getElementsByTagName('*');for(var i=0;i<a.length;i++){var e=a[i];
 if(e.closest('svg,script,style,.sr'))continue;var t='';for(var n=e.firstChild;n;n=n.nextSibling)if(n.nodeType===3)t+=n.nodeValue;t=t.trim();if(t.length<2)continue;
 var c=getComputedStyle(e),ls=parseFloat(c.letterSpacing)||0;if(ls<.5||parseFloat(c.textIndent))continue;
 var blk=!/^inline$/.test(c.display),boxed=c.borderTopWidth!=='0px'||c.borderBottomWidth!=='0px'||!/rgba\(0, 0, 0, 0\)|transparent/.test(c.backgroundColor),
     ctr=c.textAlign==='center'||(/flex|grid/.test(c.display)&&(c.justifyContent==='center'||/^center/.test(c.placeItems)));
 if(blk&&(ctr||boxed)){e.style.textIndent=ls+'px'}
 else{var p=e.parentElement&&getComputedStyle(e.parentElement);if(p&&(p.textAlign==='center'||(/flex/.test(p.display)&&p.justifyContent==='center')))e.style.marginRight=(parseFloat(c.marginRight)-ls)+'px'}}}
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',oc);else oc();window.YKOC=oc})();"""
_NOWEIGHT=re.compile if False else None
_finish_type_base = finish
def finish(h):
    import re as _re
    h=_finish_type_base(h)
    # mincho rules that never set a weight render at 400 (the font has no 300): say so
    def _w(m):
        sel,body=m.group(1),m.group(2)
        if 'font-weight' in body or _re.search(r'h1|h2|h3|\bb\b|strong|seal|\.pk|\.nm|\.wm|\.on|po-n|lost|\.n\b',sel): return m.group(0)
        return sel+'{'+body+';font-weight:400}'
    h=_re.sub(r'([^{}@;]+)\{([^{}]*"Shippori Mincho"[^{}]*)\}',_w,h)
    h=h.replace('</body>','<script>'+OC_JS+'</script>\n</body>',1)
    return h
