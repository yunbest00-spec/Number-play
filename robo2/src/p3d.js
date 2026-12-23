// real 3D body-part meshes made from the original artwork, posed on a joint skeleton and drawn into one small WebGL canvas
import DEF from './p3.json';
const D2R=Math.PI/180,S=Math.sin,C=Math.cos;
export const M3={};let gl=null,cv=null,pr,U={},pr2,U2={},ok=false;const MB=28;const AW=2048,AH=1536;
const VS=`attribute vec3 p;attribute vec2 t;attribute vec3 n;uniform mat4 m;uniform mat3 r;uniform vec4 v;uniform float x;varying vec2 q;varying vec3 k;varying float o;void main(){o=abs(n.z);vec3 N=normalize(r*n);vec4 a=m*vec4(p*.125,1.);a.xyz+=N*x;gl_Position=vec4(a.x*v.x+v.z,a.y*v.y+v.w,-a.z*.00025+(x>0.?.002:0.),1.);q=t;k=N;}`;
// two-step anime light, hue change for costumes and elements, flat colour for solids, glow for blades
const FS=`precision mediump float;varying vec2 q;varying vec3 k;varying float o;uniform sampler2D s;uniform vec4 c;uniform vec4 g;uniform mat3 w;void main(){if(c.a>2.5){gl_FragColor=vec4(c.rgb,1.);return;}vec3 n=normalize(k);vec3 b=c.a>.5?c.rgb:clamp(w*texture2D(s,q).rgb,0.,1.);if(c.a>1.5){gl_FragColor=vec4(mix(b*(.94+.2*max(n.z,0.)),g.rgb,g.a*.5),1.);return;}float d=max(dot(n,vec3(-.42,.68,.6)),0.);float l=.20*d+.32*smoothstep(.22,.34,d)+.12*smoothstep(.70,.80,d);float f=.56+l+.08*max(n.z,0.);float e=pow(1.-abs(n.z),3.)*.42*max(n.y*.6+.5,0.);vec3 z=b*f*mix(.70,1.,smoothstep(0.,.7,o+step(.5,c.a)))+vec3(.5,.75,1.)*e;gl_FragColor=vec4(mix(z,g.rgb,g.a),1.);}`;
// the same light for a whole machine in one go: every point carries the number of its bone
const VS2=`attribute vec3 p;attribute vec2 t;attribute vec3 n;attribute vec2 b;uniform vec4 B[${MB*3}];uniform vec4 v;uniform float x;varying vec2 q;varying vec3 k;varying float o;varying float j;void main(){o=abs(n.z);int i=int(b.x)*3;vec4 r=B[i],s=B[i+1],u=B[i+2],P=vec4(p*.125,1.);vec3 N=normalize(vec3(dot(r.xyz,n),dot(s.xyz,n),dot(u.xyz,n))+vec3(0.,0.,1e-6)),a=vec3(dot(r,P),dot(s,P),dot(u,P))+N*x;gl_Position=vec4(a.x*v.x+v.z,a.y*v.y+v.w,-a.z*.00025+(x>0.?.002:0.),1.);q=t;k=N;j=b.y;}`;
const FS2=FS.replace('varying float o;','varying float o;varying float j;').replace("vec3 b=c.a>.5?c.rgb:clamp(w*texture2D(s,q).rgb,0.,1.);","vec3 b=j>.5?vec3(.15,.17,.23):clamp(w*texture2D(s,q).rgb,0.,1.);").replace('step(.5,c.a)','step(.5,j)');
export function init3(){if(gl)return ok;cv=document.createElement('canvas');cv.width=AW,cv.height=AH;gl=cv.getContext('webgl',{alpha:true,antialias:true,premultipliedAlpha:true,preserveDrawingBuffer:true,powerPreference:'high-performance'});if(!gl)return false;
  cv.addEventListener('webglcontextlost',e=>{e.preventDefault();ok=false});cv.addEventListener('webglcontextrestored',()=>{setup();for(const k in M3)upload(M3[k])});setup();return ok}
