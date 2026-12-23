#!/usr/bin/env python3
"""r520 -- a plane without a normal: the direction that a ray does not see (the author's messages of December 22, 2026, on a deeper
space in which a galaxy has no normal direction, and on gravitational waves and the two lanes).

  A  the lifts of Paper I: height above a galaxy's plane is the phase of a comparison; a light path and the path rebuilt from its
     ray agree only in the plane; two paths that leave one event in opposite directions meet with a phase that depends on the angle
     to the normal alone; the peak that N returns leave; loops of rays fail to close along the normal alone; the shortest phase-free
     way straight up;
  B  a galaxy extruded along the hidden direction: its field on the leaf, and the size of the leaf and of H0 that follow;
  C  does gravity see the normal? The vertical pull 1.1 kpc above the plane near the Sun, for visible matter alone, for a normal
     direction that closes on itself, for an extruded partner and for the round leaf, all with the same visible matter and the
     same circular speed; and what the closed normal does on SPARC's rotation curves;
  D  two lanes and a gravitational wave: the curvature of the mean of two flat connections, the two halves of the transport of a
     four-dimensional space along a leaf (flat space, Schwarzschild, de Sitter, a plane wave), and the speeds on the static leaf.

Usage:  python r520_hidden_normal.py --data DIR      (DIR with the two SPARC files and eilers2019_table1.csv; NumPy, SciPy, SymPy;
        about a minute)
The visible matter near the Sun is that of Bovy and Rix (2013), ApJ 779, 115: 38 +- 4 Msun/pc^2 in stars with a scale length of
2.15 kpc, 13 in gas (their assumption), R0 = 8 kpc, 230 km/s, and the vertical force 68 +- 4 in the same units. Gas scale length
(twice the stars') and the bulge (5e9 Msun) are choices made here.
"""
import argparse
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
from scipy.special import j0, j1

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r520_sparc_leaf_fits as M                                                     # noqa: E402

G, SI = M.G, M.KPC_TO_MS2
CH0 = 299792.458 * 0.070 * SI
F3 = lambda x: np.cos(2 * x) / np.sin(x)
dF3 = lambda x: -np.cos(x) / np.sin(x) ** 2 - 2 * np.cos(x)
F0 = lambda x: (1 - 2 * x / np.pi) / np.tan(x)
dF0 = lambda x: -(2 / np.pi) / np.tan(x) - (1 - 2 * x / np.pi) / np.sin(x) ** 2

# ------------------------------------------------------------------------------------------------------------- A


