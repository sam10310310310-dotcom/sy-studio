#!/usr/bin/env python3
"""SY STUDIO blog builder.

Single source of truth:
  blog/posts.json            post metadata (title, date, channel, tags, FAQ ...)
  blog/content/<slug>.html   article body fragment (HTML, no <html>/<head>)

Generated files (never edit by hand):
  blog/index.html            blog home / post list
  blog/posts/<slug>.html     article pages
  blog/feed.xml              RSS 2.0 feed
  sitemap.xml                whole-site sitemap (root)

Usage:
  python3 blog/build.py                     rebuild every generated page
  python3 blog/build.py new --title "..." --slug "..." --channel ch03 \
        --summary "..." [--date 2026-12-07] [--video https://youtu.be/ID]
                                            scaffold a new post, add metadata,
                                            rebuild

The scheduled YouTube upload routine calls `new` after each upload so the
blog stays in step with the channels.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CONTENT_DIR = os.path.join(HERE, "content")
POSTS_DIR = os.path.join(HERE, "posts")
POSTS_JSON = os.path.join(HERE, "posts.json")

ADSENSE_SLOT = ""  # optional manual ad unit id (data-ad-slot). Empty = auto ads only.

CHANNELS = {
    "ch01": {"code": "CH 01", "name": "SY 시네마", "handle": "@SY시네마",
             "url": "https://www.youtube.com/channel/UCTBbLW1uMu4uUW0E-PaZ9ng",
             "color": "var(--ch01)", "image": "assets/ch01.jpg"},
    "ch02": {"code": "CH 02", "name": "SY 비즈니스", "handle": "@SY비즈니스",
             "url": "https://www.youtube.com/channel/UCq0125WdzNcMt5MdoaAu5gw",
             "color": "var(--ch02)", "image": "assets/ch02.jpg"},
    "ch03": {"code": "CH 03", "name": "SY 10초", "handle": "@SY10seconds",
             "url": "https://www.youtube.com/channel/UCr8BV7o6IZ-FdIN7EZlhkbQ",
             "color": "var(--ch03)", "image": "assets/ch03.jpg"},
    "ch04": {"code": "CH 04", "name": "SY 수면 시네마", "handle": "@SYSleepCinema",
             "url": "https://www.youtube.com/channel/UCQ9f4FIrpnQIwbxORzqhGrA",
             "color": "var(--ch04)", "image": "assets/ch04.jpg"},
    "ch05": {"code": "CH 05", "name": "SY 스타 아카이브", "handle": "@SYStarArchive",
             "url": "https://www.youtube.com/channel/UCAHJJUwmkrHCFYDC9Mv7dyQ",
             "color": "var(--ch01)", "image": "assets/ch09.jpg"},
    "ch06": {"code": "CH 06", "name": "SY 패션 아카이브", "handle": "@SYFashionArchive",
             "url": "https://www.youtube.com/channel/UCX1aumPhk2g0umAz_gKI4hw",
             "color": "var(--ch02)", "image": "assets/ch10.jpg"},
}


# ---------------------------------------------------------------- helpers

def load():
    with open(POSTS_JSON, encoding="utf-8") as fh:
        data = json.load(fh)
    return data


def save(data):
    with open(POSTS_JSON, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def esc(text: str) -> str:
    return (text.replace("&", "&amp;").replace("<", "&lt;")
                .replace(">", "&gt;").replace('"', "&quot;"))


def strip_tags(html: str) -> str:
    return re.sub(r"<[^>]+>", " ", html)


def korean_datetime(date_str: str, time="09:00:00") -> str:
    return f"{date_str}T{time}+09:00"


def human_date(date_str: str) -> str:
    y, m, d = (int(x) for x in date_str.split("-"))
    return f"{y}년 {m}월 {d}일"


def reading_minutes(body_html: str) -> int:
    text = strip_tags(body_html)
    chars = len(re.sub(r"\s+", "", text))
    minutes = max(2, round(chars / 600))
    return minutes


def published(posts):
    return sorted([p for p in posts if not p.get("draft")],
                  key=lambda p: (p["date"], p["slug"]), reverse=True)


# ---------------------------------------------------------------- shared chrome

HEAD = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{TITLE}}</title>
<meta name="description" content="{{DESC}}">
<link rel="canonical" href="{{CANONICAL}}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta name="google-adsense-account" content="{{CLIENT}}">
<meta name="theme-color" content="#08090D">
<meta name="author" content="SY STUDIO">
<meta property="og:type" content="{{OGTYPE}}">
<meta property="og:site_name" content="SY STUDIO">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{{OGTITLE}}">
<meta property="og:description" content="{{DESC}}">
<meta property="og:url" content="{{CANONICAL}}">
<meta property="og:image" content="{{OGIMAGE}}">
<meta property="og:image:alt" content="{{OGIMAGEALT}}">
{{ARTICLEMETA}}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{{OGTITLE}}">
<meta name="twitter:description" content="{{DESC}}">
<meta name="twitter:image" content="{{OGIMAGE}}">
<link rel="icon" href="{{UP}}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{{UP}}assets/poster.jpg">
<link rel="alternate" type="application/rss+xml" title="SY STUDIO 블로그" href="{{UP}}blog/feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Noto+Serif+KR:wght@400;600;700&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{{UP}}content.css?v=20261207a">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={{CLIENT}}" crossorigin="anonymous"></script>
{{JSONLD}}
</head>
<body>
<a class="skip" href="#main">본문으로 바로가기</a>

<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{{UP}}" aria-label="SY STUDIO 홈">
      <span class="brand-mark" aria-hidden="true">SY</span>
      <span class="brand-text">
        <strong>SY STUDIO</strong>
        <em>10 channels · One studio</em>
      </span>
    </a>
    <nav class="nav" aria-label="주요 메뉴">
      <a href="{{UP}}">홈</a>
      <a href="{{UP}}blog/" {{BLOGCURRENT}}>블로그</a>
      <a href="{{UP}}music/">음악</a>
      <a href="{{UP}}quiz/">결정퀴즈</a>
      <a href="{{UP}}about.html">소개</a>
    </nav>
    <a class="header-cta" href="https://www.youtube.com/channel/UCTBbLW1uMu4uUW0E-PaZ9ng" target="_blank" rel="noopener">유튜브 구독</a>
  </div>
</header>

<main id="main">
"""

