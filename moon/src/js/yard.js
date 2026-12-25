// The school from outside on a winter night: the first screen and the first picture of the story. The building is invented.
import*as T from'three';import{V}from'./ver.js';
const PI=Math.PI,cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]},tx=(c,a=8)=>{const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=a;return t};
let sd=5;const rn=()=>(sd=sd*16807%2147483647)/2147483647,rr=(a,b)=>a+(b-a)*rn();
const FONT='"Pretendard","Noto Sans KR","Noto Sans CJK KR","Apple SD Gothic Neo",sans-serif';
/** front of the main building, 60 x 19.4 metres; e = the lights of the building */
function front(){const K=34,W=60*K,H=Math.round(19.4*K),[c,g]=cv(W,H),[e,q]=cv(W/2,H/2),X=x=>(x+30)*K,Y=y=>H-y*K,box=(x,y,w,h,col)=>{g.fillStyle=col;g.fillRect(X(x),Y(y+h),w*K,h*K)},lit=(x,y,w,h,col)=>{q.fillStyle=col;q.fillRect(X(x)/2,Y(y+h)/2,w*K/2,h*K/2)};
 q.fillStyle='#000';q.fillRect(0,0,W,H);
 // brick
 g.fillStyle='#8a4f36';g.fillRect(0,0,W,H);for(let y=0,k=0;y<H;y+=5,k++)for(let x=-(k%2)*7;x<W;x+=14){const v=rn();g.fillStyle=v<.33?'#a5634450':v<.66?'#7a432d70':'#94573c55';g.fillRect(x+1,y+1,12.5,3.6)}
 g.fillStyle='rgba(40,22,16,.32)';for(let y=0;y<H;y+=5)g.fillRect(0,y,W,1);
 // stone base, strips of dark metal between the windows
 box(-30,0,60,3.75,'#6f6e6b');for(let x=-30;x<30;x+=1.6)for(let y=0;y<3.7;y+=.92){g.fillStyle=`rgba(${rn()<.5?'255,255,255':'0,0,0'},${(rn()*.07).toFixed(3)})`;g.fillRect(X(x),Y(y+.92),1.6*K-1.5,.92*K-1.5)}box(-30,3.7,60,.16,'#4a4946');
 const pane=(x,y,w,h,k)=>{box(x-.09,y-.09,w+.18,h+.18,'#b9bcbe');const G=g.createLinearGradient(X(x),Y(y+h),X(x+w),Y(y));G.addColorStop(0,'#33445e');G.addColorStop(.42,'#16202f');G.addColorStop(.6,'#0d141f');G.addColorStop(1,'#1a2638');g.fillStyle=G;g.fillRect(X(x),Y(y+h),w*K,h*K);
  if(rn()<.34){g.fillStyle='rgba(196,206,214,.20)';const u=rn()*.5;g.fillRect(X(x+w*u),Y(y+h),w*K*rr(.25,.5),h*K)}if(rn()<.22){g.fillStyle='rgba(214,219,222,.16)';g.fillRect(X(x),Y(y+h),w*K,h*K*rr(.25,.8))}
  g.fillStyle='rgba(168,196,232,.10)';g.beginPath();g.moveTo(X(x+w*.15),Y(y+h));g.lineTo(X(x+w*.42),Y(y+h));g.lineTo(X(x+w*.2),Y(y));g.lineTo(X(x-.0),Y(y));g.fill();
  box(x+w/2-.035,y,.07,h,'#a9adb0');g.fillStyle='rgba(0,0,0,.42)';g.fillRect(X(x),Y(y+h),w*K,5);g.fillRect(X(x),Y(y+h),4,h*K);box(x-.14,y-.17,w+.28,.09,'#d0d2d2')};
 const bays=[];for(let i=0;i<7;i++)bays.push(-28.4+i*3.35);for(let i=0;i<5;i++)bays.push(5.6+i*3.35);
 bays.forEach((x,i)=>{const w=i%3===1?1.55:2.3,o=(2.3-w)/2;for(const[a,b]of[[5.0,8.6],[12.2,15.8]]){const y0=a+1.45,h=b-a-1.45;box(x+o-.09,y0,w+.18,h,'#2f3134');for(let k=0;k<w*4;k++)box(x+o+k*.25,y0,.02,h,'#1f2123');box(x+o-.09,y0+h-.05,w+.18,.05,'#17181a')}
  for(const y of[5.0,8.6,12.2,15.8])pane(x+o,y,w,1.45,i);if(i!==1&&i!==2)pane(x+.05,1.15,2.2,1.55,i)});
 // two wide library windows on the ground floor; their light is a mesh of its own
 box(-25.3,.95,6.1,1.95,'#b9bcbe');box(-25.2,1.05,5.9,1.75,'#0c121b');
 // stair tower: glass from bottom to top
 box(-4.2,0,8.4,19.4,'#33363a');for(let j=0;j<5;j++)for(let i=0;i<5;i++){const x=-3.75+i*1.52,y=3.95+j*2.75;const G=g.createLinearGradient(0,Y(y+2.6),0,Y(y));G.addColorStop(0,'#2b3d55');G.addColorStop(1,'#101926');g.fillStyle=G;g.fillRect(X(x),Y(y+2.6),1.40*K,2.6*K);lit(x,y,1.40,2.6,j%2?'#04160f':'#072417')}
 for(let j=0;j<5;j++){const y=5.6+j*2.75;g.strokeStyle='#07090c';g.lineWidth=8;g.beginPath();g.moveTo(X(-3.6),Y(y+(j%2?1.1:-.3)));g.lineTo(X(3.6),Y(y+(j%2?-.3:1.1)));g.stroke()}
 box(-3.75,17.72,7.5,1.1,'#272a2e');
 // name of the school and the crescent of its badge
 g.fillStyle='#dfe3e2';g.font=`900 ${.92*K}px ${FONT}`;g.textBaseline='middle';g.textAlign='left';g.fillText('달그늘초등학교',X(8.2),Y(18.45));
 // roof edge, rain pipes, stains
 box(-30,19.05,60,.35,'#b4b6b4');for(const x of[-30.0,-17.2,-4.6,4.3,14.9,29.7])box(x,0,.13,19,'#8f9090');
 for(let i=0;i<70;i++){const x=rr(-30,30),y=rr(8,19),l=rr(1,5),G=g.createLinearGradient(0,Y(y),0,Y(y-l));G.addColorStop(0,'rgba(16,12,12,.30)');G.addColorStop(1,'rgba(16,12,12,0)');g.fillStyle=G;g.fillRect(X(x),Y(y),rr(3,16),l*K)}
 const G=g.createLinearGradient(0,Y(3),0,Y(0));G.addColorStop(0,'rgba(0,0,0,0)');G.addColorStop(1,'rgba(0,0,0,.5)');g.fillStyle=G;g.fillRect(0,Y(3),W,3*K);return[tx(c),tx(e)]}