def lifts(p, n=400):
    rng = np.random.default_rng(1003)
    ip = np.vdot
    w = dict(height=0.0, ray=0.0, eta=0.0, share=0.0, circuit=0.0)
    for _ in range(n):
        z = rng.normal(size=2) + 1j * rng.normal(size=2)
        z /= np.linalg.norm(z)
        h = np.array([-np.conj(z[1]), np.conj(z[0])]) * np.exp(1j * rng.uniform(0, 2 * np.pi))       # a unit vector of the plane
        a, t = rng.uniform(0, np.pi), rng.uniform(0, 1.45)
        v = math.cos(a) * 1j * z + math.sin(a) * h                                                    # a light path at the angle a from i z
        x = math.cos(t) * z + math.sin(t) * v
        Z, R = math.tan(t) * math.cos(a), math.tan(t) * math.sin(a)                                   # chart coordinates in units l
        w['height'] = max(w['height'], abs(ip(z, x) - math.cos(t) * (1 + 1j * Z)))
        w['ray'] = max(w['ray'], abs(abs(ip(z, x)) - 1 / math.sqrt(1 + R * R / (1 + Z * Z))))         # tan d = R/sqrt(l^2+Z^2)
        for s in rng.uniform(0, np.pi, 3):
            y, dy = math.cos(s) * z + math.sin(s) * v, -math.sin(s) * z + math.cos(s) * v
            w['eta'] = max(w['eta'], abs(ip(y, dy).imag - math.cos(a)))
            back = np.exp(-1j * s * math.cos(a)) * y                                                  # the path rebuilt from the ray
            w['share'] = max(w['share'], abs(ip(y, back).real - math.cos(s * math.cos(a))))
        end = np.exp(-1j * np.pi * math.cos(a)) * (math.cos(np.pi) * z + math.sin(np.pi) * v)
        w['circuit'] = max(w['circuit'], np.linalg.norm(end + np.exp(-1j * np.pi * math.cos(a)) * z))
    p('  height is phase, z^dagger w = cos(chi)(1 + i Z/l): %.0e; ray angle tan d = R/sqrt(l^2+Z^2): %.0e' % (w['height'], w['ray']))
    p('  the phase form is cos(a) along a light path: %.0e; overlap with the path rebuilt from the ray cos(s cos a): %.0e; end of a circuit -exp(-i pi cos a) z: %.0e' % (w['eta'], w['share'], w['circuit']))
    bad, bad2 = 0.0, 0.0
    for _ in range(n):
        z = rng.normal(size=2) + 1j * rng.normal(size=2)
        z /= np.linalg.norm(z)
        h = np.array([-np.conj(z[1]), np.conj(z[0])]) * np.exp(1j * rng.uniform(0, 2 * np.pi))
        a, s = rng.uniform(0, np.pi), rng.uniform(0, np.pi)
        v, ca = math.cos(a) * 1j * z + math.sin(a) * h, math.cos(a)
        one = np.exp(-1j * s * ca) * (math.cos(s) * z + math.sin(s) * v)                              # by s in the direction v
        two = np.exp(1j * (np.pi - s) * ca) * (math.cos(np.pi - s) * z - math.sin(np.pi - s) * v)      # by pi - s in the direction -v
        bad = max(bad, np.linalg.norm(two + np.exp(1j * np.pi * ca) * one), abs(np.linalg.norm(one - two) ** 2 / 4 - math.cos(np.pi * ca / 2) ** 2))
        N = int(rng.integers(2, 60))
        bad2 = max(bad2, abs(abs(np.sum(np.exp(-1j * np.pi * ca * np.arange(N)))) ** 2 / N ** 2 - (math.sin(N * np.pi * ca / 2) / (N * math.sin(np.pi * ca / 2))) ** 2))
    p('  two paths leaving z in opposite directions meet with the factor -exp(i pi cos a) wherever they meet, share cos^2((pi/2) cos a): %.0e' % bad)
    p('  after N returns (sin(N pi cos a/2)/(N sin(pi cos a/2)))^2: %.0e; first zeros at |cos a| = 2/N, so 0.3 kpc at 8 kpc needs N = %.0f' % (bad2, 2 * 8 / 0.3))
    bad = 0.0
    for A in np.linspace(0.05, 3.0, 25):                                               # circles of angular radius A on the sphere of rays
        c, s_ = math.cos(A / 2), math.sin(A / 2)
        ph = quad(lambda q: s_ * s_, 0, 2 * np.pi)[0]                                   # Im(z^dagger dz) along (c, s e^{iq})
        Om = 2 * np.pi * (1 - math.cos(A))
        u = np.exp(-1j * ph)
        bad = max(bad, abs(u - np.exp(-1j * Om / 2)), abs(abs(1 + u) ** 2 / 4 - math.cos(Om / 4) ** 2))
    p('  a loop of rays of solid angle Omega ends at the phase Omega/2 along the normal, shares cos^2 and sin^2 of Omega/4: %.0e' % bad)
    bad = 0.0
    for phi in np.linspace(0.01, np.pi, 40):
        A = math.acos(1 - phi / np.pi)                                                  # loop of area phi/2 on the sphere of radius 1/2
        bad = max(bad, abs(np.pi * math.sin(A) - math.sqrt(phi * (2 * np.pi - phi))))
    p('  the shortest phase-free way straight up by phi is l sqrt(phi(2 pi - phi)): %.0e; 1 kpc up on a leaf of 23.8 kpc takes %.1f kpc' % (bad, 23.77 * math.sqrt(1 / 23.77 * (2 * np.pi - 1 / 23.77))))

# ------------------------------------------------------------------------------------------------------------- B


