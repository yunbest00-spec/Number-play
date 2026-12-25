// Which ghosts wait where. One night has eight of them. Chapter 1: two on floors 1-2, two on 3-4, one in the lift, two on 5, one in the yard.
import{GHOSTS}from'./ghosts.js';import{LAST}from'./chapters.js';
/** ghosts that live in one of the later chapters only */
const LATER={2:['g_cart','g_seat','g_dine','g_tub','g_ceil','g_peep'],3:['g_wheel','g_xray','g_morg','g_surg','g_doll','g_nurse'],4:['g_swing','g_pond','g_crow','g_bier','g_dark','g_mound','g_last']};
export const FIRST=['g_pool','g_lib','g_quilt','g_cook'],ROAM=['g_face','g_mask','g_lock','g_leg','g_blink','g_tag'],ALL=Object.keys(GHOSTS).filter(i=>![2,3,4].some(c=>c>LAST&&LATER[c].includes(i)));
const cut=(a,i)=>a.splice(i,1)[0];
/** a new album. shots = ghosts that were photographed on other nights: the unknown ones come first. pick = fixed names for tests */
export function plan(shots={},pick=null,c=1){const f=[...FIRST],q=[...ROAM],fresh=a=>{const n=a.filter(i=>!shots[i]);return cut(a,n.length?a.indexOf(n[Math.random()*n.length|0]):Math.random()*a.length|0)};
 const BOOK={1:()=>[[fresh(f),fresh(q),'g_curtain',fresh(q),'g_lift','g_plaster',fresh(q),'g_runner'],[1,1,2,2,2,3,3,4]],2:()=>[['g_cart','g_seat',fresh(q),'g_dine','g_tub',fresh(q),'g_ceil','g_peep'],[5,5,5,6,6,6,7,7]],3:()=>[['g_wheel','g_xray',fresh(q),'g_morg',fresh(q),'g_surg','g_doll','g_nurse'],[8,8,8,9,9,10,10,10]],4:()=>[['g_swing','g_pond','g_crow',fresh(q.filter(i=>i!=='g_lock')),'g_bier','g_dark','g_mound','g_last'],[11,11,11,11,12,12,12,12]]},[own,z]=BOOK[c](),ids=pick||own;
 return ids.map((id,i)=>({id,z:z[i],ride:id==='g_lift'||id==='g_last'?1:0,room:'',done:0,img:'',shotRoom:''}))}
/** saved nights of the first release knew floors 1-2 only and three ghosts */
export function modern(s){if(!s||s.z)return s;const b=plan(),o=[...s.g].sort((a,b)=>b.done-a.done).slice(0,2);o.forEach((g,i)=>Object.assign(b[i],g,{z:1}));const u=o.map(g=>g.id);b.forEach((g,i)=>{if(i>1&&u.includes(g.id)){const r=(g.id==='g_plaster'?FIRST:ROAM).filter(q=>!b.some(e=>e.id===q));g.id=r[Math.random()*r.length|0]}});return{...s,z:1,g:b,lift:o.length&&o.every(g=>g.done)?'on':''}}