/** hall wing with the big moon picture */
function wing(){const K=30,W=15*K,H=16*K,[c,g]=cv(W,H);g.fillStyle='#b9bdc0';g.fillRect(0,0,W,H);for(let x=0;x<15;x+=1.25)for(let y=0;y<16;y+=1){g.fillStyle=`rgba(${rn()<.5?'255,255,255':'30,40,60'},${(rn()*.08).toFixed(3)})`;g.fillRect(x*K,y*K,1.25*K,K)}g.strokeStyle='rgba(60,66,74,.5)';g.lineWidth=1.2;for(let x=0;x<=15;x+=1.25){g.beginPath();g.moveTo(x*K,0);g.lineTo(x*K,H);g.stroke()}for(let y=0;y<=16;y++){g.beginPath();g.moveTo(0,y*K);g.lineTo(W,y*K);g.stroke()}
 g.save();g.beginPath();g.rect(3*K,2*K,9*K,8.6*K);g.clip();g.fillStyle='#24344f';g.fillRect(0,0,W,H);g.fillStyle='#e6dcae';g.beginPath();g.arc(7.4*K,5.6*K,2.7*K,0,7);g.fill();g.fillStyle='#24344f';g.beginPath();g.arc(8.7*K,4.9*K,2.45*K,0,7);g.fill();g.fillStyle='#3a5a86';g.beginPath();g.moveTo(0,H);g.lineTo(3*K,9.4*K);g.quadraticCurveTo(6*K,7.4*K,8.4*K,9.2*K);g.quadraticCurveTo(10.4*K,7.9*K,12*K,8.7*K);g.lineTo(12*K,H);g.fill();g.restore();
 g.fillStyle='#39424d';g.fillRect(.6*K,12.4*K,13.8*K,1.3*K);g.fillStyle='#141c28';for(let i=0;i<8;i++)g.fillRect((.75+i*1.72)*K,12.55*K,1.5*K,1.0*K);const G=g.createLinearGradient(0,H*.6,0,H);G.addColorStop(0,'rgba(0,0,0,0)');G.addColorStop(1,'rgba(0,0,0,.45)');g.fillStyle=G;g.fillRect(0,0,W,H);return tx(c)}
