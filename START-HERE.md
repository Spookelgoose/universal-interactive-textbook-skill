# START-HERE.md — Universal Interactive Textbook Skill (v3.4)

This folder is a **self-contained, portable, zero-external-dependency skill package** for authoring, verifying, and delivering standalone offline interactive textbooks across any academic or professional discipline (university CS/FinTech, mathematics, sciences, accounting/finance/economics, languages/humanities, and secondary exam syllabi).

## Directory Map

- `SKILL.md` — Primary entry point with progressive-disclosure routing.
- `QUICKSTART.md` — Fast onboarding for students and course authors.
- `INSTALL.md` — Installation & invocation instructions across Antigravity, Codex, Claude Code, Gemini CLI, and web chat LLMs.
- `FALLBACK-PROMPT.md` — Standalone prompt for any LLM without native skill loading.
- `CHANGELOG.md` — Evolution from Builds 47–101.
- `VALIDATION.md` — Clean-folder portability, compiler, key-verification, and Chromium test evidence.
- `RETURN.md` — Handover and folder-only recovery ledger.
- `demos/` — **Three real, full-scale DSE interactive textbooks** (the single unified design & teaching reference):
  - `demos/DSE-Math-Core.html`
  - `demos/DSE-Biology.html`
  - `demos/DSE-Chinese.html`
- `references/` — 8 modular progressive-disclosure guides (`01` through `08`).
- `scripts/` — Zero-dependency Python 3.10+ & Node/Playwright QA tools (`build_textbook.py`, `quality.py`, `verify_keys.py`, `audit_book.py`, `test_skill_suite.py`, `test_reader.cjs`, `checkpoint.py`, `tutor_companion_template.py`).
- `templates/` — Starter spec (`course-spec.template.json` exercising interactive SVG `Explore`, v3.4 `Trace` code-execution stepper, and v3.4 `Defend` 30-second interview defense), DSE-matched editorial reader (`reader.css`, `reader.js`), interactive SVG starter (`interactive-svg-starter.js`), intake checklist, and honest benchmark ledger.

## Quick 30-Second Compiler & Verification Smoke Test

```bash
python -X utf8 scripts/build_textbook.py templates/course-spec.template.json --out tmp/sample.html
python -X utf8 scripts/verify_keys.py templates/course-spec.template.json
python -X utf8 scripts/audit_book.py tmp/sample.html
python -X utf8 scripts/tutor_companion_template.py --mock
python -X utf8 scripts/test_skill_suite.py
node scripts/test_reader.cjs tmp/sample.html
```
