/* ============================================================
   SY STUDIO — site script
   채널 정보는 아래 CHANNELS 한 곳에서 관리합니다.
   (유튜브 핸들·URL이 바뀌면 이 객체만 고치면 사이트 전체 링크가 바뀝니다.)
   ============================================================ */

const CHANNELS = {
  ch01: {
    code: 'CH 01',
    name: { ko: 'SY 시네마', en: 'SY Cinema' },
    handle: '@SY시네마',
    url: 'https://www.youtube.com/channel/UCTBbLW1uMu4uUW0E-PaZ9ng'
  },
  ch02: {
    code: 'CH 02',
    name: { ko: 'SY 비즈니스', en: 'SY Business' },
    handle: '@SY비즈니스',
    url: 'https://www.youtube.com/channel/UCq0125WdzNcMt5MdoaAu5gw'
  },
  ch03: {
    code: 'CH 03',
    name: { ko: 'SY 10초', en: 'SY 10s' },
    handle: '@SY10seconds',
    url: 'https://www.youtube.com/channel/UCr8BV7o6IZ-FdIN7EZlhkbQ'
  },
  ch04: {
    code: 'CH 04',
    name: { ko: 'SY 수면 시네마', en: 'SY Sleep Cinema' },
    handle: '@SYSleepCinema',
    url: 'https://www.youtube.com/channel/UCQ9f4FIrpnQIwbxORzqhGrA'
  },
  /* 글로벌 4채널 — 2026-12-06 개설 */
  ch05: {
    code: 'G1',
    name: { ko: 'SY Black Ledger US', en: 'SY Black Ledger US' },
    handle: '@SYBlackLedger',
    url: 'https://www.youtube.com/channel/UCnXv6MMzFD54a2e-5BjVpHA'
  },
  ch06: {
    code: 'G2',
    name: { ko: 'SY Japan', en: 'SY Japan' },
    handle: '@SYJapanStudio',
    url: 'https://www.youtube.com/channel/UC2LXcavZW7vAOQSCPc4pgFA'
  },
  ch07: {
    code: 'G3',
    name: { ko: 'SY Hindi', en: 'SY Hindi' },
    handle: '@SYHindiStudio',
    url: 'https://www.youtube.com/channel/UC0JsOY3ZYj4BHMAUMoRJsOg'
  },
  ch08: {
    code: 'G4',
    name: { ko: 'SY 中文', en: 'SY 中文' },
    handle: '@SYChineseStudio',
    url: 'https://www.youtube.com/channel/UCnB5sCWuPI7iW3n9XwZaVaw'
  },
  /* 연예 뉴스·스타 히스토리 — 2026-12-06 개설 */
  ch09: {
    code: 'CH 05',
    name: { ko: 'SY 스타 아카이브', en: 'SY Star Archive' },
    handle: '@SYStarArchive',
    url: 'https://www.youtube.com/channel/UCAHJJUwmkrHCFYDC9Mv7dyQ'
  },
  /* 글로벌 패션 브랜드 기업사 — 2026-12-06 개설 */
  ch10: {
    code: 'CH 06',
    name: { ko: 'SY 패션 아카이브', en: 'SY Fashion Archive' },
    handle: '@SYFashionArchive',
    url: 'https://www.youtube.com/channel/UCX1aumPhk2g0umAz_gKI4hw'
  },
  /* 글로벌 5 — K-컬처 영어 롱폼 — 2026-12-07 개설 */
  ch11: {
    code: 'G5',
    name: { ko: 'SEOUL SIGNAL', en: 'SEOUL SIGNAL' },
    handle: '@TheSeoulSignal',
    url: 'https://www.youtube.com/channel/UCwonGLZOxJJCNRyNk49VcTQ'
  },
  /* 글로벌 6 — 스페인어권 더빙·자막 — 2026-12-09 개설 */
  ch12: {
    code: 'G6',
    name: { ko: 'SY Español', en: 'SY Español' },
    handle: '@SYEspanolStudio',
    url: 'https://www.youtube.com/channel/UChbOkJpPG0c0QhmfbnKO-Bw'
  },
  /* CH 07 — 가상 K-POP 밴드 음악·콘서트 — 2026-12-09 개설 */
  ch13: {
    code: 'CH 07',
    name: { ko: 'SY-X', en: 'SY-X' },
    handle: '@SYXBand',
    url: 'https://www.youtube.com/channel/UCy4iZAXP2hEpKG-M-d9p1QA'
  },
  /* 글로벌 7 — 독일어권 더빙·자막 — 2026-12-10 개설 */
  ch14: {
    code: 'G7',
    name: { ko: 'SY Deutsch', en: 'SY Deutsch' },
    handle: '@SYDeutschStudio',
    url: 'https://www.youtube.com/channel/UCU_WNINn6msQlGn_YJ8qcfQ'
  }
};

