#!/usr/bin/env python3
"""quant_gluing_checks.py -- numerical checks for
"Local Interference Tables That Do Not Glue" (quant_gluing.tex).

Requires numpy and scipy.  Run with no arguments (about a minute).

Conventions.  A network is a list of vertices, each with a complex list z_v, and a list of edges
(v, w, sl) meaning that the entries sl of the list at w are the labelled sublist b_e contributed by the
edge from v.  A realization has bits s_v, phases theta_v and multipliers lambda_e with
    exp(i theta_w) conj^{s_w}(b_e) = lambda_e exp(i theta_v) conj^{s_v}(z_v)      for every edge e.

Sections
  1  one configuration: realizability of a table of weights (Proposition 2) and its three failures
  2  free multipliers: the signed-graph criterion (Proposition 5) against exhaustive search; the square
  3  tied and known multipliers: the lattice criterion (Theorem 8) against numerical solution of the
     phase equations; the two tied squares; the integer kernel is a saturated lattice; reversal of
     every bit, which passes exactly when the prescribed phases sum to a multiple of pi on every
     vector of the lattice (the square with one prescribed multiplier i, Example 12, and every
     passing orientation of the random networks)
  4  one unitary step (Proposition 13): the row criterion against direct tests of unitarity; the
     discrete Fourier transform
"""
import itertools, math, sys
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(20261218)
TOL = 1e-9
ok_all = True
def check(name, cond):
    global ok_all
    ok_all = ok_all and bool(cond)
    print(('PASS  ' if cond else 'FAIL  ') + name)

# ------------------------------------------------------------------ section 1
def weights_of(z):
    m = len(z)
    return {frozenset(T): abs(sum(z[i] for i in T)) ** 2
            for r in range(m + 1) for T in itertools.combinations(range(m), r)}

def gram(w, m):
    G = np.zeros((m, m))
    for i in range(m):
        G[i, i] = w[frozenset([i])]
    for i in range(m):
        for j in range(i + 1, m):
            G[i, j] = G[j, i] = 0.5 * (w[frozenset([i, j])] - w[frozenset([i])] - w[frozenset([j])])
    return G

def table_conditions(w, m):
    """(grade-two additivity, positive semidefinite, rank at most two)"""
    G = gram(w, m)
    add = all(abs(w[T] - sum(G[i, j] for i in T for j in T)) < 1e-8 for T in w)
    ev = np.linalg.eigvalsh(G)
    psd = ev.min() > -1e-8
    rank2 = int((ev > 1e-8).sum()) <= 2
    return add, psd, rank2

def reconstruct(w, m):
    G = gram(w, m)
    ev, V = np.linalg.eigh(G)
    X = V[:, -2:] * np.sqrt(np.clip(ev[-2:], 0, None))
    return X[:, 0] + 1j * X[:, 1]

print('1. One configuration')
good = True
for trial in range(300):
    m = int(rng.integers(2, 6))
    z = rng.normal(size=m) + 1j * rng.normal(size=m)
    if trial % 5 == 0:
        z = rng.normal(size=m) * np.exp(1j * rng.uniform(0, 2 * np.pi))      # collinear lists
    w = weights_of(z)
    good &= all(table_conditions(w, m))
    zr = reconstruct(w, m)
    wr = weights_of(zr)
    good &= all(abs(w[T] - wr[T]) < 1e-7 for T in w)
check('300 random lists: the three conditions hold and a list rebuilt from the Gram matrix has the same weights', good)

w1 = {frozenset(T): v for T, v in [((), 0), ((0,), 1), ((1,), 1), ((2,), 1), ((0, 1), 4), ((0, 2), 4), ((1, 2), 4), ((0, 1, 2), 8)]}
check('singletons 1, pairs 4, triple 8: additivity fails, the other two hold', table_conditions(w1, 3) == (False, True, True))
w2 = {frozenset(T): v for T, v in [((), 0), ((0,), 1), ((1,), 1), ((0, 1), 6)]}
check('singletons 1, pair 6: positivity fails, the other two hold', table_conditions(w2, 2) == (True, False, True))
w3 = {frozenset(T): float(len(T)) for r in range(4) for T in itertools.combinations(range(3), r)}
check('w(T) = |T| on three routes: rank fails, the other two hold', table_conditions(w3, 3) == (True, True, False))
za, zb = np.array([1, 1, -1]), np.array([1, 1j, -1j])
wa, wb = weights_of(za), weights_of(zb)
check('(1,1,-1) and (1,i,-i): same whole-class and singleton weights, pair weights 4 and 2',
      abs(wa[frozenset([0, 1, 2])] - 1) < TOL and abs(wb[frozenset([0, 1, 2])] - 1) < TOL
      and all(abs(wa[frozenset([i])] - wb[frozenset([i])]) < TOL for i in range(3))
      and abs(wa[frozenset([0, 1])] - 4) < TOL and abs(wb[frozenset([0, 1])] - 2) < TOL)

