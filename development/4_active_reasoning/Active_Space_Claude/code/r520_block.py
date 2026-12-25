"""R1453: from one quantum to a background. Checks of active_network, Section 3 (Propositions 2 and 3 and the paragraphs after them; until R1465 Paper II, Subsection 6.5).

Bodies at a moment of rest on the closed leaf (the unit sphere S^3) have the metric psi^4 ds^2 with psi = sum psi_i,
psi_i = p_i G(x, x_i), G = 1/(2 sin(chi/2)), the inverse of the chord (Brill and Lindquist 1963; active_network, Proposition 1).
Needs Python with NumPy, SciPy and mpmath. Runs in under a minute.
"""
import itertools
import numpy as np
from scipy import integrate, optimize, special
import mpmath as mp

rng = np.random.default_rng(697)
ok_all = []


def report(tag, text, err, tol=1e-9):
    ok = bool(err < tol)
    ok_all.append(ok)
    print(f"({tag}) {text}: {err:.2e}  {'holds' if ok else 'FAILS'}")


def sphere(n, d=4):
    v = rng.normal(size=(n, d))
    return v / np.linalg.norm(v, axis=1)[:, None]


def tf(A):
    return A - np.trace(A) / 3 * np.eye(3)


def frame(x):
    """orthonormal basis of the tangent space of S^3 at x, as rows"""
    q, _ = np.linalg.qr(np.column_stack([x, rng.normal(size=(4, 3))]))
    return q[:, 1:].T


# ---------------------------------------------------------------- curvature in terms of the shares
def ricci_flat_chart(Phi, y, h=mp.mpf(10) ** -10):
    """Ricci tensor of Phi^4 delta at y, from the metric alone (Christoffel symbols by differences, 50 digits)"""
    e = [mp.matrix([1, 0, 0]), mp.matrix([0, 1, 0]), mp.matrix([0, 0, 1])]
    g = lambda z: Phi(z) ** 4
    # for a conformally flat metric g delta: Gamma^k_ij = (d_i L delta_kj + d_j L delta_ki - d_k L delta_ij)/2, L = ln g
    L = lambda z: mp.log(g(z))

    def gam(z):
        dL = [(L(z + h * e[i]) - L(z - h * e[i])) / (2 * h) for i in range(3)]
        return [[[((dL[i] if k == j else 0) + (dL[j] if k == i else 0) - (dL[k] if i == j else 0)) / 2 for j in range(3)] for i in range(3)] for k in range(3)]
    G0 = gam(y)
    dG = []
    for l in range(3):
        Gp, Gm = gam(y + h * e[l]), gam(y - h * e[l])
        dG.append([[[(Gp[k][i][j] - Gm[k][i][j]) / (2 * h) for j in range(3)] for i in range(3)] for k in range(3)])
    R = mp.matrix(3, 3)
    for i in range(3):
        for j in range(3):
            s = mp.mpf(0)
            for k in range(3):
                s += dG[k][k][i][j] - dG[j][k][i][k]
                for l in range(3):
                    s += G0[k][k][l] * G0[l][i][j] - G0[k][j][l] * G0[l][i][k]
            R[i, j] = s
    return R


