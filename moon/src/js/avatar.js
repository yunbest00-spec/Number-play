// Dress-up heroes: one skeleton, parts loaded separately, two free colours per garment
import * as T from 'three';import{V}from'./ver.js';import{Actor,decode,loadTex,mod}from'./chars.js';import{faceMat,Face}from'./face.js';import{wear}from'./extras.js';
const files={},tex={};
export const part=n=>files[n]=files[n]||mod(`./av/${n}.js`).then(({meta,data})=>({meta,geos:decode(meta,data)}),e=>{delete files[n];throw e});
const img=(n,srgb=true)=>tex[n]=tex[n]||loadTex(`./img/${n}`,srgb).then(t=>{t.flipY=false;t.needsUpdate=true;return t},e=>{delete tex[n];throw e});
/* garment textures are masks: red = first colour, green = second colour, blue = plain grey */
export function dye(mat,a,b){mat.userData.a={value:new T.Color(a)};mat.userData.b={value:new T.Color(b)};const u=mat.userData;u.k='D';mat.customProgramCacheKey=()=>u.k;mat.onBeforeCompile=s=>{s.uniforms.dyeA=u.a;s.uniforms.dyeB=u.b;s.fragmentShader='uniform vec3 dyeA,dyeB;\n'+s.fragmentShader.replace('#include <color_fragment>','vec3 mk=diffuseColor.rgb*vColor;diffuseColor.rgb=mk.r*dyeA+mk.g*dyeB+mk.b*vec3(.92);')};return mat}
export const HAIR={long:'long01',pony:'ponytail01',bob:'bob02',wave:'bob01',braid:'Braid01',mini:'short03',s1:'short01',s2:'short02',s4:'short04'};
const COVER={long:1,bob:1,wave:1};
export async function avatar(o){
  const g=o.sex==='boy'?'boy':'girl',gh=o.ghost&&g==='girl'?'_g':'',names=['h_'+g,...(o.hair?['hr_'+g+'_'+o.hair]:[]),...(o.bangs?['bg_'+g+'_'+o.bangs]:[]),...(o.top?['c_skin','c_'+o.top,'c_'+o.bottom,'c_'+o.shoes,'b_'+o.bag+(o.bag==='basic'&&/^uniform/.test(o.top)?'_s':'')]:[]).filter(n=>!n.endsWith('undefined')&&!n.endsWith('none'))];
  const ps=await Promise.all(names.map(part)),[face,hairT,strand]=await Promise.all([img(`h_${g}${gh}.webp`),img(`hr_${o.hair||'long'}.webp`),img('hr_long.webp')]);
  const geos=[],mats={},hc=new T.Color(o.hairColor||0x3a261c);
  for(let i=0;i<ps.length;i++)for(const m of ps[i].geos){const n=names[i],tag=n+m.tag;if(o.nohead&&i===0||m.tag==='ear'&&COVER[o.hair]||m.tag==='fringe'&&o.bangs)continue;geos.push({tag,g:m.g});
    mats[tag]=m.tag==='head'?faceMat(new T.MeshStandardMaterial({map:face,vertexColors:true,roughness:.62}),ps[0].meta.face):m.tag==='ear'?new T.MeshStandardMaterial({map:face,vertexColors:true,roughness:.62})
      :m.tag==='hair'||m.tag==='fringe'?new T.MeshStandardMaterial({map:hairT,color:hc,roughness:.58,alphaTest:.42,alphaToCoverage:true,side:T.DoubleSide}):m.tag==='bangs'||m.tag==='cap'?new T.MeshStandardMaterial({map:strand,color:hc,vertexColors:true,roughness:.6,alphaTest:.42,alphaToCoverage:true,side:T.DoubleSide})
      :m.tag==='skin'?new T.MeshStandardMaterial({color:o.ghost?0x8fa3a4:g==='girl'?0xf5cbb4:0xebc2a8,roughness:.62}):null;
    if(!mats[tag]){const k=o[{t:'topColor',p:'bottomColor',s:'shoesColor',b:'bagColor'}[m.tag]]||[0x888888,0xffffff];mats[tag]=dye(new T.MeshStandardMaterial({map:ps[i].meta.tex?await img(ps[i].meta.tex,false):white(),vertexColors:true,roughness:ps[i].meta.rough||.85}),k[0],k[1])}}
  const a=new Actor({meta:{...ps[0].meta},geos,mats,own:1});for(const m of a.meshes)m.receiveShadow=true;a.look=o;if(!o.nohead)a.face=new Face(mats['h_'+g+'head']);if(o.nohead){const b=ps[0].meta.bones[3],m=new T.Mesh(new T.SphereGeometry(.062,16,10),new T.MeshBasicMaterial({color:0x050506}));m.scale.set(1.15,.5,1.05);m.position.set(0,.028,0);a.b[3].add(m)}build(a,g);if(o.deco&&!o.nohead)wear(a,o.deco);return a}
/* proportions of a twelve-year-old: a slightly larger head on a short neck; she is a little smaller than he is */
function build(a,g){const k=1.07,s=g==='girl'?[.965,.945,.965]:[1,1,1];a.root.scale.setScalar(s[0]);a.b[0].scale.set(s[1],1,s[2]);a.b[3].scale.set(k/s[1],k,k/s[2]);a.b[3].position.y-=.030}
let _w;const white=()=>{if(!_w){_w=new T.DataTexture(new Uint8Array([255,255,255,255]),1,1);_w.needsUpdate=true}return _w};
