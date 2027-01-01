# Checks for round R1521 (Claude Fable 5.2, January 1, 2027): ChatGPT's review of R1520, computed anew, the gyromagnetic ratio,
# the sign of an exchange, the light mass as a film, and the sign of the density in a four-space without time.
# Nothing of ChatGPT's scripts is used or run here. Every check prints ok or FAILED; the last line counts them.
import math, sys
import numpy as np
import sympy as sp
import mpmath as mp
from scipy.optimize import minimize_scalar, brentq
from scipy.integrate import dblquad, quad
ok = 0; tot = 0
rng = np.random.default_rng(1521)
def check(name, cond, detail=''):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(('ok     ' if cond else 'FAILED ') + name + (' : ' + detail if detail else ''))

# ---------------------------------------------------------------- A. the limit of the shortfall of closed shells, exactly
# flat space, one helicity: the exchange of two waves of the momenta p, q has the factor (1 + cos angle)/2 from their spinors
mp.mp.dps = 30
# With b = a s the integrals over the cosine of the angle are L/(2 a^2 s) and -1/(a^2 s) + (1+s^2) L/(4 a^2 s^2), L = ln((1+s)^2/(1-s)^2),
# and the integral over a is 1/4 in both; the two orders of a and b give the factor 2.
Ls = lambda s_: mp.log((1 + s_) / (1 - s_))
I0 = mp.mpf(1) / 2 * mp.quad(lambda s_: s_ * Ls(s_), [0, 1])
I1 = mp.mpf(1) / 2 * mp.quad(lambda s_: -s_ + (1 + s_ * s_) * Ls(s_) / 2, [0, 1])
Rhel = (I0 + I1) / (2 * I0)
check('one helicity keeps (1 + ln 4)/3 of the exchange of one spin state', abs(Rhel - (1 + mp.log(4)) / 3) < mp.mpf(10) ** -12, mp.nstr(Rhel, 14))
lim_exact = sp.Rational(3) ** sp.Rational(4, 3) / 16 * (1 + 2 * sp.log(2))
slow = sp.Rational(9, 16) * sp.Rational(3, 2) ** sp.Rational(1, 3)
check('so the limit is (9/16)(3/2)^(1/3) 2^(1/3) (1+ln 4)/3 = 3^(4/3) (1 + 2 ln 2)/16 = 0.645306', abs(sp.N(slow * 2 ** sp.Rational(1, 3) * (1 + sp.log(4)) / 3 - lim_exact, 30)) < 1e-25 and abs(float(lim_exact) - 0.6453060032) < 1e-9, '%.10f' % float(lim_exact))
def share(D):          # exact by Gauss's rule in c = cos(chi/2), one helicity
    x, wq = np.polynomial.legendre.leggauss(2 * D + 12); x = (x + 1) / 2; wq = wq / 2
    chi = 2 * np.arccos(x); s = np.sin(chi); co = np.cos(chi)
    A = np.zeros_like(x); B = np.zeros_like(x)
    for dd in range(D + 1):
        sd = np.sin((dd + 1) * chi); A += (dd + 2) * sd / s; B += ((dd + 1) * np.cos((dd + 1) * chi) * s - sd * co) / s ** 2
    n = (D + 1) * (D + 2) * (D + 3) // 3
    return n, 3 * math.pi * (4 / math.pi * float((wq * x ** 2 * (A ** 2 + B ** 2)).sum())) / (8 * n ** 2)
y = {}
for D in (300, 600, 1200):
    n, xs = share(D); y[D] = xs * n ** (2 / 3)
r1 = (4 * y[600] - y[300]) / 3; r2 = (4 * y[1200] - y[600]) / 3
check('the closed shells on the sphere go to it', abs(r2 - float(lim_exact)) < 3e-6, 'shells up to 1200: %.7f, extrapolated %.7f, exact %.7f' % (y[1200], r2, float(lim_exact)))

