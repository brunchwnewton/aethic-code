"""Kernels between centrades: checks for Paper II, Proposition prop:centron and the paragraphs after it, and for the place of the unit in the two gyromagnetic ratios.
Run: python r520_centron.py      (needs numpy and scipy)"""
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(14471)
RES = []
J = np.diag([1., 1., -1.])
ip = lambda a, b: a.conj() @ J @ b


def ok(text, cond):
    RES.append(bool(cond)); print('  %s %s' % ('ok  ' if cond else 'FAIL', text))


def cvec(n=2):
    return rng.normal(size=n) + 1j * rng.normal(size=n)


def X(P, b):
    return np.block([[P, b[:, None]], [-b.conj()[None, :], np.array([[-np.trace(P)]])]]).astype(complex)


def group(scale=.5):
    A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    return expm(1j * scale * X((A + A.conj().T) / 2, cvec()))


def ref(z):
    return np.r_[z, 1] / np.sqrt(1 - np.linalg.norm(z) ** 2)


K = lambda k, S, T: (-ip(S, T)) ** (-k)
T0 = np.array([0, 0, 1.])


def small(r=.6):
    z = cvec(); return z / np.linalg.norm(z) * r * rng.uniform(.2, 1)


def wave():
    """(b): on the vectors with <T,T> = -1 the kernel solves the Klein-Gordon equation with the squared mass k(k-4)."""
    w = 0; h = 1e-3
    for _ in range(60):
        k = int(rng.integers(1, 8)); S = ref(small()); T = np.exp(1j * rng.uniform(0, 6.28)) * ref(small())
        F = lambda V: (-ip(S, V)) ** (-k)
        # frame at T: the clock i T and four moves
        E = [1j * T]
        for _ in range(4):
            v = cvec(3)
            for e in [T] + E: q = np.real(ip(e, e)); v = v - e * np.real(ip(e, v)) / q
            E.append(v / np.sqrt(np.real(ip(v, v))))
        lap = 0
        for j, e in enumerate(E):                                                                                    # geodesics through T; the sum of second derivatives is the wave operator
            c = (lambda x: np.cos(x) * T + np.sin(x) * e) if j == 0 else (lambda x: np.cosh(x) * T + np.sinh(x) * e)
            d2 = (-F(c(2 * h)) + 16 * F(c(h)) - 30 * F(c(0)) + 16 * F(c(-h)) - F(c(-2 * h))) / (12 * h * h)
            lap += (-1 if j == 0 else 1) * d2
        w = max(w, abs(lap / F(T) - k * (k - 4)))
    ok('(b) the kernel solves the Klein-Gordon equation on the five-dimensional space of reference vectors, one clock and four moves, with the squared mass k(k-4) (worst %.0e)' % w, w < 1e-6)


def node():
    """A localization that holds one node: numbers of the paragraph."""
    G, hb, c, m, al = 6.67430e-11, 1.054571817e-34, 2.99792458e8, 9.1093837015e-31, 7.2973525693e-3
    g = G * m * m / (hb * c); lc = hb / (m * c); print('      electron: G m^2/(hbar c) = %.3e, a/M = %.2e, Q/M = %.2e, k/N = %.2e; Q < M needs G larger by %.2e; full bound by %.2e'
          % (g, 1 / (2 * g), np.sqrt(al / g), 2 * g / np.pi, al / g, (al + np.sqrt(al ** 2 + 1)) / 2 / g))
    w = 0
    for l, M in ((1.3e26, 1.0), (2.0, 3.0)):                                                                        # Einstein's static universe with matter at rest: 4 pi G rho = c^2/l^2, volume 2 pi^2 l^3
        rho = c ** 2 / (4 * np.pi * G * l ** 2); w = max(w, abs(G * rho * 2 * np.pi ** 2 * l ** 3 / (c ** 2 * l) - np.pi / 2))
    row = []
    for N in (1, 2):                                                                                               # R1450: N bodies; one electron cannot close a world (total charge and spin vanish), two can
        for k in (1, 3, 10):
            gg = np.pi * k / (2 * N); row.append((N, k, N / (np.pi * k), np.sqrt(2 * N * al / (np.pi * k)), gg / g)); w = max(w, abs(1 / (2 * gg) - row[-1][2]), abs(np.sqrt(al / gg) - row[-1][3]))
    print('      in a closed world of N such bodies and weight k: ' + '; '.join('N = %d, k = %d: a/M = %.3f, Q/M = %.3f, G larger by %.1e' % r for r in row))
    ang = max(abs((np.pi - 2 * np.arctan(d / (2 * r))) - 2 * np.arctan(2 * r / d)) for r, d in ((3 * lc, 1e-3), (1., 7.)))
    print('      in the view of radius 3 Compton lengths everything beyond a millimeter lies within %.1e rad of the antipode; hbar R/(G m^2) at a micrometer = %.1e s; weight on a leaf of 10.5 kpc = %.1e'
          % (2 * np.arctan(2 * 3 * lc / 1e-3), hb * 1e-6 / (G * m * m), 10.5e3 * 3.0856775814913673e16 / lc))
    ok('a closed static universe with matter at rest has G M/(c^2 l) = pi/2, so that G m^2/(hbar c) = pi k/2N for N equal bodies, with a/M = N/(pi k) and (Q/M)^2 = 2 N alpha/(pi k); in a world closed on one or on two of them an electron is below extremal for every k >= 1 (worst %.0e)' % max(w, ang), max(w, ang) < 1e-9 and all(r[2] ** 2 + r[3] ** 2 < 1 for r in row))