/* ---------- 편성표 데이터 (KST) ---------- */
const DAYS = [
  { ko: '월', en: 'Mon' }, { ko: '화', en: 'Tue' }, { ko: '수', en: 'Wed' },
  { ko: '목', en: 'Thu' }, { ko: '금', en: 'Fri' }, { ko: '토', en: 'Sat' },
  { ko: '일', en: 'Sun' }
];

const SLEEP = [
  { ko: '한옥의 비', en: 'Hanok Rain' },
  { ko: '서울의 비', en: 'Seoul Rain' },
  { ko: '카페의 밤', en: 'Night Cafe' },
  { ko: '제주의 파도', en: 'Jeju Waves' },
  { ko: '한강 아래', en: 'Under the Han River' },
  { ko: '산사의 새벽', en: 'Temple Dawn' },
  { ko: '달빛 궁궐', en: 'Moonlit Palace' }
];

const BUSINESS = [
  { ko: '창업자의 결정', en: "The Founder's Call" },
  { ko: '제국의 결정', en: 'Rise & Fall' },
  { ko: '협상의 결정', en: 'The Deal' },
  { ko: '돈의 결정', en: 'Money Map' },
  { ko: '틀린 결정', en: 'The Wrong Call' },
  null,
  null
];

function cell(ch, code, name, sub) {
  return { ch, code, name, sub };
}

const RACE = { ko: '10s K-Race', en: '10s K-Race' };

const SCHEDULE = [
  {
    time: '08:00',
    tz: { ko: '18:00 EST (전날)', en: '18:00 EST prev.' },
    cells: DAYS.map(() => cell('ch03',
      { ko: 'CH 03 · 레이스', en: 'CH 03 · Race' },
      RACE,
      { ko: '무언어 10초', en: 'Wordless · 10s' }))
  },
  {
    time: '11:00',
    tz: { ko: '21:00 EST (전날)', en: '21:00 EST prev.' },
    cells: SLEEP.map((program) => cell('ch04',
      { ko: 'CH 04 · 수면', en: 'CH 04 · Sleep' },
      program,
      { ko: 'K-Sleep 60분', en: 'K-Sleep · 60 min' }))
  },
  {
    time: '18:00',
    tz: { ko: '04:00 EST', en: '04:00 EST' },
    cells: DAYS.map((_, i) => i === 6
      ? cell('ch01',
          { ko: 'CH 01 · 주간', en: 'CH 01 · Weekly' },
          { ko: '주간 예고편', en: 'Weekly Trailer' },
          { ko: '다음 주 라인업', en: "Next week's lineup" })
      : cell('ch01',
          { ko: 'CH 01 · 로비', en: 'CH 01 · Lobby' },
          { ko: '오늘의 상영관', en: "Today's Screening" },
          { ko: '편성표 60초', en: '60-second lineup' }))
  },
  {
    time: '20:30',
    tz: { ko: '06:30 EST', en: '06:30 EST' },
    cells: BUSINESS.map((series) => series
      ? cell('ch02',
          { ko: 'CH 02 · 본편', en: 'CH 02 · Feature' },
          series,
          { ko: '결정의 순간', en: 'The Decisive Moment' })
      : null)
  },
  {
    time: '20:45',
    tz: { ko: '06:45 EST', en: '06:45 EST' },
    cells: BUSINESS.map((series) => series
      ? cell('ch02',
          { ko: 'CH 02 · 쇼츠', en: 'CH 02 · Shorts' },
          { ko: '1분 결정', en: '1-Minute Decision' },
          { ko: '45초 재편집', en: '45-second cut' })
      : null)
  },
  {
    time: '20:00',
    tz: { ko: '06:00 EST', en: '06:00 EST' },
    cells: DAYS.map((_, i) => (i === 2 || i === 5)
      ? cell('ch13',
          { ko: 'CH 07 · SY-X', en: 'CH 07 · SY-X' },
          i === 2 ? { ko: '새 싱글', en: 'New single' } : { ko: '콘서트 세트', en: 'Concert set' },
          { ko: '가상 K-POP 밴드', en: 'Virtual K-pop band' })
      : null)
  },
  {
    time: '23:00',
    tz: { ko: '09:00 EST', en: '09:00 EST' },
    cells: DAYS.map((_, i) => (i === 2 || i === 5)
      ? cell('ch03',
          { ko: 'CH 03 · 챌린지', en: 'CH 03 · Challenge' },
          { ko: '10s K-Lab', en: '10s K-Lab' },
          { ko: '비주얼 챌린지', en: 'Visual challenge' })
      : null)
  }
];

