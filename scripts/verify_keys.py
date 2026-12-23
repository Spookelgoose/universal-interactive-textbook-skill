#!/usr/bin/env python3
"""
verify_keys.py — Independent Semantic & Computational Answer-Key Verifier
with Mandatory Reversed-Key Negative Control (prevents Build 96 reversed-key regression).

Usage:
    python -X utf8 scripts/verify_keys.py path/to/spec.json
"""
from __future__ import annotations
import argparse, ast, copy, json, math, operator
from pathlib import Path

_MATH_SENTINEL = object()

SAFE_CONSTANTS = {
    'True': True,
    'False': False,
    'pi': math.pi,
    'e': math.e,
    'tau': math.tau,
    'inf': math.inf,
    'nan': math.nan,
}

SAFE_MATH_CONSTANTS = {
    'pi': math.pi,
    'e': math.e,
    'tau': math.tau,
    'inf': math.inf,
    'nan': math.nan,
}


def _safe_pow(a, b):
    if isinstance(b, (int, float)) and abs(b) > 1000:
        raise ValueError(f"Exponent {b!r} exceeds safe bound 1000")
    return a ** b


def _safe_factorial(n):
    if not isinstance(n, int) or isinstance(n, bool) or n < 0 or n > 170:
        raise ValueError(f"factorial argument {n!r} out of safe range 0..170")
    return math.factorial(n)


SAFE_BUILTINS = {
    'abs': abs,
    'round': round,
    'min': min,
    'max': max,
    'sum': sum,
    'len': len,
    'all': all,
    'any': any,
    'int': int,
    'float': float,
    'pow': _safe_pow,
}

SAFE_MATH_FUNCS = {
    'sqrt': math.sqrt,
    'log': math.log,
    'log2': math.log2,
    'log10': math.log10,
    'exp': math.exp,
    'sin': math.sin,
    'cos': math.cos,
    'tan': math.tan,
    'asin': math.asin,
    'acos': math.acos,
    'atan': math.atan,
    'atan2': math.atan2,
    'floor': math.floor,
    'ceil': math.ceil,
    'fabs': math.fabs,
    'factorial': _safe_factorial,
    'comb': math.comb,
    'perm': math.perm,
    'gcd': math.gcd,
    'lcm': math.lcm,
    'isclose': math.isclose,
    'hypot': math.hypot,
    'pow': _safe_pow,
    'degrees': math.degrees,
    'radians': math.radians,
}

_BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: _safe_pow,
}

_UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
    ast.Not: operator.not_,
}

_CMP_OPS = {
    ast.Eq: operator.eq,
    ast.NotEq: operator.ne,
    ast.Lt: operator.lt,
    ast.LtE: operator.le,
    ast.Gt: operator.gt,
    ast.GtE: operator.ge,
}


def _eval_node(node: ast.AST):
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float, bool, complex)):
            return node.value
        raise ValueError(f"Disallowed literal type in verification check: {type(node.value).__name__}")
    if isinstance(node, ast.List):
        return [_eval_node(el) for el in node.elts]
    if isinstance(node, ast.Tuple):
        return tuple(_eval_node(el) for el in node.elts)
    if isinstance(node, ast.UnaryOp):
        op_fn = _UNARY_OPS.get(type(node.op))
        if op_fn is None:
            raise ValueError(f"Disallowed unary operator: {type(node.op).__name__}")
        return op_fn(_eval_node(node.operand))
    if isinstance(node, ast.BinOp):
        op_fn = _BIN_OPS.get(type(node.op))
        if op_fn is None:
            raise ValueError(f"Disallowed binary operator: {type(node.op).__name__}")
        return op_fn(_eval_node(node.left), _eval_node(node.right))
    if isinstance(node, ast.BoolOp):
        if isinstance(node.op, ast.And):
            val = True
            for v in node.values:
                val = _eval_node(v)
                if not val:
                    return val
            return val
        if isinstance(node.op, ast.Or):
            val = False
            for v in node.values:
                val = _eval_node(v)
                if val:
                    return val
            return val
        raise ValueError(f"Disallowed boolean operator: {type(node.op).__name__}")
    if isinstance(node, ast.Compare):
        left = _eval_node(node.left)
        for op, comp in zip(node.ops, node.comparators):
            op_fn = _CMP_OPS.get(type(op))
            if op_fn is None:
                raise ValueError(f"Disallowed comparison operator: {type(op).__name__}")
            right = _eval_node(comp)
            if not op_fn(left, right):
                return False
            left = right
        return True
    if isinstance(node, ast.IfExp):
        return _eval_node(node.body) if _eval_node(node.test) else _eval_node(node.orelse)
    if isinstance(node, ast.Name):
        if node.id == 'math':
            return _MATH_SENTINEL
        if node.id in SAFE_CONSTANTS:
            return SAFE_CONSTANTS[node.id]
        if node.id in SAFE_BUILTINS:
            return SAFE_BUILTINS[node.id]
        raise ValueError(f"Disallowed name in verification check: {node.id!r}")
    if isinstance(node, ast.Attribute):
        owner = _eval_node(node.value)
        if owner is not _MATH_SENTINEL:
            raise ValueError("Attribute access is only allowed on whitelisted 'math' module")
        if node.attr in SAFE_MATH_CONSTANTS:
            return SAFE_MATH_CONSTANTS[node.attr]
        if node.attr in SAFE_MATH_FUNCS:
            return SAFE_MATH_FUNCS[node.attr]
        raise ValueError(f"Disallowed math attribute: {node.attr!r}")
    if isinstance(node, ast.Call):
        fn = _eval_node(node.func)
        if not callable(fn):
            raise ValueError("Attempted to call non-callable object in verification check")
        args = [_eval_node(a) for a in node.args]
        kwargs = {}
        for kw in node.keywords:
            if kw.arg is None:
                raise ValueError("Star-kwargs unpacking is disallowed in verification checks")
            if kw.arg not in ('rel_tol', 'abs_tol', 'ndigits'):
                raise ValueError(f"Disallowed keyword argument: {kw.arg!r}")
            kwargs[kw.arg] = _eval_node(kw.value)
        return fn(*args, **kwargs)
    raise ValueError(f"Disallowed AST node in verification check: {type(node).__name__}")


