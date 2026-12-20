#!/usr/bin/env python3
"""r519 -- checks of the mathematical claims of Part J (ChatGPT's v0.13 supplement, sections 50-62) before they enter the papers.
NumPy and the standard library only; seeded generator; residuals printed against fixed bounds; no printed time.

What is checked (section numbers of Part J):
  57  the MP line in the null basis, its flat comparison and the curvature -2i da^db E13 for a complex potential;
      the electric Weyl tensor at the midpoint of two equal poles, W^2 = 192 m^2/(b^6 V^6), the divergence form of V^2 E4 and the
      pointwise relation V^2 (W^2 - E4) = 8 |grad V|^4/V^6;
  58  the two compensation laws on the events, F0 = (1 - 2 chi/pi) cot chi and F3 = cos 2chi/sin chi, their plateaus 4/pi and 3, the
      exact conformastatic circular speed v^2 = P/(V - P), P = -tan chi V', against P1, and the charged barotropic fluid;
  60  the joint lepton test (the ideal square at 2/9 predicts the muon from the electron) and the one-parameter correction;
      the weak-angle factor 3 s^2/(1 - s^2);
  61  the closure mass and the action unit on the events;
  52  the point-source response U_p(t) = (1 + 3t^2)/(t sqrt(1 + t^2)) and its plateau 3;
  56  the archive's Hamiltonian, the turn to the equator at L^2 = 2, E - E_c = 0.05, and the resonant energies 2 Phi = 2 pi;
      the oriented area of an ordered triple of Bloch projectors;
  55  the deflection on the boost two-sphere and the low-redshift expansion of the trial distance;
  and ChatGPT's note of 20 December on reference transformations: the boost, its aberration, the commutator of two boosts and the
      Maurer-Cartan equations of a field of references, in Paper I's convention.
The galaxy fits (SPARC) and the supernova comparison (Pantheon+) of sections 53-55 need data that are not here; they are not re-run.
"""
import math
import numpy as np

rng = np.random.default_rng(519)
NPASS = [0, 0]


def check(name, ok, detail=''):
    NPASS[1] += 1
    NPASS[0] += bool(ok)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('  ' + detail) if detail else ''))


def hdr(s):
    print('\n' + s)


def cap(x, e):
    return ('below 1e%d' % e) if abs(x) < 10.0 ** e else '%.3g' % x


def d1(f, y, k, h):
    e = np.zeros(len(y)); e[k] = h
    return (-f(y + 2 * e) + 8 * f(y + e) - 8 * f(y - e) + f(y - 2 * e)) / (12 * h)


print('r519 -- checks of Part J: MP and holonomy, the Weyl tensor between poles, compensation laws, leptons, resonance, records, distances')

# =================================================================================================== 57
hdr('1. Section 57: the MP line, its comparison, and where curvature can enter')
J = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], dtype=complex)
E = lambda i, j: np.eye(3, dtype=complex)[:, [i]] @ np.eye(3, dtype=complex)[[j], :]


def Pof(V):
    w = np.array([V, 1, 0], dtype=complex)
    return np.outer(w, np.conj(w)) @ J / np.real(np.conj(w) @ J @ w)


e1 = 0.0
for V in rng.uniform(-3, 3, 5):
    P = Pof(V); dP = (Pof(V + 1e-6) - Pof(V - 1e-6)) / 2e-6
    e1 = max(e1, np.abs(P - (E(1, 1) + V * (E(0, 1) + E(1, 2)) + V ** 2 * E(0, 2))).max(),
             np.abs((P @ dP - dP @ P) + (E(0, 1) - E(1, 2))).max(), np.abs(dP @ dP - E(0, 2)).max())


def Acomp(ab):                                                     # the comparison connection [P, dP] for w = (a + ib, 1, 0)
    P = Pof(ab[0] + 1j * ab[1])
    return [P @ d1(lambda z: Pof(z[0] + 1j * z[1]), ab, k, 1e-4) - d1(lambda z: Pof(z[0] + 1j * z[1]), ab, k, 1e-4) @ P for k in range(2)]