# ------------------------------------------------------------------ helpers for networks
def real_rank(z):
    z = np.asarray(z, dtype=complex)
    if len(z) == 0 or np.abs(z).max() < 1e-12:
        return 0
    sv = np.linalg.svd(np.vstack([z.real, z.imag]), compute_uv=False)
    return int((sv > 1e-9 * sv[0]).sum())

def cj(z, s):
    return np.conj(z) if s else np.asarray(z, dtype=complex)

def ratio(b, z):
    """the complex number r with b = r z, or None if b is not proportional to z (z nonzero)"""
    k = int(np.argmax(np.abs(z)))
    r = b[k] / z[k]
    return r if np.abs(b - r * z).max() < 1e-8 * max(1.0, np.abs(b).max()) else None

class Net:
    def __init__(self, lists, edges):
        self.z = [np.asarray(x, dtype=complex) for x in lists]
        self.edges = edges                     # (v, w, slice)
        self.rank = [real_rank(x) for x in self.z]
    def b(self, e):
        v, w, sl = self.edges[e]
        return self.z[w][sl]

def edge_ok(net, e, s):
    v, w, sl = net.edges[e]
    zv, be = cj(net.z[v], s[v]), cj(net.b(e), s[w])
    if net.rank[v] == 0:
        return np.abs(be).max() < 1e-10
    return ratio(be, zv) is not None

def brute_free(net):
    """all bit assignments on the rank-two vertices under which every edge has a multiplier"""
    two = [v for v in range(len(net.z)) if net.rank[v] == 2]
    sols = []
    for bits in itertools.product((0, 1), repeat=len(two)):
        s = [0] * len(net.z)
        for v, bt in zip(two, bits): s[v] = bt
        if all(edge_ok(net, e, s) for e in range(len(net.edges))):
            sols.append(tuple(s))
    return sols

def criterion_free(net):
    """Proposition 5: edge tests and balance of the signed graph; returns (exists, number of components)"""
    n = len(net.z)
    sign_edges = []
    for e, (v, w, sl) in enumerate(net.edges):
        be, zv = net.b(e), net.z[v]
        if net.rank[v] == 0:
            if np.abs(be).max() > 1e-10: return False, None
        elif net.rank[v] == 1:
            if ratio(be, zv) is None: return False, None
        else:
            if np.abs(be).max() < 1e-10: continue
            if ratio(be, zv) is not None: sign_edges.append((v, w, 0))
            elif ratio(be, np.conj(zv)) is not None: sign_edges.append((v, w, 1))
            else: return False, None
    two = [v for v in range(n) if net.rank[v] == 2]
    colour, comps = {}, 0
    adj = {v: [] for v in two}
    for v, w, sg in sign_edges:
        adj[v].append((w, sg)); adj[w].append((v, sg))
    for v0 in two:
        if v0 in colour: continue
        comps += 1; colour[v0] = 0; stack = [v0]
        while stack:
            v = stack.pop()
            for w, sg in adj[v]:
                if w not in colour:
                    colour[w] = colour[v] ^ sg; stack.append(w)
                elif colour[w] != colour[v] ^ sg:
                    return False, None
    return True, comps

