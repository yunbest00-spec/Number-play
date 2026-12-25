// Living faces. The face is one picture on the head; lids, gaze, brows and mouth move inside the shader, the eyeballs are drawn there too.
// The chin comes down with the mouth, and in speech the mouth follows the recorded voice (lips.js).
import*as T from'three';import{LIP}from'./lips.js';
const JAW=`uniform vec4 uFa,uBox;uniform vec2 uMo;
`,JAWB=`#include <begin_vertex>
 {float hy=mix(uBox.w,uBox.z,uv.y),hx=abs(mix(uBox.x,uBox.y,uv.x)),jw=(1.-smoothstep(uMo.x-.10,uMo.x+.01,hy))*(1.-smoothstep(.40,.66,hx))*smoothstep(.060,.108,transformed.z)*max(0.,uFa.w);transformed.y-=jw*.0125;transformed.z-=jw*.0040;}`;
const GL=`uniform vec4 uFa,uFb,uFc,uBox,uEy;uniform vec2 uMo;uniform float uLu[5],uLl[5];uniform vec3 uIr,uGw,uSc;float fEye=0.,fHl=0.;
float pol(float p[5],float x){return(((p[0]*x+p[1])*x+p[2])*x+p[3])*x+p[4];}
vec3 facePic(vec2 uv){vec2 h=vec2(mix(uBox.x,uBox.y,uv.x),mix(uBox.w,uBox.z,uv.y)),q=h;float X=abs(h.x),A=X-uEy.x;
 float lm=1.-smoothstep(.46,.60,X),sd=h.x<0.?-1.:1.,bs=(uFb.y*.050*(1.+uFc.y*sd)+uFb.z*.050*(1.-X/.30))*lm,b0=uEy.w-.045,b1=uEy.w+.048,cr=uEy.y+.108,tp=uEy.w+.27;bs=max(bs,-(b0-cr)*.72);
 if(h.y>cr&&h.y<tp)q.y=h.y<b0+bs?cr+(h.y-cr)*(b0-cr)/(b0+bs-cr):h.y<b1+bs?h.y-bs:b1+(h.y-b1-bs)*(tp-b1)/(tp-b1-bs);
 float we=1.-smoothstep(.13,.25,length(vec2(A,(h.y-uEy.y)*1.3)));q.y=mix(q.y,uEy.y+(q.y-uEy.y)/(1.+uFb.w*.24),we);
 float Ac=clamp(A,-.140,.132),k=1.+uFb.w*.24,up=uEy.y+pol(uLu,Ac)*k,lo=uEy.y+pol(uLl,Ac)*k,op=max(up-lo,0.),e=up-uFa.x*op*.97;
 if(uFa.x>.002&&op>.003&&h.y>e&&h.y<up+.060){float d=h.y-e,t=up+.060-e;q.y=up+(d<.026?d:.026+(d-.026)*.034/(t-.026));}

 if(uFc.z>.01&&op>.003){float L=lo+uFc.z*op*.46;if(h.y<L&&h.y>lo-.075){float d=L-h.y,t=L-lo+.075;q.y=lo-(d<.018?d:.018+(d-.018)*.057/(t-.018));}}
 float mx=h.x/uMo.y,g=sqrt(max(0.,1.-mx*mx)),sm=uFb.x,wm=(1.-smoothstep(.9,1.7,abs(mx)))*smoothstep(-.21,-.05,h.y-uMo.x)*(1.-smoothstep(.05,.17,h.y-uMo.x)),se=sm*.050*(mx*mx-.12)*(1.+uFc.y*clamp(mx,-1.,1.)*.8);
 q.y-=wm*se;q.x=mix(q.x,q.x/max(.55,1.+sm*.15+uFc.x*.24),wm);mx/=max(.6,1.+uFc.x*.20);g=sqrt(max(0.,1.-mx*mx));float dy=h.y-uMo.x-se,D=.17*uFa.w*(1.-.25*max(0.,sm)),u=.20*D*g,d=.80*D*g,in_=0.;
 if(uFa.w>.01&&abs(mx)<1.2){if(dy>u)q.y-=u*(1.-smoothstep(0.,.11,dy-u));else if(dy<-d)q.y+=d*(1.-smoothstep(.02,.24,-dy-d));else in_=smoothstep(0.,max(.005,fwidth(h.y)*1.6),min(u-dy,dy+d));}
 vec2 uq=vec2((q.x-uBox.x)/(uBox.y-uBox.x),(uBox.w-q.y)/(uBox.w-uBox.z));vec4 t=textureGrad(map,uq,dFdx(uv),dFdy(uv));vec3 c=t.rgb;
 if(in_>0.){float a=u-dy,b=dy+d,w=D*g;vec3 m=vec3(.022,.004,.005);m=mix(m,vec3(.24,.040,.042),(1.-smoothstep(.012,.050,b))*(1.-smoothstep(.45,.85,abs(mx)))*smoothstep(.035,.08,w));m=mix(m,vec3(.43,.385,.34),smoothstep(.0,.006,a)*(1.-smoothstep(.020,.027,a))*smoothstep(.015,.045,w));c=mix(c,m*(.55+.45*smoothstep(0.,.02,a)),in_);}
 if(t.a<.996&&in_<.5){vec2 p=(h-vec2(sign(h.x)*uEy.x,uEy.y)-uFa.yz)/uEy.z;float r=length(p),an=atan(p.y,p.x),aa=fwidth(r)*1.2+.015;
  vec3 w=uSc*(1.-.22*smoothstep(1.,2.1,abs(p.x))),i=uIr*(.30+1.25*pow(clamp(.52-.50*p.y,0.,1.),1.5))*(1.+.12*sin(an*31.+3.*sin(an*7.)));
  i+=uGw*exp(-pow((r-.64)/.21,2.))*clamp(.15-p.y,0.,1.)*.75;i*=1.-.82*smoothstep(.78,.98,r);i=mix(i,vec3(.0035,.003,.0035),1.-smoothstep(.40-aa,.40+aa,r));
  w=mix(w,i,1.-smoothstep(1.-aa,1.+aa,r));w*=mix(.42,1.,smoothstep(-.004,.052,e-h.y));
  float hl=1.-smoothstep(.13-aa,.13+aa,length((p-vec2(-.26,.27))*vec2(1.,.86))),h2=(1.-smoothstep(.055-aa,.055+aa,length(p-vec2(.30,-.36))))*.55;hl*=min(1.,.15/aa);h2*=min(1.,.07/aa);hl=max(hl,h2)*step(h.y,e-.004);w=mix(w,vec3(.95),hl);
  float fa=smoothstep(.30,1.15,aa),m=min(1.,(1.-t.a)*(1.+1.3*fa));w=mix(w,vec3(.022,.014,.014),fa*.88*(1.-smoothstep(1.0,2.1,r))*(1.-step(.25,uIr.r)));c=mix(c,w,m);fEye=m;fHl=hl*m;}
 if(uFc.w>.01){float we2=exp(-pow((h.y-lo-.010)/.012,2.))*(1.-smoothstep(.095,.125,abs(A)))*step(.003,op);fHl=max(fHl,we2*uFc.w);c=mix(c,vec3(.95),we2*.80*uFc.w);float tr=exp(-pow((A-.030-.012*sin(h.y*21.))/.0085,2.))*smoothstep(lo-.34*uFc.w,lo-.30*uFc.w,h.y)*(1.-smoothstep(lo-.02,lo,h.y))*step(.5,uFc.w);fHl=max(fHl,tr*.5);fEye=max(fEye,tr*.9);c=mix(c,vec3(.90,.86,.86),tr*.30);}
 return c;}
`;
const srgb=c=>new T.Color().setRGB(c[0],c[1],c[2],T.SRGBColorSpace);
/** f = the measures stored with the head */
export function faceMat(m,f){const u=m.userData,v=a=>new T.Vector4(...a);u.fa={value:v([0,0,0,0])};u.fb={value:v([0,0,0,0])};u.fc={value:v([0,0,0,0])};u.k='F';m.customProgramCacheKey=()=>u.k;
 const U={uFa:u.fa,uFb:u.fb,uFc:u.fc,uBox:{value:v(f.box)},uEy:{value:v([f.ex,f.ey,f.R,f.by])},uMo:{value:new T.Vector2(f.my,f.mw)},uLu:{value:f.up},uLl:{value:f.lo},uIr:{value:srgb(f.iris)},uGw:{value:srgb(f.glow)},uSc:{value:srgb(f.white)}};
 u.eye=U;m.onBeforeCompile=s=>{Object.assign(s.uniforms,U);s.vertexShader=JAW+s.vertexShader.replace('#include <begin_vertex>',JAWB);s.fragmentShader=s.fragmentShader.replace('#include <map_pars_fragment>','#include <map_pars_fragment>\n'+GL).replace('#include <map_fragment>','diffuseColor.rgb*=facePic(vMapUv);').replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\n roughnessFactor=mix(roughnessFactor,.16,fEye);').replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\n totalEmissiveRadiance+=vec3(.055,.060,.066)*fHl;')};return m}
