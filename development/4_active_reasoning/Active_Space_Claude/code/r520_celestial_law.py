#!/usr/bin/env python3
"""r520 -- the law of a leaf that keeps its volume, written in the celestial space, and in time (Paper III, Subsections 3.2 and 4.3).

  1  the gnomonic chart: inverse metric, connection, volume of the leaf in it;
  2  the plain second derivatives of phi = s Phi are the tidal tensor of the leaf, for every function Phi;
  3  the field equation in the celestial space: a point mass, and several masses at random places;
  4  motion in the celestial time: a body among several masses, on the leaf and in the celestial space;
  5  light: the ray among the same masses against the motion with twice the potential;
  6  the equations in time: the force that holds the volume is conserved when K = 0, and the equation for the rate of clocks;
  7  a body inside a galaxy: the three terms that Poisson's equation lacks, the stretch of a small body, the picture about the body itself;
  8  a picture for every leaf: ratios of the four odd modes of the operator of the leaf, the gnomonic one on a round leaf;
  9  the one weight and the one constant whose equation in the celestial space has no terms of lower order;
 10  an orbit that crosses the equator: out along a line, back along the same line from its other end, mirrored, under one equation;
 11  two leaves that become one (Paper IV): areas, speeds, volumes, the space of views, two axes at random;
 12  the action of weak fields and bodies in the celestial space;
 13  the exact law in the celestial space, on leaves that are far from round, with strong matter; sizes in a galaxy like ours.

Usage: python r520_celestial_law.py            (needs NumPy, SciPy and SymPy; about a minute)
"""
import math
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def chart():
    print('1. the gnomonic chart, radius of the leaf l')
    x = sp.symbols('x1:4', real=True)
    l = sp.symbols('l', positive=True)
    s2 = 1 + sum(a * a for a in x) / l ** 2
    h = sp.Matrix(3, 3, lambda i, j: (sp.KroneckerDelta(i, j) - x[i] * x[j] / (l ** 2 * s2)) / s2)
    # the same from the embedding X = l (1, x/l)/s in four dimensions
    X = [l / sp.sqrt(s2)] + [a / sp.sqrt(s2) for a in x]
    e = sp.Matrix(3, 3, lambda i, j: sum(sp.diff(c, x[i]) * sp.diff(c, x[j]) for c in X))
    print('   metric from the embedding:', sp.simplify(e - h) == sp.zeros(3))
    hi = sp.Matrix(3, 3, lambda i, j: s2 * (sp.KroneckerDelta(i, j) + x[i] * x[j] / l ** 2))
    print('   inverse metric s^2 (delta + x x/l^2):', sp.simplify(h * hi - sp.eye(3)) == sp.zeros(3))
    G = [[[sp.simplify(sum(hi[i, m] * (sp.diff(h[m, j], x[k]) + sp.diff(h[m, k], x[j]) - sp.diff(h[j, k], x[m])) for m in range(3)) / 2) for k in range(3)] for j in range(3)] for i in range(3)]
    ln = sp.log(s2) / 2
    ok = all(sp.simplify(G[i][j][k] + sp.KroneckerDelta(i, j) * sp.diff(ln, x[k]) + sp.KroneckerDelta(i, k) * sp.diff(ln, x[j])) == 0 for i in range(3) for j in range(3) for k in range(3))
    print('   connection -(delta^i_j d_k + delta^i_k d_j) ln s:', ok, '| volume element s^-4:', sp.simplify(h.det() * s2 ** 4) == 1)
    return x, l, s2, h, hi, G


def hessian(x, l, s2, h, hi, G):
    print('2. d_i d_j (s Phi) = s (nabla_i nabla_j Phi + h_ij Phi/l^2) for an arbitrary function Phi')
    F = sp.Function('Phi')(*x)
    s = sp.sqrt(s2)
    ok = True
    for i in range(3):
        for j in range(i, 3):
            left = sp.diff(s * F, x[i], x[j])
            right = s * (sp.diff(F, x[i], x[j]) - sum(G[k][i][j] * sp.diff(F, x[k]) for k in range(3)) + h[i, j] * F / l ** 2)
            ok &= sp.simplify(left - right) == 0
    print('   all components:', ok)


F3 = lambda c: (2 * c * c - 1) / np.sqrt(np.clip(1 - c * c, 1e-300, None))                 # cos 2x/sin x of the cosine of the angle
dF3 = lambda c: (4 * c * (1 - c * c) + c * (2 * c * c - 1)) / np.clip(1 - c * c, 1e-300, None) ** 1.5


def masses(n=5, seed=11):
    rng = np.random.default_rng(seed)
    q = rng.normal(size=(n, 4))
    q[0] = (1, 0.02, -0.01, 0.03)
    return q / np.linalg.norm(q, axis=1)[:, None], np.concatenate([[1.0], rng.uniform(0.02, 0.2, n - 1)])


def potential(p, Q, m):
    """Phi at the points p of the unit leaf, G = l = 1, and its gradient in four dimensions (not yet projected)."""
    c = p @ Q.T
    return -(F3(c) * m).sum(-1), -((dF3(c) * m)[..., None] * Q).sum(-2)