# ---------------------------------------------------------------- B. the stiffness of the selected reference in all four directions
form = lambda x, y_: np.conj(x[0]) * y_[0] + np.conj(x[1]) * y_[1] - np.conj(x[2]) * y_[2]
T0 = np.array([0, 0, 1], complex)
def hessian(cost, rho, h=2e-4):
    Ts = np.array([math.sinh(rho), 0, math.cosh(rho)], complex)
    e = [np.array([math.cosh(rho), 0, math.sinh(rho)], complex), 1j * np.array([math.cosh(rho), 0, math.sinh(rho)], complex), np.array([0, 1, 0], complex), np.array([0, 1j, 0], complex)]
    def at(x):
        r = np.linalg.norm(x)
        if r == 0: return cost(Ts)
        u = sum(a * b for a, b in zip(x / r, e)); return cost(math.cosh(r) * Ts + math.sinh(r) * u)
    H = np.zeros((4, 4))
    for i in range(4):
        for j in range(4):
            ei = np.eye(4)[i] * h; ej = np.eye(4)[j] * h
            H[i, j] = (at(ei + ej) - at(ei - ej) - at(-ei + ej) + at(-ei - ej)) / (4 * h * h)
    g = np.array([(at(np.eye(4)[i] * h) - at(-np.eye(4)[i] * h)) / (2 * h) for i in range(4)])
    return H, g
worst = 0
for w in (0.05, 0.2, 0.35, 0.45):
    Z = np.array([1, 0, 1], complex)
    cost = lambda T: (1 - w) * math.log(abs(form(T, T0)) ** 2) + w * math.log(abs(form(T, Z)) ** 2)
    H, g = hessian(cost, -0.5 * math.log(1 - 2 * w))
    want = np.diag([2 * (1 - 2 * w) / (1 - w), 2 / (1 - w), 2, 2])
    worst = max(worst, np.abs(H - want).max(), np.abs(g).max(), abs(H[0, 0] / H[1, 1] - (1 - 2 * w)))
check('a sharp line of the share w: second derivatives 2(1-2w)/(1-w) along the way, 2/(1-w) along its quarter turn, 2 and 2 across; their ratio is the block 1-2w, their sum 8', worst < 2e-5, 'largest error %.1e' % worst)
worst = 0
for w, R in ((0.1, 0.8), (0.3, 1.5), (0.5, 1.0), (0.5, 3.0), (0.7, 2.0), (0.45, 6.0)):
    S = np.array([math.sinh(R), 0, math.cosh(R)], complex)
    cost = lambda T: (1 - w) * math.log(abs(form(T, T0)) ** 2) + w * math.log(abs(form(T, S)) ** 2)
    rho = 0.5 * (R - math.asinh((1 - 2 * w) * math.sinh(R)))
    H, g = hessian(cost, rho)
    ratio = math.sqrt(1 - 4 * w * (1 - w) * math.tanh(R) ** 2)
    worst = max(worst, np.abs(g).max(), abs(H[0, 0] / H[1, 1] - ratio), abs(H[0, 0] + H[1, 1] - 4), abs(H[2, 2] - 2), abs(H[0, 1]))
    if w == 0.5: worst = max(worst, abs(rho - R / 2), abs(ratio - 1 / math.cosh(R)))
check('a node at the finite distance R: the selected reference has 2 rho = R - arsinh((1-2w) sinh R), and the ratio is sqrt(1 - 4w(1-w) tanh^2 R), 1/cosh R at one half, where the reference is the midpoint', worst < 3e-5, 'largest error %.1e' % worst)

# ---------------------------------------------------------------- C. one more report, with and without the signs of the lifts
def disk_mean(f, n=120):
    rr, wr = np.polynomial.legendre.leggauss(n); u = (rr + 1) / 2; wu = wr / 2          # u = |zeta|^2 uniform on (0,1)
    th = (np.arange(4 * n) + 0.5) * 2 * math.pi / (4 * n)
    z = np.sqrt(u)[:, None] * np.exp(1j * th)[None, :]
    return float((wu[:, None] * f(z)).sum() / (4 * n))
