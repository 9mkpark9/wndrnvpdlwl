/* ==========================================================================
   대전 중구 동별 축제 지도 - Leaflet 실제 지도 기반
   ========================================================================== */
(() => {
  "use strict";

  /* ── 데이터 ─────────────────────────────────────────────────
     실제 동 위치(대략 중심점) + 축제 정보
     ──────────────────────────────────────────────────────────── */
  const DONGS = [
    // 도심권
    { name: "중촌동",       latlng: [36.339, 127.420] },
    { name: "은행선화동",   latlng: [36.331, 127.421] },
    { name: "용두동",       latlng: [36.327, 127.413], fest: {
        name: "제9회 용두동 마을축제 동네방네 하하하",
        date: "2026.11.08 (토) 10:30 ~ 16:30",
        place: "서대전초등학교 운동장",
    }},
    { name: "목동",         latlng: [36.330, 127.408], fest: {
        name: "제5회 목동 어울림 한마당 축제",
        date: "2026.11.01 (토) 09:00 ~ 15:00",
        place: "중촌문화공원",
    }},
    { name: "대흥동",       latlng: [36.327, 127.428] },
    { name: "오류동",       latlng: [36.328, 127.402] },
    { name: "태평1동",      latlng: [36.324, 127.391] },
    { name: "태평2동",      latlng: [36.320, 127.397] },
    { name: "유천1동",      latlng: [36.314, 127.392] },
    { name: "유천2동",      latlng: [36.317, 127.398] },

    // 산성·문화권
    { name: "산성동",       latlng: [36.310, 127.402], fest: {
        name: "제2회 산성주민과 함께하는 김장 체험축제",
        date: "2026.11.15 (토) 10:00 ~ 17:00",
        place: "중구체육복지센터 (실내·주차장)",
    }},
    { name: "문화1동",      latlng: [36.311, 127.413] },
    { name: "문화2동",      latlng: [36.314, 127.408], fest: {
        name: "문화 Jump Festival",
        date: "2026.10.25 (토) 09:00 ~ 18:00",
        place: "대문중학교 대강당",
    }},
    { name: "대사동",       latlng: [36.316, 127.420] },
    { name: "부사동",       latlng: [36.318, 127.426], fest: {
        name: "제2회 부사골 보운향기 축제",
        date: "2026.10.25 (토) 12:00 ~ 20:00",
        place: "한화생명 볼파크 야외공원",
    }},
    { name: "문창동",       latlng: [36.314, 127.430], fest: {
        name: "제2회 문창동 엿장수놀이 축제",
        date: "2026.11.01 (토) 10:00 ~ 21:00",
        place: "문창동 천변·하상주차장",
    }},
    { name: "석교동",       latlng: [36.312, 127.430], fest: {
        name: "제11회 돌다리 한마음축제",
        date: "2026.10.18 (토) 10:00 ~ 16:00",
        place: "석교초등학교 운동장",
    }},
    { name: "옥계동",       latlng: [36.303, 127.434] },

    // 남부권 (자연 마을)
    { name: "사정동",       latlng: [36.287, 127.405] },
    { name: "안영동",       latlng: [36.275, 127.395] },
    { name: "침산동",       latlng: [36.265, 127.395] },
    { name: "무수동",       latlng: [36.255, 127.408] },
    { name: "구완동",       latlng: [36.248, 127.420] },
    { name: "목달동",       latlng: [36.235, 127.420] },
    { name: "정생동",       latlng: [36.225, 127.405] },
    { name: "금동",         latlng: [36.205, 127.422] },
    { name: "어남동",       latlng: [36.190, 127.418] },
  ];

  /* ── DOM ─────────────────────────────────────────────────── */
  const $ = (sel) => document.querySelector(sel);
  const panelHint = $("#panelHint");
  const panelContent = $("#panelContent");
  const dongListEl = $("#dongList");
  const totalFests = $("#totalFests");
  const totalDongs = $("#totalDongs");

  /* ── 통계 ────────────────────────────────────────────────── */
  const festDongs = DONGS.filter((d) => d.fest);
  totalFests.textContent = festDongs.length;
  totalDongs.textContent = DONGS.length;

  /* ── Leaflet 초기화 ──────────────────────────────────────── */
  // 중구 전체가 담기는 중심점
  const CENTER = [36.290, 127.413];
  const map = L.map("map", {
    center: CENTER,
    zoom: 12,
    zoomControl: true,
    attributionControl: true,
    minZoom: 11,
    maxZoom: 17,
  });

  // Carto Dark Matter (다크 톤) - 라벨까지 다크에 어울리는 베이스
  L.tileLayer("https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png", {
    attribution:
      '© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors · © <a href="https://carto.com/attributions">CARTO</a>',
    subdomains: "abcd",
    maxZoom: 19,
  }).addTo(map);

  // 지도 범위를 모든 동이 보이도록 자동 fit
  const bounds = L.latLngBounds(DONGS.map((d) => d.latlng));
  map.fitBounds(bounds, { padding: [60, 60] });

  /* ── 마커 ────────────────────────────────────────────────── */
  const markers = {};

  function makeIcon(dong) {
    const hasFest = !!dong.fest;
    const html = `
      ${hasFest ? '<div class="dong-marker__pulse"></div>' : ""}
      <div class="dong-marker__dot"></div>
      <span class="dong-marker__label">${dong.name}</span>
    `;
    return L.divIcon({
      className: `dong-marker ${hasFest ? "" : "dong-marker--quiet"}`,
      html,
      iconSize: [26, 26],
      iconAnchor: [13, 13],
    });
  }

  DONGS.forEach((d) => {
    const marker = L.marker(d.latlng, { icon: makeIcon(d), riseOnHover: true }).addTo(map);
    marker.on("click", () => selectDong(d));
    markers[d.name] = marker;
  });

  /* ── 동 리스트 (축제 있는 동) ────────────────────────────── */
  festDongs.forEach((d) => {
    const li = document.createElement("li");
    li.dataset.name = d.name;
    const dateShort = (d.fest.date || "").split(" ")[0];
    li.innerHTML = `
      <span class="ld-dot"></span>
      <span class="ld-name">${d.name}</span>
      <span class="ld-date">${dateShort}</span>
    `;
    li.addEventListener("click", () => selectDong(d, { fly: true }));
    dongListEl.appendChild(li);
  });

  /* ── 선택 동작 ───────────────────────────────────────────── */
  let activeName = null;
  function selectDong(d, opts = {}) {
    // 마커 active 클래스 토글
    Object.entries(markers).forEach(([name, m]) => {
      const el = m.getElement();
      if (el) el.classList.toggle("is-active", name === d.name);
    });
    // 리스트 active 토글
    document.querySelectorAll("#dongList li").forEach((li) => {
      li.classList.toggle("is-active", li.dataset.name === d.name);
    });

    // 패널 렌더
    panelHint.style.display = "none";
    panelContent.innerHTML = renderDongCard(d);

    // 지도 이동
    if (opts.fly) {
      map.flyTo(d.latlng, Math.max(map.getZoom(), 14), { duration: 0.8 });
    } else {
      map.panTo(d.latlng, { animate: true });
    }
    activeName = d.name;
  }

  function renderDongCard(d) {
    const fest = d.fest;
    if (fest) {
      return `
        <div class="dong-card">
          <h3 class="dong-card__name">${d.name}</h3>
          <span class="dong-card__tag is-yes">2026 온마을축제 참여</span>
          <div class="dong-card__fest">
            <h4>${fest.name}</h4>
            <div class="row"><i>📅</i><span>${fest.date}</span></div>
            <div class="row"><i>📍</i><span>${fest.place}</span></div>
          </div>
        </div>
      `;
    }
    return `
      <div class="dong-card">
        <h3 class="dong-card__name">${d.name}</h3>
        <span class="dong-card__tag is-no">축제 정보 없음</span>
        <div class="dong-card__empty">
          이 동은 2026 온마을축제 일정에<br>등록된 축제가 없습니다.
        </div>
      </div>
    `;
  }

  /* ── 지도 빈 영역 클릭 시 패널 안내 복귀 ─────────────────── */
  map.on("click", (e) => {
    // 마커 클릭은 자체 이벤트가 먼저 — 여기까지 오면 지도 빈 영역
    if (e.originalEvent && e.originalEvent.target.closest(".dong-marker")) return;
    Object.values(markers).forEach((m) => {
      const el = m.getElement();
      if (el) el.classList.remove("is-active");
    });
    document.querySelectorAll("#dongList li").forEach((li) => li.classList.remove("is-active"));
    panelContent.innerHTML = "";
    panelHint.style.display = "";
    activeName = null;
  });

  /* ── 첫 진입: 축제가 가장 가까운 동 자동 선택 (선택사항) ── */
  // 예: 효문화 분위기 첫 선택
  // setTimeout(() => selectDong(festDongs[0], { fly: false }), 800);
})();
