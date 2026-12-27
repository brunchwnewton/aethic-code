"""R1452: when is a Feynman vertex a centrade? Checks of active_vertex.tex. Units with c = hbar = 1. Needs numpy, scipy and mpmath, about a minute."""
import numpy as np, mpmath as mp
from scipy import integrate, special
from itertools import combinations, permutations
RES = []; J = np.diag([1., 1., -1.]); rng = np.random.default_rng(11)


def ok(text, cond):
    RES.append(bool(cond)); print('  %s   %s' % ('ok' if cond else 'NO', text))


def ip(a, b):
    return np.conj(a) @ J @ b


def cvec(n):
    return rng.normal(size=n) + 1j * rng.normal(size=n)


def null():
    z = cvec(2); return np.append(z / np.linalg.norm(z), 1.)


def ref(r=.8):
    w = cvec(2); w *= r * rng.random() / np.linalg.norm(w); return np.append(w, 1.) / np.sqrt(1 - np.vdot(w, w).real)


def sq(a, b):
    return a[0] * b[1] - a[1] * b[0]


# ------------------------------------------------------------------ 0. a body, an electron and the two hands of a field
SIG = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]


def bodies():
    root = lambda d: np.sqrt(np.sum(d * d, axis=-1) + 0j)                                                    # complex distance, real part positive
    field = lambda x, q, y, a: q * (x - y - 1j * a) / root(x - y - 1j * a)[..., None] ** 3                   # E + iB of a charge displaced by i a
    gx, gw = np.polynomial.legendre.leggauss(60); ph = 2 * np.pi * np.arange(120) / 120; n = np.stack([np.sqrt(1 - gx[:, None] ** 2) * np.cos(ph), np.sqrt(1 - gx[:, None] ** 2) * np.sin(ph), gx[:, None] * np.ones(120)], -1); w = gw[:, None] * 2 * np.pi / 120; worst = 0
    for _ in range(12):
        q1, q2 = rng.uniform(.5, 2, 2); a1, a2 = [rng.normal(size=3) * .25 for _ in range(2)]; y = rng.normal(size=3); y *= 3 / np.linalg.norm(y); R = 1.3; x = y + R * n; F = field(x, q1, np.zeros(3), a1) + field(x, q2, y, a2); E, B = F.real, F.imag
        T = E * np.sum(E * n, -1)[..., None] + B * np.sum(B * n, -1)[..., None] - .5 * n * np.sum(E * E + B * B, -1)[..., None]; force = (T * (w * R * R)[..., None]).sum((0, 1)) / 4 / np.pi
        U = lambda r: (q1 * q2 / root(r - 1j * (a1 + a2))).real; h = 1e-5; grad = np.array([(U(y + h * e) - U(y - h * e)) / 2 / h for e in np.eye(3)]); worst = max(worst, np.abs(force + grad).max() / np.abs(force).max())
    ok("(0a) two charged spinning centers at rest: the force from Maxwell's stress is that of the energy q1 q2 Re 1/|x - i(a1 + a2)|, one point against one point for each hand (worst %.0e)" % worst, worst < 1e-7)
    eps = np.zeros((4, 4, 4, 4))
    for p in permutations(range(4)): eps[p] = np.linalg.det(np.eye(4)[list(p)])
    eta = np.diag([-1., 1, 1, 1]); from scipy.linalg import expm; worst = 0
    for _ in range(200):
        e1, e2 = np.linalg.qr(rng.normal(size=(3, 2)))[0].T; k = np.append(0, (e1 + 1j * e2) * rng.uniform(.3, 2)); X = []
        for _ in range(2):
            a = np.append(0, rng.normal(size=3)); X.append((eta @ np.einsum('mnab,a,b->mn', eps, a, 1j * k), a))
        u = np.array([1., 0, 0, 0]); v1, v2 = expm(X[0][0]) @ u, expm(-X[1][0]) @ u; S = lambda v: (np.outer(u, v) + np.outer(v, u)) / 2; A, Bt = S(v1), S(v2); c = np.einsum('mn,ma,nb,ab->', A, eta, eta, Bt) - .5 * np.trace(A @ eta) * np.trace(Bt @ eta)
        worst = max(worst, abs(c / (.5 * np.cosh((X[0][1] + X[1][1]) @ k)) - 1))
    ok('(0b) gravity to first order: the linear field of one spinning hole acts on another through the sum of the displacements alone, cosh((a1 + a2).k) for every wave vector k of a static field (worst %.0e)' % worst, worst < 1e-9)
    w1 = w2 = w3 = 0; one = np.eye(2); et = .37                                                              # et = hbar/2m
    for _ in range(200):
        ks = []
        for _ in range(3):
            e1, e2 = np.linalg.qr(rng.normal(size=(3, 2)))[0].T; ks.append((e1 + 1j * e2) * rng.uniform(.3, 2))
        cf = cvec(3); Phi = lambda x: sum(c * np.exp(k @ x) for c, k in zip(cf, ks)); dPhi = lambda x: sum(c * k * np.exp(k @ x) for c, k in zip(cf, ks)); x = rng.normal(size=3) * .4
        shift = sum(c * np.exp(k @ x) * expm(-1j * et * sum(kj * s for kj, s in zip(k, SIG))) for c, k in zip(cf, ks)); w1 = max(w1, np.abs(shift - (Phi(x) * one - 1j * et * sum(d * s for d, s in zip(dPhi(x), SIG)))).max())
        B = -dPhi(x).imag; pauli = Phi(x).real * one - et * sum(b * s for b, s in zip(B, SIG)); w2 = max(w2, np.abs((shift + shift.conj().T) / 2 - pauli).max())
        k = ks[0]; A = sum(kj * np.kron(s, one) for kj, s in zip(k, SIG)); C = sum(kj * np.kron(one, s) for kj, s in zip(k, SIG)); w3 = max(w3, np.abs(expm(-1j * et * (A + C)) - (np.eye(4) - 1j * et * (A + C) - et ** 2 * A @ C)).max())
    ok('(0c) for the electron the displacement -i hbar sigma/2m of a static field ends after one step (%.0e), and its Hermitian part is the energy q phi - g(q/2m) S.B with g = 2 (%.0e)' % (w1, w2), max(w1, w2) < 1e-10)
    r = rng.normal(size=3); d = np.linalg.norm(r); n = r / d; H2 = (3 * np.outer(n, n) - np.eye(3)) / d ** 3; ss = sum(np.kron(SIG[i], SIG[j]) * H2[i, j] for i in range(3) for j in range(3)); breit = (sum(np.kron(s, s) for s in SIG) - 3 * np.kron(sum(a * s for a, s in zip(n, SIG)), sum(a * s for a, s in zip(n, SIG)))) / d ** 3
    ok("(0d) two electrons at rest: the displaced Coulomb law e^2/|x - i hbar(sigma_1 + sigma_2)/2m| ends after two steps (%.0e), and its Hermitian part is Coulomb's energy plus that of their magnetic moments (%.0e)" % (w3, np.abs(-ss - breit).max()), w3 < 1e-10 and np.abs(-ss - breit).max() < 1e-12)
    r2 = np.sqrt(2); S1 = [np.array(m, complex) for m in ([[0, 1, 0], [1, 0, 1], [0, 1, 0]], [[0, -1j, 0], [1j, 0, -1j], [0, 1j, 0]])]; S1 = [m / r2 for m in S1] + [np.diag([1., 0, -1]).astype(complex)]; w4 = 0
    for _ in range(100):
        e1, e2 = np.linalg.qr(rng.normal(size=(3, 2)))[0].T; k = (e1 + 1j * e2) * rng.uniform(.3, 2); D1 = -1j * sum(x * m for x, m in zip(k, S1)); w4 = max(w4, np.abs(D1 @ D1 @ D1).max(), np.abs(expm(D1) - np.eye(3) - D1 - D1 @ D1 / 2).max())
    H2z = np.diag([-1., -1, 2]); quad = -2 * .5 * sum(S1[i] @ S1[j] * H2z[i, j] for i in range(3) for j in range(3))[0, 0].real                                          # field on the axis at distance one: -(1/2)(a.grad)^2 (1/r) = Q/2 for the state with spin +1
    ok('(0e) spin one: the displacement ends after two steps (%.0e), and the quadrupole of the state with spin +1 is %.6f q (hbar/mc)^2, as for the W boson with kappa = 1, lambda = 0' % (w4, quad), w4 < 1e-10 and abs(quad + 1) < 1e-12)
    worst = 0
    for _ in range(200):
        M = 1.; Q, a = rng.uniform(-1, 1), rng.uniform(0, 1); rr, c = rng.uniform(1.1, 6), rng.uniform(-1, 1); R = rr - 1j * a * c; f = 1 - (2 * M * rr - Q * Q) / (rr ** 2 + a * a * c * c); worst = max(worst, abs(f - (1 - M / R - M / np.conj(R) + Q * Q / abs(R) ** 2)), abs(f - (abs(R - M) ** 2 - M * M + Q * Q) / abs(R) ** 2))
    hbar, me, cc = 1.054571817e-34, 9.1093837e-31, 299792458.; al = 1 / 137.035999
    ok('(0f) the metric function of Kerr and Newman is 1 - M/R - M/R* + Q^2/RR*, the pairing of the line of one hand with that of the other (worst %.0e). Displacement of the electron hbar/2mc = %.4g m, and alpha/2pi of it %.3g m' % (worst, hbar / 2 / me / cc, al / 2 / np.pi * hbar / 2 / me / cc), worst < 1e-12)


