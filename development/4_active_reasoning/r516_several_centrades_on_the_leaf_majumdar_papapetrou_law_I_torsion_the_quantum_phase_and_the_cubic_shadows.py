#!/usr/bin/env python3
"""r516 -- several centrades on the closed leaf: Majumdar-Papapetrou with its medium, the torsion form of Law I with bodies,
rotation and the two lanes, the quantum phase between ordinary and ortho, and the quadratic shadows of the cubic.
NumPy only; seeded generator; residuals printed against fixed bounds; no printed time.

Entry 920 asks whether the cubic admits several centrades that reduce, in the ordinary-space limit, to an electrovacuum with
several bodies; whether the torsion form of Law I survives; what the quantum phase is; and what the cubic does for lepton flavour
and for Pythagoras.  r501 (the note "several spotlights, one metric"; v0.11 section 10) already has the flat-space algebra:
Kinnersley's su(2,1) is PG's, the Ernst target is an orbit in L with B, and Majumdar-Papapetrou (MP) is X = -A/3 + HU + (HU)^2.
This round puts the MP family on the closed leaf, adds the lanes, and checks the rest.

Conventions.  Sections 1-3: the leaf S^3 of radius ell in hyperspherical coordinates y = (t, chi, theta, phi), the conformastatic
metric g = -V^-2 dt^2 + V^2 ell^2 dOmega_3^2 with A = V^-1 dt, curvature by nested fourth-order finite differences.  Lanes: the
left-invariant fields q*i, q*j, q*k and the right-invariant fields i*q, j*q, k*q of the unit quaternion sphere, carried by V:
e_0 = V d_t, e_a = X_a/(V ell).  Torsion of a frame declared parallel, T^a_bc = -theta^a([e_b, e_c]); v_b = T^a_ab;
TT = (1/4)T^abc T_abc + (1/2)T^abc T_cba - v_b v^b; R = -TT + 2 div v.  Sections 4-5: PG's slice as in r504/r515,
X = [[a + ib, z, d], [w, -2a, z~], [f, w~, a - ib]] + tI, w = x + iy, z = r - i tt, spotlight E22, J antidiagonal.

Sections:
  1. MP on the closed leaf: for every V, G = 8 pi (T_EM + T_med + T_dust) with T_med = N^2 T_ESU (N = 1/V the lapse) and extremal
     charged dust rho = -Lap_h V/(4 pi V^3), |sigma| = rho.  The medium is conserved by itself.  Several centrades: V = 1 + sum
     4 pi q_i G_ell needs a compensating dust of negative mass, total -Q; the exactly harmonic seed goes negative.  The flat limit
     is MP with an error Q/(pi ell).
  2. The torsion form of Law I with centrades: both lanes have TT = 16 pi rho_EM - 6 N^2/ell^2; R = -TT + 2 div v with
     2 div v = 8 pi (rho_dust + 2 rho_EM).
  3. Rotation and the lanes: the gravitomagnetic torsion enters TT only as -(1/2) sum (T^0_ij)^2, the same for both lanes.
  4. Ordinary, ortho and the quantum phase: P1 (3,1) + complement (1,3); the Peirce phase turns P1's odd plane into the ortho one,
     splits the Born weight into an ordinary share cos^2 phi and an ortho share, and is the duality rotation Phi -> e^{i phi} Phi of
     the Ernst dictionary, in which MP superposes along the ordinary direction U = e_r.
  5. The quadratic shadows of the cubic, and the lepton spectrum as the spectrum of one element of J = R I + L.
"""
import numpy as np

rng = np.random.default_rng(516)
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
L = 1.7                                                            # leaf radius for sections 1-2
H1, H2 = 2e-3, 3e-3                                                # inner and outer finite-difference steps


def emb(c):
    ch, th, ph = c
    return np.array([np.cos(ch), np.sin(ch) * np.cos(th), np.sin(ch) * np.sin(th) * np.cos(ph), np.sin(ch) * np.sin(th) * np.sin(ph)])


def ang(x, c):                                                     # angle on the unit S^3, accurate at small angles
    return 2 * np.arcsin(min(1.0, np.sqrt(np.sum((x - c) ** 2)) / 2))


def G_ell(chi, ell):                                               # Lap G = -delta + 1/(2 pi^2 ell^3) on S^3(ell)
    return (np.pi - chi) / np.tan(chi) / (4 * np.pi ** 2 * ell)


def V_gen(c):                                                      # a generic positive potential, not harmonic
    x = emb(c)
    return 1.4 + 0.3 * x[0] + 0.2 * x[1] * x[2] + 0.15 * np.sin(1.3 * x[3] + 0.4)