def random_network(max_layers=3, max_width=3, tie_prob=0.0):
    """a layered network with a true realization, then scrambled by local phases and conjugations"""
    L = int(rng.integers(2, max_layers + 1))
    layers, lists, edges, lam = [], [], [], []
    for l in range(L):
        width = int(rng.integers(1, max_width + 1))
        ids = []
        for _ in range(width):
            ids.append(len(lists)); lists.append(None)
        layers.append(ids)
    for v in layers[0]:
        n = int(rng.integers(1, 3))
        kind = rng.integers(0, 6)
        if kind == 0: lists[v] = np.zeros(n, dtype=complex)
        elif kind == 1: lists[v] = rng.normal(size=n) * np.exp(1j * rng.uniform(0, 2 * np.pi))
        else: lists[v] = rng.normal(size=n) + 1j * rng.normal(size=n)
    for l in range(1, L):
        for w in layers[l]:
            srcs = [v for v in layers[l - 1] if rng.random() < 0.7]
            if not srcs: srcs = [int(rng.choice(layers[l - 1]))]
            parts, pos = [], 0
            for v in srcs:
                m = complex(rng.normal(), rng.normal()) if rng.random() > 0.1 else 0.0
                parts.append(m * lists[v])
                edges.append((v, w, slice(pos, pos + len(lists[v])))); lam.append(m)
                pos += len(lists[v])
            lists[w] = np.concatenate(parts)
    true_bits = []
    for v in range(len(lists)):
        sb = int(rng.integers(0, 2)); true_bits.append(sb)
        lists[v] = np.exp(1j * rng.uniform(0, 2 * np.pi)) * cj(lists[v], sb)
    return Net(lists, edges), lam, true_bits

print('2. Free multipliers')
agree = True; counts = True; n_real = n_unreal = 0
for trial in range(1500):
    net, lam, tb = random_network()
    if trial % 2 == 1 and net.edges:                   # corrupt: conjugate one labelled sublist
        e = int(rng.integers(0, len(net.edges)))
        v, w, sl = net.edges[e]
        net.z[w] = net.z[w].copy(); net.z[w][sl] = np.conj(net.z[w][sl]); net.rank = [real_rank(x) for x in net.z]
    ex, comps = criterion_free(net)
    sols = brute_free(net)
    agree &= (ex == (len(sols) > 0))
    if ex:
        n_real += 1; counts &= (len(sols) == 2 ** comps)
    else:
        n_unreal += 1
check('1500 random networks (%d realizable, %d not): the criterion agrees with exhaustive search over bits' % (n_real, n_unreal), agree)
check('the number of admissible bit assignments is 2^(components of the signed graph)', counts)

fits = 0
for pres in itertools.product((0, 1), repeat=4):       # conjugate-proportional or not, for the four target sublists
    src = np.array([1, 1j])
    sub = lambda c: np.conj(src) if c else src
    net = Net([src, src, np.concatenate([sub(pres[0]), sub(pres[1])]), np.concatenate([sub(pres[2]), sub(pres[3])])],
              [(0, 2, slice(0, 2)), (1, 2, slice(2, 4)), (0, 3, slice(0, 2)), (1, 3, slice(2, 4))])
    ex, _ = criterion_free(net)
    assert ex == (len(brute_free(net)) > 0)
    fits += ex
    if pres == (0, 0, 0, 1): square_ex = ex
check('the square: 8 of the 16 prescriptions fit', fits == 8)
check('the square with (1,i),(1,i) at w1 and (1,i),(1,-i) at w2 does not fit', square_ex is False)

# ------------------------------------------------------------------ section 3
def int_kernel_basis(M, n):
    """a Z-basis of {x in Z^n : M x = 0} for an integer matrix M given as a list of rows"""
    A = [list(map(int, row)) for row in M]
    k = len(A)
    U = [[int(i == j) for j in range(n)] for i in range(n)]
    col = 0
    for r in range(k):
        while True:
            nz = [j for j in range(col, n) if A[r][j] != 0]
            if len(nz) <= 1: break
            j0 = min(nz, key=lambda j: abs(A[r][j]))
            for j in nz:
                if j == j0: continue
                q = A[r][j] // A[r][j0]
                for i in range(k): A[i][j] -= q * A[i][j0]
                for i in range(n): U[i][j] -= q * U[i][j0]
        nz = [j for j in range(col, n) if A[r][j] != 0]
        if nz:
            j0 = nz[0]
            if j0 != col:
                for i in range(k): A[i][j0], A[i][col] = A[i][col], A[i][j0]
                for i in range(n): U[i][j0], U[i][col] = U[i][col], U[i][j0]
            col += 1
    return [[U[i][j] for i in range(n)] for j in range(col, n)]