function setup(){const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.error(gl.getShaderInfoLog(o));return o};
  pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));['p','t','n'].forEach((a,i)=>gl.bindAttribLocation(pr,i,a));gl.linkProgram(pr);gl.useProgram(pr);for(const k of'mrvscgxw')U[k]=gl.getUniformLocation(pr,k);
  pr2=gl.createProgram();gl.attachShader(pr2,sh(gl.VERTEX_SHADER,VS2));gl.attachShader(pr2,sh(gl.FRAGMENT_SHADER,FS2));['p','t','n','b'].forEach((a,i)=>gl.bindAttribLocation(pr2,i,a));gl.linkProgram(pr2);for(const k of'vscgxwB')U2[k]=gl.getUniformLocation(pr2,k);if(!gl.getProgramParameter(pr2,gl.LINK_STATUS)||gl.getParameter(gl.MAX_VERTEX_UNIFORM_VECTORS)<MB*3+8)pr2=null;gl.useProgram(pr);
  gl.enable(gl.DEPTH_TEST);gl.enable(gl.SCISSOR_TEST);gl.clearColor(0,0,0,0);for(let i=0;i<3;i++)gl.enableVertexAttribArray(i);
  const mk=(v,nn,ix)=>{const buf=new ArrayBuffer(v.length*16),d=new DataView(buf);v.forEach((q,i)=>{for(let k=0;k<3;k++){d.setInt16(i*16+k*2,Math.round(q[k]*800),true);d.setInt8(i*16+10+k,Math.max(-127,Math.min(127,Math.round(nn[i][k]*127))))}});const o={vb:gl.createBuffer(),ib:gl.createBuffer(),n:ix.length};gl.bindBuffer(gl.ARRAY_BUFFER,o.vb);gl.bufferData(gl.ARRAY_BUFFER,buf,gl.STATIC_DRAW);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,o.ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix),gl.STATIC_DRAW);return o};
  // grid surface helper: f(u,v)->[pos,normal]; faces are turned outward by comparing with the normal
  const surf=(A,B,f)=>{const v=[],n=[],ix=[];for(let j=0;j<=B;j++)for(let i=0;i<=A;i++){const[p,q]=f(i/A,j/B);v.push(p);n.push(q)}const tri=(a,b,c)=>{const u=v[b].map((x,i)=>x-v[a][i]),w=v[c].map((x,i)=>x-v[a][i]),cr=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]];const m=[0,1,2].map(i=>n[a][i]+n[b][i]+n[c][i]);cr[0]*m[0]+cr[1]*m[1]+cr[2]*m[2]>=0?ix.push(a,b,c):ix.push(a,c,b)};for(let j=0;j<B;j++)for(let i=0;i<A;i++){const o=j*(A+1)+i;tri(o,o+1,o+A+1);tri(o+1,o+A+2,o+A+1)}return[v,n,ix]};const T2=Math.PI*2,join=(...L)=>{const v=[],n=[],ix=[];for(const[a,b,c]of L){const o=v.length;v.push(...a);n.push(...b);ix.push(...c.map(i=>i+o))}return[v,n,ix]};
  const disk=(y,ny,r=1)=>surf(16,1,(u,w)=>[[S(u*T2)*r*w,y,C(u*T2)*r*w],[0,ny,0]]);
  SH.ball=mk(...surf(14,9,(u,w)=>{const p=[S(w*Math.PI)*C(u*T2),C(w*Math.PI),S(w*Math.PI)*S(u*T2)];return[p,p]}));ball=SH.ball;
  SH.cyl=mk(...join(surf(18,1,(u,w)=>[[S(u*T2),w,C(u*T2)],[S(u*T2),0,C(u*T2)]]),disk(0,-1),disk(1,1)));
  SH.cone=mk(...join(surf(16,4,(u,w)=>[[S(u*T2)*(1-w),w,C(u*T2)*(1-w)],[S(u*T2)*.85,.5,C(u*T2)*.85]]),disk(0,-1)));
  SH.tor=mk(...surf(22,8,(u,w)=>{const a=u*T2,b=w*T2,r=1+.24*C(b);return[[C(a)*r,S(a)*r,.24*S(b)],[C(a)*C(b),S(a)*C(b),S(b)]]}));
  SH.box=mk(...join(...[[0,1,2],[1,2,0],[2,0,1]].flatMap(([a,b,c])=>[1,-1].map(q=>surf(1,1,(u,w)=>{const p=[0,0,0],n=[0,0,0];p[a]=q*.5;p[b]=u-.5;p[c]=w-.5;n[a]=q;return[p,n]})))));
  {const v=[],n=[],ix=[];for(const q of[1,-1]){const o=v.length;v.push([0,0,q*.22]);n.push([0,0,q]);for(let i=0;i<10;i++){const r=i&1?.42:1,a=i*Math.PI/5;v.push([S(a)*r,C(a)*r,0]);n.push([S(a)*.4,C(a)*.4,q*.8])}for(let i=0;i<10;i++)q>0?ix.push(o,o+1+(i+1)%10,o+1+i):ix.push(o,o+1+i,o+1+(i+1)%10)}SH.star=mk(v,n,ix)}
  // cloth: hangs down from y=0, slightly curved, both sides
  const cl=q=>surf(8,8,(u,w)=>{const x=(u-.5)*(1+.75*w),z=-.10*S(u*Math.PI)-.10*w+.035*S(u*22)*w;return[[x,-w*(1-.05*Math.abs(S(u*Math.PI*4)))+0,z+q*.012],[.15*S(u*22)*w,0,q]]});SH.cape=mk(...join(cl(1),cl(-1)));ok=true}
