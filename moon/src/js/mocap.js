// Motion of real people (CMU Graphics Lab Motion Capture Database, mocap.cs.cmu.edu), cut into loops by tools/mocap/make.py.
// A Mover plays one loop on a figure: walking loops keep step with the feet of gait.js, the others run in real time.
import*as T from'three';import{V}from'./ver.js';
export const MO={};let once;
export const loadMotion=()=>once=once||fetch(V('./bk/mo.bin')).then(r=>{if(!r.ok)throw new Error('mo.bin');return r.arrayBuffer()}).then(b=>{const n=new DataView(b).getUint32(0,true),h=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n)));let o=4+n;
  for(const c of h){const w=c.j.length*3+3;c.w=w;c.d=new Int16Array(b,o,c.f*w);o+=c.f*w*2;c.at=new Int8Array(20).fill(-1);c.j.forEach((j,i)=>c.at[j]=i);
   // the middle pose of the loop: swings are made larger or smaller around it
   const m=c.mean=new Float32Array(80);for(const j of c.j){const i=c.at[j]*3;let s=[0,0,0,0],r=null;for(let f=0;f<c.f;f+=2){const q=[c.d[f*w+i]/32767,c.d[f*w+i+1]/32767,c.d[f*w+i+2]/32767];q[3]=Math.sqrt(Math.max(0,1-q[0]*q[0]-q[1]*q[1]-q[2]*q[2]));r=r||q;const g=q[0]*r[0]+q[1]*r[1]+q[2]*r[2]+q[3]*r[3]<0?-1:1;for(let k=0;k<4;k++)s[k]+=q[k]*g}const l=Math.hypot(...s);for(let k=0;k<4;k++)m[j*4+k]=s[k]/l}
   MO[c.n]=c}return MO}).catch(e=>{once=null;throw e});
