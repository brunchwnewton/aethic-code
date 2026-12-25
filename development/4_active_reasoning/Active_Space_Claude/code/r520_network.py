"""R1454: one network behind matter and curvature, and what carries it on in time.

Checks of active_network, Sections 4 (Propositions 4 and 5) and 10 (Proposition 19), until R1465 Paper II, Subsections 6.6 and 6.7;
checks (f1) and (f2) also belong to the paragraph "Any number of legs" in Section 5 of the vertex paper. Tags: (a1) to (a3) and (d)
check Proposition 4(a) and (b), (b) checks 4(c), (a4) and (c1) check 4(d), (a5) and (c2) the paragraphs after it, (e) and (f1) check
Proposition 5, (f2) the sum over references as an integral over networks, and (g) Proposition 19 with the text after it.
Bodies at a moment of rest on the closed leaf (the unit sphere S^3): places x_i, numbers u_i = a_i + b_i, v_i = a_i - b_i,
G(x,y) = 1/|x - y| (the inverse chord). Relations: M_ij = 2 u_i v_j G(x_i, x_j) for i != j. Metric (psi_+ psi_-)^2 ds^2.
Needs Python with NumPy, SciPy and mpmath. Runs in about ten seconds.
"""
import itertools
import numpy as np
from scipy import special
import mpmath as mp

rng = np.random.default_rng(621)
mp.mp.dps = 40
ok_all = []


def report(tag, text, err, tol=1e-9):
    ok = bool(err < tol)
    ok_all.append(ok)
    print(f"({tag}) {text}: {err:.2e}  {'holds' if ok else 'FAILS'}")


def sphere(n, d=4):
    v = rng.normal(size=(n, d))
    return v / np.linalg.norm(v, axis=1)[:, None]


def chord(X):
    return np.linalg.norm(X[:, None] - X[None], axis=2)


def kernel(X):
    c = chord(X)
    np.fill_diagonal(c, np.inf)
    return 1 / c


def relations(u, v, G):
    return 2 * u[:, None] * v[None, :] * G


def structure(G, r, c, start=None, it=200000, tol=1e-14):
    """u, v > 0 with u_i sum_j 2 G_ij v_j = r_i and v_j sum_i 2 G_ij u_i = c_j (iterated scaling), in the gauge u_0 = v_0"""
    v = np.ones(len(r)) if start is None else start.copy()
    for _ in range(it):
        u = r / (2 * G @ v)
        w = c / (2 * G.T @ u)
        d = np.max(np.abs(w / v - 1))
        v = w
        if d < tol:
            break
    u = r / (2 * G @ v)
    g = np.sqrt(v[0] / u[0])
    return u * g, v / g


def tf(A):
    return A - np.trace(A) / 3 * np.eye(3)


def ricci(L, y, h=mp.mpf(10) ** -9):
    """Ricci tensor of exp(L) times the flat metric at y, from the metric alone"""
    e = [mp.matrix([1, 0, 0]), mp.matrix([0, 1, 0]), mp.matrix([0, 0, 1])]

    def gam(z):
        dL = [(L(z + h * e[i]) - L(z - h * e[i])) / (2 * h) for i in range(3)]
        return [[[((dL[i] if k == j else 0) + (dL[j] if k == i else 0) - (dL[k] if i == j else 0)) / 2 for j in range(3)] for i in range(3)] for k in range(3)]
    G0 = gam(y)
    dG = []
    for l in range(3):
        Gp, Gm = gam(y + h * e[l]), gam(y - h * e[l])
        dG.append([[[(Gp[k][i][j] - Gm[k][i][j]) / (2 * h) for j in range(3)] for i in range(3)] for k in range(3)])
    R = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            s = mp.mpf(0)
            for k in range(3):
                s += dG[k][k][i][j] - dG[j][k][i][k]
                for l in range(3):
                    s += G0[k][k][l] * G0[l][i][j] - G0[k][j][l] * G0[l][i][k]
            R[i, j] = float(s)
    return R


def to_sphere(y):
    q = 1 + sum(a * a for a in y)
    return [2 * y[0] / q, 2 * y[1] / q, 2 * y[2] / q, (2 - q) / q], 2 / q


# ================================================================ Proposition 4: one network
# (a1) node sums = mass and charge read from the far side of each throat
err = errh = 0.0
for _ in range(40):
    n = int(rng.integers(3, 7))
    X, u, v = sphere(n), rng.uniform(.2, 1.6, n), rng.uniform(.2, 1.6, n)
    M = relations(u, v, kernel(X))
    i, c = 0, 1e-4
    t = np.linalg.qr(np.column_stack([X[i], rng.normal(size=(4, 3))]))[0][:, 1]
    t -= (t @ X[i]) * X[i]
    ang = 2 * np.arcsin(c / 2)
    psi = np.mean([[sum(w[j] / np.linalg.norm(np.cos(ang) * X[i] + s * np.sin(ang) * t - X[j]) for j in range(n)) for w in (u, v)] for s in (1, -1)], axis=0)
    # psi_+ = u/c + S_+, psi_- = v/c + S_-; with r = u v/c the metric is that of (1 + (m+q)/2r)(1 + (m-q)/2r) squared
    Sp, Sm = psi[0] - u[i] / c, psi[1] - v[i] / c
    err = max(err, abs(2 * u[i] * Sm - M[i].sum()), abs(2 * v[i] * Sp - M[:, i].sum()))
    m = (M.sum(1) + M.sum(0)) / 2
    q = (M.sum(1) - M.sum(0)) / 2
    w = m / m.sum()
    rest = np.array([np.delete(np.delete(M, k, 0), k, 1).sum() for k in range(n)]) / M.sum()
    errh = max(errh, np.abs(1 - 2 * w - rest).max(), abs(q.sum()), max(0.0, (w - .5).max()))
