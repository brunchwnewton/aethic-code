#!/usr/bin/env python3
"""r520_round1518.py   (December 30, 2026)

Checks for R1518, the points that still stood after the audit of the papers by a second session of ChatGPT.

A  The amplitude of a step (Paper I): a boost moves u = xy at the rate (x + y)(1 - u), the powers (1 - u)^-p take one
   factor for each end and other functions do not, and of the powers only p = 0 and p = 2 let a stop be left out.
B  The cost of a stop (Paper I): the rule of three steps, the mixed derivative as a function of the sum, a stop on a
   straight passage, and the frames of Lorentz.
C  Counted relations (network and counting papers): a table with given ends and no relation of a body to itself
   exists exactly if no body has more than half of all ends.

Then, after ChatGPT's review of R1517:

D  The one map of a family that keeps its group and changes B-L by two, what it is between two steps of the link,
   and the masses that it leaves (Paper II).
E  Five references in balance that keep their distances from the first and the link while their overlaps change (Paper II).
F  A boost of two events: the rate of their pairing, and which amplitudes take one factor for each end (Paper I).
G  Three reports at a right angle: the best power with which they fix a list (event paper; the proof is ChatGPT's).
H  The sum over all counts and the factorial of the visits (counting paper; the correction is ChatGPT's).
I  The second derivative of the proper length, the strength that 0.05 eV would take, the ratio of the weak masses at
   the two distances of one law, and many counts with a strong phase (Papers I and II).

Then, after ChatGPT's note on joint conditioning:

J  The half turn of both hands that exchanges neutrino and electron, and the one choice of the lepton that has no
   charge and can be light (Paper II and the records paper; the constructions are ChatGPT's).
K  The author's formula for the charged leptons with a partner: the two overlaps, the masses, the tau, and what a
   fluctuating angle would give instead (records paper; the calculation is ChatGPT's, redone here in my own way).

Needs NumPy. A few seconds.
"""
import itertools
import math

import numpy as np

good = all_ = 0


def ok(name, val, note=""):
    global good, all_
    all_ += 1
    good += bool(val)
    print(("  ok    " if val else "  FAILS ") + name + ("  [" + note + "]" if note else ""))


def amplitude():
    print("A. The amplitude of a step")
    g = lambda t, x: (x + math.tanh(t)) / (1 + x * math.tanh(t))                # a boost along a real diameter of the ball
    e = 1e-6
    worst = 0.0
    for x, y in ((0.3, -0.5), (0.7, 0.2), (-0.4, -0.6)):
        rate = (g(e, x) * g(e, y) - g(-e, x) * g(-e, y)) / (2 * e)
        worst = max(worst, abs(rate - (x + y) * (1 - x * y)))
    ok("a boost along a real diameter moves u = xy at the rate (x + y)(1 - u)", worst < 1e-9)

    def mixed(f, t=0.4):                                                        # is ln f(g(x) g(y)) - ln f(xy) a sum over the two ends?
        F = lambda x, y: math.log(f(g(t, x) * g(t, y))) - math.log(f(x * y))
        return max(abs(F(x, y) - F(x, 0.1) - F(0.2, y) + F(0.2, 0.1)) for x in (-0.5, 0.3, 0.6) for y in (-0.6, 0.4, 0.7))
    powers = [mixed(lambda u, p=p: (1 - u) ** -p) for p in (0.5, 1, 2, 3.7)]
    others = [mixed(lambda u: 1 + u / 2), mixed(lambda u: math.exp(u)), mixed(lambda u: 1 + 2 * u + 3 * u * u)]
    ok("every power (1 - u)^-p takes one factor for each end, and 1 + u/2, exp(u) and 1 + 2u + 3u^2 do not", max(powers) < 1e-12 and min(others) > 1e-3, "largest miss for the powers %.0e, smallest for the others %.3f" % (max(powers), min(others)))
    co = lambda p, d: math.gamma(p + d) / (math.gamma(p) * math.factorial(d)) if p > 0 else float(d == 0)   # the coefficient of u^d in (1 - u)^-p
    fine = all(abs(co(2, d) - (d + 1)) < 1e-9 for d in range(12)) and all(co(0, d) in (0.0, 1.0) for d in range(12))
    bad = [p for p in (0.5, 1, 1.5, 3, 4) if all(abs(co(p, d) ** 2 - (d + 1) * co(p, d)) < 1e-9 for d in range(6))]
    ok("of the powers, a stop can be left out (c_d = 0 or d + 1 for every d) for p = 0 and p = 2 alone, and for p = 2 no degree is missing", fine and not bad)


def stop():
    print("B. The cost of a stop")
    rng = np.random.default_rng(1518)
    ell = lambda a: math.sqrt(a[0] ** 2 - a[1] ** 2 - a[2] ** 2 - a[3] ** 2)
    F = lambda a, b: ell(a + b) - ell(a) - ell(b)
    fut = lambda: np.array([3 + rng.random(), *(rng.normal(size=3) * 0.6)])
    worst = [0.0, 0.0, 0.0, 0.0]
    for _ in range(200):
        a, b, c = fut(), fut(), fut()
        worst[0] = max(worst[0], abs(F(a, b) + F(a + b, c) - F(b, c) - F(a, b + c)))
        worst[1] = max(worst[1], abs(F(a, 2.5 * a)))
        v = rng.normal(size=3)
        v *= rng.uniform(0.1, 0.8) / np.linalg.norm(v)
        gam = 1 / math.sqrt(1 - v @ v)
        L = np.eye(4)
        L[0, 0] = gam
        L[0, 1:] = L[1:, 0] = gam * v
        L[1:, 1:] += (gam - 1) * np.outer(v, v) / (v @ v)
        worst[2] = max(worst[2], abs(F(L @ a, L @ b) - F(a, b)))
        # the mixed derivative of F by a and b at (x, y) and at (small, x + y - small)
        h = 1e-4
        M = lambda p, q_, i, j: (F(p + h * np.eye(4)[i], q_ + h * np.eye(4)[j]) - F(p + h * np.eye(4)[i], q_ - h * np.eye(4)[j]) - F(p - h * np.eye(4)[i], q_ + h * np.eye(4)[j]) + F(p - h * np.eye(4)[i], q_ - h * np.eye(4)[j])) / (4 * h * h)
        sm = 0.2 * a
        worst[3] = max(worst[3], max(abs(M(a, b, i, j) - M(sm, a + b - sm, i, j)) for i in range(4) for j in range(4)))
    ok("the proper length gives a cost with the rule of three steps, none for a stop on a straight passage, the same in every frame, and a mixed derivative that depends on the sum of the steps alone", worst[0] < 1e-12 and worst[1] < 1e-12 and worst[2] < 1e-10 and worst[3] < 1e-5, "largest misses %.0e, %.0e, %.0e, %.0e" % tuple(worst))


