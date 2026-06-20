# dycjd 프로젝트 수정 구현 명세

## 기준

- 사용자가 말한 `dtcjd`는 실제 링크와 파일 경로 기준으로 `dycjd` 폴더를 의미하는 것으로 본다.
- 기준 URL: `https://wv1760319186530892.zaemit.com/`
- 로컬 기준 원본: `dycjd/대전탐방.html`
- 상단 패럴랙스 기준 파일: `dycjd/parallax_forest_fixed (1).html`
- 현재 중간 병합 파일: `dycjd/대전탐방_merged.html`
- 캘린더 데이터 참고: `assets/js/main.js`
- 지도 기능 참고: `중구 지도/index.html`, `중구 지도/style.css`, `중구 지도/script.js`

## 목표

하나의 메인 HTML 안에서 다음 흐름이 자연스럽게 이어져야 한다.

1. 첫 화면은 `parallax_forest_fixed (1).html`의 숲 패럴랙스 인트로가 나온다.
2. 아래로 스크롤하면 `https://wv1760319186530892.zaemit.com/`의 메인 페이지 데이터와 위치 구성을 바탕으로 한 대전탐방 메인 페이지가 나온다.
3. 메인 페이지 안에 지도 기능이 직접 들어간다.
4. 캘린더는 메인 본문에 상시 노출하지 않고, 버튼이나 메뉴를 눌렀을 때 팝업으로 열린다.
5. 제목과 타이틀은 Paperlogy 9Black을 사용한다.
6. 설명, 본문, 일반 UI 문장은 Pretendard Regular를 사용한다.

## 현재 상태 요약

`dycjd/대전탐방.html`은 외부 기준 URL과 같은 WEVEN 기반 원본 페이지다. 메뉴, 텍스트, 섹션 데이터는 들어 있지만 자동 생성 코드와 외부 의존성이 많다.

`dycjd/parallax_forest_fixed (1).html`은 상단 숲 패럴랙스만 담은 독립 HTML이다. 이미지가 base64로 직접 들어 있어 원본 표현을 보존하기에는 좋지만, 최종 HTML 파일이 무거워지는 단점이 있다.

`dycjd/대전탐방_merged.html`은 이미 숲 패럴랙스와 Leaflet 지도 섹션을 포함하고 있다. 다만 현재 파일은 원본 URL의 메인 페이지를 아래에 그대로 이어붙인 구조가 아니고, 캘린더 팝업도 없으며, 폰트도 Paperlogy/Pretendard 체계가 아니다.

## 디자인 적용 원칙

외부 기준 URL의 디자인은 색상과 모든 스타일을 그대로 복제하지 않는다. 참고할 것은 섹션의 위치, 콘텐츠 흐름, 메뉴 배치, 카드 배치 같은 구조다.

데이터는 원본 안에 있는 것을 누락 없이 사용한다. 메뉴명, 섹션 제목, 설명 문장, 추천 카드, 푸터 정보 등은 `dycjd/대전탐방.html`과 기준 URL의 내용을 기준으로 정리해서 새 마크업에 넣는다.

WEVEN의 `data-wv-*` 자동 생성 구조는 최종 페이지에 그대로 유지하지 않는 것이 좋다. 구현은 유지보수 가능한 시맨틱 HTML, 스코프된 CSS, 독립 JS로 재구성한다.

## 최종 페이지 구조

권장 최종 파일은 `dycjd/대전탐방_merged.html`이다. 기존 원본 `dycjd/대전탐방.html`은 백업과 데이터 추출용으로 둔다.

페이지 순서는 다음과 같이 잡는다.

1. `skip-link`
2. 상단 고정 헤더
3. 숲 패럴랙스 히어로
4. 원본 메인 페이지 기반 콘텐츠
5. 지도 섹션
6. 푸터
7. 캘린더 팝업 모달
8. 공통 스크립트

## 상단 숲 패럴랙스

상단은 반드시 `dycjd/parallax_forest_fixed (1).html`의 시각과 동작을 기준으로 한다.

필수 요소:

- `#scene` 또는 최종 페이지용 `.forest-hero` 컨테이너
- `bg`, `mbt`, `lp`, `rbt`, `lt`, `rt` 레이어
- wheel/touch 기반 또는 페이지 scroll 기반 진행도 제어
- 검정 배경에서 숲이 열리는 동작
- 레이어별 fade/slide 순서 유지