report("a1", "sums of relations at a body = its mass plus and minus its charge", err, 1e-6)
report("a2", "charges add up to zero, no body has half of the mass, 1 - 2w = share of the relations that leave the body out", errh, 1e-12)

# (a3) smooth matter: Einstein's and Gauss's constraints hold identically for any densities p_+, p_- on the leaf
err = 0.0
for _ in range(6):
    # psi = c0 + c1.x + x.C.x with C trace-free: eigenvalues of L = -8 Lap + 6 are 6, 30, 70, and L psi = 32 pi p
    def make():
        c0, c1, C = 1.5 + rng.uniform(), rng.normal(size=4) * .12, rng.normal(size=(4, 4)) * .05
        C = (C + C.T) / 2 - np.trace(C + C.T) / 8 * np.eye(4)
        f = lambda x: c0 + sum(mp.mpf(float(c1[a])) * x[a] for a in range(4)) + sum(mp.mpf(float(C[a, b])) * x[a] * x[b] for a in range(4) for b in range(4))
        p = lambda x: (6 * c0 + 30 * sum(float(c1[a]) * float(x[a]) for a in range(4)) + 70 * sum(float(C[a, b]) * float(x[a]) * float(x[b]) for a in range(4) for b in range(4))) / (32 * np.pi)
        return f, p
    (fp, pp), (fm, pm) = make(), make()
    y = mp.matrix([mp.mpf(float(a)) for a in rng.normal(size=3) * .5])

    def L(z):
        x, Om = to_sphere(z)
        return 2 * mp.log(fp(x) * fm(x)) + 2 * mp.log(Om)                  # ln of (psi_+ psi_-)^2 Omega^2
    x, Om = to_sphere(y)
    lam = float(mp.exp(L(y)))
    Rs = np.trace(ricci(L, y)) / lam
    h = mp.mpf(10) ** -12
    ex = [mp.matrix([1, 0, 0]), mp.matrix([0, 1, 0]), mp.matrix([0, 0, 1])]
    phi = lambda z: mp.log(fp(to_sphere(z)[0]) / fm(to_sphere(z)[0]))
    e = np.array([float((phi(y + h * a) - phi(y - h * a)) / (2 * h)) for a in ex])
    vol = lam ** 1.5
    rho = (pp(x) * float(fm(x)) + pm(x) * float(fp(x))) * float(Om) ** 3 / vol   # half of 2 p_+ psi_- + 2 p_- psi_+, as a density of the metric
    rq = (pp(x) * float(fm(x)) - pm(x) * float(fp(x))) * float(Om) ** 3 / vol
    err = max(err, abs(Rs - 2 * (e @ e) / lam - 16 * np.pi * rho) / abs(Rs))
    H = mp.mpf(10) ** -8
    fl = lambda z, a: mp.exp(L(z) / 2) * (phi(z + H * ex[a]) - phi(z - H * ex[a])) / (2 * H)
    div = sum((fl(y + H * ex[a], a) - fl(y - H * ex[a], a)) / (2 * H) for a in range(3))
    err = max(err, abs(-float(div) / vol - 4 * np.pi * rq) / abs(Rs))
report("a3", "R - 2 e^2 = 16 pi rho and div E = 4 pi rho_q for every choice of p_+ and p_-", err, 1e-9)

# (a4) relations alone give the places: 1/(M_ij M_ji) has one positive and at most four negative eigenvalues; no circulation
err = 0.0
for n in (4, 5, 6, 8):
    X, u, v = sphere(n), rng.uniform(.3, 1.6, n), rng.uniform(.3, 1.6, n)
    M = relations(u, v, kernel(X))
    B = np.where(np.eye(n) > 0, 0, 1 / np.where(np.eye(n) > 0, 1, M * M.T))
    ev = np.linalg.eigvalsh(B) / np.abs(np.linalg.eigvalsh(B)).max()
    err = max(err, abs((ev > 1e-10).sum() - 1), abs((ev < -1e-10).sum() - min(n - 1, 4)))
    lam, U = np.linalg.eigh(-2 * B)                                       # Gram matrix of the null vectors P_i in R^{4,1}
    keep = np.abs(lam) > 1e-10 * np.abs(lam).max()
    P = U[:, keep] * np.sqrt(np.abs(lam[keep]))
    s = np.sign(lam[keep])
    neg = np.where(s < 0)[0][0]
    P = P * np.sign(P[0, neg])
    Y = np.delete(P, neg, 1) / P[:, [neg]]                                # places on the unit sphere, up to a change of view
    cr = lambda c: np.array([c[0, 1] * c[2, 3] / (c[0, 2] * c[1, 3]), c[0, 3] * c[1, 2] / (c[0, 2] * c[1, 3])])
    err = max(err, np.abs(np.linalg.norm(Y, axis=1) - 1).max(), np.abs(cr(chord(Y)) - cr(chord(X))).max())
    i, j, k = 0, 1, 2
    err = max(err, abs(M[i, j] * M[j, k] * M[k, i] / (M[i, k] * M[k, j] * M[j, i]) - 1))
