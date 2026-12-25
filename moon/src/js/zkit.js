// small helpers for the plans of all chapters
const FH=3.9;
export const D=(id,f,room,ax,c,p,w=1.3,o={})=>({id,f,room,ax,c,p,w,y:f*FH,...o});
export const kit=()=>{const PROPS=[],WINS=[];let seed=5;return{PROPS,WINS,P:(f,t,x,z,r=0,o={})=>PROPS.push({f,t,x,z,r,y:f*FH,...o}),win:(f,ax,c,s,y0,y1,k='ext')=>{for(const[a,b]of s)WINS.push([f,ax,c,a,b,y0,y1,k])},rnd:()=>(seed=(seed*16807)%2147483647)/2147483647,sow:s=>{seed=s}}};
export const lines=a=>a.map(([f,ax,c,a,b])=>({f,ax,c,a,b}));
