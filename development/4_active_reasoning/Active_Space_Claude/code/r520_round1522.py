#!/usr/bin/env python3
"""Round R1522 (Claude Fable 5.2): checks of what ChatGPT found in its response to round R1521, and of what the papers now say.
 A  the leaf stretched along its phase circles: curvature, the curls of the lane's coframe, and that it has lost the angles of the round leaf
 B  Weyl's operator on the stretched leaf: the first pair, the shells and their stiffness
 C  two photons with one kernel, one energy and no spin about the circles, and two stresses
 D  static worlds with the mean source of such a pair (conditional on the mean source)
 E  the current of two quanta with opposite charges and spins, its magnetic field, and the known worlds with it
 F  the numbers of a world closed on two and on four quanta
 G  the sign of an invariant pair on every level
 H  four equal quanta: one invariant state of either symmetry
 I  the light mass as a response to the hidden scale
 J  the ratio two: what the wedge of the two vectors says
 K  the cubic of three null lines is even under an exchange
 L  the charged dictionary of the share, the mean of tanh^2, and the sharp node at one half
Needs numpy, scipy, sympy. Run: python3 r520_round1522.py"""
import math, itertools
import numpy as np, sympy as sp
from scipy.linalg import expm, null_space

ok = tot = 0
def check(name, cond, detail=''):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(('PASS  ' if cond else 'FAIL  ') + name + (('   [' + detail + ']') if detail else ''))

# ---------------------------------------------------------------- A. the stretched leaf
th, ph, ps = sp.symbols('theta phi psi', real=True)
X = (th, ph, ps)
# left-invariant forms of the unit sphere, theta^i = sigma_i/2, d theta^3 = -2 theta^1 ^ theta^2 and cyclic
frm = [sp.Matrix([sp.cos(ps), sp.sin(ps) * sp.sin(th), 0]) / 2,
       sp.Matrix([-sp.sin(ps), sp.cos(ps) * sp.sin(th), 0]) / 2,
       sp.Matrix([0, sp.cos(th), 1]) / 2]
def geometry(a):
    g = sp.zeros(3, 3)
    for i in range(3): g += a[i] ** 2 * frm[i] * frm[i].T
    g = g.applyfunc(sp.simplify); gi = g.inv().applyfunc(sp.simplify)
    Gam = [[[sp.simplify(sum(gi[k, m] * (sp.diff(g[m, i], X[j]) + sp.diff(g[m, j], X[i]) - sp.diff(g[i, j], X[m])) for m in range(3)) / 2) for j in range(3)] for i in range(3)] for k in range(3)]
    def ric(i, j):
        return sp.simplify(sum(sp.diff(Gam[k][i][j], X[k]) - sp.diff(Gam[k][i][k], X[j]) + sum(Gam[k][k][m] * Gam[m][i][j] - Gam[k][j][m] * Gam[m][i][k] for m in range(3)) for k in range(3)))
    Ric = sp.Matrix(3, 3, ric)
    E = sp.Matrix.hstack(*[a[i] * frm[i] for i in range(3)])      # columns: the coframe e^i = a_i theta^i in coordinates
    Ei = E.inv().applyfunc(sp.simplify)                           # rows: the frame vectors e_i
    Rf = (Ei * Ric * Ei.T).applyfunc(sp.simplify)                 # the Ricci tensor in the frame
    return g, gi, Gam, Ric, E, Ei, Rf
p, q = sp.symbols('p q', positive=True)
g, gi, Gam, Ric, E, Ei, Rf = geometry((p, p, q))
check('A1 Ricci of the leaf with the factors (p,p,q): diag(4/p^2-2q^2/p^4, same, 2q^2/p^4) in the frame', sp.simplify(Rf - sp.diag(4 / p ** 2 - 2 * q ** 2 / p ** 4, 4 / p ** 2 - 2 * q ** 2 / p ** 4, 2 * q ** 2 / p ** 4)) == sp.zeros(3, 3))
u = sp.symbols('u', real=True)
vol = {p: sp.exp(-u), q: sp.exp(2 * u)}
check('A2 with the volume held, (p,p,q)=(e^-u,e^-u,e^2u): l^2 Ric = diag(4e^2u-2e^8u, same, 2e^8u), l^2 R = 8e^2u-2e^8u', sp.simplify(Rf.subs(vol) - sp.diag(4 * sp.exp(2 * u) - 2 * sp.exp(8 * u), 4 * sp.exp(2 * u) - 2 * sp.exp(8 * u), 2 * sp.exp(8 * u))) == sp.zeros(3, 3) and sp.simplify(Rf.trace().subs(vol) - 8 * sp.exp(2 * u) + 2 * sp.exp(8 * u)) == 0)
sg = p ** 2 * q * sp.sin(th) / 8; assert sp.simplify(sg ** 2 - g.det()) == 0       # the root of the determinant for 0 < theta < pi
def curl(w):                     # the one-form *dw, for a one-form w with coordinate components
    v = [sum(sp.LeviCivita(i, j, k) * sp.diff(w[k], X[j]) for j in range(3) for k in range(3)) / sg for i in range(3)]
    return (g * sp.Matrix(v)).applyfunc(sp.simplify)
bb = (2 / q, 2 / q, 2 * q / p ** 2)
curls = [curl(E[:, i]) for i in range(3)]
sgns = [s_ for s_ in (1, -1) if all((curls[i] - s_ * bb[i] * E[:, i]).applyfunc(sp.simplify) == sp.zeros(3, 1) for i in range(3))]
check('A3 the coframe of the lane stays a set of curl fields: *de^i = (b_i/l) e^i with b = (2/q, 2/q, 2q/p^2), that is 2e^-2u across the circles and 2e^4u along them', len(sgns) == 1, 'one sign for all three, %+d in these coordinates; at u=0 all three curls are 2' % (sgns[0] if sgns else 0))
def cotton_norm(pv, qv):         # the squared size of the Cotton tensor at a point, for numbers p, q
    g, gi, Gam, Ric, E, Ei, Rf = geometry((pv, pv, qv))
    Rs = sp.simplify(sum(gi[i, j] * Ric[i, j] for i in range(3) for j in range(3)))
    P = (Ric - Rs / 4 * g).applyfunc(sp.simplify)
    dP = lambda i, j, k: sp.diff(P[i, j], X[k]) - sum(Gam[m][k][i] * P[m, j] + Gam[m][k][j] * P[i, m] for m in range(3))
    C = [[[sp.simplify(dP(i, j, k) - dP(i, k, j)) for k in range(3)] for j in range(3)] for i in range(3)]
    pt = {th: sp.Rational(7, 10), ph: sp.Rational(3, 10), ps: sp.Rational(1, 5)}
    giv = gi.subs(pt)
    return sp.N(sum(C[i][j][k].subs(pt) * C[a][b][c].subs(pt) * giv[i, a] * giv[j, b] * giv[k, c] for i in range(3) for j in range(3) for k in range(3) for a in range(3) for b in range(3) for c in range(3)))
