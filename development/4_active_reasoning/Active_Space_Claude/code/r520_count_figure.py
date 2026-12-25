"""R1472: Figure 1 of active_count.tex, the count at rest.
(a) Two closed spaces with four equal neutral bodies each, at rest. The width of a link is the relation M_ij = 2 p_i p_j G(x_i, x_j) as a
    part of the mass, and at every body the parts add up to one. The masses are the same, the relations differ.
(b) The relations counted, for the second space of (a): the odds of the share of link 12 among the relations of body 1, for bodies with
    6, 48 and 384 counted relations. The weight of a network is prod G_ij^N_ij / N_ij!. The line is the value of Einstein's constraint.
The two panels are those of r520_network_figure.py, which must lie in the same folder. Needs numpy, scipy and matplotlib.
Usage: python r520_count_figure.py [output.png]"""
import os
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r520_network_figure import share, graph, WORLD, BLUE, ORANGE      # noqa: E402


def figure(name):
    plt.rcParams.update({'font.size': 8, 'axes.titlesize': 9, 'axes.labelsize': 9, 'axes.linewidth': .7, 'savefig.dpi': 400, 'savefig.bbox': 'tight'})
    fig, (a, b) = plt.subplots(1, 2, figsize=(5.3, 2.4), gridspec_kw=dict(wspace=.3, width_ratios=[1.25, 1]))
    graph(a, 0, WORLD['even'])
    graph(a, 1.8, WORLD['paired'])
    a.set_xlim(-.2, 3.1); a.set_ylim(-.75, 1.45); a.set_xticks([]); a.set_yticks([])
    for sp in a.spines.values(): sp.set_visible(False)
    a.text(.46, -.3, 'even', ha='center', va='center'); a.text(2.26, -.3, 'paired', ha='center', va='center')
    rel = WORLD['paired']
    for k, col, ms, z in ((6, '#8A8A8A', 5, 2), (48, ORANGE, 3, 3), (384, BLUE, 1.6, 4)):
        x, p = share(k, rel)
        b.plot(x, p / p.max(), '-o', color=col, ms=ms, lw=.9, zorder=z, label=str(k), clip_on=False)
    b.axvline(rel[0], color='black', lw=.9, ls=(0, (4, 2)), zorder=1)
    b.text(.63, 1.12, "Einstein's value", ha='left', va='center')
    lg = b.legend(title='relations\nper body', loc='upper left', bbox_to_anchor=(-.02, 1.04), frameon=False, handlelength=1.3, handletextpad=.5, labelspacing=.25, borderpad=.2, alignment='left')
    lg.get_title().set_fontsize(8)
    b.set_xlim(-.03, 1.03); b.set_ylim(-.03, 1.18); b.set_xticks([0, .2, .4, .6, .8, 1]); b.set_yticks([0, .5, 1])
    b.set_xlabel('share of link 12 at body 1'); b.set_ylabel('odds over the highest')
    for sp in ('top', 'right'): b.spines[sp].set_visible(False)
    for ax, l, ttl in ((a, 'a', 'Same masses, two networks'), (b, 'b', 'Counted: the constraint is the most likely')):
        ax.annotate(ttl, xy=(0, 1.04), xycoords='axes fraction', xytext=(12, 0), textcoords='offset points', ha='left', va='bottom', fontsize=9)
        ax.text(0, 1.04, l, transform=ax.transAxes, fontweight='bold', fontsize=10, ha='left', va='bottom')
    fig.savefig(name)
    return fig


if __name__ == '__main__':
    figure(sys.argv[1] if len(sys.argv) > 1 else 'fig_count.png')
