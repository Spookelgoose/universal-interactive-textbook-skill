#!/usr/bin/env python3
"""
audit_book.py — Universal Structural, Offline, Accessibility, Dark-Mode SVG, Defense & Code-Stepper Auditor (v3.4).
Zero third-party dependencies (Python 3.10+ stdlib only).

Usage:
    python -X utf8 scripts/audit_book.py path/to/book.html
"""
from __future__ import annotations
import argparse, re, json
from pathlib import Path

FORBIDDEN_EXTERNAL = re.compile(
    r'(?:src|href)\s*=\s*["\'](?:https?:)?//'
    r'|url\(\s*["\']?(?:https?:)?//'
    r'|fetch\(\s*["\'](?:https?:)?//'
    r'|@import\b[^;\n]*(?:https?:)?//'
    r'|["\'\(\s]//cdn[\w.-]*/',
    re.IGNORECASE,
)
FORBIDDEN_STYLE_IMPORT = re.compile(r'@import\b', re.IGNORECASE)
FORBIDDEN_ABS_PATHS = re.compile(
    r'(?:[A-Za-z]:(?:\\{1,2}|/)(?:Users|Documents|Gemini|Projects)(?:\\{1,2}|/))'
    r'|(?:/(?:Users|home)/[^/\s"\'<>]+/)'
    r'|(?:S:(?:\\{1,2}|/)Gemini\b)',
    re.IGNORECASE,
)
UTB_SVGS_DEF = re.compile(
    r'\bUTB_SVGS\s*(?:\.[A-Za-z_$][\w$]*\s*=|\[[^\]]+\]\s*=|=\s*(?:\{|window\.UTB_SVGS))'
)
HARDCODED_SVG_COLOR = re.compile(
    r'(?:fill|stroke|background(?:-color|Color)?)\s*[:=]\s*["\']?\s*(?:#[0-9a-fA-F]{3,8}\b|(?:white|black)\b|rgba?\s*\()',
    re.IGNORECASE,
)
HARDCODED_SVG_SETATTR = re.compile(
    r'setAttribute\(\s*["\'](?:fill|stroke|style)["\']\s*,\s*["\'][^"\']*(?:#[0-9a-fA-F]{3,8}\b|\b(?:white|black)\b|rgba?\s*\()',
    re.IGNORECASE,
)


def _iter_json_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from _iter_json_strings(v)
    elif isinstance(obj, list):
        for item in obj:
            yield from _iter_json_strings(item)


def _svg_id_defined(svg_blob: str, svg_id: str) -> bool:
    esc = re.escape(svg_id)
    patterns = (
        rf'\bUTB_SVGS\s*\.\s*{esc}\s*=',
        rf'\bUTB_SVGS\s*\[\s*["\']{esc}["\']\s*\]\s*=',
        rf'(?:^|[,{{\s])["\']?{esc}["\']?\s*:\s*(?:function\b|\([^)]*\)\s*=>|[A-Za-z_$][\w$]*\s*=>)',
    )
    return any(re.search(p, svg_blob) for p in patterns)