function ground(){const S=1024,[c,g]=cv(S,S),K=S/110,X=x=>(x+55)*K,Z=z=>(z+12)*K;g.fillStyle='#4d4b47';g.fillRect(0,0,S,S);
 // play field on the right with its white lines, planting on the left, a paved way to the door
 g.fillStyle='#24402a';g.fillRect(X(8),Z(9),X(55)-X(8),Z(30)-Z(9));for(let i=0;i<9000;i++){g.fillStyle=rn()<.5?'rgba(20,50,28,.35)':'rgba(70,104,66,.22)';g.fillRect(X(8)+rn()*(X(55)-X(8)),Z(9)+rn()*(Z(30)-Z(9)),1.6,1.6)}g.strokeStyle='rgba(224,230,226,.72)';g.lineWidth=1.5;g.strokeRect(X(9.5),Z(10.5),X(50)-X(9.5),Z(28.5)-Z(10.5));g.beginPath();g.arc(X(29),Z(19.5),6*K,0,7);g.moveTo(X(29),Z(10.5));g.lineTo(X(29),Z(28.5));g.stroke();
 g.fillStyle='#2c2f26';g.fillRect(X(-32),Z(1.2),X(-6)-X(-32),Z(4.6)-Z(1.2));g.fillRect(X(6),Z(1.2),X(31)-X(6),Z(4.6)-Z(1.2));
 for(let z=0;z<46;z+=1)for(let x=-4;x<4;x+=1){const v=112+rn()*30|0;g.fillStyle=`rgb(${v},${v-5},${v-12})`;g.fillRect(X(x)+.4,Z(z)+.4,K-.8,K-.8)}
 for(let i=0;i<16000;i++){g.fillStyle=`rgba(${rn()<.5?'255,255,255':'0,0,0'},${(rn()*.09).toFixed(3)})`;g.fillRect(rn()*S,rn()*S,1.5,1.5)}
 for(let i=0;i<34;i++){const x=rn()*S,y=rn()*S,r=rr(10,50),G=g.createRadialGradient(x,y,0,x,y,r);G.addColorStop(0,'rgba(210,220,232,.13)');G.addColorStop(1,'rgba(210,220,232,0)');g.fillStyle=G;g.fillRect(x-r,y-r,2*r,2*r)}return tx(c,16)}
