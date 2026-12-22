// real 3D body-part meshes made from the original artwork, posed on a joint skeleton and drawn into one small WebGL canvas
import DEF from './p3.json';
const D2R=Math.PI/180,S=Math.sin,C=Math.cos;
export const M3={};let gl=null,cv=null,pr,U={},ok=false;const AW=2048,AH=1536;
const VS=`attribute vec3 p;attribute vec2 t;attribute vec3 n;uniform mat4 m;uniform mat3 r;uniform vec4 v;varying vec2 q;varying vec3 k;varying float o;void main(){o=abs(n.z);vec4 a=m*vec4(p*.125,1.);gl_Position=vec4(a.x*v.x+v.z,a.y*v.y+v.w,-a.z*.00025,1.);q=t;k=r*n;}`;
const FS=`precision mediump float;varying vec2 q;varying vec3 k;varying float o;uniform sampler2D s;uniform vec4 c;uniform vec4 g;void main(){vec3 n=normalize(k);vec3 b=mix(texture2D(s,q).rgb,c.rgb,c.a);float d=max(dot(n,vec3(-.42,.68,.6)),0.);float f=.60+.56*d+.14*max(n.z,0.);vec3 h=vec3(0.,0.,0.)+pow(max(dot(n,normalize(vec3(-.3,.62,.9))),0.),22.)*.16;float e=pow(1.-abs(n.z),3.)*.34*max(n.y*.6+.5,0.);vec3 z=b*f*mix(.66,1.,smoothstep(0.,.7,o+c.a))+h+vec3(.45,.72,1.)*e;gl_FragColor=vec4(mix(z,g.rgb,g.a),1.);}`;
export function init3(){if(gl)return ok;cv=document.createElement('canvas');cv.width=AW,cv.height=AH;gl=cv.getContext('webgl',{alpha:true,antialias:true,premultipliedAlpha:true,preserveDrawingBuffer:true,powerPreference:'high-performance'});if(!gl)return false;
  cv.addEventListener('webglcontextlost',e=>{e.preventDefault();ok=false});cv.addEventListener('webglcontextrestored',()=>{setup();for(const k in M3)upload(M3[k])});setup();return ok}
function setup(){const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.error(gl.getShaderInfoLog(o));return o};
  pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));['p','t','n'].forEach((a,i)=>gl.bindAttribLocation(pr,i,a));gl.linkProgram(pr);gl.useProgram(pr);for(const k of'mrvscg')U[k]=gl.getUniformLocation(pr,k);
  gl.enable(gl.DEPTH_TEST);gl.enable(gl.SCISSOR_TEST);gl.clearColor(0,0,0,0);for(let i=0;i<3;i++)gl.enableVertexAttribArray(i);
  // unit ball for the joints
  const v=[],ix=[],A=12,B=8;for(let j=0;j<=B;j++)for(let i=0;i<=A;i++){const a=i/A*Math.PI*2,b=j/B*Math.PI;v.push([S(b)*C(a),C(b),S(b)*S(a)])}for(let j=0;j<B;j++)for(let i=0;i<A;i++){const o=j*(A+1)+i;ix.push(o,o+1,o+A+1,o+1,o+A+2,o+A+1)}
  const buf=new ArrayBuffer(v.length*16),d=new DataView(buf);v.forEach((q,i)=>{for(let k=0;k<3;k++){d.setInt16(i*16+k*2,q[k]*800,true);d.setInt8(i*16+10+k,q[k]*127)}});
  ball={vb:gl.createBuffer(),ib:gl.createBuffer(),n:ix.length};gl.bindBuffer(gl.ARRAY_BUFFER,ball.vb);gl.bufferData(gl.ARRAY_BUFFER,buf,gl.STATIC_DRAW);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ball.ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix),gl.STATIC_DRAW);ok=true}
