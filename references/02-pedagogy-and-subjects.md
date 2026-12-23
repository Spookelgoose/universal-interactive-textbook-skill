# 02 — Zero-to-Mastery Pedagogy, Subject Guidance & Spaced Learning

## 1. Adaptive 14-Step Learning Sequence (Adapt — Never Mechanically Repeat)
Strong core lessons support the full arc below while letting advanced learners skip straight to step 10 via a **Fast-Track** control:
1. Identify prerequisite knowledge explicitly.
2. Build an intuitive mental model (*why* it works before formal rules).
3. Define every technical term on first use.
4. Develop formal reasoning / derivation step by step.
5. Demonstrate a complete worked example (including units, signs, assumptions).
6. Prompt an active student attempt before revealing any solution.
7. Diagnose a plausible real misconception (wrong choice reflects an authentic student error).
8. Supply the **smallest useful corrective hint** (method cue only — zero spoiler).
9. Allow immediate retry without resetting the whole page.
10. Require independent application in a **changed context** (altered structure, not just new numbers).
11. Reveal a model answer plus explicit marking / rubric commentary.
12. Provide **"Hide the model and revise"** so the learner edits their retained draft against a checklist.
13. Embed spaced revisit cues (default **1 day → 3 days → 7 days** blind recall).
14. Escalate towards unfamiliar, timed, full-mark examination or real-world tasks.

## 2. Subject-Specific Pedagogy Standards

| Discipline | Mandatory Pedagogical Focus | Common Failure to Prevent |
|---|---|---|
| **University CS & FinTech** (e.g., C++ Programming, Data Structures) | Memory/stack-heap diagrams, loop invariants, asymptotic proofs, algorithm traces, edge cases (null pointers, memory leaks, negative weights, floating-point drift), debugging transfer. | Showing syntax without memory model; omitting edge-case inputs or complexity preconditions. |
| **Mathematics & Statistics** | Proof structure, method selection, domain & discrete-vs-continuous feasibility, singularity/division-by-zero traps, alternative valid methods. | Simplifying hard problems instead of scaffolding them; ignoring boundary/endpoint checks. |
| **Sciences** (Physics, Chemistry, Biology) | Causal mechanisms (not memorised correlations), vector/sign/unit discipline, experimental controls & confounding variables, graph/data interpretation, unfamiliar scenarios. | Stating laws without physical mechanism; accepting vague "repeat more times" evaluations. |
| **Accounting, Economics & Finance** | Ledger/statement reconciliation, marginal vs sunk/opportunity costs, elasticity/NPV/IRR traps, stakeholder counterarguments and valid alternative stances. | Treating cash flow as accrual profit; confusing curve shifts with movements along curves; single-sided policy claims. |
| **Languages & Humanities** | Realistic multi-paragraph passages/Data Files, explicit question-type thinking processes, evidence extraction vs inference, audience/register/format writing, **Annotated Weak / Average / Excellent** sample answers explaining *why* weaker answers lose marks. | 1-sentence artificial snippets; generic clichés ("adds emphasis"); failing to model planning and revision. |

## 3. Commercial-Grade Reference Density (Learned From Publisher Audit)
Top commercial revision guides (e.g. Oxford *Mastering Biology* revision notes) excel at two scannable study features that interactive textbooks must match AND surpass:
- **Structured Comparison & Feature-to-Function Tables (`comparison_table`):** Every core lesson covering confusable concepts, trade-offs, structures→functions, or decision rules should include a crisp horizontally scrollable comparison table (e.g., Diffusion vs Osmosis vs Active Transport; Stack vs Heap; `WHERE` vs `HAVING`; Formal Proposal vs Letter to Editor).
- **Inline Bilingual Terminology Glossing (`bilingual_glossary`):** For bilingual examination contexts (e.g. EMI/CMI Hong Kong students), gloss key technical terms on first use with their exact bilingual counterpart (`osmosis (滲透)`, `opportunity cost (機會成本)`) to remove language friction without diluting disciplinary precision.

## 4. Spaced Learning (Offline-Safe)
- Default revisit schedule: **1 day → 3 days → 7 days** (configurable, never forced locks).
- Every spaced-review prompt must be **100% standalone** (include all needed equations, schemas, code snippets, or passage excerpts so a learner can attempt it cold days later without scrolling back).
- Store optional revisit timestamps in `localStorage` only inside `try/catch`; when browser storage is denied, fall back cleanly to declarative revisit cues without errors.
