#!/usr/bin/env python3
"""r518 -- beyond Majumdar-Papapetrou: general Einstein-Maxwell and radiation in the cubic, photons on the leaf and on the events,
the charge-mass inequality against the Hartle-Hawking limit, what lies between centrades, matter on the leaf (explicitly naive),
and the hair on the lepton squares.
NumPy only; seeded generator; residuals printed against fixed bounds; no printed time.

The questions (follow-ups to Entries 920-922, 20 December): does the cubic reach general Einstein-Maxwell solutions, radiation
included, and is that consistent with photons; what does the program's built-in bound between charge and mass (archive v46.2,
sections X.7-X.9) do to the Hartle-Hawking limit on rotating superpositions; what lies between centrades in active space, and is
there cross-spotlight non-integrability; what does an arbitrary matter distribution do on the leaf (explicitly naive: in the
program matter is to be rooted in centrade structure); and how do the lepton squares acquire a first-order hair.

Conventions.  r501's dictionary: J antidiagonal, X(v) = v v^dag J/(v^dag J v) - I/3, v = (1, Phi, E/2), B(X, Y) = tr(XY)/2;
v^dag J v = Re E + |Phi|^2 is the squared lapse.  Leaf as in r516: S^3 of radius ell in (chi, theta, phi), lanes q*i, q*j, q*k
(left) and i*q, j*q, k*q (right).  Teleparallel quantities as in r516, computed here from a coframe theta^a_mu:
T^a_bc = (d theta^a)(e_b, e_c), v_b = T^a_ab, TT = T^abc T_abc/4 + T^abc T_cba/2 - v_b v^b; the identity is R = -TT + 2 div v.
Minkowski vectors as 2x2 Hermitian matrices x = x^0 + x.sigma, det x = -g(x, x), and o^dag adj(x) o = -2 g(x, o o^dag): Paper I's
column readout Q_x(o).  Gaussian units, G = c = hbar = 1.

Sections:
  1. Beyond stationarity: the two open SU(2,1) orbits of lines are the stationary target (B of signature (2,2)) and a definite
     target, that of a spacelike Killing vector; for any metric and any two frames the torsion identity holds and the frames
     differ by a divergence; the stationary split TT = TT_3 - |Omega|^2/2 + 2 s.a.
  2. An exact Einstein-Maxwell plane wave: field equations, a null field, and in its Brinkmann frame TT = 0 and v = 0.
  3. Radiation and quanta: a null field's energy density is the square of the column readout of its spinor and its photon number
     density the readout itself; duality rotation is helicity; the lanes' coframes are the lowest photon modes; spectrum and
     antipodal parity of photons and spinors; vacuum energies on lifts and events; the thermal photon gas.
  4. The charge-mass inequality: the Reissner-Nordstrom charge generator is m+ Y+ + m- Y- with nilpotent Y+-, m+- = (M +- Q)/2,
     B(Y, Y) = M^2 - Q^2 = 4 m+ m-; the per-centrade extremality angle leaves exactly static MP among the IWP centrades.
  5. Between centrades: the MP map has rank one, its fibres are the equipotentials, every centrade goes to one J-null line;
     with relative Peirce phases the map has rank two and each centrade carries a string strength.
  6. Matter on the leaf, explicitly naive: prescribed lumps of extremal dust are solved linearly, with the closed leaf's
     compensation.
  7. The lepton squares with a hair.
"""
import numpy as np
from fractions import Fraction

rng = np.random.default_rng(518)
NPASS = [0, 0]


def check(name, ok, detail=''):
    NPASS[1] += 1
    NPASS[0] += bool(ok)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('  ' + detail) if detail else ''))


def hdr(s):
    print('\n' + s)


def cap(x, e):
    return ('below 1e%d' % e) if abs(x) < 10.0 ** e else '%.3g' % x


ETA = np.diag([-1.0, 1.0, 1.0, 1.0])
H1, H2 = 2e-3, 3e-3
L = 1.7


def d1(f, y, k, h):
    e = np.zeros(len(y)); e[k] = h
    return (-f(y + 2 * e) + 8 * f(y + e) - 8 * f(y - e) + f(y - 2 * e)) / (12 * h)


def christ(mf, y):
    gi = np.linalg.inv(mf(y))
    DG = np.array([d1(mf, y, k, H1) for k in range(4)])
    return 0.5 * np.einsum('ad,dbc->abc', gi, DG.transpose(1, 0, 2) + DG.transpose(1, 2, 0) - DG)


def ricci(mf, y):
    Ga = christ(mf, y)
    DGa = np.array([d1(lambda z: christ(mf, z), y, k, H2) for k in range(4)])
    return (np.einsum('aabc->bc', DGa) - np.einsum('caba->bc', DGa) + np.einsum('aad,dbc->bc', Ga, Ga)
            - np.einsum('acd,dba->bc', Ga, Ga))


def tscalar(T):
    Tl = np.einsum('ad,dbc->abc', ETA, T)
    Tu = np.einsum('ad,be,cf,def->abc', ETA, ETA, ETA, Tl)
    v = np.einsum('aab->b', T)
    return 0.25 * np.sum(Tu * Tl) + 0.5 * np.einsum('abc,cba->', Tu, Tl) - v @ ETA @ v, v


def torsion_cf(cf, y):                                             # T^a_bc of the coframe cf(y)[a, mu] declared parallel
    D = np.array([d1(cf, y, k, H1) for k in range(4)])             # D[m, a, n] = d_m theta^a_n
    Tc = D.transpose(1, 0, 2) - D.transpose(1, 2, 0)
    E = np.linalg.inv(cf(y))                                       # E[m, b] = e_b^m
    return np.einsum('amn,mb,nc->abc', Tc, E, E)


def two_div_v(cf, mf, y):
    def flux(z):
        _, v = tscalar(torsion_cf(cf, z))
        g = mf(z)
        return np.sqrt(-np.linalg.det(g)) * (np.linalg.inv(g) @ (v @ cf(z)))
    return 2 * sum(d1(flux, y, k, H2)[k] for k in range(4)) / np.sqrt(-np.linalg.det(mf(y)))


def expm(A):
    n = max(0, int(np.ceil(np.log2(max(1.0, np.abs(A).sum())))) + 3)
    As = A / 2.0 ** n
    E = np.eye(A.shape[0], dtype=A.dtype); T = np.eye(A.shape[0], dtype=A.dtype)
    for k in range(1, 25):
        T = T @ As / k; E = E + T
    for _ in range(n):
        E = E @ E
    return E


J3 = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], dtype=complex)
I3 = np.eye(3)


def Xof(v):
    v = np.asarray(v, dtype=complex)
    return np.outer(v, np.conj(v)) @ J3 / np.real(np.conj(v) @ J3 @ v) - I3 / 3


def Bf(X, Y):
    return 0.5 * np.real(np.trace(X @ Y))


print('r518 -- beyond Majumdar-Papapetrou: radiation, photons, the charge-mass bound, between centrades, naive matter, the lepton hair')

# =================================================================================================== 1
hdr('1. Beyond stationarity')


