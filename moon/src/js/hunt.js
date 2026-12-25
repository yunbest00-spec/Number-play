// The music while a picture is taken. Nothing is recorded as a whole: single strokes and drums (snd/hunt.mp3) are put together
// beat by beat, so that it can grow faster and fuller while the ring fills and the ghost comes nearer.
import{HM}from'./huntmap.js';import*as A from'./audio.js';
const LO=[0,0,1,0,0,6,0,1,0,0,3,0,1,0,6,5],ACC=[1,0,0,1,0,0,1,0,1,0,0,1,0,0,1,0],OFF=[1,5,0,2,0];
/** 1 = a ghost is in this room, 2 = it has seen her (x = 0..1), 3 = the picture is taken, out, 4 = he with the saw runs after her, 5 = the phone finds nothing */
let h=null,cal=null;
const semi=n=>2**(n/12);
/** where the first click of the file really is: some browsers leave a little silence in front */
const skew=b=>{const d=b.getChannelData(0),n=Math.min(d.length,b.sampleRate*.12|0);let m=0,k=0;for(let i=0;i<n;i++){const a=Math.abs(d[i]);if(a>m){m=a;k=i}}return m>.2?Math.max(-.06,Math.min(.06,k/b.sampleRate-.0497)):0};
export function note(q,n,t,v=1,s=0,pan=0,len=0){const m=HM[n];if(!m||v<.01)return;const C=q.C,b=C.createBufferSource(),g=C.createGain();b.buffer=q.b;b.playbackRate.value=semi(s);g.gain.value=v;if(len){g.gain.setValueAtTime(v,t+len);g.gain.linearRampToValueAtTime(0,t+len+.06)}b.connect(g);if(pan&&C.createStereoPanner){const p=C.createStereoPanner();p.pan.value=pan;g.connect(p);p.connect(q.o)}else g.connect(q.o);b.start(Math.max(0,t),q.off+m[0],len?Math.min(m[1],(len+.07)*b.playbackRate.value):m[1]);return b}
const loop=(q,n)=>{const m=HM[n],C=q.C,b=C.createBufferSource(),g=C.createGain();b.buffer=q.b;b.loop=true;b.loopStart=q.off+m[0];b.loopEnd=q.off+m[0]+m[1];g.gain.value=0;b.connect(g);g.connect(q.o);b.start(0,q.off+m[0]+Math.random()*m[1]*.5);return{b,g}};
export const tempo=(m,x)=>m===3?172:m===4?158:m===2?116+50*x:92;
/** what sounds on one sixteenth: i = 0..15 in the bar b */
export function beat(q,t,i,b,m,x){const N=(n,v,s,p)=>note(q,n,t,v,s,p),a=ACC[i],lo=(v,s)=>note(q,i&1?'lo2':'lo1',t,v,s,0,m===1?0:a?1.7*15/tempo(m,x):.9*15/tempo(m,x)),mi=(v,s)=>note(q,i&1?'mi2':'mi1',t,v,s,0,1.1*15/tempo(m,x)),u=[0,0,1,3][b&3];
 if(m===3){lo(a?.70:.40,LO[(i+b*3)&15]+u);mi(a?.62:.34,LO[(i+b*3)&15]+u);if(i%4===0||i===14)N('dr',i?.70:.95);if(i%4===2||i===13||i===15)N('dd',i>12?.55:.42,i===13?2:0);if((b&1)&&[0,3,6,10,12].includes(i))N('hi',.55,u);if(i===0)N('br',b&1?.44:.62,u);if(i===8&&(b&3)===3)N('sk',.32);if(!(i&1))N(i&2?'t2':'t1',.30,0,i&2?.5:-.5);return}
 if(m===4){lo(a?.70:.34,LO[i]-5+(b&2?1:0));if(a)mi(.40,LO[i]-5+(b&2?1:0));if(a)N('dr',i?.62:.92,-1);if(i===4||i===12||i===15)N('dd',.40,-3);if(i===0&&!(b&1))N('br',.60,-2+(b&2?1:0));if(i===0&&(b&3)===3)N('su',.34);return}
 if(m===2){const k=x>.8?b&3:(b&3)===2?1:0;
  if(x>.42||!(i&1))lo(a?.46+.30*x:.24+.20*x,LO[i]+k);if(x>.25&&(a||x>.6))mi((a?.20:.08)+.42*x*(a?1:.7),LO[i]+k);
  if(i===0||i===8)N('dr',.50+.36*x);else if(x>.6&&(i===3||i===11))N('dr',.30+.22*x);
  if(x>.38&&(i===6||i===14||x>.72&&i===10))N('dd',.18+.34*x);if(x>.5&&(b&3)===3&&i>11)N('dd',.14+.10*(i-11),i-12);
  if(x>.52&&a&&(x>.78||b&1))N('hi',.16+.42*x,k);if(x>.46&&i===0&&!(b&1))N('br',.20+.36*x,k);if(x>.86&&i===12&&b&1)N('sk',.24);
  if(x<.62&&i===8&&(b&3)===1)N('su',.42);if(i%(x>.3?2:4)===0)N(i&2||i%8===4?'t2':'t1',.34-.06*x,0,i&4?.6:-.6);return}
 if(m===1){if(i===0||i===8)N('dr',.44);if(i===2||i===10)N('dr',.24,-1);if(!(i&3))N(i&4?'t2':'t1',.62,0,i&4?.6:-.6);if(i===6&&b&1){lo(.34,OFF[(b>>1)%5]);mi(.22,OFF[(b>>1)%5])};if(i===8&&(b&3)===3)N('su',.42);return}
 if(m===5&&i===0&&(b&1))N('dr',.16)}