const SH={};
let ball;const BIN={};
// all pieces of a machine, mirrored limbs and joint balls included, in one buffer
function weld(m){m.mg=m.ml=null;if(!pr2||m.bones.length>MB)return;if(m.parts[0].length>5)m.ml=weld1(m,5);m.mg=weld1(m,2)}
function weld1(m,at){const D=new DataView(m.bin),nv=D.getUint32(0,true),ni=D.getUint32(4,true),I0=8+nv*16,L=[];for(const g of m.parts){L.push([g,g[1],0]);if(g[4])L.push([g,g[1].slice(0,-1)+'L',1])}
  let cap=0;for(const[g]of L)cap+=g[at+1];const jt=m.kit||m.flat||at>2?[]:(m.J||J).flatMap(([n,r])=>['R','L'].map(s=>[m.ix[n+s],r])),A=10,Bq=7;cap+=jt.length*(A+1)*(Bq+1);const out=new DataView(new ArrayBuffer(cap*16)),ib=[];let n=0;m.hb={};
  for(const[g,bn,mir]of L){const mp=new Map(),bi=m.ix[bn];(m.hb[g[0]]=m.hb[g[0]]||[]).push(bi);for(let i=0;i<g[at+1];i+=3)for(const q of mir?[2,1,0]:[0,1,2]){const v=D.getUint16(I0+(g[at]+i+q)*2,true);let w=mp.get(v);if(w===undefined){w=n++;mp.set(v,w);const a=8+v*16,b=w*16;for(let k=0;k<4;k++)out.setUint32(b+k*4,D.getUint32(a+k*4,true),true);if(mir){out.setInt16(b,-D.getInt16(a,true),true);out.setInt8(b+10,Math.max(-127,-D.getInt8(a+10)))}out.setUint8(b+13,bi);out.setUint8(b+14,0)}ib.push(w)}}
  for(const[bi,r]of jt){const o=n;for(let j=0;j<=Bq;j++)for(let i=0;i<=A;i++){const u=i/A*Math.PI*2,w=j/Bq*Math.PI,p=[S(w)*C(u),C(w),S(w)*S(u)],b=n++*16;for(let k=0;k<3;k++){out.setInt16(b+k*2,Math.round(p[k]*r*8),true);out.setInt8(b+10+k,Math.round(p[k]*127))}out.setUint8(b+13,bi);out.setUint8(b+14,1)}for(let j=0;j<Bq;j++)for(let i=0;i<A;i++){const a=o+j*(A+1)+i;ib.push(a,a+1,a+A+1,a+1,a+A+2,a+A+1)}}
  if(n>65535)return null;const o={vb:gl.createBuffer(),ib:gl.createBuffer(),n:ib.length};gl.bindBuffer(gl.ARRAY_BUFFER,o.vb);gl.bufferData(gl.ARRAY_BUFFER,new Uint8Array(out.buffer,0,n*16),gl.STATIC_DRAW);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,o.ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(ib),gl.STATIC_DRAW);return o}
function upload(m){weld(m);const n=new Uint32Array(m.bin.slice(0,8));m.vb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,m.vb);gl.bufferData(gl.ARRAY_BUFFER,new Uint8Array(m.bin,8,n[0]*16),gl.STATIC_DRAW);m.ib=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,m.ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint8Array(m.bin,8+n[0]*16,n[1]*2),gl.STATIC_DRAW);
  m.tx=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,m.tx);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,m.img);const f=gl.texParameteri.bind(gl,gl.TEXTURE_2D);f(gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);f(gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);f(gl.TEXTURE_MIN_FILTER,gl.LINEAR);f(gl.TEXTURE_MAG_FILTER,gl.LINEAR)}
