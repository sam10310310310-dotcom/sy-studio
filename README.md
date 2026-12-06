# SY STUDIO

네 개의 상영관, 하나의 방송국. — 한국어로 깊게, 무언어로 넓게.

SY STUDIO의 공식 웹사이트입니다. GitHub Pages로 배포되며, 별도 빌드 없이 정적 파일로 동작합니다.

- 사이트: https://sam10310310310-dotcom.github.io/sy-studio/

## 채널

| 채널 | 이름 | 핸들 | 편성 (KST) | 채널 주소 |
|---|---|---|---|---|
| CH 01 | SY 시네마 | @SY시네마 | 매일 18:00 | https://www.youtube.com/channel/UCTBbLW1uMu4uUW0E-PaZ9ng |
| CH 02 | SY 비즈니스 | @SY비즈니스 | 평일 20:30 본편 · 20:45 쇼츠 | https://www.youtube.com/channel/UCq0125WdzNcMt5MdoaAu5gw |
| CH 03 | SY 10초 | @SY10seconds | 매일 08:00 · 수·토 23:00 | https://www.youtube.com/channel/UCr8BV7o6IZ-FdIN7EZlhkbQ |
| CH 04 | SY 수면 시네마 | @SYSleepCinema | 매일 11:00 (= 21:00 EST) | https://www.youtube.com/channel/UCQ9f4FIrpnQIwbxORzqhGrA |

## 파일

| 파일 | 내용 |
|---|---|
| `index.html` | 페이지 본문 (KR 기본, `data-en` 속성에 영문 문안) |
| `styles.css` | 미드나잇 잉크 · 앤티크 골드 다크 시네마 UI |
| `app.js` | 채널 설정(`CHANNELS`), 편성표 데이터(`SCHEDULE`), KR/EN 전환 |
| `assets/` | 포스터 · 배너 · 채널별 포스터 컷 · 파비콘 |

## 고치는 곳

- **채널 주소·핸들**: `app.js`의 `CHANNELS` 객체. 페이지 안의 모든 채널 링크와 핸들이 여기서 채워집니다.
- **편성표**: `app.js`의 `SCHEDULE` 배열 (요일·시간대·프로그램명).
- **문안**: `index.html`의 `data-en` 속성이 영문, 태그 안의 글이 국문입니다.

© 2026 SY STUDIO
