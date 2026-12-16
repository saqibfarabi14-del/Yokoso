import random,math
random.seed(7)
def grains(cx,cy,r0,r1,n):
    out=[]
    for i in range(n):
        a=random.uniform(0,2*math.pi); r=random.uniform(r0,r1)
        x=cx+r*math.cos(a); y=cy+r*math.sin(a); rot=random.uniform(0,180)
        out.append(f'<ellipse class="g" style="--i:{i}" cx="{x:.1f}" cy="{y:.1f}" rx="3.1" ry="1.7" transform="rotate({rot:.0f} {x:.1f} {y:.1f})"/>')
    return "".join(out)
MAKI=f'''<svg class="food maki rise" viewBox="0 0 120 120" aria-hidden="true"><g class="spin">
<path class="d o" pathLength="1" d="M60,8 a52,52 0 1,1 -0.01,0"/>
<path class="d d2" pathLength="1" stroke-width=".8" opacity=".5" d="M60,14 a46,46 0 1,1 -0.01,0"/>
{grains(60,60,25,41,34)}
<path class="d d3 fill" pathLength="1" d="M45,49 h15 v17 h-15 z"/>
<path class="d d3" pathLength="1" d="M63,47 q13,4 11,19 q-9,-2 -11,-19 z"/>
<path class="d d3" pathLength="1" d="M50,72 h20"/></g></svg>'''
DUMP='''<svg class="food dumpling rise" viewBox="0 -16 140 136" aria-hidden="true">
<path class="wisp" d="M58,24 C52,16 64,10 58,0"/><path class="wisp w2" d="M82,22 C76,14 88,8 82,-2"/>
<g class="puff">
<path class="d o" pathLength="1" d="M18,86 C18,106 122,106 122,86 C122,58 98,36 70,34 C42,36 18,58 18,86 Z"/>
<path class="d d2" pathLength="1" d="M70,36 C60,44 44,54 34,64"/><path class="d d2" pathLength="1" d="M70,36 C64,48 56,60 48,70"/>
<path class="d d2" pathLength="1" d="M70,36 C67,50 63,64 60,76"/><path class="d d2" pathLength="1" d="M70,36 C70,52 70,66 70,80"/>
<path class="d d2" pathLength="1" d="M70,36 C73,50 77,64 80,76"/><path class="d d2" pathLength="1" d="M70,36 C76,48 84,60 92,70"/>
<path class="d d2" pathLength="1" d="M70,36 C80,44 96,54 106,64"/>
<path class="d d3 fill" pathLength="1" d="M73,33 a3,3 0 1,1 -6,0 a3,3 0 1,1 6,0"/></g>
<path class="d d3" pathLength="1" stroke-width=".8" opacity=".45" d="M30,108 Q70,116 110,108"/></svg>'''
RAMEN='''<svg class="food ramen rise" viewBox="0 -20 170 150" aria-hidden="true">
<path class="wisp" d="M60,52 C54,42 66,34 60,22"/><path class="wisp w2" d="M88,50 C82,38 94,30 88,16"/><path class="wisp w3" d="M114,52 C108,42 120,34 114,22"/>
<path class="d d2" pathLength="1" d="M40,62 L44,34 L60,36 L57,62"/>
<g class="chop"><path class="d d3" pathLength="1" stroke-width="1.8" d="M66,60 L150,4"/><path class="d d3" pathLength="1" stroke-width="1.8" d="M72,62 L156,10"/></g>
<path class="d o" pathLength="1" d="M16,62 L154,62 C154,98 122,116 85,116 C48,116 16,98 16,62 Z"/>
<path class="d d2" pathLength="1" d="M26,68 q6,-5 12,0 t12,0 t12,0 t12,0 t12,0"/>
<path class="d d2" pathLength="1" d="M34,76 q6,-5 12,0 t12,0 t12,0 t12,0"/>
<path class="d d2" pathLength="1" d="M102,64 a13,8 0 1,1 26,0 z"/>
<path class="d d3 fill" pathLength="1" d="M111,62 a4,4 0 1,1 8,0 a4,4 0 1,1 -8,0"/>
<path class="d d3" pathLength="1" d="M64,116 L68,124 L102,124 L106,116"/></svg>'''
FILL=["M15,15 h10 v10 h-10 z",
      "M13,18 h14 v4 h-14 z",
      "M14,25 q2,-11 12,-9 q-6,2 -6,9 z",
      "M15,13 q12,2 10,14 q-9,-3 -10,-14 z",
      "M17,18 a2,2 0 1,1 4,0 a2,2 0 1,1 -4,0 M22,23 a2,2 0 1,1 4,0 a2,2 0 1,1 -4,0 M14,24 a2,2 0 1,1 4,0 a2,2 0 1,1 -4,0",
      "M14,16 h12 v8 h-12 z"]
