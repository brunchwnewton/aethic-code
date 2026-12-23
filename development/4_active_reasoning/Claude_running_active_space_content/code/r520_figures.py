#!/usr/bin/env python3
"""r520 figures for the companion paper, in one house style.

  fig_rotation_curves   six SPARC galaxies chosen by the data: leaf fit, outer forecast, the same disks with the flat
                        kernel, and the cataloged baryons with Newtonian gravity
  atlas (PDF)           the same four curves for all 175 galaxies, twelve to a page
  fig_outer_errors      pooled error on the withheld outer speeds, by prescription
  fig_population        what the constraint on the outer speed does, and the fourth-power relation it uses
  fig_transfer          the response of disks on the leaf and its plateau
  fig_compensation      the two compensation kernels F0 and F3 and their responses
  fig_distance          the distance ruler from the deflection against a flat model (the paper's figure of that name is drawn by r520_hubble_law.py)
  fig_spiral            the spiral return on the leaf
  fig_rar               the point law as an interpolation function and as an apparent halo, on the radial acceleration relation

Run as a script after r520_sparc_leaf_fits.py: it reads that script's cache and writes every figure into ../active_space_companion/figures.

Each function takes computed inputs (see r520_sparc_leaf_fits.py) and saves one file. Plain matplotlib.
"""
import math
import re

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.backends.backend_pdf import PdfPages
from scipy.integrate import quad, solve_ivp

# ------------------------------------------------------------------------------------------------ house style
NAVY = '#1c2f45'      # text and titles
INK = '#46586a'       # tick labels
TEAL = '#14767c'      # the leaf fit (focal)
PURPLE = '#6d4c9f'    # the outer forecast
OCHRE = '#b7791f'     # the same disks with the flat kernel
BRICK = '#c0442b'     # cataloged baryons, Newtonian
POINT = '#1b2735'     # data
SHADE = '#e2ecf1'     # withheld radii
GRIDC = '#e3e7eb'
MUTED = '#8a96a3'
WIDTH = 6.4           # drawn so that the saved figure is about the 6.5 in text width of the paper


def house_style():
    plt.rcParams.update({
        'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.labelsize': 9, 'axes.titlesize': 9, 'legend.fontsize': 8,
        'xtick.labelsize': 7, 'ytick.labelsize': 7, 'text.color': NAVY, 'axes.labelcolor': NAVY, 'xtick.color': INK,
        'ytick.color': INK, 'axes.edgecolor': '#9aa6b2', 'axes.linewidth': 0.6, 'axes.spines.top': False,
        'axes.spines.right': False, 'axes.grid': True, 'grid.color': GRIDC, 'grid.linewidth': 0.6, 'axes.axisbelow': True,
        'axes.titleweight': 'bold', 'axes.titlelocation': 'left', 'axes.titlepad': 4, 'axes.titlecolor': NAVY,
        'xtick.major.size': 2.5, 'ytick.major.size': 2.5, 'xtick.major.width': 0.6, 'ytick.major.width': 0.6,
        'legend.frameon': False, 'savefig.dpi': 400, 'savefig.bbox': 'tight', 'pdf.fonttype': 42, 'lines.linewidth': 1.4})


def pretty(name):
    return re.sub(r'^(NGC|UGCA|UGC|DDO|IC)(\d)', r'\1 \2', name)


# ------------------------------------------------------------------------------------------------ rotation curves

def rc_panel(ax, g, M, KN, full, inner):
    R = g['R']
    nt = g['ntrain']
    x1 = R.max() * 1.03
    if inner is not None:
        Rb = 0.5 * (R[nt - 1] + R[nt])
        ax.axvspan(Rb, x1, color=SHADE, lw=0, zorder=0)
    Rf = np.linspace(R.min(), R.max(), 240)
    ax.plot(R, g['Vcat'], ls=(0, (4, 2)), color=BRICK, lw=1.15, zorder=2)
    vflat = M.leaf_v(KN, 'UN_tan', g, Rf, full['ell'], full['kappa'], full['w'], full['f'])
    ax.plot(Rf, vflat, ls=(0, (1, 1.4)), color=OCHRE, lw=1.4, zorder=2)
    vleaf = M.leaf_v(KN, full['key'], g, Rf, full['ell'], full['kappa'], full['w'], full['f'])
    ax.plot(Rf, vleaf, color=TEAL, lw=1.7, zorder=4)
    top = max(np.max(g['V'] + g['eV']), np.max(vleaf), np.max(vflat), np.max(g['Vcat']))
    if inner is not None:
        Ro = Rf[Rf >= Rb]
        vfor = M.leaf_v(KN, inner['key'], g, Ro, inner['ell'], inner['kappa'], inner['w'], inner['f'])
        ax.plot(Ro, vfor, ls=(0, (5, 1.5, 1, 1.5)), color=PURPLE, lw=1.5, zorder=5)
        top = max(top, np.max(vfor))
    ax.errorbar(R, g['V'], yerr=g['eV'], fmt='o', ms=2.0, color=POINT, ecolor=POINT, elinewidth=0.55, capsize=0, zorder=6)
    ax.set_xlim(0, x1)
    ax.set_ylim(0, 1.08 * top)
    ax.set_title(pretty(g['name']), fontsize=8)