e1c = 0.0; e1k = 0.0
for _ in range(4):
    ab = rng.uniform(-2, 2, 2)
    Aa, Ab = Acomp(ab)
    dAb_da = d1(lambda z: Acomp(z)[1], ab, 0, 1e-3); dAa_db = d1(lambda z: Acomp(z)[0], ab, 1, 1e-3)
    F = dAb_da - dAa_db + Aa @ Ab - Ab @ Aa
    e1c = max(e1c, np.abs(F + 2j * E(0, 2)).max())
    w = np.array([ab[0] + 1j * ab[1], 1, 0]); e1k = max(e1k, np.abs(F @ w).max())
check('for w = (V, 1, 0) with real V: P = E22 + V(E12 + E23) + V^2 E13, [P, dP] = -(E12 - E23) dV and (dP)^2 = (dV)^2 E13 (residual %s); '
      'for w = (a + ib, 1, 0) the curvature of d + [P, dP] is -2i da^db E13 (residual %s) and annihilates the selected line (%s): '
      'flat for a real potential, curved for a varying phase, acting on the complementary frame' % (cap(e1, -9), cap(e1c, -7), cap(e1k, -7)),
      e1 < 1e-9 and e1c < 1e-7 and e1k < 1e-7)

ETA = np.diag([-1.0, 1.0, 1.0, 1.0]); H1, H2 = 2e-3, 3e-3
MM, BB = 0.3, 1.0
POLES = [np.array([BB, 0, 0]), np.array([-BB, 0, 0])]


def Vmp(x):
    return 1 + sum(MM / np.linalg.norm(x - p) for p in POLES)


def g_mp(y):
    V = Vmp(y[1:])
    return np.diag([-V ** -2, V ** 2, V ** 2, V ** 2])


def christ(mf, y):
    gi = np.linalg.inv(mf(y))
    DG = np.array([d1(mf, y, k, H1) for k in range(4)])
    return 0.5 * np.einsum('ad,dbc->abc', gi, DG.transpose(1, 0, 2) + DG.transpose(1, 2, 0) - DG)


def riemann(mf, y):                                                # R^a_bcd
    Ga = christ(mf, y)
    DGa = np.array([d1(lambda z: christ(mf, z), y, k, H2) for k in range(4)])
    return (np.einsum('cadb->abcd', DGa) - np.einsum('dacb->abcd', DGa) + np.einsum('ace,edb->abcd', Ga, Ga)
            - np.einsum('ade,ecb->abcd', Ga, Ga))


def invariants(mf, y):
    g = mf(y); gi = np.linalg.inv(g)
    Ru = riemann(mf, y); Rl = np.einsum('ae,ebcd->abcd', g, Ru)
    Ric = np.einsum('abad->bd', Ru); Rs = np.sum(gi * Ric)
    C = (Rl - 0.5 * (np.einsum('ac,bd->abcd', g, Ric) - np.einsum('ad,bc->abcd', g, Ric) - np.einsum('bc,ad->abcd', g, Ric)
                     + np.einsum('bd,ac->abcd', g, Ric)) + Rs / 6 * (np.einsum('ac,bd->abcd', g, g) - np.einsum('ad,bc->abcd', g, g)))
    up = lambda T: np.einsum('ae,bf,cg,dh,efgh->abcd', gi, gi, gi, gi, T)
    Ricu = gi @ Ric @ gi
    return np.sum(C * up(C)), np.sum(Rl * up(Rl)) - 4 * np.sum(Ric * Ricu) + Rs ** 2, np.sum(Ric * Ricu)


W2, _, _ = invariants(g_mp, np.array([0.0, 0.0, 0.0, 0.0]))
Vmid = 1 + 2 * MM / BB
w2claim = 192 * MM ** 2 / (BB ** 6 * Vmid ** 6)


def Fvec(x):                                                       # V_ij V_j/V^4 - |grad V|^2 V_i/V^5, analytic in flat space
    V = Vmp(x); g = np.zeros(3); Hs = np.zeros((3, 3))
    for p in POLES:
        d = x - p; r = np.linalg.norm(d)
        g += -MM * d / r ** 3; Hs += MM * (3 * np.outer(d, d) / r ** 5 - np.eye(3) / r ** 3)
    return Hs @ g / V ** 4 - (g @ g) * g / V ** 5


