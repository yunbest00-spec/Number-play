// somebody walks into a white shape, is startled for a moment, and runs where the arrow points
window.bumpT=async(i,seed,o={})=>{const G=__G,P=G.P,N=G.N,In=G.In,g=G.ghosts[i];let s0=seed*7919+13;Math.random=()=>{s0=(s0*1664525+1013904223)%4294967296;return s0/4294967296};const wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),D2=Math.PI/180;
 N.locked.clear();G.locks={};G.UI.fade(0,1);if(G.phone)G.api.phone(false,1);G.mode='play';G.face=null;G.rise=null;G.cine=null;G.night.sc=G.night.ur=1e9;G.night.over=0;G.stalker.sleep();G.stalker.wk=0;G.stalker.on=0;G.grace=0;P.hide=null;P.busy=0;P.act=0;In.x=In.y=In.run=In.low=0;In.soft=0;G.tightF=o.tight??.3;
 for(const q of G.ghosts){q.shown=1;if(q===g||q.st!=='idle'){q.done=0;if(q.st==='gone'){q.gone=0;q.st='idle'}q.put(q.s)}q.cool=q===g?0:1e9;q.calm=0;if(q!==g)q.loan=()=>false}g.loan=null;
 let st=null;for(let a=0;a<40&&!st;a++){const w=a/40*6.28+seed,x=g.p.x+Math.sin(w)*2.2,z=g.p.z+Math.cos(w)*2.2,s=N.snap({x,y:g.s.f*3.9,z});if(s&&Math.hypot(s.x-x,s.z-z)<.4&&N.flee(s,r=>!g.inside(r,1.2)))st=s}if(!st)return{id:g.id,res:'no place'};Object.assign(P.p,st);P.vy=0;P.air=false;P.mode='walk';P.sp=P.vx=P.vz=0;P.stam=1;
 let t=0,at=-1,ta=-1,res='time',rt=.45+Math.random()*.4;const dt=1/30;for(let f=0;f<30*30;f++){t+=dt;if(G.mode==='down'){res='caught';break}
  if(at<0){if(g.st!=='idle'){at=t}else{const w=Math.atan2(g.p.x-P.p.x,g.p.z-P.p.z);P.cy=w;In.y=1;In.run=0;if(t>12){res='no contact';break}}}
  else{if(g.st==='attack'&&ta<0)ta=t-at;if(g.st==='idle'||g.st==='gone'){res='left';break}In.x=In.y=0;if(t-at>rt){const p=G.way&&G.way.p;if(p&&p.length){const n=p.find((q,i)=>i===p.length-1||Math.hypot(q.x-P.p.x,q.z-P.p.z)>.5),e=wrap(Math.atan2(n.x-P.p.x,n.z-P.p.z)-P.cy);P.cy+=Math.sign(e)*Math.min(Math.abs(e),200*D2*dt);In.x=-Math.sin(e);In.y=Math.cos(e);In.run=1}const a=G.act();if(a&&a.k==='door'&&!a.w.want)G.onAct()}}
  if(document.getElementById('ask').classList.contains('s')&&t%1<dt){const b=document.querySelectorAll('#ask .btn');b.length&&b[0].click()}
  await adv2(1,dt)}
 In.x=In.y=In.run=0;let k=0;while(G.mode==='down'&&k++<400)await adv2(1,dt);return{id:g.id,res,at:+at.toFixed(1),ta:+ta.toFixed(1)}};