LEGEND_LABELS = ['leaf fit, all radii', 'outer forecast, fit to the inner two thirds', 'the same disks, flat kernel',
                 'cataloged baryons, Newtonian', 'SPARC speeds', 'withheld radii']


def legend_handles():
    return [plt.Line2D([], [], color=TEAL, lw=1.7), plt.Line2D([], [], color=PURPLE, lw=1.5, ls=(0, (5, 1.5, 1, 1.5))),
            plt.Line2D([], [], color=OCHRE, lw=1.4, ls=(0, (1, 1.4))), plt.Line2D([], [], color=BRICK, lw=1.15, ls=(0, (4, 2))),
            plt.Line2D([], [], marker='o', ls='', ms=3, color=POINT), plt.Rectangle((0, 0), 1, 1, color=SHADE)]


def fig_rotation_curves(path, M, KN, show, full, inner):
    fig, axes = plt.subplots(2, 3, figsize=(WIDTH, 4.7))
    for ax, g in zip(axes.ravel(), show):
        rc_panel(ax, g, M, KN, full[g['name']], inner.get(g['name']))
        ax.text(0.97, 0.05, '%d radii' % g['N'], transform=ax.transAxes, ha='right', va='bottom', fontsize=7, color=INK)
    fig.supylabel('circular speed (km/s)', fontsize=9, color=NAVY, x=0.005)
    fig.supxlabel(r'image radius $R=\ell\tan\chi$ (kpc)', fontsize=9, color=NAVY, y=0.005)
    fig.legend(legend_handles(), LEGEND_LABELS, loc='upper center', ncol=3, bbox_to_anchor=(0.5, 1.07), fontsize=7.5,
               handlelength=2.6, columnspacing=1.6)
    fig.tight_layout(rect=(0.02, 0.02, 1, 0.97), h_pad=1.2, w_pad=1.0)
    fig.savefig(path)
    return fig


def atlas(path, M, KN, gals, full, inner, per_page=12):
    names = [g for g in gals if g['name'] in full]
    pages = int(math.ceil(len(names) / per_page))
    with PdfPages(path) as pdf:
        for pg in range(pages):
            fig, axes = plt.subplots(4, 3, figsize=(8.5, 11.0))
            chunk = names[pg * per_page:(pg + 1) * per_page]
            for ax, g in zip(axes.ravel(), chunk):
                rc_panel(ax, g, M, KN, full[g['name']], inner.get(g['name']))
            for ax in axes.ravel()[len(chunk):]:
                ax.axis('off')
            fig.text(0.06, 0.975, 'SPARC  /  two disks on the leaf', fontsize=15, fontweight='bold', color=NAVY, va='top')
            fig.text(0.94, 0.975, '%02d  /  %02d' % (pg + 1, pages), fontsize=11, color=NAVY, va='top', ha='right')
            fig.legend(legend_handles()[:4], LEGEND_LABELS[:4], loc='upper center', ncol=4, bbox_to_anchor=(0.5, 0.945), fontsize=8)
            fig.supylabel('circular speed (km/s)', fontsize=10, color=NAVY)
            fig.supxlabel(r'image radius $R=\ell\tan\chi$ (kpc)', fontsize=10, color=NAVY, y=0.035)
            fig.text(0.06, 0.012, 'Speeds and errors from SPARC (Lelli, McGaugh and Schombert 2016). Two disks, exp(-kappa tan chi), at the '
                     'cataloged baryonic mass. Shading: the outer third, withheld from the forecast fit (galaxies with at least 9 radii).',
                     fontsize=6.5, color=INK)
            fig.tight_layout(rect=(0.03, 0.04, 1, 0.93), h_pad=1.6, w_pad=1.2)
            pdf.savefig(fig)
            plt.close(fig)