let ball;const BIN={};
function upload(m){const n=new Uint32Array(m.bin.slice(0,8));m.vb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,m.vb);gl.bufferData(gl.ARRAY_BUFFER,new Uint8Array(m.bin,8,n[0]*16),gl.STATIC_DRAW);m.ib=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,m.ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint8Array(m.bin,8+n[0]*16,n[1]*2),gl.STATIC_DRAW);
  m.tx=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,m.tx);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,m.img);const f=gl.texParameteri.bind(gl,gl.TEXTURE_2D);f(gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);f(gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);f(gl.TEXTURE_MIN_FILTER,gl.LINEAR);f(gl.TEXTURE_MAG_FILTER,gl.LINEAR)}
export async function load3(names,base,cb){if(!init3())return;await Promise.all(names.map(async k=>{const d=DEF[k];if(!d)return;const im=new Image();const a=new Promise((r,j)=>{im.onload=r;im.onerror=j});im.src=base+d.tex+'.webp';const[bin]=await Promise.all([(BIN[d.bin||d.tex]=BIN[d.bin||d.tex]||fetch(base+(d.bin||d.tex)+'.bin').then(r=>r.arrayBuffer())),a]);const m={...d,img:im,bin,ix:{}};d.bones.forEach((b,i)=>m.ix[b[0]]=i);m.W=d.bones.map(()=>new Float32Array(12));upload(m);M3[k]=m;cb&&cb()}).map(p=>p.catch(e=>console.warn('p3',e))))}
// 3x4 matrices, row major: r00 r01 r02 x ...
const mul=(a,b,o)=>{for(let i=0;i<3;i++){const x=a[i*4],y=a[i*4+1],z=a[i*4+2];for(let j=0;j<4;j++)T[i*4+j]=x*b[j]+y*b[4+j]+z*b[8+j]+(j===3?a[i*4+3]:0)}o.set(T);return o};const T=new Float32Array(12),L=new Float32Array(12);
// R = Rz(c) * Rx(a) * Ry(b)
const loc=(a,b,c,x,y,z)=>{const ca=C(a),sa=S(a),cb=C(b),sb=S(b),cc=C(c),sc=S(c);const r00=cb,r02=sb,r10=sa*sb,r11=ca,r12=-sa*cb,r20=-ca*sb,r21=sa,r22=ca*cb;
  L[0]=cc*r00-sc*r10;L[1]=-sc*r11;L[2]=cc*r02-sc*r12;L[3]=x;L[4]=sc*r00+cc*r10;L[5]=cc*r11;L[6]=sc*r02+cc*r12;L[7]=y;L[8]=r20;L[9]=r21;L[10]=r22;L[11]=z;return L};
const RT=new Float32Array(12);
export function solve(m,p,yaw,pitch){const g=k=>(p[k]||0)*D2R,W=m.W,ix=m.ix;
  const F={pel:[g('pl'),g('py'),g('pr')],spine:[g('sl')*.5,g('sy')*.45,g('sr')*.5],chest:[g('sl')*.5,g('sy')*.55,g('sr')*.5],head:[g('hl'),g('hy'),g('hr')]};
  for(const s of['R','L']){const k=s==='R'?-1:1;F['sh'+s]=[-g('a'+s),-k*g('t'+s),k*g('b'+s)];F['el'+s]=[-g('e'+s),0,k*g('i'+s)];F['sp'+s]=[-g('a'+s)*.32,0,k*g('b'+s)*.55];F['wr'+s]=[-g('c'+s),0,0];F['hip'+s]=[-g('l'+s),k*g('u'+s),k*g('o'+s)];F['kn'+s]=[g('k'+s),0,0];F['wg'+s]=[g('wl'),k*g('w'),-k*g('wr')]}
  F.boom=[g('mx'),g('my'),g('mz')];F.cape=[g('cp'),0,g('cz')];F.sw=[-g('g'),g('gy'),g('gz')];const st=()=>{let low=1e9;const cy=C(yaw),sy=S(yaw),cp=C(pitch),sp=S(pitch);RT.set([1,0,0,0,0,1,0,0,0,0,1,0]);
    for(let i=0;i<m.bones.length;i++){const b=m.bones[i];if(b[0][0]==='a'){const s=b[0][2],K=W[ix['kn'+s]],P=W[ix.pel],A=W[i],x=b[2],y=b[3],z=b[4];
        const ux=K[0]*x+K[1]*y+K[2]*z+K[3],uy=K[4]*x+K[5]*y+K[6]*z+K[7],uz=K[8]*x+K[9]*y+K[10]*z+K[11];const kk=s==='R'?-1:1;loc(g('n'+s),g('py')+kk*g('u'+s)*.9,kk*(g('q'+s)),ux,uy,uz);A.set(L);
        const f=m.foot;for(const q of[f[1],f[2]])for(const xx of[-f[2]*.4,f[2]*.4]){const v=A[4]*xx+A[5]*f[3]+A[6]*q+A[7];if(v<low)low=v}continue}
      const r=F[b[0]]||[0,0,0];const l=loc(r[0],r[1],r[2],b[2],b[3],b[4]);if(b[1])mul(W[ix[b[1]]],l,W[i]);else W[i].set(l)}
    const rr=m.H*.05;for(const[n,h]of[['pel',.4],['chest',1.2],['head',1],['knR',.7],['knL',.7],['elR',.4],['elL',.4]]){const w=W[ix[n]],v=w[7]-rr*h;if(v<low)low=v}const dy=-low;m.low=low;const V=new Float32Array([cy,0,sy,0, sp*sy,cp,-sp*cy,cp*dy, -cp*sy,sp,cp*cy,sp*dy]);const X=(p.x||0),Z=(p.z||0);V[3]=V[0]*X+V[2]*Z;V[7]+=V[4]*X+V[6]*Z;V[11]+=V[8]*X+V[10]*Z;for(const w of W)mul(V,w,w)};st();return m}
