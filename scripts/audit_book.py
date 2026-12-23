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

FORBIDDEN_EXTERNAL = re.compile(r'(?:src|href)\s*=\s*["\']https?://', re.IGNORECASE)
FORBIDDEN_ABS_PATHS = re.compile(r'[A-Za-z]:\\(?:Users|Documents)\\|/(?:Users|home)/[^/\s"\']+/', re.IGNORECASE)
HARDCODED_SVG_HEX = re.compile(r'(?:fill|stroke)\s*[:=]\s*["\']?(?:#fff(?:fff)?|#000(?:000)?|#faf7ef|#fffdf7|#f9fcfb)\b', re.IGNORECASE)

def audit(html_path: Path) -> dict:
    txt = html_path.read_text(encoding='utf8')
    issues = []

    ext = FORBIDDEN_EXTERNAL.findall(txt)
    if ext:
        issues.append(f"External network references found ({len(ext)}): {ext[:3]}")

    leaks = FORBIDDEN_ABS_PATHS.findall(txt)
    if leaks:
        issues.append(f"Host/project path leakage found: {set(leaks)}")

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

    # Check custom SVG JS block (between courseData script and main reader IIFE) for hardcoded dark-mode-breaking hexes
    scripts = re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>', txt, flags=re.S)
    for sc in scripts:
        if 'UTB_SVGS' in sc and 'createElementNS' in sc:
            bad_hex = HARDCODED_SVG_HEX.findall(sc)
            if bad_hex:
                issues.append(f"Hardcoded non-theme SVG hex found in SVG module: {set(bad_hex)} (use CSS var(--svg-*) tokens)")

    m = re.search(r'<script id="courseData" type="application/json">(.*?)</script>', txt, flags=re.S)
    lesson_count = 0
    defend_count = 0
    stepper_count = 0
    if not m:
        issues.append('Missing embedded courseData JSON payload')
    else:
        try:
            data = json.loads(m.group(1))
            lessons = data.get('lessons', [])
            lesson_count = len(lessons)
            if lesson_count == 0:
                issues.append('courseData has 0 lessons')
            lesson_ids = {l.get('id') for l in lessons}
            for l in lessons:
                lid = l.get('id', '?')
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
                            if not isinstance(st, dict) or type(st.get('line')) is not int or not (0 <= st['line'] < len(lines)) or not str(st.get('note', '')).strip():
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
