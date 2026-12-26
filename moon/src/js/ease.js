// How much room the night leaves. The first ghosts give plenty of time, every one after it a little less; the level in the settings stretches or shortens all of it.
/** w = time between a ghost showing itself and its charge, learn = more of it after every time it has caught this child, stun = how long the flash of a good picture stops it, chase = its speed,
 *  move = how fast it creeps up while it waits, ring = how far from the middle of the ring still counts (1 = edge of the picture), far = how much is seen from 5 to 8 metres, fast = how quickly the ring fills,
 *  pull = how strongly the picture follows the face, side = seconds until the phone shows where to turn, stop = grace after "stop!" in the game of the headless one, clock = time to find each ghost, saw = pace of the man with the saw,
 *  beat = seconds a game of skill takes to come round, win = how wide its green part is, calm = patience of the ghost meanwhile, boo = how often something makes the hand slip */
export const LEVELS={
 1:{n:'쉬움',w:1.55,learn:.35,stun:1.35,chase:.80,move:.40,ring:.74,far:.85,fast:1.0,pull:3.0,side:.3,stop:1.3,clock:1.6,saw:.90,beat:1.30,win:1.35,calm:1.25,boo:.35},
 2:{n:'보통',w:1,learn:.25,stun:1,chase:.92,move:.55,ring:.66,far:.75,fast:.92,pull:2.0,side:1.0,stop:.95,clock:1.25,saw:1,beat:1,win:1,calm:1,boo:.60},
 3:{n:'어려움',w:.72,learn:.10,stun:.62,chase:1.05,move:1,ring:.54,far:.60,fast:1.05,pull:1.1,side:3,stop:.45,clock:1,saw:1.03,beat:.80,win:.80,calm:.88,boo:.85}};
export const E={k:2,...LEVELS[2]};
export const setLevel=k=>Object.assign(E,LEVELS[k]||LEVELS[2],{k:LEVELS[k]?+k:2});
export const mix=(a,b,k)=>a+(b-a)*k;
/** how far the story has come: 0 = the very first ghost, 1 = the last one of the fourth chapter. c = chapter, n = pictures of this night */
export const tightOf=(c,n)=>Math.max(0,Math.min(1,(c-1)*.15+Math.min(7,n)/7*(c>3?.55:.5)));
/** how many things have to be got right for one picture */
export const steps=p=>E.k===1?2:E.k===3||p>=.30?3:2;
/** seconds until the circle lies on the other one */
export const ringT=(p,i=0)=>mix(1.70,1.02,p)*(1-.07*Math.min(2,i))*E.beat;
/** what a person needs for each game, how long it stays at most, and the patience a ghost has for all of them together */
export const need=(k,p)=>k==='ring'?ringT(p,1)+.55:({cross:mix(4.2,3.2,p),order:mix(5.6,5.4,p),pairs:mix(4.8,4.2,p),math:mix(5.2,4.2,p),air:mix(3.4,4.4,p)})[k]*Math.sqrt(E.beat);
export const limit=(k,p)=>k==='ring'?99:need(k,p)*mix(2.0,1.55,p);
export const cost=(a,p)=>(.9+a.reduce((s,k)=>s+need(k,p),0)*mix(2.35,1.70,p))*E.calm;
/** seconds a person needs: to see it, to bring it into the ring, to hold it there and to press. Plenty at first, just enough at the end */
export const room=p=>mix(7.5,3.0,p)*E.w;
/** the white shape is looked at for so long before it shows what it is */
export const veil=p=>mix(2.0,1.0,p)+Math.random()*mix(1.0,.8,p);
export const blinded=p=>mix(2.5,1.0,p)*E.stun;
