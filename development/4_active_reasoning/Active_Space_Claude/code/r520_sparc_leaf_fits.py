#!/usr/bin/env python3
"""r520 -- rotation curves on the leaf: SPARC fits, controls, the 2/3 forecast test, the population constraint, diagnostics.

A reproduction, from the published SPARC files, of the galaxy trial described in Part J of the notes (sections 51-56).
Inputs (in ./data beside this script unless --data is given):
  SPARC_Lelli2016c.mrt        Table 1 of Lelli, McGaugh & Schombert (2016), AJ 152, 157 (175 galaxies)
  MassModels_Lelli2016c.mrt   their mass models: R, Vobs, e_Vobs, Vgas, Vdisk, Vbul, SBdisk, SBbul (3,391 radii)
  eilers2019_table1.csv       Eilers, Hogg, Rix & Ness (2019), ApJ 871, 120, Table 1 (38 bins), as the archive embeds it
Model (Part J, section 52): a thin axisymmetric disk on one hemisphere of a great two-sphere of the leaf, density
  Sigma ~ exp(-kappa q(chi)), q = sin chi or tan chi, kappa = ell/h; the projective point law F3(theta) = cos 2theta / sin theta;
  Psi(chi) = (1/M_s) int F3(theta) Sigma l^2 sin chi' dchi' dphi;  v^2 = (G M_s/ell) U(t),  U = -tan chi Psi'(chi),  t = R/ell = tan chi.
Control (Part J, section 53): the same masses at their image radii t' = tan chi' with the flat ring kernel (2/pi) K(m)/(t + t'),
  m = 4 t t'/(t + t')^2, and U_N = -t dPsi_N/dt.
Units: kpc, km/s, solar masses; G = 4.30091e-6 kpc (km/s)^2 / Msun.
Controls: the same population prior given to an isothermal and an NFW halo; two laws with nothing fitted per galaxy, the
  empirical radial acceleration relation and the leaf's point law read as an interpolation function (the companion's
  Proposition prop:twoviews), applied radius by radius to the catalogued baryons.
Further controls: two tan disks shaped by the 3.6 micron light on each trial leaf, with the radius alone fitted; and two free
  disks on their flat (Newtonian) image with an isothermal or NFW halo, five free numbers.
The observed baryons, gas included: SPARC's Newtonian curves of the stellar disk (M/L 0.5), the bulge (0.7) and the gas
  (1.33 HI) are each decomposed into non-negative masses on exponential disks and rings of the image plane (scale lengths
  0.05 to 12 R_d) whose Newtonian curves reproduce them, with a soft constraint to the catalogued masses; the leaf responses
  of these image profiles are tabulated once (r520_kernel_img.npz, checked against Freeman's exponential disk). Fitted: the
  radius alone, or the radius and a common stellar mass-to-light factor (0.3 to 3), against the halos' two numbers; and,
  as the light control done with this exact basis, all of M_b in the shape of the stars with the radius alone.
The kernel of weight zero: the same two tan disks with F0 = (1 - 2 chi/pi) cot chi, the even Green's function of the Laplacian of
  the events with a uniform compensation, in place of F3 (r520_kernel_F0.npz), forecast and fitted to all radii.
The weight of the density scanned (sec^j chi, j = 3 to -3), the reading point to point with the exact catalogued masses,
  how much that reading concentrates the gas, and the plateau control (the shared centre with other shapes of D).
The shared centre (the collective rule of ChatGPT's edition 0.15 of the notes, recomputed here): the catalogue's Newtonian baryons
  plus the regular part of the leaf's point response to the whole baryonic mass at the centre, with ell from the arena law and
  nothing fitted per galaxy, or one speed factor per galaxy; and the observed baryons on a leaf of that radius.
Readouts of the density: the observed components put on the leaf either with the mass that the image shows (j3, as above) or
  with the image surface density read as the leaf's own, point to point (j0: an image ring of radius ell tan chi weighs cos^3 chi
  of its image mass), with the true leaf mass or with the catalogued mass restored (norm), for F3 and F0; the radius alone fitted
  (r520_kernel_readout_*.npz).
Usage:  python r520_sparc_leaf_fits.py [--data DIR] [--cache DIR] [--tables DIR] [--fresh]
  The first run (or --fresh) builds the response grid (about half a minute) and fits every prescription to every galaxy
  (about nine minutes on one core), caching both in --cache (default ./cache); later runs read the cache and print every
  number of the companion's Section sec:trial in about ten seconds, writing the tables to --tables (default ./tables).
  Then  python r520_figures.py  draws every figure of that section into ../active_space_companion/figures.
NumPy and SciPy; no randomness except the seeded bootstrap (seed 520).
"""
import argparse
import ast
import json
import math
import os
import sys
import time

import numpy as np
from scipy.stats import spearmanr
from numpy.polynomial.legendre import leggauss
from scipy.special import ellipkm1
from scipy.interpolate import RectBivariateSpline, CubicSpline
from scipy.optimize import least_squares, nnls

G = 4.30091e-6                       # kpc (km/s)^2 / Msun
KPC_TO_MS2 = 1e6 / 3.0856775814913673e19   # (km/s)^2/kpc -> m/s^2
A0_UNIT = 1.2e-10                    # m/s^2, the unit in which Part J quotes a_T
HERE = os.path.dirname(os.path.abspath(__file__))

# ============================================================================================================== data


def read_table1(path):
    T = {}
    for line in open(path):
        p = line.split()
        if len(p) != 19 or not p[1].isdigit():
            continue
        v = [float(x) for x in p[2:18]]
        T[p[0]] = dict(T=int(p[1]), D=v[0], eD=v[1], fD=int(v[2]), Inc=v[3], eInc=v[4], L36=v[5], eL36=v[6], Reff=v[7],
                       SBeff=v[8], Rd=v[9], SBd=v[10], MHI=v[11], RHI=v[12], Vf=v[13], eVf=v[14], Q=int(v[15]))
    return T


def read_massmodels(path, names):
    rows = {}
    for line in open(path):
        p = line.split()
        if len(p) != 10 or p[0] not in names:
            continue
        rows.setdefault(p[0], []).append([float(x) for x in p[1:]])
    out = {}
    for k, r in rows.items():
        a = np.array(r)
        a = a[np.argsort(a[:, 1], kind='stable')]
        out[k] = dict(D=a[:, 0], R=a[:, 1], V=a[:, 2], eV=a[:, 3], Vgas=a[:, 4], Vdisk=a[:, 5], Vbul=a[:, 6], SBd=a[:, 7], SBb=a[:, 8])
    return out


def load(data_dir):
    T1 = read_table1(os.path.join(data_dir, 'SPARC_Lelli2016c.mrt'))
    MM = read_massmodels(os.path.join(data_dir, 'MassModels_Lelli2016c.mrt'), T1)
    gals = []
    for name in sorted(T1):
        t, m = T1[name], MM[name]
        Lb = float(np.max(m['R'] * m['Vbul'] ** 2) / G) if np.any(m['Vbul'] > 0) else 0.0     # bulge luminosity, M/L = 1 template
        L = t['L36'] * 1e9
        Mb = 1.33 * t['MHI'] * 1e9 + 0.5 * (L - Lb) + 0.7 * Lb
        V2cat = m['Vgas'] * np.abs(m['Vgas']) + 0.5 * m['Vdisk'] * np.abs(m['Vdisk']) + 0.7 * m['Vbul'] * np.abs(m['Vbul'])
        N = len(m['R'])
        g = dict(name=name, N=N, Mb=Mb, Lb=Lb, Vcat2=V2cat, Vcat=np.sqrt(np.clip(V2cat, 0, None)), ntrain=(2 * N) // 3 if N >= 9 else None,
                 calib=(t['Vf'] > 0 and t['Q'] in (1, 2) and t['Inc'] >= 30.0))
        g.update({k: t[k] for k in t})
        g.update({k: m[k] for k in ('R', 'V', 'eV', 'Vgas', 'Vdisk', 'Vbul', 'SBd', 'SBb')})
        gals.append(g)
    return gals


def eilers(data_dir):
    a = np.loadtxt(os.path.join(data_dir, 'eilers2019_table1.csv'), delimiter=',', skiprows=1)
    return dict(R=a[:, 0], V=a[:, 1], sm=a[:, 2], sp=a[:, 3])


def extract_eilers_from_archive(numerics_path, out_csv):
    """Write the archive's embedded copy of Eilers et al. (2019) Table 1 (a tuple named _V41_EILERS) as CSV."""
    tree = ast.parse(open(numerics_path).read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, 'id', '') == '_V41_EILERS' for t in node.targets):
            rows = ast.literal_eval(node.value)
            with open(out_csv, 'w') as f:
                f.write('R_kpc,vc_kms,sigma_minus_kms,sigma_plus_kms\n')
                for r in rows:
                    f.write('%.2f,%.2f,%.2f,%.2f\n' % r)
            return len(rows)
    raise ValueError('table not found')


def chi2_and_outer(gals, model):
    """model(g, idx) -> predicted speeds at the radii idx; returns the full chi^2 and the pooled outer squared errors."""
    c2 = 0.0
    for g in gals:
        v = model(g, np.arange(g['N']))
        c2 += float(np.sum(((v - g['V']) / g['eV']) ** 2))
    return c2


def stage_data(gals, log):
    N = sum(g['N'] for g in gals)
    log('galaxies %d, radii %d, zero quoted errors %d' % (len(gals), N, sum(int(np.sum(g['eV'] <= 0)) for g in gals)))
    c2 = sum(float(np.sum(((g['Vcat'] - g['V']) / g['eV']) ** 2)) for g in gals)
    fc = [g for g in gals if g['ntrain'] is not None]
    res = np.concatenate([g['Vcat'][g['ntrain']:] - g['V'][g['ntrain']:] for g in fc])
    log('catalogue Newtonian baryons (gas 1, disk 0.5, bulge 0.7): full chi2 %.1f; forecast set %d galaxies, %d withheld speeds, '
        'pooled outer RMS %.2f km/s' % (c2, len(fc), len(res), math.sqrt(np.mean(res ** 2))))
    cal = [g for g in gals if g['calib']]
    la = np.array([math.log10(g['Vf'] ** 4 / (G * g['Mb']) * KPC_TO_MS2) for g in cal])
    log('calibrators (Vf > 0, Q 1 or 2, Inc >= 30): %d; a_T = %.4f x 1.2e-10 m/s^2, s_T = %.4f dex' % (len(cal), 10 ** la.mean() / A0_UNIT, la.std(ddof=1)))
    h1 = np.array([math.log10(g['Mb'] / g['Rd'] ** 2) for g in cal]); h2 = np.array([math.log10(g['Rd'] / g['Vf'] ** 2) for g in cal])
    log('strict similarity: SD of log10(M_b/h^2) %.3f dex and of log10(h/V_f^2) %.3f dex' % (h1.std(ddof=1), h2.std(ddof=1)))
    lv = np.array([math.log10(g['Vf']) for g in cal]); lm = np.array([math.log10(g['Mb']) for g in cal])
    slope = np.polyfit(lv, lm, 1)[0]
    log('vertical least squares of log M_b on log V_f over the calibrators: slope %.2f' % slope)
    return dict(c2_cat=c2, rms_cat=math.sqrt(np.mean(res ** 2)), n_fc=len(fc), n_out=len(res), aT=10 ** la.mean() / KPC_TO_MS2,
                sT=la.std(ddof=1), sd_h1=h1.std(ddof=1), sd_h2=h2.std(ddof=1), slope=slope)

# ============================================================================================================== kernel

XG, WG = leggauss(12)


def _phi_rule():
    """Azimuths on [0, pi] graded geometrically toward both ends, where the bounded remainder has its near-kinks."""
    k = np.pi * 2.0 ** -np.arange(1, 26)
    b = np.unique(np.concatenate([[0.0, np.pi], k, np.pi - k]))
    a, c = b[:-1], b[1:]
    xg, wg = leggauss(8)
    x = ((0.5 * (a + c))[:, None] + (0.5 * (c - a))[:, None] * xg[None, :]).ravel()
    w = ((0.5 * (c - a))[:, None] * wg[None, :]).ravel()
    return x, w


PHI, PHW = _phi_rule()


def breakpoints(c0):
    """Panels on [0, pi/2] graded geometrically toward c0 (the log singularity of the ring kernel) and toward pi/2."""
    hp = 0.5 * np.pi
    pts = [np.linspace(0.0, hp, 80)]
    k = 2.0 ** -np.arange(0, 42)
    dl = min(c0, 0.02)
    if dl > 0:
        pts.append(c0 - dl * k)
    dr = min(hp - c0, 0.02)
    if dr > 0:
        pts.append(c0 + dr * k)
    e = hp - c0
    if e > 0:
        q = hp - e * (2.0 ** np.arange(1, 40) - 1.0)
        pts.append(q[q > hp - 0.05])
    pts.append([c0])
    p = np.unique(np.clip(np.concatenate([np.atleast_1d(x) for x in pts]), 0.0, hp))
    p = p[np.concatenate([[True], np.diff(p) > 1e-15 * (1.0 + p[1:])])]
    return p


def nodes(c0):
    p = breakpoints(c0)
    a, b = p[:-1], p[1:]
    x = (0.5 * (a + b))[:, None] + (0.5 * (b - a))[:, None] * XG[None, :]
    w = (0.5 * (b - a))[:, None] * WG[None, :]
    return x.ravel(), w.ravel()


def ring_leaf(c0, cp):
    """G(chi0, chi') = int_0^{2pi} F3(theta) dphi on the unit two-sphere, F3 = cos 2theta / sin theta, via the two chords."""
    sp_, sm_ = np.sin(0.5 * (c0 + cp)), np.sin(0.5 * (c0 - cp))
    cp_, cm_ = np.cos(0.5 * (c0 + cp)), np.cos(0.5 * (c0 - cp))
    Ia = 4.0 * ellipkm1(np.maximum((sm_ / sp_) ** 2, 1e-280)) / (2.0 * np.abs(sp_))   # int dphi / |x - x'|
    Ib = 4.0 * ellipkm1((cp_ / cm_) ** 2) / (2.0 * np.abs(cm_))             # int dphi / |x + x'|
    ct = np.cos(c0) * np.cos(cp)[:, None] + np.sin(c0) * np.sin(cp)[:, None] * np.cos(PHI)[None, :]
    s = np.sqrt(np.clip(1.0 - ct * ct, 0.0, None))
    reg = 2.0 * ((-1.0 / (1.0 + np.sqrt(1.0 + s)) - 2.0 * s) @ PHW)
    return Ia + Ib + reg


def ring_leaf_F0(c0, cp):
    """The same ring average for the other kernel of the events, F0 = (1 - 2 theta/pi) cot theta = 1/sin theta + R0(theta), with
    R0 bounded (-2/pi - delta/2 within delta of either pole): the chords of ring_leaf and a regular remainder."""
    sp_, sm_ = np.sin(0.5 * (c0 + cp)), np.sin(0.5 * (c0 - cp))
    cp_, cm_ = np.cos(0.5 * (c0 + cp)), np.cos(0.5 * (c0 - cp))
    Ia = 4.0 * ellipkm1(np.maximum((sm_ / sp_) ** 2, 1e-280)) / (2.0 * np.abs(sp_))
    Ib = 4.0 * ellipkm1((cp_ / cm_) ** 2) / (2.0 * np.abs(cm_))
    ct = np.clip(np.cos(c0) * np.cos(cp)[:, None] + np.sin(c0) * np.sin(cp)[:, None] * np.cos(PHI)[None, :], -1.0, 1.0)
    s = np.sqrt(np.clip(1.0 - ct * ct, 0.0, None))
    th = np.arccos(ct)
    with np.errstate(divide='ignore', invalid='ignore'):
        R0 = np.where(s > 1e-6, ((1.0 - 2.0 * th / np.pi) * ct - 1.0) / s, -2.0 / np.pi - 0.5 * np.minimum(th, np.pi - th))
    reg = 2.0 * ((-1.0 / (1.0 + np.sqrt(1.0 + s)) + R0) @ PHW)
    return Ia + Ib + reg