FOOTER = """</main>

<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-brand">
      <a class="brand" href="{{UP}}" aria-label="SY STUDIO 홈">
        <span class="brand-mark" aria-hidden="true">SY</span>
        <span class="brand-text">
          <strong>SY STUDIO</strong>
          <em>10 channels · One studio</em>
        </span>
      </a>
      <p class="footer-line">한국어로 깊게, 무언어로 넓게. 여섯 개의 상영관과 다섯 개의 글로벌 채널을 가진 한국의 방송국.</p>
    </div>
    <nav class="footer-links" aria-label="채널 링크">
      <p class="footer-title">채널</p>
      <a href="https://www.youtube.com/channel/UCTBbLW1uMu4uUW0E-PaZ9ng" target="_blank" rel="noopener">CH 01 SY 시네마</a>
      <a href="https://www.youtube.com/channel/UCq0125WdzNcMt5MdoaAu5gw" target="_blank" rel="noopener">CH 02 SY 비즈니스</a>
      <a href="https://www.youtube.com/channel/UCr8BV7o6IZ-FdIN7EZlhkbQ" target="_blank" rel="noopener">CH 03 SY 10초</a>
      <a href="https://www.youtube.com/channel/UCQ9f4FIrpnQIwbxORzqhGrA" target="_blank" rel="noopener">CH 04 SY 수면 시네마</a>
      <a href="https://www.youtube.com/channel/UCAHJJUwmkrHCFYDC9Mv7dyQ" target="_blank" rel="noopener">CH 05 SY 스타 아카이브</a>
      <a href="https://www.youtube.com/channel/UCX1aumPhk2g0umAz_gKI4hw" target="_blank" rel="noopener">CH 06 SY 패션 아카이브</a>
      <a href="https://www.youtube.com/channel/UCnXv6MMzFD54a2e-5BjVpHA" target="_blank" rel="noopener">G1 SY Black Ledger US</a>
      <a href="https://www.youtube.com/channel/UC2LXcavZW7vAOQSCPc4pgFA" target="_blank" rel="noopener">G2 SY Japan</a>
      <a href="https://www.youtube.com/channel/UC0JsOY3ZYj4BHMAUMoRJsOg" target="_blank" rel="noopener">G3 SY Hindi</a>
      <a href="https://www.youtube.com/channel/UCnB5sCWuPI7iW3n9XwZaVaw" target="_blank" rel="noopener">G4 SY 中文</a>
    </nav>
    <nav class="footer-links" aria-label="사이트">
      <p class="footer-title">사이트</p>
      <a href="{{UP}}blog/">블로그</a>
      <a href="{{UP}}music/">음악</a>
      <a href="{{UP}}quiz/">결정퀴즈</a>
      <a href="{{UP}}#schedule">편성표</a>
    </nav>
    <nav class="footer-links" aria-label="스튜디오">
      <p class="footer-title">스튜디오</p>
      <a href="{{UP}}about.html">소개</a>
      <a href="{{UP}}contact.html">문의</a>
      <a href="{{UP}}privacy.html">개인정보처리방침</a>
      <a href="{{UP}}blog/feed.xml">RSS</a>
    </nav>
  </div>
  <div class="wrap footer-bottom">
    <p>© 2026 SY STUDIO · 대한민국 서울 · KST (UTC+9)</p>
    <p>모든 수치는 출처 두 곳에서 확인합니다.</p>
  </div>
</footer>
</body>
</html>
"""