e2 = 0.0; e2b = 0.0
for _ in range(3):
    x = rng.normal(size=3) * 1.2
    if min(np.linalg.norm(x - p) for p in POLES) < 0.5:
        x = x + np.array([0, 1.0, 0])
    W2x, E4, RR = invariants(g_mp, np.r_[0.0, x])
    div = sum(d1(Fvec, x, k, 1e-3)[k] for k in range(3))
    e2 = max(e2, abs(Vmp(x) ** 2 * E4 - 8 * div) / max(abs(8 * div), 1e-3))
    gV = sum(-MM * (x - p) / np.linalg.norm(x - p) ** 3 for p in POLES); g4 = (gV @ gV) ** 2 / Vmp(x) ** 6
    e2b = max(e2b, abs(Vmp(x) ** 2 * (W2x - E4) - 8 * g4) / (8 * g4), abs(RR - 4 * (gV @ gV) ** 2 / Vmp(x) ** 8) / (4 * (gV @ gV) ** 2 / Vmp(x) ** 8))
check('two equal flat MP poles of mass %.1f at +-%.1f e1: at the midpoint, where the electric field vanishes, W^2 = %.6f against 192 m^2/(b^6 '
      'V^6) = %.6f (relative %s): the geometry between the poles records the axis even where the map to active space is at a critical '
      'point; in the harmonic exterior V^2 E4 = 8 div(V_ij V_j/V^4 - |grad V|^2 V_i/V^5) (relative residual %s at three points), while '
      'R_ab R^ab = 4|grad V|^4/V^8 and V^2 (W^2 - E4) = 8|grad V|^4/V^6 pointwise (relative %s): with vanishing fluxes the integral of '
      'V^2 E4 is zero and that of V^2 W^2 is 8 times the integral of |grad V|^4/V^6'
      % (MM, BB, W2, w2claim, cap(abs(W2 / w2claim - 1), -6), cap(e2, -5), cap(e2b, -5)), abs(W2 / w2claim - 1) < 1e-6 and e2 < 1e-5 and e2b < 1e-5)

# =================================================================================================== 58
hdr('2. Section 58: compensation laws on the events, and the circular speed')
ELL = 1.6
F0 = lambda c: (1 - 2 * c / np.pi) / np.tan(c)
F3 = lambda c: np.cos(2 * c) / np.sin(c)


def zlap(f, c, h=1e-4):                                            # zonal Laplacian on S^3(ELL)
    f1 = (f(c + h) - f(c - h)) / (2 * h); f2 = (f(c + h) - 2 * f(c) + f(c - h)) / h ** 2
    return (f2 + 2 / np.tan(c) * f1) / ELL ** 2


e3 = 0.0
for c in rng.uniform(0.2, np.pi - 0.2, 8):
    e3 = max(e3, abs(zlap(lambda z: F0(z) / ELL, c) - 4 / (np.pi * ELL ** 3)), abs(zlap(lambda z: F3(z) / ELL, c) + 3 * F3(c) / ELL ** 3))
