# 달그늘 소스

`moon/`에 올라가 있는 파일은 이 폴더의 소스를 묶은 결과입니다. 고칠 때는 여기를 고친 뒤 다시 묶어 올립니다.

## 작업 폴더 만들기

원래 작업 위치는 `/home/claude/game`입니다. 도구 일부가 이 경로를 그대로 씁니다.

1. `src/`의 `js css tools index.html manifest.json avatar.html scene.html`을 `/home/claude/game`에 복사
2. `moon/`의 `img snd bk js/av js/ch`를 같은 자리에 복사
3. three.js 0.180의 `three.module.min.js`, `three.core.min.js`, `LICENSE`를 `/home/claude/game/lib`에 넣기
4. 인물 재료(CC0): `makehumancommunity/makehuman`은 `/home/claude/ext/makehuman`, 머리카락과 속눈썹 프록시는 `/home/claude/ext/mhproxies`
5. `/tmp/esb`에 `npm install esbuild`

## 묶어서 올리기

`python3 tools/build.py <나갈 폴더>` → 결과로 `moon/`을 바꾼다(`moon/src`는 남긴다). 파일마다 `?v=` 표시가 붙어 바뀐 파일만 새로 받는다.

## 만드는 도구

| 파일 | 만드는 것 |
|---|---|
| `tex3.py` | 벽과 바닥 그림 11종과 올록볼록 정보(`img/<이름>.webp`, `img/n_<이름>.webp`), 때와 얼룩(`img/grime.webp`) |
| `decal.py`, `words.json` | 벽과 바닥의 흔적 모음(`img/decal.webp`): 손자국, 금, 곰팡이, 종이, 글씨 |
| `head2.py` | 여자 주인공 머리, 얼굴 그림, 머리 모양 6종, 앞머리 |
| `headb.py` | 남자 주인공 머리, 얼굴 그림, 머리 모양 5종, 앞머리 |
| `tailor.py` | 교복 조끼, 재킷, 리본, 주름치마, 바지, 책가방 |
| `wardrobe.py` | 후드티, 패딩, 니트, 야구 점퍼, 청바지, 조거, 치마, 신발, 토끼 가방, 크로스백, 손 |
| `g4/ghosts.py` | 톱장승과 귀신 전부. `gcc -O3 -march=native -ffast-math g4/ao.c -o g4/ao -lm` 뒤에 `python3 g4/ghosts.py mask pool …`. `mk_<이름>`이 한 명씩 만든다. 결과는 `js/ch/g_<이름>.js`(모양)와 `img/g_<이름>_f/_n/_e.webp`(얼굴 그림, 굴곡, 눈), `img/c_g_<이름>.webp`(옷) |
| `g4/lib.py` | 위에서 쓰는 것: 비명 지르는 얼굴, 이빨, 귀까지 찢어진 입, 젖은 머리카락, 주름진 천, 갈라진 석고, 그늘(`ao.c`) |
| `make_chars.py`, `chars.py`, `hero2.py`, `ghosts2.py`, `ghosts3.py` | 인체의 바탕과 자세. `ghosts2.py`, `ghosts3.py`는 전에 쓰던 귀신 |
| `tex4.py`, `atlas3.py` | 챕터 2부터 쓰는 벽과 바닥(장판, 벽지, 에폭시, 타일 등), 둘째 소품 그림(`img/atlas2.webp`: 달력, 아이 그림, 약병 등) |
| `g4/ghosts5.py`, `ghosts6.py`, `ghosts7.py` | 챕터 2, 3, 4의 귀신. 같은 방식으로 `python3 g4/ghosts5.py cart seat …` |
| `tex.py`, `tex2.py` | 벽, 소품, 표지판 그림(`tex2.py`는 3~5층에서 더한 그림과 방 이름) |
| `bakez.sh <구역> <표본 수>` | 미리 계산한 빛. 벽이나 가구를 바꾸면 그 구역만 다시(표본 40에 10~25분) |
| `sound.py`, `sound2.py` | 음악과 효과음 |
| `voice.py`, `voice2.py`, `voice3.py` | 모든 대사의 음성. `voice2.py`는 잡힐 때의 비명과 깨어날 때의 말, `voice3.py`는 챕터 2~4(`snd/voice3.mp3`~`voice5.mp3`, 챕터마다 따로 받는다) |
| `lips.py` | 음성을 듣고 대사마다 입 모양을 적은 `js/lips.js` |
| `hunt.py` | 사진 찍을 때 음악의 재료(활 긋는 소리, 북, 길게 깔리는 소리). `snd/hunt.mp3`와 `js/huntmap.js` |
| `hands.py` | 힘 뺀 손과 물건을 쥔 손 |
| `mocap/make.py` | 실제 사람의 동작 기록(CMU)에서 걷기, 뛰기, 살살 걷기, 움크리기, 둘러보기, 기어가기 등을 잘라 `bk/mo.bin`으로. 원본 BVH는 GitHub의 una-dinosauria/cmu-mocap에서 `/home/claude/mocap/repo`로 받는다 |

