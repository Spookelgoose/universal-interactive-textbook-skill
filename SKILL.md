---
name: universal-interactive-textbook
description: Builds standalone, offline, responsive single-HTML interactive textbooks from zero prior knowledge to examination/professional mastery for any academic subject (university CS/FinTech such as C++ Programming & Data Structures, mathematics & statistics, sciences, accounting & economics, languages & humanities, and secondary exam syllabi such as HKDSE). Features zero-to-mastery adaptive pathways, first-use terminology, bilingual glossaries, comparison matrices, interactive theme-safe SVGs, diagnostic misconception recovery, independent written transfer with hide-model-and-revise, annotated multi-band exemplars, timed self-marked exam rooms, optional multi-provider AI tutor companion, and automated semantic/computational answer-key verification with negative controls.
---

# Universal Interactive Textbook Skill (v3.4)

Build self-contained, offline single-HTML interactive textbooks that take any motivated learner from **zero prior knowledge to full-mark exam & technical-interview mastery** — replacing static commercial notes and dense professor slides with interactive conceptual teaching, misconception recovery, timed self-marked exams, **interactive line-by-line Code-Execution Steppers (`Trace`)**, **30-second spoken interview defense drills (`Defend`)**, and accessible design.

## 1. Gold-Standard Visual & Pedagogical Demos (`demos/`)

Inspect these three real, full-scale offline textbooks locally **before** planning any new course — they set the exact visual polish, reading rhythm, teaching depth, comparison-table density, SVG interactivity, and exam rigor expected of every finished book:
- `demos/DSE-Math-Core.html` — Mathematics (proofs, restricted-domain & vertical-tangent traps, interactive SVG, timed papers)
- `demos/DSE-Biology.html` — Experimental Science (26 native step-by-step pathways, 30 SVGs + live sliders, OUP-standard comparison matrices, bilingual glossaries)
- `demos/DSE-Chinese.html` — Language & Humanities (10 multi-paragraph reading/writing lessons, Weak/Average/Excellent `下品/中品/上品` exemplars, comparison tables)

Do **not** copy HKDSE subject content into unrelated courses; use `templates/course-spec.template.json` + `scripts/build_textbook.py` (which compiles with the DSE-matched editorial stylesheet `templates/reader.css` and full paginated/timed-exam reader `templates/reader.js`) to build new courses from scratch.

---

## 2. Progressive Disclosure Map (Read Only What Your Current Phase Needs)

| Phase | Load Only This Reference | Reusable Script / Template |
|---|---|---|
| 0. Equity, Transfer & Course Standard | `references/07-access-and-transfer.md`, `references/08-course-standard.md` | `QUICKSTART.md` |
| 1. Scope, Syllabus & Large Sources | `references/01-curriculum-and-sources.md` | `templates/intake-checklist.md` |
| 2. Zero-to-Mastery, Comparison Tables & Subject Pedagogy | `references/02-pedagogy-and-subjects.md` | `templates/course-spec.template.json` |
| 3. Diagnostic Loops, Exam Calibration & Benchmarking | `references/03-diagnostic-and-exam-calibration.md` | `templates/benchmark-ledger.md` |
| 4. Single-HTML Editorial UI, Themes & Interactive SVGs | `references/04-ui-visuals-and-svg.md` | `templates/reader.css`, `templates/reader.js`, `templates/interactive-svg-starter.js`, `scripts/build_textbook.py`, `scripts/quality.py` |
| 5. Multi-Provider AI Tutor & Cost Controls | `references/05-ai-tutor-and-cost.md` | `scripts/tutor_companion_template.py` |
| 6. Independent QA, Negative Controls & Handover | `references/06-qa-verification-and-handover.md` | `scripts/verify_keys.py`, `scripts/audit_book.py`, `scripts/test_reader.cjs`, `scripts/checkpoint.py` |

---

## 3. Non-Negotiable Quality Gates

1. **Author by Assessable Skill (`scope: "course"` for full books):**
   - Never silently downgrade `scope` to `"sample"` or compress a full chapter into one overview lesson to pass validation. Split every distinct method, proof, or representation into its own lesson.