def variant(name):
    n=name.lower()
    for keys,v in [(("spicy","lava","hot","volcano","naga"),4),(("crab","spider","kani"),1),
                   (("prawn","ebi","tempura","shrimp"),2),(("dragon","avocado"),3),
                   (("salmon","alaska","sakura"),0)]:
        if any(k in n for k in keys): return v
    return 5
def mini(name,i):
    v=variant(name)
    return (f'<span class="mk" style="--i:{i}" title="{name}"><svg viewBox="0 0 40 40" aria-hidden="true"><g class="spin">'
            f'<path class="d" pathLength="1" stroke-width="1.8" d="M20,3 a17,17 0 1,1 -0.01,0"/>'
            f'<path class="rice" d="M20,7 a13,13 0 1,1 -0.01,0"/>'
            f'<path class="d fill" pathLength="1" d="{FILL[v]}"/></g></svg></span>')
FOODCSS='''
/* ── the three drawn elements ── */
.food{display:block;width:clamp(96px,22vw,120px);height:auto;overflow:visible;margin:0 0 18px;color:var(--wine)}
.food .o{stroke-width:2.8}
.food path,.food ellipse,.mk path{fill:none;stroke:currentColor;stroke-width:1.4;stroke-linecap:round;stroke-linejoin:round}
.food .fill,.mk .fill{fill:currentColor;fill-opacity:.9}
.food .g{stroke-width:1.1}
/* the wok: flames flicker, the pan lifts, four pieces fly and land */
.food .flame{fill:currentColor;fill-opacity:.45;stroke:none!important;transform-box:fill-box;transform-origin:50% 100%}
.motion .food .flame{opacity:0;transition:opacity .8s 1s}.motion .food.in .flame{opacity:1}
.food.in .flame{animation:flick 1.1s ease-in-out infinite alternate}.food.in .f2{animation-delay:.35s}.food.in .f3{animation-delay:.7s}
@keyframes flick{from{transform:scale(1.06,.8);fill-opacity:.3}to{transform:scale(.96,1.12);fill-opacity:.62}}
.toss{transform-box:fill-box;transform-origin:center}
.motion .food .toss{opacity:0;transition:opacity .6s 1.3s}.motion .food.in .toss{opacity:1}
.t1{--x:-10px;--h:-54px}.t2{--x:6px;--h:-68px}.t3{--x:14px;--h:-48px}.t4{--x:-4px;--h:-40px}
.food.in .toss{animation:toss 4.6s cubic-bezier(.3,0,.3,1) 2.2s infinite}
.food.in .t2{animation-delay:2.26s}.food.in .t3{animation-delay:2.32s}.food.in .t4{animation-delay:2.2s}
@keyframes toss{0%,12%{transform:translate(0,0) rotate(0)}40%{transform:translate(var(--x),var(--h)) rotate(170deg)}
  66%,100%{transform:translate(calc(var(--x) * 1.5),0) rotate(360deg)}}
.food.in .wokb{animation:flip 4.6s ease-in-out 2.2s infinite;transform-box:view-box;transform-origin:154px 100px}
@keyframes flip{0%,22%,100%{transform:rotate(0)}8%{transform:rotate(-6deg) translateY(-3px)}}
.motion .food .d,.motion .mk .d{stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.7s var(--e)}
.motion .food .d2{transition-delay:.35s}.motion .food .d3{transition-delay:.8s}
.motion .food.in .d,.motion .row.in .mk .d{stroke-dashoffset:0}
.motion .food .fill,.motion .mk .fill{fill-opacity:0;transition:stroke-dashoffset 1.7s var(--e),fill-opacity .9s 1.1s}
.motion .food.in .fill,.motion .row.in .mk .fill{fill-opacity:.9}
.motion .food .g{opacity:0;transform:scale(.3);transform-box:fill-box;transform-origin:center;
  transition:opacity .5s,transform .7s var(--e);transition-delay:calc(.45s + var(--i) * 20ms)}
.motion .food.in .g{opacity:1;transform:none}
.food.in .spin{animation:spin 90s linear 2.4s infinite;transform-box:fill-box;transform-origin:center}
@keyframes spin{to{transform:rotate(360deg)}}
.wisp{stroke-dasharray:.34 1;stroke-dashoffset:1;opacity:0;stroke-width:1.2}
.food.in .wisp{animation:wisp 3.8s ease-in-out 1.8s infinite}
.food.in .w2{animation-delay:3s}.food.in .w3{animation-delay:2.4s}
@keyframes wisp{0%{stroke-dashoffset:1;opacity:0;transform:translateY(5px)}25%{opacity:.8}100%{stroke-dashoffset:-.45;opacity:0;transform:translateY(-12px)}}
.food.in .puff{animation:puff 5s ease-in-out 2.2s infinite;transform-box:fill-box;transform-origin:50% 100%}
@keyframes puff{50%{transform:scale(1.025,1.045)}}
.food.in .chop{animation:chop 7s ease-in-out 2.6s infinite;transform-box:view-box;transform-origin:66px 80px}
@keyframes chop{0%,58%,100%{transform:rotate(0)}74%{transform:rotate(-8deg)}}
/* the boat as six cross-sections */
.strip{grid-column:1/-1;display:flex;gap:clamp(8px,2.4vw,14px);margin:16px 0 6px;color:var(--wine)}
.mk svg{width:clamp(36px,9.5vw,46px);height:auto;display:block;overflow:visible}
.mk .rice{stroke-width:1;stroke-dasharray:.2 2.4;opacity:.7}
.motion .mk .d{transition-delay:calc(var(--i) * 110ms)}
.motion .mk .fill{transition:stroke-dashoffset 1.7s var(--e) calc(var(--i) * 110ms),fill-opacity .8s calc(.7s + var(--i) * 110ms)}
.row.in .mk .spin{animation:spin 60s linear infinite;transform-box:fill-box;transform-origin:center}
.row.in .mk:nth-child(even) .spin{animation-direction:reverse}
@media(prefers-reduced-motion:reduce){.motion .food .d,.motion .mk .d{stroke-dashoffset:0}
  .motion .food .fill,.motion .mk .fill{fill-opacity:.82}.motion .food .g{opacity:1;transform:none}.wisp{display:none}.motion .food .flame,.motion .food .toss{opacity:1}}
'''

