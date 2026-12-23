#!/usr/bin/env python3
"""
build_textbook.py — Universal Offline Single-HTML Interactive Textbook Compiler.
Zero third-party dependencies (Python 3.10+ stdlib only).

Usage:
    python -X utf8 scripts/build_textbook.py path/to/spec.json --out path/to/book.html
"""
from __future__ import annotations
import argparse, hashlib, html, json, re
from pathlib import Path

HTML_SHELL = r"""<!doctype html>
<html lang="__LANG__">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<style>
:root {
  color-scheme: light dark;
  --bg: #f7f8fa;
  --surface: #ffffff;
  --surface-2: #eef2f7;
  --ink: #111827;
  --muted: #4b5563;
  --line: #cbd5e1;
  --accent: #0f766e;
  --accent-soft: #ccfbf1;
  --svg-bg: #f8fafc;
  --svg-ink: #0f172a;
  --svg-grid: #cbd5e1;
  --svg-primary: #0f766e;
  --svg-secondary: #2563eb;
  --svg-warn: #dc2626;
  --svg-ok: #15803d;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #0b1120;
    --surface: #111827;
    --surface-2: #1e293b;
    --ink: #f1f5f9;
    --muted: #cbd5e1;
    --line: #334155;
    --accent: #5eead4;
    --accent-soft: #134e4a;
    --svg-bg: #0f172a;
    --svg-ink: #f1f5f9;
    --svg-grid: #334155;
    --svg-primary: #5eead4;
    --svg-secondary: #7dd3fc;
    --svg-warn: #fca5a5;
    --svg-ok: #86efac;
  }
}
:root[data-theme="dark"] {
  --bg: #0b1120;
  --surface: #111827;
  --surface-2: #1e293b;
  --ink: #f1f5f9;
  --muted: #cbd5e1;
  --line: #334155;
  --accent: #5eead4;
  --accent-soft: #134e4a;
  --svg-bg: #0f172a;
  --svg-ink: #f1f5f9;
  --svg-grid: #334155;
  --svg-primary: #5eead4;
  --svg-secondary: #7dd3fc;
  --svg-warn: #fca5a5;
  --svg-ok: #86efac;
}
* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0;
  background: var(--bg); color: var(--ink);
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Noto Sans", sans-serif;
  line-height: 1.65;
  overflow-x: hidden;
}
.topbar {
  position: sticky; top: 0; z-index: 20;
  display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: .5rem;
  padding: .65rem 1rem;
  background: var(--surface); border-bottom: 1px solid var(--line);
}
.brand { font-weight: 700; font-size: 1rem; }
.controls { display: flex; flex-wrap: wrap; gap: .5rem; align-items: center; }
.btn {
  min-height: 44px; padding: .5rem .85rem;
  border: 1px solid var(--line); border-radius: 8px;
  background: var(--surface-2); color: var(--ink);
  font: inherit; cursor: pointer; text-align: start;
}
.btn:hover, .btn:focus-visible { border-color: var(--accent); outline: 2px solid var(--accent); outline-offset: 1px; }
.btn-primary { border-color: var(--accent); font-weight: 600; }
.layout { display: grid; grid-template-columns: 270px minmax(0, 1fr); min-height: calc(100vh - 60px); }
nav.sidebar {
  background: var(--surface); border-right: 1px solid var(--line);
  padding: 1rem; overflow-y: auto;
}
nav.sidebar ul { list-style: none; padding: 0; margin: .5rem 0 0; display: grid; gap: .4rem; }
nav.sidebar button.nav-item {
  width: 100%; min-height: 44px; padding: .55rem .7rem;
  border: 1px solid var(--line); border-radius: 8px;
  background: transparent; color: var(--ink); font: inherit; text-align: start; cursor: pointer;
}
nav.sidebar button.nav-item[aria-current="page"] {
  border-color: var(--accent); background: var(--accent-soft); font-weight: 700;
}
main { padding: 1.25rem; max-width: 900px; width: 100%; margin: 0 auto; min-width: 0; }
.card {
  background: var(--surface); border: 1px solid var(--line);
  border-radius: 12px; padding: 1rem 1.15rem; margin: 1rem 0;
  overflow-wrap: anywhere; min-width: 0;
}
.badge {
  display: inline-block; font-size: .82rem; padding: .15rem .6rem;
  border: 1px solid var(--accent); border-radius: 999px; color: var(--ink);
}
.prereq { border-style: dashed; }
.stimulus { border-left: 4px solid var(--accent); }
.walk { padding-left: 1.35rem; }
.walk li { margin: .5rem 0; }
.svg-wrap { width: 100%; overflow-x: auto; margin: .75rem 0; }
.svg-wrap svg { display: block; width: 100%; height: auto; max-width: 100%; background: var(--svg-bg); border: 1px solid var(--line); border-radius: 8px; }
.slider-row { display: flex; flex-wrap: wrap; align-items: center; gap: .75rem; margin: .6rem 0; }
.slider-row input[type="range"] { flex: 1 1 160px; min-height: 36px; }
.choice-btn {
  display: block; width: 100%; min-height: 44px; margin: .5rem 0; padding: .7rem .85rem;
  border: 1px solid var(--line); border-radius: 8px;
  background: var(--surface-2); color: var(--ink); font: inherit;
  text-align: start; white-space: normal; line-height: 1.45; cursor: pointer;
}
.choice-btn:disabled { opacity: .65; cursor: default; }
textarea {
  width: 100%; max-width: 100%; padding: .65rem; margin: .5rem 0;
  border: 1px solid var(--line); border-radius: 8px;
  background: var(--bg); color: var(--ink); font: inherit;
}
.pager { display: flex; flex-wrap: wrap; justify-content: space-between; gap: .6rem; margin-top: 1.4rem; }
.table-wrap { overflow-x: auto; max-width: 100%; }
table { border-collapse: collapse; width: 100%; margin: .6rem 0; }
th, td { border: 1px solid var(--line); padding: .5rem .65rem; text-align: start; }
pre, code { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
pre { overflow-x: auto; max-width: 100%; padding: .7rem; background: var(--surface-2); border-radius: 8px; border: 1px solid var(--line); }
details { margin: .6rem 0; }
summary { cursor: pointer; font-weight: 600; padding: .35rem 0; }
.status-msg { font-weight: 500; min-height: 1.5em; margin: .55rem 0; }
.muted { color: var(--muted); font-size: .9rem; }
@media (max-width: 800px) {
  .layout { grid-template-columns: 1fr; }
  nav.sidebar { display: none; border-right: none; border-bottom: 1px solid var(--line); }
  nav.sidebar.open { display: block; }
  main { padding: .85rem; }
}
__STYLE__
</style>
<script>
(function(){
  try {
    var saved = window.localStorage.getItem('utb_theme');
    if (saved === 'dark' || saved === 'light') document.documentElement.dataset.theme = saved;
  } catch (e) {}
})();
</script>
</head>
<body>
<header class="topbar">
  <div class="brand" id="courseBrand"></div>
  <div class="controls">
    <button type="button" class="btn" id="menuToggle" aria-expanded="false" aria-controls="sidebarNav">Contents</button>
    <button type="button" class="btn" id="themeToggle" aria-label="Toggle light or dark theme">Toggle Theme</button>
  </div>
</header>
<div class="layout">
  <nav class="sidebar" id="sidebarNav" aria-label="Course contents">
    <div id="progressText" class="muted"></div>
    <ul id="navList"></ul>
  </nav>
  <main id="mainContent" tabindex="-1"></main>
</div>

<script id="courseData" type="application/json">__COURSE_JSON__</script>
<script>
__CUSTOM_SVG_JS__
</script>
<script>
(function(){
  const COURSE = JSON.parse(document.getElementById('courseData').textContent);
  const D = document;
  const main = D.getElementById('mainContent');
  const navList = D.getElementById('navList');
  const sidebar = D.getElementById('sidebarNav');
  const menuBtn = D.getElementById('menuToggle');
  const themeBtn = D.getElementById('themeToggle');
  const progressText = D.getElementById('progressText');
  D.getElementById('courseBrand').textContent = COURSE.course_code + ' · ' + COURSE.title;

  const store = {
    mem: {},
    get(k){ try { return window.localStorage.getItem(k); } catch { return this.mem[k] ?? null; } },
    set(k,v){ this.mem[k] = v; try { window.localStorage.setItem(k,v); } catch {} }
  };

  function isDark(){
    const explicit = D.documentElement.dataset.theme;
    if (explicit === 'dark') return true;
    if (explicit === 'light') return false;
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  }
  function setTheme(mode){
    D.documentElement.dataset.theme = mode;
    store.set('utb_theme', mode);
    themeBtn.textContent = mode === 'dark' ? 'Light Mode' : 'Dark Mode';
  }
  setTheme(isDark() ? 'dark' : 'light');
  themeBtn.onclick = () => setTheme(isDark() ? 'light' : 'dark');
  menuBtn.onclick = () => {
    const open = sidebar.classList.toggle('open');
    menuBtn.setAttribute('aria-expanded', String(open));
  };

  const sections = [{ id: 'sec-0', title: '0. Course Guide & How to Use' }, ...COURSE.lessons];
  let currentIdx = 0;


  function el(parent, tag, text, cls){
    const e = D.createElement(tag);
    if (text != null) e.textContent = text;
    if (cls) e.className = cls;
    if (parent) parent.append(e);
    return e;
  }

__READER__
})();
</script>
</body>
</html>
"""