# ------------------------------------------------------------------ 1. the legs of a vertex
def amplitude(h, lam, lt):
    """Three-gluon vertex of the Feynman rules, color stripped, all outgoing, with polarization vectors for the helicities h."""
    p = [np.outer(lam[i], lt[i]) for i in range(3)]
    dot = lambda a, b: (a[0, 0] * b[1, 1] + a[1, 1] * b[0, 0] - a[0, 1] * b[1, 0] - a[1, 0] * b[0, 1]) / 2           # a.b for 2x2 matrices with p.p = det p
    e = []
    for i in range(3):
        r = cvec(2); e.append(np.sqrt(2) * np.outer(r, lt[i]) / sq(r, lam[i]) if h[i] > 0 else np.sqrt(2) * np.outer(lam[i], r) / sq(lt[i], r))
    return dot(e[0], e[1]) * dot(e[2], p[0] - p[1]) + dot(e[1], e[2]) * dot(e[0], p[1] - p[2]) + dot(e[2], e[0]) * dot(e[1], p[2] - p[0])


def legs():
    w = 0; rat = {}
    for _ in range(200):                                                                                     # complex momenta with parallel lambda: a line c in the space of the legs
        lam0, lt1, lt2, c = cvec(2), cvec(2), cvec(2), cvec(3); lt = [lt1, lt2, -(c[0] * lt1 + c[1] * lt2) / c[2]]; lam = [x * lam0 for x in c]
        k = [sq(lt[1], lt[2]) / c[0], sq(lt[2], lt[0]) / c[1], sq(lt[0], lt[1]) / c[2]]; w = max(w, abs(k[0] - k[1]) / abs(k[0]), abs(k[0] - k[2]) / abs(k[0]))
        for h in set(permutations((1, 1, -1))):
            rat.setdefault(h, []).append(amplitude(h, lam, lt) / (k[0] * np.prod([c[i] ** (1 - 2 * h[i]) for i in range(3)])))
    s = max(np.std(v) / abs(np.mean(v)) for v in rat.values()); m = [abs(np.mean(v)) for v in rat.values()]
    ok('(1a) complex momenta: the legs fix one line c with c_1 : c_2 : c_3 = [23] : [31] : [12] (worst %.0e), and the three-gluon vertex of the Feynman rules is a constant times kappa c_1^(1-2h_1) c_2^(1-2h_2) c_3^(1-2h_3) (spread %.0e, constant %.4f for all three)' % (w, s, m[0]), w < 1e-10 and s < 1e-9 and np.ptp(m) < 1e-9)
    w = u = 0
    for _ in range(300):                                                                                     # real momenta, one quantum in and two out
        Z = null(); l = cvec(2); L = np.outer(l, Z); w = max(w, np.abs(L @ J @ L.conj().T).max())
        q = np.linalg.svd(np.vstack([null(), null()]))[1]; u = max(u, 0)
        a, b = cvec(3), cvec(3)                                                                              # a plane in C^(2,1) is never null: the Gram matrix of two independent vectors does not vanish
        g = np.array([[ip(x, y) for y in (a, b)] for x in (a, b)]); u = max(u, 1 / np.abs(np.linalg.eigvalsh(g)).max())
    ok('(1b) real momenta, one massless quantum into two: the spinors are Z_i lambda with one null vector Z of C^(2,1) (worst %.0e)' % w, w < 1e-12)
    w = 0
    for _ in range(300):                                                                                     # light-front rules: momenta along the front and across it are conserved, the energy is not
        b1, b2 = rng.uniform(.1, 2, 2); q1, q2 = cvec(1)[0], cvec(1)[0]; be = np.array([b1, b2, -b1 - b2]); q = np.array([q1, q2, -q1 - q2]); c = np.sqrt(np.abs(be)); P = be[0] * q[1] - be[1] * q[0]
        lt = [np.array([np.sqrt(abs(be[i])), np.sign(be[i]) * q[i] / np.sqrt(abs(be[i]))]) for i in range(3)]
        for h in ((1, 1, -1), (.5, -.5, 1), (0, 0, 1), (.5, .5, 0), (2, 2, -2)):
            H = sum(h); direct = abs(sq(lt[0], lt[1])) ** (h[0] + h[1] - h[2]) * abs(sq(lt[1], lt[2])) ** (h[1] + h[2] - h[0]) * abs(sq(lt[2], lt[0])) ** (h[2] + h[0] - h[1])
            line = abs(P / np.prod(c)) ** H * np.prod([c[i] ** (H - 2 * h[i]) for i in range(3)]); front = abs(P) ** H * np.prod(np.abs(be) ** (-np.array(h, float))); w = max(w, abs(direct / line - 1), abs(front / line - 1))
        w = max(w, abs(c[0] ** 2 + c[1] ** 2 - c[2] ** 2))
    ok('(1c) light-front rules: Z = (sqrt p1+, sqrt p2+, sqrt p3+) is null, and P^H (p1+)^(-h1) (p2+)^(-h2) (p3+)^(-h3) is the same monomial, for gluons, electrons, scalars and gravitons (worst %.0e)' % w, w < 1e-9)
    w = 0
    for x in np.linspace(.05, .95, 19):
        c = np.sqrt(np.array([x, 1 - x, 1.])); P = lambda hs: sum(np.prod(c ** (2 * (1 - 2 * np.array(h, float)))) for h in hs)
        gg = P([(1, 1, -1), (1, -1, 1), (-1, 1, 1)]); qg = P([(.5, 1, -.5), (-.5, 1, .5)]); gq = P([(.5, -.5, 1), (-.5, .5, 1)])
        w = max(w, abs(gg - 2 * (x / (1 - x) + (1 - x) / x + x * (1 - x))), abs(qg - (1 + x * x) / (1 - x)), abs(gq - (x * x + (1 - x) ** 2)))
    ok('(1d) the sum over helicities of the squared monomials gives the splitting functions 2[x/(1-x) + (1-x)/x + x(1-x)], (1+x^2)/(1-x) and x^2 + (1-x)^2 of Altarelli and Parisi (worst %.0e)' % w, w < 1e-10)
    z = rng.normal(size=(400000, 4)); z /= np.linalg.norm(z, axis=1)[:, None]; x = (z[:, 0] ** 2 + z[:, 1] ** 2); ks = np.max(np.abs(np.sort(x) - (np.arange(len(x)) + .5) / len(x)))
    al = 1 / 137.035999; M = 1.; f = lambda k2, y: 4 * M * np.pi / (16 * np.pi ** 3) * (M - M * y) / y * 4 * np.pi * al / (1 - y) / ((M * M - (k2 + M * M) / y - k2 / (1 - y)) ** 2)
    a = integrate.quad(lambda y: integrate.quad(lambda s: f(np.tan(s) ** 2 * (1 - y) ** 2, y) * 2 * np.tan(s) / np.cos(s) ** 2 * (1 - y) ** 2, 0, np.pi / 2)[0], 0, 1)[0]
    ok("(1e) the uniform measure of the leaf is uniform in x = |Z_1|^2 (largest gap %.1e of 4e5 points); the electron's moment from its state of one electron and one photon is a = %.9f = (alpha/pi) times the mean of x = alpha/2pi (%.0e)" % (ks, a, abs(a / (al / 2 / np.pi) - 1)), ks < 3e-3 and abs(a / (al / 2 / np.pi) - 1) < 1e-8)