def phase_system(net, s, cls, known):
    """for bits s (admissible for free multipliers): returns None if a modulus condition fails, else
    (rows, beta, nunk): the phase equations  A x = beta (mod 2 pi) over the edges that carry a phase.
    cls[e] is the tie class of edge e; known[e] is a prescribed multiplier or None."""
    nV = len(net.z)
    classes = sorted(set(c for e, c in enumerate(cls) if known[e] is None))
    cidx = {c: nV + i for i, c in enumerate(classes)}
    mod = {}
    rows, beta = [], []
    for e, (v, w, sl) in enumerate(net.edges):
        if net.rank[v] == 0: continue                      # inactive edge: any multiplier serves
        r = ratio(cj(net.b(e), s[w]), cj(net.z[v], s[v]))
        assert r is not None
        if known[e] is not None:
            if abs(abs(r) - abs(known[e])) > 1e-8: return None
            if abs(r) < 1e-10: continue
            row = [0] * (nV + len(classes)); row[w] -= 1; row[v] += 1
            rows.append(row); beta.append(np.angle(r) - np.angle(known[e]))
        else:
            c = cls[e]
            if c in mod and abs(mod[c] - abs(r)) > 1e-8: return None
            mod.setdefault(c, abs(r))
            if abs(r) < 1e-10: continue
            row = [0] * (nV + len(classes)); row[w] -= 1; row[v] += 1; row[cidx[c]] += 1
            rows.append(row); beta.append(np.angle(r))
    return rows, np.array(beta), nV + len(classes)

def criterion_tied(net, s, cls, known):
    ps = phase_system(net, s, cls, known)
    if ps is None: return False
    rows, beta, nunk = ps
    if not rows: return True
    AT = [[rows[e][j] for e in range(len(rows))] for j in range(nunk)]
    for c in int_kernel_basis(AT, len(rows)):
        tot = float(np.dot(c, beta))
        if abs(np.exp(1j * tot) - 1) > 1e-7: return False
    return True

def solve_tied_numerically(net, s, cls, known, starts=40):
    """ground truth: minimise the misfit of the phase equations over angles, from random starts"""
    ps = phase_system(net, s, cls, known)
    if ps is None: return False
    rows, beta, nunk = ps
    if not rows: return True
    A = np.array(rows, dtype=float)
    f = lambda x: float(np.sum(1 - np.cos(A @ x - beta)))
    g = lambda x: A.T @ np.sin(A @ x - beta)
    best = np.inf
    for _ in range(starts):
        res = minimize(f, rng.uniform(0, 2 * np.pi, size=nunk), jac=g, method='BFGS', options={'gtol': 1e-12})
        best = min(best, res.fun)
        if best < 1e-12: break
    return best < 1e-9

print('3. Tied and known multipliers')
# the lemma on linear systems over the circle, with a non-primitive trap: 2x = beta1, 2x = beta2 ... handled through the lattice basis
trap = int_kernel_basis([[2, 2]], 2)
check('integer kernel of (2 2) is generated by a primitive vector', sorted(map(abs, trap[0])) == [1, 1] and len(trap) == 1)

def tied_square_A(alpha, beta_):
    src = np.array([1, 1j])
    net = Net([src, src, np.concatenate([src, np.exp(1j * alpha) * src]), np.concatenate([src, np.exp(1j * beta_) * src])],
              [(0, 2, slice(0, 2)), (1, 2, slice(2, 4)), (0, 3, slice(0, 2)), (1, 3, slice(2, 4))])
    return net, [0, 0, 1, 1], [None] * 4          # ties by target

resA = True
for trial in range(60):
    alpha = rng.uniform(0, 2 * np.pi)
    beta_ = alpha if trial % 2 == 0 else alpha + rng.uniform(0.4, 2 * np.pi - 0.4)
    net, cls, kn = tied_square_A(alpha, beta_)
    sols = brute_free(net)
    assert len(sols) == 2
    for s in sols:
        c, t = criterion_tied(net, s, cls, kn), solve_tied_numerically(net, s, cls, kn)
        resA &= (c == t) and (c == (trial % 2 == 0))
check('tied square with rank-two sources: a tied realization exists exactly when alpha = beta (60 cases)', resA)

def tied_square_B(d1, d2):
    one = np.array([1.0])
    net = Net([one, one, np.array([np.exp(1j * d1), 1.0]), np.array([np.exp(1j * d2), 1.0])],
              [(0, 2, slice(0, 1)), (1, 2, slice(1, 2)), (0, 3, slice(0, 1)), (1, 3, slice(1, 2))])
    return net, [0, 0, 1, 1], [None] * 4