def tables():
    print("C. Counted relations: when a table exists")

    def exists(kp, km):
        n = len(kp)
        cells = [(i, j) for i in range(n) for j in range(n) if i != j]

        def rec(idx, rows, cols):
            if idx == len(cells):
                return not any(rows) and not any(cols)
            i, j = cells[idx]
            for v in range(min(rows[i], cols[j]), -1, -1):
                rows[i] -= v
                cols[j] -= v
                hit = rec(idx + 1, rows, cols)
                rows[i] += v
                cols[j] += v
                if hit:
                    return True
            return False
        return rec(0, list(kp), list(km))
    cases = wrong = 0
    for n in (2, 3, 4):
        for K in range(1, 7 if n < 4 else 6):
            margins = [m for m in itertools.product(range(K + 1), repeat=n) if sum(m) == K]
            for kp in margins:
                for km in margins:
                    cases += 1
                    wrong += exists(kp, km) != all(a + b <= K for a, b in zip(kp, km))
    ok("with equal sums K a table without a relation of a body to itself exists exactly if no body has more than half of all the 2K ends", wrong == 0, "%d pairs of margins for two to four bodies" % cases)


def modes(n):
    a, z, e = np.array([[0, 1], [0, 0.0]]), np.diag([1, -1.0]), np.eye(2)
    out = []
    for i in range(n):
        m = np.array([[1.0]])
        for j in range(n):
            m = np.kron(m, z if j < i else (a if j == i else e))
        out.append(m)
    return out


def volume():
    print("D. The map that joins neither to all")
    an = modes(5)                                                               # removal of radius, charge and the three names
    cr = [m.T for m in an]
    I = np.eye(32)
    nr, nc = cr[0] @ an[0], cr[1] @ an[1]
    k = sum(cr[i] @ an[i] for i in (2, 3, 4))
    BL = 2 * k / 3 - I
    gens = [cr[0] @ an[1], cr[1] @ an[0], nr - nc]                              # the turns of the lifts
    gens += [cr[i] @ an[j] for i in (2, 3, 4) for j in (2, 3, 4) if i != j] + [cr[2] @ an[2] - cr[3] @ an[3], cr[3] @ an[3] - cr[4] @ an[4]]   # those of the names
    gens += [k / 3 - (nr + nc) / 2]                                             # the hypercharge
    rows = [np.kron(I, T) - np.kron(T.T, I) for T in gens] + [np.kron(I, BL) - np.kron(BL.T, I) - 2 * np.eye(1024)]
    sv = np.linalg.svd(np.vstack(rows), compute_uv=False)
    nullity = int((sv < 1e-9).sum())
    top = cr[0] @ cr[1] @ cr[2] @ cr[3] @ cr[4]                                 # the product with the volume
    vac = np.zeros(32)
    vac[0] = 1
    Jp = np.outer(top @ vac, vac)
    fine = nullity == 1 and all(np.allclose(Jp @ T, T @ Jp) for T in gens) and np.allclose(BL @ Jp - Jp @ BL, 2 * Jp)
    Qo = (k / 3 - nc) - BL
    fine &= np.allclose(Qo @ Jp - Jp @ Qo, -2 * Jp) and np.allclose(Jp @ Jp, 0) and np.allclose(Jp, top @ np.outer(vac, vac))
    ok("of the maps of the 32 states that keep the group of a family, exactly one changes B-L by two: the product with the volume, from neither to all, which carries two units of the second charge", fine, "dimension of the space of such maps: %d" % nullity)
    rng = np.random.default_rng(3)
    worst = 0.0
    for _ in range(5):
        h = rng.normal(size=2) + 1j * rng.normal(size=2)
        v = rng.normal(size=2) + 1j * rng.normal(size=2)
        wed = lambda u: u[0] * cr[0] + u[1] * cr[1]
        C = wed(h) + wed(h).conj().T
        lhs = C @ Jp @ C @ (wed(v) @ vac)
        rhs = np.vdot(h, v) * (wed(h).conj().T @ (top @ vac))
        worst = max(worst, np.abs(lhs - rhs).max(), np.abs(C @ C - np.vdot(h, h).real * I).max())
    hr = np.array([1.0, 0])
    Cr = cr[0] + an[0]
    fine = worst < 1e-12 and np.allclose(Cr @ Jp @ Cr @ (cr[1] @ vac), 0) and not np.allclose(Cr @ Jp @ Cr @ (cr[0] @ vac), 0)
    ok("between two steps of the link h this map is v -> <h,v> times the volume without h; with h along radius it reaches the neutrino and not the electron", fine, "largest miss %.0e" % worst)
    d, B = 0.511, 3.0
    ev = np.sort(np.abs(np.linalg.eigvalsh(np.array([[0, d], [d, B]]))))
    D = rng.normal(size=(3, 3))
    Bm = rng.normal(size=(3, 3))
    Bm = Bm + Bm.T
    M6 = np.block([[np.zeros((3, 3)), D], [D.T, Bm]])
    ok("with the strength B the neutral masses are (sqrt(B^2 + 4d^2) -+ B)/2, with the product d^2, and for three names the determinant is -(det D)^2 whatever B is", np.allclose(ev, [(math.sqrt(B * B + 4 * d * d) - B) / 2, (math.sqrt(B * B + 4 * d * d) + B) / 2]) and abs(ev[0] * ev[1] - d * d) < 1e-12 and abs(np.linalg.det(M6) + np.linalg.det(D) ** 2) < 1e-10)