function sky(){const W=2048,H=1024,[c,g]=cv(W,H),HZ=846,G=g.createLinearGradient(0,0,0,HZ);G.addColorStop(0,'#070c18');G.addColorStop(.5,'#101c33');G.addColorStop(.85,'#273a57');G.addColorStop(1,'#3c4c60');g.fillStyle=G;g.fillRect(0,0,W,H);
 for(let i=0;i<620;i++){g.fillStyle=`rgba(224,232,255,${(rn()**2*.85).toFixed(3)})`;const z=.8+rn()*1.2;g.fillRect(rn()*W,rn()*620,z,z)}
 // slow clouds
 for(let i=0;i<60;i++){const x=rn()*W,y=rr(170,640),w=rr(90,330),h=w*rr(.10,.20);for(const dx of[-W,0,W]){g.save();g.translate(x+dx,y);g.scale(1,h/w);const Q=g.createRadialGradient(0,0,0,0,0,w);Q.addColorStop(0,`rgba(${rn()<.6?'52,68,98':'18,27,46'},.30)`);Q.addColorStop(1,'rgba(30,42,66,0)');g.fillStyle=Q;g.fillRect(-w,-w,2*w,2*w);g.restore()}}
 for(const[k,col,a]of[[0,'#22303c',104],[1,'#17212b',62]]){g.fillStyle=col;g.beginPath();g.moveTo(0,H);for(let i=0;i<=128;i++){const t=i/128*6.28318;g.lineTo(i*16,HZ-a-Math.sin(t*3+k*2)*26-Math.sin(t*7+k)*12-Math.sin(t*13)*5)}g.lineTo(W,H);g.fill()}
 for(let i=0;i<34;i++){const x=i*61+rn()*24,w=26+rn()*26,h=120+rn()**1.4*260;g.fillStyle=['#101824','#151f2c','#0c131c'][i%3];g.fillRect(x,HZ-h,w,h+180);g.fillStyle='rgba(150,180,215,.12)';g.fillRect(x,HZ-h,2.5,h);for(let a=0;a<w-7;a+=7)for(let b=0;b<h-8;b+=8)if(rn()<.055){g.fillStyle=rn()<.72?'rgba(255,212,146,.8)':'rgba(176,208,255,.65)';g.fillRect(x+4+a,HZ-h+5+b,3,3.6)}}
 g.fillStyle='#0a1016';g.fillRect(0,HZ+6,W,H);const t=tx(c,2);t.wrapS=T.RepeatWrapping;return t}