WOK='''<svg class="food wok rise" viewBox="0 -34 210 158" aria-hidden="true">
<path class="flame" d="M70,122 C64,112 74,106 71,96 C82,105 82,115 77,122 Z"/>
<path class="flame f2" d="M88,122 C82,110 93,103 90,92 C102,103 101,114 95,122 Z"/>
<path class="flame f3" d="M106,122 C101,113 110,107 108,98 C118,106 117,115 112,122 Z"/>
<g class="toss-grp">
<path class="toss t1 fill" d="M70,64 h9 v7 h-9 z"/>
<path class="toss t2 fill" d="M88,69 a3.5,3.5 0 1,1 7,0 a3.5,3.5 0 1,1 -7,0"/>
<path class="toss t3" d="M100,70 q6,-5 12,0"/>
<path class="toss t4 fill" d="M58,69 a2.8,2.8 0 1,1 5.6,0 a2.8,2.8 0 1,1 -5.6,0"/></g>
<g class="wokb">
<path class="d o" pathLength="1" d="M16,64 L154,64 Q85,114 16,64 Z"/>
<path class="d d2" pathLength="1" d="M28,72 Q85,98 142,72"/>
<path class="d d3 o" pathLength="1" d="M154,66 L200,54"/>
<path class="d d3" pathLength="1" d="M16,64 q-9,-1 -11,8"/></g></svg>'''

