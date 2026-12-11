"""Check integer polynomial identities exactly, without running generated code."""
import ast
import json
import sys
from collections import Counter
from pathlib import Path


def polynomial(text):
    if not isinstance(text, str) or not 0 < len(text) <= 1200:
        raise ValueError("Expected a polynomial of at most 1200 characters")
    tree = ast.parse(text.strip(), mode="eval")
    if sum(1 for _ in ast.walk(tree)) > 400:
        raise ValueError("Polynomial too complex")
    work = 0

    def multiply(a, b):
        nonlocal work
        work += len(a) * len(b)
        if work > 50000:
            raise ValueError("Expansion exceeds work limit")
        product = Counter()
        for x, m in a.items():
            for y, n in b.items():
                if len(x) + len(y) > 64 or m.bit_length() + n.bit_length() > 2048:
                    raise ValueError("Degree or coefficient too large")
                product[tuple(sorted(x+y))] += m*n
        return product

    def expand(node):
        if isinstance(node, ast.Constant) and type(node.value) is int and node.value.bit_length() <= 128:
            return Counter({(): node.value})
        if isinstance(node, ast.Name):
            return Counter({(node.id,): 1})
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return multiply(Counter({(): -1}), expand(node.operand))
        if isinstance(node, ast.BinOp):
            left = expand(node.left)
            if isinstance(node.op, ast.Pow) and isinstance(node.right, ast.Constant):
                n = node.right.value
                if type(n) is int and 0 <= n <= 16:
                    result = Counter({(): 1})
                    for _ in range(n):
                        result = multiply(result, left)
                    return result
            if isinstance(node.op, ast.Mult):
                return multiply(left, expand(node.right))
            if isinstance(node.op, (ast.Add, ast.Sub)):
                op = left.update if isinstance(node.op, ast.Add) else left.subtract
                op(expand(node.right))
                return left
        raise ValueError("Use integers, variables, +, -, *, and ** with exponents 0 to 16")

    return expand(tree.body)


def check(identities):
    results = {}
    for equation in identities:
        try:
            left, right = equation.split("=")
            results[equation] = "identity" if polynomial(left) == polynomial(right) else "mismatch"
        except (ValueError, SyntaxError, RecursionError) as exc:
            results[equation] = f"unsupported: {exc}"
    return results


if __name__ == "__main__":
    expected = json.loads(Path(sys.argv[1]).read_text())
    actual = check(expected)
    print(json.dumps(actual, indent=2))
    sys.exit(actual != expected or any(value != "identity" for value in actual.values()))