def audit(html_path: Path) -> dict:
    txt = html_path.read_text(encoding='utf8')
    issues = []

    ext = FORBIDDEN_EXTERNAL.findall(txt)
    for st_block in re.findall(r'<style(?:\s[^>]*)?>(.*?)</style>', txt, flags=re.S | re.IGNORECASE):
        ext.extend(FORBIDDEN_STYLE_IMPORT.findall(st_block))
    if ext:
        issues.append(f"External network references found ({len(ext)}): {ext[:3]}")

    leaks = FORBIDDEN_ABS_PATHS.findall(txt)
    if leaks:
        issues.append(f"Host/project path leakage found: {sorted(set(leaks))}")

    required_patterns = [
        (r'data-theme="dark"', 'Dark theme CSS rules missing'),
        (r'prefers-color-scheme:\s*dark', 'Zero-flash system color-scheme support missing'),
        (r'--svg-bg', 'Theme-safe SVG CSS tokens missing'),
        (r'role="status"|setAttribute\(\s*[\'"]role[\'"]\s*,\s*[\'"]status[\'"]\s*\)', 'Accessible live status role missing'),
        (r'data-fasttrack|dataset\.fasttrack', 'Advanced fast-track skip control missing'),
        (r'Hide the model and revise', 'Hide-model-and-revise workflow missing'),
        (r'localStorage\.getItem', 'Storage adapter missing'),
        (r'\bcatch\b', 'Storage-denied try/catch protection missing'),
        (r'data-scorecard|dataset\.scorecard', 'Exam self-marking scorecard missing'),
        (r'nav-search', 'Sidebar keyword filter missing'),
        (r'data-codestepper|dataset\.codestepper', 'v3.4 Code-Execution Stepper support missing from reader'),
    ]
    for pat, msg in required_patterns:
        if not re.search(pat, txt):
            issues.append(msg)

    # Check any <script> defining UTB_SVGS for hardcoded dark-mode-breaking colors
    scripts = re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>', txt, flags=re.S | re.IGNORECASE)
    svg_scripts = [sc for sc in scripts if UTB_SVGS_DEF.search(sc)]
    svg_blob = '\n'.join(svg_scripts)
    for sc in svg_scripts:
        bad_colors = HARDCODED_SVG_COLOR.findall(sc) + HARDCODED_SVG_SETATTR.findall(sc)
        if bad_colors:
            issues.append(
                f"Hardcoded non-theme SVG color found in SVG module: {sorted(set(bad_colors))[:5]} "
                "(use CSS var(--svg-*) tokens)"
            )

    m = re.search(r'<script id="courseData" type="application/json">(.*?)</script>', txt, flags=re.S)
    lesson_count = 0
    defend_count = 0
    stepper_count = 0
    if not m:
        issues.append('Missing embedded courseData JSON payload')
    else:
        try:
            data = json.loads(m.group(1))
            json_leaks = set()
            json_ext = []
            for s_val in _iter_json_strings(data):
                json_leaks.update(FORBIDDEN_ABS_PATHS.findall(s_val))
                json_ext.extend(FORBIDDEN_EXTERNAL.findall(s_val))
            if json_leaks:
                issues.append(f"Host/project path leakage found in decoded courseData: {sorted(json_leaks)}")
            if json_ext:
                issues.append(f"External network references found in decoded courseData ({len(json_ext)}): {json_ext[:3]}")

            lessons = data.get('lessons', [])
            lesson_count = len(lessons)
            if lesson_count == 0:
                issues.append('courseData has 0 lessons')
            lesson_ids = {l.get('id') for l in lessons}
            for l in lessons:
                lid = l.get('id', '?')
                sid = l.get('svg_id')
                if sid:
                    if not isinstance(sid, str) or not _svg_id_defined(svg_blob, sid):
                        issues.append(f"Missing SVG renderer for svg_id={sid!r} in lesson {lid}")
                iv = l.get('interview_defense')
                if iv is not None:
                    defend_count += 1
                    req_iv = ('code_anchor', 'pitch_prompt', 'pitch_model', 'followup_question', 'followup_answer', 'red_flags')
                    if not isinstance(iv, dict) or not all(isinstance(iv.get(k), str) and iv[k].strip() for k in req_iv):
                        issues.append(f"Incomplete interview_defense in lesson {lid}")
                cs = l.get('code_stepper')
                if cs is not None:
                    stepper_count += 1
                    lines = cs.get('code_lines') if isinstance(cs, dict) else None
                    steps = cs.get('steps') if isinstance(cs, dict) else None
                    if not isinstance(lines, list) or len(lines) < 2 or not isinstance(steps, list) or len(steps) < 2:
                        issues.append(f"Invalid code_stepper structure in lesson {lid}")
                    else:
                        for idx_s, st in enumerate(steps):
                            if (
                                not isinstance(st, dict)
                                or type(st.get('line')) is not int
                                or not (0 <= st['line'] < len(lines))
                                or not str(st.get('note', '')).strip()
                                or not isinstance(st.get('state'), dict)
                                or len(st['state']) < 1
                            ):
                                issues.append(f"Invalid code_stepper step {idx_s} in lesson {lid}")
            for exam in data.get('exam_sets', []):
                for item in exam.get('items', []):
                    if item.get('lesson') not in lesson_ids:
                        issues.append(f"Broken exam_set lesson link: {item.get('lesson')}")
        except Exception as e:
            issues.append(f'Invalid courseData JSON: {e}')

    return {
        'file': str(html_path),
        'bytes': len(txt.encode('utf8')),
        'lessons': lesson_count,
        'defend_drills': defend_count,
        'code_steppers': stepper_count,
        'issues': issues,
    }

def main():
    ap = argparse.ArgumentParser(description='Audit a compiled standalone interactive textbook HTML.')
    ap.add_argument('html', type=Path, help='Compiled HTML textbook path')
    args = ap.parse_args()
    res = audit(args.html)
    if res['issues']:
        print('FAIL:', json.dumps(res, ensure_ascii=False, indent=2))
        raise SystemExit(1)
    print(
        f"PASS {args.html.name}: {res['lessons']} lessons | {res['defend_drills']} defend drills | "
        f"{res['code_steppers']} code steppers | {res['bytes']} bytes | 0 external URLs | 0 path leaks | "
        "dark/SVG/scorecard/search/offline/a11y checks OK."
    )

if __name__ == '__main__':
    main()
