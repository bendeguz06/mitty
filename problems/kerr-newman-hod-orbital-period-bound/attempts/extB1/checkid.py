"""Exact random-rational check of the identities used in gen.py (stdlib only)."""
import random, sys, os
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reflect as R
from gen import PP
def ev(e, env):
    k = e[0]
    if k == 'num': return F(e[1])
    if k == 'var': return env[e[1]]
    if k == 'neg': return -ev(e[1], env)
    if k == '^': return ev(e[1], env) ** e[2]
    a, b = ev(e[1], env), ev(e[2], env)
    return a + b if k == '+' else a - b if k == '-' else a * b
def chk(l, r, vs):
    for _ in range(20):
        env = {v: F(random.randint(-50, 50), random.randint(1, 9)) for v in vs}
        assert ev(R.parse(l), env) == ev(R.parse(r), env), (l, r)
W = "r^2*(T + 2*p*a) - (2*M*r - Q^2)*(T - 2*p*a)"
v = ["M", "a", "Q", "Q2", "r", "T", "p", "s"]
chk(PP("r", "0"), "-(p^2*4*(r^4 + a^2*r^2 + a^2*(M^2-Q^2) + a^2*M*(r-M) + a^2*M*r))", v)
chk("4*p^2*(Q^2*(10*M-a)^2 + M^2*(60*(M+a)^2 + 75*(M^2-a^2) + 80*M^2 + 4*M^2))",
    "(3 * M) ^ 2 * ((20 * p * M) ^ 2 - 4 * p ^ 2 * ((3 * M) ^ 2 + a ^ 2)) - (2 * M * (3 * M) - Q ^ 2) * ((20 * p * M) - 2 * p * a) ^ 2", v)
chk("r^2 - 2*M*r + a^2 + Q^2", "(r - (M + s)) * (r - M + s) + (s^2 - (M^2 - a^2 - Q^2))", v)
chk(PP("r", "T") + " + (Q2^2 - Q^2)*(T - 2*p*a)^2", PP("r", "T", Q="Q2"), v)
chk(PP("r", "T"), f"(T - 2*p*a)*({W}) - p^2*4*r^4", v)
chk("M", "3*M - (M+M)", v)
print("all identities ok")
