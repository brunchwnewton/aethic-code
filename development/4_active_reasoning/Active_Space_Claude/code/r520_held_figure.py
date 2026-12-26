#!/usr/bin/env python3
"""r520 -- the figures of the paper "Unitarity in Response to Records" (active_held): the clocks that held events leave, one network at four amounts held, and the
edges of a hole that several copies share.

Usage:  python r520_held_figure.py CLOCKS.png NETWORK.png EDGES.png        (NumPy, SciPy, Matplotlib)
"""
import sys

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

INK, SOFT, BLUE, RED, GREEN = '#222222', '#8A8A8A', '#0072B2', '#C04F15', '#1B7F5C'
PT = 8.5
style = {'font.size': PT, 'axes.titlesize': PT + .5, 'axes.linewidth': .8, 'savefig.dpi': 400}


def conformal(t, x):
    u, v = np.arctan(t - x), np.arctan(t + x)
    return v - u, u + v                                                              # across, up


def held(ax, x, y, s=30):
    ax.scatter([x], [y], s=s, color=INK, zorder=6, linewidths=0)


def unheld(ax, x, y, s=26):
    ax.scatter([x], [y], s=s, facecolor='white', edgecolor=INK, zorder=6, linewidths=1.0)


def arrow(ax, x, y, i, color, size=7):
    ax.annotate('', (x[i + 1], y[i + 1]), (x[i], y[i]), arrowprops=dict(arrowstyle='-|>', color=color, lw=0, mutation_scale=size, shrinkA=0, shrinkB=0), zorder=5)


def frame(ax, title, letter):
    ax.set_aspect('equal'); ax.axis('off')
    ax.set_title(title, loc='left', pad=5, x=.09, color=INK)
    ax.text(.0, 1.0, letter, transform=ax.transAxes, fontweight='bold', fontsize=PT + 1.5, va='bottom', ha='left', color=INK)


def diamond(ax):
    h = np.pi / 1
    ax.plot([0, h, 0, -h, 0], [-h, 0, h, 0, -h], color=SOFT, lw=.9, zorder=1)
    ax.set_xlim(-3.75, 3.75); ax.set_ylim(-3.95, 3.95)


def clocks(name):
    with plt.rc_context(style):
        fig, ax = plt.subplots(1, 4, figsize=(8.9, 2.75), gridspec_kw=dict(wspace=.06, width_ratios=(1, 1, .92, .98)))
        s = np.concatenate([-np.geomspace(3e3, 1e-3, 300), np.geomspace(1e-3, 3e3, 300)])
        a = ax[0]
        diamond(a)
        for x0 in (-2.4, -1.0, -.35, .35, 1.0, 2.4):
            x, y = conformal(s, np.full_like(s, x0)); a.plot(x, y, color=BLUE, lw=1.0)
        for x0 in (-1.0, 1.0):
            x, y = conformal(s, np.full_like(s, x0)); arrow(a, x, y, 318, BLUE)
        x, y = conformal(1.25 * s, .75 * s); a.plot(x, y, color=BLUE, lw=1.7); arrow(a, x, y, 330, BLUE, 9)
        for p in ((0, np.pi), (0, -np.pi), (np.pi, 0), (-np.pi, 0)):
            held(a, *p)
        a.text(.32, 3.42, 'infinity, one event', fontsize=PT, ha='left', va='center', color=INK)
        frame(a, 'one held', 'a')
        a = ax[1]
        diamond(a)
        h = np.pi / 2
        a.plot([-h, h], [-h, h], color=SOFT, lw=.8, ls=(0, (3, 2))); a.plot([-h, h], [h, -h], color=SOFT, lw=.8, ls=(0, (3, 2)))
        e = np.linspace(-9, 9, 600)
        for r in (.18, .45, 1.0, 2.2, 5.5):
            x, y = conformal(r * np.sinh(e), r * np.cosh(e)); a.plot(x, y, color=RED, lw=1.7 if r == 1.0 else 1.0)
            if r in (.45, 1.0, 2.2):
                arrow(a, x, y, 300, RED, 9 if r == 1.0 else 7)
        for p in ((h, h), (h, -h)):
            held(a, *p)
        a.scatter([0], [0], s=30, color=INK, zorder=6, linewidths=0)
        a.text(h + .22, h + .22, 'end', fontsize=PT, ha='left', va='bottom'); a.text(h + .22, -h - .22, 'beginning', fontsize=PT, ha='left', va='top')
        a.text(-.3, .0, 'edge', fontsize=PT, ha='right', va='center')
        frame(a, 'two held', 'b')
        a = ax[2]
        for x in (-np.pi, np.pi):
            a.plot([x, x], [-3.3, 3.3], color=SOFT, lw=.9, ls=(0, (3, 2)))
        for x in np.linspace(-2.2, 2.2, 5):
            a.plot([x, x], [-3.3, 3.3], color=GREEN, lw=1.7 if abs(x) < 1e-9 else 1.0)
            arrow(a, np.full(2, x), np.array([.2, .45]), 0, GREEN, 9 if abs(x) < 1e-9 else 7)
        g = np.linspace(0, np.pi, 50)
        for sg in (1, -1):
            a.plot(sg * g, g - np.pi, color=INK, lw=.9); a.plot(sg * (np.pi - g) * -1, g, color=INK, lw=.9)
        a.set_xlim(-3.75, 3.75); a.set_ylim(-3.95, 3.95)
        a.text(0, -3.42, 'every event is back after 2$\\pi$', fontsize=PT, ha='center', va='top', color=INK)
        frame(a, 'none held', 'c')
        a = ax[3]
        c = np.array([0.0, 0.0])
        P, Q = np.array([2.2, -1.5]), np.array([1.5, 2.1])
        held(a, 0, 0)
        a.text(0, -.25, 'edge', fontsize=PT, ha='center', va='top')
        tP, tQ = np.arctan2(P[1], P[0]), np.arctan2(Q[1], Q[0]); rP, rQ = np.hypot(*P), np.hypot(*Q)
        t = np.linspace(0, 1, 200)
        a.plot(P[0] + (Q[0] - P[0]) * t + .35 * np.sin(np.pi * t), P[1] + (Q[1] - P[1]) * t + .12 * np.sin(np.pi * t), color=BLUE, lw=1.7)
        th, r = tP + (tQ - tP - 2 * np.pi) * t, rP + (rQ - rP) * t - .35 * np.sin(np.pi * t)
        a.plot(r * np.cos(th), r * np.sin(th), color=RED, lw=1.7)
        unheld(a, *P); unheld(a, *Q)
        a.text(2.5, .35, '0', color=BLUE, fontsize=PT + 1.5, ha='left', va='center')
        a.text(-2.55, .35, '1', color=RED, fontsize=PT + 1.5, ha='right', va='center')
        a.set_xlim(-3.6, 3.6); a.set_ylim(-3.8, 3.8)
        frame(a, 'turns around the edge', 'd')
        fig.savefig(name, bbox_inches='tight')
    return fig


