"""two_payments.py: what it costs a copied thing (a gene, a practice, a religion) to spread, first against the gradient and
then while it is small (long Golden Reasoning paper, Route World, "One religion read with the guards applied").
In each generation every holder is replaced, independently and by one law, by a random number xi of holders with mean R.
Besides 1, the equation E x^xi = x has one more root: above 1 when R < 1, below 1 when R > 1. x^Z is a martingale.
Every input is declared where it is used. Run: python3 two_payments.py   (a few seconds; standard library only)
"""
import math, random

def g_poisson(R):    return lambda x: math.exp(R * (x - 1))
def g_negbin(R, k):  return lambda x: (1 + R * (1 - x) / k) ** (-k) if 1 + R * (1 - x) / k > 0 else float("inf")

def root(g, R):
    """the root of g(x) = x other than 1"""
    if R > 1:
        lo, hi = 0.0, 1 - 1e-9                           # g(x) - x > 0 at 0 and < 0 just below 1
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if g(m) > m else (lo, m)
        return lo
    lo, hi = 1 + 1e-9, 1.0
    while g(hi) <= hi: hi += 0.01                        # g(x) - x < 0 just above 1 and > 0 far out
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if g(m) < m else (lo, m)
    return lo

def pois(lam, rng):
    if lam > 60: return max(0, int(rng.gauss(lam, math.sqrt(lam)) + 0.5))
    L, k, p = math.exp(-lam), 0, 1.0
    while True:
        p *= rng.random()
        if p <= L: return k
        k += 1

if __name__ == "__main__":
    rng = random.Random(1442)
    print("1. Against the gradient (R < 1): chance that one holder's line ever reaches M holders, at most (x-1)/(x^M-1)")
    for R in (0.99, 0.9, 0.7):
        x = root(g_poisson(R), R)
        print("   R = %.2f: x = %.4f, so luck costs at least %.4f nats per holder to be won; M = 100: %.1f nats, M = 1000: %.0f nats"
              % (R, x, math.log(x), math.log((x ** 100 - 1) / (x - 1)), 999 * math.log(x)))
    R, M = 0.9, 20; x = root(g_poisson(R), R); hit = 0; n = 200000
    for _ in range(n):
        z = 1
        while 0 < z < M: z = pois(R * z, rng)
        hit += z >= M
    print("   check, R = 0.9, M = 20: bound %.5f, simulated %.5f" % ((x - 1) / (x ** M - 1), hit / n))
    r, q = 0.001, root(g_poisson(1.4), 1.4)
    print("   a change of probability r = 0.001 that raises the mean to 1.4 is the cheaper way beyond M = %.0f holders (R = 0.9)" % (1 + math.log(1 / (r * (1 - q))) / math.log(root(g_poisson(0.9), 0.9))))

    print("\n2. While it is small (R > 1): one line lasts with probability 1 - q, n lines with probability 1 - q^n")
    for name, g in (("even (Poisson)", g_poisson(1.4)), ("uneven (negative binomial, k = 0.1)", g_negbin(1.4, 0.1))):
        q = root(g, 1.4); n99 = math.ceil(math.log(0.01) / math.log(q))
        print("   growth 1.4 a decade, converts %-36s q = %.3f, one line lasts %.3f (%.1f nats), danger below 1 percent from %d holders, at 120 holders %.0e"
              % (name + ":", q, 1 - q, -math.log(1 - q), n99, q ** 120))
    q = root(g_poisson(1.4), 1.4); live = 0; n = 60000
    for _ in range(n):
        z = 3
        while 0 < z < 400: z = pois(1.4 * z, rng)
        live += z > 0
    print("   check, three holders: 1 - q^3 = %.4f, simulated %.4f" % (1 - q ** 3, live / n))
    for s in (0.01, 0.1): q = root(g_poisson(1 + s), 1 + s); print("   an advantage of %g: one line lasts %.3f (%.1f nats)" % (s, 1 - q, -math.log(1 - q)))

    print("\n3. Shocks that strike all holders at once: log numbers drift by mu = ln 1.4 a decade with spread s; chance of falling to one holder from n is n^(-2 mu / s^2)")
    mu = math.log(1.4)
    for s in (0.5, 1.0): print("   s = %.1f a decade: from 10 holders %.4f, from 120 %.1e, from 1000 %.1e" % (s, 10 ** (-2 * mu / s**2), 120 ** (-2 * mu / s**2), 1000 ** (-2 * mu / s**2)))

    print("\n4. Stark's curve: 1000 in the year 40, forty percent a decade")
    for y in (100, 200, 300, 350): print("   year %d: %.3g" % (y, 1000 * 1.4 ** ((y - 40) / 10)))

    print("\n5. Controls")
    print("   exclusion outliving conquest: 0 of 7 neighbors; estimate (0+1)/(7+2) = %.3f (%.1f nats); 95 percent upper limit %.2f" % (1 / 9, math.log(9), 1 - 0.05 ** (1 / 7)))
    print("   a movement outliving its founder: at 1 in 10 each, one of ten does with probability %.2f (%.1f nats)" % (1 - 0.9 ** 10, -math.log(1 - 0.9 ** 10)))
    p = (1 / 9) * (1 - 0.9 ** 10); print("   the two together: p = %.3f, confidence 1 - p = %.2f, %.1f nats" % (p, 1 - p, -math.log(p)))
    print("   exclusive and missionary together: 0 of 5 other civilizations; 95 percent upper limit on the rate %.2f" % (1 - 0.05 ** (1 / 5)))
