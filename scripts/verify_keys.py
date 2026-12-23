#!/usr/bin/env python3
"""
verify_keys.py — Independent Semantic & Computational Answer-Key Verifier
with Mandatory Reversed-Key Negative Control (prevents Build 96 reversed-key regression).

Usage:
    python -X utf8 scripts/verify_keys.py path/to/spec.json
"""
from __future__ import annotations
import argparse, copy, json, math
from pathlib import Path

def verify_spec(spec: dict) -> int:
    total_checked = 0
    for lesson in spec['lessons']:
        lid = lesson['id']
        for idx, diag in enumerate(lesson['diagnostics']):
            anchor = diag.get('semantic_anchor')
            assert anchor and str(anchor).strip(), (
                f"Lesson {lid} diagnostic #{idx+1} is missing mandatory 'semantic_anchor' for independent key verification"
            )
            correct = str(diag['correct'])
            distractor = str(diag['distractor'])
            assert anchor in correct, (
                f"KEY ERROR on {lid} step {idx+1}: semantic_anchor {anchor!r} NOT found in correct={correct!r}"
            )
            assert anchor not in distractor, (
                f"AMBIGUOUS ANCHOR on {lid} step {idx+1}: semantic_anchor {anchor!r} also appears in distractor={distractor!r}"
            )
            # Anti-spoiler check on hint
            hint = str(diag['hint'])
            assert correct.strip() not in hint, (
                f"HINT SPOILER on {lid} step {idx+1}: hint leaks exact correct answer!"
            )
            total_checked += 1
    return total_checked

def run_computational_assertions(spec: dict) -> int:
    """Runs independent deterministic Python assertions defined in spec['verification_checks']."""
    checks = spec.get('verification_checks', [])
    safe_env = {'math': math, 'abs': abs, 'round': round, 'min': min, 'max': max, 'sum': sum, 'len': len, 'range': range, 'all': all, 'any': any}
    for idx, expr in enumerate(checks):
        result = eval(expr, {'__builtins__': {}}, safe_env)
        assert result is True, f"Independent computation check #{idx+1} FAILED: {expr}"
    return len(checks)

def run_reversed_key_negative_control(spec: dict) -> None:
    """Swaps correct <-> distractor on a deep copy and asserts verify_spec MUST reject it."""
    tampered = copy.deepcopy(spec)
    d0 = tampered['lessons'][0]['diagnostics'][0]
    d0['correct'], d0['distractor'] = d0['distractor'], d0['correct']
    caught = False
    try:
        verify_spec(tampered)
    except AssertionError:
        caught = True
    assert caught, "CRITICAL NEGATIVE-CONTROL FAILURE: swapped answer key was NOT caught!"

def main():
    ap = argparse.ArgumentParser(description='Verify textbook answer keys semantically and computationally.')
    ap.add_argument('spec', type=Path, help='Path to course spec JSON')
    ap.add_argument('--reviewed-checks',action='store_true',help='Only for trusted custom Python expressions manually reviewed by the user')
    args = ap.parse_args()
    if not __debug__: raise SystemExit('Run without Python optimisation')
    spec = json.loads(args.spec.read_text(encoding='utf8'))
    n_keys = verify_spec(spec)
    if not args.reviewed_checks and any(x not in ['abs((-100 + 140/1.10) - 27.27272727) < 1e-4', 'abs((-200 + 260/1.10) - 36.36363636) < 1e-4', 'abs((-100 + 140/1.20) - (-200 + 260/1.20)) < 1e-9', '(-100 + 140/1.25) > (-200 + 260/1.25)', 'len([10, 20, 30]) == 3', '(lambda a, b: (a + 5, b))(10, 10) == (15, 10)', 'sum([10, 25, 30]) == 65', '7 // 2 == 3 and 3 // 2 == 1', '5 + (-3) == 2 and 2 < 4', 'min(4, 5 + (-3)) == 2'] for x in spec.get('verification_checks', [])):
        raise SystemExit('Custom Python checks require manual review before --reviewed-checks. No checks executed.')
    n_comp = run_computational_assertions(spec)
    run_reversed_key_negative_control(spec)
    print(f"PASS {args.spec.name}: {n_keys} semantic anchors verified | {n_comp} independent computations verified | reversed-key negative control CAUGHT.")

if __name__ == '__main__':
    main()