def five():
    print("E. Five references in balance on one complex line")
    a, b = 0.002, 0.008
    out = []
    for kk in (1, 2):
        hs, Ss = [], []
        for th in (0.0, 0.7, math.pi / 2):
            z = np.array([3 * a, -a, -2 * a, b * np.exp(1j * th), -b * np.exp(1j * th)])
            hs.append(math.sqrt(kk) / 5 * ((1 - abs(z) ** 2) ** kk * z).sum())
            ov = lambda x, y: ((1 - abs(x) ** 2) * (1 - abs(y) ** 2) / abs(1 - np.conj(x) * y) ** 2) ** kk
            Ss.append((ov(z[0], z[3]), ov(z[0], z[4])))
            want = [((1 - 9 * a * a) * (1 - b * b) / (1 + 9 * a * a * b * b - sg * 6 * a * b * math.cos(th))) ** kk for sg in (1, -1)]
            assert np.allclose(Ss[-1], want, atol=1e-14)
        out.append((kk, hs, Ss))
    k1 = out[0]
    fine = all(abs(z.sum()) < 1e-18 for z in [np.array([3 * a, -a, -2 * a, b, -b])]) and all(np.allclose(o[1], o[1][0], atol=1e-20) for o in out) and abs(k1[1][0] + 18 * a ** 3 / 5) < 1e-18 and abs(k1[2][0][0] - k1[2][0][1]) > 1e-5 and abs(k1[2][2][0] - k1[2][2][1]) < 1e-15
    ok("at 3a, -a, -2a and +-b e^(i theta) the references balance, every distance from the first and the link -18a^3/5 stay as theta turns, and the overlaps of the first with the last two change", fine, "a = 0.002, b = 0.008: link %.3e; overlaps at theta = 0: %.8f, %.8f, at pi/2: %.8f, %.8f" % (abs(k1[1][0]), k1[2][0][0], k1[2][0][1], k1[2][2][0], k1[2][2][1]))


def boosted():
    print("F. A boost of two events")
    from numpy.linalg import matrix_power

    def boost(v, t):                                                            # exp(t B(v)) on the events (x, 1) of the sphere
        Bm = np.zeros((3, 3), complex)
        Bm[:2, 2] = v
        Bm[2, :2] = np.conj(v)
        w_, V_ = np.linalg.eig(t * Bm)
        g = (V_ * np.exp(w_)) @ np.linalg.inv(V_)
        return lambda x: (g[:2, :2] @ x + g[:2, 2]) / (g[2, :2] @ x + g[2, 2])
    rng = np.random.default_rng(8)
    unit = lambda: (lambda u: u / np.linalg.norm(u))(rng.normal(size=2) + 1j * rng.normal(size=2))
    worst = 0.0
    for _ in range(20):
        x, y, v = unit(), unit(), unit()
        e = 1e-6
        gp, gm = boost(v, e), boost(v, -e)
        rate = (np.vdot(gp(y), gp(x)) - np.vdot(gm(y), gm(x))) / (2 * e)
        z = np.vdot(y, x)
        worst = max(worst, abs(rate - (1 - z) * (np.vdot(y, v) + np.vdot(v, x))), abs(np.linalg.norm(gp(x)) - 1))
    ok("a small boost along v moves the pairing z = y*x of two events at the rate (1 - z)(y*v + v*x)", worst < 1e-8, "largest miss %.0e" % worst)

    def quotient(f, g):
        x, x2, y, y2 = pts
        F = lambda p_, q_: f(np.vdot(g(q_), g(p_)))
        return F(x, y) * F(x2, y2) / (F(x, y2) * F(x2, y))
    same, moved = 0.0, []
    for _ in range(10):
        e1 = unit()
        e2 = np.array([-np.conj(e1[1]), np.conj(e1[0])])
        mk = lambda c: (lambda u: u / np.linalg.norm(u))(c * e1 + e2 * (1 + 0.2 * rng.normal()))
        pts = [e1, (lambda u: u / np.linalg.norm(u))(e1 + 0.3 * e2), mk(0.2 + 0.1j), mk(-0.1 + 0.25j)]
        g = boost(unit(), 0.3)
        idn = lambda q_: q_
        for pw in (0.5, 2, 3):
            f = lambda z, pw=pw: (1 - z) ** -pw
            same = max(same, abs(quotient(f, g) / quotient(f, idn) - 1))
        moved.append(min(abs(quotient(f, g) / quotient(f, idn) - 1) for f in (lambda z: 1 + z / 2, lambda z: np.exp(z))))
    ok("for the powers (1 - z)^-p the quotient of four amplitudes around two pairs of events is the same after a boost, as one factor for each end asks, and for 1 + z/2 and exp(z) it is not", same < 1e-10 and min(moved) > 1e-4, "largest change for the powers %.0e, smallest for the others %.4f" % (same, min(moved)))