def ring_flat(t0, tp):
    """(1/2pi) int_0^{2pi} dphi / |t - t'| in the plane = (2/pi) K(m)/(t + t'), m = 4 t t'/(t + t')^2."""
    return (2.0 / np.pi) * ellipkm1(np.maximum(((t0 - tp) / (t0 + tp)) ** 2, 1e-280)) / (t0 + tp)


def Zfun(kappas, prof):
    p = np.linspace(0.0, 0.5 * np.pi, 2001)
    a, b = p[:-1], p[1:]
    x = ((0.5 * (a + b))[:, None] + (0.5 * (b - a))[:, None] * XG[None, :]).ravel()
    w = ((0.5 * (b - a))[:, None] * WG[None, :]).ravel()
    q = np.sin(x) if prof == 'sin' else np.tan(x)
    return np.exp(-np.outer(kappas, q)) @ (w * np.sin(x))


def psi_leaf(c0, kappas, prof, Z, ring=None):
    x, w = nodes(c0)
    g = w * np.sin(x) * (ring_leaf if ring is None else ring)(c0, x) / (2.0 * np.pi)
    q = np.sin(x) if prof == 'sin' else np.tan(x)
    with np.errstate(over='ignore'):
        E = np.exp(-np.outer(kappas, q))
    return (E @ g) / Z


def psi_flat(t0, kappas, prof, Z):
    c0 = math.atan(t0)
    x, w = nodes(c0)
    x = x[x < 0.5 * np.pi - 1e-12]; w = w[:len(x)]
    tp = np.tan(x)
    g = w * np.sin(x) * ring_flat(t0, tp)
    q = np.sin(x) if prof == 'sin' else tp
    E = np.exp(-np.outer(kappas, q))
    return (E @ g) / Z


def U_leaf(t, kappas, prof, Z, ring=None):
    """U = -tan chi dPsi/dchi by a fourth-order central difference with a step graded to the local scale."""
    c0 = math.atan(t)
    h = 1e-3 * min(c0, 0.5 * np.pi - c0, 0.05)
    f = [psi_leaf(c0 + j * h, kappas, prof, Z, ring) for j in (-2, -1, 1, 2)]
    d = (f[0] - 8 * f[1] + 8 * f[2] - f[3]) / (12 * h)
    return -t * d


def U_flat(t, kappas, prof, Z):
    """U_N = -t dPsi_N/dt = -dPsi_N/d ln t."""
    h = 1e-3
    f = [psi_flat(t * math.exp(j * h), kappas, prof, Z) for j in (-2, -1, 1, 2)]
    return -(f[0] - 8 * f[1] + 8 * f[2] - f[3]) / (12 * h)


def plateau(kappas, prof, Z, ring=None):
    """C = Psi''(pi/2), with Psi even about the equator."""
    hp, h = 0.5 * np.pi, 2e-3
    p0, p1, p2 = (psi_leaf(hp - j * h, kappas, prof, Z, ring) for j in (0, 1, 2))
    return (-p2 + 16 * p1 - 30 * p0 + 16 * p1 - p2) / (12 * h * h)


KGRID = np.geomspace(0.40, 70.0, 367)
TGRID = np.geomspace(1.5e-4, 200.0, 201)


def stage_kernel(cache, log):
    path = os.path.join(cache, 'r520_kernel.npz')
    if os.path.exists(path):
        log('kernel: loaded %s' % os.path.basename(path))
        return dict(np.load(path))
    out = dict(kappa=KGRID, t=TGRID)
    t0 = time.time()
    for prof in ('sin', 'tan'):
        Z = Zfun(KGRID, prof)
        out['Z_' + prof] = Z
        out['U_' + prof] = np.array([U_leaf(t, KGRID, prof, Z) for t in TGRID]).T
        out['UN_' + prof] = np.array([U_flat(t, KGRID, prof, Z) for t in TGRID]).T
        out['C_' + prof] = plateau(KGRID, prof, Z)
        log('kernel %s: built in %.0f s' % (prof, time.time() - t0))
    np.savez(path, **out)
    return out


class Kernel:
    """Cubic splines of ln U over (ln kappa, ln t), and of C over ln kappa."""

    def __init__(self, K):
        self.lk, self.lt = np.log(K['kappa']), np.log(K['t'])
        self.s = {}
        self.logs = {}
        for key in ('U_sin', 'U_tan', 'UN_sin', 'UN_tan'):
            U = K[key]
            if not np.all(np.isfinite(U)):
                raise ValueError('nonfinite response in %s' % key)
            self.logs[key] = bool(np.all(U > 0))                              # ln U where positive; U itself where not
            self.s[key] = RectBivariateSpline(self.lk, self.lt, np.log(U) if self.logs[key] else U, kx=3, ky=3)
        self.c = {p: CubicSpline(self.lk, K['C_' + p]) for p in ('sin', 'tan')}

    def U(self, key, kappa, t):
        v = self.s[key].ev(np.log(kappa) * np.ones_like(t), np.log(t))
        return np.exp(v) if self.logs[key] else v

    def C(self, prof, kappa):
        return float(self.c[prof](math.log(kappa)))

# ============================================================================================================== fits


def ell_bounds(g):
    lo = max(g['R'].max() / 150.0, g['Rd'] / 4.0)
    hi = min(500.0 * g['Rd'], 4500.0 * g['R'].min())
    return lo, hi


def leaf_v(KN, key, g, R, ell, kaps, ws, f=1.0):
    t = R / ell
    U = sum(w * KN.U(key, k, t) for k, w in zip(kaps, ws))
    v2 = G * f * g['Mb'] / ell * U
    return np.sqrt(np.clip(v2, 0.0, None))


def unpack(x, ncomp, free):
    ell = math.exp(x[0])
    if ncomp == 1:
        kaps, ws = [math.exp(x[1])], [1.0]
        rest = x[2:]
    else:
        kaps, ws = [math.exp(x[1]), math.exp(x[2])], [x[3], 1.0 - x[3]]
        rest = x[4:]
    f = math.exp(rest[0]) if free else 1.0
    return ell, kaps, ws, f


def fit_leaf(KN, g, idx, prof='tan', ncomp=2, free=False, kmin=0.45, kmax=60.0, kern='U', penalty=None):
    """Bounded least squares over (ln ell, ln kappa_i, w[, ln f]) from a grid of starts and the one-component solution."""
    key = kern + '_' + prof
    R, V, eV = g['R'][idx], g['V'][idx], g['eV'][idx]
    lo, hi = ell_bounds(g)
    if not lo < hi:
        return None
    lb = [math.log(lo)] + [math.log(kmin)] * ncomp + ([0.0] if ncomp == 2 else []) + ([math.log(0.1)] if free else [])
    ub = [math.log(hi)] + [math.log(kmax)] * ncomp + ([1.0] if ncomp == 2 else []) + ([math.log(10.0)] if free else [])

    def resid(x):
        ell, kaps, ws, f = unpack(x, ncomp, free)
        r = (leaf_v(KN, key, g, R, ell, kaps, ws, f) - V) / eV
        if penalty is not None:
            C = sum(w * KN.C(prof, k) for k, w in zip(kaps, ws))
            r = np.append(r, penalty(ell, C, f))
        return r

    # coarse grid
    ells = np.geomspace(lo, hi, 14)
    ks = np.geomspace(kmin, kmax, 12)
    best = []
    for ell in ells:
        t = R / ell
        Us = np.array([KN.U(key, k, t) for k in ks])                      # (nk, nR)
        if ncomp == 1:
            for i, k in enumerate(ks):
                v = np.sqrt(np.clip(G * g['Mb'] / ell * Us[i], 0, None))
                best.append((float(np.sum(((v - V) / eV) ** 2)), [math.log(ell), math.log(k)]))
        else:
            for i in range(len(ks)):
                for j in range(i + 1, len(ks)):
                    for w in (0.2, 0.5, 0.8):
                        v = np.sqrt(np.clip(G * g['Mb'] / ell * (w * Us[i] + (1 - w) * Us[j]), 0, None))
                        best.append((float(np.sum(((v - V) / eV) ** 2)), [math.log(ell), math.log(ks[i]), math.log(ks[j]), w]))
    best.sort(key=lambda z: z[0])
    starts = [b[1] for b in best[:6]]
    if ncomp == 2:                                                           # seeds from the one-component solution
        one = fit_leaf(KN, g, idx, prof, 1, False, kmin, kmax, kern)
        if one is not None:
            le, lk = math.log(one['ell']), math.log(one['kappa'][0])
            starts += [[le, lk, lk, 0.5], [le, max(lk - 1.1, math.log(kmin)), min(lk + 1.1, math.log(kmax)), 0.5]]
    if free:
        starts = [s + [0.0] for s in starts]
    out = None
    for s in starts:
        s = np.clip(np.array(s, float), np.array(lb) + 1e-9, np.array(ub) - 1e-9)
        try:
            r = least_squares(resid, s, bounds=(lb, ub), method='trf', x_scale=1.0, max_nfev=400, xtol=1e-10, ftol=1e-10)
        except Exception:
            continue
        if out is None or r.cost < out.cost:
            out = r
    ell, kaps, ws, f = unpack(out.x, ncomp, free)
    chi2 = float(np.sum(((leaf_v(KN, key, g, R, ell, kaps, ws, f) - V) / eV) ** 2))
    return dict(ell=ell, kappa=kaps, w=ws, f=f, chi2=chi2, cost=2 * out.cost, prof=prof, key=key)


def predict_leaf(KN, g, p, idx, kern=None):
    key = (kern + '_' + p['prof']) if kern else p['key']
    return leaf_v(KN, key, g, g['R'][idx], p['ell'], p['kappa'], p['w'], p['f'])


def v_iso(R, rho0, rc):
    x = R / rc
    return 4 * math.pi * G * rho0 * rc * rc * (1.0 - np.arctan(x) / x)


def v_nfw(R, rhos, rs):
    x = R / rs
    return 4 * math.pi * G * rhos * rs ** 3 * (np.log1p(x) - x / (1.0 + x)) / R


def _nfw_peak():
    from scipy.optimize import minimize_scalar
    r = minimize_scalar(lambda x: -(math.log1p(x) - x / (1.0 + x)) / x, bounds=(1.0, 4.0), method='bounded', options=dict(xatol=1e-12))
    return -r.fun


NFW_VMAX2 = _nfw_peak()      # max over x of [ln(1+x) - x/(1+x)]/x (at x = 2.163): V_max^2 = 4 pi G rho_s r_s^2 NFW_VMAX2


def fit_halo(g, idx, kind, penalty=None):
    """Catalogue baryons plus a fitted halo. With a penalty, the population prior acts on the halo's flat speed: the asymptotic
    speed of the pseudo-isothermal sphere, or the peak speed of the NFW halo."""
    R, V, eV, Vb2 = g['R'][idx], g['V'][idx], g['eV'][idx], g['Vcat2'][idx]
    f = v_iso if kind == 'iso' else v_nfw
    lb, ub = [math.log(1e3), math.log(0.01)], [math.log(1e12), math.log(500.0)]
    flat = 1.0 if kind == 'iso' else NFW_VMAX2

    def resid(x):
        v2 = Vb2 + f(R, math.exp(x[0]), math.exp(x[1]))
        r = (np.sqrt(np.clip(v2, 0, None)) - V) / eV
        if penalty is not None:
            r = np.append(r, penalty.of_lv(0.5 * math.log10(4 * math.pi * G * math.exp(x[0]) * math.exp(2 * x[1]) * flat)))
        return r
    out = None
    for a in np.linspace(math.log(1e5), math.log(1e10), 6):
        for b in np.linspace(math.log(0.3), math.log(80.0), 5):
            r = least_squares(resid, [a, b], bounds=(lb, ub), method='trf', max_nfev=300, xtol=1e-10, ftol=1e-10)
            if out is None or r.cost < out.cost:
                out = r
    p = [math.exp(out.x[0]), math.exp(out.x[1])]
    chi2 = 2 * out.cost if penalty is None else float(np.sum(((np.sqrt(np.clip(Vb2 + f(R, *p), 0, None)) - V) / eV) ** 2))
    return dict(p=p, chi2=chi2, kind=kind)


def predict_halo(g, p, idx):
    f = v_iso if p['kind'] == 'iso' else v_nfw
    return np.sqrt(np.clip(g['Vcat2'][idx] + f(g['R'][idx], *p['p']), 0, None))

# ============================================================================================================== showcase and forecast


def select_showcase(gals, edges=(0.0, 80.0, 120.0, 150.0, 200.0, 250.0, 1e9)):
    """In each bin of flat speed, the quality-1 galaxy with inclination >= 30 deg and at least 9 radii that has the most radii;
    a tie goes to the larger extent R_max/R_d. The rule looks at the data only, not at any fit."""
    out = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        c = [g for g in gals if g['Q'] == 1 and g['Inc'] >= 30.0 and g['N'] >= 9 and lo < g['Vf'] <= hi]
        if c:
            out.append(max(c, key=lambda g: (g['N'], g['R'].max() / g['Rd'])))
    return out


def population_penalty(gals, g, exponent=4.0, width_div=1.0, center=None, exclude=None):
    """Penalty on the outer speed of the fitted disk, centred on the relation M ~ V^n of the other calibrators (the target's own
    label left out), with the width in log speed of the fourth-power relation: s_T/4 dex. For n = 4 it is
    [log10(C^2 G M_s^2/(ell^2 M_b)) - log10 a_T]/s_T."""
    cal = [c for c in gals if c['calib'] and c['name'] != g['name'] and (exclude is None or c['name'] not in exclude)]
    la = np.array([math.log10(c['Vf'] ** 4 / (G * c['Mb'])) for c in cal])
    sv = la.std(ddof=1) / 4.0 / width_div                                    # width in log10 speed
    if exponent is None:                                                     # a common geometric-mean speed
        lv_target = float(np.mean([math.log10(c['Vf']) for c in cal]))
    else:
        b = float(np.mean([exponent * math.log10(c['Vf']) - math.log10(c['Mb']) for c in cal]))
        lv_target = (math.log10(g['Mb']) + b) / exponent
    if center is not None:                                                   # a fixed a_T in (km/s)^2/kpc, fourth power
        lv_target = 0.25 * (math.log10(center) + math.log10(G * g['Mb']))

    def pen(ell, C, f):
        lv = 0.5 * math.log10(max(C, 1e-12) * G * f * g['Mb'] / ell)        # outer speed of the fitted disk
        return (lv - lv_target) / sv
    pen.of_lv = lambda lv: (lv - lv_target) / sv
    return pen


