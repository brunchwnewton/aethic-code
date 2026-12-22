"""required_exception.py: the gap beside a required exception (long Golden Reasoning paper, task-objects,
"The gap beside a required exception"). Sites (people of a window, landmasses, lineages, planets) have scores that are
independent draws from one continuous law. A score is read in nats, Lambda(s) = -ln P(S >= s), which makes it a unit
exponential whatever the law. N sites, a threshold s*, alpha = N P(S >= s*) the expected number reaching it, F = -ln alpha
the size of the fluke, and D = Lambda(first) - Lambda(second) the gap. The requirement is that some site reach s*.
Every input is declared where it is used. Run: python3 required_exception.py   (a few seconds; standard library only)
"""
import math, random

G = 0.5772156649015329                                   # Euler's constant

def E1(x):                                               # exponential integral, by its series (x below about 5 here)
    s, term = 0.0, 1.0
    for k in range(1, 80):
        term *= -x / k
        s -= term / k
    return -G - math.log(x) + s

def one(a):       return a / math.expm1(a)               # P(exactly one | at least one), many sites
def tail(d, a):   return math.exp(-d) * -math.expm1(-a * math.exp(d)) / -math.expm1(-a)    # P(D > d | required)
def mean(a):      return 1 + a * E1(a) / -math.expm1(-a)                                    # E(D | required)
def ratio(d, a):                                         # likelihood ratio of a gap d, required against not required
    u = a * math.exp(d)
    return (1 - (1 + u) * math.exp(-u)) / -math.expm1(-a)
def quantile(q, a):                                      # d with P(D <= d | required) = q
    lo, hi = 0.0, 60.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if tail(m, a) > 1 - q else (lo, m)
    return lo

def simulate(N, a, n, rng):                              # the two highest of N unit exponentials, given the highest >= ln(N/a)
    p0 = math.exp(N * math.log1p(-a / N)); out = []
    for _ in range(n):
        u = p0 + (1 - p0) * rng.random()
        first = -math.log(-math.expm1(math.log(u) / N))
        w = math.log(rng.random()) / (N - 1) + math.log1p(-math.exp(-first))
        out.append(first + math.log(-math.expm1(w)))
    return out

def sd(nats):                                            # the same score as standard deviations of a normal trait
    lo, hi = 0.0, 40.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if -math.log(0.5 * math.erfc(m / math.sqrt(2))) < nats else (lo, m)
    return lo

