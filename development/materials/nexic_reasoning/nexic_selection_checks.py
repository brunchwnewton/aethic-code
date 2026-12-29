# nexic_selection_checks.py (R1391, Fable 5.2; randomized example and product of ceilings added in R1394): checks for
# "Testing an Abundance Hypothesis from One Selected Record".
# Baseline law mu on a finite set of records; selection kernel w with values in [0,1]; abundance h = sum w mu; selected law
# Q = w mu / h. Null: h >= eps. Run: python3 nexic_selection_checks.py   (numpy and scipy; about a minute)
from fractions import Fraction as F
from itertools import product
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(1391)

def worst_size_formula(phi, mu, eps):
    """(1/eps) * integral over the eps-mass on which phi is largest (the upper-tail average of phi under mu)."""
    order = np.argsort(-phi); left, tot = eps, 0.0
    for i in order:
        take = min(left, mu[i]); tot += take * phi[i]; left -= take
        if left <= 0: break
    return tot / eps

def worst_size_lp(phi, mu, eps):
    """sup over kernels of abundance at least eps of E_Q[phi], as a linear program in v = w/h and t = 1/h."""
    n = len(mu)
    c = np.concatenate([-(phi * mu), [0.0]])                       # maximize sum phi v mu
    A_eq = [np.concatenate([mu, [0.0]])]; b_eq = [1.0]             # sum v mu = 1
    A_ub = np.hstack([np.eye(n), -np.ones((n, 1))]); b_ub = np.zeros(n)   # v_i <= t
    bounds = [(0, None)] * n + [(1.0, 1.0 / eps)]                  # 1 <= t <= 1/eps
    r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')
    assert r.status == 0
    return -r.fun

print("1. THE WORST-CASE SIZE OF A TEST (formula against a linear program)")
worst = 0.0
for trial in range(2000):
    n = int(rng.integers(2, 9)); mu = rng.dirichlet(np.ones(n)); eps = float(rng.uniform(0.02, 0.9))
    phi = rng.uniform(0, 1, n) if trial % 2 else (rng.uniform(0, 1, n) < 0.4).astype(float)
    a, b = worst_size_formula(phi, mu, eps), worst_size_lp(phi, mu, eps)
    worst = max(worst, abs(a - b))
print("   2000 random cases (half with randomized tests): largest |formula - LP| = %.2e" % worst)
# added in R1394: a randomized test with power where every deterministic test of the level is empty
mu10 = np.full(10, 0.1); eps10, delta10 = 0.5, 0.1
assert mu10.min() > delta10 * eps10                                  # no nonempty region has level delta
phi10 = np.zeros(10); phi10[0] = 0.5
s_f, s_lp = worst_size_formula(phi10, mu10, eps10), worst_size_lp(phi10, mu10, eps10)
assert abs(s_f - 0.1) < 1e-12 and abs(s_lp - 0.1) < 1e-7
w_alt = np.zeros(10); w_alt[0] = 1.0                                 # selects that atom alone; abundance 0.1 < eps
power = float((phi10 * w_alt * mu10).sum() / (w_alt * mu10).sum())
const = np.full(10, delta10)
assert abs(power - 0.5) < 1e-12 and abs(worst_size_formula(const, mu10, eps10) - delta10) < 1e-12
print("   ten atoms of mass 0.1, eps 0.5, delta 0.1: every deterministic region of the level is empty; rejecting with probability 1/2 on one atom")
print("   has size %.4f (formula) and %.4f (linear program) and rejects with probability %.2f under the kernel that selects that atom" % (s_f, s_lp, power))
print("   the constant test delta has size %.2f and rejects with probability %.2f under every kernel" % (worst_size_formula(const, mu10, eps10), delta10))
prod = F(1)
for i in range(2, 2001): prod *= 1 - F(1, i * i)
assert prod == F(2001, 4000)
print("   product of ceilings 1 - i^-2 for i = 2..m equals (m+1)/(2m): at m = 2000 it is", float(prod), "; it tends to 1/2, not to 0")
assert worst < 1e-7

print("2. THE EIGHT-CELL EXAMPLE (exact)")
# three binary attributes; cells indexed by the number of rare sides; masses as in the text
mass = {3: F(8, 1000), 2: F(8, 10000), 1: F(1904, 10000), 0: F(4184, 10000)}
count = {3: 1, 2: 3, 1: 3, 0: 1}
assert sum(mass[k] * count[k] for k in mass) == 1
rare_prior = mass[3] + 2 * mass[2] + mass[1]                     # one attribute's rare side
assert rare_prior == F(2, 10)
eps, delta = F(9, 100), F(1, 10)
w = {3: F(1), 2: F(1), 1: F(796, 9896), 0: F(796, 9896)}
h = sum(w[k] * mass[k] * count[k] for k in mass); assert h == eps
conj = mass[3] / h; cell = count[2] * mass[2] / h
assert mass[3] <= delta * eps and mass[2] <= delta * eps / 8 and mass[3] > delta * eps / 8 and mass[1] > delta * eps / 8
print("   abundance", h, " conjunction rule errs with probability", conj, " realized-cell rule", cell, " switching", conj + cell, "=", float(conj + cell))
assert conj == F(80, 900) and cell == F(24, 900) and conj + cell == F(104, 900)
print("   mass of the combined region", mass[3] + 3 * mass[2], "against the budget", delta * eps)
# the ranked test on the same table
def ranked_p(k):
    below = sum(mass[j] * count[j] for j in mass if mass[j] <= mass[k])
    return min(F(1), below / eps)