// model files carry their own mark, so a phone never pairs an old stored model with a new game
const vq=f=>window.AV&&AV[f]?f+'?'+AV[f]:f;
export async function load3(names,base,cb){if(!init3())return;await Promise.all(names.map(async k=>{const d=DEF[k];if(!d)return;const im=new Image();const a=new Promise((r,j)=>{im.onload=r;im.onerror=j});im.src=base+vq(d.tex+'.webp');const[bin]=await Promise.all([(BIN[d.bin||d.tex]=BIN[d.bin||d.tex]||fetch(base+vq((d.bin||d.tex)+'.bin')).then(r=>r.arrayBuffer())),a]);const m={...d,img:im,bin,ix:{}};d.bones.forEach((b,i)=>m.ix[b[0]]=i);m.WB=new Float32Array(MB*12);m.W=d.bones.map((b,i)=>i<MB?m.WB.subarray(i*12,i*12+12):new Float32Array(12));upload(m);M3[k]=m;cb&&cb()}).map(p=>p.catch(e=>console.warn('p3',e))))}
// 3x4 matrices, row major: r00 r01 r02 x ...
const mul=(a,b,o)=>{for(let i=0;i<3;i++){const x=a[i*4],y=a[i*4+1],z=a[i*4+2];for(let j=0;j<4;j++)T[i*4+j]=x*b[j]+y*b[4+j]+z*b[8+j]+(j===3?a[i*4+3]:0)}o.set(T);return o};const T=new Float32Array(12),L=new Float32Array(12);
// R = Rz(c) * Rx(a) * Ry(b)
const loc=(a,b,c,x,y,z)=>{const ca=C(a),sa=S(a),cb=C(b),sb=S(b),cc=C(c),sc=S(c);const r00=cb,r02=sb,r10=sa*sb,r11=ca,r12=-sa*cb,r20=-ca*sb,r21=sa,r22=ca*cb;
  L[0]=cc*r00-sc*r10;L[1]=-sc*r11;L[2]=cc*r02-sc*r12;L[3]=x;L[4]=sc*r00+cc*r10;L[5]=cc*r11;L[6]=sc*r02+cc*r12;L[7]=y;L[8]=r20;L[9]=r21;L[10]=r22;L[11]=z;return L};
const RT=new Float32Array(12);
export function solve(m,p,yaw,pitch){const g=k=>(p[k]||0)*D2R,W=m.W,ix=m.ix;
  const F={pel:[g('pl'),g('py'),g('pr')],spine:[g('sl')*.5,g('sy')*.45,g('sr')*.5],chest:[g('sl')*.5,g('sy')*.55,g('sr')*.5],head:[g('hl'),g('hy'),g('hr')]};
  for(const s of['R','L']){const k=s==='R'?-1:1;F['sh'+s]=[-g('a'+s),-k*g('t'+s),k*g('b'+s)];F['el'+s]=[-g('e'+s),0,k*g('i'+s)];F['sp'+s]=[-g('a'+s)*.32,0,k*g('b'+s)*.55];F['wr'+s]=[-g('c'+s),0,k*g('j'+s)];F['hip'+s]=[-g('l'+s),k*g('u'+s),k*g('o'+s)];F['kn'+s]=[g('k'+s),0,0];F['wg'+s]=[g('wl'),k*g('w'),-k*g('wr')]}
  F.boom=[g('mx'),g('my'),g('mz')];F.cape=[g('cp'),0,g('cz')];F.sw=[-g('g'),g('gy'),g('gz')];const st=()=>{let low=1e9;const cy=C(yaw),sy=S(yaw),cp=C(pitch),sp=S(pitch);RT.set([1,0,0,0,0,1,0,0,0,0,1,0]);
    for(let i=0;i<m.bones.length;i++){const b=m.bones[i];if(b[0][0]==='a'){const s=b[0][2],K=W[ix['kn'+s]],P=W[ix.pel],A=W[i],x=b[2],y=b[3],z=b[4];
        const ux=K[0]*x+K[1]*y+K[2]*z+K[3],uy=K[4]*x+K[5]*y+K[6]*z+K[7],uz=K[8]*x+K[9]*y+K[10]*z+K[11];const kk=s==='R'?-1:1;loc(g('n'+s),g('py')+kk*g('u'+s)*.9,kk*(g('q'+s)),ux,uy,uz);A.set(L);
        const f=m.foot;for(const q of[f[1],f[2]])for(const xx of[-f[2]*.4,f[2]*.4]){const v=A[4]*xx+A[5]*f[3]+A[6]*q+A[7];if(v<low)low=v}continue}
      const r=F[b[0]]||[0,0,0];const l=loc(r[0],r[1],r[2],b[2],b[3],b[4]);if(b[0]==='shR'||b[0]==='shL'){const e=1+(p['x'+b[0][2]]||0);if(e!==1){l[1]*=e;l[5]*=e;l[9]*=e}}if(b[1])mul(W[ix[b[1]]],l,W[i]);else W[i].set(l)}
    const rr=m.H*.05;for(const[n,h]of[['pel',.4],['chest',1.2],['head',1],['knR',.7],['knL',.7],['elR',.4],['elL',.4]]){const w=W[ix[n]],v=w[7]-rr*h;if(v<low)low=v}const dy=-low;m.low=low;const V=new Float32Array([cy,0,sy,0, sp*sy,cp,-sp*cy,cp*dy, -cp*sy,sp,cp*cy,sp*dy]);const X=(p.x||0),Z=(p.z||0),qy=1+(p.sq||0),qx=1/Math.sqrt(qy);V[7]*=qy;V[11]*=qy;for(const i of[0,4,8,2,6,10])V[i]*=qx;for(const i of[1,5,9])V[i]*=qy;V[3]=V[0]*X+V[2]*Z;V[7]+=V[4]*X+V[6]*Z;V[11]+=V[8]*X+V[10]*Z;if(p.fl){const f=p.fl*D2R,cf=C(f),sf=S(f),yc=m.H*.5-dy;const Q2=new Float32Array([1,0,0,0,0,cf,-sf,yc-cf*yc,0,sf,cf,-sf*yc]);for(const w of W)mul(Q2,w,w)}for(const w of W)mul(V,w,w)};st();return m}