def field():
    print('3. the field equation (delta_ij + x_i x_j/l^2) d_i d_j phi = 4 pi G rho/s')
    R, l, M = sp.symbols('R l M', positive=True)
    s = sp.sqrt(1 + R ** 2 / l ** 2)
    phi = -M / R + M * R / l ** 2
    print('   one mass at the center, phi = -M/R + M R/l^2: left side away from it', sp.simplify(sp.diff(phi, R, 2) + 2 * sp.diff(phi, R) / R + R ** 2 / l ** 2 * sp.diff(phi, R, 2)))
    t = sp.symbols('t', positive=True)
    v2 = sp.simplify((R * s ** 2 * sp.diff(phi / s, R)).subs(R, t * l) - M / l * (1 + 3 * t ** 2) / (t * sp.sqrt(1 + t ** 2)))
    print('   its circular speed R s^2 d(phi/s)/dR is the law of the point mass:', v2 == 0)
    Q, m = masses()
    rng, worst = np.random.default_rng(5), 0.0
    for _ in range(40):
        x0, e = rng.normal(size=3) * 1.2, 1e-3
        f = lambda x: (lambda s: s * potential(np.concatenate([[1.0], x]) / s, Q, m)[0])(math.sqrt(1 + x @ x))
        H = np.zeros((3, 3))
        I = np.eye(3) * e
        for i in range(3):
            for j in range(3):
                H[i, j] = (f(x0 + I[i] + I[j]) - f(x0 + I[i] - I[j]) - f(x0 - I[i] + I[j]) + f(x0 - I[i] - I[j])) / (4 * e * e)
        worst = max(worst, abs(np.trace(H) + x0 @ H @ x0) / np.abs(H).max())
    print('   five masses at random places, 40 random points between them: |left side| over the largest second derivative at most %.1e' % worst)


def motion():
    print('4. a body among the five masses, on the leaf in the time t and in the celestial space in the time tau, d tau = s^2 dt')
    Q, m = masses()

    def leaf(t, y, g=1.0):
        q, v = y[:4], y[4:]
        a = -g * potential(q, Q, m)[1]
        return np.concatenate([v, a - (a @ q) * q - (v @ v) * q])

    def sky(t, y, g=1.0):
        x, u = y[:3], y[3:6]
        s2 = 1 + x @ x
        s = math.sqrt(s2)
        p, d = potential(np.concatenate([[1.0], x]) / s, Q, m)
        # d Phi/dx^i from the gradient in four dimensions
        dq0, dq = -x / s2 / s, np.eye(3) / s - np.outer(x, x) / s2 / s
        gr = d[0] * dq0 + dq @ d[1:]
        return np.concatenate([u, -g * (gr + x * (x @ gr)) / s2, [1 / s2]])               # the last entry is dt/d tau
    q = np.array([1.0, 0.35, 0.1, -0.2])
    q /= np.linalg.norm(q)
    v = np.array([0.0, -0.4, 1.3, 0.5])
    v -= (v @ q) * q
    x0, u0 = q[1:] / q[0], q[0] * v[1:] - v[0] * q[1:]
    B = solve_ivp(sky, (0, 6), np.concatenate([x0, u0, [0.0]]), rtol=1e-11, atol=1e-12, dense_output=True)
    tau = np.linspace(0, 6, 60)
    y = B.sol(tau)
    A = solve_ivp(leaf, (0, y[6, -1] * 1.0001), np.concatenate([q, v]), rtol=1e-11, atol=1e-12, dense_output=True).sol(y[6])
    print('   place in the celestial space, largest difference %.1e over radii up to %.2f l' % (np.abs(A[1:4] / A[0] - y[:3]).max(), np.linalg.norm(y[:3], axis=0).max()))
    free = solve_ivp(lambda t, y: sky(t, y, 0.0), (0, 6), np.concatenate([x0, u0, [0.0]]), rtol=1e-11, atol=1e-12).y
    print('   without masses: straight and uniform to %.1e' % np.abs(free[:3, -1] - x0 - 6 * u0).max())
    return Q, m, sky, x0, u0


def light(Q, m, sky, x0, u0):
    print('5. a ray of light in -(1 + 2 Phi) dt^2 + (1 - 2 Phi) h against the motion with 2 Phi at the speed of light')
    q = np.concatenate([[1.0], x0]) / math.sqrt(1 + x0 @ x0)

    def ray(t, y, e):
        q, v = y[:4], y[4:]                                                                   # unit speed on the leaf; geodesic of (1 - 4 e Phi) h
        a = -2 * e * potential(q, Q, m)[1]
        a = a - (a @ q) * q
        return np.concatenate([v, a - (a @ v) * v - q])
    d = np.array([0.0, 0.3, 1.0, 0.2])
    d -= (d @ q) * q
    d /= np.linalg.norm(d)
    out = []
    for e in (1e-3, 1e-4, 1e-5):
        w = solve_ivp(lambda t, y: ray(t, y, e), (0, 1.0), np.concatenate([q, d]), rtol=1e-12, atol=1e-13).y[:, -1]
        z = solve_ivp(lambda t, y: sky(t, y, 2 * e), (0, 40.0), np.concatenate([x0, q[0] * d[1:] - d[0] * q[1:], [0.0]]), rtol=1e-12, atol=1e-13, dense_output=True,
                      events=None)
        X = w[1:4] / w[0]
        tt = np.linspace(0, 40, 200001)
        P = z.sol(tt)[:3]
        i = int(np.argmin(np.linalg.norm(P - X[:, None], axis=0)))
        u = z.sol(tt[i])[3:6]
        gap = np.linalg.norm((X - P[:, i]) - ((X - P[:, i]) @ u) * u / (u @ u))
        s0 = solve_ivp(lambda t, y: ray(t, y, 0.0), (0, 1.0), np.concatenate([q, d]), rtol=1e-12, atol=1e-13).y[:, -1]
        bend = np.linalg.norm(X - s0[1:4] / s0[0])
        out.append((e, bend, gap / bend))
    print('   ' + '; '.join('masses times %.0e: bent by %.1e l, the two paths apart by %.0e of that' % o for o in out))


