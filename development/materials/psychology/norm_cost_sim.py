#!/usr/bin/env python3
"""norm_cost_sim.py (version 1.5, Oct 23 2026): the simulation study of "Reference, Norms and the Cost of Interaction".

Study 1 is a crossover on mixed autistic/non-autistic dyads: each dyad works under two explicit rule sets, A and B,
differing in the communicative profile they presuppose. Effort is the primary outcome. The generative model is the
paper's model family,

    y_{i,n} = a_i + u_d + gamma_n + lambda_s * d_s(i, n) + lambda_k * sh(i, n) + mu * pd_d + e_{i,n},

with a_i a participant baseline (group mean difference Delta a), u_d a dyad effect shared by the two partners, gamma_n
a condition effect common to all participants, d_s the premeasured style mismatch with the rule set's presupposed
style, sh the premeasured one-sided competence shortfall against the rule set's requirement, and pd_d the partners'
style distance. The model family compared:

    M_gamma  general protocol benefit   lambda_s = lambda_k = mu = 0
    M_mu     partner mismatch           lambda_s = lambda_k = 0
    M_lambda norm mismatch              mu = 0
    M_full   both

Estimation uses the balanced crossover's exact decomposition. The within-person difference y_B - y_A identifies gamma
and the lambdas, the baseline, the dyad effect and the partner term cancelling; it is fitted by least squares with
dyad-clustered (CR1) standard errors, and the primary test is the joint Wald test of the two lambdas on that
covariance. The preregistered decision rule (primary success) is: the joint test rejects at 5%, at least one lambda
is positive by its one-sided 5% test, and neither lambda contradicts its sign restriction (a one-sided 5% test of
lambda >= 0 rejecting); the equivalence tests use the two one-sided tests procedure at the smallest effects of interest
(0.15, 0.20). The between (levels) regression carries the measured profile coordinates as covariates, as the
preregistered analysis does, centred within group, so that the group coefficient remains the marginal baseline gap
Delta a (with the group indicator in the regression, within-group centring changes no other coefficient). The person mean identifies mu beside a group indicator carrying the baseline gap, under the assumption
that the baselines are mean-independent of partner distance given the group and the measured profiles. For the model
comparison the likelihood is exact under the model: the differences of the two partners are independent (the dyad
effect cancels), and the two partners' means, which share the dyad effect, are rotated within each dyad into their
sum and difference, which are independent under the compound-symmetric covariance the dyad effect induces; the three
parts (differences; dyad sums of means; dyad differences of means) have their own variances, the lambdas are shared,
and the fit is iterated weighted least squares to convergence. Models are compared by BIC on that likelihood, with the
sample size the number of effort observations, 2N (the transformed likelihood has exactly 2N independent terms), and
by a dyad-held-out predictive log score (six folds), which needs no sample-size term.

Studies: (1) parameter recovery and the power of the primary joint test against the number of dyads; (2) model
recovery by BIC and by the held-out predictive score; (3) prediction of a withheld third rule set for held-out dyads,
from their premeasured profiles alone; (4) the reversal arithmetic of the group gap; (5) robustness to departures from
the generating model (error in the measured profiles and in the norm codings; smaller mismatch effects; baselines
correlated with the profiles and with partner distance; unequal residual variances across conditions; correlated
style and competence predictors). Only numpy, scipy and matplotlib are used.
"""
import math
import sys
import time

import numpy as np
from scipy import stats

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEED = 20261023
MODELS = ["M_gamma", "M_mu", "M_lambda", "M_full"]
SESOI = dict(lambda_s=0.15, lambda_k=0.20)   # the smallest effects of interest, a quarter of the generating values


def decision(f, z90=None):
    """The preregistered rules on a fitted M_full. `moderation`: the joint test rejects at 5%. `positive`: at least one
    lambda is positive by its one-sided 5% test. `contradiction`: at least one lambda contradicts its sign restriction,
    the one-sided 5% test of lambda >= 0 rejecting (the estimate below -1.645 standard errors). `primary` = moderation
    and positive and not contradiction; a small negative estimate whose interval covers zero is therefore not held
    against the model, which permits a zero coefficient. `equivalence`: both 90% intervals lie within (-SESOI, SESOI),
    the two one-sided tests at 5% each."""
    z90 = z90 or stats.norm.ppf(0.95)
    rej = f["p_joint"] < 0.05
    t = {p: f[p] / f["se_" + p] for p in ("lambda_s", "lambda_k")}
    positive = any(v > z90 for v in t.values())
    contradiction = any(v < -z90 for v in t.values())
    equiv = all(abs(f[p]) + z90 * f["se_" + p] < SESOI[p] for p in ("lambda_s", "lambda_k"))
    return dict(primary=rej and positive and not contradiction, moderation=rej, positive=positive,
                contradiction=contradiction, equivalence=equiv)

# ------------------------------------------------------------------ the design and the generative model
TRUE = dict(gamma=-0.30, lambda_s=0.60, lambda_k=0.80, mu=0.40, sigma_a=1.00, sigma_u=0.40, sigma_e=0.80,
            delta_a=0.50)   # delta_a: the autistic group's baseline shift (the baseline gap)

RULE_SETS = {
    # presupposed style s* on (directness, literalness); competence requirement theta on (implicature reading,
    # explicit structure) with weights w
    "A": dict(s_star=np.array([-1.0, -1.0]), theta=np.array([1.0, 0.0]), w=np.array([1.0, 0.0])),   # indirect
    "B": dict(s_star=np.array([+1.0, +1.0]), theta=np.array([0.0, 1.0]), w=np.array([0.0, 1.0])),   # direct
    "C": dict(s_star=np.array([+1.0, -1.0]), theta=np.array([0.5, 0.5]), w=np.array([0.5, 0.5])),   # withheld
}
GROUP_STYLE_MEAN = {"aut": np.array([+0.8, +0.8]), "non": np.array([-0.8, -0.8])}
GROUP_COMP_SHIFT = {"aut": np.array([-0.3, +0.3]), "non": np.array([+0.3, -0.3])}
STYLE_SD, COMP_SD = 0.7, 1.0