# ------------------------------------------------------------------ 2. a view cuts a place to a line
def unitary():
    q, r = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))); return q @ np.diag(np.exp(1j * rng.uniform(0, 7, 2)))


def view():
    K = np.diag([1., 1., -1., -1.]); w = v = 0; u = -np.inf
    for _ in range(300):
        U = unitary(); L = np.vstack([np.eye(2), U]); w = max(w, np.abs(L.conj().T @ K @ L).max()); n = L @ np.array([0, 1.]); w = max(w, abs(n[0]), abs(np.conj(n) @ K @ n))                 # the null plane of an event, cut by the view e = (1,0,0,0)
        W, W2 = [unitary() * rng.random() @ np.diag(rng.random(2)) @ unitary() for _ in range(2)]; t = np.append(W @ [0, 1.], 1.); t2 = np.append(W2 @ [0, 1.], 1.)                              # places with extent
        P = np.diag([0, 1.]); s = rng.choice([0, .5, 1, 2]); X = np.linalg.inv(np.eye(2) - (W @ P).conj().T @ (W2 @ P)); full = X[1, 1] ** (2 * s) * np.linalg.det(X); v = max(v, abs(full - (-ip(t, t2)) ** (-(2 * s + 1))) / abs(full)); u = max(u, (np.conj(t) @ J @ t).real)
    ok('(2a) the null plane of an event of the closed static universe meets the active space of a view in one null line (worst %.0e); the plane of a place with extent meets it in a reference (largest norm %.2f < 0)' % (w, u), w < 1e-12 and u < 0)
    ok('(2b) the propagator of a quantum of helicity s between two places with extent, kept to quanta with nothing along the view, is the kernel K_(2s+1) of the two references (s = 0, 1/2, 1, 2, worst %.0e)' % v, v < 1e-9)
    bad = 0; zero = set()
    for h2 in (-2, -1, 0, 1, 2):                                                                             # h2 = 2h; quanta a1, a2, b1, b2 with N_a - N_b = 2h
        for a1 in range(4):
            for a2 in range(5):
                for b1 in range(5):
                    b2 = a1 + a2 - h2 - b1
                    if b2 < 0: continue
                    E = (a1 + a2 + b1 + b2) / 2 + 1; Q = E - (a2 - a1); bad += abs(Q - (2 * a1 + 1 - h2 / 2)) > 1e-12 or Q < 0
                    if Q == 0: zero.add((h2 / 2, a1))
    ok('(2c) for helicities up to one, energy minus twice the spin along the view is 2N + 1 - h >= 0 (exceptions %d), and it vanishes for light of positive helicity with N = 0 alone: %s' % (bad, sorted(zero)), bad == 0 and zero == {(1.0, 0)})


