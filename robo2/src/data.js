import {TALE,PLACE} from './story.js';
const TAU=Math.PI*2;
// each element is strong against the next one: fire > ice > rock > bolt > fire
export const EL={bolt:{n:'번개',ic:'zap',c:'#ffd23c',rgb:'255,215,70',hue:48,sat:1.55,beats:'fire'},ice:{n:'얼음',ic:'snow',c:'#6fdcff',rgb:'120,220,255',hue:200,sat:1.45,beats:'rock'},fire:{n:'불',ic:'fire',c:'#ff6a3a',rgb:'255,78,38',hue:8,sat:1.6,beats:'ice'},rock:{n:'바위',ic:'rock',c:'#c99a62',rgb:'205,160,100',hue:28,sat:.75,beats:'bolt'},
 // the second ring, met from space on: light > dark > steel > wind > light
 light:{n:'빛',ic:'star',c:'#ffeb8a',rgb:'255,238,160',hue:52,sat:1,beats:'dark'},dark:{n:'어둠',ic:'moon',c:'#b98aff',rgb:'165,105,255',hue:275,sat:1.4,beats:'steel'},steel:{n:'강철',ic:'shield',c:'#b9c9e0',rgb:'185,205,230',hue:215,sat:.4,beats:'wind'},wind:{n:'바람',ic:'wind',c:'#62e6a0',rgb:'80,235,160',hue:145,sat:1.3,beats:'light'},
 all:{n:'모든 속성',ic:'star',c:'#ffb35a',rgb:'255,180,90',hue:262,sat:1}};
export const STRONG=1.5,WEAK=.7,RESIST=2/3;
export const elMul=(a,b)=>a==='all'?1.25:!EL[a]||!EL[b]?1:EL[a].beats===b?STRONG:EL[b]&&EL[b].beats===a?WEAK:1;
// how long a freeze, a burn or a shock of element a lasts on an enemy of element b
export const elStay=(a,b)=>a===b?RESIST:1;
// a skill has an element of its own, whoever carries it
export const armEl=(id,k)=>SIG[k]&&SIG[k].id===id?SIG[k].el:ARM[id]?ARM[id].el:id==='claw'||id==='boom'?null:'fire';
export const strongVs=e=>Object.keys(EL).find(k=>EL[k].beats===e);
export const DIFF={easy:{n:'쉬움',age:'5세부터',tele:1.45,spd:.80,ehp:.75,dmg:.6,num:.75,desc:'한 판이 3~4분이에요. 적이 적고 느려요. 합체는 버튼 하나로'},normal:{n:'중간',age:'8세부터',tele:1,spd:1,ehp:1,dmg:1.1,num:1,quiz:4,pen:10,desc:'합체할 때 4초 안에 문제를 풀어요. 틀리면 10초 기다려요'},hard:{n:'어려움',age:'12세부터',tele:.72,spd:1.16,ehp:1.35,dmg:1.65,num:1.2,quiz:3,pen:15,desc:'적이 많고 빨라요. 합체 문제는 3초, 틀리면 15초 기다려요'}};
export const HERO={
 police:{n:'폴리스',el:'bolt',tag:'경찰차 로봇',col:'#4aa8ff',rgb:'90,180,255',at:'pol',s:.30,h:142,r:24,hp:150,spd:232,dmg:11,cd:'c_police',face:[288,94,66],start:'siren',need:0,tr:['치명타가 잘 터진다','대시를 자주 쓴다'],cr:.08,dsh:.5,feat:'빠른 칼솜씨',st:[3,3,5],
  combo:[{st:'atk1',d:.42,hit:.40,r:142,a:2.1,m:1,kb:80,lg:80},{st:'atk2',d:.42,hit:.40,r:150,a:2.5,m:1.1,kb:90,lg:80},{st:'atk3',d:.62,hit:.46,r:158,a:7,m:1.7,kb:210,lg:60,spin:1},{st:'atk4',d:.92,hit:.53,r:176,a:7,m:2.9,kb:330,lg:130,big:1}],
  combo2:[{st:'atk5',d:.48,hit:.40,r:152,a:2.1,m:1.15,kb:90,lg:80,up:330},{st:'atk1',d:.42,hit:.40,r:150,a:2.1,m:1.3,kb:110,lg:110},{st:'atk7',d:.64,hit:.47,r:156,a:4.4,m:2,kb:400,lg:90,kick:1}],
  crit:{st:'atk9',n:'번개 일섬',d:1.0,hit:.44,r:150,a:7,m:5.4,kb:260,lg:0,dash:320,ds:[.31,.43],crit:1,big:1},
  sk:[{id:'beam',n:'헤드라이트 빔',cd:7,ic:'beam'},{id:'spin',n:'사이렌 회오리',cd:10,ic:'spin'}]},
 fork:{n:'기가 포크',el:'fire',tag:'굴착기 팔 로봇',col:'#ffc12e',rgb:'255,190,60',at:'fork',s:.305,h:174,r:32,hp:210,spd:188,dmg:18,cd:'c_fork',face:[484,60,38],start:'drill',need:6,tr:['대시로 적을 밀쳐 낸다','크고 단단한 적에게 강하다'],hv:1.3,hl:1.35,feat:'굴착기 팔로 퍼올리기',st:[5,4,2],
  combo:[{st:'atk1',d:.58,hit:.40,r:176,a:1.9,m:1.15,kb:150,lg:50,gnd:1},{st:'atk2',d:.60,hit:.42,r:200,a:3.3,m:1.1,kb:250,lg:40,swp:1},{st:'atk3',d:.88,hit:.48,r:192,a:2.2,m:2.2,kb:140,lg:60,up:480,dig:1}],
  combo2:[{st:'atk5',d:.54,hit:.36,r:154,a:1.9,m:1.2,kb:110,lg:60,up:360},{st:'atk6',d:.82,hits:[.40,.56],r:220,a:7,spin:1,m:.95,kb:230,lg:40},{st:'atk7',d:.98,hit:.52,r:196,a:7,m:2.4,kb:300,lg:80,big:1}],
  crit:{st:'atk9',n:'용암 퍼올리기',d:1.08,hit:.42,r:150,a:7,m:3.4,kb:120,lg:40,up:560,crit:1,big:1},
  sk:[{id:'quake',n:'버킷 대지진',cd:9,ic:'quake'},{id:'charge',n:'버킷 돌진',cd:10,ic:'charge'}]},
 dozer:{n:'도저 콩',el:'rock',tag:'불도저 로봇',col:'#ff7a2a',rgb:'255,140,60',at:'fork',s:.33,h:172,r:36,hp:240,spd:196,dmg:20,cd:'c_fork',face:[484,60,38],start:'saw',need:3,tr:['대시 대신 점프해서 내리찍는다','받는 피해가 적다'],df:.85,feat:'모두 때려 부수는 힘',st:[5,5,2],
  combo:[{st:'atk1',d:.62,hit:.42,r:158,a:2.1,m:1.1,kb:170,lg:50,gnd:1},{st:'atk2',d:.60,hit:.42,r:176,a:2.7,m:1.15,kb:260,lg:50},{st:'atk3',d:.98,hit:.50,r:205,a:7,m:2.7,kb:360,lg:70,big:1}],
  combo2:[{st:'atk5',d:.62,hit:.42,r:164,a:2.1,m:1.35,kb:120,lg:50,up:430},{st:'atk6',d:.92,hits:[.36,.50,.64],r:192,a:7,spin:1,m:.62,kb:130,lg:40},{st:'atk7',d:1.04,hit:.58,r:140,a:7,m:2.3,kb:300,lg:0,shot:'rock'}],
  crit:{st:'atk9',n:'대지의 박수',d:1.04,hit:.42,r:390,a:1.9,m:4.8,kb:560,lg:0,crit:1,big:1},
  sk:[{id:'rage',n:'킹콩 난타',cd:9,ic:'quake'},{id:'roar',n:'가슴 치기 포효',cd:11,ic:'siren'}]},
 spike:{n:'스파이크',el:'ice',tag:'돌아선 장군',col:'#6fb8ff',rgb:'130,200,255',at:'boss',s:.30,h:166,r:30,hp:165,spd:206,dmg:16,cd:'c_boss',face:[200,56,62],start:'frost',need:9,tr:['필살기를 자주 쓴다','얼린 적이 오래 멈춘다'],cdr:.8,fz:1.5,feat:'넓은 범위 공격',st:[4,5,3],
  combo:[{st:'atk1',d:.47,hit:.42,r:140,a:2.1,m:1,kb:120,lg:60},{st:'atk2',d:.49,hit:.42,r:160,a:1.1,m:1.3,kb:160,lg:80},{st:'atk3',d:.84,hit:.49,r:176,a:7,m:2.5,kb:300,lg:70,big:1}],
  combo2:[{st:'atk5',d:.52,hit:.42,r:154,a:2,m:1.2,kb:90,lg:60,up:380},{st:'atk6',d:.64,hits:[.42,.58],r:170,a:7,spin:1,m:.85,kb:170,lg:60},{st:'atk7',d:.80,hits:[.26,.47,.70],r:214,thr:72,m:.68,kb:80,lg:150}],
  crit:{st:'atk9',n:'얼음 용권 드릴',d:1.06,hits:[.36,.46,.56,.66,.76],r:140,a:7,m:1.15,kb:120,lg:0,dash:330,ds:[.30,.70],crit:1,big:1},
  sk:[{id:'drill',n:'드릴 돌격',cd:8,ic:'drill'},{id:'nova',n:'중력 폭발',cd:11,ic:'nova'}]},
 jet:{n:'제트 윙',el:'light',tag:'전투기 로봇',col:'#ff6a5a',rgb:'255,215,130',at:'pol',s:.30,h:148,r:25,hp:125,spd:248,dmg:14,df:1.08,cd:'c_jet',face:[260,40,56],start:'drone',need:12,tr:['날아올라 폭격한다 (체력 15 사용)','바닥 불과 얼음을 밟지 않는다'],air:1,pk:1.4,feat:'멀리서 총을 쏜다',st:[3,3,5],aim:470,
  combo:[{st:'atk1',d:.62,hits:[.28,.46,.64],r:400,a:.3,m:.62,kb:60,lg:0,gun:{n:1,sp:.05}},{st:'atk2',d:.80,hits:[.28,.41,.54,.67],r:380,a:.3,m:.52,kb:70,lg:0,gun:{n:2,sp:.22,sw:[-.45,.45]}},{st:'atk3',d:1.02,hit:.545,r:400,a:.3,m:2.6,kb:260,lg:0,big:1,gun:{n:1,big:1,boom:92}}],
  combo2:[{st:'atk5',d:.74,hit:.50,r:430,a:.3,m:2.3,kb:240,lg:0,gun:{n:1,big:1,pc:9}},{st:'atk6',d:.90,hits:[.28,.38,.48,.58,.68],r:330,a:7,spin:1,m:.62,kb:120,lg:0,gun:{n:6,sp:TAU,ring:1}},{st:'atk7',d:.96,hits:[.40,.54],r:400,a:.3,m:.95,kb:200,lg:0,big:1,gun:{mis:3}}],
  crit:{st:'atk9',n:'급강하 폭격',d:1.24,hits:[.34,.42,.50,.58,.66,.74],r:150,a:7,m:1.5,kb:320,lg:0,dash:470,ds:[.30,.76],up:300,crit:1,big:1},
  sk:[{id:'swarm',n:'미사일 비행대',cd:8,ic:'missile'},{id:'strafe',n:'제트 폭격',cd:10,ic:'jet'}]},
 panzer:{n:'메가 탱크',el:'steel',tag:'탱크 로봇',col:'#8fae5a',rgb:'255,190,90',at:'fork',s:.305,h:170,r:33,hp:230,spd:184,dmg:21,cd:'c_tank',face:[204,44,56],start:'missile',need:15,tr:['대시 대신 특급 방어를 쓴다','폭발이 더 크게 번진다'],bm:1.2,bs:1.2,feat:'바주카포로 한꺼번에 날린다',st:[5,5,1],aim:440,
  combo:[{st:'atk1',d:.76,hit:.36,r:380,a:.3,m:1.5,kb:220,lg:0,shl:{er:84}},{st:'atk2',d:.96,hits:[.30,.58],r:380,a:.3,m:1.1,kb:200,lg:0,shl:{er:76}},{st:'atk3',d:1.10,hit:.44,r:400,a:.3,m:2.9,kb:320,lg:0,up:360,big:1,shl:{er:140,lob:1}}],
  combo2:[{st:'atk5',d:.66,hit:.42,r:172,a:2.6,m:1.5,kb:460,lg:60,big:1},{st:'atk6',d:.98,hits:[.24,.42,.60],r:380,a:.3,m:.95,kb:180,lg:0,shl:{er:72,sp:.22}},{st:'atk7',d:1.12,hit:.52,r:420,a:.3,m:3.2,kb:360,lg:0,big:1,shl:{er:130,big:1}}],
  crit:{st:'atk9',n:'초토화 포격',d:1.36,hits:[.26,.38,.50,.62,.74],r:150,a:7,m:1.9,kb:260,lg:0,up:420,crit:1,big:1},
  sk:[{id:'barr',n:'집중 포격',cd:9,ic:'bomb'},{id:'charge',n:'전차 돌진',cd:10,ic:'charge'}]},
 sky:{n:'스카이 캐논',el:'all',tag:'제트와 탱크 합체',col:'#ffb35a',rgb:'255,200,110',at:'dual',s:.325,h:190,r:38,hp:1,spd:226,dmg:40,cd:'c_sky',face:[362,52,60],aim:480,
  combo:[{st:'atk1',d:.70,hit:.36,r:400,a:.3,m:.95,kb:260,lg:0,shl:{er:96,two:1}},{st:'atk2',d:.58,hit:.42,r:250,a:2.4,m:1.5,kb:420,lg:60},{st:'atk3',d:1.0,hit:.5,r:262,a:7,m:2.3,kb:400,lg:60,big:1}],
  combo2:[{st:'atk5',d:.86,hits:[.30,.44,.58],r:400,a:.3,m:.62,kb:200,lg:0,gun:{mis:4}},{st:'atk6',d:1.06,hits:[.32,.40,.48,.56,.64],r:470,a:.3,m:.85,kb:160,lg:0,gun:{burn:1,sw:[-.7,.7]}},{st:'atk7',d:1.0,hit:.52,r:420,a:.3,m:1.7,kb:420,lg:0,big:1,shl:{er:150,two:1,big:1}}],
  crit:{st:'atk9',n:'궤도 위성포',d:1.3,hit:.42,r:300,a:7,m:4.2,kb:380,lg:0,up:420,crit:1,big:1},
  sk:[{id:'mega',n:'쌍둥이 거포',cd:5,ic:'laser'},{id:'swarm',n:'미사일 폭풍',cd:6,ic:'missile'}]},
 dual:{n:'듀얼 킹',el:'all',tag:'2단 합체',col:'#ff7a3a',rgb:'255,150,60',at:'dual',s:.325,h:194,r:37,hp:1,spd:232,dmg:36,cd:'c_dual',face:[364,80,62],
  combo:[{st:'atk1',d:.54,hit:.42,r:216,a:2.2,m:1,kb:200,lg:70},{st:'atk2',d:.54,hit:.44,r:222,a:2.6,m:1.15,kb:220,lg:70},{st:'atk3',d:.84,hit:.5,r:246,a:7,m:2.2,kb:380,lg:90,big:1}],
  combo2:[{st:'atk5',d:.58,hit:.42,r:222,a:2.3,m:1.2,kb:120,lg:70,up:420},{st:'atk6',d:.56,hit:.40,r:300,thr:110,m:1.6,kb:560,lg:120,fist:1},{st:'atk7',d:.86,hits:[.36,.54],r:244,a:7,spin:1,m:1.1,kb:240,lg:60}],
  crit:{st:'atk9',n:'용자 대낙하',d:1.16,hit:.54,r:270,a:7,m:4.4,kb:420,lg:70,up:320,crit:1,big:1},
  sk:[{id:'wave',n:'사다리 검기',cd:3.2,ic:'wave'},{id:'water',n:'물대포 폭발',cd:6,ic:'water'}]},
 gkong:{n:'기가 콩',el:'all',tag:'불도저와 굴착기 합체',col:'#ff9a2a',rgb:'255,165,70',at:'dual',s:.325,h:172,r:39,hp:1,spd:216,dmg:42,cd:'c_fork',face:[484,60,38],
  combo:[{st:'atk1',d:.62,hit:.40,r:234,a:2.1,m:1.1,kb:220,lg:60,gnd:1},{st:'atk2',d:.60,hit:.42,r:230,a:2.7,m:1.15,kb:380,lg:60},{st:'atk3',d:.96,hit:.50,r:258,a:7,m:2.3,kb:400,lg:80,big:1}],
  combo2:[{st:'atk5',d:.62,hit:.42,r:228,a:2.2,m:1.25,kb:120,lg:60,up:460},{st:'atk6',d:.92,hits:[.36,.50,.64],r:258,a:7,spin:1,m:.8,kb:210,lg:40},{st:'atk7',d:1.0,hit:.52,r:262,a:7,m:2.2,kb:380,lg:90,big:1}],
  crit:{st:'atk9',n:'대륙 뒤집기',d:1.2,hit:.45,r:300,a:7,m:4.2,kb:300,lg:0,up:540,crit:1,big:1},
  sk:[{id:'quake',n:'더블 대지진',cd:5,ic:'quake'},{id:'charge',n:'배토판 돌진',cd:6,ic:'charge'}]},
 nspike:{n:'나이트 스파이크',el:'all',tag:'스파이크와 폴리스 합체',col:'#8a96ff',rgb:'140,160,255',at:'dual',s:.325,h:182,r:36,hp:1,spd:250,dmg:34,cd:'c_dual',face:[364,80,62],
  combo:[{st:'atk1',d:.50,hit:.40,r:224,a:2.3,m:1,kb:180,lg:90},{st:'atk2',d:.52,hit:.42,r:276,thr:100,m:1.35,kb:320,lg:120},{st:'atk3',d:.84,hit:.5,r:248,a:7,m:2.1,kb:360,lg:90,big:1}],
  combo2:[{st:'atk5',d:.54,hit:.40,r:226,a:2.3,m:1.15,kb:110,lg:90,up:420},{st:'atk6',d:.80,hits:[.26,.47,.70],r:284,thr:92,m:.75,kb:110,lg:150},{st:'atk7',d:.86,hits:[.36,.50],r:252,a:7,spin:1,m:1.1,kb:250,lg:60}],
  crit:{st:'atk9',n:'흑기사 나선 돌파',d:1.1,hits:[.36,.46,.56,.66,.76],r:215,a:7,m:1.2,kb:150,lg:0,dash:430,ds:[.30,.70],crit:1,big:1},
  sk:[{id:'drill',n:'나이트 돌격',cd:4,ic:'drill'},{id:'spin',n:'칼바람 회오리',cd:6,ic:'spin'}]}};