report("a4", "the places, up to a change of view, are read from the relations (n = 4, 5, 6, 8)", err, 1e-6)

# (a5) the kernel and the fourth power are no free choices: |gx - gy|^2 = Om(x) Om(y) |x - y|^2 for a change of view g, so a metric
#      |p|^(2a) ds^2 that is the same in every view has the kernel |x - y|^(-2/a); between two bodies its curvature vanishes for a = 2 alone
err = 0.0
X = sphere(6)
b0 = rng.normal(size=4)
b0 /= np.linalg.norm(b0)
lz = np.column_stack([X, np.ones(6)])
tp = lz[:, :4] @ b0
f0 = np.cosh(.9) + np.sinh(.9) * tp                                        # factor of the boosted null vectors, Om = 1/f0
Yb = (lz[:, :4] + np.outer((np.cosh(.9) - 1) * tp + np.sinh(.9), b0)) / f0[:, None]
err = max(err, np.abs(chord(Yb) - chord(X) / np.sqrt(np.outer(f0, f0))).max(), np.abs(np.linalg.norm(Yb, axis=1) - 1).max())
X2, y = sphere(2), mp.matrix([mp.mpf(float(a)) for a in rng.normal(size=3) * .5])
curv = {}
for a in (1.0, 1.5, 2.0, 2.5, 3.0):
    def L(z, a=a):
        x, Om = to_sphere(z)
        return 2 * mp.mpf(a) * mp.log(sum(w * mp.sqrt(sum((x[c] - mp.mpf(float(X2[i][c]))) ** 2 for c in range(4))) ** (-2 / mp.mpf(a)) for i, w in ((0, 1.1), (1, .7)))) + 2 * mp.log(Om)
    curv[a] = float(np.trace(ricci(L, y)) / mp.exp(L(y)))
print("     curvature between two bodies for |p|^(2a) ds^2, a = 1, 1.5, 2, 2.5, 3:", [f"{c:.1e}" for c in curv.values()])
report("a5", "the inverse chord is the kernel that suits every view, and only |p|^4 leaves no curvature between bodies",
       max(err, abs(curv[2.0]), 0.0 if min(abs(curv[a]) for a in curv if a != 2.0) > 1e-3 else 1.0), 1e-9)

# (b1) matter at given places determines the network, if no body has half of the mass
err = erru = 0.0
for _ in range(60):
    n = int(rng.integers(3, 9))
    while True:
        m = rng.exponential(size=n) + .05
        if m.max() < .49 * m.sum():
            break
    q = m * rng.uniform(-.9, .9, n)
    q -= m * q.sum() / m.sum()
    q *= min(1, .95 / np.max(np.abs(q / m)))
    X = sphere(n)
    G = kernel(X)
    u, v = structure(G, m + q, m - q)
    M = relations(u, v, G)
    err = max(err, np.abs(M.sum(1) - m - q).max() / m.max(), np.abs(M.sum(0) - m + q).max() / m.max())
    u2, v2 = structure(G, m + q, m - q, start=np.exp(3 * rng.normal(size=n)))
    erru = max(erru, np.abs(u2 / u - 1).max(), np.abs(v2 / v - 1).max())
report("b1", "random masses and charges at random places: a network exists", err, 1e-10)
report("b2", "and it is the same from every start", erru, 1e-8)


def cost(G, r, c, al, be):
    return (2 * G * np.exp(al[:, None] + be[None])).sum() - r @ al - c @ be


X = sphere(4)
G = kernel(X)
m = np.array([5.5, 1.5, 1.5, 1.5])
s = np.array([1., -1, -1, -1])
vals = [cost(G, m, m, t * s, t * s) for t in (5, 20, 80)]
print("     a body with 55 % of the mass: cost along its direction at t = 5, 20, 80:", [round(float(a), 1) for a in vals])
report("b3", "with more than half the cost has no minimum (falls as (M - 2 m_1) 2t)", abs((vals[2] - vals[1]) / (2 * 60 * (m.sum() - 2 * m[0])) - 1), 1e-9)
err = 0.0
for _ in range(20):
    X, p = sphere(3), rng.uniform(.3, 1.6, 3)
    M = relations(p, p, kernel(X))
    mm = M.sum(1)
    err = max(err, abs(M[0, 1] - (mm[0] + mm[1] - mm[2]) / 2))
report("b4", "three neutral bodies: m_12 = (m_1 + m_2 - m_3)/2", err, 1e-12)


# (c) how much each side leaves open: ranks of the maps from structures to relations and to matter
def ranks(n, charged):
    X = sphere(n)
    lu, lv = rng.normal(size=n) * .4, rng.normal(size=n) * .4
    if not charged:
        lv = lu.copy()
    F = [np.linalg.qr(np.column_stack([X[i], rng.normal(size=(4, 3))]))[0][:, 1:] for i in range(n)]
    off = ~np.eye(n, dtype=bool)

    def f(z):
        Y = np.array([X[i] + F[i] @ z[3 * i:3 * i + 3] for i in range(n)])
        Y /= np.linalg.norm(Y, axis=1)[:, None]
        a = z[3 * n:4 * n]
        b = z[4 * n:] if charged else a
        M = relations(np.exp(lu + a), np.exp(lv + b), kernel(Y))
        return np.log(M[off]), np.concatenate([M.sum(1), M.sum(0)])
    N = (5 if charged else 4) * n
    h = 1e-6
    J = [(np.array(f(h * e)[0]) - f(-h * e)[0]) / (2 * h) for e in np.eye(N)]
    K = [(np.array(f(h * e)[1]) - f(-h * e)[1]) / (2 * h) for e in np.eye(N)]
    return np.linalg.matrix_rank(np.array(J), tol=1e-6), np.linalg.matrix_rank(np.array(K), tol=1e-6)