c0, c1 = cotton_norm(1, 1), cotton_norm(sp.Rational(9, 10), sp.Rational(100, 81))
check('A4 the stretched leaf has not the angles of any round one: its Cotton tensor does not vanish (it does on the round leaf)', abs(c0) < 1e-12 and c1 > 1, 'squared size %.3e round, %.3f at p=0.9' % (c0, c1))

# ---------------------------------------------------------------- B. Weyl's operator on the stretched leaf
def spin(j):
    d = int(round(2 * j)) + 1; m = [j - k for k in range(d)]
    Jp = np.zeros((d, d), complex)
    for k in range(1, d): Jp[k - 1, k] = math.sqrt(j * (j + 1) - m[k] * (m[k] + 1))
    Jm = Jp.conj().T
    return (Jp + Jm) / 2, (Jp - Jm) / 2j, np.diag(m).astype(complex)
sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
def weyl_levels(d, uv):          # the d+2 different positive levels of degree d, each (d+1)-fold, by diagonalization
    a = (math.exp(-uv), math.exp(-uv), math.exp(2 * uv)); b = [2 * a[i] ** 2 / (a[0] * a[1] * a[2]) for i in range(3)]
    J = spin(d / 2); n = d + 1
    D = sum(2 / a[i] * np.kron(J[i], sig[i]) for i in range(3)) + sum(b) / 4 * np.eye(2 * n)
    return np.sort(np.linalg.eigvalsh(D))[-(d + 2):]
def closed(d, uv):               # the same from the closed form, with J = (d+1)/2 and m = -J..J
    J = (d + 1) / 2
    return np.sort([0.5 * math.exp(4 * uv) + 2 * math.sqrt((J * J - m * m) * math.exp(2 * uv) + m * m * math.exp(-4 * uv)) for m in np.arange(-J, J + 0.5)])
check('B1 at u=0 the levels are d+3/2, and on the stretched leaf they are e^4u/2 + 2 sqrt((J^2-m^2)e^2u + m^2 e^-4u), J=(d+1)/2', all(np.allclose(weyl_levels(d, 0.0), d + 1.5) for d in range(5)) and all(np.allclose(weyl_levels(d, uv), closed(d, uv), atol=1e-10) for d in range(6) for uv in (-0.3, 0.1, 0.25)))
def U(D, uv): return sum((d + 1) * weyl_levels(d, uv).sum() for d in range(D + 1))
h = 1e-3
d1 = [(U(D, h) - U(D, -h)) / (2 * h) for D in range(3)]; d2 = [(U(D, h) - 2 * U(D, 0) + U(D, -h)) / h ** 2 for D in range(3)]
check('B2 a closed shell has no term of first order in the stretch, and U\'\'(0) = 24, 108, 316 for 2, 8, 20 electrons', max(abs(x) for x in d1) < 1e-3 and np.allclose(d2, [24, 108, 316], atol=1e-3), 'U(0) = %s, U\'\' = %s' % (str([round(U(D, 0), 6) for D in range(3)]), str([round(x, 3) for x in d2])))
uu = sp.symbols('u', real=True)
def Usym(D):
    tot_ = 0
    for d in range(D + 1):
        J = sp.Rational(d + 1, 2)
        for k in range(d + 2):
            m = -J + k; tot_ += (d + 1) * (sp.exp(4 * uu) / 2 + 2 * sp.sqrt((J * J - m * m) * sp.exp(2 * uu) + m * m * sp.exp(-4 * uu)))
    return tot_
check('B3 exactly: the first pair has 2e^-2u + e^4u and eight have 4e^4u + 10e^-2u + 4e^u', sp.simplify(Usym(0) - 2 * sp.exp(-2 * uu) - sp.exp(4 * uu)) == 0 and sp.simplify(Usym(1) - 4 * sp.exp(4 * uu) - 10 * sp.exp(-2 * uu) - 4 * sp.exp(uu)) == 0)
form = lambda D: sp.Rational(1, 5) * sum(16 * j ** 3 + 60 * j ** 2 + 20 * j + sp.Rational(24, j) for j in range(1, D + 2))
check('B4 exactly U\'(0) = 0 and U\'\'(0) = (1/5) sum_{j=1}^{D+1} (16j^3+60j^2+20j+24/j) for D up to 5, and U\'\'/U tends to 16/5', all(sp.simplify(sp.diff(Usym(D), uu).subs(uu, 0)) == 0 and sp.simplify(sp.diff(Usym(D), uu, 2).subs(uu, 0) - form(D)) == 0 for D in range(6)) and abs(float(form(400)) / sum((d + 1) * (d + 2) * (d + 1.5) for d in range(401)) - 3.2) < 0.03, 'ratio at D=400: %.4f' % (float(form(400)) / sum((d + 1) * (d + 2) * (d + 1.5) for d in range(401))))

# ---------------------------------------------------------------- C. two photons, one kernel, two stresses
def squeeze(delta, rho, N=140):  # the boost between one component of the lift and the reference's, on the states with n_r - n_1 = delta
    M = np.zeros((N, N))
    for n in range(N - 1):
        c = math.sqrt((n + 1) * (n + delta + 1)); M[n + 1, n] = rho * c; M[n, n + 1] = -rho * c
    return expm(M)
