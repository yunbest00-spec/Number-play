import{writeFileSync}from'fs';import*as L from'/home/claude/game/js/level.js';import*as N from'/home/claude/game/js/nav.js';
const fd=p=>Math.max(.75,(L.FOOT[p.t]||[0,0])[1]/2+.45);for(const z of process.argv[2].split(',').map(Number)){L.use(z);N.build();const S={x:L.START[0],y:L.START[1],z:L.START[2]};const chk=(n,p)=>{const d=N.reach(S,p);const q={...p};N.collide(q);const push=Math.hypot(q.x-p.x,q.z-p.z);if(!isFinite(d)||push>.05)console.log('zone',z,'!',n,isFinite(d)?'':'UNREACHABLE',push>.05?'pushed '+push.toFixed(2):'',JSON.stringify(p))};
 for(const p of L.PROPS){if(!p.hide&&!p.search)continue;const f=p.t==='stall'?{x:p.x,z:p.z-1.35}:p.t==='bed'?{x:p.x+.3,z:p.z-1.0}:{x:p.x+Math.sin(p.r)*fd(p),z:p.z+Math.cos(p.r)*fd(p)};chk((p.hide?'hide ':'search ')+p.t+' f'+p.f+' '+L.roomAt(p.f,p.x,p.z),{x:f.x,y:p.y+(p.up||0),z:f.z})}
 for(const[r,f,x,zz,a,n]of L.SAVES)chk('save '+n,{x:x+Math.sin(a)*.74,y:f*3.9,z:zz+Math.cos(a)*.74});
 for(const k in L.SPOTS){const s=L.SPOTS[k];chk('spot '+k,{x:s.x,y:s.f*3.9+(s.h||0),z:s.z})}
 for(const w of L.WAKE)chk('wake',{x:w[0],y:w[1],z:w[2]});
 for(const[r,f,x,zz,a,n]of L.SAVES)for(const k in L.SPOTS){const s=L.SPOTS[k];const p={x:x+Math.sin(a)*.74,z:zz+Math.cos(a)*.74};if(s.f===f&&Math.hypot(p.x-s.c[0],p.z-s.c[1])<s.rad+.3)console.log('zone',z,'save inside haunt',n,k)}
 const g=L.GRID,out={z,g,boxes:L.buildCollision(),spots:L.SPOTS,saves:L.SAVES,props:L.PROPS.filter(p=>p.hide||p.search).map(p=>[p.f,p.x,p.z,p.hide?1:0]),cells:[]};
 for(let l=0;l<2;l++)for(let j=0;j<g.h;j++)for(let i=0;i<g.w;i++){const p={x:g.x0+(i+.5)*.4,z:g.z0+(j+.5)*.4,y:l*3.9};const s=N.snap(p);if(s&&Math.abs(s.x-p.x)<.01&&Math.abs(s.z-p.z)<.01&&Math.abs(s.y-p.y)<2)out.cells.push([l,i,j,+s.y.toFixed(2)])}
 writeFileSync(`/home/claude/work/z${z}.json`,JSON.stringify(out));const Q=L.buildQuads();console.log('zone',z,'props',L.PROPS.length,'quads',Q.length)}
