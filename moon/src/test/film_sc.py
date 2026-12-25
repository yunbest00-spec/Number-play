# scenes for film.py
r=await g.evaluate("""()=>{const G=__G,N=G.N,out={doors:G.W_().doors.filter(w=>!w.d.lift&&!w.d.gate).slice(0,30).map(w=>[w.d.id,w.d.room,w.d.ax,+w.d.p.toFixed(1),+w.d.c.toFixed(1),w.d.y,w.d.w]),srch:G.SEARCH.slice(0,40).map(s=>[s.t,+s.x.toFixed(1),+s.y.toFixed(1),+s.z.toFixed(1),+s.fx.toFixed(1),+s.fz.toFixed(1),+s.r.toFixed(2)]),hide:G.HIDE.slice(0,45).map(s=>[s.t,+s.x.toFixed(1),+s.y.toFixed(1),+s.z.toFixed(1),+s.fx.toFixed(1),+s.fz.toFixed(1),+s.r.toFixed(2)])};return out}""")
if os.environ.get('LIST'): print(json.dumps(r))

SC['look0']=["at(20,36.4,Math.PI/2)",1.0,"set(0,1,0)",1.0,('snap','fa0'),"set(0,1,1)",.7,('snap','fa1'),"at(12,20,2.6,-.12)",.8,('snap','fa2'),"__G.light=true",.3,('snap','fa3')]