구현 선택:

- 원본 표현 우선: `parallax_forest_fixed (1).html`의 base64 이미지를 그대로 이식한다.
- 성능 우선: base64 이미지를 이미지 파일로 분리해서 `assets/img/forest-*.png`처럼 참조한다.

현재 사용자는 “이게 있어야 한다”고 했으므로 1차 구현은 원본 표현 우선으로 잡는다. 다만 최종 배포 전에는 이미지 파일 분리 여부를 한 번 더 판단한다.

## 메인 페이지 콘텐츠

패럴랙스 아래에는 기준 URL의 메인 페이지가 보여야 한다. 구현 시 원본의 자동 생성 HTML을 그대로 붙이지 말고, 원본 안의 실제 데이터만 정리해서 새 구조에 넣는다.

사용해야 할 주요 데이터:

- 사이트명: `대전탐방`
- 메뉴: `대전 관광`, `대전 잇슈`, `날씨 정보`, `추천`, `여행 정보`
- 하위 메뉴: `지금의 대전`, `전시/공연/축제/행사`, `3일 예보`, `추천 코스`, `인기 장소`, `트래블 라운지`, `대전 굿즈샵`, `투어 프로그램`, `가이드북`, `교통`, `숙박`
- 메인 카피: `대전 여행, 최고의 추천`, `대전 관광, 실시간 정보 제공`
- 설명 문장: 대전 방문, 인기 명소, 실시간 여행 정보, 행사 일정, 날씨 정보 관련 문장
- 카드 데이터: `대전 행사, 풍성한 경험`, `대전투어, 특별한 경험을 선물하세요`, `대전 여행의 시작`
- 푸터 정보: `대전 관광`, `35242) 대전광역시 서구 둔산로 100`, `042-120`, `1330`, `Copyright 2022 © DAEJEON METROPOLITAN CITY. All rights reserved`

배치 방향:

- 헤더는 원본처럼 상단에 두되, 패럴랙스 구간에서 가독성을 해치지 않게 반투명 또는 스크롤 후 고정형으로 둔다.
- 원본 메인의 큰 비주얼 영역은 패럴랙스 다음 첫 섹션으로 이어지게 한다.
- 추천 카드 3개는 원본처럼 가로 카드 또는 반응형 그리드로 배치한다.
- 날씨, 추천, 여행 정보 메뉴는 실제 페이지가 없으면 앵커 또는 비활성 링크로 두고, 추후 연결 가능하게 주석 없이 명확한 href 정책을 둔다.

## 캘린더 팝업

캘린더는 본문 섹션으로 바로 보이지 않게 한다. 헤더 메뉴, CTA 버튼, 또는 카드 버튼을 누르면 팝업으로 열린다.

권장 트리거:

- 헤더 메뉴에 `캘린더` 버튼 추가
- 메인 카드 또는 지도 주변에 `축제 캘린더 보기` 버튼 추가

필수 동작:

- `role="dialog"`와 `aria-modal="true"` 적용
- 닫기 버튼 제공
- dim 영역 클릭 시 닫힘
- `Escape` 키로 닫힘
- 열렸을 때 body 스크롤 잠금
- 닫힌 뒤 트리거 버튼으로 focus 복귀

데이터:

- `assets/js/main.js`의 축제/캘린더 데이터 구조를 기준으로 사용한다.
- 월 이동 버튼, 오늘 표시, 이벤트가 있는 날짜 표시를 유지한다.
- 날짜 클릭 시 해당 날짜의 축제 리스트를 모달 내부에서 보여준다.

## 지도 섹션

지도는 메인 페이지에 직접 들어가야 한다. 새 창 링크형 카드가 아니라 인라인 인터랙션이어야 한다.

기준 기능:

- `중구 지도/script.js`의 동별 좌표와 축제 데이터 사용
- Leaflet 지도 사용
- 동 마커 클릭 시 우측 또는 하단 패널에 축제 상세 표시
- 축제가 있는 동 리스트 클릭 시 지도 이동
- 빈 지도 클릭 시 선택 해제

구현 주의:

