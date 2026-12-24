import base64
await g.wait_for_function("window.__G&&__G.mode==='tap'",timeout=120000)
await g.evaluate("""()=>{const G=__G;window.err=[];addEventListener('unhandledrejection',e=>err.push(String(e.reason&&e.reason.stack||e.reason)));G.UI.first(0);G.manual=1;G.nodraw=1;G.save.named=1;G.save.intro=1;G.save.tut=1;G.pick=['g_pool','g_face','g_blink'];G.begin(true);
window.run=(n,dt=1/30)=>{G.nodraw=1;for(let i=0;i<n;i++)G.frame(dt)}}""")
await g.wait_for_function("__G.mode==='play'",timeout=90000)
await g.evaluate("()=>{document.querySelector('#ui').style.display='none';__G.grace=1e9}")
i=0
for light in (0,1):
    for n,(x,y,turn) in {'앞':(0,1,0),'왼쪽':(-1,0,0),'오른쪽':(1,0,0),'뒤':(0,-1,0),'서서 왼쪽 보기':(0,0,.8),'서서 뒤 보기':(0,0,2.4)}.items():
        b=await g.evaluate("""([light,x,y,turn])=>{const G=__G;Object.assign(G.P.p,{x:14.5,y:0,z:29});G.P.cy=G.P.yaw=0;G.P.cp=-.05;G.P.sp=0;G.In.x=G.In.y=0;if(!!G.light!==!!light)G.api.light(!!light);run(12);G.In.x=x;G.In.y=y;run(26);if(turn){G.P.cy=turn;run(9)}
        const p=G.P.p,c=G.cam,s=G.scene;c.fov=34;c.position.set(p.x+1.9,1.75,p.z+2.6);c.up.set(0,1,0);c.lookAt(p.x,.82,p.z);c.updateProjectionMatrix();G.R.toneMappingExposure=2.2;G.R.render(s,c);const u=G.R.domElement.toDataURL('image/jpeg',.9);G.R.toneMappingExposure=1;return u}""",[light,x,y,turn]);open(f'/home/claude/work/v{i}.jpg','wb').write(base64.b64decode(b.split(',')[1]));i+=1
print(await g.evaluate("err"))
