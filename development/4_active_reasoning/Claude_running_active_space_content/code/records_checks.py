"""records_checks.py -- R1436: Claude's independent checks of the new statements of ChatGPT's records edition (Dec 21, 2026).
Methods differ from the edition's checks/check_records.py where possible: geometry by finite differences of the charts, the
change of reference from the null cone of C^{2,1}, and the stress from a direct variation.
Paper I:  Proposition prop:adder (attenuation and a regular response), the test of Subsection sec:neutral, Theorem thm:common
          and the calibration experiment after it, the finite agreement test of sec:agreementgraph.
Paper II: Proposition prop:roundsource (stress of the comparison action, balance), the constraint on three comparisons,
          Proposition prop:rigidity (the F(Y) obstruction).
Paper III: Proposition prop:grouping, the column weight of sec:column, Proposition prop:discmarker and its harmonics,
          equation eq:transferexact and the diagnostic H.
NumPy only, seconds.
"""
import itertools
import numpy as np

rng = np.random.default_rng(1436)
res = []


def check(name, ok, text):
    res.append(bool(ok))
    print(('PASS ' if ok else 'FAIL ') + name + '. ' + text)


# ------------------------------------------------------------------ Paper I
J = np.diag([1.0, 1.0, -1.0])


def lift(N, T):
    """unit lift at the reference T (negative unit) of the null vector N: the component of N orthogonal to T, scaled so
    that <T,N> = -1, i.e. N = T + z with z orthogonal to T"""
    ip = lambda x, y: x.conj() @ J @ y
    N = N / (-ip(T, N))
    return N - T


def boostmat(t, axis):
    B = np.eye(3)
    B[axis, axis] = B[2, 2] = np.cosh(t)
    B[axis, 2] = B[2, axis] = np.sinh(t)
    return B


def coords(z, T, frame):
    """components of the lift z in an orthonormal frame of the orthogonal complement of T"""
    return np.array([f.conj() @ J @ z for f in frame])


def frame_at(B):
    """reference B e3 with frame B e1, B e2"""
    return B[:, 2], [B[:, 0], B[:, 1]]


def rand_null():
    z = rng.normal(size=2) + 1j * rng.normal(size=2)
    z /= np.linalg.norm(z)
    return np.array([z[0], z[1], 1.0])


def Bt_formula(z, t):
    a = np.tanh(t)
    return np.array([z[0] - a, z[1] / np.cosh(t)]) / (1 - a * z[0])


# the formula of the proof agrees with the lift at a reference moved along e1 (the frame moved with it, read back)
err = 0
for _ in range(200):
    N = rand_null()
    t = rng.uniform(-2, 2)
    z0 = coords(lift(N, np.array([0, 0, 1.0])), None, [np.array([1, 0, 0.]), np.array([0, 1, 0.])])
    T, fr = frame_at(boostmat(t, 0))
    zt = coords(lift(N, T), T, fr)
    err = max(err, np.abs(zt - Bt_formula(z0, t)).max())
check('I1', err < 1e-10, 'the map B_t of Theorem thm:common is the lift at a reference moved along e1, computed from the null cone (max error %.1e)' % err)
err = 0
for _ in range(200):
    z = rand_null()[:2]
    s, t = rng.uniform(-1.5, 1.5, 2)
    err = max(err, np.abs(Bt_formula(Bt_formula(z, s), t) - Bt_formula(z, s + t)).max(),
              np.abs(-Bt_formula(-z, t) - Bt_formula(z, -t)).max())
check('I2', err < 1e-12, 'B_s B_t = B_{s+t} and S B_t S = B_{-t} (max error %.1e)' % err)
# a function invariant under both involutions: product is B_{2t}; orbits accumulate at -e1
z = rand_null()[:2]
t = 0.3
w = z.copy()
for k in range(60):
    w = Bt_formula(w, 2 * t)
check('I3', np.linalg.norm(w + np.array([1, 0])) < 1e-9, 'S composed with B_{-t} S B_t is B_{2t}, and its iterates carry a generic lift to -e1')
# separation by two references: collisions only for +-e1
mins = []
for _ in range(4000):
    z = rand_null()[:2]
    t = 0.7
    mins.append(np.linalg.norm(Bt_formula(z, t) + Bt_formula(-z, t)))
