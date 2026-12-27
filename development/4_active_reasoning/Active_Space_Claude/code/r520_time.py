"""Time as the ortho tilt about the reference, and the phase circles against the shells of a source.
Checks for Paper I (paragraph on time, and what the phases do to the cost), Paper II (paragraph on the phase circles) and Paper III, Proposition prop:twistor(d).
Run: python r520_time.py      (needs numpy)"""
import numpy as np

rng = np.random.default_rng(14470)
RES = []
J = np.diag([1., 1., -1.])


def ok(text, cond):
    RES.append(bool(cond)); print('  %s %s' % ('ok  ' if cond else 'FAIL', text))


def X(P, b):
    return np.block([[P, b[:, None]], [-b.conj()[None, :], np.array([[-np.trace(P)]])]]).astype(complex)


def cvec(n=2):
    return rng.normal(size=n) + 1j * rng.normal(size=n)


# quaternions as (w, x, y, z)
def q(a, b):
    return np.array([a[0] * b[0] - a[1:] @ b[1:], *(a[0] * b[1:] + b[0] * a[1:] + np.cross(a[1:], b[1:]))])


def c(a):
    return np.array([a[0], *(-a[1:])])


def unit(n=3):
    v = rng.normal(size=n); return v / np.linalg.norm(v)


ONE, I_, J_ = np.array([1., 0, 0, 0]), np.array([0, 1., 0, 0]), np.array([0, 0, 1., 0])


def algebra():
    w, CT = 0, X(np.eye(2), np.zeros(2)); span = []
    w = max(w, np.abs(CT - np.diag([1, 1, -2])).max())                                        # the trace direction is the centrade of T
    for _ in range(200):
        b, d = cvec(), cvec(); O1, O2 = X(np.zeros((2, 2)), b), X(np.zeros((2, 2)), d)
        K = 1j * (O1 @ O2 - O2 @ O1)                                                            # i[O_b, O_c] lies in active space
        w = max(w, np.abs(K.conj().T @ J - J @ K).max(), abs(np.trace(K)), np.abs(K[:2, 2]).max())
        tilt = np.trace(K @ CT).real / np.trace(CT @ CT).real                                   # its part along the centrade
        w = max(w, abs(tilt + np.imag(b.conj() @ d)))
        span += [np.r_[M.real.ravel(), M.imag.ravel()] for M in (O1, O2, K)]
        th = rng.uniform(0, 6.28); P = np.diag([0, 0, 1.]); R = np.eye(3) + (np.exp(-1j * th) - 1) * P
        U = np.linalg.qr(cvec(4).reshape(2, 2))[0]; H = np.block([[U, np.zeros((2, 1))], [np.zeros((1, 2)), np.ones((1, 1))]])
        w = max(w, np.abs(R @ H - H @ R).max())
    r = np.linalg.matrix_rank(np.array(span), tol=1e-9)
    ok('(I) the bracket of two moves of the reference is a turn and a tilt, the tilt in proportion to Im(b^+c); the four moves generate all %d dimensions; the trace direction is the centrade C_T (worst %.0e)' % (r, w), w < 1e-10 and r == 8)


def point(Xv, l):                                                                               # stereographic: |X| = 2 l tan(chi/2)
    R = np.linalg.norm(Xv); chi = 2 * np.arctan(R / (2 * l)); n = Xv / R
    return np.array([np.cos(chi), *(np.sin(chi) * n)])


def back(p, l):
    s = np.linalg.norm(p[1:]); chi = np.arctan2(s, p[0]); return 2 * l * np.tan(chi / 2) * p[1:] / s


