import json,re,html as H
exec(open('./food.py').read())
menu=json.load(open('../data/menu.json'))
S={s['id']:s for s in menu}
# ── shaders ──
HF=open('./frag.glsl').read()
HF=HF.replace("uniform vec4 X;","uniform vec4 X;\nuniform float P;"+'\nfloat rainH(vec2 p){\n  if(RN<0.01) return 0.0;\n  float v=0.0;\n  for(int L=0;L<2;L++){\n    float fl=float(L); float sc=5.0+fl*3.0;\n    vec2 q=p*sc+vec2(fl*7.31,fl*3.17); vec2 id=floor(q); vec2 f=fract(q)-0.5;\n    float h=hash(id+fl*11.7); float tt=T*(0.45+h*0.35)+h*13.0; float t=fract(tt); float cyc=floor(tt);\n    float on=step(hash(id+vec2(cyc*0.731+fl,cyc*0.113)),RN);\n    vec2 o=(vec2(hash(id+vec2(cyc,2.3)),hash(id+vec2(7.9,-cyc)))-0.5)*0.5;\n    float d=length(f-o); float r=t*0.42; float k=(d-r)*11.0;\n    v+=sin((d-r)*38.0)*exp(-k*k)*(1.0-t)*(1.0-t)*on*0.2;\n  }\n  return v;\n}\nvec3 gradeL(vec3 c){vec2 q=gl_FragCoord.xy/R;\n  float edge=smoothstep(0.0,0.3,q.x)*smoothstep(0.0,0.3,1.0-q.x)*smoothstep(0.0,0.35,q.y)*smoothstep(0.0,0.2,1.0-q.y);\n  vec2 l=(q-vec2(0.5,0.72))*vec2(1.6,1.2); float lamp=exp(-dot(l,l)*3.0)*edge;\n  return grade(c)+vec3(0.030,0.017,0.0)*lamp*EV;}\n',1)
HF=HF.replace('uniform float S;','uniform float S;uniform float RN;uniform float EV;\nvec3 grade(vec3 c){return c*mix(vec3(1.0),vec3(0.965,0.935,0.885),EV);}',1)
HF=HF.replace('  v+=S*sin(dm*48.0-T*5.0)*exp(-dm*3.6)*1.1;\n  return v;\n}\nvoid main','  v+=S*sin(dm*48.0-T*5.0)*exp(-dm*3.6)*1.1;\n  v+=rainH(p);\n  return v;\n}\nvoid main',1)
assert 'v+=rainH(p);' in HF and 'uniform float EV;' in HF, 'pond shader patch failed'
HF=HF.replace("  col+=(hash(gl_FragCoord.xy+fract(T))-0.5)*0.012;\n  gl_FragColor",
  "  col=mix(PAPER+w*0.022,col,1.0-smoothstep(0.0,1.0,P)*0.85);\n  col+=(hash(gl_FragCoord.xy+fract(T))-0.5)*0.012;\n  gl_FragColor",1)
assert "uniform float P;" in HF and "smoothstep(0.0,1.0,P)" in HF
HF=HF.replace('gl_FragColor=vec4(clamp(col,0.0,1.0),1.0);','col*=1.0-RN*0.02;\n  gl_FragColor=vec4(clamp(gradeL(col),0.0,1.0),1.0);',1)
assert 'gradeL(col)' in HF, 'evening grade patch failed'
# rain catches the light on the surface but does not stir the ink beneath it
HF=HF.replace('  v+=rainH(p);\n','',1)
HF=HF.replace('float sh=(hx*0.8+hy*0.6)/e*0.0035*(1.0+env*0.8);','float rx=rainH(p+vec2(e,0.0))-rainH(p-vec2(e,0.0)); float ry=rainH(p+vec2(0.0,e))-rainH(p-vec2(0.0,e));\n  float sh=((hx+rx)*0.8+(hy+ry)*0.6)/e*0.0035*(1.0+env*0.8);',1)
assert 'rainH(p);' not in HF and 'float rx=rainH' in HF, 'rain separation failed' 
src=open('shaderlib.py').read(); exec(src)             # HEAD
STEAM=HEAD+r"""
void main(){
  vec2 p=pos(); vec2 m=mous(); float dm=length(p-m);
  float t=T*0.07;
  vec2 q=p; q.x+=S*0.25*(p.x-m.x)*exp(-dm*dm*6.0);
  q.y-=t*1.8;
  float w=fbm(q*1.4+vec2(0.0,t));
  float n=fbm(vec2(q.x*2.4+w*1.6,q.y*1.3));
  float column=exp(-p.x*p.x*2.2);
  float fade=0.35+0.65*(1.0-smoothstep(-0.5,0.5,p.y));
  float dens=smoothstep(0.42,0.82,n)*column*fade;
  vec3 col=mix(PAPER,vec3(0.60,0.47,0.46),dens*0.42);
  col=mix(col,WINE,dens*dens*0.14);
  col+=(hash(gl_FragCoord.xy+fract(T))-0.5)*0.025;
  gl_FragColor=vec4(col,1.0);
}"""
BOATF=HEAD+'\nuniform vec4 X; uniform float P;\nfloat sdBox(vec2 p,vec2 b){vec2 d=abs(p)-b;return length(max(d,0.0))+min(max(d.x,d.y),0.0);}\nfloat boat(vec2 q){\n  float e=(length(q/vec2(0.34,0.075))-1.0)*0.075;\n  float hull=max(e,q.y);\n  float m1=sdBox(q-vec2(-0.12,0.11),vec2(0.0035,0.11));\n  float m2=sdBox(q-vec2(0.15,0.09),vec2(0.0035,0.09));\n  float fl=sdBox(q-vec2(-0.085,0.175),vec2(0.032,0.03));\n  float st=sdBox(q-vec2(-0.27,0.018),vec2(0.045,0.018));\n  float rl=1000.0;\n  for(int i=0;i<6;i++){float fi=float(i);rl=min(rl,length(q-vec2(-0.06+fi*0.035,0.013))-0.012);}\n  return min(min(min(hull,m1),min(m2,fl)),min(st,rl));\n}\nvoid main(){\n  vec2 p=pos(); float t=T;\n  vec2 c=vec2((X.x-0.5)*R.x/R.y,X.y-0.5);\n  float sc=min(0.78,(R.x/R.y)*1.05);\n  float bob=sin(t*0.7)*0.006; float tilt=sin(t*0.55)*0.022;\n  vec2 m=mous(); float dm=length(p-m);\n  vec2 rp=S*0.012*(p-m)/(dm+0.001)*sin(dm*70.0-t*6.0)*exp(-dm*5.0);\n  float dc=length(p-c); float rr=(1.0-P)*0.8;\n  float k=(dc-rr)*14.0; float ring=P*exp(-k*k);\n  rp+=(p-c)/(dc+0.001)*ring*0.012*sin((dc-rr)*90.0);\n  vec2 pp=p+rp;\n  float wl=c.y+(bob-0.045)*sc;\n  vec2 q=(pp-c)/sc; q.y-=bob;\n  float cs=cos(tilt); float sn=sin(tilt); q=vec2(cs*q.x-sn*q.y,sn*q.x+cs*q.y);\n  q.x+=sin(q.y*38.0+t*1.1)*0.0025;\n  float edge=(fbm(q*9.0+t*0.05)-0.5)*0.014;\n  float ink=(1.0-smoothstep(-0.004,0.006,boat(q)+edge))*smoothstep(wl-0.003,wl+0.003,pp.y);\n  float depth=max(0.0,wl-pp.y);\n  vec2 mp=vec2(pp.x,2.0*wl-pp.y);\n  mp.x+=sin(pp.y*90.0+t*2.2)*0.010*(0.3+depth*6.0)+(fbm(pp*6.0+t*0.1)-0.5)*0.02;\n  vec2 qr=(mp-c)/sc; qr.y-=bob; qr=vec2(cs*qr.x-sn*qr.y,sn*qr.x+cs*qr.y);\n  float refl=(1.0-smoothstep(-0.006,0.012,boat(qr)+edge*1.5))*step(pp.y,wl)*exp(-depth*5.0);\n  float bd=(pp.y-wl)*7.0; float band=exp(-bd*bd);\n  float lines=smoothstep(0.82,1.0,sin((pp.y-wl)*160.0+fbm(vec2(pp.x*3.0+t*0.08,pp.y*9.0))*6.0))*band*step(pp.y,wl);\n  float cloud=smoothstep(0.5,0.85,fbm(pp*2.2+vec2(t*0.03,0.0)))*band;\n  float a=clamp(ink*0.30+refl*0.16+lines*0.10+cloud*0.06,0.0,1.0);\n  vec3 col=PAPER+(noise(gl_FragCoord.xy*0.8)-0.5)*0.018;\n  col=mix(col,WINE,a);\n  col+=(hash(gl_FragCoord.xy+fract(T))-0.5)*0.012;\n  vec2 u=gl_FragCoord.xy/R;\n  col=mix(PAPER,col,smoothstep(0.0,0.14,u.y)*smoothstep(0.0,0.14,1.0-u.y));\n  gl_FragColor=vec4(col,1.0);\n}'
VS="attribute vec2 a;void main(){gl_Position=vec4(a,0.0,1.0);}"
# ── content from the menu data ──
BOATSVG=r'''<svg class="food boat rise" viewBox="0 20 240 118" aria-hidden="true">
<g class="waves"><path class="wv" d="M-80,121 q10,-3.5 20,0 t20,0 q10,-3.5 20,0 t20,0 q10,-3.5 20,0 t20,0 q10,-3.5 20,0 t20,0 q10,-3.5 20,0 t20,0 q10,-3.5 20,0 t20,0 q10,-3.5 20,0 t20,0 q10,-3.5 20,0 t20,0 q10,-3.5 20,0 t20,0 q10,-3.5 20,0 t20,0"/><path class="wv w2" d="M-80,129 q10,-2.5 20,0 t20,0 q10,-2.5 20,0 t20,0 q10,-2.5 20,0 t20,0 q10,-2.5 20,0 t20,0 q10,-2.5 20,0 t20,0 q10,-2.5 20,0 t20,0 q10,-2.5 20,0 t20,0 q10,-2.5 20,0 t20,0 q10,-2.5 20,0 t20,0 q10,-2.5 20,0 t20,0"/></g>
<g class="rock">
<path class="d d2" pathLength="1" d="M78,97 L78,38"/><path class="d d2 face" pathLength="1" d="M78,40 L102,40 L102,62 L78,62 Z"/>
<path class="d d2" pathLength="1" d="M166,97 L166,46"/>
<g class="roll" style="--i:0"><path d="M96,90 a5.5,5.5 0 1,1 -0.01,0"/><path class="fill" d="M94,95.5 h4 v4 h-4 z"/></g><g class="roll" style="--i:1"><path d="M108,90 a5.5,5.5 0 1,1 -0.01,0"/><path class="fill" d="M106,95.5 h4 v4 h-4 z"/></g><g class="roll" style="--i:2"><path d="M120,90 a5.5,5.5 0 1,1 -0.01,0"/><path class="fill" d="M118,95.5 h4 v4 h-4 z"/></g><g class="roll" style="--i:3"><path d="M132,90 a5.5,5.5 0 1,1 -0.01,0"/><path class="fill" d="M130,95.5 h4 v4 h-4 z"/></g><g class="roll" style="--i:4"><path d="M144,90 a5.5,5.5 0 1,1 -0.01,0"/><path class="fill" d="M142,95.5 h4 v4 h-4 z"/></g>
<path class="d o face" pathLength="1" d="M36,97 L204,97 C196,114 176,122 150,122 L90,122 C64,122 44,114 36,97 Z"/>
<path class="d d3" pathLength="1" d="M46,106 L194,106"/>
<path class="d d3" pathLength="1" d="M36,97 L30,82 L54,82 L58,97"/>
<path class="d d3" pathLength="1" d="M204,97 L215,79"/></g></svg>'''
def boats2():
    bs=sorted(S['platters']['sets'],key=lambda b:int(re.sub(r'[^\d]','',b['price']) or 0))
    tog=''.join(f'<button role="tab" data-b="{i}" aria-selected="{"true" if i==0 else "false"}">{H.escape(b["name"]).upper()}</button>' for i,b in enumerate(bs))
    b=bs[0]
    return (f'''<div class="bx rise" id="bx"><div class="bstage" id="bstage" aria-hidden="true"><canvas id="bt"></canvas></div>
    <div class="btog" role="tablist" aria-label="Choose a boat">{tog}</div>
    <p class="bprice"><span class="sw" id="bp" data-money>{b["price"]}</span></p>
    <p class="bmeta sw" id="bm">{H.escape(b["detail"].split(" · FROM")[0])}</p>
    <p class="brolls sw" id="br">{" ".join(f"<span class=\"rl\">{H.escape(n.strip())}{' ·' if j<len(b['contents'].split('·'))-1 else ''}</span>" for j,n in enumerate(b["contents"].split("·")))}</p>
    <a class="bmore" href="/menu/#sushi">SEE ALL THE SUSHI</a></div>''',
      json.dumps([{"p":x["price"],"m":x["detail"].split(" · FROM")[0],"c":x["contents"]} for x in bs],ensure_ascii=False))