// who joins whom: f form, p partner (robot or car), fin the finishing blow
export const COMBO={police:{f:'dual',p:'fire',pn:'파이어'},dozer:{f:'gkong',p:'fork',pn:'기가 포크'},fork:{f:'gkong',p:'dozer',pn:'도저 콩'},spike:{f:'nspike',p:'police',pn:'폴리스'},jet:{f:'sky',p:'panzer',pn:'메가 탱크'},panzer:{f:'sky',p:'jet',pn:'제트 윙'}};
export const FIN={dual:['사다리 브레이크','#ff9a3a'],gkong:['기가 크러셔','#ffb53a'],nspike:['나이트 브레이크','#9aa8ff'],sky:['스카이 캐논포','#ffd36a']};
// what the round blue button does for each robot (a giant moves like its leader). cd seconds, ic icon
export const MOVE={dash:{n:'대시',ic:'dash'},shove:{n:'밀어내기',ic:'charge',cd:1.3},leap:{n:'점프 찍기',ic:'up',cd:3.6},guard:{n:'특급 방어',ic:'shield',cd:9},fly:{n:'비행 폭격',ic:'jet',cd:4.8}};
export const moveOf=k=>({dozer:'leap',fork:'shove',panzer:'guard',jet:'fly'})[k]||'dash';
export const isGiant=k=>k==='dual'||k==='gkong'||k==='nspike'||k==='sky';
export const TEAM=['police','dozer','fork','spike','jet','panzer'];
const F=(n,spr,hp,spd,s,h,r,dmg,ai,mv,xp,o={})=>({n,spr,hp,spd,s,h,r,dmg,ai,mv,xp,...o});
export const FOE={
 // swarm
 sB:F('꼬마 딱정이','beetle',13,98,.30,46,17,5,'chase',15,1,{sw:1,tip:'떼로 몰려와요'}),
 sB3:F('번개 꼬마','beetle3',20,148,.30,46,17,6,'chase',20,1,{sw:1,tip:'아주 빨라요'}),
 sD:F('꼬마 눈알','drone',24,122,.27,120,18,6,'chase',4,1,{sw:1,fly:1,low:1,tip:'떠서 따라와요'}),
 sM:F('새끼 사마귀','mantis',40,116,.30,88,18,8,'chase',9,2,{sw:1,tip:'긴 다리로 성큼성큼'}),
 sM3:F('유령 새끼','mantis3',56,130,.30,88,18,9,'chase',10,2,{sw:1,tip:'빠른 사마귀 떼'}),
 sS:F('새끼 전갈','scorp2',64,86,.29,74,20,9,'chase',10,3,{sw:1,tip:'단단한 껍질'}),
 sR:F('꼬마 코뿔','rhino3',96,96,.31,74,24,11,'chase',9,4,{sw:1,tip:'잘 밀리지 않아요'}),
 sG:F('꼬마 고릴라','gorilla2',130,90,.31,90,24,13,'chase',8,5,{sw:1,tip:'맷집이 세요'}),
 // specials
 beetle2:F('폭탄 딱정이','beetle2',30,142,.42,62,24,20,'bomb',19,3,{tip:'가까이 오면 터져요'}),
 beetle3:F('번개 딱정이','beetle3',60,150,.42,64,26,10,'beetle',19,3,{hop:2,tip:'두 번 연속 뛰어요'}),
 drone:F('감시 눈알','drone',56,92,.40,190,28,8,'drone',3,4,{fly:1,tip:'멀리서 총알 세 발'}),
 drone2:F('미사일 눈알','drone2',84,84,.42,190,28,12,'missile',3,6,{fly:1,tip:'따라오는 미사일을 쏴요'}),
 drone3:F('레이저 눈알','drone3',96,84,.42,190,28,14,'laser',3,6,{fly:1,tip:'빨간 선이 보이면 옆으로!'}),
 mantis:F('낫 사마귀','mantis',110,138,.44,128,28,12,'mantis',9,6,{tip:'줄 표시 뒤에 번개처럼 베기'}),
 mantis2:F('붉은 검객','mantis2',170,150,.46,134,28,13,'mantis',10,9,{hop:3,tip:'세 번 연속으로 베어요'}),
 mantis3:F('유령 사마귀','mantis3',150,150,.44,128,28,14,'ghost',10,9,{tip:'사라졌다 뒤에서 나타나요'}),
 rhino:F('돌진 코뿔','rhino',240,74,.50,118,42,18,'rhino',6,10,{heavy:1,tip:'피하면 어지러워해요'}),
 rhino2:F('용암 코뿔','rhino2',330,78,.52,122,42,20,'rhino',6,13,{heavy:1,fire:1,tip:'지나간 자리에 불이 나요'}),
 scorp:F('독침 전갈','scorp',210,82,.48,120,36,12,'scorp',9,10,{heavy:1,tip:'꼬리에서 독 방울이 날아와요'}),
 scorp2:F('화염 전갈','scorp2',290,82,.48,120,36,14,'scorp',9,13,{heavy:1,n5:5,fire:1,tip:'불덩이 다섯 개를 던져요'}),
 scorp3:F('얼음 전갈','scorp3',290,86,.48,120,36,12,'scorp',9,13,{heavy:1,ice:1,tip:'얼음을 맞으면 느려져요'}),
 gorilla:F('철권 고릴라','gorilla',350,96,.52,148,42,20,'gorilla',6,14,{heavy:1,tip:'동그라미 밖으로 피하세요'}),
 gorilla2:F('화산 고릴라','gorilla2',440,100,.54,152,42,22,'gorilla',6,18,{heavy:1,ring:1,tip:'땅을 치면 파도가 퍼져요'}),
 gorilla3:F('강철 고릴라','gorilla3',520,110,.54,152,42,22,'gorilla',7,18,{heavy:1,hop:2,tip:'두 번 연속 뛰어올라요'}),
 B1:F('철권왕 콩고','gorilla2',12000,92,.96,275,74,22,'boss',5,60,{boss:1,heavy:1,moves:['jump','pound','summon','jump3'],sum:['sB',8],tip:'1판 두목'}),
 B2:F('돌진왕 라이노','rhino2',20000,86,.92,225,76,24,'boss',5,60,{boss:1,heavy:1,fire:1,moves:['charge','ring','charge3','summon'],sum:['beetle2',4],tip:'2판 두목'}),
 B3:F('독침 여왕 스콜','scorp3',30000,88,.92,235,74,24,'boss',7,60,{boss:1,heavy:1,ice:1,moves:['rain','clawrush','spiral','summon'],sum:['sM3',7],tip:'3판 두목'}),
 B4:F('용광로 전차','tank',42000,64,1.16,280,96,24,'boss',5,60,{boss:1,heavy:1,n5:5,moves:['barrage','charge','sweep','homing','barrage','summon'],sum:['sW',7],tip:'4판 두목'}),
 B5:F('장군 스파이크','boss',60000,104,.47,265,58,28,'boss',4,60,{boss:1,heavy:1,moves:['drill','claw3','slamring','homing','sweep','summon'],sum:['mantis2',2],tip:'5판 두목'})};
