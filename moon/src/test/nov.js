// a person who holds the phone for the first time: slow thumbs, late reactions, presses too early now and then
window.nov=async(i,seed,o={})=>{const G=__G,P=G.P,N=G.N,In=G.In,L=G.L,g=G.ghosts[i];let s0=seed*7919+13;const rnd=()=>{s0=(s0*1664525+1013904223)%4294967296;return s0/4294967296};Math.random=rnd;
 const wrap=a=>{while(a>Math.PI)a-=2*Math.PI;while(a<-Math.PI)a+=2*Math.PI;return a},D2=Math.PI/180,FH=3.9;
 N.locked.clear();G.locks={};G.UI.fade(0,1);if(G.phone)G.api.phone(false,1);G.mode='play';G.face=null;G.rise=null;G.cine=null;G.night.sc=G.night.ur=1e9;G.night.tl=G.night.tm=300;G.night.over=0;G.stalker.sleep();G.stalker.wk=0;G.stalker.on=0;G.batt=100;G.grace=0;P.hide=null;P.busy=0;P.act=0;In.x=In.y=In.run=In.low=0;In.soft=0;
 for(const q of G.ghosts){q.shown=1;if(q.rec)q.rec.done=0;if(q===g||q.st!=='idle'){q.done=0;if(q.st==='gone'){q.gone=0;q.st='idle'}q.put(q.s)}q.cool=q===g?0:1e9;if(q!==g)q.loan=()=>false}g.loan=null;g.hits=o.hits||0;
 // somewhere in the room, 3.5 to 6 metres away, looking elsewhere
 const c=[];for(let a=0;a<28;a++)for(const d of[3.6,4.6,5.6]){const w=a/28*6.283,x=g.p.x+Math.sin(w)*d,z=g.p.z+Math.cos(w)*d,y=g.s.f*FH,s=N.snap({x,y,z});if(!s||Math.hypot(s.x-x,s.z-z)>.4||Math.abs(s.y-y)>.5||!g.inside(s,-.6))continue;if(N.sees({x:s.x,y:s.y+1.4,z:s.z},{x:g.p.x,y:y+(g.def.up?2:1.2),z:g.p.z},g.box))c.push({s,k:Math.abs(wrap(w-g.r))})}
 if(!c.length)for(let a=0;a<36;a++)for(const d of[1.6,2.2,3,4,5.5,7]){const w=a/36*6.283,x=g.p.x+Math.sin(w)*d,z=g.p.z+Math.cos(w)*d,y=g.s.f*FH,s=N.snap({x,y,z});if(s&&Math.hypot(s.x-x,s.z-z)<.5&&Math.abs(s.y-y)<.5&&g.inside(s,-.3)&&[.6,1.0,1.5,2].some(h=>N.sees({x:s.x,y:s.y+1.4,z:s.z},{x:g.p.x,y:y+h,z:g.p.z},g.box)))c.push({s,k:Math.abs(wrap(w-g.r))})}{const k=c.filter(q=>N.flee(q.s,r=>!g.inside(r,1.2)));if(!k.length)return{id:g.id,err:'no place '+c.length};c.length=0;c.push(...k)}
 if(!c.length)return{id:g.id,err:'no place'};c.sort((a,b)=>a.k-b.k);const st=c[Math.min(c.length-1,rnd()*Math.max(1,c.length*.6)|0)].s;Object.assign(P.p,st);P.vy=0;P.air=false;P.mode='walk';P.pv=null;P.sp=P.vx=P.vz=0;P.stam=1;const to0=Math.atan2(g.p.x-st.x,g.p.z-st.z),sg=rnd()<.5?-1:1;P.cy=P.yaw=to0+sg*(o.far?35+rnd()*95:12+rnd()*40)*D2;if(o.tight==='real')G.tightF=Math.max(0,Math.min(1,(o.c-1)*.15+((seed*3)%8)/7*(o.c>3?.55:.5)));else if(o.tight!=null)G.tightF=o.tight;g.put(g.s);g.hits=o.hits||0;P.cp=-.08;G.UI.sub('');G.api.phone(true,1);G.setTab('cam');
 window.tw=0;const H={rt:.42+rnd()*.34,vm:(42+rnd()*34)*D2,gain:1.0+rnd()*.9,start:.6+rnd()*.8,thumb:.35+rnd()*.3,early:rnd()<.5,hold:rnd()<(o.hold??.5),dir:rnd()<.5?1:-1},dt=1/30,v=new(P.p.constructor===Object?Object:Object)();
 let t=0,seen=0,sawT=-1,nT=-1,shotT=-1,pressAt=-1,busy=0,wob=rnd()*9,res='time',earlyDone=0,lift=0,askT=0,attT=-1,ph=1,runT=-1,path=null,pk=0,holding=0,d0=0,doorT=0;
 const V=G.cam.position.clone(),eT=()=>{g.target(V);const a=Math.atan2(V.x-G.cam.position.x,V.z-G.cam.position.z),b=Math.atan2(V.y-G.cam.position.y,Math.hypot(V.x-G.cam.position.x,V.z-G.cam.position.z));return[wrap(a-P.cy),b-P.cp]};
 const exit=()=>{let b=null,bd=1e9;for(let k=0;k<60;k++){const c=N.randomSpot(rnd);if(!c||g.inside(c,1.4))continue;const p=N.path(P.p,c);if(!p)continue;let l=0,q=P.p;for(const n of p){l+=Math.hypot(n.x-q.x,n.z-q.z);q=n}if(l<bd){bd=l;b=p}}return b};
 const down=e=>document.getElementById(e).dispatchEvent(new PointerEvent('pointerdown',{pointerId:1})),up=e=>document.getElementById(e).dispatchEvent(new PointerEvent('pointerup',{pointerId:1}));
 for(let f=0;f<30*(o.max||60);f++){t+=dt;if(G.mode==='down'){res=shotT>=0?'lost':'caught';break}if(g.done||g.st==='gone'){res='saved';break}
  if(g.st==='aware'&&nT<0){nT=t;d0=g.dist();busy=Math.max(busy,H.start)}
  if(g.st==='rage'&&(f%6)===0&&o.trace){const w=G.way;let l=0,q=P.p;if(w)for(const n of w.p){l+=Math.hypot(n.x-q.x,n.z-q.z);q=n}(window.tr=window.tr||[]).push([g.id,(t-(shotT<0?t:shotT)).toFixed(1),'d'+g.dist().toFixed(1),'way'+l.toFixed(1),'sp'+P.sp.toFixed(1),G.phone?'ph':'',(G.act()||{}).k||'',g.stn.toFixed(1),'c'+Math.hypot(P.p.x-g.s.c[0],P.p.z-g.s.c[1]).toFixed(1)+'/'+g.s.rad].join(' '))}if(g.st==='rage'&&shotT<0){shotT=t;runT=t+H.rt+.45+rnd()*.35}
  if(g.st==='attack'&&attT<0){attT=t;runT=t+H.rt+.7}
  if(shotT<0&&nT>=0&&g.st==='idle'&&t-nT>.6){res='left';break}
  if(document.getElementById('ask').classList.contains('s')){askT+=dt;if(askT>1.25){askT=0;const b=document.querySelectorAll('#ask .btn');b.length&&b[rnd()*b.length|0].click()}}else askT=0;
  if(runT>=0&&t>=runT){ // away with the phone and out
   if(G.phone){down('pdown');runT=t+.25}else{if(G.way&&G.way.p){path=G.way.p.map(q=>({...q}))}else if(!path||(pk+=dt)>1.2){pk=0;path=exit()}if(path&&path.length){const n=path.find((q,i)=>i===path.length-1||Math.hypot(q.x-P.p.x,q.z-P.p.z)>.5);if(!(G.way&&G.way.p)&&Math.hypot(path[0].x-P.p.x,path[0].z-P.p.z)<.35)path.shift();else{const e=wrap(Math.atan2(n.x-P.p.x,n.z-P.p.z)+Math.sin(t*2.1+H.rt*9)*.16-P.cy);P.cy+=Math.sign(e)*Math.min(Math.abs(e),200*D2*dt);const w=e,x=Math.sin(w),y=Math.cos(w);In.x=-x;In.y=y;In.run=1}}const ac=G.act();if(ac&&ac.k==='door'&&!ac.w.want){In.x=In.y=0;if((doorT+=dt)>.40){doorT=0;G.onAct()}}else doorT=0}}
  else if(G.phone){const w=g.view(G.cam,G.rect),[ey,ep]=eT();wob+=dt;
   if(!w){seen=Math.max(0,seen-dt);if(sawT<0||t-sawT>1.2){const h=G.side!=null&&G.side!==0?-G.side:H.dir;P.cy+=h*H.vm*.8*dt}if(sawT>=0&&seen<=0){const k=H.gain*.9;P.cy+=Math.max(-H.vm,Math.min(H.vm,ey*k))*dt;P.cp+=Math.max(-H.vm*.6,Math.min(H.vm*.6,ep*k))*dt}}
   else{seen+=dt;if(seen>H.rt){if(sawT<0)sawT=t;if(busy<=0){const n=Math.sin(wob*2.3)*2.2*D2+Math.sin(wob*5.1)*1.2*D2;P.cy+=Math.max(-H.vm,Math.min(H.vm,(ey+n)*H.gain))*dt;P.cp+=Math.max(-H.vm*.6,Math.min(H.vm*.6,(ep+n*.5)*H.gain))*dt}
     if(g.id==='g_dark'&&o.wise&&g.grow>1.25)P.cp-=.9*dt;
     // the thumb goes to the button: no aiming meanwhile (unless the button itself can be dragged)
     const ready=g.focus>=.8;if(G.holdShot&&H.hold){if(!holding&&seen>H.rt+.5&&busy<=0){holding=1;down('shot')}}
     else{if(H.early&&!earlyDone&&g.focus>.45&&g.focus<.75){earlyDone=1;down('shot');up('shot');busy=.35}
      if(ready&&pressAt<0&&busy<=0){pressAt=t+H.rt*.7+H.thumb;busy=H.rt*.7+H.thumb+.15}if(pressAt>=0&&t>=pressAt){down('shot');up('shot');pressAt=-1;busy=.2}}}}
   if(busy>0)busy-=dt;
   if(g.id==='g_tag'&&g.st==='aware'){const want=g.phase==='say'&&g.dist()>2.1?1:0;if(want!==(window.tw||0)){lift+=dt;if(lift>H.rt*(want?1:.85)){window.tw=want;lift=0}}else lift=0;In.y=window.tw?1:0;In.x=0;if(In.y)P.cy=Math.atan2(g.p.x-P.p.x,g.p.z-P.p.z)}
   else if(g.id==='g_dark'||1){if(g.id!=='g_tag'){In.y=0;In.x=0}}}
  await adv2(1,dt);if(G.mode==='cine'){let k=0;while(G.mode==='cine'&&k++<600)await adv2(1,dt)}}
 if(holding)up('shot');In.x=In.y=In.run=0;let k=0;if(G.mode==='down'){while(G.mode==='down'&&k++<400)await adv2(1,dt)}if(G.phone)G.api.phone(false,1);
 return{id:g.id,res,find:sawT,note:nT,shot:shotT<0?null:+(shotT-nT).toFixed(1),att:attT<0?null:+(attT-nT).toFixed(1),t:+t.toFixed(1),early:H.early?1:0,hold:H.hold?1:0}};