def frames():
    """Two nodes are two frames; the selection cost of Paper I; an event with more than half of the weight."""
    w = w2 = 0; least = 9; far = []
    for _ in range(200):
        a, b = ref(small(.9)), ref(small(.9)); q = abs(ip(a, b)); least = min(least, q - 1)
        G = np.array([[ip(x, y) for y in (a, b)] for x in (a, b)]); e = np.linalg.eigvalsh(G); w = max(w, abs(e[0] + 1 + q), abs(e[1] + 1 - q))   # one negative and one positive value
        m = int(rng.integers(3, 9)); ks = rng.integers(1, 9, m); z = [cvec() for _ in range(m)]; Z = [np.r_[v / np.linalg.norm(v), 1] for v in z]
        F = sum(k * np.log(abs(ip(a, y)) ** 2) for k, y in zip(ks, Z)) / ks.sum()
        w2 = max(w2, abs(np.prod([abs(K(int(k), a, y)) ** 2 for k, y in zip(ks, Z)]) / np.exp(-ks.sum() * F) - 1))
    # the reference runs along the geodesic to the event u; the lifts of all others go to -u
    u = cvec(); u /= np.linalg.norm(u); cost = []
    others = [v / np.linalg.norm(v) for v in (cvec() for _ in range(6))]
    for t in (0., 3., 6., 9.):
        ch, sh = np.cosh(t), np.sinh(t); lift = lambda v: (v + u * (u.conj() @ v) * (ch - 1) - u * sh) / (ch - (u.conj() @ v) * sh)
        far.append(max(np.linalg.norm(lift(v) + u) for v in others)); T = np.r_[u * sh, ch]
        cost.append([wk * np.log(abs(ip(T, np.r_[u, 1])) ** 2) + (1 - wk) / 6 * sum(np.log(abs(ip(T, np.r_[v, 1])) ** 2) for v in others) for wk in (.4, .6)])
    cost = np.array(cost); near = np.linalg.norm(lift(u) - u)
    ok('two different references are never orthogonal, |<T,T'"'"'>| > 1, so a frame holds one of them (least excess %.0e, worst %.0e); the product of the squared kernels to the events is exp(-K F) (worst %.0e)' % (least, w, w2), least > 0 and max(w, w2) < 1e-8)
    ok('along the geodesic to one event the cost grows if its weight is 0.4 and falls without bound if it is 0.6, and all other events gather at the opposite point, as e^-t (distances %s)' % ', '.join('%.0e' % x for x in far),
       cost[-1, 0] > cost[-2, 0] + .5 and cost[-1, 1] < cost[-2, 1] - .5 and far[-1] < 1e-2 and abs(far[-1] / far[-2] / np.exp(-3) - 1) < .05 and near < 1e-6)


