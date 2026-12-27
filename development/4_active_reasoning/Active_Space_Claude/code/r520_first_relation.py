#!/usr/bin/env python3
"""r520 -- where the two sides of a hole meet: the first relation, and why all areas count alike
(paper "What the Information Paradox Forgets", active_paradox, Proposition "Where the two sides are joined"), an event that is held inside, and the time of a hole.
NumPy and SciPy, Matplotlib for the figure. About a minute.
Usage:  python r520_first_relation.py [FIGURE.png]
"""
import math
import sys

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import binom, gamma, iv

OK, TP = [], 2 * math.pi


def check(name, value, bound, text=''):
    OK.append(bool(value < bound))                                   # False for a value that is not a number
    print('%-4s %-150s %8.1e  (bound %.0e) %s' % ('ok' if OK[-1] else 'FAIL', name, value, bound, text))


def relations():
    """Independent relations with their places in (0, L]: the outermost one is where the two sides meet."""
    rng = np.random.default_rng(20261228)
    up, low, n = 6.0, 4.5, 400000                                    # A+/4 hbar, A-/4 hbar
    top = np.array([rng.uniform(0, up, c).max() if c else -1.0 for c in rng.poisson(up, n)])
    inside = top > low
    check('(a) simulated: the share of sets with a relation in the inside is (e^L+ - e^L-)/e^L+', abs(inside.mean() - (1 - math.exp(low - up))), 3e-3)
    check('(a) simulated: the first relation from outside lies at L with the weight e^L dL', abs(np.mean(top[inside]) - (math.exp(up) * (up - 1) - math.exp(low) * (low - 1)) / (math.exp(up) - math.exp(low))), 5e-3)
    s = sum((up ** k - low ** k) / math.factorial(k) for k in range(1, 80))
    check('(a) the sum over the numbers of relations is e^L+ - e^L-', abs(s / (math.exp(up) - math.exp(low)) - 1), 1e-12)
    M, Q = 50.0, 49.99                                               # nearly cold, hbar = 1
    d = math.sqrt(M * M - Q * Q)
    a, b = math.pi * (M + d) ** 2, math.pi * (M - d) ** 2
    check('(c) e^L+ - e^L- is e^(pi(M^2 + d^2)) times 2 sinh(2 pi M d)', abs((a - b) / 2 - TP * M * d) / a + abs((a + b) / 2 - math.pi * (M * M + d * d)) / a, 1e-12)
    worst = 0.0
    for q in (0.0, .5, .9, 1.0):
        k = math.sqrt(1 - q * q)
        for m1, m2 in ((1.0, 2.0), (3.0, .2)):
            area = lambda m: 4 * math.pi * (m + m * k) ** 2
            worst = max(worst, abs((area(m1 + m2) - area(m1) - area(m2)) / 4 - TP * (m1 + m1 * k) * (m2 + m2 * k)))
    check('(d) two parts with one ratio of charge to mass: the area between them is a product of one factor from each', worst, 1e-10)
    E, m = 1e-6, 1.0
    check('(d) for a quantum of a neutral hole the mean number of its relations to the rest is E/T', abs(math.pi * 4 * (m ** 2 - (m - E) ** 2) / (E * 8 * math.pi * m) - 1), 1e-5)
    x = np.linspace(4.5, 6.0, 200001)
    f = 2 * np.sinh(x)
    check('three dimensions: 4 sinh S+ sinh S- is the integral of 2 sinh L over all areas between the horizons', abs(((f[:-1] + f[1:]).sum() * (x[1] - x[0]) / 2) / (4 * math.sinh(5.25) * math.sinh(.75)) - 1), 1e-9)


