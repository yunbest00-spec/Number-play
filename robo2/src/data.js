// each element is strong against the next one: bolt > ice > fire > rock > bolt
export const EL={bolt:{n:'번개',ic:'zap',c:'#ffd23c',rgb:'255,215,70',hue:48,sat:1.55,beats:'ice'},ice:{n:'얼음',ic:'snow',c:'#6fdcff',rgb:'120,220,255',hue:200,sat:1.45,beats:'fire'},fire:{n:'불',ic:'fire',c:'#ff6a3a',rgb:'255,78,38',hue:8,sat:1.6,beats:'rock'},rock:{n:'바위',ic:'rock',c:'#c99a62',rgb:'205,160,100',hue:28,sat:.75,beats:'bolt'},all:{n:'모든 속성',ic:'star',c:'#ffb35a',rgb:'255,180,90',hue:262,sat:1}};
export const STRONG=1.5,WEAK=.7;
export const elMul=(a,b)=>a==='all'?1.25:EL[a].beats===b?STRONG:EL[b]&&EL[b].beats===a?WEAK:1;
export const strongVs=e=>Object.keys(EL).find(k=>EL[k].beats===e);
export const DIFF={easy:{n:'쉬움',age:'5세부터',tele:1.45,spd:.80,ehp:.75,dmg:.6,num:.75,desc:'적이 적고 느려요. 합체는 버튼 하나로'},normal:{n:'중간',age:'8세부터',tele:1,spd:1,ehp:1,dmg:1.1,num:1,quiz:4,pen:10,desc:'합체할 때 4초 안에 문제를 풀어요. 틀리면 10초 기다려요'},hard:{n:'어려움',age:'12세부터',tele:.72,spd:1.16,ehp:1.35,dmg:1.65,num:1.2,quiz:3,pen:15,desc:'적이 많고 빨라요. 합체 문제는 3초, 틀리면 15초 기다려요'}};
export const HERO={
 police:{n:'폴리스',el:'bolt',tag:'경찰차 로봇',col:'#4aa8ff',rgb:'90,180,255',at:'pol',s:.30,h:142,r:24,hp:130,spd:232,dmg:11,cd:'c_police',face:[288,94,66],start:'siren',need:0,feat:'빠른 칼솜씨',st:[3,3,5],
  combo:[{st:'atk1',d:.42,hit:.40,r:142,a:2.1,m:1,kb:80,lg:80},{st:'atk2',d:.42,hit:.40,r:150,a:2.5,m:1.1,kb:90,lg:80},{st:'atk3',d:.62,hit:.46,r:158,a:7,m:1.7,kb:210,lg:60,spin:1},{st:'atk4',d:.92,hit:.53,r:176,a:7,m:2.9,kb:330,lg:130,big:1}],
  combo2:[{st:'atk5',d:.48,hit:.40,r:152,a:2.1,m:1.15,kb:90,lg:80,up:330},{st:'atk1',d:.42,hit:.40,r:150,a:2.1,m:1.3,kb:110,lg:110},{st:'atk7',d:.64,hit:.47,r:156,a:4.4,m:2,kb:400,lg:90,kick:1}],
  crit:{st:'atk9',n:'번개 일섬',d:1.0,hit:.44,r:150,a:7,m:5.4,kb:260,lg:0,dash:320,ds:[.31,.43],crit:1,big:1},
  sk:[{id:'beam',n:'헤드라이트 빔',cd:7,ic:'beam'},{id:'spin',n:'사이렌 회오리',cd:10,ic:'spin'}]},
 fork:{n:'기가 포크',el:'fire',tag:'굴착기 팔 로봇',col:'#ffc12e',rgb:'255,190,60',at:'fork',s:.305,h:174,r:32,hp:210,spd:188,dmg:18,cd:'c_fork',face:[484,60,38],start:'drill',need:2,feat:'굴착기 팔로 퍼올리기',st:[5,4,2],
  combo:[{st:'atk1',d:.58,hit:.40,r:176,a:1.9,m:1.15,kb:150,lg:50,gnd:1},{st:'atk2',d:.60,hit:.42,r:200,a:3.3,m:1.1,kb:250,lg:40,swp:1},{st:'atk3',d:.88,hit:.48,r:192,a:2.2,m:2.2,kb:140,lg:60,up:480,dig:1}],
  combo2:[{st:'atk5',d:.54,hit:.36,r:154,a:1.9,m:1.2,kb:110,lg:60,up:360},{st:'atk6',d:.82,hits:[.40,.56],r:220,a:7,spin:1,m:.95,kb:230,lg:40},{st:'atk7',d:.98,hit:.52,r:196,a:7,m:2.4,kb:300,lg:80,big:1}],
  crit:{st:'atk9',n:'용암 퍼올리기',d:1.08,hit:.42,r:150,a:7,m:3.4,kb:120,lg:40,up:560,crit:1,big:1},
  sk:[{id:'quake',n:'버킷 대지진',cd:9,ic:'quake'},{id:'charge',n:'버킷 돌진',cd:10,ic:'charge'}]},
 dozer:{n:'도저 콩',el:'rock',tag:'불도저 로봇',col:'#ff7a2a',rgb:'255,140,60',at:'fork',s:.33,h:172,r:36,hp:240,spd:196,dmg:20,cd:'c_fork',face:[484,60,38],start:'saw',need:1,feat:'모두 때려 부수는 힘',st:[5,5,2],
  combo:[{st:'atk1',d:.62,hit:.42,r:158,a:2.1,m:1.1,kb:170,lg:50,gnd:1},{st:'atk2',d:.60,hit:.42,r:176,a:2.7,m:1.15,kb:260,lg:50},{st:'atk3',d:.98,hit:.50,r:205,a:7,m:2.7,kb:360,lg:70,big:1}],
  combo2:[{st:'atk5',d:.62,hit:.42,r:164,a:2.1,m:1.35,kb:120,lg:50,up:430},{st:'atk6',d:.92,hits:[.36,.50,.64],r:192,a:7,spin:1,m:.62,kb:130,lg:40},{st:'atk7',d:1.04,hit:.58,r:140,a:7,m:2.3,kb:300,lg:0,shot:'rock'}],
  crit:{st:'atk9',n:'대지의 박수',d:1.04,hit:.42,r:390,a:1.9,m:4.8,kb:560,lg:0,crit:1,big:1},
  sk:[{id:'rage',n:'킹콩 난타',cd:9,ic:'quake'},{id:'roar',n:'가슴 치기 포효',cd:11,ic:'siren'}]},
 spike:{n:'스파이크',el:'ice',tag:'돌아선 장군',col:'#6fb8ff',rgb:'130,200,255',at:'boss',s:.30,h:166,r:30,hp:165,spd:206,dmg:16,cd:'c_boss',face:[200,56,62],start:'frost',need:3,feat:'넓은 범위 공격',st:[4,5,3],
  combo:[{st:'atk1',d:.47,hit:.42,r:140,a:2.1,m:1,kb:120,lg:60},{st:'atk2',d:.49,hit:.42,r:160,a:1.1,m:1.3,kb:160,lg:80},{st:'atk3',d:.84,hit:.49,r:176,a:7,m:2.5,kb:300,lg:70,big:1}],
  combo2:[{st:'atk5',d:.52,hit:.42,r:154,a:2,m:1.2,kb:90,lg:60,up:380},{st:'atk6',d:.64,hits:[.42,.58],r:170,a:7,spin:1,m:.85,kb:170,lg:60},{st:'atk7',d:.80,hits:[.26,.47,.70],r:214,thr:72,m:.68,kb:80,lg:150}],
  crit:{st:'atk9',n:'얼음 용권 드릴',d:1.06,hits:[.36,.46,.56,.66,.76],r:140,a:7,m:1.15,kb:120,lg:0,dash:330,ds:[.30,.70],crit:1,big:1},
  sk:[{id:'drill',n:'드릴 돌격',cd:8,ic:'drill'},{id:'nova',n:'중력 폭발',cd:11,ic:'nova'}]},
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
export const COMBO={police:{f:'dual',p:'fire',pn:'파이어'},dozer:{f:'gkong',p:'fork',pn:'기가 포크'},fork:{f:'gkong',p:'dozer',pn:'도저 콩'},spike:{f:'nspike',p:'police',pn:'폴리스'}};
export const FIN={dual:['사다리 브레이크','#ff9a3a'],gkong:['기가 크러셔','#ffb53a'],nspike:['나이트 브레이크','#9aa8ff']};
export const isGiant=k=>k==='dual'||k==='gkong'||k==='nspike';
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
 tro2:F('방패 병사','troop',190,104,.42,140,32,13,'guard',4.4,11,{kind:'shield',shp:.55,tip:'방패는 크리티컬이나 기술로 부숴요'}),
 tro3:F('로켓 병사','troop',130,104,.40,134,28,14,'rocket',4.6,10,{kind:'gun',tip:'무릎을 꿇으면 로켓이 날아와요'}),
 tro4:F('깃발 대장','troop',260,100,.46,154,34,14,'flag',3.8,16,{heavy:1,kind:'flag',tip:'주변 적을 강하게 해요. 먼저 쓰러뜨려요'})});
