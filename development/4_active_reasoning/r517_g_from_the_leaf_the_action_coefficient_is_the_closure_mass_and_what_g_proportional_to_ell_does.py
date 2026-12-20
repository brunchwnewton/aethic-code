#!/usr/bin/env python3
"""r517 -- G from the leaf: the coefficient of the gravitational action is the closure mass, and what G proportional to ell does.
NumPy only; no random input; residuals printed against fixed bounds; no printed time.

Entry 922 proposes to set the coefficient of the leaf's gravitational action, which carries ell/G, equal to a fundamental mass
M_f, so that G = (number) ell c^2/M_f emerges and takes its measured value at the measured ell.  The note on the wider action
(r502) found that PG uses only mu = G M/(c^2 ell), so one dimensional input must remain.  This round checks the coefficient,
compares two readings of 'G follows ell', and records the dimensional bookkeeping that the proposal implies.

Closed minisuperspace, ds^2 = -N^2 dt^2 + a(t)^2 dOmega_3^2, with dust of conserved mass M (units c = 1 unless stated):
  L(N, a, a') = (3 pi/(4 G)) (N a - a a'^2/N - (Lambda/3) N a^3) - M N.
Reading R1: G a constant whose value is fixed by the selected radius.  Reading R2: G = kappa a substituted before varying.

Sections:
  1. The coefficient: on the Einstein-static leaf the gravitational Lagrangian is M_c c^2, M_c = pi ell c^2/(2G) the closure mass,
     and the on-shell Lagrangian vanishes; for ell = 16 kpc, M_c is the archive's 5.3e17 solar masses.
  2. Reading R1 keeps the Einstein-static leaf at every ell with G = pi ell c^2/(2 M_f).
  3. Reading R2 removes it: a static leaf needs Lambda = 0 and 4 kappa M = 3 pi, its radius is a free modulus, a mismatch makes it
     coast with dG/dt / G = a'/a, and with Lambda = 1/ell^2 it runs away.
  4. Bookkeeping: gravity reads mass fractions, the Planck area is (pi/2) ell hbar/(M_f c), the two classical-limit parameters
     multiply to (2/pi)(l_P/ell)^2, and hbar_B = M_f c ell over hbar is one sixth of the Gibbons-Hawking entropy at the leaf's Lambda.
"""
import numpy as np

NPASS = [0, 0]


def check(name, ok, detail=''):
    NPASS[1] += 1
    NPASS[0] += bool(ok)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('  ' + detail) if detail else ''))


def hdr(s):
    print('\n' + s)


def cap(x, e):
    return ('below 1e%d' % e) if abs(x) < 10.0 ** e else '%.3g' % x


def lag(N, a, ad, G, Lam, M):
    return 3 * np.pi / (4 * G) * (N * a - a * ad ** 2 / N - Lam / 3 * N * a ** 3) - M * N


def dfun(f, x, h=1e-5):
    return (-f(x + 2 * h) + 8 * f(x + h) - 8 * f(x - h) + f(x - 2 * h)) / (12 * h)


print('r517 -- G from the leaf: the action coefficient is the closure mass, and what G proportional to ell does')

# =================================================================================================== 1
hdr('1. The coefficient of the gravitational action is the closure mass')
e1 = 0.0
for ell, G in [(1.0, 1.0), (2.3, 0.7), (0.4, 3.1)]:
    Lam = 1 / ell ** 2; Mc = np.pi * ell / (2 * G)
    grav = lag(1.0, ell, 0.0, G, Lam, 0.0)
    dN = dfun(lambda N: lag(N, ell, 0.0, G, Lam, Mc), 1.0)
    da = dfun(lambda a: lag(1.0, a, 0.0, G, Lam, Mc), ell)          # static: d/dt(dL/da') = 0
    curv = 3 * np.pi / (4 * G) * ell                                # (1/16 pi G) int R dV_3 = (3 pi/4) ell/G
    e1 = max(e1, abs(grav - Mc), abs(dN), abs(da), abs(lag(1.0, ell, 0.0, G, Lam, Mc)), abs(curv - 12 * np.pi ** 2 * ell / (16 * np.pi * G)))
Gsi, csi, Msun, kpc = 6.6743e-11, 2.99792458e8, 1.98847e30, 3.0856775814913673e19
ell16 = 16 * kpc
Mc16 = np.pi * ell16 * csi ** 2 / (2 * Gsi)
check('on the Einstein-static leaf (Lambda = 1/ell^2) the gravitational Lagrangian (1/16 pi G) int (R - 2 Lambda) dV is M_c c^2 with '
      'M_c = pi ell c^2/(2G), the closure mass, the dust supplies -M_c c^2, both minisuperspace equations hold and the on-shell '
      'Lagrangian vanishes; the curvature part alone is (3 pi/4) ell c^4/G (residual %s); for ell = 16 kpc, M_c = %.2e solar masses, '
      'the archive\'s closure budget' % (cap(e1, -9), Mc16 / Msun), e1 < 1e-9 and abs(Mc16 / Msun / 5.25e17 - 1) < 0.01)

# =================================================================================================== 2
hdr('2. Reading R1: G a constant fixed by the selected radius')
Mf = 1.0
e2 = 0.0
for ell in [0.5, 1.0, 3.0, 10.0]:
    G = np.pi * ell / (2 * Mf); Lam = 1 / ell ** 2
    e2 = max(e2, abs(dfun(lambda N: lag(N, ell, 0.0, G, Lam, Mf), 1.0)), abs(dfun(lambda a: lag(1.0, a, 0.0, G, Lam, Mf), ell)))
