# R1167: numerical checks for the temporal accordance principle (long Nexic paper).
# Every identity and bound stated in the subsection is checked here on explicit laws.
import math, json
import numpy as np
from scipy import integrate, special, stats

out = {}
sig = lambda x: 1.0 / (1.0 + np.exp(-x))
logit = lambda p: np.log(p) - np.log1p(-p)

def D_of(dist, t):
    return dist.pdf(t) / (dist.cdf(t) * dist.sf(t))

# 1. D = forward hazard + reverse hazard = d/dt logit F; the window form.
t = np.linspace(-6, 6, 2401); h = 1e-5
worst = 0.0
for name, d in [("logistic", stats.logistic()), ("laplace", stats.laplace()), ("normal", stats.norm()), ("cauchy", stats.cauchy())]:
    D = D_of(d, t)
    s = d.pdf(t) / d.sf(t) + d.pdf(t) / d.cdf(t)
    L = lambda u: d.logcdf(u) - d.logsf(u)
    num = (L(t + h) - L(t - h)) / (2 * h)
    worst = max(worst, float(np.max(np.abs(D - s) / D)), float(np.max(np.abs(D - num) / D)))
    dl = 1e-6
    win = d.pdf(t + dl / 2) / (d.sf(t) * d.cdf(t + dl))            # P(W)/delta, to first order in delta
    worst = max(worst, float(np.max(np.abs(win - D) / D)))
out["1_identities_max_rel_err"] = worst
assert worst < 1e-4

# 2. Bayes forms: logit F = logit F0 + ln B; h+ = h0+ * l/P(A|T>t); h- = h0- * l/P(A|T<=t).
g = np.linspace(-30, 30, 600001); dg = g[1] - g[0]
p0 = 0.6 * stats.norm(-2, 3).pdf(g) + 0.4 * stats.norm(4, 5).pdf(g); p0 /= p0.sum() * dg
ell = 1e-3 * np.exp(-np.abs(g - 1.0) ** 0.7)                       # P(H | E_t)
F0 = np.cumsum(p0) * dg
PA = (ell * p0).sum() * dg
p = ell * p0 / PA
F = np.cumsum(p) * dg
m = (g > -12) & (g < 14)
PA_le = np.cumsum(ell * p0) * dg / F0
PA_gt = (PA - np.cumsum(ell * p0) * dg) / (1 - F0)
B = PA_le / PA_gt
e1 = float(np.max(np.abs(logit(F[m]) - logit(F0[m]) - np.log(B[m]))))
hp, hp0 = p / (1 - F), p0 / (1 - F0)
hm, hm0 = p / F, p0 / F0
e2 = float(np.max(np.abs(hp[m] / (hp0[m] * ell[m] / PA_gt[m]) - 1)))
e3 = float(np.max(np.abs(hm[m] / (hm0[m] * ell[m] / PA_le[m]) - 1)))
out["2_bayes_max_err"] = [e1, e2, e3]
assert max(e1, e2, e3) < 1e-6

# 3. The hazards give the double-edged hazard: if h+ does not rise after t* and h- does not rise going back before it,
#    D is greatest at t*. Checked on densities exp(-g) with g concave on each side (random), and the converse fails for the normal.
rng = np.random.default_rng(1167)
bad = 0
for trial in range(400):
    a1, b1, a2, b2 = rng.uniform(0.3, 1.0, 4)           # exponents <= 1: concave drops
    c1, c2 = rng.uniform(0.2, 3.0, 2)
    x = np.linspace(-400, 400, 800001); dx = x[1] - x[0]
    gg = np.where(x >= 0, c1 * np.abs(x) ** a1, c2 * np.abs(x) ** a2)
    pp = np.exp(-gg); pp /= pp.sum() * dx
    FF = np.cumsum(pp) * dx - 0.5 * pp * dx
    k = (np.abs(x) < 60) & (FF > 1e-9) & (FF < 1 - 1e-9)
    DD = pp[k] / (FF[k] * (1 - FF[k]))
    i0 = np.argmin(np.abs(x[k]))
    if DD.max() > DD[i0] * (1 + 2e-3): bad += 1
out["3_concave_drop_trials"] = 400; out["3_violations"] = bad
assert bad == 0
out["3_normal_D_at_0_and_2"] = [float(D_of(stats.norm(), 0.0)), float(D_of(stats.norm(), 2.0))]
assert D_of(stats.norm(), 2.0) > D_of(stats.norm(), 0.0)

