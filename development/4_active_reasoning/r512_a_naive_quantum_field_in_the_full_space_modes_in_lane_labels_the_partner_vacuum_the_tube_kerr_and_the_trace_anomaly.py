#!/usr/bin/env python3
"""r512 -- a naive quantum field in the full space, for inferential clues only (Entry 840): mode operators in the lanes' labels, the
vacuum energy and Law I(a)'s quotient, the doubled leaf as the arena of analytic continuation, Kerr's horizon and ergosurface and the
thermal identification as an ortho translation, and the trace anomaly on the leaf.
NumPy and SciPy only; seeded generator; residual prints against fixed bounds; no printed time.

Sections:
  1. Operators on the leaf: the conformally coupled scalar on the Einstein static universe R x S^3 (radius 1) has modes on the degree
     n - 1 harmonics, frequency n, and those harmonics are V_j x V_j under the two lanes (j = (n-1)/2, equal left and right Casimirs):
     a_{n, mL, mR} carries one quantum number from each chirality.  The partner x -> -x acts on them as (-1)^(n-1).
  2. The vacuum: the regularized Casimir energy on S^3 is 1/240 (a traceless radiation stress); on Law I(a)'s quotient RP^3 it is -7/240 for a
     field even across the identification and +1/30 for an odd one -- not half of 1/240: the vacuum stress does not descend with Law I(b)'s
     factor one half, and how the field crosses the partner (the archive's charge-conjugation question) decides it.
  3. The doubled leaf as the arena of analytic continuation: on the complexified block C^4 = J0 + iJ0, F(z) = 1/(4 pi^2 det z) is holomorphic
     off the complex null cone; on the Euclidean form E it is the Schwinger function 1/(4 pi^2 |x|^2); it solves the (4,4) ultrahyperbolic
     equation of G = Re det; it has no zeros on the tube x - iy, y future-timelike, whose boundary value is the Wightman function; positive-
     frequency modes decay into that tube; and it is even under the partner -1 (Jost's strong reflection).
  4. Kerr: the horizon generator chi = d_t + Omega_H d_phi is null on the horizon, d_t on the ergosurface; inside the ergoregion only co-rotating
     timelike directions exist, the window closing on Omega_H at the horizon; -g(chi, chi) = kappa^2 rho^2 near the horizon, so the Euclidean
     section is regular only with period 2 pi/kappa in imaginary time along chi: the thermal identification (t, phi) -> (t + i beta,
     phi + i beta Omega_H) is a translation in the doubled leaf's ortho time-azimuth plane along the horizon generator.
  5. The trace anomaly: <T> = (c W^2 - a E4)/(16 pi^2) + (scheme term in box R); on the leaf W = 0 and E4 = 0, so the trace vanishes and the
     Casimir stress is traceless; on a Kerr (Ricci-flat) leaf <T> = (c - a) K/(16 pi^2) with K the Kretschmann scalar, checked from the metric.
"""
import itertools
import numpy as np
from scipy.linalg import null_space

rng = np.random.default_rng(512)
NPASS = [0, 0]


def check(name, ok, detail=''):
    NPASS[1] += 1
    NPASS[0] += bool(ok)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('  ' + detail) if detail else ''))


def hdr(s):
    print('\n' + s)


def cap(x, e):
    return ('below 1e%d' % e) if abs(x) < 10.0 ** e else '%.3g' % x


def r6(x):
    return float(np.round(x, 6)) + 0.0


s1 = np.array([[0, 1], [1, 0]], complex); s2 = np.array([[0, -1j], [1j, 0]], complex); s3 = np.array([[1, 0], [0, -1]], complex)
I2 = np.eye(2, dtype=complex)
E = [-1j * s for s in (s1, s2, s3)]
Q = [I2] + E
ip = lambda A, B: (-0.5 * np.trace(A @ B)).real
print('r512 -- a naive quantum field in the full space: modes in lane labels, the partner vacuum, the tube, Kerr and the trace anomaly')

