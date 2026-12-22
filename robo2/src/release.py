import hashlib,os,json,re,sys
D='/home/claude/r2/dist';v=hashlib.md5(open(D+'/game.js','rb').read()).hexdigest()[:8]
h=open(D+'/index.html').read();h=re.sub(r'src="game\.js[^"]*"',f'src="game.js?v={v}"',h);open(D+'/index.html','w').write(h)
A=['./','./index.html',f'./game.js?v={v}','./manifest.webmanifest','./icon-192.png','./icon-512.png']+['./a/'+f for f in sorted(os.listdir(D+'/a'))]
s=open(D+'/sw.js').read();s=re.sub(r"robo2-\d+","robo2-"+sys.argv[1],s,1);s=re.sub(r"const CORE=\[.*?\];","const CORE="+json.dumps(A)+";",s,flags=re.S);open(D+'/sw.js','w').write(s);print(v,len(A))