rho = 0.41
amp = lambda nr: squeeze(nr, rho)[0, 0]          # <n_1=0, n_r | boost | n_1=0, n_r>, whatever n_v is
check('C1 one quantum with n_r quanta in the reference\'s component and none in the lift has the amplitude (cosh rho)^-(n_r+1)', all(abs(amp(nr) - math.cosh(rho) ** (-(nr + 1))) < 1e-10 for nr in range(4)))
# the lowest waves of light of one helicity: (n_r, n_v) = (2,0), (1,1), (0,2), spin m = (n_r-n_v)/2 about the phase circles
kA = amp(1) ** 2                                 # both photons without spin about the circles
kB = amp(2) * amp(0) + 0.0 * 0.0                 # one each with +1 and -1: a permanent, whose crossed terms vanish because the boost keeps n_v
wt = lambda k: -math.log(k) / math.log(math.cosh(rho))
check('C2 both pairs have the kernel K_4, the energy 4 and no spin about the circles (weight = energy + spin = 4 + 0)', abs(wt(kA) - 4) < 1e-9 and abs(wt(kB) - 4) < 1e-9, 'weights %.9f, %.9f' % (wt(kA), wt(kB)))
bs = lambda uv: (2 * math.exp(-2 * uv), 2 * math.exp(4 * uv))      # curls across and along the circles, from A3
UA = lambda uv: 2 * bs(uv)[1]; UB = lambda uv: 2 * bs(uv)[0]
dA = (UA(h) - UA(-h)) / (2 * h); dB = (UB(h) - UB(-h)) / (2 * h)
check('C3 on the stretched leaf their energies are 4e^4u and 4e^-2u: slopes +16 and -8 at u=0, where the shell of two electrons has none', abs(dA - 16) < 1e-3 and abs(dB + 8) < 1e-3 and abs((U(0, h) - U(0, -h)) / (2 * h)) < 1e-3, 'slopes %.4f, %.4f' % (dA, dB))
# pressures from the change of the energy with each length, p_i = -(1/V) dU/d ln a_i, over the density U/V
def press(Uf):
    e = 1e-6; base = Uf((1.0, 1.0, 1.0)); out = []
    for i in range(3):
        a = [1.0, 1.0, 1.0]; a[i] = 1 + e; out.append(-(Uf(tuple(a)) - base) / e / base)
    return out
bgen = lambda a: [2 * a[i] ** 2 / (a[0] * a[1] * a[2]) for i in range(3)]
pA = press(lambda a: 2 * bgen(a)[2]); pB = press(lambda a: bgen(a)[0] + bgen(a)[1])
check('C4 pressures over density: (1,1,-1) for the first and (0,0,1) for the second, both with the trace one of light', np.allclose(pA, [1, 1, -1], atol=1e-4) and np.allclose(pB, [0, 0, 1], atol=1e-4))
def d1m(al):                      # the turn of a spin one by the angle al about an axis across the circles, rows and columns m = 1, 0, -1
    c, s = math.cos(al), math.sin(al)
    return np.array([[(1 + c) / 2, -s / math.sqrt(2), (1 - c) / 2], [s / math.sqrt(2), c, -s / math.sqrt(2)], [(1 - c) / 2, s / math.sqrt(2), (1 + c) / 2]])
al = 0.83; R = d1m(al); Jy = spin(1)[1]
check('C5 a turn by alpha about an axis across the circles returns the first with the amplitude cos^2 alpha and the second with (1+cos^2 alpha)/2: at a quarter turn never, and in one case of four', np.allclose(R, expm(-1j * al * Jy).real, atol=1e-12) and abs(R[1, 1] ** 2 - math.cos(al) ** 2) < 1e-12 and abs(R[0, 0] * R[2, 2] + R[0, 2] * R[2, 0] - (1 + math.cos(al) ** 2) / 2) < 1e-12 and abs(d1m(math.pi / 2)[1, 1]) < 1e-12 and abs((d1m(math.pi / 2)[0, 0] * d1m(math.pi / 2)[2, 2] + d1m(math.pi / 2)[0, 2] * d1m(math.pi / 2)[2, 0]) ** 2 - 0.25) < 1e-12)
Us = sp.Rational(1, 3) * 4 * sp.exp(4 * uu) + sp.Rational(2, 3) * 4 * sp.exp(-2 * uu)
check('C6 the pair that no turn changes holds the first with the chance 1/3 and the second with 2/3, and its mean energy is 4/3 of that of the electron pair, with no term of first order', sp.simplify(Us - sp.Rational(4, 3) * Usym(0)) == 0 and sp.diff(Us, uu).subs(uu, 0) == 0)

