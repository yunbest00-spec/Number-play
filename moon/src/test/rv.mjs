// views of every room of a zone: node rv.mjs 8 full > v8.json
const L=await import('/home/claude/game/js/level.js');const z=+process.argv[2],full=process.argv[3]==='full'?1:0,o=[];L.use(z);let i=0;
for(const[f,id,x0,z0,x1,z1]of L.RECTS){if(id==='lift'||id==='sa')continue;const w=x1-x0,d=z1-z0,y=f*3.9,long=Math.max(w,d)>2.6*Math.min(w,d);let cam,at;if(long){if(w>d){cam=[x0+.8,y+1.9,(z0+z1)/2+.4];at=[x0+14,y+1.1,(z0+z1)/2]}else{cam=[(x0+x1)/2+.3,y+1.9,z1-.8];at=[(x0+x1)/2,y+1.1,z1-14]}}
 else{const s=i%2;cam=[s?x0+.5:x1-.5,y+2.7,z1-.5];at=[s?x0+w*.62:x1-w*.62,y+.7,z0+d*.36]}
 o.push({...(i?{}:{z}),n:`${z}_${id}`,...(full?{full:1}:{}),cam:cam.map(v=>+v.toFixed(2)),at:at.map(v=>+v.toFixed(2)),fov:74});i++}
console.log(JSON.stringify(o));