resB = True; seen = set()
for trial in range(90):
    d1 = rng.uniform(0.3, np.pi - 0.3)
    mode = trial % 3
    d2 = d1 if mode == 0 else (-d1 if mode == 1 else d1 + rng.uniform(0.35, 0.9) * (np.pi - 0.3 - d1 if d1 < 1.2 else -d1 + 0.3) + 0.0)
    if mode == 2 and (abs(np.exp(1j * (d2 - d1)) - 1) < 0.05 or abs(np.exp(1j * (d2 + d1)) - 1) < 0.05):
        d2 = d1 + 0.7
    net, cls, kn = tied_square_B(d1, d2)
    sols = brute_free(net)
    assert len(sols) == 4                               # two free bits without the ties
    passing = set()
    for s in sols:
        c, t = criterion_tied(net, s, cls, kn), solve_tied_numerically(net, s, cls, kn)
        resB &= (c == t)
        if c: passing.add((s[2], s[3]))
    want = {0: {(0, 0), (1, 1)}, 1: {(0, 1), (1, 0)}, 2: set()}[mode]
    resB &= (passing == want); seen.add(mode)
check('tied square with rank-one sources: bits equal when delta1 = delta2, opposite when delta1 = -delta2, none otherwise (90 cases)', resB and seen == {0, 1, 2})

