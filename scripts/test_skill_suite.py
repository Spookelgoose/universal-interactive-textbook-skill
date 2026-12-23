#!/usr/bin/env python3
"""
test_skill_suite.py — Targeted Regression Tests for Universal Interactive Textbook Skill v3.4.
Zero third-party dependencies (Python 3.10+ stdlib unittest only).

Usage:
    python -X utf8 scripts/test_skill_suite.py
"""
from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / 'scripts'
sys.path.insert(0, str(SCRIPTS))

import audit_book  # noqa: E402
import build_textbook  # noqa: E402
import verify_keys  # noqa: E402


def _load_template() -> dict:
    return json.loads((ROOT / 'templates' / 'course-spec.template.json').read_text(encoding='utf8'))


class TestBuildTextbookH3(unittest.TestCase):
    def test_single_pass_placeholder_injection_safe(self):
        spec = _load_template()
        spec['title'] = 'Safe __COURSE_JSON__ and __CUSTOM_SVG_JS__ Literal Title'
        spec['lessons'][0]['intuition'][0] = 'Contains literal __STYLE__ and __READER__ tokens safely.'
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            (td_path / 'interactive-svg-starter.js').write_text(
                (ROOT / 'templates' / 'interactive-svg-starter.js').read_text(encoding='utf8'),
                encoding='utf8',
            )
            sp = td_path / 'spec.json'
            out = td_path / 'out.html'
            sp.write_text(json.dumps(spec, ensure_ascii=False), encoding='utf8')
            build_textbook.build(sp, out)
            html_txt = out.read_text(encoding='utf8')
            self.assertIn('Safe __COURSE_JSON__ and __CUSTOM_SVG_JS__ Literal Title', html_txt)
            self.assertIn('Contains literal __STYLE__ and __READER__ tokens safely.', html_txt)
            res = audit_book.audit(out)
            self.assertEqual(res['issues'], [], f"Unexpected audit issues: {res['issues']}")

    def test_svg_script_closing_tag_rejected(self):
        spec = _load_template()
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            (td_path / 'evil.js').write_text(
                "window.UTB_SVGS = { demo_svg_1: () => '</ScRiPt><img src=x>' };",
                encoding='utf8',
            )
            spec['svg_module'] = 'evil.js'
            sp = td_path / 'spec.json'
            out = td_path / 'out.html'
            sp.write_text(json.dumps(spec, ensure_ascii=False), encoding='utf8')
            with self.assertRaises(ValueError):
                build_textbook.build(sp, out)


class TestAuditBookH1H2(unittest.TestCase):
    def _build_clean_html(self, td_path: Path, spec: dict | None = None, svg_override: str | None = None) -> Path:
        spec = spec or _load_template()
        svg_src = svg_override if svg_override is not None else (ROOT / 'templates' / 'interactive-svg-starter.js').read_text(encoding='utf8')
        (td_path / 'interactive-svg-starter.js').write_text(svg_src, encoding='utf8')
        sp = td_path / 'spec.json'
        out = td_path / 'book.html'
        sp.write_text(json.dumps(spec, ensure_ascii=False), encoding='utf8')
        build_textbook.build(sp, out)
        return out

    def test_clean_template_passes_audit(self):
        with tempfile.TemporaryDirectory() as td:
            out = self._build_clean_html(Path(td))
            res = audit_book.audit(out)
            self.assertEqual(res['issues'], [])
            self.assertEqual(res['lessons'], 2)
            self.assertEqual(res['defend_drills'], 1)
            self.assertEqual(res['code_steppers'], 1)

    def test_catches_forbidden_paths_variants_and_json_decoded(self):
        bad_paths = [
            r'C:\Users\alice\notes.txt',
            r'C:\\Users\\alice\\notes.txt',
            'C:/Users/alice/notes.txt',
            r'S:\Gemini\secret_repo',
            r'S:\\Gemini\\secret_repo',
            'S:/Gemini/secret_repo',
            r'D:\Projects\alpha\file.py',
            r'C:\Documents\private.pdf',
            '/home/bob/work/',
        ]
        for leaked in bad_paths:
            with self.subTest(leaked=leaked):
                with tempfile.TemporaryDirectory() as td:
                    spec = _load_template()
                    spec['overview'] = f'Reference file at {leaked} for notes.'
                    out = self._build_clean_html(Path(td), spec=spec)
                    res = audit_book.audit(out)
                    self.assertTrue(
                        any('path leakage' in iss.lower() for iss in res['issues']),
                        f"Failed to catch leaked path {leaked!r}: {res['issues']}",
                    )

    def test_catches_expanded_external_urls(self):
        payloads = [
            '<style>.x { background: url(https://evil.example/bg.png); }</style>',
            '<style>@import url("https://fonts.example/css");</style>',
            '<script>fetch("https://api.example/data")</script>',
            '<script src="//cdn.example.com/lib.js"></script>',
            '<link href="//cdn.jsdelivr.net/pkg.css">',
        ]
        with tempfile.TemporaryDirectory() as td:
            base = self._build_clean_html(Path(td)).read_text(encoding='utf8')
            for payload in payloads:
                with self.subTest(payload=payload):
                    p = Path(td) / 'mut.html'
                    p.write_text(base.replace('</body>', payload + '</body>'), encoding='utf8')
                    res = audit_book.audit(p)
                    self.assertTrue(
                        any('External network' in iss for iss in res['issues']),
                        f"Failed to catch external payload {payload!r}: {res['issues']}",
                    )

    def test_catches_svg_hardcoded_colors_without_createElementNS(self):
        bad_svgs = [
            "window.UTB_SVGS = {}; window.UTB_SVGS.demo_svg_1 = (c) => { c.innerHTML = '<svg><rect fill=\"#123456\"/></svg>'; };",
            "window.UTB_SVGS = {}; window.UTB_SVGS.demo_svg_1 = (c) => { c.innerHTML = '<svg><rect stroke=\"white\"/></svg>'; };",
            "window.UTB_SVGS = {}; window.UTB_SVGS.demo_svg_1 = (c) => { c.innerHTML = '<svg style=\"background: rgb(255,255,255)\"></svg>'; };",
            "window.UTB_SVGS = {}; window.UTB_SVGS.demo_svg_1 = (c) => { c.style.backgroundColor = 'black'; };",
        ]
        for svg_js in bad_svgs:
            with self.subTest(svg_js=svg_js[:45]):
                with tempfile.TemporaryDirectory() as td:
                    out = self._build_clean_html(Path(td), svg_override=svg_js)
                    res = audit_book.audit(out)
                    self.assertTrue(
                        any('Hardcoded non-theme SVG color' in iss for iss in res['issues']),
                        f"Failed to catch hardcoded SVG color: {res['issues']}",
                    )

    def test_catches_missing_svg_renderer_and_bad_stepper_state(self):
        with tempfile.TemporaryDirectory() as td:
            out = self._build_clean_html(Path(td))
            raw = out.read_text(encoding='utf8')
            # Tamper courseData to have a missing svg_id and empty code_stepper state
            spec = _load_template()
            spec['lessons'][0]['svg_id'] = 'nonexistent_svg_xyz'
            spec['lessons'][0]['code_stepper']['steps'][0]['state'] = {}
            safe_json = json.dumps(spec, ensure_ascii=False).replace('<', r'\u003c')
            import re
            tampered = re.sub(
                r'(<script id="courseData" type="application/json">)(.*?)(</script>)',
                lambda m: m.group(1) + safe_json + m.group(3),
                raw,
                flags=re.S,
            )
            p = Path(td) / 'tampered.html'
            p.write_text(tampered, encoding='utf8')
            res = audit_book.audit(p)
            self.assertTrue(any('Missing SVG renderer' in iss for iss in res['issues']), res['issues'])
            self.assertTrue(any('Invalid code_stepper step 0' in iss for iss in res['issues']), res['issues'])