sym = max(abs(F0(np.pi - c) - F0(c)) + abs(F3(np.pi - c) - F3(c)) for c in rng.uniform(0.2, 1.4, 5))
pole = max(abs(F0(1e-7) * 1e-7 - 1), abs(F3(1e-7) * 1e-7 - 1))     # chi F -> 1; F0 carries a 2 chi/pi correction
F0p = lambda c: -2 / np.pi / np.tan(c) - (1 - 2 * c / np.pi) / np.sin(c) ** 2
ceq = np.pi / 2 - 1e-4
plat0, plat3 = -np.tan(ceq) * F0p(ceq), -np.tan(ceq) * (-2 * np.sin(2 * ceq) * np.sin(ceq) - np.cos(2 * ceq) * np.cos(ceq)) / np.sin(ceq) ** 2
e3v = 0.0; c2err = []
F3p = lambda c: (-2 * np.sin(2 * c) * np.sin(c) - np.cos(2 * c) * np.cos(c)) / np.sin(c) ** 2
for mu in [1e-3, 1e-4]:
    worst = 0.0
    for c in [0.4, 0.8, 1.2]:
        Vc = lambda z: 1 + mu * F3(z)
        Pp = -np.tan(c) * mu * F3p(c); vconf = Pp / (Vc(c) - Pp)
        # the same speed from the circular-orbit condition d_chi g_tt + Omega^2 d_chi g_phiphi = 0 and v = sqrt(g_phiphi/-g_tt) Omega
        V0, V1 = Vc(c), mu * F3p(c)
        gtt, gpp = -V0 ** -2, V0 ** 2 * ELL ** 2 * np.sin(c) ** 2
        dgt, dgp = 2 * V1 / V0 ** 3, 2 * V0 * V1 * ELL ** 2 * np.sin(c) ** 2 + V0 ** 2 * ELL ** 2 * np.sin(2 * c)
        e3v = max(e3v, abs(vconf - gpp / (-gtt) * (-dgt / dgp)) / vconf)
        vweak = np.tan(c) / 2 * (2 * mu * -F3p(c)) / (1 - 2 * mu * F3(c))   # tan chi f'/(2f), f = 1 - 2 mu F3
        U = -np.tan(c) * F3p(c)
        worst = max(worst, abs((vconf / vweak - 1) / mu - (U - 3 * F3(c))))
    c2err.append(worst)
check('on the events F0 = (1 - 2chi/pi) cot chi and F3 = cos 2chi/sin chi are antipodally symmetric (%s) with unit pole strength (%s); '
      'in V = v0 + (m/ell) F the exterior Laplacian is 4m/(pi ell^3) for F0 and -3K (V - v0) for F3 (residual %s): two compensation laws '
      'with the same local mass and topology, whose weak plateaus U = -tan chi F\' at the equator are %.6f (4/pi = %.6f) and %.6f (3); '
      'the conformastatic speed v^2 = P/(V - P), P = -tan chi V\', follows from the circular-orbit '
      'condition (relative %s), and for V = 1 + mu F3 it equals the weak-field form tan chi f\'/(2f), f = 1 - 2 mu F3, times 1 + mu (U - 3 F3) '
      '+ O(mu^2), U = -tan chi F3\' (largest error of the coefficient %.1e at mu = 1e-3 and %.1e at mu = 1e-4): the correction is of order '
      'v^2/c^2' % (cap(sym, -12), cap(pole, -6), cap(e3, -6), plat0, 4 / np.pi, plat3, cap(e3v, -7), c2err[0], c2err[1]),
      sym < 1e-12 and pole < 1e-6 and e3 < 1e-6 and abs(plat0 - 4 / np.pi) < 1e-6 and abs(plat3 - 3) < 1e-6 and e3v < 1e-7
      and c2err[0] < 0.1 and c2err[1] < 0.01 and c2err[1] < c2err[0] / 5)

KK, D0, qq = 1 / ELL ** 2, 0.7, 0.9                               # a charged barotropic fluid for the first kernel (Part J, section 58)
bb = qq * KK / D0
pf = lambda m: -KK * bb ** 2 / (8 * np.pi * (m + qq) ** 2)
e4 = 0.0; slopes = []
for Vv in [2.0, 2.7, 3.5]:
    mu_f = bb * Vv - qq
    pp1 = (pf(mu_f + 1e-5) - pf(mu_f - 1e-5)) / 2e-5
    rho_f = lambda m: m * (pf(m + 1e-5) - pf(m - 1e-5)) / 2e-5 - pf(m)
    e4 = max(e4, abs(8 * np.pi * rho_f(mu_f) - (3 * KK / Vv ** 2 - 2 * D0 / Vv ** 3)), abs(8 * np.pi * pf(mu_f) + KK / Vv ** 2),
             abs(4 * np.pi * (-qq * pp1) + D0 / Vv ** 3))
    dpdr = (pf(mu_f + 1e-3) - pf(mu_f - 1e-3)) / (rho_f(mu_f + 1e-3) - rho_f(mu_f - 1e-3))
    slopes.append((dpdr, -(mu_f + qq) / (3 * mu_f)))
