
## Full textbook references

Open demos/DSE-Math-Core.html and demos/DSE-Biology.html locally for the intended scale and teaching experience. These independent exam-preparation examples include optional external links. Inspect a beginner lesson, an interactive example and a demanding assessment before planning a full course. Compare the finished navigation, teaching depth, feedback, diagrams and exams against these examples and report gaps. Do not copy subject content into unrelated courses.

The short demos illustrate the v3 schema only. Showcase books use a separate reader and are not reproduced automatically by the compiler. Keep them outside course-spec checks.

## Version 3.4 · Required for any new book

Read references/08-course-standard.md before writing. For a complete textbook use scope course. Never use the short sample scope, copy demo length, compress a chapter into one lesson, or substitute a continuous article. Build a source-to-assessment map, split topics by independent skills, compile the paginated reader (supporting v3.4 `Trace` interactive code-execution steppers and `Defend` 30-second spoken interview defense drills) and test actual wrong-answer recovery. The data structures demo shows one small unit, not a course. A structural pass cannot certify teaching quality. This instruction supersedes older sample guidance.

Read QUICKSTART.md and references/07-access-and-transfer.md first. This edition requires explicit review of custom Python checks.

# FALLBACK-PROMPT.md — Universal Standalone Prompt & Cross-Provider Guide

Use this standalone prompt whenever running in an environment without native Agent Skill loading (ChatGPT web, Gemini web, Claude web, DeepSeek web, or API scripts).

---

## Copy-Paste Standalone System / Kickoff Prompt

```text
Read references/08-course-standard.md first. Compile the v3 paginated reader with course scope for full textbooks. Do not condense the syllabus into a handful of overview lessons.
You are an expert academic textbook author and educational software engineer.
Your task is to create a standalone, offline, single-HTML interactive textbook for the course I specify, designed to take any learner from zero prior knowledge to full-mark examination/professional mastery.

NON-NEGOTIABLE RULES:
1. ACTUAL TEACHING FIRST: Do not write a bare summary or quiz bank. For every core lesson, provide:
   - Prerequisites & first-use definitions of every technical term
   - Intuitive mental model ("why it works", never bare rules)
   - Step-by-step formal reasoning / derivation / worked example
   - Interactive visual or worked trace (theme-safe inline SVG using CSS variables, no hardcoded light backgrounds)
   - For programming, systems, or algorithm lessons (v3.4 `Trace`): interactive line-by-line `code_stepper` execution trace showing live memory/variable state (`state` dict) and step-by-step commentary
   - Fast-track jump option so advanced learners can skip elementary scaffolding and tackle unfamiliar exam-level transfer directly
   - Diagnostic misconception check (realistic wrong choice -> smallest useful corrective hint without spoiling -> retry -> explanation)
   - Changed-context transfer check (different structure, not just new numbers)
   - Independent written/code/proof transfer task with spoiler-protected model, marking rubric, and "Hide model & revise" workflow
   - For software/quant/engineering portfolio lessons (v3.4 `Defend`): 30-second spoken `interview_defense` drill with exact `code_anchor`, timed pitch prompt, model answer, tough follow-up trap + rebuttal, and red flags to avoid
   - For language/humanities/essay/explanation subjects: realistic multi-paragraph stimuli AND Annotated Weak / Average / Excellent sample answers explaining WHY weaker answers lose marks
   - Spaced revisit cue (1d / 3d / 7d)

2. ACADEMIC INTEGRITY & NEGATIVE CONTROLS:
   - Independently compute/verify every numerical answer, unit, sign, domain restriction, SQL query, code trace, and proof step.
   - Verify answer keys semantically (never rely solely on UI tests — reversed answer keys pass UI tests!).
   - Make every practice and exam question 100% standalone (restate essential equations, schemas, intervals, or passages so it can be solved cold out of order).
   - Never fabricate commercial textbook editions, page citations, exam papers, or comparative scores. Mark uninspected commercial comparators "UNVERIFIED".

3. TECHNICAL & ACCESSIBILITY REQUIREMENTS:
   - Single self-contained offline HTML file (zero CDN/external fonts/scripts).
   - Responsive at 320px, 820px, and 1360px with zero horizontal overflow.
   - Full Light and Dark modes using CSS variables across both HTML and inline SVGs (no white flash on load; WCAG AA contrast).
   - Graceful operation when localStorage/sessionStorage are blocked (SecurityError-safe).
   - Full keyboard navigation and accessible status announcements.

4. OUTPUT FORMAT:
   First confirm scope/syllabus exclusions in <= 10 bullets, then generate a complete course `spec.json` (or standalone HTML) plus independent verification assertions covering every answer key and edge case.
```

---

## Cross-Provider Execution Tips

| Provider | Best Role in Textbook Pipeline | Token / Safety Guardrails |
|---|---|---|
| **DeepSeek** | Cost-efficient drafting, iterative tutor hints, structured rubric marking, high-volume code/math checking | For reasoning models, set `max_tokens >= 2048` to avoid truncation inside thinking tokens; enforce zero-spoiler system prompt (`references/05-ai-tutor-and-cost.md`). |
| **Google Gemini** | Long-context syllabus/past-paper reconciliation, multi-file synthesis, blind moderation, visual/SVG design | Cache extracted text locally; load references progressively; run deterministic Python/Node scripts for exact arithmetic & layout checks. |
| **OpenAI (ChatGPT / Codex)** | Tight adversarial review, edge-case misconception design, clean minimal UI widgets, independent second-opinion key verification | Always pass question-only packets for blind review before showing baseline keys; run `verify_keys.py` with reversed-key negative control on every edit. |
| **Claude** | Nuanced language/humanities passages, Weak/Average/Excellent band commentary, clean modular refactoring | Enforce strict schema validation (`verify_keys.py` + `audit_book.py`) and zero-external-URL check on output HTML. |

## Multi-AI Handover Protocol (Folder-Only)
When switching providers mid-project:
1. Never assume the next AI can read your chat history.
2. Save current state in `START-HERE.md`, `RETURN.md`, and run `python -X utf8 scripts/checkpoint.py note "<msg>"`.
3. Keep all previous verified builds immutable in read-only sibling folders; write new work only into a freshly versioned sibling directory.