tab = {n: (ranks(n, False), ranks(n, True)) for n in range(2, 8)}
print("     n: (relations, matter) neutral, charged:", {n: (tuple(map(int, a)), tuple(map(int, b))) for n, (a, b) in tab.items()})
miss = {n: (a[0] - a[1], b[0] - b[1]) for n, (a, b) in tab.items()}
report("c1", "masses and charges leave open 3n - 10 numbers from n = 4 on, and none for n = 2, 3",
       float(max(abs(miss[n][k] - max(0, 3 * n - 10)) for n in miss for k in (0, 1))), .5)

cond = lambda n: max(0, (n - 4) * (n - 5) // 2) if n > 4 else 0
report("c2", "n bodies: neutral relations obey (n-4)(n-5)/2 conditions, charged ones (n-1)(n-2)/2 more (n = 4 to 7)",
       float(max(max(abs(n * (n - 1) // 2 - tab[n][0][0] - cond(n)), abs(n * (n - 1) - tab[n][1][0] - cond(n) - (n - 1) * (n - 2) // 2)) for n in (4, 5, 6, 7))), .5)

# (d) the tidal field is a sum over relations, each a Schwarzschild space of its own
err = errc = 0.0
for n in (3, 4, 5):
    Y = rng.normal(size=(n, 3))
    p = rng.uniform(.4, 1.6, n)
    Ym = [mp.matrix([mp.mpf(float(a)) for a in v]) for v in Y]
    pm_ = [mp.mpf(float(a)) for a in p]
    y = mp.matrix([mp.mpf(float(a)) for a in 2 + .3 * rng.normal(size=3)])
    psi = lambda z, S: sum(pm_[i] / mp.norm(z - Ym[i]) for i in S)
    E = lambda S: tf(ricci(lambda z: 4 * mp.log(psi(z, S)), y))
    whole = float(psi(y, range(n))) ** 2 * E(range(n))
    pairs = sum(float(psi(y, S)) ** 2 * E(S) for S in itertools.combinations(range(n), 2))
    err = max(err, np.abs(whole - pairs).max() / np.abs(whole).max())
    # blocks: E = E(between the blocks) + sum over blocks of share times E(block alone)
    yn = np.array([float(a) for a in y])
    d = yn - Y
    r = np.linalg.norm(d, axis=1)
    pi = p / r
    g = -d / r[:, None] ** 2
    sh = pi / pi.sum()
    lab = rng.integers(0, 2, n)
    lab[0], lab[1] = 0, 1
    inside = np.zeros((3, 3))
    bet_s, bet_g = [], []
    for A in (0, 1):
        k = lab == A
        sA = sh[k].sum()
        gA = (sh[k] @ g[k]) / sA
        if k.sum() > 1:
            inside += sA * E(list(np.where(k)[0]))
        bet_s.append(sA)
        bet_g.append(gA)
    bet_s, bet_g = np.array(bet_s), np.array(bet_g)
    dg = bet_g - bet_s @ bet_g
    between = -6 * tf(np.einsum('i,ia,ib->ab', bet_s, dg, dg))
    errc = max(errc, np.abs(between + inside - E(range(n))).max())
report("d1", "psi^2 E of n neutral bodies = sum of psi^2 E of the worlds of each pair alone", err, 1e-12)
report("d2", "blocks: E = E between the blocks + shares times E of each block alone", errc, 1e-12)

# ================================================================ Proposition 5: counted relations
# networks of four neutral bodies with the node sums k: the weight of a network is prod g_ij^N_ij / N_ij!, g_ij = G_ij up to a unit
PAIRS = list(itertools.combinations(range(4), 2))


def networks4(k):
    """all N_ij >= 0 (pairs 12, 13, 14, 23, 24, 34) with node sums k"""
    a, b = np.meshgrid(np.arange(k[0] + 1), np.arange(k[0] + 1), indexing='ij')
    a, b = a.ravel(), b.ravel()
    c = k[0] - a - b
    # N23 + N24 = k1 - a, N23 + N34 = k2 - b, N24 + N34 = k3 - c
    s = (k[1] - a) + (k[2] - b) + (k[3] - c)
    good = (c >= 0) & (s % 2 == 0)
    N23, N24, N34 = s // 2 - (k[3] - c), s // 2 - (k[2] - b), s // 2 - (k[1] - a)
    N = np.stack([a, b, c, N23, N24, N34], 1)
    return N[good & (N >= 0).all(1)]


def logw(N, g):
    return (N * np.log(g) - special.gammaln(N + 1)).sum(1)


X4 = sphere(4)
G4 = kernel(X4)
g4 = np.array([G4[i, j] for i, j in PAIRS])
base = np.array([3, 4, 5, 6])


def classical(g, k):
    """numbers p with p_i sum_j g_ij p_j = k_i"""
    Gm = np.zeros((4, 4))
    for (i, j), a in zip(PAIRS, g):
        Gm[i, j] = Gm[j, i] = a
    u, v = structure(Gm / 2, k.astype(float), k.astype(float))
    p = np.sqrt(u * v)
    return p, np.array([Gm[i, j] * p[i] * p[j] for i, j in PAIRS])


print("     size s of the node sums s(3,4,5,6): mean relation 12 per s, classical value, spread, mean misfit, (ln count - stationary value)/s")
rows = []
for s in (2, 8, 32, 128):
    k = s * base
    N = networks4(k)
    lw = logw(N, g4)
    lz = special.logsumexp(lw)
    P = np.exp(lw - lz)
    p, Mc = classical(g4, k)
    W = Mc.sum() - k @ np.log(p)
    mean = P @ N
    sd = np.sqrt(P @ (N - mean) ** 2)
    with np.errstate(divide='ignore', invalid='ignore'):
        D = (np.where(N > 0, N * np.log(N / Mc), 0) - N + Mc).sum(1)
    rows.append((s, mean[0] / s, Mc[0] / s, sd[0] / s, P @ D, (lz - W) / s))
    print("    ", " ".join(f"{a:.4f}" for a in rows[-1]))
rows = np.array(rows)
report("e1", "the mean network goes to the one of Einstein's constraint, the difference falls as 1/s", abs((rows[3, 1] - rows[3, 2]) * 128 / ((rows[2, 1] - rows[2, 2]) * 32) - 1), .1)
report("e2", "the spread falls as 1/sqrt(s)", abs(rows[3, 3] / rows[2, 3] * 2 - 1), .02)
report("e3", "the misfit of a counted network to one space goes to half the number of free relations, 2/2 = 1", abs(rows[3, 4] - 1), .02)
g_ = lambda s: rows[list(rows[:, 0]).index(s), 5] * s
# Stirling: 6 factorials give -(6/2) ln s, the sum over 2 free relations gives +(2/2) ln s, so the difference is -2 ln s + const
print("     ln count - stationary value at s = 32, 128:", round(g_(32), 3), round(g_(128), 3), " slope in ln s:", round((g_(128) - g_(32)) / np.log(4), 3))
report("e4", "ln of the weighted number of networks = stationary value of the action - (n/2) ln s + const", abs((g_(128) - g_(32)) / np.log(4) + 2), .01)

# (e5) the odds of the networks are the same in every view (a boost of the null vectors (x, 1))
bst = rng.normal(size=4)
bst /= np.linalg.norm(bst)
eta = 1.3
Lz = np.column_stack([X4, np.ones(4)])
tpar = Lz[:, :4] @ bst
Y4 = Lz[:, :4] + np.outer((np.cosh(eta) - 1) * tpar + np.sinh(eta) * Lz[:, 4], bst)
Y4 = Y4 / (np.cosh(eta) * Lz[:, 4] + np.sinh(eta) * tpar)[:, None]
GY = kernel(Y4)
gY = np.array([GY[i, j] for i, j in PAIRS])
N = networks4(6 * base)
a, b = logw(N, g4), logw(N, gY)
report("e5", "the odds of the networks with given matter do not depend on the view", np.abs((a - special.logsumexp(a)) - (b - special.logsumexp(b))).max(), 1e-10)


# (e6) in a background that has not counted: the weight of a pair of bodies is exp(-U/eps) with Newton's and Coulomb's energy
def W_bg(x1, x2, m, q):
    r = np.linalg.norm(x1 - x2)
    u, v = (m + q) / 2, (m - q) / 2
    for _ in range(200):
        u = (m + q) / (2 * (1 + v[::-1] / r))
        v = (m - q) / (2 * (1 + u[::-1] / r))
    return 2 * u.sum() + 2 * v.sum() + 2 * (u[0] * v[1] + u[1] * v[0]) / r - (m + q) @ np.log(u) - (m - q) @ np.log(v)


m, q = np.array([1.3, .8]), np.array([.7, -.4])
rel = []
for r in (50., 500., 5000.):
    d = 1e-3 * r
    F = (W_bg(np.array([r + d, 0, 0]), np.zeros(3), m, q) - W_bg(np.array([r - d, 0, 0]), np.zeros(3), m, q)) / (2 * d)
    rel.append(F / (-(m[0] * m[1] - q[0] * q[1]) / r ** 2) - 1)
print("     slope of ln(number of networks) over the force of Newton and Coulomb, minus one, at r = 50, 500, 5000:", [f"{a:.1e}" for a in rel])
report("e6", "far apart the number of networks is exp(-U/eps), U the energy of Newton and Coulomb", abs(rel[2]), 1e-3)

# (e7) Poisson scatter of the counted mass about the curvature
n, eps = 5, .02
X, u, v = sphere(n), rng.uniform(.3, 1.2, n), rng.uniform(.3, 1.2, n)
M = relations(u, v, kernel(X))
C = rng.poisson(M / eps, size=(200000, n, n)).sum(2)
report("e7", "counted node sums scatter with Poisson's variance about the curvature (relative)", np.abs(C.var(0) / (M.sum(1) / eps) - 1).max(), .02)

# ---------------------------------------------------------------- the background before the limit
Jd = np.diag([1., 1, -1])


def ball(nt, ns, nf, a):
    """nodes and weights for the ball of C^2 with the weight (1 - |w|^2)^a"""
    t, wt = special.roots_jacobi(nt, a, 1)
    t, wt = (t + 1) / 2, wt / 2 ** (a + 2)
    s, ws = np.polynomial.legendre.leggauss(ns)
    s, ws = (s + 1) / 2, ws / 2
    f = np.linspace(0, 2 * np.pi, nf, endpoint=False)
    return t, wt, s, ws, f


def over_references(Z, k, nt=30, ns=30, nf=56):
    """V = int prod |<T,Z_i>|^(-2 k_i) dT and the mean of |sum k_i z_i(T)|^2"""
    K = sum(k)
    t, wt, s, ws, f = ball(nt, ns, nf, K - 3)
    g = np.conj(Z) @ Jd @ Z.T
    V = S = 0.0
    F1, F2 = np.meshgrid(f, f, indexing='ij')
    for ti, wi in zip(t, wt):
        r = np.sqrt(ti)
        for sj, wj in zip(s, ws):
            w1, w2 = r * np.sqrt(1 - sj) * np.exp(1j * F1), r * np.sqrt(sj) * np.exp(1j * F2)
            br = [np.conj(w1) * z[0] + np.conj(w2) * z[1] - 1 for z in Z]   # <(w,1),(z,1)>
            P = np.ones_like(F1)
            for b, ki in zip(br, k):
                P = P * np.abs(b) ** (-2 * ki)
            nrm = 1 - ti                                                  # T = (w,1)/sqrt(1-|w|^2); c_i = -1/<T,Z_i>
            c = [-np.sqrt(nrm) / b for b in br]
            imb = sum(k[a] * k[b] * (1 + np.real(np.conj(c[a]) * c[b] * g[a, b])) for a in range(len(k)) for b in range(len(k)))
            q = wi * wj / 4 * (2 * np.pi / nf) ** 2
            V += q * P.sum()
            S += q * (P * imb).sum()
    return V, S / V


def legs(n):
    z = rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2))
    return np.column_stack([z / np.linalg.norm(z, axis=1)[:, None], np.ones(n)])


Z3 = np.column_stack([np.array([[1, 0], [-.5, np.sqrt(3) / 2], [-.5, -np.sqrt(3) / 2]]), np.ones(3)]).astype(complex)
err = 0.0
for Z, k in ((Z3, (3., 3., 3.)), (Z3, (2.5, 3., 3.5)), (legs(4), (2., 2., 2.5, 2.5))):
    V, S = over_references(Z, k)
    print(f"     weights {k}: mean of |sum k z|^2 = {S:.5f}, 2K = {2 * sum(k):.1f}")
    err = max(err, abs(S / (2 * sum(k)) - 1))
report("f1", "the imbalance of the background has the mean square 2K at every size", err, 2e-3)


# (f2) the integral over all references = the integral over the networks, four legs
def over_networks4(Z, k, nq=48):
    """pi^2 Gamma(K-2)/prod Gamma(k)^2 int delta(1 - sum u) prod u^(k-1) dt^(k-1) exp(-sum u_j t_l (-g_jl)); the integral over
    each t_l gives Gamma(k_l) (sum_j u_j (-g_jl))^(-k_l)"""
    K = sum(k)
    mg = -(np.conj(Z) @ Jd @ Z.T)
    x, wx = np.polynomial.legendre.leggauss(nq)
    x, wx = (x + 1) / 2, wx / 2
    A, B, C = np.meshgrid(x, x, x, indexing='ij')
    Wq = wx[:, None, None] * wx[None, :, None] * wx[None, None, :]
    u = [A, (1 - A) * B, (1 - A) * (1 - B) * C, (1 - A) * (1 - B) * (1 - C)]
    jac = (1 - A) ** 2 * (1 - B)
    I = np.ones_like(A, dtype=complex)
    for ui, ki in zip(u, k):
        I = I * ui ** (ki - 1)
    for l in range(4):
        I = I * sum(u[j] * mg[j, l] for j in range(4) if j != l) ** (-k[l])
    pre = np.pi ** 2 * special.gamma(K - 2) / np.prod([special.gamma(a) for a in k])
    return pre * (Wq * jac * I).sum()


Z, k = legs(4), (2., 2., 2.5, 2.5)
V, _ = over_references(Z, k)
Vn = over_networks4(Z, k)
report("f2", "the sum over all backgrounds = the sum over all networks with the same node sums (4 legs)", abs(Vn / V - 1), 3e-3)

# ================================================================ Proposition 19: quanta after the moment of rest
# (g1) Schwarzschild, free fall from rest: h_rr'' = -2 E_rr and h_tt'' = -2 E_tt on the first step (cycloid)
M_, R0 = 1.0, 10.0
eta_ = 1e-3
tau = np.sqrt(R0 ** 3 / (8 * M_)) * (eta_ + np.sin(eta_))


def radius(R, t):
    et = 1e-3 if t > 0 else 0
    f = lambda x: np.sqrt(R ** 3 / (8 * M_)) * (x + np.sin(x)) - t
    for _ in range(60):
        et -= f(et) / (np.sqrt(R ** 3 / (8 * M_)) * (1 + np.cos(et)))
    return R / 2 * (1 + np.cos(et))


t = .5
dR = 1e-4
hr = lambda t: ((radius(R0 + dR, t) - radius(R0 - dR, t)) / (2 * dR)) ** 2
ht = lambda t: (radius(R0, t) / R0) ** 2
a_r, a_t = (hr(t) - 1) * 2 / t ** 2, (ht(t) - 1) * 2 / t ** 2
report("g1", "first step after rest: h'' = -2 E, that is 4M/r^3 along and -2M/r^3 across (relative)", max(abs(a_r / (4 * M_ / R0 ** 3) - 1), abs(a_t / (-2 * M_ / R0 ** 3) - 1)), 2e-3)


# (g2) slow quanta in one state: the mean of every function of the place follows the mean potential of the n - 1 others
#      through the third order in time (Taylor coefficients on a grid, one dimension, smooth attraction)
def taylor(n, factor, Ng=56, Lg=7.0, g=1.7, a=.9, order=5):
    x = np.linspace(-Lg, Lg, Ng, endpoint=False)
    dx = x[1] - x[0]
    kx = 2 * np.pi * np.fft.fftfreq(Ng, dx)
    phi = (1 + .35 * x) * np.exp(-x ** 2 / 2 + .4j * x ** 2 + .5j * x)
    phi = phi / np.sqrt((np.abs(phi) ** 2).sum() * dx)
    U = -g * np.exp(-(x[:, None] - x[None]) ** 2 / (2 * a * a))
    fun = [x ** 2, np.cos(x), x ** 3]
    # exact
    psi = phi
    for _ in range(n - 1):
        psi = np.multiply.outer(psi, phi)
    K2 = sum((kx.reshape([-1 if m == j else 1 for m in range(n)]) ** 2) / 2 for j in range(n))
    Upot = sum(U.reshape([Ng if m in (i, j) else 1 for m in range(n)]) for i, j in itertools.combinations(range(n), 2))
    H = lambda f: np.fft.ifftn(K2 * np.fft.fftn(f)) + Upot * f
    c = [psi]
    for m in range(order):
        c.append(-1j * H(c[-1]) / (m + 1))
    ex = [[sum((np.conj(c[l]) * F.reshape([-1] + [1] * (n - 1)) * c[m - l]).sum().real for l in range(m + 1)) * dx ** n for m in range(order + 1)] for F in fun]
    # mean potential
    p = [phi]
    for m in range(order):
        rho = [sum(np.conj(p[l]) * p[s - l] for l in range(s + 1)) for s in range(m + 1)]
        V = [factor * (U @ r) * dx for r in rho]
        p.append(-1j * (np.fft.ifft(kx ** 2 / 2 * np.fft.fft(p[m])) + sum(V[s] * p[m - s] for s in range(m + 1))) / (m + 1))
    hf = [[sum((np.conj(p[l]) * F * p[m - l]).sum().real for l in range(m + 1)) * dx for m in range(order + 1)] for F in fun]
    return np.array(ex), np.array(hf)


err3 = 0.0
for n in (2, 3):
    ex, hf = taylor(n, n - 1)
    ex, wr = taylor(n, n)
    d = np.abs(ex - hf).max(0)
    dw = np.abs(ex - wr).max(0)
    print(f"     n = {n}: coefficients of t^0..t^5, exact minus mean field with n-1:", " ".join(f"{a:.1e}" for a in d))
    print(f"                                          exact minus mean field with n  :", " ".join(f"{a:.1e}" for a in dw))
    err3 = max(err3, d[:4].max())
    ok4 = d[4]
report("g2", "with n - 1 others the law is exact through the third order in time", err3, 1e-7)
report("g3", "and fails from the fourth on (inverse of the difference there)", 1 / max(ok4, 1e-30), 1e4)

# (g4) the fourth order: two others with the weight (n-1)(n-2), one other twice with n-1 (coefficients of t^4 for n = 1, 2, 3, 4)
kw = dict(Ng=40, Lg=6.2, a=1.0, g=1.7, order=4)
c4 = np.array([taylor(n, n - 1, **kw)[0][:, 4] for n in (1, 2, 3, 4)])
h4 = np.array([taylor(1, f, **kw)[1][:, 4] for f in (0, 1, 2)])          # mean potential of 0, 1, 2 others
A2 = h4[2] - 2 * h4[1] + h4[0]                                           # twice the coefficient of (number of others)^2
report("g4", "4th order: a + b (n-1) + A (n-1)(n-2), with A the (n-1)^2 term of the mean field (relative)",
       max(np.abs(c4[3] - 3 * c4[2] + 3 * c4[1] - c4[0]).max(), np.abs((c4[2] - 2 * c4[1] + c4[0]) - A2).max()) / np.abs(A2).max(), 1e-6)
print("     coefficient of t^4 from one other met twice, over that of two others:", np.round((c4[1] - h4[1]) / (A2 / 2), 3))


# (g5) the weight of the one state after the time t: 1 - n(n-1)/2 <U_c^2> t^2, U_c = U without its means
def weight(n, Ng=48, Lg=6.5, g=1.7, a=1.0):
    x = np.linspace(-Lg, Lg, Ng, endpoint=False)
    dx = x[1] - x[0]
    kx = 2 * np.pi * np.fft.fftfreq(Ng, dx)
    phi = (1 + .35 * x) * np.exp(-x ** 2 / 2 + .4j * x ** 2)
    phi = phi / np.sqrt((np.abs(phi) ** 2).sum() * dx)
    w = np.abs(phi) ** 2 * dx
    U = -g * np.exp(-(x[:, None] - x[None]) ** 2 / (2 * a * a))
    Uc = U - (U @ w)[:, None] - (w @ U)[None, :] + w @ U @ w
    pred = n * (n - 1) / 2 * (w @ Uc ** 2 @ w)
    Psi = phi
    for _ in range(n - 1):
        Psi = np.multiply.outer(Psi, phi)
    K2 = sum((kx.reshape([-1 if m == j else 1 for m in range(n)]) ** 2) / 2 for j in range(n))
    Up = sum(U.reshape([Ng if m in (i, j) else 1 for m in range(n)]) for i, j in itertools.combinations(range(n), 2))
    t = 1e-3
    def prop(f, V, K, steps=1):
        f = np.exp(-.5j * t * V) * f
        f = np.fft.ifftn(np.exp(-1j * t * K) * np.fft.fftn(f))
        return np.exp(-.5j * t * V) * f
    ex = prop(Psi, Up, K2)
    one = prop(phi, (n - 1) * (U @ w), kx ** 2 / 2)
    P1 = one
    for _ in range(n - 1):
        P1 = np.multiply.outer(P1, one)
    ov = (np.conj(P1) * ex).sum() * dx ** n
    return (1 - abs(ov) ** 2) / t ** 2, pred


err = 0.0
for n in (2, 3):
    got, pred = weight(n)
    err = max(err, abs(got / pred - 1))
report("g5", "weight of the one state = 1 - n(n-1)/2 <U_c^2> t^2 (relative)", err, 1e-3)

# (g6) for the attraction -g/r the first departure from the mean field is that of one other met twice: it starts as t^(7/2).
#      Two unit masses in one Gaussian of unit width. The virial theorem gives d^2<r^2>/dt^2 = 8E + 4g<1/r> for the distance r, and to first
#      order in g at short times <1/r> grows by (32/3) sqrt(pi/2) g rho(0) t^(3/2), rho(0) = (4 pi)^(-3/2) the density at contact
from scipy import fft
from scipy.linalg import eigh_tridiagonal


def pair_exact(g, Ts, N, R=13.0):
    """<x^2> of one of the two bodies: free motion of the center, relative motion on a grid by its eigenvectors"""
    dr = R / (N + 1)
    r = dr * np.arange(1, N + 1)
    w, Vec = eigh_tridiagonal(2 / dr ** 2 - g / r, -np.ones(N - 1) / dr ** 2)
    u = r * np.exp(-r ** 2 / 8)
    c = Vec.T @ (u / np.sqrt((u ** 2).sum() * dr))
    return np.array([3 * (.5 + T * T / 8) + (np.abs(Vec @ (np.exp(-1j * w * T) * c)) ** 2 * r ** 2).sum() * dr / 4 for T in Ts])


def pair_mean(g, T, nt, R=13.0, nr=3000):
    r = np.arange(1, nr + 1) * R / (nr + 1)
    dr = r[1] - r[0]
    k = np.pi * np.arange(1, nr + 1) / R
    c = r * np.exp(-r ** 2 / 4) + 0j
    c /= np.sqrt((np.abs(c) ** 2).sum() * dr)

    def pot(c):
        d = np.abs(c) ** 2 * dr
        return -g * ((np.cumsum(d) - d / 2) / r + np.cumsum((d / r)[::-1])[::-1] - d / r / 2)
    for _ in range(nt):
        c = np.exp(-.5j * T / nt * pot(c)) * c
        c = fft.idst(np.exp(-.5j * T / nt * k ** 2) * fft.dst(c, type=1), type=1)
        c = np.exp(-.5j * T / nt * pot(c)) * c
    return (np.abs(c) ** 2 * r ** 2).sum() * dr


g, Ts = 1.5, (.03, .06, .12)
a, b = pair_exact(g, Ts, 1500), pair_exact(g, Ts, 3000)
got = b + (b - a) / 3 - np.array([pair_mean(g, T, 200) for T in Ts])
pred = np.array([4 * g * (32 / 3) * np.sqrt(np.pi / 2) * g * (4 * np.pi) ** -1.5 * T ** 3.5 / (2.5 * 3.5) / 4 for T in Ts])
q = got / pred
print("     departure over the leading term at t = 0.03, 0.06, 0.12:", np.round(q, 4))
report("g6", "with -g/r the departure starts as t^(7/2) with the size computed (ratio extrapolated in sqrt(t) to t = 0)",
       abs((np.sqrt(2) * q[0] - q[1]) / (np.sqrt(2) - 1) - 1), 5e-3)

# (g7) quanta in one state on the closed leaf: in the geometry that each reads, R = 16 pi (1 - 1/n) rho
err = 0.0
for n in (2, 3, 7):
    e1, p = .6, .8                                                        # density (1 + e1 cos chi)/2 pi^2 of the places
    for chi in (.4, 1.3, 2.6):
        nu = (1 + e1 * np.cos(chi)) / (2 * np.pi ** 2)
        Gnu = 32 * np.pi / (2 * np.pi ** 2) * (1 / 6 + e1 * np.cos(chi) / 30)
        psi = (n - 1) * p * Gnu                                           # mean factor of the others
        R = (n - 1) * p * 32 * np.pi * nu / psi ** 5                      # L psi = 32 pi (density of p), R = L psi/psi^5
        rho = n * nu * 2 * p * psi / psi ** 6                             # masses 2 p psi of all n
        err = max(err, abs(R / (16 * np.pi * (1 - 1 / n) * rho) - 1))
report("g7", "closed leaf: Einstein's constraint with 1 - 1/n of the matter, in the geometry that a quantum reads", err, 1e-12)

print(f"\n{sum(ok_all)} of {len(ok_all)} checks hold.")
