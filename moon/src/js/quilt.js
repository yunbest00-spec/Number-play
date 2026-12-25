// The empty quilt: a sheet over somebody who is not there. Only while it breathes in, a face presses through the cloth.
import*as T from'three';import{B}from'./chars.js';
const NA=44,NV=46,PI=Math.PI,sm=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)},H=1.52;
function cloth(){const S=512,c=document.createElement('canvas');c.width=c.height=S;const g=c.getContext('2d');g.fillStyle='#b9b7a6';g.fillRect(0,0,S,S);const col=['#a9b5a2','#c2b7a4','#b2a3a0','#a3adb4'];for(let y=0;y<8;y++)for(let x=0;x<8;x++){g.fillStyle=col[(x*3+y*5)%4];g.fillRect(x*64,y*64,64,64);g.fillStyle='rgba(255,255,255,.10)';for(let i=0;i<5;i++)for(let j=0;j<5;j++)if((x+y)%2){g.beginPath();g.arc(x*64+8+i*12,y*64+8+j*12,2.2,0,7);g.fill()}else if(!j)g.fillRect(x*64+6+i*12,y*64,3,64)}
 g.strokeStyle='rgba(70,62,52,.55)';g.lineWidth=2;g.setLineDash([7,5]);for(let i=0;i<=8;i++){g.beginPath();g.moveTo(i*64+3,0);g.lineTo(i*64+3,S);g.moveTo(0,i*64+3);g.lineTo(S,i*64+3);g.stroke()}for(let i=0;i<60;i++){const x=(i*137)%S,y=(i*i*31)%S,r=20+(i*53)%70,G=g.createRadialGradient(x,y,1,x,y,r);G.addColorStop(0,'rgba(70,58,40,.13)');G.addColorStop(1,'rgba(70,58,40,0)');g.fillStyle=G;g.fillRect(x-r,y-r,2*r,2*r)}
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;return t}
export function quilt(){const root=new T.Group(),body=new T.Group();root.add(body);const n=(NA+1)*(NV+1),pos=new Float32Array(n*3),uv=new Float32Array(n*2),ix=[];for(let v=0;v<=NV;v++)for(let a=0;a<=NA;a++){const i=v*(NA+1)+a;uv[i*2]=a/NA*3;uv[i*2+1]=v/NV*2.4;if(v<NV&&a<NA)ix.push(i,i+NA+1,i+1,i+1,i+NA+1,i+NA+2)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(pos,3));g.setAttribute('uv',new T.BufferAttribute(uv,2));g.setIndex(ix);const nr=new Float32Array(n*3),co=new Float32Array(n*3).fill(1);g.setAttribute('color',new T.BufferAttribute(co,3));g.setAttribute('normal',new T.BufferAttribute(nr,3));
 const m=new T.MeshStandardMaterial({map:cloth(),roughness:.95,side:T.DoubleSide,vertexColors:true}),mesh=new T.Mesh(g,m);mesh.frustumCulled=false;body.add(mesh);
 const mk=(y,z)=>{const o=new T.Object3D();o.position.set(0,y,z);body.add(o);return o},hd=mk(H-.19,.06),ch=mk(1.05,.05),b=[];b[B.head]=hd;b[B.neck]=hd;b[B.chest]=ch;for(let i=0;i<20;i++)b[i]=b[i]||ch;
 const a={root,meshes:[mesh],mats:{cloth:m},b,part:{},t:Math.random()*9,up:0,face:0,step:0,clear(){},own:1};
 // the hidden shape: radius at a height share v (0 top, 1 hem)
 const R=v=>{const h=1-v;return v<.16?Math.sqrt(Math.max(0,1-((.16-v)/.16)**2))*.150:v<.25?.150-.026*sm(.15,.25,v):.124+(.255-.124)*sm(.23,.36,v)+(.41-.255)*sm(.36,1,v)};
 a.anim=(dt,st)=>{a.t+=dt;const t=a.t,want=st==='idle'?0:1;a.up+=Math.sign(want-a.up)*Math.min(Math.abs(want-a.up),dt*(want?.55:2));const u=a.up,e=u*u*(3-2*u),br=(Math.sin(t*2.9)+1)/2;a.face=st==='attack'?1:br**1.5;const F=a.face*(.35+.65*e)+.0;
  for(let v=0;v<=NV;v++){const q=v/NV,r0=R(q),y=H*(1-q)*(1-.03*(1-e)*0),fold=sm(.30,1,q);for(let k=0;k<=NA;k++){const th=k/NA*PI*2,i=(v*(NA+1)+k)*3,s=Math.sin(th),c=Math.cos(th);let r=r0*(1+fold*(.10*Math.sin(th*7+t*1.3*e+q*3)+.07*Math.sin(th*11-t*.9*e)));let z=0,dy=0;
    // breath lifts the chest
    if(q>.28&&q<.62&&c>0)r+=.030*br*c*Math.sin((q-.28)/.34*PI);
    // eyes and mouth are hollows
    let dk=0;if(c>.35&&q>.03&&q<.26){const G=(px,py,w,h)=>Math.exp(-(((s-px)/w)**2+((q-py)/h)**2)),e1=G(-.40,.105,.21,.020)+G(.40,.105,.21,.020),mo=G(0,.188,.19,.030),no=G(0,.147,.11,.022);r+=F*(-.040*e1-.052*mo+.020*no);dk=Math.min(1,F*1.15*(e1+mo*1.05))}
    const sh=(1-.93*dk)*(1-.30*fold*(.5-.5*Math.sin(th*7+t*1.3*e+q*3)))*(q<.03?.9:1)*(1-.35*sm(.20,.25,q)*(1-sm(.25,.33,q)));co[i]=sh;co[i+1]=sh*(1-.05*dk);co[i+2]=sh*(1-.08*dk);
    // arms push from inside when it comes
    if(st==='attack'&&c>.2&&q>.34&&q<.52)r+=.30*Math.exp(-(((Math.abs(s)-.42)/.22)**2+((q-.42)/.06)**2))*(.8+.2*Math.sin(t*9+(s>0?2:0)));
    if(e>0&&q>.6)dy=e*.05*Math.sin(th*3+t*2.2)*(q-.6);
    pos[i]=s*r;pos[i+1]=y+dy;pos[i+2]=c*r*(1-.35*(1-e))+.02}}
  g.attributes.position.needsUpdate=true;g.attributes.color.needsUpdate=true;g.computeVertexNormals();for(let v=0;v<=NV;v++){const i=(v*(NA+1))*3,j=i+NA*3;for(let d=0;d<3;d++){const w=(nr[i+d]+nr[j+d])/2;nr[i+d]=nr[j+d]=w}}
  // lying on the bed: head towards the wall. Then it folds up and hangs over the floor
  body.rotation.x=-PI/2*(1-e)+(st==='attack'?.10:0);body.position.set(0,.60*(1-e)+.12*e+Math.sin(t*1.9)*.025*e,(1-e)*.72+e*.15*Math.sin(t*.7)*(st==='aware'?1:0));body.rotation.z=e*Math.sin(t*1.1)*.05};
 a.anim(.01,'idle');return a}