def STRIP(c):
    return ''.join(mini(n.strip(),i) for i,n in enumerate(c.split('·')))
def boats():
    out=[]
    for b in S['platters']['sets']:
        serves=re.search(r'SERVES[^·]*',b['detail']); serves=serves.group(0).strip() if serves else ''
        out.append(f'''<div class="row rise"><b>{H.escape(b["name"])}</b><span class="pr" data-money>{b["price"]}</span>
      <small>{H.escape(b["detail"].split(" · FROM")[0])}</small>
      <em>{H.escape(b["contents"])}</em>
      </div>''')
    return "\n    ".join(out)
BCSS=r'''
/* ── the boat, afloat ── */
.bx{position:relative;z-index:2;max-width:620px;margin:10px auto 0;text-align:center}
.bstage{position:relative;width:100%;aspect-ratio:1/.58}
#bt{position:absolute;inset:0;width:100%;height:100%;display:block}
.boats .reel{position:relative;z-index:2}
.food.boat{width:min(380px,88vw);height:auto;margin:0 auto}
.food.boat path{stroke-width:1.6}.food.boat .o{stroke-width:2.6}
.food.boat .wv{stroke-width:1;opacity:.45}.food.boat .w2{opacity:.25}
.food.in .waves{animation:drift 7s linear infinite}
@keyframes drift{to{transform:translateX(40px)}}
.food.in .rock{animation:rock 6.5s ease-in-out infinite;transform-box:view-box;transform-origin:120px 92px}
@keyframes rock{0%,100%{transform:rotate(-1.3deg)}50%{transform:rotate(1.5deg) translateY(1.5px)}}
.roll{transform-box:fill-box;transform-origin:center}
.motion .food .roll{transform:scale(0);transition:transform .55s var(--e);transition-delay:calc(1.3s + var(--i) * 90ms)}
.motion .food.in .roll{transform:none}
.bx.pop .roll{animation:rp .55s var(--e) both;animation-delay:calc(var(--i) * 70ms)}
@keyframes rp{from{transform:scale(0)}}
.btog{display:flex;justify-content:center;gap:clamp(22px,6vw,44px);margin:30px 0 0}
.btog button{position:relative;background:none;border:0;cursor:pointer;font:inherit;font-size:11px;letter-spacing:.22em;color:var(--ink50);padding:14px 0;min-height:44px;transition:color .35s}
.btog button::after{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;background:var(--wine);transform:scaleX(0);transition:transform .55s var(--e)}
.btog button[aria-selected=true]{color:var(--wine)}.btog button[aria-selected=true]::after{transform:scaleX(1)}
.bprice{margin:26px 0 0;font-family:"Shippori Mincho",serif;font-size:clamp(26px,5.4vw,34px);line-height:1;color:var(--wine);font-variant-numeric:tabular-nums}
.bmeta{margin:14px 0 0;font-size:11px;letter-spacing:.22em;color:var(--ink50)}
.rl{white-space:nowrap}
.brolls{margin:18px auto 0;max-width:34ch;font-family:"Shippori Mincho",serif;font-size:15px;line-height:1.85;color:var(--ink50)}
.sw{transition:opacity .3s ease}.sw.out{opacity:0}
.bmore{display:inline-block;margin-top:30px;font-size:11px;letter-spacing:.24em;color:var(--wine);text-decoration:none;border-bottom:1px solid rgba(124,29,43,.45);padding:14px 2px 8px}
.bmore:hover{border-color:var(--wine)}
@media(prefers-reduced-motion:reduce){.motion .food .roll{transform:none}}
'''
IXCSS=r'''
/* ── the card as a contents page ── */
.sub{font-family:"Shippori Mincho",serif;font-size:clamp(17px,3.4vw,21px);color:var(--ink);max-width:30ch;margin:26px auto 0;line-height:1.55}
.pair{display:flex;justify-content:center;align-items:flex-end;gap:clamp(12px,4.5vw,64px);margin:46px 0 0}
.fi{margin:0;display:flex;flex-direction:column;align-items:center}
.pair .food{width:clamp(84px,22vw,132px);height:clamp(84px,22vw,132px);margin:0}
.pair .fi.c .food{width:clamp(104px,28vw,170px);height:clamp(104px,28vw,170px)}
.pair .food path,.pair .food ellipse{stroke-width:1.8}.pair .food .o{stroke-width:3}.pair .food .g{stroke-width:1.2}
.fi figcaption{font-family:"Shippori Mincho",serif;font-size:12px;letter-spacing:.42em;text-indent:.42em;color:var(--wine);margin-top:14px}
.ixl{max-width:760px;margin:40px auto 0;border-top:1px solid var(--hair);text-align:left}
.ix{position:relative;isolation:isolate;display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:0 clamp(14px,3vw,24px);
  padding:clamp(16px,2.6vw,22px) 0;margin:0;border-bottom:1px solid var(--hair);text-decoration:none;color:var(--ink);
  -webkit-tap-highlight-color:transparent}
.ix::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:1px;z-index:1;background:var(--wine);transform:scaleX(0);transform-origin:left;transition:transform .7s var(--e)}
.ix,.pkc{overflow:hidden}
.bl{position:absolute;left:var(--x,50%);top:var(--y,50%);width:340px;height:340px;margin:-170px 0 0 -170px;border-radius:50%;z-index:-1;pointer-events:none;
  background:radial-gradient(closest-side,rgba(124,29,43,.085),rgba(124,29,43,.03) 55%,rgba(124,29,43,0));transform:scale(.2);opacity:0;transition:transform .8s var(--e),opacity .6s ease,left .25s linear,top .25s linear}
.ix .n{font-size:11px;letter-spacing:.22em;color:var(--wine);font-variant-numeric:tabular-nums}
.ix .t{font-family:"Shippori Mincho",serif;font-size:clamp(21px,4.4vw,30px);line-height:1.15}
.tn .wd{display:inline-block;white-space:nowrap}.tn .ch{display:inline-block;transition:color .4s}
.ix .t small{display:block;font-size:11px;letter-spacing:.42em;color:var(--wine);margin-top:5px}
.ix .t{min-width:0}.ix .f{flex:none}
.ix .sig{display:block;font-style:normal;text-wrap:pretty;font-size:14px;line-height:1.5;color:var(--ink50);margin-top:8px}
.ix .f{font-size:11px;letter-spacing:.18em;color:var(--ink50);white-space:nowrap;display:flex;flex-direction:column;align-items:flex-end;gap:4px;text-align:right}
.ix .f b{font-family:"Shippori Mincho",serif;font-weight:400;font-size:15px;letter-spacing:0;color:var(--wine)}
@keyframes lift{0%,100%{transform:none}40%{transform:translateY(-.14em)}}
@keyframes restamp{0%{transform:rotate(-4deg) scale(1.45);opacity:.3}55%{transform:rotate(-4deg) scale(.92);opacity:1}100%{transform:rotate(-4deg) scale(1)}}
@media(hover:hover) and (pointer:fine){.ix:hover .bl,.pkc:hover .bl{transform:scale(1);opacity:1}.ix:hover::after,.pkc:hover::after{transform:scaleX(1)}
  .ix:hover .ch,.pkc:hover .ch{animation:lift .6s cubic-bezier(.3,.7,.3,1) calc(var(--c) * 22ms) both;color:var(--wine)}.pkc:hover .seal{animation:restamp .5s cubic-bezier(.3,.9,.3,1) .1s}}
.ix.lv .bl,.pkc.lv .bl{transform:scale(1);opacity:1}.ix.lv::after,.pkc.lv::after{transform:scaleX(1)}
.ix.lv .ch,.pkc.lv .ch{animation:lift .6s cubic-bezier(.3,.7,.3,1) calc(var(--c) * 22ms) both;color:var(--wine)}.pkc.lv .seal{animation:restamp .5s cubic-bezier(.3,.9,.3,1) .1s}
.ix:focus-visible::after,.pkc:focus-visible::after{transform:scaleX(1)}
/* three from the kitchen */
.pks{display:flex;gap:18px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;-webkit-overflow-scrolling:touch;text-align:left;
  margin:18px calc(-1 * var(--gut)) 0;padding:0 var(--gut);scroll-padding:0 var(--gut)}
.pks::-webkit-scrollbar{display:none}
.pks .pkc{flex:0 0 min(82%,340px);scroll-snap-align:start;border-top:1px solid var(--hair);border-bottom:0;padding:22px 0 20px}
.pks .pkc::after{top:-1px;bottom:auto}
.pkd{display:flex;justify-content:center;gap:8px;margin:18px 0 0}
.pkd i{display:block;width:16px;height:2px;background:rgba(124,29,43,.22);transition:width .5s var(--e),background .5s}
.pkd i.on{width:30px;background:var(--wine)}
@media(min-width:860px){.pks{display:grid;grid-template-columns:repeat(3,1fr);gap:0 34px;max-width:980px;margin:22px auto 0;padding:0;overflow:visible}
  .pks .pkc{flex:none}.pkd{display:none}}
.ix7{max-width:620px;margin:48px auto 0;font-family:"Shippori Mincho",serif;font-size:clamp(18px,3.6vw,21px);line-height:2.05;text-wrap:balance}
.ixw{white-space:nowrap}
.ix7 a{position:relative;color:var(--ink);text-decoration:none;display:inline-block;padding:2px 0}
.ix7 a::after{content:"";position:absolute;left:0;right:0;bottom:4px;height:1px;background:var(--wine);transform:scaleX(0);transform-origin:left;transition:transform .6s var(--e)}
.ix7 a:hover,.ix7 a:focus-visible{color:var(--wine)}.ix7 a:hover::after,.ix7 a:focus-visible::after,.ix7 a.lv::after{transform:scaleX(1)}
.ix7 .dt{color:var(--wine);opacity:.55}
.pkh{display:flex;align-items:center;justify-content:center;gap:12px;margin:46px 0 8px;font-size:11px;letter-spacing:.3em;color:var(--wine)}
.seal{display:inline-grid;place-items:center;width:18px;height:18px;background:var(--wine);color:var(--paper);font-family:"Shippori Mincho",serif;font-weight:800;font-size:11px;letter-spacing:0;border-radius:2px;transform:rotate(-4deg)}
.pkc{position:relative;isolation:isolate;display:block;padding:24px 0 22px;border-bottom:1px solid var(--hair);text-decoration:none;color:var(--ink)}
.pkc::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:1px;z-index:1;background:var(--wine);transform:scaleX(0);transform-origin:left;transition:transform .7s var(--e)}
.pkc .seal{position:absolute;right:0;top:26px}
.pkc b{display:block;font-family:"Shippori Mincho",serif;font-weight:600;font-size:clamp(20px,4vw,24px);line-height:1.25;padding-right:34px}
.pkc p{margin:10px 0 0;font-family:"Shippori Mincho",serif;font-size:15px;line-height:1.6;color:var(--ink50)}
.pkc .pr{display:flex;align-items:baseline;gap:10px;margin-top:12px;font-family:"Shippori Mincho",serif;font-size:17px;color:var(--wine)}
.pkc .pr small{font-family:"Zen Kaku Gothic New",sans-serif;font-size:11px;letter-spacing:.16em;color:var(--ink50)}
/* the price note, and asking the menu */
.vat{margin:16px 0 0;font-size:11px;letter-spacing:.2em;color:var(--ink50)}
.ask{max-width:560px;margin:34px auto 0;display:flex;align-items:center;gap:8px;border-bottom:1px solid rgba(124,29,43,.5)}
.ask input{flex:1;min-width:0;border:0;background:none;font-family:"Shippori Mincho",serif;font-size:17px;color:var(--ink);padding:14px 0;outline:none;min-height:48px}
.ask input::placeholder{color:rgba(23,20,16,.45)}.ask input::-webkit-search-cancel-button{display:none}
.ask button{flex:none;width:48px;height:48px;border:0;background:none;color:var(--wine);cursor:pointer;display:grid;place-items:center}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media(prefers-reduced-motion:reduce){.ix .ch,.pkc .ch,.pkc .seal{animation:none!important}}
.motion .ix.rise{transition-delay:calc(var(--i) * 70ms)}
.cta{display:inline-block;margin-top:48px;border:1px solid var(--wine);color:var(--wine);text-decoration:none;font-size:11px;letter-spacing:.26em;padding:15px 28px;transition:background .3s,color .3s}
.cta:hover{background:var(--wine);color:var(--paper)}
'''
def FIG(svg,k,c=''):
    return '<figure class="fi '+c+'">'+svg+'<figcaption>'+k+'</figcaption></figure>'