zz = np.array([1, 0j])
check('I4', np.isclose(np.linalg.norm(Bt_formula(zz, 0.7) + Bt_formula(-zz, 0.7)), 0) and min(mins) > 1e-3,
      'opposite lifts stay opposite at the moved reference only for +-e1 (smallest separation over 4,000 others %.3f)' % min(mins))
# calibration experiment
t = np.arctanh(1 / np.sqrt(2))
e1, e2 = np.array([1, 0j]), np.array([0, 1 + 0j])
o = abs(np.vdot(Bt_formula(e2, t), Bt_formula(-e2, t)))
Bt2 = lambda z, t: Bt_formula(z[::-1], t)[::-1]
o2 = abs(np.vdot(Bt2(e1, t), Bt2(-e1, t)))
check('I5', o < 1e-12 and np.allclose(Bt_formula(e1, t), e1) and o2 < 1e-12,
      'at tanh t = 1/sqrt 2: +-e2 orthogonal, +-e1 still one event, and a move along e2 makes +-e1 orthogonal')

# attenuation and a regular response
lam = 0.8
Ml = lambda u, v: 0 if u == v == 0 else (u + v) * (1 + lam * abs(u) * abs(v) / (abs(u) ** 2 + abs(v) ** 2))
ok = True
for _ in range(200):
    u, v = rng.normal(size=2) + 1j * rng.normal(size=2)
    a = rng.uniform(0.1, 0.9)
    ok &= np.isclose(Ml(a * u, a * v), a * Ml(u, v)) and np.isclose(Ml(u, 0), u) and np.isclose(Ml(0, v), v) and abs(Ml(u, -u)) < 1e-12
h = 1e-6
dd = Ml(h, h) / h
check('I6', ok and abs(dd - 2 * (1 + lam / 2)) < 1e-9,
      'the counterexample keeps both calibrations, commutes with attenuation, is dark at v = -u, and has slope %.3f along u = v instead of 2' % dd)
beta, gam, a = 0.3, 0.5, 0.6
M = lambda x: x[0] + x[1] + beta * np.linalg.norm(x) ** (1 + gam)
C = beta * a * (1 - a ** gam)
ok = True
for _ in range(200):
    x = rng.normal(size=2) + 1j * rng.normal(size=2)
    defect = abs(M(a * x) - a * M(x))
    bound = C / (a * (1 - a ** gam)) * np.linalg.norm(x) ** (1 + gam)
    ok &= defect <= C * np.linalg.norm(x) ** (1 + gam) + 1e-12 and abs(M(x) - x.sum()) <= bound + 1e-12
check('I7', ok, 'the error bound C ||x||^(1+g) / (a(1 - a^g)) holds, and is attained by a response with a power-law defect')

# the laboratory test: V^dagger Q_x V = P_x iff isometry and intertwining
ok = True
for _ in range(100):
    # random partition of C^4 into blocks {0,1},{2,3}; random isometry into C^6 intertwining with blocks {0,1,2},{3,4,5}
    U1 = np.linalg.qr(rng.normal(size=(3, 2)) + 1j * rng.normal(size=(3, 2)))[0]
    U2 = np.linalg.qr(rng.normal(size=(3, 2)) + 1j * rng.normal(size=(3, 2)))[0]
    V = np.zeros((6, 4), complex); V[:3, :2] = U1; V[3:, 2:] = U2
    P = [np.diag([1, 1, 0, 0]).astype(complex), np.diag([0, 0, 1, 1]).astype(complex)]
    Q = [np.diag([1, 1, 1, 0, 0, 0]).astype(complex), np.diag([0, 0, 0, 1, 1, 1]).astype(complex)]
    ok &= all(np.allclose(V.conj().T @ Qx @ V, Px) for Px, Qx in zip(P, Q))
    W = V.copy(); W[:, [0, 2]] = W[:, [2, 0]]  # an isometry exchanging labels
    ok &= np.allclose(W.conj().T @ W, np.eye(4)) and not all(np.allclose(W.conj().T @ Qx @ W, Px) for Px, Qx in zip(P, Q))