# ------------------------------------------------------------------------------------------------ outer errors and the population constraint

ORDER = [('cat', 'cataloged baryons, Newtonian', 78.40), ('flat2_refit', 'two disks, flat kernel, refitted', 77.13),
         ('nfw', 'cataloged baryons + NFW halo', 28.26), ('iso', 'cataloged baryons + isothermal halo', 26.90),
         ('leafnu', "leaf's point law as MOND, nothing fitted", None),
         ('leaf1_tan', r'one disk on the leaf, $\tan$ profile', 22.87), ('nfw_pop', 'NFW halo, with the constraint', None),
         ('rar_emp', 'empirical acceleration relation, nothing fitted', None),
         ('leaf1_sin', r'one disk on the leaf, $\sin$ profile', 20.61),
         ('leaf2_free', 'two disks on the leaf, mass free', 20.42), ('leaf2_sin', r'two disks on the leaf, $\sin$ profile', 19.34),
         ('iso_pop', 'isothermal halo, with the constraint', None),
         ('leaf2', r'two disks on the leaf, $\tan$ profile', 13.99), ('leaf2_hle', r'two tan disks on the leaf, $h_i\leq\ell$', 13.21),
         ('pop_n4', 'two tan disks, fourth-power constraint', 12.55),
         ('star_leaf', 'leaf, all mass shaped as the stars, radius free', None),
         ('baryon_leaf', 'leaf, stars and gas as observed, radius free', None),
         ('baryon_leaf_f', 'leaf, observed stars and gas, radius and M/L free', None),
         ('leaf2_F0', r'two disks on the leaf, kernel $F_0$', None),
         ('ro_F3_j0_norm', 'leaf, stars and gas point to point, radius free', None),
         ('ro_F0_j0_norm', r'leaf, stars and gas point to point, kernel $F_0$', None),
         ('sc0', 'shared center of the leaf, nothing fitted', None),
         ('sc0_hd_s', 'shared center, finite core, one speed factor', None),
         ('sc_emp_s', 'empirical relation, one speed factor', None),
         ('flat2_iso', 'free flat disks + isothermal halo', None), ('flat2_nfw', 'free flat disks + NFW halo', None)]


def fig_outer_errors(path, rms):
    order = sorted([o for o in ORDER if o[0] in rms], key=lambda o: -rms[o[0]])         # worst at the top
    fig, ax = plt.subplots(figsize=(5.25, 0.8 + 0.2 * len(order)))
    ys = np.arange(len(order))[::-1]
    for y, (key, label, rep) in zip(ys, order):
        ours = rms[key]
        col = TEAL if key.startswith(('leaf2', 'leaf1', 'pop', 'light', 'star', 'baryon', 'ro_', 'sc0_hd_s')) else MUTED
        ax.plot([0, ours], [y, y], color=col, lw=2.2, alpha=0.35, solid_capstyle='butt')
        nf = key in ('leafnu', 'rar_emp', 'sc0')
        ax.plot(ours, y, 'D' if nf else 'o', color=col, ms=4.5 if nf else 5.5, zorder=3, mfc='white' if key in ('leafnu', 'sc0') else col, mew=1.2)
        if rep is not None:
            ax.plot(rep, y, marker='|', color=NAVY, ms=10, mew=1.3, zorder=4)
        ax.text(max(ours, rep or 0) + 1.6, y, '%.2f' % ours, va='center', fontsize=7, color=NAVY)
    ax.set_yticks(ys, [o[1] for o in order], fontsize=7.5)
    ax.tick_params(axis='y', length=0)
    ax.grid(axis='y', visible=False)
    ax.set_xlabel('pooled error on the 1,079 withheld outer speeds (km/s)')
    ax.set_xlim(0, 92)
    ax.set_title('Forecasts of the outer third of 132 rotation curves')
    h = [plt.Line2D([], [], marker='o', ls='', color=TEAL, ms=5.5), plt.Line2D([], [], marker='o', ls='', color=MUTED, ms=5.5),
         plt.Line2D([], [], marker='D', ls='', color=MUTED, ms=4.5), plt.Line2D([], [], marker='|', ls='', color=NAVY, ms=10, mew=1.3)]
    ax.legend(h, ['on the leaf, fitted', 'controls, fitted', 'nothing fitted per galaxy', 'value in the notes'], loc='lower right', fontsize=7.5)
    fig.savefig(path)
    return fig