def draw_population(n_dyads, rng, truth=TRUE, dep=None):
    """Profiles for n_dyads mixed dyads: member 0 autistic, member 1 non-autistic. `dep` names a departure from the
    generating model (see study_robustness). Returns a dict of arrays over persons; `meas` holds what the analyst
    measures (the true profiles and codings unless the departure adds error)."""
    dep = dep or {}
    n = 2 * n_dyads
    group = np.array(["aut", "non"] * n_dyads)
    dyad = np.repeat(np.arange(n_dyads), 2)
    s = np.vstack([rng.normal(GROUP_STYLE_MEAN[g], STYLE_SD, 2) for g in group])
    if dep.get("corr_pred"):
        # competence correlated with style within person: the centred style carries into competence
        shift = np.vstack([GROUP_COMP_SHIFT[g] for g in group])
        centred = s - np.vstack([GROUP_STYLE_MEAN[g] for g in group])
        k = shift + 0.6 * centred + rng.normal(0.0, math.sqrt(1.0 - 0.36 * STYLE_SD ** 2), (n, 2))
    else:
        k = np.vstack([rng.normal(GROUP_COMP_SHIFT[g], COMP_SD, 2) for g in group])
    partner = np.arange(n) ^ 1
    pd = np.linalg.norm(s - s[partner], axis=1)
    a = rng.normal(0.0, truth["sigma_a"], n) + np.where(group == "aut", truth["delta_a"], 0.0)
    if dep.get("corr_base"):
        # baselines correlated with partner distance and with the profile's extremity, outside the mismatch terms
        a = a + 0.5 * (pd - pd.mean()) + 0.4 * (np.linalg.norm(s, axis=1) - np.linalg.norm(s, axis=1).mean())
    u = rng.normal(0.0, truth["sigma_u"], n_dyads)[dyad]
    meas = dict(s=s.copy(), k=k.copy(), rules={r: dict(RULE_SETS[r]) for r in RULE_SETS})
    if dep.get("meas_err"):
        meas["s"] = s + rng.normal(0.0, 0.5, (n, 2))
        meas["k"] = k + rng.normal(0.0, 0.5, (n, 2))
        for r in meas["rules"]:
            meas["rules"][r] = dict(s_star=RULE_SETS[r]["s_star"] + rng.normal(0.0, 0.3, 2),
                                    theta=RULE_SETS[r]["theta"] + rng.normal(0.0, 0.3, 2), w=RULE_SETS[r]["w"])
    return dict(n=n, group=group, dyad=dyad, s=s, k=k, a=a, u=u, pd=pd, meas=meas, dep=dep)


def mismatch(pop, rule, measured=False):
    """The style mismatch and competence shortfall under `rule`, from the true profiles and codings (the generative
    side) or from the measured ones (the analyst's side)."""
    if measured:
        r = pop["meas"]["rules"][rule]
        s, k = pop["meas"]["s"], pop["meas"]["k"]
    else:
        r = RULE_SETS[rule]
        s, k = pop["s"], pop["k"]
    d_s = np.linalg.norm(s - r["s_star"], axis=1)
    sh = np.sum(r["w"] * np.maximum(0.0, r["theta"] - k), axis=1)
    return d_s, sh


def simulate(pop, rules, truth, rng):
    """Effort under each rule set in `rules`, with the parameters `truth` (a dict like TRUE)."""
    y = {}
    dep = pop.get("dep") or {}
    for rule in rules:
        d_s, sh = mismatch(pop, rule)
        gamma = 0.0 if rule == "A" else truth["gamma"]
        sig = truth["sigma_e"]
        if dep.get("uneq_var"):
            sig = {"A": 0.6, "B": 1.0, "C": 0.8}[rule]
        y[rule] = (pop["a"] + pop["u"] + gamma + truth["lambda_s"] * d_s + truth["lambda_k"] * sh
                   + truth["mu"] * pop["pd"] + rng.normal(0.0, sig, pop["n"]))
    return y


# ------------------------------------------------------------------ estimation
def ols_cluster(X, y, cluster):
    """OLS with CR1 cluster-robust covariance. Returns beta, se, cov."""
    n, p = X.shape
    XtX_inv = np.linalg.inv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    resid = y - X @ beta
    meat = np.zeros((p, p))
    clusters = np.unique(cluster)
    for c in clusters:
        idx = cluster == c
        g = X[idx].T @ resid[idx]
        meat += np.outer(g, g)
    G = len(clusters)
    adj = (G / (G - 1)) * ((n - 1) / (n - p))
    cov = adj * XtX_inv @ meat @ XtX_inv
    return beta, np.sqrt(np.diag(cov)), cov


def design(pop, y, model, rules=("A", "B")):
    """The within (difference) and between (mean) designs for a model, from the measured profiles and codings."""
    d0, sh0 = mismatch(pop, rules[0], measured=True)
    d1, sh1 = mismatch(pop, rules[1], measured=True)
    dy = y[rules[1]] - y[rules[0]]
    my = 0.5 * (y[rules[1]] + y[rules[0]])
    one = np.ones(pop["n"])
    grp = (pop["group"] == "aut").astype(float)   # the group indicator carries the baseline gap Delta a
    if model in ("M_lambda", "M_full"):
        Xw = np.column_stack([one, d1 - d0, sh1 - sh0])
        Xb = [one, grp, 0.5 * (d1 + d0), 0.5 * (sh1 + sh0)]
    else:
        Xw = np.column_stack([one])
        Xb = [one, grp]
    if model in ("M_mu", "M_full"):
        Xb.append(pop["pd"])
    # the planned levels regression carries the measured profile coordinates (style and competence) as covariates,
    # centred within group so that the group coefficient stays the marginal baseline gap Delta a
    z = np.column_stack([pop["meas"]["s"], pop["meas"]["k"]])
    for g in ("aut", "non"):
        idx = pop["group"] == g
        z[idx] = z[idx] - z[idx].mean(axis=0)
    Xb = np.column_stack(Xb + [z])
    return Xw, dy, Xb, my