// flat-art creatures: limbs turn in the plane of the picture, the whole body turns in space. rot = turn away from the picture, mir = mirrored picture
export function solveFlat(m,p,rot,mir,pitch){const W=m.W,o=p._||{},k=m.flat,cy=C(rot),sy=S(rot),cp=C(pitch),sp=S(pitch),r=-(o.r||0),q=mir?-1:1;
  for(let i=0;i<m.bones.length;i++){const b=m.bones[i];let v=p[b[0]],a=0,dx=0,dy=0;if(v!==undefined){if(typeof v==='number')a=v;else{a=v[0];dx=v[1]||0;dy=v[2]||0}}
    if(!b[1]){a=r-(o.cr||0);let x=(o.x||0)/k,y=-(o.y||0)/k;if(o.cy){const h=o.cy/k,t=-(o.cr||0);x+=S(t)*h;y+=h-C(t)*h}const l=loc(0,0,a,x,y,0);const X=o.sx||1,Y=o.sy||1;W[i].set([l[0]*X,l[1]*Y,l[2],x,l[4]*X,l[5]*Y,l[6],y,l[8],l[9],l[10],0])}
    else mul(W[m.ix[b[1]]],loc(0,0,-a,b[2]+dx/k,b[3]-dy/k,0),W[i])}
  const V=new Float32Array([cy*q,0,sy,0,sp*sy*q,cp,-sp*cy,0,-cp*sy*q,sp,cp*cy,0]);for(const w of W)mul(V,w,w)}
// machines built from parts: every bone may turn about its own three axes. keys: bone+x/y/z (deg), +X/Y/Z (shift), +s (size)
export function solveKit(m,p,yaw,pitch){const W=m.W,B=m.bones,q=p.qs||0;if(!m.kk)m.kk=B.map(b=>['x','y','z','X','Y','Z','s'].map(a=>b[0]+a));
  for(let i=0;i<B.length;i++){const b=B[i],k=m.kk[i],px=b[2]+(p[k[3]]||0),py=b[3]+(p[k[4]]||0),pz=b[4]+(p[k[5]]||0);let w=W[i];
    if(b.length>5){w.set(loc(b[5]*D2R,b[6]*D2R,b[7]*D2R,px,py,pz));mul(w,loc((p[k[0]]||0)*D2R,(p[k[1]]||0)*D2R,(p[k[2]]||0)*D2R,0,0,0),w)}else w.set(loc((p[k[0]]||0)*D2R,(p[k[1]]||0)*D2R,(p[k[2]]||0)*D2R,px,py,pz));
    const z=p[k[6]];if(z!==undefined&&z!==1)for(const j of[0,1,2,4,5,6,8,9,10])w[j]*=z;if(b[1])mul(W[m.ix[b[1]]],w,w)}
  const cy=C(yaw),sy=S(yaw),cp=C(pitch),sp=S(pitch),e=1+(p.sq||0),x=1/Math.sqrt(e),a=(p.pl||0)*D2R,r=(p.pr||0)*D2R;const V=new Float32Array([cy*x,0,sy*x,0,sp*sy*x,cp*e,-sp*cy*x,0,-cp*sy*x,sp*e,cp*cy*x,0]),X=p.x||0,Z=p.z||0;V[3]=V[0]*X+V[2]*Z;V[7]=V[4]*X+V[6]*Z;V[11]=V[8]*X+V[10]*Z;if(a||r)mul(V,loc(a,0,r,0,0,0),V);for(const w of W)mul(V,w,w)}