## 챕터와 구역

`js/chapters.js`가 챕터마다 쓰는 구역과 이름을 정한다. `LAST`는 공개된 마지막 챕터로, `build.py`는 `LAST`까지의 파일만 묶는다. 챕터마다 다른 진행과 이야기는 `js/ch2.js`, `ch3.js`, `ch4.js`에 있고 공통 진행은 `js/chapter.js`가 맡는다.

학교는 한 번에 한 구역만 불러온다. 방, 벽, 문, 가구, 숨을 곳, 저장하는 곳, 귀신 자리는 모두 `js/zones.js`에 글자로 적혀 있다.

| 번호 | 구역 | 빛 파일 |
|---|---|---|
| 1 | 1층과 2층 | `img/lm.jpg`, `bk/b1.bin` |
| 2 | 3층과 4층 | `img/lm2.jpg`, `bk/b2.bin` |
| 3 | 5층 | `img/lm3.jpg`, `bk/b3.bin` |
| 4 | 운동장(`yard.js` 배경에 `field.js`가 문과 놀이기구를 더함) | 없음 |
| 5~7 | 아파트: 지하 주차장과 1층, 7층과 8층, 없는 층과 옥상(`zones2.js`, 가구 `props2.js`) | `img/lm5.jpg`~, `bk/b5.bin`~ |
| 8~10 | 병원: 1층과 2층, 지하, 3층과 4층(`zones3.js`, 가구 `props3.js`) | `img/lm8.jpg`~, `bk/b8.bin`~ |
| 11, 12 | 공원과 옛 묘지(`zones4.js`, 가구 `props4.js`, 풍경 `park.js`) | 없음(달빛을 바로 계산) |

- `level.js`의 `use(번호)`가 구역을 바꾸고 `nav.js`의 `build()`가 길을 다시 만든다
- `plan.js`: 한 판의 귀신 여덟 명을 고른다. `chapter.js`: 승강기, 방송, 쪽지, 교문, 결말
- `js/park.js`: 챕터 4의 두 구역(공원, 묘지)은 구운 빛 없이 그 자리에서 땅, 나무, 물, 달빛을 만든다. 가구는 `js/props4.js`, 글씨가 있는 그림(안내도, 비석)은 둘째 소품 그림에서 온다
- `js/zkit.js`: 구역을 글자로 적을 때 쓰는 도구. `js/more.js`: 챕터 2~4 귀신의 특별한 움직임. `js/acts.js`: 이야기 장면의 카메라와 배우
- `test/zcheck.mjs 1,2,3,4`: 숨을 곳, 서랍, 저장하는 곳, 귀신 자리에 갈 수 있는지 검사

## 시험

`test/play.py <스크립트> 891x411`은 원본, `test/playd.py`는 묶은 파일로 시험한다. `t8.py`는 자동으로 한 판을 끝까지 하고, `t13.py`는 첫 시작 장면, `t18.py`와 `t19.py`는 주인공과 귀신 모습을 찍는다. `full.py`와 `bot2.js`는 챕터 1을 처음부터 끝까지 자동으로 한다. `sv3.py`는 구역마다 저장하고 불러온다. `full5.py`와 `bot5.js`는 어느 챕터든 처음부터 끝까지 자동으로 한다(`C=2 Z=5 BOT=bot5 OPT='{"lamp":2}'`). `svc.py`는 챕터 2부터의 저장과 불러오기. `sw.py`는 저장과 인터넷 없는 시작을 본다.

## 동작과 무서움

| 파일 | 하는 일 |
|---|---|
| `js/mocap.js` | 동작 기록 재생(발걸음에 맞춰 돌리기, 동작 사이를 부드럽게 잇기) |
| `js/gait.js` | 발이 바닥에 붙어 있게 하는 걷기, 계단, 방향 전환 |
| `js/sway.js` | 머리카락, 치마, 가방의 흔들림 |
| `js/scare.js` | 귀신마다 제한 시간(`LIMIT`), 달그늘, 놀래키는 장면, 뒤로 갈수록 잦아지는 위기 |
| `js/stalker.js` | 톱장승의 시야, 속도, 숨은 곳 뒤지기 |
| `gview.html`, `sview.html` | 귀신 한 명, 톱장승을 등불 아래에서 보는 시험 화면. `test/gv.py`, `test/sv.py`가 여러 장을 한 번에 찍는다 |