# ---------------------------------------------------------------- D. static worlds with the mean source (conditional)
x, pp, kap = sp.symbols('x p kappa', positive=True)      # x = e^2u, p = the chance of the first pair, kappa = 8 pi G hbar/(c^3 l^2) / (2 pi^2)
UAx, UBx = 4 * x ** 2, 4 / x
Lam = (8 * x - 2 * x ** 4) / 4                            # R = 4 Lambda
e1 = sp.Eq(4 * x - 2 * x ** 4, Lam + kap * pp * UAx)      # R_11 = Lambda + 8 pi G T_11
e3 = sp.Eq(2 * x ** 4, Lam + kap * (-pp * UAx + (1 - pp) * UBx))
e0 = sp.Eq(Lam, kap * (pp * UAx + (1 - pp) * UBx))        # Lambda = 8 pi G rho
ksol = sp.solve(e0, kap)[0]; r = sp.symbols('r', positive=True)
quad = sp.simplify((e1.lhs - e1.rhs).subs(kap, ksol).subs(x, r ** sp.Rational(1, 3)))
quad3 = sp.simplify((e3.lhs - e3.rhs).subs(kap, ksol).subs(x, r ** sp.Rational(1, 3)))
target = 2 * pp * r ** 2 + 3 * (1 - pp) * r - 4 * (1 - pp)
fac1 = -r ** sp.Rational(1, 3) / (2 * (pp * r - pp + 1))
check('D1 with the density equation used, each of the two space equations is 2p r^2 + 3(1-p) r - 4(1-p) = 0 for r = e^6u, up to a factor that does not vanish', sp.simplify(quad - fac1 * target) == 0 and sp.simplify(quad3 + 2 * fac1 * target) == 0, 'factors %s and %s' % (str(fac1), str(sp.simplify(quad3 / target))))
rootB = sp.solve(target.subs(pp, 0), r); rootS = sp.solve(target.subs(pp, sp.Rational(1, 3)), r); rootA = sp.solve(target.subs(pp, 1), r)
check('D2 the second pair alone closes a leaf with r = 4/3, the pair that no turn changes the round one, the first pair alone none', rootB == [sp.Rational(4, 3)] and rootS == [1] and rootA == [], 'stretch of the circles for the second pair: e^2u = %.4f' % float(sp.Rational(4, 3) ** sp.Rational(1, 3)))
Dm = 1 - pp + pp * r
Gp = sp.simplify(ksol.subs(x, r ** sp.Rational(1, 3)) * sp.pi / 4)           # G hbar/(c^3 l^2): Lambda l^2 = (4/pi) G' U
psol = sp.solve(target, pp)[0]
check('D3 G hbar/c^3 l^2 = pi (4-r) r^(2/3) / 32(1-p+pr), Lambda l^2 = (4-r) r^(1/3)/2, and 64 G Lambda/pi = 9 + (r-1)^2 (7-2r)', sp.simplify(Gp - sp.pi * (4 - r) * r ** sp.Rational(2, 3) / (32 * Dm)) == 0 and sp.simplify((64 * Gp * Lam.subs(x, r ** sp.Rational(1, 3)) / sp.pi).subs(pp, psol) - 9 - (r - 1) ** 2 * (7 - 2 * r)) == 0, 'round: G\' = %s = 3 pi/8W with W = 4' % str(sp.simplify(Gp.subs({pp: sp.Rational(1, 3), r: 1}))))

# ---------------------------------------------------------------- E. the current of two quanta with opposite charges and spins
rng = np.random.default_rng(1522)
xi = rng.normal(size=2) + 1j * rng.normal(size=2); xi /= np.linalg.norm(xi)
xi2 = 1j * sig[1] @ xi.conj()
nvec = lambda s: np.array([(s.conj() @ sig[a] @ s).real for a in range(3)])
mm, kk = 0.7, 1.5; EE = math.hypot(mm, kk); A_, B_ = math.sqrt((1 + mm / EE) / 2), math.sqrt((1 - mm / EE) / 2)
alpha_m = [np.block([[np.zeros((2, 2)), s], [s, np.zeros((2, 2))]]) for s in sig]
psi = lambda s: np.concatenate([A_ * s, B_ * s])
j1 = np.array([(psi(xi).conj() @ a @ psi(xi)).real for a in alpha_m]); j2 = np.array([(psi(xi2).conj() @ a @ psi(xi2)).real for a in alpha_m])
check('E1 the two spinors of Proposition II.35 have opposite Bloch vectors and the number currents +-(k/E) n', np.allclose(nvec(xi2), -nvec(xi)) and np.allclose(j1, kk / EE * nvec(xi)) and np.allclose(j2, -j1))
check('E2 with opposite charges the charges cancel and the currents add: (+e) j1 + (-e) j2 = 2e (k/E) n, while the fluxes of momentum cancel', np.allclose(1.0 * j1 + (-1.0) * j2, 2 * kk / EE * nvec(xi)) and np.allclose(j1 + j2, 0))
al_, ell, ee = sp.symbols('alpha ell e', positive=True)
nu = 1 / (2 * sp.pi ** 2 * ell ** 3)                     # one quantum in each state on the sphere of lifts
Jc = 2 * ee * nu                                          # the current at m = 0, along n
Bf = Jc * ell / 2                                         # curl B = (2/l) B = J, by A3 at u = 0
share = sp.simplify((Bf ** 2 / 2) / (2 * nu * sp.Rational(3, 2) / ell)).subs(ee ** 2, 4 * sp.pi * al_)
check('E3 its magnetic field is l/2 times the current and holds alpha/3pi of the energy of the two quanta (twice that on the events)', sp.simplify(share - al_ / (3 * sp.pi)) == 0, 'alpha/3pi = %.3e' % (1 / 137.035999 / (3 * math.pi)))
# to first order, with the matter's own response. On the leaf with the factors a the two quanta have (b1+b2+b3)/2, the current
# 2e nu along the third direction has the potential A = J l^2/b3^2, and on the solution of Maxwell's equation the whole energy is
# U_spin - 2 W_B + W_B = U_spin - W_B with W_B = w0 a1 a2/a3^3 (w0 = alpha/pi in units of hbar c/l at one quantum in each state)
from scipy.optimize import brentq
def Etot(a, w0): return sum(bgen(a)) / 2 - w0 * a[0] * a[1] / a[2] ** 3
def aniso(uv, w0):               # l^2 (R_11 - R_33) - (1/2)(p_1 - p_3), with 8 pi G/(V l) = 1/2 l^2 from the round solution
    a0 = (math.exp(-uv), math.exp(-uv), math.exp(2 * uv)); e = 1e-6; pr = []
    for i in (0, 2):
        ap = list(a0); ap[i] *= 1 + e; am = list(a0); am[i] *= 1 - e; pr.append(-(Etot(ap, w0) - Etot(am, w0)) / (2 * e))
    return (4 * math.exp(2 * uv) - 4 * math.exp(8 * uv)) - 0.5 * (pr[0] - pr[1])
