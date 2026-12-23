"""R1454: Figure fig:network of active_ii.tex (Subsections 6.6 and 6.7).
(a) Two closed worlds of four neutral bodies at rest with the same masses and different relations. The links are the relations
    m_ij = 2 p_i p_j G(x_i, x_j); the relations of each body add up to its mass, 1. The places are symmetric, so the p_i are equal.
(b) Relations counted in quanta, for the second world of (a): the share of the relation 12 among those of body 1, for k = 6, 48, 384
    relations at each body. The weight of a network is prod G_ij^N_ij / N_ij!. The line is the value of Einstein's constraint.
(c) Two slow quanta that attract each other as 1.5/r (mass, width and hbar one), started in one state (a Gaussian): the width of the
    cloud, computed for the two bodies exactly, with the mean potential of the n - 1 = 1 other, and with that of both.
The relations are checked by r520_network.py. Needs numpy, scipy and matplotlib. Usage: python r520_network_figure.py [output.png]"""
import sys
import numpy as np
from scipy import fft, special
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

GRAY, BLUE, ORANGE = '#4D4D4D', '#0072B2', '#C44E00'
WORLD = {'even': (1 / 3, 1 / 3, 1 / 3), 'paired': (.6, .2, .2)}           # relations 12 = 34, 13 = 24, 14 = 23


def share(k, rel):
    """N_12/k and its probability; four bodies with k relations each leave N_12 = N_34 = x, N_13 = N_24 = y, N_14 = N_23 = z"""
    a, b, c = rel
    x = np.arange(k + 1)
    lp = np.array([special.logsumexp([2 * (i * np.log(a) + y * np.log(b) + (k - i - y) * np.log(c) - special.gammaln(i + 1) - special.gammaln(y + 1) - special.gammaln(k - i - y + 1)) for y in range(k - i + 1)]) for i in x])
    p = np.exp(lp - special.logsumexp(lp))
    return x / k, p