def letters(t):
    k=0;out=[]
    for w in t.split(' '):
        cs=''.join(f'<span class="ch" style="--c:{(k:=k+1)-1}">{H.escape(c)}</span>' for c in w)
        out.append(f'<span class="wd">{cs}</span>')
    return ' '.join(out)
def index():
    rows=[]
    for i,sec in enumerate(menu):
        nums=[int(x.replace(',','')) for d in sec['dishes'] for x in re.findall(r'[\d,]+',d['price'].split('/')[0])]
        lo=min(nums) if nums else 0
        sig=[d['name'] for d in sorted(sec['dishes'],key=lambda d:not d['pick'])[:2]]
        cnt=len(sec['dishes'])+len(sec['sets'])
        sigh=' '.join(f'<span class="sn">{H.escape(n)}{"\u00a0·" if j<len(sig)-1 else ""}</span>' for j,n in enumerate(sig))
        rows.append(f'''<a class="ix rise" style="--i:{i}" href="/menu/#{sec['id']}" aria-label="{H.escape(sec['title'])} — {cnt} dishes"><span class="bl" aria-hidden="true"></span><span class="n" aria-hidden="true">{i+1:02d}</span>
      <span class="t" aria-hidden="true"><span class="tn">{letters(sec['title'])}</span><small>{sec['kana']}</small><em class="sig">{sigh}</em></span>
      <span class="f" aria-hidden="true"><span class="ct">{cnt} DISHES</span></span></a>''')
    return "\n    ".join(rows)