def forecast(KN, gals, g, kind, **kw):
    """Fit the inner floor(2N/3) speeds and predict the rest; returns the parameters and the outer residuals."""
    idx_in, idx_out = np.arange(g['ntrain']), np.arange(g['ntrain'], g['N'])
    if kind == 'cat':
        return None, g['Vcat'][idx_out] - g['V'][idx_out]
    if kind in ('iso', 'nfw', 'iso_pop', 'nfw_pop'):
        pen = population_penalty(gals, g, **kw) if kind.endswith('_pop') else None
        p = fit_halo(g, idx_in, kind[:3], penalty=pen)
        return p, predict_halo(g, p, idx_out) - g['V'][idx_out]
    pen = population_penalty(gals, g, **kw) if kind == 'leaf2_pop' else None
    spec = dict(leaf1_sin=('sin', 1, False, 0.45, 'U'), leaf1_tan=('tan', 1, False, 0.45, 'U'), leaf2_sin=('sin', 2, False, 0.45, 'U'),
                leaf2=('tan', 2, False, 0.45, 'U'), leaf2_pop=('tan', 2, False, 0.45, 'U'), leaf2_hle=('tan', 2, False, 1.0, 'U'),
                leaf2_free=('tan', 2, True, 0.45, 'U'), flat2_refit=('tan', 2, False, 0.45, 'UN'))[kind]
    p = fit_leaf(KN, g, idx_in, spec[0], spec[1], spec[2], kmin=spec[3], kern=spec[4], penalty=pen)
    return p, predict_leaf(KN, g, p, idx_out) - g['V'][idx_out]


def summarize_params(p):
    return dict(ell=p['ell'], h1=p['ell'] / p['kappa'][0], h2=(p['ell'] / p['kappa'][1]) if len(p['kappa']) > 1 else float('nan'),
                w=p['w'][0], chi2=p['chi2'])


FULL_KINDS = ('iso', 'nfw', 'leaf1_sin', 'leaf1_tan', 'leaf2_sin', 'leaf2', 'leaf2_hle', 'leaf2_free', 'flat2_refit')
POP_VARIANTS = (('n4', dict(exponent=4.0)), ('n3', dict(exponent=3.0)), ('n3.5', dict(exponent=3.5)), ('n4.5', dict(exponent=4.5)),
                ('geomean', dict(exponent=None)), ('n4_fold', None), ('n4_cH', 'cH'), ('n4_narrow', dict(exponent=4.0, width_div=4.0)),
                ('n4_exact', dict(exponent=4.0, width_div=1e3)), ('n4_exact_cH', 'cH_exact'))
CH2PI = 299792.458 * 0.070 / (2.0 * math.pi)                                # c H0/(2 pi) in (km/s)^2/kpc for H0 = 70 km/s/Mpc


def full_fit(KN, g, kind):
    idx = np.arange(g['N'])
    if kind in ('iso', 'nfw'):
        return fit_halo(g, idx, kind)
    spec = dict(leaf1_sin=('sin', 1, False, 0.45, 'U'), leaf1_tan=('tan', 1, False, 0.45, 'U'), leaf2_sin=('sin', 2, False, 0.45, 'U'),
                leaf2=('tan', 2, False, 0.45, 'U'), leaf2_hle=('tan', 2, False, 1.0, 'U'), leaf2_free=('tan', 2, True, 0.45, 'U'),
                flat2_refit=('tan', 2, False, 0.45, 'UN'))[kind]
    return fit_leaf(KN, g, idx, spec[0], spec[1], spec[2], kmin=spec[3], kern=spec[4])


def stage_sample(KN, gals, log):
    """Every prescription on every galaxy (full chi^2) and on the forecast set (pooled outer error), with the population variants."""
    names = [g['name'] for g in gals]
    cal = sorted(g['name'] for g in gals if g['calib'])
    fold = {n: i % 5 for i, n in enumerate(cal)}
    res = dict(full={}, outer={}, params={})
    t0 = time.time()
    res['full']['cat'] = {g['name']: float(np.sum(((g['Vcat'] - g['V']) / g['eV']) ** 2)) for g in gals}
    for kind in FULL_KINDS:
        res['full'][kind], res['params'][kind] = {}, {}
        for g in gals:
            p = full_fit(KN, g, kind)
            if p is None:
                continue
            res['full'][kind][g['name']] = float(p['chi2'])
            res['params'][kind][g['name']] = p
        log('full fits %-12s chi2 %12.1f over %d galaxies (%.0f s)' % (kind, sum(res['full'][kind].values()), len(res['full'][kind]), time.time() - t0))
    # the best leaf image with the flat kernel, unchanged
    res['full']['flat2_matched'] = {}
    for g in gals:
        p = res['params']['leaf2'].get(g['name'])
        if p is not None:
            v = predict_leaf(KN, g, p, np.arange(g['N']), kern='UN')
            res['full']['flat2_matched'][g['name']] = float(np.sum(((v - g['V']) / g['eV']) ** 2))
    fc = [g for g in gals if g['ntrain'] is not None]
    for kind in ('cat', 'iso', 'nfw', 'leaf1_sin', 'leaf1_tan', 'leaf2_sin', 'leaf2', 'leaf2_hle', 'leaf2_free', 'flat2_refit'):
        res['outer'][kind] = {}
        for g in fc:
            p, r = forecast(KN, gals, g, kind)
            res['outer'][kind][g['name']] = r
        log('forecast %-12s pooled outer RMS %6.2f km/s (%.0f s)' % (kind, pooled(res['outer'][kind]), time.time() - t0))
    for tag, kw in POP_VARIANTS:
        res['outer']['pop_' + tag] = {}
        for g in fc:
            if kw is None:
                ex = {n for n in cal if fold[n] == (fold[g['name']] if g['name'] in fold else names.index(g['name']) % 5)}
                p, r = forecast(KN, gals, g, 'leaf2_pop', exponent=4.0, exclude=ex)
            elif kw == 'cH':
                p, r = forecast(KN, gals, g, 'leaf2_pop', exponent=4.0, center=CH2PI)
            elif kw == 'cH_exact':
                p, r = forecast(KN, gals, g, 'leaf2_pop', exponent=4.0, center=CH2PI, width_div=1e3)
            else:
                p, r = forecast(KN, gals, g, 'leaf2_pop', **kw)
            res['outer']['pop_' + tag][g['name']] = r
        log('forecast pop_%-9s pooled outer RMS %6.2f km/s (%.0f s)' % (tag, pooled(res['outer']['pop_' + tag]), time.time() - t0))
    return res


def pooled(d):
    r = np.concatenate(list(d.values()))
    return math.sqrt(float(np.mean(r ** 2)))


def bootstrap_gain(base, alt, n=10000, seed=520):
    """Paired bootstrap over galaxies of the gain 1 - SSE_alt/SSE_base in pooled squared outer error."""
    keys = sorted(base)
    b = np.array([np.sum(base[k] ** 2) for k in keys]); a = np.array([np.sum(alt[k] ** 2) for k in keys])
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(keys), size=(n, len(keys)))
    gain = 1.0 - a[idx].sum(1) / b[idx].sum(1)
    return 1.0 - a.sum() / b.sum(), np.percentile(gain, [2.5, 97.5]), int(np.sum(a < b))



def nu_leaf(x):
    """The leaf's point law read as an interpolation function: g = nu(g_N/a0) g_N, exactly, with a0 = 9 G M/ell^2."""
    return (1.0 + 1.0 / (3.0 * x)) / np.sqrt(1.0 + 1.0 / (9.0 * x))


def nu_rar(x):
    """The empirical radial acceleration relation of McGaugh, Lelli and Schombert (2016), as an interpolation function."""
    return 1.0 / (1.0 - np.exp(-np.sqrt(x)))


def algebraic_forecast(gals, nu, a=None):
    """Speeds from the catalogue's baryons through an interpolation function, radius by radius, with nothing fitted per galaxy:
    v^2 = R nu(g_bar/a) g_bar. With a = None the scale is a_T of the other calibrators (the target's own label left out); a is in
    (km/s)^2/kpc. Radii with g_bar <= 0 keep the catalogue speed. Returns the full chi^2 by galaxy, the outer residuals of the
    forecast set and the number of radii with g_bar <= 0."""
    full, outer, nneg = {}, {}, 0
    for g in gals:
        if a is None:
            aa = 10 ** float(np.mean([math.log10(c['Vf'] ** 4 / (G * c['Mb'])) for c in gals if c['calib'] and c['name'] != g['name']]))
        else:
            aa = a
        gb = g['Vcat2'] / g['R']
        pos = gb > 0
        nneg += int(np.sum(~pos))
        v = np.array(g['Vcat'], float)
        v[pos] = np.sqrt(g['R'][pos] * nu(gb[pos] / aa) * gb[pos])
        full[g['name']] = float(np.sum(((v - g['V']) / g['eV']) ** 2))
        if g['ntrain'] is not None:
            outer[g['name']] = v[g['ntrain']:] - g['V'][g['ntrain']:]
    return full, outer, nneg


def rar_points(gals):
    """Radii of galaxies with quality 1 or 2 and inclination >= 30 deg whose speed error is under 10%: baryonic and observed
    accelerations in m/s^2, and the number of galaxies that contribute."""
    gb, go, used = [], [], 0
    for g in gals:
        if g['Q'] == 3 or g['Inc'] < 30:
            continue
        ok = (g['V'] > 0) & (g['eV'] / g['V'] < 0.1) & (g['Vcat2'] > 0)
        used += int(ok.any())
        gb += list(g['Vcat2'][ok] / g['R'][ok] * KPC_TO_MS2); go += list(g['V'][ok] ** 2 / g['R'][ok] * KPC_TO_MS2)
    return np.array(gb), np.array(go), used


def acceleration_scale(K, KN, gals, RES, summ, data_dir, log):
    """What a_T is on the leaf: the point law as an interpolation function and as an apparent halo, the arena law in the fits,
    the plateau's ceiling for the two profiles, and the radial acceleration relation."""
    from scipy.optimize import minimize_scalar
    aT = summ['aT']
    t = np.geomspace(1e-3, 1e3, 2001)
    Up = (1 + 3 * t * t) / (t * np.sqrt(1 + t * t))
    log('point law as an interpolation function: max |t U_p(t)/nu(1/(9 t^2)) - 1| = %.1e (a0 = 9 G M/ell^2); '
        'nu - 1 - 5/(18x) at x = 1e4: %.1e; nu sqrt(x) at x = 1e-6: %.6f'
        % (np.max(np.abs(t * Up / nu_leaf(1 / (9 * t * t)) - 1)), nu_leaf(1e4) - 1 - 5 / 18e4, nu_leaf(1e-6) * 1e-3))
    tt = np.array([1e-4, 1.0, 1e4])
    rho = (5 + 3 * tt * tt) / (4 * math.pi * tt * (1 + tt * tt) ** 1.5)
    log('apparent halo of a point mass: M_d(ell)/M = %.6f (2 sqrt 2 - 1); density in M/ell^3: rho t -> %.4f (5/4pi) inside, '
        'rho t^2 -> %.4f (3/4pi) outside' % (4 / math.sqrt(2) - 1, rho[0] * tt[0], rho[2] * tt[2] ** 2))
    FULL = RES['params']['leaf2']
    rows = []
    for g in gals:
        p = FULL[g['name']]
        C = p['w'][0] * KN.C('tan', p['kappa'][0]) + p['w'][1] * KN.C('tan', p['kappa'][1])
        rows.append((math.log10(g['Mb']), math.log10(p['ell']), math.log10(C * C * G * g['Mb'] / p['ell'] ** 2 / aT), g['calib']))
    rows = np.array(rows, float); cal = rows[:, 3] > 0
    for lab, sel in (('all 175', np.ones(len(rows), bool)), ('123 calibrators', cal)):
        log('two-disk leaves, %s: log10(C^2 G M_b/ell^2 / a_T) median %+.3f, SD %.3f; slope of log ell on log M_b %.3f, of the surface '
            'gravity on log M_b %+.3f' % (lab, np.median(rows[sel, 2]), rows[sel, 2].std(ddof=1), np.polyfit(rows[sel, 0], rows[sel, 1], 1)[0],
                                          np.polyfit(rows[sel, 0], rows[sel, 2], 1)[0]))
    pmw, rmw = milky_way(KN, data_dir)
    Cmw = KN.C('sin', pmw['kappa'][0])
    log('Milky Way leaf: C = %.3f, C^2 G M/ell^2 = %.3f x 1.2e-10 m/s^2, %+.3f dex from a_T'
        % (Cmw, Cmw ** 2 * G * pmw['f'] * 6e10 / pmw['ell'] ** 2 * KPC_TO_MS2 / A0_UNIT, math.log10(Cmw ** 2 * G * pmw['f'] * 6e10 / pmw['ell'] ** 2 / aT)))
    G_SI, MSUN_PC2 = 6.6743e-11, 1.98841e30 / 3.0856775814913673e16 ** 2
    sig_dag = aT * KPC_TO_MS2 / (2 * math.pi * G_SI) / MSUN_PC2
    for prof in ('sin', 'tan'):
        CZ = np.array([KN.C(prof, k) ** 2 for k in K['kappa']]) * K['Z_' + prof]
        i = int(np.argmax(CZ))
        log('plateau ceiling, %s profile: max C^2 Z = %.4f at kappa %.3f, so a disk sits on v^4 = G M a_T only if Sigma_0 >= %.3f '
            'Sigma_dagger (Sigma_dagger = a_T/2 pi G = %.1f Msun/pc^2)' % (prof, CZ[i], K['kappa'][i], 1 / CZ[i], sig_dag))
    log('arena constant G M/ell^2 = a_T/9 = %.4e m/s^2, M/ell^2 = %.1f Msun/pc^2 (with 1.2e-10: %.1f); 9 c H0/a_T = %.2f'
        % (aT / 9 * KPC_TO_MS2, aT / 9 * KPC_TO_MS2 / G_SI / MSUN_PC2, A0_UNIT / 9 / G_SI / MSUN_PC2, 9 * 2 * math.pi * CH2PI / aT))
    gb, go, used = rar_points(gals)
    aTs = aT * KPC_TO_MS2
    log('radial acceleration relation: %d radii of %d galaxies' % (len(gb), used))
    for lab, pred in (('leaf point law, a0 = a_T', nu_leaf(gb / aTs) * gb), ('empirical, g+ = 1.2e-10', nu_rar(gb / A0_UNIT) * gb), ('Newton', gb)):
        r = np.log10(go) - np.log10(pred)
        log('  %-26s mean %+.3f dex, RMS %.3f dex' % (lab, r.mean(), math.sqrt(np.mean(r * r))))
    f = lambda la: np.mean((np.log10(go) - np.log10(nu_leaf(gb / 10 ** la) * gb)) ** 2)
    r = minimize_scalar(f, bounds=(-11, -9), method='bounded')
    log('  leaf point law with its best a0: %.3f x 1.2e-10 m/s^2, RMS %.3f dex' % (10 ** r.x / A0_UNIT, math.sqrt(r.fun)))
    return gb, go, used


# ---------------------------------------------------------------------------------- two further controls (asked for by a review)

def light_shape(zs, g, ell, sel=None):
    """Two tan disks on a leaf of radius ell whose image best matches the measured 3.6 micron surface brightness (ln, after a
    constant is removed): returns (kappas, weights, rms mismatch) or None where fewer than five radii have light."""
    sel = (g['SBd'] > 0) if sel is None else sel
    if sel.sum() < 5:
        return None
    t = g['R'][sel] / ell
    lnD = np.log(g['SBd'][sel])
    lc3 = -1.5 * np.log1p(t * t)
    Z = lambda k: math.exp(float(zs(math.log(k))))

    def r(x):
        k1, k2, w = math.exp(x[0]), math.exp(x[1]), x[2]
        d = lc3 + np.log(w * np.exp(-k1 * t) / Z(k1) + (1 - w) * np.exp(-k2 * t) / Z(k2) + 1e-300) - lnD
        return d - d.mean()
    lb, ub = [math.log(0.45), math.log(0.45), 0.0], [math.log(60.0), math.log(60.0), 1.0]
    best = None
    for s0 in ([math.log(ell / g['Rd']), math.log(ell / g['Rd']), 0.5], [math.log(0.5 * ell / g['Rd']), math.log(3 * ell / g['Rd']), 0.5]):
        s0 = np.clip(s0, np.array(lb) + 1e-9, np.array(ub) - 1e-9)
        q = least_squares(r, s0, bounds=(lb, ub), max_nfev=200)
        best = q if best is None or q.cost < best.cost else best
    return [math.exp(best.x[0]), math.exp(best.x[1])], [best.x[2], 1 - best.x[2]], math.sqrt(2 * best.cost / sel.sum())


