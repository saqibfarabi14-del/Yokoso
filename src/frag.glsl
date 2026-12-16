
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
uniform vec4 X;

float sumi(vec2 p,float t){
  vec2 q=vec2(fbm(p*1.25+t),fbm(p*1.25+vec2(5.2,1.3)-t));
  vec2 r=vec2(fbm(p*1.25+3.0*q+vec2(1.7,9.2)+t*1.3),fbm(p*1.25+3.0*q+vec2(8.3,2.8)-t));
  return fbm(p*1.25+3.4*r);
}
float ring(vec2 p){float e=length(p*vec2(0.6,1.45));
  return smoothstep(0.16,0.44,e)*(1.0-smoothstep(0.75,1.6,e));}

float washi(vec2 p){
  vec2 a=vec2(p.x*0.8+p.y*0.6,-p.x*0.6+p.y*0.8);
  vec2 b=vec2(p.x*0.8-p.y*0.6,p.x*0.6+p.y*0.8);
  return (noise(a*vec2(380.0,26.0))+noise(b*vec2(300.0,22.0)))*0.5+fbm(p*5.0)*0.4-0.7;
}
float clearBox(){
  vec2 s=gl_FragCoord.xy/R;
  vec2 dd=abs(s-X.xy)/max(X.zw,vec2(0.01));
  return 1.0-(1.0-smoothstep(0.92,1.35,dd.x))*(1.0-smoothstep(0.85,1.6,dd.y));
}
vec2 nameC(){return vec2((X.x-0.5)*R.x/R.y,X.y-0.5);}
float pond(vec2 p,float drop,float amb){
  float d=length(p-nameC());
  float v=sin(d*36.0-T*1.1)*exp(-d*1.7)*0.32*amb;
  if(drop>0.5){
    float ph=mod(T,9.0); float rr=ph*0.13; float k=(d-rr)*9.0;
    v+=sin((d-rr)*70.0)*exp(-k*k)*exp(-ph*0.32)*0.9;
  }
  vec2 m=mous(); float dm=length(p-m);
  v+=S*sin(dm*48.0-T*5.0)*exp(-dm*3.6)*1.1;
  return v;
}
vec3 inkOn(vec3 col,float f,float msk,float wash){
  float a=smoothstep(0.44,0.6,f)*msk;
  float depth=smoothstep(0.55,0.9,f);
  float edge=(smoothstep(0.44,0.49,f)-smoothstep(0.49,0.57,f))*msk;
  col=mix(col,vec3(0.86,0.70,0.69),a*wash);
  col=mix(col,WINE,a*depth*0.8);
  col=mix(col,vec3(0.36,0.06,0.11),edge*0.45);
  return col;
}

float pondR(vec2 p,float ph){
  vec2 c=nameC(); float d=length(p-c);
  float calm=smoothstep(0.0,2.5,ph)*(1.0-smoothstep(7.4,9.0,ph));
  float v=sin(d*36.0-T*1.1)*exp(-d*1.7)*0.2*calm;
  float rr=ph*0.13; float wid=1.0+ph*0.25; float fade=exp(-ph*0.3);
  for(int i=0;i<3;i++){float fi=float(i);
    float r=rr-fi*0.05; float k=(d-r)*9.0/wid;
    v+=sin((d-r)*70.0/wid)*exp(-k*k)*fade*(0.9-fi*0.3)*step(0.0,r);}
  vec2 m=mous(); float dm=length(p-m);
  v+=S*sin(dm*48.0-T*5.0)*exp(-dm*3.6)*1.1;
  return v;
}
void main(){
  vec2 p=pos(); float e=1.2/R.y;
  float ph=mod(T+7.2,9.0);
  float hx=pondR(p+vec2(e,0.0),ph)-pondR(p-vec2(e,0.0),ph);
  float hy=pondR(p+vec2(0.0,e),ph)-pondR(p-vec2(0.0,e),ph);
  vec2 g=vec2(hx,hy)/e;
  vec2 c=nameC(); float d=length(p-c);
  float k=(d-ph*0.13)*6.0; float env=exp(-k*k)*exp(-ph*0.3);
  vec2 dir=(p-c)/(d+0.001);
  float sh=(hx*0.8+hy*0.6)/e*0.0035*(1.0+env*0.8);
  float w=washi(p);
  float f=sumi(p*0.9+g*0.007-dir*env*0.035,T*0.04);
  float msk=clearBox()*(1.0-0.35*smoothstep(0.55,1.15,length(p)));
  vec3 col=PAPER+w*0.022;
  col=inkOn(col,f,msk,0.35);
  col+=vec3(sh)*0.5+vec3(1.0,0.98,0.95)*pow(max(sh,0.0),2.0)*0.6;
  col+=(hash(gl_FragCoord.xy+fract(T))-0.5)*0.012;
  gl_FragColor=vec4(clamp(col,0.0,1.0),1.0);
}