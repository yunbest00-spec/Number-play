// Sound: recorded tracks for music and big moments, small effects made on the spot with WebAudio
import{V}from'./ver.js';import{LN}from'./lines.js';let C,master,mus,fx,noiseB,muted=false;const buf={},wait={};
export const vol={music:.8,fx:1};
export function unlock(){if(!C){C=new(window.AudioContext||window.webkitAudioContext)();const cp=C.createDynamicsCompressor();cp.threshold.value=-14;cp.ratio.value=5;master=C.createGain();master.gain.value=muted?0:1;// loud moments are rounded off instead of being cut
  const pg=C.createGain(),ws=C.createWaveShaper(),cu=new Float32Array(1025);pg.gain.value=1/1.6;for(let i=0;i<1025;i++){const u=(i/512-1)*1.6,a=Math.abs(u),k=.66;cu[i]=Math.sign(u)*(a<k?a:k+(.985-k)*(1-Math.exp(-(a-k)/(.985-k))))}ws.curve=cu;master.connect(cp).connect(pg).connect(ws).connect(C.destination);mus=C.createGain();mus.gain.value=vol.music;mus.connect(master);fx=C.createGain();fx.gain.value=vol.fx;fx.connect(master);
  const n=C.sampleRate*2,b=noiseB=C.createBuffer(1,n,C.sampleRate),d=b.getChannelData(0);let s=9;for(let i=0;i<n;i++){s=s*16807%2147483647;d[i]=s/1073741823.5-1}
  for(const k of['creak','night','voice','ritual','explore','scream','laugh','saw','stop','keys','hunt','voice2','wail'])get(k);if(chn)chapter(chn)}
 if(C.state==='suspended')C.resume();try{window.speechSynthesis&&window.speechSynthesis.getVoices()}catch(e){}return C}
