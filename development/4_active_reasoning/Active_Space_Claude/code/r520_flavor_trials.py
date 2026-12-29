#!/usr/bin/env python3
"""r520_flavor_trials.py -- the trials on flavor of rounds R1507 and R1508, with their equations (not used in any paper).

Three equally weighted groups of records with one diagonal.  For an edge e = 12, 23, 31 the entries of the three unit-diagonal
matrices are  z_0 = h, z_1 = -h/2 - i k, z_2 = -h/2 + i k  (h, k real; the third group is the mirror image of the second), and the
comparison in the cycle is  K_e = -h^2/4 - k^2/3 + i h k.
Target: T = V diag(d) V^dagger with the CKM matrix V(delta) and d the masses of d, s, b; its edges are T_ij/sqrt(T_ii T_jj).
Equations: |K_e| = |edge_e| (three), arg K12 K23 K31 = arg of the target's product (one), and
  recipe 1 (ChatGPT): h_31 = 0,  det C_0 = det C_1,  B_0 = B_1          seven equations for h, k, delta
  recipe 2 (stricter): det C_0 = 0,  det C_1 = 0,  B_0 = B_1            each group is a pair of null lines
with B = tr Y^2/2 for Y = sqrt(D) C sqrt(D) J, D = diag(x, 1-x, 1), x = 0.694687 from the charged leptons.
Solutions are found by SciPy's root from random starts and listed with their residuals.  A list from random starts is not a proof
that it is complete.
"""
import sys, math
import numpy as np
from scipy.optimize import root
X = .694687; w = np.exp(2j * np.pi / 3)
def V(s, d, col=None):
    s12, s23, s13 = s; c12, c23, c13 = (math.sqrt(1 - a * a) for a in s); p = np.exp(1j * d)
    return np.array([[c12 * c13, s12 * c13, s13 / p], [-s12 * c23 - c12 * s23 * s13 * p, c12 * c23 - s12 * s23 * s13 * p, s23 * c13],
                     [s12 * s23 - c12 * c23 * s13 * p, -c12 * s23 - s12 * c23 * s13 * p, c23 * c13]])
def target(d, m, s):
    U = V(s, d); T = U @ np.diag(m) @ U.conj().T; g = np.sqrt(np.diag(T).real); E = T / np.outer(g, g); z = np.array([E[0, 1], E[1, 2], E[2, 0]]); return np.abs(z), np.angle(z.prod())
def groups(v): h, k = v[:3], v[3:6]; return h + 0j, -h / 2 - 1j * k, -h / 2 + 1j * k
det = lambda z: 1 - (np.abs(z)**2).sum() + 2 * z.prod().real
B = lambda z: abs(z[0])**2 * X * (1 - X) - abs(z[1])**2 * (1 - X) - abs(z[2])**2 * X
def mat(z): C = np.eye(3, dtype=complex); C[0, 1], C[1, 2], C[2, 0] = z; C[1, 0], C[2, 1], C[0, 2] = z.conj(); return C
def eqs(v, m, s, recipe):
    h, k = v[:3], v[3:6]; K = -h * h / 4 - k * k / 3 + 1j * h * k; E, ph = target(v[6], m, s); z = groups(v); P = K.prod() * np.exp(-1j * ph)
    a = [*(np.abs(K) - E), math.atan2(P.imag, P.real)]
    return np.array(a + ([h[2], det(z[0]) - det(z[1]), B(z[0]) - B(z[1])] if recipe == 1 else [det(z[0]), det(z[1]), B(z[0]) - B(z[1])]))
def solve(m, s, recipe, tries, seed):
    g = np.random.default_rng(seed); out = {}
    for _ in range(tries):
        r = root(eqs, np.r_[g.uniform(-1, 1, 6), g.uniform(-np.pi, np.pi)], args=(m, s, recipe), tol=1e-13)
        res = np.abs(eqs(r.x, m, s, recipe)).max()
        if res > 1e-9: continue
        d = math.degrees(math.atan2(math.sin(r.x[6]), math.cos(r.x[6]))); key = (round(d, 3), *np.round(np.abs(r.x[:6]), 4))
        ev = min(np.linalg.eigvalsh(mat(z))[0] for z in groups(r.x))
        if key not in out or res < out[key][0]: out[key] = (res, ev, r.x)
    return out
if __name__ == '__main__':
    ckm, dn = (.22501, .04183, .003732), (2.67, 53.16, 2839.)
    for recipe, name in ((1, 'recipe 1, no 31 edge, equal spectra'), (2, 'recipe 2, each group a pair of null lines')):
        sets = [solve(dn, ckm, recipe, 700, sd) for sd in (1, 2)]; al = {**sets[0], **sets[1]}
        pos = sorted({abs(k[0]) for k, v in al.items() if v[1] > -1e-8})
        print('%s\n  |delta| of positive solutions (degrees): %s\n  positive ones per seed: %s; largest residual %.0e' % (name, pos, [sum(v[1] > -1e-8 for v in S.values()) for S in sets], max(v[0] for v in al.values())))
        for k, (res, ev, x) in sorted(al.items()):
            if k[0] > 0 and ev > -1e-8: print('   delta %.3f  h %s  k %s  least eigenvalue %.1e  residual %.0e' % (k[0], np.round(x[:3], 5), np.round(x[3:6], 5), ev, res))
    # neutrinos: ChatGPT's two necessary conditions for a missing edge, on a fine grid (its interval certificate proves the exclusion)
    print('neutrinos, NuFIT 6.0 normal ordering: a missing edge needs |arg| >= 60 degrees and a least normalized edge <= 1/3')
    for tag, s2, atm in (('IC19', (.307, .561, .02195), 2534.), ('IC24', (.308, .470, .02215), 2513.)):
        best = 9.
        for m1 in np.r_[0, np.geomspace(1e-3, 1e5, 400)]:
            m = np.sqrt(m1**2 + np.array([0, 74.9, atm]))
            for d in np.linspace(0, np.pi, 181):
                E, ph = target(d, m - 0, np.sqrt(s2)); best = min(best, max(60 / max(abs(math.degrees(ph)), 1e-9), 3 * E.min()))
        print('  %s: least violation over masses and phases, as a factor: %.3f (above 1 means that no point meets both)' % (tag, best))