CEN = [v / np.sqrt(np.sum(v ** 2)) for v in rng.normal(size=(3, 4))]
QS = [0.30, 0.20, 0.25]
QT = sum(QS)


def V_multi(c, ell=L):                                             # three centrades with the uniform compensation
    x = emb(c)
    return 1 + sum(4 * np.pi * q * G_ell(ang(x, ci), ell) for q, ci in zip(QS, CEN))


def V_cot(c, ell=L):                                               # the exactly harmonic seed: body plus antipodal anti-body
    x = emb(c)
    return 1 + sum(q / np.tan(ang(x, ci)) / ell for q, ci in zip(QS, CEN))


STATE = {'V': V_gen}


def metric(y):
    V = STATE['V'](y[1:])
    ch, th = y[1], y[2]
    return np.diag([-V ** -2, V ** 2 * L ** 2, V ** 2 * L ** 2 * np.sin(ch) ** 2, V ** 2 * L ** 2 * np.sin(ch) ** 2 * np.sin(th) ** 2])


def d1(f, y, k, h):
    e = np.zeros(len(y)); e[k] = h
    return (-f(y + 2 * e) + 8 * f(y + e) - 8 * f(y - e) + f(y - 2 * e)) / (12 * h)


def christ(y):
    gi = np.linalg.inv(metric(y))
    DG = np.array([d1(metric, y, k, H1) for k in range(4)])
    return 0.5 * np.einsum('ad,dbc->abc', gi, DG.transpose(1, 0, 2) + DG.transpose(1, 2, 0) - DG)


def ricci(y):
    Ga = christ(y)
    DGa = np.array([d1(christ, y, k, H2) for k in range(4)])
    return (np.einsum('aabc->bc', DGa) - np.einsum('caba->bc', DGa) + np.einsum('aad,dbc->bc', Ga, Ga)
            - np.einsum('acd,dba->bc', Ga, Ga))


def lap_grad(c):                                                   # Laplacian on S^3(ell) and coordinate gradient of V
    h = 2e-3; out = []
    for k in range(3):
        e = np.zeros(3); e[k] = h
        f = lambda s: STATE['V'](c + s * e)
        out.append(((-f(2) + 8 * f(1) - 8 * f(-1) + f(-2)) / (12 * h), (-f(2) + 16 * f(1) - 30 * f(0) + 16 * f(-1) - f(-2)) / (12 * h * h)))
    (Vc, Vcc), (Vt, Vtt), (Vp, Vpp) = out
    ch, th = c[0], c[1]
    lap = (Vcc + 2 / np.tan(ch) * Vc + (Vtt + Vt / np.tan(th)) / np.sin(ch) ** 2 + Vpp / (np.sin(ch) ** 2 * np.sin(th) ** 2)) / L ** 2
    grad = np.array([Vc, Vt, Vp])
    g2 = (Vc ** 2 + Vt ** 2 / np.sin(ch) ** 2 + Vp ** 2 / (np.sin(ch) * np.sin(th)) ** 2) / L ** 2
    return lap, grad, g2


def sample(avoid=None):
    while True:
        c = np.array([rng.uniform(0.5, np.pi - 0.5), rng.uniform(0.5, np.pi - 0.5), rng.uniform(0, 2 * np.pi)])
        if avoid is None or min(min(ang(emb(c), a), ang(emb(c), -a)) for a in avoid) > 0.45:
            return c


print('r516 -- several centrades on the closed leaf, the torsion form of Law I, the quantum phase and the shadows of the cubic')

