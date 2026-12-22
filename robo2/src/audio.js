let ac,mg,sg,cur,buf={},nz;export const opt={music:1,sfx:1,voice:1};
export function init(){if(ac){if(ac.state==='suspended')ac.resume();return}try{ac=new(window.AudioContext||webkitAudioContext)()}catch(e){return}const cp=ac.createDynamicsCompressor();cp.connect(ac.destination);mg=ac.createGain();mg.gain.value=.42;mg.connect(cp);sg=ac.createGain();sg.gain.value=.55;sg.connect(cp);nz=ac.createBuffer(1,ac.sampleRate,ac.sampleRate);const d=nz.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;if(want)music(want)}
let want;export async function music(n){want=n;if(!ac)return;if(cur&&cur.n===n)return;stopMusic();if(!opt.music||!n)return;const me=cur={n};try{if(!buf[n]){const r=await fetch('a/'+n+'.mp3');buf[n]=await ac.decodeAudioData(await r.arrayBuffer())}if(cur!==me)return;const s=ac.createBufferSource(),g=ac.createGain();s.buffer=buf[n];s.loop=true;s.loopStart=LOOP[n]?.[0]||0;s.loopEnd=LOOP[n]?.[1]||s.buffer.duration;g.gain.setValueAtTime(0,ac.currentTime);g.gain.linearRampToValueAtTime(1,ac.currentTime+.5);s.connect(g).connect(mg);s.start();me.s=s;me.g=g}catch(e){}}
import LP from './loops.json';export const LOOP=LP;
export function stopMusic(){if(cur&&cur.s){const{s,g}=cur;try{g.gain.cancelScheduledValues(ac.currentTime);g.gain.setValueAtTime(g.gain.value,ac.currentTime);g.gain.linearRampToValueAtTime(0,ac.currentTime+.35);s.stop(ac.currentTime+.4)}catch(e){}}cur=null}
export function refresh(){const w=want;if(!opt.music)stopMusic();else{cur=null;music(w)}}
export function pauseAll(p){if(ac)p?ac.suspend():ac.resume()}
const last={};let gemN=0;
const tone=(f0,f1,d,type='square',v=.2,at=0)=>{const t=ac.currentTime+at,o=ac.createOscillator(),g=ac.createGain();o.type=type;o.frequency.setValueAtTime(f0,t);o.frequency.exponentialRampToValueAtTime(Math.max(20,f1),t+d);g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.001,t+d);o.connect(g).connect(sg);o.start(t);o.stop(t+d+.02)};
const noise=(d,f0,f1,v=.3,q=.8,type='lowpass',at=0)=>{const t=ac.currentTime+at,s=ac.createBufferSource(),f=ac.createBiquadFilter(),g=ac.createGain();s.buffer=nz;s.loop=true;f.type=type;f.Q.value=q;f.frequency.setValueAtTime(f0,t);f.frequency.exponentialRampToValueAtTime(Math.max(30,f1),t+d);g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.001,t+d);s.connect(f).connect(g).connect(sg);s.start(t,Math.random());s.stop(t+d+.02)};
const FX={
 tick:()=>noise(.045,2600,900,.12),gem:()=>{const f=900+((gemN=(gemN+1)%8))*110;tone(f,f*1.5,.05,'triangle',.07)},level:()=>[659,784,988,1319].forEach((f,i)=>{tone(f,f,.13,'square',.09,i*.055);tone(f*2,f*2,.13,'triangle',.07,i*.055)}),evo:()=>{[523,659,784,1047,1319,1568].forEach((f,i)=>tone(f,f*1.01,.28,'sawtooth',.075,i*.06));noise(.9,400,7000,.16,1,'bandpass')},
 zap:()=>{noise(.16,7000,900,.34,.7,'highpass');tone(1900,90,.16,'sawtooth',.14)},ice:()=>{[2400,3100,3900].forEach((f,i)=>tone(f,f*.8,.16,'triangle',.07,i*.03));noise(.3,6000,2200,.16,1.4,'bandpass')},gun:()=>{noise(.05,3600,700,.13);tone(520,160,.05,'square',.05)},laser2:()=>tone(2200,500,.14,'sawtooth',.07),flame:()=>noise(.2,900,380,.13,.6,'bandpass'),siren1:()=>{tone(760,1020,.16,'triangle',.07);tone(1020,760,.16,'triangle',.06,.15)},eye:()=>{tone(1800,3600,.12,'triangle',.18);[2093,2637,3136].forEach((f,i)=>tone(f,f,.5,'sine',.08,.08+i*.05))},engine:()=>{tone(70,190,1.6,'sawtooth',.22);tone(74,200,1.6,'square',.10);noise(1.7,300,1500,.2,.7,'bandpass')},
 swing:()=>noise(.13,900,3800,.16,1.6,'bandpass'),swingB:()=>noise(.24,420,2600,.28,1.2,'bandpass'),
 hit:()=>{noise(.1,3200,300,.4);tone(190+Math.random()*50,60,.12,'square',.2);tone(1400,700,.05,'triangle',.12)},
 hitB:()=>{noise(.26,2600,120,.6);tone(130,38,.3,'sawtooth',.32);tone(900,300,.1,'square',.1)},
 boom:()=>{noise(.7,1500,60,.75);tone(90,28,.55,'sine',.7)},boomS:()=>{noise(.35,1900,120,.42);tone(120,40,.25,'sine',.35)},
 dash:()=>{noise(.24,600,5200,.24,1,'bandpass');tone(200,620,.16,'sawtooth',.07)},
 hurt:()=>{tone(320,90,.2,'sawtooth',.25);noise(.14,1400,300,.3)},
 shot:()=>{tone(1200,260,.14,'square',.09)},laser:()=>{tone(1700,240,.4,'sawtooth',.13);tone(1720,250,.4,'square',.07)},
 beam:()=>{for(let i=0;i<5;i++)tone(520+i*30,440,.16,'sawtooth',.11,i*.12);noise(.65,5200,1800,.13,2,'bandpass')},
 siren:()=>{for(let i=0;i<4;i++)tone(i&1?960:720,i&1?720:960,.17,'square',.075,i*.17)},
 water:()=>noise(.8,900,2600,.4,.6,'bandpass'),warn:()=>{tone(880,880,.07,'square',.07);tone(880,880,.07,'square',.07,.12)},
 pick:()=>{tone(980,1480,.09,'triangle',.2);tone(1480,1960,.1,'triangle',.16,.06)},gear:()=>tone(1500+Math.random()*500,2100,.06,'triangle',.1),heal:()=>[523,659,784,1047].forEach((f,i)=>tone(f,f,.2,'triangle',.16,i*.07)),
 ui:()=>{tone(620,930,.07,'square',.09)},ok:()=>{tone(660,660,.07,'square',.1);tone(990,990,.14,'square',.1,.07)},no:()=>tone(220,160,.18,'square',.13),ready:()=>[784,988,1175,1568].forEach((f,i)=>tone(f,f,.16,'square',.1,i*.07)),
 merge:()=>{tone(80,900,1.1,'sawtooth',.16);noise(1.1,300,6000,.2,.8,'bandpass');[0,.25,.5].forEach(a=>{tone(170,60,.2,'square',.28,a);noise(.18,3000,300,.35,.8,'lowpass',a)})},clang:()=>{tone(210,70,.32,'square',.32);tone(1900,1300,.35,'triangle',.14);noise(.3,5200,500,.5)},
 gate:()=>{tone(300,1200,.35,'sine',.18);noise(.3,900,3500,.16,1,'bandpass')},ko:()=>{noise(1.6,2600,40,.9);tone(140,24,1.5,'sawtooth',.5)}};
export function sfx(n,gap=40){if(!ac||!opt.sfx||ac.state!=='running')return;const t=performance.now();if(last[n]&&t-last[n]<gap)return;last[n]=t;try{FX[n]&&FX[n]()}catch(e){}}
let vs;export function say(who,txt){if(!opt.voice||!('speechSynthesis'in window))return;try{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(txt.replace(/[!.]+/g,m=>m[0]));u.lang='ko-KR';vs=vs||speechSynthesis.getVoices().find(v=>/ko/i.test(v.lang));if(vs)u.voice=vs;const P={jun:[1.35,1.08],police:[.85,1.05],fork:[.55,.95],dual:[.6,1],B1:[.4,.9],B2:[.45,1],B3:[1.5,.85],B4:[.7,.75],B5:[.3,.85]}[who]||[1,1];u.pitch=P[0];u.rate=P[1];speechSynthesis.speak(u)}catch(e){}}
export const hush=()=>{try{speechSynthesis.cancel()}catch(e){}};
export function buzz(ms){try{navigator.vibrate&&navigator.vibrate(ms)}catch(e){}}