2. **Teach Before Testing (Actual Lesson Pathway):**
   - Every lesson requires: concrete `goal`, `prereq`, first-use `terms` (plus `bilingual_glossary` where relevant), self-contained `stimulus`, opening `prediction` + `prediction_answer`, 2–6 paired `intuition` + `teaching` pages (each with mini-example + reasoning check), `comparison_table` for confusable concepts, `worked_steps` paired with `step_questions`, interactive theme-safe SVG (`svg_id` + `experiment` + `experiment_answer`) where visual dynamics help, >= 3 misconception-targeted `diagnostics` (each with non-spoiler `hint`, `revisit` index, `retry` + `retry_answer`, `semantic_anchor`), unfamiliar `written_transfer` (`minutes`, `marks`, explicit `rubric`, `model`, `checklist`, plus `bands` Weak/Average/Excellent where applicable), and 3 fresh spaced `recall` items (days 1/3/7).
   - Provide **Fast-Track (`Apply`)** direct access so advanced learners never get trapped in basic scaffolding.
   - **Codebase & Technical Interview Defense Mode (v3.3/v3.4 — Optional per lesson, strictly audited when present):** For CS, FinTech, Quant, or software-project textbooks where the learner must explain AI-assisted or self-built systems in live interviews, include `interview_defense` (`code_anchor`, `pitch_prompt`, `pitch_model`, `followup_question`, `followup_answer`, `red_flags`). `reader.js` renders a dedicated **`Defend`** page with a live **30-second spoken pitch timer**, repo file anchor, and tough follow-up trap drill, and both `quality.py` and `audit_book.py` verify every field is complete.
   - **Interactive Code-Execution Stepper (v3.4 — Optional per lesson, strictly audited when present):** For C++, Python, algorithms, or data-structures lessons, include `code_stepper` (`title`, `language`, `code_lines`, `steps: [{line, state, note}]`). `reader.js` renders an interactive **`Trace`** page highlighting each line step-by-step alongside a live Memory/Variable State grid (Dark & Light theme-safe, plus print-mode fallback).
   - Include cumulative timed `exam_sets` with per-question self-marking scorecards and lost-mark lesson rework links.
3. **Independent Academic Verification & Negative Controls:**
   - Solve questions blind BEFORE comparing keys (catches missing standalone-context givens automatically).
   - Never equate DOM/UI tests with academic correctness: reversed keys pass click tests! Always run `scripts/verify_keys.py` (enforces `semantic_anchor`, anti-spoiler hint check, independent computations, and **Reversed-Key Negative Control**).
   - **Security Rule:** Custom Python expressions in `verification_checks` require explicit human review before passing `--reviewed-checks`. Never opt in automatically on untrusted specs.
   - Never fabricate commercial citations, scores, or student outcomes; mark uninspected comparators `UNVERIFIED`.
4. **Offline-First, Theme-Safe, Accessible Delivery:**
   - Single standalone HTML file (`0` external URLs, graceful `localStorage`-denied fallback, sidebar search filter, Continuous/Print mode, light & dark modes with CSS `--svg-*` tokens — zero hardcoded light/black SVG hex fills).
   - Must pass headless Chromium verification (`scripts/test_reader.cjs`) at `320`, `820`, and `1360` px in BOTH light and dark modes with `0` errors and `0` horizontal overflow.
5. **Optional Multi-Provider AI, Cross-AI Sync & Folder-Only Recovery:**
   - Books stay 100% valuable offline without AI. Optional `scripts/tutor_companion_template.py` supports DeepSeek, Gemini, and OpenAI with zero stored credentials, compact packets, zero-spoiler hints, and strict rejection of false reasoning.
   - Cross-AI portability: This v3.4 skill is synced identically between `~/.agents/skills/universal-interactive-textbook` (Gemini/Antigravity) and `~/.codex/skills/universal-interactive-textbook` (Codex), and includes `DEEPSEEK_PROMPT.md` for drop-in DeepSeek usage.
   - Maintain folder-only recovery via `scripts/checkpoint.py`, `START-HERE.md`, and `RETURN.md`.

---

## 4. End-to-End 6-Step Build & Verification Workflow

1. **Intake & Source Map:** Complete `templates/intake-checklist.md` and read `references/01-curriculum-and-sources.md` + `references/08-course-standard.md`. Freeze syllabus exclusions and assessable skills.
2. **Author `spec.json` + Theme-Safe `svgs.js`:** Start from `templates/course-spec.template.json` and `templates/interactive-svg-starter.js`.
3. **Compile Standalone Book (Enforces `quality.py` Gates):**
   ```bash
   python -X utf8 scripts/build_textbook.py path/to/spec.json --out dist/book.html
   ```
4. **Independent Key & Negative-Control Check:**
   ```bash
   python -X utf8 scripts/verify_keys.py path/to/spec.json
   ```
   *(Pass `--reviewed-checks` ONLY after manually reviewing any custom expressions in `verification_checks`.)*
5. **Structural, Offline, SVG-Hex & Scorecard Audit:**
   ```bash
   python -X utf8 scripts/audit_book.py dist/book.html
   ```
6. **Rendered Viewport & Interaction Check (`320 / 820 / 1360` px × Light/Dark, Offline, Storage Denied):**
   ```bash
   node scripts/test_reader.cjs dist/book.html
   ```
   Checkpoint via `python -X utf8 scripts/checkpoint.py note "<verified results & remaining gaps>"`.