### 놀래키는 장면(`js/scare.js`)

`glimpse` 복도 끝에 잠깐, `cross` 가로질러 뛰기, `peer` 문틀 옆으로 고개 내밀기, `beam` 전등이 꺼졌다 켜지면 앞에 서 있음, `eyes` 어둠 속의 두 눈, `hands` 유리창에 찍히는 손자국, `opened` 문을 열면 바로 앞에(한 밤에 세 번까지), `behind` 등 뒤 발소리, `rattle` 사물함, `door` 저절로 움직이는 문, `call` 부재중 전화, `face` 휴대폰 화면에만, `flashes` 운동장의 번개. 큰 것 앞에서는 음악이 1초쯤 끊긴다(`hush`). 다음 장면까지의 간격은 `this.sc`.

귀신의 얼굴만 어둠 속에서 떠오르게 하는 빛은 `js/ghosts.js`의 `GLOOM`과 `phoneOnly()`.

## 서 있을 때와 움크렸을 때

버튼은 `game.js`의 `duck()`이 켜고 끈다. 판정은 `P.mode==='crouch'`로 나눈다.

| 판정 | 서 있을 때 | 움크렸을 때 | 위치 |
|---|---|---|---|
| 톱장승 눈에 띄는 거리(전등 끔 / 켬) | 10m / 14.8m | 6.6m / 10.2m, 알아채는 속도 0.55배 | `stalker.js` `range()`, `sight()` |
| 낮은 가구(반수납장, 책장, 책상, 화분) | 가려 주지 못함 | 뒤에 있으면 안 보임. 전등이나 휴대폰 불빛이 새면 들킴 | `nav.js` `shield()`, `stalker.js` `open()`, `sight()` |
| 낮은 가구 뒤를 뒤지기 | | 톱장승이 가구 위로 몸을 숙여 내려다봄. 움직이거나 불을 켜면 들킴. 가끔 가구를 돌아서 옴 | `stalker.js` `loom()`, 상태 `peek`과 `round`, `game.js` `G.loom` |
| 쫓아오는 귀신 | 계속 쫓아옴 | 낮은 가구 뒤에 5초쯤 있으면 놓침(바닥을 기는 셋째 줄 3번과 천장의 사서는 빼고) | `ghosts.js` `this.hd` |
| 톱 | 바로 잡힘 | 한 번은 머리 위로 지나감, 8초 안에 다시 오면 잡힘 | `stalker.js` `swing()` |
| 귀신의 손 | 바로 잡힘 | 한 번 지나감(배식원 2번, 거꾸로 사서 3번). 셋째 줄 3번은 더 멀리서 잡고, 가까이 왔을 때 나오는 ‘뛰어넘기’로 넘을 수 있음 | `ghosts.js` `reach()`, 귀신마다 `miss`와 `hit` |
| 발소리와 함정 | 걷기 3.5m, 뛰기 16m | 없음 | `game.js` `move()` |

반수납장은 `props.js`의 `half()`, 놓는 자리는 `zones.js`의 구역마다 마지막에 모아 적었다. 종류 `s`: b 책, s 신발, c 문 달린 장, m 식판, p 화분. 자리를 바꾸면 빛을 다시 계산해야 한다.

시험: `loom.py`(들여다보는 장면), `crouchA.py`(시야, 가구, 톱), `crouchD.py`(귀신 열셋), `lowview.py`와 `hud5.py`(화면), `hints.py`(처음 한 번 나오는 안내), `bot4.js`(움크리고 뛰어넘으며 챕터 1을 끝까지).

## 몸짓, 표정, 연출

| 파일 | 하는 일 |
|---|---|
| `js/acting.js` | 시선(눈, 머리, 가슴 순서로 돈다), 움찔하기, 손짓, 물건에 손 대기, 손에 든 카메라의 흔들림 |
| `js/feel.js` | 게임 중 주인공이 보는 곳, 표정, 숨, 문과 서랍에 대는 손, 전등 속 먼지 |
| `js/fx.js` | 입김, 먼지, 떠나는 귀신의 빛 |
| `js/face.js` | 눈, 눈썹, 입을 그리는 얼굴. 기분은 `mood()`, 말할 때 입은 `say()` |
| `js/hunt.js` | 사진 찍을 때의 음악. 녹음한 한 곡이 아니라 박자마다 이어 붙여서 고리가 차고 귀신이 다가올수록 빨라진다 |
| `game.js` | `shriek()` 잡히기 직전의 비명, `risen()` 바닥에서 깨어나기, `bye()` 이름을 돌려받은 귀신의 인사, `meet()` 톱장승과 처음 눈이 마주칠 때 |