print("   ranked p-values: two rare sides", float(ranked_p(2)), " all rare", float(ranked_p(3)), " one rare", float(ranked_p(1)))
assert ranked_p(2) == F(24, 900) and ranked_p(3) == F(104, 900)
rho = F(2, 100); budget = eps * (delta - rho)
print("   with total variation 0.02 the budget is", float(budget), "; certifies 0.0024:", F(24, 10000) <= budget, "; certifies 0.008:", F(8, 1000) <= budget)
sim = rng.choice(4, size=2_000_000, p=[float(w[k] * mass[k] * count[k] / h) for k in (3, 2, 1, 0)])
print("   Monte Carlo, 2,000,000 draws from the selected law: switching rule rejects in %.4f of draws" % np.mean(sim <= 1))

print("3. A SYNTHETIC STUDY: eight attributes, assumed independent with rare-side mass 0.2")
m, p, eps, delta = 8, 0.2, 1e-4, 0.05
cells = np.array(list(product((0, 1), repeat=m))); k = cells.sum(axis=1)       # 1 = rare side
def indep(q): return np.prod(np.where(cells == 1, q, 1 - q), axis=1)
mu_assumed = indep(p)
allrare = (k == m)
print("   assumed mass of the all-rare cell %.3e; budget delta*eps = %.1e; the conjunction rule is declared at level %.3f" % (mu_assumed[allrare][0], delta * eps, mu_assumed[allrare][0] / eps))
def size(mu_true, region): return min(1.0, mu_true[region].sum() / eps)
print("   (a) baseline as assumed: worst-case size %.4f" % size(mu_assumed, allrare))
# random kernels of abundance eps: how often is the bound approached?
sizes = []
for _ in range(20000):
    beta = rng.uniform(-2, 6); raw = np.exp(beta * k + rng.normal(0, 1, len(k)))
    # scale to abundance eps (cap at one, rescaling the uncapped part)
    wk = raw / raw.max()
    for _ in range(60):
        hcur = (wk * mu_assumed).sum()
        if abs(hcur - eps) < 1e-15: break
        wk = np.minimum(1.0, wk * eps / hcur)
    hcur = (wk * mu_assumed).sum()
    if abs(hcur - eps) / eps < 1e-9: sizes.append(float(wk[allrare][0] * mu_assumed[allrare][0] / hcur))
sizes = np.array(sizes)
print("       over %d random kernels of abundance eps: median error %.2e, 99th percentile %.4f, largest %.4f (bound %.4f)" % (len(sizes), np.median(sizes), np.percentile(sizes, 99), sizes.max(), size(mu_assumed, allrare)))
for q in (0.22, 0.25, 0.30):
    print("   (b) every rare side has true mass %.2f: true mass of the region %.3e, worst-case size %.4f (declared %.4f), ratio %.2f" % (q, indep(q)[allrare][0], size(indep(q), allrare), size(mu_assumed, allrare), (q / p) ** m))
for r in (0.0, 1e-4, 1e-3, 1e-2):
    mu_dep = (1 - r) * mu_assumed.copy(); mu_dep[allrare] += r * p; mu_dep[k == 0] += r * (1 - p)
    marg = (mu_dep[:, None] * cells).sum(axis=0)
    print("   (c) common factor with weight %.0e (marginals %.3f): true mass of the region %.3e, worst-case size %.4f" % (r, marg[0], mu_dep[allrare][0], size(mu_dep, allrare)))
# the realized-cell rule on the same family: region = cells of mass at most delta*eps/2^m
region_cell = mu_assumed <= delta * eps / 2 ** m
print("   realized-cell rule: %d cells in its region, assumed mass %.3e; under (b) at 0.25 its worst-case size is %.4f" % (region_cell.sum(), mu_assumed[region_cell].sum(), size(indep(0.25), region_cell)))
# added in R1545 after the review of December 28, 2026: where the level is crossed in (b) and in (c)
qstar = (delta * eps) ** (1.0 / m); rstar = (delta * eps - p ** m) / (p - p ** m)
assert abs(size(indep(qstar), allrare) - delta) < 1e-9
mu_star = (1 - rstar) * mu_assumed.copy(); mu_star[allrare] += rstar * p; mu_star[k == 0] += rstar * (1 - p)
assert abs(size(mu_star, allrare) - delta) < 1e-9
print("   crossings of the level: common mass of the rare sides %.4f in (b); weight of the common factor %.3e in (c), once in %.0f records" % (qstar, rstar, 1 / rstar))
print("all checks passed")