def render(chrome: str, values: dict) -> str:
    out = chrome
    for key, val in values.items():
        out = out.replace("{{" + key + "}}", val)
    leftovers = re.findall(r"\{\{[A-Z]+\}\}", out)
    if leftovers:
        raise SystemExit(f"template placeholder not filled: {sorted(set(leftovers))}")
    return out


def head_values(site, *, title, desc, canonical, ogtype, ogtitle, ogimage,
                ogimagealt, up, jsonld, articlemeta="", blogcurrent='aria-current="page"'):
    base = site["url"]
    if not ogimage.startswith("http"):
        ogimage = f"{base}/{ogimage.lstrip('/')}"
    return {
        "TITLE": esc(title), "DESC": esc(desc), "CANONICAL": canonical,
        "CLIENT": site["adsenseClient"], "OGTYPE": ogtype,
        "OGTITLE": esc(ogtitle), "OGIMAGE": ogimage, "OGIMAGEALT": esc(ogimagealt),
        "ARTICLEMETA": articlemeta, "JSONLD": jsonld, "UP": up,
        "BLOGCURRENT": blogcurrent,
    }


# ---------------------------------------------------------------- article page

def toc_from(body_html: str):
    items = []
    for m in re.finditer(r'<h([23])\s+id="([^"]+)"[^>]*>(.*?)</h\1>', body_html, re.S):
        level, hid, text = m.group(1), m.group(2), strip_tags(m.group(3)).strip()
        items.append((level, hid, text))
    return items


def render_toc(items) -> str:
    if not items:
        return ""
    rows = ["<ul>"]
    for level, hid, text in items:
        cls = ' class="lv3"' if level == "3" else ""
        rows.append(f'<li{cls}><a href="#{hid}">{esc(text)}</a></li>')
    rows.append("</ul>")
    return "\n".join(rows)


def render_faq(faq, title="자주 묻는 질문"):
    if not faq:
        return ""
    parts = [f'<h2 id="faq">{esc(title)}</h2>', '<div class="faq">']
    for item in faq:
        parts.append(
            "<details><summary>{q}</summary><p>{a}</p></details>".format(
                q=esc(item["q"]), a=esc(item["a"])))
    parts.append("</div>")
    return "\n".join(parts)


def render_related(current, posts):
    others = [p for p in published(posts) if p["slug"] != current["slug"]][:3]
    if not others:
        return ""
    rows = [f'<div class="related"><h2>함께 읽기</h2><ul>']
    for p in others:
        rows.append(
            f'<li><a href="./{p["slug"]}.html"><span class="k">{esc(p["channel"]["code"])}</span>'
            f'<span>{esc(p["title"])}</span></a></li>')
    rows.append("</ul></div>")
    return "\n".join(rows)


QUIZ_URL = "https://sam10310310310-dotcom.github.io/sy-studio/quiz/"


def render_quiz_line(post, up="../"):
    """One line at the foot of an article that leads into 결정퀴즈.

    Korean articles only: the quiz is written in Korean, so the English
    edition (slug ending in -en) gets nothing to click into.
    """
    if post["slug"].endswith("-en"):
        return ""
    return (
        '<aside class="quiz-line"><span class="k">오늘의 결정</span>'
        f'<p>여기까지 읽었다면 판단 한번 — 실제 기업의 결정을 하루 3문제로 내 선택과 비교하는 '
        f'<a href="{up}quiz/">결정퀴즈</a> (10일 30문항, 해설·출처 포함, 무료).</p></aside>'
    )


def render_tags(post):
    if not post.get("tags"):
        return ""
    tags = "".join(f'<a href="../index.html">#{esc(t)}</a>' for t in post["tags"])
    return f'<div class="tags">{tags}</div>'