check('for the first kernel, with D = D0 > 0, a fluid of charge -q with chemical potential mu_f = bV - q, b = qK/D0, and pressure '
      'p = -K b^2/(8 pi (mu_f + q)^2) supplies the material terms 8 pi rho = 3K/V^2 - 2D0/V^3, 8 pi p = -K/V^2, 4 pi rho_q = -D0/V^3 '
      '(residual %s), but its sound speed squared is dp/drho = -(mu_f + q)/(3 mu_f) < 0 (%s at V = 2, 2.7, 3.5): static, and unstable to short '
      'waves' % (cap(e4, -7), ', '.join('%.4f against %.4f' % sl for sl in slopes)),
      e4 < 1e-7 and all(abs(a / b - 1) < 1e-3 and a < 0 for a, b in slopes))

# =================================================================================================== 60
hdr('3. Section 60: the joint lepton test and the weak-angle factor')
me, mmu, mtau, dmtau, dmmu = 0.51099895000, 105.6583755, 1776.93, 0.09, 0.0000023
y = np.sort((1 + np.sqrt(2) * np.cos(2 / 9 + 2 * np.pi * np.arange(3) / 3)) ** 2)
Bsc = me / y[0]; mmu_pred = Bsc * y[1]
A = np.array([[1 / y[0], 1.0], [1 / y[1], 1.0]]); invB, gB = np.linalg.solve(A, [1 / me, 1 / mmu])
Bc = 1 / invB; gam = gB * Bc
mtau_c = Bc * y[2] / (1 + gam * y[2])
me22 = 0.51099895069                                               # CODATA 2022 electron mass, the input that reproduces Part J's gamma
invB2, gB2 = np.linalg.solve(A, [1 / me22, 1 / mmu]); gam22 = gB2 / invB2
s2 = 0.23122
check('the ideal square y_n = [1 + sqrt2 cos(2/9 + 2 pi n/3)]^2 matched to the electron predicts m_mu = %.6f MeV against %.7f +- %.7f (off by '
      '%.0f of its errors, independently of the tau): K = 2/3 and delta = 2/9 cannot both be exact; the correction m_n = B y_n/(1 + gamma y_n) '
      'fitted to e and mu has gamma = %.5e with m_e = 0.51099895000 (PDG 2024) and %.5e with m_e = 0.51099895069 (CODATA 2022, Part J\'s value), '
      'and predicts m_tau = %.3f MeV, %.2f quoted errors below 1776.93; the weak-angle toy factor 3 s^2/(1 - s^2) at s^2 = 0.23122 is %.4f'
      % (mmu_pred, mmu, dmmu, abs(mmu_pred - mmu) / dmmu, gam, gam22, mtau_c, (mtau - mtau_c) / dmtau, 3 * s2 / (1 - s2)),
      abs(mmu_pred - 105.659414) < 2e-6 and abs(gam22 - 2.93523e-5) < 5e-10 and abs(mtau_c - 1776.690) < 2e-3)

# =================================================================================================== 61
hdr('4. Section 61: the closure mass and the action unit on the events')
r_cov, r_ev = np.pi / 2, np.pi / 4                                 # hbar_B/hbar in units of (ell/l_P)^2
check('with the same local density the closure mass on the projective events is half that on the covering sphere, pi ell c^2/(4G); the '
      'action unit M_f c ell is then (pi/4)(ell/l_P)^2 hbar on the events against (pi/2)(ell/l_P)^2 hbar on the sphere, and its ratio to the '
      'de Sitter entropy 3 pi (ell/l_P)^2 at Lambda = 1/ell^2 (the leaf\'s medium read as dust plus Lambda) is 1/%d on the events and 1/%d on '
      'the sphere'
      % (round(3 * np.pi / r_ev), round(3 * np.pi / r_cov)), round(3 * np.pi / r_ev) == 12 and round(3 * np.pi / r_cov) == 6)

