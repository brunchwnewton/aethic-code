#!/usr/bin/env python3
"""Lanes as record classes: two lanes under a clade, with hazard-dependent resolution.

Event hazards: jointness h_J (events individuated only to the clade), lane post-branch hazards h_1, h_2.
Total H_C = h_J + h_1 + h_2 is a partition sum (no double counting).
Resolution of lane i over a record window tau with per-event signature probability d_i:
    r_i = 1 - exp(-d_i * tau * h_i)         (probability the window carries a lane-i-individuating record)
Rendered dynamics (anatomy acts on stated attributes): with credit x = m t,
    d log h_i / dt = -m [ r_i rho_i + (1 - r_i) rho_C ],      d log h_J / dt = -m rho_C .
Below the crossover h_x = 1/(d tau) the lane dissolves into the clade and moves at the clade's response.
"""
import math

m = 1.0; tau = 1.0
d1 = d2 = 10.0            # signature probability per event, times window: crossover h_x = 1/(d tau) = 0.1
rho_1 = 1.0               # lane 1 favorable and strongly addressed
rho_2 = 0.1               # lane 2 weakly addressed
hJ0, h10, h20 = 0.02, 0.5, 0.05
dt = 0.01; T = 30.0

def run(rho_C):
    hJ, h1, h2 = hJ0, h10, h20
    out = []
    for i in range(int(T/dt) + 1):
        t = i*dt
        r1 = 1 - math.exp(-d1*tau*h1); r2 = 1 - math.exp(-d2*tau*h2)
        H = hJ + h1 + h2
        stated1, stated2 = r1*h1, r2*h2
        clade_carried = hJ + (1-r1)*h1 + (1-r2)*h2      # what the clade node states
        share2 = h2 / (h1 + h2 + hJ)                    # lane 2's share of the clade readout
        out.append((t, hJ, h1, h2, H, r1, r2, stated1, stated2, clade_carried, share2))
        hJ *= math.exp(-m*rho_C*dt)
        h1 *= math.exp(-m*(r1*rho_1 + (1-r1)*rho_C)*dt)
        h2 *= math.exp(-m*(r2*rho_2 + (1-r2)*rho_C)*dt)
    return out

def main():
    hx = 1/(d1*tau)
    print(f"crossover h_x = 1/(d tau) = {hx:.3f}")
    for rho_C in (0.0, 0.3):
        out = run(rho_C)
        print(f"\nrho_C = {rho_C}")
        print("   t     h_J      h_1      h_2      H_C      r_1    r_2   stated1  stated2  clade-carried  share2")
        for t_q in (0, 2, 4, 6, 10, 20, 30):
            row = out[int(t_q/dt)]
            print(f"{row[0]:5.1f}  {row[1]:.2e} {row[2]:.2e} {row[3]:.2e} {row[4]:.2e}  {row[5]:.3f}  {row[6]:.3f}  {row[7]:.2e} {row[8]:.2e}   {row[9]:.2e}     {row[10]:.3f}")
        # the naive double count: summing each unresolved lane as if it were the clade total
        row = out[int(20/dt)]
        naive = row[4] + (1-row[5])*row[4] + (1-row[6])*row[4]
        print(f"naive 'sum of lane estimates' at t=20, each unresolved lane read as the clade total: {naive:.2e} vs true H_C {row[4]:.2e}")
    try:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 3, figsize=(13, 3.8))
        for rho_C, ls in ((0.0, "-"), (0.3, "--")):
            out = run(rho_C); ts = [r[0] for r in out]
            ax[0].semilogy(ts, [r[2] for r in out], ls, c="C0", label=f"$h_1$, $\\rho_C={rho_C}$")
            ax[0].semilogy(ts, [r[3] for r in out], ls, c="C1", label=f"$h_2$, $\\rho_C={rho_C}$")
            ax[0].semilogy(ts, [r[1] for r in out], ls, c="C2", label=f"$h_J$, $\\rho_C={rho_C}$")
            ax[1].plot(ts, [r[5] for r in out], ls, c="C0", label=f"$r_1$, $\\rho_C={rho_C}$")
            ax[1].plot(ts, [r[6] for r in out], ls, c="C1", label=f"$r_2$, $\\rho_C={rho_C}$")
            ax[2].plot(ts, [r[10] for r in out], ls, c="C1", label=f"lane-2 share of clade readout, $\\rho_C={rho_C}$")
        ax[0].axhline(hx, ls=":", c="k", lw=0.8); ax[0].text(T*0.72, hx*1.2, "$h_\\times=1/(d\\tau)$", fontsize=8)
        ax[0].set_xlabel("t"); ax[0].set_ylabel("hazards"); ax[0].legend(fontsize=6.5, ncol=2)
        ax[1].set_xlabel("t"); ax[1].set_ylabel("resolution $r_i$"); ax[1].legend(fontsize=7)
        ax[2].set_xlabel("t"); ax[2].set_ylabel("$h_2/H_C$"); ax[2].legend(fontsize=7); ax[2].set_ylim(0, 1)
        fig.tight_layout(); fig.savefig("resolution_tree.pdf"); fig.savefig("resolution_tree.png", dpi=130)
        print("figure written")
    except Exception as e:
        print("no figure:", e)

if __name__ == "__main__":
    main()