w0 = 1e-4; u_sol = brentq(lambda uv: aniso(uv, w0), -1e-3, 1e-3, xtol=1e-14)
check('E4 to first order with the response of the quanta: u = -W_B/15 = -(1/5) of the share, so the circles are shorter than the lengths across by the factor 1 - alpha/5pi', abs(u_sol / (-w0 / 15) - 1) < 2e-3, 'u/(-w0/15) = %.5f; alpha/5pi = %.2e; with the quanta kept even it would be alpha/8pi' % (u_sol / (-w0 / 15), 1 / 137.035999 / (5 * math.pi)))
# comparison with the exact worlds of Ueno and Matsuno (Prog. Theor. Exp. Phys. 2024, 073A01), by the formulas that the account of the
# paper's text gave me (read through a fetch tool, not checked against the text): metric with the base factor alpha_a and the fiber factor
# alpha_a^2, H = 4/alpha_a - 3, q^2 = (H-1)(H+3)(H+4)/24 r^2, B^2 = r^2 (H-1)(H+4)/6(H+3), Lambda = (H^2+6H+11)/3r^2(H+3),
# E = (H^2+6H+11)/12r, p^2 = 4/r(H+3), in units with 16 pi G = 1
Hs, rr_, qq = sp.symbols('H r q', positive=True)
q2 = (Hs - 1) * (Hs + 3) * (Hs + 4) / (24 * rr_ ** 2); B2 = rr_ ** 2 * (Hs - 1) * (Hs + 4) / (6 * (Hs + 3))
Lam_ = (Hs ** 2 + 6 * Hs + 11) / (3 * rr_ ** 2 * (Hs + 3)); En_ = (Hs ** 2 + 6 * Hs + 11) / (12 * rr_); p2 = 4 / (rr_ * (Hs + 3))
check('E5 (comparison) at no charge these worlds are the round one of Proposition II.35: H = 1 gives E = 3/2r, Lambda = 3/2r^2, no field', En_.subs(Hs, 1) == sp.Rational(3, 2) / rr_ and Lam_.subs(Hs, 1) == sp.Rational(3, 2) / rr_ ** 2 and q2.subs(Hs, 1) == 0 and B2.subs(Hs, 1) == 0)
eps = sp.symbols('epsilon', positive=True)
eps_of_q = sp.solve(sp.Eq(sp.series(q2.subs(Hs, 1 + eps), eps, 0, 2).removeO(), qq ** 2), eps)[0]            # H - 1 to first order in q^2
b_phys2 = sp.simplify(sp.series((4 * B2 / rr_ ** 4).subs(Hs, 1 + eps), eps, 0, 2).removeO().subs(eps, eps_of_q))   # the field 2B/r^2, squared
share_UM = sp.simplify((b_phys2 / 2) / (2 * p2.subs(Hs, 1) * En_.subs(Hs, 1)))                                    # field energy over that of the two spinors, densities p^2 each
check('E6 (comparison) for a small charge their field is |q|, and it holds q^2 r^2/6 of the energy: alpha/3pi at one quantum in each state (r^2 = 1/2pi^2), as in E3', sp.simplify(b_phys2 - qq ** 2) == 0 and sp.simplify(share_UM - qq ** 2 * rr_ ** 2 / 6) == 0 and sp.simplify(share_UM.subs({rr_ ** 2: 1 / (2 * sp.pi ** 2)}).subs(rr_, 1 / (sp.sqrt(2) * sp.pi)).subs(qq ** 2, 4 * sp.pi * al_) - al_ / (3 * sp.pi)) == 0)
# their shear: H - 1 = (6/5) q^2 r^2 = (36/5) share, fiber over base = sqrt(alpha_a) = 1 - (H-1)/8 = 1 - (9/10) share; mine: 1 - (3/5) share.
# With their stresses as the account gives them, T_22 - T_11 = (p^2/4r)(2 q^2 r^2 - eps) for the spinors and w q^2 for the field,
# the equation eps/r^2 = T_22 - T_11 gives eps (5/4) = q^2 r^2 (1/2 + w): their 6/5 for w = 1, and mine, 4/5, for w = 1/2
wem = sp.symbols('w_em', positive=True)
eps_w = sp.solve(sp.Eq(eps / rr_ ** 2, (1 / rr_) / (4 * rr_) * (2 * qq ** 2 * rr_ ** 2 - eps) + wem * qq ** 2), eps)[0]
check('E7 (comparison) the shear: their formulas give H - 1 = (6/5) q^2 r^2, the weight 1 of the field\'s stress beside 1/2 for the spinors; at equal weights it is 4/5, which is E4 (u = -(H-1)/24 = -share/5). Not settled from the account', sp.simplify(eps_of_q - sp.Rational(6, 5) * qq ** 2 * rr_ ** 2) == 0 and sp.simplify(eps_w.subs(wem, 1) - sp.Rational(6, 5) * qq ** 2 * rr_ ** 2) == 0 and sp.simplify(eps_w.subs(wem, sp.Rational(1, 2)) - sp.Rational(4, 5) * qq ** 2 * rr_ ** 2) == 0 and sp.simplify((eps_w.subs(wem, sp.Rational(1, 2)) / 24) / (qq ** 2 * rr_ ** 2 / 6) - sp.Rational(1, 5)) == 0)

# the pair state that no turn of the leaf changes, and a record of one spin (spin 1 belongs to the charge +e, spin 2 to -e;
# on the lowest level the number current of a quantum is nu times its sigma, so the electric current is e nu (sigma_1 - sigma_2)
# and the flux of momentum goes with sigma_1 + sigma_2)
I2 = np.eye(2); s1 = [np.kron(a, I2) for a in sig]; s2 = [np.kron(I2, a) for a in sig]
up, dn = np.array([1, 0], complex), np.array([0, 1], complex)
ud, du = np.kron(up, dn), np.kron(dn, up); singlet = (ud - du) / math.sqrt(2)
ev = lambda rho_, op: np.trace(rho_ @ op).real
proj = lambda v: np.outer(v, v.conj())
Dop = [a - b for a, b in zip(s1, s2)]; Pop = [a + b for a, b in zip(s1, s2)]
rs = proj(singlet); rmix = (proj(ud) + proj(du)) / 2
red = np.einsum('iaja->ij', rs.reshape(2, 2, 2, 2))
check('E8 in the pair state that no turn changes neither quantum has a spin of its own, and there is no mean current and no flux; with each charge given its spinor the current is 2 e nu along the axis', np.allclose(red, I2 / 2) and all(abs(ev(rs, o)) < 1e-12 for o in Dop + Pop) and abs(ev(proj(ud), Dop[2]) - 2) < 1e-12 and abs(ev(proj(ud), Pop[2])) < 1e-12)
check('E9 a record of one spin leaves two terms with the currents +2 and -2 (in units of e nu): their mean is zero, while the square of the current along the axis is 4 in each term', abs(ev(proj(ud), Dop[2]) + ev(proj(du), Dop[2])) < 1e-12 and abs(ev(rmix, Dop[2])) < 1e-12 and abs(ev(proj(ud), Dop[2] @ Dop[2]) - 4) < 1e-12 and abs(ev(proj(du), Dop[2] @ Dop[2]) - 4) < 1e-12)
P2 = sum(o @ o for o in Pop); D2 = sum(o @ o for o in Dop)
okm = True
for sv in (0.0, 0.3, 1.0):       # markers with the overlap sv: the two terms keep the coherence -sv/2
    rho_s = (proj(ud) + proj(du)) / 2 - sv / 2 * (np.outer(ud, du.conj()) + np.outer(du, ud.conj()))
    okm = okm and abs(ev(rho_s, P2) - 4 * (1 - sv)) < 1e-12 and abs(ev(rho_s, D2) - (8 + 4 * sv)) < 1e-12
