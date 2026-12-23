# Universal Interactive Textbook Skill (v3.4)

[![Textbook Skill CI](https://github.com/Spookelgoose/universal-interactive-textbook-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/Spookelgoose/universal-interactive-textbook-skill/actions/workflows/ci.yml)

A portable, zero-dependency **Agent Skill & Compiler** (compatible with **Antigravity / Gemini, OpenAI Codex, Claude Code, and DeepSeek**) that compiles structured JSON course specifications into **standalone, 100% offline single-HTML interactive textbooks** with automated academic & UI verification gates.

---

## Why This Exists

Most LLM-generated study notes fail in three predictable ways:
1. **Shallow summaries** that skip prerequisite scaffolding and misconception recovery.
2. **Broken or reversed answer keys** that pass DOM click tests because UI tests never check academic validity.
3. **Fragile web output** relying on external CDNs, hardcoded light-mode SVG colors, or broken mobile layouts.

`universal-interactive-textbook` enforces strict pedagogical and engineering gates automatically at build time.

---

## Key Features (v3.4)

- **100% Offline Single-HTML Output:** Zero external URLs, zero build dependencies (Python 3.10+ stdlib only), graceful `localStorage`-denied fallback, sidebar keyword search, and Continuous/Print PDF view.
- **Zero-to-Mastery Lesson Pathway:** Concrete goal, prerequisites, first-use terms, bilingual glossaries, opening predictions, paired intuition + mini-example teaching cards, comparison matrices, step-by-step worked derivations, theme-safe interactive SVGs (`--svg-*` CSS tokens), misconception-targeted diagnostics, hide-model-and-revise written transfer, and 1/3/7-day spaced recall.
- **Interactive Code-Execution Stepper (`Trace`, v3.4):** Optional line-by-line code walkthrough with active line highlighting, **Prev / Next / Reset** stepping, live Memory & Variable State cards, and print fallback — built for C++, Python, and algorithms courses.
- **Technical Interview Defense Mode (`Defend`, v3.3/v3.4):** Optional 30-second spoken pitch timer, exact repository code anchor, "Hire"-band model answer, tough follow-up trap, and red-flag checklist.
- **Timed Self-Marked Exam Room:** Live countdown timer, per-question mark selectors, automatic percentage scorecard, and direct lost-mark lesson rework links.
- **Automated Academic & Structural QA Gates:**
  - `scripts/quality.py`: Structural completeness, `interview_defense`, and `code_stepper` line-bounds enforcement.
  - `scripts/verify_keys.py`: Semantic anchor verification + **Reversed-Key Negative Control** (guarantees swapped keys cannot slip through!).
  - `scripts/audit_book.py`: Zero external URLs, zero host path leaks, Dark/Light SVG token check, scorecard & accessibility audit.
  - `scripts/test_reader.cjs`: Headless Chromium check at `320 / 820 / 1360` px in Light & Dark modes.

---

## Quick Start

```bash
# 1. Install into your agent skills directory
cp -r . ~/.agents/skills/universal-interactive-textbook
# (Or for Codex: ~/.codex/skills/universal-interactive-textbook)
# (For DeepSeek: copy-paste DEEPSEEK_PROMPT.md)

# 2. Compile the starter template & run all 3 verification gates
python3 -X utf8 scripts/build_textbook.py templates/course-spec.template.json --out dist/sample.html
python3 -X utf8 scripts/verify_keys.py templates/course-spec.template.json
python3 -X utf8 scripts/audit_book.py dist/sample.html
```

## Included Reference Demos (`demos/`)
Inspect three full-scale standalone offline textbooks locally:
- `demos/DSE-Math-Core.html` — Mathematics (proofs, domain traps, interactive SVG, timed papers)
- `demos/DSE-Biology.html` — Experimental Science (step-by-step pathways, live SVG sliders, comparison matrices)
- `demos/DSE-Chinese.html` — Language & Humanities (multi-paragraph reading/writing, Weak/Average/Excellent exemplars)

## License
MIT — see [LICENSE](LICENSE).