def chains():
    """Chains of references: the angle S/hbar as an area among them (the paragraph after the Proposition)."""
    w = w2 = w3 = w4 = 0; unit = lambda a: a / np.sqrt(-ip(a, a).real); ref = lambda: unit(np.r_[.8 * rng.uniform() * (lambda z: z / np.linalg.norm(z))(cvec()), 1]) * np.exp(1j * rng.uniform(0, 6.28))
    turned = lambda a: (a + np.pi) % (2 * np.pi) - np.pi
    for _ in range(200):
        k = int(rng.integers(1, 9)); A, B = ref(), ref(); c1, c2 = ([A] + [ref() for _ in range(int(rng.integers(1, 5)))] + [B] for _ in range(2))
        one = lambda c: np.prod([(-ip(a, b)) ** (-k) for a, b in zip(c, c[1:])]); loop = c1 + c2[-2::-1]; psi = -np.angle(np.prod([-ip(a, b) for a, b in zip(loop, loop[1:])]))
        w = max(w, abs(turned(np.angle(one(c1)) - np.angle(one(c2)) - k * psi))); D = abs(one(c1) + one(c2)) ** 2 - abs(one(c1)) ** 2 - abs(one(c2)) ** 2; w = max(w, abs(D - 2 * abs(one(c1) * one(c2)) * np.cos(k * psi)))
    ok('chains of references between two nodes: two with the same ends differ by k times the phase of the closed chain, and their cross term has its cosine (200 pairs, worst %.0e)' % w, w < 1e-9)
    k, b, n = 7, .9, 50; T = ref(); st = [T * np.exp(-1j * b * j / n) for j in range(n + 1)]; p = np.prod([(-ip(x, y)) ** (-k) for x, y in zip(st, st[1:])])
    ok('a line that stays: its phase grows by k times the proper time in units of l/c, without loss (%.0e)' % abs(p - np.exp(1j * k * b)), abs(p - np.exp(1j * k * b)) < 1e-10)
    r = .45; t = np.linspace(0, 2 * np.pi, 4001); L = [unit(np.array([r * np.exp(1j * x), 0, 1])) for x in t]; psi = -sum(np.angle(-ip(a, c)) for a, c in zip(L, L[1:])); area = np.pi * r * r / (1 - r * r)
    form = sum(ip((a + c) / 2, c - a).imag for a, c in zip(L, L[1:]))
    ok('a circle in a complex line: the phase %.6f, the integral of Im <T, dT> %.6f and twice the area %.6f' % (psi, form, 2 * area), abs(psi / 2 / area - 1) < 1e-5 and abs(form / 2 / area - 1) < 1e-5)
    k, a_ = 1e8, 3.; z = lambda q, p_: unit(np.array([(q + 1j * p_) / np.sqrt(2 * k), 0, 1])); L = [z(a_ * np.cos(x), a_ * np.sin(x)) for x in t[::8]]; S = -k * sum(np.angle(-ip(x, y)) for x, y in zip(L, L[1:]))
    ok('small moves of a heavy node: S/hbar of a closed path is its area in place and momentum, %.4f against %.4f' % (S, np.pi * a_ ** 2), abs(S / np.pi / a_ ** 2 - 1) < 1e-4)