Object.assign(FOE,{
 B6:F('모래 폭군 왕지네','worm',46000,0,.80,330,72,25,'boss',6,60,{boss:1,heavy:1,moves:['burrow','spit','bite','burrow3','rain','summon'],sum:['sP',9],tip:'7판 두목'}),
 B7:F('유령 검객','mantis',62000,120,1.35,390,64,27,'boss',7,60,{boss:1,heavy:1,moves:['clawrush','homing','sweep','clawrush','summon'],sum:['mantis3',3],tip:'9판 두목'}),
 B8:F('용암왕 콩고','gorilla',54000,98,1.04,298,80,27,'boss',5,60,{boss:1,heavy:1,fire:1,moves:['jump3','ring','rain','pound','summon'],sum:['beetle2',5],tip:'8판 두목'}),
 B9:F('천둥 박쥐 대왕','bat',40000,118,1.02,340,64,25,'boss',9,60,{boss:1,heavy:1,fly:1,moves:['swoop3','sonic','spiral','homing','swoop3','summon'],sum:['sV',10],tip:'6판 두목'}),
 B10:F('메탈곤 황제','boss',82000,112,.56,318,66,30,'boss',4,60,{boss:1,heavy:1,cyc:1,moves:['drill','slamring','claw3','spiral','homing','sweep','rain','summon'],sum:['mantis2',3],tip:'10판 두목. 속성이 계속 바뀌어요'})});