def best_power():
    print("G. Three reports at a right angle: the best power (the proof is ChatGPT's; its steps are recomputed here)")
    c2, s2 = math.cosh(2), math.sinh(2)
    dirs = (1, -1, 1j, -1j)
    let = {u: (c2, u * s2) for u in dirs}                                       # a boost by two along u as (alpha, beta): z -> (alpha z + beta)/(conj(beta) z + conj(alpha))
    mul = lambda A, B: (A[0] * B[0] + A[1] * np.conj(B[1]), A[0] * B[1] + A[1] * np.conj(B[0]))
    act = lambda A, z: (A[0] * z + A[1]) / (np.conj(A[1]) * z + np.conj(A[0]))
    ang = lambda x, y: abs(np.angle(x / y))
    J3 = np.diag([1, 1, -1.0])
    refl = lambda T: -(np.eye(3) + 2 * np.outer(T, T.conj()) @ J3)              # the reflection in the reference T
    T1 = np.array([0, 0, 1], complex)
    Tj = {1: np.array([math.sinh(1), 0, math.cosh(1)], complex), 1j: np.array([1j * math.sinh(1), 0, math.cosh(1)], complex)}
    M3 = lambda u: np.array([[c2, 0, u * s2], [0, 1, 0], [np.conj(u) * s2, 0, c2]])
    fine = all(np.allclose(refl(Tj[u]) @ refl(T1), M3(u)) for u in (1, 1j))
    rng = np.random.default_rng(12)
    pts = rng.normal(size=(4000, 2)) + 1j * rng.normal(size=(4000, 2))
    pts /= np.linalg.norm(pts, axis=1)[:, None]
    Hc = lambda u, z1: np.abs(1 + np.conj(u) * z1) / np.abs(1 - np.conj(u) * z1)
    y = 0.9
    caps = sum((Hc(u, pts[:, 0]) >= math.exp(2 * y)).astype(int) for u in dirs)
    grow = max(np.abs(Hc(u, (c2 * pts[:, 0] + u * s2) / (np.conj(u) * s2 * pts[:, 0] + c2)) / Hc(u, pts[:, 0]) / math.exp(4) - 1).max() for u in dirs)
    fine &= caps.max() <= 1 and grow < 1e-9 and math.log(1 + math.sqrt(2)) < y < 1
    ok("the products of two reflections are the boosts by two along 1 and i; a boost multiplies its own ratio of distances by e^4, and of the four sets where such a ratio is e^(2y) or more, ln(1 + sqrt 2) < y < 1, no line is in two", fine)

    # every product that moves T1 by at most R, by its last letter: a new letter moves T1 farther
    Rmax = 18.0
    words = [((1.0 + 0j, 0j), 0.0, None, None, 0)]                              # (alpha, beta), distance, first and last letter to act, length
    stack = [((1.0 + 0j, 0j), None, None, 0)]
    mono = True
    while stack:
        A, first, last, n = stack.pop()
        D0 = math.acosh(max(abs(A[0]), 1.0))
        for u in dirs:
            if last is not None and u == -last:
                continue
            Bm = mul(let[u], A)
            D = math.acosh(abs(Bm[0]))
            mono &= abs(Bm[0]) >= 3.43 * abs(A[0])
            if D <= Rmax:
                words.append((Bm, D, first if first is not None else u, u, n + 1))
                stack.append((Bm, first if first is not None else u, u, n + 1))
    Ds = np.array([w[1] for w in words])
    p0 = np.exp(0.25j * math.pi)
    near = max(min(ang(act(w[0], -p0), v) for v in dirs) for w in words[1:])
    here = max(abs(act(w[0], 0) - w[3]) for w in words[1:])
    # the images of two opposite points: their chord is 2/|conj(alpha) + conj(beta) p||conj(alpha) - conj(beta) p|, computed without a difference
    sep = lambda A: 2 * math.asin(min(1.0, 1 / (abs(np.conj(A[0]) + np.conj(A[1]) * p0) * abs(np.conj(A[0]) - np.conj(A[1]) * p0))))
    ident = max(abs(abs(act(w[0], p0) - act(w[0], -p0)) / (2 / math.cosh(w[1]) ** 2 / (abs(1 - np.conj(b_) * p0) * abs(1 + np.conj(b_) * p0))) - 1) for w in words if w[1] <= 7 for b_ in [-w[0][1] / w[0][0]])
    ident = max(ident, max(abs(ang(act(w[0], p0), act(w[0], -p0)) / sep(w[0]) - 1) for w in words if w[1] <= 7))
    Cc = max(sep(w[0]) * math.exp(2 * w[1]) for w in words)
    ok("a new letter multiplies cosh of the distance by 3.43 or more; the image of the center lies within 0.09 of the last letter, the images of the opposite point within 0.09 of an axis, and two opposite points end closer than C e^(-2D)", mono and here < 0.09 and near < 0.09 and ident < 1e-6, "%d products move T1 by at most %g; C = %.2f; %s" % (len(words), Rmax, Cc, (mono, round(here, 4), round(near, 4), ident)))

    Jm = (1j, 0j)
    rows, fine = [], True
    for R in (6.0, 10.0, 14.0, 18.0):
        inR = [w for w in words if w[1] <= R]
        N = len(inR)
        worst = 0.0
        for u in (1, 1j):
            tot = 0.0
            for w in inR:
                wp = mul(let[u], mul(Jm, mul(w[0], Jm)))                        # the product that reports the same event at T_j
                x, x2 = act(w[0], p0), act(w[0], -p0)
                if N <= 400:                                                    # the event of w p at T_j is that of w' J p
                    fine &= abs(act(wp, -p0) - act(let[u], -x)) < 1e-9 and abs(act(let[u], -act(wp, -p0)) - x) < 1e-9
                if math.acosh(max(abs(wp[0]), 1.0)) > R:
                    fine &= w[1] > R - 2 - 1e-9
                    tot += sep(w[0]) + sep(wp)
            worst = max(worst, tot / N)
        rows.append((R, N, worst))
    fine &= all(r[2] <= 2 * Cc * math.exp(4) * math.exp(-2 * r[0]) for r in rows)
    grid = np.arange(9.0, 18.0001, 0.05)                                        # the count jumps where many products have nearly one distance, so fit a line over many such jumps
    Dsort = np.sort(Ds)
    slope = np.polyfit(grid, np.log(np.searchsorted(Dsort, grid, side="right")), 1)[0]
    shells = [float(np.exp(-2 * 0.31198 * Ds[(Ds > m) & (Ds <= m + 2)]).sum()) for m in (8, 10, 12, 14, 16)]
    ok("the two lists of the images of e^(i pi/4) and of the opposite point report the same events to T1, and to T2 and T3 but for products near the edge, so the reports differ by C' e^(-2R) at most while the lists differ by (pi/4 - 0.09)/N or more", fine, "; ".join("R = %g: N = %d, reports within %.2e" % r for r in rows) + "; ln N grows by %.3f per unit of R (a line through R from 9 to 18); the sums of e^(-2bD) at b = 0.31198 over the products with D from m to m + 2, m = 8 to 16: " % slope + ", ".join("%.3f" % v for v in shells))

    # the full sphere: no product stretches an angle by more than e^(2D), and the bound is reached
    worst, best = 0.0, 0.0
    for _ in range(60):
        n = int(rng.integers(1, 5))
        us = [dirs[int(rng.integers(4))]]
        while len(us) < n:
            u = dirs[int(rng.integers(4))]
            if u != -us[-1]:
                us.append(u)
        W = np.eye(3, dtype=complex)
        for u in us:
            W = M3(u) @ W
        D = math.acosh(abs(W[2, 2]))
        img = lambda z: (W[:2, :2] @ z + W[:2, 2]) / (W[2, :2] @ z + W[2, 2])
        z = pts[int(rng.integers(len(pts)))]
        for k in range(40):
            dz = 1e-6 * (rng.normal(size=2) + 1j * rng.normal(size=2))
            z2 = (z + dz) / np.linalg.norm(z + dz)
            worst = max(worst, np.linalg.norm(img(z2) - img(z)) / np.linalg.norm(z2 - z) / math.exp(2 * D))
        b_ = -np.linalg.solve(W[:2, :2], W[:2, 2])                              # the place that the product takes to the center
        zb = b_ / np.linalg.norm(b_)
        z2 = zb * np.exp(1e-6j)
        best = max(best, np.linalg.norm(img(z2) - img(zb)) / np.linalg.norm(z2 - zb) / math.exp(2 * D))
        z = pts[int(rng.integers(len(pts)))]
    ok("on the whole sphere no product stretches an angle by more than e^(2D), and along the phase at one place it does so", worst <= 1 + 1e-5 and abs(best - 1) < 1e-4, "largest stretch over e^(2D) at random places %.4f, at that place %.6f" % (worst, best))

    C4, S4 = math.cosh(4), math.sinh(4)
    Q = lambda b, t: (C4 + S4 * math.cos(t)) ** -b + (C4 + S4 * math.sin(t)) ** -b + (C4 - S4 * math.sin(t)) ** -b
    f = lambda th: 2 * math.atan(math.exp(-4) * math.tan(th / 2))

    def root(fun):
        lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if fun(mid) > 1 else (lo, mid)
        return lo
    b0, b1 = root(lambda b: Q(b, 0)), root(lambda b: Q(b, 0.04))
    fine = f(0.75 * math.pi) < 0.089 and f(math.pi / 2 + 0.09) < 0.09 and f(math.pi / 2 + 0.04) < 0.04 and all(Q(0.312, t1) < Q(0.312, t2) for t1, t2 in zip(np.linspace(0, 0.039, 40), np.linspace(0.001, 0.04, 40)))
    # the sums of the rates of all products of n letters at an axis, by the rule of the chain
    lev = [(0.0, 0.0)]                                                          # (angle from the last axis, logarithm of the rate)
    logs = []
    for n in range(1, 11):
        new = []
        for t, lg in lev:
            for a_ in (t, t - math.pi / 2, t + math.pi / 2):
                new.append((f(a_), lg - math.log(C4 + S4 * math.cos(a_))))
        lev = new
        logs.append(np.array([lg for _, lg in lev]))
        fine &= max(abs(t) for t, _ in lev) < 0.04
    Zs = lambda b, n: float(np.exp(b * logs[n - 1]).sum())
    bmid = root(lambda b: Zs(b, 10) / Zs(b, 9))
    fine &= all(Q(b, 0) ** n <= Zs(b, n) * (1 + 1e-12) and Zs(b, n) <= Q(b, 0) * Q(b, 0.04) ** (n - 1) * (1 + 1e-12) for b in (0.2, 0.312, 0.4) for n in (3, 6, 9))
    ok("an angle from the last axis stays below 0.04, the sum of the rates to the power b over one more letter lies between its values at 0 and at 0.04, and these are one at b = %.10f and %.10f (ChatGPT: 0.3119366125 and 0.3120133495)" % (b0, b1), fine and abs(b0 - 0.3119366125) < 2e-10 and abs(b1 - 0.3120133495) < 2e-10 and b0 < bmid < b1 and abs(slope / 2 - bmid) < 0.01 and max(shells[2:]) / min(shells[2:]) < 1.1, "the sums over 9 and 10 letters are equal at b = %.8f; half the growth of ln N above: %.3f; the theorem as stated gives ln 3/4 = %.4f" % (bmid, slope / 2, math.log(3) / 4))


