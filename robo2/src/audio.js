// Sound. All blows, winds, engines and short pieces of music lie in two files (s_fx small and mono, s_big wide); fx.json says where. snd/*.py makes them.
import FXM from './fx.json';import LP from './loops.json';import {vq} from './p3d.js';
let ac,mg,dg,sg,cur,want,buf={},bank=[],scn=null;export const opt={music:1,sfx:1,voice:1},LOOP=LP;
export function init(){if(ac){if(ac.state==='suspended')ac.resume();return}try{ac=new(window.AudioContext||webkitAudioContext)()}catch(e){return}
  const cp=ac.createDynamicsCompressor();cp.threshold.value=-13;cp.knee.value=8;cp.ratio.value=5;cp.attack.value=.003;cp.release.value=.16;const li=ac.createDynamicsCompressor();li.threshold.value=-4;li.knee.value=0;li.ratio.value=20;li.attack.value=.001;li.release.value=.09;const og=ac.createGain();og.gain.value=.82;cp.connect(li).connect(og).connect(ac.destination);
  mg=ac.createGain();mg.gain.value=.40;dg=ac.createGain();mg.connect(dg).connect(cp);sg=ac.createGain();sg.gain.value=.80;sg.connect(cp);['s_fx','s_big','s_say'].forEach((n,i)=>open(n).then(b=>{if(!b)return;// every phone adds its own delay to an mp3: the tick at 0.05 s tells how much
    const d=b.getChannelData(0),L=b.sampleRate*.24|0;let k=0,m=0;for(let j=0;j<L;j++){const v=Math.abs(d[j]);if(v>m){m=v;k=j}}bank[i]={b,o:k/b.sampleRate-.0503}}));if(want)music(want)}
const raw={},get=n=>fetch('a/'+vq(n+'.mp3')).then(r=>r.arrayBuffer());
// the files are fetched while the title is shown, so the first touch already has its sound
export const prefetch=()=>['s_fx','s_big','s_say','m_menu'].forEach(n=>{raw[n]=get(n);raw[n].catch(()=>{delete raw[n]})});
const open=async n=>{if(!buf[n])buf[n]=(async()=>{try{const r=await(raw[n]||get(n));delete raw[n];return await ac.decodeAudioData(r)}catch(e){delete raw[n];buf[n]=null;return null}})();return buf[n]};
// ---- background music
// 'battle' is a set of tunes taking turns: each plays two rounds, then the next one enters exactly on the beat. The turn goes on from fight to fight
const SET=['m_battle','m_battle2','m_battle3','m_battle4'],ROUNDS=2;let turn=-1,told=null;export const tunes=(i,f)=>{turn=i;told=f};
async function medley(me,at){const i=(turn+1)%SET.length,n=SET[i],b=await open(n);if(cur!==me)return;if(!b){turn=i;if(!at&&(me.miss=(me.miss||0)+1)<SET.length)medley(me);return}
  const[l0,l1]=LOOP[n],t=max(ac.currentTime+.03,(at||0)-(at?l0:0)),end=t+l0+(l1-l0)*ROUNDS,s=ac.createBufferSource(),g=ac.createGain();s.buffer=b;s.loop=true;s.loopStart=l0;s.loopEnd=l1;if(at)g.gain.value=1;else{g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(1,t+.5)}g.gain.setValueAtTime(1,end-.02);g.gain.linearRampToValueAtTime(0,end+.12);s.connect(g).connect(mg);s.start(t);s.stop(end+.15);
  const on=()=>{me.s=s;me.g=g;me.tune=n;turn=i;told&&told(i);for(const o of SET)if(o!==n)delete buf[o];me.tm=setTimeout(()=>{if(cur===me)medley(me,end)},12000)};if(at){me.nx={s,g};me.on=on}else on();
  s.onended=()=>{if(cur!==me)return;if(me.on){const f=me.on;me.on=me.nx=null;f()}else if(me.s===s){clearTimeout(me.tm);medley(me)}}}
