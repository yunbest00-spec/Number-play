export const DIFF={easy:{n:'쉬움',age:'5세부터',tele:1.45,spd:.78,ehp:.7,dmg:.55,cd:3,desc:'적이 느리고, 합체 명령은 버튼 하나'},normal:{n:'중간',age:'8세부터',tele:1,spd:1,ehp:1,dmg:1,cd:5,desc:'합체 명령은 숫자 순서대로'},hard:{n:'어려움',age:'12세부터',tele:.72,spd:1.2,ehp:1.35,dmg:1.45,cd:7,desc:'적이 빠르고, 합체 암호를 외워야 함'}};
export const HERO={
 police:{n:'폴리스',tag:'경찰차 로봇',col:'#4aa8ff',s:.285,h:142,r:24,hp:130,spd:240,dmg:11,cd:'c_police',face:[288,94,66],
  combo:[{st:'atk1',d:.25,hit:.22,r:104,a:1.25,m:1,kb:70,lg:60},{st:'atk2',d:.25,hit:.22,r:112,a:1.25,m:1.1,kb:80,lg:70},{st:'atk3',d:.36,hit:.3,r:128,a:2.6,m:1.7,kb:200,lg:50},{st:'atk4',d:.58,hit:.5,r:140,a:7,m:2.7,kb:320,lg:110,big:1}],
  sk:[{id:'beam',n:'헤드라이트 빔',cd:6,ic:'beam'},{id:'spin',n:'사이렌 회오리',cd:9,ic:'spin'}]},
 fork:{n:'기가 포크',tag:'굴착기 로봇',col:'#ffc12e',s:.305,h:174,r:32,hp:210,spd:192,dmg:17,cd:'c_fork',face:[213,88,48],
  combo:[{st:'atk1',d:.36,hit:.32,r:122,a:1.5,m:1,kb:150,lg:50},{st:'atk2',d:.36,hit:.32,r:122,a:1.5,m:1.1,kb:150,lg:50},{st:'atk3',d:.62,hit:.47,r:158,a:7,m:2.3,kb:300,lg:60,big:1}],
  sk:[{id:'quake',n:'버킷 대지진',cd:8,ic:'quake'},{id:'charge',n:'궤도 돌진',cd:9,ic:'charge'}]},
 dual:{n:'듀얼 킹',tag:'2단 합체',col:'#ff5a4a',s:.37,h:223,r:42,hp:1,spd:222,dmg:34,cd:'c_dual',face:[364,80,62],
  combo:[{st:'atk1',d:.36,hit:.4,r:190,a:2.0,m:1,kb:200,lg:70},{st:'atk2',d:.36,hit:.42,r:196,a:2.4,m:1.15,kb:220,lg:70},{st:'atk3',d:.6,hit:.5,r:215,a:7,m:2.2,kb:380,lg:90,big:1}],
  sk:[{id:'wave',n:'사다리 검기',cd:3.2,ic:'wave'},{id:'water',n:'물대포 폭발',cd:6,ic:'water'}]}};