def curve(ax, p, q, bend, color=INK, lw=1.3, ls='-', z=3):
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    n = np.array([-d[1], d[0]])
    t = np.linspace(0, 1, 80)[:, None]
    m = (p + q) / 2 + bend * n
    c = (1 - t) ** 2 * p + 2 * t * (1 - t) * m + t ** 2 * q
    ax.plot(c[:, 0], c[:, 1], color=color, lw=lw, ls=ls, zorder=z)


def network(name):
    with plt.rc_context(style):
        fig, ax = plt.subplots(1, 4, figsize=(8.9, 2.5), gridspec_kw=dict(wspace=.12))
        a = ax[0]
        top, bot = (0, 2.6), (0, -2.6)
        v = [(-.95, -.75), (.95, -.75), (.95, .85), (-.95, .85)]
        for i in range(4):
            curve(a, v[i], v[(i + 1) % 4], 0, BLUE)
        curve(a, bot, v[0], .16, BLUE); curve(a, bot, v[1], -.16, BLUE); curve(a, top, v[2], .16, BLUE); curve(a, top, v[3], -.16, BLUE)
        for p in v:
            unheld(a, *p)
        held(a, *top); held(a, *bot)
        a.text(.28, 2.62, 'infinity', fontsize=PT, va='center'); a.text(.28, -2.62, 'infinity', fontsize=PT, va='center')
        frame(a, "Feynman's diagram", 'a')
        a = ax[1]
        top, bot = (1.55, 2.3), (1.55, -2.3)
        held(a, -.35, 0); held(a, *top); held(a, *bot)
        a.text(-.35, -.28, 'edge', fontsize=PT, ha='center', va='top')
        w = (1.35, 0)
        curve(a, bot, w, -.06, BLUE); curve(a, w, top, -.06, BLUE)
        t = np.linspace(0, 2 * np.pi, 200)
        a.plot(-.35 + 1.7 * np.cos(t), 1.55 * np.sin(t), color=RED, lw=1.5, zorder=2)
        unheld(a, *w)
        a.text(1.8, 2.32, 'end', fontsize=PT, va='center'); a.text(1.8, -2.32, 'beginning', fontsize=PT, va='center')
        a.text(-1.72, 1.35, '1', color=RED, fontsize=PT + 1, ha='right', va='center')
        frame(a, 'with an edge', 'b')
        a = ax[2]
        ys = np.linspace(-2.5, 2.5, 6)
        xs = np.array([-.5, -.22, .02, .1, .02, -.2])
        for i in range(5):
            p, q = (xs[i], ys[i]), (xs[i + 1], ys[i + 1])
            for b in (.55, .2, -.2, -.55):
                curve(a, p, q, b, BLUE, .9)
        for x, y in zip(xs, ys):
            held(a, x, y)
        frame(a, 'a history', 'c')
        a = ax[3]
        rng = np.random.default_rng(5)
        k = 8
        an = np.linspace(0, 2 * np.pi, k, endpoint=False) + .25 + rng.normal(size=k) * .1
        ra = np.array([2.35, 1.35, 2.4, 2.0, 2.5, 1.2, 2.3, 2.1])
        pt = np.c_[ra * np.cos(an) * .98, ra * np.sin(an)]
        for i in range(k):
            for j in range(i):
                a.plot(*pt[[i, j]].T, color=GREEN, lw=2.6 / (1 + np.hypot(*(pt[i] - pt[j]))), zorder=2)
        for p in pt:
            held(a, *p)
        frame(a, 'a space', 'd')
        for a in ax:
            a.set_xlim(-2.9, 2.9); a.set_ylim(-3.1, 3.1)
        fig.savefig(name, bbox_inches='tight')
    return fig