def routed():
    print("H. The sum over all counts and the factorial of the visits (the correction and the bound are ChatGPT's)")
    Hk = np.array([[0, 0, 1, 1], [0, 0, 1, 1], [1, 1, 0, 0], [1, 1, 0, 0.0]])    # two cells, two visits each, links of weight one
    per = sum(np.prod([Hk[i, s_[i]] for i in range(4)]) for s_ in itertools.permutations(range(4)))
    ok("for two cells with two visits each the permanent is 4, the plain table weighs 1/4, and the series of 1/det(1 - H) has 1 = 1/4 times 2! 2!", per == 4 and abs(1 / (math.factorial(2) ** 2) * 4 - 1) < 1e-15)
    rng = np.random.default_rng(21)
    H = np.abs(rng.normal(size=(3, 3)))
    H = H + H.T
    np.fill_diagonal(H, 0)
    H *= 0.25 / np.linalg.norm(H, 2)
    top = 12
    idx = np.indices((top,) * 6).reshape(6, -1)                                 # entries 12, 13, 21, 23, 31, 32
    rows_ = np.array([idx[0] + idx[1], idx[2] + idx[3], idx[4] + idx[5]])
    cols_ = np.array([idx[2] + idx[4], idx[0] + idx[5], idx[1] + idx[3]])
    keep = (rows_ == cols_).all(axis=0)
    idx, rows_ = idx[:, keep], rows_[:, keep]
    fact = np.array([math.factorial(v) for v in range(2 * top)], float)
    hv = np.array([H[0, 1], H[0, 2], H[1, 0], H[1, 2], H[2, 0], H[2, 1]])
    wt = np.prod(hv[:, None] ** idx / fact[idx], axis=0)
    visits = np.prod(fact[rows_], axis=0)
    plain, routed_ = wt.sum(), (wt * visits).sum()
    m = np.diag(np.linalg.inv(np.eye(3) - H)) - 1
    twice = [(wt * visits)[rows_[i] >= 2].sum() / routed_ for i in range(3)]
    gap = 1 - plain / routed_
    fine = abs(routed_ * np.linalg.det(np.eye(3) - H) - 1) < 1e-9 and np.allclose(twice, (m / (1 + m)) ** 2, atol=1e-9) and 0 <= gap <= (m ** 2).sum()
    ok("over all neutral tables on three cells the weighted numbers times the factorials of the visits add up to 1/det(1 - H); a cell is visited twice or more with the chance (m/(1 + m))^2, m its entry of 1/(1 - H) less one; and the plain sum falls short by less than the sum of the m^2", fine, "the plain sum is short by %.5f of the whole, the bound is %.5f" % (gap, (m ** 2).sum()))
    t = 0.8
    pts = rng.normal(size=(2500, 4))
    pts /= np.linalg.norm(pts, axis=1)[:, None]
    d = np.linalg.norm(pts[:, None, :] - pts[None, :, :], axis=2)
    np.fill_diagonal(d, 1.0)
    Hm = t / d / len(pts)
    np.fill_diagonal(Hm, 0)
    mm = np.diag(np.linalg.inv(np.eye(len(pts)) - Hm)) - 1
    bound = t ** 4 / len(pts) / (1 - 8 * t / (3 * math.pi)) ** 2
    ok("on the leaf, for 2500 places with equal shares taken at random and t = 0.8, the plain sum over all counts is short of the determinant by less than the sum of the m^2, which the cells' bound t^4 max v/(1 - 8t/3 pi)^2 covers", 0 < (mm ** 2).sum() < bound and np.linalg.eigvalsh(Hm).max() < 8 * t / (3 * math.pi) * 1.05, "sum of the m^2: %.2e; the bound: %.2e; largest value of H: %.4f against 8t/3pi = %.4f" % ((mm ** 2).sum(), bound, np.linalg.eigvalsh(Hm).max(), 8 * t / (3 * math.pi)))


