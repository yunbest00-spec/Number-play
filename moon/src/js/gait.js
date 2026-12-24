// Walking on real feet. A foot that carries weight stays where it stands in the world; the other one swings to where the body will be.
// How a foot lifts, turns and lands comes from real people (leg = curves measured by tools/mocap/legs.py). Nothing slides.
import*as T from'three';
const PI=Math.PI,TAU=2*PI,cl=(x,a,b)=>x<a?a:x>b?b:x,sm=x=>{x=cl(x,0,1);return x*x*(3-2*x)},wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),ex=(k,dt)=>1-Math.exp(-k*dt),mix=(a,b,k)=>a+(b-a)*k;
const tab=(A,u)=>{const n=A.length-1,x=cl(u,0,1)*n,i=Math.min(n-1,x|0);return A[i]+(A[i+1]-A[i])*(x-i)};
/** len = step length at a speed, duty = share of a cycle a foot is down, wid = half the width of the track, drop = knees bent, ahead = share of the standing time before the body passes,
 *  leg: k = way of the swinging foot, h = height of its ankle, p = its pitch, s = pitch of the standing foot; big = size of the lift, sway/list/yaw/bob = pelvis when no real motion leads it */
const W_={k:[0,.05,.11,.18,.25,.33,.41,.5,.59,.68,.77,.85,.92,.97,.99,1],h:[.11,.13,.146,.15,.142,.126,.102,.076,.053,.036,.026,.022,.022,.018,.009,0],p:[.86,.97,.98,.94,.84,.68,.5,.32,.14,-.04,-.19,-.31,-.40,-.42,-.36,-.26],s:[-.26,-.14,-.08,-.05,-.03,-.01,0,.01,.02,.05,.08,.13,.22,.36,.56,.86]},
 R_={k:[0,.04,.09,.17,.25,.33,.41,.49,.58,.67,.76,.85,.92,.97,.99,1],h:[.15,.2,.245,.28,.30,.30,.285,.25,.205,.155,.108,.074,.05,.034,.015,0],p:[.8,.68,.5,.34,.26,.3,.42,.55,.56,.42,.18,-.02,-.2,-.24,-.18,-.12],s:[-.12,-.08,-.05,-.03,-.01,0,.02,.06,.13,.24,.38,.53,.66,.76,.8,.8]},
 S_={k:[0,.05,.11,.18,.26,.35,.45,.55,.65,.75,.84,.91,.95,.98,.99,1],h:[.06,.075,.09,.094,.09,.08,.066,.052,.042,.036,.032,.03,.026,.02,.012,0],p:[.45,.5,.5,.44,.35,.23,.1,0,-.06,-.1,-.12,-.12,-.1,-.08,-.05,-.02],s:[-.02,-.02,-.01,0,0,0,0,0,0,.01,.03,.06,.1,.17,.28,.45]},
 D_L={k:[0,.05,.11,.19,.27,.36,.45,.54,.63,.71,.79,.86,.92,.96,.99,1],h:[.03,.036,.036,.034,.032,.032,.032,.028,.024,.02,.017,.014,.012,.008,.004,0],p:[.3,.34,.28,.22,.2,.17,.1,.04,0,-.06,-.12,-.16,-.16,-.1,-.05,-.02],s:[-.03,-.01,0,0,0,0,0,0,.01,.02,.03,.04,.06,.1,.17,.3]};
export const KIND={
 walk:{leg:W_,len:v=>.55*Math.pow(v,.42),duty:v=>.64-.045*v,wid:.048,drop:.020,ahead:.47,sway:.020,list:.050,yaw:.105,bob:.011},
 sneak:{leg:S_,len:v=>.36+.12*v,duty:()=>.68,wid:.070,drop:.060,ahead:.5,big:1.1,sway:.032,list:.03,yaw:.07,bob:.004},
 crouch:{leg:S_,len:v=>.26+.13*v,duty:()=>.66,wid:.095,drop:.275,ahead:.45,sway:.026,list:.03,yaw:.07,bob:.004},
 run:{leg:R_,len:v=>.37+.185*v,duty:v=>.415-.026*v,wid:.032,drop:.050,ahead:.37,sway:.010,list:.055,yaw:.15,bob:-.030},
 heavy:{leg:W_,len:v=>.415*Math.sqrt(v),duty:()=>.64,wid:.105,drop:.040,ahead:.5,sway:.052,list:.075,yaw:.12,bob:.020},
 charge:{leg:R_,len:v=>.36+.150*v,duty:()=>.42,wid:.080,drop:.080,ahead:.42,sway:.030,list:.07,yaw:.16,bob:-.026},
 drag:{leg:D_L,len:v=>.40*Math.sqrt(v),duty:()=>.70,wid:.060,drop:.045,ahead:.42,sway:.040,list:.085,yaw:.14,bob:.006}};