def build(spec_path: Path, out_path: Path) -> str:
    if not __debug__: raise SystemExit("Run without Python optimisation")
    spec = json.loads(spec_path.read_text(encoding='utf8'))
    for req in ('course_code', 'title', 'discipline', 'overview', 'lessons'):
        assert req in spec, f"Missing required top-level key: {req}"
    assert len(spec['lessons']) >= 1, "At least one lesson is required"
    for lesson in spec['lessons']:
        for lreq in ('id', 'title', 'prereq', 'terms', 'intuition', 'worked_steps', 'diagnostics', 'written_transfer'):
            assert lreq in lesson, f"Lesson {lesson.get('id')} missing {lreq}"
        assert len(lesson['diagnostics']) >= 2, f"Lesson {lesson['id']} needs >= 2 diagnostic steps (initial + changed context)"
        for d in lesson['diagnostics']:
            for dreq in ('prompt', 'correct', 'distractor', 'hint', 'explanation'):
                assert dreq in d and str(d[dreq]).strip(), f"Lesson {lesson['id']} diagnostic missing {dreq}"
        w = lesson['written_transfer']
        for wreq in ('prompt', 'model', 'checklist'):
            assert wreq in w and str(w[wreq]).strip(), f"Lesson {lesson['id']} written_transfer missing {wreq}"

    import runpy
    check = runpy.run_path(str(Path(__file__).with_name("quality.py")))["check"]
    check(spec)
    svg_js = ''
    if spec.get('svg_module'):
        svg_path = (spec_path.parent / spec['svg_module']).resolve()
        svg_js = svg_path.read_text(encoding='utf8')
        if re.search(r'<\s*/\s*script\b', svg_js, re.IGNORECASE):
            raise ValueError(
                f"Unsafe '</script' sequence detected in SVG module {svg_path.name}; "
                "escape or remove it before embedding."
            )

    safe_json = json.dumps(spec, ensure_ascii=False).replace('<', chr(92)+'u003c')
    mapping = {
        '__STYLE__': (Path(__file__).resolve().parents[1]/'templates/reader.css').read_text(encoding='utf-8-sig'),
        '__READER__': (Path(__file__).resolve().parents[1]/'templates/reader.js').read_text(encoding='utf-8-sig'),
        '__LANG__': html.escape(spec.get('lang', 'en')),
        '__TITLE__': html.escape(f"{spec['course_code']} — {spec['title']}"),
        '__COURSE_JSON__': safe_json,
        '__CUSTOM_SVG_JS__': svg_js,
    }
    rendered = re.sub(
        r'__(?:STYLE|READER|LANG|TITLE|COURSE_JSON|CUSTOM_SVG_JS)__',
        lambda m: mapping[m.group(0)],
        HTML_SHELL,
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(rendered, encoding='utf8', newline='\n')
    digest = hashlib.sha256(rendered.encode('utf8')).hexdigest()
    return digest

def main():
    ap = argparse.ArgumentParser(description='Compile a universal offline single-HTML interactive textbook.')
    ap.add_argument('spec', type=Path, help='Path to course spec JSON')
    ap.add_argument('--out', type=Path, required=True, help='Output single-HTML path')
    args = ap.parse_args()
    digest = build(args.spec, args.out)
    print(f"BUILT {args.out} | sha256={digest[:16]}... | bytes={args.out.stat().st_size}")

if __name__ == '__main__':
    main()
