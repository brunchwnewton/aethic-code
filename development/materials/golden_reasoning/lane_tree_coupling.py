#!/usr/bin/env python3
"""The lane tree with pooled resolution: cross-lane baselines, effective anatomy, and the aggregate.

Nodes v carry personal content c_v (event rate of v's own mode). Resolution of a node from its parent:
    r_v = 1 - exp(-d_v * tau * P_v),  P_v = c_v + sum_{u in children(v)} (1 - r_u) P_u   (the pool v presents),
with r_root = 1. Stated amount at v: S_v = r_v P_v.  No double counting: sum_v S_v = sum_v c_v = H_int.
A lane's baseline is its parent's pool, B_i = P_parent(i): the mass it cannot be separated from.
Rendering: a node's content decays at its effective anatomy, the resolution-weighted mix up its ancestor chain,
    rho_eff(v) = r_v rho_v + (1 - r_v) r_p rho_p + (1 - r_v)(1 - r_p) r_g rho_g + ... + prod(1 - r) rho_root,
    d log c_v / dt = -m rho_eff(v).
Tree used here:  root -> {A, B};  A -> {A1, A2};  B -> {B1}.
"""
import math

m = 1.0; tau = 1.0; dt = 0.01; T = 40.0
tree = {"root": ["A", "B"], "A": ["A1", "A2"], "B": ["B1"]}
parent = {u: v for v, us in tree.items() for u in us}
nodes = ["root", "A", "B", "A1", "A2", "B1"]
d = {"A": 10.0, "B": 10.0, "A1": 10.0, "A2": 10.0, "B1": 10.0}           # signature probabilities (x window)
rho = {"root": 0.3, "A": 0.2, "B": 0.05, "A1": 1.0, "A2": 0.1, "B1": 0.5}  # anatomies
c0  = {"root": 0.01, "A": 0.02, "B": 0.01, "A1": 0.5, "A2": 0.05, "B1": 0.2}

def postorder(v):
    for u in tree.get(v, []):
        yield from postorder(u)
    yield v

def pools(c):
    P, r = {}, {}
    for v in postorder("root"):
        P[v] = c[v] + sum((1 - r[u]) * P[u] for u in tree.get(v, []))
        r[v] = 1.0 if v == "root" else 1 - math.exp(-d[v] * tau * P[v])
    return P, r

def rho_eff(v, r):
    w, acc, cur = 1.0, 0.0, v
    while True:
        acc += w * (r[cur] if cur != "root" else 1.0) * rho[cur]
        if cur == "root": return acc
        w *= (1 - r[cur]); cur = parent[cur]

def step(c):
    P, r = pools(c)
    return {v: c[v] * math.exp(-m * rho_eff(v, r) * dt) for v in c}, P, r

def main():
    c = dict(c0); rows = []
    for i in range(int(T / dt) + 1):
        P, r = pools(c)
        S = {v: (1.0 if v == "root" else r[v]) * P[v] for v in nodes}
        H = sum(c.values()); stated = sum(S.values())
        rows.append((i * dt, dict(c), dict(P), dict(r), {v: rho_eff(v, r) for v in nodes}, H, stated))
        c, _, _ = step(c)
    print("no-double-counting check: max |sum stated - sum contents| =",
          f"{max(abs(row[6] - row[5]) for row in rows):.2e}")
    print("\n  t    c_A1     c_A2     c_B1     P_A (A1's baseline)  rho_eff(A1)  rho_eff(A2)  rho_eff(B1)   H_int     e^{-rho_root x} fit")
    for t_q in (0, 2, 5, 10, 20, 30, 40):
        row = rows[int(t_q / dt)]; t, c_, P_, r_, re_, H, _ = row
        print(f"{t:4.0f}  {c_['A1']:.2e} {c_['A2']:.2e} {c_['B1']:.2e}   {P_['A']:.2e}            {re_['A1']:.3f}        {re_['A2']:.3f}        {re_['B1']:.3f}     {H:.2e}")
    # asymptotic rate of the aggregate vs rho_root
    H20, H40 = rows[int(20 / dt)][5], rows[int(40 / dt)][5]
    print(f"\naggregate decay rate between t=20 and t=40: {-(math.log(H40) - math.log(H20)) / 20:.3f}  (rho_root = {rho['root']})")
    # cross-lane coupling: A1's baseline as a function of A2's content, everything else frozen at t=0
    print("\ncross-lane coupling: A1's baseline P_A as A2's content varies (others at t=0):")
    print("  c_A2     (1-r_A2) c_A2    P_A")
    for cA2 in (0.0, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0):
        cc = dict(c0); cc["A2"] = cA2; P, r = pools(cc)
        print(f"  {cA2:5.2f}    {(1 - r['A2']) * cA2:.4f}          {P['A']:.4f}")
    hx = 1 / (d["A2"] * tau)
    print(f"  maximum of the muffled contribution at c = h_x = {hx:.2f}, value h_x/e = {hx / math.e:.4f}")
    # the weakest link: an unfavorable lane that stays resolved
    rho["B1"] = -0.3; c = dict(c0); Hs = []
    for i in range(int(T / dt) + 1):
        Hs.append(sum(c.values())); c, _, _ = step(c)
    print(f"\nweakest link (rho_B1 = -0.3, resolved): H_int(0) = {Hs[0]:.2e}, H_int(40) = {Hs[-1]:.2e}  -> divergence")
    rho["B1"] = 0.5
    try:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 3, figsize=(13, 3.8))
        ts = [row[0] for row in rows]
        for v, col in (("A1", "C0"), ("A2", "C1"), ("B1", "C2"), ("A", "C3"), ("root", "C4")):
            ax[0].semilogy(ts, [row[1][v] for row in rows], c=col, label=f"$c_{{{v}}}$")
        ax[0].semilogy(ts, [row[5] for row in rows], "k", lw=2, label="$H_{int}$")
        ax[0].semilogy(ts, [rows[int(20/dt)][5] * math.exp(-rho["root"] * m * (t - 20)) for t in ts], "k:", lw=0.8, label="$\\propto e^{-\\rho_{root} x}$")
        ax[0].set_xlabel("t"); ax[0].set_ylabel("contents and total"); ax[0].legend(fontsize=6.5, ncol=2)
        for v, col in (("A1", "C0"), ("A2", "C1"), ("B1", "C2")):
            ax[1].plot(ts, [row[4][v] for row in rows], c=col, label=f"$\\rho_{{eff}}({v})$")
        ax[1].axhline(rho["root"], ls=":", c="k", lw=0.8); ax[1].text(T*0.75, rho["root"]*1.08, "$\\rho_{root}$", fontsize=8)
        ax[1].set_xlabel("t"); ax[1].set_ylabel("effective anatomy"); ax[1].legend(fontsize=7)
        cs = [i * 0.005 for i in range(1, 401)]
        ax[2].plot(cs, [cc * math.exp(-d["A2"] * tau * cc) for cc in cs], label="$(1-r_2)\\,c_2$: lane 2's muffled contribution to lane 1's baseline")
        ax[2].axvline(hx, ls=":", c="k", lw=0.8); ax[2].text(hx*1.1, hx/math.e*0.95, "$h_\\times$", fontsize=8)
        ax[2].set_xlabel("$c_2$"); ax[2].set_ylabel("contribution"); ax[2].legend(fontsize=6.5)
        fig.tight_layout(); fig.savefig("lane_tree_coupling.pdf"); fig.savefig("lane_tree_coupling.png", dpi=130)
        print("figure written")
    except Exception as e:
        print("no figure:", e)

if __name__ == "__main__":
    main()
