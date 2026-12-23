# Version 3 authoring requirements

Read this before writing any book. A demo demonstrates one technique. Never infer the depth or length of a full course from a demo. The compiler requires the new schema. The sample unit in templates/course-spec.template.json is runnable. Replace all its content, including checks, IDs and assessment tasks. Study templates/course-spec.template.json for a visual unit and two short papers.

## Plan by assessable skill

Use scope course for a full course, unit for a subset, sample for a demonstration. Never silently downgrade the requested scope to make validation pass. For each examinable outcome, identify its source and location, assumed knowledge, typical question, unfamiliar variant, and marks lost by a plausible mistake. Track missing evidence. Use the supplied exam format, time, choices and marking rules when available. Do not fabricate past-paper provenance.

One chapter can contain many lessons. Use a separate lesson whenever the learner must choose a different method, representation or proof. For instance, representing a graph, tracing breadth-first search, proving its shortest-path property and analysing its complexity need distinct practice. A single graph overview with a pair of choices leaves these skills untested. Review this decomposition before generating prose. For a long course, author in batches against one coverage ledger, reuse the same navigation and compile one complete offline book. Report unfinished outcomes.

## Teach before testing

- Give each lesson one demonstrable goal, prerequisite repair, first-use definitions, a self-contained stimulus and a prediction. Start with a tiny concrete case and then explain why it generalises. Avoid unexplained notation and abstract definitions as the only introduction.
- Pair every intuition entry with a teaching object containing title, example, question and answer. Explain the causal link or invariant. Each page should resolve one idea. Use concise paragraphs, proper scientific notation, labelled diagrams where needed and meaningful tables. With a visual, require a prediction, a manipulable variable and an explanation of observed behaviour.
- Pair every worked_steps entry with a step_questions prompt. Derive each important result, explain the method choice and include an independent check. Keep the givens available. Show where attractive alternatives fail.
- Each diagnostic targets a named error. Write a non-spoiling hint, zero-based revisit index into teaching, and a retry with retry_answer. Differentiate a factual gap from a wrong strategy. Change reasoning context on transfer. In a course supply at least three such tasks per lesson and as many more as necessary for coverage. Two-option recognition alone cannot establish readiness.
- Add a genuinely unfamiliar written_transfer requiring a justification, trace, proof, calculation or evidence. Include model, checklist, minutes, marks and an explicit rubric allocating all marks. Show plausible partial answers, especially in languages. Check alternative valid methods. Provide three new recall prompts with answers for days 1, 3 and 7. Do not copy a diagnostic into a recall slot.
- Include mixed practice and exam_sets for full courses. The compiler floor of two sets is not a substitute for exam-equivalent length, difficulty, timing, route selection or meaningful marking. Map items to lessons. Include at least one demanding task requiring the student to choose the method unaided. Mark original exercises as such. Derive time and difficulty from authorised sources or label assumptions.

## Delivery

Use scripts/build_textbook.py with templates/reader.js and templates/reader.css. They are embedded in each output. Do not replace them with a continuous article, dashboard or a hand-written shortcut. Preserve the numbered contents, guide, page controls, direct access to Apply, feedback and revision. For custom designs demonstrate equivalent or better behaviour. If unable to run Python, deliver the authored spec and disclose that a compiled book remains pending.

Inspect real pages and independently solve questions before reviewing keys. Use scripts/test_reader.cjs with Playwright and Chromium. Run at 320, 820 and 1360 in both themes. Check diagrams manually, including colours, units and numerical behaviour. Reject one-word grading shortcuts, detached examples without givens, wrong keys, repeated boilerplate, cosmetic sliders and a jump from beginner text to unexplained proof. Test different answers, navigation and recovery. Record separately what was authored, compiled, exercised, academically verified and still missing. Never claim external superiority or learner mastery based on a passing script.