check('E10 with markers of the overlap s on the two terms: <P^2> = 4(1-s) and <D^2> = 8+4s for the sum and the difference of the two spins, and P^2 + D^2 = 12', okm and np.allclose(P2 + D2, 12 * np.eye(4)))

# ---------------------------------------------------------------- F. a world closed on two and on four quanta
Gp2 = 3 * sp.pi / (8 * 3); Gp4 = 3 * sp.pi / (8 * 6)       # G hbar/c^3 l^2 = 3 pi/8W, W = the energy in units of hbar c/l
m2 = sp.Rational(9, 4)                                    # (m c l/hbar)^2 for m = 3 hbar/2 c l
f2, f4 = Gp2 * m2, Gp4 * m2
check('F1 two quanta on the lifts: G m^2/hbar c = 9pi/32, a/M = 16/9pi, (Q/M)^2 = 32 alpha/9pi; two of each charge: 9pi/64, 32/9pi, 64 alpha/9pi', f2 == 9 * sp.pi / 32 and 1 / (2 * f2) == 16 / (9 * sp.pi) and f4 == 9 * sp.pi / 64 and 1 / (2 * f4) == 32 / (9 * sp.pi), 'a/M: %.4f on the lifts, %.4f on the events or for four' % (float(1 / (2 * f2)), float(1 / f2)))
check('F2 on the events a/M = 32/9pi is above one, so "never spinning too fast" holds on the lifts only', float(32 / (9 * sp.pi)) > 1)

# ---------------------------------------------------------------- G. the sign of an invariant pair on every level
def gens(j1, j2):
    A1, A2 = spin(j1), spin(j2); n1, n2 = A1[0].shape[0], A2[0].shape[0]
    return [np.kron(a, np.eye(n2)) for a in A1] + [np.kron(np.eye(n1), a) for a in A2]
def invariants(Ga, Gb):          # the states of the product of two spaces that no turn of the leaf changes
    na, nb = Ga[0].shape[0], Gb[0].shape[0]; C = np.zeros((na * nb, na * nb), complex)
    for a, b in zip(Ga, Gb):
        T = np.kron(a, np.eye(nb)) + np.kron(np.eye(na), b); C += T @ T
    w, v = np.linalg.eigh(C); return v[:, w < 1e-9]
def swap(n):
    S = np.zeros((n * n, n * n))
    for i in range(n):
        for j in range(n): S[j * n + i, i * n + j] = 1
    return S
res = []
for s2 in (1, 2, 3, 4):                                  # twice the spin
    for d in range(4):
        G_ = gens(d / 2, (d + s2) / 2); inv = invariants(G_, G_); n = G_[0].shape[0]
        sgn_ = (inv.conj().T @ swap(n) @ inv).real
        res.append(inv.shape[1] == 1 and abs(sgn_[0, 0] - (-1) ** s2) < 1e-9)
check('G1 two equal quanta of spin s on the level d (s = 1/2 to 2, d = 0 to 3): one state that no turn changes, with the sign (-1)^2s under an exchange', all(res), '%d cases' % len(res))
cross = [invariants(gens(d / 2, (d + s2) / 2), gens(e / 2, (e + s2) / 2)).shape[1] for s2 in (1, 2) for d in range(3) for e in range(3) if d != e]
opp = [invariants(gens(d / 2, (d + s2) / 2), gens((e + s2) / 2, e / 2)).shape[1] for s2 in (1, 2) for d in range(3) for e in range(3)]
check('G2 no such state across two levels, and none of one quantum of each helicity', sum(cross) == 0 and sum(opp) == 0, '%d and %d cases' % (len(cross), len(opp)))
check('G3 the full turn of a reference\'s own phase gives (-1)^2s by the energies d+s+1 of massless waves only: a spinor with m l = sqrt(7)/2 has l E = 2 and returns +1', abs(math.hypot(1.5, math.sqrt(7) / 2) - 2) < 1e-12 and all(abs(np.exp(-2j * math.pi * (d + s2 / 2 + 1)) - (-1) ** s2) < 1e-9 for s2 in range(1, 5) for d in range(4)))

# ---------------------------------------------------------------- H. four equal quanta on the second level of spin one half
G1 = gens(0.5, 1.0); n = 6; N4 = n ** 4
C4 = np.zeros((N4, N4), complex)
I6 = np.eye(n)
for a in G1:
    T = sum(np.kron(np.kron(np.kron(a if k == 0 else I6, a if k == 1 else I6), a if k == 2 else I6), a if k == 3 else I6) for k in range(4)); C4 += T @ T