# ------------------------------------------------------------------ 3. the vertex as a line of active space
def ball(f, K, n=28, m=24):
    """Integral over all references of f(T), T = (w,1)/sqrt(1-|w|^2), with the invariant volume dV/(1-|w|^2)^3; f falls like (1-|w|^2)^K."""
    x, wx = np.polynomial.legendre.leggauss(n); c, wc = (x + 1) / 2, wx / 2; r, wr = special.roots_jacobi(n + 12, K - 3, 1); s = (r + 1) / 2; ws = wr / 2 ** (K - 1); ph = 2 * np.pi * np.arange(m) / m; tot = 0                                    # s = |w|^2, dV = (1/4) 2 s ds dc dphi dphi
    for si, wi in zip(s, ws):
        for ci, wi2 in zip(c, wc):
            a, b = np.sqrt(si * ci) * np.exp(1j * ph)[:, None] * np.ones(m), np.sqrt(si * (1 - ci)) * np.exp(1j * ph)[None, :] * np.ones((m, 1)); g = f(a, b, 1 - si) / (1 - si) ** K; tot += wi * wi2 * g.sum() * (2 * np.pi / m) ** 2 / 4
    return tot


def cost_min(Z, k):
    """Balance point of the legs: the reference where sum k_i z_i = 0."""
    T = np.array([0, 0, 1.], complex)
    for _ in range(4000):
        g = sum(ki * (z - T * ip(T, z) / ip(T, T)) / (-ip(T, z)) for z, ki in zip(Z, k)) / sum(k); T = T + .5 * g; T = T / np.sqrt(-ip(T, T).real)
        if np.abs(g).max() < 1e-14: break
    return T, np.sqrt(abs(ip(g, g)))