def ad_block(where="article"):
    if not ADSENSE_SLOT:
        return ""
    return f"""<div class="ad-wrap">
  <p class="ad-label">광고</p>
  <ins class="adsbygoogle" style="display:block" data-ad-client="ca-pub-1526933786067611" data-ad-slot="{ADSENSE_SLOT}" data-ad-format="auto" data-full-width-responsive="true"></ins>
  <script>(adsbygoogle = window.adsbygoogle || []).push({{}});</script>
</div>"""


def build_post(site, post, posts):
    slug = post["slug"]
    body_path = os.path.join(CONTENT_DIR, f"{slug}.html")
    if not os.path.exists(body_path):
        raise SystemExit(f"missing content fragment: {body_path}")
    with open(body_path, encoding="utf-8") as fh:
        body = fh.read().strip()

    # give every <h3> without an id a stable anchor so the sidebar TOC can link it
    counter = [0]

    def _add_h3_id(m):
        tag, attrs, text = m.group(1), m.group(2), m.group(3)
        if "id=" in attrs:
            return m.group(0)
        counter[0] += 1
        return f'<{tag} id="sub-{counter[0]}"{attrs}>{text}</{tag}>'

    body = re.sub(r"<(h3)([^>]*)>(.*?)</h3>", _add_h3_id, body, flags=re.S)

    url = f'{site["blogUrl"]}posts/{slug}.html'
    up = "../../"
    channel = post["channel"]
    title_tag = f'{post["title"]} | SY STUDIO 블로그'
    img = post.get("ogImage") or post.get("image") or "assets/poster.jpg"

    article_meta = "\n".join([
        f'<meta property="article:published_time" content="{korean_datetime(post["date"])}">',
        f'<meta property="article:modified_time" content="{korean_datetime(post.get("updated", post["date"]))}">',
        f'<meta property="article:section" content="{esc(post.get("category", ""))}">',
        f'<meta property="article:author" content="SY STUDIO">',
    ] + [f'<meta property="article:tag" content="{esc(t)}">' for t in post.get("tags", [])])

    jsonld_blocks = []
    article_ld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": post["title"],
        "description": post["description"],
        "datePublished": korean_datetime(post["date"]),
        "dateModified": korean_datetime(post.get("updated", post["date"])),
        "inLanguage": "ko-KR",
        "articleSection": post.get("category", "SY STUDIO"),
        "keywords": ", ".join(post.get("tags", [])),
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "image": [f'{site["url"]}/{img.lstrip("/")}'],
        "author": {"@type": "Organization", "name": "SY STUDIO", "url": site["url"]},
        "publisher": {
            "@type": "Organization",
            "name": "SY STUDIO",
            "url": site["url"],
            "logo": {"@type": "ImageObject", "url": f'{site["url"]}/assets/poster.jpg'},
        },
    }
    jsonld_blocks.append(article_ld)
    jsonld_blocks.append({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "SY STUDIO", "item": site["url"] + "/"},
            {"@type": "ListItem", "position": 2, "name": "블로그", "item": site["blogUrl"]},
            {"@type": "ListItem", "position": 3, "name": post["navTitle"] if post.get("navTitle") else post["title"], "item": url},
        ],
    })
    if post.get("faq"):
        jsonld_blocks.append({
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": f["q"],
                 "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
                for f in post["faq"]
            ],
        })
    jsonld = "\n".join(
        '<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False) + "</script>"
        for b in jsonld_blocks)

    hv = head_values(
        site, title=title_tag, desc=post["description"], canonical=url,
        ogtype="article", ogtitle=post["title"], ogimage=img,
        ogimagealt=post.get("imageAlt", post["title"]), up=up,
        jsonld=jsonld, articlemeta=article_meta,
        blogcurrent='aria-current="page"')

    minutes = reading_minutes(body)
    toc = render_toc(toc_from(body))
    faq = render_faq(post.get("faq", []), post.get("faqTitle", "자주 묻는 질문"))
    related = render_related(post, posts)
    tags = render_tags(post)
    quiz_line = render_quiz_line(post, up)
    side_ad = ad_block()

    sidebar_promo = ""
    if not ADSENSE_SLOT:
        sidebar_promo = """
      <div class="box">
        <p class="label">SY STUDIO</p>
        <p style="font-size:13.5px;color:var(--muted);margin:0 0 12px">열 개의 채널, 하나의 방송국. 매일 18:00 편성표가 먼저 도착합니다.</p>
        <a href="../../#schedule" style="font-size:13.5px">이번 주 편성표 보기 →</a>
      </div>"""

    values = dict(hv)
    values.update({
        "POST_TITLE": esc(post["title"]),
        "POST_SUB": esc(post.get("excerpt", "")),
        "CH_CODE": esc(channel["code"]),
        "CH_NAME": esc(channel["name"]),
        "CH_URL": channel["url"],
        "CH_COLOR": channel["color"],
        "DATE": human_date(post["date"]),
        "UPDATED": human_date(post.get("updated", post["date"])),
        "MINUTES": str(minutes),
        "BODY": body,
        "FAQ": faq,
        "TOC": toc,
        "RELATED": related,
        "TAGS": tags,
        "QUIZ_LINE": quiz_line,
        "AD_TOP": ad_block(),
        "SIDEBAR_PROMO": sidebar_promo,
        "NAVTITLE": esc(post.get("navTitle") or post["title"]),
    })

    page = render(HEAD, values) + render(POST_BODY, values) + render(FOOTER, values)
    if not quiz_line:  # English edition: no quiz line, no blank gap either
        page = page.replace('\n\n        \n\n        <div class="author-box">',
                            '\n\n        <div class="author-box">')
    out_path = os.path.join(POSTS_DIR, f"{slug}.html")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(page)
    return out_path


