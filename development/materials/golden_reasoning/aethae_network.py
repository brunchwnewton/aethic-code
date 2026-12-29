#!/usr/bin/env python3
"""Checks for the subsubsection 'The internal hazard over Aethae' (R1158, Golden master).

Every identity stated there is checked numerically here; the numbers quoted in the text are printed.
Run: python3 aethae_network.py  (numpy only). Writes aethae_network.json beside itself.
"""
import itertools, json, math, os
import numpy as np
np.seterr(over="ignore")

rng = np.random.default_rng(20261201)
s2 = lambda z: np.sinh(z) ** 2
OUT = {}
def subsets(m, min_size=1):
    for k in range(min_size, m + 1):
        for T in itertools.combinations(range(m), k):
            yield T

# ---------- 1. the network of Aethae: cumulative and exclusive amplitudes under the product rule ----------
n_pts, m = 4000, 4
gamma = rng.uniform(0.5, 1.5, n_pts) / n_pts            # amplitude density times nu, on a discretized content
r = rng.beta(0.7, 0.9, (m, n_pts))                      # reading fractions r_j(omega)
r[3, : n_pts // 2] = 0.0                                # node 3 reads only half the content
def N_of(T): return float((gamma * np.prod(r[list(T)], axis=0)).sum()) if T else float(gamma.sum())
def f_of(Q):
    inQ = np.prod(r[list(Q)], axis=0) if Q else np.ones(n_pts)
    out = [k for k in range(m) if k not in Q]
    return inQ * (np.prod(1 - r[out], axis=0) if out else 1.0)
nuQ = {Q: float((gamma * f_of(Q)).sum()) for Q in subsets(m)}
err_cum = max(abs(N_of(T) - sum(v for Q, v in nuQ.items() if set(T) <= set(Q))) for T in subsets(m))
err_mob = max(abs(nuQ[Q] - sum((-1) ** (len(T) - len(Q)) * N_of(T) for T in subsets(m) if set(Q) <= set(T))) for Q in subsets(m))
read_total = float((gamma * (1 - np.prod(1 - r, axis=0))).sum())
OUT["cumulative_vs_exclusive_max_error"] = err_cum
OUT["moebius_max_error"] = err_mob
OUT["network_reads_total_error"] = abs(sum(nuQ.values()) - read_total)
# low connectivity bounds the joint terms
viol = 0
for Q in subsets(m, 2):
    for j, k in itertools.combinations(Q, 2):
        if nuQ[Q] > N_of(Q) + 1e-15 or N_of(Q) > N_of((j, k)) + 1e-15: viol += 1
edge_sum_err = max(abs(sum(v for Q, v in nuQ.items() if j in Q and k in Q) - N_of((j, k))) for j, k in itertools.combinations(range(m), 2))
OUT["connectivity_bound_violations"] = viol
OUT["edge_total_identity_max_error"] = edge_sum_err
# merging two nodes: r = r_i + r_j - r_i r_j
i, j = 0, 1
r_merge = r[i] + r[j] - r[i] * r[j]
mer_err = 0.0
for T in subsets(m):
    if i in T or j in T: continue
    rT = np.prod(r[list(T)], axis=0)
    lhs = float((gamma * r_merge * rT).sum())
    rhs = N_of((i,) + T) + N_of((j,) + T) - N_of((i, j) + T)
    mer_err = max(mer_err, abs(lhs - rhs))
OUT["merging_identity_max_error"] = mer_err

# ---------- 2. the hazard on the network, its interactions ----------
u = np.array([0.6, 1.1, 0.3, 0.9])
def h_net(uv, nus=nuQ):
    return sum(v * s2(np.mean(uv[list(Q)])) for Q, v in nus.items())
def mixed(T, uv, eps=1e-3):
    tot = 0.0
    for signs in itertools.product([1, -1], repeat=len(T)):
        w = uv.copy()
        for jj, sg in zip(T, signs): w[jj] += sg * eps
        tot += np.prod(signs) * h_net(w)
    return tot / (2 * eps) ** len(T)
def mixed_formula(T, uv):
    k = len(T); c = np.cosh if k % 2 == 0 else np.sinh
    return sum(v * np.prod([(1 / len(Q)) if jj in Q else 0.0 for jj in T]) * 2 ** (k - 1) * c(2 * np.mean(uv[list(Q)])) for Q, v in nuQ.items())
OUT["mixed_derivative_check"] = {str(T): [round(mixed(T, u), 6), round(mixed_formula(T, u), 6)] for T in [(0, 1), (0, 1, 2), (1, 2, 3)]}
# support: a network with no cluster holding {0,1,2} together has no order-three interaction among them
nu_cut = {Q: (0.0 if {0, 1, 2} <= set(Q) else v) for Q, v in nuQ.items()}
def mixed_cut(T, uv, eps=1e-3):
    tot = 0.0
    for signs in itertools.product([1, -1], repeat=len(T)):
        w = uv.copy()
        for jj, sg in zip(T, signs): w[jj] += sg * eps
        tot += np.prod(signs) * h_net(w, nu_cut)
    return tot / (2 * eps) ** len(T)
OUT["order3_interaction_without_cluster"] = mixed_cut((0, 1, 2), u)
OUT["order3_interaction_with_cluster"] = mixed((0, 1, 2), u)
# edges do not fix the clusters: three bits uniform on 8 points, or on the 4 points with b3 = b1 xor b2
pts8 = list(itertools.product([0, 1], repeat=3)); pts4 = [(a, b, a ^ b) for a in (0, 1) for b in (0, 1)]
def cum(pts, T): return sum(all(p[t] for t in T) for p in pts) / len(pts)
OUT["xor_example"] = {"singles": [cum(pts8, (0,)), cum(pts4, (0,))], "pairs": [cum(pts8, (0, 1)), cum(pts4, (0, 1)), cum(pts8, (1, 2)), cum(pts4, (1, 2))], "triple": [cum(pts8, (0, 1, 2)), cum(pts4, (0, 1, 2))]}

# ---------- 3. what the hazard depends on: load spectrum, gauge, no representative part, pairing ----------
lam = rng.gamma(2.0, 0.4, 200000); G = 3.0
OUT["spectrum_identity"] = [float(G * np.mean(s2(lam))), float(G * (np.mean(np.exp(2 * lam)) + np.mean(np.exp(-2 * lam))) / 4 - G / 2)]
# strength and anatomy as densities: rescaling both by c(omega) changes nothing, one alone does
xi = rng.uniform(0.5, 2.0, 1000); phi = rng.uniform(0.5, 2.0, 1000); c = rng.uniform(0.2, 5.0, 1000)
OUT["gauge"] = [float(np.mean(s2(xi / phi))), float(np.mean(s2((c * xi) / (c * phi)))), float(np.mean(s2((c * xi) / phi)))]
# two halves with the same readings and different hazards
OUT["same_readings_two_hazards"] = [float(0.5 * 2 * s2(1.0)), float(0.5 * (s2(3.0) + s2(1 / 3)))]
# pairing: exhaustive over permutations, n = 6
xs = np.sort(rng.uniform(0.5, 3.0, 6)); ts = np.sort(rng.uniform(0.5, 3.0, 6))
vals = {p: float(sum(s2(xs[k] / ts[p[k]]) for k in range(6))) for p in itertools.permutations(range(6))}
pmin = min(vals, key=vals.get); pmax = max(vals, key=vals.get)
OUT["pairing"] = {"argmin_is_increasing": pmin == tuple(range(6)), "argmax_is_decreasing": pmax == tuple(range(5, -1, -1)),
                  "min": vals[pmin], "max": vals[pmax]}
n = 100000; s_ = np.sort(rng.lognormal(0, .5, n)); a_ = np.sort(rng.lognormal(.5, .4, n))
OUT["pairing_lognormal"] = {"increasing": float(np.mean(s2(s_ / a_))), "independent": float(np.mean(s2(s_ / rng.permutation(a_)))), "decreasing": float(np.mean(s2(s_ / a_[::-1])))}

# ---------- 4. listening in at a cluster ----------
pi = np.array([0.25, 0.25, 0.25, 0.25]); x = 2.0; tau = np.array([2.0, 4.0, 3.0, 5.0]); nu_c = 1.3
rows = []
for big in [1, 10, 100, 1e4]:
    tv = tau.copy(); tv[0] *= big; uv = x / tv
    load = float(pi @ uv); shares = (pi * uv / load).tolist()
    term = nu_c * s2(load); dlogtau = -nu_c * pi[0] * uv[0] * np.sinh(2 * load)
    rows.append({"tau0_factor": big, "share_node0": shares[0], "shares_others": shares[1:], "term": float(term), "d_term_d_log_tau0": float(dlogtau),
                 "cluster_scalar": float(x / load)})
others = pi[1:] * (x / tau[1:]); OUT["listening_in"] = {"rows": rows, "limit_term": float(nu_c * s2(others.sum())),
    "limit_shares_others": (others / others.sum()).tolist(), "limit_cluster_scalar": float(1 / np.sum(pi[1:] / tau[1:]))}
# lower bound of the network hazard by what the partners carry
def hnet_u(uv): return h_net(uv)
lb = sum(v * s2(np.sum([uv_ for jj, uv_ in enumerate(u) if jj in Q and jj != 0]) / len(Q)) for Q, v in nuQ.items() if 0 in Q and len(Q) >= 2)
vals_lb = []
for f in [1.0, 0.1, 0.0]:
    uu = u.copy(); uu[0] *= f; vals_lb.append(float(hnet_u(uu)))
OUT["partner_lower_bound"] = {"bound": float(lb), "h_net_as_u0_falls": vals_lb}

# ---------- 5. grains of histories ----------
c_i = np.array([0.05, 0.2, 1.0]); p_i = np.array([0.3, 0.4, 0.3])
traj = []
for t in [0.0, 1.0, 5.0, 20.0, 80.0]:
    S = p_i * np.exp(-c_i * t); q = S / S.sum(); h = float(q @ c_i); var = float(q @ c_i ** 2 - h ** 2)
    traj.append({"t": t, "hazard": h, "minus_variance": -var})
dt = 1e-5; S = lambda t: float((p_i * np.exp(-c_i * t)).sum()); hz = lambda t: -(math.log(S(t + dt)) - math.log(S(t - dt))) / (2 * dt)
OUT["lindy_parent"] = {"trajectory": traj, "derivative_check_t5": [(hz(5 + 1e-3) - hz(5 - 1e-3)) / 2e-3, traj[2]["minus_variance"]]}
# a Cox model with two nodes: survival at a coarse and a fine grain
H, steps, Tend = 20000, 200, 4.0
dtt = Tend / steps
mu = np.array([0.6, 0.8]) + 0.3 * rng.standard_normal((H, 2)) * 0            # strengths' rates held
eta0 = rng.normal(0.0, 0.4, (H, 2))                                            # anatomy rates: blank, a prior per history
Lam = np.zeros(H); xs_ = np.zeros((H, 2)); ys_ = np.zeros((H, 2))
for k in range(steps):
    xs_ += mu * dtt; ys_ += eta0 * dtt + 0.2 * np.sqrt(dtt) * rng.standard_normal((H, 2))
    hz_ = 1.0 * (1 / np.cosh(xs_.sum(1))) ** 2 + 0.5 * s2(xs_[:, 0] / np.exp(ys_[:, 0])) + 0.5 * s2(xs_[:, 1] / np.exp(ys_[:, 1]))
    Lam += hz_ * dtt
surv = np.exp(-Lam); s_all = float(surv.mean())
def grain_stats(labels):
    cells = np.unique(labels); w = np.array([np.mean(labels == c_) for c_ in cells]); pm = np.array([surv[labels == c_].mean() for c_ in cells])
    var_res = float(w @ (pm - s_all) ** 2); unres = float(w @ (pm * (1 - pm)))
    return {"cells": int(len(cells)), "resolved_variance": var_res, "unresolved_noise": unres, "sum": var_res + unres}
g0 = np.zeros(H, int); g1 = (eta0[:, 0] > 0).astype(int); g2 = g1 * 2 + (eta0[:, 1] > 0).astype(int)
g3 = g2 * 4 + np.digitize(eta0[:, 0], [-0.4, 0.0, 0.4]) 
OUT["grains"] = {"survival": s_all, "bernoulli_variance": s_all * (1 - s_all), "coarse_to_fine": [grain_stats(g) for g in (g0, g1, g2, g3)]}
# tower property: the coarse cell's survival equals the weighted mean of its children's
cell = (g1 == 1); kids = [g2 == 2, g2 == 3]
OUT["tower_check"] = [float(surv[cell].mean()), float(sum(np.mean(kd) / np.mean(cell) * surv[kd].mean() for kd in kids))]

# ---------- 6. edges from the adversivity equilibrium: the pentagon and pentagram at n = 5 ----------
n5 = 5; W = np.zeros((n5, n5))
for a in range(n5):
    for b in range(n5):
        if a != b: W[a, b] = 1.0 if (b - a) % n5 in (1, 4) else -1.0
beta = n5 - 1
def adv_network(c2, c3, Nnode):
    N = {}
    for a in range(n5): N[(a,)] = Nnode
    for a, b in itertools.combinations(range(n5), 2): N[(a, b)] = c2 * abs(W[a, b])
    for a, b, d in itertools.combinations(range(n5), 3): N[(a, b, d)] = c3 * abs(W[a, b] * W[b, d] * W[d, a])
    nus = {}
    for Q in subsets(n5):
        nus[Q] = sum((-1) ** (len(T) - len(Q)) * N.get(T, 0.0) for T in subsets(n5) if set(Q) <= set(T))
    return N, nus
res = {}
for c2, c3, Nn in [(1.0, 0.25, 4.0), (1.0, 1 / 3, 4.0), (1.0, 0.4, 4.0), (1.0, 0.25, 3.5)]:
    N, nus = adv_network(c2, c3, Nn)
    res[f"c2={c2},c3={c3:.3f},Nnode={Nn}"] = {"min_exclusive": float(min(nus.values())), "edge_total_per_node": float(sum(N[tuple(sorted((0, b)))] for b in range(1, n5))),
                                          "budget": [float(np.abs(W[0]).sum()), beta]}
OUT["adversivity_edges"] = res

# ---------- 7. the effective term: listening as an absorbing walk on the network ----------
m7 = 6
Nedge = rng.uniform(0.0, 1.0, (m7, m7)); Nedge = (Nedge + Nedge.T) / 2; np.fill_diagonal(Nedge, 0.0)
Nedge[Nedge < 0.35] = 0.0                                                      # sparse connections
Pm = Nedge / Nedge.sum(1, keepdims=True)                                       # connectivity shares
a = rng.uniform(0.2, 2.0, m7); hx = 0.5
res_fn = lambda av: 1 - np.exp(-av / hx)
def effective(av, rfun=res_fn):
    R = np.diag(rfun(av)); return np.linalg.solve(np.eye(m7) - (np.eye(m7) - R) @ Pm, R @ av)
e = effective(a)
lim = []
for f in [1.0, 0.1, 0.01, 0.0]:
    av = a.copy(); av[0] *= f; ee = effective(av)
    lim.append({"a0": float(av[0]), "e0": float(ee[0]), "neighbour_average_of_e": float(Pm[0] @ ee), "r0": float(res_fn(av[0]))})
c_ext = rng.uniform(0.1, 1.0, m7); R = np.diag(res_fn(a))
pools = np.linalg.solve(np.eye(m7) - Pm.T @ (np.eye(m7) - R), c_ext); S = R @ pools
kap = 0.7; Kl = (1 - kap) * np.linalg.inv(np.eye(m7) - kap * Pm)
e_const = effective(a, rfun=lambda av: np.full_like(av, 1 - kap))
OUT["effective_term"] = {"within_range": bool(e.min() >= a.min() - 1e-12 and e.max() <= a.max() + 1e-12), "limit_as_a0_falls": lim,
    "conservation": [float(S.sum()), float(c_ext.sum())], "duality": [float(c_ext @ e), float(a @ S)],
    "constant_resolution_is_listening_max_error": float(np.abs(e_const - Kl @ a).max())}
# the tree case: the lane tree's effective anatomy, chain root <- A <- A1 with resolutions r
rv = {"A1": 0.4, "A": 0.3, "root": 1.0}; rho = {"A1": 1.0, "A": 0.2, "root": 0.3}
eff_chain = rv["A1"] * rho["A1"] + (1 - rv["A1"]) * (rv["A"] * rho["A"] + (1 - rv["A"]) * rho["root"])
order = ["A1", "A", "root"]; Pt = np.array([[0, 1, 0], [0, 0, 1], [0, 0, 1.0]]); Rt = np.diag([rv[k] for k in order])
et = np.linalg.solve(np.eye(3) - (np.eye(3) - Rt) @ Pt, Rt @ np.array([rho[k] for k in order]))
OUT["tree_case"] = [float(eff_chain), float(et[0])]
# with adversivity edges the connectivity shares are |w|/beta
Nadv = 1.0 * np.abs(W); Padv = Nadv / Nadv.sum(1, keepdims=True)
OUT["adversivity_shares_equal_abs_w_over_beta"] = float(np.abs(Padv - np.abs(W) / beta).max())

json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "aethae_network.json"), "w"), indent=1, default=float)
for k_, v_ in OUT.items(): print(k_, ":", v_)