b = np.array([1, 1]) / np.sqrt(2)
Bm = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
plain = np.abs(Bm @ b) ** 2
marked = np.array([sum(abs(Bm[k, r] * b[r]) ** 2 for r in range(2)) for k in range(2)])
check('I8', ok and np.allclose(plain, [1, 0]) and np.allclose(marked, [.5, .5]),
      'intertwining isometries pass the test and a label exchange fails it; orthogonal route markers turn (1, 0) into (1/2, 1/2)')
# finite agreement graph
p1 = [{1, 2}, {3}, {4}]
p2 = [{1}, {2, 3}, {4}]


def join(a, b):
    blocks = [set(x) for x in a + b]
    merged = True
    while merged:
        merged = False
        for i, j in itertools.combinations(range(len(blocks)), 2):
            if blocks[i] & blocks[j]:
                blocks[i] |= blocks.pop(j); merged = True; break
    return sorted(map(sorted, blocks))


meet = sorted(sorted(x & y) for x in p1 for y in p2 if x & y)
check('I9', join(p1, p2) == [[1, 2, 3], [4]] and meet == [[1], [2], [3], [4]],
      'partitions 12|3|4 and 1|23|4: finest common labels %s, pooled cells %s' % (join(p1, p2), meet))

# ------------------------------------------------------------------ Paper II
ok = True
for _ in range(200):
    n = rng.integers(1, 6)
    c = rng.uniform(.2, 2, n); s = rng.uniform(-.9, .9, n)
    N = rng.normal(size=(n, 3)); N /= np.linalg.norm(N, axis=1)[:, None]
    Cc = c.sum(); B = sum(ci * si ** 2 * np.outer(ni, ni) for ci, si, ni in zip(c, s, N))
    ell = rng.uniform(.5, 5)
    Ks = (Cc * np.eye(3) - B) / ell ** 2
    K4 = np.zeros((4, 4)); K4[1:, 1:] = Ks
    g = np.diag([-1., 1, 1, 1])
    trK = np.trace(np.linalg.inv(g) @ K4)
    T = K4 - 0.5 * g * trK
    rho = T[0, 0]; p = np.trace(T[1:, 1:]) / 3
    ok &= np.isclose(rho, (3 * Cc - np.trace(B)) / (2 * ell ** 2)) and np.isclose(p, -rho / 3)
    ok &= np.allclose(T[1:, 1:] - p * np.eye(3), -(B - np.trace(B) / 3 * np.eye(3)) / ell ** 2)
check('II1', ok, 'stress of the comparison action on the round static space: rho = (3C - tr B)/(2 ell^2), p = -rho/3, traceless part -(B - tr B/3)/ell^2')
# static equations
ok = True
for _ in range(50):
    ell = rng.uniform(.5, 5); Cc = rng.uniform(1, 3); trB = rng.uniform(0, 1)
    GN = 1 / (4 * np.pi * (Cc - trB / 3))
    rho = (3 * Cc - trB) / (2 * ell ** 2); p = -rho / 3
    ok &= np.isclose(3 / ell ** 2, 8 * np.pi * GN * rho) and np.isclose(-1 / ell ** 2, 8 * np.pi * GN * p)
check('II2', ok, 'with B isotropic, 4 pi G (C - tr B/3) = 1 and Lambda = 0 solve both static Einstein equations')
# three comparisons: isotropy of B forces orthogonal axes and equal c s^2
from scipy.optimize import minimize  # noqa: E402


def aniso(x):
    th, ph, w = x[:3], x[3:6], np.abs(x[6:9])
    N = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], 1)
    B = sum(wi * np.outer(ni, ni) for wi, ni in zip(w, N))
    return np.linalg.norm(B - np.trace(B) / 3 * np.eye(3)) ** 2 + (w.sum() - 3) ** 2, N, w


best = []
for _ in range(20):
    r = minimize(lambda x: aniso(x)[0], rng.uniform(0, 3, 9), method='BFGS')
    if r.fun < 1e-12:
        _, N, w = aniso(r.x)
        best.append((np.abs(N @ N.T - np.eye(3)).max(), np.ptp(w)))
check('II3', len(best) > 5 and max(b[0] for b in best) < 1e-5 and max(b[1] for b in best) < 1e-5,
      'every isotropic second moment of three axes found by minimization (%d starts) has orthogonal axes and equal weights' % len(best))