POST_BODY = """<div class="wrap">
  <div class="article-wrap">
    <article class="article">
      <nav class="breadcrumb" aria-label="위치">
        <a href="{{UP}}">SY STUDIO</a><span>/</span><a href="{{UP}}blog/">블로그</a><span>/</span>{{NAVTITLE}}
      </nav>
      <header class="article-head">
        <h1>{{POST_TITLE}}</h1>
        <p class="article-sub">{{POST_SUB}}</p>
        <div class="article-meta">
          <span class="ch"><span class="dot" style="background:{{CH_COLOR}}"></span>
            <a href="{{CH_URL}}" target="_blank" rel="noopener" style="color:var(--ivory)">{{CH_CODE}} · {{CH_NAME}}</a>
          </span>
          <span>{{DATE}} 발행</span>
          <span>읽는 시간 약 {{MINUTES}}분</span>
          <span>SY STUDIO</span>
        </div>
      </header>

      <div class="article-body">
        {{BODY}}

        {{FAQ}}

        {{TAGS}}

        {{QUIZ_LINE}}

        <div class="author-box">
          <span class="mark" aria-hidden="true">SY</span>
          <p><b>SY STUDIO</b>여섯 개의 한국어 채널과 다섯 개의 글로벌 채널을 운영하는 스튜디오입니다. 한국어로 깊게, 무언어로 넓게 — 채널 운영과 제작 과정을 이 블로그에 기록합니다.</p>
        </div>
      </div>

      {{AD_TOP}}

      {{RELATED}}
    </article>

    <aside class="sidebar" aria-label="글 목차">
      <div class="box toc">
        <p class="label">목차</p>
        {{TOC}}
      </div>
      <div class="box">
        <p class="label">채널</p>
        <div class="footer-links" style="gap:8px">
          <a href="https://www.youtube.com/channel/UCTBbLW1uMu4uUW0E-PaZ9ng" target="_blank" rel="noopener" style="font-size:13px">CH 01 SY 시네마</a>
          <a href="https://www.youtube.com/channel/UCq0125WdzNcMt5MdoaAu5gw" target="_blank" rel="noopener" style="font-size:13px">CH 02 SY 비즈니스</a>
          <a href="https://www.youtube.com/channel/UCr8BV7o6IZ-FdIN7EZlhkbQ" target="_blank" rel="noopener" style="font-size:13px">CH 03 SY 10초</a>
          <a href="https://www.youtube.com/channel/UCQ9f4FIrpnQIwbxORzqhGrA" target="_blank" rel="noopener" style="font-size:13px">CH 04 SY 수면 시네마</a>
          <a href="https://www.youtube.com/channel/UCAHJJUwmkrHCFYDC9Mv7dyQ" target="_blank" rel="noopener" style="font-size:13px">CH 05 SY 스타 아카이브</a>
          <a href="https://www.youtube.com/channel/UCX1aumPhk2g0umAz_gKI4hw" target="_blank" rel="noopener" style="font-size:13px">CH 06 SY 패션 아카이브</a>
        </div>
      </div>{{SIDEBAR_PROMO}}
    </aside>
  </div>
</div>
"""


# ---------------------------------------------------------------- blog index