def safe_eval_expr(expr: str):
    """Pure-AST safe expression evaluator with ZERO eval()/exec()."""
    if not isinstance(expr, str) or not expr.strip():
        raise ValueError("Verification expression must be a non-empty string")
    tree = ast.parse(expr, mode='eval')
    return _eval_node(tree)


def verify_spec(spec: dict) -> int:
    total_checked = 0
    for lesson in spec['lessons']:
        lid = lesson['id']
        for idx, diag in enumerate(lesson['diagnostics']):
            anchor = diag.get('semantic_anchor')
            assert isinstance(anchor, str) and len(anchor.strip()) >= 3, (
                f"Lesson {lid} diagnostic #{idx+1} 'semantic_anchor' must have at least 3 non-whitespace characters"
            )
            correct = str(diag['correct'])
            distractor = str(diag['distractor'])
            assert anchor in correct, (
                f"KEY ERROR on {lid} step {idx+1}: semantic_anchor {anchor!r} NOT found in correct={correct!r}"
            )
            assert anchor not in distractor, (
                f"AMBIGUOUS ANCHOR on {lid} step {idx+1}: semantic_anchor {anchor!r} also appears in distractor={distractor!r}"
            )
            # Case-insensitive anti-spoiler check on hint
            hint = str(diag['hint'])
            assert correct.strip().lower() not in hint.lower(), (
                f"HINT SPOILER on {lid} step {idx+1}: hint leaks exact correct answer!"
            )
            total_checked += 1
    return total_checked


def run_computational_assertions(spec: dict) -> int:
    """Runs independent deterministic pure-AST assertions defined in spec['verification_checks']."""
    checks = spec.get('verification_checks', [])
    for idx, expr in enumerate(checks):
        result = safe_eval_expr(expr)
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


DEFAULT_TRUSTED_CHECKS = {
    'abs((-100 + 140/1.10) - 27.27272727) < 1e-4',
    'abs((-200 + 260/1.10) - 36.36363636) < 1e-4',
    'abs((-100 + 140/1.20) - (-200 + 260/1.20)) < 1e-9',
    '(-100 + 140/1.25) > (-200 + 260/1.25)',
    'len([10, 20, 30]) == 3',
    'sum([10, 25, 30]) == 65',
    '7 // 2 == 3 and 3 // 2 == 1',
    '5 + (-3) == 2 and 2 < 4',
    'min(4, 5 + (-3)) == 2',
}


def main():
    ap = argparse.ArgumentParser(description='Verify textbook answer keys semantically and computationally.')
    ap.add_argument('spec', type=Path, help='Path to course spec JSON')
    ap.add_argument('--reviewed-checks', action='store_true', help='Only for trusted custom expressions manually reviewed by the user')
    args = ap.parse_args()
    if not __debug__:
        raise SystemExit('Run without Python optimisation')
    spec = json.loads(args.spec.read_text(encoding='utf8'))
    n_keys = verify_spec(spec)
    if not args.reviewed_checks and any(x not in DEFAULT_TRUSTED_CHECKS for x in spec.get('verification_checks', [])):
        raise SystemExit('Custom verification checks require manual review before --reviewed-checks. No checks executed.')
    n_comp = run_computational_assertions(spec)
    run_reversed_key_negative_control(spec)
    print(f"PASS {args.spec.name}: {n_keys} semantic anchors verified | {n_comp} independent computations verified | reversed-key negative control CAUGHT.")

if __name__ == '__main__':
    main()
