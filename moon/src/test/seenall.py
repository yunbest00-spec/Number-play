import os
# from how many places that can be reached is each ghost visible, in every room it may be found in? (near 1.5-4.5 m, far 4.5-8 m)
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.all=1;G.save.intro=1;G.save.tut=1;G.save.seen=new Proxy({},{get:()=>9,set:()=>true});G.begin(true,null,1)}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
for z in [int(v) for v in os.environ.get('Z','1,2,3,4,5,6,7,8,9,10,11,12').split(',')]:
    if z!=await g.evaluate("__G.L.ZID"): await g.evaluate("async z=>{__G.mode='load';await __G.ch.c.go(z);__G.mode='play'}",z)
    r=await g.evaluate("""async only=>{const M=await import('./js/ghosts.js'),G=__G,N=G.N,L=G.L,O=[];N.locked.clear();G.ghosts=[];
 for(const id in M.GHOSTS){const d=M.GHOSTS[id];if(id==='g_lift'||id==='g_last')continue;const sp=d.at&&d.at[L.ZID]?[['at',d.at[L.ZID]]]:d.roam&&d.roam[L.ZID]?d.roam[L.ZID].map(k=>[k,L.SPOTS[k]]):[];if(!sp.length||(only&&!only.split(',').includes(id)))continue;
  const mats={},rt=new (G.scene.constructor)(),a={root:rt,mats,meshes:[],part:{},t:0,step:0,anim(){},cur:0};
  for(const[k,s]of sp){let g;try{g=new M.Ghost(id,a,G,s,k)}catch(e){O.push([id,k,'ERR '+e.message]);continue}
   let near=0,far=0,all=0,out=0,mind=99;for(let w=0;w<48;w++)for(let D=1.2;D<8.2;D+=.5){const x=g.p.x+Math.sin(w/48*6.283)*D,z=g.p.z+Math.cos(w/48*6.283)*D,y=s.f*3.9,q=N.snap({x,y,z});if(!q||Math.hypot(q.x-x,q.z-z)>.35||Math.abs(q.y-y)>.5||!g.inside(q,-.2))continue;all++;
     const T={x:g.p.x,y:y+(g.up?2.2:id==='g_lock'?1.45:id==='g_quilt'||id==='g_wheel'||id==='g_seat'?.9:1.3),z:g.p.z};if(!N.sees({x:q.x,y:q.y+1.32,z:q.z},T,g.box)||N.veiled({x:q.x,y:q.y+1.32,z:q.z},T))continue;if(!N.flee(q,r=>!g.inside(r,1.2)))continue;D<4.5?near++:far++}
   O.push([id,k,near,far,all,g.locker?[g.locker.x,g.locker.z,g.locker.r&&+g.locker.r.toFixed(2)].join('/'):''])}}
 return O}""",os.environ.get('ONLY',''))
    for q in r: print(z,*q,'  <<<<' if (not isinstance(q[2],int) or q[2]+q[3]<8) else '')