def build_index(site, posts):
    live = published(posts)
    up = "../"
    url = site["blogUrl"]
    jsonld = json.dumps({
        "@context": "https://schema.org",
        "@type": "Blog",
        "name": "SY STUDIO 블로그",
        "url": url,
        "description": site["description"],
        "inLanguage": "ko-KR",
        "publisher": {"@type": "Organization", "name": "SY STUDIO", "url": site["url"]},
        "blogPost": [
            {"@type": "BlogPosting", "headline": p["title"],
             "url": f'{url}posts/{p["slug"]}.html',
             "datePublished": korean_datetime(p["date"]),
             "description": p["description"]}
            for p in live
        ],
    }, ensure_ascii=False)
    hv = head_values(
        site, title="SY STUDIO 블로그 — 채널 운영 · 제작기 · 편성 안내",
        desc="여섯 개의 한국어 채널과 다섯 개의 글로벌 채널을 운영하는 SY STUDIO의 블로그. 채널 소개, 쇼츠 전략, 비즈니스 다큐와 결정퀴즈, 수면 사운드와 AI 음원 제작기를 기록합니다.",
        canonical=url, ogtype="website", ogtitle="SY STUDIO 블로그",
        ogimage="assets/poster.jpg", ogimagealt="SY STUDIO — 여섯 개의 상영관, 다섯 개의 글로벌 채널",
        up=up, jsonld=f'<script type="application/ld+json">{jsonld}</script>')

    cards = []
    for p in live:
        ch = p["channel"]
        cards.append(f"""      <article class="card">
        <a class="card-thumb" href="./posts/{p['slug']}.html" aria-label="{esc(p['title'])}">
          <img src="{up}{p['image']}" alt="{esc(p.get('imageAlt', p['title']))}" loading="lazy" width="640" height="360">
          <span class="card-badge">{esc(ch['code'])} · {esc(ch['name'])}</span>
        </a>
        <div class="card-body">
          <p class="card-meta">{human_date(p['date'])} · {esc(p.get('category', ''))}</p>
          <h3><a href="./posts/{p['slug']}.html">{esc(p['title'])}</a></h3>
          <p>{esc(p.get('excerpt', p['description']))}</p>
          <span class="card-more">읽기 →</span>
        </div>
      </article>""")

    values = dict(hv)
    values.update({
        "CARDS": "\n".join(cards),
        "POST_COUNT": str(len(live)),
        "UPDATED": human_date(live[0]["date"]) if live else "",
    })
    page = render(HEAD, values) + render(BLOG_INDEX_BODY, values) + render(FOOTER, values)
    out_path = os.path.join(HERE, "index.html")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(page)
    return out_path


BLOG_INDEX_BODY = """<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow"><span class="dot"></span> SY STUDIO · BLOG</p>
    <h1>열 개의 채널,<br>하나의 방송국 기록</h1>
    <p class="lead">채널을 만들고, 편성표를 지키고, 한 곡에서 여러 개의 콘텐츠를 만드는 과정을 여기에 남깁니다.
      영상이 올라갈 때마다 <strong>제작기와 편성 안내</strong>를 함께 발행합니다. 현재 <strong>{{POST_COUNT}}편</strong>의 글이 있습니다.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>최근 글</h2>
      <p>최근 업데이트 {{UPDATED}}</p>
    </div>
    <div class="grid">
{{CARDS}}
    </div>
  </div>
</section>

<section class="section" style="border-top:1px solid var(--line-soft)">
  <div class="wrap">
    <div class="section-head">
      <h2>채널별로 보기</h2>
      <p>한국어 6채널과 글로벌 4채널이 각각 다른 규칙으로 움직입니다</p>
    </div>
    <div class="link-cards">
      <a class="link-card" href="https://www.youtube.com/channel/UCTBbLW1uMu4uUW0E-PaZ9ng" target="_blank" rel="noopener">
        <b>CH 01 · SY 시네마</b><span>매일 18:00 편성표 · 예고 허브</span>
      </a>
      <a class="link-card" href="https://www.youtube.com/channel/UCq0125WdzNcMt5MdoaAu5gw" target="_blank" rel="noopener">
        <b>CH 02 · SY 비즈니스</b><span>평일 20:30 본편 · 20:45 쇼츠</span>
      </a>
      <a class="link-card" href="https://www.youtube.com/channel/UCr8BV7o6IZ-FdIN7EZlhkbQ" target="_blank" rel="noopener">
        <b>CH 03 · SY 10초</b><span>매일 08:00 무언어 10초</span>
      </a>
      <a class="link-card" href="https://www.youtube.com/channel/UCQ9f4FIrpnQIwbxORzqhGrA" target="_blank" rel="noopener">
        <b>CH 04 · SY 수면 시네마</b><span>매일 11:00 · 21:00 EST · 60분</span>
      </a>
      <a class="link-card" href="https://www.youtube.com/channel/UCAHJJUwmkrHCFYDC9Mv7dyQ" target="_blank" rel="noopener">
        <b>CH 05 · SY 스타 아카이브</b><span>공식 기록만 다루는 스타 히스토리</span>
      </a>
      <a class="link-card" href="https://www.youtube.com/channel/UCX1aumPhk2g0umAz_gKI4hw" target="_blank" rel="noopener">
        <b>CH 06 · SY 패션 아카이브</b><span>세계 패션 브랜드의 탄생과 반전</span>
      </a>
      <a class="link-card" href="https://www.youtube.com/channel/UCnXv6MMzFD54a2e-5BjVpHA" target="_blank" rel="noopener">
        <b>G1 · SY Black Ledger</b><span>영문 기업 다큐 — CH 02의 영어판</span>
      </a>
      <a class="link-card" href="https://www.youtube.com/channel/UC2LXcavZW7vAOQSCPc4pgFA" target="_blank" rel="noopener">
        <b>G2 · SY Japan</b><span>일본어 채널</span>
      </a>
      <a class="link-card" href="https://www.youtube.com/channel/UC0JsOY3ZYj4BHMAUMoRJsOg" target="_blank" rel="noopener">
        <b>G3 · SY Hindi</b><span>힌디어 채널</span>
      </a>
      <a class="link-card" href="https://www.youtube.com/channel/UCnB5sCWuPI7iW3n9XwZaVaw" target="_blank" rel="noopener">
        <b>G4 · SY 中文</b><span>중화권 채널</span>
      </a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="notice" style="border:1px solid var(--line-soft);padding:24px;background:var(--panel)">
      <h2 style="font-size:20px;margin-bottom:10px">이 블로그에 대해</h2>
      <p style="margin:0;color:var(--muted);font-size:15px">SY STUDIO 블로그는 채널 운영 기록입니다. 모든 수치는 출처 두 곳에서 확인하고, 확인되지 않은 항목은 글에서 제외합니다.
        AI 도구를 사용한 제작물에는 그 사실을 표시합니다. 문의는 <a href="../contact.html">문의 페이지</a>로, 개인정보 처리 방식은 <a href="../privacy.html">개인정보처리방침</a>에서 확인할 수 있습니다.</p>
    </div>
  </div>
</section>
"""