def fit_separate(pop, y, model):
    """Within and between OLS fits (dyad-clustered), and the joint Wald test of the lambdas on the clustered
    covariance. Returns a dict of estimates, SEs and the joint test's p-value."""
    Xw, dy, Xb, my = design(pop, y, model)
    bw, sw, cw = ols_cluster(Xw, dy, pop["dyad"])
    bb, sb, _ = ols_cluster(Xb, my, pop["dyad"])
    out = dict(gamma=bw[0], se_gamma=sw[0])
    if model in ("M_lambda", "M_full"):
        out.update(lambda_s=bw[1], se_lambda_s=sw[1], lambda_k=bw[2], se_lambda_k=sw[2])
        b = bw[1:3]
        W = float(b @ np.linalg.solve(cw[1:3, 1:3], b))
        out["p_joint"] = float(stats.chi2.sf(W, 2))
    if model in ("M_mu", "M_full"):
        j = 2 + (2 if model == "M_full" else 0)          # the column of pd: after [1, grp, (mean d, mean sh)]
        out.update(mu=bb[j], se_mu=sb[j])
    return out


def stacked_design(pop, y, model):
    """The stacked design for the joint likelihood. Rows: the N within differences; then, dyad by dyad, the rotated
    means (m_1 + m_2)/sqrt2 and (m_1 - m_2)/sqrt2, with the between design rotated the same way. The lambdas share
    columns between the parts; the between part carries an intercept and the group indicator in every model."""
    Xw, dy, Xb, my = design(pop, y, model)
    n = pop["n"]
    has_l = model in ("M_lambda", "M_full")
    has_mu = model in ("M_mu", "M_full")
    ncov = 4                                               # the four measured profile coordinates
    p = 1 + 2 + (2 if has_l else 0) + (1 if has_mu else 0) + ncov
    Xfull_b = np.zeros((n, p))
    Xfull_b[:, 1] = 1.0
    Xfull_b[:, 2] = Xb[:, 1]
    if has_l:
        Xfull_b[:, 3] = Xb[:, 2]; Xfull_b[:, 4] = Xb[:, 3]
    if has_mu:
        Xfull_b[:, p - 1 - ncov] = pop["pd"]
    Xfull_b[:, p - ncov:] = Xb[:, -ncov:]
    Xfull_w = np.zeros((n, p))
    Xfull_w[:, 0] = 1.0
    if has_l:
        Xfull_w[:, 3] = Xw[:, 1]; Xfull_w[:, 4] = Xw[:, 2]
    r2 = math.sqrt(2.0)
    i1, i2 = np.arange(0, n, 2), np.arange(1, n, 2)       # the two partners of each dyad
    Xp = (Xfull_b[i1] + Xfull_b[i2]) / r2; yp = (my[i1] + my[i2]) / r2
    Xq = (Xfull_b[i1] - Xfull_b[i2]) / r2; yq = (my[i1] - my[i2]) / r2
    return (Xfull_w, dy), (Xp, yp), (Xq, yq), p


def fit_joint_ml(parts, p, iters=40):
    """Joint ML for the three independent parts with their own variances and shared coefficients, by iterated
    weighted least squares. Returns beta, the three variances and the log-likelihood."""
    X = np.vstack([q[0] for q in parts])
    Y = np.concatenate([q[1] for q in parts])
    sizes = [len(q[1]) for q in parts]
    bounds = np.cumsum([0] + sizes)
    s2 = [1.0] * len(parts)
    for _ in range(iters):
        w = np.concatenate([np.full(m, 1.0 / v) for m, v in zip(sizes, s2)])
        beta = np.linalg.lstsq(X * np.sqrt(w)[:, None], Y * np.sqrt(w), rcond=None)[0]
        resid = Y - X @ beta
        s2 = [float(resid[bounds[j]:bounds[j + 1]] @ resid[bounds[j]:bounds[j + 1]]) / sizes[j] for j in range(len(parts))]
    ll = sum(-0.5 * m * (math.log(2 * math.pi * v) + 1.0) for m, v in zip(sizes, s2))
    return beta, s2, ll


def bic(ll, k, n_obs):
    return -2.0 * ll + k * math.log(n_obs)


def predictive_logscore(pop, y, model, folds=6, rng=None):
    """Dyad-held-out predictive log score: fit on the training dyads, score the held-out dyads' three parts under the
    fitted Gaussian parts. Summed over the folds."""
    n_dyads = pop["n"] // 2
    order = rng.permutation(n_dyads) if rng is not None else np.arange(n_dyads)
    fold_of = np.empty(n_dyads, dtype=int)
    for f, chunk in enumerate(np.array_split(order, folds)):
        fold_of[chunk] = f
    (Xw, dy), (Xp, yp), (Xq, yq), p = stacked_design(pop, y, model)
    person_fold = fold_of[pop["dyad"]]
    total = 0.0
    for f in range(folds):
        tr_p, te_p = person_fold != f, person_fold == f
        tr_d, te_d = fold_of != f, fold_of == f
        parts = [(Xw[tr_p], dy[tr_p]), (Xp[tr_d], yp[tr_d]), (Xq[tr_d], yq[tr_d])]
        beta, s2, _ = fit_joint_ml(parts, p)
        for (Xt, yt), v in zip([(Xw[te_p], dy[te_p]), (Xp[te_d], yp[te_d]), (Xq[te_d], yq[te_d])], s2):
            r = yt - Xt @ beta
            total += float(np.sum(-0.5 * (math.log(2 * math.pi * v) + r * r / v)))
    return total