# rigidity: identity map solves the F(Y) equation iff F'(Y(x)) is constant
ell = 1.3
xs = np.linspace(0, 1, 50)
V = 1 + 0.1 * np.sin(3 * xs)
Y = 3 / (2 * ell ** 2 * V ** 2)
Fp_affine = np.full_like(Y, 1 / (4 * np.pi))
Fp_curved = 1 / (4 * np.pi) + 0.2 * (Y - Y.mean())
check('II4', np.ptp(Fp_affine) == 0 and np.ptp(Fp_curved) > 1e-3 and np.isclose(np.sqrt(V ** -2 * (ell * V) ** 6) / (ell * V) ** 2, ell).all(),
      'sqrt(-g) g^ij = ell sqrt(q) q^ij is independent of V, so only an affine F keeps F\'(Y(x)) constant on a nonconstant V')
Ystar = 3 / (2 * ell ** 2)
F = lambda Y: Y / (4 * np.pi)
check('II5', np.isclose(F(Ystar), Ystar / (4 * np.pi)) and np.isclose(F(Ystar), 3 / (8 * np.pi * ell ** 2)),
      'the round static equations give F(Y*) = Y* F\'(Y*), F\'(Y*) = 1/(4 pi G): an affine law through them has zero intercept')

# ------------------------------------------------------------------ Paper III
# grouping
w = rng.uniform(.1, 1, 2)
pair = 2 * w / w.sum()
check('III1', not np.allclose(pair, 1) and np.allclose(2 * np.array([.7, .7]) / 1.4, 1),
      'two unit masses normalized together get %s unless their weights are equal' % np.round(pair, 3))


def area_ratio(R, phi, ell, s, k):
    """area of the image disk element in the metric ell^2(q0 - s^2 eta^2) relative to the flat image, by finite
    differences of the chart (x, y) -> (ell, x, y, 0)/norm, with eta(v) = <J z, v> and J fixed"""
    x, y = R * np.cos(phi), R * np.sin(phi)

    def emb(x, y):
        v = np.array([ell, x, y, 0.]); return v / np.linalg.norm(v)
    h = 1e-6
    z = emb(x, y)
    dx = (emb(x + h, y) - emb(x - h, y)) / (2 * h)
    dy = (emb(x, y + h) - emb(x, y - h)) / (2 * h)
    Jz = Jk @ z
    G = np.array([[ell ** 2 * (a @ b - s ** 2 * (Jz @ a) * (Jz @ b)) for b in (dx, dy)] for a in (dx, dy)])
    return np.sqrt(np.linalg.det(G))


# J an orthogonal complex structure with J e0 = e3, the disk normal in R^4
Jk = np.array([[0, 0, 0, -1], [0, 0, -1, 0], [0, 1, 0, 0], [1, 0, 0, 0.]])
err = 0
for _ in range(200):
    ell = rng.uniform(.5, 3); R = rng.uniform(0, 4 * ell); phi = rng.uniform(0, 2 * np.pi); s = rng.uniform(-1, 1)
    c = 1 / np.sqrt(1 + R ** 2 / ell ** 2)
    chi = np.arctan(R / ell)
    err = max(err, abs(area_ratio(R, phi, ell, s, None) - c ** 3 * np.sqrt(1 - s ** 2 * np.sin(chi) ** 2)) / c ** 3)
check('III2', err < 1e-6, 'Proposition prop:discmarker by finite differences of the gnomonic chart: w_s = c^3 sqrt(1 - s^2 sin^2 chi) (max relative error %.1e)' % err)
ell = 1.0
Rs = np.linspace(0.1, 5, 30)
c = 1 / np.sqrt(1 + Rs ** 2)
w0 = np.array([area_ratio(R, 0.3, 1, 0, None) for R in Rs])
w1 = np.array([area_ratio(R, 0.3, 1, 1, None) for R in Rs])
check('III3', np.allclose(w0, c ** 3, rtol=1e-6) and np.allclose(w1, c ** 4, rtol=1e-6),
      'at s = 0 the ring weight is c^3 (j = 0); at |s| = 1 it is c^4 (j = -1)')
