// lighter triangle lists for machines that come in crowds: same points, about a quarter of the triangles
// run after kits.py; safe to run again
import fs from'fs';import{MeshoptSimplifier as M}from'meshoptimizer';await M.ready;
const DIR=process.argv[2]||'dist/a/',J='src/p3.json',D=JSON.parse(fs.readFileSync(J)),WHO=['beetle','drone','mantis','scorp','rhino','gorilla','spider','bat','wheel','troop'],WANT=+(process.argv[3]||1500);
for(const k of WHO){const m=D[k];if(!m)continue;const f=DIR+(m.bin||m.tex)+'.bin',b=fs.readFileSync(f),nv=b.readUInt32LE(0);let ni=0;for(const g of m.parts){g.length=5;ni=Math.max(ni,g[2]+g[3])}
  const P=new Float32Array(nv*3),A=new Float32Array(nv*5);for(let i=0;i<nv;i++){const o=8+i*16;for(let c=0;c<3;c++){P[i*3+c]=b.readInt16LE(o+c*2);A[i*5+2+c]=b.readInt8(o+10+c)/127}A[i*5]=b.readUInt16LE(o+6)/65535;A[i*5+1]=b.readUInt16LE(o+8)/65535}
  const I=new Uint32Array(ni);for(let i=0;i<ni;i++)I[i]=b.readUInt16LE(8+nv*16+i*2);const all=m.parts.reduce((s,g)=>s+g[3]*(g[4]?2:1),0)/3,q=Math.min(1,WANT/all),add=[];let at=ni,tot=0;
  for(const g of m.parts){const src=I.slice(g[2],g[2]+g[3]);const[r]=M.simplifyWithAttributes(src,P,3,A,5,[1.2,1.2,.25,.25,.25],null,Math.max(36,Math.round(src.length*q/3)*3),.12,[]);g.push(at,r.length);for(const v of r)add.push(v);at+=r.length;tot+=r.length/3*(g[4]?2:1)}
  const o=Buffer.alloc(8+nv*16+at*2);b.copy(o,0,0,8+nv*16+ni*2);o.writeUInt32LE(at,4);add.forEach((v,i)=>o.writeUInt16LE(v,8+nv*16+(ni+i)*2));fs.writeFileSync(f,o);console.log(k,all,'->',tot)}
fs.writeFileSync(J,JSON.stringify(D));