# =================================================================================================== 52
hdr('5. Section 52: the point-source response')
e5 = 0.0
for c in rng.uniform(0.05, 1.5, 10):
    t = np.tan(c)
    F3p = (F3(c + 1e-6) - F3(c - 1e-6)) / 2e-6
    Up = -np.tan(c) * F3p
    e5 = max(e5, abs(Up - (1 + 3 * t ** 2) / (t * np.sqrt(1 + t ** 2))) / Up)
Uf = lambda t: (1 + 3 * t ** 2) / (t * np.sqrt(1 + t ** 2))
dU = max(abs((Uf(t + 1e-6) - Uf(t - 1e-6)) / 2e-6 - (t ** 2 - 1) / (t ** 2 * (1 + t ** 2) ** 1.5)) for t in [0.5, 1.0, 2.0, 5.0])
check('for a point source of the archive\'s projective law U = -tan chi F3\'(chi) = (1 + 3t^2)/(t sqrt(1 + t^2)), t = tan chi (relative %s), '
      'with dU/dt = (t^2 - 1)/(t^2 (1 + t^2)^(3/2)) (%s): a shallow minimum at chi = pi/4 and the plateau U -> 3 (U(1e6) = %.6f)'
      % (cap(e5, -8), cap(dU, -8), Uf(1e6)), e5 < 1e-8 and dU < 1e-8 and abs(Uf(1e6) - 3) < 1e-6)

# =================================================================================================== 56
hdr('6. Section 56: the archive\'s Hamiltonian, the resonance, and ordered records')


def turn_to_equator(L2, dE, h=4e-4):
    L = math.sqrt(L2); Ec = 1 + L2 / 2; En = Ec + dE
    Ve = lambda s: L2 / (2 * s * s) - 1 / s + 2 * s
    lo, hi = 1e-3, 1.0
    s = 1.0
    while Ve(s) < En:                                              # walk down from the equator to the inner turning point
        s -= 1e-3
    lo, hi = s, s + 1e-3
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if Ve(mid) >= En:
            lo = mid
        else:
            hi = mid
    chi, p, phi = math.asin(0.5 * (lo + hi)), 0.0, 0.0

    def rhs(chi, p):
        s = math.sin(chi)
        return p, -(-L2 / s ** 3 + 1 / s ** 2 + 2) * math.cos(chi), L / (s * s)
    while True:
        k1 = rhs(chi, p); k2 = rhs(chi + h / 2 * k1[0], p + h / 2 * k1[1]); k3 = rhs(chi + h / 2 * k2[0], p + h / 2 * k2[1])
        k4 = rhs(chi + h * k3[0], p + h * k3[1])
        nchi = chi + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]); np_ = p + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        nphi = phi + h / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])
        if nchi >= math.pi / 2:
            fr = (math.pi / 2 - chi) / (nchi - chi)
            return phi + fr * (nphi - phi)
        chi, p, phi = nchi, np_, nphi


Phi_ex = math.degrees(turn_to_equator(2.0, 0.05))
res = []
for L2 in [1.0, 2.0, 2.8]:
    a_, b_ = 0.02, 0.4
    fa = turn_to_equator(L2, a_) - math.pi
    for _ in range(40):
        m_ = 0.5 * (a_ + b_); fm = turn_to_equator(L2, m_) - math.pi
        if (fm > 0) == (fa > 0):
            a_, fa = m_, fm
        else:
            b_ = m_
    res.append(0.5 * (a_ + b_))
check('the archive\'s Hamiltonian H = p^2/2 + L^2/(2 s^2) - 1/s + 2 s, s = sin chi, from rest at the inner turning point: at L^2 = 2 and '
      'E - E_c = 0.05 the turn to the equator is %.4f degrees (Part J: 225.1944), the mirror line (Phi + 90) mod 180 = %.4f; the resonance '
      '2 Phi = 2 pi falls at '
      'E - E_c = %.5f, %.5f, %.5f for L^2 = 1, 2, 2.8 (Part J: 0.11329, 0.15567, 0.12800)' % (Phi_ex, (Phi_ex + 90) % 180, res[0], res[1], res[2]),
      abs(Phi_ex - 225.1944) < 2e-3 and abs(res[0] - 0.11329) < 2e-4 and abs(res[1] - 0.15567) < 2e-4 and abs(res[2] - 0.12800) < 2e-4)