// kinds: base sprite + variant digit
export const FOE={
 beetle:{n:'톱니 딱정이',hp:30,spd:118,s:.40,h:62,r:26,dmg:8,ai:'beetle',mv:15,tip:'떼로 몰려와 뛰어들어요'},
 beetle2:{n:'폭탄 딱정이',hp:26,spd:140,s:.40,h:62,r:26,dmg:18,ai:'bomb',mv:19,tip:'가까이 오면 터져요. 멀리서 치기!'},
 beetle3:{n:'번개 딱정이',hp:44,spd:160,s:.42,h:64,r:26,dmg:10,ai:'beetle',hop:2,mv:19,tip:'두 번 연속 뛰어요'},
 drone:{n:'감시 눈알',hp:34,spd:92,s:.40,h:190,r:28,dmg:7,ai:'drone',fly:1,mv:3,tip:'멀리서 총알 세 발'},
 drone2:{n:'미사일 눈알',hp:46,spd:84,s:.42,h:190,r:28,dmg:12,ai:'missile',fly:1,mv:3,tip:'따라오는 미사일을 쏴요'},
 drone3:{n:'레이저 눈알',hp:52,spd:84,s:.42,h:190,r:28,dmg:14,ai:'laser',fly:1,mv:3,tip:'빨간 선이 보이면 옆으로!'},
 mantis:{n:'낫 사마귀',hp:66,spd:138,s:.44,h:128,r:28,dmg:12,ai:'mantis',mv:9,tip:'줄 표시 뒤에 번개처럼 베기'},
 mantis2:{n:'붉은 검객',hp:96,spd:150,s:.46,h:134,r:28,dmg:13,ai:'mantis',hop:3,mv:10,tip:'세 번 연속으로 베어요'},
 mantis3:{n:'유령 사마귀',hp:84,spd:150,s:.44,h:128,r:28,dmg:14,ai:'ghost',mv:10,tip:'사라졌다 뒤에서 나타나요'},
 rhino:{n:'돌진 코뿔',hp:130,spd:74,s:.50,h:118,r:42,dmg:18,ai:'rhino',mv:6,heavy:1,tip:'피하면 어지러워해요. 그때 공격!'},
 rhino2:{n:'용암 코뿔',hp:170,spd:78,s:.52,h:122,r:42,dmg:20,ai:'rhino',fire:1,mv:6,heavy:1,tip:'지나간 자리에 불이 나요'},
 rhino3:{n:'폭주 코뿔',hp:160,spd:84,s:.50,h:118,r:42,dmg:18,ai:'rhino',hop:2,mv:7,heavy:1,tip:'두 번 연속 돌진해요'},
 scorp:{n:'독침 전갈',hp:110,spd:82,s:.48,h:120,r:36,dmg:12,ai:'scorp',mv:9,heavy:1,tip:'꼬리에서 독 방울이 날아와요'},
 scorp2:{n:'화염 전갈',hp:140,spd:82,s:.48,h:120,r:36,dmg:14,ai:'scorp',n5:5,mv:9,heavy:1,fire:1,tip:'불덩이 다섯 개를 던져요'},
 scorp3:{n:'얼음 전갈',hp:140,spd:86,s:.48,h:120,r:36,dmg:12,ai:'scorp',ice:1,mv:9,heavy:1,tip:'얼음을 맞으면 느려져요'},
 gorilla:{n:'철권 고릴라',hp:190,spd:96,s:.52,h:148,r:42,dmg:20,ai:'gorilla',mv:6,heavy:1,tip:'동그라미 밖으로 피하세요'},
 gorilla2:{n:'화산 고릴라',hp:240,spd:100,s:.54,h:152,r:42,dmg:22,ai:'gorilla',ring:1,mv:6,heavy:1,tip:'땅을 치면 파도가 퍼져요'},
 gorilla3:{n:'강철 고릴라',hp:280,spd:110,s:.54,h:152,r:42,dmg:22,ai:'gorilla',hop:2,mv:7,heavy:1,tip:'두 번 연속 뛰어올라요'},
 B1:{n:'철권왕 콩고',spr:'gorilla2',hp:1150,spd:92,s:.96,h:275,r:74,dmg:22,ai:'boss',boss:1,mv:5,heavy:1,moves:['jump','pound','summon','jump3'],sum:['beetle',4],tip:'1판 두목'},
 B2:{n:'돌진왕 라이노',spr:'rhino2',hp:1700,spd:86,s:.92,h:225,r:76,dmg:24,ai:'boss',boss:1,mv:5,heavy:1,fire:1,moves:['charge','ring','charge3','summon'],sum:['beetle2',4],tip:'2판 두목'},
 B3:{n:'독침 여왕 스콜',spr:'scorp3',hp:2300,spd:88,s:.92,h:235,r:74,dmg:24,ai:'boss',boss:1,mv:7,heavy:1,ice:1,moves:['rain','clawrush','spiral','summon'],sum:['mantis',2],tip:'3판 두목'},
 B4:{n:'용광로의 눈',spr:'drone2',hp:2700,spd:80,s:.98,h:330,r:66,dmg:24,ai:'boss',boss:1,fly:1,mv:3,heavy:1,moves:['spiral','sweep','homing','summon','rain'],sum:['gorilla',1],tip:'4판 두목'},
 B5:{n:'장군 스파이크',spr:'boss',hp:4300,spd:104,s:.47,h:265,r:58,dmg:28,ai:'boss',boss:1,mv:4,heavy:1,moves:['drill','claw3','slamring','homing','sweep','summon'],sum:['mantis2',2],tip:'메탈곤 군단의 장군'}};