# =================================================================================================== 1
hdr('1. Majumdar-Papapetrou on the closed leaf')
e1 = 0.0; e1m = 0.0; e2 = 0.0
for Vfun, avoid in [(V_gen, None), (V_multi, CEN)]:
    STATE['V'] = Vfun
    for _ in range(4):
        c = sample(avoid); y = np.r_[0.3, c]
        g = metric(y); gi = np.linalg.inv(g); Ri = ricci(y); G = Ri - 0.5 * g * np.sum(gi * Ri)
        V = Vfun(c); ch, th = c[0], c[1]
        E = np.diag([V, 1 / (V * L), 1 / (V * L * np.sin(ch)), 1 / (V * L * np.sin(ch) * np.sin(th))])
        Gh = E @ G @ E.T
        lap, grad, g2 = lap_grad(c)
        F = np.zeros((4, 4)); F[1:, 0] = -grad / V ** 2; F[0, 1:] = grad / V ** 2
        Fh = E @ F @ E.T
        TEM = (np.einsum('ac,bd,cd->ab', Fh, Fh, ETA) - 0.25 * ETA * np.einsum('ab,cd,ac,bd->', Fh, Fh, ETA, ETA)) / (4 * np.pi)
        rho_c = 3 / (8 * np.pi * L ** 2 * V ** 2); p_c = -rho_c / 3; rho_d = -lap / (4 * np.pi * V ** 3)
        e1 = max(e1, np.abs(Gh - 8 * np.pi * (TEM + np.diag([rho_c + rho_d, p_c, p_c, p_c]))).max() / np.abs(Gh).max())

        def Fup(z):
            cz = z[1:]; Vz = STATE['V'](cz); gz = metric(z); giz = np.linalg.inv(gz); _, gr, _ = lap_grad(cz)
            Fz = np.zeros((4, 4)); Fz[1:, 0] = -gr / Vz ** 2; Fz[0, 1:] = gr / Vz ** 2
            return np.sqrt(-np.linalg.det(gz)) * (giz @ Fz @ giz)

        def Tmed(z):
            Vz = STATE['V'](z[1:]); giz = np.linalg.inv(metric(z)); rc = 3 / (8 * np.pi * L ** 2 * Vz ** 2); u = np.array([Vz, 0, 0, 0])
            return (rc - rc / 3) * np.outer(u, u) - rc / 3 * giz

        D = sum(d1(Fup, y, k, H2)[k] for k in range(4)) / np.sqrt(-np.linalg.det(g))
        e1m = max(e1m, abs(D[0] / (4 * np.pi * V) + rho_d) / (abs(rho_d) + 1e-3))
        Ga = christ(y); Tu = Tmed(y); dT = np.array([d1(Tmed, y, k, H2) for k in range(4)])
        e2 = max(e2, np.abs(np.einsum('mmn->n', dT) + np.einsum('mml,ln->n', Ga, Tu) + np.einsum('nml,ml->n', Ga, Tu)).max() / np.abs(Tu).max())
check('for every potential V -- a generic one and the three-centrade one -- G = 8 pi (T_EM + T_med + T_dust) on the closed leaf, with '
      'the leaf\'s medium T_med = N^2 T_ESU (rho = 3N^2/(8 pi ell^2), p = -rho/3, N = 1/V the lapse) and extremal charged dust '
      'rho_dust = -Lap_h V/(4 pi V^3) (relative residual %s), and Maxwell\'s equations give the dust the charge density sigma = '
      '-rho_dust, |sigma| = rho_dust (residual %s)' % (cap(e1, -7), cap(e1m, -7)), e1 < 1e-7 and e1m < 1e-7)
rho0, Lam = 1 / (4 * np.pi * L ** 2), 1 / L ** 2
e2b = max(abs(3 / (8 * np.pi * L ** 2) - (rho0 + Lam / (8 * np.pi))), abs(-1 / (8 * np.pi * L ** 2) + Lam / (8 * np.pi)))
check('the medium is conserved by itself for every V (relative residual %s), so it stands in hydrostatic equilibrium in the lapse of '
      'any configuration of centrades; at V = 1 it is PG\'s Einstein-static medium, dust rho_0 = 1/(4 pi ell^2) with Lambda = 1/ell^2 '
      '(residual %s), its whole stress multiplied by N^2 elsewhere' % (cap(e2, -10), cap(e2b, -15)), e2 < 1e-10 and e2b < 1e-15)

STATE['V'] = V_multi
e3 = 0.0
for _ in range(6):
    c = sample(CEN)
    lap, _, _ = lap_grad(c)
    e3 = max(e3, abs(lap - 2 * QT / (np.pi * L ** 3)) / (2 * QT / (np.pi * L ** 3)))
vmin = min(V_multi(np.array([rng.uniform(0.02, np.pi - 0.02), rng.uniform(0.02, np.pi - 0.02), rng.uniform(0, 2 * np.pi)])) for _ in range(4000))
STATE['V'] = V_cot
e3c = 0.0
for _ in range(6):
    c = sample(CEN)
    lap, _, _ = lap_grad(c)
    e3c = max(e3c, abs(lap))
cmins = []
for ci in CEN:
    a = -ci; w = rng.normal(size=4); w -= (w @ a) * a; w /= np.sqrt(np.sum(w ** 2)); x = np.cos(0.05) * a + np.sin(0.05) * w
    chx = np.arccos(np.clip(x[0], -1, 1)); thx = np.arccos(np.clip(x[1] / np.sin(chx), -1, 1)); phx = np.arctan2(x[3], x[2])
    cmins.append(V_cot(np.array([chx, thx, phx])))