# ------------------------------------------------------------------ study 1: parameter recovery and power
def study_recovery(n_dyads=60, reps=1000, seed=SEED):
    rng = np.random.default_rng(seed)
    est = {p: [] for p in ("gamma", "lambda_s", "lambda_k", "mu")}
    cover = {p: 0 for p in est}
    reject = {p: 0 for p in est}
    joint = 0
    primary = 0
    z = stats.norm.ppf(0.975)
    for _ in range(reps):
        pop = draw_population(n_dyads, rng)
        y = simulate(pop, ("A", "B"), TRUE, rng)
        f = fit_separate(pop, y, "M_full")
        d = decision(f)
        joint += d["moderation"]; primary += d["primary"]
        for p in est:
            est[p].append(f[p])
            lo, hi = f[p] - z * f["se_" + p], f[p] + z * f["se_" + p]
            cover[p] += (lo <= TRUE[p] <= hi)
            reject[p] += not (lo <= 0.0 <= hi)
    out = {}
    for p in est:
        e = np.array(est[p])
        out[p] = dict(truth=TRUE[p], mean=e.mean(), bias=e.mean() - TRUE[p], sd=e.std(ddof=1),
                      rmse=math.sqrt(np.mean((e - TRUE[p]) ** 2)), coverage=cover[p] / reps, power=reject[p] / reps,
                      draws=e)
    out["joint_power"] = joint / reps
    out["primary_power"] = primary / reps
    return out


def study_type1(n_dyads=60, reps=1000, seed=SEED + 1):
    """The moderation tests when the truth is M_gamma: the false-positive rates."""
    rng = np.random.default_rng(seed)
    truth = dict(TRUE, lambda_s=0.0, lambda_k=0.0, mu=0.0)
    z = stats.norm.ppf(0.975)
    rej = {"lambda_s": 0, "lambda_k": 0, "either": 0, "joint": 0, "primary": 0, "equivalence": 0}
    for _ in range(reps):
        pop = draw_population(n_dyads, rng)
        y = simulate(pop, ("A", "B"), truth, rng)
        f = fit_separate(pop, y, "M_full")
        d = decision(f)
        rs = abs(f["lambda_s"] / f["se_lambda_s"]) > z
        rk = abs(f["lambda_k"] / f["se_lambda_k"]) > z
        rej["lambda_s"] += rs; rej["lambda_k"] += rk; rej["either"] += (rs or rk); rej["joint"] += d["moderation"]
        rej["primary"] += d["primary"]; rej["equivalence"] += d["equivalence"]
    return {k: v / reps for k, v in rej.items()}


def study_power(sizes=(20, 30, 40, 60, 90, 120), reps=400, seed=SEED + 6, truth=TRUE, dep=None):
    rng = np.random.default_rng(seed)
    z = stats.norm.ppf(0.975)
    out = {n: {p: 0 for p in ("gamma", "lambda_s", "lambda_k", "mu", "joint", "primary", "equivalence")} for n in sizes}
    for n in sizes:
        for _ in range(reps):
            pop = draw_population(n, rng, truth, dep)
            y = simulate(pop, ("A", "B"), truth, rng)
            f = fit_separate(pop, y, "M_full")
            d = decision(f)
            for p in ("gamma", "lambda_s", "lambda_k", "mu"):
                out[n][p] += abs(f[p] / f["se_" + p]) > z
            out[n]["joint"] += d["moderation"]; out[n]["primary"] += d["primary"]; out[n]["equivalence"] += d["equivalence"]
        for p in out[n]:
            out[n][p] /= reps
    return out


def study_boundary(n_dyads=60, reps=1000, seed=SEED + 11):
    """The decision rule at the boundary of the parameter space: one lambda positive, the other exactly zero, in both
    arrangements, at the generating and at the quarter effects. Reports the rule's success rate and the rate at which a
    coefficient contradicts its sign restriction."""
    rng = np.random.default_rng(seed)
    cases = [("lambda_s 0.60, lambda_k 0", dict(TRUE, lambda_k=0.0)), ("lambda_s 0, lambda_k 0.80", dict(TRUE, lambda_s=0.0)),
             ("lambda_s 0.15, lambda_k 0", dict(TRUE, lambda_s=0.15, lambda_k=0.0)), ("lambda_s 0, lambda_k 0.20", dict(TRUE, lambda_s=0.0, lambda_k=0.20))]
    out = []
    for name, truth in cases:
        c = dict(primary=0, moderation=0, contradiction=0, naive=0)
        for _ in range(reps):
            pop = draw_population(n_dyads, rng, truth)
            y = simulate(pop, ("A", "B"), truth, rng)
            f = fit_separate(pop, y, "M_full")
            d = decision(f)
            for k in ("primary", "moderation", "contradiction"):
                c[k] += d[k]
            c["naive"] += d["moderation"] and f["lambda_s"] >= 0 and f["lambda_k"] >= 0   # the rule requiring both estimates nonnegative
        out.append((name, {k: v / reps for k, v in c.items()}))
    return out


# ------------------------------------------------------------------ study 2: model recovery
TRUTHS = {
    "M_gamma": dict(TRUE, lambda_s=0.0, lambda_k=0.0, mu=0.0),
    "M_mu": dict(TRUE, lambda_s=0.0, lambda_k=0.0),
    "M_lambda": dict(TRUE, mu=0.0),
    "M_full": dict(TRUE),
}