def fit_light_leaf(KN, zs, g, idx, ngrid=24):
    """The control with the photometry fixed: all the baryonic mass in two tan disks shaped by the light on each trial leaf,
    and one free number, the radius ell, fitted to the speeds idx."""
    from scipy.optimize import minimize_scalar
    lo, hi = ell_bounds(g)
    if not lo < hi or (g['SBd'] > 0).sum() < 5:
        return None
    R, V, eV = g['R'][idx], g['V'][idx], g['eV'][idx]
    cache = {}

    def chi2(le):
        sh = light_shape(zs, g, math.exp(le))
        cache[le] = sh
        v = leaf_v(KN, 'U_tan', g, R, math.exp(le), sh[0], sh[1])
        return float(np.sum(((v - V) / eV) ** 2))
    grid = np.linspace(math.log(lo), math.log(hi), ngrid)
    c = [chi2(x) for x in grid]
    i = int(np.argmin(c))
    a, b = grid[max(i - 1, 0)], grid[min(i + 1, ngrid - 1)]
    m = minimize_scalar(chi2, bounds=(a, b), method='bounded', options=dict(xatol=1e-4))
    le = m.x if m.fun < c[i] else grid[i]
    sh = light_shape(zs, g, math.exp(le))
    return dict(ell=math.exp(le), kappa=sh[0], w=sh[1], light_rms=sh[2], chi2=min(m.fun, c[i]), key='U_tan', f=1.0, prof='tan')


def fit_flat_halo(KN, g, idx, kind):
    """The control with free baryons and a halo: two tan disks on their flat image (the Newtonian ring kernel), at the catalogued
    mass, with free scales and weight, plus an isothermal or NFW halo: five free numbers."""
    R, V, eV = g['R'][idx], g['V'][idx], g['eV'][idx]
    fh = v_iso if kind == 'iso' else v_nfw
    lo, hi = ell_bounds(g)
    if not lo < hi:
        return None
    d0 = fit_leaf(KN, g, idx, 'tan', 2, False, kern='UN')
    lb = [math.log(lo), math.log(0.45), math.log(0.45), 0.0, math.log(1e3), math.log(0.01)]
    ub = [math.log(hi), math.log(60.0), math.log(60.0), 1.0, math.log(1e12), math.log(500.0)]

    def model(x, Rr):
        ell, kaps, ws, _ = unpack(x[:4], 2, False)
        U = sum(w * KN.U('UN_tan', k, Rr / ell) for k, w in zip(kaps, ws))
        return np.sqrt(np.clip(G * g['Mb'] / ell * U + fh(Rr, math.exp(x[4]), math.exp(x[5])), 0, None))
    res = lambda x: (model(x, R) - V) / eV
    xd = [math.log(d0['ell']), math.log(d0['kappa'][0]), math.log(d0['kappa'][1]), d0['w'][0]]
    out = None
    for ha in np.linspace(math.log(1e5), math.log(1e10), 4):
        for hb in np.linspace(math.log(0.3), math.log(80.0), 3):
            s0 = np.clip(xd + [ha, hb], np.array(lb) + 1e-9, np.array(ub) - 1e-9)
            try:
                q = least_squares(res, s0, bounds=(lb, ub), method='trf', max_nfev=400, xtol=1e-10, ftol=1e-10)
            except Exception:
                continue
            out = q if out is None or q.cost < out.cost else out
    return dict(x=out.x, chi2=2 * out.cost, model=model)


def stage_more_controls(KN, K, gals, log):
    """Forecasts of the outer third by the two controls, on the 132 galaxies (the light control on those with light)."""
    zs = CubicSpline(np.log(K['kappa']), np.log(K['Z_tan']))
    out, t0, light = {'light_leaf': {}, 'flat2_iso': {}, 'flat2_nfw': {}}, time.time(), {}
    fc = [g for g in gals if g['ntrain'] is not None]
    for g in fc:
        ii, io = np.arange(g['ntrain']), np.arange(g['ntrain'], g['N'])
        p = fit_light_leaf(KN, zs, g, ii)
        if p is not None:
            out['light_leaf'][g['name']] = leaf_v(KN, 'U_tan', g, g['R'][io], p['ell'], p['kappa'], p['w']) - g['V'][io]
            light[g['name']] = p['light_rms']
    log('forecast light_leaf    pooled outer RMS %6.2f km/s on %d galaxies with light (%.0f s)' % (pooled(out['light_leaf']), len(out['light_leaf']), time.time() - t0))
    for kind in ('iso', 'nfw'):
        for g in fc:
            ii, io = np.arange(g['ntrain']), np.arange(g['ntrain'], g['N'])
            p = fit_flat_halo(KN, g, ii, kind)
            if p is not None:
                out['flat2_' + kind][g['name']] = p['model'](p['x'], g['R'][io]) - g['V'][io]
        log('forecast flat2_%s     pooled outer RMS %6.2f km/s (%.0f s)' % (kind, pooled(out['flat2_' + kind]), time.time() - t0))
    out['light_rms'] = light
    return out


# ------------------------------------------------------------------- the observed baryons with their gas (asked for by two reviews)

IKGRID = np.geomspace(0.01, 2.0e4, 241)
IMG_FAMILIES = (('iexp', 0), ('iring', 1))


def nodes_eq(c0):
    """nodes(c0) with panels graded geometrically toward the equator and toward the pole as well, where the image families put
    their mass when kappa is small or large."""
    hp = 0.5 * np.pi
    g = 0.05 * 2.0 ** -np.arange(0, 48)
    p = np.unique(np.clip(np.concatenate([breakpoints(c0), hp - g, g]), 0.0, hp))
    p = p[np.concatenate([[True], np.diff(p) > 1e-15 * (1.0 + p[1:])])]
    a, b = p[:-1], p[1:]
    x = (0.5 * (a + b))[:, None] + (0.5 * (b - a))[:, None] * XG[None, :]
    w = (0.5 * (b - a))[:, None] * WG[None, :]
    return x.ravel(), w.ravel()


def img_density(x, kappas, m):
    """Sphere density, per unit mass, whose image is t^m exp(-kappa t) with t = tan chi (the image Jacobian is sec^3 chi):
    m = 0 is the exponential disk of the image, m = 1 its ring. Normalized by int t^m e^(-kappa t) t dt = (m+1)!/kappa^(m+2)."""
    t = np.tan(x)
    with np.errstate(over='ignore', under='ignore', invalid='ignore'):
        E = np.exp(-np.outer(kappas, t)) * (t ** m / np.cos(x) ** 3)[None, :]
    E[~np.isfinite(E)] = 0.0
    return E * (kappas ** (m + 2) / math.factorial(m + 1))[:, None]


def psi_img(c0, kappas, flat):
    """Potentials per unit mass of both image families at chi = c0, on the leaf (ring kernel of F3) or, with flat, in the image
    plane (flat ring kernel at t0 = tan c0)."""
    x, w = nodes_eq(c0)
    if flat:
        keep = x < 0.5 * np.pi - 1e-12
        x, w = x[keep], w[keep]
        g = w * np.sin(x) * ring_flat(math.tan(c0), np.tan(x))
    else:
        g = w * np.sin(x) * ring_leaf(c0, x) / (2.0 * np.pi)
    return {fam: img_density(x, kappas, m) @ g for fam, m in IMG_FAMILIES}


def stage_kernel_img(cache, log):
    """Leaf (U) and flat-image (UN) responses of the image families on IKGRID x TGRID, by the same fourth-order differences."""
    path = os.path.join(cache, 'r520_kernel_img.npz')
    if os.path.exists(path):
        log('image-family kernel: loaded %s' % os.path.basename(path))
        return dict(np.load(path))
    t0 = time.time()
    out = dict(kappa=IKGRID, t=TGRID)
    for fam, _ in IMG_FAMILIES:
        out['U_' + fam] = np.zeros((len(IKGRID), len(TGRID))); out['UN_' + fam] = np.zeros((len(IKGRID), len(TGRID)))
    for j, t in enumerate(TGRID):
        c0 = math.atan(t)
        h = 1e-3 * min(c0, 0.5 * np.pi - c0, 0.05)
        f = [psi_img(c0 + q * h, IKGRID, False) for q in (-2, -1, 1, 2)]
        for fam, _ in IMG_FAMILIES:
            out['U_' + fam][:, j] = -t * (f[0][fam] - 8 * f[1][fam] + 8 * f[2][fam] - f[3][fam]) / (12 * h)
        hh = 1e-3
        f = [psi_img(math.atan(t * math.exp(q * hh)), IKGRID, True) for q in (-2, -1, 1, 2)]
        for fam, _ in IMG_FAMILIES:
            out['UN_' + fam][:, j] = -(f[0][fam] - 8 * f[1][fam] + 8 * f[2][fam] - f[3][fam]) / (12 * hh)
    np.savez(path, **out)
    log('image-family kernel: built in %.0f s' % (time.time() - t0))
    return out


class KernelImg(Kernel):
    """Splines of the image-family responses over (ln kappa, ln t)."""

    def __init__(self, KI):
        self.lk, self.lt = np.log(KI['kappa']), np.log(KI['t'])
        self.s, self.logs = {}, {}
        for key in [k for k in KI if k.startswith('U')]:
            U = KI[key]
            if not np.all(np.isfinite(U)):
                raise ValueError('nonfinite response in %s' % key)
            self.logs[key] = bool(np.all(U > 0))
            self.s[key] = RectBivariateSpline(self.lk, self.lt, np.log(U) if self.logs[key] else U, kx=3, ky=3)


def baryon_components(g):
    """SPARC's Newtonian curves V|V| ((km/s)^2) of the stellar disk at M/L 0.5, the bulge at 0.7 and the gas (1.33 HI), each with
    the catalogued mass it contributes to M_b."""
    L = g['L36'] * 1e9
    return [('disk', 0.5 * g['Vdisk'] * np.abs(g['Vdisk']), 0.5 * (L - g['Lb'])),
            ('bulge', 0.7 * g['Vbul'] * np.abs(g['Vbul']), 0.7 * g['Lb']),
            ('gas', g['Vgas'] * np.abs(g['Vgas']), 1.33 * g['MHI'] * 1e9)]


def baryon_basis(g):
    """Exponential disks and rings of the image plane with scale lengths 0.05 to 12 disk scale lengths."""
    hs = g['Rd'] * np.geomspace(0.05, 12.0, 20)
    return [(fam, float(h)) for fam, _ in IMG_FAMILIES for h in hs]


def basis_curves(KI, g, basis, ell=None):
    """v^2 per unit mass ((km/s)^2/Msun) of each basis profile at the measured radii: Newtonian (ell None; the profiles live in the
    image, so any reference leaf gives the same curve) or on the leaf of radius ell."""
    R = g['R']
    rows = []
    for fam, h in basis:
        if ell is None:
            lr = max(h, R.max() / 150.0)
            rows.append(G / lr * KI.U('UN_' + fam, lr / h, R / lr))
        else:
            rows.append(G / ell * KI.U('U_' + fam, ell / h, R / ell))
    return np.array(rows)


def decompose_baryons(KI, g, basis, lam=1.0):
    """Each baryonic component as non-negative masses on the basis whose Newtonian curves reproduce SPARC's curve of it at the
    measured radii, with a soft constraint (weight lam) that they add up to its catalogued mass."""
    A = basis_curves(KI, g, basis)
    n = math.sqrt(g['N'])
    out = {}
    for name, y, M in baryon_components(g):
        if M <= 0 or not np.any(y > 0):
            continue
        s = float(np.max(np.abs(y)))
        w, _ = nnls(np.vstack([A.T / s, lam * n * np.ones((1, len(basis))) / M]), np.concatenate([y / s, [lam * n]]), maxiter=20000)
        out[name] = dict(w=w, newt=w @ A, M=float(w.sum()), Mcat=M, y=y)
    return out


def fit_baryon_leaf(KI, g, D, basis, idx, free_star=False, ngrid=28):
    """The leaf with its mass held to the observed baryons D (decompose_baryons): the radius ell fitted to the speeds idx, and with
    free_star also a common stellar mass-to-light factor between 0.3 and 3."""
    from scipy.optimize import minimize_scalar
    lo, hi = ell_bounds(g)
    if not lo < hi:
        return None
    V, eV = g['V'][idx], g['eV'][idx]
    zero = np.zeros_like(g['R'])
    memo = {}

    def curves(le):
        if le not in memo:
            L = basis_curves(KI, g, basis, math.exp(le))
            memo[le] = (D['gas']['w'] @ L if 'gas' in D else zero, sum((D[k]['w'] @ L for k in ('disk', 'bulge') if k in D), zero))
        return memo[le]

    def chi2_f(le, lf):
        gas, star = curves(le)
        v = np.sqrt(np.clip(gas + math.exp(lf) * star, 0.0, None))[idx]
        return float(np.sum(((v - V) / eV) ** 2))

    def best_f(le):
        return minimize_scalar(lambda q: chi2_f(le, q), bounds=(math.log(0.3), math.log(3.0)), method='bounded', options=dict(xatol=1e-4))

    chi2 = (lambda le: best_f(le).fun) if free_star else (lambda le: chi2_f(le, 0.0))
    grid = np.linspace(math.log(lo), math.log(hi), ngrid)
    c = [chi2(x) for x in grid]
    i = int(np.argmin(c))
    m = minimize_scalar(chi2, bounds=(grid[max(i - 1, 0)], grid[min(i + 1, ngrid - 1)]), method='bounded', options=dict(xatol=1e-4))
    le = m.x if m.fun < c[i] else grid[i]
    lf = best_f(le).x if free_star else 0.0
    gas, star = curves(le)
    return dict(ell=math.exp(le), fstar=math.exp(lf), v=np.sqrt(np.clip(gas + math.exp(lf) * star, 0.0, None)), chi2=chi2_f(le, lf))


def stage_baryon_controls(KI, gals, log):
    """Forecasts of the outer third with the mass held to the observed baryons, gas included: ell alone (one number) and ell with
    the stellar factor (two numbers), on the 132 galaxies; with the quality of the decomposition."""
    out, info, t0 = {'baryon_leaf': {}, 'baryon_leaf_f': {}, 'star_leaf': {}}, {}, time.time()
    fc = [g for g in gals if g['ntrain'] is not None]
    for g in fc:
        basis = baryon_basis(g)
        D = decompose_baryons(KI, g, basis)
        newt = sum(c['newt'] for c in D.values())
        io = np.arange(g['ntrain'], g['N'])
        info[g['name']] = dict(rel_rms=float(np.sqrt(np.mean((newt - g['Vcat2']) ** 2)) / np.max(np.abs(g['Vcat2']))),
                               mass_ratio=sum(c['M'] for c in D.values()) / g['Mb'],
                               gas_frac=(D['gas']['Mcat'] / g['Mb']) if 'gas' in D else 0.0,
                               newt_outer=np.sqrt(np.clip(newt, 0, None))[io] - g['V'][io])
        Ms = sum(D[k]['M'] for k in ('disk', 'bulge') if k in D)
        Dstar = {k: dict(D[k], w=D[k]['w'] * g['Mb'] / Ms) for k in ('disk', 'bulge') if k in D} if Ms > 0 else None
        for kind, free, DD in (('baryon_leaf', False, D), ('baryon_leaf_f', True, D), ('star_leaf', False, Dstar)):
            if DD is None:
                continue
            p = fit_baryon_leaf(KI, g, DD, basis, np.arange(g['ntrain']), free_star=free)
            if p is None:
                continue
            out[kind][g['name']] = p['v'][io] - g['V'][io]
            info[g['name']][kind] = dict(ell=p['ell'], fstar=p['fstar'], chi2=p['chi2'])
    for kind in ('baryon_leaf', 'baryon_leaf_f', 'star_leaf'):
        log('forecast %-14s pooled outer RMS %6.2f km/s on %d galaxies' % (kind, pooled(out[kind]), len(out[kind])))
    log('observed-baryon controls: %.0f s' % (time.time() - t0))
    out['info'] = info
    return out