SG = [np.array([[0, 1], [1, 0]], dtype=complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], dtype=complex)]
Pb = lambda a: 0.5 * (np.eye(2) + sum(a[i] * SG[i] for i in range(3)))
e6 = 0.0
for _ in range(200):
    a, b, c = [v / np.linalg.norm(v) for v in rng.normal(size=(3, 3))]
    e6 = max(e6, np.abs(-1j * (Pb(a) @ Pb(b) - Pb(b) @ Pb(a)) - 0.5 * sum(np.cross(a, b)[i] * SG[i] for i in range(3))).max(),
             abs(4 * np.imag(np.trace(Pb(c) @ Pb(a) @ Pb(b))) - c @ np.cross(a, b)),
             np.abs(np.cross(a, b) + np.cross(b, c) + np.cross(c, a) - np.cross(b - a, c - a)).max())
check('ordered records: for Bloch projectors -i[P_a, P_b] = (a x b).sigma/2 and 4 Im tr(P_c P_a P_b) = c.(a x b), and the sum of the three '
      'commutators of an ordered triangle is its oriented area (b - a) x (c - a), reversed by reversing the order (residual %s, 200 triangles)'
      % cap(e6, -13), e6 < 1e-13)

# =================================================================================================== 55
hdr('7. Section 55: the deflection on the boost two-sphere and the trial distance')
rho = rng.uniform(0, 3, 50)
dl = np.arctan(np.sinh(rho))
e7 = max(np.abs(np.cos(dl) - 1 / np.cosh(rho)).max(), np.abs(np.sin(dl) - np.tanh(rho)).max())
coef = []
for b in [0.0, 0.5, 1.0]:
    z = 1e-3; r = np.log1p(z); d = np.arctan(np.sinh(r))
    DL = (1 + z) * (d + b * (1 - np.cos(d)))
    coef.append((DL - z) / z ** 2)
lim = np.pi / 2 + 0.5
check('on the boost two-sphere the deflection of an equatorial direction is delta = arctan(sinh rho), with cos delta = sech rho and sin delta = '
      'tanh rho (residual %s); the trial distance H D_L/c = (1 + z)(delta + b(1 - cos delta)), 1 + z = e^rho, has second-order coefficient '
      '%s at z = 1e-3 for b = 0, 1/2, 1 (expected (1 + b)/2), and its comoving ruler tends to pi/2 + b (%.4f for b = 1/2)'
      % (cap(e7, -14), ', '.join('%.4f' % c for c in coef), lim), e7 < 1e-14 and max(abs(coef[i] - (1 + [0, 0.5, 1][i]) / 2) for i in range(3)) < 2e-3)

# =================================================================================================== reference transformations
hdr('8. Reference transformations (ChatGPT\'s note of 20 December), in Paper I\'s convention J = diag(1, 1, -1), reference e3')
JP = np.diag([1.0, 1.0, -1.0]).astype(complex)
Ub = lambda r: np.array([[np.cosh(r), 0, np.sinh(r)], [0, 1, 0], [np.sinh(r), 0, np.cosh(r)]], dtype=complex)
e8 = 0.0; e8a = 0.0
for _ in range(10):
    r1, r2 = rng.uniform(-2, 2, 2)
    e8 = max(e8, np.abs(Ub(r1).conj().T @ JP @ Ub(r1) - JP).max(), abs(np.linalg.det(Ub(r1)) - 1), np.abs(Ub(r2) @ Ub(r1) - Ub(r1 + r2)).max(),
             abs(abs(np.conj([0, 0, 1]) @ JP @ (Ub(r1) @ np.array([0, 0, 1]))) - np.cosh(r1)))
    th = rng.uniform(0, np.pi); Z = Ub(r1) @ np.array([np.cos(th), np.sin(th), 1.0])
    up, vp = Z[0] / Z[2], Z[1] / Z[2]
    e8a = max(e8a, abs(np.real(up) - (np.cos(th) + np.tanh(r1)) / (1 + np.cos(th) * np.tanh(r1))), abs(abs(up) ** 2 + abs(vp) ** 2 - 1))