def main():
    wave(); frames(); node()
    w = 0
    for _ in range(300):
        g, k, a, b = group(), int(rng.integers(1, 7)), ref(small()), ref(small())
        z = cvec(); z /= np.linalg.norm(z); Z = np.r_[z, 1]; tau = (g @ Z)[2]
        w = max(w, abs(K(k, g @ a, g @ b) / K(k, a, b) - 1), abs(K(k, np.linalg.inv(g) @ T0, Z) * tau ** k - 1))
        be = rng.uniform(-3, 3); w = max(w, abs(K(k, a, np.exp(-1j * be) * a) - np.exp(1j * k * be)))
        rho = np.arccosh(max(1, abs(ip(a, b)))); w = max(w, abs(abs(K(k, a, b)) - np.cosh(rho) ** (-k)))
    ok('(a, b) the kernel is the same after every element of U(2,1); at the leaf it is tau^(-k); along the clock it is exp(ikb), across it is cosh(rho)^(-k) in size (worst %.0e)' % w, w < 1e-9)

    xr, wr = np.polynomial.legendre.leggauss(40); r, wr = (xr + 1) / 2, wr / 2
    xa, wa = np.polynomial.legendre.leggauss(30); al, wa = (xa + 1) * np.pi / 4, wa * np.pi / 4
    n = 40; ph = 2 * np.pi * np.arange(n) / n
    R, A, P1, P2 = np.meshgrid(r, al, ph, ph, indexing='ij'); W = (wr[:, None, None, None] * wa[None, :, None, None]) * (2 * np.pi / n) ** 2 * R ** 3 * np.cos(A) * np.sin(A)
    s1, s2 = R * np.cos(A) * np.exp(1j * P1), R * np.sin(A) * np.exp(1j * P2); q = 1 - R ** 2
    w = 0
    for k in (3, 4, 5, 7):
        for _ in range(3):
            z, y = small(.45), small(.45); a, b = ref(z), ref(y)
            left = ((1 - z.conj()[0] * s1 - z.conj()[1] * s2) / np.sqrt(1 - np.linalg.norm(z) ** 2)) ** (-k)       # K(T, S) K(S, T') with S = (s, 1)/sqrt(q)
            right = ((1 - s1.conj() * y[0] - s2.conj() * y[1]) / np.sqrt(1 - np.linalg.norm(y) ** 2)) ** (-k)
            val = (W * left * right * q ** k / q ** 3).sum() * (k - 1) * (k - 2) / np.pi ** 2
            w = max(w, abs(val / K(k, a, b) - 1))
    ok('(c) the kernel composes: the sum over all references between two gives it back, with the constant (k-1)(k-2)/pi^2 (k = 3, 4, 5, 7, worst %.0e)' % w, w < 1e-6)

    w = 0
    for _ in range(100):
        ks = rng.integers(1, 5, 2); kout = rng.integers(1, 5, 2); S = ref(small()); Ts = [ref(small()) for _ in range(4)]
        f = lambda c: K(ks[0], Ts[0], np.exp(1j * c) * S) * K(ks[1], Ts[1], np.exp(1j * c) * S) * K(kout[0], np.exp(1j * c) * S, Ts[2]) * K(kout[1], np.exp(1j * c) * S, Ts[3])
        m = np.mean([f(c) for c in 2 * np.pi * np.arange(32) / 32]); w = max(w, abs(m - (f(0) if ks.sum() == kout.sum() else 0)))
    ok('(d) the phase of a node averages a product of kernels to zero unless the weights that arrive and leave are equal (worst %.0e)' % w, w < 1e-10)

    errs, loop = [], []
    for k in (1e3, 1e4, 1e5):
        e1 = e2 = 0
        for _ in range(40):
            z, y = small(1.2), small(1.2); a, b = ref(z / np.sqrt(k)), ref(y / np.sqrt(k))
            e1 = max(e1, abs(np.exp(-k * np.log(-ip(a, b))) - np.exp(z.conj() @ y - (np.linalg.norm(z) ** 2 + np.linalg.norm(y) ** 2) / 2)))
            m = lambda c: expm(1j * X(np.zeros((2, 2)), -1j * c / np.sqrt(k)))                                  # moves T0 by c/sqrt(k)
            back = m(-z) @ m(-y) @ m(z) @ m(y) @ T0
            e2 = max(e2, abs(np.exp(-k * np.log(-ip(T0, back))) - np.exp(-2j * np.imag(z.conj() @ y))), abs(np.exp(-k * np.log(-ip(T0, m(y) @ T0))) - np.exp(-np.linalg.norm(y) ** 2 / 2)))
        errs.append(e1); loop.append(e2)
    ok('(e) for large k the kernel is the overlap of two coherent states (errors %s), and two moves done in the two orders differ by the phase 2 Im(b^+c), as position and momentum do (errors %s)'
       % (', '.join('%.0e' % x for x in errs), ', '.join('%.0e' % x for x in loop)), errs[-1] < 1e-4 and errs[0] / errs[-1] > 20 and loop[-1] < 1e-3 and loop[0] / loop[-1] > 20)

    w = 0
    S = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
    for _ in range(100):                                                                                           # the maps of the cubic belong to a reference
        g = group(.4); T = g @ T0; Pi = -np.outer(T, T.conj() @ J); b = cvec(); O = X(np.zeros((2, 2)), b); tilt = np.eye(3) + (np.exp(-1j * np.pi / 2) - 1) * Pi
        Om = g @ O @ np.linalg.inv(g); quarter = tilt @ Om @ np.linalg.inv(tilt)
        w = max(w, np.abs(quarter - g @ X(np.zeros((2, 2)), 1j * b) @ np.linalg.inv(g)).max(), np.abs(S[0] @ S[1] @ S[2] - 1j * np.eye(2)).max())
    ok('(g) at every reference the product of the three maps of the cubic, z -> i z, is the quarter ortho tilt about that reference (worst %.0e)' % w, w < 1e-8)
    chains()
    print('%d of %d hold' % (sum(RES), len(RES)))
    return all(RES)


if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