agree = True; n_yes = n_no = 0; n_sdep = 0; stored = []
for trial in range(700):
    net, lam, tb = random_network(max_layers=3, max_width=3)
    E = len(net.edges)
    if E == 0: continue
    # rebuild the true lists with tied multipliers: pick classes, then regenerate the network from the sources
    cls = [int(rng.integers(0, max(1, E // 2 + 1))) for _ in range(E)]
    known = [None] * E
    # true realization: undo nothing; instead construct afresh for control of the multipliers
    L = {}
    order = sorted(set(v for v, w, sl in net.edges) | set(w for v, w, sl in net.edges))
    srcs = [v for v in range(len(net.z)) if all(w != v for _, w, _ in net.edges)]
    true = {v: (rng.normal(size=len(net.z[v])) + 1j * rng.normal(size=len(net.z[v]))) if rng.random() < 0.7
            else rng.normal(size=len(net.z[v])) * np.exp(1j * rng.uniform(0, 2 * np.pi)) for v in srcs}
    cm = {}
    for c in set(cls): cm[c] = np.exp(1j * rng.choice([0, np.pi / 2, np.pi, 2 * np.pi / 3, 1.0])) * rng.choice([1.0, 2.0])
    mult = [cm[cls[e]] for e in range(E)]
    for e in range(E):
        if rng.random() < 0.25: known[e] = mult[e]
    remaining = [v for v in range(len(net.z)) if v not in true]
    progress = True
    while remaining and progress:
        progress = False
        for w in list(remaining):
            inc = [(e, v, sl) for e, (v, ww, sl) in enumerate(net.edges) if ww == w]
            if all(v in true for e, v, sl in inc):
                lst = np.zeros(len(net.z[w]), dtype=complex)
                for e, v, sl in inc: lst[sl] = mult[e] * true[v]
                true[w] = lst; remaining.remove(w); progress = True
    assert not remaining
    if trial % 2 == 1:                                   # perturb the phase of one labelled sublist
        e = int(rng.integers(0, E)); v, w, sl = net.edges[e]
        true[w] = true[w].copy(); true[w][sl] *= np.exp(1j * rng.choice([np.pi, np.pi / 2, 2 * np.pi / 3, 1.0]))
    lists = [np.exp(1j * rng.uniform(0, 2 * np.pi)) * cj(true[v], int(rng.integers(0, 2))) for v in range(len(net.z))]
    net2 = Net(lists, net.edges)
    sols = brute_free(net2)
    verdicts = []
    for s in sols[:16]:
        c, t = criterion_tied(net2, s, cls, known), solve_tied_numerically(net2, s, cls, known)
        agree &= (c == t); verdicts.append(c)
        n_yes += c; n_no += (not c)
    if verdicts and any(verdicts) and not all(verdicts): n_sdep += 1
    stored.append((net2, cls, known, sols[:16], verdicts))
check('700 random networks with ties and known multipliers: the lattice criterion agrees with numerical solution '
      '(%d solvable and %d unsolvable bit assignments; in %d networks the answer depends on the bits)' % (n_yes, n_no, n_sdep), agree)

# --- added in R1394: the integer kernel is saturated; reversal of every bit (the corrected second remark after Theorem 8)
def int_det(Mx):
    from fractions import Fraction
    A = [[Fraction(x) for x in row] for row in Mx]; n = len(A); d = Fraction(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if A[r][i] != 0), None)
        if piv is None: return 0
        if piv != i: A[i], A[piv] = A[piv], A[i]; d = -d
        d *= A[i][i]
        for r in range(i + 1, n):
            f = A[r][i] / A[i][i]
            for c in range(i, n): A[r][c] -= f * A[i][c]
    return int(d)
sat = True; rs = np.random.default_rng(7); n_sat = 0
for trial in range(400):
    k, n = int(rs.integers(1, 4)), int(rs.integers(2, 7))
    Mx = [[int(x) for x in rs.integers(-3, 4, size=n)] for _ in range(k)]
    Bs = int_kernel_basis(Mx, n)
    rk = np.linalg.matrix_rank(np.array(Mx, dtype=float))
    sat &= (len(Bs) == n - rk) and all(all(sum(Mx[i][j] * c[j] for j in range(n)) == 0 for i in range(k)) for c in Bs)
    r = len(Bs)
    if r:
        g = 0
        for rows_ in itertools.combinations(range(n), r):
            g = math.gcd(g, abs(int_det([[Bs[j][i] for j in range(r)] for i in rows_])))
        sat &= (g == 1); n_sat += 1
check('the integer kernel basis spans the whole integer kernel: on %d random integer matrices its maximal minors have greatest common divisor one' % n_sat, sat)

def mu_angles(net, s, cls, known):
    out = []
    for e, (v, w, sl) in enumerate(net.edges):
        if net.rank[v] == 0: continue
        r = ratio(cj(net.b(e), s[w]), cj(net.z[v], s[v]))
        if abs(r) < 1e-10: continue
        out.append(float(np.angle(known[e])) if known[e] is not None else 0.0)
    return np.array(out)

def reversal_square(mu):
    src = np.array([1, 1j])
    net = Net([src, src, np.concatenate([src, 1j * src]), np.concatenate([src, src])],
              [(0, 2, slice(0, 2)), (1, 2, slice(2, 4)), (0, 3, slice(0, 2)), (1, 3, slice(2, 4))])
    return net, [0, 1, 2, 3], [1.0, mu, 1.0, 1.0]
net, cls, kn = reversal_square(1j)
sols = brute_free(net)
v0 = (criterion_tied(net, (0, 0, 0, 0), cls, kn), solve_tied_numerically(net, (0, 0, 0, 0), cls, kn))
v1 = (criterion_tied(net, (1, 1, 1, 1), cls, kn), solve_tied_numerically(net, (1, 1, 1, 1), cls, kn))
check('the square with the multiplier i prescribed on one edge: two orientations pass the free test, the all-zero one is realized and its complement is not',
      sorted(sols) == [(0, 0, 0, 0), (1, 1, 1, 1)] and v0 == (True, True) and v1 == (False, False))
net, cls, kn = reversal_square(-1j)
check('with the prescription mirrored to -i the verdicts exchange',
      criterion_tied(net, (1, 1, 1, 1), cls, kn) and not criterion_tied(net, (0, 0, 0, 0), cls, kn))

rev = True; n_pass = n_rev_fail = n_net_rev_fail = 0
for net2, cls, known, sols, verdicts in stored:
    hit = False
    for s, c in zip(sols, verdicts):
        if not c: continue
        comp = tuple((1 - b) if net2.rank[v] == 2 else 0 for v, b in enumerate(s))
        rows, beta, nunk = phase_system(net2, s, cls, known)
        if rows:
            Mu = mu_angles(net2, s, cls, known)
            AT = [[rows[e][j] for e in range(len(rows))] for j in range(nunk)]
            pred = all(abs(np.exp(2j * float(np.dot(cv, Mu))) - 1) < 1e-7 for cv in int_kernel_basis(AT, len(rows)))
        else:
            pred = True
        actual = criterion_tied(net2, comp, cls, known)
        rev &= (comp in sols or len(sols) == 16) and (pred == actual) and (actual == solve_tied_numerically(net2, comp, cls, known))
        n_pass += 1; n_rev_fail += (not actual); hit |= (not actual)
    n_net_rev_fail += hit
check('reversal of every bit on the random networks: of %d passing orientations the complement fails for %d, in %d networks, '
      'and it passes exactly when the prescribed phases sum to a multiple of pi on every vector of the lattice' % (n_pass, n_rev_fail, n_net_rev_fail), rev)

# ------------------------------------------------------------------ section 4
def conj_rows(U, S):
    V = U.copy()
    for j in S: V[j] = np.conj(V[j])
    return V
def is_unitary(V):
    return np.abs(V @ V.conj().T - np.eye(len(V))).max() < 1e-9
def row_criterion(U, S):
    B = U @ U.T
    n = len(U)
    return all(abs(B[j, k]) < 1e-9 for j in S for k in range(n) if k not in S)
def step_check(U):
    n = len(U); good = True; valid = []
    for r in range(n + 1):
        for S in itertools.combinations(range(n), r):
            a, b = is_unitary(conj_rows(U, S)), row_criterion(U, S)
            good &= (a == b)
            if a: valid.append(set(S))
    return good, valid

print('4. One unitary step')
U1 = np.array([[1, 1j], [1, -1j]]) / np.sqrt(2)
U2 = np.array([[1, 1j], [1j, 1]]) / np.sqrt(2)
g1, v1 = step_check(U1); g2, v2 = step_check(U2)
check('first 2x2 example: the rows must be conjugated together', g1 and v1 == [set(), {0, 1}])
check('second 2x2 example: the rows must be conjugated together, (U U^T)_12 = i', g2 and v2 == [set(), {0, 1}] and abs((U2 @ U2.T)[0, 1] - 1j) < 1e-12)

dft_ok = True
for N in range(2, 11):
    F = np.exp(2j * np.pi * np.outer(np.arange(N), np.arange(N)) / N) / np.sqrt(N)
    good, valid = step_check(F)
    two = [j for j in range(N) if real_rank(F[j]) == 2]
    valid2 = {frozenset(S & set(two)) for S in valid}
    pairs = {frozenset({j, (-j) % N}) for j in two}
    unions = {frozenset().union(*c) for r in range(len(pairs) + 1) for c in itertools.combinations(sorted(pairs, key=sorted), r)}
    dft_ok &= good and valid2 == unions and len(valid2) == 2 ** ((N - 1) // 2)
    dft_ok &= all((2 * j) % N != 0 for j in two) and len(two) == N - (2 if N % 2 == 0 else 1)
    # conjugating the pair {j, -j} exchanges the two rows
    for p in pairs:
        j, k = (tuple(p) * 2)[:2] if len(p) == 1 else tuple(p)
        V = conj_rows(F, p)
        dft_ok &= np.abs(V[j] - F[k]).max() < 1e-12 and np.abs(V[k] - F[j]).max() < 1e-12
    # the weights at each output do not see the change, for real inputs
    a = rng.normal(size=N)
    for S in valid:
        V = conj_rows(F, S)
        for j in range(N):
            x, y = F[j] * a, V[j] * a
            dft_ok &= all(abs(abs(x[p] + x[q]) - abs(y[p] + y[q])) < 1e-9 for p in range(N) for q in range(N))
check('discrete Fourier transform, N = 2..10: admissible sets are the unions of pairs {j, -j}; 2^floor((N-1)/2) choices; '
      'each pair exchanges two rows; output weights unchanged', dft_ok)

haar_ok = True
for trial in range(20):
    n = int(rng.integers(2, 6))
    Z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    Q, R = np.linalg.qr(Z)
    good, valid = step_check(Q)
    haar_ok &= good and valid == [set(), set(range(n))]
check('20 random unitary matrices: only the empty set and the full set of rows are admissible', haar_ok)

O = np.linalg.qr(rng.normal(size=(4, 4)))[0].astype(complex)
good, valid = step_check(O)
check('a real orthogonal step: every set is admissible (conjugation does nothing)', good and len(valid) == 16)

print()
print('ALL CHECKS PASSED' if ok_all else 'SOME CHECK FAILED')
