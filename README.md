# SY STUDIO

여섯 개의 상영관, 네 개의 글로벌 채널 — 한국어로 깊게, 무언어로 넓게.

SY STUDIO의 공식 웹사이트입니다. GitHub Pages로 배포되며, 별도 빌드 없이 정적 파일로 동작합니다.

- 사이트: https://sam10310310310-dotcom.github.io/sy-studio/

## 채널

| 채널 | 이름 | 핸들 | 편성 (KST) | 채널 주소 |
|---|---|---|---|---|
| CH 01 | SY 시네마 | @SY시네마 | 매일 18:00 | https://www.youtube.com/channel/UCTBbLW1uMu4uUW0E-PaZ9ng |
| CH 02 | SY 비즈니스 | @SY비즈니스 | 평일 20:30 본편 · 20:45 쇼츠 | https://www.youtube.com/channel/UCq0125WdzNcMt5MdoaAu5gw |
| CH 03 | SY 10초 | @SY10seconds | 매일 08:00 · 수·토 23:00 | https://www.youtube.com/channel/UCr8BV7o6IZ-FdIN7EZlhkbQ |
| CH 04 | SY 수면 시네마 | @SYSleepCinema | 매일 11:00 (= 21:00 EST) | https://www.youtube.com/channel/UCQ9f4FIrpnQIwbxORzqhGrA |
| CH 05 | SY 스타 아카이브 | @SYStarArchive | 새 기록이 나올 때마다 | https://www.youtube.com/channel/UCAHJJUwmkrHCFYDC9Mv7dyQ |
| CH 06 | SY 패션 아카이브 | @SYFashionArchive | 새 이야기가 나올 때마다 | https://www.youtube.com/channel/UCX1aumPhk2g0umAz_gKI4hw |
| G1 | SY Black Ledger US | @SYBlackLedger | 글로벌 · 미국 | https://www.youtube.com/channel/UCnXv6MMzFD54a2e-5BjVpHA |
| G2 | SY Japan | @SYJapanStudio | 글로벌 · 일본 | https://www.youtube.com/channel/UC2LXcavZW7vAOQSCPc4pgFA |
| G3 | SY Hindi | @SYHindiStudio | 글로벌 · 인도 | https://www.youtube.com/channel/UC0JsOY3ZYj4BHMAUMoRJsOg |
| G4 | SY 中文 | @SYChineseStudio | 글로벌 · 중화권 | https://www.youtube.com/channel/UCnB5sCWuPI7iW3n9XwZaVaw |

## 파일

| 파일 | 내용 |
|---|---|
| `index.html` | 페이지 본문 (KR 기본, `data-en` 속성에 영문 문안) |
| `styles.css` | 미드나잇 잉크 · 앤티크 골드 다크 시네마 UI |
| `app.js` | 채널 설정(`CHANNELS`), 편성표 데이터(`SCHEDULE`), KR/EN 전환 |
| `assets/` | 포스터 · 배너 · 채널별 포스터 컷 · 파비콘 · 음원(`assets/audio/`) |
| `blog/` | SEO 블로그 — `posts.json` + `content/` → `build.py`로 생성. [blog/README.md](blog/README.md) |
| `music/` | 1~3호곡 가사 · 음원 재생 페이지 |
| `quiz/` | 결정퀴즈 웹 버전 (10일 30문항) |
| `content.css` | 블로그 · 소개 · 문의 · 음악 페이지 공용 스타일 |
| `de/` · `es/` · `lang.css` | G7 SY Deutsch · G6 SY Español 검색 랜딩 — 공식몰 가격 비교·FAQ(JSON-LD), 현지어 전용 스타일 |
| `about.html` · `privacy.html` · `contact.html` | 소개 · 개인정보처리방침 · 문의 (AdSense 정책 필수 페이지) |
| `ads.txt` · `robots.txt` · `sitemap.xml` | AdSense 게시자 확인, 크롤러 안내, 사이트맵 |

## 고치는 곳

- **채널 주소·핸들**: `app.js`의 `CHANNELS` 객체. 페이지 안의 모든 채널 링크와 핸들이 여기서 채워집니다.
- **편성표**: `app.js`의 `SCHEDULE` 배열 (요일·시간대·프로그램명).
- **문안**: `index.html`의 `data-en` 속성이 영문, 태그 안의 글이 국문입니다.
- **블로그 글**: `blog/posts.json` + `blog/content/<slug>.html`을 고치고 `python3 blog/build.py`. [blog/README.md](blog/README.md)

© 2026 SY STUDIO