# 4. The representation F(t) = 1/(1 + exp(-int_0^t f)(1/lam - 1)); his form with +int is the survival function.
lam = 0.37
for name, f in [("const", lambda u: 0.8 + 0 * u), ("peak_over_floor", lambda u: 0.5 + 1.5 * np.exp(-u * u / 2))]:
    for tt in [-3.0, -1.0, 0.0, 0.7, 2.5]:
        I = integrate.quad(f, 0, tt)[0]
        Fv = 1 / (1 + math.exp(-I) * (1 / lam - 1))
        Sv = 1 / (1 + math.exp(I) * (1 / (1 - lam) - 1))        # his expression, with lambda read as S(0) = 1 - lam
        assert abs(Fv + Sv - 1) < 1e-12
        hh = 1e-5
        I2 = integrate.quad(f, 0, tt + hh)[0]; I1 = integrate.quad(f, 0, tt - hh)[0]
        F2 = 1 / (1 + math.exp(-I2) * (1 / lam - 1)); F1 = 1 / (1 + math.exp(-I1) * (1 / lam - 1))
        Dn = (F2 - F1) / (2 * hh) / (Fv * (1 - Fv))
        assert abs(Dn - f(tt)) < 1e-6, (name, tt, Dn, f(tt))
# constant f is the logistic law
c = 0.8
assert abs(1 / (1 + math.exp(-c * 1.3) * (1 / lam - 1)) - sig(logit(lam) + c * 1.3)) < 1e-14
# his special case: (ln f)' = t gives f = a exp(t^2/2), int_0^t f = a sqrt(pi/2) erfi(t/sqrt 2)
a = 0.6
for tt in [0.3, 1.0, 2.0, -1.5]:
    I = integrate.quad(lambda u: a * math.exp(u * u / 2), 0, tt)[0]
    assert abs(I - a * math.sqrt(math.pi / 2) * special.erfi(tt / math.sqrt(2))) < 1e-9
    his = 1 / (1 + math.exp(math.sqrt(math.pi / 2) * a * special.erfi(tt / math.sqrt(2))) * (-1 + 1 / lam))
    assert abs(his - 1 / (1 + math.exp(I) * (1 / lam - 1))) < 1e-12
# (ln f)' = -t/s^2: f = a exp(-t^2/(2 s^2)), int = a s sqrt(pi/2) erf(t/(s sqrt 2)); bounded, so the law is defective
s_ = 1.7
for tt in [0.3, 1.0, 5.0, -2.0]:
    I = integrate.quad(lambda u: a * math.exp(-u * u / (2 * s_ * s_)), 0, tt)[0]
    assert abs(I - a * s_ * math.sqrt(math.pi / 2) * special.erf(tt / (s_ * math.sqrt(2)))) < 1e-9
K = a * s_ * math.sqrt(math.pi / 2)
never = 1 - sig(logit(lam) + K); already = sig(logit(lam) - K)
out["4_gaussian_peak_defect"] = {"a": a, "s": s_, "lambda": lam, "mass_never": never, "mass_before_all_times": already}
assert abs(never - 1 / (1 + math.exp(K) * lam / (1 - lam))) < 1e-14

# 5. The logistic envelope: if D <= m = D(t*) everywhere, |logit F(t) - logit lam| <= m |t - t*| and
#    F'(t)/F'(t*) <= F(1-F)/(lam(1-lam)); the normal and a bounded-window law violate the first.
for name, d in [("laplace", stats.laplace()), ("cauchy", stats.cauchy()), ("logistic", stats.logistic())]:
    tt = np.linspace(-40, 40, 8001)
    mm = D_of(d, 0.0); lam0 = d.cdf(0.0)
    assert np.all(np.abs(d.logcdf(tt) - d.logsf(tt) - logit(lam0)) <= mm * np.abs(tt) + 1e-9), name
    assert np.all(d.pdf(tt) / d.pdf(0.0) <= d.cdf(tt) * d.sf(tt) / (lam0 * (1 - lam0)) + 1e-12), name
    assert np.all(d.sf(tt[tt >= 0]) >= (1 - lam0) * np.exp(-mm * tt[tt >= 0]) - 1e-15), name
nrm = stats.norm(); tt = 4.0
out["5_normal_violates"] = bool(abs(nrm.logcdf(tt) - nrm.logsf(tt)) > D_of(nrm, 0.0) * tt)
assert out["5_normal_violates"]
uni = stats.uniform(-1, 2); out["5_uniform_D_at_0_and_0.9"] = [float(D_of(uni, 0.0)), float(D_of(uni, 0.9))]
assert D_of(uni, 0.9) > D_of(uni, 0.0)