def extruded(p, data):
    th = (np.arange(40001) + 0.5) / 40001 * np.pi

    def v2(d, F, h=1e-4):
        f = lambda q: -np.mean(F(np.arccos(np.abs(np.cos(q) * np.cos(th)))))
        return math.tan(d) * (f(d + h) - f(d - h)) / (2 * h)
    p('  v^2 l/(GM) of a mass spread evenly along its phase circle, at R/l = 0.05, 0.2, 1, 5, 20')
    for lab, F in (('F0', F0), ('F3', F3)):
        p('    %s: %s' % (lab, ', '.join('%.5f' % v2(math.atan(t), F) for t in (0.05, 0.2, 1, 5, 20))))
    p('  exact with F0: 2/pi = %.5f at every radius' % (2 / math.pi))
    for lab, a in (('1.523e-10 (ratio 0.5)', 1.5231e-10), ('1.237e-10 (ratio 0.7)', 1.237e-10), ('1.2e-10', 1.2e-10)):
        p('    a = %s: c H0 l^2/(GM) = (2/pi)^2 c H0/a = %.2f; H0 = GM/(c l^2) would be %.1f km/s/Mpc' % (lab, (2 / math.pi) ** 2 * CH0 / a, 70 / ((2 / math.pi) ** 2 * CH0 / a)))
    for m in (3.8e10, 6e10, 8.3e10):
        l = 2 / math.pi * G * m / 229.0 ** 2
        p('    Milky Way, %.1e Msun and 229 km/s: l = %.2f kpc, GM/(c l^2) = %.0f km/s/Mpc' % (m, l, G * m / (299792.458 * l * l) * 1000))
    p('    a0 = (4/pi^2) c H0 = %.2e m/s^2 if H0 = GM/(c l^2) for every galaxy' % (4 / math.pi ** 2 * CH0))
    E = M.eilers(data)
    for lab, v in (('the speed at the Sun', 229.0), ('the mean of the bins beyond 20 kpc (%.1f kpc)' % E['R'][E['R'] > 20].mean(), float(E['V'][E['R'] > 20].mean())), ('the last bin (%.1f kpc)' % E['R'][-1], float(E['V'][-1]))):
        p('    H0 = pi^2 v^4/(4 G M c) with %s, %.0f km/s: %s km/s/Mpc for 5, 6 and 7 x 10^10 Msun' % (lab, v, ', '.join('%.0f' % (math.pi ** 2 * v ** 4 / (4 * G * m * 299792.458) * 1000) for m in (5e10, 6e10, 7e10))))
    l, h, R = 3.13, 2.5, 8.122
    out = (1 + R / h) * math.exp(-R / h)
    p('    a disk of scale length %.1f kpc extruded on the leaf of %.2f kpc, ring masses kept: v^2 at the Sun is (2GM/(pi l)) times %.2f' % (h, l, 1 - out * (1 + (R / l) ** 2)))

# ------------------------------------------------------------------------------------------------------------- C


R0, VS, ZT, BULGE = 8.0, 230.0, 1.1, 5e9
K = np.concatenate([np.linspace(1e-6, 2, 40001), np.linspace(2, 60, 120001)[1:]])


def visible(star=38.0, gas=13.0):
    return [(2 * math.pi * h * h * s * 1e6 * math.exp(R0 / h), h, s) for s, h in ((star, 2.15), (gas, 4.30))]


def flat_space(disks, P=None):
    """Circular speed and vertical pull K_z/(2 pi G) in Msun/pc^2 at 1.1 kpc for thin disks and a point bulge in flat space, with the
    normal direction open (P None) or closed at the length P: in Hankel space the disk's pull is multiplied by coth(kP/2)."""
    hat = lambda m, h: m / (2 * np.pi) * (1 + (K * h) ** 2) ** -1.5
    up = np.exp(-K * ZT)
    f = np.ones_like(K)
    im = np.array([0.0])
    if P is not None:
        q = np.minimum(K * P, 600.0)
        f = 1 / np.tanh(q / 2)
        up = (np.exp(-K * ZT) - np.exp(-K * (P - ZT))) / (1 - np.exp(-q))              # sinh(k(P/2 - Z))/sinh(kP/2)
        im = np.arange(-20000, 20001) * P
    v2 = sum(2 * np.pi * G * R0 * np.trapezoid(hat(m, h) * j1(K * R0) * f * K, K) for m, h, _ in disks) + G * BULGE * R0 ** 2 * np.sum((R0 ** 2 + im ** 2) ** -1.5)
    kz = sum(np.trapezoid(hat(m, h) * j0(K * R0) * up * K, K) for m, h, _ in disks) + BULGE * np.sum((ZT - im) * (R0 ** 2 + (ZT - im) ** 2) ** -1.5) / (2 * np.pi)
    return math.sqrt(v2), kz / 1e6


