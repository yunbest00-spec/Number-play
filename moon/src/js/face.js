// Living faces. The face is one picture on the head; lids, gaze, brows and mouth move inside the shader, the eyeballs are drawn there too.
import*as T from'three';
const GL=`uniform vec4 uFa,uFb,uBox,uEy;uniform vec2 uMo;uniform float uLu[5],uLl[5];uniform vec3 uIr,uGw,uSc;float fEye=0.,fHl=0.;
float pol(float p[5],float x){return(((p[0]*x+p[1])*x+p[2])*x+p[3])*x+p[4];}
vec3 facePic(vec2 uv){vec2 h=vec2(mix(uBox.x,uBox.y,uv.x),mix(uBox.w,uBox.z,uv.y)),q=h;float X=abs(h.x),A=X-uEy.x;
 float lm=1.-smoothstep(.46,.60,X),bs=(uFb.y*.050+uFb.z*.050*(1.-X/.30))*lm,b0=uEy.w-.045,b1=uEy.w+.048,cr=uEy.y+.108,tp=uEy.w+.27;bs=max(bs,-(b0-cr)*.72);
 if(h.y>cr&&h.y<tp)q.y=h.y<b0+bs?cr+(h.y-cr)*(b0-cr)/(b0+bs-cr):h.y<b1+bs?h.y-bs:b1+(h.y-b1-bs)*(tp-b1)/(tp-b1-bs);
 float we=1.-smoothstep(.13,.25,length(vec2(A,(h.y-uEy.y)*1.3)));q.y=mix(q.y,uEy.y+(q.y-uEy.y)/(1.+uFb.w*.24),we);
 float Ac=clamp(A,-.140,.132),k=1.+uFb.w*.24,up=uEy.y+pol(uLu,Ac)*k,lo=uEy.y+pol(uLl,Ac)*k,op=max(up-lo,0.),e=up-uFa.x*op*.97;
 if(uFa.x>.002&&op>.003&&h.y>e&&h.y<up+.060){float d=h.y-e,t=up+.060-e;q.y=up+(d<.026?d:.026+(d-.026)*.034/(t-.026));}
 float mx=h.x/uMo.y,g=sqrt(max(0.,1.-mx*mx)),sm=uFb.x,wm=(1.-smoothstep(.9,1.7,abs(mx)))*smoothstep(-.21,-.05,h.y-uMo.x)*(1.-smoothstep(.05,.17,h.y-uMo.x)),se=sm*.050*(mx*mx-.12);
 q.y-=wm*se;q.x=mix(q.x,q.x/(1.+sm*.15),wm);float dy=h.y-uMo.x-se,D=.17*uFa.w*(1.-.25*max(0.,sm)),u=.20*D*g,d=.80*D*g,in_=0.;
 if(uFa.w>.01&&abs(mx)<1.2){if(dy>u)q.y-=u*(1.-smoothstep(0.,.11,dy-u));else if(dy<-d)q.y+=d*(1.-smoothstep(.02,.24,-dy-d));else in_=smoothstep(0.,.005,min(u-dy,dy+d));}
 vec2 uq=vec2((q.x-uBox.x)/(uBox.y-uBox.x),(uBox.w-q.y)/(uBox.w-uBox.z));vec4 t=textureGrad(map,uq,dFdx(uv),dFdy(uv));vec3 c=t.rgb;
 if(in_>0.){float a=u-dy,b=dy+d,w=D*g;vec3 m=vec3(.022,.004,.005);m=mix(m,vec3(.24,.040,.042),(1.-smoothstep(.012,.050,b))*(1.-smoothstep(.45,.85,abs(mx)))*smoothstep(.035,.08,w));m=mix(m,vec3(.43,.385,.34),smoothstep(.0,.006,a)*(1.-smoothstep(.020,.027,a))*smoothstep(.015,.045,w));c=mix(c,m*(.55+.45*smoothstep(0.,.02,a)),in_);}
 if(t.a<.996&&in_<.5){vec2 p=(h-vec2(sign(h.x)*uEy.x,uEy.y)-uFa.yz)/uEy.z;float r=length(p),an=atan(p.y,p.x),aa=fwidth(r)*1.2+.015;
  vec3 w=uSc*(1.-.22*smoothstep(1.,2.1,abs(p.x))),i=uIr*(.30+1.25*pow(clamp(.52-.50*p.y,0.,1.),1.5))*(1.+.12*sin(an*31.+3.*sin(an*7.)));
  i+=uGw*exp(-pow((r-.64)/.21,2.))*clamp(.15-p.y,0.,1.)*.75;i*=1.-.82*smoothstep(.78,.98,r);i=mix(i,vec3(.0035,.003,.0035),1.-smoothstep(.40-aa,.40+aa,r));
  w=mix(w,i,1.-smoothstep(1.-aa,1.+aa,r));w*=mix(.42,1.,smoothstep(-.004,.052,e-h.y));
  float hl=1.-smoothstep(.13-aa,.13+aa,length((p-vec2(-.26,.27))*vec2(1.,.86))),h2=(1.-smoothstep(.055-aa,.055+aa,length(p-vec2(.30,-.36))))*.55;hl=max(hl,h2)*step(h.y,e-.004);w=mix(w,vec3(.95),hl);
  float m=1.-t.a;c=mix(c,w,m);fEye=m;fHl=hl*m;}
 return c;}
`;
const srgb=c=>new T.Color().setRGB(c[0],c[1],c[2],T.SRGBColorSpace);
/** f = the measures stored with the head */
export function faceMat(m,f){const u=m.userData,v=a=>new T.Vector4(...a);u.fa={value:v([0,0,0,0])};u.fb={value:v([0,0,0,0])};u.k='F';m.customProgramCacheKey=()=>u.k;
 const U={uFa:u.fa,uFb:u.fb,uBox:{value:v(f.box)},uEy:{value:v([f.ex,f.ey,f.R,f.by])},uMo:{value:new T.Vector2(f.my,f.mw)},uLu:{value:f.up},uLl:{value:f.lo},uIr:{value:srgb(f.iris)},uGw:{value:srgb(f.glow)},uSc:{value:srgb(f.white)}};
 u.eye=U;m.onBeforeCompile=s=>{Object.assign(s.uniforms,U);s.fragmentShader=s.fragmentShader.replace('#include <map_pars_fragment>','#include <map_pars_fragment>\n'+GL).replace('#include <map_fragment>','diffuseColor.rgb*=facePic(vMapUv);').replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\n roughnessFactor=mix(roughnessFactor,.16,fEye);').replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\n totalEmissiveRadiance+=vec3(.055,.060,.066)*fHl;')};return m}