mp.mp.dps = 50
errR = errE = errP = 0.0
for n in (1, 2, 3, 4, 6):
    Y = [mp.matrix([mp.mpf(float(a)) for a in v]) for v in rng.normal(size=(n, 3))]
    p = [mp.mpf(float(a)) for a in rng.uniform(0.4, 1.6, n)]
    y = mp.matrix([mp.mpf(float(a)) for a in 2.0 + rng.normal(size=3) * 0.3])
    Phi = lambda z: sum(pi / mp.norm(z - Yi) for pi, Yi in zip(p, Y))
    R = ricci_flat_chart(Phi, y)
    Rn = np.array([[float(R[i, j]) for j in range(3)] for i in range(3)])
    scal = np.trace(Rn)
    errR = max(errR, abs(scal))
    yn, Yn, pn = np.array([float(a) for a in y]), np.array([[float(a) for a in v] for v in Y]), np.array([float(a) for a in p])
    d = yn - Yn
    r = np.linalg.norm(d, axis=1)
    psi_i = pn / r
    psi, sh = psi_i.sum(), psi_i / psi_i.sum()
    grad = -d / r[:, None] ** 2                                           # grad ln psi_i
    gl = grad - sh @ grad                                                # grad ln sigma_i
    I = np.einsum('i,ia,ib->ab', sh, gl, gl)                              # Fisher's information of the shares about the place
    errE = max(errE, np.abs(tf(Rn) + 6 * tf(I)).max())
    pairs = sum(-3 * psi_i[i] * psi_i[j] * tf(np.outer(grad[i] - grad[j], grad[i] - grad[j])) for i in range(n) for j in range(n) if i != j)
    errP = max(errP, np.abs(psi ** 2 * tf(Rn) - pairs).max() if n > 1 else np.abs(Rn).max())
report("a1", "off the bodies the scalar curvature is zero", errR, 1e-12)
report("a2", "trace-free Ricci = -6 times the trace-free Fisher information of the shares (n = 1, 2, 3, 4, 6)", errE, 1e-12)
report("a3", "psi^2 E is a sum over pairs i != j, and one body alone leaves flat space", errP, 1e-12)

# the same on the sphere itself: W(G_i, G_j) with covariant derivatives of S^3, against the chart by the conformal covariance of E
err = 0.0
for _ in range(50):
    n = 5
    Xs, p, x = sphere(n), rng.uniform(0.4, 1.6, n), sphere(1)[0]
    F = frame(x)
    d = x - Xs
    r = np.linalg.norm(d, axis=1)                                         # the chord 2 sin(chi/2)
    psi_i = p / r
    g = -(d @ F.T) / r[:, None] ** 3 * p[:, None]                          # grad psi_i on S^3
    H = [p[i] * (3 * np.outer(F @ d[i], F @ d[i]) / r[i] ** 5) for i in range(n)]    # Hessian up to its trace
    psi, gr, He = psi_i.sum(), g.sum(0), sum(H)
    E = tf(-2 * He / psi + 6 * np.outer(gr, gr) / psi ** 2)
    sh = psi_i / psi
    gl = g / psi_i[:, None] - gr / psi
    err = max(err, np.abs(E + 6 * tf(np.einsum('i,ia,ib->ab', sh, gl, gl))).max())
report("a4", "the same formula on the round sphere", err)

# masses: m_i = 2 p_i sum_j p_j G_ij, read from the far side of each throat (inversion about the body, flat chart)
err = 0.0
for _ in range(50):
    n = 4
    Xs, p = sphere(n), rng.uniform(0.4, 1.6, n)
    i = 0
    S = sum(p[j] / np.linalg.norm(Xs[i] - Xs[j]) for j in range(n) if j != i)
    # near x_i: psi = p_i/c + S + O(c) with c the chord. With r' = p_i^2/c the metric is (1 + p_i S/r')^4 dr'^2: mass 2 p_i S.
    # The mean over two opposite directions takes out the term of first order in c.
    c = 1e-4
    t = frame(Xs[i])[0]
    ang = 2 * np.arcsin(c / 2)
    psi = np.mean([sum(p[j] / np.linalg.norm(np.cos(ang) * Xs[i] + sg * np.sin(ang) * t - Xs[j]) for j in range(n)) for sg in (1, -1)])
    err = max(err, abs((psi * c / p[i] - 1) * (p[i] ** 2 / c) * 2 - 2 * p[i] * S))
report("a5", "mass of a body seen from the far side of its throat = 2 p_i times what the others contribute", err, 1e-6)