// flat-art creatures: limbs turn in the plane of the picture, the whole body turns in space. rot = turn away from the picture, mir = mirrored picture
export function solveFlat(m,p,rot,mir,pitch){const W=m.W,o=p._||{},k=m.flat,cy=C(rot),sy=S(rot),cp=C(pitch),sp=S(pitch),r=-(o.r||0),q=mir?-1:1;
  for(let i=0;i<m.bones.length;i++){const b=m.bones[i];let v=p[b[0]],a=0,dx=0,dy=0;if(v!==undefined){if(typeof v==='number')a=v;else{a=v[0];dx=v[1]||0;dy=v[2]||0}}
    if(!b[1]){a=r-(o.cr||0);let x=(o.x||0)/k,y=-(o.y||0)/k;if(o.cy){const h=o.cy/k,t=-(o.cr||0);x+=S(t)*h;y+=h-C(t)*h}const l=loc(0,0,a,x,y,0);const X=o.sx||1,Y=o.sy||1;W[i].set([l[0]*X,l[1]*Y,l[2],x,l[4]*X,l[5]*Y,l[6],y,l[8],l[9],l[10],0])}
    else mul(W[m.ix[b[1]]],loc(0,0,-a,b[2]+dx/k,b[3]-dy/k,0),W[i])}
  const V=new Float32Array([cy*q,0,sy,0,sp*sy*q,cp,-sp*cy,0,-cp*sy*q,sp,cp*cy,0]);for(const w of W)mul(V,w,w)}