def tangent_signature(v):
    v = np.asarray(v, dtype=complex)
    _, _, Vh = np.linalg.svd((np.conj(v) @ J3).reshape(1, 3))
    comp = [np.conj(Vh[1]), np.conj(Vh[2])]
    dirs = [comp[0], 1j * comp[0], comp[1], 1j * comp[1]]
    h = 1e-5
    dX = [(Xof(v + h * u) - Xof(v - h * u)) / (2 * h) for u in dirs]
    ev = np.linalg.eigvalsh(np.array([[Bf(A, C) for C in dX] for A in dX]))
    sc = np.abs(ev).max()
    return int(np.sum(ev > 1e-6 * sc)), int(np.sum(ev < -1e-6 * sc))


sig_pos, sig_neg = set(), set()
for _ in range(60):
    v = rng.normal(size=3) + 1j * rng.normal(size=3)
    s = np.real(np.conj(v) @ J3 @ v)
    if abs(s) > 0.2:
        (sig_pos if s > 0 else sig_neg).add(tangent_signature(v))
check('the open orbits of SU(2,1) on the lines of C^(2,1): on J-positive lines (squared lapse v^dag J v > 0) B on the four-dimensional '
      'orbit has signature %s, the stationary Ernst target SU(2,1)/S[U(1,1)xU(1)]; on J-negative lines (ergoregions, v0.11 section 10) '
      'it is definite, %s, the target SU(2,1)/S[U(2)xU(1)] of a spacelike Killing vector, which carries Einstein-Maxwell solutions '
      'with one spacelike symmetry and, with a second, the integrable radiative sector (cylindrical and colliding waves); J-null lines '
      '(horizons) separate the two' % (sorted(sig_pos), sorted(sig_neg)),
      sig_pos == {(2, 2)} and len(sig_neg) == 1 and list(sig_neg)[0] in [(4, 0), (0, 4)])

KC = rng.normal(size=(4, 4, 4)) * 0.8; PC = rng.uniform(0, 2 * np.pi, size=(4, 4))
KL = rng.normal(size=(4, 4, 4)) * 0.8; PL = rng.uniform(0, 2 * np.pi, size=(4, 4))


def cf_gen(y):                                                     # a generic time-dependent coframe
    return np.eye(4) + 0.15 * np.sin(np.einsum('abk,k->ab', KC, y) + PC)


def lorentz(y):                                                    # a generic local Lorentz field
    w = 0.3 * np.sin(np.einsum('abk,k->ab', KL, y) + PL)
    return expm(ETA @ (w - w.T))


def cf_gen2(y):
    return lorentz(y) @ cf_gen(y)


def g_gen(y):
    th = cf_gen(y)
    return th.T @ ETA @ th


e2 = 0.0; e2b = 0.0; dTT = 0.0; lor = 0.0
for _ in range(3):
    y = rng.uniform(-1, 1, size=4)
    Rs = np.sum(np.linalg.inv(g_gen(y)) * ricci(g_gen, y))
    T1, _ = tscalar(torsion_cf(cf_gen, y)); T2, _ = tscalar(torsion_cf(cf_gen2, y))
    B1 = two_div_v(cf_gen, g_gen, y); B2 = two_div_v(cf_gen2, g_gen, y)
    e2 = max(e2, abs(Rs + T1 - B1), abs(Rs + T2 - B2))
    e2b = max(e2b, abs((T1 - T2) - (B1 - B2)))
    dTT = max(dTT, abs(T1 - T2))
    lor = max(lor, np.abs(lorentz(y).T @ ETA @ lorentz(y) - ETA).max())
check('for a generic time-dependent metric and two frames related by a generic local Lorentz field (Lorentz residual %s), '
      'R = -TT + 2 div v holds for each frame (residual %s), and the two torsion scalars differ by %.3f, which is exactly '
      'twice the divergence of the difference of their torsion covectors (residual %s): the torsion form of Law I constrains no '
      'Einstein-Maxwell solution, radiative or not, and the two lanes always agree up to a boundary term'
      % (cap(lor, -12), cap(e2, -7), dTT, cap(e2b, -7)), e2 < 1e-7 and e2b < 1e-7 and dTT > 1e-2 and lor < 1e-12)

eps3 = np.zeros((3, 3, 3))
for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
    eps3[i, j, k], eps3[j, i, k] = 1.0, -1.0


def T3scalar(S):
    s = np.einsum('iij->j', S)
    return 0.25 * np.sum(S * S) + 0.5 * np.einsum('ijk,kji->', S, S) - s @ s, s


e3 = 0.0; e3b = 0.0; e3c = 0.0
for _ in range(200):
    S1 = rng.normal(size=(3, 3, 3)); S1 = S1 - S1.transpose(0, 2, 1)
    S2 = rng.normal(size=(3, 3, 3)); S2 = S2 - S2.transpose(0, 2, 1)
    acc = rng.normal(size=3); Om = rng.normal(size=(3, 3)); Om = Om - Om.T

    def full(S):
        T = np.zeros((4, 4, 4)); T[1:, 1:, 1:] = S
        T[0, 0, 1:] = -acc; T[0, 1:, 0] = acc; T[0, 1:, 1:] = Om
        return tscalar(T)[0]
    t1, s1 = T3scalar(S1); t2, s2 = T3scalar(S2)
    e3 = max(e3, abs(full(S1) - (t1 - 0.5 * np.sum(np.triu(Om, 1) ** 2) + 2 * s1 @ acc)))
    e3b = max(e3b, abs((full(S1) - full(S2)) - (t1 - t2 + 2 * (s1 - s2) @ acc)))
    kap = rng.normal()
    e3c = max(e3c, abs((full(S1 + kap * eps3) - full(S1 - kap * eps3)) - (T3scalar(S1 + kap * eps3)[0] - T3scalar(S1 - kap * eps3)[0])))
check('stationary split: for e^0 = sqrt(F)(dt + omega) and spatial coframes without time legs the torsion has T^0_0i = -a_i (the '
      'acceleration), T^0_ij = sqrt(F) d omega_ij and spatial T^i_jk, and TT = TT_3 - (1/2) sum_(i<j) (T^0_ij)^2 + 2 s.a with s the '
      'spatial torsion trace (residual %s); so two lanes differ by TT_3,L - TT_3,R + 2 (s_L - s_R).a (residual %s): frame dragging never '
      'enters, the acceleration enters only through the difference of the traces, and for lanes that differ by a totally '
      'antisymmetric part (the round lanes, and r516\'s test) it drops out (residual %s)' % (cap(e3, -12), cap(e3b, -12), cap(e3c, -12)),
      e3 < 1e-12 and e3b < 1e-12 and e3c < 1e-12)

# =================================================================================================== 2
hdr('2. An exact Einstein-Maxwell plane wave')
E0, KW, GW, ELL = 0.7, 1.3, 0.4, 0.6


def f12(u):
    return E0 * np.cos(KW * u), ELL * E0 * np.sin(KW * u)          # an elliptically polarized wave


def Hpp(y):
    u, _, x, z = y
    f1, f2 = f12(u)
    return -(f1 ** 2 + f2 ** 2) * (x ** 2 + z ** 2) + GW * np.sin(KW * u) * (x ** 2 - z ** 2)