def baryon_profiles(KI, K, gals, full_params):
    """Median RMS mismatch in ln surface density within four scale lengths (a constant removed, as in light_profiles) between the
    image of the kinematic two-disk fit and (a) the 3.6 micron light, (b) the observed baryons, stars and gas; and (c) between the
    light and the observed baryons."""
    zs = CubicSpline(np.log(K['kappa']), np.log(K['Z_tan']))
    Ztan = lambda k: math.exp(float(zs(math.log(k))))

    def mis(a, b):
        d = a - b
        d = d - d.mean()
        return math.sqrt(float(np.mean(d * d)))
    out = []
    for g in gals:
        sel = (g['SBd'] > 0) & (g['R'] <= 4 * g['Rd'])
        if sel.sum() < 5 or g['name'] not in full_params:
            continue
        p = full_params[g['name']]
        R = g['R'][sel]
        tt = R / p['ell']
        prof = lambda k: np.exp(-k * tt) * (1 + tt * tt) ** -1.5 / Ztan(k)
        kin = np.log(p['w'][0] * prof(p['kappa'][0]) + p['w'][1] * prof(p['kappa'][1]))
        basis = baryon_basis(g)
        D = decompose_baryons(KI, g, basis)
        P = np.array([np.exp(-R / h) / (2 * np.pi * h * h) if fam == 'iexp' else (R / h) * np.exp(-R / h) / (4 * np.pi * h * h)
                      for fam, h in basis])
        sb = sum(c['w'] @ P for c in D.values())
        if np.any(sb <= 0):
            continue
        lnD = np.log(g['SBd'][sel])
        kin0 = np.log(p['w'][0] * np.exp(-p['kappa'][0] * tt) / Ztan(p['kappa'][0]) + p['w'][1] * np.exp(-p['kappa'][1] * tt) / Ztan(p['kappa'][1]))
        out.append((mis(kin, lnD), mis(kin, np.log(sb)), mis(lnD, np.log(sb)), mis(kin0, lnD), mis(kin0, np.log(sb))))
    return np.array(out)


# ------------------------------------------------------------------ the kernel of weight zero, F0, on disks (the family scan of r520_static_universe.py)

def stage_kernel_F0(cache, K, log):
    """The leaf responses and plateaus of the tan and sin disks with the kernel F0 in place of F3, on the same grids; the flat
    responses are the same and are copied."""
    path = os.path.join(cache, 'r520_kernel_F0.npz')
    if os.path.exists(path):
        log('F0 kernel: loaded %s' % os.path.basename(path))
        return dict(np.load(path))
    out = dict(kappa=KGRID, t=TGRID)
    t0 = time.time()
    for prof in ('sin', 'tan'):
        Z = Zfun(KGRID, prof)
        out['Z_' + prof] = Z
        out['U_' + prof] = np.array([U_leaf(t, KGRID, prof, Z, ring_leaf_F0) for t in TGRID]).T
        out['UN_' + prof] = K['UN_' + prof]
        out['C_' + prof] = plateau(KGRID, prof, Z, ring_leaf_F0)
    np.savez(path, **out)
    log('F0 kernel: built in %.0f s' % (time.time() - t0))
    return out


def stage_F0(KN0, gals, log):
    """The main prescription, two tan disks, with the kernel F0: the forecast of the outer third on the 132 galaxies and the full
    fit to all radii of the 175."""
    t0 = time.time()
    out = {'outer': {}, 'chi2': {}, 'params': {}}
    for g in gals:
        if g['ntrain'] is not None:
            p, r = forecast(KN0, gals, g, 'leaf2')
            out['outer'][g['name']] = r
        p = fit_leaf(KN0, g, np.arange(g['N']), 'tan', 2, False)
        if p is not None:
            out['chi2'][g['name']] = p['chi2']
            out['params'][g['name']] = p
    log('F0 disks: forecast pooled outer RMS %.2f km/s on %d galaxies; full chi2 %.1f on %d (%.0f s)'
        % (pooled(out['outer']), len(out['outer']), sum(out['chi2'].values()), len(out['chi2']), time.time() - t0))
    return out


# ------------------------------------------------------------------ readouts of the density and the kernel of weight zero with the observed baryons

READOUTS = {'F3_j3': ('F3', 3), 'F0_j3': ('F0', 3), 'F3_j0': ('F3', 0), 'F0_j0': ('F0', 0),
            'F3_j2': ('F3', 2), 'F3_j1': ('F3', 1), 'F3_jm1': ('F3', -1), 'F3_jm2': ('F3', -2), 'F3_jm3': ('F3', -3),
            'F0_j2': ('F0', 2), 'F0_j1': ('F0', 1), 'F0_jm1': ('F0', -1), 'F0_jm2': ('F0', -2), 'F0_jm3': ('F0', -3)}


def img_raw(x, kappas, m, jac):
    """Unnormalized sphere density t^m exp(-kappa t) sec^jac chi on the nodes x: jac = 3 puts on the sphere the mass that the image
    shows (the image density is t^m e^(-kappa t)); jac = 0 reads the image's surface density as the sphere's own, as a surface
    brightness is read, so that an image ring of radius R = ell tan chi weighs cos^3 chi times its image mass."""
    t = np.tan(x)
    with np.errstate(over='ignore', under='ignore', invalid='ignore'):
        E = np.exp(-np.outer(kappas, t)) * (t ** m / np.cos(x) ** jac)[None, :]
    E[~np.isfinite(E)] = 0.0
    return E


def img_Z(kappas, m, jac):
    """int_0^(pi/2) t^m e^(-kappa t) sec^jac chi sin chi dchi, on panels graded toward both ends."""
    x, w = nodes_eq(0.25 * np.pi)
    return img_raw(x, kappas, m, jac) @ (w * np.sin(x))


def stage_kernel_readout(cache, name, log):
    """Leaf responses, per unit sphere mass, of the image exponential (m = 0) and ring (m = 1) under a readout of the density
    (jac 3 or 0) with the kernel F3 or F0, on IKGRID x TGRID; with the normalizations Z."""
    ring_name, jac = READOUTS[name]
    path = os.path.join(cache, 'r520_kernel_readout_%s.npz' % name)
    if os.path.exists(path):
        log('readout kernel %s: loaded %s' % (name, os.path.basename(path)))
        return dict(np.load(path))
    ring = ring_leaf if ring_name == 'F3' else ring_leaf_F0
    t0 = time.time()
    Z = {fam: img_Z(IKGRID, m, jac) for fam, m in IMG_FAMILIES}
    out = dict(kappa=IKGRID, t=TGRID)
    for fam, _ in IMG_FAMILIES:
        out['U_' + fam] = np.zeros((len(IKGRID), len(TGRID)))
        out['Z_' + fam] = Z[fam]
    for j, t in enumerate(TGRID):
        c0 = math.atan(t)
        h = 1e-3 * min(c0, 0.5 * np.pi - c0, 0.05)
        f = []
        for q in (-2, -1, 1, 2):
            x, w = nodes_eq(c0 + q * h)
            g = w * np.sin(x) * ring(c0 + q * h, x) / (2.0 * np.pi)
            f.append({fam: (img_raw(x, IKGRID, m, jac) @ g) / Z[fam] for fam, m in IMG_FAMILIES})
        for fam, _ in IMG_FAMILIES:
            out['U_' + fam][:, j] = -t * (f[0][fam] - 8 * f[1][fam] + 8 * f[2][fam] - f[3][fam]) / (12 * h)
    np.savez(path, **out)
    log('readout kernel %s: built in %.0f s' % (name, time.time() - t0))
    return out


class KernelReadout(KernelImg):
    """KernelImg with the normalizations of the readout, to turn image masses into sphere masses."""

    def __init__(self, KR):
        KernelImg.__init__(self, {k: v for k, v in KR.items() if not k.startswith('Z_')})
        self.jac = None
        self.z = {k[2:]: CubicSpline(np.log(KR['kappa']), np.log(KR[k])) for k in KR if k.startswith('Z_')}

    def sphere_fraction(self, fam, kappa, jac):
        """Sphere mass per unit image mass of an image profile of scale kappa = ell/h under the readout jac."""
        if jac == 3:
            return 1.0
        m = dict(IMG_FAMILIES)[fam]
        return math.exp(float(self.z[fam](math.log(kappa)))) * kappa ** (m + 2) / math.factorial(m + 1)


def readout_curves(KR, jac, g, D, basis, ell, renorm, target='M'):
    """Leaf v^2 of the gas and of the stars at every radius, with the observed components D (decompose_baryons) read onto the
    leaf of radius ell by the readout jac; with renorm the sphere masses are scaled back to the catalogued ones."""
    R = g['R']
    rows = np.array([G / ell * KR.U('U_' + fam, ell / h, R / ell) for fam, h in basis])
    frac = np.array([KR.sphere_fraction(fam, ell / h, jac) for fam, h in basis])
    out = {}
    for k, c in D.items():
        ws = c['w'] * frac
        if renorm and ws.sum() > 0:
            ws = ws * c[target] / ws.sum()
        out[k] = (ws @ rows, float(ws.sum()))
    zero = np.zeros_like(R)
    gas = out['gas'][0] if 'gas' in out else zero
    star = sum((out[k][0] for k in ('disk', 'bulge') if k in out), zero)
    return gas, star, sum(v[1] for v in out.values())


def fit_readout_leaf(KR, jac, g, D, basis, idx, renorm, ngrid=28, target='M'):
    """The leaf with the observed baryons under a readout of the density: the radius ell fitted to the speeds idx."""
    from scipy.optimize import minimize_scalar
    lo, hi = ell_bounds(g)
    if not lo < hi:
        return None
    V, eV = g['V'][idx], g['eV'][idx]
    memo = {}

    def curves(le):
        if le not in memo:
            memo[le] = readout_curves(KR, jac, g, D, basis, math.exp(le), renorm, target)
        return memo[le]

    def chi2(le):
        gas, star, _ = curves(le)
        v = np.sqrt(np.clip(gas + star, 0.0, None))[idx]
        return float(np.sum(((v - V) / eV) ** 2))
    grid = np.linspace(math.log(lo), math.log(hi), ngrid)
    c = [chi2(x) for x in grid]
    i = int(np.argmin(c))
    m = minimize_scalar(chi2, bounds=(grid[max(i - 1, 0)], grid[min(i + 1, ngrid - 1)]), method='bounded', options=dict(xatol=1e-4))
    le = m.x if m.fun < c[i] else grid[i]
    gas, star, Ms = curves(le)
    return dict(ell=math.exp(le), v=np.sqrt(np.clip(gas + star, 0.0, None)), chi2=chi2(le), Msphere=Ms)


def stage_readout_controls(KIdec, KRs, gals, log):
    """Forecasts of the outer third with the observed baryons under each readout of the density and each kernel, the radius
    alone fitted: with the true sphere mass (jac 0 lowers it) and, for jac 0, with the mass scaled back to the catalogue."""
    out, info, t0 = {}, {}, time.time()
    fc = [g for g in gals if g['ntrain'] is not None]
    variants = [(name, KRs[name], READOUTS[name][1], rn) for name in KRs for rn in ((False,) if READOUTS[name][1] == 3 else (False, True))]
    for name, KR, jac, rn in variants:
        key = 'ro_%s%s' % (name, '_norm' if rn else '')
        out[key], info[key] = {}, {}
        for g in fc:
            basis = baryon_basis(g)
            D = decompose_baryons(KIdec, g, basis)
            io = np.arange(g['ntrain'], g['N'])
            p = fit_readout_leaf(KR, jac, g, D, basis, np.arange(g['ntrain']), rn)
            if p is None:
                continue
            out[key][g['name']] = p['v'][io] - g['V'][io]
            info[key][g['name']] = dict(ell=p['ell'], chi2=p['chi2'], mass_ratio=p['Msphere'] / g['Mb'])
        log('forecast %-16s pooled outer RMS %6.2f km/s on %d galaxies (%.0f s)' % (key, pooled(out[key]), len(out[key]), time.time() - t0))
    out['info'] = info
    return out


def stage_halo_prior(gals, log):
    """The control for the prior: the same population prior (fourth power, the target's own label left out, width s_T/4) given to
    the two halo fits, on the halo's flat speed."""
    out, t0 = {}, time.time()
    fc = [g for g in gals if g['ntrain'] is not None]
    for kind in ('iso_pop', 'nfw_pop'):
        out[kind] = {}
        for g in fc:
            p, r = forecast(None, gals, g, kind, exponent=4.0)
            out[kind][g['name']] = r
        log('forecast %-12s pooled outer RMS %6.2f km/s (%.0f s)' % (kind, pooled(out[kind]), time.time() - t0))
    return out

# ============================================================================================================== report, diagnostics, tables

NOTES_J = dict(cat=(1960467, 78.40), flat2_refit=(1507071, 77.13), iso=(14608, 26.90), nfw=(20326, 28.26), leaf1_tan=(43733, 22.87),
               leaf1_sin=(48620, 20.61), leaf2_sin=(25640, 19.34), leaf2=(8172, 13.99), leaf2_hle=(8583, 13.21), leaf2_free=(5968, 20.42))


# ------------------------------------------------------------------ the weight of the density, scanned

def stage_readout_weights(KIdec, gals, cache, log):
    """The projective weight of the density scanned: the observed stars and gas read onto the leaf with the factor sec^j chi, j = 3
    (a measure, mass per image ring), 2, 1, 0 (a function, point to point), -1, -2 and -3, each component normalized to its reconstructed
    mass (keys rw_F*_j*), with F0 and F3 and the radius alone fitted; and the reading point to point normalized to the exact
    catalogued mass of each component (keys rw_F*_j0_cat)."""
    import pickle
    path = os.path.join(cache, 'r520_readout_weights.pkl')
    if os.path.exists(path):
        log('readout weights: loaded %s' % os.path.basename(path))
        return pickle.load(open(path, 'rb'))
    t0 = time.time()
    fc = [g for g in gals if g['ntrain'] is not None]
    pre = {}
    for g in fc:
        basis = baryon_basis(g)
        pre[g['name']] = (basis, decompose_baryons(KIdec, g, basis))
    out, info, KRs = {}, {}, {}
    variants = [(n, 'M') for n in ('F0_j2', 'F0_j1', 'F0_jm1', 'F0_jm2', 'F0_jm3', 'F3_j2', 'F3_j1', 'F3_jm1', 'F3_jm2', 'F3_jm3')] + \
        [('F0_j0', 'Mcat'), ('F3_j0', 'Mcat')]
    for name, tgt in variants:
        if name not in KRs:
            KRs[name] = KernelReadout(stage_kernel_readout(cache, name, log))
        KR, jac = KRs[name], READOUTS[name][1]
        key = 'rw_%s%s' % (name, '_cat' if tgt == 'Mcat' else '')
        out[key], info[key] = {}, {}
        for g in fc:
            basis, D = pre[g['name']]
            io = np.arange(g['ntrain'], g['N'])
            p = fit_readout_leaf(KR, jac, g, D, basis, np.arange(g['ntrain']), True, target=tgt)
            if p is None:
                continue
            out[key][g['name']] = p['v'][io] - g['V'][io]
            lo, hi = ell_bounds(g)
            info[key][g['name']] = dict(ell=p['ell'], at_lo=p['ell'] <= lo * 1.001, at_hi=p['ell'] >= hi * 0.999)
        log('forecast %-16s pooled outer RMS %6.2f km/s on %d galaxies (%.0f s)' % (key, pooled(out[key]), len(out[key]), time.time() - t0))
    out['info'] = info
    pickle.dump(out, open(path, 'wb'))
    return out


