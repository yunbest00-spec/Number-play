// The stage is always landscape. When a phone is held upright the whole page is turned, so the game starts sideways at once.
export const St={w:844,h:390,rot:false};
export function fit(){const a=document.activeElement;if(St.ok&&a&&a.tagName==='INPUT')return false;   // the keyboard must not turn or squeeze the page
 const W=innerWidth,H=innerHeight,r=St.rot=H>W&&matchMedia('(pointer:coarse)').matches,e=document.documentElement;St.w=r?H:W;St.h=r?W:H;St.ok=1;e.classList.toggle('rot',r);e.classList.toggle('low',St.h<340);
 for(const[k,v]of[['--W',St.w],['--H',St.h],['--vw',St.w/100],['--vh',St.h/100]])e.style.setProperty(k,v+'px');return true}
/** where a finger is on the stage */
export const at=e=>St.rot?[e.clientY,St.h-e.clientX]:[e.clientX,e.clientY];
/** the box of an element on the stage */
export const box=el=>{const r=el.getBoundingClientRect();return St.rot?{left:r.top,right:r.bottom,top:St.h-r.right,bottom:St.h-r.left,width:r.height,height:r.width}:{left:r.left,right:r.right,top:r.top,bottom:r.bottom,width:r.width,height:r.height}};
/** full screen and locked to landscape; only allowed inside a tap */
export function full(){try{const e=document.documentElement;if(document.fullscreenElement)return;const p=e.requestFullscreen&&e.requestFullscreen({navigationUI:'hide'});p&&p.then(()=>screen.orientation&&screen.orientation.lock&&screen.orientation.lock('landscape').catch(()=>{})).catch(()=>{})}catch(e){}}
