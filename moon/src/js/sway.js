// Things that hang on a figure and follow late: hair, skirts, school bags. A weight on a spring for each of them;
// the points of the mesh follow it by aSw (0 = fixed to the body, 1 = all the way).
import*as T from'three';
/** gives every point its share. fn(x,y,z) in the rest pose */
export function share(g,fn){if(g.attributes.aSw)return g;const p=g.attributes.position,a=new Float32Array(p.count);for(let i=0;i<p.count;i++)a[i]=fn(p.getX(i),p.getY(i),p.getZ(i));g.setAttribute('aSw',new T.BufferAttribute(a,1));return g}
export function swayMat(m,u){m.userData.k=(m.userData.k||'')+'S';m.customProgramCacheKey=()=>m.userData.k;const old=m.onBeforeCompile;m.onBeforeCompile=(s,r)=>{old&&old.call(m,s,r);s.uniforms.uSw=u;s.vertexShader='uniform vec3 uSw;attribute float aSw;\n'+s.vertexShader.replace('#include <skinning_vertex>','#include <skinning_vertex>\ntransformed+=uSw*aSw;')};return m}
/** a skirt is pushed out by the thighs below it. legs = hip and knee of both sides in the space of the figure; aSk = 0..1 on the cloth, 2..3 on its lining, 0 on the tights, below 0 where they hide */
export function skirtMat(m,u,legs){swayMat(m,u);m.userData.k+='K';const old=m.onBeforeCompile;m.onBeforeCompile=(s,r)=>{old.call(m,s,r);s.uniforms.uLeg=legs;s.vertexShader='uniform vec3 uLeg[4];attribute float aSk;\n'+s.vertexShader.replace('transformed+=uSw*aSw;',`transformed+=uSw*aSw;
if(aSk<-.01)transformed+=normalize(objectNormal)*.034*aSk;else if(aSk>.01){bool in_=aSk>1.5;float g_=in_?aSk-2.:aSk;vec3 on=normalize(objectNormal)*(in_?-1.:1.);for(int i=0;i<2;i++){vec3 a=uLeg[i*2],ab=uLeg[i*2+1]-a,ap=transformed-a;float h=clamp(dot(ap,ab)/dot(ab,ab),-.05,1.02);vec3 c=ap-ab*h;float l=length(c),R=(mix(.088,.068,clamp(h,0.,1.))-(in_?.009:0.))*g_;if(l<R||dot(c,on)<0.&&l<R*1.6){vec3 dr=dot(c,on)>.25*l?c/max(l,1e-4):on;float b=dot(c,dr),k=-b+sqrt(max(0.,b*b-l*l+R*R));transformed+=dr*k;}}}`)};return m}
const w=new T.Vector3(),q=new T.Vector3();
export class Hang{
 /** bone = where it hangs, at = the weight in the space of the bone, k = stiffness, c = damping, air = drag, max = furthest way */
 constructor(bone,at,k,c,air,max,flat=1){Object.assign(this,{bone,at:new T.Vector3(...at),k,c,air,max,flat});this.u={value:new T.Vector3()};this.p=new T.Vector3();this.v=new T.Vector3();this.o=new T.Vector3();this.new=1}
 step(dt,root,wind=0){w.copy(this.at).applyMatrix4(this.bone.matrixWorld);if(this.new||w.distanceToSquared(this.o)>.36){this.p.copy(w);this.o.copy(w);this.v.set(0,0,0);this.new=0}
  let n=Math.min(8,Math.max(1,Math.ceil(dt/.009)));const h=dt/n,vx=(w.x-this.o.x)/Math.max(dt,1e-4),vy=(w.y-this.o.y)/Math.max(dt,1e-4),vz=(w.z-this.o.z)/Math.max(dt,1e-4),{p,v,k,c,air}=this;
  for(let i=1;i<=n;i++){const f=i/n,ax=this.o.x+(w.x-this.o.x)*f,ay=this.o.y+(w.y-this.o.y)*f,az=this.o.z+(w.z-this.o.z)*f;v.x+=(-k*(p.x-ax)-c*(v.x-vx)-air*v.x+wind)*h;v.y+=(-k*(p.y-ay)-c*(v.y-vy)-air*v.y)*h;v.z+=(-k*(p.z-az)-c*(v.z-vz)-air*v.z)*h;p.addScaledVector(v,h)}
  this.o.copy(w);q.copy(p).sub(w);const l=q.length();if(l>this.max){q.multiplyScalar(this.max/l);p.copy(w).add(q)}
  // into the space of the figure
  const a=root.rotation.y,co=Math.cos(a),si=Math.sin(a),s=root.scale.y||1;this.u.value.set((q.x*co-q.z*si)/s,q.y*this.flat/s,(q.x*si+q.z*co)/s)}}
const LB=[12,13,15,16];
export function hang(a,dt,wind){if(!a.hangs||!a.root.visible)return;a.root.updateMatrixWorld(true);if(a.legs4){const R=a.root,c=Math.cos(R.rotation.y),s=Math.sin(R.rotation.y),k=R.scale.y||1;for(let i=0;i<4;i++){const e=a.b[LB[i]].matrixWorld.elements,x=(e[12]-R.position.x)/k,z=(e[14]-R.position.z)/k;a.legs4.value[i].set(x*c-z*s,(e[13]-R.position.y)/k,x*s+z*c)}}
for(const h of a.hangs)h.step(Math.min(dt,.1),a.root,wind)}