FOE.B5.hp=22000;FOE.B2.hp=17000;FOE.B4.hp=28000;FOE.B3.hp=34000;FOE.B1.tip='1판 두목';FOE.B2.tip='2판 두목';FOE.B5.tip='3판 두목';FOE.B4.tip='4판 두목';FOE.B3.tip='5판 두목';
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
 {id:1,n:'습격받은 도심',sub:'저녁 도시',th:'city',el:['ice'],pw:1.1,boss:'B1',dur:300,sw:SW[0],sp:[[.06,['drone']],[.22,['spi','drone','beetle2']],[.5,['spi','mantis','bat','beetle2']],[.78,['gorilla','whl','spi']]],el3:['spi','whl','gorilla'],join:'dozer',
  story:[['jun','외계 로봇 메탈곤이 도시에 나타났다! 얼음 로봇이니까 번개가 잘 통해!'],['police','알겠다, 대장! 번개 검으로 베어 주지.']],mid:[['B1','크하하! 이 도시는 이제 우리 것이다!'],['@','그렇게는 안 된다!']],end:[['jun','잘했어! 불도저 로봇 도저 콩이 우리 편이 됐어. 힘이 엄청나!']]},
 {id:2,n:'번개 고속도로',sub:'한밤의 추격전',th:'road',el:['bolt'],pw:1.5,boss:'B2',dur:300,sw:SW[1],sp:[[.05,['beetle3','drone']],[.22,['whl','drone2','bat']],[.5,['rhino','whl','mantis']],[.78,['mantis2','rhino2','bat']]],el3:['whl','rhino','rhino2'],join:'fork',
  story:[['jun','이번 적은 번개를 써. 바위처럼 단단한 도저 콩이 딱이야!'],['dozer','우오오! 몽땅 밀어 버리겠다!']],mid:[['B2','비켜라! 내 뿔에 날아가고 싶으냐!'],['jun','돌진을 피한 다음에 공격해!']],end:[['jun','굴착기 로봇 기가 포크도 합류했어! 불을 쓰는 로봇이야.']]},
 {id:3,n:'무너진 항구',sub:'장군과의 첫 대결',th:'port',el:['rock'],pw:1.65,boss:'B5',dur:300,sw:SW[2],sp:[[.05,['tro','drone']],[.25,['tro','wrm','tro3']],[.5,['tro2','mantis3','wrm']],[.76,['tro2','scorp3','tro3','drone3']]],el3:['tro2','wrm','scorp3'],join:'spike',
  story:[['jun','바위 적은 뜨거운 불에 약해. 기가 포크, 부탁해!'],['fork','맡겨 둬. 전부 녹여 주지!']],mid:[['B5','용케 여기까지 왔구나, 꼬마 대장!'],['@','장군 스파이크! 승부다!']],end:[['B5','내가 졌다... 너희가 진짜 강하구나. 나도 지구를 지키겠다.'],['jun','얼음 로봇 스파이크가 우리 편이 됐어!']]},
 {id:4,n:'용광로 제철소',sub:'적의 로봇 공장',th:'plant',el:['fire'],pw:1.75,boss:'B4',dur:330,sw:SW[3],sp:[[.05,['scorp2','whl']],[.22,['tnk','beetle2','tro3']],[.5,['rhino2','tnk','tro2']],[.75,['gorilla2','tnk','tro4']]],el3:['tnk','rhino2','gorilla2'],
  story:[['jun','공장이 불바다야. 차가운 얼음으로 식혀야 해!'],['spike','내 부하들이었지. 이젠 내가 막겠다.']],mid:[['B4','침입자 발견. 모두 녹여 버린다.'],['@','눈이 크니 맞히기도 쉽겠군!']],end:[['jun','공장을 멈췄어! 그런데 산이 통째로 얼어붙고 있대.']]},
 {id:5,n:'얼어붙은 산',sub:'눈보라를 뚫어라',th:'snow',el:['ice'],pw:1.9,boss:'B3',dur:330,sw:SW[4],sp:[[.03,['scorp3','spi']],[.22,['spi','mantis3','bat2']],[.48,['spi2','gorilla','drone3']],[.75,['gorilla3','spi2','mantis2']]],el3:['spi2','rhino','gorilla3'],
  story:[['jun','얼음에는 번개! 파란 웅덩이는 느려지니까 조심해.'],['@','눈보라쯤은 문제없다!']],mid:[['B3','꽁꽁 얼려 주마. 꼼짝 마라!'],['@','네 얼음은 통하지 않는다!']],end:[['jun','해냈어! 저기 구름 위에 번개탑이 보여!']]},
 {id:6,n:'구름 위 번개탑',sub:'천둥 속으로',th:'storm',el:['bolt'],pw:2.05,boss:'B9',dur:360,sw:SW[5],sp:[[.03,['bat','drone2']],[.22,['bat2','mantis2','bat']],[.48,['tro4','bat2','drone3']],[.75,['gorilla3','bat2','tnk']]],el3:['bat2','tro4','gorilla3'],
  story:[['jun','번개탑이야! 바위 로봇이라면 번개를 맞아도 끄떡없어.'],['@','탑을 무너뜨리러 가자!']],mid:[['B9','찌릿찌릿하게 해 주마!'],['jun','빨간 줄이 보이면 옆으로 피해!']],end:[['jun','번개탑이 멈췄어. 다음은 모래사막이다!']]},
 {id:7,n:'모래 폭풍 사막',sub:'땅속의 적',th:'desert',el:['rock'],pw:2.2,boss:'B6',dur:360,sw:SW[6],sp:[[.03,['scorp','wrm']],[.22,['wrm','rhino','spi2']],[.48,['wrm','gorilla','whl']],[.75,['gorilla2','wrm','tro4']]],el3:['wrm','spi2','gorilla2'],
  story:[['jun','모래 속에 커다란 지네가 숨어 있어. 불로 몰아내자!'],['@','사막을 되찾자!']],mid:[['B6','모래 속에 묻어 주마!'],['@','묻히는 건 너다!']],end:[['jun','사막을 되찾았어! 화산섬에서 연기가 올라와.']]},
 {id:8,n:'불타는 화산섬',sub:'용암을 건너서',th:'volcano',el:['fire'],pw:2.4,boss:'B8',dur:390,sw:SW[7],sp:[[.03,['scorp2','beetle2','whl']],[.2,['tnk','drone2','tro3']],[.45,['gorilla2','tnk','spi2']],[.7,['gorilla2','rhino2','tro4','tnk']]],el3:['tnk','gorilla2','spi2'],
  story:[['jun','화산이 터지기 전에 막아야 해! 얼음의 힘이 필요해.'],['@','용암도 식혀 버리겠다!']],mid:[['B8','내 용암 주먹 맛을 봐라!'],['@','뜨거운 건 질색이다!']],end:[['jun','화산이 잠잠해졌어! 이제 메탈곤 요새로 가자.']]},
 {id:9,n:'메탈곤 요새',sub:'두 가지 속성의 적',th:'alien',el:['ice','fire'],pw:2.5,boss:'B7',dur:420,sw:SW[8],sp:[[.03,['tro','tro3']],[.18,['tro2','bat2','tro4']],[.42,['gorilla3','tro2','tnk','drone3']],[.68,['gorilla3','mantis2','tro4','wrm']]],el3:['tro4','mantis2','gorilla2'],
  story:[['jun','얼음과 불이 섞여 있어! 두목은 불이야. 잘 생각해서 골라!'],['@','어떤 적이든 상대해 주지!']],mid:[['B7','내 칼이 보이느냐?'],['@','보이지 않아도 벤다!']],end:[['jun','요새를 뚫었어! 하늘에 거대한 모선이 있어. 마지막이야!']]},
 {id:10,n:'메탈곤 모선',sub:'지구의 운명을 건 결전',th:'core',el:['bolt','ice','fire','rock'],pw:2.6,boss:'B10',dur:480,sw:SW[9],sp:[[.02,['tro2','bat2']],[.16,['wrm','tnk','spi2']],[.38,['gorilla3','rhino2','tro4','bat2']],[.64,['gorilla3','gorilla2','tnk','tro2','spi2']]],el3:['tnk','gorilla3','spi2'],
  story:[['jun','마지막 싸움이야! 황제는 속성을 계속 바꿔. 합체 로봇이 열쇠야!'],['@','지구 방위대, 모두 출동!']],mid:[['B10','작은 별의 꼬마가 감히! 우주는 나의 것이다!'],['jun','지구는 우리가 지킨다! 총공격!']],end:[['B10','이럴 수가... 내가 지다니...'],['jun','이겼다! 지구 방위대, 최고야!']]}];
