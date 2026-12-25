"""R1451: when do bodies share a centrade? Checks of Paper II, Proposition prop:split, whose part (c) is Proposition 1 of active_network.

Flat space: the exact field of two charged bodies held at rest (V. S. Manko, Phys. Rev. D 76, 124032, 2007; at balance the field of
G. A. Alekseev and V. A. Belinski, Phys. Rev. D 76, 021501, 2007). The conserved current [P, dP] of the line of the field is integrated over
a surface around each body. Closed leaf: exact data at a moment of rest (R. Bibi, T. Clifton, J. Durk, Gen. Relativ. Gravit. 49, 98, 2017).
Units G = c = 1. Needs mpmath and numpy, takes about a minute."""
import mpmath as mp, numpy as np
mp.mp.dps = 40
RES = []
J = mp.matrix([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
v0 = mp.matrix([1, 0, mp.mpf(1) / 2])
H = mp.mpf(10) ** -13


def ok(text, cond):
    RES.append(bool(cond)); print('  %s   %s' % ('ok' if cond else 'NO', text))


def pair(a, b):
    """a^dagger J b"""
    return mp.fsum(mp.conj(a[i]) * J[i, j] * b[j] for i in range(3) for j in range(3))


def size(x):
    return max(abs(x[i]) for i in range(len(x)))


# --------------------------------------------------------------------------- two charged bodies at rest
class Two:
    """Body 1 at z = -R/2, body 2 at z = R/2, with the masses and charges that Gauss's theorem gives."""

    def __init__(s, M1, Q1, M2, Q2, R):
        s.M1, s.Q1, s.M2, s.Q2, s.R = map(mp.mpf, (M1, Q1, M2, Q2, R))
        s.mu = (s.M2 * s.Q1 - s.M1 * s.Q2) / (s.M1 + s.M2 + s.R)
        s.s1 = mp.sqrt(s.M1 ** 2 - s.Q1 ** 2 + 2 * s.mu * s.Q1); s.s2 = mp.sqrt(s.M2 ** 2 - s.Q2 ** 2 - 2 * s.mu * s.Q2)
        s.nu = s.R ** 2 - s.s1 ** 2 - s.s2 ** 2 + 2 * s.mu ** 2; s.ka = s.M1 * s.M2 - (s.Q1 - s.mu) * (s.Q2 + s.mu)

    def abc(s, rho, z):
        M1, Q1, M2, Q2, R, mu, s1, s2, nu, ka = s.M1, s.Q1, s.M2, s.Q2, s.R, s.mu, s.s1, s.s2, s.nu, s.ka
        r1, r2 = mp.sqrt(rho ** 2 + (z - R / 2 - s2) ** 2), mp.sqrt(rho ** 2 + (z - R / 2 + s2) ** 2)
        r3, r4 = mp.sqrt(rho ** 2 + (z + R / 2 - s1) ** 2), mp.sqrt(rho ** 2 + (z + R / 2 + s1) ** 2)
        A = s1 * s2 * (nu * (r1 + r2) * (r3 + r4) + 4 * ka * (r1 * r2 + r3 * r4)) - (mu ** 2 * nu - 2 * ka ** 2) * (r1 - r2) * (r3 - r4)
        B = (2 * s1 * s2 * ((nu * M1 + 2 * ka * M2) * (r1 + r2) + (nu * M2 + 2 * ka * M1) * (r3 + r4))
             - 2 * s1 * (nu * mu * (Q2 + mu) + 2 * ka * (R * M2 + mu * Q1 - mu ** 2)) * (r1 - r2)
             - 2 * s2 * (nu * mu * (Q1 - mu) - 2 * ka * (R * M1 - mu * Q2 - mu ** 2)) * (r3 - r4))
        C = (2 * s1 * s2 * ((nu * (Q1 - mu) + 2 * ka * (Q2 + mu)) * (r1 + r2) + (nu * (Q2 + mu) + 2 * ka * (Q1 - mu)) * (r3 + r4))
             - 2 * s1 * (mu * nu * M2 + 2 * ka * (mu * M1 + R * Q2 + mu * R)) * (r1 - r2)
             - 2 * s2 * (mu * nu * M1 + 2 * ka * (mu * M2 - R * Q1 + mu * R)) * (r3 - r4))
        return A, B, C, r1 * r2 * r3 * r4

    def E(s, rho, z):
        A, B, C, _ = s.abc(rho, z); return mp.re((A - B) / (A + B))

    def Phi(s, rho, z):
        A, B, C, _ = s.abc(rho, z); return mp.re(C / (A + B))

    def f(s, rho, z):
        return s.E(rho, z) + s.Phi(rho, z) ** 2

    def e2g(s, rho, z):
        A, B, C, r = s.abc(rho, z); return mp.re((A ** 2 - B ** 2 + C ** 2) / (16 * s.s1 ** 2 * s.s2 ** 2 * (s.nu + 2 * s.ka) ** 2 * r))

    def v(s, rho, z):
        return mp.matrix([1, s.Phi(rho, z), s.E(rho, z) / 2])


def d1(F, rho, z):
    return (F(rho + H, z) - F(rho - H, z)) / (2 * H), (F(rho, z + H) - F(rho, z - H)) / (2 * H)


def lap(F, rho, z):
    h = mp.mpf(10) ** -9
    c = F(rho, z)
    return (F(rho + h, z) - 2 * c + F(rho - h, z) + F(rho, z + h) - 2 * c + F(rho, z - h)) / h ** 2 + (F(rho + h, z) - F(rho - h, z)) / (2 * h * rho)


def field_equations(S, pts):
    """Residuals of the static Einstein-Maxwell equations for f, Phi and the function gamma of the metric."""
    w = 0
    for rho, z in pts:
        rho, z = mp.mpf(rho), mp.mpf(z); f, (fr, fz), (pr, pz) = S.f(rho, z), d1(S.f, rho, z), d1(S.Phi, rho, z)
        e1 = f * lap(S.f, rho, z) - (fr ** 2 + fz ** 2) - 2 * f * (pr ** 2 + pz ** 2)
        e2 = f * lap(S.Phi, rho, z) - (fr * pr + fz * pz)
        g = lambda a, b: mp.log(S.e2g(a, b)) / 2
        gr, gz = d1(g, rho, z)
        e3 = gr - (rho / 4 / f ** 2 * (fr ** 2 - fz ** 2) - rho / f * (pr ** 2 - pz ** 2))
        e4 = gz - (rho / 2 / f ** 2 * fr * fz - 2 * rho / f * pr * pz)
        w = max(w, abs(e1), abs(e2), abs(e3), abs(e4))
    return w


def gauss(n):
    """Gauss-Legendre nodes to working precision (Newton from the double values)."""
    out = []
    for x, _ in zip(*np.polynomial.legendre.leggauss(n)):
        x = mp.mpf(x)
        for _k in range(4):
            p0, p1 = mp.mpf(1), x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1); x -= p1 / dp
        out.append((x, 2 / ((1 - x * x) * dp ** 2)))
    return out


def flux(vfun, zc, a, n=60):
    """(1/4 pi) times the flux of [P, dP] outward through the sphere of radius a about (0, zc) in the flat coordinates rho, z."""
    Y = mp.zeros(3)
    for c, wt in GL[n]:
        s = mp.sqrt(1 - c * c); rho, z = a * s, zc + a * c
        v = vfun(rho, z); dv = (vfun(rho + H * s, z + H * c) - vfun(rho - H * s, z - H * c)) / (2 * H)
        nn = pair(v, v); vd, dvd = (v.H * J), (dv.H * J)
        P = v * vd / nn; dP = (dv * vd + v * dvd) / nn - v * vd * (pair(dv, v) + pair(v, dv)) / nn ** 2
        Y += (P * dP - dP * P) * (wt * a * a / 2)
    return Y


GL = {60: gauss(60), 90: gauss(90)}


def split(Y):
    """The part of Y v0 orthogonal to v0."""
    x = Y * v0; return x - v0 * pair(v0, x)


def wpred(S):
    return mp.matrix([S.M1, S.Q1 - S.mu, -S.M1 / 2]), mp.matrix([S.M2, S.Q2 + S.mu, -S.M2 / 2])


CASES = {'two black holes, ratios 0.3 and -0.57': (1, '0.3', '0.7', '-0.4', 4),
         'two black holes, one neutral': ('1.2', 0, '0.5', '0.35', '3.5'),
         'two black holes with one ratio 0.5': (1, '0.5', '0.6', '0.3', 3),
         'a black hole and an overcharged body': ('0.4', '0.1', 1, '1.6', '3')}


def two_bodies():
    worst = dict(eq=0, w=0, sig=0, F=0, law=0, sum=0)
    for name, c in CASES.items():
        S = Two(*c)
        worst['eq'] = max(worst['eq'], field_equations(S, [('0.9', '0.4'), ('1.7', '-1.1'), ('2.3', '3.0')]))
        a1 = (abs(S.s1) + (S.R - abs(S.s2))) / 2; a2 = (abs(S.s2) + (S.R - abs(S.s1))) / 2                       # spheres that hold one body each
        Y1, Y2 = flux(S.v, -S.R / 2, a1, 90), flux(S.v, S.R / 2, a2, 90)
        w1, w2 = split(Y1), split(Y2); p1, p2 = wpred(S)
        worst['w'] = max(worst['w'], size(w1 - p1), size(w2 - p2))
        M, Q = S.M1 + S.M2, S.Q1 + S.Q2; w = mp.matrix([M, Q, -M / 2]); Y = w * v0.T * J - v0 * w.T * J
        worst['sum'] = max(worst['sum'], max(abs(x) for x in (Y1 + Y2 - Y)))
        for Yi, si in ((Y1, S.s1), (Y2, S.s2)):
            worst['sig'] = max(worst['sig'], abs((Yi * Yi)[0, 0] + (Yi * Yi)[1, 1] + (Yi * Yi)[2, 2] - 2 * mp.re(si ** 2)), abs(mp.det(Yi)))
        zmid = ((-S.R / 2 + mp.re(S.s1)) + (S.R / 2 - mp.re(S.s2))) / 2
        g0 = mp.log(S.e2g(mp.mpf(10) ** -15, zmid)) / 2; F = (mp.exp(-g0) - 1) / 4                               # force that the strut between the bodies carries
        law = -pair(w1, w2) / (S.R ** 2 + pair(w1 + w2, w1 + w2)); worst['law'] = max(worst['law'], abs(F - law))
        gout = mp.log(S.e2g(mp.mpf(10) ** -15, S.R + 5)) / 2; worst['F'] = max(worst['F'], abs(gout))
        kind = ['negative' if pair(x, x) < 0 else 'positive' for x in (w1, w2)]
        print('      %-40s sigma^2 = %7.4f, %7.4f   (Q/M)_w = %7.4f, %7.4f   %s, %s   F = %9.6f' % (name, mp.re(S.s1 ** 2), mp.re(S.s2 ** 2), w1[1] / w1[0], w2[1] / w2[0], kind[0], kind[1], F))
    ok('(b) the field solves the static Einstein-Maxwell equations (worst %.0e) and has no strut outside the bodies (%.0e)' % (worst['eq'], worst['F']), worst['eq'] < 1e-10 and worst['F'] < 1e-15)
    ok('(b) the flux of [P, dP] around a body gives w_1 = (M_1, Q_1 - g, -M_1/2) and w_2 = (M_2, Q_2 + g, -M_2/2), g = (M_2 Q_1 - M_1 Q_2)/(d + M_1 + M_2) (worst %.0e); the fluxes add up to the generator of the whole (%.0e)' % (worst['w'], worst['sum']), worst['w'] < 1e-9 and worst['sum'] < 1e-9)
    ok('(b) the generator of each body has the eigenvalues sigma_i, 0, -sigma_i, with sigma_i the half length of its horizon (worst %.0e)' % worst['sig'], worst['sig'] < 1e-9)
    ok('(b) the force carried by the strut is -<w_1, w_2> / (d^2 + <w, w>) with w = w_1 + w_2 (worst %.0e)' % worst['law'], worst['law'] < 1e-9)
    # balance: the exact example of Manko and Ruiz (2009), charges of opposite sign
    R = (13 * mp.sqrt(905) - 87) / 560; S = Two(1, 2, mp.mpf(1) / 5, -mp.mpf(1) / 4, R)
    a2 = (abs(S.s2) + S.R) / 2; w2 = split(flux(S.v, S.R / 2, a2, 90)); tot = split(flux(S.v, 0, 9, 90)); w1 = tot - w2; p1, p2 = wpred(S)
    bal = abs(pair(w1, w2)); g0 = mp.log(S.e2g(mp.mpf(10) ** -15, -S.R / 2 + (S.R - abs(S.s2)) / 2)) / 2
    print('      balance: M = 1, 1/5, Q = 2, -1/4, d = %s: <w_1,w_1> = %s, <w_2,w_2> = %s, <w_1,w_2> = %s' % tuple(mp.nstr(x, 6) for x in (R, pair(w1, w1), pair(w2, w2), pair(w1, w2))))
    ok('(b) at balance the two centrades are orthogonal, one negative and one positive (<w_1,w_2> = %.0e, strut %.0e, w against the formula %.0e)' % (bal, abs(g0), max(size(w1 - p1), size(w2 - p2))),
       bal < 1e-8 and abs(g0) < 1e-12 and pair(w1, w1) > 0 > pair(w2, w2) and max(size(w1 - p1), size(w2 - p2)) < 1e-8)
    rng = np.random.default_rng(5); w = 0
    for _ in range(200):
        M1, M2, R = rng.uniform(.2, 2, 3); Q1, Q2 = rng.uniform(-3, 3, 2); S = Two(M1, Q1, M2, Q2, R); p1, p2 = wpred(S)
        w = max(w, abs((p1[1] * p2[0] - p1[0] * p2[1]) - S.mu * S.R))
    ok('(b) the two vectors are parallel exactly when Q_1/M_1 = Q_2/M_2: their area is d g (worst %.0e)' % w, w < 1e-25)


def signature():
    rng = np.random.default_rng(1); w = 0; bad = 0
    for _ in range(4000):                                                                                       # orthogonal pairs in the plane of (M, Q) with the form Q^2 - M^2, complex vectors allowed
        a = rng.normal(size=2) + 1j * rng.normal(size=2); b = np.array([np.conj(a[1]), np.conj(a[0])]) * (rng.normal() + 1j * rng.normal())
        q = lambda x, y: np.conj(x[1]) * y[1] - np.conj(x[0]) * y[0]
        w = max(w, abs(q(a, b))); bad += q(a, a).real * q(b, b).real > 0
    al = rng.uniform(-2, 2, (300, 2)); de = rng.uniform(.1, 3, (300, 2)); e = 0; tri = 0
    for (x, y), (d, g) in zip(al, de):
        M1, Q1, M2, Q2 = d * np.cosh(x), d * np.sinh(x), g * np.cosh(y), g * np.sinh(y)
        e = max(e, abs((M1 * M2 - Q1 * Q2) - d * g * np.cosh(x - y))); tri = max(tri, d + g - np.sqrt((M1 + M2) ** 2 - (Q1 + Q2) ** 2))
    ok('(b) two orthogonal vectors that are not null have norms of opposite sign (4000 pairs, exceptions %d); for two black holes the pairing is delta_1 delta_2 cosh of the distance of the lines (worst %.0e), and delta of the whole is at least delta_1 + delta_2 (worst %.0e)' % (bad, e, tri),
       bad == 0 and w < 1e-12 and e < 1e-10 and tri < 1e-12)


def one_line():
    """One projective line: the rotating charged body, two neutral holes charged by an element of U(2,1), and Majumdar and Papapetrou."""
    M, Q, a = mp.mpf(1), mp.mpf('0.5'), mp.mpf('0.6'); s = mp.sqrt(M ** 2 - Q ** 2 - a ** 2); w = mp.matrix([M, Q, -M / 2]); Y = w * v0.T * J - v0 * w.T * J

    def kn(rho, z):
        rp, rm = mp.sqrt(rho ** 2 + (z + s) ** 2), mp.sqrt(rho ** 2 + (z - s) ** 2); r = M + (rp + rm) / 2; c = (rp - rm) / (2 * s)
        return (r - mp.mpc(0, 1) * a * c - M) * v0 + w
    Yk = flux(kn, mp.mpf(0), mp.mpf('1.7'), 60); e1 = max(abs(x) for x in (Yk - Y))
    al = mp.mpf('0.4'); ch, sh = mp.cosh(al), mp.sinh(al); n, e = mp.matrix([1, 0, -mp.mpf(1) / 2]), mp.matrix([0, 1, 0])
    G = v0 * v0.T * J - (n * ch + e * sh) * n.T * J + (n * sh + e * ch) * e.T * J                               # fixes v0, turns n toward e
    uni = max(abs(x) for x in (G.H * J * G - J)); sig = (mp.mpf('0.8'), mp.mpf('0.5')); zc = (mp.mpf('-1.6'), mp.mpf('1.5'))

    def two(rho, z):
        f = mp.mpf(1)
        for si, c in zip(sig, zc):
            p, q = mp.sqrt(rho ** 2 + (z - c + si) ** 2), mp.sqrt(rho ** 2 + (z - c - si) ** 2); f *= (p + q - 2 * si) / (p + q + 2 * si)
        return G * mp.matrix([1, 0, f / 2])
    W = [split(flux(two, c, si + mp.mpf('0.6'), 60)) for si, c in zip(sig, zc)]
    e2 = max(max(abs(x[1] / x[0] - mp.tanh(al)), abs(x[0] - si * ch)) for x, si in zip(W, sig))

    def mpap(rho, z):
        V = 1 + mp.mpf('0.7') / mp.sqrt(rho ** 2 + (z - 2) ** 2) + mp.mpf('1.1') / mp.sqrt(rho ** 2 + (z + 1) ** 2); return mp.matrix([V, V - 1, 1 - V / 2])
    U = [split(flux(mpap, c, mp.mpf(1), 60)) for c in (mp.mpf(2), mp.mpf(-1))]
    e3 = max(size(U[0] - mp.mpf('0.7') * mp.matrix([1, 1, -mp.mpf(1) / 2])), size(U[1] - mp.mpf('1.1') * mp.matrix([1, 1, -mp.mpf(1) / 2])))
    ok('(a) one centrade: the rotating charged body has the flux of the static one (%.0e); two neutral holes charged by one element of U(2,1) (%.0e) have one ratio tanh(0.4) (%.0e); Majumdar and Papapetrou have w_i = M_i N (%.0e)' % (e1, uni, e2, e3), max(e1, e2, e3) < 1e-9 and uni < 1e-30)


# --------------------------------------------------------------------------- the closed leaf at a moment of rest
def leaf():
    rng = np.random.default_rng(3); dot = lambda x, y: x[0] * y[0] - x[1] * y[1]; area = lambda x, y: x[1] * y[0] - x[0] * y[1]
    wc = wm = wq = wt = ws = wi = wo = 0; sign = True
    for N in (3, 5, 8):
        X = rng.normal(size=(N, 4)); X /= np.linalg.norm(X, axis=1)[:, None]
        al = rng.uniform(-1.5, 1.5, N); de = rng.uniform(.3, 1.2, N); p = np.stack([de * np.cosh(al), de * np.sinh(al)], 1)

        def field(x, imgs):                                                                                     # p(x) on the unit sphere, x in R^4
            G = sum(1 / np.linalg.norm(x - s * X, axis=1) for s in imgs); return G @ p                            # |x - X_i| = 2 sin(chi_i/2)

        for imgs in ((1,), (1, -1)):
            for _ in range(6):                                                                                  # constraints, in the stereographic chart about a random point
                Rm = np.linalg.qr(rng.normal(size=(4, 4)))[0]
                def P(y):
                    q = y @ y / 4; x = np.append(y, 1 - q) / (1 + q); return field(Rm @ x, imgs) / np.sqrt(1 + q)     # the conformal factor of the chart is taken in
                Om = lambda y: dot(P(y), P(y)); phi = lambda y: 2 * np.arctanh(P(y)[1] / P(y)[0]); y0 = rng.normal(size=3) * .3; h = 2e-3; I = np.eye(3) * h

                def lap4(F):
                    return sum((-F(y0 + 2 * e) + 16 * F(y0 + e) - 30 * F(y0) + 16 * F(y0 - e) - F(y0 - 2 * e)) / 12 for e in I) / h ** 2

                def grad4(F):
                    return np.array([(F(y0 - 2 * e) - 8 * F(y0 - e) + 8 * F(y0 + e) - F(y0 + 2 * e)) / 12 for e in I]) / h
                psi = lambda y: np.sqrt(Om(y)); R3 = -8 * lap4(psi) / psi(y0) ** 5; E2 = grad4(phi) @ grad4(phi) / Om(y0) ** 2      # metric Om^2 (flat), so |E|^2 = |d phi|^2 / Om^2
                gauss_ = lap4(phi) * Om(y0) + grad4(Om) @ grad4(phi)                                             # d(Om * d phi) = 0
                wc = max(wc, abs(R3 - 2 * E2) / (1 + abs(R3)), abs(gauss_) / (1 + Om(y0)))
            m, q = np.zeros(N), np.zeros(N)
            for i in range(N):
                S = sum((1 / np.linalg.norm(X[i] - s * X[j])) * p[j] for s in imgs for j in range(N) if not (j == i and s == 1))
                m[i], q[i] = 2 * dot(p[i], S), 2 * area(p[i], S); di = np.arctanh(p[i][1] / p[i][0]) - np.arctanh(S[1] / S[0])
                wt = max(wt, abs(q[i] / m[i] - np.tanh(di)), abs(m[i] ** 2 - q[i] ** 2 - 4 * dot(p[i], p[i]) * dot(S, S)))
                # read at the far end of the throat: in the radius t = |p_i|^2 / s the conformal factor is 1 + m/t + ...
                T = np.linalg.qr(np.column_stack([X[i], rng.normal(size=(4, 3))]))[0][:, 1:]
                vals = []
                for s in (2e-3, 1e-3):
                    acc = 0
                    for u in np.vstack([np.eye(3), -np.eye(3)]):
                        r = 2 * np.tan(s / 2); q4 = r * r / 4; x = (X[i] * (1 - q4) + T @ u * r) / (1 + q4); F = field(x, imgs) / np.sqrt(1 + q4); acc += dot(F, F) * r * r / dot(p[i], p[i]) / 6
                    vals.append((acc - 1) * dot(p[i], p[i]) / r)
                wm = max(wm, abs(2 * vals[1] - vals[0] - m[i]) / m[i])
                # charge: flux of E = -d phi through a small sphere, outward from the body
                g, wt_ = np.polynomial.legendre.leggauss(12); fl = 0; r = .05
                def Pc(y):
                    q4 = y @ y / 4; return field((X[i] * (1 - q4) + T @ y) / (1 + q4), imgs) / np.sqrt(1 + q4)
                for c, wg in zip(g, wt_):
                    for k in range(24):
                        u = np.array([np.sqrt(1 - c * c) * np.cos(np.pi * k / 12), np.sqrt(1 - c * c) * np.sin(np.pi * k / 12), c]); e = 1e-5
                        ph = lambda t: 2 * np.arctanh(Pc(t * u)[1] / Pc(t * u)[0]); F = Pc(r * u); fl += wg * 2 * np.pi / 24 * (-(ph(r + e) - ph(r - e)) / (2 * e)) * dot(F, F) * r * r
                wq = max(wq, abs(fl / (4 * np.pi) - q[i]))
            ws = max(ws, abs(q.sum())); hi, lo = np.argmax(al), np.argmin(al); sign &= q[hi] > 0 > q[lo]
        p1 = p * 0 + de[:, None] * np.array([np.cosh(.7), np.sinh(.7)])                                           # one centrade
        q1 = [2 * sum(area(p1[i], p1[j]) / np.linalg.norm(X[i] - X[j]) for j in range(N) if j != i) for i in range(N)]; wo = max(wo, max(map(abs, q1)))
        x = X[0] + 1e-7 * rng.normal(size=4); F = sum(p[j] / np.linalg.norm(x / np.linalg.norm(x) - X[j]) for j in range(N)); wi = max(wi, abs(F[1] / F[0] - p[0][1] / p[0][0]))
    ok('(c) closed leaf, 3, 5 and 8 bodies, with and without opposite points identified: the data solve the constraints at a moment of rest (worst %.0e), and at a body the line of the field is its centrade (%.0e)' % (wc, wi), wc < 1e-6 and wi < 1e-5)
    ok('(c) the mass and the charge read at each body are m = -2 <p, S> and q = 2 p^S, with S the rest of the world seen from it (worst %.0e, %.0e)' % (wm, wq), wm < 1e-4 and wq < 1e-6)
    ok('(c) q/m = tanh d, with d the distance between the line of the body and that of the rest, and m^2 - q^2 = 4 |p|^2 |S|^2 (worst %.0e)' % wt, wt < 1e-10)
    ok('(c) the charges add up to zero (%.0e), the outermost lines have charges of opposite sign, and with one centrade every charge vanishes (%.0e)' % (ws, wo), ws < 1e-12 and sign and wo < 1e-12)


def constant():
    """The ratio of charge to mass contains the constant of gravity."""
    G, hb, c, m, al = 6.67430e-11, 1.054571817e-34, 2.99792458e8, 9.1093837015e-31, 7.2973525693e-3
    g = G * m * m / (hb * c); lim = al / g; two = 9 * np.pi / 32
    print('      electron: Q/M = %.2e with our constant; Q = M at %.2e times it; in the world closed on two quanta G m^2/(hbar c) = 9 pi/32 = %.3f, %.1e times ours, and Q/M = %.3f (on the events %.3f)'
          % (np.sqrt(al / g), lim, two, two / g, np.sqrt(al / two), np.sqrt(2 * al / two)))
    # a leaf closed by matter at rest, N electron masses and kappa Compton wavelengths round a phase circle: G m^2/(hbar c) = pi kappa/2N, (Q/M)^2 = 2 N alpha/(pi kappa)
    print('      an electron is overcharged only with more than pi/(2 alpha) = %.1f electron masses for each Compton wavelength round a phase circle; our leaf has %.2e' % (np.pi / 2 / al, np.pi / 2 / g))
    rng = np.random.default_rng(9); bad = zero = 0                                                               # vectors of any kind on the closed leaf: a body with |q| > m, or a zero of the metric
    for _ in range(400):
        n = rng.integers(2, 6); X = rng.normal(size=(n, 4)); X /= np.linalg.norm(X, axis=1)[:, None]; p = rng.normal(size=(n, 2)); al_ = p[:, 0] + p[:, 1]; be = p[:, 0] - p[:, 1]
        good = (np.all(al_ > 0) or np.all(al_ < 0)) and (np.all(be > 0) or np.all(be < 0)); x = rng.normal(size=(4000, 4)); x /= np.linalg.norm(x, axis=1)[:, None]
        x = np.vstack([x] + [X[i] + .02 * rng.normal(size=(60, 4)) for i in range(n)]); x /= np.linalg.norm(x, axis=1)[:, None]
        F = (1 / np.linalg.norm(x[:, None] - X[None], axis=2)) @ np.stack([al_, be], 1); sg = np.sign(F[:, 0] * F[:, 1]); zero += (not good) and np.all(sg == sg[0])
        if good:
            D = np.linalg.norm(X[:, None] - X[None], axis=2) + np.diag([np.inf] * n); A, B = np.abs(al_), np.abs(be); m = A * (B / D).sum(1) + B * (A / D).sum(1); c = A * (B / D).sum(1) - B * (A / D).sum(1); bad += np.any(np.abs(c) > m * (1 + 1e-12))
    ok('(c) a leaf closed by such bodies: wherever the metric has no zero, no body is overcharged (400 random leaves, exceptions %d, zeros missed %d)' % (bad, zero), bad == 0 and zero == 0)
    rng = np.random.default_rng(8); q = rng.normal(size=(50, 2)) * 1e-19; M = np.abs(rng.normal(size=50)) * 1e-30; k = 8.9875517923e9; w = 0
    for f in (1., 1e10, 1e43):
        r = q[:, 0] / np.sqrt(G * f / k) / M; w = max(w, np.max(np.abs(r * np.sqrt(f) / (q[:, 0] / np.sqrt(G / k) / M) - 1)))
    ok('the ratio of charge to mass goes as one over the root of the constant, the same factor for every body, so that shared centrades stay shared (worst %.0e); on the closed leaf |q| <= m asks for G m^2/(hbar c) >= alpha, which the world closed on two quanta meets' % w, w < 1e-12 and two > al and two / 2 > al)


if __name__ == '__main__':
    two_bodies(); signature(); one_line(); leaf(); constant()
    print('%d of %d hold' % (sum(RES), len(RES)))