if __name__ == "__main__":
    rng = random.Random(1441)
    print("1. The gap with a requirement, against none (none: P(D > d) = e^-d, mean 1, for every law and every N)")
    print("   alpha      F    P(one)  mean D   simulated   5%-95% of D      P(D > 3.0)   ratio at mean")
    for a in (0.5, 0.16, 0.05, 0.016, 0.00176):
        s = simulate(10**6, a, 100000, rng)
        print("   %-8g %5.2f   %.4f   %5.2f     %5.2f     %5.2f - %5.2f      %.3f        %6.1f"
              % (a, -math.log(a), one(a), mean(a), sum(s) / len(s), quantile(.05, a), quantile(.95, a), tail(math.log(20), a), ratio(mean(a), a)))
    s = simulate(10**6, 0.05, 200000, rng)
    print("   closed tail against simulation at alpha = 0.05:", ", ".join("P(D>%g) %.4f / %.4f" % (d, tail(d, .05), sum(x > d for x in s) / len(s)) for d in (1, 3, 5)))
    u, best = max(((1 - (1 + x) * math.exp(-x)) / x, x) for x in (i / 10000 for i in range(1, 100000)))
    print("   the most a gap of d nats can favor a requirement (alpha small): %.4f e^d, at alpha = %.3f e^-d" % (u, best))

    print("\n2. Newton's window (inputs of newton_timing.py: 2.2e7 births a year, 20 years, 2 percent eligible, 5e9 eligible since)")
    N, post = 0.02 * 2.2e7 * 20, 5.0e9; a = N / post
    first, second = math.log(N / a) + 1, math.log(N) + G
    print("   N = %.2g, alpha = %.5f, F = %.2f nats, threshold ln(N/alpha) = %.2f nats" % (N, a, -math.log(a), math.log(N / a)))
    print("   mean gap %.2f nats (a factor %.0f in rarity); mean first %.2f, mean second %.2f nats; normal trait: %.2f and %.2f sd"
          % (mean(a), math.exp(mean(a)), first, second, sd(first), sd(second)))
    print("   whole record: if the expected count in %.0e draws is" % post, "; ".join("%g, mean gap %.1f nats" % (b, mean(b)) for b in (1, 0.1, 0.01, 0.001)))

    print("\n3. The conjunction on one landmass (lambda = 0.16) with an incentive met with probability q")
    for q in (1, 0.3, 0.1, 0.03):
        b = 0.16 * q
        print("   q = %-5g alpha = %.4f, F = %.2f nats, mean gap %.2f nats, chance that the gap passes 3.0 nats %.2f" % (q, b, -math.log(b), mean(b), tail(math.log(20), b)))
    need = -math.log(a) + math.log(0.16)
    print("   incentive as m branch points at 0.75 each: m = 8, 16, 25 give F =", ", ".join("%.1f" % (-math.log(0.16) - m * math.log(.75)) for m in (8, 16, 25)), "nats;",
          "equal to Newton's window at m = %.1f" % (need / -math.log(.75)))
    print("   m societies with the features and no onset: 95 percent upper limit on q:", ", ".join("%d: %.2f" % (m, 1 - .05 ** (1 / m)) for m in (1, 5, 10, 20)))
    print("   growth at 1, 1.5, 2 percent a year for 200 years multiplies a lead by", ", ".join("%.0f" % math.exp(200 * g) for g in (.01, .015, .02)))

    print("\n4. The budget: relative entropies on a small exact example (n sites, chance p each, target: at least one)")
    n, p = 6, 0.02; PG = 1 - (1 - p) ** n; FG = -math.log(PG)
    q1 = p / PG; kl = q1 * math.log(q1 / p) + (1 - q1) * math.log((1 - q1) / (1 - p))
    print("   n = %d, p = %g: F_G = %.4f nats, sum of the sites' departures %.4f, jointness T = %.4f" % (n, p, FG, n * kl, FG - n * kl))

    # finite number of sites: the exact law of the gap, P(D > d | required) = e^-d [1 - (1 - p e^d)_+^N] / [1 - (1-p)^N]
    print("\n5. Few sites: the exact law, its mean, and the constant c_N = 1 + ln N - H_(N-1)")
    def ftail(d, N, p): return math.exp(-d) * (1 - max(0.0, 1 - p * math.exp(d)) ** N) / (1 - (1 - p) ** N)
    def fmean(N, p, h=2e-4):
        n = int(60 / h); return h * (0.5 + sum(ftail(k * h, N, p) for k in range(1, n)))
    for N in (2, 5, 20, 1000):
        cN = 1 + math.log(N) - sum(1 / k for k in range(1, N)); p = 1e-4 / N
        best = max((1 - (1 - v) ** (N - 1) * (1 + (N - 1) * v)) / (N * v) for v in (i / 5000 for i in range(1, 5001)))
        print("   N = %-5d c_N = %.3f; mean gap less F at alpha = 1e-4: %.3f; most a gap of d nats can favor a requirement: %.3f e^d" % (N, cN, fmean(N, p) + math.log(1e-4), best))
    for lam in (0.16, 0.048, 0.016):
        N, p = 5, lam / 5
        print("   five landmasses, alpha = %-5g: F = %.2f, mean gap %.2f nats, chance that it passes 3.0 nats %.2f, P(one) %.3f, others within %.3f of ordinary"
              % (lam, -math.log(lam), fmean(N, p), ftail(math.log(20), N, p), N * p * (1 - p) ** (N - 1) / (1 - (1 - p) ** N), 1 - (1 - p) ** (N - 1)))
    r2 = random.Random(7); hits = []                    # rejection check of the exact law at N = 5
    while len(hits) < 60000:
        v = sorted((r2.expovariate(1) for _ in range(5)), reverse=True)
        if v[0] >= math.log(5 / 0.16): hits.append(v[0] - v[1])
    print("   exact law against simulation, N = 5, alpha = 0.16:", ", ".join("P(D>%g) %.4f / %.4f" % (d, ftail(d, 5, .032), sum(x > d for x in hits) / len(hits)) for d in (1, 2, 3, 4)))
    worst = min(N * p * (1 - p) ** (N - 1) / (1 - (1 - p) ** N) - (1 - N * p / 2) for N in (2, 3, 5, 10, 100, 10**4) for p in (x / N for x in (1e-3, .01, .1, .5, 1, 1.5)))
    print("   P(exactly one | at least one) - (1 - alpha/2), least over a grid: %.2e (never below zero)" % worst)
    # one observed gap: with x = D - F, P(x > z) = (1 - exp(-e^z)) e^-z, so a gap of d puts F in [d - z95, d - z05]
    def z(q):
        lo, hi = -20.0, 20.0
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if -math.expm1(-math.exp(m)) * math.exp(-m) > 1 - q else (lo, m)
        return lo
    print("   many sites, small alpha: D - F lies between %.2f and %.2f nats nine times in ten" % (z(.05), z(.95)))
    # the budget when the target does not name the site: N sites each shift by about (F - 1)/N
    N, a = 10**6, 0.00176; p = a / N; PG = -math.expm1(N * math.log1p(-p)); q1 = p / PG
    kl = q1 * math.log(q1 / p) + (1 - q1) * (math.log1p(-q1) - math.log1p(-p))
    print("   unnamed site: F_G = %.3f, N times one site's departure = %.3f" % (-math.log(PG), N * kl))