# ---------------------------------------------------------------- feed + sitemap

def build_feed(site, posts):
    live = published(posts)
    items = []
    for p in live:
        link = f'{site["blogUrl"]}posts/{p["slug"]}.html'
        items.append(f"""    <item>
      <title>{esc(p['title'])}</title>
      <link>{link}</link>
      <guid isPermaLink="true">{link}</guid>
      <pubDate>{dt.date.fromisoformat(p['date']).strftime('%a, %d %b %Y')} 09:00:00 +0900</pubDate>
      <category>{esc(p.get('category', 'SY STUDIO'))}</category>
      <description>{esc(p['description'])}</description>
    </item>""")
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>SY STUDIO 블로그</title>
    <link>{site['blogUrl']}</link>
    <atom:link href="{site['blogUrl']}feed.xml" rel="self" type="application/rss+xml"/>
    <description>{esc(site['description'])}</description>
    <language>ko</language>
    <lastBuildDate>{dt.date.fromisoformat(live[0]['date']).strftime('%a, %d %b %Y')} 09:00:00 +0900</lastBuildDate>
{chr(10).join(items)}
  </channel>
</rss>
"""
    with open(os.path.join(HERE, "feed.xml"), "w", encoding="utf-8") as fh:
        fh.write(xml)


def build_sitemap(site, posts):
    base = site["url"]
    entries = []

    def add(loc, lastmod, changefreq, priority):
        entries.append(f"""  <url>
    <loc>{loc}</loc>
    <lastmod>{lastmod}</lastmod>
    <changefreq>{changefreq}</changefreq>
    <priority>{priority}</priority>
  </url>""")

    today = dt.date.today().isoformat()
    add(f"{base}/", today, "daily", "1.0")
    add(f"{base}/blog/", today, "daily", "0.9")
    add(f"{base}/music/", today, "monthly", "0.8")
    add(f"{base}/quiz/", today, "monthly", "0.7")
    add(f"{base}/about.html", today, "monthly", "0.5")
    add(f"{base}/contact.html", today, "monthly", "0.4")
    add(f"{base}/privacy.html", today, "yearly", "0.3")
    for p in published(posts):
        add(f"{base}/blog/posts/{p['slug']}.html", p.get("updated", p["date"]), "monthly", "0.8")

    xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
""" + "\n".join(entries) + "\n</urlset>\n"
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write(xml)


# ---------------------------------------------------------------- new post

