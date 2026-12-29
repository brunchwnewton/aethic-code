#!/usr/bin/env python3
"""The lanes sum as a single exponential with a stochastic base (fourth note, Section 'The lanes sum').
Deterministic facts (example tree of lane_tree_coupling.py):
 (1) H = sum_v c_v (by origin: the sum of exponentials) = sum_a S_a (by absorption: the lanes sum).
 (2) d log H / dx = -rho_hat, rho_hat = sum_a (S_a/H) rho_a, the stated-share-weighted anatomy; so H(x) = H(0) b_x^x exactly,
     b_x = exp(-(1/x) int_0^x rho_hat).
 (3) d rho_hat / dx = -Var_c(rho_eff) + <d rho_eff/dx, c>/H  (selection + resolution drift), checked by finite differences.
Stochastic model (quenched resolutions): per window tau, lane v shows a signature with probability r_v(P_v) given the realized
pools of its children; its content renders at the anatomy of its first resolved ancestor (itself included). The deterministic
model is the mean field. We measure (a) the law of the realized base b_x, (b) E[H] against the deterministic H, (c) bimodality
of b_x when a lane sits at its separatrix (rho_B1 = -0.3, c_B1 = c*)."""
import importlib.util, math, random, statistics
spec = importlib.util.spec_from_file_location("ltc", "lane_tree_coupling.py"); ltc = importlib.util.module_from_spec(spec); spec.loader.exec_module(ltc)
random.seed(7)
m, tau = ltc.m, ltc.tau

def stated(c, rho):
    P, r = ltc.pools(c)
    S = {v: (1.0 if v == "root" else r[v]) * P[v] for v in ltc.nodes}
    H = sum(c.values())
    return P, r, S, H, sum(rho[a] * S[a] for a in ltc.nodes) / H

def det_run(c0, rho, dt, T):
    saved = ltc.rho; ltc.rho = rho
    c = dict(c0); out = []
    for i in range(int(round(T / dt)) + 1):
        P, r, S, H, rh = stated(c, rho); out.append((i * dt, H, rh, dict(c)))
        c = {v: c[v] * math.exp(-m * ltc.rho_eff(v, r) * dt) for v in c}
    ltc.rho = saved
    return out

# (1)-(2): the two sums and the exact single exponential
rho = dict(ltc.rho)
out = det_run(ltc.c0, rho, 0.01, 40.0)
P, r, S, H, rh = stated(ltc.c0, rho)
print(f"(1) H = sum c_v = {H:.6f} = sum S_a = {sum(S.values()):.6f};  internal-node (jointness) share = {(S['root']+S['A']+S['B'])/H:.3f}, leaf share = {(S['A1']+S['A2']+S['B1'])/H:.3f}")
print(f"(2) rho_hat(0) = stated-share-weighted anatomy = {rh:.6f};  <rho,S>/H = {sum(rho[a]*S[a] for a in ltc.nodes)/H:.6f};  min/max rho = {min(rho.values())}/{max(rho.values())}")
# check d log H/dx = -rho_hat along the trajectory and the exact base
for t_q in (0.0, 5.0, 20.0, 40.0):
    i = int(t_q / 0.01)
    if 0 < i < len(out) - 1:
        dlogH = (math.log(out[i+1][1]) - math.log(out[i-1][1])) / 0.02
        print(f"    x={t_q:4.0f}: d log H/dx = {dlogH:.5f}  -rho_hat = {-out[i][2]:.5f}", end="")
    else:
        print(f"    x={t_q:4.0f}:", end="")
    if t_q > 0:
        integ = sum(o[2] for o in out[:i]) * 0.01
        b = math.exp(-integ / t_q)
        print(f"   b_x = {b:.5f}, H(0) b_x^x = {out[0][1]*b**t_q:.4e} vs H(x) = {out[i][1]:.4e}   rho_hat(x) = {out[i][2]:.4f}")
    else:
        print()