const J=[['sh',46],['el',36],['hip',52],['kn',48],['an',44]];
const m4=new Float32Array(16),m3=new Float32Array(9);
function bind(b){gl.bindBuffer(gl.ARRAY_BUFFER,b.vb);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,b.ib);gl.vertexAttribPointer(0,3,gl.SHORT,false,16,0);gl.vertexAttribPointer(1,2,gl.UNSIGNED_SHORT,true,16,6);gl.vertexAttribPointer(2,3,gl.BYTE,true,16,10)}
const mat=(w,k,r)=>{const a=r||1;m4.set([w[0]*k*a,w[4]*k*a,w[8]*k*a,0,w[1]*a,w[5]*a,w[9]*a,0,w[2]*a,w[6]*a,w[10]*a,0,w[3],w[7],w[11],1]);m3.set([w[0]*k,w[4]*k,w[8]*k,w[1],w[5],w[9],w[2],w[6],w[10]]);gl.uniformMatrix4fv(U.m,false,m4);gl.uniformMatrix3fv(U.r,false,m3)};
// Every character on screen is drawn into one sheet first, then stamped onto the game picture in depth order.
let Q=[];export const ready3=n=>ok&&!!M3[n];
export function begin3(){Q=[]}
// s = css px per art px, q = device px per css px
export function add3(name,p,yaw,s,q,o={}){const m=M3[name];if(!m||!ok||!p)return null;const f=o.big||1,b=m.box?[m.box[0]*f,m.box[1]*f,m.box[2]*f]:(()=>{const R=m.R||m.H*.78;return[R,R*1.6,R*.4]})();const h={m,p,yaw,s,b,hue:o.hue,wear:o.wear,hand:o.hand,line:o.line||0,w:b[0]*2*s*q*1.12,h:(b[1]+b[2])*s*q*1.12,mir:o.mir,glow:o.glow||0,nj:o.nj,lo:o.lo&&!window.__full,tint:o.tint||W1,pitch:o.pitch??.36,air:(p.air||0)*s,x:0,y:0};Q.push(h);return h}
const W1=[1,1,1];
function fit(k){let x=0,y=0,r=0;for(const h of Q){const w=Math.ceil(Math.min(h.w*k,AW)),hh=Math.ceil(Math.min(h.h*k,AH));if(x+w>AW){x=0;y+=r;r=0}if(y+hh>AH)return false;h.x=x;h.y=y;h.pw=w;h.ph=hh;x+=w;r=Math.max(r,hh)}return true}
// colour change: turn the hue by a degrees, scale colourfulness and brightness
export const hueM=(a,sa=1,lu=1)=>{const c=C(a*D2R)*sa,n=-S(a*D2R)*sa;return new Float32Array([.299+.701*c+.168*n,.299-.299*c-.328*n,.299-.3*c+1.25*n,.587-.587*c+.330*n,.587+.413*c+.035*n,.587-.588*c-1.05*n,.114-.114*c-.497*n,.114-.114*c+.292*n,.114+.886*c-.203*n].map(v=>v*lu))};const ID=new Float32Array([1,0,0,0,1,0,0,0,1]);
const X12=new Float32Array(12);
function solid(m,b,s,px,py,pz,r,z,c,e,line){const w=m.W[m.ix[b]];if(!w||line&&(s==='cape'||s==='star'))return;const o=SH[s];const l=loc(r?r[0]*D2R:0,r?r[1]*D2R:0,r?r[2]*D2R:0,px,py,pz);for(let i=0;i<3;i++){l[i*4]*=z[0]/100;l[i*4+1]*=z[1]/100;l[i*4+2]*=z[2]/100}mul(w,l,X12);
  m4.set([X12[0],X12[4],X12[8],0,X12[1],X12[5],X12[9],0,X12[2],X12[6],X12[10],0,X12[3],X12[7],X12[11],1]);const q=[z[0],z[1],z[2]].map(v=>1e4/(v*v||1));m3.set([X12[0]*q[0],X12[4]*q[0],X12[8]*q[0],X12[1]*q[1],X12[5]*q[1],X12[9]*q[1],X12[2]*q[2],X12[6]*q[2],X12[10]*q[2]]);
  gl.uniformMatrix4fv(U.m,false,m4);gl.uniformMatrix3fv(U.r,false,m3);if(!line)gl.uniform4f(U.c,c[0],c[1],c[2],e?2:1);bind(o);gl.cullFace((z[0]*z[1]*z[2]<0)!==!!line?gl.FRONT:gl.BACK);if(s==='cape'||s==='star')gl.disable(gl.CULL_FACE);gl.drawElements(gl.TRIANGLES,o.n,gl.UNSIGNED_SHORT,0);if(s==='cape'||s==='star')gl.enable(gl.CULL_FACE)}