# with charge: psi^2 = chi phi, chi = a + b, phi = a - b; each has shares of its own
err = 0.0
for n in (1, 2, 4):
    Y = [mp.matrix([mp.mpf(float(a)) for a in v]) for v in rng.normal(size=(n, 3))]
    A = [mp.mpf(float(a)) for a in rng.uniform(0.6, 1.6, n)]; Bq = [a * mp.mpf(float(u)) for a, u in zip(A, rng.uniform(-0.9, 0.9, n))]
    c0, c1 = mp.mpf(1), mp.mpf('0.3')                                     # one more body, at infinity in this chart
    y = mp.matrix([mp.mpf(float(a)) for a in 2.0 + rng.normal(size=3) * 0.3])
    chi = lambda z: c0 + c1 + sum((a + b) / mp.norm(z - Yi) for a, b, Yi in zip(A, Bq, Y))
    phi = lambda z: c0 - c1 + sum((a - b) / mp.norm(z - Yi) for a, b, Yi in zip(A, Bq, Y))
    R = ricci_flat_chart(lambda z: mp.sqrt(chi(z) * phi(z)), y)
    Rn = np.array([[float(R[i, j]) for j in range(3)] for i in range(3)])
    yn, Yn = np.array([float(a) for a in y]), np.array([[float(a) for a in v] for v in Y])
    An, Bn = np.array([float(a) for a in A]), np.array([float(a) for a in Bq])
    d = yn - Yn; r = np.linalg.norm(d, axis=1); g = np.vstack([np.zeros(3), -d / r[:, None] ** 2])
    info, mean = [], []
    for sg in (1, -1):
        q = np.concatenate([[1 + sg * 0.3], (An + sg * Bn) / r]); s_ = q / q.sum(); m = s_ @ g
        info.append(np.einsum('i,ia,ib->ab', s_, g - m, g - m)); mean.append(m)
    e = mean[0] - mean[1]                                                 # the electric field, gradient of ln(chi/phi)
    psi4 = float((chi(y) * phi(y)) ** 2)
    err = max(err, abs(np.trace(Rn) - 2 * e @ e))                          # R = 2 |e|^2, the energy of the field
    err = max(err, np.abs(tf(Rn) + 3 * tf(info[0] + info[1]) + tf(np.outer(e, e))).max())
report("a6", "with charge: Ricci_0 = -3[I_+ + I_-]_0 - [e e]_0 and R = 2 e^2, so Weyl = Ricci_0 + [e e]_0 = -3[I_+ + I_-]_0", err, 1e-12)
# the factor in Gauss's equation, tested on a field whose Weyl curvature is known: Reissner and Nordstroem, eigenvalue 2(-M/r^3 + Q^2/r^4)
err = 0.0
for _ in range(50):
    M = rng.uniform(0.5, 2); Q = rng.uniform(-0.95, 0.95) * M; x = rng.uniform(1.0, 6.0)      # isotropic radius
    chi, phi = 1 + (M + Q) / (2 * x), 1 + (M - Q) / (2 * x)
    r = chi * phi * x
    I = sum((1 / f) * (1 - 1 / f) / x ** 2 for f in (chi, phi))
    err = max(err, abs((2 / 3) * (-3 * I) / (chi * phi) ** 2 - 2 * (-M / r ** 3 + Q ** 2 / r ** 4)))
report("a7", "one charged body: Weyl curvature of Reissner and Nordstroem", err)
# two bodies with b = a and b = -a: psi_+ and psi_- have one body each, so no information; the space is that of Bertotti and Robinson
y = mp.matrix([mp.mpf('0.7'), mp.mpf('-0.4'), mp.mpf('1.1')]); R = ricci_flat_chart(lambda z: mp.sqrt(1 / mp.norm(z)), y)
Rn = np.array([[float(R[i, j]) for j in range(3)] for i in range(3)]); yn = np.array([float(a) for a in y]); e = yn / (yn @ yn)
report("a8", "Bertotti and Robinson: no information and no Weyl curvature", np.abs(tf(Rn) + tf(np.outer(e, e))).max(), 1e-12)