// the second wave of machines, built in 3D from parts (kit.js)
Object.assign(FOE,{
 sP:F('꼬마 거미','spider',30,132,.155,44,17,6,'chase',18,1,{sw:1,tip:'여덟 다리로 재빨리 기어와요'}),
 sW:F('꼬마 바퀴','wheel',46,150,.21,56,20,9,'chase',9,2,{sw:1,roll:1,tip:'데굴데굴 굴러와 스쳐 지나가요'}),
 sV:F('꼬마 박쥐','bat',30,142,.19,96,17,7,'chase',9,1,{sw:1,fly:1,low:1,zig:1,tip:'지그재그로 날아와요'}),
 sT:F('꼬마 병사','troop',88,108,.235,80,21,10,'chase',8,3,{sw:1,kind:'spear',tip:'창을 들고 달려와요'}),
 spi:F('왕눈 거미','spider',120,126,.36,92,34,12,'spider',8.5,7,{tip:'펄쩍 뛰어 덮치고 거미줄을 쏴요'}),
 spi2:F('엄마 거미','spider',300,96,.52,130,48,15,'spider',5,13,{heavy:1,split:['sP',5],tip:'쓰러지면 새끼 거미가 쏟아져요'}),
 bat:F('급습 박쥐','bat',96,150,.42,176,28,14,'bat',9,7,{fly:1,tip:'빨간 줄을 따라 쏜살같이 덮쳐요'}),
 bat2:F('음파 박쥐','bat',130,128,.44,180,28,12,'sonic',9,9,{fly:1,tip:'동그란 음파는 대시로 뚫어요'}),
 wrm:F('땅굴 지네','worm',240,0,.38,160,36,16,'worm',6,13,{heavy:1,tip:'땅속으로 숨었다가 발밑에서 솟아나요'}),
 whl:F('가시 바퀴','wheel',190,120,.44,118,40,16,'wheel',9,11,{heavy:1,tip:'벽에 튕기며 굴러다녀요. 멈추면 공격!'}),
 tnk:F('포격 전차','tank',340,58,.56,138,50,16,'tank',6,15,{heavy:1,n5:3,tip:'동그라미가 보이면 바로 피하세요'}),
 tro:F('창 병사','troop',150,132,.40,134,28,14,'lancer',5.8,8,{kind:'spear',tip:'창을 겨누면 옆으로 비켜요'}),
 tro2:F('방패 병사','troop',190,104,.42,140,32,13,'guard',4.4,11,{kind:'shield',shp:.55,tip:'방패는 치명타나 필살기로 부숴요'}),
 tro3:F('로켓 병사','troop',130,104,.40,134,28,14,'rocket',4.6,10,{kind:'gun',tip:'무릎을 꿇으면 로켓이 날아와요'}),
 tro4:F('깃발 대장','troop',260,100,.46,154,34,14,'flag',3.8,16,{heavy:1,kind:'flag',tip:'주변 적을 강하게 해요. 먼저 쓰러뜨려요'})});
Object.assign(FOE,{
 B6:F('모래 폭군 왕지네','worm',46000,0,.80,330,72,25,'boss',6,60,{boss:1,heavy:1,moves:['burrow','spit','bite','burrow3','rain','summon'],sum:['sP',9],tip:'7판 두목'}),
 B7:F('유령 검객','mantis',62000,120,1.35,390,64,27,'boss',7,60,{boss:1,heavy:1,moves:['clawrush','homing','sweep','clawrush','summon'],sum:['mantis3',3],tip:'9판 두목'}),
 B8:F('용암왕 콩고','gorilla',54000,98,1.04,298,80,27,'boss',5,60,{boss:1,heavy:1,fire:1,moves:['jump3','ring','rain','pound','summon'],sum:['beetle2',5],tip:'8판 두목'}),
 B9:F('천둥 박쥐 대왕','bat',40000,118,1.02,340,64,25,'boss',9,60,{boss:1,heavy:1,fly:1,moves:['swoop3','sonic','spiral','homing','swoop3','summon'],sum:['sV',10],tip:'6판 두목'}),
 B10:F('메탈곤 황제','boss',82000,112,.56,318,66,30,'boss',4,60,{boss:1,heavy:1,cyc:1,moves:['drill','slamring','claw3','spiral','homing','sweep','rain','summon'],sum:['mantis2',3],tip:'10판 두목. 속성이 계속 바뀌어요'})});
FOE.B5.hp=22000;FOE.B2.hp=17000;FOE.B4.hp=28000;FOE.B3.hp=34000;FOE.B1.tip='1판 두목';FOE.B2.tip='2판 두목';FOE.B5.tip='3판 두목';FOE.B4.tip='4판 두목';FOE.B3.tip='5판 두목';
// bosses of space and of the metalgon star
const BB=(n,spr,hp,spd,s,h,r,dmg,mv,moves,sum,o={})=>F(n,spr,hp,spd,s,h,r,dmg,'boss',mv,60,{boss:1,heavy:1,moves,sum,...o});
Object.assign(FOE,{
 B11:BB('달토끼 콩고','gorilla3',195000,96,1.0,288,76,26,5,['jump3','slamring','rain','jump3','summon'],['sB3',9]),
 B12:BB('정거장 왕눈이','drone3',195000,96,1.05,360,66,26,3,['beams','spiral','homing','sweep','beams','summon'],['sD',9],{fly:1}),
 B13:BB('소행성 바퀴왕','wheel',214000,110,1.0,270,78,28,8,['roll','ring','roll','barrage','summon'],['sW',7]),
 B14:BB('꼬리별 여왕','scorp3',231000,92,.98,250,78,27,7,['rain','spiral','clawrush','webs','summon'],['sS',5],{ice:1}),
 B15:BB('쌍둥이 전차','tank',260000,62,1.12,272,92,27,5,['barrage','charge','homing','sweep','summon'],['sT',4],{n5:5}),
 B16:BB('고리의 태풍 박쥐','bat',266000,126,1.08,360,68,28,9,['swoop3','sonic','swoop3','spiral','homing','summon'],['sV',10],{fly:1}),
 B17:BB('성운 거미 여왕','spider',279000,100,1.02,250,86,28,6,['pounce3','webs','spiral','pounce3','summon'],['sP',11]),
 B18:BB('고물 먹는 지네','worm',286000,0,.86,350,76,29,6,['burrow3','spit','rockets','bite','burrow3','summon'],['sW',6]),
 B19:BB('그림자 검객','mantis3',301000,126,1.42,410,66,29,7,['clawrush','homing','sweep','clawrush','spiral','summon'],['sM3',8]),
 B20:BB('문지기 장군 다크','boss',344000,112,.52,295,62,31,4,['drill','claw3','slamring','beams','homing','drill','summon'],['tro2',2]),
 B21:BB('정글 뿔대왕','rhino3',325000,96,1.0,246,80,30,5,['charge3','ring','rain','charge3','summon'],['sM',9]),
 B22:BB('늪의 거미 자매','spider',377000,104,.92,226,78,29,6,['webs','pounce3','spit','pounce3','summon'],['sP',8]),
 B23:BB('수정 주먹 콩고','gorilla3',357000,104,1.08,308,82,31,5,['pound','jump3','slamring','rain','summon'],['sS',7],{ice:1}),
 B24:BB('톱니 대왕','wheel',370000,118,1.1,296,84,31,8,['roll','barrage','roll','ring','homing','summon'],['sW',9]),
 B25:BB('창 부대 대장','troop',383000,120,.98,330,64,31,4.4,['thrust3','pounce3','rockets','thrust3','summon'],['sT',8],{kind:'spear'}),
 B26:BB('마그마 대전갈','scorp2',403000,98,1.04,264,82,32,7,['clawrush','rain','spiral','clawrush','ring','summon'],['sS',8],{fire:1}),
 B27:BB('얼음 감옥장','tank',422000,70,1.24,300,100,32,5,['sweep','barrage','beams','charge','homing','summon'],['sT',7],{n5:6}),
 B28:BB('쌍둥이 검객','mantis2',468000,130,1.30,376,62,31,7,['clawrush','sweep','clawrush','homing','summon'],['sM3',6]),
 B29:BB('황제의 근위대장','troop',448000,118,1.08,364,70,33,4.4,['thrust3','slamring','rockets','pounce3','beams','summon'],['tro2',3],{kind:'shield',shp:.12}),
 B30:BB('메탈곤 대황제','boss',559000,118,.66,372,74,34,4,['drill','beams','slamring','claw3','spiral','homing','sweep','rain','summon'],['mantis2',3],{cyc:1})});
