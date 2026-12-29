#!/usr/bin/env python3
"""The anatomy read at a strength, and the mark it is read against.

The reading at technostrength x is rho_hat(x) = -d log H_int / dx, the hazard-weighted mean of the modes'
effective anatomies.  Three computations:

 1. A bare sum of modes, H_int = sum_i G_i exp(-rho_i x).  d rho_hat/dx = -Var_w(rho) (checked on random sums);
    two modes rho_1 > 0 > rho_2 cross zero at x* = log(rho_1 c_1 / (|rho_2| c_2)) / (rho_1 + |rho_2|), and the
    base-point reading must exceed Z(x) = rho_1 |rho_2| (1 - e^{-Dx}) / (|rho_2| + rho_1 e^{-Dx}) to read
    favorable at x;  a Gaussian spread of mean m and variance v reads m - v x.
 2. The lane tree of lane_tree_coupling.py with rho_B1 = -0.3, across initial contents of B1: the reading at the
    base point, the crossing strength, H_int there, and the limit of the reading.
 3. The dynamic separatrix of B1 (bisection), against the frozen one of the paper's separatrix equation.
"""
import math, random

# ---------------------------------------------------------------- 1. bare sums
def bare():
    r1, r2 = 0.3, -0.2; D = r1 + abs(r2)
    def rd(x, c1, c2):
        a, b = c1 * math.exp(-r1 * x), c2 * math.exp(-r2 * x); return (r1 * a + r2 * b) / (a + b)
    print("two modes, rho = (+0.3, -0.2)")
    for ratio in (1e-3, 1e-6):
        xs = math.log(r1 / (abs(r2) * ratio)) / D
        print(f"  adverse/favorable content {ratio:.0e}: reading(0) = {rd(0, 1, ratio):+.4f}, x* = {xs:.2f}, "
              f"reading(20) = {rd(20, 1, ratio):+.3f}, reading(40) = {rd(40, 1, ratio):+.3f}")
    Z = lambda x: r1 * abs(r2) * (1 - math.exp(-D * x)) / (abs(r2) + r1 * math.exp(-D * x))
    print("  mark Z(x):", ", ".join(f"Z({x}) = {Z(x):.3f}" for x in (1, 2, 5, 10, 20)))
    random.seed(1); worst = 0.0
    for _ in range(2000):
        n = random.randint(2, 6); rho = [random.uniform(-1, 1) for _ in range(n)]
        G = [math.exp(random.uniform(-8, 2)) for _ in range(n)]; x = random.uniform(0, 10); h = 1e-5
        def mom(x):
            w = [g * math.exp(-r * x) for g, r in zip(G, rho)]; H = sum(w)
            return sum(wi * r for wi, r in zip(w, rho)) / H, sum(wi * r * r for wi, r in zip(w, rho)) / H
        m, m2 = mom(x); worst = max(worst, abs((mom(x + h)[0] - mom(x - h)[0]) / (2 * h) + m2 - m * m))
    print(f"  variance identity, 2000 random sums: max |d rho_hat/dx + Var| = {worst:.1e}")
    mb, v = 0.3, 0.02; grid = [mb + (i - 4000) * 0.0005 for i in range(8001)]
    wt = [math.exp(-(g - mb) ** 2 / (2 * v)) for g in grid]
    for x in (5, 15, 20):
        a = [w * math.exp(-g * x) for w, g in zip(wt, grid)]; H = sum(a)
        print(f"  Gaussian spread (mean 0.3, variance 0.02): reading({x}) = {sum(ai * g for ai, g in zip(a, grid)) / H:+.4f}"
              f" against mean - v x = {mb - v * x:+.4f}")

# ---------------------------------------------------------------- 2, 3. the tree
tree = {"root": ["A", "B"], "A": ["A1", "A2"], "B": ["B1"]}
parent = {u: v for v, us in tree.items() for u in us}
nodes = ["root", "A", "B", "A1", "A2", "B1"]
dtau = 10.0
rho = {"root": 0.3, "A": 0.2, "B": 0.05, "A1": 1.0, "A2": 0.1, "B1": -0.3}

def postorder(v):
    for u in tree.get(v, []):
        yield from postorder(u)
    yield v

def pools(c):
    P, r = {}, {}
    for v in postorder("root"):
        P[v] = c[v] + sum((1 - r[u]) * P[u] for u in tree.get(v, []))
        r[v] = 1.0 if v == "root" else 1 - math.exp(-dtau * P[v])
    return P, r

def rho_eff(v, r):
    w, acc, cur = 1.0, 0.0, v
    while True:
        acc += w * (r[cur] if cur != "root" else 1.0) * rho[cur]
        if cur == "root": return acc
        w *= (1 - r[cur]); cur = parent[cur]

def history(cB1, T=400.0, dt=0.001):
    """Reading at the base point; crossing strength and H_int there (None if the reading stays positive);
    the reading at the end of the run."""
    c = {"root": 0.01, "A": 0.02, "B": 0.01, "A1": 0.5, "A2": 0.05, "B1": cB1}
    prev = first = None; cross = Hc = None
    for i in range(int(round(T / dt)) + 1):
        _, r = pools(c); re = {v: rho_eff(v, r) for v in nodes}
        H = sum(c.values()); rd = sum(c[v] * re[v] for v in nodes) / H
        if first is None: first = (rd, H)
        if cross is None and prev is not None and prev > 0 >= rd: cross, Hc = i * dt, H
        prev = rd
        if cross is not None and i * dt > cross + 60: break
        c = {v: c[v] * math.exp(-re[v] * dt) for v in c}
    return first[0], first[1], cross, Hc, rd

def tree_table():
    print("\nlane tree, rho_B1 = -0.3:  c_B1(0)   reading(0)   H_int(0)   x*      H_int(x*)   limit of reading")
    for cB in (0.4, 0.2, 0.1, 0.07, 0.06, 0.056, 0.055, 0.02):
        r0, H0, xs, Hc, lim = history(cB)
        tail = f"{xs:6.2f}   {Hc:.3f}" if xs is not None else "  none   -    "
        print(f"                           {cB:6.3f}    {r0:+.3f}       {H0:.3f}     {tail}      {lim:+.3f}")
    lo, hi = 0.02, 0.2
    for _ in range(36):
        mid = (lo + hi) / 2
        if history(mid, T=600.0, dt=0.01)[2] is None: lo = mid
        else: hi = mid
    c = {"root": 0.01, "A": 0.02, "B": 0.01, "A1": 0.5, "A2": 0.05, "B1": 0.054}
    for _ in range(50):                                     # frozen separatrix, self-consistent in c_B1
        _, r = pools(c); reB = rho_eff("B", r); rs = reB / (reB - rho["B1"]); c["B1"] = -math.log(1 - rs) / dtau
    print(f"dynamic separatrix of B1: {hi:.4f};  frozen (everything else at its base-point value): {c['B1']:.4f}")

if __name__ == "__main__":
    bare(); tree_table()