# two bodies: Schwarzschild, isotropic about each, M/r = 2 sigma (1 - sigma), lapse 1 - 2 sigma, horizon at equal shares
err = 0.0
for _ in range(100):
    Xs, p, x = sphere(2), rng.uniform(0.4, 1.6, 2), sphere(1)[0]
    F = frame(x)
    d = x - Xs
    r = np.linalg.norm(d, axis=1)
    psi_i = p / r
    psi, s = psi_i.sum(), psi_i[0] / psi_i.sum()
    v = -(d @ F.T) / r[:, None] ** 2
    E = -6 * tf(s * (1 - s) * np.outer(v[0] - v[1], v[0] - v[1])) / psi ** 4    # in an orthonormal frame of psi^4 ds^2
    ev = np.sort(np.linalg.eigvalsh(E))
    M = 2 * p[0] * p[1] / np.linalg.norm(Xs[0] - Xs[1])
    R3 = M / ev[2]                                                        # eigenvalues (-2, 1, 1) M/R^3
    Rr = R3 ** (1 / 3)
    err = max(err, abs(ev[0] + 2 * ev[2]) / abs(ev[2]), abs(ev[1] - ev[2]) / abs(ev[2]), abs(M / Rr - 2 * s * (1 - s)),
              abs((1 - 2 * M / Rr) - (1 - 2 * s) ** 2))
report("b1", "two bodies anywhere: eigenvalues (-2, 1, 1) M/r^3, M/r = 2 s (1 - s), 1 - 2M/r = (1 - 2s)^2", err)

# rank of the information and symmetries left: 6, 3, 1, 0
def dim_open(n):
    """dimension of the group of conformal maps of S^3 that keep n bodies and their factors p_i: infinitesimally, X in so(4,1) with
    X fixing each point and with no stretch there. For n = 1 the condition on the stretch is needed; from n = 2 on it follows."""
    eta = np.diag([1., 1, 1, 1, -1])
    basis = []
    for a, b in itertools.combinations(range(5), 2):
        A = np.zeros((5, 5)); A[a, b], A[b, a] = 1, -1
        basis.append(A @ eta)                                             # so(4,1)
    Z = np.column_stack([sphere(n), np.ones(n)])
    rows = [np.concatenate([(B @ z) for z in Z]) for B in basis]           # X z_i = 0 keeps the null vector itself: place and factor
    return 10 - np.linalg.matrix_rank(np.array(rows), tol=1e-9)


dims = [dim_open(n) for n in range(1, 6)]
print("     dimension of the localizations left open by n = 1..5 bodies:", [int(d) for d in dims])
report("b2", "it is (5-n)(4-n)/2 for n = 1..4, and 0 for n = 5", float(sum(abs(a - b) for a, b in zip(dims, [6, 3, 1, 0, 0]))), 0.5)
err, minrel = 0.0, 1e9
for n in (2, 3, 4, 5):
    for _ in range(200):
        Xs, p, x = sphere(n), rng.uniform(0.4, 1.6, n), sphere(1)[0]
        F = frame(x); d = x - Xs; r = np.linalg.norm(d, axis=1); q = p / r; s = q / q.sum()
        v = -(d @ F.T) / r[:, None] ** 2; v = v - s @ v
        I = np.einsum('i,ia,ib->ab', s, v, v)
        rk = np.linalg.matrix_rank(I, tol=1e-9 * np.trace(I))
        err = max(err, abs(rk - min(n - 1, 3)))
        if n < 4: minrel = min(minrel, np.linalg.norm(tf(I)) / np.trace(I))
print(f"     smallest |trace-free part| / trace for n = 2, 3: {minrel:.4f} (at least 1/sqrt(6) = {1/np.sqrt(6):.4f})")
report("b3", "the information has the rank min(n - 1, 3)", err, 0.5)
report("b4", "so for two or three bodies the Weyl curvature vanishes nowhere", max(0.0, 1 / np.sqrt(6) - minrel), 1e-9)
# four bodies: a place without a tide exists (the center of a regular simplex of bodies in the flat chart)
V = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)
q = 1 / np.linalg.norm(V, axis=1); s = q / q.sum(); v = V / np.linalg.norm(V, axis=1)[:, None] ** 2
v = v - s @ v
report("b5", "four equal bodies at the corners of a regular tetrahedron: no tide at the center", np.abs(tf(np.einsum('i,ia,ib->ab', s, v, v))).max())