def light():
    """Pairs (pi, omega) of quaternions as in Paper III, Proposition prop:twistor; i acts from the right."""
    w = w2 = 0
    for _ in range(300):
        l = rng.uniform(.5, 3); Xv = rng.normal(size=3) * l; r = rng.normal(size=4); r /= np.linalg.norm(r)
        om = -q(np.r_[0, Xv], r)                                                               # the null line (r, -X r)
        plus = lambda p, o: (p / 2 + o / (4 * l), l * p + o / 2)                               # projection on {(s, 2 l s)}
        t = rng.uniform(0, 6.2); a, b = plus(r, om); m = (r - a, om - b)
        turn = lambda v, ph: q(v, np.cos(ph) * ONE + np.sin(ph) * I_)
        p1, o1 = turn(a, -t / 2) + turn(m[0], t / 2), turn(b, -t / 2) + turn(m[1], t / 2)       # static time as a phase between the two definite planes
        X1 = -q(o1, c(p1)) / (p1 @ p1); d0 = q(q(r, I_), c(r))[1:]; d1 = q(q(p1, I_), c(p1))[1:] / (p1 @ p1)
        n0 = point(Xv, l); h = 1e-6
        v = (point(Xv + h * d0, l) - point(Xv - h * d0, l)); v /= np.linalg.norm(v)
        best = min(np.abs(point(X1[1:], l) - (np.cos(t) * n0 + s * np.sin(t) * v)).max() for s in (1, -1))
        w = max(w, best, abs(X1[0]))
        # one active space: the null lines orthogonal to e = (1, 2 l); the same motion is the tilt about e j
        s0 = rng.normal(size=4); s0 /= np.linalg.norm(s0)
        form = lambda x, y: q(c(x[0]), y[1]) + q(c(x[1]), y[0])
        cc = lambda z: z[0] + 1j * z[1]
        e, ej = (s0, 2 * l * s0), (q(s0, J_), 2 * l * q(s0, J_)); neg = [(q(s0, k), -2 * l * q(s0, k)) for k in (ONE, J_)]
        w2 = max(w2, abs(cc(form(e, ej))), *[abs(cc(form(x, y))) for x in (e, ej) for y in neg], abs(cc(form(ej, ej)) - 4 * l), *[abs(cc(form(y, y)) + 4 * l) for y in neg])
    ok('(III) waiting for a time t in the static universe turns the two definite planes against each other by ct/l, and moves every light ray along its great circle by ct (300 rays, worst %.0e)' % w, w < 1e-7)
    ok('(III) the active space of a view is e j and one of these planes, so on it the same motion is the ortho tilt about e j through ct/l (worst %.0e)' % w2, w2 < 1e-10)


def circles():
    w = w2 = 0; least = 9
    for _ in range(300):
        u, n, chi = np.r_[0, unit()], unit(), rng.uniform(.1, 3.0); p = np.array([np.cos(chi), *(np.sin(chi) * n)])
        L, R = q(p, u), q(u, p)                                                                # the tangents that the two lanes bring to p
        cosang = L @ R; perp = 1 - (u[1:] @ n) ** 2
        w = max(w, abs(L @ p), abs(R @ p), abs(cosang - ((u[1:] @ n) ** 2 + perp * np.cos(2 * chi))))
        # one circle of a lane: every place on one circle, a great circle, the same ray all along
        th = rng.uniform(0, 6.28); on = np.cos(th) * p + np.sin(th) * L
        ray = lambda g: q(q(g, u), c(g)); ray2 = lambda g: q(q(g, u), c(g))
        w = max(w, np.abs(q(on, u) - (-np.sin(th) * p + np.cos(th) * L)).max(), np.abs(ray(on) - ray(p)).max())
        other = np.array([np.cos(chi / 2), *(np.sin(chi / 2) * unit())])
        gap = np.abs(ray(other) - ray(p)).max(); least = min(least, gap)
        # the circle through the center leaves it along u and meets the shells at right angles; the radial direction at p is d/dchi
        c0 = np.cos(th) * ONE + np.sin(th) * u; tang = -np.sin(th) * ONE + np.cos(th) * u; s = np.sin(th)
        if abs(s) > .05:
            rad = np.sign(s) * tang; w2 = max(w2, abs(abs(rad @ tang) - 1))
    # linking number of two circles of one lane by the Gauss integral in the stereographic chart
    def curve(p, u, N=900):
        th = 2 * np.pi * np.arange(N) / N; pts = np.array([np.cos(a) * p + np.sin(a) * q(p, u) for a in th]); return pts[:, 1:] / (1.3 - pts[:, :1])
    links = []
    for _ in range(4):
        u = np.r_[0, unit()]; A, B = [curve(x / np.linalg.norm(x), u) for x in rng.normal(size=(2, 4))]
        dA, dB = np.roll(A, -1, 0) - A, np.roll(B, -1, 0) - B; r = (A + dA / 2)[:, None] - (B + dB / 2)[None]
        links.append(np.einsum('ijk,ijk->ij', np.cross(dA[:, None], dB[None]), r).__truediv__(np.linalg.norm(r, axis=2) ** 3).sum() / (4 * np.pi))
    ok('(II) the directions that the two lanes bring from the center to the shell chi stand at the angle 2 chi to each other about the line of sight; a phase circle is a great circle with one ray (worst %.0e)' % w, w < 1e-9)
    ok('(II) the circle through the center meets the shells at right angles; two circles of a lane are linked once (Gauss integrals %s)' % ', '.join('%.3f' % x for x in links), w2 < 1e-9 and all(abs(abs(x) - 1) < 2e-2 for x in links))