/* ---------- 언어 ---------- */
const META = {
  ko: {
    title: 'SY STUDIO — 일곱 개의 상영관, 일곱 개의 글로벌 채널',
    desc: 'SY STUDIO는 한국어 7채널(CH 01~06·SY-X)과 글로벌 7채널(미국·일본·인도·중화권·영어권·스페인어권·독일어권)까지 열네 개의 채널을 운영하는 방송국입니다. 매일 18:00 편성표, 평일 20:30 비즈니스 다큐, 무언어 10초, 한국의 밤을 담은 수면 시네마, 공식 기록만 다루는 스타·패션 아카이브, 수·토 20:00 가상 밴드 SY-X.'
  },
  en: {
    title: 'SY STUDIO — Seven screens. Seven global channels.',
    desc: 'SY STUDIO runs fourteen YouTube channels: seven in Korean — a daily 18:00 lineup, weekday business documentaries, wordless 10-second shorts, Korean sleep cinema, a verified entertainment archive, a fashion-brand history archive and the virtual K-pop band SY-X — plus seven global desks: English, Japanese, Hindi, Chinese, Spanish, German and the English longform channel SEOUL SIGNAL.'
  }
};

const A11Y = {
  ko: { schedule: '주간 방송 편성표 (KST)' },
  en: { schedule: 'Weekly broadcast schedule (KST)' }
};

let currentLang = 'ko';
const i18nNodes = [];
const altNodes = [];

function collectI18n() {
  document.querySelectorAll('[data-en]').forEach((el) => {
    i18nNodes.push({ el, ko: el.innerHTML, en: el.dataset.en });
  });
  document.querySelectorAll('[data-en-alt]').forEach((el) => {
    altNodes.push({ el, ko: el.getAttribute('alt') || '', en: el.dataset.enAlt });
  });
}

function applyLang(lang) {
  currentLang = lang;
  document.documentElement.lang = lang;

  i18nNodes.forEach(({ el, ko, en }) => {
    el.innerHTML = lang === 'en' ? en : ko;
  });
  altNodes.forEach(({ el, ko, en }) => {
    el.setAttribute('alt', lang === 'en' ? en : ko);
  });

  document.title = META[lang].title;
  const desc = document.querySelector('meta[name="description"]');
  if (desc) desc.setAttribute('content', META[lang].desc);

  const table = document.getElementById('scheduleTable');
  if (table) table.setAttribute('aria-label', A11Y[lang].schedule);

  document.querySelectorAll('.lang-btn').forEach((btn) => {
    const on = btn.dataset.lang === lang;
    btn.classList.toggle('is-on', on);
    btn.setAttribute('aria-pressed', on ? 'true' : 'false');
  });

  renderSchedule(lang);

  try { localStorage.setItem('sy-lang', lang); } catch (e) { /* storage blocked */ }
}