def round_leaf(disks, l, F, dF, nr=3000, npsi=901):
    """The same on the leaf of radius l, the disk on a great two-sphere with the density of the image read point to point."""
    c0, ze = math.atan(R0 / l), ZT / l
    u = np.linspace(math.log(ze / 300), math.log(math.pi - 1e-7), nr)
    rho, psi = np.exp(u), np.linspace(0, np.pi, npsi)
    cr, sr = np.cos(rho)[:, None], np.sin(rho)[:, None]

    def density(c):
        co = cr * math.cos(c) + sr * np.cos(psi)[None, :] * math.sin(c)
        t = np.sqrt(np.maximum(1 / np.clip(co, 1e-6, 1) ** 2 - 1, 0))
        return sum(m / (2 * math.pi * h * h) * np.exp(-np.minimum(l * t / h, 700)) for m, h, _ in disks) * (co > 1e-6)

    def phi(c):
        return -G * l * np.trapezoid(2 * np.trapezoid(density(c) * F(rho)[:, None] * sr * rho[:, None], psi, axis=1), u)
    step = 0.02 / l
    v2 = math.tan(c0) * (phi(c0 + step) - phi(c0 - step)) / (2 * step) - math.tan(c0) * G * BULGE / l * float(dF(c0))
    ct = math.cos(ze) * cr
    st = np.sqrt(1 - ct ** 2)
    kz = np.trapezoid(2 * np.trapezoid(density(c0) * -dF(np.arccos(ct)) * math.sin(ze) * cr / st * sr * rho[:, None], psi, axis=1), u)
    tb = math.acos(math.cos(ze) * math.cos(c0))
    kz += BULGE / l ** 2 * -float(dF(tb)) * math.sin(ze) * math.cos(c0) / math.sin(tb)
    return math.sqrt(max(v2, 0)), kz / (2 * math.pi) / 1e6


def vertical(p):
    for star in (38.0, 34.0, 42.0):
        d = visible(star)
        p('  stars %.0f, gas 13 Msun/pc^2 near the Sun (disks %.2e + %.2e Msun, bulge %.0e)' % (star, d[0][0], d[1][0], BULGE))
        v, kz = flat_space(d)
        p('    visible matter alone                 V %.1f km/s, pull %.1f' % (v, kz))
        p('    with an extruded partner             pull %.1f: a partner spread along the normal adds nothing' % kz)
        P = brentq(lambda q: flat_space(d, q)[0] - VS, 2.0, 60.0)
        v, kz = flat_space(d, P)
        p('    normal closed at %.2f kpc            V %.1f, pull %.1f (%+.1f errors of 4)' % (P, v, kz, (kz - 68) / 4))
        for lab, F, dF in (('F3', F3, dF3), ('F0', F0, dF0)):
            l = brentq(lambda q: round_leaf(d, q, F, dF, 1500, 451)[0] - VS, 3.0, 60.0, xtol=1e-3)
            v, kz = round_leaf(d, l, F, dF)
            mt = d[0][0] + d[1][0] + BULGE
            p('    round leaf %s, l = %.2f kpc          V %.1f, pull %.1f (%+.1f); GM/(c l^2) = %.1f km/s/Mpc' % (lab, l, v, kz, (kz - 68) / 4, G * mt / (299792.458 * l * l) * 1000))
    d = visible()
    p('  check: a leaf of 3000 kpc against flat space: V %.2f and %.2f, pull %.2f and %.2f' % (round_leaf(d, 3000.0, F3, dF3)[0], flat_space(d)[0], round_leaf(d, 3000.0, F3, dF3)[1], flat_space(d)[1]))