w4, v4 = np.linalg.eigh(C4); K = v4[:, w4 < 1e-8]
idx = np.arange(N4).reshape(n, n, n, n)
def perm_apply(vec, pm): return vec.reshape(n, n, n, n).transpose(pm).reshape(N4)
def parity(pm): return (-1) ** sum(1 for i in range(4) for j in range(i) if pm[j] > pm[i])
perms = list(itertools.permutations(range(4)))
sym = lambda vec: sum(perm_apply(vec, pm) for pm in perms) / 24
asy = lambda vec: sum(parity(pm) * perm_apply(vec, pm) for pm in perms) / 24
Ms = np.array([[K[:, i].conj() @ sym(K[:, j]) for j in range(K.shape[1])] for i in range(K.shape[1])])
Ma = np.array([[K[:, i].conj() @ asy(K[:, j]) for j in range(K.shape[1])] for i in range(K.shape[1])])
check('H1 four such quanta have six states that no turn changes, among them exactly one symmetric and one antisymmetric under all exchanges', K.shape[1] == 6 and abs(np.trace(Ms).real - 1) < 1e-8 and abs(np.trace(Ma).real - 1) < 1e-8, 'dimensions %d, %.6f, %.6f' % (K.shape[1], np.trace(Ms).real, np.trace(Ma).real))
def state(Mx):
    w_, v_ = np.linalg.eigh(Mx); vec = K @ v_[:, -1]; return vec / np.linalg.norm(vec)
vs, va = state(Ms), state(Ma)
dens = lambda vec: np.einsum('iabc,jabc->ij', vec.reshape(n, n, n, n), vec.reshape(n, n, n, n).conj())
same = lambda vec: sum(np.linalg.norm(vec.reshape(n, n, n, n)[k, k, :, :]) ** 2 for k in range(n))
check('H2 both have the same density for one quantum, even over the six waves, and differ in pairs: two quanta share a wave with the chance %.4f in the symmetric state and 0 in the other' % same(vs), np.allclose(dens(vs), I6 / 6, atol=1e-9) and np.allclose(dens(va), I6 / 6, atol=1e-9) and same(va) < 1e-12 and same(vs) > 0.1)

# ---------------------------------------------------------------- I. the light mass as a response to the hidden scale
def takagi(Mx):                  # masses and shares: singular values, and the squared size of the hidden part of each right singular vector
    Wl, S, Vh = np.linalg.svd(Mx); return S, Vh.conj()
def panel(dm, Mh, t=0.0, hh=0.0):
    na = dm.shape[0]; return np.block([[np.zeros((na, na)), math.exp(hh) * dm], [math.exp(hh) * dm.T, math.exp(t) * Mh]])
worst = 0.0; worst2 = 0.0
for trial in range(100):
    dm = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); Mh = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); Mh = 3 * (Mh + Mh.T)
    S, Vc = takagi(panel(dm, Mh)); wsh = np.array([np.linalg.norm(Vc[i, 3:]) ** 2 for i in range(6)])
    # R1523: exact first derivatives of the singular values. Differences of logarithms at a step of 1e-5 lose the smallest mass to
    # rounding on some machines (found by ChatGPT: panel 30 has masses in the ratio 2e6). Same panels, same tolerance.
    Wl, _, Vh = np.linalg.svd(panel(dm, Mh)); Z3 = np.zeros((3, 3))
    der = lambda Md: np.array([(Wl[:, i].conj() @ Md @ Vh[i].conj()).real for i in range(6)]) / S
    worst = max(worst, np.abs(-der(np.block([[Z3, Z3], [Z3, Mh]])) - (1 - 2 * wsh)).max())
    worst2 = max(worst2, np.abs(der(np.block([[Z3, dm], [dm.T, Z3]])) - 2 * (1 - wsh)).max())
check('I1 for three names with any complex steps and hidden masses: -d ln m_i/d ln M = 1-2w_i, and d ln m_i/d ln(step) = 2(1-w_i), w_i the share of the hidden hand', worst < 1e-6 and worst2 < 1e-6, 'largest errors %.1e, %.1e over 100 random panels' % (worst, worst2))
dd, MM = sp.symbols('d M', positive=True)
mp, mn = (sp.sqrt(MM ** 2 + 4 * dd ** 2) + MM) / 2, (sp.sqrt(MM ** 2 + 4 * dd ** 2) - MM) / 2
wone = mn / (mn + mp); Rr = sp.asinh(2 * dd / MM)
check('I2 one name: m+ m- = d^2, w = m-/(m- + m+), 1-2w = M/sqrt(M^2+4d^2) = sech R with sinh R = 2d/M, and tanh(R/2) = m-/d', sp.simplify(mp * mn - dd ** 2) == 0 and sp.simplify(1 - 2 * wone - MM / sp.sqrt(MM ** 2 + 4 * dd ** 2)) == 0 and abs(float((1 / sp.cosh(Rr) - (1 - 2 * wone)).subs({dd: 0.3, MM: 1.7}))) < 1e-12 and abs(float((sp.tanh(Rr / 2) - mn / dd).subs({dd: 0.3, MM: 1.7}))) < 1e-12)
a_, H_ = 0.4, 2.0
S3, V3 = takagi(np.array([[0, a_, a_], [a_, H_, 0], [a_, 0, -H_]], complex))
check('I3 the share is no mass fraction in general: one name with two hidden states of the masses H and -H has a state of mass zero with the hidden share 2a^2/(H^2+2a^2)', S3[-1] < 1e-12 and abs(np.linalg.norm(V3[-1, 1:]) ** 2 - 2 * a_ ** 2 / (H_ ** 2 + 2 * a_ ** 2)) < 1e-12, 'share %.4f' % (np.linalg.norm(V3[-1, 1:]) ** 2))
d_e, m_nu = 0.51099895e6, 0.05                                    # eV
M_h = d_e ** 2 / m_nu - m_nu; w_h = m_nu / (m_nu + M_h + m_nu)
check('I4 with the step of the electron and 0.05 eV: the partner at 5.22 TeV, the share 9.6e-15, its root 9.8e-8', abs(M_h / 1e12 - 5.2224) < 1e-3 and abs(w_h / 9.574e-15 - 1) < 1e-3, 'M = %.6f TeV, w = %.5e, sqrt w = %.5e' % (M_h / 1e12, w_h, math.sqrt(w_h)))