def gas_concentration(KIdec, gals, ells):
    """How much the reading point to point concentrates the gas: for each galaxy, at the radius ells[name] fitted with that reading,
    the reconstructed gas profile of the image weighed by cos^3 chi = (1 + R^2/ell^2)^(-3/2) against the same profile unweighed.
    Returns per galaxy the ratio of the two half-mass radii (in the image coordinate) and the fraction of the weighed mass inside
    the unweighed half-mass radius."""
    out = {}
    for g in gals:
        if g['name'] not in ells:
            continue
        basis = baryon_basis(g)
        D = decompose_baryons(KIdec, g, basis)
        if 'gas' not in D or D['gas']['w'].sum() <= 0:
            continue
        hs = np.array([h for _, h in basis])
        R = np.geomspace(1e-3 * hs.min(), 60 * hs.max(), 6000)
        prof = np.zeros_like(R)
        for (fam, h), w in zip(basis, D['gas']['w']):
            if w > 0:
                prof += w * (np.exp(-R / h) / (2 * np.pi * h * h) if fam == 'iexp' else (R / h) * np.exp(-R / h) / (4 * np.pi * h * h))
        dm = 2 * np.pi * R * prof
        wgt = (1 + (R / ells[g['name']]) ** 2) ** -1.5
        cum0 = np.concatenate([[0], np.cumsum(0.5 * (dm[1:] + dm[:-1]) * np.diff(R))]); cum0 /= cum0[-1]
        dw = dm * wgt
        cum1 = np.concatenate([[0], np.cumsum(0.5 * (dw[1:] + dw[:-1]) * np.diff(R))]); cum1 /= cum1[-1]
        r0, r1 = np.interp(0.5, cum0, R), np.interp(0.5, cum1, R)
        out[g['name']] = (r1 / r0, float(np.interp(r0, R, cum1)))
    return out


PLATEAU_SHAPES = {
    'leaf D0': lambda t, C: 2 / math.pi * (1 - np.arctan(t) / t) + t * (1 - 2 / math.pi * np.arctan(t)),
    'rational (t + C t^2)/(1 + 2t/C + t^2)': lambda t, C: (t + C * t * t) / (1 + 2 * t / C + t * t),
    'arctangent (2C/pi) arctan(pi x/2)': lambda t, C: 2 * C / math.pi * np.arctan(math.pi * t / (2 * C)),
    'hyperbola C x/(1 + x)': lambda t, C: C * (t / C) / (1 + t / C),
    'algebraic C x/sqrt(1 + x^2)': lambda t, C: C * (t / C) / np.sqrt(1 + (t / C) ** 2),
    'exponential C (1 - e^-x)': lambda t, C: -C * np.expm1(-t / C),
    'tanh C tanh x': lambda t, C: C * np.tanh(t / C),
}


def plateau_control(gals):
    """The shared centre at weight zero with the leaf's D0 replaced by other shapes with the same slope one at the centre and the
    same plateau C = 4/pi (x = t/C), with and without the core of the disk scale length, nothing fitted or one speed factor as in
    shared_centre_forecasts. Keys pc|<shape>|<plain or core> and the same with |s."""
    a0 = A0_UNIT / KPC_TO_MS2
    C = 4 / math.pi
    calib = [c for c in gals if c['calib']]
    out = {}
    for g in gals:
        if g['ntrain'] is None:
            continue
        z = np.array([math.log10(c['Vf'] ** 4 / (G * c['Mb']) / a0) for c in calib if c['name'] != g['name']])
        A, ss = a0 * 10 ** z.mean(), math.log(10) * z.std(ddof=1) / 4
        R, V, e, b, j, m = g['R'], g['V'], g['eV'], g['Vcat2'], g['ntrain'], G * g['Mb']
        l0 = C * math.sqrt(m / A)
        w = e[:j] ** -2.0
        for cen, H in (('plain', 0.0), ('core', g['Rd'])):
            S = np.hypot(R, H)
            for name, f in PLATEAU_SHAPES.items():
                u = np.sqrt(np.maximum(b + m / l0 * (R / S) ** 2 * f(S / l0, C), 0.0))
                sk = (np.sum(w * V[:j] * u[:j]) + ss ** -2) / (np.sum(w * u[:j] ** 2) + ss ** -2)
                out.setdefault('pc|%s|%s' % (name, cen), {})[g['name']] = u[j:] - V[j:]
                out.setdefault('pc|%s|%s|s' % (name, cen), {})[g['name']] = sk * u[j:] - V[j:]
    return out


# ------------------------------------------------------------------ the shared centre (the collective rule of ChatGPT's edition 0.15), recomputed

def D_reg(t, w):
    """The regular part U - 1/t of the point response of the kernel F0 (w = 0) or F3 (w = 1), at t = R/ell."""
    if w == 0:
        return 2 / math.pi * (1 - np.arctan(t) / t) + t * (1 - 2 / math.pi * np.arctan(t))
    return (1 + 3 * t * t) / (t * np.sqrt(1 + t * t)) - 1 / t


def shared_centre_forecasts(gals):
    """Forecasts of the outer third with nothing fitted per galaxy, and with one speed factor per galaxy fitted to the inner speeds
    under a Gaussian prior about one of width ln(10)/4 times the scatter of the other calibrators' offsets: the catalogue's
    Newtonian baryons b = sum Y v|v| plus the regular part of the leaf's point response to the whole baryonic mass at the centre,
    V^2 = b + (G M_b/ell) D_w(R/ell) with ell = C_w sqrt(G M_b/A), C_0 = 4/pi, C_1 = 3 and A the a_T of the other calibrators;
    with a finite centre, V^2 = b + (G M_b/ell) (R/S)^2 D_0(S/ell), S = sqrt(R^2 + h^2), h the disk scale length or the effective
    radius; and the empirical relation at 1.2e-10 m/s^2 with the same speed factor. Keys sc1, sc0, sc0_hd, sc0_Re, sc_emp, and
    the same with _s for the speed factor."""
    a0 = A0_UNIT / KPC_TO_MS2
    calib = [c for c in gals if c['calib']]
    keys = ('sc1', 'sc0', 'sc0_hd', 'sc0_Re', 'sc_emp')
    out = {k: {} for k in keys + tuple(k + '_s' for k in keys)}
    for g in gals:
        if g['ntrain'] is None:
            continue
        z = np.array([math.log10(c['Vf'] ** 4 / (G * c['Mb']) / a0) for c in calib if c['name'] != g['name']])
        A, ss = a0 * 10 ** z.mean(), math.log(10) * z.std(ddof=1) / 4
        R, V, e, b, j, m = g['R'], g['V'], g['eV'], g['Vcat2'], g['ntrain'], G * g['Mb']
        l1, l0 = 3 * math.sqrt(m / A), 4 / math.pi * math.sqrt(m / A)
        u = {'sc1': b + m / l1 * D_reg(R / l1, 1), 'sc0': b + m / l0 * D_reg(R / l0, 0)}
        for k, H in (('sc0_hd', g['Rd']), ('sc0_Re', g['Reff'])):
            S = np.hypot(R, H)
            u[k] = b + m / l0 * (R / S) ** 2 * D_reg(S / l0, 0)
        u = {k: np.sqrt(np.maximum(x, 0.0)) for k, x in u.items()}
        u['sc_emp'] = np.sqrt(np.maximum(b, 0.0) / (-np.expm1(-np.sqrt(np.maximum(b, 1e-25) / R / a0))))
        w = e[:j] ** -2.0
        for k in keys:
            sk = (np.sum(w * V[:j] * u[k][:j]) + ss ** -2) / (np.sum(w * u[k][:j] ** 2) + ss ** -2)
            out[k][g['name']] = u[k][j:] - V[j:]
            out[k + '_s'][g['name']] = sk * u[k][j:] - V[j:]
    return out


def arena_readout_forecasts(KIdec, KRs, gals):
    """The leaf with the observed baryons and nothing fitted per galaxy: ell = C sqrt(G M_b/A) with the plateau C of a point (3 for F3,
    4/pi for F0) and A the a_T of the other calibrators, under the readouts of the density (keys ar_*)."""
    calib = [c for c in gals if c['calib']]
    out = {}
    for name, jac, rn, C in (('F3_j3', 3, False, 3.0), ('F3_j0', 0, True, 3.0), ('F0_j0', 0, True, 4 / math.pi)):
        key = 'ar_%s%s' % (name, '_norm' if rn else '')
        out[key] = {}
        for g in gals:
            if g['ntrain'] is None:
                continue
            A = 10 ** float(np.mean([math.log10(c['Vf'] ** 4 / (G * c['Mb'])) for c in calib if c['name'] != g['name']]))
            basis = baryon_basis(g)
            D = decompose_baryons(KIdec, g, basis)
            gas, star, _ = readout_curves(KRs[name], jac, g, D, basis, C * math.sqrt(G * g['Mb'] / A), rn)
            out[key][g['name']] = np.sqrt(np.clip(gas + star, 0.0, None))[g['ntrain']:] - g['V'][g['ntrain']:]
    return out


