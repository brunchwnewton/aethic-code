#!/usr/bin/env python3
"""r510 -- the lanes as chiralities: their Bloch spheres, the Berry phase as lane torsion, spin precession from the torsion, the
archive's relative phase as the chiralities' relative Berry phase, and the lanes' Dirac operators.
NumPy and SciPy only; seeded generator; residual prints against fixed bounds; no printed time.

Conventions.  The round leaf S^3 = SU(2) (radius 1), e_a = -i sigma_a, [e_a, e_b] = 2 eps_abc e_c, <A, B> = -tr(AB)/2.  The left lane's
coframe theta = q^-1 dq = theta^a e_a (its parallel frame q e_a), the right lane's theta~ = dq q^-1 (frame e_a q).  A point q of the leaf
is a 2x2 matrix acted on by (g, h): q -> g q h^-1; its column psi = q e1 is moved by g (a left-handed spinor), its conjugated row
chi = q^-1 e1 by h (a right-handed spinor).  Berry connection A = i psi^dag d psi, Berry phase = closed integral of A = -arg prod <psi_k|psi_k+1>.

Sections:
  1. The two lanes' Bloch spheres: the left lane's Hopf circles (flow lines of q e3) are the phase circles of the left-handed spinor q e1,
     and its base is that spinor's Bloch sphere; the right lane's, of the right-handed spinor q^-1 e1.
  2. Berry connection = lane coframe, Berry curvature = lane torsion: A(psi) = theta^3, F = d theta^3 = T_left^3 = -(1/2) x the Bloch
     area form (the spin-1/2 monopole); for the right-handed spinor A = -theta~^3, F = -T_right^3.  A latitude loop's Berry phase three
     ways (Pancharatnam, the coframe on a closed lift, the torsion flux through a cap) is -Omega/2.  On Law I(a)'s quotient (psi ~ -psi)
     only the doubled, integer-spin phase -Omega survives.
  3. Spin dynamics from the torsion: the Schroedinger Lagrangian on psi = q e1 is theta^3(q') - E, and its Euler-Lagrange flow, driven by
     the lane torsion d theta^3, is the precession n' = n x B.
  4. Chirality and the galaxy's relative phase: the Weyl bands H = chi sigma.p carry Berry monopoles of Chern number -chi; a ray's two
     labels u, v are the Bloch vectors of its right- and left-handed spinors, each turned by one SU(2) only; the archive's relative phase
     Phi = 2 p2 t is the two chiralities' relative Berry phase, the integral of theta^k - theta~^k, with p2 = (u - v).k/2; from a galaxy
     centre on the rotating circle p2 = cos a, so the disk is where the two chiral labels agree along k.
  5. The lanes' Dirac operators: built from the lane fields acting on harmonic polynomials, D = i sigma.X has spectrum k and -(k+2) on degree
     k (left) and the mirror (right); each lane's constant spinors are its zero modes, the round leaf's Killing spinors; D_left + 3/2 and
     D_right - 3/2 have the Levi-Civita spectrum +-(m + 3/2), multiplicity (m+1)(m+2), and 3/2 = -(1/8) eps^abc T_abc: each lane is the
     Levi-Civita operator shifted by its axial torsion, with opposite signs.
"""
import itertools
import numpy as np
from scipy.linalg import null_space, expm

rng = np.random.default_rng(510)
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
sig = [s1, s2, s3]
I2 = np.eye(2, dtype=complex)
E = [-1j * s for s in sig]                                       # e_a, unit imaginary quaternions
e1v = np.array([1, 0], complex)
ip = lambda A, B: (-0.5 * np.trace(A @ B)).real
coL = lambda q, X: np.array([ip(np.linalg.inv(q) @ X, e) for e in E])     # left coframe theta^a(X) at q
coR = lambda q, X: np.array([ip(X @ np.linalg.inv(q), e) for e in E])     # right coframe theta~^a(X)
bloch = lambda v: np.array([(v.conj() @ s @ v).real for s in sig]) / (v.conj() @ v).real
SU2 = lambda: expm(sum(rng.normal() * e for e in E))
q_of_psi = lambda p: np.array([[p[0], -np.conj(p[1])], [p[1], np.conj(p[0])]])
print('r510 -- the lanes as chiralities: Bloch spheres, the Berry phase as lane torsion, and the lanes\' Dirac operators')

