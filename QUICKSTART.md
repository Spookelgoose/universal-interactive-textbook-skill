# Quickstart — Learning Without a Private Tutor

## 1. Real Interactive Textbook Demos (`demos/`)

Double-click any of the three complete, standalone offline textbooks in `demos/` in your browser — no account, API key, server, or Python required:
- `demos/DSE-Math-Core.html` — Quantitative Mathematics (proofs, edge-case traps, interactive SVG, timed papers)
- `demos/DSE-Biology.html` — Experimental Science (26 step-by-step pathways, 30 SVGs + live sliders, comparison matrices, bilingual glossaries)
- `demos/DSE-Chinese.html` — Language & Humanities (multi-paragraph reading/writing lessons, annotated Weak/Average/Excellent exemplars)

These real full-scale books define the exact visual polish, teaching depth, diagnostic feedback, and exam rigor expected of every textbook created with this skill.

## 2. Building Your Own Course Textbook (University, Professional, or Exam Prep)

1. Extract `universal-interactive-textbook.zip` into your local skills directory:
   - Windows: `%USERPROFILE%\.agents\skills\universal-interactive-textbook\`
   - macOS / Linux: `~/.agents/skills/universal-interactive-textbook/`
2. Place your permitted syllabus, lecture notes, and past papers in a separate workspace folder (`./course-materials/`). Never put private student details, passwords, or API keys inside course materials.
3. Read `references/07-access-and-transfer.md` and `references/08-course-standard.md` before drafting.
4. For any full textbook use `"scope": "course"` in your spec, compile with `scripts/build_textbook.py` (which uses the DSE-matched editorial stylesheet `templates/reader.css`), and verify independently with `scripts/verify_keys.py`, `scripts/audit_book.py`, and `scripts/test_reader.cjs`.

## First Prompt

> Use `$universal-interactive-textbook`. Read `SKILL.md`, `references/07-access-and-transfer.md`, and `references/08-course-standard.md`. Inspect the design standard in `demos/`. Use my `./course-materials/` folder. Start with one difficult lecture, identify assumed knowledge and gaps between the notes and exam questions, teach from first principles with comparison matrices and first-use terminology, include a worked example, an interactive theme-safe SVG, a diagnostic question with targeted non-spoiler hints, and an unfamiliar timed problem with a marking guide. Build a standalone offline HTML book, verify keys independently with a negative control, test at 320/820/1360px in light & dark modes, and list any missing evidence. No paid calls.

## Scope & Safety
- Live AI tutoring is optional (`scripts/tutor_companion_template.py` includes an offline `--mock` self-test).
- Custom Python expressions in `verification_checks` require explicit human review before passing `--reviewed-checks` to `scripts/verify_keys.py`.
- Never execute untrusted scripts or specs.