def lines():
    w = 0
    for ks in ((2, 2), (1, 3), (2, 1, 2)):                                                                   # several lines in, one out
        Ts = [ref(.6) for _ in ks]; T1 = ref(.6); K = sum(ks)
        def f(a, b, y):
            S = lambda T: (np.conj(a) * T[0] + np.conj(b) * T[1] - T[2]) / np.sqrt(y); v = 1.
            for k, T in zip(ks, Ts): v = v * (-S(T)) ** (-k)
            return v * (-np.conj(S(T1))) ** (-K)
        lhs = (K - 1) * (K - 2) / np.pi ** 2 * ball(f, K); rhs = np.prod([(-ip(T1, T)) ** (-k) for k, T in zip(ks, Ts)]); w = max(w, abs(lhs / rhs - 1))
    ok('(3a) several lines in and one line out with the sum of the weights: the integral over all places of the vertex is the product of the kernels to the outgoing line (worst %.0e)' % w, w < 1e-6)
    w = 0
    for _ in range(20):                                                                                      # Feynman parameters are an average over lines
        k = rng.uniform(.6, 3, 3); T = ref(); Z = [ref() for _ in k]; Z = [z * np.exp(-1j * np.angle(-ip(T, z))) for z in Z]; K = k.sum()
        g = lambda t2, t1: t1 ** (k[0] - 1) * t2 ** (k[1] - 1) * (1 - t1 - t2) ** (k[2] - 1) * (-ip(T, t1 * Z[0] + t2 * Z[1] + (1 - t1 - t2) * Z[2])).real ** (-K)
        if k.min() < 1: k = k + .5; K = k.sum()
        v = integrate.dblquad(g, 0, 1, 0, lambda t1: 1 - t1, epsabs=1e-10, epsrel=1e-10)[0] * special.gamma(K) / np.prod(special.gamma(k)); w = max(w, abs(v / np.prod([(-ip(T, z)).real ** (-q) for q, z in zip(k, Z)]) - 1))
    ok("(3b) Feynman's parameters: a product of kernels that meet at T is the average of one kernel of the total weight over the lines t_1 T_1 + t_2 T_2 + t_3 T_3 (worst %.0e)" % w, w < 1e-6)


