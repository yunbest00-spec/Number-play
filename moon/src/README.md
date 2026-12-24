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
| `head2.py` | 여자 주인공 머리, 얼굴 그림, 머리 모양 6종, 앞머리 |
| `headb.py` | 남자 주인공 머리, 얼굴 그림, 머리 모양 5종, 앞머리 |
| `tailor.py` | 교복 조끼, 재킷, 리본, 주름치마, 바지, 책가방 |
| `wardrobe.py` | 후드티, 패딩, 니트, 야구 점퍼, 청바지, 조거, 치마, 신발, 토끼 가방, 크로스백, 손 |
| `make_chars.py`, `ghosts2.py`, `ghosts3.py`, `chars.py`, `hero2.py` | 톱장승과 귀신(`ghosts3.py`는 배식원과 커튼콜) |
| `tex.py`, `tex2.py` | 벽, 소품, 표지판 그림(`tex2.py`는 3~5층에서 더한 그림과 방 이름) |
| `bakez.sh <구역> <표본 수>` | 미리 계산한 빛. 벽이나 가구를 바꾸면 그 구역만 다시(표본 40에 10~25분) |
| `sound.py`, `sound2.py` | 음악과 효과음 |
| `voice.py` | 모든 대사의 음성 |
| `hands.py` | 힘 뺀 손과 물건을 쥔 손 |
| `mocap/make.py` | 실제 사람의 동작 기록(CMU)에서 걷기, 뛰기, 살살 걷기, 움크리기, 둘러보기, 기어가기 등을 잘라 `bk/mo.bin`으로. 원본 BVH는 GitHub의 una-dinosauria/cmu-mocap에서 `/home/claude/mocap/repo`로 받는다 |

## 학교의 구역

학교는 한 번에 한 구역만 불러온다. 방, 벽, 문, 가구, 숨을 곳, 저장하는 곳, 귀신 자리는 모두 `js/zones.js`에 글자로 적혀 있다.

| 번호 | 구역 | 빛 파일 |
|---|---|---|
| 1 | 1층과 2층 | `img/lm.jpg`, `bk/b1.bin` |
| 2 | 3층과 4층 | `img/lm2.jpg`, `bk/b2.bin` |
| 3 | 5층 | `img/lm3.jpg`, `bk/b3.bin` |
| 4 | 운동장(`yard.js` 배경에 `field.js`가 문과 놀이기구를 더함) | 없음 |

- `level.js`의 `use(번호)`가 구역을 바꾸고 `nav.js`의 `build()`가 길을 다시 만든다
- `plan.js`: 한 판의 귀신 여덟 명을 고른다. `chapter.js`: 승강기, 방송, 쪽지, 교문, 결말
- `test/zcheck.mjs 1,2,3,4`: 숨을 곳, 서랍, 저장하는 곳, 귀신 자리에 갈 수 있는지 검사

## 시험

`test/play.py <스크립트> 891x411`은 원본, `test/playd.py`는 묶은 파일로 시험한다. `t8.py`는 자동으로 한 판을 끝까지 하고, `t13.py`는 첫 시작 장면, `t18.py`와 `t19.py`는 주인공과 귀신 모습을 찍는다. `full.py`와 `bot2.js`는 챕터 1을 처음부터 끝까지 자동으로 한다. `sv3.py`는 구역마다 저장하고 불러온다. `sw.py`는 저장과 인터넷 없는 시작을 본다.

## 동작과 무서움

| 파일 | 하는 일 |
|---|---|
| `js/mocap.js` | 동작 기록 재생(발걸음에 맞춰 돌리기, 동작 사이를 부드럽게 잇기) |
| `js/gait.js` | 발이 바닥에 붙어 있게 하는 걷기, 계단, 방향 전환 |
| `js/sway.js` | 머리카락, 치마, 가방의 흔들림 |
| `js/scare.js` | 귀신마다 제한 시간(`LIMIT`), 달그늘, 놀래키는 장면, 뒤로 갈수록 잦아지는 위기 |
| `js/stalker.js` | 톱장승의 시야, 속도, 숨은 곳 뒤지기 |
| `gview.html` | 귀신 한 명을 등불 아래에서 보는 시험 화면 |

## 서 있을 때와 움크렸을 때

버튼은 `game.js`의 `duck()`이 켜고 끈다. 판정은 `P.mode==='crouch'`로 나눈다.

| 판정 | 서 있을 때 | 움크렸을 때 | 위치 |
|---|---|---|---|
| 톱장승 눈에 띄는 거리(전등 끔 / 켬) | 10m / 14.8m | 6.6m / 10.2m, 알아채는 속도 0.55배 | `stalker.js` `range()`, `sight()` |
| 낮은 가구 | 가려 주지 못함 | 높이 0.7m가 넘는 가구 뒤면 안 보임 | `stalker.js` `open()`, `nav.js` `sees(…, all)` |
| 톱 | 바로 잡힘 | 한 번은 머리 위로 지나감, 8초 안에 다시 오면 잡힘 | `stalker.js` `swing()` |
| 귀신의 손 | 바로 잡힘 | 한 번 지나감(배식원 2번, 거꾸로 사서 3번). 셋째 줄 3번은 더 멀리서 잡고, 점프로 넘을 수 있음 | `ghosts.js` `reach()`, 귀신마다 `miss`와 `hit` |
| 발소리와 함정 | 걷기 3.5m, 뛰기 16m | 없음 | `game.js` `move()` |

시험: `crouchA.py`(시야, 가구, 톱), `crouchD.py`(귀신 열셋), `lowview.py`와 `hud5.py`(화면), `hints.py`(처음 한 번 나오는 안내), `bot4.js`(움크리고 뛰어넘으며 챕터 1을 끝까지).
