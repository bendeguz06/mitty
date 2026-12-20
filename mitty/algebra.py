"""Bounded exact experiments on explicitly encoded polynomial claims.

Read one JSON list on stdin. Only the small integer polynomial grammar in
identities.py accepts expressions. Never pass input strings to SymPy parsers.
"""
import itertools
import json
import math
import re
import sys

from .identities import polynomial


def expression(text):
    import sympy as sp
    terms = polynomial(text)
    if len(terms) > 1500:
        raise ValueError("Too many expanded monomials")
    return sum((sp.Integer(c) * sp.prod(sp.Symbol(x) for x in names)
                for names, c in terms.items()), sp.Integer(0))


def bernstein(poly):
    """Coefficients in the unnormalized product basis x^i (1-x)^(d-i)."""
    degrees = poly.degree_list()
    if math.prod(d+1 for d in degrees) * len(poly.terms()) > 250000:
        return None
    coeffs = {}
    for powers, c in poly.terms():
        for idx in itertools.product(*(range(k, d+1) for k, d in zip(powers, degrees))):
            weight = math.prod(math.comb(d-k, i-k) for i, k, d in zip(idx, powers, degrees))
            coeffs[idx] = coeffs.get(idx, 0) + c*weight
    if any(c < 0 for c in coeffs.values()):
        return None
    return {"method": "unit-box Bernstein", "degree": list(degrees),
            "coefficients": [[*i, int(c) if c.is_Integer else str(c)] for i, c in sorted(coeffs.items()) if c],
            "basis": "product of x_j**i_j * (1-x_j)**(degree_j-i_j); omitted coefficients are zero"}


def certificate(poly, domain):
    import sympy as sp
    if poly.is_zero:
        return {"method": "zero polynomial"}
    terms = poly.terms()
    if all(c > 0 and (domain != "real" or all(p % 2 == 0 for p in powers))
           for powers, c in terms):
        return {"method": "nonnegative monomials"}
    if domain == "unit":
        result = bernstein(poly)
        if result:
            return result
    if domain != "real":
        positive = [(m, c) for m, c in terms if c > 0]
        negative = [(m, c) for m, c in terms if c < 0]
        if len(negative) == 1 and positive:
            powers, c = negative[0]
            weight = sum(v for _, v in positive)
            if weight >= -c and all(sum(v*m[i] for m, v in positive) == weight*k
                                    for i, k in enumerate(powers)):
                return {"method": "weighted AM-GM", "weights": [str(v/weight) for _, v in positive],
                        "positive_powers": [list(m) for m, _ in positive]}
    if poly.total_degree() <= 12 and len(terms) <= 100:
        coeff, factors = sp.factor_list(poly.as_expr())
        if coeff > 0 and all(n % 2 == 0 or (domain != "real" and
                all(c > 0 for c in sp.Poly(f, *poly.gens).coeffs())) for f, n in factors):
            return {"method": "nonnegative factors", "factorization": str(sp.factor(poly.as_expr()))}
    # Exact completion of squares with constant positive pivots.
    residual = poly.as_expr()
    squares = []
    for x in poly.gens:
        p = sp.Poly(residual, x)
        if p.degree() == 2 and p.nth(2).is_number and p.nth(2) > 0:
            a, b = p.nth(2), p.nth(1)
            squares.append([str(a), str(x+b/(2*a))])
            residual = sp.expand(p.nth(0) - b*b/(4*a))
    if squares and all(c >= 0 and (domain != "real" or all(i % 2 == 0 for i in m))
                       for m, c in sp.Poly(residual, *poly.gens).terms()):
        return {"method": "weighted sum of squares", "squares": squares, "remainder": str(residual)}
    return None