def held_inside():
    """An event held inside: it leaves the count of the others as it is, and the two sides can still be joined at a sphere of any size."""
    lam = np.random.default_rng(7).uniform(.05, .6, 12)                # twelve thin shells, each with or without a relation
    sets = (np.arange(2 ** 12)[:, None] >> np.arange(12)) & 1
    weight = np.where(sets == 1, lam, 1.0).prod(1)
    miss = 0.0
    for j in range(12):
        have, others = sets[:, j] == 1, np.delete(lam, j)
        for r, p in ((0, .3), (1, .7)):                                # the relation there has the value r with the chance p
            miss = max(miss, abs((weight[have] * p).sum() / (p * lam[j] * (1 + others).prod()) - 1))
        for i in range(12):                                            # any other shell, above or below: as often filled as before
            if i != j:
                miss = max(miss, abs(weight[have & (sets[:, i] == 1)].sum() / weight[have].sum() - weight[sets[:, i] == 1].sum() / weight.sum()))
    check('(e) all sets of relations in twelve shells: one of them held, with a bit, leaves all sets of the others, and each value takes its chance', miss, 1e-12)
    rng = np.random.default_rng(20261229)
    L, n = 6.0, 1000000
    c = rng.poisson(L, n)
    who, x, bit = np.repeat(np.arange(n), c), rng.uniform(0, L, c.sum()), rng.random(c.sum()) < .3
    here, above, below = abs(x - 3) < .05, np.bincount(who, x > 3.05, n), np.bincount(who, x < 2.95, n)
    miss = 0.0
    for r, p in ((True, .3), (False, .7)):
        has = np.bincount(who, here & (bit == r), n)
        miss = max(miss, abs(has.mean() / (.1 * p) - 1), abs((has * above).sum() / has.sum() / above.mean() - 1), abs((has * below).sum() / has.sum() / below.mean() - 1))
    check('(e) simulated, held at half the depth: the numbers of the others above it and below it stay', miss, 2.5e-2)
    # inside a neutral hole (M = 1) a sphere is a cylinder along t. How much of it lies before an event at r = 1?
    f = lambda r: 2 / r - 1
    reach = lambda r, b: quad(lambda z: 1 / (f(z) * math.sqrt(1 + b * b * f(z) / z ** 2)), 1, r, limit=200)[0]
    miss, piece = 0.0, []
    for r in (1.2, 1.6, 1.9, 1.998):
        piece.append(reach(r, 0))
        miss = max(miss, abs(piece[-1] / (1 - r + 2 * math.log(1 / (2 - r))) - 1), *(reach(r, b) / piece[-1] - 1 for b in (.5, 2.0, 8.0)))
    check('an event half way in has only a finite piece of each larger sphere before it, |t| up to %s M, and rays that turn reach no farther' % ', '.join('%.2f' % z for z in piece), miss, 1e-8)
    change = []                                                        # relations that push each other apart, or pull: no longer independent
    side = (sets[:, 1:] & sets[:, :-1]).sum(1)
    for w in (weight * (side == 0), weight * np.exp(.5 * side)):
        change.append(max(abs(w[(sets[:, j] == 1) & (sets[:, i] == 1)].sum() / w[sets[:, j] == 1].sum() - w[sets[:, i] == 1].sum() / w.sum()) for j in range(12) for i in range(12) if i != j))
    check('(e) needs independence: if neighbors push or pull, a relation that is held changes the others, by up to %.2f and %.2f' % tuple(change), .05 / min(change), 1)
    K, W = 256, 16                                                     # the model of a body that falls in: light with K states, hole with W, one bit found inside
    pure = lambda m: (lambda z: float((z * z).sum() / z.sum() ** 2))(np.linalg.svd(m, compute_uv=False) ** 2)
    free, held, add = [], [], []
    for _ in range(200):
        V = (rng.normal(size=(K, W)) + 1j * rng.normal(size=(K, W))) / math.sqrt(2 * K * W)
        w = [np.linalg.norm(V[:K // 2]) ** 2, np.linalg.norm(V[K // 2:]) ** 2]
        free.append(pure(V)); add.append(sum(w)); held.append((w[0] * pure(V[:K // 2]) + w[1] * pure(V[K // 2:])) / sum(w))
    check('one bit found inside takes the purity of the light from %.4f to %.4f: half as many states of the light, and as many of the hole as before' % (np.mean(free), np.mean(held)),
          abs(np.mean(free) / ((K + W) / (K * W + 1)) - 1) + abs(np.mean(held) / ((K / 2 + W) / (K * W / 2 + 1)) - 1) + abs(np.mean(add) - 1), 1e-2)
    m = np.linspace(.05, 2, 1950001)
    temp = (1 - np.exp(-4 * np.pi * m * m)) / (8 * np.pi * m)
    check('the end: the temperature of a neutral hole is at most %.4f, at the mass %.3f' % (temp.max(), m[temp.argmax()]), abs(temp.max() - .0900) + abs(m[temp.argmax()] - .316), 5e-4)


T, H = 1500.0, 2.0e-3
GRID = 1j * np.arange(-T, T + H / 2, H)
WAVE = np.exp(TP * GRID)


def line(fun, c):
    """(1/2 pi i) times the integral of e^(2 pi y) fun(y) along Re y = c."""
    return float((WAVE * fun(c + GRID)).sum().real * H / TP) * math.exp(TP * c)


def pole(a, n):
    """(1/2 pi i) times the integral of e^(a y)/y^n."""
    return a ** (n - 1) / math.factorial(n - 1) if a > 0 else 0.0


def time_of_a_hole():
    """(f) The time between the outermost relation and the center, or 2.56 M. Units G = c = 1, M = 1."""
    tau = lambda x, S: 4 * (math.log(2 * S / x) - 1)
    part = lambda x, S: (x / S) / (1 + math.sqrt(1 - x / S))           # 1 - r/2M at the sphere with x relations to the edge, inside
    out = lambda x, S: (x / S) / (1 + math.sqrt(1 + x / S))            # r/2M - 1 outside
    far = brentq(lambda r: r + 2 * math.log(r / 2 - 1), 2.1, 4)
    miss = 0.0
    for S in (1e6, 1e20, 1.05e77):
        for x in (1.0, 5.0):
            r_in, r_out = 2 * (1 - part(x, S)), 2 * (1 + out(x, S))
            miss = max(miss, abs(-2 * (r_in + 2 * math.log(part(x, S))) - tau(x, S)), abs(-2 * (r_out + 2 * math.log(out(x, S))) - tau(x, S)))
    check('(f) from x relations inside the edge to the center, and from x outside it to %.3f M, light takes the same time 4M (ln(2S/x) - 1)' % far, miss, 3e-5)
    f = lambda r: 1 - 2 / r
    S = 1e6                                                            # the same by integration along the ray
    a = quad(lambda y: 2 * math.exp(y) / abs(f(2 - math.exp(y))), math.log(2 * part(1, S)), math.log(2), limit=400)[0]
    b = quad(lambda y: 2 * math.exp(y) / f(2 + math.exp(y)), math.log(2 * out(1, S)), math.log(far - 2), limit=400)[0]
    check('(f) the same by integration along the ray', abs(a - tau(1, S)) + abs(b - tau(1, S)), 1e-4)
    rng, S, most = np.random.default_rng(8), 1e8, 0.0
    for x, r2 in zip(np.exp(rng.uniform(0, math.log(1e4), 200000)), 2 * rng.random(200000)):
        r1 = 2 * (1 - part(x, S))
        if r2 < r1:
            most = max(most, 2 * (r2 + 2 * math.log(1 - r2 / 2) - r1 - 2 * math.log(part(x, S))) - tau(x, S))
    check('(f) two places inside are out of reach beyond this time, whatever the sphere of the later one (200000 pairs)', most, 1e-3)
    S = 1e9                                                            # a hole of the age a: the outermost relations with no room behind an event at the center
    miss = max(abs(brentq(lambda y: tau(math.exp(y), S) - a, -20, math.log(S)) - math.log(2 * S * math.exp(-1 - a / 4))) for a in (20.0, 40.0, 70.0))
    check('a hole of the age a has no room there for the outermost 2S e^(-1-a/4M) relations: %.0f of 10^9 at the age 40 M' % (2 * S * math.exp(-11)), miss, 1e-9)
    depth = lambda M: quad(lambda y: 2 * math.sqrt(2 * M + y * y), 0, math.sqrt(2 * M * (math.sqrt(1 + 1 / (4 * math.pi * M * M)) - 1)))[0]
    check('one relation lies %.3f Planck lengths outside the edge, for every mass' % math.sqrt(2 / math.pi), max(abs(depth(M) - math.sqrt(2 / math.pi)) for M in (10.0, 100.0, 1000.0)), 1e-3)
    M, Q = 1.0, .8                                                     # with charge: the factor e in the number of relations costs hbar/2 pi T
    d = math.sqrt(M * M - Q * Q)
    rp, rm = M + d, M - d
    step = quad(lambda y: 2 * math.exp(y) * (rp + math.exp(y)) ** 2 / (math.exp(y) * (rp - rm + math.exp(y))), math.log(1e-9), math.log(math.e * 1e-9))[0]
    check('the number of relations between light and the edge grows by e in the time hbar/2 pi T, with charge as well', abs(step * d / rp ** 2 - 1), 1e-6)
    sun = 4 * 4.925490947e-6 * (math.log(2 * 1.05e77) - 1) * 1e3
    check('for one solar mass, S = 1.05e77, the time is %.1f ms' % sun, abs(sun - 3.5), .05)


def just_fallen_in():
    """What has just fallen in does not count for light that has left before, and the time after which it can begins to scatter."""
    rng = np.random.default_rng(20261231)
    K, W, m = 512, 8, 4                                                # states of the early light, of the old hole, and of a body that falls in, itself in a known state
    psi = rng.normal(size=(K, W)) + 1j * rng.normal(size=(K, W))
    psi /= np.linalg.norm(psi)
    purity = lambda a: float((np.linalg.svd(a, compute_uv=False) ** 4).sum())
    inner = np.linalg.qr(rng.normal(size=(W * m, W * m)) + 1j * rng.normal(size=(W * m, W * m)))[0]
    later = np.kron(psi, np.eye(1, m)) @ inner.T                       # whatever the hole then does within itself
    total = lambda k, w: (k + w) / (k * w + 1)                         # the sum over edges
    check('the light that is out keeps its purity when a body falls into an old hole, whatever the hole then does within itself', abs(purity(later) - purity(psi)), 1e-12)
    check('and this is the sum over edges with the states that the hole had before. With those that it has now the sum would be %.2f of it' % (total(K, W * m) / total(K, W)), abs(purity(psi) / total(K, W) - 1), .1)
    x = rng.exponential(size=1000000)                                  # independent relations: the outermost one lies x relations from the edge with the chance e^-x dx
    late = -4 * np.log(x)                                              # tau(x) - tau(1), M = 1
    g = np.euler_gamma
    check('the time up to the outermost relation is %.1f M longer than tau(1) on average and scatters by %.1f M' % (4 * g, 4 * math.pi / math.sqrt(6)), max(abs(late.mean() - 4 * g), abs(late.std() - 4 * math.pi / math.sqrt(6))), .03)


CASES = ((.5, 1.5), (.5, 3.0), (.6, 1.5), (.6, 3.0), (.7, 1.5), (.7, 3.0), (.8, 3.0), (.85, 3.0))


def by_bessel(al, mu, ups, scale):
    """The same closed form expanded in mu: only the terms with n (1 - al) < 1 are there, and each is a Bessel function (from the review of December 26, 2026).
    Gives the distance of the lowest mass from the least value of the law, and for each mass the relative difference and that in units of the inner term."""
    a = [TP * (1 - n * (1 - al)) for n in range(12) if n * (1 - al) < 1 - 1e-12]
    F = lambda u, down: sum(-binom(.5, n) * mu ** n * math.sqrt(math.pi) / gamma(n - .5) * (z / (2 * np.sqrt(u))) ** (n - down) * iv(abs(n - down), z * np.sqrt(u)) for n, z in enumerate(a))
    ka = TP * (1 - al)
    law = lambda y: y * y + mu * math.exp(-ka * y)
    y0 = brentq(lambda y: 2 * y - ka * mu * math.exp(-ka * y), 1e-12, 60)
    low = law(y0)
    E0 = brentq(lambda e: F(e, 1), max(low - .05, 1e-6), low + .08, xtol=1e-15)
    x, w = np.polynomial.legendre.leggauss(200)
    out = []
    for up in ups:
        E = low + up * scale
        s = math.sqrt(E - E0) * (x + 1) / 2
        exact = (w * F(E - s * s, 0)).sum() * math.sqrt(E - E0)
        inner, outer = (math.exp(TP * brentq(lambda y: law(y) - E, *q)) / (2 * TP) for q in ((y0 - 5, y0), (y0, y0 + 8)))
        out.append((exact / (outer - inner) - 1, (exact - (outer - inner)) / inner))
    return E0 - low, out


def two_dimensions():
    """Closed form of Turiaci, Usatyuk and Weng (2021) for the law M(y) = y^2 + mu e^(-ka y), A/4 hbar = 2 pi y, against the integral over all areas with M(y) <= M.
    The leading terms at large y are taken out and done by hand. The difference is given as a part of the inner term e^(A-/4 hbar) alone."""
    rows = []
    for al, y0t in CASES:
        ka = TP * (1 - al)
        mu = 2 * y0t * math.exp(ka * y0t) / ka
        law = lambda y: y * y + mu * np.exp(-ka * y)
        y0 = brentq(lambda y: 2 * y - ka * mu * np.exp(-ka * y), 1e-12, 60)
        low, c = law(y0), y0 + .55

        def miss(d):                                                 # the condition that fixes the lowest mass low + d
            E0 = low + d

            def f(y):
                z = mu * np.exp(-ka * y) - E0
                return y - y * np.sqrt(1 + z / y ** 2) + z / (2 * y) - z ** 2 / (8 * y ** 3) + z ** 3 / (16 * y ** 5)
            lead = sum(co * math.comb(p, j) * mu ** j * (-E0) ** (p - j) * pole(TP - j * ka, n) for p, (co, n) in enumerate(((-.5, 1), (1 / 8, 3), (-1 / 16, 5)), 1) for j in range(p + 1))
            return line(f, c) + lead
        d = brentq(miss, -.15, .15, xtol=1e-13)
        for up in (.25, 1.0):
            E = low + up * .5 * (1 + ka * y0)
            ym, yp = brentq(lambda y: law(y) - E, y0 - 3, y0), brentq(lambda y: law(y) - E, y0, y0 + 5)
            s, E0 = math.sqrt(E - low - d), low + d

            def g(y):
                z = mu * np.exp(-ka * y) - E0
                return np.arctanh(s / (y * np.sqrt(1 + z / y ** 2))) - (s / y - s * z / (2 * y ** 3) + s ** 3 / (3 * y ** 3))
            exact = line(g, max(c, yp + .35)) + s * pole(TP, 1) + (s ** 3 / 3 + s * E0 / 2) * pole(TP, 3) - s * mu / 2 * pole(TP - ka, 3)
            inner = math.exp(TP * ym) / (2 * TP)
            rows.append((1 / (1 - al), abs((exact - (math.exp(TP * yp) / (2 * TP) - inner)) / inner), math.exp(TP * (ym - yp))))
    rows = np.array(rows)
    assert np.isfinite(rows).all()
    again = [q for al, y0t in CASES for q in by_bessel(al, 2 * y0t * math.exp(TP * (1 - al) * y0t) / (TP * (1 - al)), (.25, 1.0), .5 * (1 + TP * (1 - al) * y0t))[1]]
    check('two dimensions: the closed form done in a second way, as a finite sum of Bessel functions', max(abs(rows[:, 1] - np.abs(np.array(again)[:, 1]))), 2e-5)
    start, steep = by_bessel(.3, .3, (.01, .2), 1.0)
    check('two dimensions: if the law changes by the factor e over 1.4 relations the exact number starts %.4f above the lowest mass and is %.0f percent low just after it' % (start, -100 * steep[0][0]), abs(start - .0045) + abs(steep[0][0] + .246), 1e-3)
    print('     relations over which the law changes by the factor e, and the largest difference as a part of the inner term:', ', '.join('%.1f: %.1e' % (n, rows[rows[:, 0] == n, 1].max()) for n in np.unique(rows[:, 0])))
    check('two dimensions: with a smooth law the closed form is the integral over all areas alike, down to the inner term', rows[rows[:, 0] > 6, 1].max(), 5e-5)
    check('two dimensions: and the difference falls at each step to a smoother law', max(np.diff([rows[rows[:, 0] == n, 1].max() for n in np.unique(rows[:, 0])])), 0)
    return rows


def figure(name, rows, plt):
    INK, BLUE, RED, GREY = '#222222', '#0072B2', '#C04F15', '#8A8A8A'
    W, H_ = 7.4, 2.75
    fig = plt.figure(figsize=(W, H_))
    a, b = fig.add_axes([.0, .02, .535, .84]), fig.add_axes([.7, .2, .29, .64])
    a.set_xlim(-.9, 10.2); a.set_ylim(-2.35, 2.2); a.axis('off')
    a.axvspan(4.6, 8.6, ymin=.33, ymax=.70, color='#E9EEF3', lw=0)
    a.plot([0, 8.6], [0, 0], color=INK, lw=1.2); a.plot([8.6, 10.1], [0, 0], color=INK, lw=1.2, ls=(0, (2, 2)))
    for x, t in ((4.6, 'inner\nhorizon'), (8.6, 'outer\nhorizon')):
        a.plot([x, x], [-.85, .85], color=INK, lw=1.4); a.text(x, 1.0, t, ha='center', va='bottom', color=INK)
    a.plot([.5, 1.3, 1.9, 3.1, 3.7, 5.2, 5.6], [0] * 7, 'o', color=GREY, ms=5); a.plot([7.1], [0], 'o', color=RED, ms=8)
    a.annotate('', xy=(7.35, .42), xytext=(10.0, .42), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.2, shrinkA=0, shrinkB=0))
    a.annotate('', xy=(7.35, -.42), xytext=(10.0, -.42), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.2, shrinkA=0, shrinkB=0))
    a.text(8.75, -.62, 'the two\nsides', ha='left', va='top', color=BLUE)
    a.annotate('they meet at the first\nrelation, at the area $A$', xy=(7.1, -.2), xytext=(5.9, -1.72), ha='center', va='center', color=RED, arrowprops=dict(arrowstyle='-', color=RED, lw=.8, shrinkA=1, shrinkB=2))
    a.text(1.75, -.98, 'behind it any number:\n$e^{A/4\\hbar}$ ways', ha='center', va='center', color='#5A5A5A')
    n, d = rows[:, 0], rows[:, 1]
    b.semilogy(n, d, 'o', color=RED, ms=5, mew=0)
    b.set_xlim(1.4, 7.3); b.set_ylim(3e-6, 1.6); b.set_yticks([1e-5, 1e-3, 1e-1]); b.set_yticklabels(['0.00001', '0.001', '0.1']); b.set_xticks([2, 3, 4, 5, 6, 7])
    b.minorticks_off()
    b.set_xlabel('relations over which the law\nof gravity changes by a factor $e$'); b.set_ylabel('error, in units of\nthe inner term')
    b.spines[['top', 'right']].set_visible(False)
    for x, l, t in ((.01, 'a', 'where the two sides meet'), (.565, 'b', 'test: gravity in two dimensions')):
        fig.text(x, .93, l, fontweight='bold', fontsize=11.5, color=INK); fig.text(x + .028, .93, t, fontsize=plt.rcParams['axes.titlesize'], color=INK)
    fig.savefig(name, dpi=400, bbox_inches='tight')
    return fig


if __name__ == '__main__':
    relations()
    held_inside()
    time_of_a_hole()
    just_fallen_in()
    data = two_dimensions()
    if len(sys.argv) > 1:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        figure(sys.argv[1], data, plt)
    print('%d of %d checks hold' % (sum(OK), len(OK)))