def study_model_recovery(n_dyads=60, reps=500, seed=SEED + 2):
    rng = np.random.default_rng(seed)
    conf_bic = {t: {m: 0 for m in MODELS} for t in MODELS}
    conf_cv = {t: {m: 0 for m in MODELS} for t in MODELS}
    for t in MODELS:
        for _ in range(reps):
            pop = draw_population(n_dyads, rng, TRUTHS[t])
            y = simulate(pop, ("A", "B"), TRUTHS[t], rng)
            scores, cvs = {}, {}
            for m in MODELS:
                parts_w, parts_p, parts_q, p = stacked_design(pop, y, m)
                _, _, ll = fit_joint_ml([parts_w, parts_p, parts_q], p)
                scores[m] = bic(ll, p + 3, 2 * pop["n"])
                cvs[m] = predictive_logscore(pop, y, m, rng=rng)
            conf_bic[t][min(scores, key=scores.get)] += 1
            conf_cv[t][max(cvs, key=cvs.get)] += 1
    norm = lambda c: {t: {m: c[t][m] / reps for m in MODELS} for t in MODELS}
    return norm(conf_bic), norm(conf_cv)


# ------------------------------------------------------------------ study 3: the withheld rule set, dyads held out
def study_withheld(n_dyads=60, reps=500, seed=SEED + 3, folds=6):
    """Fit on A and B for the training dyads; for the held-out dyads predict each participant's relative change in
    effort from A to the withheld rule set C from their premeasured profiles alone (the lambdas fitted on others, the
    condition effect gamma_C, which A and B cannot identify, removed by centring within the test set). The truth is
    M_lambda, then M_full. The comparison: the same prediction with no individual differences (the rivals' prediction)."""
    rng = np.random.default_rng(seed)
    out = {}
    for t in ("M_lambda", "M_full"):
        rmse = {"norm models": [], "rivals": []}
        for _ in range(reps):
            pop = draw_population(n_dyads, rng, TRUTHS[t])
            y = simulate(pop, ("A", "B", "C"), TRUTHS[t], rng)
            dA, shA = mismatch(pop, "A", measured=True)
            dC, shC = mismatch(pop, "C", measured=True)
            order = rng.permutation(n_dyads)
            fold_of = np.empty(n_dyads, dtype=int)
            for f, chunk in enumerate(np.array_split(order, folds)):
                fold_of[chunk] = f
            person_fold = fold_of[pop["dyad"]]
            err_m, err_0 = [], []
            for f in range(folds):
                tr, te = person_fold != f, person_fold == f
                Xw, dy, _, _ = design(pop, y, "M_lambda")
                bw, _, _ = ols_cluster(Xw[tr], dy[tr], pop["dyad"][tr])
                actual = (y["C"] - y["A"])[te]
                actual = actual - actual.mean()
                pred = bw[1] * (dC - dA)[te] + bw[2] * (shC - shA)[te]
                pred = pred - pred.mean()
                err_m.append(actual - pred); err_0.append(actual)
            rmse["norm models"].append(math.sqrt(np.mean(np.concatenate(err_m) ** 2)))
            rmse["rivals"].append(math.sqrt(np.mean(np.concatenate(err_0) ** 2)))
        out[t] = {k: (float(np.mean(v)), float(np.std(v, ddof=1))) for k, v in rmse.items()}
    return out


# ------------------------------------------------------------------ study 4: the reversal arithmetic
def study_reversal(n_dyads=20000, seed=SEED + 4):
    rng = np.random.default_rng(seed)
    pop = draw_population(n_dyads, rng)
    aut = pop["group"] == "aut"
    res = {}
    for rule in ("A", "B", "C"):
        d_s, sh = mismatch(pop, rule)
        m = TRUE["lambda_s"] * d_s + TRUE["lambda_k"] * sh
        dM = m[aut].mean() - m[~aut].mean()
        res[rule] = dict(dM=dM, G=TRUE["delta_a"] + dM, mean_ds_aut=d_s[aut].mean(), mean_ds_non=d_s[~aut].mean(),
                         mean_sh_aut=sh[aut].mean(), mean_sh_non=sh[~aut].mean())
    return res


# ------------------------------------------------------------------ study 5: robustness
SCENARIOS = [
    ("as generated", {}, TRUE),
    ("profiles and codings measured with error", {"meas_err": True}, TRUE),
    ("smaller mismatch effects (halved)", {}, dict(TRUE, lambda_s=0.30, lambda_k=0.40)),
    ("baselines correlated with profiles and partner distance", {"corr_base": True}, TRUE),
    ("unequal residual variances (0.6 under A, 1.0 under B)", {"uneq_var": True}, TRUE),
    ("style and competence correlated within person", {"corr_pred": True}, TRUE),
    ("all five departures together", {"meas_err": True, "corr_base": True, "uneq_var": True, "corr_pred": True},
     dict(TRUE, lambda_s=0.30, lambda_k=0.40)),
]


def study_robustness(n_dyads=60, reps=300, seed=SEED + 7):
    rng = np.random.default_rng(seed)
    z = stats.norm.ppf(0.975)
    out = []
    for name, dep, truth in SCENARIOS:
        est = {p: [] for p in ("gamma", "lambda_s", "lambda_k", "mu")}
        cover = {p: 0 for p in est}
        joint = 0
        bic_lambda = 0
        for _ in range(reps):
            pop = draw_population(n_dyads, rng, truth, dep)
            y = simulate(pop, ("A", "B"), truth, rng)
            f = fit_separate(pop, y, "M_full")
            joint += f["p_joint"] < 0.05
            for p in est:
                est[p].append(f[p])
                cover[p] += abs(f[p] - truth[p]) <= z * f["se_" + p]
            scores = {}
            for m in MODELS:
                pw_, pp_, pq_, p_ = stacked_design(pop, y, m)
                _, _, ll = fit_joint_ml([pw_, pp_, pq_], p_)
                scores[m] = bic(ll, p_ + 3, 2 * pop["n"])
            bic_lambda += min(scores, key=scores.get) in ("M_lambda", "M_full")
        row = dict(name=name, truth=truth, joint=joint / reps, bic_norm=bic_lambda / reps)
        for p in est:
            e = np.array(est[p])
            row[p] = dict(bias=e.mean() - truth[p], sd=e.std(ddof=1), coverage=cover[p] / reps)
        out.append(row)
    return out