def curve(disks, l, F, dF, radii, nr=1200, npsi=361):
    """Circular speeds on the leaf of radius l at image radii, for the same matter read point to point."""
    u = np.linspace(math.log(1e-5), math.log(math.pi - 1e-7), nr)
    rho, psi = np.exp(u), np.linspace(0, np.pi, npsi)
    cr, sr = np.cos(rho)[:, None], np.sin(rho)[:, None]

    def phi(c):
        co = cr * math.cos(c) + sr * np.cos(psi)[None, :] * math.sin(c)
        t = np.sqrt(np.maximum(1 / np.clip(co, 1e-6, 1) ** 2 - 1, 0))
        d = sum(m / (2 * math.pi * h * h) * np.exp(-np.minimum(l * t / h, 700)) for m, h, _ in disks) * (co > 1e-6)
        return -G * l * np.trapezoid(2 * np.trapezoid(d * F(rho)[:, None] * sr * rho[:, None], psi, axis=1), u)
    out = []
    for R in radii:
        c, s = math.atan(R / l), 0.02 / l
        out.append(math.sqrt(max(math.tan(c) * (phi(c + s) - phi(c - s)) / (2 * s) - math.tan(c) * G * BULGE / l * float(dF(c)), 0)))
    return np.array(out)


def sky(p):
    """How near the poles of the Galaxy ordinary galaxies are seen (J2000: north galactic pole, Coma cluster, NGC 4993)."""
    u = lambda ra, de: np.array([math.cos(math.radians(de)) * math.cos(math.radians(ra)), math.cos(math.radians(de)) * math.sin(math.radians(ra)), math.sin(math.radians(de))])
    pole = u(192.85948, 27.12825)
    for lab, q in (('Coma cluster', u(194.9529, 27.9806)), ('NGC 4993', u(197.44875, -23.383889))):
        c = float(pole @ q)
        p('  %s: %.1f degrees from the north galactic pole; share cos^2((pi/2) cos a) = %.1e' % (lab, math.degrees(math.acos(c)), math.cos(math.pi / 2 * c) ** 2))


def own_leaf(p, data):
    """The Milky Way's leaf with the visible matter near the Sun held fixed and the radius alone fitted to Eilers et al. (2019).
    'restored' multiplies the disks by one factor that gives the leaf their full mass, which raises the density near the Sun."""
    E = M.eilers(data)
    pick = np.arange(0, len(E['R']), 3)
    s = 0.5 * (E['sm'] + E['sp'])[pick]
    for star in (38.0, 34.0, 42.0):
        d = visible(star)
        mt = d[0][0] + d[1][0] + BULGE
        for lab, F, dF in (('F3', F3, dF3), ('F0', F0, dF0)):
            o = minimize_scalar(lambda q: float(np.sum(((curve(d, q, F, dF, E['R'][pick]) - E['V'][pick]) / s) ** 2)), bounds=(2.5, 40), method='bounded', options=dict(xatol=0.02))
            v = curve(d, o.x, F, dF, E['R'])
            h = G * mt / (299792.458 * o.x ** 2) * 1000
            p('    stars %.0f, %s: l = %.2f kpc, rms %.1f km/s at the 38 radii from 5 to 25 kpc; GM/(c l^2) = %.1f km/s/Mpc, k = %.1f; vertical pull near the Sun %.1f'
              % (star, lab, o.x, math.sqrt(np.mean((v - E['V']) ** 2)), h, 70 / h, round_leaf(d, o.x, F, dF, 1500, 451)[1]))
            if star != 38.0:
                continue

            def full(l):
                x = np.linspace(0, np.pi / 2, 20001)[:-1]
                on = sum(m / (2 * math.pi * hh * hh) * np.trapezoid(np.exp(-l * np.tan(x) / hh) * np.sin(x), x) * 2 * math.pi * l * l for m, hh, _ in d)
                k = (d[0][0] + d[1][0]) / on
                return [(m * k, hh, q) for m, hh, q in d], k
            o = minimize_scalar(lambda q: float(np.sum(((curve(full(q)[0], q, F, dF, E['R'][pick]) - E['V'][pick]) / s) ** 2)), bounds=(2.5, 40), method='bounded', options=dict(xatol=0.02))
            h = G * mt / (299792.458 * o.x ** 2) * 1000
            p('      masses restored (densities times %.2f): l = %.2f kpc, rms %.1f km/s; GM/(c l^2) = %.1f km/s/Mpc, k = %.1f'
              % (full(o.x)[1], o.x, math.sqrt(np.mean((curve(full(o.x)[0], o.x, F, dF, E['R']) - E['V']) ** 2)), h, 70 / h))


