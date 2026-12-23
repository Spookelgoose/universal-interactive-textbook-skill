# INSTALL.md — Installing & Invoking the Universal Interactive Textbook Skill

Read `QUICKSTART.md`, `references/07-access-and-transfer.md`, and `references/08-course-standard.md` first. Custom Python `verification_checks` require explicit manual review before passing `--reviewed-checks`.

## Requirements
- **Python 3.10+** (standard library only — zero `pip install` needed for compiling, key verification, auditing, or checkpointing).
- Optional for rendered viewport audits: **Node.js 18+** + Playwright Chromium (`scripts/test_reader.cjs`).
- Optional for AI tutor companion: user-supplied local API key for DeepSeek, Google Gemini, or OpenAI (never committed to files or chats).

## Installation by Platform

### 1. Google Antigravity / Codex / Agent Skills Directory
Extract `universal-interactive-textbook.zip` into your local skills directory so `SKILL.md` sits directly inside `universal-interactive-textbook/`:
- **Windows:** `%USERPROFILE%\.agents\skills\universal-interactive-textbook\`
- **macOS / Linux:** `~/.agents/skills/universal-interactive-textbook/`

Invoke in chat:
> "Use the `universal-interactive-textbook` skill to build an offline interactive textbook for [Course Name] from `./course-materials/`."

### 2. Claude Code / Cursor / Gemini CLI (Project-Local Skill)
Extract `universal-interactive-textbook.zip` into `.skills/universal-interactive-textbook/` inside your project workspace and reference `SKILL.md`.

### 3. Any Web Chat LLM (ChatGPT, Gemini Web, Claude Web, DeepSeek Web)
1. Upload `FALLBACK-PROMPT.md` and `templates/course-spec.template.json`.
2. Generate a complete `spec.json` for your course.
3. Compile and verify locally:
   ```bash
   python -X utf8 scripts/build_textbook.py spec.json --out dist/book.html
   python -X utf8 scripts/verify_keys.py spec.json
   python -X utf8 scripts/audit_book.py dist/book.html
   ```

## Verifying Installation After Extraction

```bash
python -X utf8 scripts/build_textbook.py templates/course-spec.template.json --out tmp/sample.html
python -X utf8 scripts/verify_keys.py templates/course-spec.template.json
python -X utf8 scripts/audit_book.py tmp/sample.html
python -X utf8 scripts/tutor_companion_template.py --mock
```
Open `demos/DSE-Math-Core.html`, `demos/DSE-Biology.html`, or `demos/DSE-Chinese.html` directly in any browser to inspect the full textbook design standard.