# ---------------------------------------------------------------- quanta in one state
# density nu = (1 + eps cos chi)/2 pi^2 on S^3: G nu = 32 pi (1/6 + eps cos(chi)/30)/(2 pi^2), as L = -8 Lap + 6 has the eigenvalues 6 and 30
eps = 0.6
pole = np.array([0, 0, 0, 1.0])
Gnu = lambda X: 32 * np.pi / (2 * np.pi ** 2) * (1 / 6 + eps * (X @ pole) / 30)
# check of G nu by quadrature at one place
chi0 = 0.9
x0 = np.array([np.sin(chi0), 0, 0, np.cos(chi0)])
f = lambda chi, th: (1 + eps * (np.cos(chi) * np.cos(chi0) + np.sin(chi) * np.sin(chi0) * np.cos(th))) / (2 * np.pi ** 2) / (2 * np.sin(chi / 2)) * np.sin(chi) ** 2 * np.sin(th) * 2 * np.pi
val = integrate.dblquad(f, 0, np.pi, 1e-12, np.pi, epsabs=1e-11, epsrel=1e-11)[0]
report("c0", "smooth factor G*nu on the sphere", abs(val - Gnu(x0)), 1e-8)
# mean of the total mass of n quanta placed independently, against n(n-1) and against the smooth value n^2
pair = 2 * integrate.quad(lambda c: (1 + eps * np.cos(c)) / (2 * np.pi ** 2) * 32 * np.pi / (2 * np.pi ** 2) * (1 / 6 + eps * np.cos(c) / 30) * 4 * np.pi * np.sin(c) ** 2, 0, np.pi)[0]
def sample(N):
    out = []
    while sum(map(len, out)) < N:
        v = sphere(2 * N); out.append(v[rng.uniform(0, 1 + eps, 2 * N) < 1 + eps * v[:, 3]])
    return np.concatenate(out)[:N]
rel = []
for n in (2, 3, 5):
    N = 400000
    X = sample(N * n).reshape(N, n, 4)
    tot = np.zeros(N)
    for i in range(n):
        for j in range(n):
            if i != j: tot += 2 / np.linalg.norm(X[:, i] - X[:, j], axis=1)
    m, se = tot.mean() / (n ** 2 * pair), tot.std() / np.sqrt(N) / (n ** 2 * pair)
    rel.append(abs(m - (1 - 1 / n)) / se)
    print(f"     n = {n}: total mass / smooth value = {m:.4f} +- {se:.4f}, 1 - 1/n = {1 - 1/n:.4f}")
report("c1", "mean mass of n quanta in one state = (1 - 1/n) of the smooth value (largest deviation in standard errors)", max(rel), 4.0)
# a number that varies: the factor is <n(n-1)>/<n>^2, one for a wave (Poisson)
lam, ns = 1.7, np.arange(0, 80)
P = np.exp(-lam) * lam ** ns / special.factorial(ns)
report("c2", "a wave (Poisson number) has <n(n-1)> = <n>^2 at any brightness", abs((P * ns * (ns - 1)).sum() - (P * ns).sum() ** 2), 1e-12)
# light: squared rest mass of n photons in one state, by full enumeration over a finite list of momenta
k = rng.normal(size=(5, 3)); w = rng.uniform(size=5); w /= w.sum()
P4 = np.column_stack([np.linalg.norm(k, axis=1), k])
mink = lambda a: a[0] ** 2 - a[1:] @ a[1:]
err = 0.0
for n in (1, 2, 3, 4):
    mean = sum(np.prod(w[list(c)]) * mink(P4[list(c)].sum(0)) for c in itertools.product(range(5), repeat=n))
    err = max(err, abs(mean - (1 - 1 / n) * mink(n * (w @ P4))))
report("c3", "light: <M^2> of n photons in one state = (1 - 1/n) of that of the wave", err)