def three():
    """Three null legs: the vertex integral, its formula, and the cubic."""
    c = 0; row = []
    for k in ((3., 3., 3.), (2.5, 3., 3.5), (4., 3.2, 3.)):
        for _ in range(2):
            Z = [null() for _ in k]; g = [ip(Z[0], Z[1]), ip(Z[1], Z[2]), ip(Z[2], Z[0])]; X = sum(np.outer(z, np.conj(z)) @ J for z in Z); D = np.linalg.det(X).real; al = np.angle(-g[0] * g[1] * g[2])
            c = max(c, abs(D - 2 * (g[0] * g[1] * g[2]).real), abs(D + abs(np.linalg.det(np.array(Z))) ** 2), abs(np.cos(al) + D / 2 / abs(g[0] * g[1] * g[2])), abs(np.trace(X @ X).real / 2 - sum(abs(x) ** 2 for x in g)))
            K = sum(k); kk = [(k[0] + k[1] - k[2]) / 2, (k[1] + k[2] - k[0]) / 2, (k[2] + k[0] - k[1]) / 2]
            I = integrate.quad(lambda n: np.prod([abs(special.gamma(q + 1j * n)) ** 2 for q in kk]) * np.cosh(2 * al * n), 0, 60, epsabs=1e-13, epsrel=1e-11, limit=400)[0] * 2
            form = np.pi / 2 * special.gamma(K - 2) / np.prod(special.gamma(np.array(k)) ** 2) * np.prod([abs(x) ** (-2 * q) for x, q in zip(g, kk)]) * I
            row.append((k, Z, form, al))
    ok('(4a) for null lines the pairing of the sum of their elements is the sum of |<i,j>|^2 over pairs, and the cubic is the sum of 2 Re <i,j><j,k><k,i> over triples, minus |det(Z_i, Z_j, Z_k)|^2 (worst %.0e)' % c, c < 1e-10)
    d = d2 = 0; s = []
    for k, Z, form, al in row:                                                                               # twice: by Feynman parameters to high accuracy, and directly over the ball
        G = -np.array([[ip(a, b) for b in Z] for a in Z]); f = np.cumsum([0, -np.angle(G[0, 1]), -np.angle(G[1, 2])]); G = np.exp(-1j * f)[:, None] * G * np.exp(1j * f)[None, :]                                   # <1,2> and <2,3> made real by the phases of the lifts
        K = sum(k); u = np.linspace(-34, 34, 1361); t1, t2 = np.exp(u)[:, None], np.exp(u)[None, :]; J2 = np.sum(t1 ** k[0] * t2 ** k[1] * (t2 * G[1, 0] + G[2, 0]) ** (-k[0]) * (t1 * G[0, 1] + G[2, 1]) ** (-k[1]) * (t1 * G[0, 2] + t2 * G[1, 2]) ** (-k[2])) * (u[1] - u[0]) ** 2
        exact = np.pi ** 2 * special.gamma(K - 2) / np.prod(special.gamma(np.array(k))) * J2; d2 = max(d2, abs(exact / form - 1))
        T, r = cost_min(Z, k); a = [rng.normal(size=3) + 0j for _ in range(2)]; a[0] = a[0] + T * ip(T, a[0]); a[0] /= np.sqrt(ip(a[0], a[0]).real); a[1] = a[1] + T * ip(T, a[1]) - a[0] * ip(a[0], a[1]); a[1] /= np.sqrt(ip(a[1], a[1]).real); g = np.column_stack([a[0], a[1], T]); inv = J @ g.conj().T @ J; Y = [inv @ z for z in Z]
        v = ball(lambda A, B, y: np.prod([(np.abs(np.conj(A) * q[0] + np.conj(B) * q[1] - q[2]) ** 2 / y) ** (-ki) for ki, q in zip(k, Y)], axis=0), sum(k), 60, 64); s.append((form, v, al)); d = max(d, abs(v / form - 1))
    print('      three legs: ' + '; '.join('angle %.2f: %.6g, formula %.6g' % (x[2], x[1], x[0]) for x in s))
    ok('(4b) the vertex integral of three null legs is the closed formula in the pairings and the one angle that the cubic gives (by parameters %.0e, by direct quadrature %.0e)' % (d2, d), d2 < 1e-9 and d < 1e-3)


def balance():
    w = m = 0; run = []
    for _ in range(30):
        Z = [null() for _ in range(4)]; k = rng.uniform(1, 2, 4)
        if k.max() > .45 * k.sum(): continue
        T, r = cost_min(Z, k); z = [(q - T * ip(T, q) / ip(T, T)) / (-ip(T, q)) for q in Z]; s = sum(a * b for a, b in zip(k, z)); w = max(w, np.sqrt(abs(ip(s, s))) / k.sum()); F = lambda S: sum(a * np.log(abs(ip(S, q)) ** 2 / -ip(S, S).real) for a, q in zip(k, Z))
        for _ in range(20):
            S = T + .2 * cvec(3) * rng.random(); m = max(m, F(T) - F(S)) if ip(S, S).real < 0 else m
    Z = [np.array([1, 0, 1.]), np.array([-.5, np.sqrt(3) / 2, 1.]), np.array([-.5, -np.sqrt(3) / 2, 1.])]
    for k1 in (.34, .42, .48, .499):
        T, _ = cost_min(Z, (k1, (1 - k1) / 2, (1 - k1) / 2)); run.append((k1, (T[0] / T[2]).real))
    I = lambda e: integrate.quad(lambda n: abs(special.gamma(e + 1j * n)) ** 2 * abs(special.gamma(1 + 1j * n)) ** 4, 0, 40, points=[0, e, 5 * e], limit=500)[0] * e
    print('      one leg with the share k_1 of the weight: distance of the vertex from the center ' + ', '.join('%.3f: %.3f' % x for x in run) + '; pole of the vertex integral at one half: %.4f, %.4f, %.4f' % (I(.1), I(.01), I(.001)))
    ok('(3c) the integrand of the vertex is greatest at the selected reference (worst %.0e), where the legs balance, sum k_i z_i = 0 (worst %.0e); toward half of the weight the vertex runs to the leg and the integral grows as one over the distance to one half' % (m, w), m < 1e-9 and w < 1e-9 and abs(I(.001) / I(.01) - 1) < .05)