PICKS=[('dimsum','Naga Siu Mai'),('appetizers','Crab & Cream Cheese Rangoon'),('ramen','Creamy Chicken Ramen')]
def ix7():
    parts=[]
    for i,sec in enumerate(menu):
        dot='<span class="dt" aria-hidden="true">\u00a0·</span>' if i<len(menu)-1 else ''
        parts.append(f'<span class="ixw"><a href="/menu/#{sec["id"]}" data-ev="Section · {H.escape(sec["title"])} · home">{H.escape(sec["title"])}</a>{dot}</span>')
    return ' '.join(parts)
def picks():
    out=[]
    for sid,name in PICKS:
        d=[x for x in S[sid]['dishes'] if x['name']==name][0]
        slug=re.sub(r'[^a-z0-9]+','-',name.lower().replace('ō','o')).strip('-')
        hf='<small>TWO PORTION SIZES</small>' if '/' in d['price'] else ''
        out.append(f'''<a class="pkc rise" href="/menu/#dish-{slug}" data-por="{slug}" data-ev="Pick · {H.escape(name)}"><span class="bl" aria-hidden="true"></span><span class="seal" aria-hidden="true">推</span>
      <b class="tn"><span class="sr">{H.escape(name)}</span><span aria-hidden="true">{letters(name)}</span></b><p>{H.escape(d['description'])}</p><span class="pr"><span data-money>৳{H.escape(d['price']).replace(' / ','\u2009/\u2009')}</span>{hf}</span></a>''')
    return ''.join(out)
def column(sid,n=6):
    s=S[sid]; ds=sorted(s['dishes'],key=lambda d:(not d['pick']))[:n]
    li=[]
    for d in ds:
        pr=d['price'].split('/')[-1].strip() if '/' in d['price'] else d['price']
        li.append(f'<li><span class="dn2">{H.escape(d["name"])}{" ✦" if d["pick"] else ""}</span><i class="lead"></i><span class="dp" data-money>{pr}</span></li>')
    art={'sushi':MAKI,'dimsum':DUMP,'noodles':RAMEN}.get(sid,'')
    return f'''<div class="ccol rise">{art}<h3>{H.escape(s["title"])}</h3><p class="cj">{s["kana"]}</p><ul>{"".join(li)}</ul></div>'''
PAGE=r'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Yōkoso — Sushi in Sylhet</title>
__SHARE__
<script type="application/ld+json">__LD__</script>
<meta name="description" content="Sushi rolled to order, boats built for the whole table, and a Pan-Asian kitchen behind them. Al Madani Tower, Mirboxtula, Sylhet.">
<meta name="theme-color" content="#EDE6D6">
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@400;600;800&family=Zen+Kaku+Gothic+New:wght@300;400&display=swap" rel="stylesheet">
<style>
:root{--paper:#EDE6D6;--paper2:#E4DBC8;--wine:#7C1D2B;--ink:#171410;--ink50:rgba(23,20,16,.68);--ink30:rgba(23,20,16,.61);
  --hair:rgba(23,20,16,.15);--e:cubic-bezier(.16,1,.3,1);--gut:clamp(22px,6vw,64px)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:"Zen Kaku Gothic New",sans-serif;font-weight:300;
  font-size:15px;line-height:1.8;-webkit-font-smoothing:antialiased;overflow-x:clip}
a{color:inherit}::selection{background:var(--wine);color:var(--paper)}
:focus-visible{outline:1px solid var(--wine);outline-offset:4px}
.skip{position:absolute;left:-9999px}.skip:focus{left:8px;top:8px;z-index:99;background:var(--wine);color:var(--paper);padding:8px 14px}
/* header */
.bar{position:fixed;top:0;left:0;right:0;z-index:40;transition:background .5s,border-color .5s;border-bottom:1px solid transparent}
.bar.on{background:var(--paper);border-color:var(--hair)}
.bar-in{max-width:1320px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:14px;
  padding:max(14px,env(safe-area-inset-top)) var(--gut) 14px}
.wm{display:inline-block;padding:12px 0;font-family:"Shippori Mincho",serif;font-weight:600;letter-spacing:.22em;font-size:14px;color:var(--wine);text-decoration:none;transition:opacity .45s}
.motion .bar:not(.on) .wm{opacity:0;pointer-events:none}
.nav{display:none;gap:26px;font-size:11px;letter-spacing:.2em}
.nav a{text-decoration:none;color:var(--ink50)}.nav a:hover{color:var(--wine)}
@media(min-width:900px){.nav{display:flex}}
.right{display:flex;gap:10px;align-items:center}
.cur{display:flex;border:1px solid var(--hair)}
.curl{display:flex;align-items:center;justify-content:center;gap:12px;margin:14px 0 0;font-size:11px;letter-spacing:.2em;color:var(--ink50)}
.curl .cur{border:0;gap:2px}.curl .cur button{min-width:36px;min-height:36px;border-radius:999px;font-family:"Shippori Mincho",serif;font-size:15px}
.curl .cur button[aria-pressed=true]{background:none;color:var(--wine);box-shadow:inset 0 0 0 1px rgba(124,29,43,.45)}

.cur button{background:none;border:0;font:inherit;font-size:12px;min-width:34px;min-height:34px;padding:0 8px;cursor:pointer;color:var(--ink50)}
.cur button[aria-pressed=true]{background:var(--wine);color:var(--paper)}
.res{display:inline-flex;align-items:center;min-height:40px;font-size:11px;letter-spacing:.22em;padding:0 16px;border:1px solid var(--wine);color:var(--wine);text-decoration:none;white-space:nowrap}
.res:hover{background:var(--wine);color:var(--paper)}
/* shared */
.eb{font-size:11px;letter-spacing:.36em;color:var(--wine);margin:0}
h2{font-family:"Shippori Mincho",serif;font-weight:600;color:var(--wine);font-size:clamp(30px,6vw,56px);line-height:1.1;margin:18px 0 0}
.ja{font-family:"Shippori Mincho",serif;font-size:13px;letter-spacing:.42em;color:var(--wine);margin:10px 0 0}
.rule{width:44px;height:1px;background:var(--wine);margin:24px auto 0;transform-origin:center}
.motion .rise{opacity:0;transform:translateY(16px);transition:opacity 1s var(--e),transform 1.2s var(--e)}
.motion .rise.in{opacity:1;transform:none}
.sec{position:relative;text-align:center;padding:12svh var(--gut)}
canvas.gl{position:absolute;inset:0;width:100%;height:100%;display:block;background:var(--paper)}
/* 01 · hero + 02 · surfacing */
.stage{position:relative}
.sticky{position:sticky;top:0;height:100svh;overflow:hidden}
.hero{position:absolute;inset:0;display:grid;place-items:center;text-align:center;pointer-events:none;padding:0 16px}
.kick{margin:0 0 clamp(14px,3vw,26px);font-size:11px;letter-spacing:.42em;text-indent:.42em;color:var(--wine)}
.dn{font-family:"Shippori Mincho",serif;font-weight:800;font-size:clamp(56px,18vw,220px);line-height:1;letter-spacing:.05em;margin:0;white-space:nowrap;color:var(--wine)}
.dn span{display:inline-block;will-change:transform}
.wx{position:absolute;left:0;right:0;bottom:calc(22px + env(safe-area-inset-bottom));margin:0;text-align:center;font-size:11px;letter-spacing:.24em;text-indent:.24em;color:var(--ink50);opacity:0;transition:opacity 1.4s ease;pointer-events:none;z-index:2}
.wx.on{opacity:1}.wx.on.gone{opacity:0}.wx span{color:var(--wine);letter-spacing:.18em}
.st{margin-top:clamp(16px,3vw,26px);font-size:11px;letter-spacing:.24em;text-indent:.24em;display:inline-flex;gap:10px;align-items:center;color:var(--ink50)}
.st i{width:5px;height:5px;border-radius:50%;background:var(--wine)}.st.shut i{background:var(--ink30)}
.st b{font-weight:400;color:var(--wine)}
.hmenu{display:table;margin:clamp(20px,3.4vw,30px) auto 0;pointer-events:auto;font-size:11px;letter-spacing:.28em;text-indent:.28em;
  color:var(--wine);text-decoration:none;padding:14px 0 10px;border-bottom:1px solid rgba(124,29,43,.45);transition:border-color .3s}
