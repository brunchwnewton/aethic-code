"""R1453: Figure fig:passage of active_ii.tex (Subsection 6.5). Three passages from one quantum to a background, of three kinds.
(a) Dimension of the group of motions of the space of n bodies at rest at general places on the closed leaf (computed here as the
    kernel of the conditions that keep n places and their factors, in the algebra so(4,1) of the conformal maps of the sphere).
(b) Distance rho to which a body with the share w of the weight draws the selected reference: exp(-2 rho) = 1 - 2w. Marks: w = 1/n.
(c) Mean curvature of n quanta in one state over that of smooth matter with the same density: <n(n-1)>/<n>^2, which is 1 - 1/n for a
    counted number and 1 for a wave.
The three relations are checked by r520_block.py. Needs numpy and matplotlib. Usage: python r520_block_figure.py [output.png]"""
import itertools
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

GRAY, BLUE = '#4D4D4D', '#0072B2'


def motions_left(n, seed=697):
    rng = np.random.default_rng(seed); eta = np.diag([1., 1, 1, 1, -1]); rows = []
    v = rng.normal(size=(n, 4)); Z = np.column_stack([v / np.linalg.norm(v, axis=1)[:, None], np.ones(n)])
    for a, b in itertools.combinations(range(5), 2):
        A = np.zeros((5, 5)); A[a, b], A[b, a] = 1, -1; rows.append(np.concatenate([A @ eta @ z for z in Z]))
    return 10 - np.linalg.matrix_rank(np.array(rows), tol=1e-9)


def draw(fig, axs, letter=None):
    a, b, c = axs
    n = np.arange(1, 7); d = np.array([motions_left(k) for k in n])
    a.vlines(n, 0, d, color='#9A9A9A', lw=1); a.plot(n, d, 'o', color=BLUE, ms=5.5, clip_on=False, zorder=3)
    for x, y, s in ((1, 6, 'those of flat space'), (2, 3, 'turns about each'), (3, 1, 'one turn')):
        a.text(x + .22, y, s, ha='left', va='center')
    a.set_xlim(.5, 6.5); a.set_ylim(-.25, 6.6); a.set_xticks(n); a.set_yticks([0, 1, 3, 6]); a.set_xlabel('bodies at rest'); a.set_ylabel('dimension of the motions left')
    w = np.linspace(0, .4994, 600); rho = -.5 * np.log(1 - 2 * w); b.plot(w, rho, color=BLUE, lw=1.5)
    b.axvline(.5, color=GRAY, lw=.9, ls=(0, (4, 2))); b.text(.488, 2.25, 'horizon', rotation=90, ha='right', va='center')
    k = np.array([3, 4, 6]); wk = 1 / k; rk = -.5 * np.log(1 - 2 * wk); b.plot(wk, rk, 'o', color=BLUE, mfc='white', ms=5, zorder=3)
    for q, x, y in zip(k, wk, rk): b.text(x - .012, y + .1, f'1/{q}', ha='right', va='bottom')
    b.set_xlim(0, .53); b.set_ylim(-.08, 2.9); b.set_xticks([0, .1, .2, .3, .4, .5]); b.set_xlabel('share of the body in the weight'); b.set_ylabel('distance of the localization')
    m = np.arange(1, 11); c.axhline(1, color=GRAY, lw=.9, ls=(0, (4, 2))); c.text(10.3, 1.03, 'a wave', ha='right', va='bottom')
    c.vlines(m, 0, 1 - 1 / m, color='#9A9A9A', lw=1); c.plot(m, 1 - 1 / m, 'o', color=BLUE, ms=5.5, clip_on=False, zorder=3)
    c.set_xlim(.4, 10.6); c.set_ylim(-.04, 1.2); c.set_xticks([1, 2, 3, 4, 6, 8, 10]); c.set_yticks([0, .5, 1]); c.set_xlabel('counted quanta in one state'); c.set_ylabel('curvature, smooth law = 1')
    titles = ['Motions left: steps', 'Isolation: a threshold', 'Smooth law: gradual']
    for i, ax in enumerate(axs):
        ax.annotate(titles[i], xy=(0, 1.04), xycoords='axes fraction', xytext=(12, 0), textcoords='offset points', ha='left', va='bottom', fontsize=9)
        for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
        if letter: letter(ax, 'abc'[i], dx=0, dy=1.04)
        else: ax.text(0, 1.04, 'abc'[i], transform=ax.transAxes, fontweight='bold', fontsize=10, ha='left', va='bottom')
    return d, rk


if __name__ == '__main__':
    plt.rcParams.update({'font.size': 8, 'axes.titlesize': 9, 'axes.labelsize': 9, 'savefig.dpi': 400, 'savefig.bbox': 'tight'})
    fig, axs = plt.subplots(1, 3, figsize=(7.6, 2.4), gridspec_kw=dict(wspace=.36)); print(draw(fig, axs))
    fig.savefig(sys.argv[1] if len(sys.argv) > 1 else 'fig_passage.png')
