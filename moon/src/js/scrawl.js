// One shaky hand writes everywhere: on the paper in the opening and on the pillar in the practice.
const c=(x,y,r,ry=r)=>Array.from({length:22},(_,i)=>{const a=-1.7-i/20*6.5;return[x+Math.cos(a)*r*(1+.05*Math.sin(i*1.7)),y+Math.sin(a)*ry]});
const LET={
 찾:[[[.22,.04],[.27,.08],[.33,.10]],[[.07,.205],[.30,.185],[.53,.18]],[[.32,.19],[.25,.36],[.04,.51]],[[.27,.31],[.38,.44],[.54,.50]],[[.71,.02],[.70,.30],[.69,.58]],[[.70,.30],[.80,.28],[.92,.28]],[[.19,.655],[.48,.64],[.77,.63]],[[.50,.64],[.41,.81],[.12,.97]],[[.43,.77],[.57,.88],[.83,.96]]],
 아:[c(.32,.47,.20,.23),[[.72,.03],[.71,.50],[.70,.97]],[[.71,.47],[.84,.45],[.97,.45]]],
 줘:[[[.10,.105],[.32,.09],[.55,.08]],[[.34,.09],[.26,.28],[.04,.44]],[[.28,.24],[.40,.37],[.57,.43]],[[.02,.585],[.32,.565],[.63,.55]],[[.31,.57],[.30,.72],[.27,.89]],[[.48,.74],[.62,.73],[.78,.72]],[[.79,.03],[.78,.50],[.77,.98]]],
 예:[c(.24,.42,.17,.21),[[.42,.33],[.54,.32],[.64,.32]],[[.42,.53],[.54,.52],[.64,.52]],[[.66,.08],[.65,.48],[.65,.88]],[[.86,.03],[.85,.50],[.84,.97]]],
 니:[[[.14,.16],[.13,.42],[.15,.70],[.34,.70],[.54,.65]],[[.77,.03],[.76,.50],[.75,.97]]],
 오:[c(.49,.31,.20,.20),[[.49,.53],[.48,.64],[.48,.77]],[[.07,.80],[.48,.785],[.93,.78]]]};
/** list of smooth strokes for a word; x,y = top left, s = letter size */
export function word(t,x,y,s,gap=1.12){const o=[];[...t].forEach((k,i)=>{if(LET[k])for(const q of LET[k])o.push(q.map(([a,b])=>[x+(i*gap+a+.012*Math.sin(b*19+i*3))*s,y+(b+.012*Math.sin(a*23+i))*s]))});return o}
/** draws the strokes up to share f of their whole length and tells where the pen is */
export function write(g,strokes,f,w,col){const P=strokes.map(q=>{const r=[];for(let i=0;i<q.length-1;i++){const a=q[Math.max(0,i-1)],b=q[i],d=q[i+1],e=q[Math.min(q.length-1,i+2)];for(let k=0;k<10;k++){const t=k/10,u=t*t,v=u*t;r.push([0,1].map(n=>.5*((2*b[n])+(-a[n]+d[n])*t+(2*a[n]-5*b[n]+4*d[n]-e[n])*u+(-a[n]+3*b[n]-3*d[n]+e[n])*v)))}}r.push(q[q.length-1]);return r});
 const len=P.map(q=>q.reduce((s,p,i)=>i?s+Math.hypot(p[0]-q[i-1][0],p[1]-q[i-1][1]):0,0)),lift=w*5;let left=f*(len.reduce((a,b)=>a+b,0)+lift*(P.length-1)),pen=P[0][0],down=1;g.strokeStyle=col;g.lineCap=g.lineJoin='round';
 for(let n=0;n<P.length&&left>0;n++){const q=P[n];pen=q[0];down=1;for(let i=1;i<q.length&&left>0;i++){const[a,b]=[q[i-1],q[i]],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1e-6,k=Math.min(1,left/l),e=[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k];g.lineWidth=w*(.72+.42*Math.abs(Math.sin(i*.31+n*1.3)));g.beginPath();g.moveTo(...a);g.lineTo(...e);g.stroke();pen=e;left-=l}
  if(left>0&&n<P.length-1){const k=Math.min(1,left/lift),a=q[q.length-1],b=P[n+1][0];pen=[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k];down=1-Math.sin(k*3.14);left-=lift}}return{x:pen[0],y:pen[1],down}}