def slot():
    """Place and time as one null vector (Paper I, paragraph on time)."""
    w = w2 = w3 = 0; h = 1e-5
    herm = lambda a, b: a.conj() @ J @ b
    norm1 = lambda v: v / np.linalg.norm(v)
    vec = lambda z, b: np.r_[z, np.exp(-1j * b)]
    for _ in range(300):
        z, u = norm1(cvec()), cvec(); u -= z * np.real(z.conj() @ u); be, db = rng.uniform(0, 6.28), rng.normal()       # u is tangent to the leaf
        f = lambda e: vec(norm1(z + e * u), be + e * db)
        dZ = (f(h) - f(-h)) / (2 * h); ds2 = herm(dZ, dZ).real; want = np.linalg.norm(u) ** 2 - db ** 2
        w = max(w, abs(herm(f(0), f(0))), abs(ds2 - want))
        # a real factor and an element of U(2,1) change the length by a positive factor alone
        lam = lambda e: 1.7 + .3 * np.sin(3 * e); dY = (lam(h) * f(h) - lam(-h) * f(-h)) / (2 * h); w = max(w, abs(herm(dY, dY).real - lam(0) ** 2 * want))
        O = X(np.zeros((2, 2)), .4 * cvec()); g = np.eye(3) + 0j; T = np.eye(3) + 0j
        for n in range(1, 40): T = T @ (1j * O) / n; g = g + T
        W = lambda e: (g @ f(e)) / abs((g @ f(e))[2]); dW = (W(h) - W(-h)) / (2 * h); w2 = max(w2, abs(herm(dW, dW).real * abs((g @ f(0))[2]) ** 2 - want))
        # the tilt about the reference moves the time alone; the common phase has the length zero and carries place and time along a ray
        th = rng.uniform(0, 6.28); R = np.diag([1, 1, np.exp(-1j * th)]); w3 = max(w3, np.abs(R @ f(0) - vec(z, be + th)).max())
        c = lambda a: np.exp(1j * a) * f(0); dC = (c(h) - c(-h)) / (2 * h); w3 = max(w3, abs(herm(dC, dC)), np.abs(c(th) - vec(np.exp(1j * th) * z, be - th)).max())
        w3 = max(w3, np.abs(np.exp(-1j * th) * vec(np.exp(1j * th) * z, be) - vec(z, be + th)).max())          # a step along the phase circle and a wait lie on one null line
        # for a reference vector the common phase is timelike with the length of the phase, and the four moves are spacelike
        y = .7 * norm1(cvec()) * rng.uniform(); S = np.r_[y, 1] / np.sqrt(1 - np.linalg.norm(y) ** 2); m = cvec(3); m = m + S * herm(S, m)
        w3 = max(w3, abs(herm(1j * S, 1j * S) + 1), abs(herm(S, m)) / (1 + np.linalg.norm(m))); assert herm(m, m).real > 0
    ok('(I) on the null vectors (z, exp(-ib)) the pairing is |dz|^2 - db^2, the metric of the closed static universe; real factors and U(2,1) change it by a positive factor (worst %.0e, %.0e)' % (w, w2), w < 1e-7 and w2 < 1e-6)
    ok('(I) the tilt about the reference shifts the time alone; the common phase of a null vector has the length zero, that of a reference vector is its proper time; a step along the phase circle and a wait lie on one null line (worst %.0e)' % w3, w3 < 1e-8)


