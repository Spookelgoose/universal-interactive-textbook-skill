# VALIDATION.md — Verification & Clean-Folder Portability Report (v3.4)

**Skill Package:** `universal-interactive-textbook` (`v3.4.0`, 23 December 2026)  
**Status:** Verified local release candidate. **No unverified commercial superiority is claimed.**

## 1. Real Full-Scale Demo Textbooks Included (`demos/`)

| Demo File | Discipline | Size | SHA-256 Prefix | Verified Highlights |
|---|---|---:|---|---|
| `demos/DSE-Math-Core.html` | Mathematics | `716,092` bytes | `cbcc8501a16af346` | Proofs, restricted-domain & vertical-tangent traps, interactive SVG, timed papers, bilingual glossaries & comparison tables |
| `demos/DSE-Biology.html` | Experimental Science | `1,016,576` bytes | `3ae318bbc4ea2a24` | 26 native step-by-step pathways, 30 inline SVGs & live sliders, OUP-standard comparison matrices, experimental controls |
| `demos/DSE-Chinese.html` | Language & Humanities | `1,249,150` bytes | `c286565fca08408d` | 10 realistic multi-paragraph reading/writing lessons, Weak/Average/Excellent (`下品/中品/上品`) exemplars, comparison tables |

## 2. v3.4 Template Inventory & Exact Checksums

| Template File | Size | SHA-256 Prefix | Role |
|---|---:|---|---|
| `templates/reader.css` | `8,235` bytes | `1c85399f8741c96c` | Editorial Light/Dark stylesheet + stepper & exam styles |
| `templates/reader.js` | `25,308` bytes | `e6ef65fc71ddcd33` | Paged reader with isolated timers, `Trace` stepper, `Defend` drill, `zh` localization & print view |
| `templates/course-spec.template.json` | `20,593` bytes | `9b017888a8789628` | Smoke-test unit spec covering `Explore` SVG, v3.4 `Trace` stepper & v3.4 `Defend` drill |
| `templates/interactive-svg-starter.js` | `1,856` bytes | `ac1c70056682fa96` | Theme-safe CSS-token (`--svg-*`) SVG starter module |

## 3. Compiler, Key Verifier, Auditor, Regression & Browser Checks (Template Spec)

- `scripts/build_textbook.py templates/course-spec.template.json` → **PASS** (`61,113` bytes, SHA-256 prefix `87cbfdde86be2194`, single-pass placeholder substitution, `</script` SVG injection guard, LF-normalized deterministic output).
- `scripts/verify_keys.py templates/course-spec.template.json` → **PASS** (`PASS course-spec.template.json: 4 semantic anchors verified | 3 independent computations verified | reversed-key negative control CAUGHT.` — pure-AST expression evaluator with zero `eval()`, case-insensitive hint anti-spoiler, `>=3`-char anchor check).
- `scripts/audit_book.py` → **PASS** (`2 lessons | 1 defend drills | 1 code steppers | 61113 bytes | 0 external URLs | 0 path leaks | dark/SVG/scorecard/search/offline/a11y checks OK.`).
- `scripts/tutor_companion_template.py --mock` → **PASS** (`125 cm` unit-converted hint leak guard CAUGHT).
- `scripts/test_skill_suite.py` → **PASS** (`11/11` regression unit tests covering single-pass substitution, `</script` rejection, path-leak & external-URL expansion, SVG color & renderer checks, `code_stepper` state validation, AST safety, and ASCII Windows checkpoint output).
- `scripts/test_reader.cjs` → **PASS** (`156 views` across `320`, `820`, and `1360` px in Light & Dark modes, offline, `localStorage` denied, exercising `Explore` SVG, `Trace` stepper Next/Prev/Reset & `.state-kv`, `Defend` 30s timer & pitch fold, `Apply -> Review -> Defend -> Apply` back-navigation, per-paper timers, and Continuous/Print view).
- `scripts/checkpoint.py status` → **PASS** (cp1252/cp950 safe ASCII output).

## 4. Honest Limitations
- No live paid API calls were run (`US$0.00`).
- Structural and browser checks verify engineering and workflow integrity, not live student grade improvements.