def g_pp(y):                                                       # ds^2 = -2 du dv + H du^2 + dx^2 + dz^2
    g = np.zeros((4, 4)); g[0, 1] = g[1, 0] = -1.0; g[0, 0] = Hpp(y); g[2, 2] = g[3, 3] = 1.0
    return g


def A_pp(y):
    u, _, x, z = y
    f1, f2 = f12(u)
    return np.array([x * f1 + z * f2, 0.0, 0.0, 0.0])


def F_pp(y):
    D = np.array([d1(A_pp, y, k, H1) for k in range(4)])
    return D - D.T


def cf_pp(y):                                                      # Brinkmann orthonormal coframe
    Hh = Hpp(y); s = 1 / np.sqrt(2)
    return np.array([[s * (1 - Hh / 2), s, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [s * (-1 - Hh / 2), s, 0, 0]])


EPS4 = np.zeros((4, 4, 4, 4))
for p in __import__('itertools').permutations(range(4)):
    EPS4[p] = (-1) ** sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))

e4 = 0.0; e4m = 0.0; e4n = 0.0; e4t = 0.0; e4g = 0.0
for _ in range(3):
    y = rng.uniform(-1, 1, size=4)
    g = g_pp(y); gi = np.linalg.inv(g); Ric = ricci(g_pp, y); Rs = np.sum(gi * Ric)
    F = F_pp(y); Fu = gi @ F @ gi; F2 = np.sum(F * Fu)
    TEM = (F @ gi @ F.T - 0.25 * g * F2) / (4 * np.pi)
    e4 = max(e4, np.abs(Ric - 0.5 * Rs * g - 8 * np.pi * TEM).max())
    divF = sum(d1(lambda z: np.linalg.inv(g_pp(z)) @ F_pp(z) @ np.linalg.inv(g_pp(z)), y, k, H2)[k] for k in range(4))
    e4m = max(e4m, np.abs(divF).max())
    e4n = max(e4n, abs(F2), abs(np.einsum('mnrs,mn,rs->', EPS4, F, F)), abs(np.sum(gi * TEM)))
    TT, v = tscalar(torsion_cf(cf_pp, y))
    e4t = max(e4t, abs(TT), np.abs(v).max(), abs(Rs))
    e4g = max(e4g, np.abs(cf_pp(y).T @ ETA @ cf_pp(y) - g).max())
check('the plane wave ds^2 = -2 du dv + H du^2 + dx^2 + dz^2, A = (x f1(u) + z f2(u)) du, H = -(f1^2 + f2^2)(x^2 + z^2) + a '
      'gravitational wave, solves Einstein-Maxwell exactly (residual %s; Maxwell %s); the field is null, F.F = F.*F = 0 and its stress '
      'traceless (residual %s); in its Brinkmann frame (coframe residual %s) TT = 0, v = 0 and R = 0 (residual %s): radiation keeps '
      'the plain form TT = -R with no boundary term, where the static field of r516 needed one' % (cap(e4, -7), cap(e4m, -8),
                                                                                                  cap(e4n, -9), cap(e4g, -12), cap(e4t, -8)),
      e4 < 1e-7 and e4m < 1e-8 and e4n < 1e-9 and e4t < 1e-8 and e4g < 1e-12)

# =================================================================================================== 3
hdr('3. Radiation and quanta')
SIG = [np.array([[0, 1], [1, 0]], dtype=complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], dtype=complex)]


def herm(x):
    return x[0] * np.eye(2) + x[1] * SIG[0] + x[2] * SIG[1] + x[3] * SIG[2]


def adj2(M):
    return np.array([[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]])


def Qread(x, o):
    return np.real(np.conj(o) @ adj2(herm(x)) @ o)


def unit(a):
    return a / np.linalg.norm(a)