export const ENDLESS={th:'alien',el:['bolt','ice','fire','rock'],pw:1,dur:1e9,sw:[[0,['sB','sP']],[70,['sB3','sP','sW']],[160,['sM','sV','sW','sD']],[280,['sT','sS','sM3','sP']],[420,['sR','sT','sV','sW']],[560,['sG','sR','sT','sM3']]],sp:[[20,['drone','spi']],[90,['bat','whl','tro','rhino']],[200,['scorp','wrm','tro3','bat2','gorilla']],[340,['mantis2','tnk','tro2','spi2','rhino2']],[500,['gorilla3','tro4','tnk','wrm','mantis2','gorilla2']]]};
// weapons: d(l) gives the card line for level l
export const ARM={
 saw:{n:'회전 톱날',ic:'saw',c:'#dfe7f5',pair:'area',evo:'폭풍 톱니',ed:'불타는 톱니 여덟 개가 두 겹으로 돈다',d:l=>['거대한 톱날 2개가 주위를 돈다','톱날 3개로 증가','톱날이 커지고 더 멀리 돈다','톱날 4개로 증가','톱날 5개, 더 빠르게 회전'][l-1]},
 missile:{n:'유도 미사일',ic:'missile',c:'#ff8a4a',pair:'cd',evo:'미사일 비',ed:'열네 발이 쉴 새 없이 쏟아진다',d:l=>['적을 쫓아가 터지는 미사일 2발','미사일 3발로 증가','폭발이 커진다','미사일 5발로 증가','미사일 7발, 발사가 빨라진다'][l-1]},
 thunder:{n:'번개 낙하',ic:'zap',c:'#ffe14a',pair:'crit',evo:'천둥 폭풍',ed:'번개가 적에게서 적으로 번진다',d:l=>['하늘에서 번개 2줄기가 떨어진다','번개 3줄기','폭발 범위 증가','번개 5줄기','번개 6줄기, 더 자주 떨어진다'][l-1]},
 flame:{n:'화염 방사',ic:'fire',c:'#ff6a2a',pair:'atk',evo:'용의 숨결',ed:'푸른 불꽃을 앞뒤로 계속 뿜는다',d:l=>['가까운 적에게 불을 뿜는다','불길이 길어진다','더 오래 뿜는다','피해 크게 증가','불길이 넓어지고 쉬는 시간 감소'][l-1]},
 frost:{n:'냉각 파동',ic:'snow',c:'#7ae4ff',pair:'hp',evo:'빙하 폭발',ed:'화면 가득 얼음이 솟아 적을 얼린다',d:l=>['주변 적을 얼리는 파동','범위 증가','얼리는 시간 증가','피해와 범위 증가','파동이 두 번 퍼진다'][l-1]},
 laser:{n:'위성 레이저',ic:'laser',c:'#ff5ad0',pair:'gauge',evo:'우주 대포',ed:'거대한 빛기둥 세 개가 땅을 쓴다',d:l=>['하늘에서 빛기둥이 적을 쫓는다','더 오래 유지','빛기둥이 굵어진다','빛기둥 2개','피해 크게 증가'][l-1]},
 drill:{n:'드릴 미사일',ic:'drill',c:'#ffc12e',pair:'spd',evo:'거대 드릴',ed:'집채만 한 드릴이 화면을 휘젓는다',d:l=>['화면 끝에서 튕기는 드릴 1개','드릴 2개','더 빨라지고 오래 간다','드릴 3개','드릴 4개, 피해 증가'][l-1]},
 siren:{n:'사이렌 파동',ic:'siren',c:'#5a9aff',pair:'mag',evo:'초음파 사이렌',ed:'파동이 쉬지 않고 적을 날려 버린다',d:l=>['적을 밀어내는 빨강 파랑 파동','범위 증가','피해 증가','더 자주 울린다','범위와 피해 증가'][l-1]},
 drone:{n:'콥터 호위대',ic:'copter',c:'#8affc8',pair:'regen',evo:'번개 편대',ed:'콥터 네 대가 관통 레이저를 쏜다',d:l=>['콥터가 따라다니며 기관총을 쏜다','발사 속도 증가','콥터 2대','총알이 적을 뚫는다','콥터 3대'][l-1]}};