// the machine that keeps people asleep; it stands still and calls for help
FOE.twr=F('온기 탑','tower',560,0,.34,168,48,11,'twr',0,12,{heavy:1,twr:1,hid:1});
export const sprOf=k=>FOE[k].spr;
// pools: [from (0..1), swarm kinds], specials: [from, kinds], elites: kinds at 25/50/75%
const SW=[
 [[0,['sB']],[.12,['sB','sP']],[.35,['sP','sD','sB3']],[.6,['sW','sP','sB3']],[.8,['sW','sD','sM']]],
 [[0,['sB','sW']],[.2,['sW','sB3','sD']],[.5,['sW','sM','sV']],[.78,['sM3','sS','sW']]],
 [[0,['sB3','sP']],[.18,['sT','sD','sP']],[.45,['sT','sM3','sV']],[.72,['sS','sT','sR']]],
 [[0,['sW','sB3','sD']],[.2,['sS','sW','sT']],[.45,['sR','sW','sM3']],[.7,['sG','sT','sW']]],
 [[0,['sP','sD','sB3']],[.15,['sM3','sP','sV']],[.4,['sR','sM3','sP']],[.65,['sG','sR','sV','sS']]],
 [[0,['sV','sB3']],[.18,['sV','sD','sM3']],[.45,['sV','sT','sW']],[.72,['sR','sV','sT']]],
 [[0,['sP','sM']],[.2,['sS','sP','sW']],[.45,['sR','sS','sP']],[.7,['sG','sS','sT']]],
 [[0,['sW','sM3','sB3']],[.15,['sT','sW','sS']],[.4,['sR','sT','sV']],[.65,['sG','sR','sT','sW']]],
 [[0,['sT','sV','sB3']],[.15,['sT','sW','sP']],[.4,['sR','sT','sM3']],[.65,['sG','sT','sR','sV']]],
 [[0,['sV','sT','sP']],[.15,['sW','sM3','sT']],[.4,['sR','sT','sV','sP']],[.65,['sG','sR','sT','sW']]]];