def in_time():
    print('6. the leaf in time, metric -N^2 dt^2 + A^2 dx^2 + B^2 dOmega^2 with N, A, B of t and x, c = 1')
    t, x, th, ph = sp.symbols('t x theta phi', real=True)
    N, A, B = (sp.Function(n, positive=True)(t, x) for n in 'NAB')
    lam = sp.Function('lambda')(t)
    X = (t, x, th, ph)
    g = sp.diag(-N ** 2, A ** 2, B ** 2, B ** 2 * sp.sin(th) ** 2)
    gi = g.inv()
    Ga = [[[sum(gi[i, m] * (sp.diff(g[m, j], X[k]) + sp.diff(g[m, k], X[j]) - sp.diff(g[j, k], X[m])) for m in range(4)) / 2 for k in range(4)] for j in range(4)] for i in range(4)]
    K = -(sp.diff(A, t) / A + 2 * sp.diff(B, t) / B) / N                                        # minus the divergence of the normal
    P = sp.diag(0, A ** 2, B ** 2, B ** 2 * sp.sin(th) ** 2) * lam / N
    Pu = gi * P                                                                                 # P^mu_nu
    div = [sp.simplify(sum(sp.diff(Pu[m, n], X[m]) for m in range(4)) + sum(Ga[m][m][k] * Pu[k, n] for m in range(4) for k in range(4)) - sum(Ga[k][m][n] * Pu[m, k] for m in range(4) for k in range(4))) for n in range(4)]
    print('   divergence of (lambda/N) h: (%s) so it vanishes when K = 0' % ', '.join(str(sp.simplify(d / (lam * K))) if d != 0 else '0' for d in div))
    Ric = lambda j, k: sum(sp.diff(Ga[i][j][k], X[i]) - sp.diff(Ga[i][j][i], X[k]) + sum(Ga[i][i][m] * Ga[m][j][k] - Ga[i][k][m] * Ga[m][j][i] for m in range(4)) for i in range(4))
    Rnn = Ric(0, 0) / N ** 2
    KK = ((sp.diff(A, t) / A) ** 2 + 2 * (sp.diff(B, t) / B) ** 2) / N ** 2
    D2N = sp.diff(B ** 2 * sp.diff(N, x) / A, x) / (A * B ** 2)
    print('   R_nn = D^2 N/N + dK/dt/N - K_ij K^ij:', sp.simplify(Rnn - (D2N / N + sp.diff(K, t) / N - KK)) == 0)
    print('   with the equations of Einstein R_nn = 4 pi G (rho + S_total) - Lambda, S_total = S + 3 lambda/N, and K = 0:  D^2 N = N (4 pi G (rho + S) + K_ij K^ij - Lambda) + 12 pi G lambda')
    l, G, r, L, f = sp.symbols('l G rho Lambda Phi', positive=True)
    lam0 = 1 / (4 * sp.pi * G * l ** 2)
    print('   the round leaf at rest, N = 1, Lambda = 3/l^2, lambda = 1/(4 pi G l^2): right side', sp.simplify(-3 / l ** 2 + 12 * sp.pi * G * lam0), '; next order: D^2 Phi = 4 pi G rho - (3/l^2) Phi')


