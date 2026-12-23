import hashlib,os,json,re,sys
# python3 release.py <n> : marks every changing file with its own hash and writes the offline list
D='/home/claude/r2/dist';md=lambda f,n:hashlib.md5(open(f,'rb').read()).hexdigest()[:n];v=md(D+'/game.js',8)
F=sorted(os.listdir(D+'/a'));Q={f:md(D+'/a/'+f,6) for f in F if f.startswith(('p3_','c_','v_','map')) or f.endswith(('.woff2','.mp3'))};AV={f:q for f,q in Q.items() if not f.endswith('.woff2')}
h=open(D+'/index.html').read();h=re.sub(r'<script>window\.AV=.*?</script>','',h);h=re.sub(r'<script src="game\.js[^"]*"',lambda m:'<script>window.AV='+json.dumps(AV,separators=(',',':'))+f'</script><script src="game.js?v={v}"',h)
h=re.sub(r'a/(\w+\.woff2)(\?\w+)?',lambda m:'a/'+m[1]+'?'+Q[m[1]],h);open(D+'/index.html','w').write(h)
A=['./','./index.html',f'./game.js?v={v}','./manifest.webmanifest','./icon-192.png','./icon-512.png']+['./a/'+f+('?'+Q[f] if f in Q else '') for f in F]
s=open(D+'/sw.js').read();s=re.sub(r"robo2-\d+","robo2-"+sys.argv[1],s,count=1);s=re.sub(r"const CORE=\[.*?\];",lambda m:"const CORE="+json.dumps(A)+";",s,flags=re.S)
s=re.sub(r"caches\.match\(r\)\.then\(m=>m\|\|fetch\(r\)(\.catch\(\(\)=>caches\.match\(r,\{ignoreSearch:true\}\)\))?\)","caches.match(r).then(m=>m||fetch(r).catch(()=>caches.match(r,{ignoreSearch:true})))",s)
open(D+'/sw.js','w').write(s);print(v,len(A),'marked',len(Q))
