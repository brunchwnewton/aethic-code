# R1171: numerical checks for the subsection on cross-semantic drift (Golden master).
# Each statement of the subsection that has a number or an inequality in it is checked here on explicit or random instances.
import itertools, json, math
import numpy as np
from scipy import optimize

rng = np.random.default_rng(1171)
out = {}

# 1. The subsidy. Cases Omega, a governing meaning F_p, adopters with meanings F_i and weights w_i.
#    M = sum of adopters' weights; M(T) = sum over adopters whose meaning covers T; subsidy = M - M(T).
bad = 0
for trial in range(2000):
    n_cases, n_ag = rng.integers(4, 9), rng.integers(3, 12)
    w = rng.uniform(0.1, 1, n_ag); F = rng.random((n_ag, n_cases)) < rng.uniform(0.3, 0.9)
    def Mof(T): return float(sum(w[i] for i in range(n_ag) if all(F[i, c] for c in T)))
    M = float(w.sum())
    T1 = [c for c in range(n_cases) if rng.random() < 0.4]; T2 = sorted(set(T1) | {int(rng.integers(n_cases))})
    if not (Mof(T1) <= M + 1e-12 and Mof(T2) <= Mof(T1) + 1e-12): bad += 1               # M(T) <= M; M(T) falls as T grows
    cov_all = all(all(F[i, c] for c in T1) for i in range(n_ag))
    if (abs(Mof(T1) - M) < 1e-12) != cov_all: bad += 1                                    # equality iff every adopter covers T
out["1_subsidy_violations"] = bad; assert bad == 0

# 2. Existential closure: P(at least one of m independent paths closes) = 1 - prod(1 - q_k); between max q and sum q.
#    The most likely closing configuration, when no q_k exceeds 1/2, is the single path of largest odds, with
#    conditional probability at most o_max / sum of odds; two adopters share a configuration with probability at most that.
bad = 0; worst = 0.0
for trial in range(3000):
    m = int(rng.integers(2, 9)); q = rng.uniform(0.005, 0.5, m)
    A = 1 - np.prod(1 - q)
    if not (q.max() - 1e-12 <= A <= q.sum() + 1e-12): bad += 1
    o = q / (1 - q); rho = {}
    for c in itertools.product([0, 1], repeat=m):
        if sum(c) == 0: continue
        pr = np.prod([q[k] if c[k] else 1 - q[k] for k in range(m)]); rho[c] = pr / A
    assert abs(sum(rho.values()) - 1) < 1e-9
    top = max(rho, key=rho.get)
    if sum(top) != 1 or top[int(np.argmax(o))] != 1: bad += 1
    share = sum(v * v for v in rho.values()); bound = o.max() / o.sum()
    if not (share <= max(rho.values()) + 1e-12 and max(rho.values()) <= bound + 1e-12): bad += 1
    worst = max(worst, max(rho.values()) / bound)
out["2_closure_violations"] = bad; out["2_tightest_ratio_to_bound"] = round(worst, 4); assert bad == 0
m, qq = 12, 0.03
A = 1 - (1 - qq) ** m; rho1 = qq * (1 - qq) ** (m - 1) / A
out["2_equal_paths_example"] = {"m": m, "q": qq, "adoption": round(A, 4), "share_single_reason_each": round(rho1, 4),
                                "two_adopters_share_configuration": round(sum(((qq ** j) * ((1 - qq) ** (m - j)) / A) ** 2 * math.comb(m, j) for j in range(1, m + 1)), 4), "one_over_m": round(1 / m, 4)}
assert rho1 <= 1 / m

# 3. The wide net. Targets U; agent i has an enemy set E_i and an objection set R_i, disjoint.
#    Existential selector: supports iff the list meets E_i. Comparative reader: supports iff a|L & E_i| > b|L & R_i|.
bad = 0
for trial in range(1500):
    nU, nA = int(rng.integers(3, 8)), int(rng.integers(5, 40))
    E = rng.random((nA, nU)) < rng.uniform(0.05, 0.4); R = (rng.random((nA, nU)) < rng.uniform(0.1, 0.6)) & ~E
    def S_ex(L): return float(np.mean([any(E[i, j] for j in L) for i in range(nA)])) if L else 0.0
    subs = [tuple(j for j in range(nU) if (mask >> j) & 1) for mask in range(1 << nU)]
    S = {s: S_ex(s) for s in subs}
    full = tuple(range(nU))
    for s in subs:
        if S[s] > S[full] + 1e-12: bad += 1                                                # the whole of U maximizes
        for j in range(nU):
            if j in s: continue
            sj = tuple(sorted(s + (j,)))
            if S[sj] < S[s] - 1e-12: bad += 1                                              # monotone
            for j2 in range(nU):                                                           # submodular: gains shrink
                if j2 in sj: continue
                sj2 = tuple(sorted(s + (j2,))); sjj = tuple(sorted(sj + (j2,)))
                if (S[sjj] - S[sj2]) > (S[sj] - S[s]) + 1e-12: bad += 1