# =================================================================================================== 1
hdr('1. The two lanes\' Bloch spheres')
e_ok = 0.0
for _ in range(20):
    q = SU2(); g = SU2(); h = SU2(); t = rng.normal()
    psi, chi = q @ e1v, np.linalg.inv(q) @ e1v
    qL = q @ expm(t * E[2]); qR = expm(t * E[2]) @ q                # the left lane's and the right lane's Hopf flows along e3
    ph_L = (psi.conj() @ (qL @ e1v)); ph_R = (chi.conj() @ (np.linalg.inv(qR) @ e1v))
    Rg = np.array([[ip(g @ (-1j * a) @ np.linalg.inv(g), -1j * b) for a in sig] for b in sig])
    Rh = np.array([[ip(h @ (-1j * a) @ np.linalg.inv(h), -1j * b) for a in sig] for b in sig])
    e_ok = max(e_ok, abs(abs(ph_L) - 1), abs(abs(ph_R) - 1),
               np.abs(bloch(qL @ e1v) - bloch(psi)).max(), np.abs(bloch(np.linalg.inv(qR) @ e1v) - bloch(chi)).max(),
               np.abs(bloch(g @ q @ e1v) - Rg @ bloch(psi)).max(), np.abs(bloch(np.linalg.inv(q @ np.linalg.inv(h)) @ e1v) - Rh @ bloch(chi)).max(),
               np.abs(bloch(psi) - np.array([ip(q @ (-1j * s3) @ np.linalg.inv(q), -1j * s) for s in sig])).max())
check('the left lane\'s Hopf circles (the flow lines of its frame field q e3, q -> q exp(t e3)) are the phase circles of the left-handed '
      'spinor psi = q e1, and the base of that fibration, q -> q sigma3 q^-1, is psi\'s Bloch vector, turned by the left factor g; the right '
      'lane\'s Hopf circles are the phase circles of the right-handed spinor chi = q^-1 e1, its Bloch sphere turned by h: the two lanes\' Hopf '
      'bases are the two chiralities\' Bloch spheres', e_ok < 1e-12, 'residual ' + cap(e_ok, -12))

# =================================================================================================== 2
hdr('2. Berry connection = lane coframe; Berry curvature = lane torsion')
eA = eF = 0.0
for _ in range(20):
    q = SU2(); X = q @ sum(rng.normal() * e for e in E); Y = q @ sum(rng.normal() * e for e in E)
    psi = q @ e1v; dpsi = X @ e1v
    A_berry = (1j * (psi.conj() @ dpsi)).real
    chi = np.linalg.inv(q) @ e1v; dchi = -np.linalg.inv(q) @ X @ np.linalg.inv(q) @ e1v
    A_chi = (1j * (chi.conj() @ dchi)).real
    eA = max(eA, abs(A_berry - coL(q, X)[2]), abs(A_chi + coR(q, X)[2]))
    tX, tY = coL(q, X), coL(q, Y)
    dth3 = -2 * (tX[0] * tY[1] - tX[1] * tY[0])                    # d theta^3 = -2 theta^1 ^ theta^2 = T_left^3
    dpi = lambda Z: np.array([ip(np.linalg.inv(q) @ Z, a) for a in E])
    nb = bloch(psi)
    dn = lambda Z: np.array([ip(q @ ((np.linalg.inv(q) @ Z) @ (-1j * s3) - (-1j * s3) @ (np.linalg.inv(q) @ Z)) @ np.linalg.inv(q), -1j * s)
                             for s in sig])
    area = nb @ np.cross(dn(X), dn(Y))
    eF = max(eF, abs(dth3 + 0.5 * area))
check('the Berry connection of the left-handed spinor is the left lane\'s coframe, i psi^dag d psi = theta^3, and of the right-handed one '
      'minus the right lane\'s, i chi^dag d chi = -theta~^3; so the Berry curvature is the lane torsion, F = d theta^3 = T_left^3 '
      '(Cartan\'s first structure equation with the lane\'s zero connection), and it is -1/2 times the pulled-back Bloch area form: the '
      'spin-1/2 monopole', max(eA, eF) < 1e-12, 'residuals ' + cap(eA, -12) + ', ' + cap(eF, -12))