# (3) drift of rho_hat: selection + resolution drift
def rho_hat_of(c): return stated(c, rho)[4]
c = dict(ltc.c0); P, r, S, H, rh = stated(c, rho)
reff = {v: ltc.rho_eff(v, r) for v in ltc.nodes}
var_c = sum(c[v] * (reff[v] - rh)**2 for v in ltc.nodes) / H
# resolution drift: d rho_eff(v)/dx = sum_u d rho_eff(v)/dc_u * cdot_u, cdot_u = -m rho_eff(u) c_u, by finite differences
eps = 1e-6; drift = 0.0
for v in ltc.nodes:
    for u in ltc.nodes:
        cp = dict(c); cp[u] += eps; cm = dict(c); cm[u] -= eps
        _, rp, _, _, _ = stated(cp, rho); _, rm, _, _, _ = stated(cm, rho)
        dre = (ltc.rho_eff(v, rp) - ltc.rho_eff(v, rm)) / (2 * eps)
        drift += c[v] * dre * (-m * reff[u] * c[u])
drift /= H
num = (out[2][2] - out[0][2]) / 0.02
print(f"(3) d rho_hat/dx numerical = {num:.6f}   -Var_c(rho_eff) = {-var_c:.6f}   resolution drift = {drift:.6f}   sum = {-var_c + drift:.6f}")

# stochastic model
def quenched_step(c, rho, rng):
    """One window of length tau with realized resolutions; returns new contents and the realized anatomy per node."""
    P, R = {}, {}
    for v in ltc.postorder("root"):
        P[v] = c[v] + sum((1 - R[u]) * P[u] for u in ltc.tree.get(v, []))
        R[v] = 1 if v == "root" else (1 if rng.random() < 1 - math.exp(-ltc.d[v] * tau * P[v]) else 0)
    ra = {}
    for v in ltc.nodes:
        cur = v
        while R[cur] == 0: cur = ltc.parent[cur]
        ra[v] = rho[cur]
    return {v: c[v] * math.exp(-m * ra[v] * tau) for v in c}, ra, R

def quenched_run(c0, rho, T, rng):
    c = dict(c0); Hs = [sum(c.values())]
    for k in range(int(T / tau)):
        c, ra, R = quenched_step(c, rho, rng); Hs.append(sum(c.values()))
    return Hs

N = 2000; T = 40.0
rng = random.Random(11)
runs = [quenched_run(ltc.c0, rho, T, rng) for _ in range(N)]
det_coarse = det_run(ltc.c0, rho, tau, T)          # deterministic with the same window
print(f"(a) quenched model, {N} realizations, windows tau={tau}:")
for x in (10, 20, 40):
    bs = [(run[x] / run[0]) ** (1 / x) for run in runs]
    Hx = [run[x] for run in runs]
    EH = statistics.mean(Hx); Hdet = det_coarse[x][1]
    bdet = (Hdet / det_coarse[0][1]) ** (1 / x)
    ann = -math.log(EH / runs[0][0]) / x
    print(f"    x={x:3d}: b_x mean {statistics.mean(bs):.4f} sd {statistics.pstdev(bs):.4f} [deterministic b_x {bdet:.4f}]   "
          f"E[H] = {EH:.3e} vs det H = {Hdet:.3e};  annealed anatomy -log(E[H]/H0)/x = {ann:.4f}  vs det -log(H/H0)/x = {-math.log(Hdet/det_coarse[0][1])/x:.4f}")

# (c) bimodality at the separatrix: rho_B1 = -0.3, c_B1 at c*
rho_w = dict(rho); rho_w["B1"] = -0.3
c_w = dict(ltc.c0)
# separatrix for B1 under parent B (third note): r* = rho_eff(B)/(rho_eff(B) - rho_B1), c* = -log(1-r*)/(d tau), with rho_eff(B) at the configuration
def c_star(c):
    saved = ltc.rho; ltc.rho = rho_w
    P, r = ltc.pools(c); reB = ltc.rho_eff("B", r); ltc.rho = saved
    rs = reB / (reB - rho_w["B1"]); return -math.log(1 - rs) / (ltc.d["B1"] * tau), rs, reB
