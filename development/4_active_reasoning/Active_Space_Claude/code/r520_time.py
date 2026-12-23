"""Time as the ortho tilt about the reference, and the phase circles against the shells of a source.
Checks for Paper I (paragraph on time), Paper II (paragraph on the phase circles) and Paper III, Proposition prop:twistor(d).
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


def main():
    slot(); algebra(); light(); circles()
    print('%d of %d hold' % (sum(RES), len(RES)))
    return all(RES)


if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