export async function music(n){want=n;if(!ac)return;if(cur&&cur.n===n)return;stopMusic();if(!opt.music||!n)return;if(n==='battle'){medley(cur={n});return}const me=cur={n},b=await open(n);if(cur!==me||!b)return;const s=ac.createBufferSource(),g=ac.createGain();s.buffer=b;s.loop=true;s.loopStart=LOOP[n]?.[0]||0;s.loopEnd=LOOP[n]?.[1]||b.duration;g.gain.setValueAtTime(0,ac.currentTime);g.gain.linearRampToValueAtTime(1,ac.currentTime+.5);s.connect(g).connect(mg);s.start();me.s=s;me.g=g}
export function stopMusic(){if(cur){clearTimeout(cur.tm);if(cur.s)fade(cur,.35);if(cur.nx)fade(cur.nx,.35)}cur=null}
const fade=(q,d)=>{const{s,g}=q,t=ac.currentTime;try{g.gain.cancelScheduledValues(t);g.gain.setValueAtTime(g.gain.value,t);g.gain.linearRampToValueAtTime(0,t+d);s.stop(t+d+.05)}catch(e){}};
export function refresh(){const w=want;if(!opt.music)stopMusic();else{stopMusic();music(w)}}
export function pauseAll(p){if(ac)p?ac.suspend():ac.resume()}
// the background steps back while something great happens
export function duck(k,d,back=.3){if(!ac)return;const g=dg.gain,t=ac.currentTime;g.cancelScheduledValues(t);g.setTargetAtTime(k,t,.018);g.setTargetAtTime(1,t+d,back)}
// ---- music of a scene, played once. ready() fetches it early so that it starts on the beat
export const ready=(...L)=>{if(ac)L.forEach(open)};
export async function scene(n,at=0){sceneEnd(.1);if(!ac||!(opt.music||opt.sfx))return;const me=scn={n},t0=ac.currentTime,b=await open(n);if(scn!==me||!b)return;const late=ac.currentTime-t0,s=ac.createBufferSource(),g=ac.createGain();s.buffer=b;g.gain.value=.62;s.connect(g).connect(sg);s.start(0,at+late);me.s=s;me.g=g;const left=b.duration-at-late;duck(0,max(.1,left-1.3),.5);s.onended=()=>{if(scn===me)scn=null}}
export function sceneEnd(d=.25){if(!scn)return;const q=scn;scn=null;if(q.s)fade(q,d);duck(1,0,.2)}
// ---- effects
const max=Math.max,R=Math.random,last={},prev={},live=[];let gemN=0,gemT=0;const cnt={};
const GAP={warn:340,shot:75,gun:70,tick:58,saw:80,hit:40,cut:44,hitB:60,boomS:105,boom:120,zap:75,gem:42,launch:80,flame:140,servo:170,lance:60,clang:90,clank:60,stomp:150,siren1:320,laser:160,whirl:140,quake:220,ice:120,critHit:200};
const SMALL=new Set('tick saw hit gun gem shot launch flame servo warn laser2 siren1'.split(' ')),TUNE=new Set('gem gear pick level evo ready heal win lose fin merged critUp critHit ok ui no upg spin siren merge alarm'.split(' '));
const DUCK={ko:[.4,.8],critHit:[.42,.45],fin:[.12,2.9],merged:[.2,2.2],evo:[.45,1.2],spin:[.6,1.0],roar:[.5,1],win:[.1,4.6],lose:[.1,3.6],alarm:[.3,1.8],engine:[.6,1]};
// n name, gap ms, o {g gain, r speed, p pan -1..1}
export function sfx(n,gap=0,o){if(!ac||!opt.sfx||ac.state!=='running')return;const L=FXM[n];if(!L)return;const t=performance.now();if(last[n]&&t-last[n]<(gap&&gap<=20?gap:max(gap,GAP[n]||35)))return;for(let i=live.length;i--;)if(live[i]<ac.currentTime)live.splice(i,1);if(live.length>(SMALL.has(n)?16:30))return;last[n]=t;
  let i=0;if(L.length>1){i=R()*(L.length-1)|0;if(prev[n]!==undefined&&i>=prev[n])i++;prev[n]=i}const[q,at,d]=L[i],B=bank[q];if(!B)return;let r=(o&&o.r)||1;if(!TUNE.has(n))r*=.94+R()*.12;if(n==='gem'){gemN=t-gemT<600?(gemN+1)%14:0;gemT=t;r*=.76*2**([0,2,4,7,9,12,14,16][gemN<8?gemN:14-gemN]/12)}
  try{const s=ac.createBufferSource(),g=ac.createGain();s.buffer=B.b;s.playbackRate.value=r;g.gain.value=(o&&o.g)||1;s.connect(g);let e=g;if(o&&o.p&&ac.createStereoPanner){const p=ac.createStereoPanner();p.pan.value=max(-.7,Math.min(.7,o.p));g.connect(p);e=p}e.connect(sg);s.start(0,B.o+at,d);live.push(ac.currentTime+d/r);cnt[n]=(cnt[n]||0)+1}catch(e){}
  if(DUCK[n]&&!scn)duck(...DUCK[n])}