rowsB = []
okB = True
for th0 in (0.4, 0.9078, 1.6, 2.5):
    Om = 2 * np.pi * (1 - np.cos(th0))
    N = 400
    phis = np.linspace(0, 2 * np.pi, N, endpoint=False)
    qloop = lambda ph, rho=th0: expm(-0.5j * ph * s3) @ expm(-0.5j * rho * s2) @ expm(0.5j * ph * s3)
    states = [qloop(p) @ e1v for p in phis]
    prod = np.prod([states[k].conj() @ states[(k + 1) % N] for k in range(N)])
    g_pan = -np.angle(prod)
    dq = lambda ph: (qloop(ph + 1e-6) - qloop(ph - 1e-6)) / 2e-6
    g_line = np.mean([coL(qloop(p), dq(p))[2] for p in phis]) * 2 * np.pi
    # the torsion flux through the cap rho in [0, th0], phi in [0, 2pi]
    nr, nphi = 48, 48
    xg, wg = np.polynomial.legendre.leggauss(nr)
    rhos = 0.5 * th0 * (xg + 1); wr = 0.5 * th0 * wg
    flux = 0.0
    for rho, w_ in zip(rhos, wr):
        for p in np.linspace(0, 2 * np.pi, nphi, endpoint=False):
            qq = qloop(p, rho)
            Xr = (qloop(p, rho + 1e-6) - qloop(p, rho - 1e-6)) / 2e-6
            Xp = (qloop(p + 1e-6, rho) - qloop(p - 1e-6, rho)) / 2e-6
            a_, b_ = coL(qq, Xr), coL(qq, Xp)
            flux += w_ * (2 * np.pi / nphi) * (-2 * (a_[0] * b_[1] - a_[1] * b_[0]))
    wrap = lambda x: (x + np.pi) % (2 * np.pi) - np.pi
    okB &= abs(wrap(g_pan + Om / 2)) < 1e-4 and abs(wrap(g_line + Om / 2)) < 1e-6 and abs(wrap(flux + Om / 2)) < 1e-6
    rowsB.append('theta0 = %.4f: -Omega/2 = %.6f, Pancharatnam %.6f, coframe %.6f, torsion flux %.6f'
                 % (th0, r6(wrap(-Om / 2)), r6(wrap(g_pan)), r6(wrap(g_line)), r6(wrap(flux))))
for rw in rowsB:
    print('     ' + rw)
check('a latitude loop\'s Berry phase, computed three ways -- the Pancharatnam product of overlaps, the left lane\'s coframe integrated '
      'along a closed lift, and the lane torsion\'s flux through a cap in the leaf bounded by the lift -- is -Omega/2 every time: the Berry '
      'phase of a spinor is the flux of its lane\'s torsion (the archive\'s clash holonomy of section XXXIII.41(f) was this phase, Omega/2 '
      'up to sign)', okB)
# Law I(a): psi ~ -psi on the quotient
th0 = 0.9078; Om = 2 * np.pi * (1 - np.cos(th0)); N = 400
phis = np.linspace(0, 2 * np.pi, N, endpoint=False)
ql = lambda ph: expm(-0.5j * ph * s3) @ expm(-0.5j * th0 * s2) @ expm(0.5j * ph * s3)
half = lambda ph: expm(-0.5j * ph * s3) @ expm(-0.5j * th0 * s2)                       # closes only up to sign: q(2 pi) = -q(0)
def pancharatnam(states, close):
    return -np.angle(np.prod([states[k].conj() @ states[k + 1] for k in range(len(states) - 1)]) * (states[-1].conj() @ close))
st_full = [ql(p) @ e1v for p in phis]; st_half = [half(p) @ e1v for p in phis]
wrap = lambda x: (x + np.pi) % (2 * np.pi) - np.pi
g12_full, g12_half = pancharatnam(st_full, st_full[0]), pancharatnam(st_half, half(2 * np.pi) @ e1v)
sym = lambda v: np.kron(v, v)
g1_full = pancharatnam([sym(v) for v in st_full], sym(st_full[0])); g1_half = pancharatnam([sym(v) for v in st_half], sym(half(2 * np.pi) @ e1v))
endsign = (half(2 * np.pi) @ e1v).conj() @ st_half[0]
check('on Law I(a)\'s quotient the spinor is defined only up to sign (the antipode is central, q -> -q, psi -> -psi): a loop that closes up '
      'to sign changes the spin-1/2 phase by pi (%.6f against %.6f), while the spin-1 state psi x psi keeps -Omega = %.6f either way: the '
      'partner quotient keeps the integer-spin Berry phase and leaves the half-integer one defined modulo pi'
      % (r6(wrap(g12_half)), r6(wrap(g12_full)), r6(wrap(-Om))),
      abs(endsign + 1) < 1e-12 and abs(wrap(g12_full + Om / 2)) < 1e-4 and abs(wrap(g12_half + Om / 2 - np.pi)) < 1e-4
      and abs(wrap(g1_full + Om)) < 1e-4 and abs(wrap(g1_half + Om)) < 1e-4)