/** less of what makes a small loudspeaker rattle, more of what it can show */
export const tone=(C,to)=>{const a=C.createBiquadFilter(),b=C.createBiquadFilter();a.type='lowshelf';a.frequency.value=150;a.gain.value=-8;b.type='highshelf';b.frequency.value=1400;b.gain.value=3.5;a.connect(b);b.connect(to);return a};
function begin(r){const C=r.C,o=C.createGain();o.gain.value=0;o.connect(tone(C,r.mus));if(cal==null)cal=skew(r.buf.hunt);const q={C,b:r.buf.hunt,o,off:cal,m:0,x:0,i:0,b_:0,nt:0};q.pad=loop(q,'pad');q.tr=loop(q,'tr');return q}
const VOL={1:.95,2:.86,3:.86,4:.80,5:.90},PAD={1:.95,2:.80,3:.40,4:.40,5:.70},DUCK={0:0,1:.40,2:.80,3:.92,4:.80,5:.20};
/** every frame: m = what is going on, x = how far it has gone */
export function hunt(m,x,dt){const r=A.raw();if(!r.C||!r.buf.hunt||r.C.state!=='running')return;if(!h){if(!m)return;h=begin(r)}const q=h,t=r.C.currentTime;
 if(m!==q.m){A.under(DUCK[m]);if(!m){q.o.gain.cancelScheduledValues(t);q.o.gain.setTargetAtTime(0,t,q.m===3?.18:.40);q.end=t+2.2}
  else{q.end=0;q.o.gain.setTargetAtTime(VOL[m],t,q.m?.05:.12);if(m===3&&q.m!==3){note(q,'hit',t+.01,.85);q.nt=t+.36;q.i=q.b_=0}else if(m===4&&q.m!==4){note(q,'br',t+.02,.8,-2);q.nt=t+.12;q.i=q.b_=0}else if(!q.m||q.m===5||q.m>2){q.nt=t+.06;q.i=q.b_=0}q.pad.g.gain.setTargetAtTime(PAD[m],t,.5)}q.m=m}
 if(!m){if(t>q.end){q.pad.b.stop();q.tr.b.stop();q.o.disconnect();h=null}return}
 q.x+=(x-q.x)*Math.min(1,dt*(x>q.x?4:1.6));const k=m===3?.55:m===2?q.x**1.5:0;q.tr.g.gain.setTargetAtTime(.40*k,t,.12);q.tr.b.playbackRate.setTargetAtTime(semi(m===3?1.5:2.4*q.x),t,.2);
 if(q.nt<t-.12)q.nt=t+.03;while(q.nt<t+.24){beat(q,q.nt,q.i,q.b_,m,q.x);q.nt+=15/tempo(m,q.x);q.i=(q.i+1)&15;if(!q.i)q.b_++}}
/** one single sound out of the same box */
export function one(n,v=1){const r=A.raw();if(!r.C||!r.buf.hunt)return;if(cal==null)cal=skew(r.buf.hunt);note({C:r.C,b:r.buf.hunt,o:r.mus,off:cal},n,r.C.currentTime+.01,v)}
/** stops at once: she has been caught, or the game is left */
export const cut=()=>{if(!h)return;const q=h,t=q.C.currentTime;h=null;q.o.gain.cancelScheduledValues(t);q.o.gain.setTargetAtTime(0,t,.05);setTimeout(()=>{try{q.pad.b.stop();q.tr.b.stop();q.o.disconnect()}catch(e){}},500);A.under(0)};