import random as _r
_r.seed(11)
_G="".join(f'<ellipse class="g" style="--i:{i}" cx="{x}" cy="{y}" rx="3" ry="1.6" transform="rotate({_r.randint(-40,40)} {x} {y})"/>'
   for i,(x,y) in enumerate([(34,84),(46,90),(60,86),(74,92),(88,87),(102,91),(114,85),(52,95),(96,95),(40,79),(110,79)]))
NIGIRI=f'''<svg class="food nigiri rise" viewBox="0 8 150 112" aria-hidden="true">
<path class="d d2" pathLength="1" d="M24,80 C24,66 42,60 75,60 C108,60 126,66 126,80 C126,94 108,99 75,99 C42,99 24,94 24,80 Z"/>
{_G}
<path class="d o fill" pathLength="1" d="M12,68 C18,46 56,36 86,38 C116,40 134,50 140,62 C124,72 94,76 70,76 C44,76 26,74 12,68 Z"/>
<path class="d fat" pathLength="1" d="M36,51 C42,58 42,66 38,73"/><path class="d fat" pathLength="1" d="M57,43 C63,53 63,63 59,75"/>
<path class="d fat" pathLength="1" d="M80,40 C86,50 86,62 82,75"/><path class="d fat" pathLength="1" d="M103,42 C109,52 109,62 105,73"/>
<path class="d fat" pathLength="1" d="M123,50 C128,56 128,62 125,67"/>
<path class="gleam" pathLength="1" d="M34,50 C56,41 90,38 124,46"/>
<path class="d d3" pathLength="1" opacity=".45" d="M36,108 Q75,114 114,108"/></svg>'''
FOODCSS+=r'''
/* nigiri: fat lines in paper across the salmon, and a slow glint of light */
.food .fat,.pair .food .fat,.phead .food .fat{stroke:var(--paper);stroke-width:2.3;opacity:.9}
.motion .food .fat{transition:stroke-dashoffset 1.2s var(--e) 1.6s}
.food .gleam{fill:none;stroke:var(--paper);stroke-width:2.2;stroke-linecap:round;stroke-dasharray:.16 1;stroke-dashoffset:.2;opacity:0}
.food.in .gleam{animation:gleam 6s ease-in-out 3.2s infinite}
@keyframes gleam{0%{stroke-dashoffset:.2;opacity:0}12%{opacity:.95}42%{stroke-dashoffset:-1;opacity:0}100%{stroke-dashoffset:-1;opacity:0}}
'''

_r.seed(5)
_FG=[]
for i in range(16):
    a=_r.uniform(0,6.283); rr=_r.uniform(0.55,0.92)
    import math as _m
    x=75+39*rr*_m.cos(a); y=50+16*rr*_m.sin(a)
    if abs(x-75)<13 and abs(y-50)<6: continue
    _FG.append(f'<ellipse class="g" style="--i:{i}" cx="{x:.1f}" cy="{y:.1f}" rx="2.6" ry="1.1" transform="rotate({_r.randint(-30,30)} {x:.1f} {y:.1f})"/>')
MAKI3D=f'''<svg class="food maki3d rise" viewBox="0 18 150 108" aria-hidden="true">
<path class="d o fill" pathLength="1" d="M30,50 A45,20 0 0,0 120,50 L120,92 A45,20 0 0,1 30,92 Z"/>
<path class="gleam" pathLength="1" d="M38,70 C46,86 60,94 76,96"/>
<path class="d o face" pathLength="1" d="M30,50 a45,20 0 1,0 90,0 a45,20 0 1,0 -90,0"/>
<path class="d d2" pathLength="1" opacity=".55" d="M36,50 a39,16 0 1,0 78,0 a39,16 0 1,0 -78,0"/>
{"".join(_FG)}
<path class="d d3 fill" pathLength="1" d="M66,46 h14 v8 h-14 z"/>
<path class="d d3" pathLength="1" d="M83,46 q9,1 7,8 q-6,-2 -7,-8 z"/>
<path class="d d3" pathLength="1" d="M58,50 a3.5,2.2 0 1,0 7,0 a3.5,2.2 0 1,0 -7,0"/>
<path class="d d3" pathLength="1" opacity=".45" d="M36,118 Q75,124 114,118"/></svg>'''
FOODCSS+='''
.food .face,.pair .food .face,.phead .food .face{fill:var(--paper)}
'''