_N = np.arange(1, 4001)


def nu_closed(x):
    """A point mass in flat space whose normal direction closes at P: g = nu(x) g_N with x = g_N/a and a = 4GM/P^2;
    nu = sum over all integers n of (1 + 4 n^2 x)^(-3/2)."""
    x = np.atleast_1d(np.asarray(x, float))
    y = (_N[-1] + 0.5) * 2 * np.sqrt(x)
    return 1 + np.array([2 * np.sum((1 + 4 * _N ** 2 * q) ** -1.5) for q in x]) + (1 - y / np.sqrt(1 + y * y)) / np.sqrt(x)


def sparc(p, data):
    gals = M.load(data)
    cal, fc = [g for g in gals if g['calib']], [g for g in gals if g['ntrain'] is not None]
    nm = np.array([g['name'] for g in cal])
    for ups in (0.5, 0.7):
        mass = lambda g: 1.33 * g['MHI'] * 1e9 + ups * (g['L36'] * 1e9 - g['Lb'] + 1.4 * g['Lb'])
        y = np.array([math.log10(g['Vf'] ** 4 / (G * mass(g))) for g in cal])
        out = {k: {} for k in ('empirical function', 'leaf, point law F3', 'normal closed at P', 'extruded partner at a shared centre')}
        for g in fc:
            a, R, j = 10 ** y[nm != g['name']].mean(), g['R'], g['ntrain']
            b = g['Vgas'] * np.abs(g['Vgas']) + ups * g['Vdisk'] * np.abs(g['Vdisk']) + 1.4 * ups * g['Vbul'] * np.abs(g['Vbul'])
            pos = b > 0
            for k, nu in (('empirical function', M.nu_rar), ('leaf, point law F3', M.nu_leaf), ('normal closed at P', nu_closed)):
                v = np.zeros_like(b)
                v[pos] = np.sqrt(nu(b[pos] / R[pos] / a) * b[pos])
                out[k][g['name']] = v[j:] - g['V'][j:]
            v = np.sqrt(np.clip(b + math.sqrt(G * mass(g) * a), 0, None))                 # the partner alone would give v^4 = G M a at every radius
            out['extruded partner at a shared centre'][g['name']] = v[j:] - g['V'][j:]
        p('  withheld outer speeds, radius by radius, stellar ratio %.1f: %s' % (ups, '; '.join('%s %.2f km/s' % (k, M.pooled(v)) for k, v in out.items())))
    p('  the function of the closed normal: nu(1) = %.4f, nu sqrt(x) at 1e-4 = %.5f' % (nu_closed(1.0)[0], nu_closed(1e-4)[0] * 1e-2))

# ------------------------------------------------------------------------------------------------------------- D


