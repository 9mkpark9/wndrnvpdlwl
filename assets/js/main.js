/* ==========================================================================
   대전 중구청 축제형 웹사이트 - 메인 스크립트
   ========================================================================== */

(() => {
  "use strict";

  /* ============================================================
     데이터 - 축제 / 캘린더
     ============================================================ */
  const FESTIVALS = [
    {
      id: "hyo-roots",
      tag: "FESTIVAL 01",
      title: "효문화뿌리축제",
      desc: "대전 중구의 대표 가족 문화 축제. 효(孝)의 가치를 현대적으로 풀어낸 체험과 공연이 가득한 가을 축제입니다.",
      date: "2026.10.04 ~ 10.06",
      place: "뿌리공원 일원",
      host: "대전 중구청",
      bg: "radial-gradient(ellipse at 30% 30%, #ff8a5c 0%, #b8392c 50%, #2a0a0a 100%)",
      color: "#ff8a5c",
      programs: ["전국 성씨 본관 퍼레이드", "효사상 학술 컨퍼런스", "야간 미디어 파사드", "가족 체험 부스 60종"],
    },
    {
      id: "onmaeul",
      tag: "FESTIVAL 02",
      title: "중구 온마을축제",
      desc: "동네가 무대가 되는 주민 참여형 축제. 각 동의 색깔이 거리 곳곳에서 살아납니다.",
      date: "2026.05.18 ~ 05.19",
      place: "으능정이거리 일원",
      host: "중구 주민자치회",
      bg: "radial-gradient(ellipse at 70% 30%, #5cc6ff 0%, #1f4f99 55%, #08152e 100%)",
      color: "#5cc6ff",
      programs: ["거리공연 35팀", "마을 푸드존", "주민 플리마켓", "어린이 놀이마당"],
    },
    {
      id: "doldari",
      tag: "FESTIVAL 03",
      title: "돌다리 한마음축제",
      desc: "옛 돌다리의 정취가 살아 있는 동네 축제. 전통과 현대가 어우러진 가을밤의 시간.",
      date: "2026.09.27",
      place: "석교동 돌다리길",
      host: "석교동 주민자치회",
      bg: "radial-gradient(ellipse at 50% 40%, #ffb347 0%, #b8650f 55%, #2a1100 100%)",
      color: "#ffb347",
      programs: ["전통 줄다리기", "동네 사진관", "야시장 푸드존", "주민 합창단 공연"],
    },
    {
      id: "busa",
      tag: "FESTIVAL 04",
      title: "부사골 보운향기 축제",
      desc: "부사동 골목길의 정취와 향기를 따라 걷는 도심 정원형 축제.",
      date: "2026.04.20 ~ 04.21",
      place: "부사동 일원",
      host: "부사동 행정복지센터",
      bg: "radial-gradient(ellipse at 30% 50%, #a78bfa 0%, #4c3a9a 55%, #1a1140 100%)",
      color: "#a78bfa",
      programs: ["골목 향기 산책 코스", "동네 카페 콜라보", "주민 정원 오픈하우스", "라이브 어쿠스틱 무대"],
    },
    {
      id: "munchang",
      tag: "FESTIVAL 05",
      title: "문창동 엿장수놀이 축제",
      desc: "잊혀진 놀이를 다시 꺼내보는 추억 한마당. 어른과 아이가 함께 노는 시간.",
      date: "2026.11.08",
      place: "문창시장 일원",
      host: "문창동 주민자치회",
      bg: "radial-gradient(ellipse at 60% 60%, #ff7a59 0%, #8c2f15 55%, #2a0a05 100%)",
      color: "#ff7a59",
      programs: ["엿치기 대회", "전통놀이 체험", "추억의 분식 골목", "주민 사진 전시"],
    },
    {
      id: "yongdu",
      tag: "FESTIVAL 06",
      title: "용두동 마을축제",
      desc: "용두동의 작은 골목이 큰 무대로. 청년 예술가와 주민이 함께 만드는 축제.",
      date: "2026.07.13",
      place: "용두동 마을마당",
      host: "용두동 행정복지센터",
      bg: "radial-gradient(ellipse at 40% 50%, #34d399 0%, #0e6a47 55%, #051a14 100%)",
      color: "#34d399",
      programs: ["청년 작가 마켓", "옥상 영화제", "마을 라디오 공개방송", "야간 푸드트럭 존"],
    },
  ];

  // 캘린더용 이벤트 (월/일 키)
  const CALENDAR_EVENTS = {
    "2026-04": [{ d: 20, name: "부사골 보운향기", color: "#a78bfa", festivalId: "busa" }],
    "2026-05": [{ d: 18, name: "온마을축제", color: "#5cc6ff", festivalId: "onmaeul" }],
    "2026-06": [
      {
        d: 7,
        name: "구민 한마당",
        color: "#ff7a59",
        detail: {
          tag: "MONTHLY 01",
          title: "구민 한마당",
          desc: "구민 공연, 체험 부스, 생활문화 무대가 함께 열리는 중구형 월간 행사입니다.",
          date: "2026.06.07",
          place: "중구청 광장",
          host: "대전 중구청",
          bg: "radial-gradient(ellipse at 30% 40%, #ff7a59 0%, #b42318 52%, #2a0906 100%)",
          color: "#ff7a59",
          programs: ["구민 참여 무대", "생활문화 체험", "먹거리 부스", "가족 포토존"],
        },
      },
      {
        d: 21,
        name: "도심 야시장",
        color: "#ffb347",
        detail: {
          tag: "MONTHLY 02",
          title: "도심 야시장",
          desc: "원도심의 밤을 밝히는 먹거리, 버스킹, 플리마켓 중심의 야간 행사입니다.",
          date: "2026.06.21",
          place: "대흥동 문화거리",
          host: "중구 상권활성화 협의체",
          bg: "radial-gradient(ellipse at 65% 38%, #ffb347 0%, #a85b12 55%, #241005 100%)",
          color: "#ffb347",
          programs: ["야간 푸드존", "거리 버스킹", "상점 쿠폰 이벤트", "수공예 마켓"],
        },
      },
    ],
    "2026-07": [{ d: 13, name: "용두동 마을축제", color: "#5cc6ff", festivalId: "yongdu" }],
    "2026-09": [{ d: 27, name: "돌다리 한마음", color: "#ffb347", festivalId: "doldari" }],
    "2026-10": [
      { d: 4, name: "효문화뿌리", color: "#ff7a59", festivalId: "hyo-roots" },
      {
        d: 18,
        name: "중구 빛축제",
        color: "#a78bfa",
        detail: {
          tag: "MONTHLY 03",
          title: "중구 빛축제",
          desc: "중앙로와 원도심 골목에 조명, 미디어아트, 야간 산책 코스를 연결한 빛 행사입니다.",
          date: "2026.10.18",
          place: "중앙로 일원",
          host: "대전 중구청",
          bg: "radial-gradient(ellipse at 55% 35%, #a78bfa 0%, #4c3a9a 55%, #101028 100%)",
          color: "#a78bfa",
          programs: ["미디어아트 거리", "라이트 퍼레이드", "야간 사진 투어", "청년 아티스트 공연"],
        },
      },
    ],
    "2026-11": [{ d: 8, name: "문창동 엿장수놀이", color: "#ffb347", festivalId: "munchang" }],
  };

  /* ============================================================
     헬퍼
     ============================================================ */
  const $ = (sel, ctx = document) => ctx.querySelector(sel);
  const $$ = (sel, ctx = document) => Array.from(ctx.querySelectorAll(sel));
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ============================================================
     헤더 - 스크롤 / hover 클래스 토글
     ============================================================ */
  const header = $("#siteHeader");
  const body = document.body;

  function onScroll() {
    const y = window.scrollY;
    header.classList.toggle("is-scrolled", y > 40);
    body.classList.toggle("header-scrolled", y > 40);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  header.addEventListener("mouseenter", () => body.classList.add("header-open"));
  header.addEventListener("mouseleave", () => body.classList.remove("header-open"));

  // 키보드 포커스 시에도 메가메뉴 열기
  header.addEventListener("focusin", () => {
    header.classList.add("is-open");
    body.classList.add("header-open");
  });
  header.addEventListener("focusout", (e) => {
    if (!header.contains(e.relatedTarget)) {
      header.classList.remove("is-open");
      body.classList.remove("header-open");
    }
  });

  /* ── 메가메뉴: 호버한 항목의 패널만 표시 ─────────────────── */
  const navItems = $$(".primary-nav__item");
  const megaPanels = $$(".mega-panel");
  function activatePanel(name) {
    megaPanels.forEach((p) => p.classList.toggle("is-active", p.dataset.panel === name));
    navItems.forEach((li) =>
      li.classList.toggle("is-hot", li.dataset.menu === name)
    );
  }
  // 기본: 첫 패널 활성
  if (megaPanels[0]) megaPanels[0].classList.add("is-active");
  navItems.forEach((li) => {
    const name = li.dataset.menu;
    li.addEventListener("mouseenter", () => activatePanel(name));
    li.addEventListener("focusin", () => activatePanel(name));
  });

  /* ============================================================
     Reveal on scroll (text + 요소)
     ============================================================ */
  const revealObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          const el = entry.target;
          if (el.dataset.revealDelay) {
            el.style.setProperty("--reveal-delay", el.dataset.revealDelay + "s");
          }
          el.classList.add("is-on");
          revealObserver.unobserve(el);
        }
      });
    },
    { threshold: 0.18 }
  );
  $$("[data-reveal], [data-split]").forEach((el) => revealObserver.observe(el));

  /* ============================================================
     Hero - 숲 패럴랙스 (페이지 스크롤 기반)
     0% → 1% 진행하며 나무 레이어가 순차적으로 양옆/아래로 사라지고,
     배경(숲 풍경)이 살짝 확대된다.
     ============================================================ */
  const heroSection = $("#hero");
  const layerConfig = {
    lt:  { fadeStart: 0.00, fadeEnd: 0.30, slideX: -260, slideY:   0 },
    rt:  { fadeStart: 0.17, fadeEnd: 0.47, slideX:  260, slideY:   0 },
    lp:  { fadeStart: 0.34, fadeEnd: 0.64, slideX: -180, slideY:  12 },
    rbt: { fadeStart: 0.51, fadeEnd: 0.81, slideX:  180, slideY:  12 },
    mbt: { fadeStart: 0.70, fadeEnd: 1.00, slideX:    0, slideY: 110 },
  };
  const forestLayers = {};
  Object.keys(layerConfig).forEach((k) => { forestLayers[k] = document.getElementById(k); });
  const forestBg = document.getElementById("bg");

  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const easeInOut = (t) => (t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t);

  let forestProgress = 0, forestTarget = 0;

  function computeForestTarget() {
    const rect = heroSection.getBoundingClientRect();
    // hero 의 sticky 진행 거리 = heroHeight - viewportHeight
    const range = heroSection.offsetHeight - window.innerHeight;
    const scrolled = -rect.top;
    forestTarget = clamp(scrolled / Math.max(1, range), 0, 1);
  }
  window.addEventListener("scroll", computeForestTarget, { passive: true });
  window.addEventListener("resize", computeForestTarget);
  computeForestTarget();

  function applyForest(p) {
    if (forestBg) {
      const s = 1 + p * 0.32;
      forestBg.style.transform = `scale(${s})`;
      forestBg.style.transformOrigin = "50% 60%";
    }
    Object.entries(layerConfig).forEach(([k, cfg]) => {
      const el = forestLayers[k];
      if (!el) return;
      const fp = clamp((p - cfg.fadeStart) / (cfg.fadeEnd - cfg.fadeStart), 0, 1);
      const e = easeInOut(fp);
      const op = 1 - e;
      el.style.opacity = op;
      el.style.transform = `translate(${cfg.slideX * e}px, ${cfg.slideY * e}px)`;
      el.style.visibility = op < 0.02 ? "hidden" : "visible";
    });
  }

  function forestTick() {
    forestProgress += (forestTarget - forestProgress) * 0.08;
    applyForest(forestProgress);
    requestAnimationFrame(forestTick);
  }
  if (!reducedMotion) {
    requestAnimationFrame(forestTick);
  } else {
    applyForest(0);
  }

  // hero 타이틀 자동 등장
  const heroTitle = $(".hero__title");
  setTimeout(() => heroTitle && heroTitle.classList.add("is-on"), 200);

  /* ============================================================
     폭죽 - fireworks-js 라이브러리 사용
     https://fireworks.js.org/
     ============================================================ */
  const fwContainer = $("#fireworks");
  let fireworks = null;
  // 외부 라이브러리(Fireworks)가 로드돼 있고 사용자가 모션 감소를 원하지 않을 때만 가동
  if (fwContainer && window.Fireworks && !reducedMotion) {
    const FireworksCtor = window.Fireworks.default || window.Fireworks;
    fireworks = new FireworksCtor(fwContainer, {
      autoresize: true,
      opacity: 0.55,
      acceleration: 1.03,
      friction: 0.97,
      gravity: 1.6,
      particles: 90,
      trace: 3,
      traceSpeed: 8,
      explosion: 6,
      intensity: 22,         // 발사 빈도(낮을수록 많음)
      flickering: 40,
      lineStyle: "round",
      hue: { min: 0, max: 360 },
      delay: { min: 30, max: 60 },
      rocketsPoint: { min: 30, max: 70 },
      lineWidth: { explosion: { min: 1, max: 3 }, trace: { min: 1, max: 2 } },
      brightness: { min: 55, max: 85 },
      decay: { min: 0.012, max: 0.024 },
      mouse: { click: false, move: false, max: 1 },
      sound: { enabled: false },
    });
    fireworks.start();
  }

  // 외부에서 호출할 수 있는 단발 폭죽 트리거 (관심 등록, 로그인 시)
  function burst() {
    if (fireworks) fireworks.launch(3);
  }

  /* ============================================================
     축제 여권 (관심 + 참여) - 축제 스테이지 이전에 초기화
     ============================================================ */
  const STORAGE_KEY = "junggu.favs";
  const VISITED_KEY = "junggu.visited";
  const favs = new Set(JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]"));
  const visited = new Set(JSON.parse(localStorage.getItem(VISITED_KEY) || "[]"));
  const favBadge = $("#favBadge");

  function statusOf(title) {
    if (visited.has(title)) return "visited";
    if (favs.has(title)) return "saved";
    return "none";
  }
  function statusLabel(s) {
    return s === "visited" ? "참여 완료" : s === "saved" ? "관심 등록" : "미등록";
  }

  function saveFavs() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify([...favs]));
    localStorage.setItem(VISITED_KEY, JSON.stringify([...visited]));
    const count = favs.size + visited.size;
    favBadge.textContent = count;
    favBadge.hidden = count === 0;
  }
  saveFavs();

  /* ============================================================
     축제 스테이지 - 가로 카드형 자동 전환
     ============================================================ */
  const festivalTrack = $("#festivalTrack");
  const festivalViewport = $("#festivalViewport");
  const progress = $("#festivalProgress");
  const festBg = $("#festivalBg");
  const festNum = $("#festivalNum");
  const festStage = $(".festival-stage");
  const fTag = $("#fTag");
  const fTitle = $("#fTitle");
  const fDesc = $("#fDesc");
  const fDate = $("#fDate");
  const fPlace = $("#fPlace");
  const fHost = $("#fHost");
  const fFav = $("#fFav");
  const fDetail = $("#fDetail");

  // 축제 카드를 한 줄 트랙에 모두 렌더링
  FESTIVALS.forEach((festival, i) => {
    const card = document.createElement("button");
    card.type = "button";
    card.className = "festival-tile";
    card.dataset.idx = i;
    card.style.setProperty("--tile-color", festival.color);
    card.style.background = festival.bg;
    card.innerHTML = `
      <span class="festival-tile__num">${String(i + 1).padStart(2, "0")}</span>
      <span class="festival-tile__district">${festival.place.split(" ")[0]}</span>
      <strong>${festival.title}</strong>
      <em>${festival.date}</em>
      <span class="festival-tile__go">자세히 보기</span>
    `;
    card.addEventListener("click", () => {
      applyFestival(i, true);
      restartFestivalAuto();
    });
    festivalTrack.appendChild(card);

    const li = document.createElement("li");
    li.dataset.idx = i;
    li.innerHTML = `<span>0${i + 1}</span>`;
    li.addEventListener("click", () => {
      applyFestival(i, true);
      restartFestivalAuto();
    });
    progress.appendChild(li);
  });

  let currentIdx = -1;
  let festivalAutoTimer = null;

  function applyFestival(idx, force) {
    if (idx === currentIdx && !force) return;
    currentIdx = idx;
    const f = FESTIVALS[idx];
    festBg.style.background = f.bg;
    festStage.style.setProperty("--fcolor", f.color);
    if (festNum) festNum.textContent = String(idx + 1).padStart(2, "0");
    fTag.textContent = f.tag;
    fTitle.textContent = f.title;
    fDesc.textContent = f.desc;
    fDate.textContent = f.date;
    fPlace.textContent = f.place;
    fHost.textContent = f.host;

    $$("#festivalProgress li").forEach((li, i) =>
      li.classList.toggle("is-active", i === idx)
    );
    $$(".festival-tile").forEach((tile, i) => {
      const isActive = i === idx;
      tile.classList.toggle("is-active", isActive);
      tile.setAttribute("aria-pressed", isActive ? "true" : "false");
    });

    const activeTile = $(`.festival-tile[data-idx="${idx}"]`);
    if (activeTile && festivalViewport) {
      const left = activeTile.offsetLeft - Math.max(0, (festivalViewport.clientWidth - activeTile.offsetWidth) / 2);
      festivalViewport.scrollTo({
        left,
        behavior: force || reducedMotion ? "auto" : "smooth",
      });
    }

    // 여권 상태 동기화
    const status = statusOf(f.title);
    const fStatus = $("#fStatus");
    if (fStatus) {
      fStatus.dataset.status = status;
      fStatus.textContent = statusLabel(status);
    }
    const isFav = favs.has(f.title) || visited.has(f.title);
    fFav.classList.toggle("is-on", isFav);
    fFav.setAttribute("aria-pressed", isFav ? "true" : "false");
    fFav.querySelector(".label").textContent = isFav ? "여권에 담김" : "여권에 담기";
  }

  function startFestivalAuto() {
    if (reducedMotion || festivalAutoTimer) return;
    festivalAutoTimer = window.setInterval(() => {
      applyFestival((currentIdx + 1) % FESTIVALS.length);
    }, 4300);
  }

  function stopFestivalAuto() {
    if (!festivalAutoTimer) return;
    window.clearInterval(festivalAutoTimer);
    festivalAutoTimer = null;
  }

  function restartFestivalAuto() {
    stopFestivalAuto();
    startFestivalAuto();
  }

  if (festStage) {
    festStage.addEventListener("mouseenter", stopFestivalAuto);
    festStage.addEventListener("mouseleave", startFestivalAuto);
    festStage.addEventListener("focusin", stopFestivalAuto);
    festStage.addEventListener("focusout", startFestivalAuto);
  }

  // 초기값
  applyFestival(0, true);
  startFestivalAuto();

  /* ============================================================
     관심 축제 토글
     ============================================================ */
  function toggleFav(title) {
    const wasOn = favs.has(title) || visited.has(title);
    if (wasOn) {
      favs.delete(title);
      visited.delete(title);
    } else {
      favs.add(title);
      burst(); // 폭죽 단발 발사
    }
    saveFavs();
    renderPassport();
    return !wasOn;
  }

  fFav.addEventListener("click", () => {
    const f = FESTIVALS[currentIdx];
    const nowOn = toggleFav(f.title);
    fFav.classList.toggle("is-on", nowOn);
    fFav.classList.add("is-pop");
    fFav.querySelector(".label").textContent = nowOn ? "여권에 담김" : "여권에 담기";
    fFav.setAttribute("aria-pressed", nowOn ? "true" : "false");
    // 상태 배지 갱신
    const status = statusOf(f.title);
    const fStatus = $("#fStatus");
    if (fStatus) {
      fStatus.dataset.status = status;
      fStatus.textContent = statusLabel(status);
    }
    setTimeout(() => fFav.classList.remove("is-pop"), 480);
  });

  /* ============================================================
     캘린더
     ============================================================ */
  const calLabel = $("#calLabel");
  const calGrid = $("#calGrid");
  const today = new Date();
  let curY = today.getFullYear(), curM = today.getMonth() + 1;

  function resolveCalendarFestival(ev) {
    if (ev.festivalId) {
      const festival = FESTIVALS.find((f) => f.id === ev.festivalId);
      if (festival) return festival;
    }
    if (ev.detail) return ev.detail;
    return {
      tag: "MONTHLY",
      title: ev.name,
      desc: `${ev.name}의 일정과 장소를 확인할 수 있는 월간 축제 상세입니다.`,
      date: ev.date || "일정 확인 필요",
      place: ev.place || "대전 중구 일원",
      host: ev.host || "대전 중구청",
      bg: `radial-gradient(ellipse at 45% 35%, ${ev.color || "#ffb347"} 0%, #344054 55%, #101828 100%)`,
      color: ev.color || "#ffb347",
      programs: ["세부 프로그램 준비 중", "현장 안내 부스", "지역 연계 이벤트"],
    };
  }

  function renderCalendar(y, m) {
    calLabel.innerHTML =
      `<span class="cal-year">${y}</span><span class="cal-month">${String(m).padStart(2, "0")}월</span>`;
    calGrid.innerHTML = "";
    const first = new Date(y, m - 1, 1);
    const daysInMonth = new Date(y, m, 0).getDate();
    const startDay = first.getDay();
    const key = `${y}-${String(m).padStart(2, "0")}`;
    const events = CALENDAR_EVENTS[key] || [];

    // 빈 칸
    for (let i = 0; i < startDay; i++) {
      const empty = document.createElement("div");
      empty.className = "calendar__cell is-empty";
      calGrid.appendChild(empty);
    }
    for (let d = 1; d <= daysInMonth; d++) {
      const cell = document.createElement("div");
      const date = new Date(y, m - 1, d);
      const dow = date.getDay(); // 0=일, 6=토
      const isToday =
        y === today.getFullYear() &&
        m === today.getMonth() + 1 &&
        d === today.getDate();

      cell.className = "calendar__cell";
      if (dow === 0) cell.classList.add("is-sun");
      if (dow === 6) cell.classList.add("is-sat");
      if (isToday) cell.classList.add("is-today");

      const dayEvents = events.filter((e) => e.d === d);
      const evHTML = dayEvents
        .map(
          (ev) =>
            `<span class="ev" style="--c:${ev.color}" title="${ev.name}">${ev.name}</span>`
        )
        .join("");

      cell.innerHTML = `
        <span class="day">${d}</span>
        ${isToday ? '<span class="today-dot" aria-hidden="true"></span>' : ""}
        ${evHTML}
      `;
      if (dayEvents.length) {
        cell.style.cursor = "pointer";
        cell.addEventListener("click", () => {
          const ev = dayEvents[0];
          openDetail(resolveCalendarFestival(ev));
        });
      }
      calGrid.appendChild(cell);
    }
  }
  $("#calPrev").addEventListener("click", () => {
    curM--; if (curM < 1) { curM = 12; curY--; }
    renderCalendar(curY, curM);
  });
  $("#calNext").addEventListener("click", () => {
    curM++; if (curM > 12) { curM = 1; curY++; }
    renderCalendar(curY, curM);
  });
  renderCalendar(curY, curM);

  /* ============================================================
     숫자 카운트업
     ============================================================ */
  const counters = $$("[data-count]");
  const countObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((e) => {
        if (!e.isIntersecting) return;
        const el = e.target;
        const target = parseInt(el.dataset.count, 10);
        const dur = 1400;
        const start = performance.now();
        function step(t) {
          const p = Math.min(1, (t - start) / dur);
          el.textContent = Math.round(target * (0.2 + 0.8 * (1 - Math.pow(1 - p, 3))));
          if (p < 1) requestAnimationFrame(step);
          else el.textContent = target.toLocaleString();
        }
        requestAnimationFrame(step);
        countObserver.unobserve(el);
      });
    },
    { threshold: 0.4 }
  );
  counters.forEach((c) => countObserver.observe(c));

  /* ============================================================
     모달 - 로그인 / 축제 여권 / 디테일
     ============================================================ */
  const loginModal = $("#loginModal");
  const passportPanel = $("#passportPanel");
  const detailModal = $("#detailModal");

  let lastFocus = null;
  let isLoggedIn = false;

  function openModal(modal) {
    lastFocus = document.activeElement;
    modal.hidden = false;
    const focusable = modal.querySelector(
      "button, [href], input, [tabindex]:not([tabindex='-1'])"
    );
    focusable && focusable.focus();
    document.body.style.overflow = "hidden";
  }
  function closeModal(modal) {
    modal.hidden = true;
    document.body.style.overflow = "";
    lastFocus && lastFocus.focus();
  }
  function closeAll() {
    [loginModal, passportPanel, detailModal].forEach((m) => { if (!m.hidden) closeModal(m); });
  }

  // 트리거 버튼들
  $$('[data-open="login"]').forEach((b) => b.addEventListener("click", () => openModal(loginModal)));
  $$('[data-open="passport"]').forEach((b) => b.addEventListener("click", () => {
    renderPassport();
    openModal(passportPanel);
  }));

  // 닫기
  $$("[data-close]").forEach((b) => b.addEventListener("click", (e) => {
    const m = b.closest(".modal");
    if (m) closeModal(m);
  }));

  // ESC
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeAll();
  });

  // 로그인 처리 (목업)
  document.addEventListener("jg:login", () => {
    isLoggedIn = true;
    const loginBtn = $(".util-btn--login span");
    if (loginBtn) loginBtn.textContent = "내 정보";
    closeModal(loginModal);
    burst();
  });

  // 축제 여권 렌더 (모든 축제를 스탬프 그리드로)
  const stampGrid = $("#stampGrid");
  const passportEmpty = $("#passportEmpty");
  const passportOwner = $("#passportOwner");
  const passportCount = $("#passportCount");
  const passportVisited = $("#passportVisited");
  const passportTotal = $("#passportTotal");

  function renderPassport() {
    passportOwner.textContent = isLoggedIn ? "중구 여행자" : "게스트 여행자";
    passportCount.textContent = favs.size + visited.size;
    passportVisited.textContent = visited.size;
    if (passportTotal) passportTotal.textContent = FESTIVALS.length;

    stampGrid.innerHTML = "";
    FESTIVALS.forEach((f) => {
      const s = statusOf(f.title);
      const li = document.createElement("li");
      li.className = s === "saved" ? "is-saved" : s === "visited" ? "is-visited" : "is-empty";
      li.innerHTML = `
        <span class="pname">${f.title}</span>
        <span class="pdate">${f.date.split(" ")[0]}</span>
        <span class="pmark" aria-hidden="true">${s === "visited" ? "✓" : "✦"}</span>
      `;
      li.title = `${f.title} — ${statusLabel(s)}`;
      li.addEventListener("click", (e) => {
        // shift+클릭 = 참여 완료 토글, 일반 클릭 = 관심 토글
        if (e.shiftKey) {
          if (visited.has(f.title)) {
            visited.delete(f.title);
          } else {
            visited.add(f.title);
            favs.delete(f.title); // 참여 시 관심에서 이동
            burst();
          }
        } else {
          if (visited.has(f.title)) {
            visited.delete(f.title); // 참여 → 관심으로 다운그레이드
            favs.add(f.title);
          } else if (favs.has(f.title)) {
            favs.delete(f.title);
          } else {
            favs.add(f.title);
            burst();
          }
        }
        saveFavs();
        renderPassport();
        if (FESTIVALS[currentIdx]?.title === f.title) applyFestival(currentIdx, true);
      });
      stampGrid.appendChild(li);
    });

    const hasAny = favs.size + visited.size > 0;
    passportEmpty.hidden = hasAny;
  }

  /* ============================================================
     축제 상세 모달
     ============================================================ */
  function openDetail(f) {
    $("#detailTag").textContent = f.tag;
    $("#detailTitle").textContent = f.title;
    $("#detailDesc").textContent = f.desc;
    $("#detailDate").textContent = f.date;
    $("#detailPlace").textContent = f.place;
    $("#detailHost").textContent = f.host;
    $("#detailVisual").style.background = f.bg;
    const programs = $("#detailPrograms");
    programs.innerHTML = "";
    f.programs.forEach((p) => {
      const li = document.createElement("li");
      li.textContent = p;
      programs.appendChild(li);
    });
    const dFav = $("#detailFav");
    const sync = () => {
      const on = favs.has(f.title) || visited.has(f.title);
      dFav.textContent = on ? "여권에 담김 🎫" : "여권에 담기";
      dFav.classList.toggle("is-on", on);
    };
    sync();
    dFav.onclick = () => {
      toggleFav(f.title);
      sync();
      if (FESTIVALS[currentIdx]?.title === f.title) {
        applyFestival(currentIdx, true); // 메인 카드 동기화
      }
    };
    openModal(detailModal);
  }

  fDetail.addEventListener("click", () => openDetail(FESTIVALS[currentIdx]));

  /* ============================================================
     사용자 유형별 진입
     ============================================================ */
  const AUDIENCE_LINKS = {
    local: {
      label: "중구민",
      icon: "🏠",
      links: [
        ["여권 발급", "#"],
        ["대형폐기물 신청", "#"],
        ["무인민원발급기 위치", "#"],
        ["주민자치회", "#"],
        ["복지서비스", "#"],
        ["동 행정복지센터", "#"],
        ["민원편람", "#"],
        ["환경신문고", "#"],
      ],
    },
    tourist: {
      label: "관광객",
      icon: "🎆",
      links: [
        ["대표 축제 보기", "#section-festival"],
        ["월간 축제 캘린더", "#section-calendar"],
        ["중구 지도 인터랙션", "중구 지도/index.html"],
        ["뿌리공원", "#"],
        ["효월드", "#"],
        ["문화관광 누리집", "#"],
        ["맛집 추천", "#"],
        ["주차 안내", "#"],
      ],
    },
    biz: {
      label: "사업자",
      icon: "💼",
      links: [
        ["입찰 공고", "#"],
        ["수의계약 현황", "#"],
        ["인허가 안내", "#"],
        ["창업 지원", "#"],
        ["전통시장", "#"],
        ["중소기업 지원", "#"],
        ["보조금24", "#"],
      ],
    },
    youth: {
      label: "청년·가족",
      icon: "👨‍👩‍👧",
      links: [
        ["청년 일자리", "#"],
        ["육아 종합지원센터", "#"],
        ["아동·청소년 복지", "#"],
        ["교육 프로그램", "#"],
        ["평생교육", "#"],
        ["임신·출산 지원", "#"],
      ],
    },
    senior: {
      label: "어르신",
      icon: "🧑‍🦳",
      links: [
        ["노인복지 안내", "#"],
        ["효월드 / 효문화", "#"],
        ["보건소 건강검진", "#"],
        ["당직 병원", "#"],
        ["치매안심센터", "#"],
        ["경로당 안내", "#"],
      ],
    },
  };

  const audienceResult = $("#audienceResult");
  const audienceCards = $$(".audience-card");
  audienceCards.forEach((card) => {
    card.addEventListener("click", () => {
      const key = card.dataset.audience;
      audienceCards.forEach((c) => c.classList.toggle("is-active", c === card));
      const data = AUDIENCE_LINKS[key];
      if (!data) return;
      audienceResult.innerHTML = `
        <h3>${data.icon} ${data.label} <small>맞춤 바로가기 ${data.links.length}개</small></h3>
        <ul>
          ${data.links.map(([t, h]) => `<li><a href="${h}">${t}</a></li>`).join("")}
        </ul>
      `;
      audienceResult.hidden = false;
    });
  });

  /* ============================================================
     맨 위로
     ============================================================ */
  $("#toTop").addEventListener("click", () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  });

  /* ============================================================
     모바일/메가메뉴 토글 - 우측 전체메뉴 버튼
     ============================================================ */
  $(".util-btn--all").addEventListener("click", () => {
    header.classList.toggle("is-open");
  });
})();