# =================================================================================================== 1
hdr('1. Operators on the leaf, in the lanes\' labels')


def mult_matrix(left, a):
    M = np.zeros((4, 4))
    for j in range(4):
        prod = (E[a] @ Q[j]) if left else (Q[j] @ E[a])
        M[:, j] = [(0.5 * np.trace(prod)).real] + [ip(prod, Q[i]) for i in range(1, 4)]
    return M


def monomials(k):
    return [m for m in itertools.product(range(k + 1), repeat=4) if sum(m) == k]


def derivation(Mv, k):
    mons = monomials(k); idx = {m: i for i, m in enumerate(mons)}
    D = np.zeros((len(mons), len(mons)))
    for col, m in enumerate(mons):
        for i in range(4):
            if m[i] == 0:
                continue
            for j in range(4):
                if Mv[i, j] == 0:
                    continue
                mm = list(m); mm[i] -= 1; mm[j] += 1
                D[idx[tuple(mm)], col] += Mv[i, j] * m[i]
    return D


def laplacian(k):
    mons, low = monomials(k), {m: i for i, m in enumerate(monomials(k - 2))}
    L_ = np.zeros((len(low), len(mons)))
    for col, m in enumerate(mons):
        for i in range(4):
            if m[i] >= 2:
                mm = list(m); mm[i] -= 2
                L_[low[tuple(mm)], col] += m[i] * (m[i] - 1)
    return L_


rows1 = []
ok1 = True
for n in range(1, 6):
    k = n - 1
    Hb = np.eye(len(monomials(k))) if k < 2 else null_space(laplacian(k))
    XL = [np.linalg.lstsq(Hb, derivation(mult_matrix(False, a), k) @ Hb, rcond=None)[0] for a in range(3)]
    XR = [np.linalg.lstsq(Hb, derivation(mult_matrix(True, a), k) @ Hb, rcond=None)[0] for a in range(3)]
    lap = -sum(x @ x for x in XL)                                  # minus the Laplacian of S^3 on degree-k harmonics
    casL = -0.25 * sum(x @ x for x in XL); casR = -0.25 * sum(x @ x for x in XR)
    j = (n - 1) / 2
    comm = max(np.abs(XL[a] @ XR[b] - XR[b] @ XL[a]).max() for a in range(3) for b in range(3))
    ok1 &= (Hb.shape[1] == n * n and np.abs(lap - (n * n - 1) * np.eye(n * n)).max() < 1e-9
            and np.abs(casL - j * (j + 1) * np.eye(n * n)).max() < 1e-9 and np.abs(casR - j * (j + 1) * np.eye(n * n)).max() < 1e-9
            and comm < 1e-9)
    rows1.append('n = %d: %d modes = (2j+1)^2 with j = %s for each lane; -Laplacian + 1 = %d = n^2; parity under the partner %+d'
                 % (n, Hb.shape[1], ('%d' % j) if j == int(j) else ('%d/2' % (2 * j)), n * n, (-1) ** (n - 1)))
for rw in rows1:
    print('     ' + rw)
check('the conformally coupled scalar on the Einstein static universe (radius 1, -Laplacian + R/6 = -Laplacian + 1) has frequency n on the '
      'degree n - 1 harmonics, n^2 of them; there the two lanes\' fields commute and have equal Casimirs j(j+1), j = (n-1)/2, so the modes are '
      'V_j x V_j: the field is phi = sum over n, mL, mR of (a e^{-int} Y + h.c.)/sqrt(2n), one magnetic number from each chirality, and Law I(a)\'s '
      'partner x -> -x acts on the n-th level as (-1)^(n-1)', ok1)

# =================================================================================================== 2
hdr('2. The vacuum energy, and Law I(a)\'s quotient')


import math