# the trace-free curvature: the mean over one place of [grad grad G]_0 is [grad grad (G*nu)]_0 as a principal value (angles first),
# so the mean of a pair is the quadratic form of the smooth factor. Density with harmonics of degree 0, 1 and 2: eigenvalues 6, 30, 70 of L
eps, dlt, chi0 = 0.5, 0.25, 0.8
x0 = np.array([np.sin(chi0), 0, 0, np.cos(chi0)]); F = frame(x0); gp = F @ pole
ct, wt = np.polynomial.legendre.leggauss(24); ph = np.linspace(0, 2 * np.pi, 48, endpoint=False)
om = np.array([[np.sqrt(1 - c * c) * np.cos(f), np.sqrt(1 - c * c) * np.sin(f), c] for c in ct for f in ph]); wo = np.repeat(wt, len(ph)) * 2 * np.pi / len(ph)
xc, wc = np.polynomial.legendre.leggauss(80); xc, wc = (xc + 1) * np.pi / 2, wc * np.pi / 2
A = np.zeros((3, 3))
for chi, wchi in zip(xc, wc):
    y = np.cos(chi) * x0 + np.sin(chi) * om @ F; cy = y @ pole
    nu = (1 + eps * cy + dlt * (4 * cy ** 2 - 1)) / (2 * np.pi ** 2)
    ang = np.einsum('q,q,qa,qb->ab', wo, nu, om, om)
    A += wchi * np.sin(chi) ** 2 * 3 * np.sin(chi) ** 2 / (2 * np.sin(chi / 2)) ** 5 * tf(ang)
report("c4", "principal value of the mean Hessian = Hessian of the smooth factor", np.abs(A - 16 / np.pi * dlt / 70 * 8 * tf(np.outer(gp, gp))).max(), 1e-10)

# ---------------------------------------------------------------- one half
# (d1) the mean over the leaf of ln|<T,Z>|^2 is ln|<T,T0>|^2
err = 0.0
for rho in (0.3, 1.0, 2.0):
    v = integrate.dblquad(lambda ph, s: np.log(abs(np.cosh(rho) - np.sinh(rho) * np.sqrt(s) * np.exp(1j * ph)) ** 2) / (2 * np.pi), 0, 1, 0, 2 * np.pi, epsabs=1e-10)[0]
    err = max(err, abs(v - np.log(np.cosh(rho) ** 2)))
report("d1", "an even rest acts on the selection as one object at T0", err, 1e-7)
# (d2) the reference selected by a node with the share w against it, by minimization over all references
err = 0.0
def cost(u, w):
    z = np.array([u[0] + 1j * u[1], u[2] + 1j * u[3]]); q = 1 - np.vdot(z, z).real
    if q <= 0: return 1e6
    return w * np.log(abs(1 - z[0]) ** 2 / q) + (1 - w) * np.log(1 / q)
for w in (0.1, 0.25, 1 / 3, 0.45):
    best = min((optimize.minimize(cost, rng.normal(size=4) * 0.2, args=(w,), method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-15, maxiter=20000, maxfev=20000)) for _ in range(3)), key=lambda o: o.fun)
    z = np.linalg.norm(best.x)
    err = max(err, abs((1 - z) / (1 + z) - (1 - 2 * w)), np.abs(best.x[1:]).max())
report("d2", "exp(-2 rho) = 1 - 2w, on the geodesic toward the node", err, 1e-5)
# (d3) the same function in the field of a body
err = 0.0
for _ in range(200):
    M = rng.uniform(0.5, 2); Q = rng.uniform(-1, 1) * M * 0.99; dl = np.sqrt(M * M - Q * Q)
    r = M + dl + rng.exponential(3) + 1e-3
    N = r * r - 2 * M * r + Q * Q
    rho = np.arccosh((r - M) / np.sqrt(N))
    w = dl / (r - M + dl)
    err = max(err, abs(np.exp(-2 * rho) - (1 - 2 * w)))
for _ in range(100):
    M = rng.uniform(0.5, 2); r = 2 * M + rng.exponential(3) + 1e-3
    err = max(err, abs(np.exp(-2 * np.arccosh((r - M) / np.sqrt(r * r - 2 * M * r))) - (1 - 2 * M / r)))