# ------------------------------------------------------------------ figures
def fig_recovery(rec, path):
    fig, axes = plt.subplots(1, 4, figsize=(9.0, 2.9))
    names = {"gamma": r"$\gamma$", "lambda_s": r"$\lambda_s$", "lambda_k": r"$\lambda_k$", "mu": r"$\mu$"}
    for ax, p in zip(axes, ("gamma", "lambda_s", "lambda_k", "mu")):
        d = rec[p]["draws"]
        ax.hist(d, bins=40, color="#2a78d6", alpha=0.85, edgecolor="white", linewidth=0.3)
        ax.set_ylim(0, ax.get_ylim()[1] * 1.45)
        ax.axvline(rec[p]["truth"], ymax=0.62, color="#0b0b0b", linewidth=1.2)
        ax.set_title(names[p], fontsize=11, pad=8)
        ax.set_yticks([])
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.tick_params(labelsize=8)
        ax.text(0.02, 0.95, f"bias {rec[p]['bias']:+.3f}\nSD {rec[p]['sd']:.3f}\ncoverage {100*rec[p]['coverage']:.1f}%",
                transform=ax.transAxes, fontsize=7.5, va="top", color="#52514e")
    fig.suptitle("Sampling distributions of the estimates over 1,000 simulated studies (60 dyads); the line marks the true value",
                 fontsize=9, color="#0b0b0b")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def fig_power(pw, pw_q, pw_qe, pw_0, path):
    sizes = sorted(pw)
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    series = [("joint", r"joint test of $\lambda_s, \lambda_k$ at the generating effects", "#2a78d6", "-", pw),
              ("joint", r"joint test at a quarter of the effects", "#2a78d6", "--", pw_q),
              ("joint", r"joint test at a quarter of the effects, with measurement error", "#2a78d6", ":", pw_qe),
              ("gamma", r"$\gamma$ (general effect)", "#eb6834", "-", pw),
              ("mu", r"$\mu$ (partner mismatch)", "#1baf7a", "-", pw),
              ("equivalence", r"equivalence tests at the smallest effects, truth $M_\gamma$", "#eda100", "-.", pw_0)]
    for key, label, color, ls, src in series:
        ys = [100 * src[n][key] for n in sizes]
        ax.plot(sizes, ys, color=color, linewidth=2, marker="o", markersize=4, label=label, linestyle=ls)
    ax.axhline(80, color="#c3c2b7", linewidth=0.8, linestyle="--")
    ax.text(sizes[0], 81.5, "80%", fontsize=8, color="#52514e")
    ax.set_xlabel("mixed dyads in the crossover", fontsize=9)
    ax.set_ylabel("power, 5% test (%)", fontsize=9)
    ax.set_ylim(0, 103)
    ax.set_xlim(sizes[0] - 2, sizes[-1] + 2)
    ax.set_title("Power at the simulation's parameters (400 simulated studies per point)", fontsize=9.5)
    ax.tick_params(labelsize=8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.legend(fontsize=7.5, frameon=False, loc="lower center", ncol=2)
    fig.tight_layout(rect=(0, 0.14, 1, 1))
    fig.savefig(path)
    plt.close(fig)


def fig_confusion(conf_bic, conf_cv, path):
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 4.0))
    short = {"M_gamma": r"$M_\gamma$", "M_mu": r"$M_\mu$", "M_lambda": r"$M_\lambda$", "M_full": r"$M_{\rm full}$"}
    for ax, conf, title in zip(axes, (conf_bic, conf_cv), ("selected by BIC", "selected by the dyad-held-out predictive score")):
        M = np.array([[conf[t][m] for m in MODELS] for t in MODELS])
        ax.imshow(M, cmap="Blues", vmin=0, vmax=1)
        ax.set_xticks(range(4)); ax.set_yticks(range(4))
        ax.set_xticklabels([short[m] for m in MODELS], fontsize=10)
        ax.set_yticklabels([short[m] for m in MODELS], fontsize=10)
        ax.set_xlabel(title, fontsize=9); ax.set_ylabel("generating model", fontsize=9)
        for i in range(4):
            for j in range(4):
                ax.text(j, i, f"{100*M[i,j]:.0f}%", ha="center", va="center", fontsize=9,
                        color="white" if M[i, j] > 0.55 else "#0b0b0b")
        for s in ("top", "right", "left", "bottom"):
            ax.spines[s].set_visible(False)
    fig.suptitle("Model recovery (500 simulated studies per row, 60 dyads)", fontsize=9.5)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def fig_signature(path, n_dyads=60, seed=SEED + 5):
    """The P2 signature in one simulated study under M_lambda and under M_gamma: within-person effort change against
    the change in premeasured mismatch, combined with the generating weights, fixed before the data."""
    rng = np.random.default_rng(seed)
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.4), sharey=True)
    for ax, t, title in zip(axes, ("M_lambda", "M_gamma"), ("truth: norm mismatch ($M_\\lambda$)", "truth: general benefit ($M_\\gamma$)")):
        pop = draw_population(n_dyads, rng, TRUTHS[t])
        y = simulate(pop, ("A", "B"), TRUTHS[t], rng)
        dA, shA = mismatch(pop, "A"); dB, shB = mismatch(pop, "B")
        x = TRUE["lambda_s"] * (dB - dA) + TRUE["lambda_k"] * (shB - shA)   # the premeasured change, weights fixed in advance
        dy = y["B"] - y["A"]
        aut = pop["group"] == "aut"
        ax.scatter(x[aut], dy[aut], s=18, color="#2a78d6", label="autistic participant", edgecolor="white", linewidth=0.4)
        ax.scatter(x[~aut], dy[~aut], s=18, color="#eb6834", marker="s", label="non-autistic participant", edgecolor="white", linewidth=0.4)
        b = np.polyfit(x, dy, 1)
        xs = np.linspace(x.min(), x.max(), 50)
        ax.plot(xs, np.polyval(b, xs), color="#0b0b0b", linewidth=1.2)
        ax.axhline(0, color="#c3c2b7", linewidth=0.8)
        ax.set_title(title, fontsize=9.5)
        ax.set_xlabel("change in premeasured mismatch, A to B", fontsize=8)
        ax.tick_params(labelsize=8)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.text(0.03, 0.04, f"slope {b[0]:.2f}", transform=ax.transAxes, fontsize=8, color="#52514e")
    axes[0].set_ylabel("change in effort, A to B", fontsize=8.5)
    axes[0].legend(fontsize=8, frameon=False, loc="upper left")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.text(0.5, 0.01, "both axes in the model's cost units; the mismatch is combined with weights fixed before the data (the generating values)",
             ha="center", va="bottom", fontsize=7.5, color="#52514e")
    fig.savefig(path)
    plt.close(fig)