out["3_coverage_violations"] = bad; assert bad == 0
# independent incidence: S(L) = 1 - prod(1 - e_j), by simulation
e = np.array([0.02, 0.03, 0.01, 0.05, 0.04, 0.02, 0.03, 0.01, 0.02, 0.05, 0.03, 0.02]); N = 400000
Esim = rng.random((N, len(e))) < e
out["3_product_formula"] = {"exact": round(1 - float(np.prod(1 - e)), 4), "simulated": round(float(Esim.any(axis=1).mean()), 4), "largest_single": float(e.max())}
assert abs(out["3_product_formula"]["exact"] - out["3_product_formula"]["simulated"]) < 0.004
out["3_targets_needed_for_half_at_e=0.03"] = math.ceil(math.log(0.5) / math.log(1 - 0.03))
# comparative readers: support is not monotone in the list (explicit instance)
a_, b_ = 1.0, 1.0
agents = [({0}, {1, 2}), ({0}, {1}), ({1}, {0}), ({2}, set())]          # (enemies, objections)
def S_cmp(L): return sum(1 for En, Ob in agents if a_ * len(En & L) > b_ * len(Ob & L)) / len(agents)
out["3_comparative_instance"] = {"L={0}": S_cmp({0}), "L={0,1}": S_cmp({0, 1}), "L={0,1,2}": S_cmp({0, 1, 2})}
assert S_cmp({0, 1}) < S_cmp({0})
# mixed population: the gain from adding target j is sigma*g_ex + (1-sigma)*(g_cmp); threshold share
def threshold(g_ex, g_cmp): return None if g_cmp >= 0 else (-g_cmp) / (g_ex - g_cmp)
g_ex, g_cmp = 0.03, -0.12
sig = threshold(g_ex, g_cmp); out["3_threshold_share_example"] = {"gain_existential": g_ex, "gain_comparative": g_cmp, "sigma_star": round(sig, 3)}
assert abs(sig * g_ex + (1 - sig) * g_cmp) < 1e-12

# 4. The ignorance loop: dx/dt = gamma (b - x) - kappa s(x) - e, with s nonincreasing in x.
gamma, b, kappa, x0, wd = 1.0, 4.0, 6.0, 1.5, 0.35
s = lambda x: 1 / (1 + np.exp((x - x0) / wd)); ds = lambda x: -s(x) * (1 - s(x)) / wd
f = lambda x, e: gamma * (b - x) - kappa * s(x) - e
def fixed(e):
    xs = np.linspace(-12, 8, 400001); v = f(xs, e); idx = np.where(np.sign(v[:-1]) != np.sign(v[1:]))[0]
    return [optimize.brentq(f, xs[i], xs[i + 1], args=(e,)) for i in idx]
