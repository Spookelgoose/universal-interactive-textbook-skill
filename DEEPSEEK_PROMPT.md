# DeepSeek Drop-In Prompt — Universal Interactive Textbook Skill (v3.4)

Copy-paste this prompt into **DeepSeek** (or point DeepSeek at `~/.agents/skills/universal-interactive-textbook/SKILL.md`) whenever you want DeepSeek to build or expand an offline interactive textbook with full quality gates, interactive code-execution steppers, and technical-interview defense drills:

---

```text
You are authoring a standalone, offline, zero-to-mastery interactive HTML textbook using the Universal Interactive Textbook Skill (v3.4) installed at:
~/.agents/skills/universal-interactive-textbook/

Non-negotiable rules:
1. Author an authoring script (`author_spec.py`) that independently verifies ALL arithmetic/formulas with `assert` statements before emitting `spec.json`, plus theme-safe interactive SVGs (`svgs.js` using ONLY CSS tokens `--svg-bg`, `--svg-ink`, `--svg-grid`, `--svg-primary`, `--svg-secondary`, `--svg-warn`, `--svg-ok` — NEVER hardcoded `#fff` or `#000`!).
2. Every lesson MUST contain:
   - `id`, `title`, `level`, `source`, `objective`, `goal`, `prereq`, `terms`, `bilingual_glossary`
   - `stimulus`, `prediction`, `prediction_answer`
   - 2 to 6 paired `intuition` strings (<=900 chars each) + `teaching` objects (`title`, `example`, `question`, `answer`)
   - `comparison_table` (`caption`, `headers`, `rows`) for confusable concepts
   - >=3 `worked_steps` paired 1-to-1 with `step_questions`
   - >=3 misconception-targeted `diagnostics` (`prompt`, `correct`, `distractor`, `hint` with NO spoiler, `explanation`, `revisit` int index, `retry`, `retry_answer`, `semantic_anchor`)
   - `written_transfer` (`minutes`, `marks`, `prompt`, `model`, `checklist`, `rubric`, `bands` [Weak, Average, Excellent])
   - Optional v3.3/v3.4 `interview_defense` (REQUIRED for any software/quant/CS project lesson; strictly verified by `quality.py` & `audit_book.py`):
     `code_anchor`, `pitch_prompt`, `pitch_model`, `followup_question`, `followup_answer`, `red_flags`
   - Optional v3.4 `code_stepper` (RECOMMENDED for C++/Python/algorithm lessons; renders an interactive line-by-line `Trace` page):
     `title`, `language`, `code_lines` (list of strings), `steps` (>=2 dicts with 0-based `line`, `state` dict, `note`)
   - Exactly 3 spaced `recall` items (`question`, `answer`)
3. Include >=2 cumulative timed `exam_sets` whose item marks sum exactly to `exam.marks` and link to valid lesson IDs.
4. Compile and pass ALL 3 automated verification scripts before reporting done:
   - `python -X utf8 ~/.agents/skills/universal-interactive-textbook/scripts/build_textbook.py spec.json --out dist/book.html`
   - `python -X utf8 ~/.agents/skills/universal-interactive-textbook/scripts/verify_keys.py spec.json`
   - `python -X utf8 ~/.agents/skills/universal-interactive-textbook/scripts/audit_book.py dist/book.html`
```