- 음악의 단계(`hunt()`의 첫 값): 1 이 방에 귀신이 있다, 2 귀신이 눈치챘다(0~1로 빨라짐), 3 찍었다, 달아나자, 4 톱장승에게 쫓긴다, 5 휴대폰에 아무것도 없다
- 촬영 속도: 초점 고리는 `game.js`의 `FAST`, 귀신이 기다려 주는 시간은 `ghosts.js`의 `HURRY`
- 짧은 장면의 불빛 두 개(`CL`)는 구역을 불러올 때 미리 준비해서 장면이 시작될 때 화면이 멈추지 않는다

시험: `film.py`에 `SCF=film_p.py SCN=<장면>`을 주면 게임 속 짧은 장면을 연속 사진으로 찍는다. `faces.py`는 표정표, `endf.py`는 결말, `story2.py`는 도입부의 정한 순간, `hunt_t.py`는 음악을 파일로 뽑기, `huntlive.py`는 게임 안에서 음악의 상태와 크기를 잰다.

## 낡은 학교 (2026년 12월 25일)

- `js/world.js`의 `decay(값)`: 0이면 멀쩡한 학교, 1이면 저주 뒤의 낡은 학교. 도입부는 `.10`으로 시작하고 불이 꺼질 때 `1`이 된다
- `js/decals.js`: 구역마다 흔적을 놓는다. 자리는 구역 번호로 정해져 늘 같다
- `js/weather.js`: 바깥(첫 화면, 도입부, 운동장)의 벽돌, 젖은 바닥에 비친 학교, 낮은 안개, 깨진 창과 마른 덩굴
- `js/avatar.js`의 `LIT`, `CR`: 아이들의 살빛, 머리 윤기, 옷 주름

## 전등과 톱장승 (`js/stalker.js`의 `glare()`)

| 상황 | 거리 | 반응 |
|---|---|---|
| 불빛이 몸에 닿음(등 뒤라도) | 17m | 0.3~0.6초 안에 돌아봄, 보이면 추격 |
| 전등이 그의 눈에 보임 | 21m | 0.4~0.7초 뒤 그 자리로 옴 |
| 그의 앞 벽이나 바닥에 불빛이 비침 | 9.5m | 비친 곳을 보러 감(유인할 수 있음) |

들키는 동안 전등 버튼에 붉은 테두리(`.rb.seen`)가 생긴다. 한 번 잡힌 뒤 잠시(`easy`)는 몸에 직접 닿은 불빛만 알아챈다. 시험은 `glare.py`.

## 화질

- `game.js`의 `AQ`, `auto()`: 90장마다 속도를 보고 선명도를 한 단계씩 내리거나 올린다. 0.17초가 넘는 멈춤(방 불러오기)은 세지 않는다. 시험은 `auto.py`, 화면 한 장을 그리는 비용은 `gpu.py`, `gpu2.py`
- `js/lean.js`: 같은 화면을 싸게 그리는 고침. 빛이 닿지 않는 곳의 계산과 그림자 가운데의 계산을 뺀다
- 때, 구운 빛처럼 흐릿한 그림에는 `anisotropy`를 1로 둔다. 4로 두면 보이는 차이 없이 20%쯤 느려진다

## 챕터 2~4 시험

모두 `play3.py`로 부른다. `PT`는 포트, `ROOT`는 게임 폴더, `C`는 챕터, `Z`는 구역이다.

| 파일 | 하는 일 |
|---|---|
| `full5.py`, `bot5.js`, `ways.js` | 한 챕터를 자동으로 끝까지 한다. `OPT='{"lamp":0}'` 전등 끔, `1` 필요할 때만, `2` 늘 켬 |
| `look.py`, `rv.mjs` | 정한 자리에서 본 모습. `rv.mjs`는 한 구역의 모든 방 자리를 만들어 준다 |
| `gp.py`, `vid.py`, `grb.py` | 귀신을 휴대폰으로 본 모습, 시간 정지 영상, 잡히는 순간의 얼굴 |
| `scene.py`, `end4.py` | 이야기 장면을 정한 순간마다 찍는다 |
| `svc.py`, `svg.py` | 세이브하고 불러오기, 불러온 뒤 출구가 열리는지 |
| `pkc2.py`, `finc.py`, `chpg.py` | 묶은 파일에서 챕터 고르기, 끝 화면 |

한 장만 그리는 시험에서 몸이 한 장 전 자리에 보이던 문제는 `game.js`에서 `R.render`를 감싸 고쳤다(그림자 계산이 뼈 갱신 번호를 먼저 써 버린다).
