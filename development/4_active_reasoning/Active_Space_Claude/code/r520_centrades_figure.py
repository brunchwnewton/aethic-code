"""R1451: Paper II, Figure fig:centrades. Bodies as points in the plane of charge and mass; a centrade is a direction in it.
The placed bodies are examples, not data. Electrons are drawn twice: on a leaf closed on two quanta, Q/M = 0.091, and read with our constant
of gravity, where the ray is drawn far steeper than it is (Q/M = 2e21). Needs numpy and matplotlib.
Usage: python r520_centrades_figure.py [output.png]"""
import sys
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size': 8, 'axes.titlesize': 9, 'axes.labelsize': 9, 'xtick.labelsize': 7.5, 'ytick.labelsize': 7.5, 'axes.titlelocation': 'left',
                     'axes.spines.top': False, 'axes.spines.right': False, 'savefig.dpi': 400, 'savefig.bbox': 'tight'})
fig, ax = plt.subplots(figsize=(4.6, 3.75)); X0, X1, Y1 = -2.05, 3.5, 3.25; m = np.linspace(0, Y1, 50)
ax.fill_betweenx(m, -m, m, color='#E9EEF3', lw=0, zorder=0); ax.plot([0, -Y1], [0, Y1], color='#8A8A8A', lw=.8, zorder=1)      # the cone |Q| < M
G, B, E, T = '#4D4D4D', '#0072B2', '#C44E00', '#00745A'
ax.plot([0, 0], [0, Y1], color=G, lw=1.2); ax.plot([0, Y1], [0, Y1], color=B, lw=1.6); ax.plot([0, X1], [0, .16 * X1], color=E, lw=1.2, ls=(0, (4, 2))); ax.plot([0, .091 * Y1], [0, Y1], color=E, lw=1.2)
for q in (-.32, -.74):
    ax.plot([0, q * Y1], [0, Y1], color=T, lw=1.2)
ax.plot([0] * 3, [.75, 1.45, 2.05], 'o', color=G, ms=5.5); ax.plot([.6, 1.5, 2.45], [.6, 1.5, 2.45], 's', color=B, ms=5.5)
ax.plot([-.32 * 1.75], [1.75], '^', color=T, ms=6.5); ax.plot([-.74 * 1.55], [1.55], '^', color=T, ms=6.5); ax.plot([1.45, 2.2, 2.95], [.232, .352, .472], 'D', color=E, mfc='white', ms=4.8); ax.plot([.091 * 2.35, .091 * 2.95], [2.35, 2.95], 'D', color=E, ms=4.8)
y = np.linspace(0, .6, 60); cx, cy = 1.5 * np.cosh(y), 1.5 * np.cosh(2 * y)                                              # a passing extremal body: (Q cosh y, M cosh 2y)
ax.plot(cx[:-6], cy[:-6], color=B, lw=1.3, ls=(0, (4, 2))); ax.annotate('', xy=(cx[-1], cy[-1]), xytext=(cx[-8], cy[-8]), arrowprops=dict(arrowstyle='-|>', color=B, lw=1.3, shrinkA=0, shrinkB=0))
u = np.linspace(np.arctan(.16) + .02, np.radians(24), 40); r = 2.55; ax.plot(r * np.cos(u[:-5]), r * np.sin(u[:-5]), color=E, lw=1.1)      # direction only: Q/M goes as one over the root of G
ax.annotate('', xy=(r * np.cos(u[-1]), r * np.sin(u[-1])), xytext=(r * np.cos(u[-8]), r * np.sin(u[-8])), arrowprops=dict(arrowstyle='-|>', color=E, lw=1.1, shrinkA=0, shrinkB=0))
t = np.linspace(np.arctan(.32), np.arctan(.74), 30); ax.plot(-2.35 * np.sin(t), 2.35 * np.cos(t), color=T, lw=.9)
for x, h, s, c, ha, va in ((-1.29, 2.27, 'split', T, 'center', 'bottom'), (-.08, 2.56, 'neutral\nbodies', G, 'right', 'bottom'), (1.73, 1.4, 'extremal bodies,\nat rest or spinning', B, 'left', 'center'),
                           (1.88, 2.86, 'moving', B, 'left', 'center'), (-1.98, .42, 'two holes,\ntwo ratios', T, 'left', 'center'), (.42, 2.62, 'electrons,\non their\nown leaf', E, 'left', 'center'), (2.42, .07, "read with our $G$", E, 'center', 'center'), (2.62, .8, 'larger $G$', E, 'left', 'center')):
    ax.text(x, h, s, color=c, ha=ha, va=va)
ax.set_xlim(X0, X1); ax.set_ylim(-.12, Y1); ax.set_xlabel('Charge $Q$'); ax.set_ylabel('Mass $M$ (same units)'); ax.set_xticks([-2, -1, 0, 1, 2, 3]); ax.set_yticks([0, 1, 2, 3])
ax.set_title('Bodies on one ray share a centrade'); fig.savefig(sys.argv[1] if len(sys.argv) > 1 else 'fig_centrades.png')