.hmenu:hover{border-color:var(--wine)}
.stmt{position:relative;z-index:2;min-height:115svh;display:grid;place-items:center;text-align:center;padding:10svh var(--gut) 14svh}
.big{font-family:"Shippori Mincho",serif;font-size:clamp(24px,5.4vw,50px);line-height:1.45;max-width:820px;margin:26px auto 0;color:var(--wine)}
.big .w{display:inline-block}
.motion .big .w{opacity:.1;filter:blur(3px);transition:opacity .4s linear,filter .6s linear}
.motion .big .w.in{opacity:1;filter:none}
/* 03 · the boats */
.boats{overflow:hidden}
.steam{position:relative;height:38svh;margin:0 calc(var(--gut)*-1);
  -webkit-mask-image:linear-gradient(180deg,transparent,#000 22%,#000 60%,transparent);mask-image:linear-gradient(180deg,transparent,#000 22%,#000 60%,transparent)}
.boats .head{position:relative;z-index:2}
.reel{max-width:1080px;margin:48px auto 0}.reel video{width:100%;display:block;filter:grayscale(1) contrast(1.06)}
.list{max-width:760px;margin:48px auto 0;text-align:left;border-top:1px solid var(--hair)}
.row{display:grid;grid-template-columns:1fr auto;gap:4px 18px;padding:24px 0;border-bottom:1px solid var(--hair)}
.row b{font-family:"Shippori Mincho",serif;font-weight:600;font-size:clamp(21px,4vw,27px);color:var(--ink)}
.row .pr{font-family:"Shippori Mincho",serif;font-size:clamp(19px,3.6vw,23px);color:var(--wine);font-variant-numeric:tabular-nums}
.row small{grid-column:1/-1;font-size:11px;letter-spacing:.2em;color:var(--ink50)}
.row em{grid-column:1/-1;font-style:normal;font-family:"Shippori Mincho",serif;font-size:14px;color:var(--ink50);line-height:1.7}
/* 04 · the card — paper, not night */
.card{background:var(--paper2)}
.cgrid{max-width:1080px;margin:56px auto 0;display:grid;gap:44px;text-align:left}
@media(min-width:860px){.cgrid{grid-template-columns:repeat(3,1fr)}}
.ccol h3{font-family:"Shippori Mincho",serif;font-weight:600;color:var(--wine);font-size:22px;margin:0}
.cj{font-family:"Shippori Mincho",serif;font-size:12px;letter-spacing:.4em;color:var(--wine);margin:4px 0 16px}
.ccol ul{list-style:none;margin:0;padding:0}
.ccol li{display:flex;align-items:baseline;gap:10px;padding:9px 0;font-family:"Shippori Mincho",serif;font-size:15.5px}
.dn2{flex:none;max-width:72%}
.lead{flex:1;border-bottom:1px dotted rgba(124,29,43,.5);transform-origin:left;transform:translateY(-4px)}
.motion .ccol .lead{transform:translateY(-4px) scaleX(0);transition:transform 1.1s var(--e)}
.motion .ccol.in .lead{transform:translateY(-4px) scaleX(1)}
.ccol li:nth-child(2) .lead{transition-delay:.06s}.ccol li:nth-child(3) .lead{transition-delay:.12s}
.ccol li:nth-child(4) .lead{transition-delay:.18s}.ccol li:nth-child(5) .lead{transition-delay:.24s}.ccol li:nth-child(6) .lead{transition-delay:.3s}
.dp{flex:none;color:var(--wine);font-variant-numeric:tabular-nums}
.more{display:inline-block;margin-top:52px;font-size:11px;letter-spacing:.24em;color:var(--wine);text-decoration:none;border-bottom:1px solid var(--wine);padding-bottom:6px}
/* 05 · visit */
.addr{font-family:"Shippori Mincho",serif;font-size:clamp(20px,3.8vw,28px);margin:40px 0 0;display:flex;flex-direction:column;align-items:center;gap:18px;text-align:center}
.pin{position:relative;flex:none;width:12px;height:12px;border-radius:50%;background:var(--wine)}
.pin::before,.pin::after{content:"";position:absolute;inset:0;border-radius:50%;border:1px solid var(--wine);opacity:0}
.motion .pin::before{animation:pin 4s var(--e) infinite}.motion .pin::after{animation:pin 4s var(--e) 2s infinite}
@keyframes pin{0%{transform:scale(1);opacity:.6}100%{transform:scale(6);opacity:0}}
.hours{margin:22px 0 0;color:var(--ink50);font-family:"Shippori Mincho",serif;font-size:17px;line-height:1.9}.hours span{color:var(--wine)}
.maps{display:inline-block;margin-top:34px;font-size:11px;letter-spacing:.24em;color:var(--wine);text-decoration:none;border-bottom:1px solid var(--wine);padding:14px 2px 8px}
/* 06 · close */
.close{min-height:72svh;display:grid;place-items:center;overflow:hidden}
.close .in2{position:relative;z-index:2}
.close h2 span{display:inline-block;will-change:transform}
.close .res{display:inline-block;margin-top:34px;padding:13px 26px;will-change:transform}
foot{display:block}
__FOOTER_CSS__
.tel{margin:10px 0 0}.tel a{display:inline-block;padding:10px 4px;font-family:"Shippori Mincho",serif;font-size:clamp(18px,3.4vw,22px);color:var(--wine);text-decoration:none;font-variant-numeric:tabular-nums}
.acts{display:flex;justify-content:center;gap:30px;margin:22px 0 0}.acts .maps{margin-top:0}
.close .res.fill{background:var(--wine);color:var(--paper)}.close .res.fill:hover{background:#651624}
.alt{margin:20px 0 0;font-size:11px;letter-spacing:.2em;color:var(--ink50)}.alt a{color:var(--wine);text-decoration:none;letter-spacing:.06em;display:inline-block;padding:12px 2px}
/*FOOD*/@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}
  .motion .rise,.motion .big .w{opacity:1;transform:none;filter:none}.motion .ccol .lead{transform:translateY(-4px)}}
</style></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar" id="bar"><div class="bar-in">
  <a class="wm" href="/" aria-label="Yōkoso home">YŌKOSO</a>
  <nav class="nav" aria-label="Main"><a href="/menu/">MENU</a><a href="/story/">STORY</a><a href="/visit/">VISIT</a></nav>
  <div class="right">
  <a class="res" href="https://wa.me/8801841965676?text=Hello%20Y%C5%8Dkoso%2C%20I%27d%20like%20to%20reserve%20a%20table." rel="noopener" data-ev="Reserve · header">RESERVE</a></div>
</div></header>
<main id="main">
<div class="stage">
  <div class="sticky">
    <canvas class="gl" id="g1" aria-hidden="true"></canvas>
    <div class="hero" id="hero"><div id="box1">
      <p class="kick">SUSHI · SYLHET</p>
      <h1 class="dn" id="nm" aria-label="Yōkoso"><span aria-hidden="true">Y</span><span aria-hidden="true">Ō</span><span aria-hidden="true">K</span><span aria-hidden="true">O</span><span aria-hidden="true">S</span><span aria-hidden="true">O</span></h1>
      <span class="st" id="st" role="status"><i></i><span id="stt">SUSHI · SYLHET</span></span>
      <a class="hmenu" id="hmenu" href="/menu/">SEE THE MENU</a>
    </div></div>
    <p class="wx" id="wx" aria-live="polite"></p>
  </div>
  <section class="stmt" aria-label="The house"><div>
    <p class="big" id="big">Sushi rolled to order, boats built for the whole table, and a Pan-Asian kitchen behind them.</p>
    <p class="ja">ようこそ</p>
  </div></section>
</div>
<section class="sec boats" id="boats" aria-label="The boats">
  <canvas class="gl" id="g2" aria-hidden="true"></canvas>
  <div class="head rise"><h2>The Boats</h2><p class="ja">舟盛り</p><div class="rule"></div></div>
  __BOATS__
</section>
<section class="sec card" id="card" aria-label="The card">
  <div class="rise"><h2>The Menu</h2><p class="ja">献立</p><div class="rule"></div>
  <p class="sub">From the sushi counter to the wok, and everything between.</p></div>
  <p class="pkh rise"><span class="seal" aria-hidden="true">推</span>THREE FROM THE KITCHEN</p>
  <div class="pks" id="pks" aria-label="Three dishes from the kitchen">__PICKS__</div>
  <div class="pkd" id="pkd" aria-hidden="true"><i class="on"></i><i></i><i></i></div>
  <p class="vat">ALL PRICES INCLUDE VAT &amp; SERVICE</p>
  <div class="curl"><span>SHOW PRICES IN</span><div class="cur" role="group" aria-label="Show prices in"><button data-c="BDT" aria-pressed="true">৳</button><button data-c="GBP" aria-pressed="false">£</button><button data-c="USD" aria-pressed="false">$</button></div></div>
  <nav class="ix7 rise" aria-label="The card, by section">__IX7__</nav>
  <form class="ask rise" action="/menu/" method="get" role="search"><label class="sr" for="askq">Ask the menu</label>
    <input id="askq" name="q" type="search" autocomplete="off" enterkeyhint="search" placeholder="Ask the menu — dinner for four">
    <button type="submit" aria-label="Ask" data-ev="Ask the menu · home"><svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 10h13M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.4"/></svg></button></form>
  <a class="cta" href="/menu/" data-ev="Open menu · card">SEE THE FULL MENU</a>
</section>
<section class="sec" id="visit" aria-label="Visit">
  <div class="rise"><h2>Visit</h2><p class="ja">御案内</p><div class="rule"></div>
  <p class="addr"><span class="pin" aria-hidden="true"></span><span>Al Madani Tower, 2nd floor<br>Mirboxtula, Ambarkhana, Sylhet</span></p>
  <p class="hours">Every day, 12:30 pm until 11 pm</p>
  <p class="tel"><a href="tel:+8801841965676" data-ev="Call · visit">+880 1841 965676</a></p>
  <p class="acts"><a class="maps" href="https://www.google.com/maps/search/?api=1&query=Al+Madani+Tower+Mirboxtula+Sylhet" rel="noopener" data-ev="Maps · visit">OPEN IN MAPS</a><a class="maps" href="https://wa.me/8801841965676?text=Hello%20Y%C5%8Dkoso" rel="noopener" data-ev="WhatsApp · visit">WHATSAPP</a></p></div>
</section>
<section class="sec close" id="reserve" aria-label="Reserve">
  <canvas class="gl" id="g3" aria-hidden="true"></canvas>
  <div class="in2" id="box3">
    <h2 id="cl"><span>A</span> <span>table</span> <span>is</span> <span>waiting</span></h2>
    <p class="ja">お待ちしております</p>
    <a class="res fill" id="rb" href="https://wa.me/8801841965676?text=Hello%20Y%C5%8Dkoso%2C%20I%27d%20like%20to%20reserve%20a%20table." rel="noopener" data-ev="Reserve · close">RESERVE A TABLE</a></div>
</section>
</main>
__FOOTER__
<script>
(function(){
var root=document.documentElement;root.classList.add('motion');
var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
function $(s){return document.querySelector(s)}function $$(s){return [].slice.call(document.querySelectorAll(s))}
/* reveals — visible by default; only hidden because .motion was added above */
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){
  if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
  $$('.rise').forEach(function(el){io.observe(el)});}else $$('.rise').forEach(function(el){el.classList.add('in')});
setTimeout(function(){$$('.rise').forEach(function(el){if(el.getBoundingClientRect().top<innerHeight)el.classList.add('in')})},2500);
/* the statement surfaces word by word */
var big=$('#big');big.innerHTML=big.textContent.split(' ').map(function(w){return '<span class="w">'+w+'</span>'}).join(' ');
var W=$$('#big .w');
/* ── one shader engine for every section ── */
function engine(cv,frag,o){
  var gl=null;try{gl=cv.getContext('webgl',{antialias:false,alpha:false,powerPreference:'low-power'})}catch(e){}
  if(!gl)return null;
  function sh(t,s){var x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);return gl.getShaderParameter(x,gl.COMPILE_STATUS)?x:null}
  var v=sh(gl.VERTEX_SHADER,__VS__),f=sh(gl.FRAGMENT_SHADER,frag);if(!v||!f)return null;
  var p=gl.createProgram();gl.attachShader(p,v);gl.attachShader(p,f);gl.bindAttribLocation(p,0,'a');gl.linkProgram(p);
  if(!gl.getProgramParameter(p,gl.LINK_STATUS))return null;gl.useProgram(p);
  var U={};['R','T','M','S','X','P','RN','EV'].forEach(function(n){U[n]=gl.getUniformLocation(p,n)});
  var b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);
  gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
  var E={BX:[.5,.5,.3,.1],LIFT:[],amp:0,mx:.5,my:.5,tx:.5,ty:.5,s:0,t0:performance.now(),live:false};
  E.size=function(){var sc=(o.scale||0.6)*Math.min(devicePixelRatio||1,2);
    var w=Math.max(1,Math.round(cv.clientWidth*sc)),h=Math.max(1,Math.round(cv.clientHeight*sc));
    if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;gl.viewport(0,0,w,h)}E.box()};
  E.box=function(){if(!o.box)return;E.LIFT.forEach(function(L){L.el.style.transform=''});
    var c=cv.getBoundingClientRect(),q=o.box.getBoundingClientRect();if(!c.height)return;
    E.BX=[(q.left+q.width/2-c.left)/c.width,1-(q.top+q.height/2-c.top)/c.height,q.width/2/c.width,q.height/2/c.height];
    var cx=q.left+q.width/2,cy=q.top+q.height/2;
    E.LIFT=(o.lift||[]).map(function(el){var r=el.getBoundingClientRect();
      var dx=r.left+r.width/2-cx,dy=r.top+r.height/2-cy;return{el:el,d:Math.sqrt(dx*dx+dy*dy)/c.height}});
    E.amp=o.amp?o.amp():0};
  E.pt=function(x,y){var c=cv.getBoundingClientRect();if(y<c.top||y>c.bottom)return;
    E.tx=(x-c.left)/c.width;E.ty=1-(y-c.top)/c.height;E.s=1};
  E.draw=function(now){var T=RM?3:(now-E.t0)/1000;
    E.mx+=(E.tx-E.mx)*0.06;E.my+=(E.ty-E.my)*0.06;E.s*=0.975;
    gl.uniform2f(U.R,cv.width,cv.height);gl.uniform1f(U.T,T);gl.uniform2f(U.M,E.mx,E.my);gl.uniform1f(U.S,E.s);
    if(U.X)gl.uniform4f(U.X,E.BX[0],E.BX[1],E.BX[2],E.BX[3]);if(U.P)gl.uniform1f(U.P,o.P?o.P():0);var YE=window.YKENV||{};if(U.RN)gl.uniform1f(U.RN,YE.rn||0);if(U.EV)gl.uniform1f(U.EV,YE.ev||0);
    gl.drawArrays(gl.TRIANGLES,0,3);
    if(RM||!E.LIFT.length)return;
    var ph=(T+7.2)%9,rr=ph*0.13,wid=1+ph*0.25,fade=Math.exp(-ph*0.3);
    for(var i=0;i<E.LIFT.length;i++){var L=E.LIFT[i],vv=0;
      for(var j=0;j<3;j++){var r=rr-j*0.05;if(r<0)continue;var k=(L.d-r)*9/wid;
        vv+=Math.sin((L.d-r)*70/wid)*Math.exp(-k*k)*fade*(0.9-j*0.3)}
      L.el.style.transform='translate3d(0,'+(-vv*E.amp).toFixed(2)+'px,0)'}};
  if('IntersectionObserver' in window)new IntersectionObserver(function(e){E.live=e[0].isIntersecting},{rootMargin:'80px'}).observe(o.watch||cv);
  else E.live=true;
  E.size();return E;
}
var HERO=__HF__,STEAM=__SF__,BOATF=__BF__;
var P=function(){return Math.max(0,Math.min(1,scrollY/innerHeight))};
var nm=$('#nm'),cl=$('#cl');
var engines=[
  engine($('#g1'),HERO,{box:$('#box1'),lift:$$('#nm span'),amp:function(){return (parseFloat(getComputedStyle(nm).fontSize)||60)*0.035},P:P,watch:$('.stage')}),
    engine($('#g2'),HERO,{box:$('#bstage'),scale:0.5,watch:$('#boats')}),
  engine($('#g3'),HERO,{box:$('#box3'),lift:$$('#cl span').concat([$('#rb')]),amp:function(){return (parseFloat(getComputedStyle(cl).fontSize)||40)*0.09}})
].filter(Boolean);
function pt(x,y){engines.forEach(function(E){E.pt(x,y)})}
addEventListener('pointermove',function(e){pt(e.clientX,e.clientY)},{passive:true});
addEventListener('touchstart',function(e){if(e.touches[0])pt(e.touches[0].clientX,e.touches[0].clientY)},{passive:true});
addEventListener('touchmove',function(e){if(e.touches[0])pt(e.touches[0].clientX,e.touches[0].clientY)},{passive:true});
addEventListener('resize',function(){setTimeout(function(){engines.forEach(function(E){E.size()})},60)});
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(function(){engines.forEach(function(E){E.box()})});
setTimeout(function(){engines.forEach(function(E){E.box()})},900);
var vis=true;document.addEventListener('visibilitychange',function(){vis=!document.hidden});
var hero=$('#hero'),bar=$('#bar'),hm=$('#hmenu');
(function frame(now){
  requestAnimationFrame(frame);if(!vis)return;
  var p=P();hero.style.opacity=String(Math.max(0,1-p*1.7));hm.style.pointerEvents=p>0.35?'none':'auto';bar.classList.toggle('on',scrollY>innerHeight*0.6);
  var h=innerHeight;W.forEach(function(w){if(!w.classList.contains('in')&&w.getBoundingClientRect().top<h*0.8)w.classList.add('in')});
  engines.forEach(function(E){if(E.live)E.draw(now)});
})(performance.now());
/* the film appears only if the file exists */
var fv=$('#film'),reel=$('#reel');if(fv){fv.addEventListener('loadeddata',function(){reel.style.display='';fv.play&&fv.play().catch(function(){})});
  fv.preload='metadata';fv.load();}