# 6. Constant outward rates: density falling as exp(-c_plus (t - t*)) after and exp(-c_minus (t* - t)) before.
for cp, cm in [(1.0, 1.0), (0.3, 2.0), (2.5, 0.4)]:
    Z = 1 / cp + 1 / cm
    pdf = lambda u: (math.exp(-cp * u) if u >= 0 else math.exp(cm * u)) / Z
    cdf = lambda u: (1 - math.exp(-cp * u) / (cp * Z)) if u >= 0 else math.exp(cm * u) / (cm * Z)
    lam6 = cdf(0.0)
    assert abs(lam6 - cp / (cp + cm)) < 1e-14
    D0 = pdf(0.0) / (lam6 * (1 - lam6)); assert abs(D0 - (cp + cm)) < 1e-12
    sf = lambda u: (math.exp(-cp * u) / (cp * Z)) if u >= 0 else 1 - math.exp(cm * u) / (cm * Z)
    for u in [0.5, 2.0, 30.0]:
        Dp = pdf(u) / (cdf(u) * sf(u)); assert abs(Dp / (cp / cdf(u)) - 1) < 1e-9 and Dp <= D0 * (1 + 1e-12)
        Dm = pdf(-u) / (cdf(-u) * sf(-u)); assert abs(Dm / (cm / sf(-u)) - 1) < 1e-9 and Dm <= D0 * (1 + 1e-12)
    assert abs(pdf(60.0) / (cdf(60.0) * sf(60.0)) - cp) < 1e-6 and abs(pdf(-60.0) / (cdf(-60.0) * sf(-60.0)) - cm) < 1e-6
out["6_two_rate"] = "D(t*) = c_plus + c_minus, lambda = c_plus/(c_plus + c_minus), D -> c_plus after and c_minus before: checked"

# 7. The Hateg family: the impact d Myr earlier, the refuge lasting 27 - d; absence Poisson at a constant rate.
P_abs = {"median": 0.031, "lo95": 0.0015, "hi95": 0.20}          # absence counted to the boundary, count of forms (Table tab:hat-prices)
P_LC = (0.0134, 0.0445); span = 27.0
rows = {}
for k, P0 in P_abs.items():
    mu = -math.log(P0); rate = mu / span
    rows[k] = {"P_abs": P0, "mu_T": round(mu, 3), "rate_per_Myr": round(rate, 4), "Myr_per_efold": round(1 / rate, 2),
               "Myr_per_tenfold": round(math.log(10) / rate, 1),
               "bound_at_d": {str(d): round(P0 ** (d / span), 4) for d in (3, 9, 13.5, 18, 27)},
               "one_in_at_d": {str(d): round(P0 ** (-d / span), 2) for d in (3, 9, 13.5, 18, 27)}}
out["7_hateg_family"] = rows
out["7_refuge_price"] = [round(P_LC[0] * 0.031, 5), round(P_LC[1] * 0.031, 5)]
out["7_refuge_one_in"] = [round(1 / (P_LC[1] * 0.031)), round(1 / (P_LC[0] * 0.031))]
# kappa levels of the principle: failure at most 1/(1+kappa)
out["7_kappa_levels"] = {str(k): round(k / (1 + k), 3) for k in (1, 3, 4, 9, 19)}

# 8. Telescoping of an outward chain, and inheritance of the first bound when no later step raises productivity.
for trial in range(1000):
    n = rng.integers(2, 7)
    q = np.concatenate([[rng.uniform(1e-4, 1)], rng.uniform(1e-3, 1.0, n - 1)])
    P = np.concatenate([[rng.uniform(1e-12, 1e-6)], np.zeros(n)])
    for j in range(n): P[j + 1] = P[j] * q[j]
    assert abs(P[-1] / P[0] / np.prod(q) - 1) < 1e-12 and P[-1] <= q[0] * P[0] * (1 + 1e-12)
# a parent's productivity is the weighted mean of its children's, so a bound on every child bounds the parent
w = rng.dirichlet(np.ones(5)); ph = rng.uniform(0, 1e-3, 5); assert (w * ph).sum() <= ph.max()
out["8_chain"] = "telescoping and inheritance checked on 1000 random chains"

json.dump(out, open(__file__.replace(".py", ".json"), "w"), indent=1)
print(json.dumps(out, indent=1))