def inside(l=20.8, R0=8.178):
    print('7. a body inside a galaxy: the Sun on the leaf of our galaxy, l = %.1f kpc, R = %.2f kpc' % (l, R0))
    f = lambda c: float(F3(np.array(c)))
    a = R0 / l
    s0 = math.sqrt(1 + a * a)
    xs = np.array([a, 0.0, 0.0])
    lift = lambda x: np.concatenate([[1.0], x]) / math.sqrt(1 + x @ x)
    Phi = lambda x: -f(lift(x) @ lift(xs))
    rng, worst = np.random.default_rng(1), 0.0
    for _ in range(30):
        x0, e = xs + 0.25 * rng.normal(size=3), 1e-3
        I = np.eye(3) * e
        H = np.array([[(Phi(x0 + I[i] + I[j]) - Phi(x0 + I[i] - I[j]) - Phi(x0 - I[i] + I[j]) + Phi(x0 - I[i] - I[j])) / (4 * e * e) for j in range(3)] for i in range(3)])
        g = np.array([(Phi(x0 + I[i]) - Phi(x0 - I[i])) / (2 * e) for i in range(3)])
        s2 = 1 + x0 @ x0
        worst = max(worst, abs(np.trace(H) + (x0 @ x0) * np.trace(H) + s2 * (x0 @ H @ x0) + 2 * s2 * (x0 @ g) + 3 * Phi(x0)) / np.abs(H).max())
    print('   flat Laplacian plus the three terms of ruler, connection and volume, at 30 points around it: at most %.0e of the largest second derivative' % worst)

    def reach(d):
        lo, hi = 1e-7, 0.3
        for _ in range(90):
            m = 0.5 * (lo + hi)
            lo, hi = (m, hi) if Phi(xs + m * d) < -1e3 else (lo, m)
        return lo * 1e3
    print('   level surface of its potential in the picture of the galaxy: %.3f along the radius, %.3f across; s^2 = %.3f, s = %.3f' % (reach(np.array([1.0, 0, 0])), reach(np.array([0, 1.0, 0])), s0 ** 2, s0))
    y = lambda x: np.array([(x[0] - a) / (1 + a * x[0]), x[1] * s0 / (1 + a * x[0]), x[2] * s0 / (1 + a * x[0])])
    d = max(abs(np.linalg.norm(y(x)) - math.tan(math.acos(lift(x) @ lift(xs)))) for x in (xs + 0.3 * rng.normal(size=(20, 3))))
    print('   about the Sun itself, y = projective map of x: |y| = tan of the angle from the Sun, to %.0e' % d)
    print('   its own correction (11/6) r^2/l^2: %.1e at the Earth' % (11 / 6 * (1.495979e11 / (l * 3.0857e19)) ** 2))
    G, c = 4.30091e-6, 299792.458
    lm = math.sqrt(35 * G * 1.2e11 / (c * 0.07))
    print('   Andromeda, 1.2e11 Msun, l = %.1f kpc: a round cluster in the plane of the sky at 40, 60, 100 kpc would be longer along the radius by %s' % (lm, ', '.join('%.2f' % math.sqrt(1 + (R / lm) ** 2) for R in (40, 60, 100))))


def four_clocks():
    print('8. a picture for every leaf: ratios of the four odd modes next to zero of the operator of the leaf, D^2 + Lambda - K_ij K^ij; G = l = 1, K_ij = 0')
    x, w = np.polynomial.legendre.leggauss(400)
    x, w = 0.25 * np.pi * (x + 1), 0.25 * np.pi * w                                            # 0 to pi/2, one half of the leaf of lifts
    n = 14
    vol = 2 * np.pi ** 2
    for eps in (3e-2, 1e-2, 1e-3):
        # an even deformation U with mean zero: harmonics of degree 2 and 4, a lump at the two poles, and the matter that makes it
        z = lambda k: np.sin((k + 1) * x) / np.sin(x)
        U = eps * (z(2) + 0.5 * z(4)) / 5.5
        src = -(-(8 - 3) * eps * z(2) / 5.5 - (24 - 3) * eps * 0.5 * z(4) / 5.5) / (4 * np.pi)    # -(Delta + 3) U/(4 pi)
        c = -src.min()                                                                        # density at least zero
        rho, dL = src + c, -8 * np.pi * c
        dv = lambda g: 2 * np.sum(w * g * 4 * np.pi * np.sin(x) ** 2)                            # both halves
        M = dv(rho)
        M00, M11 = dv(rho * np.cos(x) ** 2), dv(rho * np.sin(x) ** 2) / 3
        out = []
        for L in (0, 1):
            B = np.array([(np.cos(x) if L == 0 else np.sin(x)) * np.cos(2 * j * x) for j in range(n)])
            dB = np.array([(-np.sin(x) if L == 0 else np.cos(x)) * np.cos(2 * j * x) - 2 * j * (np.cos(x) if L == 0 else np.sin(x)) * np.sin(2 * j * x) for j in range(n)])
            e = np.exp(U)
            m = w * np.sin(x) ** 2
            A = -(dB * (m * e)) @ dB.T - (B * (w * e * L * (L + 1))) @ B.T + (B * (m * e ** 3 * (3 + dL))) @ B.T
            Q = (B * (m * e ** 3)) @ B.T
            from scipy.linalg import eigh
            mu, V = eigh(A, Q)
            i = int(np.argmin(np.abs(mu)))
            out.append((mu[i], V[:, i], np.sort(np.abs(mu))[1]))
        chi = np.radians([10, 30, 50, 70, 85])
        N0 = sum(v * np.cos(chi) * np.cos(2 * j * chi) for j, v in enumerate(out[0][1]))
        N1 = sum(v * np.sin(chi) * np.cos(2 * j * chi) for j, v in enumerate(out[1][1]))
        r = N1 / N0 / np.tan(chi)
        r = r / r[0]
        print('   deformation %.0e: modes %.2e and %.2e (three times), next one %.0f; to first order %.2e and %.2e; picture over tan at 30, 50, 70, 85 degrees, scaled at 10: %s'
              % (eps, out[0][0], out[1][0], min(out[0][2], out[1][2]), -16 * np.pi / vol * (M - 2 * M00), -16 * np.pi / vol * (M - 2 * M11), ' '.join('%.4f' % q for q in r[1:])))