def report(gals, RES, summ, log):
    pool = {k: pooled(v) for k, v in RES['outer'].items()}
    tot = {k: sum(v.values()) for k, v in RES['full'].items()}
    log('\nprescription      chi2 (175 galaxies)   Part J   outer RMS km/s (132)   Part J')
    for k in ('cat', 'flat2_refit', 'iso', 'nfw', 'leaf1_tan', 'leaf1_sin', 'leaf2_sin', 'leaf2_free', 'leaf2', 'leaf2_hle'):
        log('%-14s %16.1f %12d %14.2f %16.2f' % (k, tot[k], NOTES_J[k][0], pool[k], NOTES_J[k][1]))
    log('flat kernel with the best leaf disks, unchanged: chi2 %.1f (Part J 1,562,595)' % tot['flat2_matched'])
    lose = sum(np.sum(RES['outer']['flat2_refit'][n] ** 2) > np.sum(RES['outer']['leaf2'][n] ** 2) for n in RES['outer']['leaf2'])
    log('refitted flat image loses the outer comparison to the leaf in %d of %d galaxies' % (lose, len(RES['outer']['leaf2'])))
    log('\npopulation prior on the outer speed (pooled outer RMS, km/s):')
    for k in sorted(x for x in pool if x.startswith('pop_')):
        log('  %-16s %6.2f' % (k, pool[k]))
    g4, ci4, nb4 = bootstrap_gain(RES['outer']['leaf2'], RES['outer']['pop_n4'])
    log('fourth-power prior: gain in pooled squared outer error %.1f%%, 95%% interval %.1f%% to %.1f%%, better in %d of %d galaxies'
        % (100 * g4, 100 * ci4[0], 100 * ci4[1], nb4, len(RES['outer']['leaf2'])))
    for alt in ('pop_n3', 'pop_n3.5', 'pop_n4.5', 'pop_geomean', 'pop_n4_cH'):
        gg, ci, nb = bootstrap_gain(RES['outer'][alt], RES['outer']['pop_n4'])
        log('fourth power against %-12s gain %.1f%%, 95%% interval %.1f%% to %.1f%%' % (alt, 100 * gg, 100 * ci[0], 100 * ci[1]))
    med = lambda d: float(np.median([math.sqrt(np.mean(v ** 2)) for v in d.values()]))
    log('median galaxy outer RMS: two disks %.2f, with the prior %.2f km/s' % (med(RES['outer']['leaf2']), med(RES['outer']['pop_n4'])))
    log('a_T = %.4f x 1.2e-10 m/s^2; cH0/2pi (H0 = 70) = %.4f x 1.2e-10 m/s^2; offset %.3f dex'
        % (summ['aT'] * KPC_TO_MS2 / A0_UNIT, CH2PI * KPC_TO_MS2 / A0_UNIT, math.log10(summ['aT'] / CH2PI)))
    if 'iso_pop' in RES['outer']:
        log('\nthe control for the prior: the same prior on the halos' + "'" + ' flat speed (isothermal: asymptotic; NFW: peak)')
        for h in ('iso', 'nfw'):
            gg, ci, nb = bootstrap_gain(RES['outer'][h], RES['outer'][h + '_pop'])
            log('  %s halo: outer RMS %.2f -> %.2f km/s; gain %.1f%%, 95%% interval %.1f%% to %.1f%%, better in %d of %d'
                % (h, pool[h], pool[h + '_pop'], 100 * gg, 100 * ci[0], 100 * ci[1], nb, len(RES['outer'][h])))
        for h in ('iso_pop', 'nfw_pop'):
            gg, ci, nb = bootstrap_gain(RES['outer'][h], RES['outer']['pop_n4'])
            log('  two disks with the prior against %s: gain %.1f%%, 95%% interval %.1f%% to %.1f%%, the leaf better in %d of 132'
                % (h, 100 * gg, 100 * ci[0], 100 * ci[1], nb))
    if 'light_leaf' in RES['outer']:
        log('\nfurther controls: the leaf with the mass held to the starlight, and free Newtonian disks with a halo')
        med = lambda d: float(np.median([math.sqrt(np.mean(v ** 2)) for v in d.values()]))
        for k, lab in (('light_leaf', 'leaf, two disks shaped by the light, ell free (1)'), ('flat2_iso', 'free flat disks + isothermal halo (5)'),
                       ('flat2_nfw', 'free flat disks + NFW halo (5)')):
            gg, ci, nb = bootstrap_gain(RES['outer'][k], RES['outer']['leaf2'])
            log('  %-48s outer RMS %6.2f km/s, median galaxy %5.2f; two disks on the leaf better by %.1f%% (%.1f%% to %.1f%%), in %d of 132'
                % (lab, pool[k], med(RES['outer'][k]), 100 * gg, 100 * ci[0], 100 * ci[1], nb))
        sse = sorted(((float(np.sum(v ** 2)), n) for n, v in RES['outer']['light_leaf'].items()), reverse=True)
        top = {n for _, n in sse[:5]}
        log('  light-shaped leaf: the 5 worst galaxies carry %.0f%% of its squared error; without them %.2f km/s, against %.2f for the two free disks'
            % (100 * sum(x for x, _ in sse[:5]) / sum(x for x, _ in sse), pooled({n: v for n, v in RES['outer']['light_leaf'].items() if n not in top}),
               pooled({n: v for n, v in RES['outer']['leaf2'].items() if n not in top})))
    if 'baryon_leaf' in RES['outer']:
        log('\nthe observed baryons, gas included: SPARC\'s stellar disk, bulge and gas, each decomposed on the image profiles and put on the leaf')
        med = lambda d: float(np.median([math.sqrt(np.mean(v ** 2)) for v in d.values()]))
        for k, lab in (('star_leaf', 'leaf, all of M_b shaped as the stars, ell free (1)'), ('baryon_leaf', 'leaf, observed baryons, ell free (1)'),
                       ('baryon_leaf_f', 'leaf, observed baryons, ell and M/L (2)')):
            log('  %-48s outer RMS %6.2f km/s, median galaxy %5.2f, on %d galaxies' % (lab, pool[k], med(RES['outer'][k]), len(RES['outer'][k])))
            for base, blab in ((('light_leaf', 'the tan-disk light control') if k == 'star_leaf' else ('star_leaf', 'all mass as the stars')),
                               ('iso', 'the isothermal halo (2)'), ('nfw', 'the NFW halo (2)'), ('leaf2', 'the two free disks (4)')):
                common = {n: RES['outer'][base][n] for n in RES['outer'][k] if n in RES['outer'][base]}
                alt = {n: RES['outer'][k][n] for n in common}
                gg, ci, nb = bootstrap_gain(common, alt)
                log('    against %-26s gain %+.1f%%, 95%% interval %+.1f%% to %+.1f%%, better in %d of %d' % (blab, 100 * gg, 100 * ci[0], 100 * ci[1], nb, len(common)))
            sse = sorted(((float(np.sum(v ** 2)), n) for n, v in RES['outer'][k].items()), reverse=True)
            top = {n for _, n in sse[:5]}
            log('    the 5 worst galaxies (%s) carry %.0f%% of its squared error; without them %.2f km/s, against %.2f for the two free disks'
                % (', '.join(n for _, n in sse[:5]), 100 * sum(x for x, _ in sse[:5]) / sum(x for x, _ in sse),
                   pooled({n: v for n, v in RES['outer'][k].items() if n not in top}),
                   pooled({n: v for n, v in RES['outer']['leaf2'].items() if n not in top and n in RES['outer'][k]})))
        I = RES['baryon_info']
        rel = np.array([x['rel_rms'] for x in I.values()]); mr = np.array([x['mass_ratio'] for x in I.values()])
        log('  decomposition: Newtonian curve against the catalogue, median relative RMS %.3f (90th percentile %.3f); mass against M_b, '
            'median %.3f (10th to 90th percentile %.3f to %.3f)' % (np.median(rel), np.percentile(rel, 90), np.median(mr), *np.percentile(mr, [10, 90])))
        log('  the same masses with the Newtonian kernel forecast %.2f km/s (the catalogued baryons, Newtonian: %.2f)'
            % (pooled({n: x['newt_outer'] for n, x in I.items()}), pool['cat']))
        fs = np.array([x['baryon_leaf_f']['fstar'] for x in I.values() if 'baryon_leaf_f' in x])
        log('  fitted stellar factor: median %.2f, 10th to 90th percentile %.2f to %.2f; at a bound %d of %d'
            % (np.median(fs), *np.percentile(fs, [10, 90]), int(np.sum((fs < 0.3001) | (fs > 2.999))), len(fs)))
        names = [n for n in RES['outer']['baryon_leaf'] if n in RES['outer']['star_leaf']]
        gf = np.array([I[n]['gas_frac'] for n in names])
        chg = np.array([math.sqrt(np.mean(RES['outer']['baryon_leaf'][n] ** 2)) - math.sqrt(np.mean(RES['outer']['star_leaf'][n] ** 2)) for n in names])
        from scipy.stats import spearmanr
        rs = spearmanr(gf, chg)
        log('  putting the gas where it is observed instead of with the stars changes the per-galaxy outer RMS by a median %+.2f km/s; '
            'against the gas fraction: Spearman %+.3f (p %.3g), %d galaxies; worse in %d' % (np.median(chg), rs.correlation, rs.pvalue, len(names), int(np.sum(chg > 0))))
    if 'leaf2_F0' in RES['outer']:
        log('\nthe kernel of weight zero, F0 = (1 - 2 chi/pi) cot chi, in place of F3 for the two tan disks')
        med = lambda d: float(np.median([math.sqrt(np.mean(v ** 2)) for v in d.values()]))
        log('  outer RMS %.2f km/s (F3: %.2f), median galaxy %.2f (F3: %.2f); full chi2 %.1f on %d galaxies (F3: %.1f)'
            % (pool['leaf2_F0'], pool['leaf2'], med(RES['outer']['leaf2_F0']), med(RES['outer']['leaf2']), sum(RES['F0_chi2'].values()),
               len(RES['F0_chi2']), tot['leaf2']))
        for base, blab in (('leaf2', 'the two disks with F3'), ('iso', 'the isothermal halo (2)'), ('nfw', 'the NFW halo (2)')):
            gg, ci, nb = bootstrap_gain(RES['outer'][base], RES['outer']['leaf2_F0'])
            log('    against %-24s gain %+.1f%%, 95%% interval %+.1f%% to %+.1f%%, F0 better in %d of 132' % (blab, 100 * gg, 100 * ci[0], 100 * ci[1], nb))
    if 'ro_F0_j0_norm' in RES['outer']:
        log('\nreadouts of the density with the observed baryons, the radius alone fitted: j3 puts on the leaf the mass that the image shows,')
        log('j0 reads the image surface density as the leaf\'s own (an image ring weighs cos^3 chi of its image mass); norm restores the catalogued mass')
        med = lambda d: float(np.median([math.sqrt(np.mean(v ** 2)) for v in d.values()]))
        for k in ('ro_F3_j3', 'ro_F0_j3', 'ro_F3_j0', 'ro_F0_j0', 'ro_F3_j0_norm', 'ro_F0_j0_norm'):
            mr = np.median([x['mass_ratio'] for x in RES['readout_info'][k].values()])
            line = '  %-16s outer RMS %6.2f km/s, median galaxy %5.2f, leaf mass / M_b median %.3f' % (k, pool[k], med(RES['outer'][k]), mr)
            for base in ('iso', 'nfw', 'rar_emp', 'leaf2'):
                if base not in RES['outer']:
                    continue
                gg, ci, nb = bootstrap_gain(RES['outer'][base], RES['outer'][k])
                line += '; vs %s %+.1f%% [%+.1f, %+.1f] (%d)' % (base, 100 * gg, 100 * ci[0], 100 * ci[1], nb)
            log(line)
        for k in ('ro_F3_j3', 'ro_F3_j0', 'ro_F0_j0', 'ro_F3_j0_norm', 'ro_F0_j0_norm'):
            ri = RES['readout_info'][k]
            r = np.concatenate(list(RES['outer'][k].values()))
            log('  %-16s radius at its lower bound in %d and at its upper bound in %d of %d; mean signed outer residual %+.2f km/s, positive %.0f%%'
                % (k, sum(x['at_lo'] for x in ri.values()), sum(x['at_hi'] for x in ri.values()), len(ri), r.mean(), 100 * np.mean(r > 0)))
        for k in ('ro_F3_j0_norm', 'ro_F0_j0_norm'):
            gg, ci, nb = bootstrap_gain(RES['outer']['ro_F3_j3'], RES['outer'][k])
            br = np.array([x['bright_ratio'] for x in RES['readout_info'][k].values()])
            lr = np.array([x['ell_Rd'] for x in RES['readout_info'][k].values()])
            log('  %s against the mass per image ring (ro_F3_j3): gain %+.1f%%, 95%% interval %+.1f%% to %+.1f%%, better in %d of 132; '
                'ell/R_d median %.2f (10th to 90th percentile %.2f to %.2f); at its radii the image read point to point without the rule holds a median '
                '%.3f of the catalogued mass (%.3f to %.3f), so the rule raises the leaf mass by a median factor %.2f'
                % (k, 100 * gg, 100 * ci[0], 100 * ci[1], nb, np.median(lr), *np.percentile(lr, [10, 90]), np.median(br), *np.percentile(br, [10, 90]),
                   np.median(1 / br)))
        for k in ('ro_F3_j0_norm', 'ro_F0_j0_norm'):
            sse = sorted(((float(np.sum(v ** 2)), n) for n, v in RES['outer'][k].items()), reverse=True)
            top = {n for _, n in sse[:5]}
            log('  %s: the 5 worst galaxies carry %.0f%% of the squared error; without them %.2f km/s, the halos %.2f and %.2f'
                % (k, 100 * sum(x for x, _ in sse[:5]) / sum(x for x, _ in sse), pooled({n: v for n, v in RES['outer'][k].items() if n not in top}),
                   pooled({n: v for n, v in RES['outer']['iso'].items() if n not in top}), pooled({n: v for n, v in RES['outer']['nfw'].items() if n not in top})))
        r0 = np.concatenate(list(RES['outer']['baryon_leaf'].values())); r1 = np.concatenate(list(RES['outer']['baryon_leaf_f'].values()))
        log('  the stellar factor: mean signed outer residual %+.2f km/s with ell alone, %+.2f with the factor' % (r0.mean(), r1.mean()))
    if 'sc0' in RES['outer']:
        log("\nthe shared centre (the collective rule of ChatGPT's edition 0.15, recomputed): the catalogue's Newtonian baryons plus the regular part")
        log('of the point response to the whole baryonic mass at the centre, ell = C sqrt(G M_b/A); speed factor: one per galaxy, fitted to the inner speeds')
        for k, lab in (('sc1', 'weight one, F3'), ('sc0', 'weight zero, F0'), ('sc0_hd', 'weight zero, finite centre h = R_d'),
                       ('sc0_Re', 'weight zero, finite centre h = R_eff'), ('sc_emp', 'empirical relation')):
            log('  %-38s nothing fitted %6.2f km/s; with the speed factor %6.2f km/s' % (lab, pool[k], pool[k + '_s']))
        for k, bases in (('sc0', ('sc_emp', 'iso', 'nfw', 'ro_F0_j0_norm')), ('sc1', ('sc_emp', 'iso', 'nfw')), ('sc0_hd', ('sc_emp', 'iso', 'nfw')),
                         ('sc0_s', ('sc_emp_s',)), ('sc0_hd_s', ('sc_emp_s', 'leaf2'))):
            for base in bases:
                gg, ci, nb = bootstrap_gain(RES['outer'][base], RES['outer'][k])
                log('    %-9s against %-14s gain %+6.1f%%, 95%% interval %+6.1f%% to %+6.1f%%, better in %d of 132' % (k, base, 100 * gg, 100 * ci[0], 100 * ci[1], nb))
        fg = {g['name']: 1.33 * g['MHI'] * 1e9 / g['Mb'] for g in gals if g['ntrain'] is not None}
        rich = {n for n, f in fg.items() if f >= 0.5}
        log('  gas-rich galaxies (1.33 M_HI/M_b >= 0.5): %d of %d; pooled outer RMS gas-rich / gas-poor (km/s):' % (len(rich), len(fg)))
        for k in ('sc_emp', 'sc_emp_s', 'sc0', 'sc0_hd', 'sc0_hd_s', 'ro_F3_j3', 'ro_F0_j0_norm', 'leaf2', 'iso', 'nfw'):
            d = RES['outer'][k]
            log('    %-14s %6.2f / %6.2f' % (k, pooled({n: v for n, v in d.items() if n in rich}), pooled({n: v for n, v in d.items() if n not in rich})))
        log('  Spearman of each galaxy outer RMS, over its mean outer speed, with the gas fraction:')
        for k in ('ro_F3_j3', 'star_leaf', 'ro_F0_j0_norm', 'sc0', 'sc0_hd', 'sc_emp', 'leaf2'):
            nm = sorted(RES['outer'][k])
            vo = {g['name']: float(np.mean(g['V'][g['ntrain']:])) for g in gals if g['ntrain'] is not None}
            rs = spearmanr([fg[n] for n in nm], [math.sqrt(np.mean(RES['outer'][k][n] ** 2)) / vo[n] for n in nm])
            log('    %-14s %+.3f (p %.3g)' % (k, rs.correlation, rs.pvalue))
        log('  the leaf with the observed baryons and nothing fitted, ell from the arena law with the plateau of a point:')
        for k in ('ar_F3_j3', 'ar_F3_j0_norm', 'ar_F0_j0_norm'):
            line = '    %-14s outer RMS %6.2f km/s' % (k, pool[k])
            for base in ('sc_emp', 'iso'):
                gg, ci, nb = bootstrap_gain(RES['outer'][base], RES['outer'][k])
                line += '; against %s %+.1f%% [%+.1f, %+.1f]' % (base, 100 * gg, 100 * ci[0], 100 * ci[1])
            log(line)
    if 'rw_F0_j2' in RES['outer']:
        log('\nthe weight of the density scanned (sphere density = image density x sec^j chi, each component normalized, radius fitted):')
        for kern in ('F3', 'F0'):
            row = []
            for j, key in ((3, 'ro_%s_j3' % kern), (2, 'rw_%s_j2' % kern), (1, 'rw_%s_j1' % kern), (0, 'ro_%s_j0_norm' % kern), (-1, 'rw_%s_jm1' % kern),
                           (-2, 'rw_%s_jm2' % kern), (-3, 'rw_%s_jm3' % kern)):
                row.append('j=%+d %6.2f' % (j, pool[key]))
            log('  %s: %s' % (kern, ';  '.join(row)))
        for key in ('rw_F0_j1', 'rw_F0_jm1', 'rw_F0_jm2', 'rw_F0_jm3', 'rw_F3_j1', 'rw_F3_jm1', 'rw_F3_jm2', 'rw_F3_jm3'):
            base = 'ro_%s_j0_norm' % key[3:5]
            gg, ci, nb = bootstrap_gain(RES['outer'][base], RES['outer'][key])
            log('    %-10s against the reading point to point: gain %+.1f%%, 95%% interval %+.1f%% to %+.1f%%, better in %d of 132; radius at its lower bound in %d'
                % (key, 100 * gg, 100 * ci[0], 100 * ci[1], nb, sum(x['at_lo'] for x in RES['readout_weights_info'][key].values())))
        for key in ('rw_F3_j0_cat', 'rw_F0_j0_cat'):
            log('  point to point with the exact catalogued component masses: %-14s %6.2f km/s' % (key, pool[key]))
    if 'gas_conc' in RES:
        gc = np.array(list(RES['gas_conc'].values()))
        log('  the gas read point to point (F0, at its fitted radii, %d galaxies): half-mass radius in the image a median %.3f of that read by rings '
            '(quartiles %.3f to %.3f); a median %.3f of its leaf mass inside the former half-mass radius' % (len(gc), np.median(gc[:, 0]), *np.percentile(gc[:, 0], [25, 75]), np.median(gc[:, 1])))
    if 'pc|leaf D0|plain' in RES['outer']:
        log('\nthe plateau control: the shared centre at weight zero with D0 replaced by shapes of the same slope at the centre and the same plateau')
        log('  %-40s %8s %8s %8s %8s' % ('shape', 'plain', 'plain,s', 'core', 'core,s'))
        for name in PLATEAU_SHAPES:
            log('  %-40s %8.3f %8.3f %8.3f %8.3f' % (name, pool['pc|%s|plain' % name], pool['pc|%s|plain|s' % name], pool['pc|%s|core' % name], pool['pc|%s|core|s' % name]))
        for name in ('arctangent (2C/pi) arctan(pi x/2)', 'exponential C (1 - e^-x)', 'tanh C tanh x'):
            for cen in ('plain', 'core|s'):
                gg, ci, nb = bootstrap_gain(RES['outer']['pc|leaf D0|%s' % cen], RES['outer']['pc|%s|%s' % (name, cen)])
                log('    %-36s %-7s against D0: gain %+.1f%%, 95%% interval %+.1f%% to %+.1f%%' % (name, cen, 100 * gg, 100 * ci[0], 100 * ci[1]))
    if 'rar_emp' in RES['outer']:
        log('\nnothing fitted per galaxy: interpolation functions applied radius by radius to the catalogued baryons')
        for k, lab in (('rar_emp', 'empirical relation, g+ = 1.2e-10'), ('leafnu', 'leaf point law, a_T of the others')):
            log('  %-34s full chi2 %.1f, outer RMS %.2f km/s' % (lab, tot[k], pool[k]))
            for base in ('leaf2', 'pop_n4'):
                gg, ci, nb = bootstrap_gain(RES['outer'][k], RES['outer'][base])
                log('    %-7s against it: gain %.1f%%, 95%% interval %.1f%% to %.1f%%, the leaf better in %d of 132'
                    % (base, 100 * gg, 100 * ci[0], 100 * ci[1], nb))
            for base in ('iso', 'nfw'):
                gg, ci, nb = bootstrap_gain(RES['outer'][base], RES['outer'][k])
                log('    it against the %s halo (2): gain %+.1f%%, 95%% interval %+.1f%% to %+.1f%%, better in %d of 132'
                    % (base, 100 * gg, 100 * ci[0], 100 * ci[1], nb))
    return pool, tot