check('several centrades: V = 1 + sum 4 pi q_i G_ell(d_i) is positive (minimum %.3f over a sample) and has Lap_h V = 2Q/(pi ell^3) '
      'uniform between the centrades (relative residual %s), so the closed leaf forces compensating dust rho_dust = -Q/(2 pi^2 ell^3 V^3) '
      '< 0 everywhere, of total proper mass -Q and charge +Q against the centrades\' mass +Q and charge -Q: on the closed leaf the net mass and '
      'charge vanish, and the compensation is matter of negative mass; the exactly harmonic seed 1 + sum q_i cot(d_i)/ell (Laplacian '
      '%s) pairs each body with an antipodal anti-body and goes negative near the antipodes (%s), a surface V = 0 where g_tt diverges'
      % (vmin, cap(e3, -7), cap(e3c, -7), ', '.join('%.2f' % m for m in cmins)),
      vmin > 1 - QT / (np.pi * L) and e3 < 1e-7 and e3c < 1e-7 and max(cmins) < 0)

errs = []
for ell in [10.0, 100.0, 1000.0]:
    P = [np.array([0.3, 0, 0]), np.array([-0.2, 0.25, 0]), np.array([0, -0.1, 0.35])]
    to3 = lambda p: np.r_[np.cos(np.sqrt(p @ p) / ell), np.sin(np.sqrt(p @ p) / ell) * p / np.sqrt(p @ p)]
    C = [to3(p) for p in P]; err = 0.0
    for _ in range(60):
        p = rng.normal(size=3) * 0.8
        if min(np.sqrt(np.sum((p - pi) ** 2)) for pi in P) < 0.3:
            continue
        x = to3(p)
        Vl = 1 + sum(4 * np.pi * q * G_ell(ang(x, ci), ell) for q, ci in zip(QS, C))
        Vf = 1 + sum(q / np.sqrt(np.sum((p - pi) ** 2)) for q, pi in zip(QS, P))
        err = max(err, abs(Vl - Vf))
    errs.append(err)
ratios = [errs[i] * ell / (QT / np.pi) for i, ell in enumerate([10.0, 100.0, 1000.0])]
check('the ordinary-space extraction limit: at fixed physical positions V_ell tends to the Majumdar-Papapetrou 1 + sum q_i/r_i, with '
      'largest differences %s at ell = 10, 100, 1000, that is Q/(pi ell) times %s, and the medium (~1/ell^2) and the compensating dust '
      '(~Q/ell^3) vanish: several extremal Reissner-Nordstrom centrades in electrovacuum' % (', '.join('%.2g' % e for e in errs),
                                                                                          ', '.join('%.2f' % r for r in ratios)),
      all(0.95 < r < 2.0 for r in ratios) and ratios[2] < ratios[1] < ratios[0] and abs(ratios[2] - 1) < 0.02)

# =================================================================================================== 2
hdr('2. The torsion form of Law I with centrades')


def jac(c):
    ch, th, ph = c
    return np.array([[-np.sin(ch), np.cos(ch) * np.cos(th), np.cos(ch) * np.sin(th) * np.cos(ph), np.cos(ch) * np.sin(th) * np.sin(ph)],
                     [0, -np.sin(ch) * np.sin(th), np.sin(ch) * np.cos(th) * np.cos(ph), np.sin(ch) * np.cos(th) * np.sin(ph)],
                     [0, 0, -np.sin(ch) * np.sin(th) * np.sin(ph), np.sin(ch) * np.sin(th) * np.cos(ph)]])


def lane_fields(x, lane):
    x1, x2, x3, x4 = x
    if lane == 'L':                                                # q*i, q*j, q*k: left-invariant
        return [np.array([-x2, x1, x4, -x3]), np.array([-x3, -x4, x1, x2]), np.array([-x4, x3, -x2, x1])]
    return [np.array([-x2, x1, -x4, x3]), np.array([-x3, x4, x1, -x2]), np.array([-x4, -x3, x2, x1])]   # i*q, j*q, k*q


def frame(y, lane):
    c = y[1:]; V = STATE['V'](c); J = jac(c); nrm = np.array([1, np.sin(c[0]) ** 2, (np.sin(c[0]) * np.sin(c[1])) ** 2])
    Ef = np.zeros((4, 4)); Ef[0, 0] = V
    for a, W in enumerate(lane_fields(emb(c), lane)):
        Ef[a + 1, 1:] = (J @ W) / nrm / (V * L)
    return Ef


