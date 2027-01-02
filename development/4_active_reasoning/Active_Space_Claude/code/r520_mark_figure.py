#!/usr/bin/env python3
"""Draws fig_mark.png, one photon and a mark of its level (round R1526, Claude Opus 5.6).
Needs numpy, scipy, matplotlib. Run: python3 r520_mark_figure.py [folder]"""
import math, sys, pathlib
import numpy as np
from scipy.optimize import minimize
r = 0.5; rho = math.atanh(r); S = math.sinh(2 * rho); C = math.cosh(2 * rho)
tP = lambda c: math.tanh(math.asinh(c * S) / 2)                      # selected by the null lines
tE = lambda c: math.tanh(math.atanh(c * S / C) / 2)                  # least energy
# the same by a search over all references, from the chances of the null lines at T0
gx, gw = np.polynomial.legendre.leggauss(40); gx = (gx + 1) / 2; gw = gw / 2; na = 48; an = 2 * np.pi * np.arange(na) / na
X, A, B = np.meshgrid(gx, an, an, indexing='ij'); w = (gw[:, None, None] / na ** 2 * np.ones_like(X)).ravel()
Z = np.stack([(np.sqrt(X) * np.exp(1j * A)).ravel(), (np.sqrt(1 - X) * np.exp(1j * B)).ravel(), np.ones(X.size, complex)], 1); J = np.array([1, 1, -1.0])
def factor(x): T = np.append(x, 1) / math.sqrt(1 - np.vdot(x, x).real); return np.abs(Z.conj() @ (J * T)) ** 2
def search(cost):
    def obj(v): x = v[:2] + 1j * v[2:]; n = np.linalg.norm(v); return cost(factor(x * (math.tanh(n) / n if n > 1e-12 else 1)))
    v = minimize(obj, np.array([0.02, 0.01, -0.01, 0.015]), method='BFGS', options=dict(gtol=1e-10)).x; n = np.linalg.norm(v); return (v[:2] + 1j * v[2:]) * math.tanh(n) / n
up, dn = factor(np.array([r, 0j])), factor(np.array([-r, 0j])); cs = [0.1, 0.25, 0.4, 0.5, 0.6, 0.75, 0.9]; dots = []
for c in cs:
    P = (1 + c) / 2 / up ** 2 + (1 - c) / 2 / dn ** 2; G = 2 * ((1 + c) / 2 / up ** 3 + (1 - c) / 2 / dn ** 3)
    a, b = search(lambda D: w @ (P * np.log(D))), search(lambda D: w @ (G * D)); dots.append((a[0].real, b[0].real)); assert abs(a[1]) + abs(b[1]) + abs(a[0].imag) + abs(b[0].imag) < 1e-5
q = ((1 - r * r) / (1 + r * r)) ** 3
print('c, place selected by the null lines, place of least energy, and the two laws:')
for c, (a, b) in zip(cs, dots): print('%.2f  %.4f  %.4f   %.4f  %.4f' % (c, a, b, tP(c), tE(c)))
print('chances of even and odd: %.3f %.3f' % ((1 + q) / 2, (1 - q) / 2), '| greatest error of the search %.0e' % max(max(abs(a - tP(c)), abs(b - tE(c))) for c, (a, b) in zip(cs, dots)))

# ---- drawing
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLUE, RED, GREEN, GRAY = '#0072B2', '#C04F15', '#1B7F5C', '#6B6B6B'
def draw(letter):
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(6.55, 2.3), gridspec_kw=dict(width_ratios=[1.25, 1, 1], wspace=.2)); fig.subplots_adjust(left=.075, right=.995, bottom=.19, top=.9)
    x = np.linspace(0, 1, 200)
    a.plot(x, [tP(t) for t in x], color=BLUE, lw=1.6); a.plot(x, [tE(t) for t in x], color=RED, lw=1.6, ls=(0, (5, 1.6)))
    a.plot(cs, [d[0] for d in dots], 'o', color=BLUE, ms=4); a.plot(cs, [d[1] for d in dots], 's', color=RED, ms=3.8)
    a.set_xlim(-.02, 1.03); a.set_ylim(-.015, .53); a.set_xticks([0, .25, .5, .75, 1]); a.set_xticklabels(['0', '', '0.5', '', '1']); a.set_yticks([0, .1, .2, .3, .4, .5]); a.set_yticklabels(['$T_0$', '0.1', '0.2', '0.3', '0.4', '$T$'])
    a.set_xlabel('overlap of the two marks, $c$'); a.set_ylabel('place of the reference'); a.set_title('Nobody reads the mark')
    a.text(.25, .375, 'selected by\nthe null lines', color=BLUE, ha='center', va='center', fontsize=8); a.text(.78, .17, 'least energy', color=RED, ha='center', va='center', fontsize=8)
    th = np.linspace(0, 2 * np.pi, 200)
    for ax, title in ((b, 'Even or odd?'), (c, 'Sum or difference?')):
        ax.plot(np.cos(th), np.sin(th), color='black', lw=.9); ax.plot([-1, 1], [0, 0], color='#B8B8B8', lw=.8, zorder=0); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.08, 1.08); ax.set_ylim(-1.1, 1.1); ax.set_title(title)
    ring = dict(marker='o', ls='', mfc='white', mec=GRAY, ms=5, mew=1); full = dict(marker='o', ls='', color=GREEN, ms=6.5)
    b.plot([-r, r], [0, 0], **ring); b.plot([0], [0], **full); c.plot([0], [0], **ring); c.plot([-r, r], [0, 0], **full)
    for ax in (b, c):
        ax.text(r, -.14, '$T$', ha='center', va='top', fontsize=8); ax.text(0, -.14, '$T_0$', ha='center', va='top', fontsize=8); ax.text(-r, -.14, "$T^-$", ha='center', va='top', fontsize=8)
    b.text(0, .13, 'both outcomes', color=GREEN, ha='center', va='bottom', fontsize=8); b.text(0, -.6, 'even 0.61\nodd 0.39', color=GREEN, ha='center', va='center', fontsize=8)
    c.text(r, .13, 'sum', color=GREEN, ha='center', va='bottom', fontsize=8); c.text(-r, .13, 'difference', color=GREEN, ha='center', va='bottom', fontsize=8); c.text(0, -.6, 'one half each', color=GREEN, ha='center', va='center', fontsize=8)
    for ax, l in ((a, 'a'), (b, 'b'), (c, 'c')): letter(ax, l)
    return fig

if __name__ == '__main__':
    plt.rcParams.update({'font.size': 8, 'axes.labelsize': 9, 'axes.titlesize': 9, 'axes.titlelocation': 'left', 'xtick.labelsize': 7, 'ytick.labelsize': 7, 'axes.spines.top': False, 'axes.spines.right': False, 'savefig.dpi': 400, 'savefig.bbox': 'tight'})
    fig = draw(lambda ax, l: ax.text(-.12 if l == 'a' else -.03, 1.02, l, transform=ax.transAxes, fontsize=10, fontweight='bold', ha='right', va='bottom'))
    fig.savefig(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.') / 'fig_mark.png')