export const STAGES=[
 {id:1,n:'습격받은 도심',sub:'저녁 도시',th:'city',el:['fire'],pw:1.1,boss:'B1',dur:300,sw:SW[0],sp:[[.06,['drone']],[.22,['spi','drone','beetle2']],[.5,['spi','mantis','bat','beetle2']],[.78,['gorilla','whl','spi']]],el3:['spi','whl','gorilla'],
  story:[['jun','외계 로봇 메탈곤이 도시에 나타났다! 불 로봇이니까 번개가 잘 통해!'],['police','알겠다, 대장! 번개 검으로 베어 주지.']],mid:[['B1','크하하! 이 도시는 이제 우리 것이다!'],['@','그렇게는 안 된다!']],end:[['jun','잘했어, 폴리스! 그런데 고속도로에도 메탈곤이 나타났대. 가자!']]},
 {id:2,n:'번개 고속도로',sub:'한밤의 추격전',th:'road',el:['bolt'],pw:1.5,boss:'B2',dur:300,sw:SW[1],sp:[[.05,['beetle3','drone']],[.22,['whl','drone2','bat']],[.5,['rhino','whl','mantis']],[.78,['mantis2','rhino2','bat']]],el3:['whl','rhino','rhino2'],
  story:[['jun','고속도로가 막혔어! 빨간 줄이 보이면 옆으로 피해야 해.'],['police','달리기라면 자신 있지. 출동한다!']],mid:[['B2','비켜라! 내 뿔에 날아가고 싶으냐!'],['jun','돌진을 피한 다음에 공격해!']],end:[['jun','길을 뚫었어! 항구에서 불도저 로봇이 혼자 싸우고 있대.']]},
 {id:3,n:'불길 속의 항구',sub:'도저 콩을 구하라',th:'port',el:['fire'],pw:1.65,boss:'B7',dur:300,sw:SW[2],sp:[[.05,['tro','drone']],[.25,['tro','wrm','tro3']],[.5,['tro2','mantis3','wrm']],[.76,['tro2','scorp2','tro3','drone3']]],el3:['tro2','wrm','scorp2'],join:'dozer',
  story:[['jun','항구가 불길에 휩싸였어! 불에는 폴리스의 번개가 딱이야.'],['police','번개 검으로 불길을 가르겠다!']],mid:[['B7','내 칼이 보이느냐?'],['@','보이지 않아도 벤다!']],end:[['dozer','고맙다! 나 도저 콩도 함께 싸우겠다. 우오오!'],['jun','힘이 엄청난 친구가 생겼어! 합체할 때는 기가 포크도 달려와 준대.']]},
 {id:4,n:'폭주한 발전소',sub:'적의 로봇 공장',th:'plant',el:['bolt'],pw:1.75,boss:'B4',dur:330,sw:SW[3],sp:[[.05,['scorp2','whl']],[.22,['tnk','beetle2','tro3']],[.5,['rhino2','tnk','tro2']],[.75,['gorilla2','tnk','tro4']]],el3:['tnk','rhino2','gorilla2'],
  story:[['jun','발전소가 번개를 마구 쏘고 있어! 바위 로봇 도저 콩이 딱이야!'],['dozer','우오오! 몽땅 밀어 버리겠다!']],mid:[['B4','침입자 발견. 모두 태워 버린다.'],['@','눈이 크니 맞히기도 쉽겠군!']],end:[['jun','발전소를 멈췄어! 그런데 산이 통째로 얼어붙고 있대.']]},
 {id:5,n:'얼어붙은 산',sub:'눈보라를 뚫어라',th:'snow',el:['ice'],pw:1.9,boss:'B3',dur:330,sw:SW[4],sp:[[.03,['scorp3','spi']],[.22,['spi','mantis3','bat2']],[.48,['spi2','gorilla','drone3']],[.75,['gorilla3','spi2','mantis2']]],el3:['spi2','rhino','gorilla3'],
  story:[['jun','얼음에는 불이야! 화염 방사 같은 불 스킬을 골라 봐. 1.5배나 아파!'],['@','눈보라쯤은 문제없다!']],mid:[['B3','꽁꽁 얼려 주마. 꼼짝 마라!'],['@','네 얼음은 통하지 않는다!']],end:[['jun','해냈어! 저기 구름 위에 번개탑이 보여!']]},
 {id:6,n:'구름 위 번개탑',sub:'천둥 속으로',th:'storm',el:['bolt'],pw:2.05,boss:'B9',dur:360,sw:SW[5],sp:[[.03,['bat','drone2']],[.22,['bat2','mantis2','bat']],[.48,['tro4','bat2','drone3']],[.75,['gorilla3','bat2','tnk']]],el3:['bat2','tro4','gorilla3'],join:'fork',
  story:[['jun','번개탑이야! 바위 로봇이라면 번개를 맞아도 끄떡없어.'],['@','탑을 무너뜨리러 가자!']],mid:[['B9','찌릿찌릿하게 해 주마!'],['jun','빨간 줄이 보이면 옆으로 피해!']],end:[['fork','번개탑에 갇혀 있었는데, 고맙다! 이제 내 삽 맛을 보여 주지.'],['jun','굴착기 로봇 기가 포크가 우리 편이 됐어! 불을 쓰는 로봇이야.']]},
 {id:7,n:'모래 폭풍 사막',sub:'땅속의 적',th:'desert',el:['ice','fire'],bel:'ice',pw:2.2,boss:'B6',dur:360,sw:SW[6],sp:[[.03,['scorp','wrm']],[.22,['wrm','rhino','spi2']],[.48,['wrm','gorilla','whl']],[.75,['gorilla2','wrm','tro4']]],el3:['wrm','spi2','gorilla2'],
  story:[['jun','사막은 낮엔 불, 밤엔 얼음이야! 땅속의 지네 두목은 얼음이고. 불 로봇이 좋겠어!'],['@','사막을 되찾자!']],mid:[['B6','모래 속에 묻어 주마!'],['@','묻히는 건 너다!']],end:[['jun','사막을 되찾았어! 화산섬에서 연기가 올라와.']]},
 {id:8,n:'불타는 화산섬',sub:'용암을 건너서',th:'volcano',el:['fire'],pw:2.4,boss:'B8',dur:390,sw:SW[7],sp:[[.03,['scorp2','beetle2','whl']],[.2,['tnk','drone2','tro3']],[.45,['gorilla2','tnk','spi2']],[.7,['gorilla2','rhino2','tro4','tnk']]],el3:['tnk','gorilla2','spi2'],
  story:[['jun','용암 로봇이 우글우글해! 불에 강한 건 번개야. 폴리스, 부탁해!'],['@','용암도 식혀 버리겠다!']],mid:[['B8','내 용암 주먹 맛을 봐라!'],['@','뜨거운 건 질색이다!']],end:[['jun','화산이 잠잠해졌어! 이제 메탈곤 요새로 가자.']]},
 {id:9,n:'메탈곤 요새',sub:'장군과의 대결',th:'alien',el:['ice','rock'],bel:'ice',pw:2.5,boss:'B5',dur:420,sw:SW[8],sp:[[.03,['tro','tro3']],[.18,['tro2','bat2','tro4']],[.42,['gorilla3','tro2','tnk','drone3']],[.68,['gorilla3','mantis2','tro4','wrm']]],el3:['tro4','mantis2','gorilla2'],join:'spike',
  story:[['jun','요새에 얼음과 바위가 섞여 있어. 장군 스파이크는 얼음이니까 불이 최고야!'],['@','어떤 적이든 상대해 주지!']],mid:[['B5','용케 여기까지 왔구나, 꼬마 대장!'],['@','장군 스파이크! 승부다!']],end:[['B5','내가 졌다... 너희가 진짜 강하구나. 나도 지구를 지키겠다.'],['jun','얼음 로봇 스파이크가 우리 편이 됐어! 이제 모선만 남았어.']]},
 {id:10,n:'메탈곤 모선',sub:'지구의 운명을 건 결전',th:'core',el:['bolt','ice','fire','rock'],pw:2.6,boss:'B10',dur:480,sw:SW[9],sp:[[.02,['tro2','bat2']],[.16,['wrm','tnk','spi2']],[.38,['gorilla3','rhino2','tro4','bat2']],[.64,['gorilla3','gorilla2','tnk','tro2','spi2']]],el3:['tnk','gorilla3','spi2'],
  story:[['jun','마지막 싸움이야! 황제는 속성을 계속 바꿔. 합체 로봇이 열쇠야!'],['@','지구 방위대, 모두 출동!']],mid:[['B10','작은 별의 꼬마가 감히! 우주는 나의 것이다!'],['jun','지구는 우리가 지킨다! 총공격!']],end:[['B10','이럴 수가... 하지만 우주에는 내 부하가 가득하다!'],['jun','황제가 우주로 도망쳤어! 쫓아가자, 지구 방위대!']]},
 {id:11,n:'달 기지',sub:'둥실둥실 달 위에서',th:'moon',el:['rock'],pw:2.9,boss:'B11',dur:330,sw:[[0, ['sB', 'sP']], [0.15, ['sP', 'sR', 'sB']], [0.38, ['sG', 'sR', 'sP']], [0.62, ['sS', 'sG', 'sR']], [0.82, ['sW', 'sS', 'sG']]],sp:[[0.03, ['drone', 'spi']], [0.18, ['spi', 'whl', 'gorilla']], [0.42, ['gorilla', 'rhino2', 'gorilla3']], [0.68, ['gorilla3', 'tnk', 'wrm', 'rhino2']]],el3:['whl', 'gorilla', 'rhino2'],
  story:[['jun', '여긴 달이야! 바위 로봇이 가득해. 얼음으로 쪼개 버리자!'], ['@', '달까지 왔으니 끝까지 간다!']],mid:[['B11', '달은 내 놀이터다! 쿵쿵!'], ['@', '남의 별에서 뛰지 마라!']],end:[['jun', '달을 되찾았어! 우주 정거장에서 구조 신호가 왔어.']]},
 {id:12,n:'우주 정거장',sub:'갇힌 조종사를 구하라',th:'station',el:['bolt'],pw:3.13,boss:'B12',dur:330,sw:[[0, ['sD', 'sB3']], [0.15, ['sB3', 'sV', 'sD']], [0.38, ['sT', 'sV', 'sB3']], [0.62, ['sW', 'sT', 'sV']], [0.82, ['sM3', 'sW', 'sT']]],sp:[[0.03, ['drone2', 'bat']], [0.18, ['bat', 'bat2', 'drone3']], [0.42, ['drone3', 'tro3', 'mantis2']], [0.68, ['mantis2', 'gorilla3', 'tnk', 'tro3']]],el3:['bat2', 'drone3', 'mantis2'],join:'jet',
  story:[['jun', '정거장에 전투기 로봇이 갇혀 있어. 번개 적이니까 바위가 좋아!'], ['@', '기다려라, 금방 간다!']],mid:[['B12', '눈, 눈, 모두 내 눈 안에 있다!'], ['jun', '빨간 선이 보이면 옆으로!']],end:[['jet', '구해 줘서 고맙다. 나는 제트 윙! 하늘은 내게 맡겨.'], ['jun', '총을 쏘는 로봇이야! 친구인 메가 탱크는 합체할 때 달려온대.']]},
 {id:13,n:'소행성 지대',sub:'굴러오는 돌덩이',th:'asteroid',el:['dark'],pw:3.37,boss:'B13',dur:330,sw:[[0, ['sP', 'sW']], [0.15, ['sW', 'sD', 'sP']], [0.38, ['sM3', 'sD', 'sW']], [0.62, ['sT', 'sM3', 'sD']], [0.82, ['sG', 'sT', 'sM3']]],sp:[[0.03, ['spi', 'whl']], [0.18, ['whl', 'beetle3', 'spi2']], [0.42, ['spi2', 'wrm', 'rhino2']], [0.68, ['rhino2', 'gorilla3', 'tro4', 'wrm']]],el3:['whl', 'spi2', 'rhino2'],
  story:[['jun', '어둠 로봇이 나타났어! 어둠에는 빛, 제트 윙이 최고야.'], ['@', '어둠을 몰아내자!']],mid:[['B13', '데굴데굴! 모두 깔아뭉개 주마!'], ['jun', '벽에 부딪힌 다음이 기회야!']],end:[['jun', '소행성 사이를 빠져나왔어. 저기 꼬리별이 보여!']]},
 {id:14,n:'꼬리별 위에서',sub:'얼음 꼬리를 따라',th:'comet',el:['ice'],pw:3.6,boss:'B14',dur:360,sw:[[0, ['sB3', 'sD']], [0.15, ['sD', 'sP', 'sB3']], [0.38, ['sM3', 'sP', 'sD']], [0.62, ['sS', 'sM3', 'sP']], [0.82, ['sR', 'sS', 'sM3']]],sp:[[0.03, ['scorp3', 'spi']], [0.18, ['spi', 'mantis3', 'bat2']], [0.42, ['bat2', 'gorilla', 'spi2']], [0.68, ['spi2', 'gorilla3', 'mantis2', 'gorilla']]],el3:['scorp3', 'spi2', 'gorilla3'],
  story:[['jun', '혜성은 커다란 얼음덩어리래. 불로 녹여 버리자!'], ['@', '미끄러지지 않게 조심하자!']],mid:[['B14', '여왕의 얼음 궁전에 온 것을 후회하게 해 주마.'], ['@', '궁전째로 부숴 주지!']],end:[['jun', '꼬리별을 지나면 붉은 별, 화성이야!']]},
 {id:15,n:'붉은 화성',sub:'쌍둥이 전차를 막아라',th:'mars',el:['fire'],bel:'fire',twin:'rock',pw:3.84,boss:'B15',dur:360,sw:[[0, ['sW', 'sB3']], [0.15, ['sB3', 'sT', 'sW']], [0.38, ['sS', 'sT', 'sB3']], [0.62, ['sR', 'sS', 'sT']], [0.82, ['sG', 'sR', 'sS']]],sp:[[0.03, ['beetle2', 'scorp2']], [0.18, ['scorp2', 'tnk', 'tro3']], [0.42, ['tro3', 'rhino2', 'gorilla2']], [0.68, ['gorilla2', 'tnk', 'tro4', 'rhino2']]],el3:['tnk', 'rhino2', 'gorilla2'],join:'panzer',
  story:[['jun', '화성은 불 로봇이 차지했어. 번개가 필요해! 두목이 둘이래!'], ['@', '둘이든 셋이든 상대해 주지!']],mid:[['B15', '우리는 쌍둥이 전차! 하나를 부숴도 하나가 남는다!'], ['jun', '하나씩 차례로 쓰러뜨리자!']],end:[['panzer', '나는 메가 탱크. 녀석들에게 붙잡혀 있었다. 이제 내 차례다!'], ['jun', '바주카포 로봇이다! 이제 여섯 대가 모두 모였어!']]},
 {id:16,n:'토성 고리',sub:'바람을 가르며',th:'ring',el:['wind'],pw:4.07,boss:'B16',dur:360,sw:[[0, ['sV', 'sB3']], [0.15, ['sB3', 'sD', 'sV']], [0.38, ['sM', 'sD', 'sB3']], [0.62, ['sT', 'sM', 'sD']], [0.82, ['sR', 'sT', 'sM']]],sp:[[0.03, ['bat', 'drone2']], [0.18, ['drone2', 'bat2', 'mantis2']], [0.42, ['mantis2', 'bat2', 'tro4']], [0.68, ['tro4', 'gorilla3', 'tnk', 'bat2']]],el3:['bat2', 'mantis2', 'tro4'],
  story:[['jun', '고리 위에는 바람이 쌩쌩 불어. 무거운 강철, 메가 탱크가 딱이야!'], ['@', '바람에 날아갈 것 같으냐!']],mid:[['B16', '태풍을 맛보여 주마!'], ['@', '꿈쩍도 하지 않는다!']],end:[['jun', '고리를 빠져나왔어. 예쁜 구름이 보이는데... 이상해.']]},
 {id:17,n:'보랏빛 성운',sub:'거미줄 구름',th:'nebula',el:['dark'],pw:4.31,boss:'B17',dur:360,sw:[[0, ['sP', 'sD']], [0.15, ['sD', 'sM3', 'sP']], [0.38, ['sV', 'sM3', 'sD']], [0.62, ['sS', 'sV', 'sM3']], [0.82, ['sG', 'sS', 'sV']]],sp:[[0.03, ['spi', 'spi']], [0.18, ['spi', 'mantis3', 'spi2']], [0.42, ['spi2', 'bat2', 'wrm']], [0.68, ['wrm', 'gorilla3', 'spi2', 'bat2']]],el3:['spi2', 'mantis3', 'spi2'],
  story:[['jun', '구름이 전부 거미줄이야! 어둠 로봇이니까 빛으로 비추자.'], ['@', '거미줄에 걸리지 않게 조심!']],mid:[['B17', '내 그물에 잘 왔다, 꼬마 손님들.'], ['@', '손님 대접이 나쁘군!']],end:[['jun', '성운을 지났어! 앞에 버려진 우주선이 잔뜩 있어.']]},
 {id:18,n:'우주 고물상',sub:'버려진 우주선 더미',th:'junk',el:['rock', 'bolt'],bel:'bolt',pw:4.54,boss:'B18',dur:390,sw:[[0, ['sW', 'sT']], [0.15, ['sT', 'sB3', 'sW']], [0.38, ['sR', 'sB3', 'sT']], [0.62, ['sG', 'sR', 'sB3']], [0.82, ['sS', 'sG', 'sR']]],sp:[[0.03, ['whl', 'tro']], [0.18, ['tro', 'wrm', 'tro2']], [0.42, ['tro2', 'tnk', 'rhino']], [0.68, ['rhino', 'gorilla2', 'tro4', 'tnk']]],el3:['wrm', 'tro2', 'gorilla2'],
  story:[['jun', '고물 속에 바위와 번개 로봇이 숨어 있어. 두목은 번개야!'], ['@', '고물은 고물답게 치워 주지!']],mid:[['B18', '고물 속이 내 집이다. 나가라!'], ['@', '집을 잘못 골랐군!']],end:[['jun', '길을 찾았어! 그런데 앞이 온통 깜깜해.']]},
 {id:19,n:'검은 회오리',sub:'빛이 없는 곳',th:'blackhole',el:['wind', 'dark'],bel:'wind',pw:4.78,boss:'B19',dur:390,sw:[[0, ['sV', 'sM3']], [0.15, ['sM3', 'sD', 'sV']], [0.38, ['sT', 'sD', 'sM3']], [0.62, ['sR', 'sT', 'sD']], [0.82, ['sG', 'sR', 'sT']]],sp:[[0.03, ['bat2', 'mantis3']], [0.18, ['mantis3', 'drone3', 'mantis2']], [0.42, ['mantis2', 'tro3', 'spi2']], [0.68, ['spi2', 'gorilla3', 'tro4', 'tro3']]],el3:['mantis2', 'tro4', 'gorilla3'],
  story:[['jun', '바람과 어둠이 섞여 있어! 두목은 바람이야. 잘 생각해서 골라!'], ['@', '빨려 들어가기 전에 끝내자!']],mid:[['B19', '그림자를 벨 수 있겠느냐?'], ['@', '그림자째 날려 주마!']],end:[['jun', '회오리를 통과했어! 저기 별의 문이 보여!']]},
 {id:20,n:'별의 문',sub:'문지기 장군',th:'gate',el:['dark', 'bolt'],bel:'dark',pw:5.01,boss:'B20',dur:420,sw:[[0, ['sT', 'sV']], [0.15, ['sV', 'sW', 'sT']], [0.38, ['sM3', 'sW', 'sV']], [0.62, ['sR', 'sM3', 'sW']], [0.82, ['sG', 'sR', 'sM3']]],sp:[[0.03, ['tro', 'tro3']], [0.18, ['tro3', 'bat2', 'tro2']], [0.42, ['tro2', 'tnk', 'mantis2']], [0.68, ['mantis2', 'gorilla3', 'rhino2', 'tnk']]],el3:['tro4', 'gorilla3', 'mantis2'],
  story:[['jun', '저 문을 지나면 메탈곤 별이야. 문지기는 어둠의 장군이래!'], ['@', '지구 방위대, 문을 연다!']],mid:[['B20', '스파이크를 꺾었다고 들었다. 나는 그보다 열 배는 강하다!'], ['@', '말은 싸움이 끝난 뒤에 해라!']],end:[['B20', '문이... 열리고 말았군...'], ['jun', '문이 열렸어! 드디어 메탈곤 별이다!']]},
 {id:21,n:'강철 정글',sub:'쇠로 된 나무숲',th:'jungle',el:['wind'],pw:5.25,boss:'B21',dur:360,sw:[[0, ['sP', 'sM']], [0.15, ['sM', 'sV', 'sP']], [0.38, ['sM3', 'sV', 'sM']], [0.62, ['sR', 'sM3', 'sV']], [0.82, ['sG', 'sR', 'sM3']]],sp:[[0.03, ['spi', 'mantis']], [0.18, ['mantis', 'rhino', 'bat2']], [0.42, ['bat2', 'spi2', 'rhino2']], [0.68, ['rhino2', 'gorilla3', 'tro4', 'spi2']]],el3:['rhino', 'spi2', 'rhino2'],
  story:[['jun', '나무도 풀도 전부 쇠야! 바람 로봇이 숨어 있으니 강철로 밀어붙이자.'], ['@', '숲을 뚫고 나간다!']],mid:[['B21', '숲의 왕 앞에서 무릎을 꿇어라!'], ['jun', '돌진이 끝나면 어지러워해!']],end:[['jun', '정글을 지났어. 으, 앞은 끈적끈적한 늪이야.']]},
 {id:22,n:'독 안개 늪',sub:'거미 자매의 집',th:'swamp',el:['dark'],bel:'dark',twin:'wind',pw:5.48,boss:'B22',dur:360,sw:[[0, ['sP', 'sP']], [0.15, ['sP', 'sS', 'sP']], [0.38, ['sM3', 'sS', 'sP']], [0.62, ['sV', 'sM3', 'sS']], [0.82, ['sG', 'sV', 'sM3']]],sp:[[0.03, ['spi', 'scorp']], [0.18, ['scorp', 'spi2', 'scorp2']], [0.42, ['scorp2', 'bat2', 'spi2']], [0.68, ['spi2', 'wrm', 'gorilla2', 'bat2']]],el3:['spi2', 'scorp2', 'spi2'],
  story:[['jun', '늪 속은 어둠 로봇 소굴이야. 빛으로 비춰 줘! 두목은 거미 자매야.'], ['@', '자매 싸움에 끼어들게 됐군!']],mid:[['B22', '언니, 저 로봇 맛있겠다! 그래, 사이좋게 나누자.'], ['@', '사이좋게 날려 주마!']],end:[['jun', '늪을 건넜어! 저기 동굴이 반짝반짝 빛나.']]},
 {id:23,n:'수정 동굴',sub:'얼음처럼 차가운 빛',th:'crystal',el:['ice'],pw:5.72,boss:'B23',dur:360,sw:[[0, ['sB3', 'sW']], [0.15, ['sW', 'sS', 'sB3']], [0.38, ['sR', 'sS', 'sW']], [0.62, ['sD', 'sR', 'sS']], [0.82, ['sG', 'sD', 'sR']]],sp:[[0.03, ['scorp3', 'whl']], [0.18, ['whl', 'gorilla', 'scorp3']], [0.42, ['scorp3', 'gorilla3', 'mantis3']], [0.68, ['mantis3', 'gorilla3', 'tnk', 'gorilla3']]],el3:['gorilla', 'scorp3', 'gorilla3'],
  story:[['jun', '수정이 전부 얼음이야. 불로 녹이자!'], ['@', '반짝이는 건 좋지만 갈 길이 바쁘다!']],mid:[['B23', '수정 주먹은 절대 깨지지 않는다!'], ['@', '깨질 때까지 때리면 된다!']],end:[['jun', '동굴을 나왔더니 톱니 소리가 들려.']]},
 {id:24,n:'톱니 공장',sub:'쉬지 않는 기계',th:'gearworks',el:['bolt'],pw:5.96,boss:'B24',dur:390,sw:[[0, ['sW', 'sW']], [0.15, ['sW', 'sB3', 'sW']], [0.38, ['sT', 'sB3', 'sW']], [0.62, ['sG', 'sT', 'sB3']], [0.82, ['sR', 'sG', 'sT']]],sp:[[0.03, ['whl', 'whl']], [0.18, ['whl', 'tro3', 'whl']], [0.42, ['whl', 'tnk', 'tro2']], [0.68, ['tro2', 'rhino2', 'tnk', 'tnk']]],el3:['whl', 'tnk', 'rhino2'],
  story:[['jun', '메탈곤을 만드는 공장이야! 번개로 움직이니까 바위로 멈추자.'], ['@', '공장 문을 닫아 주지!']],mid:[['B24', '빙글빙글, 납작하게 눌러 주마!'], ['@', '멈추는 순간이 네 마지막이다!']],end:[['jun', '공장이 멈췄어! 이제 새 로봇은 못 만들 거야.']]},
 {id:25,n:'바람 협곡',sub:'창 부대의 매복',th:'canyon',el:['rock', 'wind'],bel:'rock',pw:6.19,boss:'B25',dur:390,sw:[[0, ['sT', 'sT']], [0.15, ['sT', 'sV', 'sT']], [0.38, ['sM3', 'sV', 'sT']], [0.62, ['sR', 'sM3', 'sV']], [0.82, ['sG', 'sR', 'sM3']]],sp:[[0.03, ['tro', 'tro3']], [0.18, ['tro3', 'bat2', 'tro2']], [0.42, ['tro2', 'tro4', 'mantis2']], [0.68, ['mantis2', 'tro2', 'gorilla3', 'tro4']]],el3:['tro2', 'tro4', 'mantis2'],
  story:[['jun', '창 부대가 숨어 있어! 바위와 바람이 섞였는데 대장은 바위야.'], ['@', '숨어 봐야 다 보인다!']],mid:[['B25', '창 부대, 돌격! 한 발도 물러서지 마라!'], ['@', '물러설 곳도 없을 거다!']],end:[['jun', '협곡을 지났어. 앞이 온통 시뻘개!']]},
 {id:26,n:'마그마 호수',sub:'펄펄 끓는 별의 배꼽',th:'magma',el:['fire'],pw:6.42,boss:'B26',dur:390,sw:[[0, ['sW', 'sS']], [0.15, ['sS', 'sB3', 'sW']], [0.38, ['sR', 'sB3', 'sS']], [0.62, ['sG', 'sR', 'sB3']], [0.82, ['sT', 'sG', 'sR']]],sp:[[0.03, ['scorp2', 'beetle2']], [0.18, ['beetle2', 'rhino2', 'tnk']], [0.42, ['tnk', 'scorp2', 'gorilla2']], [0.68, ['gorilla2', 'gorilla2', 'tro4', 'scorp2']]],el3:['scorp2', 'gorilla2', 'tnk'],
  story:[['jun', '별 한가운데가 끓고 있어! 불에는 번개! 폴리스, 부탁해!'], ['@', '단숨에 뚫고 가자!']],mid:[['B26', '꼬리로 한 번, 집게로 두 번! 견딜 수 있겠느냐?'], ['@', '한 번도 안 맞으면 된다!']],end:[['jun', '마그마를 건넜어. 저 얼음 탑은 감옥인가 봐!']]},
 {id:27,n:'얼음 감옥',sub:'갇힌 친구들을 풀어라',th:'prison',el:['ice', 'dark'],bel:'ice',pw:6.66,boss:'B27',dur:390,sw:[[0, ['sT', 'sD']], [0.15, ['sD', 'sM3', 'sT']], [0.38, ['sS', 'sM3', 'sD']], [0.62, ['sG', 'sS', 'sM3']], [0.82, ['sR', 'sG', 'sS']]],sp:[[0.03, ['tro2', 'drone3']], [0.18, ['drone3', 'scorp3', 'tro2']], [0.42, ['tro2', 'bat2', 'gorilla3']], [0.68, ['gorilla3', 'tnk', 'tro4', 'bat2']]],el3:['tro2', 'scorp3', 'gorilla3'],
  story:[['jun', '다른 별 친구들이 갇혀 있어! 간수는 얼음 로봇이야.'], ['@', '감옥 문을 부수러 가자!']],mid:[['B27', '탈옥은 없다. 너희도 여기 갇혀라.'], ['@', '갇히는 건 네 쪽이다!']],end:[['jun', '모두 풀려났어! 별나라 친구들이 길을 알려 줬어.']]},
 {id:28,n:'잠들지 않는 도시',sub:'쌍둥이 검객',th:'nightcity',el:['dark'],bel:'dark',twin:'fire',pw:6.89,boss:'B28',dur:420,sw:[[0, ['sM3', 'sD']], [0.15, ['sD', 'sT', 'sM3']], [0.38, ['sV', 'sT', 'sD']], [0.62, ['sG', 'sV', 'sT']], [0.82, ['sR', 'sG', 'sV']]],sp:[[0.03, ['mantis2', 'drone3']], [0.18, ['drone3', 'mantis3', 'bat2']], [0.42, ['bat2', 'mantis2', 'tro3']], [0.68, ['tro3', 'gorilla3', 'mantis2', 'mantis2']]],el3:['mantis2', 'mantis3', 'mantis2'],
  story:[['jun', '황제의 도시야. 어둠 속에 쌍둥이 검객이 숨어 있대.'], ['@', '불을 환하게 켜 주지!']],mid:[['B28', '하나를 보면, 하나는 네 뒤에 있다.'], ['jun', '둘이 같이 달려들 때 대시로 빠져나와!']],end:[['jun', '도시를 지났어! 저기 황제의 성이 보여!']]},
 {id:29,n:'황제의 성',sub:'마지막 문지기',th:'castle',el:['fire', 'wind'],bel:'fire',pw:7.13,boss:'B29',dur:420,sw:[[0, ['sT', 'sS']], [0.15, ['sS', 'sW', 'sT']], [0.38, ['sV', 'sW', 'sS']], [0.62, ['sG', 'sV', 'sW']], [0.82, ['sR', 'sG', 'sV']]],sp:[[0.03, ['tro2', 'tro4']], [0.18, ['tro4', 'rhino2', 'bat2']], [0.42, ['bat2', 'tnk', 'gorilla2']], [0.68, ['gorilla2', 'tro2', 'mantis2', 'tnk']]],el3:['tro4', 'gorilla2', 'tnk'],
  story:[['jun', '성문 앞이야. 불과 바람이 섞였어. 근위대장은 불이야!'], ['@', '초대장은 없지만 들어간다!']],mid:[['B29', '황제 폐하께는 한 걸음도 못 간다!'], ['@', '그럼 두 걸음 가 주지!']],end:[['jun', '성문이 열렸어. 이제 정말 마지막이야!']]},
 {id:30,n:'메탈곤의 심장',sub:'우주의 운명을 건 결전',th:'heart',el:['bolt', 'ice', 'fire', 'rock', 'dark', 'wind'],pw:7.37,boss:'B30',dur:480,sw:[[0, ['sT', 'sV']], [0.15, ['sV', 'sM3', 'sT']], [0.38, ['sR', 'sM3', 'sV']], [0.62, ['sG', 'sR', 'sM3']], [0.82, ['sW', 'sG', 'sR']]],sp:[[0.03, ['tro2', 'bat2']], [0.18, ['bat2', 'spi2', 'tnk']], [0.42, ['tnk', 'gorilla3', 'rhino2']], [0.68, ['rhino2', 'tro4', 'gorilla2', 'gorilla3']]],el3:['tnk', 'gorilla3', 'mantis2'],
  story:[['jun', '황제가 별의 심장과 하나가 됐어! 속성이 계속 바뀌니까 조심해!'], ['@', '지구 방위대, 마지막 출동이다!']],mid:[['B30', '나는 이제 별 그 자체다! 우주를 집어삼켜 주마!'], ['jun', '우리에겐 친구들이 있어! 모두 힘을 합쳐!']],end:[['B30', '작은 힘들이... 모여서... 이렇게 강해지다니...'], ['jun', '이겼다! 우주에 평화가 왔어!'], ['police', '대장, 집에 가자. 모두가 기다린다.']]}];