export const sprOf=k=>FOE[k].spr||k;
export const STAGES=[
 {id:1,n:'습격받은 도심',sub:'저녁 도시',th:'city',time:'도시',joins:null,boss:'B1',
  areas:[[['beetle',4],['beetle',4,'drone',2],['beetle',7]],[['beetle',5,'mantis',1],['drone',3,'beetle2',4],['mantis',2,'drone',3]],[['mantis',2,'beetle3',4],['gorilla',1,'beetle',5],['beetle2',4,'mantis',2,'drone',2]]],
  story:[['jun','외계 로봇 메탈곤이 도시에 나타났다! 폴리스, 출동!'],['police','알겠다, 대장! 시민을 지키겠다.']],mid:[['B1','크하하! 이 도시는 이제 우리 것이다!'],['police','그렇게는 안 된다!']],end:[['jun','잘했어! 소방차 파이어도 합류한대. 이제 합체할 수 있어!']]},
 {id:2,n:'불타는 고속도로',sub:'한밤의 추격전',th:'road',joins:'fire',boss:'B2',
  areas:[[['beetle3',5,'drone',2],['rhino',1,'beetle',5],['mantis',2,'beetle3',5]],[['mantis',3,'drone2',2],['rhino',2,'beetle2',4],['drone2',3,'beetle3',6]],[['rhino2',1,'mantis',3],['drone2',3,'beetle3',5,'rhino',1],['rhino2',2,'mantis2',1,'beetle2',4]]],
  story:[['jun','놈들이 고속도로로 도망친다. 게이지가 차면 합체 명령을 내릴게!'],['police','파이어, 함께 가자! 듀얼 킹의 힘을 보여 주자.']],mid:[['B2','비켜라! 내 뿔에 날아가고 싶으냐!'],['jun','돌진을 피한 다음에 공격해!']],end:[['jun','항구에서 구조 신호가 왔어. 굴착기 로봇 기가 포크래!']]},
 {id:3,n:'얼어붙은 항구',sub:'바다를 지켜라',th:'port',joins:'fork',boss:'B3',
  areas:[[['scorp',2,'beetle3',4],['drone3',2,'mantis',3],['scorp',2,'beetle',8]],[['scorp',2,'rhino',2],['mantis3',3,'drone2',3],['scorp3',2,'beetle3',6]],[['scorp3',2,'beetle2',5],['rhino3',1,'mantis3',3,'drone3',2],['gorilla',2,'scorp3',2,'beetle3',4]]],
  story:[['fork','나는 기가 포크! 힘쓰는 일은 맡겨라.'],['jun','얼굴 버튼을 누르면 로봇을 바꿀 수 있어!']],mid:[['B3','바다도 얼려 주마. 꼼짝 마라!'],['fork','얼음쯤이야 내 버킷으로 부순다!']],end:[['jun','메탈곤이 제철소에서 새 로봇을 만들고 있대. 서두르자!']]},
 {id:4,n:'용광로 제철소',sub:'적의 공장',th:'plant',joins:null,boss:'B4',
  areas:[[['rhino3',1,'scorp2',1,'beetle',5],['gorilla',2,'drone2',3],['mantis2',2,'beetle3',7]],[['mantis2',2,'scorp2',2],['gorilla2',1,'drone3',2,'beetle3',5],['rhino2',1,'scorp3',1,'drone',5]],[['rhino3',2,'mantis2',2],['gorilla2',2,'scorp2',1,'drone2',3],['gorilla2',1,'rhino3',1,'mantis3',2,'beetle2',5]]],
  story:[['police','공장이 뜨겁다. 바닥의 불을 조심해!'],['jun','여기만 멈추면 메탈곤의 로봇 공장은 끝이야!']],mid:[['B4','침입자 발견. 모두 녹여 버린다.'],['fork','눈이 크니 맞히기도 쉽겠군!']],end:[['jun','하늘에 메탈곤 요새가 나타났어. 마지막 싸움이야!']]},
 {id:5,n:'메탈곤 요새',sub:'장군과의 결전',th:'alien',joins:null,boss:'B5',
  areas:[[['mantis2',2,'drone3',3],['gorilla3',1,'beetle3',7],['mantis3',4,'drone2',3]],[['scorp3',2,'rhino3',2],['mantis3',3,'gorilla2',1,'drone2',3],['scorp2',2,'beetle2',7]],[['gorilla3',2,'scorp2',2],['rhino2',2,'mantis2',2,'drone3',3],['gorilla3',1,'rhino3',1,'scorp3',1,'mantis2',2,'drone3',2]]],
  story:[['jun','여기가 장군 스파이크의 요새야. 모두 힘을 모으자!'],['police','지구는 우리가 지킨다!']],mid:[['B5','용케 여기까지 왔구나, 꼬마 대장. 하지만 여기서 끝이다!'],['jun','폴리스, 파이어, 기가 포크! 전원 총공격!']],end:[['B5','분하다... 하지만 메탈곤 대왕님이 곧 오신다...'],['jun','이겼다! 지구 방위대, 최고야!']]}];