/* ---------- 채널 링크 주입 ---------- */
function hydrateChannels() {
  document.querySelectorAll('[data-ch]').forEach((el) => {
    const info = CHANNELS[el.dataset.ch];
    if (!info) return;
    el.setAttribute('href', info.url);
    el.setAttribute('target', '_blank');
    el.setAttribute('rel', 'noopener');
  });
  document.querySelectorAll('[data-ch-handle]').forEach((el) => {
    const info = CHANNELS[el.dataset.chHandle];
    if (info) el.textContent = info.handle;
  });
}

/* ---------- 편성표 렌더 ---------- */
function renderSchedule(lang) {
  const tbody = document.querySelector('#scheduleTable tbody');
  if (!tbody) return;

  const frag = document.createDocumentFragment();

  SCHEDULE.forEach((slot) => {
    const tr = document.createElement('tr');

    const th = document.createElement('th');
    th.scope = 'row';
    const t = document.createElement('span');
    t.className = 't';
    t.textContent = slot.time;
    const tz = document.createElement('span');
    tz.className = 'tz';
    tz.textContent = slot.tz[lang];
    th.append(t, tz);
    tr.append(th);

    slot.cells.forEach((data) => {
      const td = document.createElement('td');

      if (!data) {
        const empty = document.createElement('div');
        empty.className = 'blk blk--empty';
        empty.setAttribute('aria-hidden', 'true');
        empty.textContent = '—';
        td.append(empty);
        tr.append(td);
        return;
      }

      const info = CHANNELS[data.ch];
      const a = document.createElement('a');
      a.className = `blk blk--${data.ch}`;
      a.href = info.url;
      a.target = '_blank';
      a.rel = 'noopener';
      a.setAttribute('aria-label', `${info.name[lang]} — ${data.name[lang]} ${slot.time} KST`);

      const code = document.createElement('span');
      code.className = 'blk-code';
      code.textContent = data.code[lang];

      const name = document.createElement('span');
      name.className = 'blk-name';
      name.textContent = data.name[lang];

      const sub = document.createElement('span');
      sub.className = 'blk-sub';
      sub.textContent = data.sub[lang];

      a.append(code, name, sub);
      td.append(a);
      tr.append(td);
    });

    frag.append(tr);
  });

  tbody.replaceChildren(frag);
}

/* ---------- 스크롤 등장 ---------- */
function initReveal() {
  const items = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window)) {
    items.forEach((el) => el.classList.add('in'));
    return;
  }
  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      const el = entry.target;
      const siblings = Array.from(el.parentElement ? el.parentElement.children : []);
      const index = Math.max(0, siblings.indexOf(el) % 6);
      el.style.transitionDelay = `${Math.min(index * 70, 350)}ms`;
      el.classList.add('in');
      io.unobserve(el);
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  items.forEach((el) => io.observe(el));
}

/* ---------- 맨 위로 ---------- */
function initToTop() {
  const btn = document.querySelector('.to-top');
  if (!btn) return;
  const sync = () => { btn.hidden = window.scrollY < 700; };
  sync();
  window.addEventListener('scroll', sync, { passive: true });
}

/* ---------- 시작 ---------- */
document.addEventListener('DOMContentLoaded', () => {
  collectI18n();
  hydrateChannels();
  initReveal();
  initToTop();

  let saved = null;
  try { saved = localStorage.getItem('sy-lang'); } catch (e) { /* ignore */ }
  const params = new URLSearchParams(window.location.search);
  const fromUrl = params.get('lang');
  const initial = (fromUrl === 'en' || fromUrl === 'ko') ? fromUrl : (saved === 'en' ? 'en' : 'ko');

  applyLang(initial);

  document.querySelectorAll('.lang-btn').forEach((btn) => {
    btn.addEventListener('click', () => applyLang(btn.dataset.lang));
  });
});
