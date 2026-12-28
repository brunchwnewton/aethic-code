"""Time as the ortho tilt about the reference, and the phase circles against the shells of a source.
Checks for Paper I (paragraph on time, and what the phases do to the cost), Paper II (paragraph on the phase circles) and Paper III, Proposition prop:twistor(d).
Run: python r520_time.py      (needs NumPy, and SciPy and SymPy for the last two parts; about half a minute)"""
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
    """Paper I, "What the phases do to the cost", (d) and (e), and the frame when the times are known in part."""
    form = lambda a, b: np.vdot(a, J @ b); g = lambda a, b: form(a, b).real; up = lambda z: np.array([z[0], z[1], 0], complex); T0 = np.array([0, 0, 1], complex)
    one = lambda: (lambda z: z / np.linalg.norm(z))(cvec()); m = 512; th = np.exp(2j * np.pi * (np.arange(m) + .5) / m); w1 = w2 = w3 = w4 = 0; cmin = 9.

    def split(a, b):                                                         # the reference p and the departure d of the plane spanned by a and b
        T = a / np.sqrt(-g(a, a)); U = b + g(b, T) * T; U = U / np.sqrt(-g(U, U)); U = U if form(T, U).imag > 0 else -U; c = form(T, U).imag; k = np.sqrt((1 + c) / 2)
        return T, U, c, (T + 1j * U) / 2 / k, (T - 1j * U) / 2 / k
    for trial in range(300):
        M = rng.normal(size=(4, 2)); M *= rng.uniform(0, .97) / np.linalg.norm(M, 2)
        if trial % 3 == 0:                                                   # a plane close to a complex line
            q = M[:2, 0] * .7 + .7j * M[2:, 0]; M = np.stack([np.r_[q.real, q.imag], np.r_[-q.imag, q.real]], 1) + 1e-3 * M
        T, U, c, p, d = split(T0 + up(M[:2, 0] + 1j * M[2:, 0]), 1j * T0 + up(M[:2, 1] + 1j * M[2:, 1])); k = 1 / np.sqrt(1 - g(d, d)); cmin = min(cmin, c)
        w1 = max(w1, abs(form(p, p) + 1), abs(form(p, d)), np.abs(T - k * (p + d)).max(), np.abs(U + 1j * k * (p - d)).max())
        for _ in range(3):
            Z = (T0 + up(one())) * np.exp(1j * rng.uniform(0, 6.28)); a = form(p, Z); chi = np.angle(-a); lift = Z / -a - p; size = g(T, Z) ** 2 + g(U, Z) ** 2
            w2 = max(w2, abs(size / abs(a) ** 2 * (1 - g(d, d)) - abs(1 - np.exp(-2j * chi) * form(lift, d)) ** 2))
            logs = np.log(g_part(T, np.outer(Z, th)) ** 2 + g_part(U, np.outer(Z, th)) ** 2); w3 = max(w3, abs(np.mean(logs) - np.log(abs(a) ** 2) + np.log(1 - g(d, d))))
            w4 = max(w4, abs(np.mean(logs * th ** 2) + np.exp(-2j * chi) * form(lift, d)))
    ok('(I) every frame is spanned by p + d and i(p - d) (worst %.0e, least c - 1 %.0e), and |Z|^2 in it is |<p,Z>|^2 |1 - exp(-2 i chi) <z,d>|^2/(1 - |d|^2) (worst %.0e)' % (w1, cmin - 1, w2), max(w1, w2) < 1e-10 and cmin > 1 - 1e-12)
    ok('(I) times open: the mean of the logarithm is ln |<p,Z>|^2 - ln(1 - |d|^2) (worst %.0e), and its second harmonic is -<z,d> (worst %.0e)' % (w3, w4), max(w3, w4) < 1e-11)
    F = lambda a, b, Zs, w: (lambda V, G: w @ np.log(-np.einsum('in,ij,jn->n', V, np.linalg.inv(G), V)))(np.stack([(Zs @ (J @ a.conj())).real, (Zs @ (J @ b.conj())).real]), np.array([[g(a, a), g(a, b)], [g(a, b), g(b, b)]]))
    low = 9.; first = 0.; n_ = 24
    for _ in range(60):                                                      # lists that obey both balances: four lifts +-z with times that cancel, turned and weighted at random
        z = [one() for _ in range(n_ // 4)]; ch = rng.uniform(0, np.pi, n_ // 4); lifts = np.array([q * s_ for q in z for s_ in (1, -1, 1, -1)]); chi = np.array([c_ + s_ for c_ in ch for s_ in (0, 0, np.pi / 2, np.pi / 2)]); w = np.repeat(rng.dirichlet(np.ones(n_ // 4)) / 4, 4)
        w = w * np.tile(np.r_[1.3, 1.3, .7, .7], n_ // 4)                    # the times of a pair need not balance, since the lifts do
        assert np.abs(w @ lifts).max() < 1e-12 and np.abs((w * np.exp(2j * chi)) @ lifts).max() < 1e-12
        Zs = np.exp(1j * chi)[:, None] * np.c_[lifts, np.ones(n_)]; base = F(T0, 1j * T0, Zs, w)
        for _ in range(40):
            M = rng.normal(size=(4, 2)); M *= rng.uniform(0, .98) / np.linalg.norm(M, 2); low = min(low, F(T0 + up(M[:2, 0] + 1j * M[2:, 0]), 1j * T0 + up(M[:2, 1] + 1j * M[2:, 1]), Zs, w) - base)
        z = np.array([one() for _ in range(5)]); chi = rng.uniform(0, np.pi, 5); w = rng.dirichlet(np.ones(5)); Zs = np.exp(1j * chi)[:, None] * np.c_[z, np.ones(5)]; mv, dp, h = cvec(), cvec(), 1e-5
        slope = (F(T0 + h * up(mv + dp), 1j * T0 + 1j * h * up(mv - dp), Zs, w) - F(T0 - h * up(mv + dp), 1j * T0 - 1j * h * up(mv - dp), Zs, w)) / 2 / h
        first = max(first, abs(slope + 2 * (w @ (z.conj() @ mv + np.exp(-2j * chi) * (z.conj() @ dp))).real))
    ok('(I) a list that obeys both balances: its complex line is the best of 2400 planes (least surplus %.0e); for any list the first order is -2 Re sum w (<z,m> + exp(-2 i chi) <z,d>) (worst %.0e)' % (low, first), low > 0 and first < 1e-8)
    x, wx = np.polynomial.legendre.leggauss(12); tu, p_ = (x + 1) / 2, np.arange(12) * 2 * np.pi / 12; A_, P_, Q_ = np.meshgrid(tu, p_, p_, indexing='ij'); Zg = np.stack([np.sqrt(A_) * np.exp(1j * P_), np.sqrt(1 - A_) * np.exp(1j * Q_)], -1).reshape(-1, 2); WZ = (np.broadcast_to((wx / 2)[:, None, None], A_.shape) / 144).ravel()
    lines_ = []; worst = 0; y, wy = np.polynomial.legendre.leggauss(24)
    for wide, wide1 in ((0., 0.), (.6, 1.4), (1.2, .3), (np.pi / 2, np.pi / 2), (np.pi / 2, 0.), (2.6, .9)):  # times spread evenly over an interval about zero
        kap, kap1 = (np.sin(2 * v) / (2 * v) if v else 1. for v in (wide, wide1)); z1 = one(); ZT = (np.exp(1j * wide * y)[:, None, None] * np.c_[Zg, np.ones(len(Zg))][None]).reshape(-1, 3); W2 = ((wy / 2)[:, None] * WZ).ravel(); Z1 = np.exp(1j * wide1 * y)[:, None] * np.r_[z1, 1][None]; res = []
        for e in (1e-3, 1e-4):
            mv, dp = (4 - 2 * kap * kap1) / (4 - kap ** 2) * e * z1, (4 * kap1 - 2 * kap) / (4 - kap ** 2) * e * z1; q = np.r_[mv.real, mv.imag, dp.real, dp.imag]; h = 1e-5
            f = lambda q: (lambda a, b: (1 - e) * F(a, b, ZT, W2) + e * F(a, b, Z1, wy / 2))(T0 + up(q[:2] + q[4:6] + 1j * (q[2:4] + q[6:])), 1j * T0 + 1j * up(q[:2] - q[4:6] + 1j * (q[2:4] - q[6:])))
            res.append(max(abs(f(q + h * d_) - f(q - h * d_)) / (2 * h) for d_ in np.eye(8)))
        worst = max(worst, res[1] / 1e-4); lines_.append('%.2f, %.2f: %.0e, %.0e' % (kap, kap1, res[0], res[1]))
    ok('(I) one more line of the share e: the slope at m = (4 - 2 k k1)/(4 - k^2) e z and d = (4 k1 - 2 k)/(4 - k^2) e z is of the second order (k, k1: slope at e = 1e-3 and 1e-4: %s)' % '; '.join(lines_), worst < 2e-3)
    ok('(I) the unit of the phase for the leaf of our galaxy: 20.8 kpc over c is %.0f years' % (20.8e3 * 3.261564), abs(20.8e3 * 3.261564 - 68000) < 300)


def dated_share():
    """Paper I, after "What the phases do to the cost": one record with a date among lines whose times are open, for any share;
    several dated records; a date that is only not reported; and two records that are one ray and still tip the frame."""
    from scipy.optimize import minimize, brentq
    from scipy.integrate import quad
    ball = lambda u: (lambda v: v / np.sqrt(1 + np.vdot(v, v).real))(u[:2] + 1j * u[2:])
    def boost(m):
        n2 = np.vdot(m, m).real; gam = 1 / np.sqrt(1 - n2); Bm = np.zeros((3, 3), complex)
        Bm[:2, :2] = np.eye(2) + ((gam - 1) / n2 if n2 > 1e-300 else .5) * np.outer(m, m.conj()); Bm[:2, 2], Bm[2, :2], Bm[2, 2] = gam * m, gam * m.conj(), gam
        return Bm
    def plane(x):
        m, d = ball(x[:4]), ball(x[4:]); Bm = boost(m); p, dd = Bm @ np.array([0, 0, 1.], complex), Bm @ np.r_[d, 0]; k = 1 / np.sqrt(1 - np.vdot(d, d).real)
        return k * (p + dd), 1j * k * (p - dd), m, d, Bm
    TH = np.exp(2j * np.pi * np.arange(96) / 96)
    def cost(x, Zo, wo, Zd, wd):
        T, U = plane(x)[:2]; a, b = (Zo @ (J @ T.conj())).conj(), (Zo @ (J @ U.conj())).conj(); a2, b2 = (Zd @ (J @ T.conj())).conj(), (Zd @ (J @ U.conj())).conj()
        return wo @ np.log(np.outer(a, TH).real ** 2 + np.outer(b, TH).real ** 2).mean(axis=1) + wd @ np.log(a2.real ** 2 + b2.real ** 2)
    def null(n):
        z = rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2)); z /= np.linalg.norm(z, axis=1)[:, None]; return np.c_[z, np.ones(n)]
    def best(*a, tries=3):
        out = None
        for _ in range(tries):
            r = minimize(cost, rng.normal(size=8) * .2, args=a, method='BFGS', options={'gtol': 1e-9, 'maxiter': 2000})
            out = r if out is None or r.fun < out.fun - 1e-12 else out
        return out
    def lines_alone(Z, w):
        f = lambda u: w @ np.log(abs(Z @ (J @ (boost(ball(u)) @ np.array([0, 0, 1.], complex)).conj())) ** 2)
        return ball(minimize(f, np.zeros(4), method='BFGS', options={'gtol': 1e-10}).x)
    # the same plane for (p, d) and (e^{ia} p, e^{-ia} d)
    T0 = np.array([0, 0, 1.], complex); d = np.r_[cvec() * .2, 0]; al = .7; proj = lambda a, b: (lambda V: V @ np.linalg.solve(V.T @ np.kron(np.eye(2), J) @ V, V.T @ np.kron(np.eye(2), J)))(np.stack([np.r_[a.real, a.imag], np.r_[b.real, b.imag]], 1))
    ok('(I) the pair (p, d) is fixed up to (e^{ia} p, e^{-ia} d): the same plane to %.0e, and another one for (e^{ia} p, d): %.2f' % (
        abs(proj(T0 + d, 1j * (T0 - d)) - proj(np.exp(1j * al) * T0 + np.exp(-1j * al) * d, 1j * (np.exp(1j * al) * T0 - np.exp(-1j * al) * d))).max(), abs(proj(T0 + d, 1j * (T0 - d)) - proj(np.exp(1j * al) * T0 + d, 1j * (np.exp(1j * al) * T0 - d))).max()),
        abs(proj(T0 + d, 1j * (T0 - d)) - proj(np.exp(1j * al) * T0 + np.exp(-1j * al) * d, 1j * (np.exp(1j * al) * T0 - np.exp(-1j * al) * d))).max() < 1e-12)
    rows, worst = [], 0
    for eps in (.05, .2, .4):
        Zo = null(12); wo = np.full(12, (1 - eps) / 12); Zd = np.exp(1j * rng.uniform(0, 6)) * null(1); wd = np.array([eps])
        r = best(Zo, wo, Zd, wd); T, U, m, d, Bm = plane(r.x); m0 = lines_alone(np.r_[Zo, Zd], np.r_[wo, wd])
        c0 = -np.vdot(Bm[:, 2], J @ Zd[0]); chi = np.angle(c0); zl = np.linalg.solve(Bm, Zd[0] / c0)[:2]
        worst = max(worst, abs(np.linalg.norm(d) - eps / (1 - eps)), np.linalg.norm(m - m0), np.linalg.norm(d - np.linalg.norm(d) * np.exp(2j * chi) * zl))
        rows.append('%.2f: %.6f' % (eps, np.linalg.norm(d)))
    ok('(I) one dated record of the share e among twelve lines with open times, best of all planes: |d| = e/(1-e) (%s), along its lift turned by twice its time, and the reference is that of the lines alone (worst %.0e)' % ('; '.join(rows), worst), worst < 2e-6)
    t = [minimize(lambda t: 2 * (1 - e) * np.log(np.cosh(t[0])) - 2 * e * t[0], [.1], tol=1e-12).x[0] for e in (.1, .3)]
    ok('(I) among evenly spread lines the reference lies as far out, tanh t = e/(1-e): %.5f and %.5f for e = 0.1 and 0.3' % (np.tanh(t[0]), np.tanh(t[1])), abs(np.tanh(t[0]) - 1 / 9) < 1e-4 and abs(np.tanh(t[1]) - 3 / 7) < 1e-4)
    over = -9
    for _ in range(8):
        a = rng.uniform(.05, .45); k = int(rng.integers(2, 6)); Zo = null(10); wo = np.full(10, (1 - a) / 10); Zd = np.exp(1j * rng.uniform(0, 6, k))[:, None] * null(k); wd = rng.dirichlet(np.ones(k)) * a
        over = max(over, np.linalg.norm(plane(best(Zo, wo, Zd, wd, tries=2).x)[3]) - a / (1 - a))
    ok('(I) several dated records with the share a in all: |d| stays below a/(1-a) (largest difference in 8 draws %.3f)' % over, over < 1e-6)
    f = np.array([1., 0], complex); eps = .2; lf = np.array([[1, 0], [-1, 0], [1j, 0], [-1j, 0], [0, 1], [0, -1], [0, 1j], [0, -1j]], complex); Zo = np.c_[lf, np.ones(8)]; wo = np.full(8, (1 - eps) / 8); got = []
    for dates in ((0, 0), (0, np.pi / 2)):
        Zd = np.array([np.exp(1j * dates[0]) * np.r_[f, 1], np.exp(1j * dates[1]) * np.r_[-f, 1]]); T, U, m, d, Bm = plane(best(Zo, wo, Zd, np.array([eps / 2, eps / 2]), tries=2).x); got.append((np.linalg.norm(m), np.linalg.norm(d)))
    ok('(I) two records with opposite lifts are one ray: at one time they tip nothing (|m| %.0e, |d| %.0e), a quarter turn apart they tip the frame as one record of their share (|m| %.0e, |d| %.4f, e/(1-e) = %.4f)' % (got[0] + got[1] + (eps / (1 - eps),)),
       max(got[0]) < 1e-5 and got[1][0] < 1e-5 and abs(got[1][1] - eps / (1 - eps)) < 1e-5)
    K = lambda a, x: (1 - a) ** 2 * (1 + a * x) / (1 - a * x) ** 3; ph = 2 * np.pi * np.arange(4096) / 4096
    wk = max(abs(np.mean(((1 - a) / abs(1 - np.sqrt(a * x) * np.exp(2j * ph)) ** 2) ** 2) - K(a, x)) for a in (.05, .4, .8) for x in (.1, .6, 1.))
    V = lambda a: -.5 * quad(lambda x: np.log(K(a, x)), 0, 1)[0]; Bf = lambda a: 1 - quad(lambda x: x * (1 - a) * (.5 / (1 + a * x) + 1.5 / (1 - a * x)), 0, 1)[0]
    rr = lambda e: brentq(lambda r: r * Bf(r * r) - e / (1 - e), 0, .9999999, xtol=1e-15)
    ok('(I) a time that is not reported: the likelihood |Z|^-4 summed over it is (1-a)^2 (1+ax)/(1-ax)^3 (worst %.0e); evenly spread lines then hold the departure by a^2/3 = |d|^4/3 (V/a^2 = %.5f at a = 0.001)' % (wk, V(1e-3) / 1e-6), wk < 1e-12 and abs(V(1e-3) / 1e-6 - 1 / 3 - 1e-3 / 6) < 1e-5)
    ok('(I) one dated record then gives |d| = %.6f, %.5f, %.4f for e = 1e-9, 1e-6, 1e-3, against (3e/2)^(1/3) = %.6f, %.5f, %.4f; with lines spread in time it gives e/(1-e)' % (rr(1e-9), rr(1e-6), rr(1e-3), 1.5e-9 ** (1 / 3), 1.5e-6 ** (1 / 3), 1.5e-3 ** (1 / 3)),
       abs(rr(1e-9) / 1.5e-9 ** (1 / 3) - 1) < 1e-5 and abs(rr(1e-3) - .114632) < 1e-5)


def g_part(T, Z):
    """Real pairing of T with the vectors that are the columns of a fixed vector times phases."""
    return ((T.conj() @ J)[None, :] @ Z.reshape(3, -1)).real.ravel() if Z.ndim == 2 else None


def date_matrix():
    """Round R1505, after ChatGPT's third review: the matrix of dates T = sum w Z Z^T, its square with the conjugate, the singlet det T,
    a doublet that has the charges of the Higgs field for every clock, the turns that keep a frame, and the phase of a departure as a date."""
    import itertools
    import sympy as sp
    from scipy import integrate
    from scipy.linalg import expm
    r5 = np.random.default_rng(1505); cv = lambda *s: r5.normal(size=s) + 1j * r5.normal(size=s)

    def records(n):
        z = cv(2, n); z /= np.linalg.norm(z, axis=0); return np.vstack([z, np.ones(n)]) * np.exp(1j * r5.uniform(-np.pi, np.pi, n))

    def objs(Z, w):
        T = (Z * w) @ Z.T; M = T @ J @ T.conj() @ J; c0 = np.trace(M) / 3; return T, c0, M - c0 * np.eye(3), np.linalg.det(T)
    e = np.zeros(6)
    for _ in range(200):
        Z = records(7); w = r5.dirichlet(np.ones(7)); T, c0, Xm, S = objs(Z, w); R = cv(3, 3); g = expm(.3 * J @ (R - R.conj().T)); T1, c1, X1, S1 = objs(g @ Z, w)
        trip = sum(w[i] * w[j] * w[k] * np.linalg.det(Z[:, [i, j, k]]) ** 2 for i, j, k in itertools.combinations(range(7), 3))
        zz = Z[:2] / Z[2]; rho = (zz * w) @ zz.conj().T; mu = zz @ w
        e = np.maximum(e, [max(np.abs(Xm.conj().T @ J - J @ Xm).max(), abs(np.trace(Xm)), abs(c0.imag)), abs(abs(S) ** 2 - (c0 ** 3 - c0 * np.trace(Xm @ Xm) / 2 + np.linalg.det(Xm))),
                           abs(S - trip), max(abs(S1 - np.linalg.det(g) ** 2 * S), np.abs(X1 - g @ Xm @ np.linalg.inv(g)).max()),
                           max(0, abs(S) - np.linalg.det(rho - np.outer(mu, mu.conj())).real), max(0, np.linalg.det(rho).real - .25)])
    ok('dated null vectors with weights, T = sum w Z Z^T: T J conj(T) J = c + X with c real and X in the active space (%.0e), and |det T|^2 = c^3 - c B(X,X) + D(X) (%.0e)' % (e[0], e[1]),
       e[0] < 1e-12 and e[1] < 1e-12)
    ok('det T is the sum over triples of w w w det[Z Z Z]^2 (%.0e); a change of reference takes X to g X g^-1 and det T to det(g)^2 det T (%.0e); '
       '|det T| is at most det(rho - mu mu^dagger), and that at most 1/4 (200 lists)' % (e[2], e[3]), e[2] < 1e-12 and e[3] < 1e-10 and e[4] < 1e-12 and e[5] < 1e-12)
    th = 2 * np.pi * np.arange(3) / 3; Zt = np.vstack([np.cos(th), np.sin(th), np.ones(3)]); w3 = np.ones(3) / 3; one = records(1)
    a1 = objs(Zt, w3); a2 = objs(np.hstack([Zt, 1j * Zt, -Zt, -1j * Zt]), np.tile(w3 / 4, 4)); a3 = objs(one, np.ones(1))
    ok('three real lifts 120 degrees apart at one date have det T = %.2f, the bound, and no odd column (%.0e); with their dates spread over four quarter turns T = 0 (%.0e); '
       'one dated record alone has X = 0 and det T = 0' % (a1[3].real, np.abs(a1[2][:2, 2]).max(), np.abs(a2[0]).max()),
       abs(a1[3] - .25) < 1e-12 and np.abs(a1[2][:2, 2]).max() < 1e-12 and np.abs(a2[0]).max() < 1e-12 and np.abs(a3[2]).max() < 1e-12 and abs(a3[3]) < 1e-12)
    p = np.array([0, 0, 1. + 0j]); r = .3; d0 = np.array([0, r + 0j])

    def part(Zv, d):
        """Minus the form of the part of Zv in the frame spanned by p + d and i(p - d)."""
        B = np.array([p + np.r_[d, 0], 1j * (p - np.r_[d, 0])]); G = np.array([[(B[a].conj() @ J @ B[b]).real for b in (0, 1)] for a in (0, 1)])
        v = np.array([(B[a].conj() @ J @ Zv).real for a in (0, 1)]); return -v @ np.linalg.solve(G, v)
    w1 = w2 = w3_ = 0
    for _ in range(60):
        phi = r5.uniform(0, 6); zr = cv(2); zr /= np.linalg.norm(zr); Zv = np.r_[zr, 1] * np.exp(1j * r5.uniform(0, 6)); d1 = np.exp(1j * phi) * d0
        w1 = max(w1, abs(part(Zv, d1) - part(np.exp(-1j * phi / 2) * Zv, d0)))
        m0 = integrate.quad(lambda x: part(np.exp(1j * x) * Zv, d0) ** -2, 0, 2 * np.pi)[0] / (2 * np.pi); m1 = integrate.quad(lambda x: part(np.exp(1j * x) * Zv, d1) ** -2, 0, 2 * np.pi)[0] / (2 * np.pi)
        a = r * r; x = abs(zr[1]) ** 2; w2 = max(w2, abs(m1 / m0 - 1)); w3_ = max(w3_, abs(m0 / ((1 - a) ** 2 * (1 + a * x) / (1 - a * x) ** 3) - 1))
    ok('the phase of a departure is a date: the frame of e^(i phi) d is e^(i phi/2) times that of d (%.0e), so the likelihood summed over the date does not see phi (%.0e) '
       'and is (1-a)^2 (1+ax)/(1-ax)^3 (%.0e)' % (w1, w2, w3_), w1 < 1e-12 and w2 < 1e-9 and w3_ < 1e-9)
    a_, b_, u_, v_, t_ = sp.symbols('a b u v t', real=True); par = [a_, b_, u_, v_, t_]; rate = sp.Matrix([[a_, u_ + sp.I * v_], [u_ - sp.I * v_, b_]])
    E = rate - t_ * sp.eye(2); Dm = rate + t_ * sp.eye(2); H = E - sp.trace(E) * sp.eye(2); det1 = a_ + b_ + t_                  # rates on the lifts, on a departure, on a doublet U/det U

    def left(*conds):
        eq = []
        for m in conds:
            for q_ in (list(m) if isinstance(m, sp.MatrixBase) else [m]): eq.extend(sp.expand(q_).as_real_imag())
        return 5 - sp.Matrix(eq).jacobian(par).rank()
    n = (left(Dm[:, 1]), left(Dm[0, 1]), left(Dm[0, 1], det1), left(Dm[:, 1], det1)); Q = dict(zip(par, [sp.Rational(1, 3), -sp.Rational(2, 3), 0, 0, sp.Rational(1, 3)]))
    ok('of the five turns that keep the reference line, %d keep a frame with d along the second lift as a set, %d keep it up to a phase of all vectors, %d of these with determinant one, '
       'and %d keeps it as a set with determinant one; the turn with 0 and -1 on the lifts and determinant one has 2/3 and -1/3 on d and is among the %d, not the %d'
       % (n + (n[2], n[3])), n == (2, 3, 2, 1) and list(E.subs(Q).diagonal()) == [0, -1] and list(Dm.subs(Q).diagonal()) == [sp.Rational(2, 3), -sp.Rational(1, 3)]
       and det1.subs(Q) == 0 and Dm[0, 1].subs(Q) == 0 and Dm[1, 1].subs(Q) != 0)
    cross = lambda x, y: x[0] * y[1] - x[1] * y[0]; Hd = lambda d, m: d * np.conj(cross(m, d)); w4 = 0
    for _ in range(100):
        R = cv(2, 2); h = expm(.4 * (R - R.conj().T)); tau = np.exp(1j * r5.uniform(0, 6)); k0 = np.zeros((3, 3), complex); k0[:2, :2] = h; k0[2, 2] = tau; U = h / tau
        Z = records(7); w = r5.dirichlet(np.ones(7)); m = objs(Z, w)[2][:2, 2]; m2 = objs(k0 @ Z, w)[2][:2, 2]; d = cv(2) * .2; d2 = tau * h @ d
        w4 = max(w4, np.abs(m2 - U @ m).max(), np.abs(Hd(d2, m2) - U @ Hd(d, m) / np.linalg.det(U)).max())
    ok('the odd column m of X turns as the lifts, and d conj(m ^ d) as U/det U for every clock (%.0e); the turns that keep both such a doublet along the second lift and det T are %d, '
       'the one with 0 and -1 on the lifts and determinant one, and a held bare departure leaves %d' % (w4, left(H[:, 1], 2 * det1), left(H[:, 1], det1, Dm[:, 1])),
       w4 < 1e-12 and left(H[:, 1], 2 * det1) == 1 and all(sp.simplify(q_.subs(Q)) == 0 for q_ in list(H[:, 1]) + [det1]) and left(H[:, 1], det1, Dm[:, 1]) == 0)
    r_, k_, al = sp.Rational(1, 4), sp.Rational(3, 8), sp.Rational(1, 2); Ts = sp.zeros(3); wts = []; recs = []
    for dl, s1, s2 in itertools.product([1, -1], repeat=3):
        eta = (1 + dl * sp.sqrt(2) * r_ * s2 + k_ * s1 * s2) / 4; z = sp.Matrix([s1 / sp.sqrt(2), s2 / sp.sqrt(2)]); wt = (1 + dl * al) / 2 * eta * (1 - dl * r_ * z[1]) / (1 - r_ ** 2)
        Zs = z.col_join(sp.Matrix([1])) * (1 if dl == 1 else sp.I); Ts += wt * (Zs * Zs.T); wts.append(wt); recs.append(Zs)
    Ts = Ts.applyfunc(sp.nsimplify).applyfunc(sp.simplify); Js = sp.diag(1, 1, -1); ms = (Ts * Js * Ts.H * Js).applyfunc(sp.simplify)[:2, 2]; ds = sp.Matrix([0, r_])
    Hs = (ds * sp.conjugate(ms[0] * ds[1] - ms[1] * ds[0])).applyfunc(sp.simplify); Zn = np.array([np.array(q_, dtype=complex).ravel() for q_ in recs]); wn = np.array([float(q_) for q_ in wts])

    def cost(dv, pv):
        B = np.array([pv + dv, 1j * (pv - dv)]); G = np.array([[(B[a].conj() @ J @ B[b]).real for b in (0, 1)] for a in (0, 1)]); out = 0
        for Zv, ww in zip(Zn, wn):
            v = np.array([(B[a].conj() @ J @ Zv).real for a in (0, 1)]); out += ww * np.log(-v @ np.linalg.solve(G, v))
        return out
    base = cost(np.array([0, .25, 0], complex), p); worse = min(cost(np.array([0, .25, 0], complex) + np.r_[cv(2) * .05, 0], p + np.r_[cv(2) * .05, 0]) - base for _ in range(300))
    ok('ChatGPT\'s example of eight dated records with positive weights: the frame with d = 1/4 along the second lift is a minimum of the cost (300 frames near it are worse, by %.0e at least), '
       'and there det T = %s, m = (%s, %s) and the doublet is (%s, %s)' % (worse, sp.simplify(Ts.det()), ms[0], ms[1], Hs[0], Hs[1]),
       worse > 0 and all(q_ > 0 for q_ in wts) and sp.simplify(sum(wts)) == 1 and sp.simplify(Ts.det()) == sp.Rational(1429, 72000) and list(ms) == [-sp.Rational(31, 1200), sp.Rational(23, 600)]
       and list(Hs) == [0, -sp.Rational(31, 19200)])
    k, nn = sp.symbols('k n'); A22 = lambda x: x - sp.Rational(1, 2); rg = 6.03e10 * 1.3271244e20 / 299792458. ** 2 / 149597870700.
    ok('one module of leptons and n copies times p^k: the anomalies cancel when n(2k - 3) = 3, that is for (k, n) = (2, 3) or (3, 1); '
       'G M/c^2 = %.1f AU for 6.03e10 solar masses, 4/(3 pi) of it %.1f AU and 8/(3 pi) of it %.1f AU' % (rg, 4 * rg / (3 * np.pi), 8 * rg / (3 * np.pi)),
       sp.expand(6 * (A22(0) + nn * A22(k / 3)) - (nn * (2 * k - 3) - 3)) == 0 and [(kk, n_) for kk in range(-6, 12) for n_ in range(1, 12) if n_ * (2 * kk - 3) == 3] == [(2, 3), (3, 1)]
       and abs(4 * rg / (3 * np.pi) - 252.61) < .01 and abs(8 * rg / (3 * np.pi) - 505.22) < .01)


def main():
    slot(); algebra(); light(); circles(); phases(); open_times(); dated_share(); date_matrix()
    print('%d of %d hold' % (sum(RES), len(RES)))
    return all(RES)


if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