def torsion(y, lane):
    Ef = frame(y, lane)
    dE = np.array([d1(lambda z: frame(z, lane), y, k, H1) for k in range(4)])
    Th = np.linalg.inv(Ef).T
    br = np.einsum('bn,ncm->bcm', Ef, dE) - np.einsum('cn,nbm->bcm', Ef, dE)
    return -np.einsum('am,bcm->abc', Th, br)


def tscalar(T):
    Tl = np.einsum('ad,dbc->abc', ETA, T)
    Tu = np.einsum('ad,be,cf,def->abc', ETA, ETA, ETA, Tl)
    v = np.einsum('aab->b', T)
    return 0.25 * np.sum(Tu * Tl) + 0.5 * np.einsum('abc,cba->', Tu, Tl) - v @ ETA @ v, v


def two_div_v(y, lane):
    def flux(z):
        _, v = tscalar(torsion(z, lane))
        return np.sqrt(-np.linalg.det(metric(z))) * ((ETA @ v) @ frame(z, lane))
    return 2 * sum(d1(flux, y, k, H2)[k] for k in range(4)) / np.sqrt(-np.linalg.det(metric(y)))


e5 = 0.0; e5c = 0.0; e6 = 0.0; e6b = 0.0
for Vfun, avoid in [(V_gen, None), (V_multi, CEN)]:
    STATE['V'] = Vfun
    for _ in range(3):
        c = sample(avoid); y = np.r_[0.3, c]
        V = Vfun(c); lap, _, g2 = lap_grad(c)
        TL, vL = tscalar(torsion(y, 'L')); TR, vR = tscalar(torsion(y, 'R'))
        rho_em = g2 / V ** 4 / (8 * np.pi); rho_d = -lap / (4 * np.pi * V ** 3)
        vLc = vL @ np.linalg.inv(frame(y, 'L')).T; vRc = vR @ np.linalg.inv(frame(y, 'R')).T   # v_mu = v_b theta^b_mu
        e5 = max(e5, abs(TL - TR), np.abs(vLc - vRc).max())
        e5c = max(e5c, abs(TL - (16 * np.pi * rho_em - 6 / (L ** 2 * V ** 2))))
        g = metric(y); Rs = np.sum(np.linalg.inv(g) * ricci(y))
        for lane, TT in [('L', TL), ('R', TR)]:
            B = two_div_v(y, lane)
            e6 = max(e6, abs(Rs + TT - B))
            e6b = max(e6b, abs(B - 8 * np.pi * (rho_d + 2 * rho_em)), abs(Rs - (6 / (L ** 2 * V ** 2) + 8 * np.pi * rho_d)))
check('the two lanes carried by V (e_0 = V d_t, e_a = X_a/(V ell)) have the same torsion covector, v = -d ln V, and equal torsion scalars at every point '
      '(residual %s), and TT = 16 pi rho_EM - 6 N^2/ell^2: the round value -6/ell^2 times the squared lapse, plus 16 pi times the '
      'electric energy density (residual %s)' % (cap(e5, -10), cap(e5c, -8)), e5 < 1e-10 and e5c < 1e-8)
check('Law I\'s torsion form holds exactly with centrades, R = -TT + 2 div v for each lane (residual %s), and its boundary term is '
      '2 div v = 8 pi (rho_dust + 2 rho_EM) with R = 6N^2/ell^2 + 8 pi rho_dust (residual %s): the trace is carried by the medium and '
      'the dust, never by the field, and the field\'s energy enters only the boundary term, which vanishes exactly where V is constant'
      % (cap(e6, -8), cap(e6b, -8)), e6 < 1e-8 and e6b < 1e-8)

# =================================================================================================== 3
hdr('3. Rotation and the lanes')
e7 = 0.0; e7b = 0.0
eps3 = np.zeros((3, 3, 3))
for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
    eps3[i, j, k], eps3[j, i, k] = 1.0, -1.0
for _ in range(200):
    S = rng.normal(size=(3, 3, 3)); S = S - S.transpose(0, 2, 1)   # a generic spatial torsion, antisymmetric in its lower pair
    kap = rng.normal()
    lap0 = rng.normal(size=3); gm = rng.normal(size=(3, 3)); gm = gm - gm.T

    def build(sign, with_lapse, with_gm):
        T = np.zeros((4, 4, 4))
        T[1:, 1:, 1:] = S + sign * kap * eps3
        if with_lapse:
            T[0, 0, 1:] = lap0; T[0, 1:, 0] = -lap0
        if with_gm:
            T[0, 1:, 1:] = gm
        return tscalar(T)[0]
    d_full = build(1, True, True) - build(-1, True, True)
    d_sp = build(1, False, False) - build(-1, False, False)
    e7 = max(e7, abs(d_full - d_sp))
    e7b = max(e7b, abs((build(1, True, True) - build(1, True, False)) + 0.5 * np.sum(np.triu(gm, 1) ** 2)),
              abs((build(-1, True, True) - build(-1, True, False)) + 0.5 * np.sum(np.triu(gm, 1) ** 2)))