// the three maps
export const MAPS=[{n:'지구',f:1},{n:'우주',f:11},{n:'메탈곤 별',f:21}];
export const EBOSS=['B1','B2','B7','B4','B3','B9','B6','B8','B5','B10','B11','B12','B13','B14','B16','B17','B18','B19','B20'];
export const ENDLESS={th:'alien',el:['bolt','ice','fire','rock'],pw:1,dur:1e9,sw:[[0,['sB','sP']],[70,['sB3','sP','sW']],[160,['sM','sV','sW','sD']],[280,['sT','sS','sM3','sP']],[420,['sR','sT','sV','sW']],[560,['sG','sR','sT','sM3']]],sp:[[20,['drone','spi']],[90,['bat','whl','tro','rhino']],[200,['scorp','wrm','tro3','bat2','gorilla']],[340,['mantis2','tnk','tro2','spi2','rhino2']],[500,['gorilla3','tro4','tnk','wrm','mantis2','gorilla2']]]};
// weapons: d(l) gives the card line for level l
export const ARM={
 saw:{n:'회전 톱날',el:'steel',tr:'총알을 막는다',tc:'#9fe0ff',ic:'saw',c:'#dfe7f5',pair:'area',evo:'폭풍 톱니',ed:'불타는 톱니 여덟 개가 두 겹으로 돈다',d:l=>['거대한 톱날 2개가 주위를 돈다','톱날 3개로 증가','톱날이 커지고 더 멀리 돈다','톱날 4개로 증가','톱날 5개, 더 빠르게 회전'][l-1]},
 missile:{n:'유도 미사일',el:'fire',tr:'큰 적에게 강하다',tc:'#ffb35a',ic:'missile',c:'#ff8a4a',pair:'cd',evo:'미사일 비',ed:'열네 발이 쉴 새 없이 쏟아진다',d:l=>['적을 쫓아가 터지는 미사일 2발','미사일 3발로 증가','폭발이 커진다','미사일 5발로 증가','미사일 7발, 발사가 빨라진다'][l-1]},
 thunder:{n:'번개 낙하',el:'bolt',tr:'날아다니는 적에게 강하다',tc:'#ffe14a',ic:'zap',c:'#ffe14a',pair:'crit',evo:'천둥 폭풍',ed:'번개가 적에게서 적으로 번진다',d:l=>['하늘에서 번개 2줄기가 떨어진다','번개 3줄기','폭발 범위 증가','번개 5줄기','번개 6줄기, 더 자주 떨어진다'][l-1]},
 flame:{n:'화염 방사',el:'fire',tr:'계속 맞으면 점점 뜨겁다',tc:'#ff8a5a',ic:'fire',c:'#ff6a2a',pair:'atk',evo:'용의 숨결',ed:'푸른 불꽃을 앞뒤로 계속 뿜는다',d:l=>['가까운 적에게 불을 뿜는다','불길이 길어진다','더 오래 뿜는다','피해 크게 증가','불길이 넓어지고 쉬는 시간 감소'][l-1]},
 frost:{n:'냉각 파동',el:'ice',tr:'적을 얼린다',tc:'#8aeaff',ic:'snow',c:'#7ae4ff',pair:'hp',evo:'빙하 폭발',ed:'화면 가득 얼음이 솟아 적을 얼린다',d:l=>['주변 적을 얼리는 파동','범위 증가','얼리는 시간 증가','피해와 범위 증가','파동이 두 번 퍼진다'][l-1]},
 laser:{n:'위성 레이저',el:'light',tr:'두목에게 강하다',tc:'#ff8ae0',ic:'laser',c:'#ff5ad0',pair:'gauge',evo:'우주 대포',ed:'거대한 빛기둥 세 개가 땅을 쓴다',d:l=>['하늘에서 빛기둥이 적을 쫓는다','더 오래 유지','빛기둥이 굵어진다','빛기둥 2개','피해 크게 증가'][l-1]},
 drill:{n:'드릴 미사일',el:'rock',tr:'떼로 온 적에게 강하다',tc:'#ffd36a',ic:'drill',c:'#ffc12e',pair:'spd',evo:'다이아 드릴',ed:'작고 단단한 다이아 드릴 3개. 두목과 단단한 적을 깊이 뚫는다',d:l=>['화면 끝에서 튕기는 드릴 1개','드릴 2개','더 빨라지고 오래 간다','드릴 3개','드릴 4개, 피해 증가'][l-1]},
 siren:{n:'사이렌 파동',el:'bolt',tr:'적을 밀어내 지켜 준다',tc:'#8ab8ff',ic:'siren',c:'#5a9aff',pair:'mag',evo:'초음파 사이렌',ed:'파동이 쉬지 않고 적을 날려 버린다',d:l=>['적을 밀어내는 빨강 파랑 파동','범위 증가','피해 증가','더 자주 울린다','범위와 피해 증가'][l-1]},
 drone:{n:'콥터 호위대',el:'wind',tr:'처음엔 약하고 끝엔 가장 강하다',tc:'#8affc8',ic:'copter',c:'#8affc8',pair:'regen',evo:'번개 편대',ed:'콥터 네 대가 엄청난 관통 레이저를 쏜다',d:l=>['콥터 1대가 따라다니며 기관총을 쏜다','발사 속도 증가','콥터 2대','총알이 적을 뚫는다','콥터 3대'][l-1]}};