const get=k=>wait[k]=fetch(V(`./snd/${k}.mp3`)).then(r=>r.arrayBuffer()).then(a=>C.decodeAudioData(a)).then(b=>{if(wait[k])buf[k]=b;return b}).catch(()=>{delete wait[k];return null});
/** the voices of a later chapter come with it, those of the others are let go */
let chn=0;export function chapter(n){chn=n;if(!C)return;for(const k of[2,3,4]){const f='voice'+(k+1);if(k===n){if(!wait[f])get(f)}else if(wait[f]){delete wait[f];delete buf[f]}}}
export const mute=v=>{muted=v;if(master)master.gain.setTargetAtTime(v?0:1,C.currentTime,.05)};
export const setVol=(k,v)=>{vol[k]=v;const g=k==='music'?mus:fx;if(g)g.gain.setTargetAtTime(v,C.currentTime,.05)};
// listener: position and facing, for left/right and distance
const L={x:0,y:0,z:0,r:0};export const listen=(p,yaw)=>{L.x=p.x;L.y=p.y;L.z=p.z;L.r=yaw};
export function place(p,ref=3,max=26){if(!p)return{g:1,pan:0,lp:18000};const dx=p.x-L.x,dy=(p.y||0)-L.y,dz=p.z-L.z,d=Math.hypot(dx,dy*2.2,dz);if(d>max)return{g:0,pan:0,lp:800};const g=Math.min(1,ref/(ref+Math.max(0,d-1)))*Math.min(1,(max-d)/6),c=Math.cos(L.r),s=Math.sin(L.r),rx=(dx*c-dz*s)/Math.max(.8,Math.hypot(dx,dz));return{g,pan:Math.max(-.9,Math.min(.9,-rx*.9)),lp:Math.abs(dy)>2?900+4000/(1+d*.3):18000/(1+d*.12)}}
function out(p,ref,max,g0=1){const q=place(p,ref,max);if(q.g<.004)return null;const g=C.createGain(),n=C.createStereoPanner?C.createStereoPanner():null,f=C.createBiquadFilter();f.type='lowpass';f.frequency.value=q.lp;g.gain.value=q.g*g0;g.connect(f);if(n){n.pan.value=q.pan;f.connect(n);n.connect(fx)}else f.connect(fx);return g}
export function play(k,p,o={}){if(!C)return null;if(!buf[k]){wait[k]&&!o.once&&wait[k].then(()=>play(k,p,{...o,once:1}));return null}const g=o.music?C.createGain():out(p,o.ref||4,o.max||34,o.g||1);if(!g)return null;if(o.music){g.gain.value=0;g.gain.linearRampToValueAtTime(o.g||1,C.currentTime+(o.fade||1.5));g.connect(mus)}const s=C.createBufferSource();s.buffer=buf[k];s.loop=!!o.loop;s.playbackRate.value=o.rate||1;s.connect(g);s.start(0,o.at||0);if(o.len)s.stop(C.currentTime+o.len);return{s,g,stop(t=.6){try{g.gain.cancelScheduledValues(C.currentTime);g.gain.setTargetAtTime(0,C.currentTime,t/3);s.stop(C.currentTime+t*1.4)}catch(e){}}}}
let cur=null,curK='';export function music(k,g=1,fade=2){if(!C||curK===k)return;if(cur)cur.stop(fade);cur=null;curK=k;if(!k)return;const go=()=>{if(curK===k&&!cur){cur=play(k,null,{music:1,loop:1,g,fade});if(cur){cur.mg=g;cur.t0=C.currentTime+fade+.5}}};buf[k]?go():wait[k]&&wait[k].then(go)}
let pv=0,un=0;const lev=(k=2)=>{if(cur&&cur.g&&cur.mg!=null&&C.currentTime>=(cur.t0||0))cur.g.gain.setTargetAtTime(cur.mg*(curK==='explore'?1+.45*pv:1)*(1-un),C.currentTime,k)};
/** the later the night, the faster and louder the same music: v = 0..1 */
export const push=v=>{if(!C||!cur||!cur.s||curK!=='explore'||C.currentTime<(cur.t0||0))return;pv=v;cur.s.playbackRate.setTargetAtTime(1+.075*v,C.currentTime,2);lev(2)};
/** the music of the house steps back while something else plays (js/hunt.js): v = 0..1 */
export const under=v=>{if(!C||un===v)return;un=v;lev(v?.25:.9)};
/** what the beat maker needs: the sound card, the way out for music, the loaded sounds */
export const raw=()=>({C,mus,buf});
/** waits until sounds are there, but never longer than ms */
export const ready=(ks,ms=6000)=>C?Promise.race([Promise.all(ks.map(k=>wait[k])),new Promise(r=>setTimeout(r,ms))]):Promise.resolve();
/** one spoken line; answers how long it is */
export function line(id,o={}){const q=LN[id];if(!q)return 0;const f=['voice','voice2','voice3','voice4','voice5'][q[2]||0];if(buf[f])play(f,o.p,{ref:o.ref||9,max:60,g:o.g||1,rate:o.rate||1,at:Math.max(0,q[0]-.02),len:q[1]/(o.rate||1)+.02});return q[1]/(o.rate||1)}
export const duck=(v,t=.3)=>mus&&mus.gain.setTargetAtTime(vol.music*v,C.currentTime,t);
const env=(g,a,d,v=1,t=C.currentTime)=>{g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+a);g.gain.exponentialRampToValueAtTime(.0001,t+a+d)};
function hiss(o,f,q,a,d,v,type='bandpass',f2,t=C.currentTime){const s=C.createBufferSource();s.buffer=noiseB;const b=C.createBiquadFilter();b.type=type;b.frequency.setValueAtTime(f,t);if(f2)b.frequency.exponentialRampToValueAtTime(f2,t+a+d);b.Q.value=q;const g=C.createGain();env(g,a,d,v,t);s.connect(b).connect(g).connect(o);s.start(t,Math.random()*1.5);s.stop(t+a+d+.05)}
function tone(o,f,a,d,v,type='sine',f2,t=C.currentTime){const s=C.createOscillator();s.type=type;s.frequency.setValueAtTime(f,t);if(f2)s.frequency.exponentialRampToValueAtTime(f2,t+a+d);const g=C.createGain();env(g,a,d,v,t);s.connect(g).connect(o);s.start(t);s.stop(t+a+d+.05)}
const T=d=>C.currentTime+d;
export const S={
 step(p,k=1,hard=1){const o=out(p,3,18*k+4,.30*k);if(!o)return;hiss(o,hard?230:170,1.2,.004,.07,1);hiss(o,1500+Math.random()*900,.8,.002,.035,.28*k);tone(o,82+Math.random()*14,.003,.07,.7,'sine',50)},
 heavy(p){const o=out(p,4,24,.85);if(!o)return;tone(o,64,.004,.16,1,'sine',38);hiss(o,300,.8,.004,.12,.7);hiss(o,2600,2,.03,.06,.12,'bandpass',900,T(.05))},
 hop(p){const o=out(p,5,26,.95);if(!o)return;tone(o,96,.003,.20,1,'sine',44);hiss(o,420,.7,.003,.12,.9);hiss(o,140,1,.01,.25,.5)},
 door(p){const o=out(p,4,20,.5);if(!o)return;hiss(o,520,1.4,.05,.42,.8,'bandpass',900);tone(o,120,.01,.09,.7,'triangle',70,T(.44));hiss(o,1800,1,.003,.05,.5,'bandpass',null,T(.44))},
 creak(p){play('creak',p,{ref:4,max:18,g:.42,rate:1.5+Math.random()*.25,len:.95})},
 match(){const o=out(null);hiss(o,3600,1.2,.02,.17,.5,'bandpass',5200);hiss(o,2100,.7,.03,.55,.55,'bandpass',700,T(.17));hiss(o,420,.6,.05,.7,.35,'bandpass',260,T(.2))},
 puff(){const o=out(null);hiss(o,900,.7,.05,.32,.6,'bandpass',380)},
 chair(p){const o=out(p,5,26,.35);if(!o)return;for(let i=0;i<9;i++)tone(o,150+Math.random()*60,.004,.035,.5,'sawtooth',120,T(i*.034));hiss(o,700,1.5,.04,.30,.7,'bandpass',480)},
 bagdown(p){const o=out(p,5,26,.6);if(!o)return;tone(o,105,.004,.14,1,'sine',52);hiss(o,520,.8,.006,.16,.8);hiss(o,2400,1,.01,.10,.22,'bandpass',900,T(.03))},
 zip(p){const o=out(p,5,24,.30);if(!o)return;for(let i=0;i<22;i++)hiss(o,2600+i*110,4,.002,.012,.8,'bandpass',null,T(i*.018))},
 paper(p){const o=out(p,5,24,.28);if(!o)return;for(let i=0;i<9;i++)hiss(o,2800+Math.random()*3600,1.3,.004,.03+Math.random()*.05,.5+Math.random()*.4,'bandpass',null,T(i*.05+Math.random()*.03))},
 pencil(p){const o=out(p,5,24,.42);if(!o)return;let q=0;for(let i=0;i<7;i++){const v=.8*Math.pow(.66,i);tone(o,1750+Math.random()*350,.001,.035,v*.5,'triangle',1200,T(q));hiss(o,3400,2,.001,.018,v,'bandpass',null,T(q));q+=.115*Math.pow(.78,i)}},
 scratch(p,t=1){const o=out(p,5,24,.30);if(!o)return;for(let q=0;q<t;q+=.085+Math.random()*.04)hiss(o,3100+Math.random()*1500,1.6,.012,.05+Math.random()*.03,.42+Math.random()*.3,'bandpass',null,T(q))},
 buzz(p,t=.5,v=.2){const o=out(p,6,30,v);if(!o)return;tone(o,120,.01,t,.5,'sawtooth');tone(o,241,.01,t,.25,'square');hiss(o,5200,2,.005,t*.8,.14)},
 flick(p){const o=out(p,7,34,.4);if(!o)return;hiss(o,3300,2,.001,.014,.9);tone(o,1900,.001,.012,.4,'square');tone(o,118,.002,.09,.4,'sawtooth')},
 gust(v=1){const o=out(null);hiss(o,340,.9,1.1,1.6,.5*v,'bandpass',760);hiss(o,1500,.8,.9,1.2,.10*v,'bandpass',2600)},
 buzzphone(p){const o=out(p,6,26,.5);if(!o)return;for(const q of[0,.62])for(let i=0;i<16;i++)tone(o,168+(i%2)*9,.003,.018,.6,'square',null,T(q+i*.024))},
 coin(){const o=out(null);tone(o,1568,.003,.10,.16,'triangle');tone(o,2093,.003,.22,.16,'triangle',null,T(.075))},
 snuff(){const o=out(null);tone(o,70,.004,.9,.8,'sine',30);hiss(o,200,.8,.01,.8,.5,'lowpass',80)},
 rattle(p){const o=out(p,4,20,.7);if(!o)return;for(let i=0;i<4;i++){hiss(o,900+i*160,2,.003,.06,.8,'bandpass',null,T(i*.09));tone(o,190,.003,.05,.4,'square',120,T(i*.09))}},
 clink(p){const o=out(p,3,12,.30);if(!o)return;for(let i=0;i<2;i++){const f=2300+Math.random()*900;tone(o,f,.002,.16,.5,'sine',0,T(i*.13));tone(o,f*2.41,.002,.09,.22,'sine',0,T(i*.13))}},
  /** something heavy comes out of the water */
  splash(p,v=1){const o=out(p,4,20,.55*v);if(!o)return;hiss(o,700,.8,.03,.40,.9,'lowpass',240);hiss(o,2600,1,.02,.22,.35,'bandpass',900,T(.05));for(let i=0;i<6;i++)tone(o,420+Math.random()*700,.004,.07,.16,'sine',260,T(.16+Math.random()*.6))},
  /** dry wood that is turned */
  wood(p,v=1){const o=out(p,3,16,.5*v);if(!o)return;for(let i=0;i<9;i++){const t=T(i*.055+Math.random()*.02);hiss(o,900+Math.random()*700,6,.002,.028,.9,'bandpass',null,t);tone(o,170+Math.random()*60,.002,.03,.3,'square',120,t)}},
  /** the hand bell that goes before a bier */
  hbell(p){const o=out(p,5,26,.34);if(!o)return;for(const d of[0,.17]){tone(o,2093,.002,.55,.5,'sine',null,T(d));tone(o,3140,.002,.32,.25,'sine',null,T(d));tone(o,4710,.002,.16,.12,'sine',null,T(d))}},
  /** a wheel that wants oil */
  squeak(p){const o=out(p,3,17,.22);if(!o)return;tone(o,1500+Math.random()*240,.05,.16,.6,'sine',2250);tone(o,1180,.03,.12,.3,'triangle',1500,T(.26))},
  honk(p){const o=out(p,6,40,.5);if(!o)return;for(const f of[392,494])tone(o,f,.02,.55,.4,'sawtooth',0)},
  bell(p){const o=out(p,9,40,.55);if(!o)return;for(let i=0;i<5;i++)for(const[f,v]of[[2100,1],[3380,.6],[5230,.35]])tone(o,f*(1+i*.004),.002,.55,v*.5,'sine',null,T(i*.13+Math.random()*.02))},
 can(p){const o=out(p,8,36,.7);if(!o)return;let t=0;for(let i=0;i<6;i++){for(const f of[1450,2230,3710])tone(o,f*(.94+Math.random()*.12),.001,.09,.5,'triangle',null,T(t));hiss(o,3200,3,.001,.05,.6,'bandpass',null,T(t));t+=.10+.05*i}},
 broom(p){const o=out(p,8,34,.8);if(!o)return;for(const t of[0,.16,.27]){tone(o,320,.001,.10,.9,'triangle',210,T(t));hiss(o,1400,1.5,.001,.06,.7,'bandpass',null,T(t))}},
 glass(p){const o=out(p,8,36,.55);if(!o)return;for(let i=0;i<14;i++)tone(o,2600+Math.random()*5200,.001,.08+Math.random()*.12,.3,'sine',null,T(Math.random()*.32));hiss(o,6500,1,.001,.2,.8,'highpass')},
 thud(p){const o=out(p,6,30,.8);if(!o)return;tone(o,150,.002,.12,1,'sine',70);hiss(o,900,1,.002,.09,.6)},
 alarm(p){const o=out(p,9,40,.35);if(!o)return;for(let i=0;i<24;i++)tone(o,i%2?1960:1480,.004,.07,.8,'square',null,T(i*.13))},
 /** the phone wakes: a small rising tone and the lens */
 lens(){const o=out(null);hiss(o,2100,3,.004,.05,.30,'bandpass',5200);tone(o,540,.01,.10,.07,'triangle',1320)},
 shutter(){const o=out(null);hiss(o,3200,1,.001,.035,.8);hiss(o,1900,1,.001,.05,.6,'bandpass',null,T(.075));tone(o,1250,.001,.03,.2,'square')},
 beep(f=1760,v=.10,d=.05){const o=out(null);tone(o,f,.002,d,v,'sine')},
 focus(){const o=out(null);tone(o,1850,.002,.05,.13);tone(o,2470,.002,.09,.13,'sine',null,T(.08))},
 good(){const o=out(null);[784,988,1318].forEach((f,i)=>tone(o,f,.005,.18,.16,'triangle',null,T(i*.07)))},
 bad(){const o=out(null);tone(o,190,.004,.26,.3,'sawtooth',120);hiss(o,500,1,.004,.2,.3)},
 tick(){const o=out(null);tone(o,1100,.001,.025,.10,'square')},
 pick(){const o=out(null);tone(o,660,.004,.08,.16,'triangle');tone(o,990,.004,.14,.14,'triangle',null,T(.07))},
 click(){const o=out(null);hiss(o,2600,2,.001,.02,.35);tone(o,420,.001,.03,.12,'square')},
 light(){const o=out(null);hiss(o,3600,2,.001,.018,.4);hiss(o,1700,2,.001,.03,.3,'bandpass',null,T(.03))},
 heart(v){const o=out(null);tone(o,58,.012,.13,v,'sine',40);tone(o,52,.012,.15,v*.8,'sine',36,T(.19))},
 breath(p,v=.3){const o=out(p,3,12,v);if(!o)return;hiss(o,700,.9,.45,.55,.7,'bandpass',1100);hiss(o,620,.9,.4,.8,.6,'bandpass',380,T(1.1))},
 whisper(p,v=.5){const o=out(p,4,20,v);if(!o)return;for(let i=0;i<7;i++)hiss(o,1500+Math.random()*2400,5,.04,.09+Math.random()*.08,.7,'bandpass',null,T(i*.16+Math.random()*.05))},
 ding(p){const o=out(p,8,30,.4);if(!o)return;tone(o,1046,.003,.9,.8);tone(o,784,.003,1.2,.8,'sine',null,T(.28))},
 lift(p){const o=out(p,6,24,.5);if(!o)return;tone(o,46,.4,3.2,.9,'sawtooth',62);hiss(o,240,1,.4,3.2,.5)},
 /** somebody claps, alone in a big room; then it sounds as if others joined in */
 clap(p){const o=out(p,8,40,.8);if(!o)return;for(let i=0;i<9;i++){const t=T(i*.24+Math.random()*.03);hiss(o,1500,1.1,.002,.05,1,'bandpass',900,t);hiss(o,700,.8,.004,.16,.22,'bandpass',null,t)}for(let i=0;i<46;i++)hiss(o,1100+Math.random()*900,1,.003,.05,.10+.10*(i/46),'bandpass',null,T(1.1+Math.random()*2.3))},
 /** four notes before an announcement */
 chime(p){const o=out(p,12,60,.55);if(!o)return;[[660,0],[554,.42],[440,.84],[330,1.26]].forEach(([f,t])=>{for(const[m,v]of[[1,.5],[2.01,.18],[3.02,.07]])tone(o,f*m,.006,.95,v,'sine',null,T(t))})},
 /** something heavy goes past the ear */
 whoosh(p,v=1){const o=out(p,8,30,.9*v);if(!o)return;hiss(o,420,.9,.07,.26,1,'bandpass',1900);hiss(o,1700,1.1,.10,.30,.55,'bandpass',380,T(.05))},
 /** a door that breaks */
 smash(p){const o=out(p,11,60,1);if(!o)return;for(const[t,v]of[[0,1],[.34,.85],[.62,1.1]]){tone(o,120,.002,.26,1*v,'sine',38,T(t));hiss(o,420,.7,.002,.22,1*v,'lowpass',160,T(t));for(let i=0;i<5;i++)hiss(o,900+Math.random()*2600,2.5,.001,.03+Math.random()*.06,.55*v,'bandpass',null,T(t+.01+Math.random()*.10))}for(let i=0;i<9;i++)tone(o,260+Math.random()*420,.001,.05,.35,'triangle',150,T(.70+Math.random()*.55))},
 /** thunder: a crack, then it rolls away */
 boom(v=1){const o=out(null);hiss(o,900,.6,.004,.35,.7*v,'lowpass',220);hiss(o,120,.7,.03,2.6,1.0*v,'lowpass',60,T(.05));hiss(o,70,.7,.5,3.2,.7*v,'lowpass',45,T(.5));tone(o,42,.02,2.2,.5*v,'sine',28)},
 /** the long iron gate on its rail */
 gate(p){const o=out(p,9,60,.9);if(!o)return;hiss(o,210,1.2,.25,2.6,.9,'bandpass',150);for(let i=0;i<16;i++)hiss(o,1700+Math.random()*900,9,.004,.09,.5,'bandpass',null,T(.1+i*.16+Math.random()*.04));tone(o,74,.02,.5,1,'sine',44,T(2.55));hiss(o,900,1,.003,.18,.9,'bandpass',300,T(2.55))},
 ring(p){const o=out(p,5,26,.4);if(!o)return;for(let r=0;r<2;r++)for(let i=0;i<10;i++)tone(o,i%2?1320:1056,.004,.055,.5,'triangle',null,T(r*1.1+i*.06))},
 sting(v=1){const o=out(null);for(const f of[92,97.5,138,146.8])tone(o,f,.01,1.7,.22*v,'sawtooth',f*.92);hiss(o,2400,.8,.004,.9,.5*v,'bandpass',500)},
 drip(p){const o=out(p,3,14,.25);if(!o)return;tone(o,1300,.002,.07,.8,'sine',2300)},
 // the tag game call, one low hum per syllable
 chant(p,t=2.6){const o=out(p,8,34,.42);if(!o)return;const m=[196,196,220,196,165,165,196,165,147,147];m.forEach((f,i)=>{const q=T(i*t/m.length);tone(o,f,.03,t/m.length*.85,.8,'triangle',null,q);tone(o,f*2.01,.03,t/m.length*.7,.25,'sine',null,q);hiss(o,900,5,.02,.05,.4,'bandpass',null,q)})}
};
for(const k in S){const f=S[k];S[k]=(...a)=>{if(C)try{f(...a)}catch(e){}}}
/** chainsaw engine that follows its owner */
export function engine(){if(!C)return{set(){},stop(){}};const a=C.createOscillator(),b=C.createOscillator(),n=C.createBufferSource(),g=C.createGain(),f=C.createBiquadFilter(),ng=C.createGain(),w=C.createStereoPanner?C.createStereoPanner():C.createGain();a.type='sawtooth';b.type='square';a.frequency.value=48;b.frequency.value=24.2;n.buffer=noiseB;n.loop=true;ng.gain.value=.25;f.type='lowpass';f.frequency.value=700;g.gain.value=0;a.connect(f);b.connect(f);n.connect(ng).connect(f);f.connect(g).connect(w).connect(fx);a.start();b.start();n.start();
 return{set(p,rev){const q=place(p,3.2,24),t=C.currentTime;g.gain.setTargetAtTime(q.g*(.05+rev*.17),t,.12);f.frequency.setTargetAtTime(Math.min(q.lp,420+rev*2300),t,.15);a.frequency.setTargetAtTime(46+rev*92,t,.2);b.frequency.setTargetAtTime(23+rev*46,t,.2);if(w.pan)w.pan.setTargetAtTime(q.pan,t,.1)},stop(){g.gain.setTargetAtTime(0,C.currentTime,.2)}}}
/** short spoken line with the phone's own Korean voice, when there is one */
let vo;export function say(t,o={}){try{const s=window.speechSynthesis;if(!s||muted||vol.fx<.05)return;vo=vo||s.getVoices().find(v=>/ko/i.test(v.lang));if(!vo)return;s.cancel();const u=new SpeechSynthesisUtterance(t);u.voice=vo;u.lang='ko-KR';u.pitch=o.pitch??.3;u.rate=o.rate??.75;u.volume=(o.vol??.9)*vol.fx;s.speak(u)}catch(e){}}
export const hush=()=>{try{window.speechSynthesis.cancel()}catch(e){}};