check('for a stationary frame e_0 = sqrt(F)(dt + omega) with spatial frames that have no time legs, the difference of the two lanes\' '
      'torsion scalars does not depend on the time torsion at all (residual %s), and the gravitomagnetic torsion T^0_ij = sqrt(F) '
      'd omega_ij enters TT only as -(1/2) sum_(i<j) (T^0_ij)^2, the same for both lanes (residual %s): a rotating body can tell the '
      'lanes apart only through the shape of its spatial metric, never through its frame dragging, and by Section 2 not at all when '
      'the spatial metric is conformally round' % (cap(e7, -12), cap(e7b, -12)), e7 < 1e-12 and e7b < 1e-12)

# =================================================================================================== 4
hdr('4. Ordinary, ortho and the quantum phase at PG\'s spotlight')


def Xv(v, t=0.0):
    a, b, d, f, x, y, r, tt = v
    w, z = x + 1j * y, r - 1j * tt
    return np.array([[a + 1j * b, z, d], [w, -2 * a, np.conj(z)], [f, np.conj(w), a - 1j * b]], dtype=complex) + t * np.eye(3)


unit = lambda k: Xv(np.eye(8)[k])
A_, b_, M_, N_ = unit(0), unit(1), unit(2) + unit(3), unit(2) - unit(3)
ex, ey, er, et = unit(4), unit(5), unit(6), unit(7)
Bf = lambda X, Y: 0.5 * np.trace(X @ Y).real
gram = lambda S, T: np.array([[Bf(X, Y) for Y in T] for X in S])
P1 = [A_, M_, ex, er]; P1c = [b_, N_, ey, et]
sig = lambda Gm: (int(np.sum(np.linalg.eigvalsh(Gm) > 1e-9)), int(np.sum(np.linalg.eigvalsh(Gm) < -1e-9)))
s1, s2, s3 = sig(gram(P1, P1)), sig(gram(P1c, P1c)), np.abs(gram(P1, P1c)).max()
check('the selected plane P1 = span{A, M, e_x, e_r} has signature %s and its complement span{b, N, e_y, e_t} signature %s, '
      'B-orthogonal to it (largest cross pairing %s): the (4,4) pairing is ordinary (3,1) plus ortho (1,3)' % (s1, s2, cap(s3, -12)),
      s1 == (3, 1) and s2 == (1, 3) and s3 < 1e-12)

e9 = 0.0; sigs = set()
for phi in rng.uniform(-np.pi, np.pi, size=20):
    D = np.diag([1, np.exp(1j * phi), 1]); Di = np.diag([1, np.exp(-1j * phi), 1])
    for X in [A_, M_, b_, N_]:
        e9 = max(e9, np.abs(D @ X @ Di - X).max())
    e9 = max(e9, np.abs(D @ ex @ Di - (np.cos(phi) * ex + np.sin(phi) * ey)).max(), np.abs(D @ er @ Di - (np.cos(phi) * er + np.sin(phi) * et)).max())
    sigs.add(sig(gram([A_, M_, D @ ex @ Di, D @ er @ Di], [A_, M_, D @ ex @ Di, D @ er @ Di])))
Dq = np.diag([1, 1j, 1]); Dqi = np.diag([1, -1j, 1])
e9q = max(np.abs(Dq @ ex @ Dqi - ey).max(), np.abs(Dq @ er @ Dqi - et).max())
Jt = np.array([[0, 1], [1, 0]], complex)
adj2 = lambda x: np.array([[x[1, 1], -x[0, 1]], [-x[1, 0], x[0, 0]]])
e9w = 0.0; e9s = 0.0
for _ in range(100):
    a, N, bb = rng.normal(size=3) * 0.5
    M = np.sqrt(a * a + N * N + bb * bb) + rng.uniform(0.2, 1.5)
    for bval in [0.0, bb]:
        x = np.array([[a + 1j * bval, N + M], [M - N, a - 1j * bval]])
        H = -Jt @ adj2(x)
        Wf = lambda p: (p.conj() @ H @ p).real
        p = rng.normal(size=2) + 1j * rng.normal(size=2); pR, pI = p.real.astype(complex), p.imag.astype(complex)
        cross = 2 * bval * (p.real[0] * p.imag[1] - p.real[1] * p.imag[0])
        e9w = max(e9w, abs(Wf(p) - Wf(pR) - Wf(pI) - cross))
    p0 = rng.normal(size=2).astype(complex); phi = rng.uniform(-np.pi, np.pi); p = np.exp(-1j * phi) * p0
    e9s = max(e9s, abs(Wf(p.real.astype(complex)) / Wf(p) - np.cos(phi) ** 2))