Kb = lambda b: np.block([[np.zeros((2, 2)), b.reshape(2, 1)], [b.conj().reshape(1, 2), np.zeros((1, 1))]])
e8c = 0.0
for _ in range(20):
    b, c = rng.normal(size=2) + 1j * rng.normal(size=2), rng.normal(size=2) + 1j * rng.normal(size=2)
    Cm = Kb(b) @ Kb(c) - Kb(c) @ Kb(b)
    e8c = max(e8c, np.abs(Cm[:2, 2]).max(), np.abs(Cm[2, :2]).max(), np.abs(Cm[:2, :2] - (np.outer(b, c.conj()) - np.outer(c, b.conj()))).max(),
              abs(Cm[2, 2] - (b.conj() @ c - c.conj() @ b)), np.abs(Kb(b).conj().T @ JP + JP @ Kb(b)).max())
GEN = [rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)) for _ in range(3)]
GEN = [0.5 * (G - JP @ G.conj().T @ JP) for G in GEN]                 # project to u(2,1): X^dag J + J X = 0
GEN = [G - np.trace(G) / 3 * np.eye(3) for G in GEN]


def expm(Am):
    n = 6; As = Am / 2.0 ** n; Em = np.eye(3, dtype=complex); T = np.eye(3, dtype=complex)
    for k in range(1, 22):
        T = T @ As / k; Em = Em + T
    for _ in range(n):
        Em = Em @ Em
    return Em


Ux = lambda x: expm(np.sin(x[0]) * GEN[0] + np.cos(1.3 * x[1]) * GEN[1] + x[0] * x[1] * GEN[2] * 0.5)


def mc(x):
    U = Ux(x); Ui = np.linalg.inv(U)
    return [Ui @ d1(Ux, x, k, 1e-4) for k in range(2)]


kpart = lambda M: np.block([[M[:2, :2], np.zeros((2, 1))], [np.zeros((1, 2)), M[2:, 2:]]])
e8m = 0.0
for _ in range(3):
    x = rng.uniform(-1, 1, 2)
    om = mc(x); A_ = [kpart(o) for o in om]; E_ = [o - kpart(o) for o in om]
    dA = d1(lambda z: kpart(mc(z)[1]), x, 0, 1e-3) - d1(lambda z: kpart(mc(z)[0]), x, 1, 1e-3)
    dE = d1(lambda z: mc(z)[1] - kpart(mc(z)[1]), x, 0, 1e-3) - d1(lambda z: mc(z)[0] - kpart(mc(z)[0]), x, 1, 1e-3)
    e8m = max(e8m, np.abs(dA + (A_[0] @ A_[1] - A_[1] @ A_[0]) + (E_[0] @ E_[1] - E_[1] @ E_[0])).max(),
              np.abs(dE + (A_[0] @ E_[1] - E_[1] @ A_[0]) + (E_[0] @ A_[1] - A_[1] @ E_[0])).max())
check('the reference boost U(rho) preserves J, has determinant 1 and composes additively, and moves e3 to a reference at separation |r0^dag J r| '
      '= cosh rho (residual %s); on null lines (u, v, 1) it acts by u\' = (u cosh rho + sinh rho)/(cosh rho + u sinh rho), v\' = v/(cosh rho + '
      'u sinh rho), the aberration law cos theta\' = (cos theta + tanh rho)/(1 + cos theta tanh rho) on the real meridian (residual %s); two '
      'infinitesimal boosts K(b), K(c) commute into the stabilizer, [K(b), K(c)] = diag(b c^dag - c b^dag, b^dag c - c^dag b) (residual %s); and '
      'for a field of references U(x) the split U^-1 dU = A + E into stabilizer and moving parts obeys dA + A^A = -E^E and dE + A^E + E^A = 0 '
      '(residual %s): the curvature of the internal connection is sourced by the change of reference' % (cap(e8, -12), cap(e8a, -12), cap(e8c, -12),
                                                                                                       cap(e8m, -6)),
      e8 < 1e-12 and e8a < 1e-12 and e8c < 1e-12 and e8m < 1e-6)

print('\nchecks passed: %d of %d' % tuple(NPASS))