def halves(p):
    """The two halves w +- iK of a spacetime's transport along a leaf with a flat triad or to first order: the matrix
    M_ci = (1/2) eps_cab F^i_ab of the curvature F^i = dA^i + (1/2) eps_ijk A^j ^ A^k."""
    x = sp.symbols('x0:3', real=True)
    eps = lambda a, b, c: sp.Rational((a - b) * (b - c) * (c - a), 2)

    def matrix(A, first=False):
        f = lambda i, a, b: sp.diff(A[i, b], x[a]) - sp.diff(A[i, a], x[b]) + (0 if first else sum(eps(i, j, k) * A[j, a] * A[k, b] for j in range(3) for k in range(3)))
        return sp.Matrix(3, 3, lambda c, i: sum(eps(c, a, b) * f(i, a, b) for a in range(3) for b in range(3)) / 2)
    m, H = sp.Rational(1, 3), sp.Rational(1, 5)
    r = sp.sqrt(sum(q * q for q in x))
    at = {x[0]: sp.Rational(3, 5), x[1]: sp.Rational(-7, 5), x[2]: sp.Rational(4, 5)}
    K = sp.sqrt(2 * m / r ** 3) * (sp.eye(3) - sp.Rational(3, 2) * sp.Matrix(3, 3, lambda i, j: x[i] * x[j] / r ** 2))      # flat slices of Schwarzschild
    M1 = matrix(sp.I * K).subs(at)
    tidal = (m / r ** 3 * (sp.eye(3) - 3 * sp.Matrix(3, 3, lambda i, j: x[i] * x[j] / r ** 2))).subs(at)
    size = lambda Q: float(max(abs(sp.N(q)) for q in Q))
    M2 = matrix(sp.I * H * sp.eye(3))                                                                                          # flat slices of de Sitter
    p('  halves of the transport, Schwarzschild on flat slices: antisymmetric part %.0e, trace %.0e, minus the tidal tensor %.0e; de Sitter: trace %.2f = -3H^2'
      % (size(M1 - M1.T), abs(sp.N(M1.trace())), size(M1 - tidal), float(M2.trace())))
    t, w = sp.symbols('t w', positive=True)
    for sgn, lab in ((1, 'right'), (-1, 'left')):                                          # h = e exp(iw(z-t)), circular, travelling along x2
        e = sp.Matrix([[1, sgn * sp.I, 0], [sgn * sp.I, -1, 0], [0, 0, 0]])
        h = e * sp.exp(sp.I * w * (x[2] - t))
        om = sp.Matrix(3, 3, lambda i, a: sum(eps(i, b, c) * sp.diff(h[c, a], x[b]) for b in range(3) for c in range(3)) / 2)      # first order, triad 1 + h/2
        th = lambda b, i: h[b, i] / 2
        tors = max(abs(sp.N((sp.diff(th(b, i), x[a]) - sp.diff(th(a, i), x[b]) + sum(eps(i, j, k) * (om[j, a] * (1 if k == b else 0) - om[j, b] * (1 if k == a else 0)) for j in range(3) for k in range(3))).subs({w: 1.3, t: 0.2, x[0]: 0.1, x[1]: 0.4, x[2]: 0.7})))
                   for i in range(3) for a in range(3) for b in range(3))
        KK = -sp.diff(h, t) / 2
        out = [matrix(om + q * sp.I * KK, True).subs({w: 1.3, t: 0.2, x[0]: 0.1, x[1]: 0.4, x[2]: 0.7}) for q in (1, -1)]
        p('  a plane wave of positive frequency, %s circular: curvature of the two halves %s (torsion %.0e, traces %.0e)' % (
            lab, ' and '.join('%.3f' % size(q) for q in out), tors, max(abs(sp.N(q.trace())) for q in out)))


