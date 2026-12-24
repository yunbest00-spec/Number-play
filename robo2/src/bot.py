import asyncio,sys,json
from playwright.async_api import async_playwright
BOT="""
(async(id,diff,who,skill)=>{window.__nogl=1;T.save.nmA=1;T.save.sc={pro:1,a1:1,a2:1,a3:1,end:1};window.ULW='';const $=s=>document.querySelector(s);window.__stop=1;document.querySelectorAll('.scr').forEach(s=>s.classList.remove('on'));T.save.diff=diff;T.save.who=who;T.begin(id);await new Promise(r=>setTimeout(r,700));
const pd=s=>$(s).dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));const qz={ok:0,ng:0};let merges=0,ff=0,lv=[],nextL=60,peak=0,pt=0,chests=0;const t0=performance.now();let ms=0,fr=0;
while(performance.now()-t0<260000){
 if($('#dlg').classList.contains('on')){$('#dlg').click();$('#dlg').click()}
 if($('#offer').classList.contains('on')){if($('#offer').classList.contains('chest')){$('#offer').click()}else{const B=[...document.querySelectorAll('#offer .cd')];const b=B.find(x=>x.classList.contains('ev'))||(Math.random()<.65&&B.find(x=>/스킬/.test(x.textContent)))||B[Math.random()*B.length|0];b&&b.click()}}
 if($('#phone').classList.contains('on')&&!$('#phone').classList.contains('ok')&&!$('#phone').classList.contains('ng')){const o=$('#pb.one button');if(o)o.click();else if(Math.random()<.72){const q=PZ.q,pd1=b=>b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}));if(q.want)for(const k of q.want)pd1(PZ.B.find(b=>b.dataset.k===k));else pd1(PZ.B.find(b=>b.dataset.ok));qz.ok++}else{PZ.over(0,'x');qz.ng++}}
 if(G.mode==='ult'){let n=0;while(G.mode==='ult'&&n++<1600){UL.step(.02);if(Math.random()<skill*(UL.kind==='mash'?.16:.35)){const q=UL.sol();if(q)UL.tap(...q)}}const e=G.boss;(window.ULS=window.ULS||[]).push(UL.kind+(G.me.hp))}
 if(G.mode==='cine'){for(let i=0;i<400&&G.mode==='cine';i++)T.cineStep(.05)}
 if($('#res').classList.contains('on'))return{r:$('#res .in').className,time:Math.round(G.time),lv:G.me.lv,kills:G.kills,dmg:G.dmgT,gears:G.gears,merges,ff,qz,crits:G.me.crn||0,ev:(G.evQ?G.evQ.k:'')+':'+(G.evR??'-'),ults:(window.ULS||[]).length,ulw:window.ULW,peak,lvAtMin:lv,hp:Math.round(G.me.hp)+'/'+G.me.max,arms:G.me.arms,evo:Object.keys(G.me.evo),pas:G.me.pas,dps:Object.fromEntries(Object.entries(G.me.dps).map(([k,v])=>[k,Math.round(v)])),stepMs:+(ms/fr).toFixed(2)};
 if(G.mode==='play'){const q0=performance.now();for(let k=0;k<40&&G.mode==='play';k++){const m=G.me;if(G.time>nextL){lv.push(m.lv);nextL+=60}let ax=0,ay=0,n=0;for(const e of G.foes){if(e.dead)continue;n++;const x=m.x-e.x,y=m.y-e.y,d=Math.hypot(x,y)-e.r;if(d<150){const w=(150-d)/150;ax+=x/(d+e.r)*w;ay+=y/(d+e.r)*w}}peak=Math.max(peak,n);
   for(const q of G.marks)if(Math.random()<skill&&q.k==='c'&&Math.hypot(m.x-q.x,m.y-q.y)<q.r+20){ax+=(m.x-q.x)/60;ay+=(m.y-q.y)/60}
   let g=null,bd=1e9;for(const i of G.gems){const d=Math.hypot(i.x-m.x,i.y-m.y);if(d<bd){bd=d;g=i}}for(const i of G.items)if(i.big&&i.k!=='coin'){const d=Math.hypot(i.x-m.x,i.y-m.y)*.5;if(d<bd){bd=d;g=i}}for(const i of G.props)if(i.k==='gift'){const d=Math.hypot(i.x-m.x,i.y-m.y)*.5;if(d<bd){bd=d;g=i}}
   {const E=G.ev;let q=null,b=1e9;if(E&&E.on){if(E.k==='save')for(const n of G.npc){if(!n.ev||n.on)continue;const d=Math.hypot(n.x-m.x,n.y-m.y);if(d<b){b=d;q=n}}else if(E.k==='tower')for(const n of G.foes){if(!n.twr||n.dead)continue;const d=Math.hypot(n.x-m.x,n.y-m.y);if(d<b){b=d;q=n}}else if(E.k==='prot'&&G.prot){b=Math.hypot(G.prot.x-m.x,G.prot.y-m.y);if(b>150)q=G.prot}if(q){if(b>(E.k==='save'?50:110)){ax+=(q.x-m.x)/b*1.5;ay+=(q.y-m.y)/b*1.5}g=null}}}
   if(g){const d=Math.hypot(g.x-m.x,g.y-m.y);ax+=(g.x-m.x)/d*.55;ay+=(g.y-m.y)/d*.55}ax+=(G.W.L*.35-m.x*.7-m.y*.7)*0;const W=G.W;const v=(m.y-m.x)*.7071;if(v<90){ax-=.3;ay+=.3}if(v>W.W-90){ax+=.3;ay-=.3}
   G.joy.m=Math.hypot(ax,ay)>.08?1:0;G.joy.a=Math.atan2(ay,ax);if(k===7)pd('#b1');if(k===23)pd('#b2');if(k===3&&T.canMerge()){merges++;pd('#bM');break}if(m.dual>0&&m.fin&&m.finT<=0&&k===5){ff++;pd('#bM');break}if(m.hp<m.max*.4&&n>8&&k%20===0)pd('#bD');
   T.update(1/40)}ms+=performance.now()-q0;fr+=40}
 await new Promise(r=>setTimeout(r,G.mode==='play'?0:G.mode==='offer'?300:60))}
return{r:'timeout',mode:G.mode,time:G.time,lv:G.me.lv,kills:G.kills,foes:G.foes.length}})
"""
async def main(jobs,skill):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader'])
        async def one(i,d,w,o):
            pg=await b.new_page(viewport={'width':844,'height':390});pg.on('pageerror',lambda e:print('ERR',i,d,e,(getattr(e,'stack','') or '')[:300]))
            await pg.goto('http://localhost:8123/dist/index.html');await pg.wait_for_function('window.READY',timeout=60000);await pg.evaluate("T.save.ntc=1;T.save.les=Object.fromEntries(['mv','atk','xp','dash','b1','b2','obj','mark','gau','mg','fin','card','all','mv_dash','mv_leap','mv_shove','mv_guard','mv_fly','u_aim','u_shield','u_elem','u_mash','q_math','q_seq','q_piece','q_shadow','q_arrow','q_order'].map(k=>[k,1]));0");await pg.evaluate("(([n,up,it,dz,lv,who,wp])=>{T.save.clear={};for(let i=1;i<n;i++)T.save.clear[i]=1;T.save.own={};T.save.cday='2099-01-01';T.save.got={};if(wp)T.save.wp[who]=wp;for(const w of ['police','dozer','fork','spike','jet','panzer']){T.save.own[w]={up:{},it:{}};for(const g of['atk','spd','def','hp','ski','gol']){let q=up;for(let r=0;r<3;r++)for(const p in T.PART)if(T.PART[p].g===g&&q>0){T.save.own[w].up[p]=r+1;q--}}for(const k of ['heal','bomb','shield','magnet','freeze','battery','flare','chest'])T.save.own[w].it[k]=Math.min(5,it)}T.save.dz=dz?[n,n,0,0,0,0]:[0,0,0,0,0,0];for(const k of ['police','dozer','fork','spike','jet','panzer'])T.save.rob[k]={lv:lv||1+Math.round(n*.8),xp:0}})(%s)"%json.dumps([i if isinstance(i,int) else 11,o[0],o[1],o[2],o[3] if len(o)>3 else 0,w.split(':')[0],(w.split(':')+[''])[1]]))
            r=await pg.evaluate(BOT+f"({json.dumps(i)},'{d}','{w.split(':')[0]}',{skill})");print(i,d,w,o,{k:r.get(k) for k in('r','time','lv','kills','dmg','gears','merges','qz','ev','ults','ulw','hp','stepMs')},{k:v for k,v in sorted(r.get('dps',{}).items(),key=lambda q:-q[1])[:8]} if '-d' in sys.argv else '',flush=True);await pg.close()
        for k in range(0,len(jobs),2): await asyncio.gather(*[one(*j) for j in jobs[k:k+2]])
        await b.close()
J=[]
for a in [x for x in sys.argv[2:] if x!='-d']:
    q=a.split(',');i,d,w=q[:3];n=int(i) if i.isdigit() else 9;o=[int(v) for v in q[3].split('/')] if len(q)>3 else [int((n-1)*.6),int((n-1)*.35),0];J.append((int(i) if i.isdigit() else i,d,w,o))
asyncio.run(main(J,float(sys.argv[1])))