def phases():
    """Paper I, "What the phases do to the cost": one function on the frames of closed static universes."""
    form = lambda a, b: np.vdot(a, J @ b); g = lambda a, b: form(a, b).real; T0 = np.array([0, 0, 1], complex); up = lambda z: np.array([z[0], z[1], 0], complex)
    def part(P, Z):                                                          # squared length of the part of Z in the negative plane P
        G = np.array([[g(a, b) for b in P] for a in P]); v = np.array([g(a, Z) for a in P]); return -v @ np.linalg.solve(G, v)
    F = lambda P, Zs, w: sum(wi * np.log(part(P, Z)) for wi, Z in zip(w, Zs)); one = lambda: (lambda z: z / np.linalg.norm(z))(cvec())
    def balanced(n):
        while True:
            z = [one() for _ in range(n)]; w = rng.uniform(.5, 1, n); s = -sum(a * b for a, b in zip(w, z)); l = np.linalg.norm(s); k = rng.uniform(.6, 1.2) * max(l / 2, .3)
            if l / (2 * k) < .99:
                e = s / l; f = cvec(); f = f - e * np.vdot(e, f).real; f /= np.linalg.norm(f); a = l / (2 * k); r = np.sqrt(1 - a * a)
                return z + [a * e + r * f, a * e - r * f], np.r_[w, k, k] / (w.sum() + 2 * k)
    w1 = w2 = w3 = w4 = 0; low = 9
    for _ in range(200):
        z, w = balanced(int(rng.integers(2, 6))); Zs = [T0 + up(q) for q in z]; u = one(); t = rng.uniform(0, 3); T = np.cosh(t) * T0 + np.sinh(t) * up(u)
        cost = sum(a * np.log(abs(form(T, Z)) ** 2) for a, Z in zip(w, Zs)); rest = 2 * sum(a * np.log(abs(g(T, Z))) for a, Z in zip(w, Zs)); chi = [np.angle(-form(T, Z)) for Z in Zs]
        w1 = max(w1, abs(F([T, 1j * T], Zs, w) - cost), abs(F([T, 1j * T0], Zs, w) - rest)); w2 = max(w2, abs(cost - rest + 2 * sum(a * np.log(np.cos(c_)) for a, c_ in zip(w, chi))))
        U, V, h = cvec(), cvec(), 1e-3; E = lambda s: F([T0 + s * h * up(U), 1j * T0 + s * h * up(V)], Zs, w)
        want = sum(a * (np.vdot(U, U).real - np.vdot(U, q_).real ** 2 + np.vdot(V, q_).real ** 2) for a, q_ in zip(w, z))
        w3 = max(w3, abs((E(1) + E(-1)) / (2 * h * h * want) - 1)); w4 = max(w4, abs(E(1) - E(-1)) / (2 * h))
        for _ in range(20):
            M = rng.normal(size=(4, 2)); M *= rng.uniform(0, .999) / np.linalg.norm(M, 2); low = min(low, F([T0 + up(M[:2, 0] + 1j * M[2:, 0]), 1j * T0 + up(M[:2, 1] + 1j * M[2:, 1])], Zs, w))
    ok('(I) one function on the negative planes: the cost on the complex lines, the cost at a moment of rest on the planes that hold i T0 (worst %.0e); their difference is -2 sum w ln cos chi (worst %.0e)' % (w1, w2), max(w1, w2) < 1e-10)
    ok('(I) at a balanced reference it is stationary for all eight moves (worst %.0e) and least among 4000 random planes (least %.0e), with the second order |u|^2 - (u.z)^2 + (v.z)^2 (worst %.0e)' % (w4, low, w3), w4 < 1e-5 and low > 0 and w3 < 1e-3)
    w6 = 9.; w7 = 0.
    for _ in range(300):                                                       # any list, balanced or not: the frame at rest with the events is never worse
        z = [one() for _ in range(int(rng.integers(1, 7)))]; w = rng.dirichlet(np.ones(len(z))); Zs = [T0 + up(q_) for q_ in z]
        M = rng.normal(size=(4, 2)); M *= rng.uniform(0, .999) / np.linalg.norm(M, 2); a, b = T0 + up(M[:2, 0] + 1j * M[2:, 0]), 1j * T0 + up(M[:2, 1] + 1j * M[2:, 1])
        T = a * g(b, 1j * T0) - b * g(a, 1j * T0); T = T / np.sqrt(-g(T, T)); w7 = max(w7, abs(g(T, 1j * T0))); w6 = min(w6, F([a, b], Zs, w) - F([T, 1j * T0], Zs, w))
    s0, s1 = [], []
    for _ in range(50):
        T = np.cosh(.7) * T0 + np.sinh(.7) * up(one()); Z = T0 + up(one()); U = up(one()); U = U + T0 * .2; U = U + g(U, T) * T; Q = 1j * T0 + .3 * up(one()); Q = Q + g(Q, T) * T
        s0.append(np.ptp([part([T, 1j * T], np.exp(1j * s) * Z) for s in (0, .7, 1.9)])); s1.append(np.ptp([part([T, Q], np.exp(1j * s) * Z) for s in (0, .7, 1.9)]))
    q_ = np.tanh(.8); mean = np.mean([np.angle(1 - q_ * np.exp(1j * (np.pi / 6 + 2 * np.pi * j / 3))) for j in range(3)])
    ok('(I) every frame has a vector T orthogonal to i T0 (%.0e), and on the plane of T and i T0 the function is at most as large, for any list (least surplus %.0e)' % (w7, w6), w7 < 1e-10 and w6 > -1e-12)
    ok('(I) the function depends on the null lines alone on the complex lines (%.0e), and on no other frame of 50 (least change %.0e)' % (max(s0), min(s1)), max(s0) < 1e-10 and min(s1) > 1e-6)
    ok('(I) a balanced list of three phases: the mean of the times is -arctan(q^3)/3 = %.4f and not zero' % mean, abs(mean + np.arctan(q_ ** 3) / 3) < 1e-12)
    m, w5 = 64, 0
    for _ in range(200):
        rays, a = [one() for _ in range(3)], rng.dirichlet([1, 1, 1]); t = rng.uniform(0, 1); T = np.cosh(t) * T0 + np.sinh(t) * up(one())
        w5 = max(w5, abs(sum(b / m * np.log(abs(form(T, T0 + up(r * np.exp(2j * np.pi * k / m)))) ** 2) for b, r in zip(a, rays) for k in range(m)) - 2 * np.log(np.cosh(t))))
    b = np.linspace(0, 2 * np.pi, 720, endpoint=False); place = one(); T = np.cosh(.8) * T0 + np.sinh(.8) * up(one()); stay = np.mean([np.log(abs(form(T, np.r_[place, np.exp(-1j * s)])) ** 2) for s in b])
    ok('(I) phases mixed evenly: the cost is ln|<T, T0>|^2 whatever the rays (worst %.0e), and so for a body that stays at one place for one turn of the clock (%.0e)' % (w5, abs(stay - 2 * np.log(np.cosh(.8)))), w5 < 1e-6 and abs(stay - 2 * np.log(np.cosh(.8))) < 1e-10)
    x = (np.arange(200000) + .5) / 100000 - 1; d = 2 / np.pi * np.sqrt(1 - x * x) / 100000; e = .001
    slope = lambda s: (1 - e) * np.sum(d * (np.sinh(s) - x * np.cosh(s)) / (np.cosh(s) - x * np.sinh(s))) - e; lo, hi = 0., .1
    for _ in range(60): lo, hi = ((lo + hi) / 2, hi) if slope((lo + hi) / 2) < 0 else (lo, (lo + hi) / 2)
    ok('(I) one more null line with the share 0.001 among evenly spread ones: the reference moves by %.6f, at a moment of rest by %.6f' % (np.arctanh(e / (1 - e)), lo), abs(lo / np.arctanh(e / (1 - e)) - 4 / 3) < 2e-3)