def fig_population(path, gals, base, pop, aT, ch2pi, G):
    fig, (a, b) = plt.subplots(1, 2, figsize=(5.8, 2.9))
    keys = sorted(base)
    rb = np.array([math.sqrt(np.mean(base[k] ** 2)) for k in keys]); rp = np.array([math.sqrt(np.mean(pop[k] ** 2)) for k in keys])
    better = rp < rb
    lim = [0.3, 200]
    a.plot(lim, lim, color=MUTED, lw=0.8, zorder=1)
    a.plot(rb[better], rp[better], 'o', ms=3.2, color=TEAL, label='better with the constraint (%d)' % better.sum(), zorder=3)
    a.plot(rb[~better], rp[~better], 's', ms=3.2, mfc='white', mec=BRICK, mew=0.8, label='not better (%d)' % (~better).sum(), zorder=2)
    a.set_xscale('log'); a.set_yscale('log'); a.set_xlim(lim); a.set_ylim(lim)
    a.set_xlabel('outer error, two disks alone (km/s)')
    a.set_ylabel('outer error, with the constraint (km/s)')
    a.set_title('The prior lowers most errors')
    a.legend(loc='upper left', fontsize=7)
    cal = [g for g in gals if g['calib']]
    lm = np.array([math.log10(g['Mb']) for g in cal]); lv = np.array([math.log10(g['Vf']) for g in cal])
    b.plot(lm, lv, 'o', ms=3, color=POINT, alpha=0.75, label='%d calibrators' % len(cal), zorder=3)
    xm = np.linspace(lm.min() - 0.2, lm.max() + 0.2, 10)
    b.plot(xm, 0.25 * (xm + math.log10(G * aT)), color=TEAL, lw=1.7, label=r'$v^4=a_T\,GM_b$, center of the data', zorder=4)
    b.plot(xm, 0.25 * (xm + math.log10(G * ch2pi)), color=OCHRE, lw=1.4, ls=(0, (4, 2)), label=r'$v^4=(cH_0/2\pi)\,GM_b$', zorder=4)
    b.set_xlabel(r'baryonic mass $\log_{10}(M_b/M_\odot)$')
    b.set_ylabel(r'flat speed $\log_{10}(v_f$ / km s$^{-1})$')
    b.set_title('The fourth-power prior')
    b.set_ylim(1.45, 2.95)
    b.legend(loc='upper left', fontsize=7, borderaxespad=0.2)
    fig.tight_layout(w_pad=2.0)
    fig.savefig(path)
    return fig


# ------------------------------------------------------------------------------------------------ the transfer

def fig_transfer(path, K, KN):
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 3.0))
    t = np.geomspace(2e-3, 150, 400)
    tp = np.geomspace(0.04, 150, 300)
    Up = (1 + 3 * tp * tp) / (tp * np.sqrt(1 + tp * tp))
    a.plot(tp, Up, color=NAVY, lw=1.4, label='point source $U_p$')
    a.plot(tp, 1 / tp, color=MUTED, lw=1.1, ls=(0, (4, 2)), label='point source, flat plane')
    shades = ['#9fd0d3', '#5aa9ae', '#14767c', '#0b4447']
    for kk, c in zip((0.5, 2.0, 10.0, 60.0), shades):
        a.plot(t, KN.U('U_tan', kk, t), color=c, lw=1.3, label=r'disk, $\ell/h=%g$' % kk)
    a.plot(t, KN.U('UN_tan', 10.0, t), color=OCHRE, lw=1.4, ls=(0, (1, 1.4)), label=r'disk $\ell/h=10$, flat kernel')
    a.set_xscale('log'); a.set_yscale('log')
    a.set_ylim(1e-2, 30)
    a.set_xlabel(r'image radius $t=R/\ell$')
    a.set_ylabel(r'response $U=v^2\ell/(GM_s)$')
    a.set_title('Disks keep a finite outer speed')
    fig.legend(*a.get_legend_handles_labels(), loc='lower center', ncol=3, fontsize=7, handlelength=2.2, bbox_to_anchor=(0.5, -0.12))
    kap = K['kappa']
    b.plot(kap, K['C_tan'], color=TEAL, lw=1.7, label=r'$\Sigma\propto e^{-\kappa\tan\chi}$')
    b.plot(kap, K['C_sin'], color=OCHRE, lw=1.6, ls=(0, (4, 2)), label=r'$\Sigma\propto e^{-\kappa\sin\chi}$')
    b.axhline(3.0, color=MUTED, lw=0.9, ls=(0, (1, 1.5)))
    b.text(8.0, 3.22, 'point source, 3', color=INK, fontsize=7, va='bottom', ha='center')
    b.set_xscale('log')
    b.set_xlabel(r'compactness $\kappa=\ell/h$')
    b.set_ylabel(r'plateau $C=\lim_{t\to\infty}U$')
    b.set_title('The plateau depends on the profile')
    b.legend(loc='lower right', fontsize=7)
    b.set_ylim(0, 4.2)
    fig.tight_layout(w_pad=2.0)
    fig.savefig(path)
    return fig