export const UPS=[
 {id:'atk',n:'강력 주먹',d:'공격력 25% 증가',ic:'fist',c:'#ff6a4a'},{id:'spd',n:'터보 엔진',d:'이동 속도 12% 증가',ic:'bolt',c:'#4ad0ff'},{id:'heal',n:'긴급 수리',d:'체력 50% 회복, 최대 체력 +25',ic:'heart',c:'#4ae08a'},
 {id:'cd',n:'빠른 충전',d:'기술 대기 시간 20% 감소',ic:'clock',c:'#b48aff'},{id:'chain',n:'번개 마무리',d:'연속 공격 끝에 번개가 퍼짐',ic:'zap',c:'#ffe14a'},{id:'trail',n:'불꽃 대시',d:'대시한 자리에 불길',ic:'fire',c:'#ff8a2a'},
 {id:'pod',n:'미사일 비행체',d:'따라다니며 자동으로 공격',ic:'pod',c:'#8ad0ff'},{id:'shield',n:'에너지 방패',d:'8초마다 공격 한 번 막기',ic:'shield',c:'#5affea'},{id:'drain',n:'부품 흡수',d:'적을 쓰러뜨리면 체력 3 회복',ic:'gear',c:'#8aff9a'},
 {id:'crit',n:'약점 조준',d:'치명타 확률 20% 증가',ic:'aim',c:'#ff5a8a'},{id:'gauge',n:'합체 충전기',d:'합체 게이지 50% 빨리 참',ic:'link',c:'#ffc12e'},{id:'orbit',n:'회전 톱날',d:'톱날 두 개가 주위를 돎',ic:'saw',c:'#d0d8e8'},{id:'range',n:'긴 팔',d:'공격 범위 18% 증가',ic:'range',c:'#ff9ad0'}];
export const SUP={
 medi:{n:'메디',t:'구급차',d:'체력 45% 회복',cd:26,need:1,v:'medi'},racer:{n:'레이서',t:'레이싱카',d:'적을 들이받고 6초 동안 빨라짐',cd:20,need:2,v:'racer'},
 jet:{n:'제트',t:'전투기',d:'한 줄로 폭격',cd:22,need:3,v:'jet'},copter:{n:'콥터',t:'구조 헬기',d:'물을 뿌려 적을 멈춤',cd:24,need:4,v:'copter'}};
export const CARS=[['police','폴리스','경찰차','빠르고 날렵한 첫 번째 대원',0],['fire','파이어','소방차','폴리스와 합체해 듀얼 킹이 됨',1],['medi','메디','구급차','전투 중 달려와 치료',1],['racer','레이서','레이싱카','적을 들이받는 속도왕',2],['fork','기가 포크','굴착기','버킷으로 땅을 뒤집는 힘왕',2],['jet','제트','전투기','하늘에서 폭격 지원',3],['copter','콥터','구조 헬기','물을 뿌려 적을 멈춤',4],['dump','기가 덤프','덤프트럭','정식판에서 합류',99],['mixer','기가 믹서','레미콘','정식판에서 합류',99],['dozer','기가 도저','불도저','정식판에서 합류',99]];