def one_weight():
    """A function of weight k on the sphere is, in the chart, g = s^k Phi, the homogeneous function x0^k g(x/x0) at x0 = 1. The Laplacian of R^4 on
    it is s^(k-2) (Delta + k(k+2)) Phi. Checked on a general quadratic g at a general point, which settles a second-order identity."""
    print('9. which weight has an equation with nothing but plain second derivatives in the celestial space')
    k, x0 = sp.symbols('k x0', positive=True)
    x = sp.symbols('x1:4', real=True)
    c = sp.symbols('c0:10', real=True)
    mono = [1, *x, *[x[i] * x[j] for i in range(3) for j in range(i, 3)]]
    g = sum(a * m for a, m in zip(c, mono))
    F = x0 ** k * g.subs({v: v / x0 for v in x}, simultaneous=True)
    lap = (sp.diff(F, x0, 2) + sum(sp.diff(F, v, 2) for v in x)).subs(x0, 1)
    second = sum(((1 if i == j else 0) + x[i] * x[j]) * sp.diff(g, x[i], x[j]) for i in range(3) for j in range(3))
    first = sum(v * sp.diff(g, v) for v in x)
    print('   Laplacian of R^4 = (delta^ij + x^i x^j) d_i d_j g - 2(k-1) x^i d_i g + k(k-1) g:', sp.simplify(sp.expand(lap - (second - 2 * (k - 1) * first + k * (k - 1) * g))) == 0)
    print('   the terms of lower order vanish at k =', sp.solve([-2 * (k - 1), k * (k - 1)], k), 'alone, the weight of a leaf that keeps its volume')
    # any constant kappa in (Delta + kappa) Phi = 4 pi G rho and any positive factor f, Phi = g/f, l = 1
    ss = sp.sqrt(1 + sum(v ** 2 for v in x))
    hu = sp.Matrix(3, 3, lambda i, j: ss ** 2 * ((1 if i == j else 0) + x[i] * x[j]))
    Gam = lambda i, j, m: -((1 if i == j else 0) * sp.diff(sp.log(ss), x[m]) + (1 if i == m else 0) * sp.diff(sp.log(ss), x[j]))
    contr = [sp.simplify(sum(hu[j, m] * Gam(i, j, m) for j in range(3) for m in range(3)) + 2 * sum(hu[i, j] * sp.diff(sp.log(ss), x[j]) for j in range(3))) for i in range(3)]
    print('   h^jk Gamma^i_jk = -2 h^ij d_j ln s:', contr == [0, 0, 0], '; so the terms of first order in g = f Phi vanish for f = s alone')
    kap = sp.Symbol('kappa')
    Phi = sum(a * m for a, m in zip(c, mono)) / ss                                                # f = s: Phi = g/s with g a general quadratic
    D1 = [sp.diff(Phi, v) for v in x]
    lapPhi = sum(hu[i, j] * (sp.diff(Phi, x[i], x[j]) - sum(Gam(m, i, j) * D1[m] for m in range(3))) for i in range(3) for j in range(3))
    rest = sp.simplify(ss ** -1 * (lapPhi + kap * Phi) - second - (kap - 3) / ss ** 2 * g)
    print('   (Delta + kappa) Phi / s = (delta^ij + x^i x^j) d_i d_j g + (kappa - 3) g/s^2:', rest == 0, '; so only kappa = 3, the held volume, leaves second derivatives alone')
    # the same on the sphere, for a function that is no solution: Phi = exp(a.q), Delta Phi from the trace of its covariant second derivative
    rng = np.random.default_rng(5)
    a, worst = rng.normal(size=4) * 0.7, 0.0
    for kk in (-1, 0, 1, 2):
        for _ in range(6):
            y, e = rng.normal(size=3), 2e-3
            sf = lambda z: math.sqrt(1 + z @ z)
            Ph = lambda z: math.exp(a @ (np.concatenate([[1.0], z]) / sf(z)))
            G = lambda z: sf(z) ** kk * Ph(z)
            I = np.eye(3) * e
            H = np.array([[(G(y + I[i] + I[j]) - G(y + I[i] - I[j]) - G(y - I[i] + I[j]) + G(y - I[i] - I[j])) / (4 * e * e) for j in range(3)] for i in range(3)])
            D = np.array([(G(y + I[i]) - G(y - I[i])) / (2 * e) for i in range(3)])
            q = np.concatenate([[1.0], y]) / sf(y)
            lapS = Ph(y) * (a @ a - (a @ q) ** 2 - 3 * (a @ q))                                   # Delta exp(a.q) on the unit sphere
            left = np.trace(H) + y @ H @ y - 2 * (kk - 1) * (y @ D) + kk * (kk - 1) * G(y)
            worst = max(worst, abs(left - sf(y) ** (kk - 2) * (lapS + kk * (kk + 2) * Ph(y))) / max(1, abs(left)))
    print('   the same against the sphere for a function that solves nothing, weights -1, 0, 1, 2: %.0e' % worst)