def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^0-9a-z가-힣]+", "-", text)
    return re.sub(r"-{2,}", "-", text).strip("-")[:60]


def cmd_new(args):
    data = load()
    slug = args.slug or slugify(args.title)
    if any(p["slug"] == slug for p in data["posts"]):
        raise SystemExit(f"post already exists: {slug}")
    ch_key = args.channel.lower()
    if ch_key not in CHANNELS:
        raise SystemExit(f"unknown channel {args.channel}; use one of {', '.join(CHANNELS)}")
    ch = CHANNELS[ch_key]
    date = args.date or dt.date.today().isoformat()

    embed = ""
    if args.video:
        vid = args.video
        m = re.search(r"(?:youtu\.be/|v=|shorts/|embed/)([A-Za-z0-9_-]{6,})", vid)
        vid = m.group(1) if m else vid
        embed = f"""
<div class="embed">
  <iframe src="https://www.youtube.com/embed/{vid}" title="{esc(args.title)}" loading="lazy"
    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</div>
"""

    fragment = f"""<div class="callout">
  <p class="label">이 글의 핵심</p>
  <ul>
    <li>새 영상의 핵심 장면과 규칙을 한 줄로 정리합니다.</li>
    <li>왜 이 포맷인지, 무엇이 달라졌는지 설명합니다.</li>
    <li>다음 편성과 채널 링크를 안내합니다.</li>
  </ul>
</div>

<p>{esc(args.summary)}</p>
{embed}
<h2 id="summary">영상 요약</h2>

<p>영상의 흐름을 3~5문장으로 정리합니다.</p>

<h2 id="why">왜 이 형식인가</h2>

<p>포맷의 의도와 근거를 설명합니다.</p>

<h2 id="next">다음 편 안내</h2>

<p>다음 영상의 예고와 편성 시간을 적습니다.</p>

<div class="link-cards">
  <a class="link-card" href="{ch['url']}" target="_blank" rel="noopener">
    <b>{ch['code']} · {ch['name']}</b>
    <span>{ch['handle']}</span>
  </a>
  <a class="link-card" href="../index.html">
    <b>블로그 전체 보기</b>
    <span>채널별 제작기와 편성 안내</span>
  </a>
</div>
"""
    os.makedirs(CONTENT_DIR, exist_ok=True)
    with open(os.path.join(CONTENT_DIR, f"{slug}.html"), "w", encoding="utf-8") as fh:
        fh.write(fragment)

    data["posts"].append({
        "slug": slug,
        "title": args.title,
        "navTitle": args.title,
        "description": args.summary[:160],
        "excerpt": args.summary,
        "date": date,
        "updated": date,
        "category": args.category or "영상",
        "channel": {"code": ch["code"], "name": ch["name"], "handle": ch["handle"],
                    "url": ch["url"], "color": ch["color"]},
        "tags": [t.strip() for t in (args.tags or "").split(",") if t.strip()],
        "ogImage": ch["image"],
        "image": ch["image"],
        "imageAlt": f"{ch['name']} 채널 포스터 컷",
        "faq": [],
        "featured": False,
        "draft": False,
        "video": args.video or "",
    })
    save(data)
    print(f"created blog/content/{slug}.html and added metadata to posts.json")
    build_all()
    print("edit the fragment, then run: python3 blog/build.py && git add -A && git commit && git push")


# ---------------------------------------------------------------- main

def build_all():
    site = None
    data = load()
    site = data["site"]
    posts = data["posts"]
    os.makedirs(POSTS_DIR, exist_ok=True)
    made = []
    for post in published(posts):
        made.append(build_post(site, post, posts))
    made.append(build_index(site, posts))
    build_feed(site, posts)
    build_sitemap(site, posts)
    for path in made:
        print("wrote", os.path.relpath(path, ROOT))
    print(f"wrote blog/feed.xml, sitemap.xml ({len(published(posts))} posts)")


def main():
    parser = argparse.ArgumentParser(description="SY STUDIO blog builder")
    sub = parser.add_subparsers(dest="cmd")
    new = sub.add_parser("new", help="scaffold a new post")
    new.add_argument("--title", required=True)
    new.add_argument("--slug")
    new.add_argument("--channel", required=True, help="ch01 | ch02 | ch03 | ch04")
    new.add_argument("--summary", required=True)
    new.add_argument("--date")
    new.add_argument("--category")
    new.add_argument("--tags")
    new.add_argument("--video")
    args = parser.parse_args()
    if args.cmd == "new":
        cmd_new(args)
    else:
        build_all()


if __name__ == "__main__":
    main()
