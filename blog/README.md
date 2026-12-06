# SY STUDIO 블로그 — 구조와 운영

라이브: <https://sam10310310310-dotcom.github.io/sy-studio/blog/>

정적 사이트입니다. 빌드 도구 없이 Python 3 표준 라이브러리만 씁니다.

## 파일 구조

| 경로 | 역할 | 수정 |
|---|---|---|
| `blog/posts.json` | 글 메타데이터(제목·날짜·채널·태그·FAQ·이미지) + 사이트 설정 | 직접 수정 |
| `blog/content/<slug>.html` | 글 본문 조각(HTML). `<html>`/`<head>` 없이 본문만 | 직접 수정 |
| `blog/build.py` | 생성기. 메타데이터 + 본문 → 페이지·피드·사이트맵 | 필요할 때만 |
| `blog/index.html` | 블로그 목록 | **생성물 — 직접 수정 금지** |
| `blog/posts/<slug>.html` | 글 페이지 | **생성물 — 직접 수정 금지** |
| `blog/feed.xml` | RSS 2.0 | **생성물** |
| `sitemap.xml` | 사이트 전체 사이트맵(루트) | **생성물** |
| `content.css` | 블로그·소개·문의·음악 페이지 공용 스타일 | 직접 수정 |

## 새 글 발행 (유튜브 업로드 연동)

```bash
cd sy-studio-deploy
git pull --rebase

# 1) 뼈대 생성 + posts.json 자동 등록
python3 blog/build.py new \
  --title "10s K-Race #002 — Busan Harbor (Pick a color)" \
  --slug "2026-12-07-ch03-race-002" \
  --channel ch03 \
  --summary "부산항을 달리는 두 번째 K-레이스. 다섯 색 중 하나를 고르고 10초 뒤 결과를 본다." \
  --video https://youtu.be/VIDEO_ID \
  --category "쇼츠 전략" \
  --tags "SY 10초, K-레이스, 부산, 쇼츠"

# 2) blog/content/<slug>.html 을 1,500자 이상으로 채우고,
#    blog/posts.json 의 faq / tags / category / excerpt 를 다듬는다.

# 3) 다시 빌드
python3 blog/build.py

# 4) 배포
git add -A && git commit -m "blog: <제목>" && git push
```

발행 후 1~2분 안에 `https://sam10310310310-dotcom.github.io/sy-studio/blog/posts/<slug>.html` 이
HTTP 200으로 열리는지 확인합니다.

## 글 본문에서 쓸 수 있는 클래스

| 클래스 | 용도 |
|---|---|
| `<div class="callout">` + `<p class="label">이 글의 핵심</p>` + `<ul>` | 글 상단 요약 상자 |
| `<div class="note">` | 보충 설명·원칙 안내 |
| `<div class="link-cards">` + `<a class="link-card"><b>제목</b><span>설명</span></a>` | 채널·음원·미니앱 링크 카드 |
| `<div class="embed"><iframe …>` | 유튜브 임베드(16:9) |
| `<table>` | 사양·비교 표 |
| `<blockquote>` | 인용·가사 |

`<h2 id="...">` 는 본문 목차(사이드바)에 자동으로 들어갑니다. id는 영문 소문자로 붙입니다.
FAQ는 본문에 쓰지 않고 `posts.json`의 `faq` 배열에 넣으면 화면과 JSON-LD(`FAQPage`)에 함께 반영됩니다.

## 자동으로 붙는 것

- `<head>`: canonical, description, OpenGraph, Twitter card, `google-adsense-account`, AdSense 스크립트
- JSON-LD: `Article` + `BreadcrumbList` (+ `FAQPage`)
- 본문: 목차, 읽는 시간, 채널 배지, 관련 글 3편, 태그
- `sitemap.xml` / `blog/feed.xml` 갱신

## AdSense

- 게시자 ID: `pub-1526933786067611` (`ca-pub-1526933786067611`)
- `ads.txt`는 사이트 루트에 있습니다. 다만 GitHub Pages **프로젝트 사이트**라서 실제 도메인 루트는
  `sam10310310310-dotcom.github.io/ads.txt`이고, 이 저장소는 `/sy-studio/ads.txt`를 제공합니다.
  AdSense가 도메인 루트의 ads.txt를 읽으려면 `sam10310310310-dotcom.github.io` 저장소가 필요합니다.
- 광고는 자동 광고로 동작합니다. 고정 광고 단위를 쓰려면 `blog/build.py`의 `ADSENSE_SLOT`에
  AdSense에서 만든 `data-ad-slot` 값을 넣고 다시 빌드합니다.