// the turning wheel: the middle third of the sound goes round until the returned function is called
export function wheel(){if(!ac||!opt.sfx||ac.state!=='running'||!FXM.slot)return()=>0;const[q,at,d]=FXM.slot[0],B=bank[q];if(!B)return()=>0;const p=1.6,s=ac.createBufferSource(),g=ac.createGain(),t=ac.currentTime;s.buffer=B.b;s.loop=true;s.loopStart=B.o+at+p;s.loopEnd=B.o+at+p*2;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(1,t+.12);s.connect(g).connect(sg);s.start(t,B.o+at+p);duck(.35,30);let on=1;cnt.wheel=(cnt.wheel||0)+1;return()=>{if(!on)return;on=0;duck(1,0,.4);fade({s,g},.05)}}
// a recorded line; false when it cannot be played, so that the phone's own voice may step in. The phone keeps quiet while one is running
let vEnd=0,vNow=null;export function voice(n,g=1.5){if(!opt.voice||!ac||ac.state!=='running')return false;const L=FXM['say_'+n],B=bank[2];if(!L||!B)return false;hush();if(vNow)fade(vNow,.05);const[,at,d]=L[0],s=ac.createBufferSource(),v=ac.createGain();s.buffer=B.b;v.gain.value=g;s.connect(v).connect(sg);s.start(0,B.o+at,d);vNow={s,g:v};vEnd=ac.currentTime+d-.25;cnt['say_'+n]=(cnt['say_'+n]||0)+1;if(!scn)duck(.4,d-.3);return true}
let vs;export function say(who,txt){if(ac&&ac.currentTime<vEnd)return;if(!opt.voice||!('speechSynthesis'in window))return;try{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(txt.replace(/[!.]+/g,m=>m[0]));u.lang='ko-KR';vs=vs||speechSynthesis.getVoices().find(v=>/ko/i.test(v.lang));if(vs)u.voice=vs;const P={jun:[1.35,1.08],police:[.85,1.05],dozer:[.35,.92],spike:[.4,.95],B6:[.5,.8],B7:[1.2,.9],B8:[.35,.85],B9:[1.7,1.15],B10:[.2,.8],fork:[.55,.95],dual:[.6,1],gkong:[.25,.85],nspike:[.45,.98],B1:[.4,.9],B2:[.45,1],B3:[1.5,.85],B4:[.7,.75],B5:[.3,.85]}[who]||[1,1];u.pitch=P[0];u.rate=P[1];speechSynthesis.speak(u)}catch(e){}}
export const hush=()=>{try{speechSynthesis.cancel()}catch(e){}};
export function buzz(ms){try{navigator.vibrate&&navigator.vibrate(ms)}catch(e){}}
export const state=()=>({ctx:ac&&ac.state,bank:bank.map(b=>b&&[+b.o.toFixed(4),+b.b.duration.toFixed(1)]),live:live.length,scn:scn&&scn.n,music:cur&&cur.n,tune:cur&&cur.tune,next:!!(cur&&cur.nx),names:Object.keys(FXM),cnt});
