# the music rendered without a loudspeaker: phone up, ghost sees her, ring fills, picture, out, saved
import base64,json
await g.wait_for_function("window.__G",timeout=120000)
r=await g.evaluate("""async()=>{const H=await import('./js/hunt.js'),{V}=await import('./js/ver.js'),{HM}=await import('./js/huntmap.js');
const L=30,C=new OfflineAudioContext(2,44100*L,44100),ab=await (await fetch(V('./snd/hunt.mp3'))).arrayBuffer(),b=await C.decodeAudioData(ab);
const d=b.getChannelData(0);let m=0,k=0;for(let i=0;i<5292;i++){const a=Math.abs(d[i]);if(a>m){m=a;k=i}}
const o=C.createGain();const v=C.createGain();v.gain.value=.8;for(const[t,g]of[[0,.95],[5,.86],[14,.86],[24.2,1]])o.gain.setValueAtTime(g,t);const cp=C.createDynamicsCompressor();cp.threshold.value=-14;cp.ratio.value=5;o.connect(H.tone(C,v));v.connect(cp).connect(C.destination);const q={C,b,o,off:k/44100-.0497};
const lp=(n,f)=>{const m=HM[n],s=C.createBufferSource(),g=C.createGain();s.buffer=b;s.loop=true;s.loopStart=q.off+m[0];s.loopEnd=q.off+m[0]+m[1];s.connect(g);g.connect(o);f(g.gain,s.playbackRate);s.start(0,q.off+m[0]);};
// 0-5 phone up, 5-14 seen and rising, 14-24 out, 24 saved
const X=t=>t<5?0:Math.min(1,(t-5)/8.5),M=t=>t<5?1:t<14?2:t<24?3:0;let t=.06,i=0,bar=0,lm=1;const on=[];
while(t<24){const m=M(t);if(m!==lm){if(m===3){H.note(q,'hit',t,.92);t+=.36}i=0;bar=0;lm=m;continue}H.beat(q,t,i,bar,m,X(t));on.push([+t.toFixed(3),i,m]);t+=15/H.tempo(m,X(t));i=(i+1)&15;if(!i)bar++}
lp('pad',(g)=>{g.setValueAtTime(0,0);g.linearRampToValueAtTime(.95,1);g.setValueAtTime(.80,5);g.setValueAtTime(.40,14);g.setTargetAtTime(0,24,.18)});
lp('tr',(g,r)=>{for(let t=0;t<24;t+=.1){const k=M(t)===3?.55:M(t)===2?X(t)**1.5:0;g.setValueAtTime(.40*k,t);r.setValueAtTime(2**((M(t)===3?1.5:2.4*X(t))/12),t)}g.setValueAtTime(0,24)});
H.note(q,'bye',24.3,.9);
const out=await C.startRendering();const a=out.getChannelData(0),c=out.getChannelData(1),z=new Int16Array(a.length*2);let pk=0;for(let i=0;i<a.length;i++){pk=Math.max(pk,Math.abs(a[i]),Math.abs(c[i]));z[i*2]=Math.max(-1,Math.min(1,a[i]))*32767;z[i*2+1]=Math.max(-1,Math.min(1,c[i]))*32767}
let s='';const u=new Uint8Array(z.buffer);for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return{pk,off:q.off,click:k,dur:b.duration,n:on.length,wav:btoa(s)}}""")
open('/home/claude/work/snd/hunt.raw','wb').write(base64.b64decode(r.pop('wav')));print(r)