export const PAS={
 atk:{n:'강력 엔진',ic:'fist',c:'#ff6a4a',d:'모든 피해 +12%'},cd:{n:'빠른 충전',ic:'clock',c:'#b48aff',d:'모든 무기와 기술 대기 -8%'},area:{n:'확대 장치',ic:'range',c:'#ff9ad0',d:'모든 범위 +10%'},spd:{n:'터보 바퀴',ic:'bolt',c:'#4ad0ff',d:'이동 속도 +8%'},hp:{n:'강철 장갑',ic:'shield',c:'#5affea',d:'최대 체력 +15%, 즉시 회복'},
 regen:{n:'자동 수리',ic:'heart',c:'#4ae08a',d:'2초마다 최대 체력의 1% 회복'},crit:{n:'약점 조준',ic:'aim',c:'#ff5a8a',d:'치명타 확률 +8%'},mag:{n:'강력 자석',ic:'magnet',c:'#ff7a7a',d:'경험치 줍는 범위 +35%'},gauge:{n:'합체 충전기',ic:'link',c:'#ffa02e',d:'합체 게이지 +12% 빨리 참'}};
export const ITEM={magnet:{n:'자석',c:'255,90,110',ic:'magnet'},bomb:{n:'폭탄',c:'255,150,60',ic:'bomb'},heal:{n:'수리 상자',c:'90,255,150',ic:'heart'},battery:{n:'합체 배터리',c:'255,180,60',ic:'link'},shield:{n:'무적 방패',c:'90,255,234',ic:'shield'},freeze:{n:'시간 정지',c:'130,210,255',ic:'clock'},flare:{n:'지원 신호탄',c:'255,120,220',ic:'siren'},chest:{n:'보물 상자',c:'255,215,90',ic:'star'}};
// what a part or an item gives at level l; cards show "now → next"
export const PASV={atk:['모든 피해',l=>`+${12*l}%`],cd:['무기·기술 대기',l=>`-${8*l}%`],area:['모든 범위',l=>`+${10*l}%`],spd:['이동 속도',l=>`+${8*l}%`],hp:['최대 체력',l=>`+${15*l}%`],regen:['2초마다 체력 회복',l=>`${l}%`],crit:['치명타 확률',l=>`+${8*l}%`],mag:['경험치 줍는 범위',l=>`+${35*l}%`],gauge:['합체 게이지 속도',l=>`+${12*l}%`]};
export const ITUP={heal:['체력 회복',l=>35+7*l+'%'],bomb:['폭탄 피해',l=>100+40*l+'%'],shield:['무적 시간',l=>8+1.5*l+'초'],magnet:['줍는 경험치',l=>`+${15*l}%`],freeze:['멈춤 시간',l=>(5+.8*l).toFixed(1).replace('.0','')+'초'],battery:['합체 게이지',l=>`+${50+10*l}%`],flare:['지원 공격',l=>100+40*l+'%'],chest:['상자마다 톱니',l=>`+${15*l}개`]};
// "now → next" line of a card; a brand-new part (new=1) only shows what it gives
export const step3=([t,v],l,mx,nw)=>`${t}<var>${l>=mx?v(l):nw&&!l?`<ins>${v(1)}</ins>`:`${v(l)} → <ins>${v(l+1)}</ins>`}</var>`;
export const itCost=l=>35+l*35;export const ITMAX=5;
export const SUP={medi:{n:'메디',v:'medi'},racer:{n:'레이서',v:'racer'},jet:{n:'제트',v:'jet'},copter:{n:'콥터',v:'copter'}};
export const CARS=[['police','폴리스','경찰차','빠르고 날렵한 첫 번째 대원',0],['fire','파이어','소방차','폴리스와 합체하면 듀얼 킹',1],['medi','메디','구급차','신호탄을 주우면 달려와 치료',0],['racer','레이서','레이싱카','신호탄을 주우면 적을 들이받음',0],['fork','기가 포크','굴착기','도저 콩과 합체하면 기가 콩',2],['jet','제트','전투기','신호탄을 주우면 폭격 지원',0],['copter','콥터','구조 헬기','물을 뿌려 적을 멈추고, 호위대로도 활약',0],['dump','기가 덤프','덤프트럭','정식판에서 합류',99],['mixer','기가 믹서','레미콘','정식판에서 합류',99],['dozer','도저 콩','불도저','기가 포크와 합체하면 기가 콩',1]];
export const needXp=l=>Math.round(4+l*2.4+l*l*.2);
export const robNeed=l=>150+l*90;

for(const[k,v]of Object.entries({B1:16000,B2:30000,B5:42000,B4:54000,B3:64000,B9:78000,B6:92000,B8:110000,B7:124000,B10:170000}))FOE[k].hp=v;
