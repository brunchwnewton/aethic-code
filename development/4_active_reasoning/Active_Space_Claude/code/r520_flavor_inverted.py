#!/usr/bin/env python3
"""r520_flavor_inverted.py -- the quark recipe on neutrinos for both orderings of their masses (R1509; used in no paper).

The equations are those of r520_flavor_trials.py, recipe 1: three equal groups of records with one diagonal, one comparison
missing in one group (h_e = 0), equal spectra, one relation B.  Here the missing edge may be any of the three.
A. ChatGPT's three necessary conditions for a missing edge of the size p (its review of R1508): the angle of the closed
   product is at least 60 degrees, p <= 1/3, and p12 + p23 + p31 <= 1 + sqrt(p(1-3p)) <= 1 + 1/sqrt(12).  They are tested here
   on random groups and then on random points of the 3-sigma ranges of NuFIT 6.0 (Table 1 of arXiv:2410.05380), with the wider
   of its two sets of ranges.  ChatGPT's interval certificate (R1508-Checks.py) proves the exclusion for the normal ordering.
B. Solutions of the recipe for the inverted ordering at the two best fits, from random starts.
Needs NumPy, SciPy and r520_flavor_trials.py beside it.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import root
import r520_flavor_trials as F
NAME = ('12', '23', '31')
def masses(order, m0, sol, atm): return np.sqrt([m0**2, m0**2 + sol, m0**2 + atm]) if order == 'NO' else np.sqrt([m0**2 + atm - sol, m0**2 + atm, m0**2])   # meV; atm = |Dm^2_31| or |Dm^2_32|
def violation(p, ang):                                                        # least violation over the choice of the missing edge; <= 0: all three conditions can be met
    v = [max((60 - ang) / 60, p[j] - 1 / 3, p.sum() - 1 - math.sqrt(max(p[j] * (1 - 3 * p[j]), 0))) for j in range(3)]; return min(v), int(np.argmin(v))
def eqs(v, m, s, zero):
    h, k = v[:3], v[3:6]; K = -h * h / 4 - k * k / 3 + 1j * h * k; E, ph = F.target(v[6], m, s); z = F.groups(v); P = K.prod() * np.exp(-1j * ph)
    return np.array([*(np.abs(K) - E), math.atan2(P.imag, P.real), h[zero], F.det(z[0]) - F.det(z[1]), F.B(z[0]) - F.B(z[1])])
def solve(m, s, zero, tries, seed):
    g = np.random.default_rng(seed); out = {}
    for _ in range(tries):
        r = root(eqs, np.r_[g.uniform(-1, 1, 6), g.uniform(-np.pi, np.pi)], args=(m, s, zero), tol=1e-12); res = np.abs(eqs(r.x, m, s, zero)).max()
        if res > 1e-9: continue
        out[(round(math.degrees(r.x[6]) % 360, 1), *np.round(np.abs(r.x[:6]), 3))] = min(np.linalg.eigvalsh(F.mat(z))[0] for z in F.groups(r.x))
    return out
if __name__ == '__main__':
    g = np.random.default_rng(1509)
    print('A. The three necessary conditions')
    worst = -9.; n = 0
    while n < 20000:                                                          # random groups with one missing edge: unit diagonals, the third group the mirror image of the second
        h, k = g.uniform(-1, 1, 3), g.uniform(-1, 1, 3); h[g.integers(3)] = 0; v = np.r_[h, k]
        if min(np.linalg.eigvalsh(F.mat(z))[0] for z in F.groups(v)) < 0: continue
        n += 1; K = -h * h / 4 - k * k / 3 + 1j * h * k; worst = max(worst, violation(np.abs(K), abs(math.degrees(np.angle(K.prod()))))[0])
    print('   20000 random positive groups with a missing edge: largest violation %.1e (none above 0 means that the conditions hold)' % worst)
    box = {'NO': ((.275, .345), (.430, .596), (.02023, .02388), (69.2, 80.5), (2451, 2606)), 'IO': ((.275, .345), (.437, .597), (.02053, .02409), (69.2, 80.5), (2421, 2584))}
    for order, name in (('NO', 'normal ordering'), ('IO', 'inverted ordering')):
        lo, hi = np.array(box[order]).T; best = (9., None); ok = 0; N = 60000
        for _ in range(N):
            a, b, c, sol, atm = lo + (hi - lo) * g.random(5); m = masses(order, g.choice([0, 1]) * 10**g.uniform(-1, 3), sol, atm); E, ph = F.target(g.uniform(0, 2 * np.pi), m, np.sqrt([a, b, c])); r = violation(E, abs(math.degrees(ph))); ok += r[0] <= 0; best = min(best, (r[0], E.sum()))
        print('   %s: %d of %d random points of the 3-sigma ranges meet them; least violation %.3f' % (name, ok, N, best[0]))
    print('B. The recipe with the inverted ordering')
    for tag, s2, atm, meas in (('IC19', (.308, .562, .02224), 2510., 'best 285, 3 sigma 201 to 348'), ('IC24', (.308, .550, .02231), 2484., 'best 274, 3 sigma 201 to 335')):
        s = np.sqrt(s2); print('  ', tag, 'measured phase in degrees:', meas)
        for zero in (0, 1): print('      missing', NAME[zero], ': %d solutions from 600 starts at m3 = 0, 20 and 60 meV' % sum(len(solve(masses('IO', m3, 74.9, atm), s, zero, 200, 21)) for m3 in (0., 20., 60.)))
        for m3 in (0., 10., 14., 16., 20., 30., 60., 100.):
            m = masses('IO', m3, 74.9, atm); S = solve(m, s, 2, 60, 5); print('      missing 31, m3 = %5.1f meV, sum of masses %3.0f meV: phases %s, positive ones %s' % (m3, m.sum(), sorted({k[0] for k in S}), sorted({k[0] for k, e in S.items() if e > -1e-9})))
        for half in ((180, 200), (270, 360)):                                 # the least m3 with positive groups
            lo, hi = 10., 25.
            for _ in range(12):
                mid = (lo + hi) / 2; e = max(e for k, e in solve(masses('IO', mid, 74.9, atm), s, 2, 40, 5).items() if half[0] < k[0] < half[1]); lo, hi = (lo, mid) if e >= 0 else (mid, hi)
            S = solve(masses('IO', hi, 74.9, atm), s, 2, 40, 5); print('      positive from m3 = %.1f meV on, with the sum %.0f meV and the phase %s there' % (hi, masses('IO', hi, 74.9, atm).sum(), sorted({k[0] for k in S if half[0] < k[0] < half[1]})))
