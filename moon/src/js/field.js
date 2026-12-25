// The yard as a part of the game: the scenery of the first screen, now with furniture, a sliding gate and things to hide behind
import*as T from'three';import*as L from'./level.js';import{buildProps,Emit}from'./props.js';import{flatProbe}from'./world.js';import{weather}from'./weather.js';
const box=(w,h,d)=>new T.BoxGeometry(w,h,d),lam=c=>weather(new T.MeshLambertMaterial({color:c}));
export function openField(scene,Y,{atlas,mk}){const root=new T.Group(),was=[...Y.scene.children],fog=scene.fog,add=new T.Group();for(const o of was)root.add(o);root.add(add);scene.add(root);scene.fog=Y.scene.fog.clone();scene.fog.density=.017;Y.sz=0;for(const g of Y.gates)g.visible=false;
 // light that reaches a figure from the open sky: east, west, up, down, south, north
 flatProbe([[.030,.038,.055],[.075,.092,.125],[.070,.088,.125],[.014,.016,.020],[.080,.098,.135],[.020,.026,.040]]);
 const pr=buildProps(),pm=weather(new T.MeshLambertMaterial({map:atlas,vertexColors:true})),m=new T.Mesh(mk(pr),pm);m.castShadow=m.receiveShadow=true;add.add(m);
 const put=(g,q,x,y,z,ry=0)=>{const o=new T.Mesh(g,q);o.position.set(x,y,z);o.rotation.y=ry;o.castShadow=o.receiveShadow=true;add.add(o);return o},dk=lam(0x1c1f23),gy=lam(0x55565a);
 // the fence goes on round the field
 const rail=(x,z,l,r)=>{put(box(l,.7,.42),gy,x,.35,z,r);for(const y of[.95,2.12])put(box(l,.06,.07),dk,x,y,z,r);const n=Math.round(l/.36),b=new T.InstancedMesh(box(.045,1.5,.045),dk,n),q=new T.Matrix4();for(let i=0;i<n;i++){const t=(i+.5)/n*l-l/2;b.setMatrixAt(i,q.makeTranslation(x+Math.cos(r)*t,1.45,z-Math.sin(r)*t))}b.castShadow=true;add.add(b)};
 rail(41.6,34,18,0);rail(50.4,17,34,Math.PI/2);rail(-30.3,17,34,Math.PI/2);rail(-5.2,37,5.4,Math.PI/2);rail(5.2,37,5.4,Math.PI/2);
 // the gate: one long leaf on a rail
 const d=L.DOORS[0],g=new T.Group(),W=7.1;for(let i=0;i<=20;i++){const o=new T.Mesh(box(.05,1.62,.05),dk);o.position.set(-W/2+i*W/20,.98,0);o.castShadow=true;g.add(o)}for(const y of[.16,.62,1.78]){const o=new T.Mesh(box(W,.08,.09),dk);o.position.y=y;o.castShadow=true;g.add(o)}
 {const c=document.createElement('canvas');c.width=256;c.height=96;const q=c.getContext('2d');q.fillStyle='#c9c2a8';q.fillRect(0,0,256,96);q.fillStyle='#7a1a14';q.font='900 40px "Pretendard","Noto Sans KR","Noto Sans CJK KR","Apple SD Gothic Neo",sans-serif';q.textAlign='center';q.textBaseline='middle';q.fillText('출입 금지',128,50);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;const q2=new T.MeshLambertMaterial({map:t});for(const k of[-1,1]){const o=new T.Mesh(new T.PlaneGeometry(.95,.36),q2);o.position.set(.9,1.15,k*.07);o.rotation.y=k<0?Math.PI:0;g.add(o)}}
 g.position.set(d.p,0,d.c);add.add(g);put(box(15,.03,.12),lam(0x2a2c2e),3.4,.015,34);
 Y.moon.shadow.needsUpdate=true;
 return{doors:[{d,m:g,open:0,want:0,spd:.42}],mats:{},atlas,mk,root,yard:Y,dispose(){scene.fog=fog;add.traverse(o=>{if(o.geometry)o.geometry.dispose()});root.remove(add);for(const o of was)Y.scene.add(o);scene.remove(root);Y.sz=-13;for(const q of Y.gates)q.visible=true;Y.moon.shadow.needsUpdate=true}}}