// one weapon of each robot is its own: another name, another look, stronger, and a trait of its own
export const SIG={
 police:{id:'siren',el:'bolt',n:'특공 사이렌',evo:'초특급 사이렌',tr:'맞은 적이 잠깐 멈춘다',m:1.4},
 dozer:{id:'saw',el:'rock',ic:'rock',n:'바위 회오리',evo:'바위 폭풍',tr:'큰 바위라 멀리 튕겨 낸다',ed:'바위 여덟 개가 두 겹으로 몰아친다',c:'#d8a878',m:1.35,d:['커다란 바위 2개가 주위를 돈다','바위 3개로 증가','바위가 커지고 더 멀리 돈다','바위 4개로 증가','바위 5개, 더 빠르게 회전']},
 fork:{id:'flame',el:'fire',n:'용암 분사',evo:'용암 숨결',tr:'지나간 자리에 용암이 남는다',m:1.25},
 spike:{id:'frost',el:'ice',n:'서리 폭풍',evo:'빙하 시대',tr:'얼음이 깨지며 한 번 더 아프다',m:1.35},
 jet:{id:'drone',el:'light',ic:'jet',n:'제트 편대',evo:'번개 편대',tr:'처음부터 두 대가 함께 난다',m:1.25,d:['꼬마 전투기 2대가 따라다니며 쏜다','발사 속도 증가','전투기 3대','총알이 적을 뚫는다','전투기 4대'],ed:'전투기 다섯 대가 관통 레이저를 쏜다'},
 panzer:{id:'missile',el:'steel',n:'지원 포격',evo:'포탄 비',tr:'폭발이 두 배로 넓다',m:1.2}};
// what a weapon is called for this robot
export const armOf=(id,k)=>{const a=ARM[id],q=SIG[k];return q&&q.id===id?{...a,...q,ic:q.ic||a.ic,c:q.c||a.c,d:q.d?l=>q.d[l-1]:a.d,ed:q.ed||a.ed,sig:1}:a};
export const PAS={
 atk:{n:'강력 엔진',ic:'fist',c:'#ff6a4a',d:'모든 피해 +12%'},cd:{n:'빠른 충전',ic:'clock',c:'#b48aff',d:'스킬과 필살기 대기 -8%'},area:{n:'확대 장치',ic:'range',c:'#ff9ad0',d:'모든 범위 +10%'},spd:{n:'터보 바퀴',ic:'bolt',c:'#4ad0ff',d:'이동 속도 +8%'},hp:{n:'강철 장갑',ic:'shield',c:'#5affea',d:'최대 체력 +15%, 즉시 회복'},
 regen:{n:'자동 수리',ic:'heart',c:'#4ae08a',d:'5초마다 최대 체력의 1% 회복'},crit:{n:'약점 조준',ic:'aim',c:'#ff5a8a',d:'치명타 확률 +8%'},mag:{n:'강력 자석',ic:'magnet',c:'#ff7a7a',d:'경험치 줍는 범위 +35%'},gauge:{n:'합체 충전기',ic:'link',c:'#ffa02e',d:'합체 게이지 +12% 빨리 참'}};