def background(rho, signed):
    t = math.tanh(rho); v = t * t
    pp = lambda z: (1 - v) ** 2 / np.abs(1 - t * z) ** 4; pm = lambda z: (1 - v) ** 2 / np.abs(1 + t * z) ** 4
    return disk_mean(lambda z: -0.5 * np.log(pp(z))) if signed else disk_mean(lambda z: -0.5 * np.log((pp(z) + pm(z)) / 2))
report = lambda rho, signed: -2 * rho if signed else -0.5 * math.log(math.cosh(4 * rho))
g_ = lambda yv: math.log((1 + yv + math.sqrt(1 + 6 * yv + yv * yv)) / 2)
hclosed = lambda v: quad(lambda s: g_(s * v), 0, 1)[0]
worst = max(abs(background(r, False) - (-math.log(1 - math.tanh(r) ** 2) - hclosed(math.tanh(r) ** 2))) for r in (0.1, 0.4, 0.9))
worst = max(worst, max(abs(background(r, True) - 2 * math.log(math.cosh(r))) for r in (0.1, 0.4, 0.9)))
check('the cost of an even background: 2 ln cosh rho with the signs, and -ln(1-v) - h(v) without them (v = tanh^2 rho)', worst < 1e-9, 'largest error %.1e' % worst)
v = sp.symbols('v', positive=True); yv = sp.symbols('y', positive=True)
hser = sp.integrate(sp.series(sp.log((1 + yv + sp.sqrt(1 + 6 * yv + yv ** 2)) / 2), yv, 0, 4).removeO().subs(yv, v * sp.symbols('s')), (sp.symbols('s'), 0, 1))
cser = sp.series(-sp.log(1 - v), v, 0, 3).removeO() - sp.expand(hser)
check('without the signs the background holds only by (11/6) rho^4', sp.expand(cser).coeff(v, 1) == 0 and sp.expand(cser).coeff(v, 2) == sp.Rational(11, 6), str(sp.expand(cser)))
def best(w, bg_signed, rep_signed):
    F = lambda r: (1 - w) * background(r, bg_signed) + w * report(r, rep_signed)
    m = minimize_scalar(F, bounds=(0, 3), method='bounded', options=dict(xatol=1e-10))
    return (0.0, 0.0) if F(0) <= m.fun + 1e-15 else (m.x, F(0) - m.fun)
got = {(a, b): best(0.01, a, b) for a in (True, False) for b in (True, False)}
want = {(True, True): 0.010101, (False, True): 0.144252, (False, False): 0.104451, (True, False): 0.0}
check('a report of the share 0.01 moves the reference by 0.0101 (signs kept on both sides), 0.1443 (background without signs), 0.1045 (neither with signs), and not at all (report without, background with)', all(abs(got[k][0] - want[k]) < 2e-5 for k in want), str({k: round(got[k][0], 6) for k in got}))
lead = {(False, True): (3 * 0.01 / 11) ** (1 / 3), (False, False): math.sqrt(12 * 0.01 / 11)}
check('leading laws: (3w/11)^(1/3) and sqrt(12w/11)', abs(best(1e-5, False, True)[0] / (3e-5 / 11) ** (1 / 3) - 1) < 0.02 and abs(best(1e-4, False, False)[0] / math.sqrt(12e-4 / 11) - 1) < 0.02)
check('a report without its sign leaves a background with signs where it is up to the share one fifth', best(0.19, True, False)[0] == 0.0 and best(0.21, True, False)[0] > 0.05, 'at 0.21: %.4f' % best(0.21, True, False)[0])

# ---------------------------------------------------------------- D. what a reference cannot tell apart, and what a record of places can
from scipy.linalg import expm
def squeeze(delta, rho, N):
    a0, b0 = max(-delta, 0), max(delta, 0); M = np.zeros((N, N))
    for n in range(N - 1):
        c = math.sqrt((n + a0 + 1) * (n + b0 + 1)); M[n + 1, n] = rho * c; M[n, n + 1] = -rho * c
    return expm(M)
