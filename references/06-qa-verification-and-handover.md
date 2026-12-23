# 06 — Automated QA, Negative Controls, Versioning & Cross-AI Handover

## 1. Prevent Historical Quality Failures (Mandatory Checklist)
Lessons learned from 98 production builds — actively block every one of these failure modes:
- **Build 96 Reversed-Key Trap:** A swapped `[correct, distractor]` pair PASSES Playwright click tests if the test simply clicks index 1 and 2! **Remedy:** `scripts/verify_keys.py` enforces (a) independent human-authored semantic answer anchors, (b) independent Python/SQL/math computations NOT reading the textbook key as oracle, and (c) an automated **Reversed-Key Negative Control** that swaps a choice in memory and asserts the verifier FAILS.
- **Equating Structure with Academic Correctness:** JSON schema validation and `0` console errors never certify mathematical, scientific, or textual truth.
- **Blind-Solve Standalone-Context Detection (Build 95 Lesson):** Solve question-only extracts strictly BEFORE looking at baseline keys. If you cannot solve an item without peaking at a neighbour, you just caught a real standalone-context bug—fix the stem!
- **Never Auto-Generate Agreement or Boilerplate:** Enforce programmatic uniqueness checks (`len(justifications) == len(set(justifications))`) in moderation builders.
- **Full-Text Regex Scans for Subtle Marking Bugs:** Never scan truncated previews; scan full text for fractional-mark errors, broken units, or unescaped markup.
- **Honest Evidence Labeling:** Never carry old AI or visual evidence forward under a new build label without stating its exact origin build and scope.

## 2. Versioning, Checkpointing & Regression Testing
- **Immutable Baseline Rule:** Keep every previously verified build strictly read-only. Create a new versioned sibling directory (`Course-v2`, `Build-98`) for new work.
- **Deterministic Builds:** Compile output HTML strictly from editable source JSON/JS/templates via `scripts/build_textbook.py`, recording SHA-256 hashes in a manifest.
- **Folder-Only Recovery (`scripts/checkpoint.py`):**
  - Before major edits: `python -X utf8 scripts/checkpoint.py begin "<goal>"`
  - After each verified batch: `python -X utf8 scripts/checkpoint.py note "<what passed, hashes, open gaps>"`
  - Maintain `START-HERE.md` and `RETURN.md` inside the build folder with exact rebuild commands, test counts, remaining limitations, and next priority.

## 3. Clean Cross-AI Handover Protocol
When handing off between Gemini, ChatGPT/Codex, Claude, or human reviewers:
1. Keep all relative paths portable (zero hardcoded host drive or user home directory paths inside scripts or templates).
2. Separate **what was programmatically verified**, **what was independently computed**, and **what remains unverified** (e.g., physical commercial print comparisons, live API runs, human trials).
3. Never bundle private data, API keys, raw source archives, or student collections inside a reusable skill export. Validate clean portability by extracting the ZIP into an empty temporary directory and running the full build + key verification + audit suite from scratch.
