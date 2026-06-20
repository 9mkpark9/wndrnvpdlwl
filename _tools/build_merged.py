#!/usr/bin/env python3
"""
Build a fully self-contained dycjd/대전탐방_merged.html
- Embeds all forest PNG layers as base64 data URIs (no external image refs)
- Embeds the dong map data (Leaflet from CDN; same as 중구 지도 original)
- Inlines all CSS/JS in one file
"""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMG_DIR = ROOT / "assets" / "img"
OUT = ROOT / "dycjd" / "대전탐방_merged.html"


def b64(path: Path) -> str:
    return base64.b64encode(path.read_bytes()).decode("ascii")


def png(name: str) -> str:
    return f"data:image/png;base64,{b64(IMG_DIR / name)}"


FOREST = {
    "bg":  png("forest-bg.png"),
    "mbt": png("forest-mbt.png"),
    "lp":  png("forest-lp.png"),
    "rbt": png("forest-rbt.png"),
    "lt":  png("forest-lt.png"),
    "rt":  png("forest-rt.png"),
}

HTML = r"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>대전탐방 · 숲에서 시작하다</title>
  <meta name="description" content="대전 중구의 숲에서 출발해 동별 축제를 지도 위에서 탐방하세요." />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700;900&family=Playfair+Display:wght@700;900&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"
        integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=" crossorigin="" />
  <style>
    :root {
      --c-brand: #d63b3b;
      --c-brand-deep: #b62a2a;
      --c-accent: #ffb347;
      --c-gold: #ffd76e;
      --c-warm: #ff7a59;
      --c-ink: #1d1f2c;
      --c-ink-2: #4a4f63;
      --c-paper: #f5ede0;
      --c-line: #e6e0d0;
      --max-w: 1200px;
      --t-fast: 200ms cubic-bezier(.2,.7,.2,1);
      --t-base: 400ms cubic-bezier(.2,.7,.2,1);
    }
    *, *::before, *::after { box-sizing: border-box; }
    html { scroll-behavior: smooth; }
    body {
      margin: 0;
      font-family: "Noto Sans KR", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      color: var(--c-ink);
      background: #fff;
      line-height: 1.55;
      -webkit-font-smoothing: antialiased;
    }
    a { color: inherit; text-decoration: none; }
    button { font-family: inherit; cursor: pointer; border: 0; background: none; }
    img { max-width: 100%; }
    .container { width: min(var(--max-w), 100% - 48px); margin-inline: auto; }
    .skip-link {
      position: absolute; left: -9999px;
      background: var(--c-ink); color: #fff;
      padding: 8px 12px; border-radius: 6px;
    }
    .skip-link:focus { left: 16px; top: 16px; z-index: 9999; }

    /* ── Header ── */
    .dt-header {
      position: fixed; top: 0; left: 0; right: 0; z-index: 50;
      background: rgba(255,255,255,0.92);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--c-line);
    }
    .dt-header__inner {
      display: flex; align-items: center; justify-content: space-between;
      height: 64px;
    }
    .dt-header__logo {
      display: flex; align-items: center; gap: 10px;
      font-weight: 900; font-size: 18px; letter-spacing: -.01em;
    }
    .dt-header__logo i {
      width: 32px; height: 32px;
      border-radius: 10px;
      background: linear-gradient(135deg, var(--c-brand), var(--c-accent));
      display: grid; place-items: center;
      color: #fff; font-style: normal; font-size: 16px;
    }
    .dt-nav { display: flex; gap: 28px; }
    .dt-nav a {
      font-size: 14px; font-weight: 500; color: var(--c-ink-2);
      transition: color var(--t-fast);
    }
    .dt-nav a:hover { color: var(--c-brand); }
    .dt-header__cta {
      padding: 10px 18px;
      background: var(--c-brand); color: #fff;
      border-radius: 999px;
      font-size: 13px; font-weight: 700;
      transition: background-color var(--t-fast), transform var(--t-fast);
    }
    .dt-header__cta:hover { background: var(--c-brand-deep); transform: translateY(-1px); }
    @media (max-width: 720px) { .dt-nav { display: none; } }

    /* ── Hero - 숲 패럴랙스 ── */
    .hero {
      position: relative;
      height: 240vh;
      background: #000;
      color: #fff;
      isolation: isolate;
    }
    .hero__sticky {
      position: sticky; top: 0;
      height: 100vh; min-height: 600px;
      overflow: hidden;
    }
    .forest { position: absolute; inset: 0; z-index: 1; }
    .forest__layer {
      position: absolute; inset: 0;
      overflow: hidden;
      will-change: transform, opacity;
    }
    .forest__layer img {
      position: absolute; inset: 0;
      width: 100%; height: 100%;
      object-fit: cover;
      display: block;
      pointer-events: none; user-select: none;
    }
    .forest__layer--tree { mix-blend-mode: screen; }

    .hero__veil {
      position: absolute; inset: 0;
      z-index: 2;
      pointer-events: none;
      background:
        radial-gradient(ellipse at 50% 45%, transparent 0%, rgba(0,0,0,0.18) 55%, rgba(0,0,0,0.55) 100%),
        linear-gradient(180deg, rgba(0,0,0,0.45) 0%, transparent 30%, transparent 70%, rgba(0,0,0,0.55) 100%);
    }
    .hero__content {
      position: relative; z-index: 4;
      height: 100%;
      display: flex; flex-direction: column; justify-content: center;
      width: min(var(--max-w), 100% - 48px);
      margin-inline: auto;
      padding: 80px 0;
      text-shadow: 0 4px 32px rgba(0,0,0,0.45);
    }
    .hero__eyebrow {
      font-size: 12px; letter-spacing: .32em;
      color: rgba(255,255,255,0.7);
      margin: 0 0 24px;
    }
    .hero__title {
      font-size: clamp(40px, 7.6vw, 96px);
      font-weight: 900;
      letter-spacing: -.02em;
      line-height: 1.05;
      margin: 0 0 24px;
      display: flex; flex-wrap: wrap; gap: 0 .25em;
    }
    .hero__title span {
      display: inline-block;
      opacity: 0; transform: translateY(40%);
      background: linear-gradient(180deg, #fff 0%, #ffd9b4 100%);
      -webkit-background-clip: text; background-clip: text;
      color: transparent;
      transition: opacity 600ms ease, transform 700ms cubic-bezier(.2,.7,.2,1);
    }
    .hero__title.is-on span { opacity: 1; transform: translateY(0); }
    .hero__title.is-on span:nth-child(1){ transition-delay:.05s }
    .hero__title.is-on span:nth-child(2){ transition-delay:.15s }
    .hero__title.is-on span:nth-child(3){ transition-delay:.25s }
    .hero__title.is-on span:nth-child(4){ transition-delay:.35s }

    .hero__desc {
      font-size: clamp(15px, 1.6vw, 18px);
      color: rgba(255,255,255,0.85);
      margin: 0 0 36px;
      max-width: 560px;
    }
    .hero__shortcuts { display: flex; gap: 10px; flex-wrap: wrap; }
    .hero__chip {
      display: inline-flex; align-items: center; gap: 8px;
      padding: 12px 22px;
      background: rgba(255,255,255,0.1);
      border: 1px solid rgba(255,255,255,0.22);
      color: #fff;
      border-radius: 999px;
      font-size: 14px; font-weight: 500;
      transition: background-color var(--t-fast), transform var(--t-fast);
    }
    .hero__chip:hover { background: rgba(255,255,255,0.22); transform: translateY(-2px); }
    .hero__chip--primary {
      background: linear-gradient(135deg, var(--c-brand), var(--c-brand-deep));
      border-color: var(--c-brand);
      box-shadow: 0 12px 28px rgba(214,59,59,.35);
    }
    .hero__chip--primary:hover { background: linear-gradient(135deg, var(--c-brand-deep), #8e1f1f); }
    .hero__scroll-hint {
      position: absolute; left: 50%; bottom: 32px; z-index: 4;
      transform: translateX(-50%);
      display: grid; place-items: center; gap: 8px;
      font-size: 11px; letter-spacing: .3em;
      color: rgba(255,255,255,.75);
    }
    .hero__scroll-hint i {
      width: 1px; height: 36px;
      background: rgba(255,255,255,.5);
      position: relative; overflow: hidden;
    }
    .hero__scroll-hint i::after {
      content: ""; position: absolute; top: -100%; left: 0; right: 0;
      height: 100%; background: #fff;
      animation: scrollLine 1.8s ease-in-out infinite;
    }
    @keyframes scrollLine { to { top: 100%; } }

    /* ── reveal & common ── */
    [data-reveal] {
      opacity: 0; transform: translateY(20px);
      transition: opacity 700ms ease, transform 700ms cubic-bezier(.2,.7,.2,1);
      transition-delay: var(--reveal-delay, 0s);
    }
    [data-reveal].is-on { opacity: 1; transform: translateY(0); }
    .section-eyebrow {
      font-size: 12px; letter-spacing: .32em;
      color: var(--c-brand);
      text-transform: uppercase;
      margin: 0 0 14px;
      font-weight: 700;
    }
    .section-title {
      font-size: clamp(28px, 4vw, 48px);
      letter-spacing: -.02em;
      margin: 0 0 16px;
      font-weight: 900;
      line-height: 1.15;
    }
    .section-lead {
      font-size: 16px; color: var(--c-ink-2);
      margin: 0 0 28px;
      max-width: 540px;
    }

    /* ── Intro cards ── */
    .intro-section { padding: 120px 0 100px; background: #fff; }
    .intro-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 24px;
      margin-top: 48px;
    }
    .intro-card {
      padding: 32px 28px;
      background: var(--c-paper);
      border-radius: 22px;
      transition: transform var(--t-base), box-shadow var(--t-base);
    }
    .intro-card:hover { transform: translateY(-6px); box-shadow: 0 20px 40px rgba(15,23,42,.08); }
    .intro-card__icon {
      width: 52px; height: 52px;
      display: grid; place-items: center;
      background: #fff; border-radius: 14px;
      font-size: 24px; margin-bottom: 18px;
    }
    .intro-card h3 { font-size: 20px; margin: 0 0 8px; letter-spacing: -.01em; }
    .intro-card p { margin: 0; color: var(--c-ink-2); font-size: 14px; line-height: 1.65; }
    @media (max-width: 880px) { .intro-grid { grid-template-columns: 1fr; } }

    /* =========================================================
       Map section (Leaflet 인라인 임베드 - 2안)
       페이지 스크롤 깨지지 않도록 모든 스타일은 .dj-map-embed 안에서 스코프
       ========================================================= */
    .map-section {
      background: #04060f;
      color: #fff;
      padding: 100px 0 120px;
    }
    .map-section__intro {
      text-align: center;
      max-width: 680px;
      margin: 0 auto 56px;
    }
    .map-section__intro .section-eyebrow { color: var(--c-gold); }
    .map-section__intro .section-title {
      background: linear-gradient(180deg, #fff 30%, var(--c-gold) 100%);
      -webkit-background-clip: text; background-clip: text;
      color: transparent;
      justify-content: center;
    }
    .map-section__intro .section-lead { color: rgba(255,255,255,.7); margin-left: auto; margin-right: auto; }

    .dj-map-embed {
      width: min(1200px, 100% - 48px);
      margin: 0 auto;
      height: 680px;
      max-height: 80vh;
      border-radius: 22px;
      overflow: hidden;
      border: 1px solid rgba(255,255,255,0.1);
      box-shadow: 0 40px 100px rgba(0,0,0,0.5);
      display: grid;
      grid-template-columns: 1fr 400px;
      position: relative;
      background: #04060f;
    }
    .dj-map-embed__canvas-wrap { position: relative; overflow: hidden; }
    .dj-map-embed__canvas { position: absolute; inset: 0; }
    .dj-map-embed .leaflet-container {
      background: #04060f !important;
      font-family: inherit !important;
      outline: 0;
    }
    .dj-map-embed .leaflet-control-attribution {
      background: rgba(11,15,26,0.7) !important;
      color: rgba(255,255,255,0.5) !important;
      font-size: 10px !important;
      padding: 4px 8px !important;
      backdrop-filter: blur(8px);
    }
    .dj-map-embed .leaflet-control-attribution a { color: var(--c-gold) !important; }
    .dj-map-embed .leaflet-control-zoom a {
      background: rgba(11,15,26,0.85) !important;
      color: #fff !important;
      border: 1px solid rgba(255,255,255,0.1) !important;
      backdrop-filter: blur(8px);
      font-size: 18px !important;
      transition: background-color 160ms ease;
    }
    .dj-map-embed .leaflet-control-zoom a:hover {
      background: var(--c-brand) !important;
      border-color: var(--c-brand) !important;
    }
    .dj-map-embed .leaflet-bar { box-shadow: 0 30px 80px rgba(0,0,0,.5) !important; border: 0 !important; }

    /* 마커 */
    .dj-map-embed .dong-marker {
      position: relative;
      width: 26px !important; height: 26px !important;
      display: grid; place-items: center;
    }
    .dj-map-embed .dong-marker__dot {
      position: relative; z-index: 2;
      width: 14px; height: 14px; border-radius: 50%;
      background: var(--c-gold);
      border: 2px solid #fff;
      box-shadow: 0 4px 10px rgba(0,0,0,0.5);
      transition: transform 200ms ease, background-color 200ms ease;
    }
    .dj-map-embed .dong-marker__pulse {
      position: absolute; left: 50%; top: 50%;
      transform: translate(-50%, -50%);
      width: 14px; height: 14px;
      border-radius: 50%;
      background: var(--c-gold);
      opacity: .6;
      z-index: 1;
      animation: djMarkerPulse 2.4s ease-out infinite;
    }
    @keyframes djMarkerPulse {
      0%   { transform: translate(-50%, -50%) scale(0.6); opacity: 0.7; }
      100% { transform: translate(-50%, -50%) scale(3.2); opacity: 0; }
    }
    .dj-map-embed .dong-marker__label {
      position: absolute; left: 18px; top: 50%;
      transform: translateY(-50%);
      white-space: nowrap;
      background: rgba(11,15,26,0.88);
      color: #fff;
      font-size: 11px; font-weight: 600;
      padding: 3px 8px;
      border-radius: 6px;
      border: 1px solid rgba(255,255,255,0.1);
      pointer-events: none;
      backdrop-filter: blur(6px);
    }
    .dj-map-embed .dong-marker--quiet .dong-marker__dot {
      background: rgba(255,255,255,0.55);
      border-color: rgba(255,255,255,0.7);
    }
    .dj-map-embed .dong-marker--quiet .dong-marker__pulse { display: none; }
    .dj-map-embed .dong-marker.is-active .dong-marker__dot {
      background: var(--c-warm);
      transform: scale(1.4);
      box-shadow: 0 0 0 6px rgba(255,122,89,0.25), 0 6px 16px rgba(0,0,0,0.6);
    }

    /* 범례 */
    .dj-map-embed__legend {
      position: absolute;
      left: 16px; bottom: 16px;
      z-index: 500;
      display: flex; align-items: center; gap: 14px;
      padding: 10px 14px;
      background: rgba(11,15,26,0.78);
      border: 1px solid rgba(255,255,255,0.1);
      border-radius: 999px;
      font-size: 11px;
      color: rgba(255,255,255,0.7);
      backdrop-filter: blur(10px);
    }
    .dj-map-embed__legend .dot {
      display: inline-block;
      width: 9px; height: 9px;
      border-radius: 50%;
      margin-right: 6px;
      vertical-align: middle;
    }
    .dj-map-embed__legend .dot--yes { background: var(--c-gold); }
    .dj-map-embed__legend .dot--no  { background: rgba(255,255,255,0.5); }
    .dj-map-embed__legend .hint {
      padding-left: 10px;
      border-left: 1px solid rgba(255,255,255,0.1);
      color: rgba(255,255,255,0.5);
    }

    /* 사이드 패널 */
    .dj-map-embed__panel {
      background: rgba(11, 15, 26, 0.85);
      border-left: 1px solid rgba(255,255,255,0.1);
      backdrop-filter: blur(20px);
      overflow: hidden;
      display: flex;
    }
    .dj-map-embed__panel-scroll {
      flex: 1;
      overflow-y: auto;
      padding: 24px 22px 28px;
      scrollbar-width: thin;
      scrollbar-color: rgba(255,255,255,0.2) transparent;
    }
    .dj-map-embed__panel-scroll::-webkit-scrollbar { width: 6px; }
    .dj-map-embed__panel-scroll::-webkit-scrollbar-thumb {
      background: rgba(255,255,255,0.2); border-radius: 999px;
    }
    .dj-map-embed__panel-head {
      margin-bottom: 20px;
      padding-bottom: 18px;
      border-bottom: 1px solid rgba(255,255,255,0.1);
    }
    .dj-map-embed__panel-head .eyebrow {
      font-size: 10px; letter-spacing: .3em;
      color: var(--c-gold);
      margin: 0 0 4px;
      font-weight: 700;
      text-transform: uppercase;
    }
    .dj-map-embed__panel-head h2 {
      font-size: 18px; font-weight: 800; margin: 4px 0 0;
      letter-spacing: -.01em;
      color: #fff;
    }
    .dj-map-embed__panel-stats {
      display: flex; align-items: center; gap: 12px;
      margin-top: 12px;
      font-size: 12px; color: rgba(255,255,255,0.5);
    }
    .dj-map-embed__panel-stats strong {
      font-family: "Playfair Display", serif;
      font-size: 22px; color: var(--c-gold); font-weight: 900;
      margin-right: 4px;
    }
    .dj-map-embed__panel-stats .bar {
      width: 1px; height: 14px;
      background: rgba(255,255,255,0.1);
    }
    .dj-map-embed__panel-hint {
      text-align: center;
      padding: 28px 16px;
      background: rgba(255,255,255,0.03);
      border: 1px dashed rgba(255,255,255,0.1);
      border-radius: 14px;
      color: rgba(255,255,255,0.7);
      margin-bottom: 20px;
    }
    .dj-map-embed__panel-hint .hint-icon { font-size: 32px; margin-bottom: 8px; }
    .dj-map-embed__panel-hint p { margin: 0; font-size: 13px; line-height: 1.6; }
    .dj-map-embed__panel-content { margin-bottom: 24px; }
    .dj-map-embed .dong-card { animation: djCardIn 320ms cubic-bezier(.2,.7,.2,1); }
    @keyframes djCardIn {
      from { opacity: 0; transform: translateY(12px); }
      to   { opacity: 1; transform: translateY(0); }
    }
    .dj-map-embed .dong-card__name {
      font-size: 24px; font-weight: 900;
      margin: 0 0 6px;
      background: linear-gradient(180deg, #fff 30%, var(--c-gold) 100%);
      -webkit-background-clip: text; background-clip: text; color: transparent;
      letter-spacing: -.02em;
    }
    .dj-map-embed .dong-card__tag {
      display: inline-block;
      font-size: 11px; letter-spacing: .2em;
      padding: 4px 10px; border-radius: 999px;
      margin-bottom: 14px;
      font-weight: 600;
    }
    .dj-map-embed .dong-card__tag.is-yes {
      background: rgba(255,215,110,0.15); color: var(--c-gold);
      border: 1px solid rgba(255,215,110,0.4);
    }
    .dj-map-embed .dong-card__tag.is-no {
      background: rgba(255,255,255,0.06); color: rgba(255,255,255,0.5);
      border: 1px solid rgba(255,255,255,0.1);
    }
    .dj-map-embed .dong-card__fest {
      padding: 16px;
      background: rgba(255,255,255,0.05);
      border-radius: 12px;
      border: 1px solid rgba(255,255,255,0.1);
    }
    .dj-map-embed .dong-card__fest h4 {
      font-size: 15px; font-weight: 800; margin: 0 0 8px;
      letter-spacing: -.01em; color: #fff;
    }
    .dj-map-embed .dong-card__fest .row {
      display: flex; align-items: center; gap: 10px;
      font-size: 13px; color: rgba(255,255,255,0.7);
      padding: 6px 0;
    }
    .dj-map-embed .dong-card__fest .row i {
      width: 20px; text-align: center; opacity: .8;
      font-style: normal;
    }
    .dj-map-embed .dong-card__empty {
      padding: 20px;
      background: rgba(255,255,255,0.03);
      border-radius: 12px;
      text-align: center;
      color: rgba(255,255,255,0.5);
      font-size: 13px;
    }
    .dj-map-embed .dong-list h3 {
      font-size: 12px;
      color: rgba(255,255,255,0.5);
      letter-spacing: .14em;
      text-transform: uppercase;
      margin: 0 0 10px;
      font-weight: 700;
      padding-bottom: 10px;
      border-bottom: 1px solid rgba(255,255,255,0.1);
    }
    .dj-map-embed .dong-list ul { list-style: none; padding: 0; margin: 0; display: grid; gap: 6px; }
    .dj-map-embed .dong-list li {
      padding: 9px 12px;
      background: rgba(255,255,255,0.03);
      border: 1px solid rgba(255,255,255,0.1);
      border-radius: 10px;
      font-size: 12px;
      color: #fff;
      display: flex; align-items: center; gap: 10px;
      cursor: pointer;
      transition: background-color 160ms ease, transform 160ms ease, border-color 160ms ease;
    }
    .dj-map-embed .dong-list li:hover {
      background: rgba(255,255,255,0.07);
      border-color: rgba(255,215,110,0.3);
      transform: translateX(4px);
    }
    .dj-map-embed .dong-list li.is-active {
      background: rgba(255,122,89,0.12);
      border-color: var(--c-warm);
    }
    .dj-map-embed .dong-list .ld-dot {
      width: 8px; height: 8px; border-radius: 50%;
      background: var(--c-gold); flex: none;
    }
    .dj-map-embed .dong-list .ld-name { font-weight: 600; }
    .dj-map-embed .dong-list .ld-date { color: rgba(255,255,255,0.5); font-size: 11px; margin-left: auto; }

    @media (max-width: 900px) {
      .dj-map-embed {
        grid-template-columns: 1fr;
        grid-template-rows: 55% 45%;
        height: 760px;
      }
      .dj-map-embed__panel {
        border-left: 0;
        border-top: 1px solid rgba(255,255,255,0.1);
      }
    }

    /* ── Footer ── */
    .dt-footer {
      background: #0b0f1a;
      color: #c8cad6;
      padding: 64px 0 48px;
    }
    .dt-footer__inner {
      display: flex; flex-wrap: wrap; gap: 32px;
      justify-content: space-between;
    }
    .dt-footer strong { color: #fff; font-size: 18px; }
    .dt-footer p { margin: 8px 0 0; font-size: 13px; line-height: 1.7; }
    .dt-footer__links { display: flex; gap: 18px; flex-wrap: wrap; padding: 0; list-style: none; margin: 0; }
    .dt-footer__links a {
      font-size: 13px; color: #c8cad6;
      transition: color var(--t-fast);
    }
    .dt-footer__links a:hover { color: #fff; }
    .dt-footer__copy {
      margin-top: 32px;
      padding-top: 24px;
      border-top: 1px solid rgba(255,255,255,0.1);
      font-size: 12px; color: #8a8d9c;
    }
  </style>
</head>
<body>
  <a href="#main" class="skip-link">본문 바로가기</a>

  <!-- Header -->
  <header class="dt-header" aria-label="대전탐방 헤더">
    <div class="container dt-header__inner">
      <a href="#" class="dt-header__logo">
        <i aria-hidden="true">탐</i>
        <span>대전탐방</span>
      </a>
      <nav class="dt-nav" aria-label="주요 메뉴">
        <a href="#section-intro">대전 관광</a>
        <a href="#section-intro">대전 잇슈</a>
        <a href="#section-map">중구 지도</a>
        <a href="#section-intro">여행 정보</a>
      </nav>
      <a href="#section-map" class="dt-header__cta">지도 보러가기 →</a>
    </div>
  </header>

  <main id="main">
    <!-- Hero - 숲 패럴랙스 -->
    <section class="hero" id="hero" aria-label="대전탐방 인트로">
      <div class="hero__sticky">
        <div class="forest" id="forest" aria-hidden="true">
          <div class="forest__layer" id="bg"><img src="__FOREST_BG__" alt="" /></div>
          <div class="forest__layer forest__layer--tree" id="mbt"><img src="__FOREST_MBT__" alt="" /></div>
          <div class="forest__layer forest__layer--tree" id="lp"><img src="__FOREST_LP__" alt="" /></div>
          <div class="forest__layer forest__layer--tree" id="rbt"><img src="__FOREST_RBT__" alt="" /></div>
          <div class="forest__layer forest__layer--tree" id="lt"><img src="__FOREST_LT__" alt="" /></div>
          <div class="forest__layer forest__layer--tree" id="rt"><img src="__FOREST_RT__" alt="" /></div>
        </div>
        <div class="hero__veil" aria-hidden="true"></div>
        <div class="hero__content">
          <p class="hero__eyebrow">DAEJEON · EXPLORE THE FOREST</p>
          <h1 class="hero__title">
            <span>숲에서</span> <span>대전을</span> <span>다시</span> <span>걷다</span>
          </h1>
          <p class="hero__desc">
            스크롤하면 숲이 양옆으로 펼쳐지며 대전 중구의 동네 축제와 명소가 모습을 드러냅니다.
          </p>
          <div class="hero__shortcuts">
            <a href="#section-map" class="hero__chip hero__chip--primary">
              <span aria-hidden="true">🗺</span> 중구 지도 보기
            </a>
            <a href="#section-intro" class="hero__chip">
              <span aria-hidden="true">🌳</span> 탐방 가이드
            </a>
          </div>
        </div>
        <div class="hero__scroll-hint" aria-hidden="true">
          <span>SCROLL TO ENTER</span>
          <i></i>
        </div>
      </div>
    </section>

    <!-- Intro -->
    <section class="intro-section" id="section-intro" aria-label="대전탐방 가이드">
      <div class="container">
        <p class="section-eyebrow" data-reveal>EXPLORE GUIDE</p>
        <h2 class="section-title" data-reveal data-reveal-delay="0.1">세 가지 방식으로 만나는 대전 중구</h2>
        <p class="section-lead" data-reveal data-reveal-delay="0.2">
          숲에서 시작해 지도까지, 대전 중구의 모든 순간을 자기만의 방식으로 탐방하세요.
        </p>
        <div class="intro-grid">
          <article class="intro-card" data-reveal data-reveal-delay="0.1">
            <div class="intro-card__icon" aria-hidden="true">🌲</div>
            <h3>숲의 인트로</h3>
            <p>패럴랙스 숲을 따라가면 대전 중구의 자연 풍경이 한 폭의 그림처럼 펼쳐집니다.</p>
          </article>
          <article class="intro-card" data-reveal data-reveal-delay="0.2">
            <div class="intro-card__icon" aria-hidden="true">📍</div>
            <h3>동별 명소</h3>
            <p>은행선화·대흥·문창동까지 동마다의 이야기와 추천 코스를 지도로 확인할 수 있습니다.</p>
          </article>
          <article class="intro-card" data-reveal data-reveal-delay="0.3">
            <div class="intro-card__icon" aria-hidden="true">🎆</div>
            <h3>중구 축제</h3>
            <p>효문화뿌리축제부터 동네 작은 축제까지 한 페이지에서 만나보세요.</p>
          </article>
        </div>
      </div>
    </section>

    <!-- Map section (Leaflet 임베드) -->
    <section class="map-section" id="section-map" aria-label="중구 동별 축제 지도">
      <div class="container map-section__intro">
        <p class="section-eyebrow" data-reveal>JUNG-GU FESTIVAL MAP</p>
        <h2 class="section-title" data-reveal data-reveal-delay="0.1">동 마커를 눌러 축제를 만나보세요</h2>
        <p class="section-lead" data-reveal data-reveal-delay="0.2">
          2026 대전 중구 온마을축제 일정에 등록된 동을 지도 위에서 한눈에 확인할 수 있습니다.
        </p>
      </div>
      <div class="dj-map-embed" id="djMapEmbed">
        <div class="dj-map-embed__canvas-wrap">
          <div id="djMap" class="dj-map-embed__canvas"></div>
          <div class="dj-map-embed__legend">
            <span><i class="dot dot--yes"></i> 2026 축제 진행 동</span>
            <span><i class="dot dot--no"></i> 정보 없음</span>
            <span class="hint">동 마커를 클릭하세요</span>
          </div>
        </div>
        <aside class="dj-map-embed__panel" aria-label="동별 정보 패널">
          <div class="dj-map-embed__panel-scroll">
            <header class="dj-map-embed__panel-head">
              <p class="eyebrow">DONG · FESTIVAL</p>
              <h2>동을 선택해 축제를 만나보세요</h2>
              <div class="dj-map-embed__panel-stats">
                <span><strong id="djTotalFests">0</strong>개 축제</span>
                <span class="bar" aria-hidden="true"></span>
                <span><strong id="djTotalDongs">0</strong>개 동</span>
              </div>
            </header>
            <div class="dj-map-embed__panel-hint" id="djPanelHint">
              <div class="hint-icon" aria-hidden="true">📍</div>
              <p>지도의 마커를 클릭하면<br>해당 동의 축제 상세가 표시됩니다.</p>
            </div>
            <div id="djPanelContent" class="dj-map-embed__panel-content"></div>
            <section class="dong-list">
              <h3>2026 축제가 있는 동</h3>
              <ul id="djDongList"></ul>
            </section>
          </div>
        </aside>
      </div>
    </section>
  </main>

  <!-- Footer -->
  <footer class="dt-footer">
    <div class="container">
      <div class="dt-footer__inner">
        <div>
          <strong>대전탐방 · Daejeon Explore</strong>
          <p>대전 중구의 숲과 동네 이야기를 한 페이지에서.</p>
        </div>
        <ul class="dt-footer__links">
          <li><a href="#section-intro">대전 관광</a></li>
          <li><a href="#section-map">중구 지도</a></li>
          <li><a href="#section-intro">여행 정보</a></li>
          <li><a href="#">이용약관</a></li>
        </ul>
      </div>
      <p class="dt-footer__copy">© Daejeon Tamabang. All rights reserved.</p>
    </div>
  </footer>

  <!-- Leaflet (지도 라이브러리 CDN) -->
  <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"
          integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=" crossorigin=""></script>
  <script>
    (function () {
      const $  = (sel, root = document) => root.querySelector(sel);
      const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
      const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

      /* reveal observer */
      const revealObserver = new IntersectionObserver(
        (entries) => {
          entries.forEach((e) => {
            if (e.isIntersecting) {
              const el = e.target;
              const delay = el.dataset.revealDelay;
              if (delay) el.style.setProperty("--reveal-delay", delay + "s");
              el.classList.add("is-on");
              revealObserver.unobserve(el);
            }
          });
        },
        { threshold: 0.18 }
      );
      $$("[data-reveal]").forEach((el) => revealObserver.observe(el));

      /* Hero 숲 패럴랙스 */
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
        if (!heroSection) return;
        const rect = heroSection.getBoundingClientRect();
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
      if (!reducedMotion) requestAnimationFrame(forestTick);
      else applyForest(0);

      const heroTitle = $(".hero__title");
      setTimeout(() => heroTitle && heroTitle.classList.add("is-on"), 200);

      /* =====================================================
         중구 동별 축제 지도 (Leaflet)
         ===================================================== */
      if (typeof L === "undefined") {
        console.warn("Leaflet 로딩 실패 - 지도 비활성 상태로 표시됩니다.");
        return;
      }

      const DONGS = [
        { name: "중촌동",     latlng: [36.339, 127.420] },
        { name: "은행선화동", latlng: [36.331, 127.421] },
        { name: "용두동",     latlng: [36.327, 127.413], fest: {
            name: "제9회 용두동 마을축제 동네방네 하하하",
            date: "2026.11.08 (토) 10:30 ~ 16:30",
            place: "서대전초등학교 운동장" } },
        { name: "목동",       latlng: [36.330, 127.408], fest: {
            name: "제5회 목동 어울림 한마당 축제",
            date: "2026.11.01 (토) 09:00 ~ 15:00",
            place: "중촌문화공원" } },
        { name: "대흥동",     latlng: [36.327, 127.428] },
        { name: "오류동",     latlng: [36.328, 127.402] },
        { name: "태평1동",    latlng: [36.324, 127.391] },
        { name: "태평2동",    latlng: [36.320, 127.397] },
        { name: "유천1동",    latlng: [36.314, 127.392] },
        { name: "유천2동",    latlng: [36.317, 127.398] },
        { name: "산성동",     latlng: [36.310, 127.402], fest: {
            name: "제2회 산성주민과 함께하는 김장 체험축제",
            date: "2026.11.15 (토) 10:00 ~ 17:00",
            place: "중구체육복지센터 (실내·주차장)" } },
        { name: "문화1동",    latlng: [36.311, 127.413] },
        { name: "문화2동",    latlng: [36.314, 127.408], fest: {
            name: "문화 Jump Festival",
            date: "2026.10.25 (토) 09:00 ~ 18:00",
            place: "대문중학교 대강당" } },
        { name: "대사동",     latlng: [36.316, 127.420] },
        { name: "부사동",     latlng: [36.318, 127.426], fest: {
            name: "제2회 부사골 보운향기 축제",
            date: "2026.10.25 (토) 12:00 ~ 20:00",
            place: "한화생명 볼파크 야외공원" } },
        { name: "문창동",     latlng: [36.314, 127.430], fest: {
            name: "제2회 문창동 엿장수놀이 축제",
            date: "2026.11.01 (토) 10:00 ~ 21:00",
            place: "문창동 천변·하상주차장" } },
        { name: "석교동",     latlng: [36.312, 127.430], fest: {
            name: "제11회 돌다리 한마음축제",
            date: "2026.10.18 (토) 10:00 ~ 16:00",
            place: "석교초등학교 운동장" } },
        { name: "옥계동",     latlng: [36.303, 127.434] },
        { name: "사정동",     latlng: [36.287, 127.405] },
        { name: "안영동",     latlng: [36.275, 127.395] },
        { name: "침산동",     latlng: [36.265, 127.395] },
        { name: "무수동",     latlng: [36.255, 127.408] },
        { name: "구완동",     latlng: [36.248, 127.420] },
        { name: "목달동",     latlng: [36.235, 127.420] },
        { name: "정생동",     latlng: [36.225, 127.405] },
        { name: "금동",       latlng: [36.205, 127.422] },
        { name: "어남동",     latlng: [36.190, 127.418] },
      ];

      const panelHint = $("#djPanelHint");
      const panelContent = $("#djPanelContent");
      const dongListEl = $("#djDongList");
      const totalFests = $("#djTotalFests");
      const totalDongs = $("#djTotalDongs");

      const festDongs = DONGS.filter((d) => d.fest);
      totalFests.textContent = festDongs.length;
      totalDongs.textContent = DONGS.length;

      const djMap = L.map("djMap", {
        center: [36.290, 127.413],
        zoom: 12,
        zoomControl: true,
        attributionControl: true,
        minZoom: 11,
        maxZoom: 17,
      });

      L.tileLayer("https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png", {
        attribution:
          '© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors · © <a href="https://carto.com/attributions">CARTO</a>',
        subdomains: "abcd",
        maxZoom: 19,
      }).addTo(djMap);

      const bounds = L.latLngBounds(DONGS.map((d) => d.latlng));
      djMap.fitBounds(bounds, { padding: [40, 40] });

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
        const marker = L.marker(d.latlng, { icon: makeIcon(d), riseOnHover: true }).addTo(djMap);
        marker.on("click", () => selectDong(d));
        markers[d.name] = marker;
      });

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

      function selectDong(d, opts = {}) {
        Object.entries(markers).forEach(([name, m]) => {
          const el = m.getElement();
          if (el) el.classList.toggle("is-active", name === d.name);
        });
        document.querySelectorAll("#djDongList li").forEach((li) => {
          li.classList.toggle("is-active", li.dataset.name === d.name);
        });
        panelHint.style.display = "none";
        panelContent.innerHTML = renderDongCard(d);
        if (opts.fly) djMap.flyTo(d.latlng, Math.max(djMap.getZoom(), 14), { duration: 0.8 });
        else djMap.panTo(d.latlng, { animate: true });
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
            </div>`;
        }
        return `
          <div class="dong-card">
            <h3 class="dong-card__name">${d.name}</h3>
            <span class="dong-card__tag is-no">축제 정보 없음</span>
            <div class="dong-card__empty">
              이 동은 2026 온마을축제 일정에<br>등록된 축제가 없습니다.
            </div>
          </div>`;
      }

      djMap.on("click", (e) => {
        if (e.originalEvent && e.originalEvent.target.closest(".dong-marker")) return;
        Object.values(markers).forEach((m) => {
          const el = m.getElement();
          if (el) el.classList.remove("is-active");
        });
        document.querySelectorAll("#djDongList li").forEach((li) => li.classList.remove("is-active"));
        panelContent.innerHTML = "";
        panelHint.style.display = "";
      });

      /* 지도 섹션이 보이면 한번 invalidateSize() — 늦게 렌더되는 grid 안에서 안전 */
      const mapVisObserver = new IntersectionObserver((entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            setTimeout(() => djMap.invalidateSize(), 200);
          }
        });
      }, { threshold: 0.1 });
      mapVisObserver.observe(document.getElementById("djMapEmbed"));
    })();
  </script>
</body>
</html>
"""

replacements = {
    "__FOREST_BG__":  FOREST["bg"],
    "__FOREST_MBT__": FOREST["mbt"],
    "__FOREST_LP__":  FOREST["lp"],
    "__FOREST_RBT__": FOREST["rbt"],
    "__FOREST_LT__":  FOREST["lt"],
    "__FOREST_RT__":  FOREST["rt"],
}
for key, val in replacements.items():
    HTML = HTML.replace(key, val)

OUT.write_text(HTML, encoding="utf-8")
size_kb = OUT.stat().st_size / 1024
print(f"Wrote {OUT} ({size_kb:.1f} KB)")