function gear(m,h,line){const p=h.p,sc=m.H/1000,hd=m.hd,ch=m.ch,L=h.wear;
  if(h.hand)for(const q of h.hand)if(!(p.$h&&p.$h[q.b])&&(!q.if||p[q.if]>.5))solid(m,q.b,q.s,q.p[0]*sc,q.p[1]*sc,q.p[2]*sc,q.r,q.z.map(v=>v*sc),q.c,q.e,line);
  if(L){for(const q of L.q){const H=q.b==='head',u=H?hd[1]:ch[1],oy=H?hd[0]:ch[0],dz=H?1:ch[2]/ch[1];const pz=q.p[2]*(H?1:(Math.abs(q.p[2])>.5?dz:1));solid(m,q.b,q.s,q.p[0]*u,oy+q.p[1]*u,pz*u,q.r,q.s==='box'?[q.z[0]*u,q.z[1]*u,q.z[2]*u]:[q.z[0]*u,q.z[1]*u,q.z[2]*u],q.c,q.e,line)}
    if(L.cape&&m.ix.cape!==undefined){const w=ch[1];solid(m,'cape','cape',0,0,-8*sc,null,[w*1.9,w*3.3,w*1.6],L.cape,0,line);if(L.fur)solid(m,'cape','cyl',-w*.95,-w*.12,0,[0,0,-90],[w*.2,w*1.9,w*.2],[.97,.97,1],0,line);if(L.star&&!line)for(const[x,y]of[[-.4,-.9],[.45,-1.5],[-.2,-2.2],[.3,-2.8]])solid(m,'cape','star',x*w,y*w,-w*.42-8*sc,null,[w*.2,w*.2,w*.2],[1,.9,.4],1)}
    if(L.scarf)for(const k of[-1,1])solid(m,'cape','cape',k*ch[1]*.3,ch[1]*.05,0,[k*6-6,k*10,k*7],[ch[1]*.42,ch[1]*2.9,ch[1]*.8],L.scarf,0,line);
    if(L.tail){const w=ch[1];for(let i=0;i<5;i++)solid(m,'pel','ball',0,-w*(.1+i*.16),-w*(.75+i*.42),null,[w*(.46-i*.075),w*(.42-i*.07),w*.4],L.tail,0,line)}}}