# ------------------------------------------------------------------------------------------------ two compensation laws

def fig_compensation(path):
    fig, (a, b) = plt.subplots(1, 2, figsize=(5.95, 2.8))
    chi = np.linspace(0.04, np.pi - 0.04, 600)
    F0 = (1 - 2 * chi / np.pi) / np.tan(chi)
    F3 = np.cos(2 * chi) / np.sin(chi)
    a.plot(chi, F0, color=OCHRE, lw=1.6, ls=(0, (4, 2)), label=r'$F_0=(1-2\chi/\pi)\cot\chi$')
    a.plot(chi, F3, color=TEAL, lw=1.7, label=r'$F_3=\cos2\chi/\sin\chi$')
    a.plot(chi, 1 / chi, color=MUTED, lw=1.1, ls=(0, (1, 1.5)), label=r'$1/\chi$')
    a.axhline(0, color='#9aa6b2', lw=0.6)
    a.set_ylim(-2.5, 6)
    a.set_xticks([0, np.pi / 4, np.pi / 2, 3 * np.pi / 4, np.pi], ['0', r'$\pi/4$', r'$\pi/2$', r'$3\pi/4$', r'$\pi$'])
    a.set_xlabel(r'angle $\chi$ from the centrade')
    a.set_ylabel('kernel')
    a.set_title(r'Both kernels are even about $\pi/2$')
    a.legend(loc='upper center', fontsize=7)
    t = np.geomspace(1e-2, 300, 400)
    c = np.arctan(t)
    dF0 = -2 / np.pi / np.tan(c) - (1 - 2 * c / np.pi) / np.sin(c) ** 2
    dF3 = (-2 * np.sin(2 * c) * np.sin(c) - np.cos(2 * c) * np.cos(c)) / np.sin(c) ** 2
    b.plot(t, -t * dF0, color=OCHRE, lw=1.6, ls=(0, (4, 2)), label=r'$F_0$: uniform compensation')
    b.plot(t, -t * dF3, color=TEAL, lw=1.7, label=r'$F_3$: compensation $\propto V-1$')
    b.plot(t, 1 / t, color=MUTED, lw=1.1, ls=(0, (1, 1.5)), label='flat space, $1/t$')
    b.text(250, 3.15, '3', color=TEAL, fontsize=7, ha='right', va='bottom')
    b.text(250, 4 / np.pi * 1.1, r'$4/\pi$', color='#8a5a14', fontsize=7, ha='right', va='bottom')
    b.set_xscale('log'); b.set_yscale('log')
    b.set_xlabel(r'image radius $t=\tan\chi$')
    b.set_ylabel(r'response $U=-\tan\chi\,F^{\prime}$')
    b.set_title('Compensation sets the plateau')
    b.legend(loc='lower left', fontsize=7)
    fig.tight_layout(w_pad=2.0)
    fig.savefig(path)
    return fig


# ------------------------------------------------------------------------------------------------ distances

