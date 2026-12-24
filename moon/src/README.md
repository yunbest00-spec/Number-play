# 달그늘 소스

`moon/`에 올라가 있는 파일은 이 폴더의 소스를 묶은 결과입니다. 고칠 때는 여기를 고친 뒤 다시 묶어 올립니다.

## 작업 폴더 만들기

원래 작업 위치는 `/home/claude/game`입니다. 도구 일부가 이 경로를 그대로 씁니다.

1. `src/`의 `js css tools index.html manifest.json avatar.html scene.html`을 `/home/claude/game`에 복사
2. `moon/`의 `img snd js/av js/ch`를 같은 자리에 복사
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
| `make_chars.py`, `ghosts2.py`, `chars.py`, `hero2.py` | 톱장승과 귀신 |
| `tex.py` | 벽, 소품, 표지판 그림 |
| `bake.mjs`, `bake.c`, `bake_out.py` | 미리 계산한 빛(벽을 바꿨을 때만, 10~20분) |
| `sound.py` | 음악과 효과음 |

## 시험

`test/play.py <스크립트> 891x411`은 원본, `test/playd.py`는 묶은 파일로 시험한다. `t8.py`는 자동으로 한 판을 끝까지 하고, `t13.py`는 첫 시작 장면, `t18.py`와 `t19.py`는 주인공과 귀신 모습을 찍는다. `sw.py`는 저장과 인터넷 없는 시작을 본다.