/* the one flourish: Sylhet time */
function sy(){var d=new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Dhaka',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date());
  return +d.find(function(x){return x.type==='hour'}).value*60+ +d.find(function(x){return x.type==='minute'}).value}
function st(){var n=sy(),t=$('#stt'),s=$('#st'),f=function(x){var h=Math.floor(x/60),m=x%60;return h?h+'H '+m+'M':m+' MIN'};
  var shut=n<750||n>=1380;s.classList.toggle('shut',shut);
  t.innerHTML=n<750?'CLOSED · OPENS IN <b>'+f(750-n)+'</b>':n<1320?'OPEN NOW · UNTIL <b>11 PM</b>':n<1380?'OPEN · CLOSES IN <b>'+f(1380-n)+'</b>':'CLOSED · OPENS AT <b>12:30 PM</b>'}
st();setInterval(st,30000);
/* currency */
var RATE={BDT:1,GBP:163,USD:123},SYM={BDT:'৳',GBP:'£',USD:'$'};
$$('[data-money]').forEach(function(el){el.setAttribute('data-o',el.textContent)});
$$('.cur button').forEach(function(b){b.addEventListener('click',function(){var c=b.getAttribute('data-c');
  $$('.cur button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});
  $$('[data-money]').forEach(function(el){var o=el.getAttribute('data-o');
    el.textContent=c==='BDT'?o:'≈ '+o.replace(/৳?([\d,]+)/g,function(m,n){var v=parseInt(n.replace(/,/g,''),10)/RATE[c];
      return SYM[c]+Math.max(1,Math.round(v))})})})});


/* the clinker boat — planks laid bottom to top, each overlapping the one below, riveted, light running along them */
(function(){var cv=$('#bt');if(!cv||!cv.getContext)return;
  var c=cv.getContext('2d'),W=0,H=0,S=0,T0=0,live=false,started=false,px=0;
  function sm(a,b,x){var t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t)}
  function ez(t){t=Math.max(0,Math.min(1,t));return 1-Math.pow(1-t,3)}
  function top(x){return .1+.05*x*x+.42*Math.pow(sm(.55,1,x),2)+.07*Math.pow(sm(.7,1,-x),2)}
  function bot(x){return -.13*Math.pow(Math.max(0,1-x*x),.55)+.30*Math.pow(sm(.6,1,x),2)}
  function band(x,u){var t=top(x),b=bot(x),m=(t+b)/2,h=(t-b)*(1-.85*sm(.86,1,x))*(1-.6*sm(.9,1,-x));return m+(u-.5)*h}
  function col(a){return 'rgba(124,29,43,'+a+')'}
  function X(x){return W/2+x*S}function Y(y){return H*.6-y*S}
  function fit(){var d=Math.min(devicePixelRatio||1,2),q=cv.getBoundingClientRect();W=q.width;H=q.height;S=Math.min(W*.44,H*.9);
    cv.width=Math.round(W*d);cv.height=Math.round(H*d);c.setTransform(d,0,0,d,0,0)}
  function hull(T){var M=11,sheen=((T*.12+px*.3)%1.6)-.3;
    for(var k=0;k<M;k++){var a=ez(T*1.4-k*.13);if(a<=0)continue;var u0=k/M-.03,u1=(k+1)/M,s,x;
      c.save();c.translate(0,(1-a)*18);c.beginPath();
      for(s=0;s<=90;s++){x=-1+2*s/90;s?c.lineTo(X(x),Y(band(x,u1))):c.moveTo(X(x),Y(band(x,u1)))}
      for(s=90;s>=0;s--){x=-1+2*s/90;c.lineTo(X(x),Y(band(x,u0)))}
      c.closePath();c.fillStyle='#EDE6D6';c.fill();
      var g=c.createLinearGradient(X(-1),0,X(1),0);
      g.addColorStop(0,col(.10+k*.012));g.addColorStop(Math.max(0,Math.min(1,sheen)),col(.02));g.addColorStop(1,col(.14+k*.012));
      c.fillStyle=g;c.globalAlpha=a;c.fill();
      c.beginPath();for(s=0;s<=90;s++){x=-1+2*s/90;s?c.lineTo(X(x),Y(band(x,u0))):c.moveTo(X(x),Y(band(x,u0)))}
      c.strokeStyle=col(.85);c.lineWidth=1.6;c.stroke();
      c.fillStyle=col(.7);for(s=2;s<60;s+=2){x=-1+2*s/60;c.beginPath();c.arc(X(x),Y(band(x,u0))-3,.9,0,6.29);c.fill()}
      c.restore();c.globalAlpha=1}
    var sa=ez(T*1.4-M*.13);c.beginPath();for(var j=0;j<=30;j++){var x3=.9+.1*j/30;j?c.lineTo(X(x3),Y(band(x3,1))):c.moveTo(X(x3),Y(band(x3,0)))}
    c.strokeStyle=col(.9*sa);c.lineWidth=4;c.stroke()}
  function draw(now){var T=RM?30:(now-T0)/1000;c.clearRect(0,0,W,H);var wl=Y(-.075);
    c.save();c.translate(0,2*wl);c.scale(1,-1);c.globalAlpha=.13;c.translate(Math.sin(T*1.3)*1.5,0);hull(T);c.restore();c.globalAlpha=1;
    c.save();c.beginPath();c.rect(0,0,W,wl);c.clip();c.translate(0,Math.sin(T*.7)*1.2);hull(T);c.restore();
    c.beginPath();c.moveTo(X(-1.25),wl);c.lineTo(X(1.25),wl);c.strokeStyle=col(.25);c.lineWidth=.7;c.stroke()}
  function loop(now){requestAnimationFrame(loop);if(!live||!started||document.hidden)return;px=Math.sin(now/3400)*.7;draw(now)}
  fit();addEventListener('resize',function(){fit();if(RM)draw(performance.now())});
  if('IntersectionObserver' in window)new IntersectionObserver(function(e){live=e[0].isIntersecting;
    if(live&&!started){started=true;T0=performance.now();if(RM)draw(T0)}},{rootMargin:'0px 0px -10% 0px'}).observe(cv);
  else{live=started=true;T0=performance.now()}
  window.__clk=function(){T0=performance.now();if(RM)draw(T0)};
  if(!RM)requestAnimationFrame(loop);
})();