def fig_distance(path):
    fig, (a, b) = plt.subplots(1, 2, figsize=(5.95, 2.8))
    z = np.linspace(1e-3, 2.3, 300)
    rho = np.log1p(z)
    d = np.arctan(np.sinh(rho))
    Om = 0.334
    E = lambda x: 1 / math.sqrt(Om * (1 + x) ** 3 + 1 - Om)
    dc = np.array([quad(E, 0, zz)[0] for zz in z])
    DLl = (1 + z) * dc
    styles = [(0.0, OCHRE, (0, (4, 2))), (0.5, TEAL, '-'), (1.0, PURPLE, (0, (1, 1.4)))]
    a.plot(z, DLl, color=NAVY, lw=1.2, label=r'flat, $\Omega_m=0.334$')
    for bb, c, ls in styles:
        a.plot(z, (1 + z) * (d + bb * (1 - np.cos(d))), color=c, lw=1.6, ls=ls, label='ruler $r_b$, $b=%g$' % bb)
    a.set_xlabel('redshift $z$')
    a.set_ylabel(r'$H D_L/c$')
    a.set_title('Distance from the deflection')
    a.legend(loc='upper left', fontsize=7)
    for bb, c, ls in styles:
        DL = (1 + z) * (d + bb * (1 - np.cos(d)))
        dm = 5 * np.log10(DL / DLl)
        b.plot(z, dm - dm[0], color=c, lw=1.6, ls=ls, label='$b=%g$' % bb)
    b.axhline(0, color=NAVY, lw=0.8)
    b.set_xlabel('redshift $z$')
    b.set_ylabel(r'$\Delta\mu$ against the flat model (mag)')
    b.set_title('Magnitudes against a flat model')
    b.legend(loc='lower left', fontsize=7)
    fig.tight_layout(w_pad=2.0)
    fig.savefig(path)
    return fig


# ------------------------------------------------------------------------------------------------ the spiral resonance

def orbit(L2, dE):
    """Newtonian motion on the leaf in the potential -F3 (units ell, G M/ell), from rest at the inner turning point."""
    L = math.sqrt(L2)
    En = 1 + L2 / 2 + dE
    Ve = lambda s: L2 / (2 * s * s) - 1 / s + 2 * s
    s = 1.0
    while Ve(s) < En:
        s -= 1e-3
    lo, hi = s, s + 1e-3
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if Ve(mid) >= En else (lo, mid)
    c0 = math.asin(0.5 * (lo + hi))

    def rhs(_, y):
        chi, p, phi = y
        s = math.sin(chi)
        return [p, -(-L2 / s ** 3 + 1 / s ** 2 + 2) * math.cos(chi), L / (s * s)]
    return solve_ivp(rhs, (0, 60.0), [c0, 0.0, 0.0], rtol=1e-10, atol=1e-12, dense_output=True, max_step=0.01)


def fig_spiral(path):
    fig, axes = plt.subplots(1, 2, figsize=(WIDTH, 3.2))
    cases = [(2.0, 0.05, 1, 'One crossing, turn of 225.19 deg'), (2.0, 0.15567, 2, 'Resonance, turn of 180 deg')]
    Rmax = 9.0
    for ax, (L2, dE, ncyc, title) in zip(axes, cases):
        sol = orbit(L2, dE)
        tt = np.linspace(0, sol.t[-1], 40000)
        chi, p, phi = sol.sol(tt)
        turns = np.where((p[:-1] > 0) & (p[1:] <= 0) | (p[:-1] < 0) & (p[1:] >= 0))[0]
        stop = turns[ncyc - 1] + 1 if len(turns) >= ncyc else len(tt)
        chi, p, phi = chi[:stop], p[:stop], phi[:stop]
        hem = np.floor(chi / np.pi * 2 + 1e-12) % 2
        R = np.abs(np.tan(chi)); az = phi + np.pi * hem
        out = np.sign(np.tan(chi) * p) > 0
        x, y = R * np.cos(az), R * np.sin(az)
        x[R > Rmax] = np.nan; y[R > Rmax] = np.nan
        for rr in (3, 6, 9):
            ax.add_patch(plt.Circle((0, 0), rr, fill=False, color=GRIDC, lw=0.8))
        xo, yo = x.copy(), y.copy(); xo[~out] = np.nan; yo[~out] = np.nan
        xi, yi = x.copy(), y.copy(); xi[out] = np.nan; yi[out] = np.nan
        ax.plot(xo, yo, color=TEAL, lw=1.8, label='outward')
        ax.plot(xi, yi, color=BRICK, lw=1.6, ls=(0, (4, 2)), label='returning')
        ax.plot(0, 0, 'o', color=NAVY, ms=3.5)
        ax.set_aspect('equal'); ax.set_xlim(-Rmax * 1.02, Rmax * 1.02); ax.set_ylim(-Rmax * 1.02, Rmax * 1.02)
        ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
        for sp in ax.spines.values():
            sp.set_visible(False)
        ax.set_title(title)
    axes[0].legend(loc='lower left', fontsize=7)
    axes[1].text(0, -Rmax * 1.0, r'rings at 3, 6 and 9 leaf radii; $L^2=2$', ha='center', fontsize=7, color=INK)
    fig.tight_layout(w_pad=1.0)
    fig.savefig(path)
    return fig