def finite_part(sel):
    epss = (0.1, 0.05, 0.025)
    vals = []
    for eps in epss:
        nmax = int(60 / eps)
        ns = np.arange(1, nmax + 1, dtype=float)
        mask = sel(ns)
        S = math.fsum(((ns[mask] ** 3) * np.exp(-eps * ns[mask])).tolist())
        lead = 6 / eps ** 4 * (1.0 if sel(np.array([1.0, 2.0])).all() else 0.5)
        vals.append(S - lead)
    A = np.array([[1.0, e ** 2, e ** 4] for e in epss])
    return np.linalg.solve(A, np.array(vals))[0]                   # Richardson: removes the eps^2 and eps^4 terms


fp_all = finite_part(lambda ns: np.ones_like(ns, bool))
fp_odd = finite_part(lambda ns: (ns % 2) == 1)
fp_even = finite_part(lambda ns: (ns % 2) == 0)
E_s3, E_odd, E_even = fp_all / 2, fp_odd / 2, fp_even / 2
check('the regularized vacuum energy, (1/2) sum of n x n^2, has finite part zeta(-3)/2 = 1/240 on S^3 (computed %.6f); on Law I(a)\'s quotient '
      'RP^3 only the levels even under the partner survive for a field even across the identification (n odd), giving %.6f = -7/240, and '
      'only the odd ones for a field odd across it, giving %.6f = 1/30 -- together the cover\'s 1/240, but neither is half of it (%.6f): the '
      'vacuum stress does not descend with Law I(b)\'s factor one half, and how the field crosses the partner decides its sign and size'
      % (r6(E_s3), r6(E_odd), r6(E_even), r6(E_s3 / 2)),
      abs(E_s3 - 1 / 240) < 1e-8 and abs(E_odd + 7 / 240) < 1e-8 and abs(E_even - 1 / 30) < 1e-8 and abs(E_odd + E_even - E_s3) < 1e-9)
rho = E_s3 / (2 * np.pi ** 2)
check('on the leaf the Casimir stress is radiation-like: energy density %.8f = 1/(480 pi^2) per l^4, pressure a third of it, trace zero -- '
      'consistent with the vanishing trace anomaly of section 5' % rho, abs(rho - 1 / (480 * np.pi ** 2)) < 1e-9)

# =================================================================================================== 3
hdr('3. The doubled leaf as the arena of analytic continuation')
eta = np.diag([1.0, 1.0, 1.0, -1.0])                                 # det of the block on (a, b, N, M)
detz = lambda z: z @ eta @ z
F = lambda z: 1 / (4 * np.pi ** 2 * detz(z))
e3a = 0.0
for _ in range(20):
    x = rng.normal(size=4)
    zE = np.array([x[0], x[1], x[2], 1j * x[3]])                     # the Euclidean form: M = i tau
    e3a = max(e3a, abs(F(zE) - 1 / (4 * np.pi ** 2 * (x @ x))))
def box_G(fun, x, y, h=1e-3):
    tot = 0.0
    for j in range(4):
        for sgn, vecx in ((1, True), (-1, False)):
            dvec = np.zeros(4); dvec[j] = h
            if vecx:
                f2 = (fun(x + dvec, y) - 2 * fun(x, y) + fun(x - dvec, y)) / h ** 2
            else:
                f2 = (fun(x, y + dvec) - 2 * fun(x, y) + fun(x, y - dvec)) / h ** 2
            tot += eta[j, j] * sgn * f2
    return tot
e3b = 0.0
for _ in range(10):
    x, y = rng.normal(size=4), rng.normal(size=4) * 0.3
    if abs(detz(x + 1j * y)) < 0.3:
        continue
    reF = lambda xx, yy: F(xx + 1j * yy).real
    imF = lambda xx, yy: F(xx + 1j * yy).imag
    scale = abs(F(x + 1j * y)) / (abs(detz(x + 1j * y)) / (x @ x + y @ y))
    e3b = max(e3b, abs(box_G(reF, x, y)) / scale, abs(box_G(imF, x, y)) / scale)