report("d3", "in the field of a body: w = M/r if neutral, w/(1-w) = sqrt(M^2-Q^2)/(r-M) in general", err, 1e-7)

# (e) volume of the references that a node of weight k and a background of weight B at T0 leave open
def V(k, B):
    return np.pi ** 2 * special.gamma(B + k - 2) * special.gamma(B - k) / special.gamma(B) ** 2
err = 0.0
for k, B in ((0, 4.0), (1, 3.5), (2, 4.0), (3, 6.0), (3, 4.5), (2.5, 5.2)):
    s = k + B - 3
    g = lambda ph, r: r * (1 - r * r) ** (s + 1) * (1 - 2 * r * np.cos(ph) + r * r) ** (-k)
    num = np.pi / (s + 1) * 2 * integrate.dblquad(g, 0, 1, 0, np.pi, epsabs=1e-10, epsrel=1e-9)[0]
    err = max(err, abs(num / V(k, B) - 1))
report("e1", "volume = pi^2 Gamma(B+k-2) Gamma(B-k) / Gamma(B)^2", err, 1e-6)
report("e2", "a node of weight two (spin one half) leaves it as it is", max(abs(V(2, B) / V(0, B) - 1) for B in (2.5, 4, 7.3)))
report("e3", "simple pole at one half", max(abs((B - k) * V(k, B) / (np.pi ** 2 * special.gamma(2 * k - 2) / special.gamma(k) ** 2) - 1) for k in (2, 3) for B in (k + 1e-7,)), 1e-5)
print("     one photon among n in one state, V/pi^2 for n = 3, 4, 5, 6:", [round(float(V(3, 3 * (n - 1)) / np.pi ** 2), 6) for n in (3, 4, 5, 6)])
print("     n photons in the lowest wave of one reference, V_n/V_1 for n = 1..5:", [f"1/{(3*n-1)*(3*n-2)//2}" for n in range(1, 6)])
v_n = [integrate.quad(lambda t: 2 * np.pi ** 2 * np.sinh(t) ** 3 * np.cosh(t) * np.cosh(t) ** (-2 * 3 * n), 0, 40)[0] for n in range(1, 5)]
report("e4", "volume for n photons in the lowest wave = pi^2/((3n-1)(3n-2))", max(abs(a * (3 * n - 1) * (3 * n - 2) / np.pi ** 2 - 1) for n, a in enumerate(v_n, 1)), 1e-8)

# (f) the action of the leaf with its phase circles: u_T = 1/|<T,Z>| solves -Lap_H u + u = u^3, with one volume for all references
def u_T(z, rho):
    return 1 / abs(np.cosh(rho) - np.sinh(rho) * z[0])
err = 0.0
for _ in range(40):
    q = rng.normal(size=4); q /= np.linalg.norm(q); z = np.array([q[0] + 1j * q[1], q[2] + 1j * q[3]]); rho = rng.uniform(0.1, 1.2)
    zt = np.array([-np.conj(z[1]), np.conj(z[0])]); h = 1e-3; lap = 0.0     # the two unit directions across the phase circle
    for d in (zt, 1j * zt):
        f = [u_T(np.cos(m * h) * z + np.sin(m * h) * d, rho) for m in (-2, -1, 0, 1, 2)]
        lap += (-f[0] + 16 * f[1] - 30 * f[2] + 16 * f[3] - f[4]) / (12 * h * h)
    u = u_T(z, rho); err = max(err, abs(-lap + u - u ** 3))
report("f1", "every reference solves the equation of the functional of Jerison and Lee", err, 1e-6)
vol = [integrate.dblquad(lambda f, r2: abs(np.cosh(r) - np.sinh(r) * np.sqrt(r2) * np.exp(1j * f)) ** -4 / (2 * np.pi), 0, 1, 0, 2 * np.pi, epsabs=1e-10)[0] for r in (0.0, 0.5, 1.5)]
report("f2", "and has the same volume, so the same value", max(abs(v - 1) for v in vol), 1e-7)

print(f"\n{sum(ok_all)} of {len(ok_all)} checks hold.")