/* the boat switch: price and details cross-fade, the planks are laid again */
(function(){var bx=$('#bx');if(!bx)return;var B=__BD__;
  var bp=$('#bp'),bm=$('#bm'),br=$('#br'),tabs=[].slice.call(bx.querySelectorAll('.btog button'));
  function conv(o){var b=document.querySelector('.cur button[aria-pressed=true]'),c=b?b.getAttribute('data-c'):'BDT';
    return c==='BDT'?o:'≈ '+o.replace(/৳?([\d,]+)/g,function(m,n){var v=parseInt(n.replace(/,/g,''),10)/RATE[c];
      return SYM[c]+Math.max(1,Math.round(v))})}
  tabs.forEach(function(t){t.addEventListener('click',function(){var i=+t.getAttribute('data-b'),d=B[i];
    if(t.getAttribute('aria-selected')==='true')return;
    tabs.forEach(function(x){x.setAttribute('aria-selected',String(x===t))});
    [bp,bm,br].forEach(function(e){e.classList.add('out')});
    setTimeout(function(){bp.setAttribute('data-o',d.p);bp.textContent=conv(d.p);bm.textContent=d.m;var ps=d.c.split('·');br.innerHTML=ps.map(function(n,j){return '<span class="rl">'+n.trim().replace(/&/g,'&amp;').replace(/</g,'&lt;')+(j<ps.length-1?' ·':'')+'</span>'}).join(' ');
      [bp,bm,br].forEach(function(e){e.classList.remove('out')})},300);
    if(window.__clk)window.__clk()})});
})();
})();
</script></body></html>'''
cols=''
IXCSS=IXCSS.replace('.ix .n{font-size:10px;','.ix .n{font-size:11px;').replace('.ix .f{font-size:9.5px;','.ix .f{font-size:11px;')
for _n in ('STEAM','BOATF'):
    _v=globals()[_n].replace('uniform float S;','uniform float S;uniform float RN;uniform float EV;\nvec3 grade(vec3 c){return c*mix(vec3(1.0),vec3(0.965,0.935,0.885),EV);}',1).replace('gl_FragColor=vec4(col,1.0);','gl_FragColor=vec4(grade(col),1.0);')
    assert 'grade(col)' in _v and 'uniform float EV;' in _v, _n+' patch failed'; globals()[_n]=_v
PAGE=PAGE.replace('/*FOOD*/',FOODCSS+IXCSS+BCSS)
out=(PAGE.replace('__BOATS__',boats2()[0]).replace('__BD__',boats2()[1]).replace('__COLS__',cols).replace('__PAIR__',FIG(DUMP,'点心')+FIG(NIGIRI,'握り','c')+FIG(MAKI3D,'巻き')).replace('__INDEX__',index()).replace('__PICKS__',picks()).replace('__IX7__',ix7())
     .replace('__VS__',json.dumps(VS)).replace('__HF__',json.dumps(HF)).replace('__SF__',json.dumps(STEAM)).replace('__BF__',json.dumps(BOATF)))
import sys;sys.path.insert(0,'.');import shell
out=(out.replace('__FOOTER__',shell.FOOTER).replace('__FOOTER_CSS__',shell.FOOTER_CSS).replace('__LD__',shell.restaurant_ld())
     .replace('__SHARE__',shell.share_meta('Yōkoso — Sushi in Sylhet','Sushi rolled to order, boats built for the whole table, and a Pan-Asian kitchen behind them.','/')))
out=out.replace('</script></body>',shell.TRACK+"\n(function(){function at(r,x,y){var q=r.getBoundingClientRect();r.style.setProperty('--x',(x-q.left)+'px');r.style.setProperty('--y',(y-q.top)+'px')}\ndocument.addEventListener('pointermove',function(e){var r=e.target.closest&&e.target.closest('.ix,.pkc');if(r)at(r,e.clientX,e.clientY)},{passive:true});\ndocument.addEventListener('touchstart',function(e){var t=e.touches[0],r=t&&e.target.closest&&e.target.closest('.ix,.pkc');if(!r)return;at(r,t.clientX,t.clientY);\n  r.classList.remove('lv');void r.offsetWidth;r.classList.add('lv');clearTimeout(r._t);r._t=setTimeout(function(){r.classList.remove('lv')},1100)},{passive:true})})();"+'\n</script></body>',1) if '</script></body>' in out else out.replace('</body>','<script>'+shell.TRACK+'</script></body>',1)
out=out.replace('</script></body>','(function(){var E=window.YKENV;if(!E)return;var RM=matchMedia(\'(prefers-reduced-motion: reduce)\').matches,wx=document.getElementById(\'wx\'),sky=window.YKSKY||\'\';\nfunction step(){E.rn+=(E.rnT-E.rn)*0.012;E.ev+=(E.evT-E.ev)*0.02;if(wx)wx.classList.toggle(\'gone\',scrollY>innerHeight*0.2);requestAnimationFrame(step)}step();\nvar o={};new Intl.DateTimeFormat(\'en-GB\',{timeZone:\'Asia/Dhaka\',month:\'numeric\',hour:\'numeric\',minute:\'numeric\',hourCycle:\'h23\'}).formatToParts(new Date()).forEach(function(x){o[x.type]=x.value});\nvar M=+o.month,NOW=(+o.hour%24)*60+(+o.minute);\nvar SEA=(M===12||M<=2)?[\'冬\',\'WINTER\']:M<=4?[\'春\',\'SPRING\']:M===5?[\'夏\',\'SUMMER\']:M<=9?[\'雨季\',\'MONSOON\']:[\'秋\',\'AUTUMN\'];\nfunction caption(rain,temp){if(!wx)return;var ev=document.documentElement.getAttribute(\'data-light\')===\'evening\';\n  var t=rain?[\'雨\',\'RAIN IN SYLHET\']:[SEA[0],(/^[AEIOU]/.test(SEA[1])?\'AN \':\'A \')+SEA[1]+(ev?\' EVENING\':\' DAY\')+\' IN SYLHET\'];\n  wx.innerHTML=\'<span lang="ja">\'+t[0]+\'</span> · \'+t[1]+(temp!=null?\' · \'+temp+\'°\':\'\');wx.classList.add(\'on\')}\nfunction rain(level){E.rnT=RM?0:level}\nfunction use(d){var c=d&&d.current;if(!c){caption(false,null);return}\n  var code=c.weather_code,pr=c.precipitation||0,wet=pr>0.05||(code>=51&&code<=67)||(code>=80&&code<=82)||code>=95;\n  var lvl=wet?Math.min(1,((code>=51&&code<=57)?0.3:0.45)+pr*0.2):0;\n  if(!/evening|night|day/.test(sky)&&d.daily&&d.daily.sunset){var mm=function(s){var t=s.split(\'T\')[1].split(\':\');return (+t[0])*60+(+t[1])};\n    var ss=mm(d.daily.sunset[0]),sr=mm(d.daily.sunrise[0]);window.YKLIGHT(NOW>=ss-15||NOW<sr)}\n  if(/rain/.test(sky)){wet=true;lvl=Math.max(lvl,0.7)}\n  rain(lvl);caption(wet,c.temperature_2m!=null?Math.round(c.temperature_2m):null)}\nif(/rain/.test(sky)){rain(0.7);caption(true,null)}\nvar K=\'yk_wx\',hit=null;try{hit=JSON.parse(sessionStorage.getItem(K)||\'null\')}catch(_){}\nif(hit&&Date.now()-hit.at<20*60*1000){use(hit.d);return}\nvar ctl=window.AbortController?new AbortController():null;var to=setTimeout(function(){if(ctl)ctl.abort()},6000);\nfetch(\'https://api.open-meteo.com/v1/forecast?latitude=24.8949&longitude=91.8687&current=temperature_2m,precipitation,weather_code&daily=sunrise,sunset&timezone=Asia%2FDhaka&forecast_days=1\',ctl?{signal:ctl.signal}:{})\n  .then(function(r){return r.json()}).then(function(d){clearTimeout(to);try{sessionStorage.setItem(K,JSON.stringify({at:Date.now(),d:d}))}catch(_){}use(d)})\n  .catch(function(){clearTimeout(to);if(!/rain/.test(sky))caption(false,null)});\n})();'+'\n</script></body>',1)
out=out.replace('</script></body>',"(function(){var r=document.getElementById('pks'),d=document.getElementById('pkd');if(!r||!d)return;var dots=d.children,t=0;\nfunction upd(){var c=r.querySelector('.pkc');if(!c)return;var w=c.getBoundingClientRect().width+18,i=Math.max(0,Math.min(dots.length-1,Math.round(r.scrollLeft/w)));\n  if(r.scrollLeft+r.clientWidth>=r.scrollWidth-4)i=dots.length-1;[].forEach.call(dots,function(x,j){x.classList.toggle('on',j===i)})}\nr.addEventListener('scroll',function(){if(!t){t=requestAnimationFrame(function(){upd();t=0})}},{passive:true});\ndocument.addEventListener('touchstart',function(e){var a=e.target.closest&&e.target.closest('.ix7 a');if(a){a.classList.add('lv');setTimeout(function(){a.classList.remove('lv')},900)}},{passive:true})})();"+'\n</script></body>',1)
_ph,_pc,_pj,_pp=shell.portrait_parts()
out=out.replace('</body>','<style>'+_pc+'</style>\n'+_ph+'\n<script>'+_pj+'</script>\n</body>',1)
out=shell.finish(out)
open('../dist/index.html','w').write(out)
print("kb:",len(out)//1024)
