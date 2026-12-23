# 03 — Diagnostic Feedback, Examination Calibration & Commercial Benchmarking

## 1. Designing High-Value Diagnostic Misconception Loops
- **No Giveaway Distractors:** Every wrong option must encode a documented student misconception (e.g., forgetting to divide by 2, reversing conditional probability, confusing `WHERE` with `HAVING`, confusing fact with inference).
- **Randomise Display Order at Runtime:** Never hardcode the correct choice in position A in the rendered UI, while keeping the authored data schema canonical (`[prompt, correct, distractor, hint, explanation]`) for deterministic semantic key auditing.
- **Smallest Useful Hint Rule:** On a wrong click, diagnose the exact mental slip with a single Socratic cue that never leaks the answer, converted unit, or equivalent fraction.
- **Independent Written Transfer + Hide-Model-and-Revise:**
  - Require drafting in a local textarea before expanding the spoiler-protected model.
  - Provide a **"Hide the model and revise"** button that closes the model, displays a targeted self-check checklist, keeps the learner's draft intact, and returns focus to the textarea.
- **Annotated Band Exemplars (Weak / Average / Excellent):** Essential for writing, reading inference, experimental evaluation, and policy/case essays—explicitly diagnose *why* the weak answer loses marks and what turns an average answer into full credit.

## 2. Examination Calibration & Difficulty Analysis
- Compare every summative task against real course/exam tasks on six concrete axes:
  1. Decisions required (does the student choose the method, or is it handed to them?)
  2. Number of connected reasoning steps
  3. Removed cues / unfamiliar representation
  4. Working time and mark allocation (integer marks matching official rubric totals)
  5. Edge cases (units, rounding, sign conventions, null/empty inputs, endpoints)
  6. Acceptable alternative valid methods/stances
- **Method-Label Rule:** If an exercise names the technique ("Solve using integration by parts") when the exam requires method selection, classify it as *bridge practice*, NOT exam-level transfer.
- **Standalone-Context Gate:** Open every question cold in isolation. If a solver needs a parameter, schema, passage, or interval from an earlier question, restate the minimal required givens in 1–2 sentences.

## 3. Honest Commercial Benchmarking Protocol
Compare matched **Beginner**, **Intermediate**, and **Demanding** tasks across six dimensions:
1. Explanatory clarity
2. Practice depth & progression
3. Feedback & misconception recovery
4. Curriculum coverage
5. Examination calibration
6. Usability & accessibility

**Superiority Claim Threshold:** Requires verifiable material gains in **>= 3 dimensions** (including Teaching or Feedback), **zero material regression** in any dimension, and a demonstrated **correction → independent transfer** path at each ability level.

**Anti-Fabrication Rule:**
- Record exact comparator title, edition, page, and example whenever inspected.
- Where physical commercial guides or licensed past papers are unavailable, use an explicit internal benchmark (`templates/benchmark-ledger.md`) and mark commercial page parity strictly **`UNVERIFIED`**. Never invent publisher citations, numeric scores, or classroom learning gains.
