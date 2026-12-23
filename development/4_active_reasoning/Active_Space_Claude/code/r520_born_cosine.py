"""All possible paths and the whole phase circle: checks for Paper I, Proposition prop:roomarea, Theorem thm:quadratic and Subsection sec:extrusion.
Run: python r520_born_cosine.py      (needs numpy)"""
import numpy as np

rng = np.random.default_rng(1447)
RES = []


def ok(text, cond):
    RES.append(bool(cond)); print('  %s %s' % ('ok  ' if cond else 'FAIL', text))


def routes(n):
    return rng.uniform(0, 1, n), rng.uniform(0, 2 * np.pi, n)


def pair(a, th):
    return float(sum(a[p] * a[q] * np.cos(th[q] - th[p]) for p in range(len(a)) for q in range(len(a))))


def mean_circle(f, n=64):                                   # exact for trigonometric polynomials of degree below n
    return np.mean([f(x) for x in 2 * np.pi * np.arange(n) / n], axis=0)


def main():
    w = 0
    for _ in range(300):
        a, th = routes(rng.integers(1, 9)); v = (a * np.exp(1j * th)).sum()
        shadow = lambda x: (a * np.cos(x + th)).sum() ** 2
        w = max(w, abs(pair(a, th) - abs(v) ** 2), abs(2 * mean_circle(shadow) - abs(v) ** 2))
    ok('(1) the pair sum of cosines is r^2 and (1/pi) times the integral over the circle of the squared part along one axis (300 route sets, worst %.0e)' % w, w < 1e-12)

    w = 0
    for _ in range(50):
        a, th = routes(5); v = (a * np.exp(1j * th)).sum(); n = 200000
        z = v * np.exp(2j * np.pi * np.arange(n) / n); area = .5 * np.sum(z.real * np.roll(z.imag, -1) - np.roll(z.real, -1) * z.imag)
        w = max(w, abs(area / np.pi - pair(a, th)))
    ok('(2) the disk swept by the total response encloses pi times the pair sum (worst %.0e)' % w, w < 1e-7)

    w, bad, good = 0, 1e9, 0
    for _ in range(300):
        A = rng.normal(size=(2, 2)); Q = A @ A.T                                  # a non-negative quadratic readout on the plane
        W = lambda v: np.array([v.real, v.imag]) @ Q @ np.array([v.real, v.imag])
        a, th = routes(4); v = (a * np.exp(1j * th)).sum()
        w = max(w, abs(mean_circle(lambda x: W(v * np.exp(1j * x))) - np.trace(Q) / 2 * pair(a, th)))
        ph = 2 * np.pi * np.arange(64) / 64; spread = np.ptp([W(np.exp(1j * x)) for x in ph]) / np.trace(Q)
        d = rng.uniform(.3, 2.8); ports = lambda x: (W(np.exp(1j * x) * (1 + np.exp(1j * d)) / 2) + W(np.exp(1j * x) * (1 - np.exp(1j * d)) / 2) - W(np.exp(1j * x))) / np.trace(Q)
        bad = min(bad, max(abs(ports(x)) for x in ph) / max(spread, 1e-12) if spread > 1e-3 else 1e9)
        good = max(good, abs(mean_circle(ports)))
    ok('(3) averaged over the circle every such readout is a multiple of the pair sum (worst %.0e)' % w, w < 1e-10)
    ok('(4) a readout that is not constant on the circle does not add up over two balanced ports at every phase (least defect %.2f of its variation); averaged over the circle it does (worst %.0e)' % (bad, good), bad > .05 and good < 1e-10)

    w = 0
    for m in range(5):
        for n in range(5):
            v = complex(*rng.normal(size=2)); avg = mean_circle(lambda x: (v * np.exp(1j * x)) ** m * np.conj(v * np.exp(1j * x)) ** n)
            w = max(w, abs(avg - (abs(v) ** (2 * m) if m == n else 0)))
    ok('(5) the products of contributions that survive the common phase have as many conjugates as contributions: one alone averages to zero, a pair is the first that stays (worst %.0e)' % w, w < 1e-10)

    w = 0
    for _ in range(200):
        z = rng.normal(size=2) + 1j * rng.normal(size=2); z /= np.linalg.norm(z); t1, t2 = rng.uniform(0, 6.28, 2)
        w = max(w, abs(((np.exp(1j * t1) * z).conj() @ (np.exp(1j * t2) * z)).real - np.cos(t2 - t1)))
        a, th = routes(6); i = rng.permutation(6); split = np.r_[a[0] * .3, a[0] * .7, a[1:]]; ths = np.r_[th[0], th[0], th[1:]]
        w = max(w, abs(pair(a, th) - pair(a[i], th[i])), abs(pair(split, ths) - pair(a, th)))
    n = 24; even = pair(np.full(n, 1 / n), 2 * np.pi * np.arange(n) / n); one = pair(np.full(n, 1 / n), np.zeros(n))
    ok('(6) the kernel is the real overlap of two lifts on one phase circle; only the distribution of the routes along the circle counts; spread evenly the weight is %.0e, gathered at one point %.0f (worst %.0e)' % (abs(even), one, w), w < 1e-12 and abs(even) < 1e-12 and abs(one - 1) < 1e-12)

    w = 0
    for _ in range(100):
        B = rng.normal(size=(6, 6)); Q = B @ B.T; I = np.block([[np.zeros((3, 3)), -np.eye(3)], [np.eye(3), np.zeros((3, 3))]])
        R = lambda x: np.cos(x) * np.eye(6) + np.sin(x) * I
        Qb = mean_circle(lambda x: R(x).T @ Q @ R(x)); u = rng.normal(size=6); a, th = routes(5)
        v = sum(a[p] * R(th[p]) @ u for p in range(5))
        w = max(w, np.abs(R(1.1).T @ Qb @ R(1.1) - Qb).max(), abs(u @ Qb @ I @ u), abs(v @ Qb @ v - (u @ Qb @ u) * pair(a, th)) / (u @ Qb @ u))
    ok('(7) in any space with a quarter turn, a quadratic readout constant on the circles gives W(u) times the pair sum on the plane of u (worst %.0e)' % w, w < 1e-10)
    print('%d of %d hold' % (sum(RES), len(RES)))
    return all(RES)


if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