def analyze(goal):
    import sympy as sp
    if not isinstance(goal, dict) or not set(goal) <= {
        "name", "lhs", "rhs", "relation", "domain", "denominator", "equalities", "scale", "derivative"
    }:
        raise ValueError("Unknown algebra field")
    domain, relation = goal.get("domain", "real"), goal.get("relation", ">=")
    if domain not in ("real", "unit", "nonnegative") or relation not in ("=", ">="):
        raise ValueError("Expected real, unit or nonnegative and = or >=")
    left = expression(goal["lhs"])
    if "derivative" in goal:
        if not re.fullmatch(r"[a-zA-Z_]\w*", goal["derivative"]):
            raise ValueError("Invalid differentiation variable")
        left = sp.diff(left, sp.Symbol(goal["derivative"]))
    numerator = left - expression(goal.get("rhs", "0"))
    den = expression(goal.get("denominator", "1"))
    constraints = [expression(s) for s in goal.get("equalities", [])]
    variables = sorted(set().union(*(v.free_symbols for v in [numerator, den, *constraints])), key=str)
    if len(variables) > 6 or len(constraints) > 5 or den == 0:
        raise ValueError("At most six variables and five constraints, nonzero denominator required")
    gens = variables or [sp.Dummy()]
    report = {"goal": goal, "variables": list(map(str, variables)), "domain": domain,
              "result": "unresolved"}
    if "scale" in goal:
        scale = sp.Symbol(goal["scale"])
        if scale not in variables or domain == "unit" or constraints or den != 1:
            raise ValueError("Scaling needs a free variable and an unconstrained homogeneous polynomial")
        degrees = {sum(m) for m,c in sp.Poly(numerator, *gens).terms() if c}
        if len(degrees) != 1:
            raise ValueError("Not homogeneous")
        report["normalization"] = {"degree": degrees.pop(), "requires": f"{scale}>0",
                                   "unit_scale": str(numerator.subs(scale, 1)),
                                   "ratios": [str(v/scale) for v in variables if v != scale]}
    if constraints:
        basis = sp.groebner(constraints, *gens, domain=sp.QQ)
        if basis.contains(sp.Integer(1)):
            report["result"] = "inconsistent equalities"
            return report
        numerator = basis.reduce(numerator)[1]
        report["basis"] = [str(v) for v in basis]
    # Cross-multiply by the square, so the sign is valid for either denominator sign.
    if den != 1:
        report["requires"] = f"{den} != 0"
    test = numerator if relation == "=" else numerator * den
    poly = sp.Poly(test, *gens)
    report["reduced"] = str(poly.as_expr())
    if poly.is_zero or relation == ">=":
        proof = certificate(poly, domain)
        if proof:
            report.update(result="certified reduction", certificate=proof)
            return report
    grid = [0, 1, sp.Rational(1,2), sp.Rational(1,3), sp.Rational(2,3)]
    if domain != "unit":
        grid += [2, 3]
    if domain == "real":
        grid += [-1, -2, -sp.Rational(1,2)]
    for point in itertools.islice(itertools.product(grid, repeat=len(variables)), 1024):
        at = dict(zip(variables, point))
        if any(c.subs(at) != 0 for c in constraints) or den.subs(at) == 0:
            continue
        value = numerator.subs(at)/den.subs(at)
        if value < 0 or (relation == "=" and value != 0):
            report.update(result="counterexample to encoded claim", point={str(k):str(v) for k,v in at.items()},
                          value=str(value))
            break
    return report


class MissingSymPy(RuntimeError):
    """The local algebra worker needs SymPy. Never cache this as evidence."""


def analyze_all(goals):
    if not isinstance(goals, list) or len(goals) > 16:
        raise ValueError("Supply up to 16 algebra goals")
    try:
        import sympy  # noqa: F401
    except ImportError as exc:
        raise MissingSymPy("SymPy is not installed for " + sys.executable + ". Run setup.sh or "
                           "pip install -r requirements.txt, then retry the local algebra.") from exc
    output = []
    for goal in goals:
        try:
            output.append(analyze(goal))
        except (ValueError, SyntaxError, RecursionError, TypeError, KeyError) as exc:
            output.append({"result": "unsupported", "reason": str(exc), "goal": goal})
    return output


if __name__ == "__main__":
    import resource
    resource.setrlimit(resource.RLIMIT_CPU, (12, 14))
    if sys.platform == "linux":
        resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
    try:
        print(json.dumps(analyze_all(json.load(sys.stdin))))
    except MissingSymPy as exc:
        print(exc, file=sys.stderr)
        sys.exit(3)