export const ITEM={magnet:{n:'자석',c:'255,90,110',ic:'magnet'},bomb:{n:'폭탄',c:'255,150,60',ic:'bomb'},heal:{n:'수리 상자',c:'90,255,150',ic:'heart'},battery:{n:'합체 배터리',c:'255,180,60',ic:'link'},shield:{n:'무적 방패',c:'90,255,234',ic:'shield'},freeze:{n:'시간 정지',c:'130,210,255',ic:'clock'},flare:{n:'지원 신호탄',c:'255,120,220',ic:'siren'},chest:{n:'보물 상자',c:'255,215,90',ic:'star'}};
// what a part or an item gives at level l; cards show "now → next"
export const PASV={atk:['모든 피해',l=>`+${12*l}%`],cd:['스킬·필살기 대기',l=>`-${8*l}%`],area:['모든 범위',l=>`+${10*l}%`],spd:['이동 속도',l=>`+${8*l}%`],hp:['최대 체력',l=>`+${15*l}%`],regen:['5초마다 체력 회복',l=>`${.5+.5*l}%`],crit:['치명타 확률',l=>`+${8*l}%`],mag:['경험치 줍는 범위',l=>`+${35*l}%`],gauge:['합체 게이지 속도',l=>`+${12*l}%`]};
export const ITUP={heal:['체력 회복',l=>28+6*l+'%'],bomb:['폭탄 피해',l=>100+40*l+'%'],shield:['무적 시간',l=>8+1.5*l+'초'],magnet:['줍는 경험치',l=>`+${15*l}%`],freeze:['멈춤 시간',l=>(5+.8*l).toFixed(1).replace('.0','')+'초'],battery:['합체 게이지',l=>`+${50+10*l}%`],flare:['지원 공격',l=>100+40*l+'%'],chest:['상자마다 톱니',l=>`+${15*l}개`]};
// "now → next" line of a card; a brand-new part (new=1) only shows what it gives
export const step3=([t,v],l,mx,nw)=>`${t}<var>${l>=mx?v(l):nw&&!l?`<ins>${v(1)}</ins>`:`${v(l)} → <ins>${v(l+1)}</ins>`}</var>`;
// parts of a robot, tuned in the garage: g group, s what it gives at level l, m highest level, c price factor
const pc=(a,u='%',s='+')=>l=>s+(Math.round(a*l*10)/10)+u;
// six stats, 5 weak / 10 middling / 15 strong at the start (sixty in all for everyone). Five parts to a stat, three levels to a part:
// every level is one point, so a stat ends at 20, 25 or 30. Each part also brings a small extra of its own (level x q goes into the old formulas)
export const STAT=[['atk','공격력','fist','#ff7a5a'],['spd','스피드','bolt','#4ad0ff'],['def','방어력','shield','#5affea'],['hp','체력','heart','#7dff9a'],['ski','스킬','nova','#c79aff'],['gol','골드','gear','#ffd23c']];
export const ST0={police:[10,10,10,10,10,10],dozer:[15,5,15,15,5,5],fork:[15,5,10,15,10,5],spike:[15,10,5,10,15,5],jet:[15,15,5,5,15,5],panzer:[10,5,15,15,10,5]};
export const STD={atk:'공격할 때 주는 피해',spd:'공격 속도와 이동 속도',def:'맞았을 때 덜 아프기',hp:'버틸 수 있는 힘',ski:'스킬 피해와 차는 속도',gol:'싸워서 얻는 톱니의 양'};
export const PLV=3;
export const PART={
 els:{g:'atk',n:'파워 모터',ic:'fist',s:['약점 공격 피해',l=>(1.5+.12*l).toFixed(2).replace(/0$/,'')+'배'],q:3},crt:{g:'atk',n:'조준 렌즈',ic:'aim',s:['치명타 확률',pc(4.5)],q:3},crd:{g:'atk',n:'파쇄 톱날',ic:'saw',s:['치명타 피해',pc(30)],q:3},rng:{g:'atk',n:'확장 팔',ic:'range',s:['모든 범위',pc(7.5)],q:3},bos:{g:'atk',n:'대형 망치',ic:'up',s:['두목 피해',pc(15)],q:3},
 dsh:{g:'spd',n:'대시 부스터',ic:'dash',s:['대시·점프 대기',pc(15,'%','-')],q:3},ram:{g:'spd',n:'돌진 범퍼',ic:'car',s:['대시·점프 피해',pc(120)],q:3},ddg:{g:'spd',n:'회피 장치',ic:'wind',s:['공격 피할 확률',pc(4)],q:1},gau:{g:'spd',n:'합체 충전판',ic:'charge',s:['합체 게이지 속도',pc(15)],q:3},mag:{g:'spd',n:'자석 코일',ic:'magnet',s:['경험치·톱니 줍는 범위',pc(30)],q:3},
 grd:{g:'def',n:'비상 방패',ic:'lock',s:['위험할 때 무적',l=>l?1+l+'초':'없음'],q:2},kbk:{g:'def',n:'안전 에어백',ic:'back',s:['맞은 뒤 무적',pc(20)],q:2.5},gdf:{g:'def',n:'합체 장갑',ic:'link',s:['합체 중 받는 피해',pc(12,'%','-')],q:3},bdf:{g:'def',n:'두목 방패',ic:'shield',s:['두목전 받는 피해',pc(6,'%','-')],q:1},thn:{g:'def',n:'가시 장갑',ic:'star',s:['맞으면 반격 피해',pc(60)],q:1},
 rep:{g:'hp',n:'수리 드론',ic:'copter',s:['5초마다 회복',pc(.8)],q:2},hea:{g:'hp',n:'응급 키트',ic:'heart',s:['모든 회복량',pc(12)],q:3},lvh:{g:'hp',n:'재생 회로',ic:'zap',s:['레벨 오르면 회복',pc(2)],q:1},tim:{g:'hp',n:'대용량 연료통',ic:'clock',s:['합체 시간',l=>22+3*l+'초'],q:3},mhp:{g:'hp',n:'합체 심장',ic:'link',s:['합체하면 회복',pc(15)],q:1},
 beg:{g:'ski',n:'예열 장치',ic:'fire',s:['전용 스킬 시작',l=>`${1+l}레벨`],q:1},sts:{g:'ski',n:'속성 증폭기',ic:'snow',s:['얼림·화상 시간',pc(18)],q:3},fin:{g:'ski',n:'초필살 코어',ic:'nova',s:['초필살기 피해',pc(36)],q:3},gcd:{g:'ski',n:'합체 냉각기',ic:'spin',s:['합체 필살기 대기',pc(9,'%','-')],q:3},gat:{g:'ski',n:'합체 출력기',ic:'fist',s:['합체 공격력',pc(18)],q:3},
 exp:{g:'gol',n:'학습 칩',ic:'book',s:['경험치',pc(9)],q:3},chs:{g:'gol',n:'황금 열쇠',ic:'lock',s:['상자마다 톱니',l=>`+${10*l}개`],q:1},drp:{g:'gol',n:'행운 자석',ic:'magnet',s:['아이템 나올 확률',pc(20)],q:1},pig:{g:'gol',n:'톱니 저금통',ic:'gear',s:['판 보너스 톱니',pc(20)],q:1},glv:{g:'gol',n:'행운 장갑',ic:'coin',s:['가위바위보 코인',l=>`+${3*l}개`],q:1}};
// the price goes by how many points this stat already has
export const partCost=n=>Math.round((30+15*n+6*n*n)/5)*5;
export const ptsOf=(up,g)=>{let n=0;for(const k in PART)if(PART[k].g===g)n+=up[k]||0;return n};
// what the points do: a added points, v the whole value
export const STF={atk:a=>1+.10*a,spd:a=>1+.018*a,mv:a=>1+.015*a,def:a=>1-.02*a,hp:a=>1+.09*a,ski:v=>1+.04*(v-10),cd:v=>1-.015*(v-10),gol:v=>1+.05*(v-10)};
// prices of the parts before version 15, to give every gear back
const P0={atk:1.0,crt:0.8,crd:0.7,rng:0.8,els:0.8,bos:0.9,ult:0.8,sk:1.0,arm:0.9,acd:0.9,sts:0.6,beg:5.0,hp:1.0,def:1.0,rep:0.9,grd:0.8,kbk:0.7,hea:0.6,spd:0.9,dsh:0.7,ram:0.7,mag:0.6,exp:0.9,ger:0.9,gau:0.9,tim:0.8,gat:0.9,gdf:0.8,gcd:0.8,fin:0.8};
export const oldSpent=up=>{let r=0;for(const k in up)if(P0[k])for(let l=0;l<up[k];l++)r+=Math.round(P0[k]*(30+20*l+12*l*l)/5)*5;return r};
export const itCost=l=>35+l*35;export const ITMAX=5;
export const SUP={medi:{n:'메디',v:'medi'},racer:{n:'레이서',v:'racer'},jet:{n:'제트',v:'jet'},copter:{n:'콥터',v:'copter'}};
export const CARS=[['police','폴리스','경찰차','빠르고 날렵한 첫 번째 로봇',0],['fire','파이어','소방차','폴리스와 합체하면 듀얼 킹',1],['dozer','도저 콩','불도저','기가 포크와 합체하면 기가 콩',3],['fork','기가 포크','굴착기','도저 콩과 합체하면 기가 콩',6],['jet','제트 윙','전투기','메가 탱크와 합체하면 스카이 캐논',12],['tank','메가 탱크','탱크','제트 윙과 합체하면 스카이 캐논',15],['medi','메디','구급차','신호탄을 주우면 달려와 치료',0],['racer','레이서','레이싱카','신호탄을 주우면 적을 들이받음',0],['copter','콥터','구조 헬기','물을 뿌려 적을 멈추고, 호위대로도 활약',0]];
// easy is for small children: 2:30 to 3:10 until the boss, so that a stage with its boss ends in 3 to 4 minutes
export const durOf=(S,dk)=>dk==='easy'?Math.round((150+(S.dur-300)*.22)/5)*5:S.dur;
export const durTx=(S,dk)=>{const d=durOf(S,dk),s=d%60;return(d/60|0)+'분'+(s?' '+s+'초':'')};
export const needXp=l=>Math.round(4+l*2.4+l*l*.2);
export const robNeed=l=>150+l*90;

for(const[k,v]of Object.entries({B1:16000,B2:30000,B7:42000,B4:54000,B3:64000,B9:78000,B6:92000,B8:110000,B5:112000,B10:170000}))FOE[k].hp=v;for(const S of STAGES)FOE[S.boss].tip=S.id+'판 두목';

// the story lives in story.js
for(const S of STAGES){const t=TALE[S.id],p=PLACE[S.id];Object.assign(S,{story:t.story,mid:t.mid,end:t.end,wk:t.wk});if(p)[S.n,S.sub]=p}STAGES[0].th='school';
