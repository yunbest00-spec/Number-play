// Walking on real feet. A foot that carries weight stays where it stands in the world; the other one swings to where the body will be.
// Pelvis height, sway and turn follow from the feet, and the legs are solved from hip to ankle. Nothing slides.
import*as T from'three';
const PI=Math.PI,TAU=2*PI,cl=(x,a,b)=>x<a?a:x>b?b:x,sm=x=>{x=cl(x,0,1);return x*x*(3-2*x)},wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),ex=(k,dt)=>1-Math.exp(-k*dt),mix=(a,b,k)=>a+(b-a)*k;
/** len = step length at a speed, duty = share of a cycle a foot is down, lift = height of the swinging ankle, wid = half the width of the track,
 *  rel = how much the swinging foot keeps to the body instead of hurrying to its landing place, drop = knees bent, bob = rise over the standing leg (minus: sinks into it), roll = push from the toes, sway/list/yaw = pelvis */
export const KIND={
 walk:{rel:0.30,len:v=>.472*Math.sqrt(v),duty:v=>.625-.03*v,lift:.050,wid:.050,drop:.024,bob:.011,roll:.62,strike:.30,sway:.020,list:.050,yaw:.105,ahead:.5},
 sneak:{rel:0.35,len:v=>.33+.13*v,duty:()=>.66,lift:.085,wid:.075,drop:.085,bob:.004,roll:.34,strike:-.16,sway:.032,list:.03,yaw:.07,ahead:.5},
 crouch:{rel:0.30,len:v=>.24+.13*v,duty:()=>.64,lift:.060,wid:.095,drop:.275,bob:.004,roll:.55,strike:0,sway:.026,list:.03,yaw:.07,ahead:.45},
 run:{rel:0.62,len:v=>.37+.185*v,duty:v=>.415-.026*v,lift:.255,wid:.034,drop:.050,bob:-.030,roll:.95,strike:.10,sway:.010,list:.055,yaw:.15,ahead:.37},
 heavy:{rel:0.30,len:v=>.485*Math.sqrt(v),duty:()=>.64,lift:.060,wid:.105,drop:.040,bob:.020,roll:.42,strike:.22,sway:.052,list:.075,yaw:.12,ahead:.5},
 charge:{rel:0.50,len:v=>.36+.150*v,duty:()=>.42,lift:.15,wid:.085,drop:.085,bob:-.026,roll:.70,strike:.12,sway:.030,list:.07,yaw:.16,ahead:.42},
 drag:{rel:0.20,len:v=>.40*Math.sqrt(v),duty:()=>.70,lift:.022,wid:.060,drop:.045,bob:.006,roll:.40,strike:-.05,sway:.040,list:.085,yaw:.14,ahead:.42}};