def widths(g, T, nt=2000, R=60.0, nr=3000, keep=80):
    """rms width per axis over its first value (1) of a cloud of two unit masses, U = -g/r: exact, mean field of one, of two"""
    r = np.arange(1, nr + 1) * R / (nr + 1)
    dr = r[1] - r[0]
    k = np.pi * np.arange(1, nr + 1) / R
    dt = T / nt
    out = {'t': [], 'exact': [], 'one': [], 'all': []}
    # relative motion: reduced mass 1/2, so kinetic energy k^2; start exp(-r^2/8)
    u = r * np.exp(-r ** 2 / 8)
    u = u / np.sqrt((u ** 2).sum() * dr) + 0j
    chi = {f: (r * np.exp(-r ** 2 / 4)) + 0j for f in (1, 2)}
    for f in chi:
        chi[f] /= np.sqrt((np.abs(chi[f]) ** 2).sum() * dr)

    def pot(c):                                                          # -g int |phi|^2/|x-y| for a spherical cloud
        d = np.abs(c) ** 2 * dr
        ins = np.cumsum(d) - d / 2
        ex = np.cumsum((d / r)[::-1])[::-1] - d / r / 2
        return -g * (ins / r + ex)

    def kin(c, e):
        return fft.idst(np.exp(-1j * dt * e) * fft.dst(c, type=1), type=1)
    for i in range(nt + 1):
        if i % (nt // keep) == 0:
            t = i * dt
            R2 = 3 * (.5 + t * t / 8)                                    # centre of the pair, mass 2, free
            out['t'].append(t)
            out['exact'].append(np.sqrt((R2 + (np.abs(u) ** 2 * r ** 2).sum() * dr / 4) / 3))
            for f, name in ((1, 'one'), (2, 'all')):
                out[name].append(np.sqrt((np.abs(chi[f]) ** 2 * r ** 2).sum() * dr / 3))
        u = np.exp(.5j * dt * g / r) * u
        u = np.exp(.5j * dt * g / r) * kin(u, k ** 2)
        for f in chi:
            c = np.exp(-.5j * dt * f * pot(chi[f])) * chi[f]
            c = kin(c, k ** 2 / 2)
            chi[f] = np.exp(-.5j * dt * f * pot(c)) * c
    return {a: np.array(b) for a, b in out.items()}


def graph(ax, x0, rel):
    P = {1: (0, 1), 2: (1, 1), 3: (1, 0), 4: (0, 0)}
    S = .92
    link = {(1, 2): rel[0], (3, 4): rel[0], (1, 4): rel[1], (2, 3): rel[1], (1, 3): rel[2], (2, 4): rel[2]}
    for (i, j), m in link.items():
        a, b = np.array(P[i]) * S, np.array(P[j]) * S
        ax.plot([x0 + a[0], x0 + b[0]], [a[1], b[1]], color=BLUE, lw=9 * m, solid_capstyle='round', zorder=1)
    for i, (a, b) in P.items():
        ax.plot(x0 + a * S, b * S, 'o', color='white', mec=GRAY, mew=1.1, ms=11, zorder=3)
        ax.text(x0 + a * S, b * S, str(i), ha='center', va='center', zorder=4)
    ax.text(x0 + S / 2, S + .13, f'{rel[0]:.2g}'.replace('0.33', '1/3'), ha='center', va='bottom')
    ax.text(x0 + S + .1, S / 2, f'{rel[1]:.2g}'.replace('0.33', '1/3'), ha='left', va='center')


def draw(fig, axs, letter=None, W=None):
    a, b, c = axs
    graph(a, 0, WORLD['even'])
    graph(a, 1.8, WORLD['paired'])
    a.set_xlim(-.2, 3.1); a.set_ylim(-.75, 1.45); a.set_xticks([]); a.set_yticks([])
    for sp in a.spines.values(): sp.set_visible(False)
    rel = WORLD['paired']
    for k, col, ms, z in ((6, '#9A9A9A', 5, 2), (48, ORANGE, 3, 3), (384, BLUE, 1.6, 4)):
        x, p = share(k, rel)
        b.plot(x, p / p.max(), '-o', color=col, ms=ms, lw=.9, zorder=z, label=str(k), clip_on=False)
    b.axvline(rel[0], color='black', lw=.9, ls=(0, (4, 2)), zorder=1)
    b.text(.63, 1.12, "Einstein's value", ha='left', va='center')
    lg = b.legend(title='relations\nper body', loc='upper left', bbox_to_anchor=(-.02, 1.04), frameon=False, handlelength=1.3,
                  handletextpad=.5, labelspacing=.25, borderpad=.2, alignment='left')
    lg.get_title().set_fontsize(8)
    b.set_xlim(-.03, 1.03); b.set_ylim(-.03, 1.18); b.set_xticks([0, .2, .4, .6, .8, 1]); b.set_yticks([0, .5, 1])
    b.set_xlabel('share of link 12 at body 1'); b.set_ylabel('odds over the highest')
    if W is None: W = widths(1.5, 2.4)
    c.plot(W['t'], W['exact'], color='black', lw=1.6)
    c.plot(W['t'], W['one'], color=BLUE, lw=1.6, ls=(0, (4, 2)))
    c.plot(W['t'], W['all'], color=ORANGE, lw=1.6, ls=(0, (1, 1.4)))
    for name, s, dy in (('exact', 'exact', .012), ('one', '1 other', -.012), ('all', 'both', 0)):
        c.text(2.46, W[name][-1] + dy, s, ha='left', va='center', color={'exact': 'black', 'one': '#005A8C', 'all': '#9C3D00'}[name])
    c.set_xlim(0, 2.42); c.set_ylim(.9, 1.38); c.set_xticks([0, 1, 2]); c.set_yticks([.9, 1, 1.1, 1.2, 1.3])
    c.set_xlabel('time'); c.set_ylabel('width of the cloud')
    titles = ['Same masses, two networks', 'Many relations: sharp', 'Two quanta in time']
    for i, ax in enumerate(axs):
        ax.annotate(titles[i], xy=(0, 1.04), xycoords='axes fraction', xytext=(12, 0), textcoords='offset points', ha='left', va='bottom', fontsize=9)
        if i:
            for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
        if letter: letter(ax, 'abc'[i], dx=0, dy=1.04)
        else: ax.text(0, 1.04, 'abc'[i], transform=ax.transAxes, fontweight='bold', fontsize=10, ha='left', va='bottom')
    return W


if __name__ == '__main__':
    plt.rcParams.update({'font.size': 8, 'axes.titlesize': 9, 'axes.labelsize': 9, 'savefig.dpi': 400, 'savefig.bbox': 'tight'})
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.4), gridspec_kw=dict(wspace=.38, width_ratios=[1.25, 1, 1]))
    draw(fig, axs)
    fig.savefig(sys.argv[1] if len(sys.argv) > 1 else 'fig_network.png')
