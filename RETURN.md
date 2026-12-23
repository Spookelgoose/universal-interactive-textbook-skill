# RETURN.md — Universal Interactive Textbook Skill Handover Ledger (v3.2)

- **Package Archive:** `universal-interactive-textbook.zip` (portable, zero-dependency, zero private paths or credentials).
- **Official Demos (`demos/`):** Three real, verified Build 98 standalone offline textbooks — `DSE-Math-Core.html`, `DSE-Biology.html`, `DSE-Chinese.html`.
- **Paid API Spend:** `US$0.00` (zero live API calls; zero credentials accessed).

## Exact Verification Commands (Inside Extracted Folder)
```bash
python -X utf8 scripts/build_textbook.py templates/course-spec.template.json --out tmp/sample.html
python -X utf8 scripts/verify_keys.py templates/course-spec.template.json
python -X utf8 scripts/audit_book.py tmp/sample.html
python -X utf8 scripts/tutor_companion_template.py --mock
node scripts/test_reader.cjs
```
