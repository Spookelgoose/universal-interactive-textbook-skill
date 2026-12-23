# 01 — Curriculum Discovery, Reconciliation & Large-Document Processing

## 1. Authoritative Curriculum Discovery
1. **Inventory Governing Sources First:** Locate the official syllabus, course outline, assessment rubric, and latest revision/exclusion notices *independently* of lecture slides or past papers.
2. **Freeze Exclusions Verbatim:** Record current syllabus scope, excluded topics, formula sheets, negative marking rules, and elective boundaries verbatim in `intake.json`. Never infer blank-answer penalties or unstated exclusions.
3. **Split Compound Learning Outcomes:** Break multi-part syllabus statements into atomic, testable objectives (`objectives.json`) with stable IDs. Separate **teacher planning notes** from **student-assessed skills**.
4. **Crosswalk Original Labels:** You may reorder chapters freely around prerequisite dependencies, but ALWAYS preserve a crosswalk mapping official syllabus/lecture numbers to textbook lesson IDs.

## 2. Large-Document Processing & Selective Reading (Token Efficiency)
- **Never dump entire PDFs or folders into context.** Extract text once with a local Python script and cache compact plain-text/JSON indexes per source document.
- **Read Authoritative Blocks Once:** Identify exact page/heading boundaries via keyword/TOC scan, then read only the targeted pages (including continuation lines of wrapped objectives).
- **Check Scans Visually:** Empty text extraction means *unknown*, never *empty*. Flag scanned PDFs, diagrams, and handwritten solutions for visual inspection or record them explicitly as `uninspected`.
- **Track Five Evidence Roles Explicitly:**
  1. Governing curriculum / course syllabus
  2. Lecture notes / tutorials / labs / official readings
  3. Past exam papers & sample questions
  4. Marking schemes & examiner reports
  5. Authorised external/commercial comparators (if available; otherwise `UNVERIFIED`)

## 3. Curriculum Reconciliation Rules
- Map every assessed objective to at least one **core lesson explanation**, one **diagnostic misconception check**, and one **independent transfer task**.
- Distinguish **response modes** as well as topics: reading a diagram ≠ constructing a diagram; tracing code ≠ writing a function from scratch; reading a policy source ≠ writing a balanced counterargument.
- Run an **exclusion sweep** across ALL lessons, mixed reviews, mocks, and answer keys to confirm zero excluded syllabus items leaked back in.
- Consolidate duplicate items rather than inflating page counts. Track unresolved gaps honestly as `Open`—never mark a gap closed because a keyword appears once in a glossary.