def perp_basis(n):
    a = np.array([1.0, 0, 0]) if abs(n[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = unit(np.cross(n, a))
    return e1, np.cross(n, e1)


def Tmunu(E, B):
    T = np.zeros((4, 4))
    T[0, 0] = (E @ E + B @ B) / (8 * np.pi)
    T[0, 1:] = T[1:, 0] = np.cross(E, B) / (4 * np.pi)
    T[1:, 1:] = (-np.outer(E, E) - np.outer(B, B) + 0.5 * np.eye(3) * (E @ E + B @ B)) / (4 * np.pi)
    return T


e5 = 0.0; e5n = 0.0; e5o = 0.0; qmin = np.inf; nul5 = 0.0
for _ in range(4):
    n = unit(rng.normal(size=3)); e1, e2v = perp_basis(n); om = rng.uniform(0.5, 2.0)
    bb, gg = rng.uniform(0, np.pi), rng.uniform(0, 2 * np.pi)
    pol = np.cos(bb) * e1 + np.exp(1j * gg) * np.sin(bb) * e2v
    E = np.real(0.8 * pol * np.exp(1j * rng.uniform(0, 2 * np.pi))); B = np.cross(n, E)
    w, Vv = np.linalg.eigh(n[0] * SIG[0] + n[1] * SIG[1] + n[2] * SIG[2])
    o = np.sqrt(2 * om) * Vv[:, 1]
    e5o = max(e5o, np.abs(np.outer(o, np.conj(o)) - herm(om * np.r_[1.0, n])).max())
    nul5 = max(nul5, abs((E + 1j * B) @ (E + 1j * B)))
    T = Tmunu(E, B)
    for _ in range(25):
        beta = unit(rng.normal(size=3)) * rng.uniform(0, 0.95); gam = 1 / np.sqrt(1 - beta @ beta)
        u = np.r_[gam, gam * beta]; ul = ETA @ u
        Tuu = ul @ T @ ul; Q = Qread(u, o); qmin = min(qmin, Q)
        e5 = max(e5, abs(Tuu / Q ** 2 - (E @ E) / (16 * np.pi * om ** 2)) / ((E @ E) / (16 * np.pi * om ** 2)))
        e5n = max(e5n, abs(Tuu / (Q / 2) - (E @ E) / (8 * np.pi * om ** 2) * Q) / ((E @ E) / (8 * np.pi * om ** 2) * Q))
check('a plane wave of momentum k = omega (1, n) is null ((E + iB).(E + iB) = 0, residual %s) and k = o o^dag for the spinor o '
      '(residual %s); for every observer u its energy density T(u, u) is (E^2/16 pi omega^2) Q_u(o)^2, the square of the column '
      'readout, and its photon number density T(u, u)/omega_u, with omega_u = -g(u, k) = Q_u(o)/2, is proportional to Q_u(o) itself '
      '(relative residuals %s and %s, 100 boosted observers): the Born weight of the spinor is the photon count, its square the '
      'energy, and both are positive for every future observer (least readout %.3f)' % (cap(nul5, -12), cap(e5o, -12), cap(e5, -11),
                                                                                       cap(e5n, -11), qmin),
      nul5 < 1e-12 and e5o < 1e-12 and e5 < 1e-11 and e5n < 1e-11 and qmin > 0)


def duality(E, B, ph):
    return E * np.cos(ph) + B * np.sin(ph), B * np.cos(ph) - E * np.sin(ph)


def rot(n, ph, a):
    return a * np.cos(ph) + np.cross(n, a) * np.sin(ph) + n * (n @ a) * (1 - np.cos(ph))


e6 = 0.0; e6r = 0.0; e6c = 0.0
for _ in range(20):
    E, B = rng.normal(size=3), rng.normal(size=3); ph = rng.uniform(0, 2 * np.pi)
    e6 = max(e6, np.abs(Tmunu(*duality(E, B, ph)) - Tmunu(E, B)).max())
    n = unit(rng.normal(size=3)); e1, e2v = perp_basis(n)
    Ew = rng.normal() * e1 + rng.normal() * e2v
    Ed, Bd = duality(Ew, np.cross(n, Ew), ph)
    e6r = max(e6r, np.abs(Ed - rot(n, ph, Ew)).max(), np.abs(Bd - rot(n, ph, np.cross(n, Ew))).max())
    for sgn in [1, -1]:
        ep = (e1 + sgn * 1j * e2v) / np.sqrt(2)
        Edc = np.cos(ph) * ep + np.sin(ph) * np.cross(n, ep)
        e6c = max(e6c, np.abs(Edc - np.exp(-sgn * 1j * ph) * ep).max())
check('duality rotation (E, B) -> (E cos phi + B sin phi, B cos phi - E sin phi) leaves the stress tensor of every field unchanged '
      '(residual %s); on a plane wave it is the rotation of (E, B) about the direction of motion by phi (residual %s), so on the two '
      'circular polarizations it is the phase e^(-+i phi) (residual %s): its charge is the helicity, +-1 per photon; with r516 (the '
      'Peirce phase is the duality rotation Phi -> e^(i phi) Phi of the Ernst dictionary) the cubic\'s phase acts on radiation as '
      'the helicity phase' % (cap(e6, -13), cap(e6r, -13), cap(e6c, -13)), e6 < 1e-13 and e6r < 1e-13 and e6c < 1e-13)


def emb(c):
    ch, th, ph = c
    return np.array([np.cos(ch), np.sin(ch) * np.cos(th), np.sin(ch) * np.sin(th) * np.cos(ph), np.sin(ch) * np.sin(th) * np.sin(ph)])


def jac(c):
    ch, th, ph = c
    return np.array([[-np.sin(ch), np.cos(ch) * np.cos(th), np.cos(ch) * np.sin(th) * np.cos(ph), np.cos(ch) * np.sin(th) * np.sin(ph)],
                     [0, -np.sin(ch) * np.sin(th), np.sin(ch) * np.cos(th) * np.cos(ph), np.sin(ch) * np.cos(th) * np.sin(ph)],
                     [0, 0, -np.sin(ch) * np.sin(th) * np.sin(ph), np.sin(ch) * np.sin(th) * np.cos(ph)]])


def lane_fields(x, lane):
    x1, x2, x3, x4 = x
    if lane == 'L':
        return [np.array([-x2, x1, x4, -x3]), np.array([-x3, -x4, x1, x2]), np.array([-x4, x3, -x2, x1])]
    return [np.array([-x2, x1, -x4, x3]), np.array([-x3, x4, x1, -x2]), np.array([-x4, -x3, x2, x1])]


def sqrtg3(c):
    return L ** 3 * np.sin(c[0]) ** 2 * np.sin(c[1])


def gdiag3(c):
    return L ** 2 * np.array([1, np.sin(c[0]) ** 2, (np.sin(c[0]) * np.sin(c[1])) ** 2])


def curl_form(f, c):
    D = np.array([d1(f, c, k, H1) for k in range(3)]); dF = D - D.T
    return gdiag3(c) * np.array([dF[1, 2], dF[2, 0], dF[0, 1]]) / sqrtg3(c)


def div_form(f, c):
    return sum(d1(lambda z: sqrtg3(z) * f(z) / gdiag3(z), c, k, H1)[k] for k in range(3)) / sqrtg3(c)


lam = {'L': [], 'R': []}; e7 = 0.0; e7d = 0.0
for _ in range(3):
    c = np.array([rng.uniform(0.5, np.pi - 0.5), rng.uniform(0.5, np.pi - 0.5), rng.uniform(0, 2 * np.pi)])
    for lane in ['L', 'R']:
        for a in range(3):
            f = lambda z, lane=lane, a=a: L * (jac(z) @ lane_fields(emb(z), lane)[a])
            th = f(c); cu = curl_form(f, c)
            ginv = 1 / gdiag3(c)
            lm = (cu * ginv) @ th / ((th * ginv) @ th); lam[lane].append(lm * L)
            e7 = max(e7, np.sqrt(((cu - lm * th) ** 2 * ginv).sum() / ((th ** 2) * ginv).sum()))
            e7d = max(e7d, abs(div_form(f, c)))
lL, lR = np.mean(lam['L']), np.mean(lam['R'])
check('the lanes\' coframes are Maxwell modes of the leaf: each 1-form theta^a of either lane is co-closed (div residual %s) and an '
      'eigenform of curl = *d (residual %s), with curl theta = (%+.6f/ell) theta for the left lane and (%+.6f/ell) theta for the right: '
      'A = e^(-i omega t) theta solves Maxwell on R x S^3 with omega = 2/ell, the lowest photon frequency, and the two lanes are its two '
      'helicities' % (cap(e7d, -8), cap(e7, -8), lL, lR),
      e7 < 1e-8 and e7d < 1e-8 and abs(abs(lL) - 2) < 1e-8 and abs(lL + lR) < 1e-8 and max(np.ptp(lam['L']), np.ptp(lam['R'])) < 1e-8)


def spinmats(j):
    d = int(round(2 * j + 1)); m = j - np.arange(d)
    Jp = np.zeros((d, d), dtype=complex)
    for i in range(1, d):
        Jp[i - 1, i] = np.sqrt(j * (j + 1) - m[i] * (m[i] + 1))
    return [(Jp + Jp.T) / 2, (Jp - Jp.T) / 2j, np.diag(m).astype(complex)]


S1m, Shm = spinmats(1), spinmats(0.5)
phot, ferm = {}, {}
for twoj in range(0, 15):
    j = twoj / 2; Jm = spinmats(j); par = (-1) ** twoj; left = twoj + 1
    for ev in np.linalg.eigvalsh(-2 * sum(np.kron(Jm[a], S1m[a]) for a in range(3)) - 2 * np.eye(3 * left)):
        k = int(round(ev))
        if k != 0:
            phot.setdefault(k, []).append(par)
    for ev in np.linalg.eigvalsh(4 * sum(np.kron(Jm[a], Shm[a]) for a in range(3)) + 1.5 * np.eye(2 * left)):
        k = int(round(2 * ev))
        ferm.setdefault(k, []).append(par)
ok8 = True
for n in range(2, 14):
    pp, pm = phot.get(n, []), phot.get(-n, [])
    mp = len(pp) * (n + 1); mm = len(pm) * (n - 1)
    ok8 &= (mp == n * n - 1 and mm == n * n - 1 and set(pp) == {(-1) ** n} and set(pm) == {(-1) ** n})
okf = True
for n in range(0, 13):
    pp, pm = ferm.get(2 * n + 3, []), ferm.get(-(2 * n + 3), [])
    okf &= (len(pp) * (n + 1) == (n + 1) * (n + 2) and len(pm) * (n + 2) == (n + 1) * (n + 2)
            and set(pp) == {(-1) ** n} and set(pm) == {(-1) ** (n + 1)})
check('representation theory on the sphere of lifts: in the left trivialization curl = -(2 J.S + 2)/ell on functions x C^3 gives, '
      'at every level n >= 2, the frequencies +-n/ell with n^2 - 1 states each, both of antipodal parity (-1)^n (n = 2..13); the '
      'Dirac operator (4 J.S + 3/2)/ell on functions x C^2 gives +-(n + 3/2)/ell with (n+1)(n+2) states each, of opposite parity '
      '(n = 0..12): on the events a boson keeps whole levels and a fermion keeps one sign at every level, which is why the factor one '
      'half fails for the scalar and the photon and holds for the spinor', ok8 and okf)

nn = np.arange(1, 6000).astype(float)


def cutoff_parts(ec):                                              # exponential cutoff minus its divergent terms
    wt = np.exp(-ec * nn); f = {}
    f['photon lifts'] = np.sum((nn ** 3 - nn) * wt) - (6 / ec ** 4 - 1 / ec ** 2)
    f['photon even'] = np.sum(((nn ** 3 - nn) * wt)[1::2]) - (3 / ec ** 4 - 1 / (2 * ec ** 2))
    f['photon odd'] = np.sum(((nn ** 3 - nn) * wt)[0::2]) - (3 / ec ** 4 - 1 / (2 * ec ** 2))
    f['scalar lifts'] = 0.5 * np.sum(nn ** 3 * wt) - 3 / ec ** 4
    f['scalar even fields'] = 0.5 * np.sum((nn ** 3 * wt)[0::2]) - 1.5 / ec ** 4
    f['scalar odd fields'] = 0.5 * np.sum((nn ** 3 * wt)[1::2]) - 1.5 / ec ** 4
    return f


fa, fb = cutoff_parts(0.02), cutoff_parts(0.01)
fin = {k: (4 * fb[k] - fa[k]) / 3 for k in fa}                     # Richardson: removes the epsilon^2 term
exact = {'photon lifts': Fraction(11, 120), 'photon even': Fraction(7, 30), 'photon odd': Fraction(-17, 120),
         'scalar lifts': Fraction(1, 240), 'scalar even fields': Fraction(-7, 240), 'scalar odd fields': Fraction(1, 30)}
e9 = max(abs(fin[k] - float(exact[k])) for k in exact)
B4 = lambda x: x ** 4 - 2 * x ** 3 + x ** 2 - Fraction(1, 30)
B2 = lambda x: x ** 2 - x + Fraction(1, 6)
h32 = Fraction(3, 2)
weyl = -(-B4(h32) / 4) + Fraction(1, 4) * (-B2(h32) / 2)
check('vacuum energies over the sphere of lifts and over the events (zeta values, confirmed by an exponential cutoff with residual '
      '%s): photon %s/ell over the lifts and %s/ell or %s/ell over the events for fields even or odd under the antipode, not half of '
      'the lifts\' value; conformal scalar %s/ell and %s/ell or %s/ell (the companion\'s Proposition vacuum); one column %s/ell and '
      'exactly half over the events for both spin structures' % (cap(e9, -6), exact['photon lifts'], exact['photon even'],
                                                                 exact['photon odd'], exact['scalar lifts'], exact['scalar even fields'],
                                                                 exact['scalar odd fields'], weyl),
      e9 < 1e-6 and weyl == Fraction(17, 960) and exact['photon even'] + exact['photon odd'] == exact['photon lifts'])


def Eth(T, sector):
    n = np.arange(2, 600).astype(float)
    if sector == 'even':
        n = n[0::2]
    elif sector == 'odd':
        n = n[1::2]
    return np.sum(2 * (n ** 2 - 1) * n / np.expm1(n / T))


poly = {'lifts': lambda T: 2 * np.pi ** 4 / 15 * T ** 4 - np.pi ** 2 / 3 * T ** 2 + T,
        'even': lambda T: np.pi ** 4 / 15 * T ** 4 - np.pi ** 2 / 6 * T ** 2 + T,
        'odd': lambda T: np.pi ** 4 / 15 * T ** 4 - np.pi ** 2 / 6 * T ** 2}
cas = {'lifts': 11 / 120, 'even': 7 / 30, 'odd': -17 / 120}
e10 = 0.0; e10w = 0.0
for T in [2.0, 2.5, 3.5]:
    for s in ['lifts', 'even', 'odd']:
        e10 = max(e10, abs(cas[s] + Eth(T, s if s != 'lifts' else 'all') - poly[s](T)) / poly[s](T))
for s in ['even', 'odd']:                                          # at ell T = 1 the sectors' remainder is visible, of order e^(-2 pi^2)
    e10w = max(e10w, abs(cas[s] + Eth(1.0, s) - poly[s](1.0)))
e10l = abs(cas['lifts'] + Eth(1.0, 'all') - poly['lifts'](1.0))
check('the thermal photon gas (ell = 1): vacuum plus thermal energy is (2 pi^4/15) T^4 - (pi^2/3) T^2 + T over the lifts, up to terms of '
      'order exp(-4 pi^2 ell T), and (pi^4/15) T^4 - (pi^2/6) T^2 + T and (pi^4/15) T^4 - (pi^2/6) T^2 over the two sectors of the '
      'events, up to terms of order exp(-2 pi^2 ell T) (relative residual %s at ell T = 2, 2.5, 3.5; at ell T = 1 the remainders are '
      '%s over the lifts and %.1e over the events, against exp(-2 pi^2) = %.1e): the vacuum energy cancels the thermal constant in '
      'every sector, the Stefan-Boltzmann term and the curvature term halve exactly on the events, and the sectors differ only in the '
      'linear term' % (cap(e10, -13), cap(e10l, -12), e10w, np.exp(-2 * np.pi ** 2)),
      e10 < 1e-13 and e10l < 1e-12 and 1e-8 < e10w < 1e-4)

# =================================================================================================== 4
hdr('4. The charge-mass inequality and the Hartle-Hawking limit')
v0 = np.array([1, 0, 0.5], dtype=complex)


def gen(w):                                                        # the generator in su(2,1) with Y v0 = w, w J-orthogonal to v0
    return np.outer(w, np.conj(v0) @ J3) - np.outer(v0, np.conj(w) @ J3)


Yp, Ym = gen(np.array([1, 1, -0.5], dtype=complex)), gen(np.array([1, -1, -0.5], dtype=complex))
e11 = 0.0; e11g = 0.0; kinds = []
e11n = max(np.abs(Yp @ Yp @ Yp).max(), np.abs(Ym @ Ym @ Ym).max(), abs(Bf(Yp, Yp)), abs(Bf(Ym, Ym)), abs(Bf(Yp, Ym) - 2))
for M, Q in [(1.0, 0.6), (1.0, 1.0), (1.0, 1.3), (0.7, -0.4)]:
    Y = gen(np.array([M, Q, -M / 2], dtype=complex)); mp, mm = (M + Q) / 2, (M - Q) / 2
    X0 = Xof(v0)
    e11 = max(e11, np.abs(Y.conj().T @ J3 + J3 @ Y).max(), abs(np.trace(Y)), abs(Bf(Y, Y) - (M ** 2 - Q ** 2)),
              abs(Bf(Y, Y) - 4 * mp * mm), np.abs(Y - (mp * Yp + mm * Ym)).max(),
              abs(Bf(Y @ X0 - X0 @ Y, Y @ X0 - X0 @ Y) + Bf(Y, Y)))
    d2 = M ** 2 - Q ** 2
    bY = Bf(Y, Y)                                                  # Y^3 = B(Y,Y) Y: eigenvalues 0 and +-sqrt(B(Y,Y))
    e11 = max(e11, np.abs(Y @ Y @ Y - bY * Y).max())
    kinds.append('real' if bY > 1e-12 else ('nilpotent' if abs(bY) < 1e-12 and np.abs(Y @ Y @ Y).max() < 1e-12 else 'imaginary'))
    for r in [M + np.sqrt(max(d2, 0)) + 0.3, 2.5, 4.0] + ([0.2, 0.5] if d2 < 0 else []):
        if d2 > 1e-12:
            dl = np.sqrt(d2); tau = np.arctanh(dl / (r - M)) / dl
        elif abs(d2) < 1e-12:
            tau = 1 / (r - M)
        else:
            dl = np.sqrt(-d2); tau = np.arctan2(dl, r - M) / dl
        g = expm(tau * Y)
        Xr = Xof(np.array([1, Q / r, (1 - 2 * M / r) / 2]))
        e11g = max(e11g, np.abs(Xr - g @ X0 @ np.linalg.inv(g)).max() / np.abs(Xr).max())
tau_naked = np.arctan2(np.sqrt(1.3 ** 2 - 1), -1.0) / np.sqrt(1.3 ** 2 - 1)
check('the static Reissner-Nordstrom line is the geodesic exp(tau Y) through flat infinity v0 = (1, 0, 1/2), with Y v0 = (M, Q, -M/2) '
      'and tanh(delta tau)/delta = 1/(r - M), delta^2 = M^2 - Q^2 (residual %s); Y is in su(2,1), B(Y, Y) = M^2 - Q^2, and Y = m+ Y+ '
      '+ m- Y- with m+- = (M +- Q)/2 and Y+- nilpotent (cube zero), B-null, B(Y+, Y-) = 2 (residuals %s, %s), so B(Y, Y) = 4 m+ m-: '
      'mass the sum of two weights, charge their difference, non-extremality their product, the archive\'s factorization (v46.2, '
      'X.7) as the null decomposition of the charge generator; the speed of the line in the target is -B(Y, Y), so the base is flat '
      'exactly when one weight vanishes (MP); eigenvalues of Y %s for (M, Q) = (1, 0.6), (1, 1), (1, 1.3), (0.7, -0.4): with both '
      'weights positive the line reaches the J-null boundary (the horizon) at infinite tau, and with a negative weight it is elliptic '
      'and ends at r = 0 at finite tau = %.4f, the naked singularity' % (cap(e11g, -10), cap(e11, -12), cap(e11n, -12), kinds, tau_naked),
      e11g < 1e-10 and e11 < 1e-12 and e11n < 1e-12 and kinds == ['real', 'nilpotent', 'imaginary', 'real'])

ok12 = True; worst = np.inf
for _ in range(50):
    M = rng.uniform(0.5, 2.0); a = rng.uniform(0.01, 1.0) * M
    rr = np.linspace(0.0, 10 * M, 4001)
    Dl = rr ** 2 - 2 * M * rr + a ** 2 + M ** 2                      # Kerr-Newman with |Q| = M: the rotating IWP member
    worst = min(worst, Dl.min() / a ** 2)
    ok12 &= (np.sqrt(M ** 2 + a ** 2) / M > 1)                       # cos m > 1: no real extremality angle
Ds = (np.linspace(0, 5, 501) - 1.0) ** 2                            # a = 0, Q = M = 1: Delta = (r - M)^2, a degenerate horizon
check('per centrade, the program\'s extremality angle (Q, a) = M cos m (cos psi, sin psi), delta = M sin m (v46.2, X.9) is real exactly '
      'when M^2 >= Q^2 + a^2; every IWP centrade has |Q| = M, so a real angle forces m = psi = 0 and a = 0; its rotating members (Kerr-'
      'Newman with |Q| = M, a > 0) have Delta >= a^2 > 0 everywhere (least Delta/a^2 = %.6f over 50 samples) and no real angle: the '
      'bound leaves exactly the static centrades, Delta = (r - M)^2, which is the Hartle-Hawking and Chrusciel-Reall-Tod class '
      'for one body each' % worst, ok12 and abs(worst - 1) < 1e-9 and Ds.min() < 1e-20)

# =================================================================================================== 5
hdr('5. Between centrades')
CEN = rng.normal(size=(3, 3)) * 1.5; QC = np.array([0.6, 0.4, 0.5])


def Vc(x, c0, cs):
    d = x - CEN; r = np.sqrt(np.sum(d ** 2, axis=1))
    return c0 + np.sum(cs / r), -np.sum((cs / r ** 3)[:, None] * d, axis=0)


def jac_sv(c0, cs, x):
    h = 1e-6; cols = []
    for k in range(3):
        e = np.zeros(3); e[k] = h
        dX = (Xof([Vc(x + e, c0, cs)[0], 1, 0]) - Xof([Vc(x - e, c0, cs)[0], 1, 0])) / (2 * h)
        cols.append(np.r_[dX.real.ravel(), dX.imag.ravel()])
    s = np.linalg.svd(np.array(cols), compute_uv=False)
    return s / s[0]


def strength(c0, cs, i):
    s = np.imag(np.conj(c0) * cs[i])
    for jj in range(len(cs)):
        if jj != i:
            s += np.imag(np.conj(cs[jj]) * cs[i]) / np.linalg.norm(CEN[i] - CEN[jj])
    return s


def flux(c0, cs, i, eps=1e-3, N=3000):
    k = np.arange(N) + 0.5
    ph_ = np.arccos(1 - 2 * k / N); th_ = np.pi * (1 + 5 ** 0.5) * k
    nv = np.stack([np.cos(th_) * np.sin(ph_), np.sin(th_) * np.sin(ph_), np.cos(ph_)], axis=1)
    tot = 0.0
    for nn_ in nv:
        V, gV = Vc(CEN[i] + eps * nn_, c0, cs)
        tot += np.imag(np.conj(V) * gV) @ nn_
    return tot * 4 * np.pi * eps ** 2 / N


r1 = []; r2 = []
for _ in range(4):
    x = rng.normal(size=3) * 2
    r1.append(jac_sv(1.0, QC.astype(complex), x)[1]); r2.append(jac_sv(1.0, QC * np.exp(1j * np.array([0.0, 0.9, -0.6])), x)[1])
lim = 0.0
for i in range(3):
    vl = np.array([Vc(CEN[i] + 1e-7 * unit(rng.normal(size=3)), 1.0, QC)[0], 1, 0])
    lim = max(lim, np.linalg.norm(vl / np.linalg.norm(vl) - np.array([1, 0, 0])))
check('Majumdar-Papapetrou in the cubic: x -> X(H(x), 1, 0) has rank one (second singular value %s relative to the first), so its '
      'fibres are the equipotentials of H and every pulled-back two-form vanishes: between the centrades active space holds one null '
      'ray, swept at depth H, with no holonomy; every centrade goes to the same J-null line [1, 0, 0] (distance %s at 1e-7 from each '
      'centre); give the centrades relative Peirce phases and the map has rank two (second singular value at least %.3f)'
      % (cap(max(r1), -9), cap(lim, -6), min(r2)), max(r1) < 1e-9 and lim < 1e-6 and min(r2) > 1e-3)

cs_mis = QC * np.exp(1j * np.array([0.0, 0.9, -0.6]))
e13 = 0.0; st = []
for i in range(3):
    st.append(strength(1.0, cs_mis, i))
    e13 = max(e13, abs(flux(1.0, cs_mis, i) + 4 * np.pi * st[i]))
al = max(abs(strength(1.0, QC.astype(complex), i)) for i in range(3))
rotinv = max(abs(strength(np.exp(0.7j), cs_mis * np.exp(0.7j), i) - st[i]) for i in range(3))
tot = abs(sum(st) - np.imag(np.sum(cs_mis)))
check('cross-spotlight non-integrability: for the IWP potential V = c0 + sum c_i/r_i the twist source *Im(V~ dV) has, through a small '
      'sphere about centre i, the flux -4 pi s_i with s_i = Im(c0~ c_i) + sum_(j != i) Im(c_j~ c_i)/r_ij (residual %s); with relative '
      'phases (0, 0.9, -0.6) the strengths are %s, nonzero, so the twist cannot be integrated (Dirac-Misner strings) unless the '
      'positions are tuned; they vanish for agreeing phases (%s), are unchanged by a common rotation of all phases (%s), and sum to '
      'Im(c0~ sum c_i) (%s): the relative Peirce phases between centrades are exactly the non-integrable datum, and regular solutions '
      'of pure Einstein-Maxwell keep them zero' % (cap(e13, -5), ['%.4f' % s_ for s_ in st], cap(al, -15), cap(rotinv, -14), cap(tot, -14)),
      e13 < 1e-5 and min(abs(s_) for s_ in st) > 1e-2 and al < 1e-15 and rotinv < 1e-14 and tot < 1e-14)


def G_ell(chi, ell):
    return (np.pi - chi) / np.tan(chi) / (4 * np.pi ** 2 * ell)


def ang(x, c):
    return 2 * np.arcsin(min(1.0, np.sqrt(np.sum((x - c) ** 2)) / 2))


CL = [unit(v) for v in rng.normal(size=(3, 4))]
bulk_mis = 0.0; bulk_al = 0.0
for _ in range(40):
    xs = unit(rng.normal(size=4))
    if min(ang(xs, cc) for cc in CL) < 0.3:
        continue
    for cs, store in [(cs_mis, 'mis'), (QC.astype(complex), 'al')]:
        V = 1.0 + sum(4 * np.pi * cc * G_ell(ang(xs, ce), L) for cc, ce in zip(cs, CL))
        val = abs(np.imag(np.conj(V) * 2 / (np.pi * L ** 3) * np.sum(cs)))
        if store == 'mis':
            bulk_mis = max(bulk_mis, val)
        else:
            bulk_al = max(bulk_al, val)
check('on the closed leaf the compensating background makes the twist source spread out: with the leaf\'s Green function, Lap V = '
      '(2/pi ell^3) sum c_i between the centrades, and Im(V~ Lap V) reaches %.4f there for the same relative phases but vanishes for '
      'agreeing ones (%s); if the IWP form carries over to the leaf (not shown here), no tuning of positions can remove a phase '
      'mismatch there: the closed leaf would force the centrades\' Peirce phases to agree' % (bulk_mis, cap(bulk_al, -15)),
      bulk_mis > 1e-3 and bulk_al < 1e-15)

# =================================================================================================== 6
hdr('6. Matter on the leaf -- explicitly naive: a matter field placed by hand underdetermines the centrade structure')
P = 10; NQ = 400
chq = (np.arange(NQ) + 0.5) * np.pi / NQ
WB = np.array([0.5, 0.3, 0.4]); CB = [unit(v) for v in rng.normal(size=(3, 4))]


def ucoef(prof):
    s = prof(np.cos(chq))
    return np.array([(2 / np.pi) * np.sum(s * np.sin((n + 1) * chq) * np.sin(chq)) * np.pi / NQ for n in range(P + 1)])


def useries(coef, c):
    U0, U1 = 1.0, 2 * c; tot = coef[0] * U0 + coef[1] * U1
    for n in range(2, len(coef)):
        U0, U1 = U1, 2 * c * U1 - U0
        tot += coef[n] * U1
    return tot


raw = ucoef(lambda c: (1 + c) ** P)
mraw = 4 * np.pi * L ** 3 * (np.pi / 2) * raw[0]
SCO = [w / mraw * raw for w in WB]                                 # source coefficients of each lump, mass w_b
PCO = []
for sc in SCO:
    pc = np.zeros(P + 1)
    for n in range(1, P + 1):
        pc[n] = 4 * np.pi * L ** 2 * sc[n] / (n * (n + 2))
    PCO.append(pc)


def Vlump(c):
    x = np.array([np.cos(c[0]), np.sin(c[0]) * np.cos(c[1]), np.sin(c[0]) * np.sin(c[1]) * np.cos(c[2]), np.sin(c[0]) * np.sin(c[1]) * np.sin(c[2])])
    return 1.0 + sum(useries(pc, x @ cb) for pc, cb in zip(PCO, CB))


def Slump(c):
    x = np.array([np.cos(c[0]), np.sin(c[0]) * np.cos(c[1]), np.sin(c[0]) * np.sin(c[1]) * np.cos(c[2]), np.sin(c[0]) * np.sin(c[1]) * np.sin(c[2])])
    return sum(useries(sc, x @ cb) - sc[0] for sc, cb in zip(SCO, CB))


def lap3(Vf, c):
    h = 2e-3; out = []
    for k in range(3):
        e = np.zeros(3); e[k] = h
        f = lambda s: Vf(c + s * e)
        out.append(((-f(2) + 8 * f(1) - 8 * f(-1) + f(-2)) / (12 * h), (-f(2) + 16 * f(1) - 30 * f(0) + 16 * f(-1) - f(-2)) / (12 * h * h)))
    (Vc_, Vcc), (Vt, Vtt), (Vp, Vpp) = out
    ch, th = c[0], c[1]
    lap = (Vcc + 2 / np.tan(ch) * Vc_ + (Vtt + Vt / np.tan(th)) / np.sin(ch) ** 2 + Vpp / (np.sin(ch) ** 2 * np.sin(th) ** 2)) / L ** 2
    g2 = (Vc_ ** 2 + Vt ** 2 / np.sin(ch) ** 2 + Vp ** 2 / (np.sin(ch) * np.sin(th)) ** 2) / L ** 2
    return lap, g2


def metric_lump(y):
    V = Vlump(y[1:]); ch, th = y[1], y[2]
    return np.diag([-V ** -2, V ** 2 * L ** 2, V ** 2 * L ** 2 * np.sin(ch) ** 2, V ** 2 * L ** 2 * np.sin(ch) ** 2 * np.sin(th) ** 2])


e14 = 0.0; e14e = 0.0; vmin = np.inf; smax = -np.inf
for _ in range(6):
    c = np.array([rng.uniform(0.4, np.pi - 0.4), rng.uniform(0.4, np.pi - 0.4), rng.uniform(0, 2 * np.pi)])
    lap, _ = lap3(Vlump, c)
    e14 = max(e14, abs(lap + 4 * np.pi * Slump(c)))
for k in range(2):
    c = np.array([rng.uniform(0.6, np.pi - 0.6), rng.uniform(0.6, np.pi - 0.6), rng.uniform(0, 2 * np.pi)])
    y = np.r_[0.2, c]; V = Vlump(c)
    g = metric_lump(y); gi = np.linalg.inv(g); Ric = ricci(metric_lump, y); Rs = np.sum(gi * Ric); G = Ric - 0.5 * Rs * g
    D = np.array([d1(lambda z: np.array([1 / Vlump(z[1:]), 0.0, 0.0, 0.0]), y, kk, H1) for kk in range(4)]); F = D - D.T
    TEM = (F @ gi @ F.T - 0.25 * g * np.sum(F * (gi @ F @ gi))) / (4 * np.pi)
    rho_m = 3 / (8 * np.pi * L ** 2 * V ** 2); p_m = -rho_m / 3; rho_d = Slump(c) / V ** 3
    u = np.array([-1 / V, 0.0, 0.0, 0.0])                         # the static observer's covector
    T = TEM + (rho_m + p_m + rho_d) * np.outer(u, u) + p_m * g
    e14e = max(e14e, np.abs(G - 8 * np.pi * T).max() / np.abs(G).max())
for _ in range(400):
    c = np.array([np.arccos(rng.uniform(-1, 1)), np.arccos(rng.uniform(-1, 1)), rng.uniform(0, 2 * np.pi)])
    vmin = min(vmin, Vlump(c)); smax = max(smax, Slump(c))
check('[naive] three lumps of extremal dust prescribed by hand, profile (1 + cos d)^10 with masses %s, placed at random on the leaf: '
      'the closed leaf adds the uniform compensation, total -%.2f, and the potential follows linearly from the Chebyshev expansion, '
      'Lap V = -4 pi S with S the prescribed conserved density rho V^3 (residual %s); V > 0 (least %.3f over 400 points) and the '
      'Einstein equations hold with T_EM, the medium and this dust (relative residual %s at two points): any lumpy distribution of '
      'extremal dust is an exact solution, the conserved densities superpose and the proper densities do not; that is all a hand-placed '
      'matter field can say, which is why the toy is naive' % (', '.join('%.1f' % w for w in WB), WB.sum(), cap(e14, -6), vmin,
                                                               cap(e14e, -6)),
      e14 < 1e-6 and vmin > 0 and e14e < 1e-6)

# =================================================================================================== 7
hdr('7. The lepton squares with a hair')
th_r = rng.uniform(0, 2 * np.pi, 50)
e15 = np.abs((1 + np.cos(th_r - np.pi / 4)) * (1 + np.cos(th_r + np.pi / 4)) - 0.5 * (1 + np.sqrt(2) * np.cos(th_r)) ** 2).max()


def koide(m):
    m = np.asarray(m, dtype=float)
    return m.sum() / np.sqrt(m).sum() ** 2


def brannen(m):                                                    # order (tau, e, mu) for k = 0, 1, 2
    s = np.sqrt(np.asarray(m, dtype=float)); t = s.sum() / 3
    z = np.sum((s / t - 1) * np.exp(-2j * np.pi * np.arange(3) / 3))
    return t, 2 * abs(z) / 3, np.angle(z)


THK = 2 / 9 + 2 * np.pi * np.arange(3) / 3


def hair1(eta):
    return (1 + np.cos(THK - np.pi / 4 - eta)) * (1 + np.cos(THK + np.pi / 4 + eta))


def hair2(eta):
    return (1 + (1 + eta) * np.cos(THK - np.pi / 4)) * (1 + (1 - eta) * np.cos(THK + np.pi / 4))


K0, d0 = koide(hair1(0.0)), brannen(hair1(0.0))[2]
dh = 1e-5
s1K = (koide(hair1(dh)) - koide(hair1(-dh))) / (2 * dh); s1d = (brannen(hair1(dh))[2] - brannen(hair1(-dh))[2]) / (2 * dh)
s2K = (koide(hair2(dh)) - koide(hair2(-dh))) / (2 * dh); s2d = (brannen(hair2(dh))[2] - brannen(hair2(-dh))[2]) / (2 * dh)
me, mmu, mtau, dmtau = 0.51099895000, 105.6583755, 1776.93, 0.09
Kd = koide([mtau, me, mmu]); dd = brannen([mtau, me, mmu])[2]
Kp, Km = koide([mtau + dmtau, me, mmu]), koide([mtau - dmtau, me, mmu])
dp, dm = brannen([mtau + dmtau, me, mmu])[2], brannen([mtau - dmtau, me, mmu])[2]
sK, sd = abs(Kp - Km) / 2, abs(dp - dm) / 2
eta1 = ((Kd - 2 / 3) / s1K, sK / abs(s1K)); eta2 = ((Kd - 2 / 3) / s2K, sK / abs(s2K))
check('Entry 142\'s product is Brannen\'s square: (1 + cos(theta - pi/4))(1 + cos(theta + pi/4)) = (1 + sqrt2 cos theta)^2/2 (residual '
      '%s), the split +-pi/4 being Koide\'s 45 degrees; at zero hair, with theta_k = 2/9 + 2 pi k/3, K = %.12f and delta = %.12f '
      'exactly; a universal hair eta changes them at first order, dK/d eta = %.4f and d delta/d eta = %.4f for a widened split '
      '(+-(pi/4 + eta)), and %.4f and %.4f for unequal amplitudes 1 +- eta; the data (PDG 2024, m_tau = 1776.93 +- 0.09 MeV, the '
      'only uncertainty that matters) give K - 2/3 = (%.2f +- %.2f) x 1e-6 and delta - 2/9 = (%.2f +- %.2f) x 1e-6, so a widened split '
      'is eta = (%.1f +- %.1f) x 1e-6 and unequal amplitudes eta = (%.2f +- %.2f) x 1e-6: both hairs are zero within the tau mass\'s '
      'uncertainty' % (cap(e15, -14), K0, d0, s1K, s1d, s2K, s2d, (Kd - 2 / 3) * 1e6, sK * 1e6, (dd - 2 / 9) * 1e6, sd * 1e6,
                       eta1[0] * 1e6, eta1[1] * 1e6, eta2[0] * 1e6, eta2[1] * 1e6),
      e15 < 1e-14 and abs(K0 - 2 / 3) < 1e-14 and abs(d0 - 2 / 9) < 1e-14 and abs(Kd - 2 / 3) < 3 * sK and abs(dd - 2 / 9) < 3 * sd)

print('\nchecks passed: %d of %d' % tuple(NPASS))
