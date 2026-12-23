"""R1453: Figure fig:vertex of active_vertex.tex. Three cases in which a vertex is a line.
(a) A spinning body as two points, one for each hand of a static field: a hand leaves a body at x + ia and reaches the other at x - ia.
(b) One massless quantum into two: the square roots of the momenta are the sides of a right triangle (drawn for the shares 0.64 and 0.36).
(c) A vertex integrated over all references sits where its legs balance. Its place is computed with r520_vertex.cost_min for three legs,
    of which the first has the share k_1 of the weight; it runs to that leg as k_1 goes to one half.
The placed bodies and the triangle are examples, not data. Needs numpy, scipy, mpmath and matplotlib.
Usage: python r520_vertex_figure.py [output.png]"""
import os
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r520_vertex as V

GRAY, BLUE, ORANGE = '#4D4D4D', '#0072B2', '#C44E00'


def vertex_path(shares):
    """Place of the vertex on the axis toward leg 1, for three legs at 0, 120 and 240 degrees of the real unit circle."""
    Z = [np.array([1, 0, 1.]), np.array([-.5, np.sqrt(3) / 2, 1.]), np.array([-.5, -np.sqrt(3) / 2, 1.])]; out = []
    for k1 in shares:
        T, _ = V.cost_min(Z, (k1, (1 - k1) / 2, (1 - k1) / 2)); out.append((T[0] / T[2]).real)
    return np.array(out)


def equal_limits(ax, x0, x1, y0, y1):
    """Limits with one scale on both axes that hold the given ranges, for the box that the axes has."""
    bb = ax.get_position(); f = ax.figure; r = bb.width * f.get_figwidth() / (bb.height * f.get_figheight()); w, h = x1 - x0, y1 - y0
    if w / h < r: w = h * r
    else: h = w / r
    ax.set_xlim((x0 + x1 - w) / 2, (x0 + x1 + w) / 2); ax.set_ylim((y0 + y1 - h) / 2, (y0 + y1 + h) / 2)


def draw(fig, axs, letter=None):
    a, b, c = axs
    # (a) two bodies, each as two points
    a1, a2, x2 = .95, .6, 3.
    a.plot([-.55, x2 + .55], [0, 0], color='#9A9A9A', lw=.7, zorder=0)
    for x, d in ((0, a1), (x2, a2)):
        a.plot([x, x], [-d, d], color='#9A9A9A', lw=.7, ls=(0, (1, 2)), zorder=0); a.plot([x], [0], 'o', color=GRAY, ms=4)
    a.plot([0, x2], [a1, -a2], color=BLUE, lw=1.5); a.plot([0, x2], [-a1, a2], color=ORANGE, lw=1.5, ls=(0, (4, 2)))
    a.plot([0, x2], [a1, -a2], 'o', color=BLUE, ms=5.5); a.plot([0, x2], [-a1, a2], 's', color=ORANGE, mfc='white', ms=5.5)
    for x, y, s, ha, va in ((-.18, a1, '$x_1+ia_1$', 'right', 'center'), (-.18, -a1, '$x_1-ia_1$', 'right', 'center'), (x2 + .18, a2, '$x_2+ia_2$', 'left', 'center'), (x2 + .18, -a2, '$x_2-ia_2$', 'left', 'center')):
        a.text(x, y, s, ha=ha, va=va, color='black')
    a.text(1.02, .86, r'hand $\mathbf{E}+i\mathbf{B}$', color='#005A8C', ha='left', va='center'); a.text(1.02, -.86, r'hand $\mathbf{E}-i\mathbf{B}$', color='#9C3D00', ha='left', va='center')
    a.set_xlim(-1.75, x2 + 1.75); a.set_ylim(-1.45, 1.45); titles = ['A spinning body: two points', 'Three massless quanta', 'A vertex runs to a heavy leg']
    # (b) the right triangle of three massless quanta
    p, q = .8, .6
    b.plot([0, p, p, 0], [0, 0, q, 0], color=GRAY, lw=1.5, solid_joinstyle='miter'); s = .07; b.plot([p - s, p - s, p], [0, s, s], color=GRAY, lw=.8)
    b.text(p / 2, -.07, r'$\sqrt{p_1^+}$', ha='center', va='top'); b.text(p + .05, q / 2, r'$\sqrt{p_2^+}$', ha='left', va='center'); b.text(p / 2 - .07, q / 2 + .07, r'$\sqrt{p_3^+}$', ha='right', va='bottom')
    equal_limits(b, -.2, 1.12, -.3, .78)
    # (c) the vertex among three legs
    t = np.linspace(0, 2 * np.pi, 400); c.plot(np.cos(t), np.sin(t), color='#9A9A9A', lw=.9)
    ang = np.radians([0, 120, 240]); c.plot(np.cos(ang), np.sin(ang), 'o', color=GRAY, ms=5)
    for u, s, ha, va, dx, dy in ((ang[0], 'leg 1', 'left', 'center', .1, 0), (ang[1], 'leg 2', 'left', 'center', .13, -.08), (ang[2], 'leg 3', 'left', 'center', .13, .08)):
        c.text(np.cos(u) + dx, np.sin(u) + dy, s, ha=ha, va=va)
    k = np.concatenate([np.linspace(1 / 3, .49, 40), np.linspace(.49, .4992, 12)]); x = vertex_path(k)
    c.plot(x[:-2], 0 * x[:-2], color='black', lw=1.5); c.annotate('', xy=(x[-1], 0), xytext=(x[-6], 0), arrowprops=dict(arrowstyle='-|>', color='black', lw=1.5, shrinkA=0, shrinkB=0))
    marks = np.array([1 / 3, .42, .48]); xm = vertex_path(marks); c.plot(xm, 0 * xm, 'o', color='black', mfc='white', ms=4.5, zorder=3)
    for xi, s, dy, va in zip(xm, ('1/3', '0.42', '0.48'), (.14, -.14, .17), ('bottom', 'top', 'bottom')):
        c.text(xi, dy, s, ha='center', va=va)
    c.text(.1, -1.2, 'numbers: share of leg 1', ha='center', va='top')
    equal_limits(c, -1.1, 1.62, -1.5, 1.08)
    for i, ax in enumerate(axs):
        ax.set_xticks([]); ax.set_yticks([]); ax.annotate(titles[i], xy=(0, 1.03), xycoords='axes fraction', xytext=(12, 0), textcoords='offset points', ha='left', va='bottom', fontsize=9)
        for sp in ax.spines.values(): sp.set_visible(False)
        if letter: letter(ax, 'abc'[i], dx=0, dy=1.03)
        else: ax.text(0, 1.03, 'abc'[i], transform=ax.transAxes, fontweight='bold', fontsize=10, ha='left', va='bottom')
    return xm


if __name__ == '__main__':
    plt.rcParams.update({'font.size': 8, 'axes.titlesize': 9, 'axes.labelsize': 9, 'axes.titlelocation': 'left', 'savefig.dpi': 400, 'savefig.bbox': 'tight'})
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.35), gridspec_kw=dict(width_ratios=[1.3, 1.05, 1.1], wspace=.3)); print(draw(fig, axs))
    fig.savefig(sys.argv[1] if len(sys.argv) > 1 else 'fig_vertex.png')