# =================================================================================================== 3
hdr('3. Spin dynamics from the lane torsion')
eP = 0.0
for _ in range(10):
    B = rng.normal(size=3); psi0 = rng.normal(size=2) + 1j * rng.normal(size=2); psi0 /= np.linalg.norm(psi0)
    q0 = q_of_psi(psi0)
    Hm = -0.5 * sum(b * s for b, s in zip(B, sig))
    t = rng.uniform(0, 3)
    U = expm(-1j * Hm * t); q = U @ q0
    qdot = -1j * Hm @ q
    n = bloch(q @ e1v)
    ndot = np.array([(2 * ((q @ e1v).conj() @ s @ (qdot @ e1v))).real for s in sig])
    for a in range(3):
        dq_ = q @ E[a]
        tA, tB = coL(q, dq_), coL(q, qdot)
        lhs = -2 * (tA[0] * tB[1] - tA[1] * tB[0])                 # d theta^3(delta q, q')
        dn_ = np.array([(2 * ((q @ e1v).conj() @ s @ (dq_ @ e1v))).real for s in sig])
        rhs = -0.5 * B @ dn_                                       # dE(delta q), E = psi^dag H psi = -B.n/2
        eP = max(eP, abs(lhs - rhs))
    eP = max(eP, np.abs(ndot - np.cross(n, B)).max())
check('the Schroedinger Lagrangian i psi^dag psi\' - psi^dag H psi on psi = q e1 is theta^3(q\') - E(n): the lane coframe is the kinetic term.  '
      'Its Euler-Lagrange equation d theta^3(delta q, q\') = dE(delta q) holds along the exact evolution for H = -B.sigma/2 in every direction '
      '(the vertical one trivially), and it is the precession n\' = n x B: the spin\'s dynamics is driven by the lane torsion, which is the '
      'spin-1/2 symplectic form on the Bloch sphere', eP < 1e-12, 'residual ' + cap(eP, -12))

# =================================================================================================== 4
hdr('4. Chirality, and the galaxy\'s relative phase as the chiralities\' relative Berry phase')
def chern(state, nt=60, npp=120):
    ths = np.linspace(0, np.pi, nt + 1); phs = np.linspace(0, 2 * np.pi, npp, endpoint=False)
    U = np.array([[state(t, p) for p in phs] for t in ths])
    tot = 0.0
    for i in range(nt):
        for j in range(npp):
            a, b, c, d = U[i, j], U[i + 1, j], U[i + 1, (j + 1) % npp], U[i, (j + 1) % npp]
            tot += np.angle((a.conj() @ b) * (b.conj() @ c) * (c.conj() @ d) * (d.conj() @ a))
    return -tot / (2 * np.pi)                                      # C = (1/2pi) x flux of dA, A = i u^dag du (plaquette phase = -flux)
up = lambda t, p: np.array([np.cos(t / 2), np.exp(1j * p) * np.sin(t / 2)])
dn = lambda t, p: np.array([-np.exp(-1j * p) * np.sin(t / 2), np.cos(t / 2)])
c_plus, c_minus = chern(up), chern(dn)                            # positive-energy states of H = +sigma.p and H = -sigma.p
th0 = 1.1
loop = lambda st: -np.angle(np.prod([st(th0, p).conj() @ st(th0, p + 2 * np.pi / 400) for p in np.linspace(0, 2 * np.pi, 400, endpoint=False)]))
Om = 2 * np.pi * (1 - np.cos(th0))
check('chirality as a Berry monopole: the positive-energy band of the Weyl Hamiltonian H = chi sigma.p, over the sphere of directions, has '
      'Chern number %d for chi = +1 and %+d for chi = -1 (lattice field strengths), and Berry phases -chi Omega/2 on a latitude (%.6f, %.6f '
      'against -+%.6f): the two chiralities are the two signs of the spin-1/2 monopole' % (int(round(c_plus)), int(round(c_minus)),
                                                                                         r6(wrap(loop(up))), r6(wrap(loop(dn))), r6(Om / 2)),
      abs(c_plus + 1) < 1e-9 and abs(c_minus - 1) < 1e-9 and abs(wrap(loop(up) + Om / 2)) < 1e-4 and abs(wrap(loop(dn) - Om / 2)) < 1e-4)
