# Shared GLSL header and helpers used by the homepage shaders.
HEAD = r"""
#ifdef GL_FRAGMENT_PRECISION_HIGH
precision highp float;
#else
precision mediump float;
#endif
uniform vec2 R; uniform float T; uniform vec2 M; uniform float S;
float hash(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float noise(vec2 p){vec2 i=floor(p);vec2 f=fract(p);vec2 u=f*f*(3.0-2.0*f);
  return mix(mix(hash(i),hash(i+vec2(1.0,0.0)),u.x),mix(hash(i+vec2(0.0,1.0)),hash(i+vec2(1.0,1.0)),u.x),u.y);}
float fbm(vec2 p){float v=0.0;float a=0.5;mat2 m=mat2(1.6,1.2,-1.2,1.6);
  for(int i=0;i<5;i++){v+=a*noise(p);p=m*p;a*=0.5;}return v;}
vec2 pos(){return (gl_FragCoord.xy-0.5*R)/R.y;}
vec2 mous(){return (M-0.5)*vec2(R.x/R.y,1.0);}
const vec3 PAPER=vec3(0.929,0.902,0.839);
const vec3 WINE=vec3(0.486,0.114,0.169);
const vec3 INK=vec3(0.090,0.078,0.063);
"""
# A · SUMI — ink blooming through paper, domain-warped
A = HEAD + r"""
void main(){
  vec2 p=pos(); vec2 m=mous(); float d=length(p-m);
  p+=S*0.16*(p-m)/(d+0.001)*exp(-d*d*7.0);
  float t=T*0.045;
  vec2 q=vec2(fbm(p*1.5+t),fbm(p*1.5+vec2(5.2,1.3)-t));
  vec2 r=vec2(fbm(p*1.5+3.0*q+vec2(1.7,9.2)+t*1.3),fbm(p*1.5+3.0*q+vec2(8.3,2.8)-t));
  float f=fbm(p*1.5+3.2*r);
  float mask=1.0-smoothstep(0.2,1.15,length(p*vec2(0.75,1.0)));
  float ink=smoothstep(0.42,0.92,f)*mask;
  vec3 col=mix(PAPER,WINE,ink*0.5);
  col=mix(col,WINE*0.72,smoothstep(0.78,0.97,f)*mask*0.35);
  col+=(hash(gl_FragCoord.xy+fract(T))-0.5)*0.03;
  gl_FragColor=vec4(col,1.0);
}"""
# B · LIQUID LACQUER — molten wine lacquer with specular bands, dark
B = HEAD + r"""
void main(){
  vec2 p=pos(); vec2 m=mous(); float d=length(p-m);
  p+=S*0.12*(p-m)/(d+0.001)*exp(-d*d*5.0);
  float t=T*0.11;
  float w=fbm(p*1.3+fbm(p*2.1+vec2(t,-t))*1.6+vec2(t*0.5,0.0));
  float s=abs(sin(w*11.0+t*1.4));
  float hi=pow(max(1.0-s,0.0),7.0);
  float lo=pow(max(1.0-abs(sin(w*5.5-t)),0.0),3.0);
  vec3 base=vec3(0.055,0.035,0.035);
  vec3 lac=mix(vec3(0.20,0.035,0.06),vec3(0.62,0.20,0.26),w);
  vec3 col=base+lac*smoothstep(0.25,0.85,w)*0.9;
  col+=vec3(0.98,0.88,0.84)*hi*0.5+vec3(0.55,0.18,0.24)*lo*0.25;
  col*=1.0-smoothstep(0.5,1.25,length(p*vec2(0.8,1.0)))*0.55;
  col+=(hash(gl_FragCoord.xy+fract(T))-0.5)*0.025;
  gl_FragColor=vec4(col,1.0);
}"""
# C · SILK — a slow mesh gradient with film grain, light
C = HEAD + r"""
vec3 blob(vec2 uv,vec2 c,vec3 k,float r,inout float wsum){
  float w=exp(-dot(uv-c,uv-c)/r); wsum+=w; return k*w;}
void main(){
  vec2 uv=gl_FragCoord.xy/R; uv.x*=R.x/R.y; float ar=R.x/R.y;
  vec2 m=vec2(M.x*ar,M.y); float d=length(uv-m);
  float t=T*0.07;
  uv+=vec2(fbm(uv*1.8+t),fbm(uv*1.8-t+3.1))*0.18-0.09;
  uv+=S*0.08*(uv-m)/(d+0.001)*exp(-d*d*8.0);
  float ws=0.0; vec3 acc=vec3(0.0);
  acc+=blob(uv,vec2(ar*(0.12+0.08*sin(t*1.3)),0.14+0.07*cos(t)),WINE,0.10,ws);
  acc+=blob(uv,vec2(ar*(0.92+0.05*cos(t*0.9)),0.88+0.06*sin(t*1.1)),vec3(0.69,0.38,0.43),0.12,ws);
  acc+=blob(uv,vec2(ar*(0.78+0.06*sin(t*0.7)),0.18+0.05*cos(t*1.4)),vec3(0.87,0.76,0.72),0.14,ws);
  acc+=blob(uv,vec2(ar*(0.2+0.05*cos(t*1.2)),0.86),vec3(0.90,0.83,0.74),0.14,ws);
  acc+=blob(uv,vec2(ar*0.5,0.5),PAPER,0.09,ws);
  vec3 col=mix(PAPER,acc/max(ws,0.0001),smoothstep(0.0,0.35,ws));
  col+=(hash(gl_FragCoord.xy+fract(T*0.7))-0.5)*0.065;
  gl_FragColor=vec4(col,1.0);
}"""
# D · HALFTONE — a printed dot field breathing like a tide, clear around the name
D = HEAD + r"""
void main(){
  float cell=max(7.0,R.y/70.0);
  vec2 id=floor(gl_FragCoord.xy/cell);
  vec2 lc=fract(gl_FragCoord.xy/cell)-0.5;
  vec2 c=(id+0.5)*cell;
  vec2 p=(c-0.5*R)/R.y; vec2 m=mous(); float d=length(p-m);
  float t=T*0.12;
  float v=fbm(p*2.2+vec2(t,t*0.6));
  v+=0.18*sin(p.y*9.0-T*0.9+fbm(p*3.0)*4.0);
  v+=S*0.45*exp(-d*3.5)*(0.5+0.5*sin(d*28.0-T*4.0));
  float clear=smoothstep(0.16,0.6,length(p*vec2(0.62,1.55)));
  float r=clamp((smoothstep(0.38,0.9,v))*0.5*clear,0.0,0.5);
  float dt=1.0-smoothstep(r-0.06,r,length(lc));
  dt*=step(0.05,r);
  vec3 col=mix(PAPER,WINE,dt*0.92);
  gl_FragColor=vec4(col,1.0);
}"""