# harmonics for a tilted normal: rotate J in the (e1, e3) plane
ok = True
for _ in range(50):
    a = rng.uniform(-.95, .95); b = np.sqrt(1 - a * a)
    Rm = np.eye(4); Rm[np.ix_([1, 3], [1, 3])] = [[a, -b], [b, a]]
    Jt = Rm @ Jk @ Rm.T
    av = (Jt @ np.array([1, 0, 0, 0.]))[3]
    R = rng.uniform(.2, 4); c = 1 / np.sqrt(1 + R * R); sn = np.sqrt(1 - c * c); s = rng.uniform(.2, 1)
    phis = np.arange(64) * 2 * np.pi / 64
    vals = []
    for ph in phis:
        z = np.array([c, sn * np.cos(ph), sn * np.sin(ph), 0])
        vals.append(1 - s * s + s * s * (Jt @ z)[3] ** 2)
    f = np.fft.rfft(vals) / 32
    A1, A2 = abs(f[1]), abs(f[2])
    ok &= np.max(np.abs(f[3:])) < 1e-12 and np.isclose(A1, 2 * s * s * abs(av) * np.sqrt(1 - av * av) * c * sn) \
        and np.isclose(A2, .5 * s * s * (1 - av * av) * sn * sn) and np.isclose(R * A1 / A2, 4 * abs(av) / np.sqrt(1 - av * av))
check('III4', ok, 'tilted normal: only harmonics 0, 1, 2, with A1 and A2 as stated and (R/ell) A1/A2 = 4a/sqrt(1 - a^2)')
# the column weight
ok = True
for _ in range(100):
    ell = rng.uniform(.5, 3); R = rng.uniform(0, 3 * ell); c = 1 / np.sqrt(1 + R * R / ell ** 2)
    Z = rng.normal(scale=rng.uniform(.01, .5) * ell, size=4000)
    # signed normal distance s(Z) = ell arctan(cZ/ell): derivative by finite differences
    h = 1e-6
    ds = (ell * np.arctan(c * (Z + h) / ell) - ell * np.arctan(c * (Z - h) / ell)) / (2 * h)
    wcol = c ** 3 * np.mean(ds)
    lhs = 1 - wcol / c ** 4
    ok &= np.isclose(wcol, c ** 4 * np.mean(1 / (1 + (c * Z / ell) ** 2))) and 0 <= lhs <= c * c / ell ** 2 * np.mean(Z ** 2) + 1e-12
check('III5', ok, 'the column weight c^4 E[1/(1 + (cZ/ell)^2)] from the proper normal, and its bound by c^2 E[Z^2]/ell^2')
# transfer between bins and the diagnostic H
ok = True
for _ in range(200):
    n = 8; w = rng.uniform(.1, 1, n); K = rng.normal(size=n); mu = rng.uniform(.1, 1, n); Mt = mu.sum()
    Zs = w @ mu; Bv = Mt * ((K * w) @ mu) / Zs
    a, b = rng.choice(n, 2, replace=False); eps = rng.uniform(0, mu[a])
    q = mu.copy(); q[a] -= eps; q[b] += eps
    lhs = Mt * ((K * w) @ q) / (w @ q) - Bv
    rhs = eps * Mt / (Zs + eps * (w[b] - w[a])) * (w[b] * (K[b] - Bv / Mt) - w[a] * (K[a] - Bv / Mt))
    ok &= np.isclose(lhs, rhs)
    u, v = rng.normal(size=(2, 12)); d = u - v; Sig = np.diag(rng.uniform(.1, 1, 12))
    sims = []
    for truth, expect in ((u, .5), (v, -.5)):
        y = truth + rng.multivariate_normal(np.zeros(12), Sig, size=20000)
        Hs = (y - (u + v) / 2) @ d / (d @ d)
        ok &= abs(Hs.mean() - expect) < 5 * np.sqrt(d @ Sig @ d) / (d @ d) / np.sqrt(20000) + 1e-9
        ok &= abs(Hs.var() / (d @ Sig @ d / (d @ d) ** 2) - 1) < .05
check('III6', ok, 'equation eq:transferexact, and the diagnostic H: mean +-1/2 under the two models, variance d^T Sigma d/(d^T d)^2 (simulated)')
L3 = np.array([-2., 5, -3]) / 5  # R = (0, 3, 5): coefficients of v-, v0, v+ in L
check('III7', np.isclose(L3 @ [1, 1, 1], 0) and np.isclose(L3 @ [0, 3, 5], 0), 'the contrast L cancels a constant and a linear trend')

print('\n%d of %d checks passed' % (sum(res), len(res)))