eR = 0.0
k_ = E[2]
for _ in range(20):
    x = SU2(); u = sum(rng.normal() * e for e in E); u /= np.sqrt(ip(u, u)); g = SU2(); h = SU2()
    v = x @ u @ np.linalg.inv(x)
    t = rng.uniform(0, 4)
    ts = np.linspace(0, t, 201)
    gam = [x @ expm(s_ * u) for s_ in ts]
    gdot = [gq @ u for gq in gam]
    integrand = [coL(gq, gd)[2] - coR(gq, gd)[2] for gq, gd in zip(gam, gdot)]
    Phi = np.trapezoid(integrand, ts) if hasattr(np, 'trapezoid') else np.trapz(integrand, ts)
    p2 = 0.5 * (ip(np.linalg.inv(gam[7]) @ gdot[7], k_) - ip(gdot[7] @ np.linalg.inv(gam[7]), k_))
    xg = g @ x @ np.linalg.inv(h); ug = np.linalg.inv(xg) @ (g @ (x @ u) @ np.linalg.inv(h)); vg = (g @ (x @ u) @ np.linalg.inv(h)) @ np.linalg.inv(xg)
    eR = max(eR, abs(Phi - t * (ip(u, k_) - ip(v, k_))), abs(Phi - 2 * p2 * t), np.abs(ug - h @ u @ np.linalg.inv(h)).max(),
             np.abs(vg - g @ v @ np.linalg.inv(g)).max())
check('a ray x exp(t u) carries two labels, u = x^-1 x\' and v = x\' x^-1, each turned by one factor only (u by h, v by g): the Bloch vectors of '
      'its right- and left-handed spinors.  Along it the archive\'s relative phase is Phi = integral of (theta^k - theta~^k) = t (u - v).k = '
      '2 p2 t (section XL.7(f)): the difference of the two chiralities\' Hopf (Berry) connections, with p2 = (u - v).k/2 half the chiral '
      'imbalance along the galaxy\'s axis', eR < 1e-9, 'residual ' + cap(eR, -9))
ePl = 0.0
c = np.cos(0.7) * E[0] + np.sin(0.7) * E[1]                      # a galaxy centre on the rotating circle of k = e3: c is orthogonal to 1 and k
c = c / np.sqrt(ip(c, c))
cen_ok = abs(np.trace(c).real) < 1e-12 and abs(ip(c, k_)) < 1e-12
for _ in range(50):
    w = sum(rng.normal() * e for e in E); w /= np.sqrt(ip(w, w))
    u, v = w, c @ w @ np.linalg.inv(c)
    p2 = 0.5 * (ip(u, k_) - ip(v, k_))
    ePl = max(ePl, abs(p2 - ip(w, k_)))
check('from a galaxy centre on the rotating circle of k (orthogonal to 1 and k) a ray in direction c w has p2 = w.k = cos a, a the angle from '
      'the normal: the disk (p2 = 0) is exactly where the two chiral labels agree along k, the normal (p2 = +-1) where they disagree most -- '
      'the archive\'s p2 = sin(eta0) cos(a) at eta0 = 90 degrees', cen_ok and ePl < 1e-12, 'residual ' + cap(ePl, -12))

# =================================================================================================== 5
hdr('5. The lanes\' Dirac operators')
Q = [I2] + E                                                       # q = x0 1 + x1 e1 + x2 e2 + x3 e3
def mult_matrix(left, a):
    M = np.zeros((4, 4))
    for j in range(4):
        prod = (E[a] @ Q[j]) if left else (Q[j] @ E[a])
        M[:, j] = [ip(prod, Q[0]) if i == 0 else ip(prod, Q[i]) for i in range(4)]
    M[0, :] = [(0.5 * np.trace(((E[a] @ Q[j]) if left else (Q[j] @ E[a])))).real for j in range(4)]
    return M
def monomials(k):
    return [m for m in itertools.product(range(k + 1), repeat=4) if sum(m) == k]
