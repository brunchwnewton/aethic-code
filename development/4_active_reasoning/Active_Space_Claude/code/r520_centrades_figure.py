"""R1490: Paper II, Figure fig:centrades. (a) Bodies as points in the plane of charge and mass; a centrade is a direction in it.
(b) An electron as three readings have it: for itself (ratio zero), for its partner on a leaf closed on two quanta (0.091), and the mixed
number with our constant of gravity (2e21, drawn far steeper than it is). The curve is M^2 - Q^2 = const, on which changes of reference move a body.
The placed bodies are examples, not data. Needs numpy and matplotlib. Usage: python r520_centrades_figure.py [output.png]"""
import sys
import numpy as np


def figure(name, plt):
    G, B, E, T, CONE = '#4D4D4D', '#0072B2', '#C44E00', '#00745A', '#E9EEF3'
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.6, 3.45), gridspec_kw=dict(width_ratios=(1.12, 1), wspace=.2))
    X0, X1, Y1 = -2.05, 3.05, 3.25
    m = np.linspace(0, Y1, 50)
    ax.fill_betweenx(m, -m, m, color=CONE, lw=0, zorder=0); ax.plot([0, -Y1], [0, Y1], color='#8A8A8A', lw=.8, zorder=1)      # the cone |Q| < M
    ax.plot([0, 0], [0, Y1], color=G, lw=1.2); ax.plot([0, Y1], [0, Y1], color=B, lw=1.6)
    for q in (-.32, -.74):
        ax.plot([0, q * Y1], [0, Y1], color=T, lw=1.2)
    ax.plot([0] * 3, [.75, 1.45, 2.05], 'o', color=G, ms=5.5); ax.plot([.6, 1.5, 2.45], [.6, 1.5, 2.45], 's', color=B, ms=5.5)
    ax.plot([-.32 * 1.75], [1.75], '^', color=T, ms=6.5); ax.plot([-.74 * 1.55], [1.55], '^', color=T, ms=6.5)
    y = np.linspace(0, .6, 60); cx, cy = 1.5 * np.cosh(y), 1.5 * np.cosh(2 * y)                                              # a passing extremal body: (Q cosh y, M cosh 2y)
    ax.plot(cx[:-6], cy[:-6], color=B, lw=1.3, ls=(0, (4, 2))); ax.annotate('', xy=(cx[-1], cy[-1]), xytext=(cx[-8], cy[-8]), arrowprops=dict(arrowstyle='-|>', color=B, lw=1.3, shrinkA=0, shrinkB=0))
    t = np.linspace(np.arctan(.32), np.arctan(.74), 30); ax.plot(-2.35 * np.sin(t), 2.35 * np.cos(t), color=T, lw=.9)
    for x, h, s, c, ha, va in ((-1.29, 2.27, 'split', T, 'center', 'bottom'), (.1, 2.74, 'neutral\nbodies', G, 'left', 'center'), (1.7, 1.12, 'extremal bodies,\nat rest or\nspinning', B, 'left', 'center'),
                               (1.74, 2.9, 'moving', B, 'center', 'center'), (-1.98, .42, 'two holes,\ntwo ratios', T, 'left', 'center')):
        ax.text(x, h, s, color=c, ha=ha, va=va)
    ax.set_xlim(X0, X1); ax.set_xticks([-2, -1, 0, 1, 2, 3]); ax.set_ylabel('mass $M$ (same units)')
    X0, X1, d = -1.35, 3.5, 1.7
    bx.fill_betweenx(m, -m, m, color=CONE, lw=0, zorder=0); bx.plot([0, -Y1], [0, Y1], color='#8A8A8A', lw=.8, zorder=1); bx.plot([0, Y1], [0, Y1], color='#8A8A8A', lw=.8, zorder=1)
    bx.plot([0, 0], [0, Y1], color=G, lw=1.0, zorder=1)
    s = np.linspace(-1, 1.18, 200)
    bx.plot(d * np.sinh(s), d * np.cosh(s), color=E, lw=1.3, ls=(0, (4, 2)))
    bx.annotate('', xy=(d * np.sinh(1.24), d * np.cosh(1.24)), xytext=(d * np.sinh(1.15), d * np.cosh(1.15)), arrowprops=dict(arrowstyle='-|>', color=E, lw=1.3, shrinkA=0, shrinkB=0))
    a = np.arctanh(.0909)
    bx.plot([0], [d], 'D', color=E, ms=6.5, zorder=5); bx.plot([d * np.sinh(a)], [d * np.cosh(a)], 'D', color=E, mfc='white', mew=1.4, ms=5.5, zorder=6)
    bx.plot([0, X1], [0, .16 * X1], color=E, lw=1.1, ls=(0, (1, 1.6))); bx.plot([2.75], [.44], 'x', color=E, ms=7, mew=1.6)
    bx.text(-.08, 1.56, 'for\nitself:\n0', ha='right', va='top', color=E)
    bx.text(.09, 1.56, 'for its\npartner:\n0.09', ha='left', va='top', color=E)
    bx.text(1.0, 2.72, 'changes of\nreference', ha='center', va='center', color=E)
    bx.text(2.42, .86, 'its charge with\nour constant: mixed', ha='center', va='center', color=E)
    bx.set_xlim(X0, X1); bx.set_xticks([-1, 0, 1, 2, 3])
    for z, l, h in ((ax, 'a', 'bodies on one ray share a centrade'), (bx, 'b', 'an electron, read three times')):
        z.set_ylim(-.06, Y1); z.set_yticks([0, 1, 2, 3]); z.set_xlabel('charge $Q$'); z.spines[['top', 'right']].set_visible(False)
        z.set_title(h, loc='left'); z.text(-.13 if z is ax else -.1, 1.035, l, transform=z.transAxes, fontweight='bold', fontsize=11.5, va='bottom')
    fig.savefig(name, dpi=400, bbox_inches='tight')
    return fig


if __name__ == '__main__':
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    figure(sys.argv[1] if len(sys.argv) > 1 else 'fig_centrades.png', plt)