def remaining():
    print("I. The proper length, a strength for the neutrino, the weak masses at two distances, many counts with a strong phase")
    rng = np.random.default_rng(31)
    eta = np.diag([1.0, -1, -1, -1])
    ell = lambda a: math.sqrt(a @ eta @ a)
    N_ = lambda u: eta / ell(u) - np.outer(eta @ u, eta @ u) / ell(u) ** 3
    worst = 0.0
    for _ in range(10):
        u = np.array([3 + rng.random(), *(rng.normal(size=3) * 0.6)])
        e = 1e-4
        num = np.array([[(ell(u + e * (np.eye(4)[i] + np.eye(4)[j])) - ell(u + e * (np.eye(4)[i] - np.eye(4)[j])) - ell(u - e * (np.eye(4)[i] - np.eye(4)[j])) + ell(u - e * (np.eye(4)[i] + np.eye(4)[j]))) / (4 * e * e) for j in range(4)] for i in range(4)])
        v = rng.normal(size=3)
        v *= 0.7 * rng.random() / np.linalg.norm(v)
        g_ = 1 / math.sqrt(1 - v @ v)
        Lam = np.eye(4)
        Lam[0, 0] = g_
        Lam[0, 1:] = Lam[1:, 0] = g_ * v
        Lam[1:, 1:] += (g_ - 1) * np.outer(v, v) / (v @ v)
        Li = np.linalg.inv(Lam)
        worst = max(worst, np.abs(num - N_(u)).max(), np.abs(N_(u) @ u).max(), np.abs(N_(Lam @ u) - Li.T @ N_(u) @ Li).max(), np.abs(N_(2 * u) - N_(u) / 2).max() * 1e3)
    ok("the second derivative of the proper length kills its own step, moves with the frames of Lorentz, has the degree -1, and at rest is minus the unit matrix of space", worst < 2e-6 and np.allclose(N_(np.array([1.0, 0, 0, 0])), np.diag([0, -1.0, -1, -1])))
    d, m = 0.511e6, 0.05                                                        # eV
    B = d * d / m - m
    low = lambda d_, B_: 2 * d_ * d_ / (math.sqrt(B_ * B_ + 4 * d_ * d_) + B_)  # (sqrt(B^2 + 4d^2) - B)/2 without a difference
    three = [low(d_, 34.46126e12) for d_ in (0.51099895069e6, 105.6583755e6, 1776.93e6)]
    ok("with the step d of the electron, 0.511 MeV, the light mass (sqrt(B^2 + 4d^2) - B)/2 is 0.05 eV at the strength B = 5.22 TeV; with one strength of 34.46 TeV and the steps of the three charged leptons the light masses stand as the squares of the charged ones", abs(low(d, B) / m - 1) < 1e-9 and abs(B / 5.2224e12 - 1) < 1e-4 and np.allclose(three, [0.007577, 323.95, 91622], rtol=2e-4), "B = %.4f TeV; %.5f, %.1f and %.0f eV (ChatGPT: 0.00758, 324, 91622)" % ((B / 1e12,) + tuple(three)))
    r1, r2 = 0.2, (math.sqrt(97) - 1) / 10
    ok("the two distances that give one mass, tanh = 1/5 and (sqrt 97 - 1)/10, differ in 1/cosh^2: 0.96 and 0.217", abs(r1 * (1 - r1 * r1) - r2 * (1 - r2 * r2)) < 1e-12 and abs(1 - r1 * r1 - 0.96) < 1e-12 and abs(1 - r2 * r2 - 0.21698) < 1e-5, "%.4f and %.4f" % (1 - r1 * r1, 1 - r2 * r2))
    V = lambda k, q: math.exp(-sum(math.log(1 + q * q / (j * j)) for j in range(k // 2, k)))   # the contrast for an even k, as a product
    gam = lambda k, q: abs(np.exp(math.lgamma(k) - math.lgamma(k / 2)) * np.exp(_lg(k / 2 + 1j * q) - _lg(k + 1j * q))) ** 2
    fine = abs(V(2, 0.7) - 1 / (1 + 0.49)) < 1e-12 and all(abs(V(k, q) / gam(k, q) - 1) < 1e-9 for k in (2, 6, 20) for q in (0.3, 1.5))
    fine &= abs(V(200000, 1.3 * math.sqrt(200000)) - math.exp(-1.69)) < 1e-4 and V(200000, 3.0) > 0.9999 and V(6, 3000.0) < 1e-12
    ok("the contrast of three counted lines is a product of j^2/(j^2 + q^2) over j from k/2 to k - 1; it goes to e^(-u^2) as k grows with q = u sqrt k, to one at a fixed q, and to zero at a fixed k", fine)


def _lg(z):                                                                     # ln Gamma for a complex argument (Lanczos)
    g = 7
    co = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313, -176.61502916214059, 12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7]
    z = z - 1
    x = co[0] + sum(co[i] / (z + i) for i in range(1, g + 2))
    t = z + g + 0.5
    return 0.5 * math.log(2 * math.pi) + (z + 0.5) * np.log(t) - t + np.log(x)


def half_turn():
    print("J. The half turn of both hands")
    an = modes(5)                                                               # removal of radius, charge and the three names
    cr = [m_.T for m_ in an]
    I = np.eye(32)
    nr, nc = cr[0] @ an[0], cr[1] @ an[1]
    k = sum(cr[i] @ an[i] for i in (2, 3, 4))
    N = nr + nc
    Q = k / 3 - nc
    BL = 2 * k / 3 - I
    Qo = Q - BL
    Y = k / 3 - N / 2
    T3 = Q - Y
    K = (cr[0] - an[0]) @ (cr[1] - an[1])
    C = cr[0] + an[0]                                                           # the product with radius and its removal: the step that joins the hands
    vac = np.zeros(32)
    vac[0] = 1
    st = lambda *f: np.linalg.multi_dot([I] + [cr[i] for i in f] + [I]) @ vac   # the state with these factors
    Jn = np.outer(st(0, 1, 2, 3, 4), vac)                                       # from neither to all
    Je = np.outer(st(2, 3, 4), st(0, 1))                                        # from both to the three names
    comm = lambda X, Z: X @ Z - Z @ X
    fine = np.allclose(K.T, -K) and np.allclose(K @ K, -I) and np.allclose(comm(K, C), 0)
    fine &= np.allclose(K, (cr[0] @ cr[1] - (cr[0] @ cr[1]).T) + (cr[1] @ an[0] - cr[0] @ an[1]))   # one generator of each hand
    fine &= np.allclose(K @ vac, st(0, 1)) and np.allclose(K @ st(0, 1), -vac) and np.allclose(K @ st(0), st(1)) and np.allclose(K @ st(1), -st(0))
    fine &= np.allclose(K @ Q @ K.T, -Qo) and np.allclose(K @ Y @ K.T, -(Y - BL)) and np.allclose(K @ T3 @ K.T, -T3)
    fine &= np.allclose(K @ Jn @ K.T, -Je) and np.allclose(comm(Q, Jn), 0) and np.allclose(comm(Qo, Jn), -2 * Jn) and np.allclose(comm(Q, Je), 2 * Je) and np.allclose(comm(Qo, Je), 0)
    ok("K = (a_r* - a_r)(a_c* - a_c) has K^2 = -1, is one generator of each hand, exchanges neither with both and radius with charge, keeps the step that joins the hands, takes Q to -Q_o, and takes the map from neither to all, which Q allows and Q_o forbids, to the one from both to the three names, which Q_o allows and Q forbids", fine)
    V = lambda x: math.cos(x) * I + math.sin(x) * K
    turn = lambda x, T: V(x) @ T @ V(x).T
    Podd = N @ (2 * I - N)
    Pev = I - Podd
    rng = np.random.default_rng(41)
    worst = 0.0
    for _ in range(40):
        a, b, g = rng.uniform(0, 2 * math.pi, 3)
        W = turn(a, Q) @ Pev + turn(b, Q) @ Podd
        pp = math.sin(a - g) ** 2
        worst = max(worst, abs(np.linalg.norm(comm(W, N)) ** 2 - 16 * math.sin(2 * a) ** 2), abs(np.linalg.norm(comm(W, C)) ** 2 - 32 * math.sin(a - b) ** 2), abs(np.linalg.norm(comm(W, turn(g, Jn))) ** 2 - 2 * pp * (1 + pp)), np.abs(W - W.T).max())
    zeros = [(a, b, g) for a in (0, 1) for b in (0, 1) for g in (0, 1) if abs(math.sin(math.pi * a)) + abs(math.sin(math.pi * (a - b) / 2)) + abs(math.sin(math.pi * (a - g) / 2)) < 1e-12]
    W = turn(math.pi / 2, Q)
    fine = worst < 1e-10 and zeros == [(0, 0, 0), (1, 1, 1)] and np.allclose(W, -Qo) and np.allclose(turn(math.pi / 2, Jn), -Je)
    ok("with the right hand, the left hand and the map turned by a, b and g, the charge fails to keep the number of lifts by 16 sin^2(2a), the joining step fails to keep the charge by 32 sin^2(a - b), and the map by 2p(1 + p), p = sin^2(a - g): all three vanish only at no turn and at the half turn of all three, where the charge is -Q_o and the map goes from both to the three names", fine, "largest miss %.0e over 40 triples of angles" % worst)
    Cr = C
    fine = np.allclose(Cr @ Jn @ Cr @ st(0), st(1, 2, 3, 4)) and np.allclose(Cr @ Jn @ Cr @ st(1), 0) and np.allclose(Cr @ turn(math.pi / 2, Jn) @ Cr @ st(0), 0) and not np.allclose(Cr @ turn(math.pi / 2, Jn) @ Cr @ st(1), 0)
    ok("between two joining steps the first map reaches the left hand with radius alone and the second the left hand with charge alone: in both the lepton without charge is the one that can be light", fine)


def charged():
    print("K. The charged leptons (the author's formula, Entries 288 to 294 and 354 to 360; masses of 2024 in MeV)")
    me, mmu, mtau, dtau = 0.51099895069, 105.6583755, 1776.93, 0.09
    t = [2 / 9 + 2 * math.pi * n / 3 for n in (1, 2, 0)]                        # e, mu, tau
    q = [1 + math.sqrt(2) * math.cos(x) for x in t]
    A = [1 + math.cos(x + math.pi / 4) for x in t]
    Bq = [1 + math.cos(x - math.pi / 4) for x in t]
    P = [a * b for a, b in zip(A, Bq)]
    S = [a * a + b * b for a, b in zip(A, Bq)]
    koide = lambda m_: sum(m_) / sum(math.sqrt(x) for x in m_) ** 2
    fine = np.allclose(P, [0.5 * x * x for x in q], atol=1e-14) and np.allclose(S, [1 + 2 * x for x in q], atol=1e-14) and abs(sum(q) - 3) < 1e-14 and abs(sum(x * x for x in q) - 6) < 1e-13
    al = 0.6
    lead = [(math.cos(x) + math.cos(al)) ** 2 for x in t]
    fine &= all(abs((1 + math.cos(x + al)) * (1 + math.cos(x - al)) - (math.cos(x) + math.cos(al)) ** 2) < 1e-14 for x in t) and abs(koide(lead) - (1 / 3 + 1 / (6 * math.cos(al) ** 2))) < 1e-13 and abs(koide([x * x for x in q]) - 2 / 3) < 1e-14
    sp = lambda th: np.array([1, np.exp(1j * th)]) / math.sqrt(2)
    fine &= all(abs(2 * abs(np.vdot(sp(-math.pi / 4), sp(x))) ** 2 - a) < 1e-14 and abs(2 * abs(np.vdot(sp(math.pi / 4), sp(x))) ** 2 - b) < 1e-14 for x, a, b in zip(t, A, Bq))
    ok("the two overlaps a_n and b_n, twice the squares of overlaps of spinors, have the product q_n^2/2 and the squares that add up to 1 + 2 q_n; for two directions at +-alpha with all cos t_n + cos alpha positive the first term has Koide's ratio 1/3 + 1/(6 cos^2 alpha), which is 2/3 exactly when they are perpendicular", fine)

    # with x = g^2/M and eps = g^2/2M^2 the heavy mass is M h and the light one (x/2) q^2/h
    hh = lambda eps, i: math.sqrt((1 + 2 * eps * S[i] + math.sqrt((1 + 2 * eps * S[i]) ** 2 - 16 * eps * eps * P[i] ** 2)) / 2)
    ratio = lambda eps: q[1] ** 2 / q[0] ** 2 * hh(eps, 0) / hh(eps, 1)
    lo, hi = 0.0, 1e-3
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ratio(mid) > mmu / me else (lo, mid)
    eps = (lo + hi) / 2
    m0 = me * hh(eps, 0) / q[0] ** 2
    M = m0 / eps                                                                # m0 = g^2/2M and eps = g^2/2M^2
    g = math.sqrt(2 * m0 * M)
    light = [m0 * q[i] ** 2 / hh(eps, i) for i in range(3)]
    sv = [np.linalg.svd(np.array([[0, g * A[i]], [g * Bq[i], M]]), compute_uv=False) for i in range(3)]
    first = [m0 * q[i] ** 2 * (1 - eps * (1 + 2 * q[i])) for i in range(3)]
    pl = [((g * A[i]) ** 2 - light[i] ** 2) / ((M * hh(eps, i)) ** 2 - light[i] ** 2) for i in range(3)]
    pr = [((g * Bq[i]) ** 2 - light[i] ** 2) / ((M * hh(eps, i)) ** 2 - light[i] ** 2) for i in range(3)]
    supp = [1 - 1 / hh(eps, i) for i in range(3)]
    fine = abs(light[0] - me) < 1e-15 and abs(light[1] / mmu - 1) < 1e-14 and all(abs(sv[i][0] / (M * hh(eps, i)) - 1) < 1e-12 for i in range(3)) and all(abs(first[i] / light[i] - 1) < 1e-8 for i in range(3))
    fine &= all(abs(supp[i] / ((pl[i] + pr[i]) / 2) - 1) < 2e-4 for i in range(3)) and abs(g / 147078.83 - 1) < 1e-7 and abs(M / 34461259.5 - 1) < 1e-7 and abs(light[2] - 1776.909266863) < 2e-7
    ok("with the masses of e and mu put in, the steps g a_n and g b_n to a partner of the mass M leave g = 147.08 GeV, M = 34.46 TeV and the tau at 1776.9093 MeV; each mass lies below (g^2/2M) q_n^2 by the mean share of the partner in its two hands", fine, "g = %.4f GeV, M = %.4f TeV, eps = %.5e; tau %.6f MeV, %.2f of the error from 1776.93 (ChatGPT: 147.0788, 34.4613, 9.10769e-06, 1776.909267); shares of the partner in parts of a million: %s" % (g / 1e3, M / 1e6, eps, light[2], (light[2] - mtau) / dtau, ", ".join("%.2f" % (1e6 * x) for x in supp)))

    def solve(fun, lo, hi):
        flo = fun(lo)
        for _ in range(200):
            mid = (lo + hi) / 2
            if (fun(mid) > 0) == (flo > 0):
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    phase = lambda m_: math.atan2(math.sqrt(3) * (math.sqrt(m_[1]) - math.sqrt(m_[0])), 2 * math.sqrt(m_[2]) - math.sqrt(m_[0]) - math.sqrt(m_[1]))
    tk = solve(lambda y: koide([me, mmu, y]) - 2 / 3, 1700, 1850)
    tp = solve(lambda y: phase([me, mmu, y]) - 2 / 9, 1700, 1850)
    mu_plain = me * q[1] ** 2 / q[0] ** 2
    fine = abs(tk - 1776.969027) < 2e-6 and abs(tp - 1776.966509) < 2e-6 and abs(mu_plain - 105.6594145) < 1e-7 and abs((1 - mmu / mu_plain) * 1e6 - 9.83344) < 1e-4
    ok("without a partner the plain square misses the muon by 9.8 parts in a million; Koide's ratio alone puts the tau at 1776.9690 and the angle 2/9 alone at 1776.9665", fine, "muon %.7f MeV for 105.6583755; tau %.6f and %.6f" % (mu_plain, tk, tp))

    # an angle that fluctuates about 2/9, with the square averaged: Z = 2 sqrt 2 a + conj(b) for the means a and b of e^(i phi) and e^(2 i phi)
    w = np.exp(2j * math.pi / 3)
    Az, Bz = 2 * math.sqrt(2) * np.exp(2j / 9), np.exp(-4j / 9)

    def gap(tau):                                                               # the least of |Z - A s - B s^2| - (1 - s^2) over 0 < s <= 1
        Z = 4 * (tau + w * w * me + w * mmu) / (me + mmu + tau)
        f = lambda u: abs(Z - Az * (1 - u) - Bz * (1 - u) ** 2) - (1 - (1 - u) ** 2)
        us = np.concatenate([[0.0], np.logspace(-12, -3, 4000)])
        j = int(np.argmin([f(u) for u in us]))
        lo_, hi_ = us[max(j - 1, 0)], us[min(j + 1, len(us) - 1)]
        for _ in range(100):
            m1, m2 = lo_ + (hi_ - lo_) / 3, hi_ - (hi_ - lo_) / 3
            lo_, hi_ = (lo_, m2) if f(m1) < f(m2) else (m1, hi_)
        return f((lo_ + hi_) / 2)
    e1 = solve(gap, 1776.95, 1776.965)
    e2 = solve(gap, 1776.965, 1776.98)
    two = lambda amp, x: 2 + 2 * math.sqrt(2) * amp * math.cos(x) + (2 * amp * amp - 1) * math.cos(2 * x)   # the angle at 2/9 +- alpha, amp = cos alpha
    amp = solve(lambda y: two(y, t[1]) * me - two(y, t[0]) * mmu, 0.999999, 1.0)
    pred = me * two(amp, t[2]) / two(amp, t[0])
    fine = abs(e1 - 1776.962306) < 3e-6 and abs(e2 - 1776.967478) < 3e-6 and gap(mtau) > 0 and gap(light[2]) > 0 and gap((e1 + e2) / 2) < 0 and e1 < pred < e2 and abs(pred - 1776.967325) < 3e-6
    ok("if the angle fluctuates about 2/9 and the square is averaged, the tau lies between 1776.9623 and 1776.9675 MeV for every distribution of the angle, which leaves out both 1776.93 and the 1776.9093 of the partner", fine, "ends %.6f and %.6f (ChatGPT: 1776.962306 and 1776.967478); two angles 2/9 +- %.3e give %.6f" % (e1, e2, math.acos(amp), pred))
    Pl = lambda lam, i: (1 + lam * math.cos(t[i] + math.pi / 4)) * (1 + lam * math.cos(t[i] - math.pi / 4))
    lam = solve(lambda y: Pl(y, 1) / Pl(y, 0) - mmu / me, 0.999, 1.0)
    sW = math.sqrt(3 * 0.23122 / (1 - 0.23122))
    fine = abs((1 - lam) / 7.7515e-9 - 1) < 1e-3 and abs(sW - 0.94988775) < 1e-8 and abs(Pl(sW, 1) / Pl(sW, 0) - 4.3513) < 1e-3 and all(Pl(l1, 1) / Pl(l1, 0) < Pl(l2, 1) / Pl(l2, 0) for l1, l2 in zip(np.linspace(0, 0.99, 100), np.linspace(0.01, 1, 100)))
    ok("a blur that shortens the two cosines by a factor lowers the ratio of muon to electron, and the measured ratio allows a loss of 8 parts in a thousand million at most; with the factor 0.95 of the weak angle the muon would weigh 4.4 electrons", fine, "largest loss %.3e; the ratio at 0.9499: %.3f" % (1 - lam, Pl(sW, 1) / Pl(sW, 0)))


if __name__ == "__main__":
    amplitude()
    stop()
    tables()
    volume()
    five()
    boosted()
    best_power()
    routed()
    remaining()
    half_turn()
    charged()
    print("%d of %d checks hold" % (good, all_))
    raise SystemExit(good != all_)
