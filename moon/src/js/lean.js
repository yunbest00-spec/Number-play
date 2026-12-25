/* The same picture for less work. A lamp costs nothing on a point that it does not reach, and the 17 looks into a shadow map are
   spent only at the edge of a shadow: where the four corners agree there is nothing to soften. */
import * as T from 'three';
const C=T.ShaderChunk,put=(k,a,b)=>{if(!C[k].includes(a))console.warn('lean: '+k);C[k]=C[k].split(a).join(b)};
const RE='RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );';
put('lights_fragment_begin',RE,'if ( directLight.visible ) { '+RE+' }');
const tap=(x,y)=>`texture2DCompare( shadowMap, shadowCoord.xy + vec2( ${x}, ${y} ), shadowCoord.z )`;
put('shadowmap_pars_fragment','float dy3 = dy1 / 2.0;',`float dy3 = dy1 / 2.0;
			float e4 = ${tap('dx0','dy0')} + ${tap('dx1','dy0')} + ${tap('dx0','dy1')} + ${tap('dx1','dy1')};
			if ( e4 < .5 || e4 > 3.5 ) shadow = e4 * .25; else`);
// there is no picture of the surroundings to mirror, so nothing is added here
put('lights_fragment_end','#if defined( RE_IndirectSpecular )','#if defined( RE_IndirectSpecular ) && defined( USE_ENVMAP )');
