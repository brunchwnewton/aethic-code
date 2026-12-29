#!/usr/bin/env python3
"""Figures for the Temporal Accordance Principle (long Nexic paper, Section "The Temporal Accordance Principle").

Run from the directory holding 3_Nexic_Reasoning.tex:

    python3 temporal_accordance_figures.py

It writes three figures into Nexic_Img/ (created if missing), each as PDF and PNG:

    Nexic_Img/temporal_accordance_families   example laws and their double-edged hazards
    Nexic_Img/temporal_accordance_chain      Strong Accordance on a chain of counterfactual factors
    Nexic_Img/temporal_accordance_nearness   where the actual time sits under exponential falloff

and prints the checks the text of the subsection quotes. Needs numpy and matplotlib only.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = "Nexic_Img"
os.makedirs(OUT, exist_ok=True)
COLORS = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#7F7F7F", "#7F7F7F"]
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.alpha": 0.25, "grid.linewidth": 0.5})


def cumtrapz(y, x):
    """Cumulative trapezoid integral of y over x, starting at 0."""
    out = np.zeros_like(y)
    out[1:] = np.cumsum(0.5 * (y[1:] + y[:-1]) * np.diff(x))
    return out


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"), dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {OUT}/{name}.pdf and .png")


# ---------------------------------------------------------------- example laws
# A wide grid, so that the plotted window (|t - t*| <= 6) is free of truncation effects.
t = np.linspace(-40.0, 40.0, 160001)
i0 = int(np.argmin(np.abs(t)))   # the actual time t* = 0


def law_from_density(p):
    """Normalize a density on the grid; return (F, F')."""
    F = cumtrapz(p, t)
    total = F[-1]
    return F / total, p / total


def law_from_hazard(f, lam=0.5):
    """The logistic representation: F = 1 / (1 + exp(-int_{t*}^t f) (1/lam - 1))."""
    I = cumtrapz(f, t)
    I -= I[i0]
    F = 1.0 / (1.0 + np.exp(-I) * (1.0 / lam - 1.0))
    return F, np.gradient(F, t)


families = [
    ("Logistic law: D constant, equal to 1", law_from_density(1.0 / np.cosh(t / 2.0) ** 2), "-"),
    ("Hyperbolic: exp(-b sqrt(1 + (t/a)^2)), a = 0.5, b = 0.75",
     law_from_density(np.exp(-0.75 * np.sqrt(1.0 + (t / 0.5) ** 2))), "-"),
    ("Concave drop: exp(-(1 + (t/0.5)^2)^0.3)", law_from_density(np.exp(-(1.0 + (t / 0.5) ** 2) ** 0.3)), "-"),
    ("Floor and bump, asymmetric: D = 0.5 + 1.5 exp(-t^2/2), F(t*) = 0.3",
     law_from_hazard(0.5 + 1.5 * np.exp(-t ** 2 / 2.0), lam=0.3), "-"),
    ("Normal law: fails, D unbounded", law_from_density(np.exp(-t ** 2 / 2.0)), "--"),
    ("Hyperbolic, top too wide: a = 2, b = 3: fails", law_from_density(np.exp(-3.0 * np.sqrt(1.0 + (t / 2.0) ** 2))), ":"),
]

fig, (axa, axb) = plt.subplots(1, 2, figsize=(12, 4.6))
print("Double-edged hazard D = F'/(F(1-F)) of the example laws, on |t - t*| <= 6:")
with np.errstate(divide="ignore", invalid="ignore"):
    for (name, (F, p), ls), col in zip(families, COLORS):
        D = p / (F * (1.0 - F))
        win = (F > 1e-12) & (F < 1 - 1e-12) & (np.abs(t) <= 6)
        axa.semilogy(t[win], p[win], ls, color=col, lw=2, label=name)
        axb.plot(t[win], D[win], ls, color=col, lw=2, label=name)
        k = int(np.argmax(np.where(win, D, -np.inf)))
        kd = int(np.argmax(np.where(win, p, -np.inf)))
        print(f"  {name}: F(t*) = {F[i0]:.3f}, D(t*) = {D[i0]:.3f}, largest D at t - t* = {t[k]:+.2f} (value {D[k]:.3f}),"
              f" density greatest at t - t* = {t[kd]:+.2f}")
axa.set(xlabel="t - t*", ylabel="conditioned density F'(t)", ylim=(1e-6, 2), title="(a) Conditioned laws of the event's time")
axb.set(xlabel="t - t*", ylabel="D(t)", ylim=(0, 4.5), title="(b) Their double-edged hazards")
axb.axvline(0, color="k", lw=0.6)
axa.legend(fontsize=7.5, frameon=False, loc="lower center")
fig.tight_layout()
save(fig, "temporal_accordance_families")

# ---------------------------------------------------------------- the chain of factors
# Each factor lowers the conditioned density by X orders of magnitude. For the picture the
# drops are independent and uniform on [0, M], the flat spread of the High-Contrast Earth
# Hypothesis taken as a model: median and mean M/2. Factors accrue at rate rho per unit of
# displacement, the factor in progress counted in proportion, so the curves are continuous.
rng = np.random.default_rng(20261215)
M, rho, trials = 3.0, 1.0, 4000
dist = np.linspace(0.0, 20.0, 401)
nc = rho * dist
k = np.minimum(np.floor(nc).astype(int), int(np.ceil(nc.max())) - 1)
draws = rng.uniform(0.0, M, size=(trials, int(np.ceil(nc.max()))))
cums = np.concatenate([np.zeros((trials, 1)), np.cumsum(draws, axis=1)], axis=1)
sims = cums[:, k] + (nc - k) * draws[:, k]
n = nc
lo, med, hi = np.percentile(sims, [5, 50, 95], axis=0)
hoeffding = n * M / 2.0 - M * np.sqrt(n * np.log(20.0) / 2.0)   # informative where positive
frac = np.mean(sims >= hoeffding - 1e-12, axis=0)
pos = hoeffding > 0
print(f"Chain, M = {M}, one factor per unit time: median drop after 20 factors {med[-1]:.2f} orders "
      f"(n M / 2 = {20 * M / 2:.1f}); Hoeffding 95% guarantee {hoeffding[-1]:.2f}; "
      f"share of simulated chains meeting it, least over distances: {frac[n > 0].min():.3f}")
fig, ax = plt.subplots(figsize=(7.5, 4.6))
ax.fill_between(dist, -lo, -hi, color=COLORS[0], alpha=0.2, label="5 to 95 percent of simulated chains")
ax.plot(dist, -med, color=COLORS[0], lw=2, label="median drop, about n M / 2 orders")
ax.plot(dist[pos], -hoeffding[pos], "--", color=COLORS[1], lw=2, label="Hoeffding guarantee, 95 percent")
ax.set(xlabel="|t - t*|  (one factor per unit)", ylabel="log10 q(t) / q(t*)",
       title=f"Strong Accordance on a chain of factors, M = {M:g}")
ax.legend(fontsize=8.5, frameon=False, loc="lower left")
fig.tight_layout()
save(fig, "temporal_accordance_chain")

# ---------------------------------------------------------------- where the time sits
sigma, t_opt = 2.0, 0.8
tt = np.linspace(-8.0, 8.0, 32001)
pi = np.exp(-tt ** 2 / (2.0 * sigma ** 2))
fig, ax = plt.subplots(figsize=(7.5, 4.6))
ax.plot(tt, pi / np.trapezoid(pi, tt), "--", color=COLORS[4], lw=2, label=f"dating law of our Aethus, spread {sigma:g}")
print("Nearness: Pr[|t - t_opt| > r] against exp(-c r), dating spread 2:")
# The productivity falls smoothly, as exp(-c sqrt(a^2 + u^2)) with a = 0.5 / c: rate c far from
# the optimum, flat at it, and between exp(-c(|u| + a)) and exp(-c |u|) up to a constant.
for c, col in zip([0.5, 2.0, 8.0], [COLORS[2], COLORS[3], COLORS[0]]):
    a_c = 0.5 / c
    q = pi * np.exp(-c * np.sqrt(a_c ** 2 + (tt - t_opt) ** 2))
    q /= np.trapezoid(q, tt)
    ax.plot(tt, q, color=col, lw=2, label=f"conditioned on the target, falloff rate c = {c:g}")
    r = 1.0 / c * np.array([1.0, 2.0, 3.0])
    tail = [np.trapezoid(np.where(np.abs(tt - t_opt) > ri, q, 0.0), tt) for ri in r]
    print(f"  c = {c:g}: r = 1/c, 2/c, 3/c gives " + ", ".join(f"{x:.3f}" for x in tail)
          + "; exp(-c r) = " + ", ".join(f"{np.exp(-c * ri):.3f}" for ri in r))
ax.axvline(t_opt, color="k", lw=0.6)
ax.text(t_opt + 0.15, 2.0, "optimum", fontsize=9)
ax.set(xlabel="t", ylabel="density", xlim=(-6, 6), ylim=(0, 5.2), title="Where the actual time sits")
ax.legend(fontsize=8.5, frameon=False, loc="upper left")
fig.tight_layout()
save(fig, "temporal_accordance_nearness")
