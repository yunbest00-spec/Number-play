"""Packs the game for the web: one code file, file marks for updates, offline storage. python3 build.py <out folder>"""
import os,sys,re,json,hashlib,shutil,subprocess
G=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));O=os.path.abspath(sys.argv[1]);ESB='/tmp/esb/node_modules/.bin/esbuild';T='/tmp/bsrc'
for d in(O,T): shutil.rmtree(d,ignore_errors=True)
os.makedirs(O+'/js/av');os.makedirs(O+'/js/ch');os.makedirs(O+'/img');os.makedirs(O+'/snd');os.makedirs(O+'/css');os.makedirs(O+'/bk')
girl=['long','pony','bob','wave','braid','mini'];boy=['s1','s2','s4','mini','bob']
av=['h_girl','h_boy']+['hr_girl_'+h for h in girl]+['hr_boy_'+h for h in boy]+[f'bg_{s}_{b}' for s in('girl','boy') for b in('see','full','side')]+[f[:-3] for f in sorted(os.listdir(G+'/js/av')) if f[:2] in('c_','b_')]
# only what belongs to the chapters that are finished goes along (LAST in js/chapters.js)
LAST=int(re.search(r'LAST=(\d)',open(G+'/js/chapters.js').read()).group(1));NEW={2:['g_cart','g_seat','g_dinea','g_dineb','g_tub','g_ceil','g_peep'],3:['g_wheel','g_xray','g_morg','g_surg','g_surgb','g_doll','g_nurse'],4:['g_swing','g_pond','g_crow','g_bier','g_dark','g_mound','g_last']};ZMAX=[4,7,10,12][LAST-1];LATER=[n for c in range(LAST+1,5) for n in NEW[c]]
def wanted(f):
    q=re.match(r'(?:lm|b)(\d+)\.',f);v=re.match(r'voice([3-5])\.',f);g=re.match(r'(?:c_)?(g_[a-z]+?)(?:_[fnea])?\.(?:webp|js)$',f);k=re.match(r'ch([1-4])\.webp',f)
    return not(q and int(q.group(1))>ZMAX or v and int(v.group(1))-1>LAST or g and g.group(1) in LATER or k and int(k.group(1))>LAST)
ch=['stalker','g_pool','g_lib','g_plaster','g_face','g_mask','g_lock','g_leg','g_cook','g_curtain','g_blink','g_runner','g_tag','g_lifta','g_liftb','g_quilt']+[n for c in range(2,LAST+1) for n in NEW[c] if os.path.exists(f'{G}/js/ch/{n}.js')]
img=[f for f in sorted(os.listdir(G+'/img')) if f[:4]!='old_' and wanted(f) and f not in('atlas.jpg','c_boy.jpg','c_girl.jpg','c_guard.jpg','e_boy.webp','e_girl.webp','e_girl_g.webp','logo_old.webp')]
mark={}
def put(src,key,dst):
    b=open(src,'rb').read();mark[key]=hashlib.md5(b).hexdigest()[:8];open(dst,'wb').write(b)
for n in av: put(f'{G}/js/av/{n}.js',f'./av/{n}.js',f'{O}/js/av/{n}.js')
for n in ch: put(f'{G}/js/ch/{n}.js',f'./ch/{n}.js',f'{O}/js/ch/{n}.js')
for n in img: put(f'{G}/img/{n}',f'./img/{n}',f'{O}/img/{n}')
for n in filter(wanted,sorted(os.listdir(G+'/snd'))): put(f'{G}/snd/{n}',f'./snd/{n}',f'{O}/snd/{n}')
for n in filter(wanted,sorted(os.listdir(G+'/bk'))): put(f'{G}/bk/{n}',f'./bk/{n}',f'{O}/bk/{n}')
os.makedirs(T)
for f in os.listdir(G+'/js'):
    if f.endswith('.js'): shutil.copy(f'{G}/js/{f}',T)
