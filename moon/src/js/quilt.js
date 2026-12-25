// The empty quilt: a sheet over somebody who is not there. Only while it breathes in, a face presses through the cloth.
// The net has three shapes: hanging, with the face in it, and lying on the bed (tools/g4/ghosts.py, mk_quilt)
import*as T from'three';import{Actor,loadChar}from'./chars.js';
const PI=Math.PI,ease=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)},Q=new T.Quaternion(),E=new T.Euler();
export async function quilt(){const a=new Actor(await loadChar('g_quilt')),m=a.meshes[0];a.up=0;a.face=0;a.step=0;a.own=1;a.t=Math.random()*9;
 a.anim=(dt,st)=>{a.t+=dt;const t=a.t,want=st==='idle'?0:1,at=st==='attack';a.up+=Math.sign(want-a.up)*Math.min(Math.abs(want-a.up),dt*(want?.55:2));const e=ease(a.up),br=(Math.sin(t*2.9)+1)/2;a.face=at?1:br**1.5;
  const F=a.face*(.42+.58*e),tr=at?Math.sin(t*37)*.05:0;m.morphTargetInfluences[0]=Math.min(1.12,F*(1+tr));m.morphTargetInfluences[1]=1-e;
  // it hangs like a coat on a nail; the head tips from side to side; when it comes, two arms lift the cloth from inside
  const s=Math.sin(t*.8),tw=Math.sin(t*23)*Math.max(0,Math.sin(t*1.9)-.75)*.6;a.clear();a.set('spine',(.05+.02*br+(at?.16:0))*e,0,s*.04*e);a.set('chest',(.05+(at?.10:0))*e,Math.sin(t*.6)*.06*e);a.set('neck',(.06-(at?.12:0))*e,0,(.10+s*.10)*e);a.set('head',(-.06-(at?.12:0))*e,Math.sin(t*.7)*.10*e,(.20+tw+(at?Math.sin(t*19)*.06:0))*e);
  if(at||st==='aware'){const k=at?1:.22*br;a.set('armL',(-1.36+Math.sin(t*7)*.10)*k,0,-.10*k);a.set('armR',(-1.28-Math.sin(t*7.7)*.10)*k,0,.10*k);a.set('foreL',-.32*k);a.set('foreR',-.38*k)}
  a.set('thighL',Math.sin(t*2.2)*.10*e);a.set('thighR',-Math.sin(t*2.2)*.10*e);a.apply(dt,at?11:6);
  // on the bed: head to the wall. Then it folds up and hangs over the floor
  const h=a.b[0],H=a.hipY;h.quaternion.setFromEuler(E.set(-PI/2*(1-e)+(at?.10:0),0,e*Math.sin(t*1.1)*.05)).multiply(Q.setFromEuler(E.set(a.cur[0],a.cur[1],a.cur[2])));h.position.set(0,(H+.10+Math.sin(t*1.9)*.025)*e+(.70+.012*br)*(1-e),(1-e)*(.74-H)+e*.13*Math.sin(t*.7)*(st==='aware'?1:0))};
 a.anim(.01,'idle');return a}
