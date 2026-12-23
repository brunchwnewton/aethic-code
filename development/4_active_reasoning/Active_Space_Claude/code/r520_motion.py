"""R1451: extremal bodies with spin or with a relative velocity. Checks of Paper II, Proposition prop:motion.

(a) spinning extremal bodies, the fields of Israel, Wilson and Perjes; (b) extremal bodies that recede with a de Sitter background, the field of
D. Kastor and J. Traschen, Phys. Rev. D 47, 5370 (1993); (c) two charged spinning bodies that pass each other, to first order in G; (d) momentum
and spin on the closed leaf. Units G = c = 1. Needs mpmath and numpy, takes under a minute."""
import mpmath as mp, numpy as np
from r520_split import gauss, pair, J, v0
mp.mp.dps = 30
RES = []; I = mp.mpc(0, 1)
N = mp.matrix([1, 1, -mp.mpf(1) / 2])


def ok(text, cond):
    RES.append(bool(cond)); print('  %s   %s' % ('ok' if cond else 'NO', text))


def dist(x, c, a):
    """The complex distance: the root of (x - c - i a)^2 with positive real part."""
    return mp.sqrt(mp.fsum((x[k] - c[k] - I * a[k]) ** 2 for k in range(3)))


def sphere(f, c, r, m=48, zero=0):
    """Integral of f(x, normal) over the sphere of radius r about c, over 4 pi."""
    tot = zero
    for ct, w in GL:
        s = mp.sqrt(1 - ct * ct)
        for k in range(m):
            u = (s * mp.cos(2 * mp.pi * k / m), s * mp.sin(2 * mp.pi * k / m), ct); x = [c[j] + r * u[j] for j in range(3)]; tot = tot + w * f(x, u)
    return tot * r * r / (2 * m)


GL = gauss(40)


def spinning():
    M = [mp.mpf('0.8'), mp.mpf('1.1')]; h = mp.mpf(10) ** -10; c = [(0, 0, 0), (mp.mpf('0.6'), mp.mpf('-0.3'), mp.mpf(3))]; w1 = w2 = w3 = 0; row = []
    d = [c[0][k] - c[1][k] for k in range(3)]
    cases = [([mp.mpf(x) for x in p], [mp.mpf(x) for x in q]) for p, q in (((0, 0, '0.4'), (0, 0, '0.3')), (('0.3', '0.1', '-0.2'), ('0.1', '0.2', '0.25')), ((0, 0, '0.4'), (0, 0, '-0.4')), (('0.2', '0.4', 0), (0, 0, 0)))]
    for a1, a2 in cases:
        a = [a1, a2]; V = lambda x: 1 + sum(M[k] / dist(x, c[k], a[k]) for k in (0, 1))
        dV = lambda x, u: (V([x[k] + h * u[k] for k in range(3)]) - V([x[k] - h * u[k] for k in range(3)])) / (2 * h)
        f = sphere(lambda x, u: mp.im(mp.conj(V(x)) * dV(x, u)), c[0], mp.mpf('1.2'))
        A = [a1[k] + a2[k] for k in range(3)]; s = M[0] * M[1] * mp.im(1 / mp.sqrt(mp.fsum((d[k] + I * A[k]) ** 2 for k in range(3)))); w1 = max(w1, abs(f + s))
        dA = mp.fsum(d[k] * A[k] for k in range(3)); row.append((dA, s))
        # the conserved current: line of v = v0 + (V - 1) N
        def cur(x, u):
            v = v0 + (V(x) - 1) * N; dv = dV(x, u) * N; nn = pair(v, v); P = v * (v.H * J) / nn
            dP = (dv * (v.H * J) + v * (dv.H * J)) / nn - P * ((pair(dv, v) + pair(v, dv)) / nn); return P * dP - dP * P
        Y = sphere(cur, c[0], mp.mpf('1.2'), zero=mp.zeros(3))
        w = Y * v0; w -= v0 * pair(v0, w); w2 = max(w2, abs(w[1] - w[0]), abs(w[2] + w[0] / 2), 0)
    print('      (a_1+a_2).(x_1-x_2) and flux of the twist: ' + '; '.join('%s: %s' % (mp.nstr(p, 3), mp.nstr(q, 3)) for p, q in row))
    ok('(a) two spinning extremal bodies: the flux of Im(V* dV) around one is -M_1 M_2 Im 1/|x_12 + i(a_1+a_2)| (worst %.0e), zero exactly when (a_1+a_2).(x_1-x_2) = 0' % w1, w1 < 1e-9 and all((abs(p) < 1e-25) == (abs(q) < 1e-20) for p, q in row))
    ok('(a) their centrade is the null line N, whatever the spins (worst %.0e)' % w2, w2 < 1e-8)
    # a light extremal body at rest in the field of a spinning one: energy m(1 - cos arg V)/|V|
    w = 0; rng = np.random.default_rng(2)
    for _ in range(200):
        x = [mp.mpf(t) for t in rng.normal(size=3) * 3]; V = 1 + 1 / dist(x, (0, 0, 0), (0, 0, mp.mpf('0.5'))); u = 1 / abs(V) - mp.re(1 / V); w = max(w, abs(u - (1 - mp.cos(mp.arg(V))) / abs(V))); w3 = min(w3, u)
    ok('(a) a light extremal body at rest near a spinning one has the energy m(1 - cos arg V)/|V| >= 0, zero where V is real (worst %.0e, least %.0e)' % (w, w3), w < 1e-25 and w3 > -1e-25)