export const MOOD={calm:{},smile:{sm:.75,br:.15},laugh:{sm:1.1,op:.46,sq:.34,br:.45},scared:{sm:-.55,wi:.75,br:.55,ti:.75,op:.10},scream:{sm:-.2,wi:1,br:.8,ti:.8,op:1},angry:{sm:-.35,ti:-.95,br:-.15,sq:.12},doubt:{sm:-.3,ti:.25,br:.1,sq:.1},tense:{sm:-.25,ti:.55,br:.25,wi:.25},shut:{sq:1,ti:.4,sm:-.3}};
export class Face{
 constructor(mat){this.u=mat.userData;this.t=Math.random()*9;this.nb=1+Math.random()*3;this.b=9;this.c={bl:0,gx:0,gy:0,op:0,sm:0,br:0,ti:0,wi:0,sq:0};this.g={...this.c};this.talk=0;this.k=9}
 /** a mood by name, or single values: op mouth, sm smile, br brows up, ti brows worried(+)/angry(-), wi eyes wide, sq eyes shut, gx gy gaze */
 mood(n,o={}){const g=this.g;g.op=g.sm=g.br=g.ti=g.wi=g.sq=0;Object.assign(g,typeof n==='string'?MOOD[n]:n,o);return this}
 /** the eyes of somebody who is no longer there: black = nothing but darkness, pin = white with a point */
 dead(k){const e=this.u.eye,s=(q,r,g,b)=>e[q].value.setRGB(r,g,b);s('uGw',0,0,0);if(k==='black'){s('uSc',.004,.003,.004);s('uIr',.010,.008,.009)}else{s('uSc',.50,.52,.48);s('uIr',.48,.50,.46)}return this}
 look(x,y=0){this.g.gx=x;this.g.gy=y;return this}
 say(sec){this.talk=sec;return this}
 update(dt){this.t+=dt;const t=this.t,c=this.c,g=this.g,a=1-Math.exp(-this.k*dt);for(const n in c)if(n!=='bl')c[n]+=(g[n]-c[n])*a;
  this.nb-=dt;if(this.nb<0){this.nb=1.6+Math.random()*3.6;this.b=0}this.b+=dt;const bl=this.b<.18?Math.sin(this.b/.18*Math.PI):0;let op=c.op;
  if(this.talk>0){this.talk-=dt;op=Math.max(op,.06+.34*Math.pow(Math.abs(Math.sin(t*8.7)*.7+Math.sin(t*13.9+1)*.4),.9))}this.op=(this.op||0)+(op-(this.op||0))*(1-Math.exp(-22*dt));
  this.u.fa.value.set(Math.min(1,Math.max(bl,c.sq)),c.gx*.045,c.gy*.028,this.op);this.u.fb.value.set(c.sm,c.br,c.ti,c.wi)}}
