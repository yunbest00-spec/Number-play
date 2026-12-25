// What a body does with what it feels: it looks at things with eyes, head and chest, starts, talks with its hands and touches what it uses.
import*as T from'three';import{MO,Mover}from'./mocap.js';
const V=()=>new T.Vector3(),UP=new T.Vector3(0,1,0),h0=V(),f0=V(),f1=V(),Q=new T.Quaternion(),Qi=new T.Quaternion(),qp=new T.Quaternion(),qq=new T.Quaternion(),wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),cl=(v,a,b)=>v<a?a:v>b?b:v;
export const ease=k=>{k=k<0?0:k>1?1:k;return k*k*(3-2*k)};
/** turns a bone by a rotation given in the directions of the world; w = share of it */
export function turnW(b,R,w=1){if(w<=0)return;b.parent.getWorldQuaternion(qp);qq.identity().slerp(R,w>1?1:w);b.quaternion.premultiply(Qi.copy(qp).invert().multiply(qq).multiply(qp))}
const spring=(o,k,v,to,w,dt)=>{const e=Math.exp(-w*dt),c=o[k]-to,t=(o[v]+w*c)*dt;o[v]=(o[v]-w*t)*e;o[k]=to+(c+t)*e};
/** looks at a point of the world: the eyes jump there, the head follows, and when it is far to the side the chest turns as well.
 *  P = the point, or null to let go. o.k = quickness of the head, o.body = how far the chest may turn, o.lim = how far the neck may, o.w = share, o.up = hangs upside down */
export function gaze(a,dt,P,o={}){const g=a.gz=a.gz||{w:0,y:0,p:0,c:0,vy:0,vp:0,vc:0,ty:0,tp:0},b=a.b,R=a.root.rotation.y,big=o.w??1;g.w+=((P?big:0)-g.w)*(1-Math.exp(-dt*(P?7:3.5)));if(!P&&g.w<.004){g.w=0;g.on=0;return}
 b[4].getWorldPosition(h0);h0.y+=.075*(o.up?-1:1);
 if(P){const dx=P.x-h0.x,dy=P.y-h0.y,dz=P.z-h0.z,y=wrap(Math.atan2(dx,dz)-R),p=Math.atan2(dy,Math.hypot(dx,dz));if(g.on&&Math.abs(wrap(y-g.ty))>.45&&a.face)a.face.b=0;g.ty=Math.abs(y)>2.6&&g.on?Math.abs(y)*Math.sign(g.ty||y):y;g.tp=p;
  if(!g.on){g.on=1;b[4].getWorldQuaternion(qp);f0.set(0,0,1).applyQuaternion(qp);g.y=wrap(Math.atan2(f0.x,f0.z)-R);g.p=Math.asin(cl(f0.y,-1,1));g.vy=g.vp=0}}
 const lim=o.lim??1.05,body=o.body??.55,s=Math.sign(g.ty),far=Math.abs(g.ty),ct=s*cl((far-.40)*.55,0,body),k=o.k||8;spring(g,'c','vc',ct,k*.55,dt);spring(g,'y','vy',cl(g.ty,-lim-Math.abs(g.c),lim+Math.abs(g.c)),k,dt);spring(g,'p','vp',cl(g.tp,-(o.dn??.62),o.top??.55),k,dt);
 if(Math.abs(g.c)>.004){Q.setFromAxisAngle(UP,g.c*g.w);turnW(b[1],Q,.35);turnW(b[2],Q,.65)}
 const ay=R+g.y,cp=Math.cos(g.p);f1.set(Math.sin(ay)*cp,Math.sin(g.p),Math.cos(ay)*cp);
 for(const[j,w]of[[3,.42],[4,1]]){b[j].parent.updateWorldMatrix(true,false);b[4].getWorldQuaternion(qp);f0.set(0,0,1).applyQuaternion(qp);Q.setFromUnitVectors(f0,f1);turnW(b[j],Q,w*g.w)}
 if(a.face&&!o.noeyes)a.face.look(cl(wrap(g.ty-g.y)*1.9,-1,1)*g.w,cl((g.tp-g.p)*2.1+(o.ey||0),-1.1,1)*g.w)}
// ---- gestures of real people, laid over what the body is doing
export const ARMS=[18,6,7,8,19,9,10,11],TRUNK=[1,2,3,4];
/** o.j = joints, o.t = share for the trunk, o.rate */
export function gesture(a,dt,n,w,o={}){const m=a.gm=a.gm||new Mover(a),g=a.gs=a.gs||{w:0};g.w+=((n&&MO[n]?w:0)-g.w)*(1-Math.exp(-dt*(o.k||7)));if(n&&MO[n]&&g.n!==n){g.n=n;m.play(n,8,o.at)}if(g.w<.004||!g.n)return 0;m.step(dt,null,o.rate??1,o.amp??1);const O=m.out,b=a.b,tk=o.t??.5;
 for(const j of o.j||ARMS){const i=j*4;b[j].quaternion.slerp(qq.set(O[i],O[i+1],O[i+2],O[i+3]),g.w)}
 if(tk)for(const j of TRUNK){const i=j*4;b[j].quaternion.slerp(qq.set(O[i],O[i+1],O[i+2],O[i+3]),g.w*tk)}return g.w}