let NL=0;
export function flush3(){if(!Q.length||!ok||window.__nogl)return;Q.sort((a,b)=>b.h-a.h);let k=1;while(!fit(k)&&k>.1)k*=.9;
  gl.viewport(0,0,AW,AH);gl.scissor(0,0,AW,AH);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.enable(gl.CULL_FACE);
  const frame=(h,u)=>{const vy=AH-h.y-h.ph,T2=(h.b[1]+h.b[2])/2;gl.viewport(h.x,vy,h.pw,h.ph);gl.scissor(h.x,vy,h.pw,h.ph);gl.uniform4f(u.v,1/h.b[0],1/T2,0,h.b[2]/T2-1);gl.uniform4f(u.g,h.tint[0],h.tint[1],h.tint[2],h.glow);gl.uniformMatrix3fv(u.w,false,h.hue||ID)},pose=h=>{const m=h.m;if(m.kit)solveKit(m,h.p,h.yaw,h.pitch);else if(m.flat)solveFlat(m,h.p,h.yaw,h.mir,h.pitch);else solve(m,h.p,h.yaw,h.pitch)};
  // bodies: one stroke each (two with the outline)
  let pn=0;const one=pr2&&!window.__old3;if(one){gl.useProgram(pr2);gl.enableVertexAttribArray(3);for(const h of Q){const m=h.m,G=h.lo&&m.ml||m.mg;if(!m.mg)continue;pose(h);if(h.wear||h.hand)(PW[pn]=PW[pn]||new Float32Array(MB*12)).set(m.WB),h.pw2=PW[pn++];else h.pw2=null;if(h.p.$h)for(const n in h.p.$h)for(const b of(h.p.$h[n]&&m.hb[n])||[])m.WB.fill(0,b*12,b*12+12);frame(h,U2);gl.uniform4fv(U2.B,m.WB);gl.bindTexture(gl.TEXTURE_2D,m.tx);bind(G);gl.vertexAttribPointer(3,2,gl.UNSIGNED_BYTE,false,16,13);const fm=!!h.mir&&!!m.flat;for(const line of h.line?[1,0]:[0]){gl.uniform1f(U2.x,line?h.line/h.s:0);if(line)gl.uniform4f(U2.c,.035,.045,.13,3);else gl.uniform4f(U2.c,0,0,0,0);gl.cullFace(fm!==!!line?gl.FRONT:gl.BACK);gl.drawElements(gl.TRIANGLES,G.n,gl.UNSIGNED_SHORT,0)}}gl.disableVertexAttribArray(3);gl.useProgram(pr)}
  // everything held or worn, and whole bodies where the short way is not available
  for(const h of Q){const m=h.m,G=one&&m.mg;if(G){if(!h.pw2)continue;m.WB.set(h.pw2)}else pose(h);frame(h,U);
    for(const line of h.line?[1,0]:[0]){gl.uniform1f(U.x,line?h.line/h.s:0);const cf=f=>gl.cullFace(f!==!!line?gl.FRONT:gl.BACK);if(line)gl.uniform4f(U.c,.035,.045,.13,3);if(!G){
      if(!m.flat&&!m.kit&&!h.nj){bind(ball);if(!line)gl.uniform4f(U.c,.15,.17,.23,1);cf(false);for(const[n,r]of m.J||J)for(const s2 of'RL'){mat(m.W[m.ix[n+s2]],1,r/100);gl.drawElements(gl.TRIANGLES,ball.n,gl.UNSIGNED_SHORT,0)}}
      gl.bindTexture(gl.TEXTURE_2D,m.tx);bind(m);if(!line)gl.uniform4f(U.c,0,0,0,0);const fm=!!h.mir&&!!m.flat;
      for(const g of m.parts){if(h.p.$h&&h.p.$h[g[0]])continue;cf(fm);mat(m.W[m.ix[g[1]]],1);gl.drawElements(gl.TRIANGLES,g[3],gl.UNSIGNED_SHORT,g[2]*2);if(g[4]){cf(!fm);mat(m.W[m.ix[g[1].slice(0,-1)+'L']],-1);gl.drawElements(gl.TRIANGLES,g[3],gl.UNSIGNED_SHORT,g[2]*2)}}}
      if(h.wear||h.hand)gear(m,h,line)}}}
const PW=[];
// where points on a bone land on screen (css px from the feet), used for sword trails
export function points3(name,p,yaw,s,bone,pts,pitch=.36){const m=M3[name];if(!m)return null;(m.kit?solveKit:solve)(m,p,yaw,pitch);const w=m.W[m.ix[bone]],sc=m.H/1000;return pts.map(q=>{const x=q[0]*sc,y=q[1]*sc,z=q[2]*sc;return[(w[0]*x+w[1]*y+w[2]*z+w[3])*s,-(w[4]*x+w[5]*y+w[6]*z+w[7]+(p.air||0))*s]})}
export function put3(c,h,al=1){if(!h||!h.pw)return false;const a0=c.globalAlpha,w=h.b[0]*2*h.s;c.globalAlpha=a0*al;c.drawImage(cv,h.x,h.y,h.pw,h.ph,-w/2,-h.b[1]*h.s-h.air,w,(h.b[1]+h.b[2])*h.s);c.globalAlpha=a0;return true}
export function draw3(c,name,p,yaw,s,q,al=1,glow=0,tint=W1,pitch,o={}){begin3();const h=add3(name,p,yaw,s,q,{glow,tint,pitch,mir:p.$m,...o});flush3();return put3(c,h,al)}
