"""Independent numerical check of conjecture-lab item 2 (one-site step and A,B,C iteration), n=3.
numpy only. Usage: python3 item2_step_check.py [d] [trials] [seed]
For each random instance and t, runs the site-by-site procedure:
  det(tI+H_k) >= det(C_al) * det(I+K_E')        (whitening + item 1)   [checked]
  det(I+K_E') >= min_{rank-1 u} det(I+M(u))     (extreme point step)   [checked]
  det(C_al)*det(I+M(u*)) == det(tI+H_{k+1})     (factorisation)        [checked]
and finally H_3 == H0.
"""
import numpy as np, itertools, sys
rng = None
n = 3

def rand_unit(dim):
    v = rng.normal(size=dim) + 1j*rng.normal(size=dim); return v/np.linalg.norm(v)

def embed(op_I, I, Q, d):
    """op_I on sites I (sorted tuple), Q on others; return full d^n operator."""
    Ic = [s for s in range(n) if s not in I]
    full = op_I
    for _ in Ic: full = np.kron(full, Q)
    order = list(I) + Ic           # current tensor order
    T = full.reshape([d]*(2*n))
    perm = [order.index(s) for s in range(n)]
    T = T.transpose(perm + [n+p for p in perm])
    return T.reshape(d**n, d**n)

def build_H(states, mu, Q, d):
    H = np.zeros((d**n, d**n), complex)
    for I, psi in states.items():
        op = np.outer(psi, psi.conj()) if len(I) else np.ones((1,1))
        H += mu[I]*embed(op, I, Q, d)
    return H

def ldet(M):
    s, v = np.linalg.slogdet(M); assert s.real > 0; return v

def other_embed(op_R, R, rest_sites, Q, d):
    """op on sites R (subset of rest_sites), Q on the remaining rest sites, as operator on rest_sites (ordered)."""
    m = len(rest_sites); Rc = [s for s in rest_sites if s not in R]
    full = op_R
    for _ in Rc: full = np.kron(full, Q)
    order = list(R) + Rc
    T = full.reshape([d]*(2*m)); perm = [order.index(s) for s in rest_sites]
    return T.transpose(perm + [m+p for p in perm]).reshape(d**m, d**m)

def split_site(psi, I, s, d):
    """psi on sites I; return matrix Phi[a, :] = component with site s = a, rest ordered as I minus s."""
    k = I.index(s); T = psi.reshape([d]*len(I))
    T = np.moveaxis(T, k, 0); return T.reshape(d, -1)

def herm_sqrt_inv(D):
    w, V = np.linalg.eigh(D); return (V/np.sqrt(w)) @ V.conj().T

def step(states, mu, Q, d, t, s, processed, e0, restarts=12):
    rest = [x for x in range(n) if x != s]
    qs = np.sort(np.linalg.eigvalsh(Q))[::-1]; qmax = qs[0]
    Bm = np.zeros((d**2, d**2), complex); prods = []; ents = []
    for I, psi in states.items():
        if s not in I:
            op = np.outer(psi, psi.conj()) if len(I) else np.ones((1,1))
            Bm += mu[I]*other_embed(op, I, rest, Q, d)
        else:
            R = tuple(x for x in I if x != s)
            Phi = split_site(psi, I, s, d)
            sv = np.linalg.svd(Phi, compute_uv=False)
            if len(R) == 0 or sv[1] < 1e-12:
                prods.append((I, R, Phi))
            else:
                ents.append((I, R, Phi))
    Bi_sum = np.zeros_like(Bm); new = {}
    for I, R, Phi in prods:
        if len(R) == 0:
            Bi_sum += mu[I]*other_embed(np.ones((1,1)), R, rest, Q, d)
            new[I] = e0.copy(); continue
        U, sv, Vh = np.linalg.svd(Phi); beta = Vh[0]*sv[0]  # Phi ~ a beta^T
        beta = beta/np.linalg.norm(beta)
        Bi_sum += mu[I]*other_embed(np.outer(beta, beta.conj()), R, rest, Q, d)
        # aligned: e0 at site s, beta on R
        T = np.einsum('a,b->ab', e0, beta).reshape([d]*len(I))
        # current order is (s, R...) ; reorder to sorted I
        order = [s]+list(R); perm=[order.index(x) for x in I]
        new[I] = T.transpose(perm).reshape(-1)
    Id = np.eye(d**2)
    D = t*Id + qmax*Bm + Bi_sum
    # det C_aligned
    ld_Cal = sum(ldet(t*Id + q*Bm) for q in qs[1:]) + ldet(D)
    Dmh = herm_sqrt_inv(D)
    # entangled whitened K_E' and its logdet
    full = lambda op, R: other_embed(op, R, rest, Q, d)
    KE = np.zeros((d**n, d**n), complex)
    for I, R, Phi in ents:
        psi = states[I]
        op = np.outer(psi, psi.conj())
        # operator on s (x) rest, order (s, rest)
        KE += mu[I]*embed_site_first(op, I, s, rest, Q, d)
    W = np.kron(np.eye(d), Dmh)
    ld_KE = ldet(np.eye(d**n) + W@KE@W)
    # check whitening + item 1 bound on full current H (in order (s, rest))
    Hs = sum(mu[I]*embed_site_first(np.outer(p, p.conj()) if len(I) else np.ones((1,1)), I, s, rest, Q, d) for I, p in states.items())
    ld_H = ldet(t*np.eye(d**n) + Hs)
    # restricted subspaces for entangled branches: aligned e0 on processed sites in R
    bases = []
    for I, R, Phi in ents:
        facs = [e0[:, None] if x in processed else np.eye(d) for x in R]
        Bs = facs[0]
        for f in facs[1:]: Bs = np.kron(Bs, f)
        bases.append(Bs)
        # check the actual state lies in the restricted space
        P = Bs @ np.linalg.pinv(Bs)
        assert np.allclose(Phi @ P.T, Phi, atol=1e-9), "restriction violated"
    def Mval(us):
        M = np.zeros_like(Bm)
        for (I, R, Phi), u in zip(ents, us):
            M += mu[I]*full(np.outer(u, u.conj()), R)
        return ldet(Id + Dmh@M@Dmh)
    best = None; bestus = None
    for r in range(restarts if ents else 1):
        if r == 0 and ents:
            us = [Bs@np.linalg.svd(np.linalg.pinv(Bs)@Phi.T)[0][:,0] for (I,R,Phi),Bs in zip(ents,bases)]
            cs = [np.linalg.pinv(Bs)@u for u,Bs in zip(us,bases)]
        else:
            cs = [rand_unit(Bs.shape[1]) for Bs in bases]
        cs = [c/np.linalg.norm(c) for c in cs]
        val = Mval([Bs@c for Bs,c in zip(bases,cs)]); step_sz = 0.3
        for it in range(400):
            improved = False
            for j in range(len(cs)):
                trial = cs[j] + step_sz*(rng.normal(size=cs[j].shape)+1j*rng.normal(size=cs[j].shape))
                trial /= np.linalg.norm(trial)
                c2 = cs[:j]+[trial]+cs[j+1:]
                v2 = Mval([Bs@c for Bs,c in zip(bases,c2)])
                if v2 < val: cs, val, improved = c2, v2, True
            if not improved: step_sz *= 0.97
        if best is None or val < best: best, bestus = val, [Bs@c for Bs,c in zip(bases,cs)]
    if not ents: best, bestus = 0.0, []
    for (I, R, Phi), u in zip(ents, bestus):
        T = np.einsum('a,b->ab', e0, u).reshape([d]*len(I))
        order=[s]+list(R); perm=[order.index(x) for x in I]
        new[I] = T.transpose(perm).reshape(-1)
    for I, p in states.items():
        if I not in new: new[I] = p
    return dict(ld_H=ld_H, ld_Cal=ld_Cal, ld_KE=ld_KE, ld_min=best, new=new, m=len(ents))