def hands():
    """An orbit that crosses the equator of the leaf, read in the celestial space. G = M = l = 1, Phi = -F3. On the sphere q'' = -grad Phi - |q'|^2 q;
    in the celestial space d2x/dtau2 = -(delta + x x) grad Phi/s^2 on either side, with s = 1/q0 of either sign."""
    from scipy.integrate import solve_ivp
    print('10. the hand of an orbit: a body that runs out to infinity in the celestial space')
    dF = lambda c: -math.cos(c) * (1 + 2 * math.sin(c) ** 2) / math.sin(c) ** 2                        # dF3/dchi
    L2, ex = 2.0, 0.30
    E = 1 + L2 / 2 + ex
    Lz = math.sqrt(L2)
    V = lambda c: L2 / (2 * math.sin(c) ** 2) - 1 / math.sin(c) + 2 * math.sin(c)
    lo, hi = 1e-3, 0.8
    for _ in range(200):
        m = 0.5 * (lo + hi)
        lo, hi = (m, hi) if V(m) > E else (lo, m)
    cp = 0.5 * (lo + hi)                                                                             # pericenter

    def rhs(t, y):
        q, v = y[:3], y[3:]
        c = math.acos(max(-1, min(1, q[0])))
        g = np.array([-math.sin(c), math.cos(c) * q[1] / math.sin(c), math.cos(c) * q[2] / math.sin(c)])     # d q/d chi
        return np.concatenate([v, dF(c) * g - (v @ v) * q])                                           # -grad Phi = dF3/dchi along d q/d chi
    q0 = np.array([math.cos(cp), math.sin(cp), 0.0])
    v0 = np.array([0.0, 0.0, Lz / math.sin(cp)])
    ev = lambda t, y: y[0]
    sol = solve_ivp(rhs, (0, 40), np.concatenate([q0, v0]), rtol=1e-11, atol=1e-12, dense_output=True, events=ev, max_step=0.05)
    te = sol.t_events[0][0]
    P = lambda t: sol.sol(t)[1:3] / sol.sol(t)[0]                                                    # the place in the celestial space
    W = lambda t: (sol.sol(t)[4:6] * sol.sol(t)[0] - sol.sol(t)[1:3] * sol.sol(t)[3])                   # dx/dtau, with d tau = s^2 dt
    d, v = 1e-4, []
    for t in (te - d, te + d):
        w = W(t)
        n = w / np.linalg.norm(w)
        v.append((math.degrees(math.atan2(n[1], n[0])), P(t) @ np.array([-n[1], n[0]]), np.linalg.norm(w)))
    print('   it leaves along the line of direction %.4f deg at the distance %.5f l from the center and returns along the line of direction %.4f deg at %.5f l, with speeds %.5f and %.5f'
          % (v[0][0], v[0][1], v[1][0], v[1][1], v[0][2], v[1][2]))
    Ph = math.radians(v[0][0])
    n, worst = np.array([math.cos(Ph), math.sin(Ph)]), 0.0
    for tau in np.linspace(0.05, te, 40):
        a, b = P(te - tau), P(te + tau)
        worst = max(worst, np.linalg.norm(b - (a - 2 * (a @ n) * n)) / np.linalg.norm(a))
    print('   the returning arm is the mirror image of the outward one across the normal of that line, to %.0e' % worst)
    hand = [int(np.sign(P(t) @ W(t)) * np.sign(P(t)[0] * W(t)[1] - P(t)[1] * W(t)[0])) for t in (0.6 * te, 1.4 * te)]
    print('   sense of winding before and after (sign of dlnR/dphi):', hand, '; turning about the center keeps its sense on the leaf')
    # one equation on both sides: second derivative of x by tau against the law, s of either sign
    err = 0.0
    for t in (0.3 * te, 0.7 * te, 1.3 * te, 1.7 * te):
        e = 1e-4
        s2 = 1 / sol.sol(t)[0] ** 2
        acc = (W(t + e) - W(t - e)) / (2 * e) / s2
        x, R = P(t), np.linalg.norm(P(t))
        c = math.acos(max(-1, min(1, sol.sol(t)[0])))
        dPhi = lambda y: -(lambda u: (1 - u * u) / (u * math.sqrt(1 + u * u)))(np.linalg.norm(y))             # Phi = -F3 = -(1 - R^2)/(R sqrt(1 + R^2))
        gr = np.array([(dPhi(x + np.eye(2)[i] * 1e-6) - dPhi(x - np.eye(2)[i] * 1e-6)) / 2e-6 for i in range(2)])
        law = -(gr + x * (x @ gr)) / s2
        err = max(err, np.linalg.norm(acc - law) / np.linalg.norm(law))
    print('   d2x/dtau2 = -(delta + x x) grad Phi/s^2 before and after the crossing: to %.0e' % err)


