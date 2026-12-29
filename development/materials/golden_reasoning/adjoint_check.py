#!/usr/bin/env python3
"""Checks for the adjoint structure of the pooled lane tree (fourth note).
(1) Duality: sum_v c_v rho_eff(v) = sum_a rho_a S_a, with S_a = r_a P_a the stated amount at a.
(2) The aggregate rate: dH/dt = -m <rho, S> = -m <rho_eff, c>.
(3) Stationarity of the bilinear action L(c,P,phi,lambda) at the forward/backward recursions:
    L = sum_v c_v phi_v - sum_v r_v P_v rho_v + sum_v lambda_v (P_v - c_v - sum_{u in ch(v)} (1-r_u) P_u)
    dL/dlambda_v = 0 : forward recursion (pools);  dL/dP_v = 0 : backward recursion for lambda, lambda_v = r_v rho_v + (1-r_v) lambda_pa(v);
    dL/dc_v = 0 : phi_v = lambda_v, i.e. the multiplier of the pool constraint IS the effective anatomy (resolutions frozen).
(4) Quiet limit: as all contents -> 0, rho_eff(v) -> rho_root for every v.
(5) Marginal anatomy: with the resolutions responding, d<rho,S>/dc_v = lambda~_v, the backward recursion with the
    individuation term, lambda~_v = r_v rho_v + (1-r_v) lambda~_pa + r_v' P_v (rho_v - lambda~_pa); checked by finite differences.
(6) No potential with responding resolutions: d rho_eff(A1)/dc_A2 != d rho_eff(A2)/dc_A1 unless u_A1 = u_A2 (u = d tau P).
(7) A lane of positive anatomy whose marginal anatomy is negative (past its crossover, under a better foundation).
Uses the example tree of lane_tree_coupling.py."""
import importlib.util, math
spec = importlib.util.spec_from_file_location("ltc", "lane_tree_coupling.py"); ltc = importlib.util.module_from_spec(spec); spec.loader.exec_module(ltc)

def pairing(c, rho=None):
    rho = rho or ltc.rho
    P, r = ltc.pools(c)
    return sum(rho[a] * (1.0 if a == "root" else r[a]) * P[a] for a in ltc.nodes)

c = dict(ltc.c0)
P, r = ltc.pools(c)
S = {v: (1.0 if v == "root" else r[v]) * P[v] for v in ltc.nodes}
lhs = sum(c[v] * ltc.rho_eff(v, r) for v in ltc.nodes)
rhs = sum(ltc.rho[a] * S[a] for a in ltc.nodes)
print(f"(1) duality  <rho_eff, c> = {lhs:.6f}   <rho, S> = {rhs:.6f}   diff = {abs(lhs-rhs):.2e}")
c2, _, _ = ltc.step(c)
dH = (sum(c2.values()) - sum(c.values())) / ltc.dt
print(f"(2) dH/dt numerical = {dH:.6f}   -m<rho,S> = {-ltc.m*rhs:.6f}")
lam = {}
order = ["root", "A", "B", "A1", "A2", "B1"]
for v in order:
    lam[v] = ltc.rho[v] if v == "root" else r[v]*ltc.rho[v] + (1-r[v])*lam[ltc.parent[v]]
print("(3) multiplier lambda_v vs rho_eff(v):", {v: (round(lam[v],6), round(ltc.rho_eff(v, r),6)) for v in order})
for scale in (1.0, 1e-1, 1e-2, 1e-3, 1e-4):
    cq = {v: scale*ltc.c0[v] for v in ltc.nodes}; Pq, rq = ltc.pools(cq)
    print(f"(4) contents x{scale:g}: rho_eff = " + ", ".join(f"{v}:{ltc.rho_eff(v, rq):.3f}" for v in ("A1","A2","B1")) + f"   (rho_root={ltc.rho['root']})")

# (5) marginal anatomy: finite difference of the pairing vs the backward recursion with the individuation term
def marginal(c):
    P, r = ltc.pools(c)
    lamt = {}
    for v in order:
        if v == "root":
            lamt[v] = ltc.rho["root"]; continue
        rp = ltc.d[v] * ltc.tau * math.exp(-ltc.d[v] * ltc.tau * P[v])          # r_v'(P_v)
        lp = lamt[ltc.parent[v]]
        lamt[v] = r[v]*ltc.rho[v] + (1-r[v])*lp + rp*P[v]*(ltc.rho[v] - lp)
    return lamt
eps = 1e-6
lamt = marginal(c)
print("(5) marginal anatomy d<rho,S>/dc_v: finite difference vs recursion with individuation term")
for v in order:
    cp = dict(c); cp[v] += eps; cm = dict(c); cm[v] -= eps
    fd = (pairing(cp) - pairing(cm)) / (2*eps)
    print(f"    {v:4s}  fd = {fd:.6f}   recursion = {lamt[v]:.6f}   average rho_eff = {ltc.rho_eff(v, r):.6f}")

# (6) asymmetry of the cross-derivatives of the average anatomy (siblings A1, A2)
def rho_eff_of(v, c):
    P, r = ltc.pools(c); return ltc.rho_eff(v, r)
def cross(v, u, c):
    cp = dict(c); cp[u] += eps; cm = dict(c); cm[u] -= eps
    return (rho_eff_of(v, cp) - rho_eff_of(v, cm)) / (2*eps)
u1, u2 = ltc.d["A1"]*ltc.tau*P["A1"], ltc.d["A2"]*ltc.tau*P["A2"]
print(f"(6) d rho_eff(A1)/dc_A2 = {cross('A1','A2',c):.6f}   d rho_eff(A2)/dc_A1 = {cross('A2','A1',c):.6f}   (u_A1 = {u1:.2f}, u_A2 = {u2:.2f})")
ceq = dict(c); ceq["A2"] = c["A1"]
Peq, _ = ltc.pools(ceq)
print(f"    with c_A2 = c_A1 (u equal): {cross('A1','A2',ceq):.6f} vs {cross('A2','A1',ceq):.6f}")

# (7) positive anatomy, negative marginal anatomy
rho7 = dict(ltc.rho); rho7["A2"] = 0.02
saved = ltc.rho; ltc.rho = rho7
c7 = dict(ltc.c0); c7["A2"] = 2.0 / (ltc.d["A2"] * ltc.tau)      # u_A2 = 2, past the crossover
lam7 = marginal(c7); P7, r7 = ltc.pools(c7)
cp = dict(c7); cp["A2"] += eps; cm = dict(c7); cm["A2"] -= eps
fd7 = (pairing(cp) - pairing(cm)) / (2*eps)
print(f"(7) rho_A2 = {rho7['A2']} > 0, u_A2 = {ltc.d['A2']*ltc.tau*P7['A2']:.2f}: marginal anatomy of A2 = {lam7['A2']:.6f} (fd {fd7:.6f}) < 0;"
      f" average rho_eff(A2) = {ltc.rho_eff('A2', r7):.6f} > 0; foundation lambda~_A = {lam7['A']:.6f}")
ltc.rho = saved