def light_profiles(K, gals, full_params):
    """Median RMS mismatch in ln surface density, after a constant is removed, within four scale lengths: the image of the kinematic
    two-disk fit (with the Jacobian cos^3 chi), an exponential fitted to the light, and two disks fitted to the light alone."""
    zs = CubicSpline(np.log(K['kappa']), np.log(K['Z_tan']))
    Ztan = lambda k: math.exp(float(zs(math.log(k))))
    out = []
    for g in gals:
        sel = (g['SBd'] > 0) & (g['R'] <= 4 * g['Rd'])
        if sel.sum() < 5 or g['name'] not in full_params:
            continue
        R, lnD = g['R'][sel], np.log(g['SBd'][sel])
        p = full_params[g['name']]

        def lnsig(ell, k1, k2, w):
            tt = R / ell
            return np.log(np.cos(np.arctan(tt)) ** 3 * (w * np.exp(-k1 * tt) / Ztan(k1) + (1 - w) * np.exp(-k2 * tt) / Ztan(k2)))

        def mis(a):
            d = a - lnD
            d = d - d.mean()
            return math.sqrt(np.mean(d * d))
        kin = mis(lnsig(p['ell'], p['kappa'][0], p['kappa'][1], p['w'][0]))
        A = np.vstack([np.ones_like(R), R]).T
        coef = np.linalg.lstsq(A, lnD, rcond=None)[0]
        expo = math.sqrt(np.mean((A @ coef - lnD) ** 2))

        def r(x):
            d = lnsig(math.exp(x[0]), math.exp(x[1]), math.exp(x[2]), x[3]) - lnD
            return d - d.mean()
        lo, hi = ell_bounds(g)
        lb, ub = [math.log(lo), math.log(0.45), math.log(0.45), 0.0], [math.log(hi), math.log(60), math.log(60), 1.0]
        best = None
        for s in ([math.log(p['ell']), math.log(p['kappa'][0]), math.log(p['kappa'][1]), p['w'][0]],
                  [math.log(4 * g['Rd']), math.log(4.0), math.log(20.0), 0.5], [math.log(10 * g['Rd']), math.log(10.0), math.log(40.0), 0.7]):
            s = np.clip(s, np.array(lb) + 1e-9, np.array(ub) - 1e-9)
            q = least_squares(r, s, bounds=(lb, ub), max_nfev=300)
            best = q if best is None or q.cost < best.cost else best
        out.append((kin, expo, math.sqrt(2 * best.cost / len(R))))
    return np.array(out)


def milky_way(KN, data_dir):
    E = eilers(data_dir)
    mw = dict(name='MilkyWay', R=E['R'], V=E['V'], eV=0.5 * (E['sm'] + E['sp']), Mb=6e10, Rd=2.6, N=len(E['R']))
    p = fit_leaf(KN, mw, np.arange(mw['N']), 'sin', 1, True)
    v = predict_leaf(KN, mw, p, np.arange(mw['N']))
    return p, math.sqrt(float(np.mean((v - mw['V']) ** 2)))


def write_tables(gals, KN, RES, out_dir):
    import csv
    os.makedirs(out_dir, exist_ok=True)
    FULL = RES['params']['leaf2']
    rows = []
    for g in gals:
        n = g['name']; p = FULL[n]
        row = dict(galaxy=n, N=g['N'], Q=g['Q'], Inc=g['Inc'], Vflat=g['Vf'], Mb_Msun='%.4e' % g['Mb'], Rdisk_kpc=g['Rd'],
                   ell_kpc='%.4f' % p['ell'], h1_kpc='%.4f' % (p['ell'] / p['kappa'][0]), h2_kpc='%.4f' % (p['ell'] / p['kappa'][1]),
                   w1='%.4f' % p['w'][0], C_plateau='%.4f' % (p['w'][0] * KN.C('tan', p['kappa'][0]) + p['w'][1] * KN.C('tan', p['kappa'][1])))
        for k in ('cat', 'iso', 'nfw', 'leaf1_sin', 'leaf1_tan', 'leaf2_sin', 'leaf2', 'leaf2_hle', 'leaf2_free', 'flat2_refit', 'flat2_matched'):
            v = RES['full'][k].get(n); row['chi2_' + k] = '' if v is None else '%.2f' % v
        for k in ('cat', 'iso', 'nfw', 'leaf2', 'pop_n4', 'iso_pop', 'nfw_pop', 'rar_emp', 'leafnu', 'light_leaf', 'flat2_iso', 'flat2_nfw',
                  'baryon_leaf', 'baryon_leaf_f', 'star_leaf') + tuple(sorted(x for x in RES['outer'] if x.startswith(('ro_', 'rw_', 'sc', 'ar_')))):
            v = RES['outer'].get(k, {}).get(n); row['outerRMS_' + k] = '' if v is None else '%.3f' % math.sqrt(np.mean(v ** 2))
        rows.append(row)
    with open(os.path.join(out_dir, 'sparc_leaf_fits_by_galaxy.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    pool = {k: pooled(v) for k, v in RES['outer'].items()}
    tot = {k: sum(v.values()) for k, v in RES['full'].items()}
    with open(os.path.join(out_dir, 'sparc_prescriptions.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['prescription', 'chi2_175_galaxies', 'outer_RMS_kms_132_galaxies', 'notes_chi2', 'notes_outer_RMS'])
        for k in ('cat', 'flat2_refit', 'iso', 'nfw', 'leaf1_tan', 'leaf1_sin', 'leaf2_sin', 'leaf2', 'leaf2_hle', 'leaf2_free'):
            w.writerow([k, '%.1f' % tot[k], '%.2f' % pool[k], NOTES_J[k][0], NOTES_J[k][1]])
        for k in sorted(x for x in pool if x.startswith('pop_')):
            w.writerow([k, '', '%.2f' % pool[k], '', ''])
        for k in ('iso_pop', 'nfw_pop', 'rar_emp', 'leafnu', 'light_leaf', 'flat2_iso', 'flat2_nfw'):
            if k in pool:
                w.writerow([k, ('%.1f' % tot[k]) if k in tot else '', '%.2f' % pool[k], '', ''])
        done = set(NOTES_J) | {'iso_pop', 'nfw_pop', 'rar_emp', 'leafnu', 'light_leaf', 'flat2_iso', 'flat2_nfw', 'flat2_matched'}
        for k in sorted(x for x in pool if x not in done and not x.startswith('pop_')):
            w.writerow([k, ('%.1f' % tot[k]) if k in tot else '', '%.2f' % pool[k], '', ''])


def inner_fits(KN, gals, RES):
    out = {}
    for g in gals:
        if g['ntrain'] is None:
            continue
        p, r = forecast(KN, gals, g, 'leaf2')
        if not np.allclose(r, RES['outer']['leaf2'][g['name']], atol=1e-6):
            raise RuntimeError('forecast of %s differs from the sample run' % g['name'])
        out[g['name']] = p
    return out


def main(argv=None):
    import pickle
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--data', default=os.path.join(HERE, 'data'))
    ap.add_argument('--cache', default=os.path.join(HERE, 'cache'))
    ap.add_argument('--tables', default=os.path.join(HERE, 'tables'))
    ap.add_argument('--fresh', action='store_true', help='recompute the grid and every fit instead of reading the cache')
    a = ap.parse_args(argv)
    os.makedirs(a.cache, exist_ok=True)
    log = print
    log('r520 -- rotation curves on the leaf: SPARC fits, controls, the 2/3 forecast test, the population prior, diagnostics')
    gals = load(a.data)
    summ = stage_data(gals, log)
    if a.fresh and os.path.exists(os.path.join(a.cache, 'r520_kernel.npz')):
        os.remove(os.path.join(a.cache, 'r520_kernel.npz'))
    K = stage_kernel(a.cache, log)
    KN = Kernel(K)
    sp = os.path.join(a.cache, 'r520_sample_results.pkl')
    if a.fresh or not os.path.exists(sp):
        RES = stage_sample(KN, gals, log)
        pickle.dump(RES, open(sp, 'wb'))
    else:
        RES = pickle.load(open(sp, 'rb'))
        log('sample: loaded %s' % os.path.basename(sp))
    ip = os.path.join(a.cache, 'r520_inner_leaf2.pkl')
    if a.fresh or not os.path.exists(ip):
        pickle.dump(inner_fits(KN, gals, RES), open(ip, 'wb'))
    hp = os.path.join(a.cache, 'r520_halo_prior.pkl')
    if a.fresh or not os.path.exists(hp):
        H = stage_halo_prior(gals, log)
        pickle.dump(H, open(hp, 'wb'))
    else:
        H = pickle.load(open(hp, 'rb'))
        log('halos with the prior: loaded %s' % os.path.basename(hp))
    RES['outer'].update(H)
    mp = os.path.join(a.cache, 'r520_more_controls.pkl')
    if a.fresh or not os.path.exists(mp):
        MC = stage_more_controls(KN, K, gals, log)
        pickle.dump(MC, open(mp, 'wb'))
    else:
        MC = pickle.load(open(mp, 'rb'))
        log('further controls: loaded %s' % os.path.basename(mp))
    RES['outer'].update({k: MC[k] for k in ('light_leaf', 'flat2_iso', 'flat2_nfw')})
    if a.fresh and os.path.exists(os.path.join(a.cache, 'r520_kernel_img.npz')):
        os.remove(os.path.join(a.cache, 'r520_kernel_img.npz'))
    KI = KernelImg(stage_kernel_img(a.cache, log))
    bp = os.path.join(a.cache, 'r520_baryon_controls.pkl')
    if a.fresh or not os.path.exists(bp):
        BC = stage_baryon_controls(KI, gals, log)
        pickle.dump(BC, open(bp, 'wb'))
    else:
        BC = pickle.load(open(bp, 'rb'))
        log('observed-baryon controls: loaded %s' % os.path.basename(bp))
    RES['outer'].update({k: BC[k] for k in ('baryon_leaf', 'baryon_leaf_f', 'star_leaf')})
    RES['baryon_info'] = BC['info']
    if a.fresh and os.path.exists(os.path.join(a.cache, 'r520_kernel_F0.npz')):
        os.remove(os.path.join(a.cache, 'r520_kernel_F0.npz'))
    KN0 = Kernel(stage_kernel_F0(a.cache, K, log))
    fp = os.path.join(a.cache, 'r520_F0_results.pkl')
    if a.fresh or not os.path.exists(fp):
        F0R = stage_F0(KN0, gals, log)
        pickle.dump(F0R, open(fp, 'wb'))
    else:
        F0R = pickle.load(open(fp, 'rb'))
        log('F0 disks: loaded %s' % os.path.basename(fp))
    RES['outer']['leaf2_F0'] = F0R['outer']
    RES['F0_chi2'] = F0R['chi2']
    KRs = {'F3_j3': KernelReadout(dict(np.load(os.path.join(a.cache, 'r520_kernel_img.npz'))))}
    for name in ('F0_j3', 'F3_j0', 'F0_j0'):
        if a.fresh and os.path.exists(os.path.join(a.cache, 'r520_kernel_readout_%s.npz' % name)):
            os.remove(os.path.join(a.cache, 'r520_kernel_readout_%s.npz' % name))
        KRs[name] = KernelReadout(stage_kernel_readout(a.cache, name, log))
    rp = os.path.join(a.cache, 'r520_readout_controls.pkl')
    if a.fresh or not os.path.exists(rp):
        RO = stage_readout_controls(KI, KRs, gals, log)
        pickle.dump(RO, open(rp, 'wb'))
    else:
        RO = pickle.load(open(rp, 'rb'))
        log('readout controls: loaded %s' % os.path.basename(rp))
    RES['outer'].update({k: v for k, v in RO.items() if k != 'info'})
    RES['readout_info'] = RO['info']
    byname = {g['name']: g for g in gals}
    for k, ri in RES['readout_info'].items():
        name = k[3:].replace('_norm', '')
        for n, x in ri.items():
            g = byname[n]
            lo, hi = ell_bounds(g)
            x.update(at_lo=x['ell'] <= lo * 1.001, at_hi=x['ell'] >= hi * 0.999, ell_Rd=x['ell'] / g['Rd'])
            if k.endswith('_norm'):
                basis = baryon_basis(g)
                D = decompose_baryons(KI, g, basis)
                frac = np.array([KRs[name].sphere_fraction(fam, x['ell'] / h, 0) for fam, h in basis])
                x['bright_ratio'] = sum(float((c['w'] * frac).sum()) for c in D.values()) / sum(float(c['w'].sum()) for c in D.values())
    for k, nu, aa in (('rar_emp', nu_rar, A0_UNIT / KPC_TO_MS2), ('leafnu', nu_leaf, None)):
        RES['full'][k], RES['outer'][k], _ = algebraic_forecast(gals, nu, aa)
    RES['outer'].update(shared_centre_forecasts(gals))
    RES['outer'].update(arena_readout_forecasts(KI, KRs, gals))
    if a.fresh and os.path.exists(os.path.join(a.cache, 'r520_readout_weights.pkl')):
        os.remove(os.path.join(a.cache, 'r520_readout_weights.pkl'))
    RW = stage_readout_weights(KI, gals, a.cache, log)
    RES['outer'].update({k: v for k, v in RW.items() if k != 'info'})
    RES['readout_weights_info'] = RW['info']
    RES['gas_conc'] = gas_concentration(KI, gals, {n: x['ell'] for n, x in RES['readout_info']['ro_F0_j0_norm'].items()})
    RES['outer'].update(plateau_control(gals))
    report(gals, RES, summ, log)
    log('\nwhat a_T is on the leaf')
    acceleration_scale(K, KN, gals, RES, summ, a.data, log)
    log('')
    lp = light_profiles(K, gals, RES['params']['leaf2'])
    log('light profiles: %d galaxies; median RMS mismatch in ln: kinematic two disks %.3f, exponential fitted to the light %.3f, '
        'two disks fitted to the light %.3f' % (len(lp), *np.median(lp, axis=0)))
    bpf = baryon_profiles(KI, K, gals, RES['params']['leaf2'])
    log('observed baryons: %d galaxies; median RMS mismatch in ln: kinematic two disks against the light %.3f, against the stars and gas '
        '%.3f; the light against the stars and gas %.3f' % (len(bpf), *np.median(bpf[:, :3], axis=0)))
    log('the kinematic two disks read point to point (the leaf density, without cos^3 chi): against the light %.3f, against the stars and '
        'gas %.3f' % tuple(np.median(bpf[:, 3:], axis=0)))
    pmw, rmw = milky_way(KN, a.data)
    log('Milky Way: ell %.2f kpc, h %.2f kpc, mass factor %.3f, chi2 %.2f, RMS %.2f km/s'
        % (pmw['ell'], pmw['ell'] / pmw['kappa'][0], pmw['f'], pmw['chi2'], rmw))
    show = select_showcase(gals)
    log('showcase galaxies: ' + ', '.join('%s (%d radii, v_f %.1f)' % (g['name'], g['N'], g['Vf']) for g in show))
    write_tables(gals, KN, RES, a.tables)
    log('tables written to %s' % a.tables)


if __name__ == '__main__':
    main()
