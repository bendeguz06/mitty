from lib import *
P = lambda z: f"(({z} + a ^ 2) * ({z} + b ^ 2) * (1 + g ^ 2 * {z}) + q ^ 2 + 2 * a * b * q)"
V = ["r", "rp", "a", "b", "q", "g"]
lhs = f"rp ^ 2 * {P('r ^ 2')} - r ^ 2 * {P('rp ^ 2')}"
rhs = "(r ^ 2 - rp ^ 2) * (g ^ 2 * r ^ 2 * rp ^ 2 * (r ^ 2 + rp ^ 2 + a ^ 2 + b ^ 2) + r ^ 2 * rp ^ 2 - (a * b + q) ^ 2)"
check_identity(lhs, rhs, V)
save("delta-factor", ["intro r rp a b q g"] + ident(lhs, rhs, V))