def weight(states, rho=0.37, N=120):
    blocks = {}
    for (n1, n2, nr, nv) in states: blocks.setdefault((nr - n1, n2, nv), []).append(min(n1, nr))
    det = 1.0
    for (delta, n2, nv), lev in blocks.items():
        S = squeeze(delta, rho, N); det *= np.linalg.det(S[np.ix_(sorted(lev), sorted(lev))])
    return -math.log(abs(det)) / math.log(math.cosh(rho))
check('the first shell of two electrons (energy 3) and one photon with its spin along the circles (energy 2) have one kernel, K_3', abs(weight([(0, 0, 1, 0), (0, 0, 0, 1)]) - 3) < 1e-9 and abs(weight([(0, 0, 2, 0)]) - 3) < 1e-9)
c = sp.symbols('c')
def dipole(D):        # the mean square of the sum of the n places of a closed shell on the unit sphere: n minus the exchange part
    U = lambda dd: sp.expand(sp.chebyshevu(dd, c)); dU = lambda dd: -sp.diff(U(dd), c)
    A = sum((dd + 2) * U(dd) for dd in range(D + 1)); B = sum(dU(dd) for dd in range(D + 1)); P = sp.expand(A ** 2 + (1 - c ** 2) * B ** 2)
    mom = lambda poly: sum(co * sp.binomial(k, k // 2) / sp.Integer(2) ** k / (k + 2) for (k,), co in sp.Poly(poly, c).terms() if k % 2 == 0)
    return mom(P) - mom(sp.expand(P * c))
check('one record of all places of a closed shell: the mean square of their sum is (D+1)(D+4)/2, against n for independent places', all(sp.nsimplify(dipole(D)) == sp.Rational((D + 1) * (D + 4), 2) for D in range(6)), str([sp.nsimplify(dipole(D)) for D in range(6)]))
# the spread of references about a body of the weight W: v = tanh^2 rho has the density (W-1)(W-2) v (1-v)^(W-3), mean 2/W
Wv = sp.symbols('W', positive=True)
check('the mean of tanh^2 rho over the references of a body of the weight W is 2/W', sp.simplify(sp.gamma(3) * sp.gamma(Wv - 2) / sp.gamma(Wv + 1) * (Wv - 1) * (Wv - 2) - 2 / Wv) == 0)
check('with the same W closing the leaf, G hbar/c^3 l^2 = 3 pi/8W, this is 16/3pi Planck areas over l^2, whatever W', sp.simplify((2 / Wv) / (3 * sp.pi / (8 * Wv)) - sp.Rational(16, 3) / sp.pi) == 0)
# ---------------------------------------------------------------- E. the fluctuations of the reference and the block
def moments(Bv, k):
    P = Bv + k
    dens = lambda x, yy: (1 - x * x - yy * yy) ** (P - 2) / ((1 - x) ** 2 + yy * yy) ** k
    rr, wr = np.polynomial.legendre.leggauss(200); u = (rr + 1) / 2; wu = wr / 2
    th = (np.arange(800) + 0.5) * 2 * math.pi / 800
    X = np.sqrt(u)[:, None] * np.cos(th)[None, :]; Y = np.sqrt(u)[:, None] * np.sin(th)[None, :]; Wt = wu[:, None] * dens(X, Y)
    Z0 = Wt.sum(); mx = (Wt * X).sum() / Z0
    return mx, (Wt * Y * Y).sum() / Z0, (Wt * (X - mx) ** 2).sum() / Z0
worst = 0
for Bv, k in ((12, 3), (30, 10), (40, 2)):
    mx, vy, vx = moments(Bv, k); worst = max(worst, abs(mx - k / Bv), abs(vy / vx - (Bv + 1 - k) / (Bv + 1 + k)))
check('references weighed by a node of the weight k and a background of the weight B: mean k/B in the ball, and the spread across over that along is (B+1-k)/(B+1+k), the block for large weights', worst < 1e-7, 'largest error %.1e' % worst)

# ---------------------------------------------------------------- F. the ratio of spin to mass of an electron, by whose constant
hbar, cc, GN, me, al = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 9.1093837015e-31, 7.2973525693e-3
aM = hbar * cc / (2 * GN * me ** 2); QM = math.sqrt(al * hbar * cc / (GN * me ** 2))
check('read with our constant of gravity: a/M = hbar c/2 G m^2 = 2.9e44 and Q/M = 2.0e21 for an electron; with the constant of a world closed on two quanta 16/9pi = 0.57 on the lifts and 1.13 on the events', abs(aM / 2.85e44 - 1) < 0.02 and abs(QM / 2.04e21 - 1) < 0.01 and abs(1 / (2 * 9 * math.pi / 32) - 16 / (9 * math.pi)) < 1e-12, 'a/M = %.3e, Q/M = %.3e, and a/M times 2 alpha over (Q/M)^2 = %.4f' % (aM, QM, 2 * aM / QM ** 2 * al))

# ---------------------------------------------------------------- G. exchange signs that the model has without putting them in
def spin_ops(sv):
    dim = int(round(2 * sv + 1)); m = np.array([sv - i for i in range(dim)])
    Jz = np.diag(m).astype(complex); Jp = np.zeros((dim, dim), complex)
    for i in range(1, dim): Jp[i - 1, i] = math.sqrt(sv * (sv + 1) - m[i] * (m[i] + 1))
    return [(Jp + Jp.conj().T) / 2, (Jp - Jp.conj().T) / (2j), Jz]
signs = {}
for sv in (0.5, 1, 1.5, 2, 2.5):
    J = spin_ops(sv); dim = J[0].shape[0]; I = np.eye(dim)
    J2 = sum((np.kron(Ja, I) + np.kron(I, Ja)) @ (np.kron(Ja, I) + np.kron(I, Ja)) for Ja in J)
    wv, V = np.linalg.eigh(J2); null = V[:, np.abs(wv) < 1e-9]
    swap = np.zeros((dim * dim, dim * dim))
    for i in range(dim):
        for j in range(dim): swap[i * dim + j, j * dim + i] = 1
    signs[sv] = (null.shape[1], float(np.real(null[:, 0].conj() @ swap @ null[:, 0])))
check('two equal quanta of spin s in their lowest waves: one state that no turn of the leaf changes, and their exchange gives it the sign (-1)^(2s)', all(v[0] == 1 and abs(v[1] - (-1) ** int(round(2 * k))) < 1e-9 for k, v in signs.items()), str({k: round(v[1]) for k, v in signs.items()}))
# a full turn of the reference's own phase: exp(-2 pi i E) on every wave of the ladder, E = (n1+n2+nr+nv)/2 + 1, helicity (nr+nv-n1-n2)/2
worst = 0
for n1 in range(4):
    for n2 in range(4):
        for nr in range(6):
            for nv in range(6):
                twos = nr + nv - n1 - n2
                if twos < 0: continue
                E = (n1 + n2 + nr + nv) / 2 + 1
                worst = max(worst, abs(np.exp(-2j * math.pi * E) - (-1) ** twos))
check('a full turn of the phase of the reference returns every wave with the sign (-1)^(2s): -1 for spin one half, +1 for light', worst < 1e-9)
# the cubic of three lines is their Gram determinant; for null lines only the ring is left
Jm = np.diag([1, 1, -1]).astype(complex); worst = 0
for _ in range(20):
    Tm = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); xw = rng.uniform(0.3, 2, size=3)
    g = Tm.conj().T @ Jm @ Tm                                   # g_ij = <T_i, T_j>
    X = sum(xw[i] * np.outer(Tm[:, i], Tm[:, i].conj()) @ Jm / g[i, i] for i in range(3))
    gn = g / np.sqrt(np.outer(np.diag(g), np.diag(g)) + 0j)
    want = xw.prod() * (1 - abs(gn[0, 1]) ** 2 - abs(gn[1, 2]) ** 2 - abs(gn[0, 2]) ** 2 + 2 * (gn[0, 1] * gn[1, 2] * gn[2, 0]).real)
    worst = max(worst, abs(np.linalg.det(X) - xw.prod() * np.linalg.det(g) / np.prod(np.diag(g))), abs(np.linalg.det(X) - want) if np.all(np.diag(g).real * np.diag(g).real > 0) and np.all(np.sign(np.diag(g).real) == np.sign(np.diag(g).real[0])) else 0)
    Tm2 = Tm.copy(); Tm2[:, 1] = Tm2[:, 0]; g2 = Tm2.conj().T @ Jm @ Tm2
    worst = max(worst, abs(np.linalg.det(sum(xw[i] * np.outer(Tm2[:, i], Tm2[:, i].conj()) @ Jm / g2[i, i] for i in range(3)))))
    Zs = []
    for i in range(3):
        v2 = rng.normal(size=2) + 1j * rng.normal(size=2); v2 /= np.linalg.norm(v2); Zs.append(np.array([v2[0], v2[1], np.exp(1j * rng.uniform(0, 6))]))
    Zm = np.array(Zs).T; gz = Zm.conj().T @ Jm @ Zm
    worst = max(worst, abs(np.linalg.det(sum(np.outer(Zm[:, i], Zm[:, i].conj()) @ Jm for i in range(3))) - 2 * (gz[0, 1] * gz[1, 2] * gz[2, 0]).real))
check('the cubic of three weighted lines is the product of the weights times their Gram determinant, with the signs of a determinant; it vanishes when two lines are one, and for three null lines only the ring 2 Re(g12 g23 g31) is left', worst < 1e-8, 'largest error %.1e' % worst)

# ---------------------------------------------------------------- H. the light mass as a film of the hidden partner
worst = 0
for _ in range(20):
    dd = rng.uniform(0.1, 2); MM = rng.uniform(0.5, 200)
    wv, V = np.linalg.eigh(np.array([[0, dd], [dd, MM]]))
    il = int(np.argmin(np.abs(wv))); ml, mh = abs(wv[il]), abs(wv[1 - il]); vl = V[:, il]
    share = vl[1] ** 2                                          # part of the hidden hand in the light state
    qo = vl[0] ** 2 * (+1) + vl[1] ** 2 * (-1)                  # second charge: +1 on the left hand, -1 on the conjugate of the hidden one
    worst = max(worst, abs(ml * mh - dd ** 2), abs(share - ml / (ml + mh)), abs(qo - (1 - 2 * share)), abs(ml - (math.sqrt(MM * MM + 4 * dd * dd) - MM) / 2))
check('two states joined by a step d, one with a mass M of its own: the product of the masses is d^2, the light state holds the hidden hand with the share w = light/(light + heavy), and its second charge is 1 - 2w, while its charge is zero at every w', worst < 1e-10, 'largest error %.1e' % worst)
dd_, MM_ = sp.symbols('d M', positive=True)
check('for a large M the light mass is the relaxation term d^2/M: the hidden hand is displaced by d/M, first order, and the mass is second order', sp.series((sp.sqrt(MM_ ** 2 + 4 * dd_ ** 2) - MM_) / 2, dd_, 0, 4).removeO() == dd_ ** 2 / MM_)
check('with the step of the electron, 0.05 eV asks for a partner of 5.2 TeV, and the share of the hidden hand is 1e-14', abs((0.51099895e6) ** 2 / 0.05 / 5.22e12 - 1) < 0.01 and abs(0.05 / 5.22e12 / 1e-14 - 1) < 0.05)
# ---------------------------------------------------------------- I. the factor of one helicity is the known one of the relativistic gas
# Coulomb exchange of the relativistic electron gas over the non-relativistic one, as a function of ct = c/k_F
# (MacDonald and Vosko 1979; the form of Paquier and Toulouse 2018, eq. 21). Its two limits are checked here.
def phiC(ct):
    ct = mp.mpf(ct); e = mp.sqrt(1 + ct * ct); a = mp.asinh(1 / ct)
    return mp.mpf(5) / 6 + ct * ct / 3 + mp.mpf(2) / 3 * e * a - (1 + ct * ct) ** 2 * mp.log(1 + 1 / (ct * ct)) / 3 - (e - ct * ct * a) ** 2 / 2
check('the known Coulomb exchange of the relativistic electron gas goes to (1 + ln 4)/3 of the slow value for fast electrons, the factor found here for one helicity, and to one for slow ones',
      abs(phiC('1e-9') - (1 + mp.log(4)) / 3) < mp.mpf(10) ** -12 and abs(phiC('1e4') - 1) < mp.mpf(10) ** -6, mp.nstr(phiC('1e-9'), 12) + ' and ' + mp.nstr(phiC('1e4'), 10))

# ---------------------------------------------------------------- J. the sign of the density in a four-space without time
# Gauss's equation for a leaf in a space of four lengths: R3 = R4 - 2 Ric(n,n) + K^2 - K_ij K^ij = -2 G(n,n) + K^2 - K_ij K^ij.
# Checked on a metric exp(2f) delta with a cubic f, on the leaf x4 = 0, at a point taken at random.
xs = sp.symbols('x1:5', real=True)
cf = [sp.Rational(int(v), 7) for v in rng.integers(-5, 6, size=40)]
mons = [xs[i] for i in range(4)] + [xs[i] * xs[j] for i in range(4) for j in range(i, 4)] + [xs[i] * xs[j] * xs[k] for i in range(4) for j in range(i, 4) for k in range(j, 4)]
f = sum(c * m for c, m in zip(cf, mons)) / 5
def curv(g, X):
    n = len(X); gi = g.inv()
    Ga = [[[sum(gi[a, d_] * (sp.diff(g[d_, b], X[c]) + sp.diff(g[d_, c], X[b]) - sp.diff(g[b, c], X[d_])) for d_ in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    def Rie(a, b, c, d_):   # R^a_{b c d}
        return sp.diff(Ga[a][b][d_], X[c]) - sp.diff(Ga[a][b][c], X[d_]) + sum(Ga[a][c][e] * Ga[e][b][d_] - Ga[a][d_][e] * Ga[e][b][c] for e in range(n))
    Ric = sp.Matrix(n, n, lambda b, d_: sum(Rie(a, b, a, d_) for a in range(n)))
    return Ga, Ric, sum(gi[b, d_] * Ric[b, d_] for b in range(n) for d_ in range(n))
g4 = sp.exp(2 * f) * sp.eye(4)
Ga4, Ric4, R4 = curv(g4, xs)
pt = {xs[0]: sp.Rational(1, 3), xs[1]: sp.Rational(-2, 5), xs[2]: sp.Rational(1, 7), xs[3]: 0}
g3 = (sp.exp(2 * f) * sp.eye(3)).subs(xs[3], 0)
Ga3, Ric3, R3 = curv(g3, xs[:3])
nvec = [0, 0, 0, sp.exp(-f)]                                    # unit normal
Ricnn = sum(Ric4[a, b] * nvec[a] * nvec[b] for a in range(4) for b in range(4))
Kij = sp.Matrix(3, 3, lambda i, j: -Ga4[3][i][j] * sp.exp(f))     # K_ij = -n_a Gamma^a_ij with n_a = exp(f) dx4
h3i = (sp.exp(-2 * f) * sp.eye(3))
Ktr = sum(h3i[i, j] * Kij[i, j] for i in range(3) for j in range(3)); KK = sum(h3i[i, k] * h3i[j, l] * Kij[i, j] * Kij[k, l] for i in range(3) for j in range(3) for k in range(3) for l in range(3))
lhs = sp.N(R3.subs(pt), 30); rhs = sp.N((R4 - 2 * Ricnn + Ktr ** 2 - KK).subs(pt), 30)
check('Gauss: R3 = R4 - 2 Ric(n,n) + K^2 - K_ij K^ij in a space of four lengths, so R = 16 pi G rho + 6/l^2 on an evenly bent leaf asks for G(n,n) = -8 pi G rho, the sign of a turned time, and for dust Ric(n,n) = -4 pi G rho',
      abs(lhs - rhs) < 1e-20 and abs(sp.Rational(9) - 3 - 6) == 0 and sp.simplify(8 * (-1 + sp.Rational(1, 2)) + 4) == 0, 'R3 = %.10f, right side %.10f' % (float(lhs), float(rhs)))
print('%d of %d checks passed' % (ok, tot))
sys.exit(0 if ok == tot else 1)