def edges(name):
    from matplotlib.patches import Arc, FancyBboxPatch
    from scipy.special import digamma
    fill = '#DDDDDD'
    with plt.rc_context(style):
        fig, ax = plt.subplots(1, 3, figsize=(8.9, 2.75), gridspec_kw=dict(wspace=.16, width_ratios=(1, 1, 1.15)))
        t = np.linspace(0, 1, 100)
        x0, y0, r = 1.62, .78, 2.15                                                  # where the sides end: 1 and 1* on the left, 2* and 2 on the right
        far = np.pi / 2 - np.arctan2(y0, x0)
        top = np.c_[np.hypot(x0, y0) * np.sin((2 * t - 1) * far), 1.18 * np.hypot(x0, y0) * np.cos((2 * t - 1) * far)]
        top[:, 1] += y0 - top[0, 1]
        a = ax[0]
        for s in (-1, 1):
            a.add_patch(Circle((s * x0, 0), y0, facecolor=fill, edgecolor='none', zorder=1)); held(a, s * x0, 0)
            a.plot(s * (x0 + y0 * np.cos((t - .5) * np.pi)), y0 * np.sin((t - .5) * np.pi), color=BLUE, lw=1.6, zorder=3)
        for s in (1, -1):
            a.plot(top[:, 0], s * top[:, 1], color=BLUE, lw=1.6, zorder=3)
        a.text(-x0 + .17, 0, 'edge', va='center', ha='left', fontsize=PT, color=INK)
        a.text(0, -2.95, 'hole: 2 loops, light: 1', ha='center', va='center', color=INK)
        frame(a, 'an edge for each copy', 'a')
        a = ax[1]
        a.add_patch(FancyBboxPatch((-x0, -y0), 2 * x0, 2 * y0, boxstyle='round,pad=0,rounding_size=%.2f' % (.98 * y0), facecolor=fill, edgecolor='none', zorder=1)); held(a, 0, 0)
        for s in (1, -1):
            a.plot(top[:, 0], s * top[:, 1], color=BLUE, lw=1.6, zorder=3)
            a.plot([-x0, x0], [s * y0, s * y0], color=BLUE, lw=1.6, zorder=3)
        a.text(.17, 0, 'edge', va='center', ha='left', fontsize=PT, color=INK)
        a.text(0, -2.95, 'hole: 1 loop, light: 2', ha='center', va='center', color=INK)
        frame(a, 'one edge for both', 'b')
        for a in ax[:2]:
            for x, y, w in ((-x0, y0, '1'), (-x0, -y0, '1*'), (x0, y0, '2*'), (x0, -y0, '2')):
                a.text(x * 1.02, y * 1.0 + np.sign(y) * .17, w, ha='right' if x < 0 else 'left', va='bottom' if y > 0 else 'top', color=INK, fontsize=PT)
            a.set_xlim(-3.0, 3.0); a.set_ylim(-3.3, 2.75)
        a = ax[2]
        S0 = 40.0
        lk = np.linspace(1e-3, S0 - 1e-3, 600)
        k, D = np.exp(lk), np.exp(S0 - lk)
        lo, hi = np.minimum(k, D), np.maximum(k, D)
        S = digamma(k * D + 1) - digamma(hi + 1) - (lo - 1) / (2 * hi)
        a.plot(lk / S0, lk / S0, color=RED, lw=1.6)
        a.plot(lk / S0, S / S0, color=BLUE, lw=1.6)
        a.set_xlim(0, 1.02); a.set_ylim(0, 1.05)
        a.set_xticks([0, .5, 1], ['0', 'half', 'gone']); a.set_yticks([0, .5, 1], ['0', '0.5', '1'])
        for q in ('top', 'right'):
            a.spines[q].set_visible(False)
        a.set_xlabel('evaporation of the hole'); a.set_ylabel('entropy of the light')
        a.text(.60, .86, 'an edge for\neach copy', color=RED, ha='right', va='center')
        a.text(.985, .505, 'summed over\nthe number\nof edges', color=BLUE, ha='right', va='center')
        a.set_title('entropy', loc='left', pad=5, color=INK)
        a.text(-.09, 1.0, 'c', transform=a.transAxes, fontweight='bold', fontsize=PT + 1.5, va='bottom', ha='left', color=INK)
        fig.savefig(name, bbox_inches='tight')
    return fig


if __name__ == '__main__':
    clocks(sys.argv[1]); network(sys.argv[2]); edges(sys.argv[3])