const qa=new T.Quaternion(),qb=new T.Quaternion(),qe=new T.Euler(),v=new Float32Array(3);
/** rotation vector of a*b^-1, written into v */
function diff(ax,ay,az,aw,bx,by,bz,bw){let x=-aw*bx+ax*bw-ay*bz+az*by,y=-aw*by+ax*bz+ay*bw-az*bx,z=-aw*bz-ax*by+ay*bx+az*bw,w=aw*bw+ax*bx+ay*by+az*bz;if(w<0){x=-x;y=-y;z=-z;w=-w}const s=Math.hypot(x,y,z),k=s<1e-6?2:2*Math.atan2(s,w)/s;v[0]=x*k;v[1]=y*k;v[2]=z*k}
export class Mover{
 constructor(a){this.a=a;this.c=null;this.t=0;this.q=new Float32Array(80);for(let j=0;j<20;j++)this.q[j*4+3]=1;this.out=this.q.slice();this.old=this.q.slice();this.o=new Float32Array(60);this.ov=new Float32Array(60);this.p=new Float32Array(3);this.po=new Float32Array(3);this.pv=new Float32Array(3);this.pp=new Float32Array(3);this.k=10;this.has=0}
 /** changes to another loop. The step from pose to pose is taken up by springs (k = quickness) */
 play(n,k=9,at){const c=MO[n];if(!c||c===this.c)return this;this.c=c;this.k=k;this.sw=1;if(at!=null)this.t=at%c.f;else if(c.c)this.t=Math.floor(Math.random()*c.c)*c.f/c.c;else this.t=Math.random()*c.f;return this}
 /** phase: 0..1 of the feet, or null to run in real time with the given rate; amp = size of the swings */
 step(dt,phase,rate=1,amp=1){const c=this.c,F=c.f;dt=Math.max(dt,1e-4);
  if(c.c&&phase!=null){const P=c.ph,at=t=>{const i=Math.floor(t),f=t-i;return i+1<F?P[i]+(P[i+1]-P[i])*f:P[i]+(P[0]+c.c-P[i])*f},cur=at(this.t);let d=((phase-cur)%1+1.5)%1-.5;if(this.sw&&d<0)d+=1;
   if(d<-.25)d=0;let want=cur+d,t=this.t,n=0;if(d>=0){while(n++<F){const i=Math.floor(t),e=i+1<F?P[i+1]:P[0]+c.c,b=P[i];if(want<e){t=i+Math.max(t-i,(want-b)/Math.max(1e-4,e-b));break}t=i+1;if(t>=F){t=0;want-=c.c}}}this.t=t%F}
  else if(c.once)this.t=Math.min(F-1.001,this.t+dt*30*rate);else this.t=((this.t+dt*30*rate)%F+F)%F;
  const i=Math.floor(this.t),f=this.t-i,w=c.w,A=i*w,B=(i+1<F?i+1:0)*w,D=c.d,q=this.q,M=c.mean;
  for(const j of c.j){const e=c.at[j]*3,ax=D[A+e]/32767,ay=D[A+e+1]/32767,az=D[A+e+2]/32767,aw=Math.sqrt(Math.max(0,1-ax*ax-ay*ay-az*az));let bx=D[B+e]/32767,by=D[B+e+1]/32767,bz=D[B+e+2]/32767,bw=Math.sqrt(Math.max(0,1-bx*bx-by*by-bz*bz));if(ax*bx+ay*by+az*bz+aw*bw<0){bx=-bx;by=-by;bz=-bz;bw=-bw}
   let x=ax+(bx-ax)*f,y=ay+(by-ay)*f,z=az+(bz-az)*f,u=aw+(bw-aw)*f,l=1/Math.hypot(x,y,z,u);x*=l;y*=l;z*=l;u*=l;const o=j*4;
   if(amp!==1){const mx=M[o],my=M[o+1],mz=M[o+2],mw=M[o+3];let rx=mw*x-mx*u-my*z+mz*y,ry=mw*y+mx*z-my*u-mz*x,rz=mw*z-mx*y+my*x-mz*u,rw=mw*u+mx*x+my*y+mz*z;if(rw<0){rx=-rx;ry=-ry;rz=-rz}rx*=amp;ry*=amp;rz*=amp;const s=rx*rx+ry*ry+rz*rz;if(s>.9){const g=Math.sqrt(.9/s);rx*=g;ry*=g;rz*=g}rw=Math.sqrt(1-Math.min(.9,s));x=mw*rx+mx*rw+my*rz-mz*ry;y=mw*ry-mx*rz+my*rw+mz*rx;z=mw*rz+mx*ry-my*rx+mz*rw;u=mw*rw-mx*rx-my*ry-mz*rz}
   q[o]=x;q[o+1]=y;q[o+2]=z;q[o+3]=u}
  const e=c.j.length*3,p=this.p,P_=this.pp;for(let k=0;k<3;k++){P_[k]=p[k];const a=D[A+e+k]/20000,b=D[B+e+k]/20000;p[k]=a+(b-a)*f}
  // a new loop: remember how far the last pose was away, and how fast it was going
  const O=this.out,L=this.old,o=this.o,V_=this.ov;
  if(this.sw){this.sw=0;if(this.has){for(const j of c.j){const k=j*4,n=j*3;diff(O[k],O[k+1],O[k+2],O[k+3],q[k],q[k+1],q[k+2],q[k+3]);o[n]=v[0];o[n+1]=v[1];o[n+2]=v[2];diff(O[k],O[k+1],O[k+2],O[k+3],L[k],L[k+1],L[k+2],L[k+3]);for(let m=0;m<3;m++)V_[n+m]=Math.max(-6,Math.min(6,v[m]/Math.max(dt,.008)))*.6}for(let k=0;k<3;k++){this.po[k]=this.px?this.px[k]-p[k]:0;this.pv[k]=0}}else{o.fill(0);V_.fill(0);this.po.fill(0);this.pv.fill(0)}}
  const wk=this.k*1.2,E=Math.exp(-wk*dt);L.set(O);
  for(const j of c.j){const k=j*4,n=j*3;for(let m=n;m<n+3;m++){const s=V_[m]+wk*o[m];o[m]=(o[m]+s*dt)*E;V_[m]=(V_[m]-wk*s*dt)*E}
   const x=o[n],y=o[n+1],z=o[n+2],an=Math.hypot(x,y,z);if(an>1e-4){const s=Math.sin(an/2)/an,dx=x*s,dy=y*s,dz=z*s,dw=Math.cos(an/2),X=q[k],Y=q[k+1],Z=q[k+2],W=q[k+3];O[k]=dw*X+dx*W+dy*Z-dz*Y;O[k+1]=dw*Y-dx*Z+dy*W+dz*X;O[k+2]=dw*Z+dx*Y-dy*X+dz*W;O[k+3]=dw*W-dx*X-dy*Y-dz*Z}else{O[k]=q[k];O[k+1]=q[k+1];O[k+2]=q[k+2];O[k+3]=q[k+3]}}
  this.px=this.px||new Float32Array(3);for(let k=0;k<3;k++){const s=this.pv[k]+wk*this.po[k];this.po[k]=(this.po[k]+s*dt)*E;this.pv[k]=(this.pv[k]-wk*s*dt)*E;this.px[k]=p[k]+this.po[k]}
  this.has=1;return this}
 /** goes on from the pose the bones have now */
 take(){const b=this.a.b,O=this.out;for(let j=0;j<20;j++){const q=b[j].quaternion;O[j*4]=q.x;O[j*4+1]=q.y;O[j*4+2]=q.z;O[j*4+3]=q.w}this.old.set(O);const k=this.k1||1,h=b[0].position;this.px=this.px||new Float32Array(3);this.px[0]=h.x/k;this.px[1]=(h.y-this.a.hipY)/k;this.px[2]=(h.z-this.a.hipZ)/k;this.has=1;return this}
 /** hands the pose to the bones. skip = joints that somebody else sets */
 pose(skip){const O=this.out,b=this.a.b;for(const j of this.c.j){if(j===0||skip&&skip.includes(j))continue;const k=j*4;b[j].quaternion.set(O[k],O[k+1],O[k+2],O[k+3])}return this}
}
/** plays a loop that moves the whole body, legs included. The way over the floor is the game's; o = rate, amp, k (quickness of the change), skip (joints left alone), at (first picture) */
export function whole(a,dt,n,o={}){const m=a.mv=a.mv||new Mover(a),k=m.k1=m.k1||(a.b[13].position.length()+a.b[14].position.length())/.684,h=a.b[0];if(a.free!==1){m.take();m.c=null;a.free=1;if(a.gait)a.gait.new=1}
 m.play(n,o.k||9,o.at).step(dt,null,o.rate??1,o.amp??1).pose(o.skip);const O=m.out,X=m.px;h.quaternion.set(O[0],O[1],O[2],O[3]);h.position.set(X[0]*k,a.hipY+X[1]*k,a.hipZ+X[2]*k);return m}
/** lays the small movements of a living body over a pose: how the loop n differs from its own middle, times kb for the trunk and kh for neck and head */
export function alive(a,dt,n,kb=1,kh=.3){const m=a.av=a.av||new Mover(a);m.play(n,3).step(dt,null,1,1);const M=MO[n].mean,O=m.out;for(let j=1;j<5;j++){const k=j<3?kb:kh,o=j*4;qa.set(-M[o],-M[o+1],-M[o+2],M[o+3]);qb.set(O[o],O[o+1],O[o+2],O[o+3]);qa.multiply(qb);if(qa.w<0)qa.set(-qa.x,-qa.y,-qa.z,-qa.w);qa.x*=k;qa.y*=k;qa.z*=k;qa.normalize();a.b[j].quaternion.multiply(qa)}}
/** turns a bone further, in its own directions */
export function twist(b,x,y,z){qe.set(x,y,z);b.quaternion.multiply(qa.setFromEuler(qe))}
/** pulls a bone towards a pose given as angles; w = 0..1 */
export function blend(b,x,y,z,w){if(w<=0)return;qe.set(x,y,z);qb.setFromEuler(qe);b.quaternion.slerp(qb,w>1?1:w)}
