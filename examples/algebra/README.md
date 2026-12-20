# Three model-free checks from the physics queue (demos)

These files are hand-prepared demos of the local engine, not research results. A default hunt ranks their problems like any other; pass `--prefer-prepared` to rank them first.

These working notes use the statements transcribed in [the discovery records](../../discovery/arxiv_physics_gr.json). They are **unverified**. The checks establish polynomial steps under the stated assumptions. Before claiming a result, compare the formulas to the original papers and complete the literature and proof reviews.

Run from the checkout root with SymPy installed.

```sh
mitty resume kerr-de-sitter-entropy-specific-heat-y4
mitty resume emd-black-hole-entropy-bound-z3
mitty resume kerr-lyapunov-surface-gravity-overall-bound
```

Each report appears in `.mitty/local/SLUG/report.md`. For an independent rerun of the calculation without the cache, use `python3 -m mitty.algebra < .mitty/local/SLUG/goals.json`.

## Kerr–de Sitter entropy

The [encoded calculation](kerr-de-sitter-entropy-specific-heat-y4.json) uses $s=x^2$ and $t=y^2$ in the closed unit square. Write

$$
A=3s(1-t)+t+3,\qquad B=2(st(1-t)+t+3).
$$

Let $P$ be the coefficient of $\sqrt A$ in the recorded bracket $Y_4$. Since $B-A=3(1-s)+t+5st-2st^2\ge0$ and $A\ge3$, we have

$$
Y_4/\sqrt A=2(t+3)A\sqrt{AB}+P\ge H=2(t+3)A^2+P.
$$

The engine expands $H$ in the basis $s^i(1-s)^{3-i}t^j(1-t)^{5-j}$. The rows are indexed by $i$ and the columns by $j$. These coefficients include the binomial factors.

| $i$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 81 | 513 | 1296 | 1632 | 1024 | 256 |
| 1 | 189 | 1494 | 4182 | 5408 | 3296 | 768 |
| 2 | 108 | 1476 | 4632 | 6016 | 3520 | 768 |
| 3 | 0 | 504 | 1752 | 2240 | 1248 | 256 |

Every term is nonnegative. At least one positive-coefficient term survives except at $(1,0)$, where $H=0$ and $B=A$. This gives strict positivity on the stated open range of $y$.

## EMD entropy

In the [second calculation](emd-black-hole-entropy-bound-z3.json), put $b=\beta>0$, $d=1-N/4\in(0,1/4)$ and $u=b/(1+b)$. The normalized expression is

$$
Z_3/(1+b)^{1-d}=(b-2+4d)u^{1-d}+2b+4d.
$$

When $b-2+4d\ge0$ this is positive. Otherwise weighted AM–GM gives $u^{1-d}\le d+(1-d)u=(b+d)/(1+b)$. The coefficient is negative, so substitution yields a lower bound. After multiplying by $1+b$, the bound is $3b^2+9bd+2d+4d^2>0$. The two checks reproduce the expansion and its sign.

## Kerr external photon ring

The [third calculation](kerr-lyapunov-surface-gravity-overall-bound.json) **depends on the plus sign** in the transcribed definition of $\kappa_+$. Verify that sign before interpreting the result. Assume $m>0$, $0\le a\le m$ and the external branch. Put $x=r_0/m=3+t$ with $t\ge0$ and $s=\sqrt{1-(a/m)^2}$. The quoted definition gives $\kappa_+=1/(2m(1+s))$.

The lower inequality reduces to $3(x-1)^2-4x=3t^2+8t\ge0$. Taking nonnegative square roots, the upper inequality reduces to

$$
2x(x+3)-9(x-1)(1+s)=2t^2+9(t+2)(1-s)\ge0.
$$

The engine uses $u=1-s\ge0$. Equality in the upper bound requires $t=0$ and $s=1$.