def two_leaves():
    """Two galaxies that become one (Paper IV): every leaf has the same mass per unit area, masses add, and the merged body has one leaf again.
    The space of views is the upper half-space with the height 2l over the center D, cosh tau = 1 + (|D1 - D2|^2 + (h1 - h2)^2)/(2 h1 h2)."""
    print('11. two leaves become one (Paper IV)')
    l1, l2 = sp.symbols('l1 l2', positive=True)
    l = sp.sqrt(l1 ** 2 + l2 ** 2)
    print('   equal galaxies: leaf %.3f, outer speed %.3f, volume of the new leaf over the two volumes %.3f' % (float((l / l1).subs(l2, l1)), 2 ** 0.25, float((l ** 3 / (l1 ** 3 + l2 ** 3)).subs(l2, l1))))
    r = np.linspace(0, 1, 100001)
    q = (1 + r ** 2) ** 1.5 / (1 + r ** 3)
    print('   for every ratio of the radii the new volume is at least the sum: smallest quotient %.4f (at the ratio %.2f), largest %.4f (at %.2f)' % (q.min(), r[q.argmin()], q.max(), r[q.argmax()]))
    tau = lambda D, a, b: math.acosh(1 + (D ** 2 + (2 * a - 2 * b) ** 2) / (8 * a * b))
    print('   distance in the space of views from the larger of two views at one center to the merged one: equal radii %.4f = ln(2)/2 = %.4f; radii 1 and 0.3 %.4f = ln(1 + 0.09)/2 = %.4f'
          % (tau(0, 1, math.sqrt(2)), math.log(2) / 2, tau(0, 1, math.sqrt(1.09)), math.log(1.09) / 2))
    rng = np.random.default_rng(0)
    bad = 0
    for _ in range(2000):                                                       # near halves: balls of radius 2 l in the common chart
        a, b, D = rng.uniform(0.2, 2, 3)
        D *= 4
        x = np.linspace(-2 * a, D + 2 * b, 4001)
        both = np.any((np.abs(x) < 2 * a) & (np.abs(x - D) < 2 * b))
        bad += both != (D < 2 * (a + b)) and abs(D - 2 * (a + b)) > 0.01
    print('   the near halves share a place exactly while |D1 - D2| < 2(l1 + l2): %d exceptions in 2000; two galaxies like ours, l = 20.8 kpc: %.0f kpc; ours and Andromeda: %.0f kpc' % (bad, 4 * 20.8, 2 * (20.8 + 29.3)))
    c = np.abs(rng.uniform(-1, 1, 1000000))
    print('   two axes at random lie within 30 degrees of each other in %.3f of all cases (1 - cos 30 = %.3f)' % (np.mean(c > math.cos(math.radians(30))), 1 - math.cos(math.radians(30))))


def action():
    """Weak fields as an action in the celestial space, l = 1:
    I = int dt [ -(1/8 pi G) int s^-4 (delta^ij + x^i x^j) d_i phi d_j phi d^3x + sum m (1/2 h_ij v^i v^j - phi/s) ]."""
    print('12. the action in the celestial space')
    x = sp.symbols('x1:4', real=True)
    ss = sp.sqrt(1 + sum(v ** 2 for v in x))
    a = lambda i, j: (1 if i == j else 0) + x[i] * x[j]
    print('   d_i (s^-4 (delta^ij + x^i x^j)) = 0:', [sp.simplify(sum(sp.diff(a(i, j) / ss ** 4, x[i]) for i in range(3))) for j in range(3)] == [0, 0, 0],
          '; so the variation by phi is s^-4 (delta^ij + x^i x^j) d_i d_j phi = 4 pi G rho s^-5')
    Phi = sp.Function('Phi')(*x)
    phi = ss * Phi
    left = sum(a(i, j) * sp.diff(phi, x[i]) * sp.diff(phi, x[j]) for i in range(3) for j in range(3)) / ss ** 4
    leaf = (sum(ss ** 2 * a(i, j) * sp.diff(Phi, x[i]) * sp.diff(Phi, x[j]) for i in range(3) for j in range(3)) - 3 * Phi ** 2) / ss ** 4
    div = sum(sp.diff(x[i] * Phi ** 2 / ss ** 2, x[i]) for i in range(3))
    print('   s^-4 (delta^ij + x^i x^j) d_i phi d_j phi = (|grad Phi|^2 - 3 Phi^2) s^-4 + d_i (x^i Phi^2/s^2):', sp.simplify(sp.expand(left - leaf - div)) == 0)
    # the bodies: Euler and Lagrange in t against d2x/dtau2 = -(delta + x x) grad Phi/s^2 with d tau = s^2 dt
    v = sp.symbols('v1:4', real=True)
    U = sp.Function('U')(*x)
    h = lambda i, j: ((1 if i == j else 0) - x[i] * x[j] / ss ** 2) / ss ** 2
    acc = [-sum(ss ** 2 * a(i, j) * sp.diff(U, x[j]) for j in range(3))
           + 2 * v[i] * sum(v[j] * x[j] for j in range(3)) / ss ** 2 for i in range(3)]                          # x'' = -h grad U - Gamma v v
    EL = [sum(h(i, j) * acc[j] for j in range(3)) + sum(sp.diff(h(i, j), x[k]) * v[j] * v[k] for j in range(3) for k in range(3))
          - sp.Rational(1, 2) * sum(sp.diff(h(j, k), x[i]) * v[j] * v[k] for j in range(3) for k in range(3)) + sp.diff(U, x[i]) for i in range(3)]
    print('   the bodies of this action move by x\'\' = -h^ij d_j Phi - Gamma v v:', [sp.simplify(e) for e in EL] == [0, 0, 0])
    tau = [sp.simplify((acc[i] / ss ** 2 - v[i] * 2 * sum(v[j] * x[j] for j in range(3)) / ss ** 4) / ss ** 2 + sum(a(i, j) * sp.diff(U, x[j]) for j in range(3)) / ss ** 2) for i in range(3)]
    print('   and in the time tau by d2x/dtau2 = -(delta^ij + x^i x^j) d_j Phi/s^2:', tau == [0, 0, 0])