/** bare winter trees, all in one mesh */
function trees(list){const p=[],n=[],ix=[];const limb=(a,b,r0,r1)=>{const d=b.clone().sub(a),u=new T.Vector3(Math.abs(d.y)>.9*d.length()?1:0,Math.abs(d.y)>.9*d.length()?0:1,0).cross(d).normalize(),w=d.clone().cross(u).normalize(),k=p.length/3,N=4;for(const[q,r]of[[a,r0],[b,r1]])for(let i=0;i<N;i++){const t=i/N*6.2832,v=u.clone().multiplyScalar(Math.cos(t)).addScaledVector(w,Math.sin(t));n.push(v.x,v.y,v.z);p.push(q.x+v.x*r,q.y+v.y*r,q.z+v.z*r)}for(let i=0;i<N;i++){const j=(i+1)%N;ix.push(k+i,k+j,k+N+j,k+i,k+N+j,k+N+i)}};
 const grow=(a,d,l,r,lv)=>{const b=a.clone().addScaledVector(d,l);limb(a,b,r,r*.68);if(lv<=0)return;const m=lv>3?2:lv>1?3:2;for(let i=0;i<m;i++){const s=lv>3?.42:.62,e=d.clone().add(new T.Vector3(rr(-s,s),rr(-.12,.34),rr(-s,s))).normalize();grow(b,e,l*rr(.66,.86),r*.66,lv-1)}};
 for(const[x,z,h]of list)grow(new T.Vector3(x,0,z),new T.Vector3(rr(-.05,.05),1,rr(-.05,.05)).normalize(),h*.27,h*.017,5);
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('normal',new T.Float32BufferAttribute(n,3));g.setIndex(p.length/3>65535?new T.Uint32BufferAttribute(ix,1):ix);return new T.Mesh(g,new T.MeshLambertMaterial({color:0x4a3f38}))}
export function buildYard(){const gates=[],s=new T.Scene();s.fog=new T.FogExp2(0x131d2f,.0088);const L=(c,o={})=>new T.MeshLambertMaterial({color:c,...o}),put=(g,m,x,y,z,ry=0,sh=1)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.rotation.y=ry;o.castShadow=!!sh;o.receiveShadow=true;s.add(o);return o},B=(w,h,d)=>new T.BoxGeometry(w,h,d);
 const[fm,fe]=front(),br=L(0x5f3a2a),gy=L(0x55565a),dk=L(0x1c1f23),st=L(0x8b8c8a);
 put(B(60,19.4,16),br,0,9.7,-8.02,0,0);const f=put(new T.PlaneGeometry(60,19.4),L(0xffffff,{map:fm,emissiveMap:fe,emissive:0xffffff}),0,9.7,0,0,0);
 put(B(15,16,20),L(0xaab0b6),37.6,8,-6,0,0);put(new T.PlaneGeometry(15,16),L(0xffffff,{map:wing()}),37.6,8,4.02,0,0);
 // glazed tower stands a little forward, with canopy, steps and door
 put(B(9.6,.34,3.6),dk,0,3.62,1.8);for(const x of[-4.4,4.4])put(B(.42,3.5,.42),st,x,1.75,3.2);for(let i=0;i<3;i++)put(B(9.4-i*.5,.16,3.7-i*.55),st,0,.08+i*.16,1.9-i*.27,0,0);
 {const[c,g]=cv(512,256);g.fillStyle='#0b1016';g.fillRect(0,0,512,256);for(let i=0;i<4;i++){const G=g.createLinearGradient(i*128,0,i*128+128,256);G.addColorStop(0,'#26364c');G.addColorStop(1,'#0a1017');g.fillStyle=G;g.fillRect(i*128+6,6,116,244)}g.fillStyle='#9ea3a6';for(let i=0;i<=4;i++)g.fillRect(i*128-3,0,6,256);g.fillRect(0,0,512,7);for(const x of[240,262])g.fillRect(x,120,9,56);g.fillStyle='#1d8a58';g.fillRect(222,16,68,26);g.fillStyle='#dff6ea';g.font=`900 19px ${FONT}`;g.textAlign='center';g.fillText('비상구',256,36);put(new T.PlaneGeometry(6.4,3.0),new T.MeshBasicMaterial({map:tx(c),color:0xc3cdd6}),0,1.98,.06,0,0)}
 // the old clock that stands still
 {const[c,g]=cv(128,128);g.fillStyle='#e8e2cc';g.beginPath();g.arc(64,64,60,0,7);g.fill();g.strokeStyle='#22262b';g.lineWidth=6;g.stroke();for(let i=0;i<12;i++){const a=i/12*6.2832;g.lineWidth=i%3?2.5:6;g.beginPath();g.moveTo(64+Math.sin(a)*46,64-Math.cos(a)*46);g.lineTo(64+Math.sin(a)*53,64-Math.cos(a)*53);g.stroke()}const hand=(a,l,w)=>{g.lineWidth=w;g.beginPath();g.moveTo(64,64);g.lineTo(64+Math.sin(a)*l,64-Math.cos(a)*l);g.stroke()};hand(11.67/12*6.2832,28,7);hand(40/60*6.2832,42,4.5);const t=tx(c);const m=put(new T.CircleGeometry(.98,40),new T.MeshBasicMaterial({map:t,color:0xb9b49c}),0,18.28,.09,0,0);m.renderOrder=1}
 // the windows that are not dark: the library on the ground floor, and one that should be
 const glow=(w,h,x,y,col)=>{const[c,g]=cv(256,96),G=g.createRadialGradient(150,80,4,140,70,190);G.addColorStop(0,'rgba(255,255,255,1)');G.addColorStop(.35,'rgba(255,255,255,.5)');G.addColorStop(1,'rgba(255,255,255,.05)');g.fillStyle=G;g.fillRect(0,0,256,96);g.globalCompositeOperation='destination-out';for(let i=1;i<5;i++)g.fillRect(i*51-2,0,4,96);g.fillRect(0,30,256,3);const m=put(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:tx(c),color:col,transparent:true,blending:T.AdditiveBlending,depthWrite:false}),x,y,.05,0,0);return m},lib=glow(5.9,1.75,-22.25,1.93,0xffb35c),odd=glow(2.3,1.45,-17.2,16.52,0x8fd6c0);
 const who=(()=>{const[c,g]=cv(192,160),G=g.createRadialGradient(110,60,6,96,80,130);G.addColorStop(0,'rgba(255,255,255,.95)');G.addColorStop(1,'rgba(255,255,255,.12)');g.fillStyle=G;g.fillRect(0,0,192,160);g.globalCompositeOperation='destination-out';g.fillRect(93,0,7,160);g.fillStyle='#000';g.beginPath();g.ellipse(62,70,15,19,0,0,7);g.fill();g.beginPath();g.moveTo(46,66);g.lineTo(42,118);g.lineTo(82,118);g.lineTo(78,66);g.fill();g.beginPath();g.moveTo(34,160);g.quadraticCurveTo(36,104,62,102);g.quadraticCurveTo(88,104,90,160);g.fill();const m=put(new T.PlaneGeometry(1.55,1.45),new T.MeshBasicMaterial({map:tx(c),color:0,transparent:true,blending:T.AdditiveBlending,depthWrite:false}),-13.85,9.33,.05,0,0);m.visible=false;return m})();
 // grounds
 const gr=put(new T.PlaneGeometry(110,110).rotateX(-PI/2),L(0xffffff,{map:ground()}),0,0,43,0,0);
 // wall, fence and gate
 for(const q of[-1,1]){put(B(1.05,2.7,1.05),st,q*4.1,1.35,34);put(B(1.25,.18,1.25),gy,q*4.1,2.79,34);put(B(28,.7,.42),gy,q*18.6,.35,34)}
 {const n=2*92,b=new T.InstancedMesh(B(.045,1.5,.045),dk,n),m=new T.Matrix4();let k=0;for(const q of[-1,1])for(let i=0;i<92;i++)b.setMatrixAt(k++,m.makeTranslation(q*(4.8+i*.30),1.45,34));b.castShadow=true;s.add(b);for(const q of[-1,1])for(const y of[.95,2.12])put(B(27.6,.06,.07),dk,q*18.5,y,34)}
 {const g=new T.Group();for(let i=0;i<9;i++){const o=new T.Mesh(B(.05,1.55,.05),dk);o.position.set(i*.36,.90,0);o.castShadow=true;g.add(o)}for(const y of[.2,1.6]){const o=new T.Mesh(B(2.95,.07,.08),dk);o.position.set(1.44,y,0);g.add(o)}g.position.set(-3.55,0,34);g.rotation.y=.95;s.add(g);const h=g.clone();h.position.set(3.55,0,34);h.rotation.y=PI-.30;s.add(h);gates.push(g,h)}
 {const[c,g]=cv(160,512);const G=g.createLinearGradient(0,0,160,512);G.addColorStop(0,'#6b5a34');G.addColorStop(.5,'#8d7747');G.addColorStop(1,'#574828');g.fillStyle=G;g.fillRect(0,0,160,512);g.strokeStyle='#2a2213';g.lineWidth=6;g.strokeRect(8,8,144,496);g.fillStyle='#1b160c';g.font=`900 66px ${FONT}`;g.textAlign='center';g.textBaseline='middle';[...'달그늘초등학교'].forEach((k,i)=>g.fillText(k,80,48+i*69));put(new T.PlaneGeometry(.56,1.79),L(0xffffff,{map:tx(c)}),-4.1,1.52,34.54,0,0)}
 // trees and lamps
 const tr=trees([[-12.6,24,7.6],[-21,16,9],[-7.4,8.6,6.4],[7.0,7.2,6.2],[14.6,7.4,7],[-15.6,6.6,6.6],[23.6,6.8,6.4],[10.2,40.4,8.6],[-13.4,40.8,9.4]]);tr.castShadow=true;tr.receiveShadow=true;s.add(tr);
 const lamps=[];for(const[x,z]of[[-6.4,29.5],[6.6,18]]){put(new T.CylinderGeometry(.05,.075,4.4,8),dk,x,2.2,z);put(B(.72,.09,.26),dk,x+(x<0?.3:-.3),4.42,z);const b=new T.Mesh(B(.56,.05,.2),new T.MeshBasicMaterial({color:0xffd9a2}));b.position.set(x+(x<0?.33:-.33),4.36,z);s.add(b);const l=new T.PointLight(0xffc383,0,22,1.5);l.position.set(b.position.x,4.15,z);s.add(l);lamps.push({b,l})}
 // sky
 const D=(g,o,x=0,y=0,z=0)=>{const m=new T.Mesh(g,new T.MeshBasicMaterial({fog:false,toneMapped:false,...o}));m.position.set(x,y,z);s.add(m);return m};const dome=D(new T.CylinderGeometry(170,170,220,64,1,true),{map:sky(),side:T.BackSide,color:0xd2dae6},0,71,20);D(new T.CircleGeometry(172,40).rotateX(PI/2),{color:0x070c18},0,180,20);
 const mp=new T.Vector3(52,74,-118),face=o=>o.lookAt(0,3,42);face(D(new T.CircleGeometry(8.6,56),{color:0xf7f1da},...mp.toArray()));{const[c,g]=cv(256,256),H=g.createRadialGradient(128,128,16,128,128,128);H.addColorStop(0,'rgba(214,226,246,.80)');H.addColorStop(.3,'rgba(150,178,220,.26)');H.addColorStop(1,'rgba(110,140,190,0)');g.fillStyle=H;g.fillRect(0,0,256,256);face(D(new T.PlaneGeometry(104,104),{map:tx(c),transparent:true,depthWrite:false,blending:T.AdditiveBlending},mp.x*.99,mp.y*.99,mp.z*.985))}
 // light: moon from the front left so that the bricks can be read, a cold sky, one lamp that is about to die
 s.add(new T.HemisphereLight(0x5b78ac,0x14181e,1.55));const moon=new T.DirectionalLight(0xb7cbf0,1.75);moon.position.set(-34,40,52);moon.target.position.set(0,4,8);moon.castShadow=true;moon.shadow.mapSize.set(2048,2048);{const c=moon.shadow.camera;c.left=-46;c.right=46;c.top=34;c.bottom=-30;c.near=1;c.far=150}moon.shadow.bias=-.0008;moon.shadow.normalBias=.06;moon.shadow.autoUpdate=false;moon.shadow.needsUpdate=true;s.add(moon,moon.target);
 // fine snow
 const N=520,sp=new Float32Array(N*3),sv=[];for(let i=0;i<N;i++){sp[i*3]=rr(-17,17);sp[i*3+1]=rr(0,13);sp[i*3+2]=rr(-14,14);sv.push([rr(.35,.8),rr(0,6.28),rr(.5,1.4)])}const sg=new T.BufferGeometry();sg.setAttribute('position',new T.BufferAttribute(sp,3));const[dc,dg]=cv(32,32),q=dg.createRadialGradient(16,16,1,16,16,15);q.addColorStop(0,'#fff');q.addColorStop(1,'rgba(255,255,255,0)');dg.fillStyle=q;dg.fillRect(0,0,32,32);const snow=new T.Points(sg,new T.PointsMaterial({map:tx(dc,1),size:.085,transparent:true,depthWrite:false,color:0xcfdcf0,opacity:.8}));snow.frustumCulled=false;s.add(snow);
 const Y={scene:s,t:0,fl:1,gates,moon,lamps,sz:-13};
 /** k = how bright the library window is */
 Y.update=(dt,cam,k=1)=>{const t=Y.t+=dt;dome.rotation.y=t*.0016;for(let i=0;i<N;i++){const v=sv[i],j=i*3;sp[j+1]-=v[0]*dt;sp[j]+=(.22+Math.sin(t*v[2]+v[1])*.25)*dt;if(sp[j+1]<0)sp[j+1]=13;if(sp[j]>17)sp[j]=-17}sg.attributes.position.needsUpdate=true;snow.position.set(cam.position.x,0,cam.position.z+Y.sz);
  const a=Math.sin(t*1.7)+Math.sin(t*5.3)*.6+Math.sin(t*23)*.35;Y.fl+=((a>1.35?.12:1)-Y.fl)*Math.min(1,dt*22);lamps[0].l.intensity=34*Y.fl;lamps[0].b.material.color.setRGB(1*Y.fl+.05,.78*Y.fl+.05,.5*Y.fl+.05);lamps[1].l.intensity=9;
  lib.material.color.setRGB(1,.66,.32).multiplyScalar(k*(.40+.10*Math.sin(t*2.1)+.05*Math.sin(t*9.7)));const o=Math.max(0,Math.sin(t*.37-1.1)-.55)*1.4;odd.material.color.setRGB(.46,.82,.70).multiplyScalar(o*(Math.sin(t*31)>-.6?1:.2))};
 /** somebody stands at a window that ought to be empty. v = light behind them */
 Y.who=v=>{who.visible=v>0;who.material.color.setRGB(.62,.88,.74).multiplyScalar(v*.62)};
 Y.dispose=()=>s.traverse(o=>{if(o.geometry)o.geometry.dispose();const m=o.material;if(m){for(const k of['map','emissiveMap'])if(m[k])m[k].dispose();m.dispose()}});
 return Y}