const q0=new T.Quaternion(),q1=new T.Quaternion(),q2=new T.Quaternion(),q3=new T.Quaternion(),qh=new T.Quaternion(),e=new T.Euler(),M=new T.Matrix4(),bA=new T.Matrix4(),v0=new T.Vector3(),ax=new T.Vector3(),ay=new T.Vector3(),az=new T.Vector3(),J=new T.Vector3(),K=new T.Vector3(),F=new T.Vector3(),P=new T.Vector3(),d=new T.Vector3();
/** turns the rest direction of a bone (and its front) into a wanted direction with the front towards p */
function aim(out,rest,dir,p){ay.copy(dir);az.copy(p).addScaledVector(ay,-p.dot(ay)).normalize();ax.crossVectors(ay,az);bA.makeBasis(ax,ay,az);q0.setFromRotationMatrix(bA);return out.copy(q0).multiply(rest)}
const restOf=v=>{const y=v.clone().normalize(),z=new T.Vector3(0,0,1).addScaledVector(y,-y.z).normalize(),x=new T.Vector3().crossVectors(y,z);return new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z)).invert()};
export class Gait{
 constructor(a){this.a=a;const b=a.b;this.L=[[12,13,14],[15,16,17]].map(([t,s,f],i)=>{const T_=b[t],S=b[s],F_=b[f];return{t:T_,s:S,f:F_,l1:S.position.length(),l2:F_.position.length(),r1:restOf(S.position),r2:restOf(F_.position),side:i?-1:1}});
  this.len=this.L[0].l1+this.L[0].l2;this.ah=Math.max(.045,a.hipY+T3(a,14));this.f=[0,1].map(()=>({x:0,y:0,z:0,r:0,sw:0,u:0,x0:0,y0:0,z0:0,r0:0,p:0,ex:0,h:0,pt:0}));this.ph=0;this.on=0;this.v=[0,0];this.dp=0;this.sx=0;this.new=1;this.t=Math.random()*20;this.w=1;this.hit=0;this.acc=0;this.sw=0}
 /** where a foot rests when one stands still */
 home(i,X,Z,R,w,o){const s=i?-1:1,k=this.S;o.x=X+Math.cos(R)*s*w*k+Math.sin(R)*(i?.018:-.012)*k;o.z=Z-Math.sin(R)*s*w*k+Math.cos(R)*(i?.018:-.012)*k;o.r=R+s*.13;return o}
 reset(X,Y,Z,R,g){this.on=0;this.v[0]=this.v[1]=0;this.f.forEach((f,i)=>{this.home(i,X,Z,R,.078,f);f.y=g?g(f.x,f.z,Y):Y;f.sw=0;f.pt=0;f.h=0});this.new=0}
 /** call after the upper body has been set. kind = name in KIND; o.ground(x,z,y) = height of the floor; o.air = off the ground; o.speed = walk on the spot */
 step(dt,kind,o={}){const a=this.a,rt=a.root,S=this.S=rt.scale.y,X=rt.position.x,Y=rt.position.y,Z=rt.position.z,R=rt.rotation.y,D_=KIND[kind]||KIND.walk;dt=Math.max(dt,1e-4);this.hit=0;this.t+=dt;
  let mx=X-this.X,mz=Z-this.Z;const far=Math.hypot(mx,mz);if(this.new||!(far<13*dt+.12)||Math.abs(Y-this.Y)>1.2){this.reset(X,Y,Z,R,o.ground);mx=mz=0;this.dp=D_.drop}this.X=X;this.Y=Y;this.Z=Z;const yr=wrap(R-(this.R??R))/dt;this.R=R;this.yr=(this.yr||0)+(cl(yr,-8,8)-(this.yr||0))*ex(9,dt);
  if(o.speed>.05&&far<.2*o.speed*dt){const s=o.speed*dt;mx=Math.sin(R)*s;mz=Math.cos(R)*s;for(const f of this.f){f.x-=mx;f.z-=mz;f.x0-=mx;f.z0-=mz}}
  const V=this.v,k=ex(o.air?4:15,dt),ox=V[0],oz=V[1];V[0]+=(mx/dt-V[0])*k;V[1]+=(mz/dt-V[1])*k;const sp=Math.hypot(V[0],V[1]),f=this.f;this.sp=sp;this.acc+=(((V[0]-ox)*Math.sin(R)+(V[1]-oz)*Math.cos(R))/dt-this.acc)*ex(7,dt);
  const O=this.O=this.O||{d:0};O.d=0;if(o.ground&&!o.air)o.ground(X,Z,Y,O);const sd=O.d,lq=sd?sd*(sp>2.1?2:1):Math.max(.16,D_.len(Math.max(.05,sp/S))*S*this.len/.68),dq=cl(D_.duty(sp),.28,.74),kq=this.on?ex(11,dt):1;const ls=this.ls=mix(this.ls||lq,lq,kq),D=this.du=mix(this.du||dq,dq,kq),ahd=this.ahd=mix(this.ahd||D_.ahead,D_.ahead,kq),rate=sp/(2*ls),mv=!o.air&&(this.on?sp>.13:sp>.24),W=D_.wid*S;
  if(o.air){this.on=0;f.forEach((q,i)=>{q.sw=1;q.u=.5;const s=i?-1:1,fw=(i?-.10:.17)*S;const tx=X+Math.cos(R)*s*.07*S+Math.sin(R)*fw,tz=Z-Math.sin(R)*s*.07*S+Math.cos(R)*fw,c=ex(16,dt);q.x+=(tx-q.x)*c;q.z+=(tz-q.z)*c;q.x0=q.x;q.z0=q.z;q.y=Y;q.h+=((i?.10:.19)*S-q.h)*c;q.pt+=(.45-q.pt)*c;q.r=R;q.st=1})}
  else if(mv){const ux=V[0]/sp,uz=V[1]/sp;if(!this.on){const h=f.map(q=>(q.x-X)*ux+(q.z-Z)*uz),i=f[0].sw?0:f[1].sw?1:h[0]+(yr>1?.03:0)<h[1]?0:1;
    // the first step is a short one: the standing leg is already half way through its turn
    this.ph=((D*.42+.5-.5*i)%1+1)%1;f.forEach(q=>{if(q.sw)q.sw=2});if(!f[i].sw)f[i].go=1;this.on=1}
   // the cycle listens to the feet: a standing foot that has fallen too far behind hurries the next step, one that is still in front slows it down
   let er=0,hu=0;f.forEach((q,i)=>{if(q.sw)return;const c=((this.ph+.5*i)%1)/D;if(c>1.3)return;const have=((q.x-X)*ux+(q.z-Z)*uz)/(2*ls),want=D*(ahd-c),d_=want-have;if(Math.abs(d_)>Math.abs(er))er=d_;const ov=Math.hypot(q.x-X,q.z-Z)/(2*ls)-D*.62;if(ov>0&&c>.12){er=Math.max(er,0)+ov*2.2;hu=1}});
   const dph=cl(rate*dt+er*ex(9,dt),rate*dt*.45,rate*dt*(hu?2.7:1.9)+.002);this.ph+=dph;this.ph%=1;
   f.forEach((q,i)=>{const p=(this.ph+.5*i)%1,s=i?-1:1;q.st=0;const pr=((p-dph)%1+1)%1,wrapd=p<pr;
    if(!q.sw&&(p>=D&&p>.3||q.go)&&!wrapd){q.sw=1;q.go=0;q.u=0;q.x0=q.x;q.y0=q.y;q.z0=q.z;q.r0=q.r;q.rx=q.x-X;q.rz=q.z-Z;q.p0=q.pt;q.h0=0}
    else if(q.sw===2){q.sw=1;q.u=Math.min(q.u||0,.5)*.6;q.x0=q.x;q.y0=q.y;q.z0=q.z;q.r0=q.r;q.rx=q.x-X;q.rz=q.z-Z;q.p0=q.pt;q.h0=q.h;q.u=0}
    if(q.sw&&!wrapd){const left=1-pr;q.u=cl(q.u+(1-q.u)*Math.min(1,dph/Math.max(1e-4,left)),0,1);const u=q.u,tr=(1-p)/rate+D/rate*ahd,k_=sm(u),hd=Math.abs(wrap(Math.atan2(V[0],V[1])-R)),tw=W*(hd>.6&&hd<2.5?1.7:1),lx=V[0]*D/rate*ahd+Math.cos(R)*s*tw,lz=V[1]*D/rate*ahd-Math.sin(R)*s*tw,tx=X+V[0]*tr+Math.cos(R)*s*tw,tz=Z+V[1]*tr-Math.sin(R)*s*tw,rl=D_.rel;
     q.x=mix(mix(q.x0,tx,k_),X+mix(q.rx,lx,k_),rl);q.z=mix(mix(q.z0,tz,k_),Z+mix(q.rz,lz,k_),rl);let fx=tx,fz=tz,ty=Y;if(o.ground){if(q.fix&&u>.3){fx=q.fx;fz=q.fz;ty=q.fy}else{O.d=0;ty=o.ground(tx,tz,Y,O);if(O.d){const al=O.ux*(O.x-tx)+O.uz*(O.z-tz),a_=Math.sign(O.ux*ux+O.uz*uz)||1;fx=tx+O.ux*(al-.035*a_);fz=tz+O.uz*(al-.035*a_);q.fix=1;q.fx=fx;q.fz=fz;q.fy=ty}else q.fix=0}}
     if(q.fix){q.x=mix(q.x0,fx,k_);q.z=mix(q.z0,fz,k_)}if(u<.02||q.gy==null)q.gy=ty;q.gy+=(ty-q.gy)*(u>.9?1:ex(22,dt));ty=q.gy;q.y=mix(q.y0,ty,ty<q.y0-.03?sm((u-.30)/.70):sm(u*1.35));q.r=q.r0+wrap(R+s*.07-q.r0)*k_;
     q.h=(D_.lift*S*Math.min(1,.45+sp*.42)*Math.sin(PI*Math.pow(u,.82))**1.15+Math.max(0,ty-q.y0)*Math.sin(PI*u)*.20)+(q.h0||0)*(1-sm(u*2));q.pt=u<.55?Math.max(D_.roll*sm(u*6)*(1-sm(u/.55)),q.p0*(1-sm(u/.4))):-D_.strike*sm((u-.5)/.42)}
    else{if(q.sw){q.sw=0;this.hit=i+1;q.y=o.ground?o.ground(q.x,q.z,Y):Y}const c=p/D;q.h=0;q.u=0;q.pt=c<.16?Math.min(q.pt,0)*(1-sm(c/.16)):c>.60?Math.max(q.pt,D_.roll*sm((c-.60)/.42)):q.pt*(1-ex(16,dt))}})}
  else{this.on=0;const n=this.n=this.n||[{},{}];let worst=-1,wd=0;f.forEach((q,i)=>{const h=this.home(i,X,Z,R,D_.wid<.07?.078:D_.wid*1.08,n[i]);if(q.sw){if(!q.st){q.x0=q.x;q.y0=q.y;q.z0=q.z;q.r0=q.r;q.h0=q.h;q.p0=q.pt;q.st=1;q.u=0}q.u=Math.min(1,q.u+dt/(q.du||.27));const u=q.u,k_=sm(u);q.x=mix(q.x0,h.x,k_);q.z=mix(q.z0,h.z,k_);q.r=q.r0+wrap(h.r-q.r0)*k_;const ty=o.ground?o.ground(h.x,h.z,Y):Y;q.y=mix(q.y0,ty,k_);q.h=mix(q.h0||0,0,sm(u*1.6))+.036*S*Math.sin(PI*u);q.pt=(q.p0||0)*(1-sm(u*1.5))+.22*Math.sin(PI*u)*(1-u);if(u>=1){q.sw=0;q.st=0;q.h=0;q.pt=0;this.hit=i+1;this.soft=1}}
    else{q.pt*=1-ex(12,dt);q.h=0;const m=Math.hypot(q.x-h.x,q.z-h.z)/S+Math.abs(wrap(q.r-h.r))*.17;if(m>wd){wd=m;worst=i}}});
   if(worst>=0&&wd>.085&&!f[0].sw&&!f[1].sw&&!o.still){const q=f[worst];q.sw=1;q.st=0;q.h=0;q.pt=0;q.du=cl(.34-wd*.35,.17,.30)}
   if(o.still)f.forEach((q,i)=>{this.home(i,X,Z,R,.078,q);q.y=Y;q.sw=0;q.pt=0;q.h=0})}
  // ---- pelvis
  this.w+=((mv?1:0)-this.w)*ex(9,dt);const w=this.w,A=cl(sp/(D_===KIND.run||D_===KIND.charge?3.6:1.35),.35,1.15),ph=this.ph*TAU,md=ph-PI*D,cm=Math.cos(md),c2=Math.cos(2*md),cs=Math.cos(ph);
  // standing: the weight goes slowly from one leg to the other
  this.is=this.is||1;this.it=(this.it??3)-dt;if(this.it<0){this.it=3.5+Math.random()*6;this.is=-this.is}this.iw=(this.iw||0)+((o.calm===0?0:this.is)-(this.iw||0))*ex(1.7,dt);const iw=this.iw*(1-w)*(D_.drop>.06?.4:1);
  let sx=D_.sway*A*cm*w+iw*.021,list=D_.list*A*cm*w+iw*.034,yaw=-D_.yaw*A*cs*w+iw*.03;
  this.dp+=(D_.drop+(o.sink||0)-(sd?.035:0)-this.dp)*ex(9,dt);this.ld=Math.max(0,(this.ld||0)-dt*2.6);if(this.was&&!o.air)this.ld=cl(o.fall??.8,.35,1);this.was=o.air;
  const br=Math.sin(this.t*1.7),L_=this.len;let hy=a.hipY-this.dp*L_/.68-Math.sin(Math.min(1,this.ld)*PI)*.085+D_.bob*A*c2*w-Math.abs(iw)*.006+br*.0012,hz=a.hipZ+(o.hz||0)-(D_.drop>.2?.045:0)+cl(this.acc*.004,-.02,.02);
  const lean=(o.lean||0)+cl(this.acc*.016,-.10,.10),bank=cl(-this.yr*Math.min(sp,3)*.022,-.11,.11)*(sp>.5?1:0),H=a.b[0];this.lean=lean;this.bank=bank;this.yaw=yaw;this.list=list;
  H.rotation.set((o.pitch||0)+lean*.4,yaw+(o.turn||0),list+bank*.4);const cR=Math.cos(R),sR=Math.sin(R);
  // ankles in the space of the figure
  const tl=.105,ah=this.ah,T_=this.T_=this.T_||[new T.Vector3(),new T.Vector3()];f.forEach((q,i)=>{const X_=(q.x-X)/S,Z_=(q.z-Z)/S,lx=X_*cR-Z_*sR,lz=X_*sR+Z_*cR,r=wrap(q.r-R),pt=q.pt,sn=Math.sin(pt),cn=Math.cos(pt);let fw,up;if(pt>=0){fw=tl-tl*cn+ah*sn;up=tl*sn+ah*cn}else{fw=-.01*sn;up=ah-.040*sn}T_[i].set(lx+Math.sin(r)*fw,(q.y-Y+q.h)/S+up,lz+Math.cos(r)*fw)});
  // a leg that would be too short: first the heel comes up, then the pelvis sinks a little
  H.position.set(sx,hy,hz);H.updateMatrix();for(let i=0;i<2;i++){const q=f[i],t=T_[i];if(q.sw)continue;J.copy(this.L[i].t.position).applyMatrix4(H.matrix);if(q.pt<0||t.z>J.z+.02&&!(sp<.3))continue;const lm=L_*.985;let n=0,pt=q.pt;while(t.distanceTo(J)>lm&&pt<1.0&&n++<20){pt+=.05;const r=wrap(q.r-R),X_=(q.x-X)/S,Z_=(q.z-Z)/S,lx=X_*cR-Z_*sR,lz=X_*sR+Z_*cR,fw=tl-tl*Math.cos(pt)+ah*Math.sin(pt);t.set(lx+Math.sin(r)*fw,(q.y-Y)/S+tl*Math.sin(pt)+ah*Math.cos(pt),lz+Math.cos(r)*fw)}q.pt=pt}
  const LM=L_*.988;for(let n=0;n<2;n++){H.position.set(sx,hy,hz);H.updateMatrix();let low=0;for(let i=0;i<2;i++){J.copy(this.L[i].t.position).applyMatrix4(H.matrix);const t=T_[i],h2=LM*LM-(t.x-J.x)**2-(t.z-J.z)**2,y=t.y+Math.sqrt(Math.max(.02,h2));const q=f[i],kw=q.sw?(this.on?sm((q.u-.55)/.45):0):1;low=Math.max(low,(J.y-y)*kw)}if(low<=0)break;hy-=low}hy=Math.max(hy,a.hipY-(this.dp+.15)*L_/.68)
  this.hy=this.hy==null||this.fresh?hy:this.hy+(hy-this.hy)*ex(o.air?16:26,dt);this.fresh=0;H.position.set(sx,this.hy,hz);H.updateMatrix();qh.copy(H.quaternion);
  // ---- legs
  for(let i=0;i<2;i++){const g=this.L[i],q=f[i],r=wrap(q.r-R),t=F.copy(T_[i]);J.copy(g.t.position).applyMatrix4(H.matrix);d.copy(t).sub(J);let l=d.length();const mxl=(g.l1+g.l2)*.997;if(l>mxl){d.multiplyScalar(mxl/l);l=mxl;t.copy(J).add(d)}d.normalize();
   P.set(Math.sin(r*.7+g.side*(.05+(D_.drop>.2?.16:0))),.12,Math.cos(r*.7+g.side*.05));const c=cl((g.l1*g.l1+l*l-g.l2*g.l2)/(2*g.l1*l),-1,1),s=Math.sqrt(1-c*c);az.copy(P).addScaledVector(d,-P.dot(d)).normalize();K.copy(J).addScaledVector(d,c*g.l1).addScaledVector(az,s*g.l1);
   aim(q1,g.r1,v0.copy(K).sub(J).normalize(),P);aim(q2,g.r2,v0.copy(t).sub(K).normalize(),P);q3.setFromEuler(e.set(q.pt,r,0,'YXZ'));
   g.t.quaternion.copy(qh).invert().multiply(q1);g.s.quaternion.copy(q1).invert().multiply(q2);g.f.quaternion.copy(q2).invert().multiply(q3)}
  return this}}
/** height of a joint above the root in the rest pose, counted from the hips */
function T3(a,i){let y=0,b=a.b[i];while(b&&b!==a.b[0]){y+=b.position.y;b=b.parent}return y}
/** arm swing and counter turn of the trunk for the pose of this frame */
export const beat=g=>{const c=Math.cos(g.ph*TAU+.35),s=Math.sin(g.ph*TAU+.35);return{c,s,w:g.w,sp:g.sp||0}};