# ------------------------------------------------------------------------------------------------ the acceleration relation

def nu_leaf(x):
    """The point law of the leaf as an interpolation function: a = nu(g_N/a0) g_N with a0 = 9 G M/ell^2."""
    return (1 + 1 / (3 * x)) / np.sqrt(1 + 1 / (9 * x))


def nu_emp(x):
    return 1 / (1 - np.exp(-np.sqrt(x)))


def fig_rar(path, gb, go, aTs, n_gal):
    """Left: the radial acceleration relation with the leaf's point law at a_T. Right: the leaf's function and the empirical one,
    read as an interpolation function (bottom axis) and, for a point mass, as the apparent mass at R/ell (top axis)."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(5.95, 3.3))
    lx, ly = np.log10(gb), np.log10(go)
    xs = np.geomspace(gb.min() * 0.8, gb.max() * 1.25, 300)
    a.plot(lx, ly, 'o', ms=1.4, color=POINT, alpha=0.25, mew=0, zorder=2)
    a.plot(np.log10(xs), np.log10(xs), color=MUTED, lw=1.1, ls=(0, (1, 1.5)), zorder=3)
    a.plot(np.log10(xs), np.log10(nu_emp(xs / 1.2e-10) * xs), color=OCHRE, lw=1.5, ls=(0, (4, 2)), zorder=4)
    a.plot(np.log10(xs), np.log10(nu_leaf(xs / aTs) * xs), color=TEAL, lw=1.8, zorder=5)
    a.set_xlim(lx.min() - 0.1, lx.max() + 0.1); a.set_ylim(min(ly.min(), -11.6) - 0.1, ly.max() + 0.1)
    a.set_xlabel(r'baryonic $\log_{10}(g_{\rm bar}$ / m s$^{-2})$')
    a.set_ylabel(r'observed $\log_{10}(v^2/R$ / m s$^{-2})$')
    x = np.geomspace(1e-3, 1e3, 400)
    b.plot(x, nu_leaf(x), color=TEAL, lw=1.8)
    b.plot(x, nu_emp(x), color=OCHRE, lw=1.5, ls=(0, (4, 2)))
    b.plot(x, 1 / np.sqrt(x), color=MUTED, lw=1.0, ls=(0, (5, 1.5, 1, 1.5)))
    b.axhline(1, color=MUTED, lw=1.1, ls=(0, (1, 1.5)))
    b.set_xscale('log'); b.set_yscale('log')
    b.set_ylim(0.8, 40)
    b.set_xlabel(r'$x=g_{\rm N}/a_0$')
    b.set_ylabel(r'$a/g_{\rm N}=M_{\rm app}/M$')
    top = b.secondary_xaxis('top', functions=(lambda z: 1.0 / (3.0 * np.sqrt(np.clip(z, 1e-30, None))),
                                              lambda tt: 1.0 / (9.0 * np.clip(tt, 1e-30, None) ** 2)))
    top.set_xlabel(r'$R/\ell$ for a point mass, $a_0=9GM/\ell^2$', fontsize=plt.rcParams['xtick.labelsize'], color=INK)
    hd = [Line2D([], [], ls='none', marker='o', ms=3, color=POINT, alpha=0.5, mew=0),
          Line2D([], [], color=TEAL, lw=1.8), Line2D([], [], color=OCHRE, lw=1.5, ls=(0, (4, 2))),
          Line2D([], [], color=MUTED, lw=1.1, ls=(0, (1, 1.5))), Line2D([], [], color=MUTED, lw=1.0, ls=(0, (5, 1.5, 1, 1.5)))]
    lb = ['%s radii of %d SPARC galaxies' % (format(len(gb), ','), n_gal), r'leaf point law, $a_0=a_T$',
          r'empirical relation, $g_\dagger=1.2\times10^{-10}$ m s$^{-2}$', r'Newton, $a=g_{\rm N}$', r'deep limit $x^{-1/2}$']
    fig.legend(hd, lb, loc='lower center', ncol=3, bbox_to_anchor=(0.5, -0.01), fontsize=6.8, columnspacing=1.2, handlelength=2.4)
    fig.tight_layout(rect=(0, 0.11, 1, 0.92), w_pad=2.0)
    kw = dict(ha='left', va='top', fontsize=plt.rcParams['axes.titlesize'], fontweight=plt.rcParams['axes.titleweight'],
              color=plt.rcParams['axes.titlecolor'] if plt.rcParams['axes.titlecolor'] != 'auto' else NAVY)
    fig.text(a.get_position().x0, 0.985, 'The point law traces the accelerations', **kw)
    fig.text(b.get_position().x0, 0.985, 'One function, two readings', **kw)
    fig.savefig(path)
    return fig


# ------------------------------------------------------------------------------------------------ all figures from the cached fits

def main(argv=None):
    """Draw every figure of Section sec:trial from the caches that r520_sparc_leaf_fits.py writes, into the paper's figures/."""
    import argparse
    import os
    import pickle
    import sys
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description=main.__doc__)
    ap.add_argument('--data', default=os.path.join(here, 'data'))
    ap.add_argument('--cache', default=os.path.join(here, 'cache'))
    ap.add_argument('--out', default=os.path.normpath(os.path.join(here, '..', 'active_space_companion', 'figures')))
    a = ap.parse_args(argv)
    sys.path.insert(0, here)
    import r520_sparc_leaf_fits as M
    house_style()
    os.makedirs(a.out, exist_ok=True)
    out = lambda n: os.path.join(a.out, n)
    quiet = lambda *x: None
    gals = M.load(a.data)
    summ = M.stage_data(gals, quiet)
    K = M.stage_kernel(a.cache, quiet)
    KN = M.Kernel(K)
    RES = pickle.load(open(os.path.join(a.cache, 'r520_sample_results.pkl'), 'rb'))
    inner = pickle.load(open(os.path.join(a.cache, 'r520_inner_leaf2.pkl'), 'rb'))
    hp = os.path.join(a.cache, 'r520_halo_prior.pkl')
    if os.path.exists(hp):
        RES['outer'].update(pickle.load(open(hp, 'rb')))
    mp = os.path.join(a.cache, 'r520_more_controls.pkl')
    if os.path.exists(mp):
        MC = pickle.load(open(mp, 'rb'))
        RES['outer'].update({k: MC[k] for k in ('light_leaf', 'flat2_iso', 'flat2_nfw')})
    bp = os.path.join(a.cache, 'r520_baryon_controls.pkl')
    if os.path.exists(bp):
        BC = pickle.load(open(bp, 'rb'))
        RES['outer'].update({k: BC[k] for k in ('baryon_leaf', 'baryon_leaf_f', 'star_leaf')})
    rp = os.path.join(a.cache, 'r520_readout_controls.pkl')
    if os.path.exists(rp):
        RES['outer'].update({k: v for k, v in pickle.load(open(rp, 'rb')).items() if k != 'info'})
    f0 = os.path.join(a.cache, 'r520_F0_results.pkl')
    if os.path.exists(f0):
        RES['outer']['leaf2_F0'] = pickle.load(open(f0, 'rb'))['outer']
    for k, nu, aa in (('rar_emp', M.nu_rar, M.A0_UNIT / M.KPC_TO_MS2), ('leafnu', M.nu_leaf, None)):
        RES['full'][k], RES['outer'][k], _ = M.algebraic_forecast(gals, nu, aa)
    full = RES['params']['leaf2']
    RES['outer'].update(M.shared_centre_forecasts(gals))
    pool = {k: M.pooled(v) for k, v in RES['outer'].items()}
    gb, go, used = M.rar_points(gals)
    drawn = [('fig_rotation_curves.png', lambda p: fig_rotation_curves(p, M, KN, M.select_showcase(gals), full, inner)),
             ('fig_outer_errors.png', lambda p: fig_outer_errors(p, pool)),
             ('fig_population.png', lambda p: fig_population(p, gals, RES['outer']['leaf2'], RES['outer']['pop_n4'], summ['aT'], M.CH2PI, M.G)),
             ('fig_transfer.png', lambda p: fig_transfer(p, K, KN)),
             ('fig_compensation.png', fig_compensation), ('fig_spiral.png', fig_spiral),      # fig_distance.png: r520_hubble_law.py --figure
             ('fig_rar.png', lambda p: fig_rar(p, gb, go, summ['aT'] * M.KPC_TO_MS2, used))]
    for name, draw in drawn:
        plt.close(draw(out(name)))
        print('wrote', name)
    atlas(out('sparc_leaf_atlas.pdf'), M, KN, gals, full, inner)
    print('wrote sparc_leaf_atlas.pdf')


if __name__ == '__main__':
    main()