cs, rs, reB = c_star(c_w)
# iterate once since rho_eff(B) depends weakly on c_B1 through the pool
c_w["B1"] = cs; cs, rs, reB = c_star(c_w); c_w["B1"] = cs
print(f"(c) separatrix: rho_eff(B) = {reB:.4f}, r* = {rs:.4f}, c* = {cs:.4f} (crossover h_x = {1/(ltc.d['B1']*tau):.2f})")
for label, cB1 in (("at c*", cs), ("0.8 c*", 0.8 * cs), ("1.25 c*", 1.25 * cs)):
    cc = dict(c_w); cc["B1"] = cB1
    rng = random.Random(5)
    runs_w = [quenched_run(cc, rho_w, T, rng) for _ in range(N)]
    det_w = det_run(cc, rho_w, tau, T)
    x = 40
    bs = [(run[x] / run[0]) ** (1 / x) for run in runs_w]
    grow = sum(1 for b in bs if b > 1.0) / N
    lo = [b for b in bs if b <= 1.0]; hi = [b for b in bs if b > 1.0]
    print(f"    c_B1 = {label:7s}: P(b_40 > 1) = {grow:.3f};  quiet mode b = {statistics.mean(lo):.4f} (sd {statistics.pstdev(lo):.4f}, n={len(lo)})"
          + (f";  growing mode b = {statistics.mean(hi):.4f} (sd {statistics.pstdev(hi):.4f}, n={len(hi)})" if hi else "")
          + f";  deterministic b_40 = {(det_w[x][1]/det_w[0][1])**(1/x):.4f}")
try:
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 3, figsize=(13, 3.8))
    xs = [o[0] for o in out]
    ax[0].plot(xs, [o[2] for o in out], "k", label=r"$\hat\rho(x)$: stated-share-weighted anatomy")
    ax[0].axhline(rho["root"], ls=":", c="k", lw=0.8); ax[0].text(30, rho["root"] * 1.05, r"$\rho_{root}$", fontsize=8)
    ax[0].set_xlabel("x"); ax[0].set_ylabel(r"$\hat\rho$"); ax[0].legend(fontsize=7)
    bs20 = [(run[20] / run[0]) ** (1 / 20) for run in runs]; bs40 = [(run[40] / run[0]) ** (1 / 40) for run in runs]
    ax[1].hist(bs20, bins=40, alpha=0.6, label=r"$b_{20}$"); ax[1].hist(bs40, bins=40, alpha=0.6, label=r"$b_{40}$")
    ax[1].axvline(math.exp(-rho["root"]), ls=":", c="k", lw=0.8); ax[1].text(math.exp(-rho["root"]) * 1.003, ax[1].get_ylim()[1] * 0.9, r"$e^{-\rho_{root}}$", fontsize=8)
    ax[1].set_xlabel("realized base $b_x$"); ax[1].set_ylabel("realizations"); ax[1].legend(fontsize=7)
    cc = dict(c_w); rng = random.Random(5)
    runs_w = [quenched_run(cc, rho_w, T, rng) for _ in range(N)]
    bsw = [(run[40] / run[0]) ** (1 / 40) for run in runs_w]
    ax[2].hist(bsw, bins=60, color="C3", alpha=0.7)
    ax[2].axvline(1.0, ls=":", c="k", lw=0.8)
    ax[2].set_xlabel(r"realized base $b_{40}$, lane $B_1$ at its separatrix ($\rho_{B_1}=-0.3$)"); ax[2].set_ylabel("realizations")
    fig.tight_layout(); fig.savefig("stochastic_base.pdf"); fig.savefig("stochastic_base.png", dpi=130)
    print("figure written")
except Exception as e:
    print("no figure:", e)