open(T+'/ver.js','w').write('const M='+json.dumps(mark,separators=(',',':'))+';export const V=p=>M[p]?p+"?v="+M[p]:p;\n')
subprocess.run([ESB,T+'/game.js','--bundle','--minify','--format=esm','--target=es2020','--charset=utf8','--legal-comments=eof',f'--alias:three={G}/lib/three.module.min.js',f'--outfile={O}/js/game.js','--log-level=warning'],check=True)
css=open(G+'/css/style.css').read();open(O+'/css/style.css','w').write(css)
h=lambda p:hashlib.md5(open(p,'rb').read()).hexdigest()[:8];gj='js/game.js?v='+h(O+'/js/game.js');cs='css/style.css?v='+h(O+'/css/style.css');lg='img/logo.webp?v='+mark['./img/logo.webp']
x=open(G+'/index.html').read();x=re.sub(r'<script type="importmap">.*?</script>','',x,flags=re.S).replace('href="css/style.css"',f'href="{cs}"').replace('src="js/game.js"',f'src="{gj}"').replace('src="img/logo.webp"',f'src="{lg}"')
x=x.replace('</body>','<script>addEventListener("load",()=>{if("serviceWorker"in navigator)setTimeout(()=>navigator.serviceWorker.register("sw.js").catch(()=>{}),9000)})</script></body>');open(O+'/index.html','w').write(x)
m=json.load(open(G+'/manifest.json'));m.update({'id':'./','start_url':'./','scope':'./','description':'한밤의 학교, 아파트, 병원, 공원묘지에서 휴대폰으로 귀신을 찍는 3D 공포게임' if LAST==4 else '한밤의 학교와 아파트에서 휴대폰으로 귀신을 찍는 3D 공포게임. 챕터 1부터 '+str(LAST)});json.dump(m,open(O+'/manifest.json','w'),ensure_ascii=False,indent=1)
url=lambda k:('js/'+k[2:] if k[2:5] in('av/','ch/') else k[2:])+'?v='+mark[k]
lst=[url(k) for k in mark]+[gj,cs]
# what the very first start needs; everything else is kept as soon as it has been used
first=['./ch/stalker.js','./bk/mo.bin','./av/c_grip.js','./av/h_girl.js','./av/hr_girl_pony.js','./av/bg_girl_side.js','./av/c_skin.js','./av/c_uniform.js','./av/c_uskirt.js','./av/c_sneakers.js','./av/b_basic_s.js','./av/h_boy.js','./av/hr_girl_long.js','./av/bg_girl_see.js','./av/hr_girl_bob.js','./av/bg_girl_full.js','./av/hr_boy_s1.js','./av/bg_boy_full.js','./av/c_uniform2.js','./av/c_uniform3.js','./av/c_slacks.js']+['./img/'+n for n in('lm.jpg','atlas.webp','grime.webp','decal.webp','cl_n.webp','brick.webp','n_brick.webp','ceil.webp','n_ceil.webp','paint.webp','n_paint.webp','panel.webp','n_panel.webp','slat.webp','n_slat.webp','terrazzo.webp','n_terrazzo.webp','tile.webp','n_tile.webp','trim.webp','n_trim.webp','vinyl.webp','n_vinyl.webp','wood.webp','n_wood.webp','wtile.webp','n_wtile.webp','signs.jpg','c_stalker.webp','stalker_f.webp','stalker_n.webp','stalker_e.webp','hr_wet.webp','h_girl.webp','h_boy.webp','hr_long.webp','hr_pony.webp','hr_bob.webp','hr_s1.webp','c_uniform2.webp','c_uniform3.webp','c_slacks.webp','hair.png','c_uniform.webp','c_uskirt.webp','logo.webp','icon192.png')]+['./bk/b1.bin']+['./snd/'+n for n in sorted(os.listdir(G+'/snd')) if not re.match(r'voice[3-5]\.',n)]
core=['./','manifest.json',gj,cs]+[url(k) for k in first]
open(O+'/sw.js','w').write('''// 달그늘: keeps the game on the phone. A file is fetched again only when its mark (?v=) changes.
const NAME='dalgeuneul',CORE=%s,LIST=%s;
const abs=u=>new URL(u,self.registration.scope).href;
self.addEventListener('install',e=>e.waitUntil(caches.open(NAME).then(async c=>{for(const u of CORE)if(!(await c.match(abs(u))))await c.add(new Request(abs(u),{cache:u.includes('?v=')?'default':'no-cache'}))}).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.open(NAME).then(async c=>{const ok=new Set([...LIST,...CORE].map(abs));for(const r of await c.keys())if(!ok.has(r.url))await c.delete(r)}).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||!r.url.startsWith(self.registration.scope))return;
 if(r.mode==='navigate'){e.respondWith(fetch(r,{cache:'no-cache'}).then(a=>{if(a.ok){const b=a.clone();caches.open(NAME).then(c=>c.put(abs('./'),b))}return a}).catch(()=>caches.open(NAME).then(c=>c.match(abs('./')))));return}
 e.respondWith(caches.open(NAME).then(c=>c.match(r).then(m=>m||fetch(r).then(a=>{if(a.ok&&a.status===200&&r.url.includes('?v='))c.put(r,a.clone());return a}))))});
'''%(json.dumps(core),json.dumps(lst)))
open(O+'/NOTICE.txt','w').write('''달그늘에 쓰인 외부 자료

three.js (https://threejs.org) - MIT License, Copyright 2010-2025 three.js authors
MakeHuman 기본 인체와 시스템 자산(머리카락, 속눈썹) - CC0 1.0 (https://static.makehumancommunity.org)
표지판, 칠판, 제목 그림의 글꼴 - Noto Sans CJK KR, Noto Serif CJK KR - SIL Open Font License 1.1
등장인물과 귀신의 목소리 - Supertone의 Supertonic 3으로 만든 인공지능 합성 음성이며 실제 사람의 목소리가 아닙니다 (모델 BigScience OpenRAIL-M, 프로그램 MIT, https://github.com/supertone-inc/supertonic)
주인공 얼굴의 바탕 그림 - 제작자가 이미지 생성 인공지능(Gemini)으로 만든 가상 인물 그림

걷기, 뛰기, 기어가기 같은 몸동작 - CMU Graphics Lab Motion Capture Database (http://mocap.cs.cmu.edu)
  The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.

무대, 소품, 옷, 가방, 귀신, 빛, 음악, 효과음은 이 게임을 위해 새로 만들었습니다.
이 게임에 나오는 장소와 등장인물은 모두 가상입니다.
''')
shutil.copy(G+'/lib/LICENSE',O+'/three-LICENSE.txt')
sz=lambda k:os.path.getsize(O+'/'+url(k).split('?')[0]);print('files',sum(len(f) for _,_,f in os.walk(O)),'total MB',round(sum(os.path.getsize(os.path.join(a,b)) for a,_,f in os.walk(O) for b in f)/1e6,1),'first start MB',round((sum(sz(k) for k in first)+os.path.getsize(O+'/js/game.js'))/1e6,1),'code KB',os.path.getsize(O+'/js/game.js')//1024)