const J=[['sh',46],['el',36],['hip',52],['kn',48],['an',44]];
const m4=new Float32Array(16),m3=new Float32Array(9);
function bind(b){gl.bindBuffer(gl.ARRAY_BUFFER,b.vb);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,b.ib);gl.vertexAttribPointer(0,3,gl.SHORT,false,16,0);gl.vertexAttribPointer(1,2,gl.UNSIGNED_SHORT,true,16,6);gl.vertexAttribPointer(2,3,gl.BYTE,true,16,10)}
const mat=(w,k,r)=>{const a=r||1;m4.set([w[0]*k*a,w[4]*k*a,w[8]*k*a,0,w[1]*a,w[5]*a,w[9]*a,0,w[2]*a,w[6]*a,w[10]*a,0,w[3],w[7],w[11],1]);m3.set([w[0]*k,w[4]*k,w[8]*k,w[1],w[5],w[9],w[2],w[6],w[10]]);gl.uniformMatrix4fv(U.m,false,m4);gl.uniformMatrix3fv(U.r,false,m3)};
// Every character on screen is drawn into one sheet first, then stamped onto the game picture in depth order.
let Q=[];export const ready3=n=>ok&&!!M3[n];
export function begin3(){Q=[]}
// s = css px per art px, q = device px per css px
export function add3(name,p,yaw,s,q,o={}){const m=M3[name];if(!m||!ok||!p)return null;const f=o.big||1,b=m.box?[m.box[0]*f,m.box[1]*f,m.box[2]*f]:(()=>{const R=m.R||m.H*.78;return[R,R*1.6,R*.4]})();const h={m,p,yaw,s,b,w:b[0]*2*s*q*1.12,h:(b[1]+b[2])*s*q*1.12,mir:o.mir,glow:o.glow||0,tint:o.tint||W1,pitch:o.pitch??.36,air:(p.air||0)*s,x:0,y:0};Q.push(h);return h}
const W1=[1,1,1];
function fit(k){let x=0,y=0,r=0;for(const h of Q){const w=Math.ceil(Math.min(h.w*k,AW)),hh=Math.ceil(Math.min(h.h*k,AH));if(x+w>AW){x=0;y+=r;r=0}if(y+hh>AH)return false;h.x=x;h.y=y;h.pw=w;h.ph=hh;x+=w;r=Math.max(r,hh)}return true}
export function flush3(){if(!Q.length||!ok||window.__nogl)return;Q.sort((a,b)=>b.h-a.h);let k=1;while(!fit(k)&&k>.1)k*=.88;
  gl.viewport(0,0,AW,AH);gl.scissor(0,0,AW,AH);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);const by=[...Q].sort((a,b)=>a.m.tex<b.m.tex?-1:a.m.tex>b.m.tex?1:0);let cur=null;
  for(const h of by){const m=h.m;if(m.flat)solveFlat(m,h.p,h.yaw,h.mir,h.pitch);else solve(m,h.p,h.yaw,h.pitch);const vy=AH-h.y-h.ph;gl.viewport(h.x,vy,h.pw,h.ph);gl.scissor(h.x,vy,h.pw,h.ph);
    const T2=(h.b[1]+h.b[2])/2;gl.uniform4f(U.v,1/h.b[0],1/T2,0,h.b[2]/T2-1);gl.uniform4f(U.g,h.tint[0],h.tint[1],h.tint[2],h.glow);
    if(!m.flat){bind(ball);cur=null;gl.uniform4f(U.c,.17,.19,.24,1);for(const[n,r]of m.J||J)for(const s2 of'RL'){mat(m.W[m.ix[n+s2]],1,r/100);gl.drawElements(gl.TRIANGLES,ball.n,gl.UNSIGNED_SHORT,0)}gl.uniform4f(U.c,0,0,0,0)}
    if(cur!==m){gl.bindTexture(gl.TEXTURE_2D,m.tx);bind(m);if(!cur)gl.uniform4f(U.c,0,0,0,0);cur=m}
    for(const g of m.parts){mat(m.W[m.ix[g[1]]],1);gl.drawElements(gl.TRIANGLES,g[3],gl.UNSIGNED_SHORT,g[2]*2);if(g[4]){mat(m.W[m.ix[g[1].slice(0,-1)+'L']],-1);gl.drawElements(gl.TRIANGLES,g[3],gl.UNSIGNED_SHORT,g[2]*2)}}}}
export function put3(c,h,al=1){if(!h||!h.pw)return false;const a0=c.globalAlpha,w=h.b[0]*2*h.s;c.globalAlpha=a0*al;c.drawImage(cv,h.x,h.y,h.pw,h.ph,-w/2,-h.b[1]*h.s-h.air,w,(h.b[1]+h.b[2])*h.s);c.globalAlpha=a0;return true}
export function draw3(c,name,p,yaw,s,q,al=1,glow=0,tint=W1,pitch){begin3();const h=add3(name,p,yaw,s,q,{glow,tint,pitch,mir:p.$m});flush3();return put3(c,h,al)}
