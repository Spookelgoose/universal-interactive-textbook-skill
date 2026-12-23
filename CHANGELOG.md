# Version 3.4.0 (23 December 2026) — Code-Execution Stepper (`Trace`) & Defense Audit Enforcement
- **Interactive Code-Execution Stepper (`templates/reader.js`, `templates/reader.css`):** Added optional per-lesson `code_stepper` (`title`, `language`, `code_lines`, `steps: [{line, state, note}]`) rendering a dedicated **`Trace`** page with Prev/Next/Reset stepping, active-line highlighting, live Memory & Variable State grid, Dark/Light theme-safe tokens, and Continuous/Print fallback.
- **Strict v3.4 Audit & Structural Enforcement (`scripts/quality.py`, `scripts/audit_book.py`):** Enforced non-empty schema validation on `interview_defense` and `code_stepper` (0-based line bounds, state dicts, notes) during both compilation and post-build HTML auditing, reporting exact `defend drills` and `code steppers` counts in `audit_book.py`.
- **Cross-AI Sync (v3.4):** Synced identically across Gemini/Antigravity (`~/.agents/skills/`), Codex (`~/.codex/skills/`), and `DEEPSEEK_PROMPT.md`.

# Version 3.3.0 (23 December 2026) — Interview Defense Mode (`Defend`) & Cross-AI Sync
- Added optional `interview_defense` (`Defend` page with live 30-second spoken pitch timer, code anchor, Hire spoken model, follow-up trap, and red flags) plus `DEEPSEEK_PROMPT.md` and Codex skill sync.

# Version 3.2.0 (22 December 2026) — Full DSE-Parity Reader & Unified SKILL.md
- **Timed Exam Room + Self-Marking Scorecard + Lost-Mark Rework (`templates/reader.js`):** Added live countdown timer (Start/Pause/Reset), per-question self-awarded mark selectors (`0..marks`), automatic percentage scorecard, and direct lost-mark lesson rework links inside `exam_sets`.
- **Sidebar Search Filter + Continuous / Print Mode (`templates/reader.js`, `templates/reader.css`):** Added live lesson/term keyword filtering in the sidebar plus an `All Pages / Print` continuous review view with clean `@media print` styling.
- **Commercial-Standard Glossary, Comparison Matrices & Annotated Band Cards:** Rendered `bilingual_glossary` callouts, auto-opened final `comparison_table` matrices, and structured Weak/Average/Excellent (`下品/中品/上品`) band comparison boxes with localized EN/ZH UI labels when `lang` starts with `zh`.
- **Hardened `scripts/audit_book.py` & `scripts/test_reader.cjs`:** Added automated detection of hardcoded non-theme SVG hex fills (`#fff`/`#000`/etc.), broken `exam_set` lesson references, scorecard updates, search filter, and print-view overflow checks.
- **Unified `SKILL.md`:** Consolidated all v2/v3 rules into one contradiction-free progressive-disclosure spec referencing all 8 guides (`01`–`08`) and all 7 scripts.

# Version 3.1.0 (22 December 2026) — Unified Real-Textbook Demos & DSE Editorial Reader CSS
- **Replaced Weak Toy Demos With Real Full-Scale DSE Textbooks:** Removed the small bare-bones toy demos (`cpp-memory`, `data-structures`, `corp-finance-npv`) and merged `showcase/` into a single unified `demos/` directory containing three real, verified Build 98 DSE textbooks (`demos/DSE-Math-Core.html`, `demos/DSE-Biology.html`, `demos/DSE-Chinese.html` — covering Mathematics, Experimental Science, and Language/Humanities).
- **Upgraded `templates/reader.css` to Match Real DSE Textbook Design:** Aligned the v3 compiler stylesheet with the real DSE warm editorial paper (`#f8f6f0`) / deep slate (`#111c29`) dark palette, `#20334a` sea-ink sticky header, `Georgia` serif display headings, elevated cards, and high-contrast theme-safe SVG tokens so every future course compiled from `templates/course-spec.template.json` inherits DSE-calibre visual polish.
- **Cleaned All Docs & Test Harness:** Updated `scripts/test_reader.cjs` to default cleanly to compiling & testing `templates/course-spec.template.json`; removed stale archive filenames and outdated byte/hash numbers across all documentation.

# Version 3.0.0 | Paginated reader, guided examples, written self-review, delayed recall, mixed exams, stricter authoring checks and new browser tests.

# CHANGELOG.md — Universal Interactive Textbook Skill

## v2.0.0-candidate (22 December 2026) — Generalised & Exported from Builds 47–98
- **Universalised Architecture:** Removed all hardcoded HKDSE assumptions, DSE paths, and DSE student book payloads; generalised into a clean, zero-dependency, portable skill package (`SKILL.md` + 6 modular `references/` + 5 reusable `scripts/` + 4 `templates/` + 3 verified non-DSE demos).
- **Core Teaching Bottleneck Fix (Build 98 lesson):** Codified upgrading the *actual lesson pathway* (first-use prerequisites/terms, step-by-step derivations, changed-context follow-ups, adaptive fast-track jump for advanced students, multi-paragraph language/humanities stimuli, and Weak/Average/Excellent annotated exemplars) rather than bolting supplementary panels onto shallow lessons.
- **Reversed-Key Negative Control (Build 96/97/98 lesson):** Built `scripts/verify_keys.py` requiring explicit semantic anchors, independent Python/SQL/quadrature verification, AND an automated reversed-key negative control so UI-passing swapped keys can never slip through again.
- **Blind-Solve Standalone-Context Detection (Build 95 lesson):** Codified solving isolated question-only packets before comparing keys—proven to automatically expose missing stem parameters, schemas, and domain bounds.
- **Shadow-DOM & SVG Dark-Mode Contrast Standard (Build 93 lesson):** Codified semantic CSS custom properties inside host DOM, Shadow DOM, and inline SVGs with zero-flash loading and computed-style checks at `320 / 820 / 1360` px.
- **Multi-Provider AI & Anti-Spoiler Hardening (Build 92/93/95 lesson):** Preserved provider-neutral DeepSeek / Gemini / OpenAI companion architecture with `max_tokens >= 2048` reasoning-model headroom, zero unit/equivalent-fraction hint leaks, and strict rejection of false scientific/mathematical reasoning even when final numbers appear.
- **Three Verified Non-DSE Demos:** Built, key-verified, and clean-folder tested across **C++ Programming** (C++ Pointers/Heap), **Data Structures** (Binary Heaps & Dijkstra), and **Corporate Finance** (NPV vs IRR).