// ---- a sudden fright
/** k = how much */
export function start(a,k=1){const f=a.fr=a.fr||{t:9,k:0};if(f.t<.25&&f.k>=k)return;f.t=0;f.k=k;if(a.face)a.face.shock(k)}
const qe=new T.Euler(),tw=(b,x,y,z)=>b.quaternion.multiply(qq.setFromEuler(qe.set(x,y,z))),bl=(b,x,y,z,w)=>b.quaternion.slerp(qq.setFromEuler(qe.set(x,y,z)),w>1?1:w);
/** shoulders up, head in, the arms before the chest; answers how far the knees give way */
export function startle(a,dt){const f=a.fr;if(!f||f.t>1.6)return 0;f.t+=dt;const e=(f.t<.075?f.t/.075:f.t<.16?1:Math.exp(-(f.t-.16)*4.4))*f.k,b=a.b,s=Math.sin(f.t*47)*.03*e;tw(b[1],-.10*e+s,0,0);tw(b[2],.02*e,0,s);tw(b[3],.16*e,0,0);tw(b[4],.10*e,0,s);tw(b[18],0,0,.22*e);tw(b[19],0,0,-.22*e);bl(b[6],-.86,-.10,.16,.72*e);bl(b[7],-1.72,0,-.26,.80*e);bl(b[9],-.80,.10,-.16,.72*e);bl(b[10],-1.80,0,.26,.80*e);return e*.045}
// ---- hands on things
const v1=V(),v2=V(),v3=V(),v4=V(),q1=new T.Quaternion(),q2=new T.Quaternion(),mt4=new T.Matrix4(),hx=V(),hy=V(),hz=V(),N={L:[6,7,8],R:[9,10,11]};
/** bends shoulder and elbow so that the wrist comes to a point of the world. out = where the elbow points */
export function reach(a,s,t,w,out){const[i,j,k0]=N[s],P=a.b[i],F=a.b[j],H=a.b[k0],k=a.root.scale.x,l1=F.position.length()*k,l2=H.position.length()*k;
 P.parent.updateWorldMatrix(true,false);P.updateMatrixWorld(true);const o=P.getWorldPosition(v1),d=v2.copy(t).sub(o),D=Math.max(.06,Math.min(d.length(),(l1+l2)*.992));d.normalize();const c=(l1*l1+D*D-l2*l2)/(2*l1*D),sn=Math.sqrt(Math.max(0,1-c*c)),p=v3.copy(out).addScaledVector(d,-out.dot(d)).normalize(),e=v4.copy(d).multiplyScalar(c).addScaledVector(p,sn).normalize();
 P.parent.getWorldQuaternion(q1).invert();q2.setFromUnitVectors(v2.copy(F.position).normalize(),e.applyQuaternion(q1));P.quaternion.slerp(q2,w);P.updateMatrixWorld(true);
 F.getWorldPosition(v1);v2.copy(t).sub(v1).normalize();P.getWorldQuaternion(q1).invert();v2.applyQuaternion(q1);q2.setFromUnitVectors(v3.copy(H.position).normalize(),v2);F.quaternion.slerp(q2,w);F.updateMatrixWorld(true)}
/** turns the hand: fingers point along f, thumb = where the thumb goes */
export function grip(a,s,f,thumb,w){const H=a.b[N[s][2]];hy.copy(f).normalize().negate();hz.copy(thumb).addScaledVector(hy,-thumb.dot(hy)).normalize();hx.crossVectors(hy,hz);mt4.makeBasis(hx,hy,hz);H.parent.getWorldQuaternion(q1).invert();q2.setFromRotationMatrix(mt4).premultiply(q1);H.quaternion.slerp(q2,w);H.updateMatrixWorld(true)}
/** the unsteady hand of somebody who holds a camera: answers small turns (left-right, up-down, roll) for a time t */
export const hand=(t,k=1)=>[(Math.sin(t*.83+1.3)+.55*Math.sin(t*1.97+.4)+.22*Math.sin(t*4.3))*.0052*k,(Math.sin(t*.71+.2)+.55*Math.sin(t*2.23+2.4)+.25*Math.sin(t*3.9+1))*.0044*k,(Math.sin(t*.47+3)+.4*Math.sin(t*1.61))*.0040*k];