class TestVerifyKeysM2(unittest.TestCase):
    def test_case_insensitive_hint_spoiler_caught(self):
        spec = _load_template()
        d0 = spec['lessons'][0]['diagnostics'][0]
        d0['hint'] = 'Remember: ' + d0['correct'].upper()
        with self.assertRaises(AssertionError):
            verify_keys.verify_spec(spec)

    def test_short_semantic_anchor_rejected(self):
        spec = _load_template()
        spec['lessons'][0]['diagnostics'][0]['semantic_anchor'] = '4 '
        with self.assertRaises(AssertionError):
            verify_keys.verify_spec(spec)

    def test_safe_ast_evaluator_math_and_blocks_injection(self):
        self.assertTrue(verify_keys.safe_eval_expr('abs(math.sqrt(16) - 4.0) < 1e-12'))
        self.assertTrue(verify_keys.safe_eval_expr('math.isclose(math.log(math.e), 1.0) and 1 < 2 < 3'))
        self.assertTrue(verify_keys.safe_eval_expr('sum([10, 25, 30]) == 65 and min(4, 5 + (-3)) == 2'))
        self.assertTrue(verify_keys.safe_eval_expr('not False and (True or False)'))

        # Verify ZERO eval() exists in verify_keys.py source
        src = (SCRIPTS / 'verify_keys.py').read_text(encoding='utf8')
        import ast
        tree = ast.parse(src)
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                self.assertNotIn(node.func.id, ('eval', 'exec'), "verify_keys.py must not call eval()/exec()")

        # Injection payloads MUST fail with ValueError
        bad_exprs = [
            "__import__('os').system('echo pwn')",
            "(lambda x: x)(1)",
            "().__class__.__base__.__subclasses__()",
            "math.__dict__",
            "2 ** 1000000",
            "math.factorial(500)",
        ]
        for expr in bad_exprs:
            with self.subTest(expr=expr):
                with self.assertRaises(ValueError):
                    verify_keys.safe_eval_expr(expr)


class TestCheckpointL1(unittest.TestCase):
    def test_checkpoint_ascii_output_under_cp1252(self):
        with tempfile.TemporaryDirectory() as td:
            env = dict(**{'PYTHONIOENCODING': 'cp1252'})
            proc = subprocess.run(
                [sys.executable, str(SCRIPTS / 'checkpoint.py'), 'note', 'Verified v3.4 build'],
                cwd=td,
                capture_output=True,
                text=True,
                env=env,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertIn('[NOTE]', proc.stdout)
            self.assertIn(' - Verified v3.4 build', proc.stdout)
            self.assertNotIn('—', proc.stdout)


if __name__ == '__main__':
    unittest.main(verbosity=2)