const q0=new T.Quaternion(),q1=new T.Quaternion(),q2=new T.Quaternion(),q3=new T.Quaternion(),qh=new T.Quaternion(),ql=new T.Quaternion(),e=new T.Euler(),bA=new T.Matrix4(),v0=new T.Vector3(),ax=new T.Vector3(),ay=new T.Vector3(),az=new T.Vector3(),J=new T.Vector3(),K=new T.Vector3(),F=new T.Vector3(),P=new T.Vector3(),d=new T.Vector3();
/** turns the rest direction of a bone (and its front) into a wanted direction with the front towards p */
function aim(out,rest,dir,p){ay.copy(dir);az.copy(p).addScaledVector(ay,-p.dot(ay)).normalize();ax.crossVectors(ay,az);bA.makeBasis(ax,ay,az);q0.setFromRotationMatrix(bA);return out.copy(q0).multiply(rest)}
const restOf=v=>{const y=v.clone().normalize(),z=new T.Vector3(0,0,1).addScaledVector(y,-y.z).normalize(),x=new T.Vector3().crossVectors(y,z);return new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z)).invert()};
/** length of the foot before and behind the ankle, measured once for every figure */
function sole(a){const D=a.def;if(D.sole)return D.sole;let z1=-9,z0=9;for(const m of a.meshes){const p=m.geometry.attributes.position,si=m.geometry.attributes.skinIndex,w=m.geometry.attributes.skinWeight;if(!si)continue;for(let i=0;i<p.count;i+=2){let k=0;for(let c=0;c<4;c++)if(si.getComponent(i,c)===14)k+=w.getComponent(i,c);if(k>.6&&p.getY(i)<.09){const z=p.getZ(i);if(z>z1)z1=z;if(z<z0)z0=z}}}const g=D.meta.bones[14][2];return D.sole=z1>-9?[Math.max(.08,(z1-g)*.90),Math.max(.02,(g-z0)*.85)]:[.15,.045]}
const back=C=>C.r=C.r||{k:C.k.map((_,i,a)=>1-a[a.length-1-i]),h:C.h.map((_,i,a)=>a[a.length-1-i]-a[0]),p:C.p.map((_,i,a)=>a[a.length-1-i]),s:C.s.map((_,i,a)=>a[a.length-1-i])};
export class Gait{
 constructor(a){this.a=a;const b=a.b;this.L=[[12,13,14],[15,16,17]].map(([t,s,f],i)=>{const T_=b[t],S=b[s],F_=b[f];return{t:T_,s:S,f:F_,l1:S.position.length(),l2:F_.position.length(),r1:restOf(S.position),r2:restOf(F_.position),side:i?-1:1}});
  this.len=this.L[0].l1+this.L[0].l2;this.ah=Math.max(.045,a.hipY+T3(a,14));[this.tl,this.hl]=sole(a);this.ls_=this.len/.684;
  // x,y,z = where the flat foot stands (ankle above it), ax,ay,az = where the ankle is now, pt = pitch, sw = in the air
  this.f=[0,1].map(()=>({x:0,y:0,z:0,r:0,sw:0,u:0,ax:0,ay:0,az:0,pt:0}));this.ph=0;this.on=0;this.v=[0,0];this.dp=0;this.new=1;this.t=Math.random()*20;this.w=1;this.hit=0;this.acc=0}
 /** where a foot rests when one stands still */
 home(i,X,Z,R,w,o){const s=i?-1:1,k=this.S;o.x=X+Math.cos(R)*s*w*k+Math.sin(R)*(i?.018:-.012)*k;o.z=Z-Math.sin(R)*s*w*k+Math.cos(R)*(i?.018:-.012)*k;o.r=R+s*.13;return o}
 reset(X,Y,Z,R,g){this.on=0;this.v[0]=this.v[1]=0;this.f.forEach((f,i)=>{this.home(i,X,Z,R,.078*this.ls_,f);f.y=g?g(f.x,f.z,Y):Y;f.sw=0;f.pt=0;f.ax=f.x;f.az=f.z;f.ay=f.y+this.ah*this.S});this.new=0}
 /** how far the ankle moves forward and up when the foot tips over its toes (pt>0) or its heel (pt<0) */
 fw(p){const c=Math.cos(p),s=Math.sin(p);return p>=0?this.tl-this.tl*c+this.ah*s:this.hl*c+this.ah*s-this.hl}
 up(p){const c=Math.cos(p),s=Math.sin(p);return p>=0?this.tl*s+this.ah*c:-this.hl*s+this.ah*c}
 lift(q){q.sw=1;q.u=0;q.x0=q.ax;q.y0=q.ay;q.z0=q.az;q.p0=q.pt;q.r0=q.r;q.g0=q.y;q.fix=0;q.gy=null}
 stand(q){const S=this.S,f=this.fw(q.pt)*S;q.ax=q.x+Math.sin(q.r)*f;q.az=q.z+Math.cos(q.r)*f;q.ay=q.y+this.up(q.pt)*S}
 /** call after the upper body has been set. kind = name in KIND; o.ground(x,z,y) = height of the floor; o.air = off the ground; o.speed = walk on the spot; o.pel = pelvis of the real motion {q,x,y,z}; o.leg = other curves */
 step(dt,kind,o={}){const a=this.a,rt=a.root,S=this.S=rt.scale.y,X=rt.position.x,Y=rt.position.y,Z=rt.position.z,R=rt.rotation.y,D_=KIND[kind]||KIND.walk,k1=this.ls_;let C=o.leg||D_.leg;dt=Math.max(dt,1e-4);this.hit=0;this.t+=dt;
  let mx=X-this.X,mz=Z-this.Z;const far=Math.hypot(mx,mz);if(this.new||!(far<13*dt+.12)||Math.abs(Y-this.Y)>1.2){this.reset(X,Y,Z,R,o.ground);mx=mz=0;this.dp=D_.drop;this.hy=null}this.X=X;this.Y=Y;this.Z=Z;const yr=wrap(R-(this.R??R))/dt;this.R=R;this.yr=(this.yr||0)+(cl(yr,-8,8)-(this.yr||0))*ex(9,dt);
  if(o.speed>.05&&far<.2*o.speed*dt){const s=o.speed*dt;mx=Math.sin(R)*s;mz=Math.cos(R)*s;for(const f of this.f){f.x-=mx;f.z-=mz;f.ax-=mx;f.az-=mz;if(f.sw){f.x0-=mx;f.z0-=mz}}}
  const V=this.v,k=ex(o.air?4:15,dt),ox=V[0],oz=V[1];V[0]+=(mx/dt-V[0])*k;V[1]+=(mz/dt-V[1])*k;const sp=Math.hypot(V[0],V[1]),f=this.f;this.sp=sp;this.acc+=(((V[0]-ox)*Math.sin(R)+(V[1]-oz)*Math.cos(R))/dt-this.acc)*ex(7,dt);this.side=(this.side||0)+(((V[0]-ox)*Math.cos(R)-(V[1]-oz)*Math.sin(R))/dt-(this.side||0))*ex(7,dt);
  const O=this.O=this.O||{d:0};O.d=0;if(o.ground&&!o.air)o.ground(X,Z,Y,O);const sd=O.d,lq=sd?sd*(sp>2.1?2:1):Math.max(.16,D_.len(Math.max(.05,sp/S))*S*k1),dq=cl(D_.duty(sp),.27,.76),kq=this.on?ex(11,dt):1;const ls=this.ls=mix(this.ls||lq,lq,kq),D=this.du=mix(this.du||dq,dq,kq),ahd=this.ahd=mix(this.ahd||D_.ahead,D_.ahead,kq),rate=sp/(2*ls),mv=!o.air&&(this.on?sp>.13:sp>.24),W=D_.wid*S*k1;
  // slow steps are small steps: the foot rises and rolls less. Sideways it hardly rolls, backwards it lands on the toes
  const al=sp>.2?(V[0]*Math.sin(R)+V[1]*Math.cos(R))/sp:1;this.bw=this.bw?al<-.15:al<-.4;if(this.bw)C=back(C);const big=(D_.big||1)*cl(.45+sp*.62/S/k1,.45,1.08)*cl(.35+Math.abs(al)*.8,.45,1),end=C.p[C.p.length-1]*big,eu=this.up(end)*S,ef=this.fw(end)*S;
  if(o.air){this.on=0;f.forEach((q,i)=>{const s=i?-1:1,fw=(i?-.10:.17)*S*k1,c=ex(16,dt);if(!q.sw)this.lift(q);q.st=1;q.r=R;q.ax+=(X+Math.cos(R)*s*.07*S+Math.sin(R)*fw-q.ax)*c;q.az+=(Z-Math.sin(R)*s*.07*S+Math.cos(R)*fw-q.az)*c;const y=Y+this.ah*S+(i?.10:.19)*S*k1;q.ay=Math.max(Y+this.ah*S,q.ay+(y-q.ay)*ex(20,dt));q.pt+=(.45-q.pt)*c;q.x=q.ax;q.z=q.az;q.y=Y})}
  else if(mv){const ux=V[0]/sp,uz=V[1]/sp;if(!this.on){const h=f.map(q=>(q.x-X)*ux+(q.z-Z)*uz),i=f[0].sw?0:f[1].sw?1:h[0]+(yr>1?.03:0)<h[1]?0:1;
    // the first step is a short one: the standing leg is already half way through its turn
    this.ph=((D*.42+.5-.5*i)%1+1)%1;f.forEach(q=>{if(q.sw)q.sw=2});if(!f[i].sw)f[i].go=1;this.on=1}
   // the cycle listens to the feet: a standing foot that has fallen too far behind hurries the next step, one that is still in front slows it down
   let er=0,hu=0;f.forEach((q,i)=>{if(q.sw)return;const c=((this.ph+.5*i)%1)/D;if(c>1.3)return;const have=((q.x-X)*ux+(q.z-Z)*uz)/(2*ls),want=D*(ahd-c),d_=want-have;if(Math.abs(d_)>Math.abs(er))er=d_;const ov=Math.hypot(q.x-X,q.z-Z)/(2*ls)-D*.62;if(ov>0&&c>.12){er=Math.max(er,0)+ov*2.2;hu=Math.max(hu,ov>.10?2:1)}});
   const dph=cl(rate*dt+er*ex(9,dt),rate*dt*.45,rate*dt*(hu?hu>1?4.2:2.7:1.9)+.002);this.ph+=dph;this.ph%=1;
   f.forEach((q,i)=>{const p=(this.ph+.5*i)%1,s=i?-1:1;q.st=0;const pr=((p-dph)%1+1)%1,wrapd=p<pr;
    if(!q.sw&&(p>=D&&p>.3||q.go)&&!wrapd){q.go=0;this.lift(q)}
    else if(q.sw===2)this.lift(q);
    if(q.sw&&!wrapd){const left=1-pr;q.u=cl(q.u+(1-q.u)*Math.min(1,dph/Math.max(1e-4,left)),0,1);const u=q.u,tr=(1-p)/rate+D/rate*ahd,hd=Math.abs(wrap(Math.atan2(V[0],V[1])-R)),tw=W*(hd>.6&&hd<2.5?1.7:1),tx=X+V[0]*tr+Math.cos(R)*s*tw,tz=Z+V[1]*tr-Math.sin(R)*s*tw;
     let fx=tx,fz=tz,ty=Y;if(o.ground){if(q.fix&&u>.3){fx=q.fx;fz=q.fz;ty=q.fy}else{O.d=0;ty=o.ground(tx,tz,Y,O);if(O.d){const al=O.ux*(O.x-tx)+O.uz*(O.z-tz),a_=Math.sign(O.ux*ux+O.uz*uz)||1;fx=tx+O.ux*(al-.035*a_);fz=tz+O.uz*(al-.035*a_);q.fix=1;q.fx=fx;q.fz=fz;q.fy=ty}else q.fix=0}}
     const k_=tab(C.k,u),rt_=R+s*.07;q.r=q.r0+wrap(rt_-q.r0)*sm(u);if(q.gy==null)q.gy=ty;q.gy+=(ty-q.gy)*(u>.9?1:ex(22,dt));ty=q.gy;q.x=fx;q.z=fz;q.y=ty;
     q.ax=mix(q.x0,fx+Math.sin(q.r)*ef,k_);q.az=mix(q.z0,fz+Math.cos(q.r)*ef,k_);
     // height: the floor under the way of the foot, the real lift above it, and what was left over when it took off
     const g=mix(q.g0,ty,ty<q.g0-.03?sm((u-.30)/.70):sm(u*1.35)),hs=big*S*k1,g1=q.g0+eu+C.h[0]*hs;q.ay=g+eu+tab(C.h,u)*hs+(q.y0-g1)*(1-sm(u/.42))+Math.max(0,ty-q.g0)*Math.sin(PI*u)*.22;q.pt=tab(C.p,u)*big+(q.p0-C.p[0]*big)*(1-sm(u/.35))}
    else{if(q.sw){q.sw=0;this.hit=i+1;q.y=o.ground?o.ground(q.x,q.z,Y):Y;q.pe=q.pt}const c=p/D;q.u=0;const t=tab(C.s,c)*big;q.pt=c<.18?mix(q.pe??t,t,sm(c/.18)):c<.6||t<0?q.pt+(t-q.pt)*ex(24,dt):Math.max(q.pt,t);this.stand(q)}})}
  else{this.on=0;const n=this.n=this.n||[{},{}];let worst=-1,wd=0;f.forEach((q,i)=>{const h=this.home(i,X,Z,R,(D_.wid<.07?.078:D_.wid*1.08)*k1,n[i]);if(q.sw){if(!q.st){this.lift(q);q.st=1}q.u=Math.min(1,q.u+dt/(q.du||.27));const u=q.u,k_=sm(u);const ty=o.ground?o.ground(h.x,h.z,Y):Y;q.r=q.r0+wrap(h.r-q.r0)*k_;q.x=h.x;q.z=h.z;q.y=ty;q.ax=mix(q.x0,h.x,k_);q.az=mix(q.z0,h.z,k_);q.ay=mix(q.y0,ty+this.ah*S,k_)+.034*S*k1*Math.sin(PI*u);q.pt=q.p0*(1-sm(u*1.4))+.24*Math.sin(PI*u)*(1-u);if(u>=1){q.sw=0;q.st=0;q.pt=0;this.hit=i+1;this.soft=1;this.stand(q)}}
    else{q.pt*=1-ex(12,dt);this.stand(q);const m=Math.hypot(q.x-h.x,q.z-h.z)/S+Math.abs(wrap(q.r-h.r))*.17;if(m>wd){wd=m;worst=i}}});
   if(worst>=0&&wd>.085&&!f[0].sw&&!f[1].sw&&!o.still){const q=f[worst];this.lift(q);q.st=1;q.du=cl(.36-wd*.35,.19,.32)}
   if(o.still)f.forEach((q,i)=>{this.home(i,X,Z,R,.078*k1,q);q.y=Y;q.sw=0;q.pt=0;this.stand(q)})}
  // ---- pelvis
  this.w+=((mv?1:0)-this.w)*ex(9,dt);const w=this.w,H=a.b[0],L_=this.len,pel=o.pel;let sx,hy,hz;
  this.dp+=((pel?0:D_.drop)+(o.sink||0)-(sd?.035:0)-this.dp)*ex(9,dt);this.ld=Math.max(0,(this.ld||0)-dt*2.6);if(this.was&&!o.air)this.ld=cl(o.fall??.8,.35,1);this.was=o.air;
  const lean=(o.lean||0)+cl(this.acc*.016,-.10,.10),bank=cl(-this.yr*Math.min(sp,3)*.022-this.side*.006,-.13,.13)*(sp>.5?1:0);this.lean=lean;this.bank=bank;
  if(pel){this.yaw=this.list=0;sx=pel.x*k1;hy=a.hipY+pel.y*k1-this.dp*k1-Math.sin(Math.min(1,this.ld)*PI)*.085*k1;hz=a.hipZ+pel.z*k1+cl(this.acc*.004,-.02,.02);ql.setFromEuler(e.set((o.pitch||0)+lean*.4,o.turn||0,bank*.4,'XYZ'));H.quaternion.copy(pel.q).premultiply(ql)}
  else{const A=cl(sp/(D_===KIND.run||D_===KIND.charge?3.6:1.35),.35,1.15),ph=this.ph*TAU,md=ph-PI*D,cm=Math.cos(md),c2=Math.cos(2*md),cs=Math.cos(ph);
   // standing: the weight goes slowly from one leg to the other
   this.is=this.is||1;this.it=(this.it??3)-dt;if(this.it<0){this.it=3.5+Math.random()*6;this.is=-this.is}this.iw=(this.iw||0)+((o.calm===0?0:this.is)-(this.iw||0))*ex(1.7,dt);const iw=this.iw*(1-w)*(D_.drop>.06?.4:1);
   sx=D_.sway*A*cm*w+iw*.021;const list=D_.list*A*cm*w+iw*.034,yaw=-D_.yaw*A*cs*w+iw*.03;this.yaw=yaw;this.list=list;
   hy=a.hipY-this.dp*k1-Math.sin(Math.min(1,this.ld)*PI)*.085+D_.bob*A*c2*w-Math.abs(iw)*.006+Math.sin(this.t*1.7)*.0012;hz=a.hipZ+(o.hz||0)-(D_.drop>.2?.045:0)+cl(this.acc*.004,-.02,.02);H.rotation.set((o.pitch||0)+lean*.4,yaw+(o.turn||0),list+bank*.4)}
  const cR=Math.cos(R),sR=Math.sin(R),ah=this.ah;
  // ankles in the space of the figure
  const T_=this.T_=this.T_||[new T.Vector3(),new T.Vector3()],put=(q,i)=>{const X_=(q.ax-X)/S,Z_=(q.az-Z)/S;T_[i].set(X_*cR-Z_*sR,(q.ay-Y)/S,X_*sR+Z_*cR)};f.forEach(put);
  // a leg that would be too short: first the heel comes up, then the pelvis sinks a little
  H.position.set(sx,hy,hz);H.updateMatrix();for(let i=0;i<2;i++){const q=f[i],t=T_[i];if(q.sw)continue;J.copy(this.L[i].t.position).applyMatrix4(H.matrix);if(q.pt<0||t.z>J.z+.02&&!(sp<.3))continue;const lm=L_*.985;let n=0;while(t.distanceTo(J)>lm&&q.pt<1.1&&n++<22){q.pt+=.05;this.stand(q);put(q,i)}}
  const LM=L_*.990;for(let n=0;n<2;n++){H.position.set(sx,hy,hz);H.updateMatrix();let low=0;for(let i=0;i<2;i++){J.copy(this.L[i].t.position).applyMatrix4(H.matrix);const t=T_[i],h2=LM*LM-(t.x-J.x)**2-(t.z-J.z)**2,y=t.y+Math.sqrt(Math.max(.02,h2));const q=f[i],kw=q.sw?(this.on?sm((q.u-.55)/.45):0):1;low=Math.max(low,(J.y-y)*kw)}if(low<=0)break;hy-=low}hy=Math.max(hy,a.hipY-(this.dp+(pel?Math.max(0,-pel.y):0)+.085)*k1);
  this.hy=this.hy==null?hy:this.hy+(hy-this.hy)*ex(o.air?16:26,dt);H.position.set(sx,this.hy,hz);H.updateMatrix();qh.copy(H.quaternion);
  // ---- legs
  for(let i=0;i<2;i++){const g=this.L[i],q=f[i],r=wrap(q.r-R),t=F.copy(T_[i]);J.copy(g.t.position).applyMatrix4(H.matrix);d.copy(t).sub(J);let l=d.length();const mxl=(g.l1+g.l2)*.997;if(l>mxl){d.multiplyScalar(mxl/l);l=mxl;t.copy(J).add(d)}d.normalize();
   P.set(Math.sin(r*.7+g.side*(.05+(D_.drop>.2?.16:0))),.12,Math.cos(r*.7+g.side*.05));const c=cl((g.l1*g.l1+l*l-g.l2*g.l2)/(2*g.l1*l),-1,1),s=Math.sqrt(1-c*c);az.copy(P).addScaledVector(d,-P.dot(d)).normalize();K.copy(J).addScaledVector(d,c*g.l1).addScaledVector(az,s*g.l1);
   aim(q1,g.r1,v0.copy(K).sub(J).normalize(),P);aim(q2,g.r2,v0.copy(t).sub(K).normalize(),P);q3.setFromEuler(e.set(q.pt,r,0,'YXZ'));
   g.t.quaternion.copy(qh).invert().multiply(q1);g.s.quaternion.copy(q1).invert().multiply(q2);g.f.quaternion.copy(q2).invert().multiply(q3)}
  return this}}
/** height of a joint above the root in the rest pose, counted from the hips */
function T3(a,i){let y=0,b=a.b[i];while(b&&b!==a.b[0]){y+=b.position.y;b=b.parent}return y}
