# dycjd HTML 병합 및 지도 기능 적용 검토

## 검토 대상

- `dycjd/대전탐방.html`
- `dycjd/parallax_forest_fixed (1).html`
- `index.html`
- `assets/css/main.css`
- `assets/js/main.js`
- `assets/img/forest-*.png`
- `중구 지도/index.html`
- `중구 지도/style.css`
- `중구 지도/script.js`

## 현재 구조

`dycjd/대전탐방.html`은 WEVEN에서 저장된 대전 관광 페이지입니다. 헤더, 메뉴, 슬라이더, 푸터, 외부 스크립트 참조가 많이 포함되어 있고, 본문은 자동 생성된 `data-wv-*` 블록 중심으로 구성되어 있습니다.

`dycjd/parallax_forest_fixed (1).html`은 숲 패럴랙스만 담은 독립 HTML입니다. 이미지가 모두 `data:image/png;base64`로 박혀 있어 그대로 합치면 병합 파일이 매우 무거워집니다.

루트 `index.html`에는 이미 같은 숲 패럴랙스가 더 정리된 형태로 들어 있습니다. 이 버전은 `assets/img/forest-bg.png`, `forest-mbt.png`, `forest-lp.png`, `forest-rbt.png`, `forest-lt.png`, `forest-rt.png`를 사용하고, 동작은 `assets/js/main.js`의 `Hero - 숲 패럴랙스` 코드가 담당합니다.

루트 `index.html`의 지도 섹션은 실제 지도 기능을 직접 포함하지 않고, `중구 지도/index.html`을 새 창으로 여는 미리보기 카드입니다. 실제 Leaflet 지도 기능은 `중구 지도/index.html`, `중구 지도/style.css`, `중구 지도/script.js`에 있습니다.

## 병합 방향

기준 파일은 `dycjd/대전탐방.html`로 잡는 것이 맞습니다. 이유는 이 파일이 실제 대전탐방 페이지의 전체 레이아웃, 메뉴, 콘텐츠, 푸터를 이미 가지고 있기 때문입니다.

`parallax_forest_fixed (1).html`은 전체 HTML을 통째로 넣지 말고, 루트 `index.html`에 있는 asset 기반 숲 패럴랙스 구조로 대체해서 넣는 것이 안전합니다.

권장 결과 파일은 원본을 보존하는 방식으로 `dycjd/대전탐방_merged.html`을 새로 만드는 것입니다. 검수 후 문제가 없을 때만 기존 `dycjd/대전탐방.html`을 교체하는 편이 안전합니다.

## 숲 패럴랙스 이식 범위

가져올 HTML 구조는 루트 `index.html`의 hero 내부 숲 레이어입니다.

```html
<div class="forest" id="forest" aria-hidden="true">
  <div class="forest__layer" id="bg"><img src="../assets/img/forest-bg.png" alt="" /></div>
  <div class="forest__layer forest__layer--tree" id="mbt"><img src="../assets/img/forest-mbt.png" alt="" /></div>
  <div class="forest__layer forest__layer--tree" id="lp"><img src="../assets/img/forest-lp.png" alt="" /></div>
  <div class="forest__layer forest__layer--tree" id="rbt"><img src="../assets/img/forest-rbt.png" alt="" /></div>
  <div class="forest__layer forest__layer--tree" id="lt"><img src="../assets/img/forest-lt.png" alt="" /></div>
  <div class="forest__layer forest__layer--tree" id="rt"><img src="../assets/img/forest-rt.png" alt="" /></div>
</div>
```

`dycjd` 폴더 안의 HTML에서 쓰므로 이미지 경로는 `assets/...`가 아니라 `../assets/...`로 맞춰야 합니다.

가져올 CSS는 `assets/css/main.css`의 `.forest`, `.forest__layer`, `.forest__layer img`, `.forest__layer--tree` 관련 규칙입니다.

가져올 JS는 `assets/js/main.js`의 `Hero - 숲 패럴랙스` 블록입니다. 단, 현재 코드는 `#hero` 섹션을 기준으로 동작하므로 병합 페이지에서도 패럴랙스 섹션에 `id="hero"` 또는 별도 id를 지정하고 JS 선택자를 그 id에 맞춰야 합니다.

## 지도 기능 적용 방식

### 1안: 루트 index와 같은 지도 미리보기 카드

가장 안전한 방식입니다. `dycjd/대전탐방.html` 안에 지도 섹션을 추가하고, 클릭 시 `../중구 지도/index.html`을 열도록 합니다.

필요한 것:

- 루트 `index.html`의 `section-map` HTML
- `assets/css/main.css`의 `.map-section`, `.map-section__inner`, `.map-card`, `.map-card--image`, `.map-card__badge`, `.map-card__cta` 관련 CSS
- 이미지 경로 `../중구 지도/중구.jpg`
- 링크 경로 `../중구 지도/index.html`

장점:

- 기존 WEVEN 페이지 전역 스타일과 충돌 위험이 낮습니다.
- Leaflet CDN과 지도 타일 네트워크 상태에 직접 영향을 덜 받습니다.
- 병합 작업이 짧고 검수가 쉽습니다.

단점:

- 페이지 안에서 바로 마커를 클릭하는 완전한 지도 기능은 아닙니다.
- 실제 인터랙션은 새 지도 페이지에서 실행됩니다.

### 2안: Leaflet 지도를 병합 페이지 안에 직접 삽입

사용자가 “새 창이 아니라 병합 페이지 안에서 바로 지도 클릭 기능을 쓰고 싶다”는 의미라면 이 방식입니다.

필요한 것:

- `중구 지도/index.html`의 `<main class="map-layout">` 내부 구조
- Leaflet CSS CDN
- Leaflet JS CDN
- `중구 지도/script.js`의 `DONGS`, 마커 생성, 패널 렌더링 로직
- `중구 지도/style.css`의 지도 관련 CSS

주의할 점:

- `중구 지도/style.css`를 그대로 링크하면 안 됩니다. 이 파일은 `html, body { height: 100%; overflow: hidden; }`와 `.map-layout { position: fixed; ... }`를 포함해서 대전탐방 전체 페이지 스크롤을 망가뜨릴 수 있습니다.
- 인라인 적용 시 `.map-layout`, `.map-top`, `.map-panel`, `.map-canvas` 계열 CSS를 `.dj-map-embed` 같은 부모 클래스로 스코프를 씌워야 합니다.
- `script.js`는 `L.map("map")`을 사용하므로, 병합 페이지 안의 지도 컨테이너 id가 중복되지 않게 `id="djMap"` 등으로 바꾸고 JS도 같이 수정해야 합니다.
- Leaflet 지도 타일은 외부 네트워크가 필요합니다. 오프라인 또는 내부망에서는 지도 배경이 안 뜰 수 있습니다.

## 권장 구현 순서

1. `dycjd/대전탐방.html`을 복사해서 `dycjd/대전탐방_merged.html`을 만듭니다.
2. 대전탐방 본문 상단 또는 기존 메인 비주얼 위치에 숲 패럴랙스 섹션을 추가합니다.
3. 패럴랙스 이미지는 `../assets/img/forest-*.png`를 참조하게 합니다.
4. 패럴랙스 CSS와 JS는 루트 `index.html`/`assets` 기준의 정리된 버전만 가져옵니다.
5. 지도는 우선 1안인 미리보기 카드 방식으로 붙입니다.
6. 사용자가 병합 페이지 안에서 직접 지도 조작을 원하면 2안으로 확장합니다.
7. 로컬 브라우저에서 스크롤, 헤더 메뉴, 숲 애니메이션, 지도 링크 또는 Leaflet 지도 동작을 확인합니다.

## 확인해야 할 위험 요소

- 현재 `dycjd` 폴더에는 `대전탐방_files` 의존 폴더가 보이지 않습니다. `대전탐방.html`이 참조하는 CSS/JS/이미지 파일이 없으면 원본 자체가 로컬에서 완전히 렌더링되지 않을 수 있습니다.
- `parallax_forest_fixed (1).html`의 base64 이미지를 그대로 옮기면 파일 크기가 커지고 유지보수가 어려워집니다.
- 지도 전체 CSS를 그대로 붙이면 페이지 스크롤과 레이아웃이 깨질 수 있습니다.
- Leaflet CDN을 쓰는 경우 인터넷 연결이 필요합니다.
- `id="bg"`, `id="map"`처럼 일반적인 id는 다른 코드와 충돌할 수 있으므로 병합 시 중복 여부를 확인해야 합니다.

## 결론

1차 병합은 `dycjd/대전탐방.html`을 베이스로 하고, `parallax_forest_fixed (1).html`의 목적만 루트 `index.html`의 asset 기반 패럴랙스 구현으로 이식하는 방향이 맞습니다.

지도는 먼저 루트 `index.html`과 같은 미리보기 카드 방식으로 넣는 것을 권장합니다. 실제 지도 클릭 기능까지 같은 페이지 안에 넣어야 한다면 `중구 지도/style.css`를 그대로 붙이지 말고, 스코프 처리된 별도 지도 섹션 CSS/JS로 재구성해야 합니다.