def fig_reversal(path):
    """G(n1) against the norm-induced reduction R = Delta M(n0) - Delta M(n1), for a baseline gap Delta a = 3 and a
    starting mismatch contribution of +2: at R = 2 the gap equals Delta a, it closes at R = G(n0) = 5, and it reverses
    only past that."""
    da, m0 = 3.0, 2.0
    G0 = da + m0
    R = np.linspace(0, 8, 400)
    G1 = G0 - R
    fig, ax = plt.subplots(figsize=(6.0, 3.4))
    ax.plot(R, G1, color="#2a78d6", linewidth=2)
    ax.axhline(0, color="#c3c2b7", linewidth=0.8)
    ax.axvline(G0, color="#0b0b0b", linewidth=1.0, linestyle="--")
    ax.axvline(da, color="#52514e", linewidth=1.0, linestyle=":")
    ax.scatter([4.0], [1.0], s=40, color="#eb6834", zorder=3)
    ax.annotate("mismatch $+2 \\to -2$:\nreduction 4, gap 5 $\\to$ 1,\nno reversal", xy=(4.0, 1.0), xytext=(0.3, -2.6), fontsize=8,
                arrowprops=dict(arrowstyle="-", color="#52514e", linewidth=0.8))
    ax.text(da + 0.08, 3.9, "reduction $= \\Delta a$", fontsize=8, color="#52514e")
    ax.text(G0 + 0.08, 2.4, "reduction $= G(n_0)$:\nthe reversal point", fontsize=8, color="#0b0b0b")
    ax.set_xlabel("norm-induced reduction of the gap, $\\Delta M(n_0) - \\Delta M(n_1)$", fontsize=9)
    ax.set_ylabel("gap under the new norms, $G(n_1)$", fontsize=9)
    ax.set_title("The reversal condition (P3), with $\\Delta a = 3$ and $\\Delta M(n_0) = +2$", fontsize=9.5)
    ax.tick_params(labelsize=8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


# ------------------------------------------------------------------ main
def main(outdir):
    t0 = time.time()
    print("norm_cost_sim.py 1.5; numpy", np.__version__)
    print("true parameters:", {k: v for k, v in TRUE.items()})
    print("rule sets:", {k: dict(s_star=v["s_star"].tolist(), theta=v["theta"].tolist(), w=v["w"].tolist()) for k, v in RULE_SETS.items()})
    print("=" * 100)
    print("1. PARAMETER RECOVERY (M_full fitted; 60 mixed dyads, 1,000 replications)")
    rec = study_recovery()
    for p in ("gamma", "lambda_s", "lambda_k", "mu"):
        r = rec[p]
        print(f"   {p:9s} truth {r['truth']:+.3f}  mean {r['mean']:+.4f}  bias {r['bias']:+.4f}  SD {r['sd']:.4f}  "
              f"RMSE {r['rmse']:.4f}  95% coverage {100*r['coverage']:.1f}%  power (two-sided 5%) {100*r['power']:.1f}%")
    print(f"   the joint Wald test of (lambda_s, lambda_k), 5%: power {100*rec['joint_power']:.1f}%; the preregistered primary "
          f"decision (joint rejection, at least one lambda positive one-sided, no sign contradiction): {100*rec['primary_power']:.1f}%")
    print("   the decision rule at the boundary of the parameter space (60 dyads, 1,000 replications each): success rate;")
    print("   the joint test's rejection rate; the rate of a sign contradiction; and, for comparison, the rate of the rule")
    print("   that requires both estimates nonnegative")
    for name, c in study_boundary():
        print(f"      {name:26s}: primary {100*c['primary']:5.1f}%  moderation {100*c['moderation']:5.1f}%  "
              f"contradiction {100*c['contradiction']:4.1f}%  both-nonnegative rule {100*c['naive']:5.1f}%")
    t1 = study_type1()
    print(f"   false-positive rates when the truth is M_gamma: lambda_s {100*t1['lambda_s']:.1f}%, lambda_k {100*t1['lambda_k']:.1f}%, "
          f"either {100*t1['either']:.1f}%, joint test {100*t1['joint']:.1f}%, primary decision {100*t1['primary']:.1f}%")
    print(f"   power of the equivalence tests (both 90% intervals within +/- SESOI, SESOI {SESOI['lambda_s']}, {SESOI['lambda_k']}) when the "
          f"truth is M_gamma: {100*t1['equivalence']:.1f}%")
    fig_recovery(rec, f"{outdir}/fig_recovery.pdf")
    pw = study_power()
    print("   power against the number of dyads (400 replications per size):")
    for n in sorted(pw):
        print(f"      {n:4d} dyads: " + "  ".join(f"{p} {100*pw[n][p]:5.1f}%" for p in ("joint", "primary", "gamma", "lambda_s", "lambda_k", "mu")))
    null = dict(TRUE, lambda_s=0.0, lambda_k=0.0, mu=0.0)
    pw_0 = study_power(truth=null, seed=SEED + 10)
    print("   when the truth is M_gamma: the primary decision's false-positive rate and the equivalence tests' power, by dyads")
    for n in sorted(pw_0):
        print(f"      {n:4d} dyads: primary {100*pw_0[n]['primary']:5.1f}%  equivalence {100*pw_0[n]['equivalence']:5.1f}%")
    quarter = dict(TRUE, lambda_s=0.15, lambda_k=0.20)
    pw_q = study_power(truth=quarter, seed=SEED + 8)
    pw_qe = study_power(truth=quarter, seed=SEED + 9, dep={"meas_err": True})
    print("   at a quarter of the mismatch effects (lambda_s 0.15, lambda_k 0.20), without and with measurement error in the")
    print("   profiles and codings: the joint test's power, the primary decision's, and the two lambdas' two-sided power")
    for n in sorted(pw_q):
        print(f"      {n:4d} dyads: joint {100*pw_q[n]['joint']:5.1f}% / {100*pw_qe[n]['joint']:5.1f}%; primary {100*pw_q[n]['primary']:5.1f}% / "
              f"{100*pw_qe[n]['primary']:5.1f}%; lambda_s {100*pw_q[n]['lambda_s']:5.1f}% / "
              f"{100*pw_qe[n]['lambda_s']:5.1f}%; lambda_k {100*pw_q[n]['lambda_k']:5.1f}% / {100*pw_qe[n]['lambda_k']:5.1f}%")
    fig_power(pw, pw_q, pw_qe, pw_0, f"{outdir}/fig_power.pdf")
    print("=" * 100)
    print("2. MODEL RECOVERY (500 replications per generating model; rows generating, columns selected), by BIC on the")
    print("   exact likelihood (the dyad effect's covariance carried by the within-dyad rotation; n = 2N observations)")
    print("   and by the dyad-held-out predictive log score (six folds)")
    conf_bic, conf_cv = study_model_recovery()
    for label, conf in (("BIC", conf_bic), ("held-out score", conf_cv)):
        print(f"   {label}:" + " " * (14 - len(label)) + "".join(f"{m:>12s}" for m in MODELS))
        for t in MODELS:
            print(f"   {t:14s}" + "".join(f"{100*conf[t][m]:11.1f}%" for m in MODELS))
    fig_confusion(conf_bic, conf_cv, f"{outdir}/fig_confusion.pdf")
    print("=" * 100)
    print("3. THE WITHHELD RULE SET C, DYADS HELD OUT: RMSE of the relative A-to-C effort change predicted for held-out")
    print("   participants from their premeasured profiles (the lambdas fitted on the other dyads), against the rivals'")
    print("   prediction of no individual differences (mean, SD over 500); the noise in an individual's observed change")
    print(f"   is sqrt(2) sigma_e = {math.sqrt(2) * TRUE['sigma_e']:.3f}")
    wh = study_withheld()
    for t in wh:
        print(f"   truth {t}: " + "; ".join(f"{m} {wh[t][m][0]:.3f} ({wh[t][m][1]:.3f})" for m in wh[t]))
    print("=" * 100)
    print("4. THE GROUP GAP under each rule set at the true parameters (20,000 dyads): Delta M and G = Delta a + Delta M")
    rv = study_reversal()
    for rule in ("A", "B", "C"):
        r = rv[rule]
        print(f"   rule set {rule}: mean style mismatch aut {r['mean_ds_aut']:.3f} non {r['mean_ds_non']:.3f}; mean shortfall aut "
              f"{r['mean_sh_aut']:.3f} non {r['mean_sh_non']:.3f}; Delta M {r['dM']:+.3f}; G {r['G']:+.3f}")
    red = rv["A"]["dM"] - rv["B"]["dM"]
    print(f"   from A to B the norm-induced reduction is {red:.3f} against G(A) = {rv['A']['G']:.3f}: "
          f"{'reversal' if red > rv['A']['G'] else 'no reversal'} (P3); -Delta M(B) = {-rv['B']['dM']:.3f} against Delta a = {TRUE['delta_a']:.3f}")
    print("   the worked example of P3: Delta a = 3, Delta M from +2 to -2: reduction 4 > Delta a but < G(n0) = 5; the gap goes 5 -> 1")
    fig_signature(f"{outdir}/fig_signature.pdf")
    fig_reversal(f"{outdir}/fig_reversal.pdf")
    print("=" * 100)
    print("5. ROBUSTNESS (60 dyads, 300 replications per scenario; M_full fitted by the separate within and between fits):")
    print("   bias and 95% coverage of each estimate, the power of the primary joint test, and the share of studies in")
    print("   which BIC selected a model with the norm terms")
    rb = study_robustness()
    for row in rb:
        print(f"   {row['name']} (lambda_s {row['truth']['lambda_s']:.2f}, lambda_k {row['truth']['lambda_k']:.2f}):")
        print("      " + "  ".join(f"{p} bias {row[p]['bias']:+.3f} cov {100*row[p]['coverage']:.0f}%" for p in ("gamma", "lambda_s", "lambda_k", "mu")))
        print(f"      joint test power {100*row['joint']:.1f}%; BIC selects a norm model {100*row['bic_norm']:.1f}%")
    print(f"done in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