mindet = np.inf
for _ in range(4000):
    x = rng.normal(size=4) * rng.uniform(0.1, 3)
    yv = rng.normal(size=3); ym = np.linalg.norm(yv) * rng.uniform(1.001, 3) + 1e-3
    y = np.r_[yv, ym]
    mindet = min(mindet, abs(detz(x - 1j * y)) / (x @ x + y @ y))
dec = 0.0
for _ in range(200):
    kv = rng.normal(size=3); k = np.r_[kv, np.linalg.norm(kv) * rng.uniform(1.0, 2.0)]
    yv = rng.normal(size=3); y = np.r_[yv, np.linalg.norm(yv) * rng.uniform(1.0, 2.0)]
    phase = np.exp(1j * (k @ eta @ (rng.normal(size=4) - 1j * y)))      # e^{i k.z}: positive frequency, z in the tube
    dec = max(dec, abs(phase))
par = max(abs(F(-z) - F(z)) for z in (rng.normal(size=4) + 1j * rng.normal(size=4) for _ in range(20)))
check('on the complexified block, F(z) = 1/(4 pi^2 det z) is holomorphic off the complex null cone; on the Euclidean form E (M = i tau) it is '
      'the Schwinger function 1/(4 pi^2 |x|^2) (residual %s); its real and imaginary parts solve the (4,4) ultrahyperbolic wave equation of '
      'G = Re det (finite differences, relative %s); it has no zeros on the tube z = x - iy with y future-timelike (smallest normalized |det| '
      '%.3f in 4000 samples), whose boundary value is the Wightman function; positive-frequency modes are bounded there (largest modulus %.6f): '
      'the spectral condition is holomorphy into the ortho; and F(-z) = F(z), Jost\'s strong reflection, the partner of r509' %
      (cap(e3a, -14), cap(e3b, -5), mindet, r6(dec)),
      e3a < 1e-14 and e3b < 1e-5 and mindet > 1e-4 and dec <= 1.0 and par < 1e-12)

# =================================================================================================== 4
hdr('4. Kerr: horizon, ergosurface and the thermal identification')
Mk, ak = 1.0, 0.7
rp, rm = Mk + np.sqrt(Mk ** 2 - ak ** 2), Mk - np.sqrt(Mk ** 2 - ak ** 2)
OmH = ak / (rp ** 2 + ak ** 2); kap = (rp - rm) / (2 * (rp ** 2 + ak ** 2))


def kerr(r, th):
    Sg = r * r + ak * ak * np.cos(th) ** 2; De = r * r - 2 * Mk * r + ak * ak; sn2 = np.sin(th) ** 2
    g = np.zeros((4, 4))
    g[0, 0] = -(1 - 2 * Mk * r / Sg); g[0, 3] = g[3, 0] = -2 * Mk * ak * r * sn2 / Sg
    g[3, 3] = (r * r + ak * ak + 2 * Mk * ak * ak * r * sn2 / Sg) * sn2
    g[1, 1] = Sg / De; g[2, 2] = Sg
    return g


chi_norm = lambda r, th: (lambda g: g[0, 0] + 2 * OmH * g[0, 3] + OmH ** 2 * g[3, 3])(kerr(r, th))
hz = max(abs(chi_norm(rp + 1e-9, th)) for th in np.linspace(0.2, 1.5, 7))
erg = max(abs(kerr(Mk + np.sqrt(Mk ** 2 - ak ** 2 * np.cos(th) ** 2), th)[0, 0]) for th in np.linspace(0.2, 1.5, 7))
rows4 = []
win_ok = True
for r in (rp + 1e-6, 1.80, 1.95, 2.05):
    g = kerr(r, np.pi / 2)
    disc = g[0, 3] ** 2 - g[0, 0] * g[3, 3]
    om_m, om_p = (-g[0, 3] - np.sqrt(disc)) / g[3, 3], (-g[0, 3] + np.sqrt(disc)) / g[3, 3]
    rows4.append('r = %.6f: timelike rotation rates %.6f < Omega < %.6f' % (r, r6(om_m), r6(om_p)))
    if r < 2.0:
        win_ok &= om_m > 0
    else:
        win_ok &= om_m < 0 < om_p
