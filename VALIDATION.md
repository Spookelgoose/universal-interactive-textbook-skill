# VALIDATION.md — Verification & Clean-Folder Portability Report (v3.2)

**Skill Package:** `universal-interactive-textbook` (`v3.2.0`, 22 December 2026)  
**Status:** Verified local release candidate. **No unverified commercial superiority is claimed.**

## 1. Real Full-Scale Demo Textbooks Included (`demos/`)

| Demo File | Discipline | Size | SHA-256 Prefix | Verified Highlights |
|---|---|---:|---|---|
| `demos/DSE-Math-Core.html` | Mathematics | `716,092` bytes | `cbcc8501a16af346` | Proofs, restricted-domain & vertical-tangent traps, interactive SVG, timed papers, bilingual glossaries & comparison tables |
| `demos/DSE-Biology.html` | Experimental Science | `1,016,576` bytes | `3ae318bbc4ea2a24` | 26 native step-by-step pathways, 30 inline SVGs & live sliders, OUP-standard comparison matrices, experimental controls |
| `demos/DSE-Chinese.html` | Language & Humanities | `1,249,150` bytes | `c286565fca08408d` | 10 realistic multi-paragraph reading/writing lessons, Weak/Average/Excellent (`下品/中品/上品`) exemplars, comparison tables |

## 2. Compiler, Key Verifier, Auditor & Mock Tutor Checks (Template Spec)

- `scripts/build_textbook.py templates/course-spec.template.json` → **PASS** (`50,182` bytes, SHA-256 prefix `1e147e5c62ee062b`, DSE-matched `reader.css` + timed-exam/scorecard/search/print `reader.js`).
- `scripts/verify_keys.py templates/course-spec.template.json` → **PASS** (`PASS course-spec.template.json: 4 semantic anchors verified | 3 independent computations verified | reversed-key negative control CAUGHT.`).
- `scripts/audit_book.py` → **PASS** (`0` external URLs, `0` host path leaks, dark/SVG/offline/a11y checks OK).
- `scripts/tutor_companion_template.py --mock` → **PASS** (`125 cm` unit-converted hint leak guard CAUGHT).
- `scripts/checkpoint.py status` → **PASS**.

## 3. Clean-Folder Portability & Chromium Verification
- Automated scan confirmed **`0` broken markdown references**, **`0` Python syntax errors**, and **`0` private host paths or credentials** in any non-demo skill script/doc/template.
- Extracted `universal-interactive-textbook.zip` into an empty OS temporary folder and re-ran `build_textbook.py`, `verify_keys.py`, `audit_book.py`, and `tutor_companion_template.py --mock` with **byte-identical SHA-256 output**.
- Verified rendered output in headless Chromium (`scripts/test_reader.cjs`) at `320`, `820`, and `1360` px across Light & Dark modes, offline, with `localStorage` denied (`0` errors, `0` horizontal overflow), plus verified all 3 real DSE demo files load offline with `0` page errors.

## 4. Honest Limitations
- No live paid API calls were run (`US$0.00`).
- Structural and browser checks verify engineering and workflow integrity, not live student grade improvements.