def embed_site_first(op_I, I, s, rest, Q, d):
    F = embed(op_I, I, Q, d)  # site order 0..n-1
    order = [s]+rest
    T = F.reshape([d]*(2*n)); T = T.transpose(order+[n+o for o in order])
    return T.reshape(d**n, d**n)

def main():
    global rng
    d = int(sys.argv[1]) if len(sys.argv)>1 else 2
    trials = int(sys.argv[2]) if len(sys.argv)>2 else 20
    rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 1)
    worst = {'whiten':np.inf,'extreme':np.inf,'factor':0.0,'final':0.0,'global':np.inf}
    for tr in range(trials):
        q = np.sort(rng.dirichlet(np.ones(d)))[::-1]
        if tr % 4 == 0: q = np.ones(d)/d
        Q = np.diag(q).astype(complex); e0 = np.zeros(d, complex); e0[0] = 1
        subsets = [tuple(c) for k in range(n+1) for c in itertools.combinations(range(n), k)]
        mu = dict(zip(subsets, rng.dirichlet(np.ones(len(subsets))*0.7)))
        states = {I: (rand_unit(d**len(I)) if len(I) else np.ones(1, complex)) for I in subsets}
        H = build_H(states, mu, Q, d)
        H0 = build_H({I: (np.kron.reduce if False else None) for I in []}, mu, Q, d) if False else None
        st0 = {}
        for I in subsets:
            v = np.ones(1, complex)
            for _ in I: v = np.kron(v, e0)
            st0[I] = v
        H0 = build_H(st0, mu, Q, d)
        for t in [1e-3, 1e-2, 0.1, 1.0]:
            cur = states; processed = []; lds = [ldet(t*np.eye(d**n)+H)]
            for s in range(n):
                r = step(cur, mu, Q, d, t, s, processed, e0)
                worst['whiten'] = min(worst['whiten'], r['ld_H'] - (r['ld_Cal'] + r['ld_KE']))
                worst['extreme'] = min(worst['extreme'], r['ld_KE'] - r['ld_min']) if r['m'] else worst['extreme']
                cur = r['new']; processed.append(s)
                Hn = build_H(cur, mu, Q, d)
                worst['factor'] = max(worst['factor'], abs(r['ld_Cal'] + r['ld_min'] - ldet(t*np.eye(d**n)+Hn)))
                lds.append(ldet(t*np.eye(d**n)+Hn))
            worst['final'] = max(worst['final'], np.abs(build_H(cur, mu, Q, d) - H0).max())
            worst['global'] = min(worst['global'], lds[0] - ldet(t*np.eye(d**n)+H0))
    print('d=%d trials=%d' % (d, trials))
    for k, v in worst.items(): print(' ', k, v)

main()