win_ok &= abs((lambda g: (-g[0, 3] - np.sqrt(g[0, 3] ** 2 - g[0, 0] * g[3, 3])) / g[3, 3])(kerr(rp + 1e-10, np.pi / 2)) - OmH) < 1e-4
for rw in rows4:
    print('     ' + rw)
xg, wg = np.polynomial.legendre.leggauss(40)
def proper(r, th=np.pi / 2):
    sm = np.sqrt(r - rp)
    s = 0.5 * sm * (xg + 1); w = 0.5 * sm * wg
    Sg = (rp + s * s) ** 2 + ak ** 2 * np.cos(th) ** 2
    return np.sum(w * 2 * np.sqrt(Sg) / np.sqrt(rp + s * s - rm))
ratio = [np.sqrt(-chi_norm(rp + d, np.pi / 2)) / proper(rp + d) for d in (4e-4, 1e-4)]
rh2 = [proper(rp + d) ** 2 for d in (4e-4, 1e-4)]
kap_num = ratio[1] + (ratio[1] - ratio[0]) * rh2[1] / (rh2[0] - rh2[1])
check('Kerr (M = 1, a = 0.7): the horizon generator chi = d_t + Omega_H d_phi is null on the horizon r+ = %.6f (residual %s), d_t on the '
      'ergosurface (residual %s); inside the ergoregion only co-rotating directions are timelike, the window of rates closing on Omega_H = %.6f '
      'at the horizon and opening past Omega = 0 outside the ergosurface -- the archive\'s finding that there both rows need co-rotating clocks'
      % (r6(rp), cap(hz, -8), cap(erg, -12), r6(OmH)), hz < 1e-8 and erg < 1e-12 and win_ok)
check('near the horizon -g(chi, chi) = kappa^2 rho^2 in the proper distance rho (kappa from the metric %.6f against (r+ - r-)/(2(r+^2 + a^2)) = %.6f), '
      'so the Euclidean section is regular only with period beta = 2 pi/kappa = %.6f in imaginary time along chi: T_H = %.6f.  The thermal '
      'identification (t, phi) -> (t + i beta, phi + i beta Omega_H) is an imaginary translation along the horizon generator, i.e. a '
      'translation in the doubled leaf\'s ortho time-azimuth plane in the direction (1, Omega_H) -- the ortho partner of the clock that the '
      'ergoregion forces' % (r6(kap_num), r6(kap), r6(2 * np.pi / kap), r6(kap / (2 * np.pi))), abs(kap_num - kap) < 1e-6)

# =================================================================================================== 5
hdr('5. The trace anomaly')
coef = {'real scalar': (1 / 360, 1 / 120), 'Weyl fermion': (11 / 720, 1 / 40), 'Dirac fermion': (11 / 360, 1 / 20), 'Maxwell field': (31 / 180, 1 / 10)}
for nm, (a_, c_) in coef.items():
    print('     %s: a = %.6f, c = %.6f, c - a = %.6f' % (nm, r6(a_), r6(c_), r6(c_ - a_)))
# the leaf R x S^3: Riemann of S^3 (unit) in an orthonormal frame, time flat
Rm = np.zeros((4, 4, 4, 4))
for i in range(1, 4):
    for j in range(1, 4):
        if i != j:
            Rm[i, j, i, j] = 1.0; Rm[i, j, j, i] = -1.0