check('the Peirce phase diag(1, e^{i phi}, 1) fixes A, M, b and N and turns e_x and e_r toward e_y and e_t by phi (residual %s); every '
      'turned plane P1(phi) is Lorentzian (signatures %s), and the quarter turn carries P1\'s odd plane onto the ortho odd plane '
      '(residual %s); for an observer x the Born weight is W(psi) = W(Re psi) + W(Im psi) + 2b (Re psi_1 Im psi_2 - Re psi_2 Im psi_1), '
      'with no cross term when x has no ortho component b (residual %s), so an amplitude of phase phi has the ordinary share cos^2 phi '
      '(residual %s)' % (cap(e9, -12), sorted(sigs), cap(e9q, -12), cap(e9w, -12), cap(e9s, -12)),
      e9 < 1e-12 and sigs == {(3, 1)} and e9q < 1e-12 and e9w < 1e-12 and e9s < 1e-12)

J3 = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], complex)
Xline = lambda v: np.outer(v, v.conj()) @ J3 / (v.conj() @ J3 @ v).real - np.eye(3) / 3
e10 = 0.0; e10b = 0.0
for _ in range(50):
    Phi = rng.normal() + 1j * rng.normal(); Er = rng.normal() + 1j * rng.normal()
    Er = Er + (abs(Er) + abs(Phi) ** 2 + 0.5)                     # keeps Re E + |Phi|^2 > 0
    v = np.array([1, Phi, Er / 2]); phi = rng.uniform(-np.pi, np.pi)
    D = np.diag([1, np.exp(1j * phi), 1]); Di = np.diag([1, np.exp(-1j * phi), 1])
    X = Xline(v)
    e10 = max(e10, abs((v.conj() @ J3 @ v).real - (Er.real + abs(Phi) ** 2)), np.abs(D @ X @ Di - Xline(np.array([1, np.exp(1j * phi) * Phi, Er / 2]))).max())
    Hh = rng.uniform(0.5, 3.0)
    Xmp = Xline(np.array([Hh, 1, 0]))
    e10b = max(e10b, np.abs(Xmp - (-A_ / 3 + Hh * er + (Hh * er) @ (Hh * er))).max(), np.abs(er @ er @ er).max(),
               np.abs(D @ Xmp @ Di - (-A_ / 3 + Hh * (np.cos(phi) * er + np.sin(phi) * et) + Hh ** 2 * (er @ er))).max())
check('in the Ernst dictionary X(v) = v v^dag J/(v^dag J v) - I/3 with v = (1, Phi, E/2) (r501), v^dag J v = Re E + |Phi|^2 is the lapse '
      'and the Peirce phase is the electric-magnetic duality rotation Phi -> e^{i phi} Phi (residual %s): the block carries the '
      'gravitational potential E, the odd slot the electromagnetic Phi; Majumdar-Papapetrou\'s line (H, 1, 0) is X = -A/3 + H U + (HU)^2 '
      'with U = e_r, an ordinary direction, U^3 = 0, and its duality rotation superposes along cos phi e_r + sin phi e_t, half ordinary '
      'and half ortho at phi = pi/4 (residual %s)' % (cap(e10, -12), cap(e10b, -12)), e10 < 1e-12 and e10b < 1e-12)