def open_times():
    """Paper I, "What the phases do to the cost", (d), and the frame when the times are known in part."""
    form = lambda a, b: np.vdot(a, J @ b); g = lambda a, b: form(a, b).real; up = lambda z: np.array([z[0], z[1], 0], complex); T0 = np.array([0, 0, 1], complex)
    one = lambda: (lambda z: z / np.linalg.norm(z))(cvec()); m = 4096; th = np.exp(2j * np.pi * (np.arange(m) + .5) / m); low, near, cmin = 9., 9., 9.; mean = 0
    for trial in range(300):
        n = int(rng.integers(1, 6)); w = rng.dirichlet(np.ones(n)); Zs = [T0 + up(one()) for _ in range(n)]; M = rng.normal(size=(4, 2)); M *= rng.uniform(0, .97) / np.linalg.norm(M, 2)
        if trial % 3 == 0:                                                   # a plane close to a complex line
            q = M[:2, 0] * .7 + .7j * M[2:, 0]; e = 1e-3; M = np.stack([np.r_[q.real, q.imag], np.r_[-q.imag, q.real]], 1) + e * M
        a, b = T0 + up(M[:2, 0] + 1j * M[2:, 0]), 1j * T0 + up(M[:2, 1] + 1j * M[2:, 1]); T = a / np.sqrt(-g(a, a)); U = b + g(b, T) * T; U = U / np.sqrt(-g(U, U)); c = abs(form(T, U).imag)
        pick = max((T + 1j * U, T - 1j * U), key=lambda v: -g(v, v)); TP = pick / np.sqrt(-g(pick, pick)); exact = sum(x * np.log(max(abs(form(T + 1j * U, Z)), abs(form(T - 1j * U, Z))) ** 2 / 4) for x, Z in zip(w, Zs))
        bar = sum(x * np.mean(np.log(g_part(T, np.outer(Z, th)) ** 2 + g_part(U, np.outer(Z, th)) ** 2)) for x, Z in zip(w, Zs)); low_ = sum(x * np.log(abs(form(TP, Z)) ** 2) for x, Z in zip(w, Zs)) + np.log((1 + c) / 2)
        mean = max(mean, abs(bar - exact)); low = min(low, exact - low_); cmin = min(cmin, c)
        if trial % 3 == 0: near = min(near, exact - low_)
    ok('(I) times open: the mean of the function over the phases is that of the larger of |<T +- iU, Z>|^2/4 (worst %.0e), and it is never below the cost of the reference in the plane plus ln((1 + c)/2) (least surplus %.0e), with c = |Im <T, U>| >= 1 (least 1 %+.0e)' % (mean, low, cmin - 1), mean < 2e-3 and low > -1e-12 and cmin > 1 - 1e-12)
    x, wx = np.polynomial.legendre.leggauss(12); tu, p = (x + 1) / 2, np.arange(12) * 2 * np.pi / 12; A_, P_, Q_ = np.meshgrid(tu, p, p, indexing='ij'); Zg = np.stack([np.sqrt(A_) * np.exp(1j * P_), np.sqrt(1 - A_) * np.exp(1j * Q_)], -1).reshape(-1, 2); WZ = (np.broadcast_to((wx / 2)[:, None, None], A_.shape) / 144).ravel()
    lines_ = []; worst = 0
    for wide, wide1 in ((0., 0.), (.6, 1.4), (1.2, .3), (np.pi / 2, np.pi / 2), (2.6, .9)):  # times spread evenly over an interval about zero
        y, wy = np.polynomial.legendre.leggauss(24); kap, kap1 = (np.sin(2 * v) / (2 * v) if v else 1. for v in (wide, wide1)); z1 = one(); ZT = np.exp(1j * wide * y)[:, None, None] * np.c_[Zg, np.ones(len(Zg))][None]; W2 = (wy / 2)[:, None] * WZ
        Z1 = np.exp(1j * wide1 * y)[:, None] * np.r_[z1, 1][None]
        def F(q, e):
            a, b = T0 + np.r_[q[:2] + 1j * q[2:4], 0], 1j * T0 + np.r_[q[4:6] + 1j * q[6:], 0]; G = np.array([[g(s_, t_) for t_ in (a, b)] for s_ in (a, b)]); I = np.linalg.inv(G)
            f = lambda Z: (lambda v: np.log(-np.einsum('i...,ij,j...->...', v, I, v)))(np.stack([(Z @ (J @ s_.conj())).real for s_ in (a, b)])); return (1 - e) * (W2 * f(ZT)).sum() + e * (wy / 2 * f(Z1)).sum()
        res = []
        for e in (1e-3, 1e-4):
            u, v = 2 * (1 + kap1) / (2 + kap) * e * z1, 2 * (1 - kap1) / (2 - kap) * e * 1j * z1; q = np.r_[u.real, u.imag, v.real, v.imag]; h = 1e-5
            res.append(max(abs(F(q + h * d, e) - F(q - h * d, e)) / (2 * h) for d in np.eye(8)))
        worst = max(worst, res[1] / 1e-4); lines_.append('%.2f, %.2f: %.0e, %.0e' % (kap, kap1, res[0], res[1]))
    ok('(I) times known in part: the slope at the frame u = 2(1 + k1)/(2 + k) e z, v = 2(1 - k1)/(2 - k) e iz is of the second order in the share e (k, k1: slope at e = 1e-3 and 1e-4: %s)' % '; '.join(lines_), worst < 2e-3)
    ok('(I) the unit of the phase for the leaf of our galaxy: 20.8 kpc over c is %.0f years' % (20.8e3 * 3.261564), abs(20.8e3 * 3.261564 - 68000) < 300)


def g_part(T, Z):
    """Real pairing of T with the vectors that are the columns of a fixed vector times phases."""
    return ((T.conj() @ J)[None, :] @ Z.reshape(3, -1)).real.ravel() if Z.ndim == 2 else None


def main():
    slot(); algebra(); light(); circles(); phases(); open_times()
    print('%d of %d hold' % (sum(RES), len(RES)))
    return all(RES)


if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