gE = np.diag([-1.0, 1, 1, 1])
Ric = np.einsum('acbd,cd->ab', Rm, gE); Rs = np.einsum('ab,ab->', Ric, gE)
Riem2 = np.einsum('abcd,abcd->', Rm, Rm); Ric2 = np.einsum('ab,ab->', Ric, Ric)
E4 = Riem2 - 4 * Ric2 + Rs ** 2; W2 = Riem2 - 2 * Ric2 + Rs ** 2 / 3
check('on the leaf R x S^3: Riem^2 = %.1f, Ric^2 = %.1f, R^2 = %.1f, so the Euler density E4 = %.1f and the Weyl square W^2 = %.1f, and R is '
      'constant: <T> = (c W^2 - a E4)/(16 pi^2) + (box R term) = 0 for every field -- the leaf is anomaly-free, its vacuum stress the traceless '
      'Casimir radiation of section 2' % (r6(Riem2), r6(Ric2), r6(Rs ** 2), r6(E4), r6(W2)),
      abs(E4) < 1e-12 and abs(W2) < 1e-12 and abs(Rs - 6) < 1e-12)


def christoffel(x, h=1e-5):
    g = kerr(x[1], x[2]); gi = np.linalg.inv(g)
    dg = np.zeros((4, 4, 4))
    for c in (1, 2):
        xp, xm = x.copy(), x.copy(); xp[c] += h; xm[c] -= h
        dg[c] = (kerr(xp[1], xp[2]) - kerr(xm[1], xm[2])) / (2 * h)
    return 0.5 * (np.einsum('ad,bdc->abc', gi, dg) + np.einsum('ad,cdb->abc', gi, dg) - np.einsum('ad,dbc->abc', gi, dg))


def riemann(x, h=1e-4):
    G0 = christoffel(x)
    dG = np.zeros((4, 4, 4, 4))
    for c in (1, 2):
        xp, xm = x.copy(), x.copy(); xp[c] += h; xm[c] -= h
        dG[c] = (christoffel(xp) - christoffel(xm)) / (2 * h)
    return (np.einsum('cadb->abcd', dG) - np.einsum('dacb->abcd', dG) + np.einsum('ace,edb->abcd', G0, G0)
            - np.einsum('ade,ecb->abcd', G0, G0))


Kclosed = lambda r, th: 48 * Mk ** 2 * (r ** 6 - 15 * ak ** 2 * r ** 4 * np.cos(th) ** 2 + 15 * ak ** 4 * r ** 2 * np.cos(th) ** 4
                                        - ak ** 6 * np.cos(th) ** 6) / (r * r + ak * ak * np.cos(th) ** 2) ** 6
rows5 = []
okK = True
for r, th in ((2.6, 0.9), (4.0, 0.3), (1.9, 1.2)):
    x = np.array([0.0, r, th, 0.0])
    Rabcd = riemann(x)
    g = kerr(r, th); gi = np.linalg.inv(g)
    Ricci = np.einsum('abad->bd', Rabcd)
    Rlow = np.einsum('ae,ebcd->abcd', g, Rabcd)
    Rup = np.einsum('abcd,bf,cg,dh->afgh', Rabcd, gi, gi, gi)
    K = np.einsum('abcd,abcd->', Rlow, Rup)
    okK &= np.abs(Ricci).max() < 1e-5 and abs(K - Kclosed(r, th)) < 1e-5 * max(1.0, abs(Kclosed(r, th)))
    rows5.append('r = %.4f, theta = %.2f: Ricci %s, K = %.5f (closed form %.5f), scalar <T> = K/(2880 pi^2) = %.3e'
                 % (r, th, cap(np.abs(Ricci).max(), -5), round(K, 5) + 0.0, round(Kclosed(r, th), 5) + 0.0, K / (2880 * np.pi ** 2)))
for rw in rows5:
    print('     ' + rw)
check('on a Kerr leaf, Ricci-flat (from the metric, by finite differences), E4 = W^2 = K, the Kretschmann scalar, which the metric reproduces '
      'against its closed form (the last point inside the ergoregion); so <T> = (c - a) K/(16 pi^2): K/(2880 pi^2) for a real scalar, '
      '7K/(5760 pi^2) for a Dirac fermion, -13K/(2880 pi^2) for the Maxwell field -- a definite local trace, sourced only by the Weyl curvature '
      'of a deformed leaf', okK)
print('\nchecks passed: %d of %d' % tuple(NPASS))