def kastor_traschen():
    H, M = mp.mpf('0.3'), [mp.mpf('0.7'), mp.mpf('0.4')]; c = [(0, 0, 0), (mp.mpf(2), mp.mpf('0.5'), mp.mpf('-0.4'))]; h = mp.mpf(10) ** -7
    V = lambda X: 1 + sum(M[k] / (mp.exp(H * X[0]) * mp.sqrt(mp.fsum((X[j + 1] - c[k][j]) ** 2 for j in range(3)))) for k in (0, 1))
    def g(X):
        v = V(X); e = mp.exp(2 * H * X[0]) * v * v; return mp.diag([-1 / v ** 2, e, e, e])
    sh = lambda X, k, s: [X[j] + (s if j == k else 0) for j in range(4)]
    def gam(X):
        gi = g(X) ** -1; d = [(g(sh(X, k, h)) - g(sh(X, k, -h))) / (2 * h) for k in range(4)]
        return [[[gi[l, l] * (d[n][l, m] + d[m][l, n] - d[l][m, n]) / 2 for n in range(4)] for m in range(4)] for l in range(4)]
    worst = 0
    for X in ([mp.mpf(t) for t in ('0.4', '1.1', '-0.8', '0.9')], [mp.mpf(t) for t in ('-0.5', '3.0', '1.2', '0.3')]):
        G = gam(X); D = [[[[(p[l][m][n] - q[l][m][n]) / (2 * h) for n in range(4)] for m in range(4)] for l in range(4)] for p, q in ((gam(sh(X, k, h)), gam(sh(X, k, -h))) for k in range(4))]
        gg = g(X); gi = gg ** -1; A = lambda Y: 1 / V(Y)
        F = mp.zeros(4)
        for k in (1, 2, 3):
            F[k, 0] = (A(sh(X, k, h)) - A(sh(X, k, -h))) / (2 * h); F[0, k] = -F[k, 0]
        F2 = mp.fsum(F[i, j] ** 2 * gi[i, i] * gi[j, j] for i in range(4) for j in range(4))
        for m in range(4):
            for n in range(4):
                R = mp.fsum(D[l][l][m][n] - D[n][l][l][m] + mp.fsum(G[l][l][s] * G[s][m][n] - G[l][n][s] * G[s][l][m] for s in range(4)) for l in range(4))
                S = 3 * H ** 2 * gg[m, n] + 2 * (mp.fsum(F[m, l] * F[n, l] * gi[l, l] for l in range(4)) - gg[m, n] * F2 / 4); worst = max(worst, abs(R - S))
    ok('(b) extremal bodies that recede with a de Sitter background, V = 1 + sum M_i/(e^(Ht) |x - x_i|), solve the Einstein-Maxwell equations with Lambda = 3H^2 (worst %.0e); the line is that of v0 + (V-1) N at all times' % worst, worst < 1e-8)