fp0 = fixed(0.0)
stab = [bool(-gamma - kappa * ds(x) < 0) for x in fp0]
out["4_fixed_points_e=0"] = [round(x, 4) for x in fp0]; out["4_stable"] = stab
assert len(fp0) == 3 and stab == [True, False, True]                                   # informed, unstable, locked
for x, st in zip(fp0, stab): assert st == (kappa * abs(ds(x)) < gamma)                  # stability criterion
xl = fp0[-1]
# susceptibility at the locked point: dx*/de = -1 / (gamma - kappa |s'(x*)|); close to -1/gamma there
h = 1e-5; num = (fixed(h)[-1] - fixed(-h)[-1]) / (2 * h); form = -1 / (gamma - kappa * abs(ds(xl)))
out["4_susceptibility_locked"] = {"numeric": round(num, 5), "formula": round(form, 5), "minus_one_over_gamma": -1 / gamma}
assert abs(num - form) < 1e-4
# the fold: the locked point disappears at e_crit = gamma (b - x_f) - kappa s(x_f), where kappa |s'(x_f)| = gamma on the upper branch
xf = optimize.brentq(lambda x: kappa * abs(ds(x)) - gamma, x0, x0 + 10 * wd)
e_crit = gamma * (b - xf) - kappa * s(xf)
out["4_fold"] = {"x_f": round(xf, 4), "e_crit": round(e_crit, 4), "locked_points_just_below": len(fixed(e_crit - 0.01)), "just_above": len(fixed(e_crit + 0.01))}
assert len(fixed(e_crit - 0.01)) == 3 and len(fixed(e_crit + 0.01)) == 1
# e_crit scales with the forgetting rate: double gamma (and kappa unchanged), the exposure needed rises
def ecrit(g):
    try: xf_ = optimize.brentq(lambda x: kappa * abs(ds(x)) - g, x0, x0 + 12 * wd)
    except ValueError: return None
    return g * (b - xf_) - kappa * s(xf_)
out["4_e_crit_by_gamma"] = {str(g): (None if ecrit(g) is None else round(ecrit(g), 3)) for g in (0.5, 1.0, 2.0, 4.0)}
# hysteresis: start locked, raise e past e_crit, lower it again: the state stays informed
def relax(x, e, T=400, dt=0.01):
    for _ in range(int(T / dt)): x += dt * f(x, e)
    return x
xa = relax(xl, 0.0); xb = relax(xa, e_crit + 0.3); xc = relax(xb, 0.0)
out["4_hysteresis"] = {"start_locked": round(xa, 3), "after_exposure": round(xb, 3), "after_exposure_removed": round(xc, 3)}
assert abs(xa - fp0[-1]) < 1e-3 and abs(xc - fp0[0]) < 1e-3
# with a gentle seeking curve (kappa max|s'| < gamma) there is one fixed point for every e
kap2 = 1.2; f2 = lambda x, e: gamma * (b - x) - kap2 * s(x) - e
assert kap2 / (4 * wd) < gamma
for e_ in np.linspace(-3, 6, 19):
    xs = np.linspace(-15, 10, 200001); v = f2(xs, e_); assert int(np.sum(np.sign(v[:-1]) != np.sign(v[1:]))) == 1
out["4_single_fixed_point_when_gentle"] = True

# 5. The coin law: exchangeable reach capacities give probability one half; a population's share concentrates.
N = 200000; cap = rng.exponential(1.0, (N, 2)); out["5_exchangeable_choice"] = round(float((cap[:, 0] > cap[:, 1]).mean()), 4)
assert abs(out["5_exchangeable_choice"] - 0.5) < 0.005
p = np.concatenate([rng.beta(6, 3, 5000), rng.beta(3, 6, 5000)])           # two sub-populations leaning opposite ways
share = (rng.random((2000, p.size)) < p).mean(axis=1)
out["5_population_share"] = {"mean_p": round(float(p.mean()), 4), "simulated_mean": round(float(share.mean()), 4),
                             "simulated_sd": round(float(share.std()), 5), "bound_1_over_2_sqrt_n": round(0.5 / math.sqrt(p.size), 5)}
assert share.std() <= 0.5 / math.sqrt(p.size) + 1e-4

# 6. The interpolation of the adopter's relative morality between its own meaning's effect and the governing meaning's.
for trial in range(1000):
    s_, Hi, Hp = rng.random(), rng.uniform(0, 1), rng.uniform(0, 5)
    rm = -((1 - s_) * Hi + s_ * Hp)
    assert min(-Hi, -Hp) - 1e-12 <= rm <= max(-Hi, -Hp) + 1e-12
out["6_interpolation"] = "checked"

# 7. The poll's figures as used (USA TODAY/Ipsos, March 3-5, 2023, topline question 4).
poll = {"total": (56, 39, 5), "republican": (37, 56, 7), "democrat": (78, 18, 4), "independent": (51, 45, 4)}
for k, v in poll.items(): assert sum(v) == 100, k
out["7_poll_rows_sum_to_100"] = True
json.dump(out, open(__file__.replace(".py", ".json"), "w"), indent=1); print(json.dumps(out, indent=1))