# ------------------------------------------------------------------ 4. five legs that meet in a plane, the sign of the cubic, one closed sector
def five():
    """Integral over the place where five legs with the weights 1/3, 1/3, 1/3, 1/3, 2/3 meet in the plane, as the norm of (a, b, L)."""
    nu = np.array([1, 1, 1, 1, 2]) / 3

    def period(a, j):                                                                                        # integral of prod (x - a_i)^(-nu_i) from a_j to a_(j+1), continued from real points
        lo, hi = a[j], a[j + 1]; mid, h = (lo + hi) / 2, (hi - lo) / 2; n = 60; x, wx = special.roots_jacobi(n, -nu[j + 1], -nu[j]); pt = mid + h * x; v = np.ones(n, complex)
        for i in range(5):
            if i < j: v *= np.exp(-nu[i] * np.log(pt - a[i]))
            elif i > j + 1: v *= np.exp(-nu[i] * np.log(a[i] - pt))
        return np.sum(wx * v) * np.exp((1 - nu[j] - nu[j + 1]) * np.log(h))

    def plane(a, n=700):                                                                                     # the integral itself: a partition of the plane into neighborhoods of the points and the rest
        tot = 0; f = lambda x: np.exp(-2 * sum(v * np.log(np.abs(x - q)) for v, q in zip(nu, a)))
        c = np.append(a, 0); phi = 2 * np.pi * (np.arange(n) + .5) / n
        def bump(x, i):                                                                                      # weights that single out one point or infinity
            d = np.array([1 / np.abs(x - q) ** 4 for q in a] + [np.abs(x) ** 4 * .02]); return d[i] / d.sum(axis=0)
        gx, gw = np.polynomial.legendre.leggauss(500); u = (gx + 1) / 2; gu = gw / 2
        for i in range(5):
            e = 2 - 2 * nu[i]; r = u ** (1 / e) / (1 - u) ** (1 / e); jac = r ** (1 - 2 * nu[i]) * r ** (2 * nu[i]) * r * (1 / e) * (1 / u + 1 / (1 - u))
            x = a[i] + r[:, None] * np.exp(1j * phi)[None, :]; tot += (gu[:, None] * jac[:, None] * f(x) * bump(x, i)).sum() * 2 * np.pi / n
        r = u / (1 - u); x = np.exp(1j * phi)[None, :] / r[:, None]; tot += (gu[:, None] * (1 / (1 - u) ** 2)[:, None] * f(x) * bump(x, 5) / r[:, None] ** 3).sum() * 2 * np.pi / n
        return tot
    w = 0; row = []
    for eps in (0, 0, .35, .35, .6):
        a = np.cumsum(rng.uniform(.6, 1.4, 5)) - 2.5 + 1j * eps * rng.uniform(-1, 1, 5); p, q, r = [period(a, j) for j in range(3)]; T = np.array([p, r, p + q + r]); norm = -ip(T, T).real; v = plane(a); w = max(w, abs(v / (np.sqrt(3) / 2 * norm) - 1)); row.append((v, np.abs(T[:2] / T[2])))
        t = np.exp(1j * rng.uniform(0, 7)); s_ = rng.uniform(.5, 2)
    print('      five legs in the plane: ' + '; '.join('%.4f with |w| = (%.2f, %.2f)' % (x[0], *x[1]) for x in row))
    ok('(5a) five legs that meet in the plane: the integral over their meeting place is (sqrt 3/2)(|L|^2 - |a|^2 - |b|^2), the norm of one reference (a, b, L) (worst ratio %.0e)' % w, w < 2e-5)


def sign():
    """Where the cubic gives positive kinetic energy: -d d ln D on traceless matrices."""
    good = {3: 0, 1: 0}; w = 0; refs = 0
    for sgn in (1, 3):
        E = np.diag([1., 1., -1.]) if sgn == 1 else np.eye(3); basis = []
        for i in range(3):
            for j in range(3):
                for u in (1, 1j):
                    m = np.zeros((3, 3), complex); m[i, j] += u; m[j, i] += np.conj(u); m = m @ E; m = m - np.trace(m) / 3 * np.eye(3); basis.append(m)
        B = np.array([np.concatenate([b.real.ravel(), b.imag.ravel()]) for b in basis]); q = np.linalg.svd(B)[2][:8]; basis = [(v[:9] + 1j * v[9:]).reshape(3, 3) for v in q]
        for _ in range(4000):
            X = sum(c * b for c, b in zip(rng.normal(size=8), basis)); d = np.linalg.det(X).real
            if d < 0: X = -X
            I = np.linalg.inv(X); M = np.array([[np.trace(I @ a @ I @ b).real for a in basis] for b in basis]); pos = np.linalg.eigvalsh(M).min() > 0; good[sgn] += pos
            if sgn == 1:
                l, V = np.linalg.eig(X); neg = [k for k in range(3) if abs(l[k].imag) < 1e-9 and ip(V[:, k], V[:, k]).real < -1e-12]; test = len(neg) == 1 and np.abs(l.imag).max() < 1e-9 and l[neg[0]].real > 0 and max(l[k].real for k in range(3) if k != neg[0]) < 0; w += test != pos; refs += pos
    ok('(5b) the cubic as a coupling: positive kinetic energy at %d of 4000 random points for the signature (2,1) and at %d of 4000 for the compact form; it holds exactly where one reference is an eigenline whose eigenvalue has the sign opposite to the other two (exceptions %d)' % (good[1], good[3], w), good[1] > 0 and good[3] == 0 and w == 0)
    C = np.diag([-1., -1., 2.]); ok('(5c) the centrade of a reference is such a point, with the cubic %.0f' % np.linalg.det(C), np.linalg.det(C) > 0)