def exact_law():
    """h^ij d_i d_j phi + sum (mu_k - mu_0) x^k d_k phi + mu_0 phi = (4 pi G/N0) [(rho + S) N + 3 lambda], phi = N/N0, x = N^i/N^0, l = 1, on the
    leaf e^{2U} (dchi^2 + sin^2 dOmega^2). W = Lambda - K_ij K^ij, q = 4 pi G (rho + S) and c = 12 pi G lambda are given freely: the statement
    uses the equation of the clocks alone. Modes and clocks by a Galerkin expansion."""
    from scipy.linalg import eigh, solve
    print('13. the exact law in the celestial space')
    gx, gw = np.polynomial.legendre.leggauss(600)
    gx, gw = 0.25 * np.pi * (gx + 1), 0.25 * np.pi * gw
    n = 26

    def basis(kind, x):
        out = []
        for j in range(n):
            c, d, e = np.cos(2 * j * x), -2 * j * np.sin(2 * j * x), -4 * j * j * np.cos(2 * j * x)
            p = {'a': (np.cos(x), -np.sin(x), -np.cos(x)), 'b': (np.sin(x), np.cos(x), -np.sin(x)), 'e': (1 + 0 * x, 0 * x, 0 * x)}[kind]
            out.append((p[0] * c, p[1] * c + p[0] * d, p[2] * c + 2 * p[1] * d + p[0] * e))
        return [np.array([o[k] for o in out]) for k in range(3)]
    chi = np.radians([5, 15, 30, 45, 60, 75, 85])
    for amp in (0.0, 0.02, 0.1, 0.3):
        U = lambda x: amp * (np.cos(2 * x) + 0.4 * np.cos(4 * x))
        W = lambda x: 3 - 2.4 * amp * np.sin(x) ** 2 * np.cos(x) ** 2
        q = lambda x: 4 * amp * np.exp(-3 * np.sin(x) ** 2)
        c, eU, m = 3.0, np.exp(U(gx)), gw * np.sin(gx) ** 2

        def mats(kind, L, V):
            B, dB, _ = basis(kind, gx)
            return -(dB * (m * eU)) @ dB.T - (B * (gw * eU * L * (L + 1))) @ B.T + (B * (m * eU ** 3 * V)) @ B.T, (B * (m * eU ** 3)) @ B.T, B
        mu, f, nxt = [], [], []
        for kind, L in (('a', 0), ('b', 1)):
            A, Q, _ = mats(kind, L, W(gx))
            ev, V = eigh(A, Q)
            i = int(np.argmin(np.abs(ev)))
            mu.append(ev[i])
            nxt.append(np.sort(np.abs(ev))[1])
            f.append([V[:, i] @ b for b in basis(kind, chi)])
        A, _, B = mats('e', 0, W(gx) - q(gx))
        v = solve(A, B @ (m * eU ** 3 * c))
        N, N1, N2 = [v @ b for b in basis('e', chi)]
        (a, a1, a2), (b, b1, b2) = f
        quo = lambda u, u1, u2: (u / a, (u1 * a - u * a1) / a ** 2, (u2 * a - u * a2) / a ** 2 - 2 * a1 * (u1 * a - u * a1) / a ** 3)
        R, R1, R2 = quo(b, b1, b2)
        F, F1, F2 = quo(N, N1, N2)
        dF, ddF = F1 / R1, (F2 * R1 - F1 * R2) / R1 ** 3
        e2 = np.exp(-2 * U(chi))
        left = e2 * R1 ** 2 * ddF + 2 * e2 * R ** 2 / np.sin(chi) ** 2 * dF / R + (mu[1] - mu[0]) * R * dF + mu[0] * F
        right = (q(chi) * N + c) / a
        print('   deformation %.2f: mu_0 = %.3f, mu_k = %.3f, next %.1f; N from %.2f to %.2f; the two sides differ by at most %.0e of either' % (amp, mu[0], mu[1], min(nxt), N.min(), N.max(), np.max(np.abs(left / right - 1))))
    t = 10 / 20.8
    print('   about a point mass at 10 kpc with l = 20.8 kpc, R = %.2f l: V^2 over that of Newton %.2f; (V/c)^2 at 220 km/s: %.1e' % (t, (1 + 3 * t * t) / math.sqrt(1 + t * t), (220 / 299792.458) ** 2))


if __name__ == '__main__':
    a = chart()
    hessian(*a)
    field()
    light(*motion())
    in_time()
    inside()
    four_clocks()
    one_weight()
    hands()
    two_leaves()
    action()
    exact_law()