def lanes(p):
    eps = lambda a, b, c: int((a - b) * (b - c) * (c - a) / 2)
    br = lambda X, Y: [2 * sum(eps(i, j, k) * X[i] * Y[j] for i in range(3) for j in range(3)) for k in range(3)]
    X, Y, W = (sp.symbols(q + '0:3') for q in 'xyz')
    dot = lambda a, b: sum(s * t for s, t in zip(a, b))
    A = lambda U, V: [sp.Rational(1, 2) * c for c in br(U, V)]
    zero = lambda a, b: all(sp.expand(s - t) == 0 for s, t in zip(a, b))
    rs = [dot(Y, W) * X[i] - dot(X, W) * Y[i] for i in range(3)]
    ok1 = zero([-c / 4 for c in br(br(X, Y), W)], rs)
    ok2 = zero([t - s for s, t in zip(A(X, A(Y, W)), A(Y, A(X, W)))], rs)
    p('  round sphere: R(X,Y)Z = -[[X,Y],Z]/4 is %s, and = -[A_X,A_Y]Z with A half the separation of the lanes is %s' % (ok1, ok2))
    u, v = sp.symbols('u v')
    Rz = lambda t: sp.Matrix([[sp.cos(t), -sp.sin(t), 0], [sp.sin(t), sp.cos(t), 0], [0, 0, 1]])
    Rx = lambda t: sp.Matrix([[1, 0, 0], [0, sp.cos(t), -sp.sin(t)], [0, sp.sin(t), sp.cos(t)]])
    g1, g2 = Rz(u + 2 * v) * Rx(u * v) * Rz(sp.sin(u)), Rz(v ** 2) * Rx(u - v) * Rz(3 * u)
    w1, w2 = [g1.T * g1.diff(s) for s in (u, v)], [g2.T * g2.diff(s) for s in (u, v)]
    m, h = [(s + t) / 2 for s, t in zip(w1, w2)], [(s - t) / 2 for s, t in zip(w1, w2)]
    num = lambda Q: np.abs(np.array(sp.N(Q.subs({u: 0.37, v: -0.81})), float)).max()
    p('  any two flat connections: |R(mean) + A^A| = %.0e, |d_mean A| = %.0e, with |R(mean)| = %.2f' % (
        num(m[1].diff(u) - m[0].diff(v) + m[0] * m[1] - m[1] * m[0] + h[0] * h[1] - h[1] * h[0]),
        num(h[1].diff(u) - h[0].diff(v) + m[0] * h[1] - h[1] * m[0] - m[1] * h[0] + h[0] * m[1]), num(m[1].diff(u) - m[0].diff(v) + m[0] * m[1] - m[1] * m[0])))
    # the lanes turn by -s and +s about a light path, relative to parallel transport in the round sphere (unit quaternions)
    I2 = np.eye(2)
    sig = [np.array(q, complex) for q in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
    quat = lambda y: sum(-1j * c * q for c, q in zip(y, sig))
    ex = lambda y, t: math.cos(t) * I2 + math.sin(t) * quat(y)
    vec = lambda q: np.array([(1j * np.trace(q @ t)).real / 2 for t in sig])
    rng, bad = np.random.default_rng(7), 0.0
    for _ in range(50):
        y, w = rng.normal(size=3), rng.normal(size=3)
        y /= np.linalg.norm(y)
        w -= (w @ y) * y
        t = rng.uniform(0, 3)
        par = ex(y, t / 2) @ quat(w) @ ex(y, t / 2)                                      # parallel: its derivative is normal to the sphere
        d = (ex(y, (t + 1e-5) / 2) @ quat(w) @ ex(y, (t + 1e-5) / 2) - ex(y, (t - 1e-5) / 2) @ quat(w) @ ex(y, (t - 1e-5) / 2)) / 2e-5
        turn = lambda g: math.cos(g) * w + math.sin(g) * np.cross(y, w)
        bad = max(bad, np.abs(d).max(), np.abs(vec(ex(y, -t) @ par) - turn(-t)).max(), np.abs(vec(par @ ex(y, -t)) - turn(t)).max())
    p('  the two lanes turn by -s/l and +s/l about a light path of length s relative to parallel transport: %.0e' % bad)
    halves(p)
    n = 2 * math.pi * 23.77 * 3.0856775814913673e19 / 3e6
    p('  static leaf of 23.8 kpc, light n c/l and gravitational waves sqrt(n^2-1) c/l: at a wavelength of 3000 km n = %.1e, group speeds differ by %.0e, and half a circuit falls short by the phase %.0e' % (n, 0.5 / n ** 2, math.pi / 2 / n))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--data', default=os.path.join(HERE, 'data'))
    a = ap.parse_args(argv)
    print('A. rays, events and the normal (largest errors)')
    lifts(print)
    print('\nB. a galaxy extruded along the hidden direction')
    extruded(print, a.data)
    print('\nC. does gravity see the normal? K_z/(2 pi G) at 1.1 kpc near the Sun, measured 68 +- 4 Msun/pc^2')
    vertical(print)
    sky(print)
    print('  the leaf of the Milky Way with this visible matter held fixed and its radius alone fitted to the rotation curve')
    own_leaf(print, a.data)
    sparc(print, a.data)
    print('\nD. two lanes and a gravitational wave')
    lanes(print)


if __name__ == '__main__':
    main()