check('with M_f fixed and G = pi ell c^2/(2 M_f) the Einstein-static leaf solves the equations at every radius (residual %s): reading '
      'R1 changes no dynamics, it only names the closure mass instead of G as the dimensional input, and G takes its measured value '
      'at the selected ell' % cap(e2, -9), e2 < 1e-9)

# =================================================================================================== 3
hdr('3. Reading R2: G = kappa a inside the action')


def eqs_R2(a, ad, kappa, Lam, M):
    G = lambda aa: kappa * aa
    L = lambda N, aa, add: 3 * np.pi / (4 * kappa) * (N - add ** 2 / N - Lam / 3 * N * aa ** 2) - M * N   # (3 pi/(4 kappa a)) a (...)
    cons = dfun(lambda N: L(N, a, ad), 1.0)
    force = dfun(lambda aa: L(1.0, aa, ad), a)                      # equals d/dt(dL/da') = -(3 pi/(2 kappa)) a''
    return cons, force, -force * 2 * kappa / (3 * np.pi)            # constraint, dL/da, a''


e3 = 0.0
for a0 in [0.5, 1.0, 4.0]:
    M = 1.0; kappa = 3 * np.pi / (4 * M)
    c, f, add = eqs_R2(a0, 0.0, kappa, 0.0, M)
    e3 = max(e3, abs(c), abs(add))
c_esu, _, add_esu = eqs_R2(1.0, 0.0, np.pi / 2, 1.0, 1.0)            # Lambda = 1/ell^2 with the constraint satisfied
dt = 1e-3; a, ad = 1.0, 0.0
for _ in range(3000):                                               # three units of time, Lambda = 1
    k1 = (ad, 1.0 / 3 * a); k2 = (ad + dt / 2 * k1[1], 1.0 / 3 * (a + dt / 2 * k1[0]))
    k3 = (ad + dt / 2 * k2[1], 1.0 / 3 * (a + dt / 2 * k2[0])); k4 = (ad + dt * k3[1], 1.0 / 3 * (a + dt * k3[0]))
    a += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]); ad += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
grow = a / np.cosh(3.0 / np.sqrt(3))
kap_d = 3 * np.pi / (4 * 1.0) * 1.01
c_d, _, add_d = eqs_R2(1.0, np.sqrt(4 * kap_d * 1.0 / (3 * np.pi) - 1), kap_d, 0.0, 1.0)
H0 = 70e3 / (1e3 * kpc) * 3.15576e7                                 # 70 km/s/Mpc in 1/yr
check('substituting G = kappa a before varying gives a\'\' = (Lambda/3) a and 1 + a\'^2 - Lambda a^2/3 = 4 kappa M/(3 pi): static leaves '
      'exist only for Lambda = 0 and 4 kappa M = 3 pi, at every radius (residual %s), so the radius becomes a free modulus; with the '
      'Einstein-static Lambda = 1/ell^2 the constraint can hold (%s) but a\'\' = a/(3 ell^2) > 0 (%.4f) and the leaf runs away as '
      'cosh(t/(sqrt3 ell)) (ratio %.6f after three units); a 1 per cent mismatch makes it coast with a\'\' = %s and a\'^2 = %.4f, so '
      'dG/dt / G = a\'/a; with a\'/a = H_0 = 70 km/s/Mpc that is %.1e per year, against lunar-ranging bounds near 1e-13 per year'
      % (cap(e3, -9), cap(c_esu, -9), add_esu, grow, cap(add_d, -9), 4 * kap_d / (3 * np.pi) - 1, H0),
      e3 < 1e-9 and abs(c_esu) < 1e-9 and add_esu > 0.3 and abs(grow - 1) < 1e-6 and abs(add_d) < 1e-9)

# =================================================================================================== 4
hdr('4. The bookkeeping that G = pi ell c^2/(2 M_f) implies')
hbar = 1.054571817e-34; me = 9.1093837015e-31
Mf_si = Mc16
G_em = np.pi * ell16 * csi ** 2 / (2 * Mf_si)
lP2 = hbar * G_em / csi ** 3
lamC = lambda m: hbar / (m * csi)
eq_ = lamC(me) / ell16; eg_ = me / Mf_si
hB = Mf_si * csi * ell16
RdS2 = 3 * ell16 ** 2                                               # Lambda = 1/ell^2, so R_dS^2 = 3/Lambda
e4 = max(abs(G_em * me / (csi ** 2 * ell16) - np.pi / 2 * me / Mf_si) / (me / Mf_si),
         abs(lP2 - np.pi / 2 * ell16 * lamC(Mf_si)) / lP2,
         abs(eq_ * eg_ - 2 / np.pi * lP2 / ell16 ** 2) / (eq_ * eg_),
         abs(hB / hbar - np.pi / 2 * ell16 ** 2 / lP2) / (hB / hbar),
         abs(np.pi * RdS2 / lP2 - 6 * hB / hbar) / (hB / hbar),
         abs(G_em / Gsi - 1))
check('with G = pi ell c^2/(2 M_f): gravity reads mass fractions, G m/(c^2 ell) = (pi/2) m/M_f; the Planck area is (pi/2) ell hbar/(M_f c), a '
      'leaf length times a quantum length; for every particle the quantum parameter hbar/(m c ell) and the gravitational parameter '
      'm/M_f multiply to (2/pi)(l_P/ell)^2 (for the electron on the 16 kpc leaf %.1e and %.1e, product %.1e); and hbar_B = M_f c ell, '
      'the gravitational action over one crossing time, is (pi/2)(ell/l_P)^2 = %.1e hbar, one sixth of the Gibbons-Hawking entropy of '
      'a de Sitter horizon at the leaf\'s Lambda (relative residual %s)' % (eq_, eg_, eq_ * eg_, hB / hbar, cap(e4, -12)), e4 < 1e-12)
print('\nchecks passed: %d of %d' % tuple(NPASS))
