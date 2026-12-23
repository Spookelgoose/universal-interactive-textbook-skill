# 04 — Standalone Single-HTML UI, Responsive Design & Interactive SVGs

## 1. Offline Single-HTML Architecture
- Output one self-contained `.html` file (inline CSS + inline JS + inline SVGs). Zero external CDN fonts, icons, stylesheets, or remote scripts.
- **Section 0 Universal Introduction:** Start every book with a concise Section 0 guide explaining how to navigate (Beginner path vs Fast-Track exam jump), how self-checking works, offline storage behaviour, and optional AI setup.
- **Unified Navigation:** Persistent responsive sidebar/drawer with chapter list, progress indicator, and Previous / Next controls across sections.
- **Storage-Denied Resilience:** Wrap every `localStorage` / `sessionStorage` call in `try { ... } catch {}`. Never assume storage getters succeed (some browsers throw `SecurityError` on property access itself!).
- **Zero Legacy Design Flash:** Match initial `<style>` root background to `@media (prefers-color-scheme: dark)` and apply saved theme synchronously before first paint.

## 2. Theme-Safe Tokens Across Host DOM, Shadow DOM & Inline SVGs
- Define semantic CSS custom properties for BOTH light and dark modes in `:root` AND any Shadow DOM stylesheet:
  - `--bg`, `--surface`, `--ink`, `--muted`, `--line`, `--accent`, `--accent-soft`
  - `--svg-bg`, `--svg-ink`, `--svg-grid`, `--svg-primary`, `--svg-secondary`, `--svg-warn`, `--svg-ok`
- **Never hardcode light canvas hexes** (`#ffffff`, `#faf7ef`, `#f8fafc`) or dark-navy text fills (`#000`, `#1e293b`, `#334155`) directly on SVG shapes/text without CSS variable bindings.
- **Dark-Mode Palette Mapping:** Map dark jewel strokes/fills (`#0f766e`, `#2563eb`, `#dc2626`) to WCAG AA bright equivalents (`#5eead4`, `#7dd3fc`, `#fca5a5`) in dark mode; keep white text (`#ffffff`) crisp inside solid saturated badges/bars.
- **Atomic Live Switching:** Toggling light/dark mode must update host document, Shadow DOM roots, and already-mounted interactive SVGs immediately without requiring page reload.

## 3. Interactive Mathematics, Scientific & CS Visualisations
- Every interactive SVG should manipulate a **meaningful conceptual parameter** (e.g., discount rate on an NPV curve, pointer rewiring in a linked list, min-heap sift-up/sift-down, enzyme inhibitor kinetics, AD-AS shock) — never decorative motion.
- Use `viewBox` with `width: 100%; height: auto; max-width: 100%` so diagrams scale cleanly from `320px` phones to `1360px` desktops.
- Size `<rect>` labels wider than enclosed text; wrap wide tables/equations in `overflow-x: auto; max-width: 100%`.
- Maintain touch target height `>= 44px` and explicit button gaps `>= 8px`.
- Provide keyboard accessibility (`tabindex`, `role="status"` announcements, semantic `<details>`/`<button>`/`<label>`).

## 4. Mandatory Viewport Verification Matrix
Test rendered views in headless Chromium across:
- **Widths:** `320px` (mobile), `820px` (tablet), `1360px` (desktop)
- **Themes:** Light mode + Dark mode + live toggle while interactive widgets/SVGs are open
- **Conditions:** `offline: true` + `localStorage`/`sessionStorage` throwing `SecurityError`
- **Assertions:** `0` uncaught `pageerror`, `scrollWidth <= clientWidth + 2`, WCAG contrast on computed styles, zero clipped/overlapping SVG `<text>`.