def sector():
    """Coherent states of the letters f, psi, phi, lambda at a reference: their overlaps are the kernels of weight 3, 2, 1 and the logarithm."""
    w = 0
    for _ in range(20):
        a, b = ref(.7), ref(.7); u, v = a[:2] / a[2], b[:2] / b[2]; x = np.vdot(u, v); n = np.arange(400.)
        for h2 in (0, 1, 2):
            s_ = np.sum(np.exp(special.gammaln(n + h2 + 1) - special.gammaln(n + 1)) * x ** n) / special.gamma(h2 + 1); w = max(w, abs(s_ - (1 - x) ** (-(h2 + 1))))                     # norm of (z.D)^n/n! on a quantum with N_a - N_b = h2
        w = max(w, abs(np.sum(x ** (n + 1) / (n + 1)) + np.log(1 - x)))
    ok('(5d) the letters of the sector PSU(1,2|3), gathered at one point z, are coherent states of the reference (z,1): scalars, spin one half and light overlap as K_1, K_2, K_3, and the fourth letter as the logarithm (worst %.0e)' % w, w < 1e-9)


def equal_legs():
    """Three legs of one weight: the integral over nu is elementary, and the cubic stands in the denominator."""
    r = np.random.default_rng(1498); w1 = w2 = wb = 0; up = True
    def f(k, al):
        g = lambda n: abs(special.gamma(k / 2 + 1j * n)) ** 6 * np.cosh(2 * al * n)
        return np.pi / 2 * special.gamma(3 * k - 2) / special.gamma(k) ** 6 * 2 * integrate.quad(g, 0, 40, epsabs=1e-14, epsrel=1e-12, limit=400)[0]
    f1 = lambda a: np.pi ** 2 * (np.pi ** 2 / 4 - a * a) / np.cos(a)
    f2 = lambda a: 1.5 * np.pi ** 2 / np.cos(a) ** 2 * (3 + 6 * a * np.tan(a) - (np.pi ** 2 / 4 - a * a) * (3 / np.cos(a) ** 2 - 2))
    for a in np.linspace(-1.45, 1.45, 30):
        w1 = max(w1, abs(f(1, a) / f1(a) - 1)); w2 = max(w2, abs(f(2, a) / f2(a) - 1))
    for _ in range(200):
        z = r.normal(size=(3, 2)) + 1j * r.normal(size=(3, 2)); Z = np.hstack([z / np.linalg.norm(z, axis=1)[:, None], np.ones((3, 1))])
        g = ip(Z[0], Z[1]) * ip(Z[1], Z[2]) * ip(Z[2], Z[0]); al = np.angle(-g); D = np.linalg.det(sum(np.outer(q, np.conj(q)) @ J for q in Z)).real
        wb = max(wb, abs(f1(al) / abs(g) / (np.pi ** 2 * (np.pi ** 2 - 4 * al ** 2) / 2 / abs(D)) - 1))
    for k in (1, 2, 3):
        v = [f(k, a) for a in np.linspace(0, 1.5, 16)]; up &= all(y > x for x, y in zip(v, v[1:]))
    ok('(4c) three legs of the weight one: f = pi^2 (pi^2/4 - a^2)/cos a (worst %.0e), so the vertex is pi^2 (pi^2 - 4 a^2)/(2 |D|) with the cubic D of the sum of their elements (worst %.0e); of the weight two f is elementary too (worst %.0e)' % (w1, wb, w2), max(w1, w2) < 1e-9 and wb < 1e-9)
    ok('(4d) f is even in the angle and grows with its size, for the weights 1, 2 and 3: a triple of null lines and its conjugate have one vertex', up)


def whole():
    """Whole weights: f is elementary, by |Gamma(1/2+iv)|^2 = pi/cosh(pi v) and |Gamma(1+iv)|^2 = pi v/sinh(pi v)."""
    import math
    from scipy.integrate import quad
    from scipy.special import gamma, loggamma
    import sympy as sp
    def f_of(k, al):
        K = sum(k); kk = [K / 2 - q for q in k]
        return math.pi / 2 * gamma(K - 2) / math.prod(gamma(q) for q in k) ** 2 * quad(lambda v: math.exp(sum(2 * loggamma(q + 1j * v).real for q in kk)) * math.cosh(2 * al * v), -14, 14, limit=400)[0]
    a = sp.symbols('a'); h = (sp.pi ** 2 / 4 - a ** 2) / sp.cos(a)
    for _ in range(2): h = h + sp.diff(h, a, 2)
    F = sp.lambdify(a, 3 * sp.pi ** 2 / 8 * h); w = max(abs(f_of((2, 2, 3), q) / F(q) - 1) for q in (0., .4, .9))
    ok('(4e) two spins one half and one quantum of light, weights 2, 2, 3: f = (3 pi^2/8) (1 + d^2/da^2)^2 [(pi^2/4 - a^2)/cos a] (worst %.0e)' % w, w < 1e-7)


if __name__ == '__main__':
    bodies(); legs(); view(); lines(); balance(); three(); five(); sign(); sector(); equal_legs(); whole()
    print('%d of %d hold' % (sum(RES), len(RES)))