# ---------------------------------------------------------------- J. the ratio two
Mb, Qb, Jb, gb = sp.symbols('M Q J g', real=True)
mu = gb * Qb * Jb / (2 * Mb)
wedge = sp.simplify(Mb * (sp.I * mu) - Qb * (sp.I * Jb))           # the coefficient of n ^ e-hat in W_1 ^ W_2, W_1 = M n + Q e, W_2 = i (J n + mu e)
check('J1 W_1 ^ W_2 = (i/2) Q J (g-2) n ^ e: for M Q J not zero the two vectors are on one line exactly at g = 2', sp.simplify(wedge - sp.I / 2 * Qb * Jb * (gb - 2)) == 0)
# a field that enters through the momentum alone gives two; a term of the field with the spin beside it changes it and leaves the free equation alone
qB, kapP = 0.3, 0.07
split = lambda kp: (-(qB) * (1 + kp)) - ((qB) * (1 + kp))          # the two spin energies of (sigma.pi)^2 - kp q sigma.B at equal pi^2
check('J2 (sigma.pi)^2 = pi^2 - q sigma.B splits the spins by 2qB; with a further term -kappa q sigma.B the ratio is 2(1+kappa), at B = 0 nothing differs', abs(split(0) + 2 * qB) < 1e-15 and abs(split(kapP) / split(0) - (1 + kapP)) < 1e-15)

# ---------------------------------------------------------------- K. the cubic of three null lines
Jm = np.diag([1.0, 1.0, -1.0])
def null_vec():
    z = rng.normal(size=2) + 1j * rng.normal(size=2); z /= np.linalg.norm(z); return np.append(z, np.exp(1j * rng.uniform(0, 6.28)))
Z = [null_vec() for _ in range(3)]; wts = rng.uniform(0.5, 2, size=3)
Xs = [np.outer(z, z.conj()) @ Jm for z in Z]
cub = lambda order: np.linalg.det(sum(wts[i] * Xs[i] for i in order)).real
detZ = np.linalg.det(np.array(Z).T)
check('K1 for three null lines the dyads have no trace and the cubic of their sum is -w1 w2 w3 |det(Z1,Z2,Z3)|^2: even under every exchange, zero when two lines are one', all(abs(np.trace(Xm)) < 1e-12 for Xm in Xs) and abs(cub((0, 1, 2)) + np.prod(wts) * abs(detZ) ** 2) < 1e-10 and abs(cub((1, 0, 2)) - cub((0, 1, 2))) < 1e-12 and abs(np.linalg.det(wts[0] * Xs[0] + wts[1] * Xs[0] + wts[2] * Xs[2])) < 1e-12)
Pm = np.diag([1.0, 0, 0])
check('K2 for lines that are not null the sum has a trace, and the two cubics differ: det(3P) = 0 and det(3P - 1) = 2', abs(np.linalg.det(3 * Pm)) < 1e-15 and abs(np.linalg.det(3 * Pm - np.eye(3)) - 2) < 1e-12)

# ---------------------------------------------------------------- L. the share of a charged body, tanh^2, and one half
Ms_, Qs_, rs_ = sp.symbols('M Q r', positive=True)
Del = sp.sqrt(Ms_ ** 2 - Qs_ ** 2); rp, rm_ = Ms_ + Del, Ms_ - Del
wsh_ = sp.symbols('w'); wsol = sp.solve(sp.Eq(wsh_ / (1 - wsh_), Del / (rs_ - Ms_)), wsh_)[0]
check('L1 for M > |Q|: w = Delta/(r - r_-), 1-2w = (r - r_+)/(r - r_-), -g_tt = (1-2w)(1 - r_-/r)^2, so w = 1/2 is the outer horizon; at M = |Q| the share is zero', sp.simplify(wsol - Del / (rs_ - rm_)) == 0 and sp.simplify(1 - 2 * wsol - (rs_ - rp) / (rs_ - rm_)) == 0 and sp.simplify((1 - 2 * wsol) * (1 - rm_ / rs_) ** 2 - (1 - 2 * Ms_ / rs_ + Qs_ ** 2 / rs_ ** 2)) == 0 and wsol.subs(Qs_, Ms_) == 0)
Kw = sp.symbols('K', positive=True)
mean_t2 = sp.simplify(sp.gamma(3) * sp.gamma(Kw - 2) / sp.gamma(Kw + 1) / (sp.gamma(2) * sp.gamma(Kw - 2) / sp.gamma(Kw)))
from scipy.integrate import quad
def mean_rho2(Kv):
    f = lambda rr: math.tanh(rr) ** 3 * (1 - math.tanh(rr) ** 2) ** (Kv - 2) * 2        # v (1-v)^(K-3) dv with v = tanh^2 rho
    return quad(lambda rr: rr ** 2 * f(rr), 0, 40)[0] / quad(f, 0, 40)[0]
check('L2 the mean of tanh^2 rho over the references of quanta of the weight K is exactly 2/K; that of rho^2 is 2/K only for many', sp.simplify(mean_t2 - 2 / Kw) == 0 and abs(mean_rho2(400) * 400 / 2 - 1) < 0.01 and mean_rho2(3) * 3 / 2 > 1.5, 'K <rho^2>/2 = %.3f, %.3f, %.3f for K = 3, 30, 400' % (mean_rho2(3) * 3 / 2, mean_rho2(30) * 30 / 2, mean_rho2(400) * 400 / 2))
fc = lambda rr: -rr + math.log(math.cosh(rr))
check('L3 a sharp node with exactly one half: the cost -rho + ln cosh rho falls toward -ln 2 and has no least value at a finite distance', all(fc(rr + 1) < fc(rr) for rr in (0.0, 1.0, 5.0, 12.0)) and abs(fc(30.0) + math.log(2)) < 1e-12)
Bv, kv = sp.symbols('B k', positive=True)
check('L4 the ratio (B+1-k)/(B+1+k) of the block is one of variances; at a small share it is 1 - 2k/B, the block itself', sp.limit((1 - (Bv + 1 - kv) / (Bv + 1 + kv)) * Bv / (2 * kv), Bv, sp.oo) == 1)

print('%d of %d checks passed' % (ok, tot))
if ok != tot: raise SystemExit(1)