- `중구 지도/style.css`를 그대로 링크하면 안 된다. 이 파일은 `html`, `body`, `.map-layout`을 전역으로 제어해서 메인 페이지 스크롤을 깨뜨릴 수 있다.
- 지도 CSS는 `.dj-map-embed` 같은 부모 클래스로 스코프 처리한다.
- 지도 id는 `map` 대신 `djMap`처럼 고유 id를 사용한다.
- JS도 `L.map("djMap")` 기준으로 수정한다.
- 지도 섹션이 화면에 보인 뒤 `invalidateSize()`를 한 번 호출해 Leaflet 렌더링 틀어짐을 막는다.
- 외부 타일 서버를 쓰므로 네트워크가 없을 때의 fallback 문구를 준비한다.

## 폰트 정책

제목, 섹션 타이틀, 카드 제목, 모달 제목, 지도 패널 제목은 Paperlogy 9Black을 사용한다.

본문, 설명, 버튼, 메뉴, 리스트, 캘린더 날짜, 지도 패널 설명은 Pretendard Regular를 사용한다.

권장 CSS:

```css
@font-face {
  font-family: "Paperlogy";
  src: url("../assets/fonts/Paperlogy-9Black.woff2") format("woff2");
  font-weight: 900;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: "Pretendard";
  src: url("../assets/fonts/Pretendard-Regular.woff2") format("woff2");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}

:root {
  --font-title: "Paperlogy", "Pretendard", system-ui, sans-serif;
  --font-body: "Pretendard", system-ui, sans-serif;
}

body {
  font-family: var(--font-body);
  font-weight: 400;
}

h1, h2, h3,
.section-title,
.modal__title,
.map-panel-title {
  font-family: var(--font-title);
  font-weight: 900;
}
```

폰트 파일이 현재 repo에 없으면 `assets/fonts/` 폴더를 만들고 `Paperlogy-9Black.woff2`, `Pretendard-Regular.woff2`를 추가해야 한다. 외부 CDN을 쓸 수도 있지만, 배포 안정성을 생각하면 로컬 폰트 파일을 권장한다.

## 구현 순서

1. `dycjd/대전탐방_merged.html`을 작업 대상으로 정한다.
2. 현재 merged 파일의 커스텀 intro 섹션을 원본 URL 기반 메인 데이터 구조로 재정리한다.
3. 상단 패럴랙스는 `parallax_forest_fixed (1).html`의 레이어와 동작을 기준으로 유지한다.
4. 헤더 메뉴에 `캘린더` 트리거를 추가한다.
5. 기존 inline calendar 섹션이 있다면 제거하고, 모달 내부 컴포넌트로 이동한다.
6. `assets/js/main.js`의 캘린더 데이터와 렌더 함수를 모달용으로 분리해서 적용한다.
7. 지도는 현재 merged 파일의 `.dj-map-embed` 방식을 유지하되, 데이터 누락 여부를 `중구 지도/script.js`와 대조한다.
8. Paperlogy/Pretendard `@font-face`를 추가하고 기존 Noto Sans KR, Playfair Display 의존성을 제거한다.
9. 모바일에서 패럴랙스, 메인 섹션, 캘린더 모달, 지도 패널이 겹치지 않는지 확인한다.

## 완료 기준

- 첫 화면이 숲 패럴랙스로 시작한다.
- 스크롤하면 대전탐방 메인 페이지 콘텐츠가 이어진다.
- 원본 URL/로컬 원본에 있는 텍스트 데이터가 누락되지 않는다.
- 캘린더는 버튼 클릭 시 팝업으로 열린다.
- 지도는 메인 페이지 안에서 직접 클릭 가능하다.
- 제목과 타이틀은 Paperlogy 9Black이다.
- 본문과 설명은 Pretendard Regular다.
- 모바일에서 텍스트와 지도 패널이 겹치지 않는다.
- Leaflet 로딩 실패 시 페이지 전체가 깨지지 않는다.

## 확인 메모

외부 기준 URL은 2026-06-20에 HTTP 200으로 확인했고, 로컬 `dycjd/대전탐방.html`과 같은 WEVEN 기반 `대전탐방` 페이지로 확인된다.

현재 `dycjd/대전탐방_merged.html`은 다음 구현의 시작점으로 쓸 수 있지만, 요청사항 기준으로는 캘린더 팝업, 원본 메인 데이터 전체 반영, Paperlogy/Pretendard 폰트 적용 작업이 남아 있다.
