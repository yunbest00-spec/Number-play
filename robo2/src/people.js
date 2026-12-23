// The people of the story: which model plays whom, how they stand, move and look.
const S=Math.sin,A=Math.abs,cl=(v,a=0,b=1)=>v<a?a:v>b?b:v,ez=t=>{t=cl(t);return t*t*(3-2*t)};
let GEN=()=>'m';export const setGen=f=>GEN=f;
export const FOLK=['h_hero','h_hera','h_haru','h_min','h_tae','h_teach','h_dad','h_lumi'];
const WHO={hero:0,girl:2,boy:3,boy2:4,teach:5,dad:6,mkid:7};
export const folk=n=>n==='hero'?(GEN()==='f'?'h_hera':'h_hero'):FOLK[WHO[n]];
const seed=n=>{let h=0;for(const c of n)h=h*31+c.charCodeAt(0)|0;return(h&1023)/97};
// face: 0 calm, 1 eyes closed, 2 bold or happy with an open mouth, 3 worried
const blink=(f,t,s)=>f===1?1:(t*.9+s)%3.7<.11||(t*.9+s)%11<.10?1:f;
// arms: the figures are built with the arms 24 degrees out. d(own) = lowered to the side
export function hpose(n,act,t,o={}){const s=seed(n),b=S(t*1.9+s),b2=S(t*.83+s*2),kid=n!=='dad'&&n!=='teach',lu=n==='mkid';const R=lu?20:16,p={chestx:1.2*b,spinex:-.6*b,headx:-1.4*b,headz:1.6*b2,heady:3*S(t*.37+s),shRz:R-1.2*b,shLz:-R+1.2*b,shRx:4,shLx:3,elRx:-13,elLx:-11,elRz:3,elLz:-3,pelY:-.35-.35*b,tailx:3*S(t*1.3+s),tailz:2.5*S(t*1.1+s)};
  if(!o.p)p.$hb=['phone'];let f=o.fx===undefined?0:o.fx;const L=(q,v)=>{for(const k in v)p[k]=v[k];if(q!==undefined&&o.fx===undefined)f=q};
  // weight on one leg
  if(act==='idle'||!act)L(0,{lgRz:-2,lgLz:3.5,lgLx:-3,knLx:5,anLx:-2,pelz:1.2,spinez:-1.4});
  else if(act==='call')L(2,{p:1,shRz:-6,shRx:-74+2*b,elRx:-66,haRx:-8,shRy:12,shLz:26,shLx:18,elLx:-84,shLy:-62,chesty:-9,heady:-6,headx:-3,lgRz:-7,lgLz:8,lgLx:-6,knLx:6}),p.$hb=[];
  else if(act==='order'){const k=ez((o.t??9)/.5);L(2,{shRz:-6*k+R*(1-k),shRx:-96*k,elRx:-10,haRx:-6,chesty:10*k,spiney:6*k,shLz:8*k-10,shLx:26*k,elLx:-80*k-10,shLy:-52*k,heady:-4,lgRx:-10*k,knRx:8*k,lgLx:12*k,knLx:6,lgRz:-5,lgLz:7,pelY:-2.5*k});p.$hb=[]}
  else if(act==='show')L(0,{shRz:2,shRx:-40+2*b,elRx:-84,haRx:-4,headx:9,heady:-9,lgRz:-3,lgLz:4}),p.$hb=[];
  else if(act==='up'){const h=A(S(t*4.6+s)),q=S(t*9.2+s*2);L(2,{shRz:-118-10*q,shLz:118-10*q,shRx:-12,shLx:-12,elRx:-24-10*q,elLx:-24+10*q,headx:-9,pelY:h*13,lgRz:-7*(1-h)-2,lgLz:7*(1-h)+2,knRx:26*h,knLx:18*h,lgRx:-14*h,lgLx:-6*h,anRx:16*h,anLx:16*h,spinex:-3,tailx:14*q})}
  else if(act==='wave'){const q=S(t*7+s);L(2,{shRz:-128,shRx:-10,elRz:-16-20*q,elRx:-18,headz:5+2*q,chestz:3,lgRz:-3,lgLz:4})}
  else if(act==='shock'){const q=S(t*21)*.7;L(3,{shRz:-24,shLz:24,shRx:-46+q,shLx:-52-q,elRx:-88,elLx:-82,spinex:-8,chestx:-5,headx:-8,lgRx:9,lgLx:-15,knLx:14,knRx:6,lgRz:-5,lgLz:5,pelZ:-3})}
  else if(act==='reach'){L(3,{shRz:0,shRx:-84+3*b,elRx:-14,haRx:-14,spinex:7,chesty:8,headx:-6,shLz:-8,shLx:12,elLx:-24,lgRx:-20,knRx:14,lgLx:16,knLx:10,pelY:-4})}
  else if(act==='sad')L(3,{headx:20+b,spinex:6,chestx:5,shRz:R+5,shLz:-R-5,shRx:-6,shLx:-6,elRx:-8,elLx:-8});
  else if(act==='heart')L(0,{shLx:-30,shLz:-20,elLx:-104,shLy:-58,headx:7,chestx:2});
  else if(act==='cold'){const q=S(t*31+s)*.9;L(3,{shRx:-34,shLx:-38,shRz:R+8+q,shLz:-R-8+q,elRx:-88,elLx:-100,shRy:58,shLy:-58,elRz:0,elLz:0,spinex:9,chestx:7,headx:13+q,lgRx:-6,lgLx:-6,knRx:13,knLx:13,pelY:-1.6})}
  else if(act==='fold')L(0,{shRx:-24,shLx:-24,shRz:R+4,shLz:-R-4,elRx:-84,elLx:-84,shRy:54,shLy:-54,elRz:0,elLz:0});
  else if(act==='talk'){const q=S(t*2.6+s),r=S(t*1.7+s*3);L(2,{shRz:R-8,shRx:-24-8*q,elRx:-62-10*q,shRy:10*r+6,haRy:20*r,heady:5*r,headx:2*q,shLx:-4,elLx:-22,lgRz:-2,lgLz:3})}
  else if(act==='look')L(0,{headx:-26,spinex:-5,chestx:-4,shRz:R+3,shLz:-R-3});
  else if(act==='point'){L(2,{shRz:-34,shRx:-86,elRx:-6,headx:-10,heady:-10,chesty:9,lgRz:-4,lgLz:6})}
  else if(act==='float'){const q=S(t*1.4+s);L(3,{shRz:-62+7*q,shLz:58+7*q,shRx:-22,shLx:-14,elRx:-22,elLx:-30,lgRx:14+4*q,lgLx:-6-4*q,knRx:26,knLx:20,anRx:22,anLx:20,headx:-10,spinex:-7})}
  else if(act==='run'){const w=t*11,q=S(w);L(2,{lgRx:-44*q,lgLx:44*q,knRx:26+30*S(w-1.4),knLx:26-30*S(w-1.4),shRx:44*q,shLx:-44*q,elRx:-86,elLx:-86,spinex:9,shRz:R+4,shLz:-R-4,pelY:A(q)*4,headx:-6})}
  else if(act==='sit')L(0,{pelY:-52,lgRx:-88,lgLx:-88,knRx:88,knLx:88});
  if(o.face!==undefined)f=o.face;
  p.fx=o.still?1:o.nb?f:blink(f,t,s+(o.nb||0));return p}
// turned to steel in the middle of a movement: nothing moves, the eyes are shut
const ICE=['shock','reach','idle','wave','fold'];export const icePose=(n,i=0)=>hpose(n,ICE[(i+Math.floor(seed(n)))%ICE.length],1.3+i,{still:1});