def derivation(Mv, k):
    mons = monomials(k); idx = {m: i for i, m in enumerate(mons)}
    D = np.zeros((len(mons), len(mons)))
    for col, m in enumerate(mons):
        for i in range(4):                                         # sum_ij M_ij x_j d/dx_i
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
spec = {'L': {}, 'R': {}}
okD = True
for k in range(0, 5):
    Hb = np.eye(len(monomials(k))) if k < 2 else null_space(laplacian(k))
    for side, left in (('L', False), ('R', True)):              # left lane: q -> q e_a (right multiplication); right lane: e_a q
        Xs = [np.linalg.lstsq(Hb, derivation(mult_matrix(left, a), k) @ Hb, rcond=None)[0] for a in range(3)]
        Dm = sum(np.kron(1j * sig[a], Xs[a]) for a in range(3))
        ev = np.linalg.eigvals(Dm)
        okD &= np.abs(ev.imag).max() < 1e-9
        vals, cnt = np.unique(np.round(ev.real).astype(int), return_counts=True)
        okD &= np.abs(ev.real - np.round(ev.real)).max() < 1e-9
        spec[side][k] = dict(zip(vals.tolist(), cnt.tolist()))
expL = {k: ({k: (k + 1) * (k + 2), -(k + 2): k * (k + 1)} if k > 0 else {0: 2}) for k in range(5)}
expR = {k: ({-k: (k + 1) * (k + 2), (k + 2): k * (k + 1)} if k > 0 else {0: 2}) for k in range(5)}
check('each lane\'s Dirac operator D = i sigma.X, with X the lane\'s own frame fields acting on harmonic polynomials (no connection term), has '
      'on degree k the eigenvalues k (multiplicity (k+1)(k+2)) and -(k+2) (multiplicity k(k+1)) for the left lane, and the mirror image for '
      'the right -- the spectral asymmetry 2(k+1) per degree with opposite signs: left %s; right %s' % (spec['L'], spec['R']),
      okD and spec['L'] == expL and spec['R'] == expR)
pos = lambda d, sh: sorted((v + sh, c_) for kk in d for v, c_ in d[kk].items())
allL = {}
for kk in spec['L']:
    for v, c_ in spec['L'][kk].items():
        allL[v + 1.5] = allL.get(v + 1.5, 0) + c_
allR = {}
for kk in spec['R']:
    for v, c_ in spec['R'][kk].items():
        allR[v - 1.5] = allR.get(v - 1.5, 0) + c_
cut = 4 + 0.5
bar = {s_ * (m + 1.5): (m + 1) * (m + 2) for m in range(0, 4) for s_ in (1, -1) if m + 1.5 <= cut}
trimL = {v: c_ for v, c_ in allL.items() if abs(v) <= cut}; trimR = {v: c_ for v, c_ in allR.items() if abs(v) <= cut}
T_left = np.zeros((3, 3, 3)); T_right = np.zeros((3, 3, 3))
for (i, j, kk), sgn in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)):
    T_left[kk, i, j] = -2 * sgn; T_right[kk, i, j] = 2 * sgn        # T^c_ab = -+ C^c_ab, C^c_ab = 2 eps_abc
eps = np.zeros((3, 3, 3))
for (i, j, kk), sgn in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)):
    eps[i, j, kk] = sgn
axL = np.einsum('abc,cab->', eps, T_left); axR = np.einsum('abc,cab->', eps, T_right)
check('shifted by -(1/8) eps^abc T_abc, which is +3/2 for the left lane (axial torsion %.1f) and -3/2 for the right (%.1f), both lanes give '
      'the Levi-Civita Dirac spectrum +-(m + 3/2) with multiplicity (m+1)(m+2) (Baer) up to the cutoff: each lane is the Levi-Civita operator '
      'plus its axial-torsion coupling, the two chiralities the two signs; the two constant spinors of each lane are its zero modes and the '
      'Levi-Civita eigenvalue +-3/2 of the Killing spinors, the equality case of Friedrich\'s bound on the round leaf'
      % (r6(axL), r6(axR)), trimL == bar and trimR == bar and abs(-axL / 8 - 1.5) < 1e-12 and abs(-axR / 8 + 1.5) < 1e-12
      and spec['L'][0] == {0: 2} and spec['R'][0] == {0: 2}, 'spectrum to |lambda| <= 4.5: %s' % dict(sorted(trimL.items())))
print('\nchecks passed: %d of %d' % tuple(NPASS))