/** op mouth, sm smile, br brows up, ti brows worried(+)/angry(-), wi eyes wide, sq eyes shut, rd mouth wide(+)/round(-), as one side more, lo lower lid, wet tears, tr trembling */
export const MOOD={calm:{},soft:{sm:.32,br:.08,lo:.18},smile:{sm:.75,br:.15,lo:.45},laugh:{sm:1.1,op:.46,sq:.30,br:.45,lo:.8,rd:.3},grin:{sm:.85,as:.75,br:.22,ti:-.18,lo:.42},scared:{sm:-.55,wi:.75,br:.55,ti:.75,op:.12,tr:.5},scream:{sm:-.2,wi:1,br:.85,ti:.8,op:1,lo:.1,rd:-.4},gasp:{sm:-.1,wi:1,br:.9,ti:.55,op:.42,rd:-.9},angry:{sm:-.35,ti:-.95,br:-.15,sq:.10,lo:.35},doubt:{sm:-.3,ti:.25,br:.12,sq:.1,as:.8},tense:{sm:-.25,ti:.55,br:.25,wi:.25,tr:.2},shut:{sq:1,ti:.4,sm:-.3},cry:{sm:-.75,ti:1,br:.35,sq:.12,op:.14,lo:.5,wet:1,tr:1},pant:{op:.30,ti:.45,br:.2,wi:.15,rd:-.2},pain:{sq:.75,ti:.5,br:-.1,op:.30,sm:.1,rd:.7,lo:.7}};
const KEYS=['gx','gy','op','sm','br','ti','wi','sq','rd','as','lo','wet','tr'],zero=()=>Object.fromEntries([['bl',0],...KEYS.map(k=>[k,0])]);
export class Face{
 constructor(mat){this.u=mat.userData;this.t=Math.random()*9;this.nb=1+Math.random()*3;this.b=9;this.c=zero();this.g={...this.c};this.talk=0;this.k=9;this.em=0;this.sh=0;this.sl=0;this.dx=this.dy=0;this.nd=1}
 /** a mood by name, or single values (see above) */
 mood(n,o={}){const g=this.g;for(const k of KEYS)if(k!=='gx'&&k!=='gy')g[k]=0;Object.assign(g,typeof n==='string'?MOOD[n]:n,o);this.mn=typeof n==='string'?n:'';return this}
 /** the eyes of somebody who is no longer there: black = nothing but darkness, pin = white with a point. Without a word they are a child's eyes again */
 dead(k){const e=this.u.eye;this.e0=this.e0||['uGw','uSc','uIr'].map(q=>[q,e[q].value.clone()]);if(!k){for(const[q,c]of this.e0)e[q].value.copy(c);return this}const s=(q,r,g,b)=>e[q].value.setRGB(r,g,b);s('uGw',0,0,0);if(k==='black'){s('uSc',.004,.003,.004);s('uIr',.010,.008,.009)}else{s('uSc',.50,.52,.48);s('uIr',.48,.50,.46)}return this}
 look(x,y=0){this.g.gx=x;this.g.gy=y;return this}
 /** speaks for so many seconds; with the name of a recorded line the mouth follows the voice */
 say(sec,id,rate=1){this.talk=sec;this.lp=LIP[id]||'';this.lt=0;this.lr=rate;return this}
 /** a fright: for a moment nothing but eyes and mouth */
 shock(k=1){this.sh=Math.max(this.sh,k);this.b=9;this.nb=Math.max(this.nb,.9);return this}
 update(dt){this.t+=dt;const t=this.t,c=this.c,g=this.g,a=1-Math.exp(-this.k*dt),eye=1-Math.exp(-26*dt);for(const n of KEYS)c[n]+=(g[n]-c[n])*(n==='gx'||n==='gy'?eye:a);
  this.nb-=dt;if(this.nb<0){this.nb=Math.random()<.18?.22:1.6+Math.random()*3.6;this.b=0}this.b+=dt;const bl=this.b<.19?this.b<.07?this.b/.07:1-(this.b-.07)/.12:0;let op=c.op,rd=c.rd,em=0;
  // the eyes are never quite still
  if((this.nd-=dt)<0){this.nd=.35+Math.random()*1.5;this.dx=(Math.random()-.5)*.11;this.dy=(Math.random()-.5)*.07}
  if(this.talk>0){this.talk-=dt;if(this.lp){this.lt+=dt*this.lr;const i=this.lt*20,n=this.lp.length,A=parseInt(this.lp[Math.min(n-1,i|0)],32),B=parseInt(this.lp[Math.min(n-1,(i|0)+1)],32),f=i-(i|0),o=((A>>2)*(1-f)+(B>>2)*f)/7,w=((A&3)*(1-f)+(B&3)*f)/3;em=o;op=Math.max(op*.5,.015+.50*o);rd+=(w-.42)*1.5*Math.min(1,o*2.2)}else{em=Math.pow(Math.abs(Math.sin(t*8.7)*.7+Math.sin(t*13.9+1)*.4),.9);op=Math.max(op,.06+.34*em)}}
  this.em+=(em-this.em)*(1-Math.exp(-16*dt));this.sl+=(em-this.sl)*(1-Math.exp(-2.5*dt));this.op=(this.op||0)+(op-(this.op||0))*(1-Math.exp(-30*dt));this.rd=(this.rd||0)+(rd-(this.rd||0))*(1-Math.exp(-18*dt));
  const s=this.sh;this.sh=Math.max(0,s-dt*(s>.75?.7:1.5));const q=Math.min(1,s*1.4),mx=(v,to)=>v+(to-v)*q,tr=c.tr*(Math.sin(t*39)+Math.sin(t*53.3)*.7)*.5,ac=Math.max(0,this.em-this.sl);
  this.u.fa.value.set(Math.min(1,Math.max(bl*(1-q),c.sq*(1-q))),(c.gx+this.dx)*.045,(c.gy+this.dy)*.028,mx(this.op+tr*.018,Math.max(this.op,.55)));this.u.fb.value.set(mx(c.sm,-.2)+tr*.05,mx(c.br+ac*.45,.95),mx(c.ti+tr*.08,.6),mx(c.wi+ac*.10,1));this.u.fc.value.set(mx(this.rd,-.55),c.as,c.lo*(1-q),c.wet)}}