# =================================================================================================== 5
hdr('5. The quadratic shadows of the cubic, and the lepton spectrum')
e11 = 0.0
for _ in range(30):
    X = Xv(rng.normal(size=8), rng.normal()) * 0.3; Y = Xv(rng.normal(size=8), rng.normal()) * 0.3
    h = 1e-3
    Fm = lambda s, u: np.log(np.linalg.det(np.eye(3) + s * X + u * Y).real)
    mixed = (Fm(h, h) - Fm(h, -h) - Fm(-h, h) + Fm(-h, -h)) / (4 * h * h)
    e11 = max(e11, abs(-mixed - np.trace(X @ Y).real) / (1 + abs(np.trace(X @ Y))))
    adj3 = lambda Z: np.linalg.det(Z) * np.linalg.inv(Z)
    e11 = max(e11, abs(np.linalg.det(X + Y) - np.linalg.det(X) - np.linalg.det(Y) - np.trace(adj3(X) @ Y) - np.trace(X @ adj3(Y))) / (1 + abs(np.linalg.det(X + Y))))
    E22 = np.zeros((3, 3), complex); E22[1, 1] = 1
    x = X[np.ix_([0, 2], [0, 2])]
    e11 = max(e11, abs((np.linalg.det(X + 1e-4 * E22) - np.linalg.det(X - 1e-4 * E22)) / 2e-4 - np.linalg.det(x)))
I3 = np.eye(3, dtype=complex); Yd = np.diag([1.0, -1.0, 1.0]).astype(complex)
add1 = abs(np.linalg.det(I3 + Yd) - np.linalg.det(I3) - np.linalg.det(Yd)); orth1 = 0.5 * np.trace(I3 @ Yd).real
add2 = abs(np.linalg.det(A_ + M_) - np.linalg.det(A_) - np.linalg.det(M_)).real; orth2 = Bf(A_, M_)
check('the quadratic forms are shadows of the cubic: -d^2 log N at the identity is the trace form (relative residual %s, which also '
      'covers the polarization N(X+Y) = N(X) + N(Y) + T(X#, Y) + T(X, Y#) and dN/d alpha = det x at the spotlight, the Minkowski '
      'interval of the block); cubic additivity is its own condition: I and diag(1, -1, 1) add cubically (defect %s) with B = %.1f, '
      'while A and M are B-orthogonal (B = %.1f) and do not (defect %.1f)' % (cap(e11, -5), cap(add1, -12), orth1, orth2, add2),
      e11 < 1e-5 and add1 < 1e-12 and abs(orth1) > 0.1 and abs(orth2) < 1e-12 and add2 > 0.1)

me, mmu = 0.51099895000, 105.6583755                              # MeV, CODATA 2018
a, b = np.sqrt(me), np.sqrt(mmu)
c = 2 * (a + b) + np.sqrt(3 * (a * a + b * b + 4 * a * b))        # the root of 3 tr J^2 = 2 (tr J)^2 above sqrt(m_mu)
mtau = c * c
sq = np.array([c, a, b]); t0 = sq.sum() / 3; Xs = sq - t0
Bxx = 0.5 * np.sum(Xs ** 2); Dx = np.prod(Xs)
K = np.sum(sq ** 2) / np.sum(sq) ** 2
delta = np.arccos((c / t0 - 1) / np.sqrt(2))
e12 = max(abs(K - (1 / 3 + 2 * Bxx / (9 * t0 ** 2))), abs(Bxx - 1.5 * t0 ** 2) / t0 ** 2,
          abs(np.cos(3 * delta) - 1.5 * np.sqrt(3) * Dx / Bxx ** 1.5),
          np.abs(np.sort(sq) - np.sort(t0 * (1 + np.sqrt(2) * np.cos(delta + 2 * np.pi * np.arange(3) / 3)))).max() / t0)
cosang = np.sum(sq) / (np.sqrt(3) * np.sqrt(np.sum(sq ** 2)))
lam = Xs; aa = -lam[2] / 2; ss = (lam[0] - lam[1]) / 2
Xl = Xv([aa, 0, ss, ss, 0, 0, 0, 0], t0)
e12b = np.abs(np.sort(np.linalg.eigvals(Xl).real) - np.sort(sq)).max() / t0
check('for J = tI + X with eigenvalues sqrt(m_k), Koide\'s K = 1/3 + 2B(X,X)/(9t^2), so K = 2/3 is B(X,X) = (3/2)t^2, J at %.4f degrees '
      'to the identity in the trace form, and Brannen\'s phase is cos 3 delta = (3 sqrt3/2) D(X)/B(X,X)^(3/2) (residual %s); from '
      'm_e and m_mu (CODATA) the cone gives m_tau = %.3f MeV with delta = %.6f against 2/9 = %.6f, and that spectrum is the spectrum '
      'of one element of PG\'s slice (residual %s)' % (np.degrees(np.arccos(cosang)), cap(e12, -12), mtau, delta, 2 / 9, cap(e12b, -12)),
      e12 < 1e-12 and e12b < 1e-12 and abs(np.degrees(np.arccos(cosang)) - 45) < 1e-9)
print('\nchecks passed: %d of %d' % tuple(NPASS))