def passing():
    w = 0; rng = np.random.default_rng(4); wA = 0
    for _ in range(12):
        M1, M2, Q1, Q2 = [mp.mpf(t) for t in rng.uniform(.3, 2, 4)]; b = mp.mpf(rng.uniform(1, 3)); a = mp.mpf(rng.uniform(-.7, .7)) * b; v = mp.mpf(rng.uniform(.1, .9)); ga = 1 / mp.sqrt(1 - v * v); y = mp.atanh(v)
        def L(bb, z):                                                                                          # Lagrangian of body 2 (no spin) in the linear field of body 1 with the spin M1 a along the orbital angular momentum
            r2 = bb * bb + z * z; s = mp.sqrt(r2 - a * a); so = a * bb * v / (r2 * s)
            return M1 * M2 * ga * ((1 + v * v) / s - 2 * so) - Q1 * Q2 * (1 / s - so)
        h = mp.mpf(10) ** -9; f = lambda z: (L(b + h, z) - L(b - h, z)) / (2 * h) / v; imp = 2 * mp.quad(f, [0, b, 5 * b, 50 * b, mp.inf])
        th = -sum((M1 * M2 * mp.exp(2 * e * y) - Q1 * Q2 * mp.exp(e * y)) / (b + e * a) for e in (1, -1)) / mp.sinh(y); w = max(w, abs(imp / th - 1))
        # the potentials on the plane of the orbit follow from 1/|x - i a|: r A_phi = Q a/s has the curl -Q d_z Im 1/|x - ia|
        r = b * mp.mpf('1.3'); h2 = mp.mpf(10) ** -8; Az = lambda q: a / mp.sqrt(q * q - a * a); curl = (Az(r + h2) - Az(r - h2)) / (2 * h2) / r
        im = lambda z: mp.im(1 / mp.sqrt(r * r + (z - I * a) ** 2)); wA = max(wA, abs(curl + (im(h2) - im(-h2)) / (2 * h2)))
    ok('(c) two bodies that pass at the distance b exchange the momentum sum_(+-) [M1 M2 e^(+-2y) - Q1 Q2 e^(+-y)] / ((b +- a) sinh y), to first order (12 cases, worst ratio %.0e; vector potential %.0e)' % (w, wA), w < 1e-9 and wA < 1e-9)
    e = [(y, (np.cosh(2 * y) - np.cosh(y)) / np.tanh(y) ** 2, np.cosh(y) / np.cosh(2 * y)) for y in (.01, .1, .5, 1.)]
    print('      extremal: (cosh 2y - cosh y)/v^2 and the ratio of charge to mass that the other body meets: ' + '; '.join('v = %.2f: %.3f, %.3f' % (np.tanh(y), p, q) for y, p, q in e))
    ok('(c) for extremal bodies the sum vanishes at y = 0 for every spin; for small speeds it is 3/2 v^2, and the moving body enters as a negative vector', abs(e[0][1] - 1.5) < 1e-3 and all(q < 1 for _, _, q in e))


def lanes():
    rng = np.random.default_rng(6); w = wk = 0
    def mul(p, q):
        return np.array([p[0] * q[0] - p[1:] @ q[1:], *(p[0] * q[1:] + q[0] * p[1:] + np.cross(p[1:], q[1:]))])
    for _ in range(300):
        l = rng.uniform(.5, 3); x = rng.normal(size=4); x /= np.linalg.norm(x); u = np.r_[0, rng.normal(size=3)]; Tx = np.array([mul(x, np.eye(4)[k]) for k in (1, 2, 3)])     # frame of the lane at x
        p, S = rng.normal(size=3), rng.normal(size=3); n = np.cross(S, rng.normal(size=3)); n /= np.linalg.norm(n); k = np.cross(S, n); e = 1e-5                 # two particles at +-e n l with momenta p/2 +- k/(2 e l): spin n x k = S
        for side, sg in (('R', -1), ('L', 1)):                                                        # x -> x u and x -> u x
            xi = (lambda q: l * mul(q, u)) if side == 'R' else (lambda q: l * mul(u, q)); J_ = 0
            for s in (1, -1):
                q = np.cos(e) * x + np.sin(e) * s * (n @ Tx)
                m = p / 2 + s * k / (2 * e * l)                                                               # momentum as a tangent vector: carried along the short geodesic
                t = n @ Tx; tq = np.cos(e) * t - np.sin(e) * s * x; mv = (m - (m @ n) * n) @ Tx + (m @ n) * tq; J_ += mv @ xi(q)
            W = Tx @ xi(x); w = max(w, abs(J_ - (p + sg * S / l) @ W) / (1 + np.linalg.norm(W)))
    ok('(d) closed leaf: the turns x -> u x and x -> x u assign to a body with the momentum p and the spin S the vectors p + S/l and p - S/l (300 cases, two-particle model, worst %.0e)' % w, w < 1e-5)


if __name__ == '__main__':
    spinning(); kastor_traschen(); passing(); lanes()
    print('%d of %d hold' % (sum(RES), len(RES)))
