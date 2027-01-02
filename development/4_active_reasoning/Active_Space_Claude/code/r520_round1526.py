#!/usr/bin/env python3
"""Round R1526 (Claude Opus 5.6): a mark moves the reference, and where a list of references has a mean.
 A  the square in one step, and the sum over all places (after ChatGPT's review of R1525)
 B  why the rule of a place needs an analytic form (after the same review)
 C  Dirac's current, and why it must not depend on the common phase (after the same review)
 D  a photon: its chance from the field along the radius, and which waves fail for the references of all views (after the same review)
 E  a mark that tells even from odd levels: two references, and what a reading of the mark can change (after the same review)
 F  the energies of light are one element of active space, and a list of references has its mean there
 G  two readings of one mark as a test of what a field follows
Needs numpy, scipy, sympy. Exits with an error if a check fails. Run: python3 r520_round1526.py"""
import math, sys
from fractions import Fraction as Fr
import numpy as np, sympy as sp
from scipy.linalg import expm
from scipy.optimize import minimize
rng = np.random.default_rng(1526)
ok = tot = 0
def check(name, cond, detail=''):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(('PASS  ' if cond else 'FAIL  ') + name + (('   [' + detail + ']') if detail else ''))
J = np.diag([1.0, 1, -1]).astype(complex)
ip = lambda a, b: a.conj() @ J @ b
def ref(x): x = np.asarray(x, complex); return np.append(x, 1) / math.sqrt(1 - np.vdot(x, x).real)
def cvec(n): return rng.normal(size=n) + 1j * rng.normal(size=n)
def sphere(): v = cvec(2); return v / np.linalg.norm(v)
def ball(r=0.75): return sphere() * r * rng.uniform() ** 0.25
CT = lambda T: np.eye(3) + 3 * np.outer(T, T.conj()) @ J         # the element of the centrade T in active space
pairing = lambda X, Y: (np.trace(X @ Y) / 2).real
def change(a=0.3): X = cvec(9).reshape(3, 3) * a; return expm(X - J @ X.conj().T @ J)
gx, gw = np.polynomial.legendre.leggauss(44); gx = (gx + 1) / 2; gw = gw / 2; na = 52; an = 2 * np.pi * np.arange(na) / na
X_, A_, B_ = np.meshgrid(gx, an, an, indexing='ij'); Wq = (gw[:, None, None] / na ** 2 * np.ones_like(X_)).ravel()      # the three-sphere of lifts at T0, even
Zq = np.stack([(np.sqrt(X_) * np.exp(1j * A_)).ravel(), (np.sqrt(1 - X_) * np.exp(1j * B_)).ravel(), np.ones(X_.size, complex)], 1)
Dop = lambda T: np.abs(Zq.conj() @ J @ T) ** 2                     # the factor of the energy of each ray from T0 to T
def element(rho): return np.einsum('n,ni,nj->ij', Wq * rho, Zq, Zq.conj()) @ J

# ---------------------------------------------------------------- A. the square
t, s, n = sp.symbols('t s n', positive=True)
check('A1 with the scale and the Doppler factor both equal to t a wave of any spin falls as 1/t and a density of rays as 1/t^2, whatever power of the energy counts: so f(a/t) = f(a)/t^2, and f is the square, with no power put in', sp.simplify(t ** (-s - 1) * t ** s * t) == 1 and sp.simplify(t ** (-3 - n) * t ** (1 + n) * t ** 2) == 1)
a, k, x = sp.symbols('a k x', positive=True)
ser = sp.series(sum(sp.binomial(a, j).expand(func=True) ** 2 * (k * x ** 2) ** j / (j + 1) for j in range(3)) / (1 + x ** 2) ** a, x, 0, 6).removeO().expand()
check('A2 for the references of one view the power 4/k of the wave (1 + x sqrt(k) z1) adds up to 1 - (a-1)(a+2)/6 x^4 with a = 2/k: to one for every wave only at the weight two', sp.simplify(ser.coeff(x, 2).subs(k, 2 / a)) == 0 and sp.simplify(ser.coeff(x, 4).subs(k, 2 / a) + (a - 1) * (a + 2) / 6) == 0)

# ---------------------------------------------------------------- B. the form of a place
def rule(T, Z, T2, kk, p): return ip(T, Z) ** -p * (-ip(T, T2)) ** -(kk - p) * ip(Z, T2) ** -p if p % 2 == 0 else (-ip(T, Z)) ** -p * (-ip(T, T2)) ** -(kk - p) * (-ip(Z, T2)) ** -p
other = lambda T, Z, T2, kk, p, tau=1: rule(T, Z, T2, kk, p) * abs(ip(T, T2)) ** (-2 * tau)
dg = cv = 0; off = []
for _ in range(40):
    T, T2, Z, g = ref(ball()), ref(ball()), np.append(sphere(), 1), change()
    dg = max(dg, abs(other(T, Z, T, 3, 2) / rule(T, Z, T, 3, 2) - 1)); cv = max(cv, abs(other(g @ T, g @ Z, g @ T2, 3, 2) / other(T, Z, T2, 3, 2) - 1)); off.append(abs(other(T, Z, T2, 3, 2) / rule(T, Z, T2, 3, 2) - 1))
Ts = [ref(ball(0.6)) for _ in range(7)]; Z = np.append(sphere(), 1); pos = min(np.linalg.eigvalsh(np.array([[other(a_, Z, b_, kk, 2) for b_ in Ts] for a_ in Ts]))[0] for kk in (1, 2, 3))
check('B1 a second form with the same means in all lowest states and the same change with the reference: the rule times |<T,T2>|^-2. It is nowhere negative, even at the weight one. So these means alone do not fix the form', dg < 1e-9 and cv < 1e-9 and min(off) > 1e-3 and pos > -1e-9)
def dbar(fn, z, h=1e-5): return (fn(z + h) - fn(z - h) + 1j * (fn(z + 1j * h) - fn(z - 1j * h))) / (4 * h)
T, y0, e_ = ref(ball()), ball(0.5), sphere(); Z = np.append(sphere(), 1)
raw = lambda f: (lambda w: (lambda v: f(T, Z, v) )(np.append(y0 + w * e_, 1)))                                  # in the ket without its norm
good = abs(dbar(raw(lambda a_, z_, v: rule(a_, z_, v, 3, 2)), 0j)); bad = abs(dbar(raw(lambda a_, z_, v: rule(a_, z_, v, 3, 2) * (abs(ip(a_, v)) ** 2 / abs(ip(v, v))) ** -1), 0j))
check('B2 between lowest states without their norms the rule is analytic in the reference, and the second form is not: with this condition the means fix the form', good < 1e-7 and bad > 1e-3, 'derivative by the conjugate %.0e and %.2f' % (good, bad))
T, T2 = ref(ball()), ref(ball()); ph = [np.angle(ip(T, z_) * ip(z_, T2) / ip(T, T2)) for z_ in (np.append(sphere(), 1) for _ in range(40))]; g = change(); z_ = np.append(sphere(), 1)
check('B3 three vectors with a null line in the middle still have an invariant phase, so that the line is null is a reason only among analytic forms', np.ptp(ph) > 0.3 and abs(np.angle(ip(T, z_) * ip(z_, T2) / ip(T, T2)) - np.angle(ip(g @ T, g @ z_) * ip(g @ z_, g @ T2) / ip(g @ T, g @ T2))) < 1e-9)
TA, TB = ref([0.3, 0.1j]), ref([-0.2, 0.25]); M = (Zq.conj() @ J @ TA).conj() ** -2 * (Zq.conj() @ J @ TB) ** -2
check('B4 over all places the rule for a chance adds up to the overlap of the two states, and the second form does not: over a region a chance is at most one, so its form is bounded and analytic, and for a chance the condition of B2 is no new demand', abs(Wq @ M * (-ip(TA, TB)) ** -1 - (-ip(TA, TB)) ** -3) < 1e-8 and abs(abs(ip(TA, TB)) ** -2 - 1) > 0.05)

# ---------------------------------------------------------------- C. Dirac's current
sg = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]; I2, O2 = np.eye(2), np.zeros((2, 2))
al = [np.block([[-s_, O2], [O2, s_]]) for s_ in sg]; be = np.block([[O2, I2], [I2, O2]]).astype(complex); ep = 1j * sg[1]
def cc(u): return np.concatenate([ep @ u[2:].conj(), -ep @ u[:2].conj()])      # the wave with the opposite charge
def div(cur, u, du): h = 1e-6; return sum((cur(u + h * du[m])[m] - cur(u - h * du[m])[m]) / (2 * h) for m in range(4))
cur0 = lambda u: np.array([np.vdot(u, u).real] + [np.vdot(u, a_ @ u).real for a_ in al])
curp = lambda u: cur0(u + 0.5 * cc(u))
mx = [0, 0, 0]
for _ in range(30):
    u = cvec(4); du = [None] + [cvec(4) for _ in range(3)]; du[0] = -sum(al[i] @ du[i + 1] for i in range(3)) - 1j * 1.0 * be @ u
    mx[0] = max(mx[0], abs(div(cur0, u, du))); mx[1] = max(mx[1], abs(div(curp, u, du))); mx[2] = max(mx[2], abs(curp(u * np.exp(0.7j))[0] - curp(u)[0]))
check('C1 without an electric field the current of a wave plus half of its mirror in charge is kept in time as well. It depends on the common phase of the wave, and Dirac\'s does not: so that the current does not depend on it has to be said', mx[0] < 1e-6 and mx[1] < 1e-6 and mx[2] > 0.1)
re = lambda M_: np.block([[M_.real, -M_.imag], [M_.imag, M_.real]]); AL = [re(a_) for a_ in al]; IB = re(1j * be); IP = re(1j * np.eye(4)); idx = [(i, j) for i in range(8) for j in range(i, 8)]
def dim(ms):
    rows = []
    for i, j in idx: H = np.zeros((8, 8)); H[i, j] = H[j, i] = 1; rows.append(np.concatenate([(H @ m_ - m_ @ H).ravel() for m_ in ms]))
    return len(idx) - np.linalg.matrix_rank(np.array(rows))
check('C2 densities of second order in the wave that are kept in time: 4 without mass, 3 with a mass, 2 without a mass if the common phase does not count, and 1 with both, Dirac\'s', [dim(AL), dim(AL + [IB]), dim(AL + [IP]), dim(AL + [IB, IP])] == [4, 3, 2, 1])

# ---------------------------------------------------------------- D. a photon
fac = math.factorial
beta = lambda p, q: Fr(fac(p - 1) * fac(q - 1), fac(p + q - 1))
check('D1 continue the field of a photon into the ball with t^d on the degree d. Every part of its chance at a place is then an integral of the field and its derivatives along the radius of the place, with the weight t (1-t)^L', all(2 * Fr((d + 1) * (d + 2), 2) * Fr(fac(d), fac(d - L) * fac(L)) * beta(d - L + 2, L + 1) == d - L + 1 for d in range(25) for L in range(d + 1)))
b = sp.symbols('b0:4'); det = b[0] * b[3] - b[1] * b[2]; m_ = b[0] - sp.I; dm = m_ * (b[3] - sp.I) - b[1] * b[2]; at = {b[0]: -sp.I, b[3]: -sp.I, b[1]: 0, b[2]: 0}; res = []
for nn, l in ((1, 0), (2, 0), (1, 1), (2, 2)):
    f = b[0] ** nn / det ** (nn + 1) * (m_ / dm) ** l; res.append(sp.simplify((4 * (sp.diff(f, b[0], b[3]) - sp.diff(f, b[1], b[2])) / f).subs(at)))
check('D2 what the references of all views ask of a quadratic form obeys the wave equation for the chance of spin one half and the energy of light. For the chance of light and the energy of a gravitational wave it fails by exactly -1 and -2', res == [0, 0, -1, -2], str(res))

# ---------------------------------------------------------------- E. a mark that tells even from odd levels at T0
def chance(r, c, kk=3):                                        # chances of the null lines at T0 for the lowest wave of (r,0) with a mark of the overlap c that nobody reads
    z = Zq[:, 0]; lam = (1 - r * r) / (1 + r * r); P = (1 + c.real) / 2 * (1 - r * r) ** 2 / np.abs(1 - r * z) ** 4 + (1 - c.real) / 2 * (1 - r * r) ** 2 / np.abs(1 + r * z) ** 4
    return P - c.imag * ((1 - r * r) ** kk / (1 + r * r) ** (kk - 2) / ((1 - r * z.conj()) ** 2 * (1 + r * z) ** 2)).imag
def light(r, c):                                               # energy of a photon at T0, in units of hbar c/l
    z = Zq[:, 0]; return 2 * ((1 + c.real) / 2 * (1 - r * r) ** 3 / np.abs(1 - r * z) ** 6 + (1 - c.real) / 2 * (1 - r * r) ** 3 / np.abs(1 + r * z) ** 6 - c.imag * ((1 - r * r) ** 3 / ((1 - r * z.conj()) ** 3 * (1 + r * z) ** 3)).imag)
def best(fn):                                                  # the least value over all references, in four real dimensions
    def obj(v): x_ = v[:2] + 1j * v[2:]; nr = np.linalg.norm(v); w_ = x_ * (math.tanh(nr) / nr if nr > 1e-12 else 1.0); return fn(ref(w_))
    r_ = minimize(obj, rng.normal(size=4) * 0.05, method='BFGS', options=dict(gtol=1e-10)); v = r_.x; nr = np.linalg.norm(v); return (v[:2] + 1j * v[2:]) * (math.tanh(nr) / nr if nr > 1e-12 else 1.0), r_.fun
err = [0, 0, 0, 0, 0]
for r, c in ((0.5, 0.5 + 0j), (0.35, 0.8 + 0j), (0.6, 0.2 + 0j), (0.5, 0j), (0.5, 1 + 0j), (0.5, 0.3 - 0.6j)):
    rho = math.atanh(r); S, Ch = math.sinh(2 * rho), math.cosh(2 * rho); g_ = c.real + 1j * c.imag / Ch ** 4; P, G = chance(r, c), light(r, c)
    up, _ = best(lambda T: Wq @ (P * np.log(Dop(T)))); ue, Em = best(lambda T: Wq @ (G * Dop(T))); R = lambda u: 2 * u / (1 - abs(u) ** 2)
    err[0] = max(err[0], abs(Wq @ P - 1)); err[1] = max(err[1], abs(R(up[0]) - S * g_), abs(up[1])); err[2] = max(err[2], abs(2 * ue[0] / (1 + abs(ue[0]) ** 2) - S / Ch * g_), abs(ue[1])); err[3] = max(err[3], abs(Em - 0.5 - 1.5 * math.sqrt(1 + (1 - abs(g_) ** 2) * S ** 2)))
    sh = (lambda Y: np.abs((Y.reshape(44, na, na) + np.roll(np.roll(Y.reshape(44, na, na), na // 2, 1), na // 2, 2)) - (lambda V: V + np.roll(np.roll(V, na // 2, 1), na // 2, 2))(chance(r, 1 + 0j).reshape(44, na, na))).max())(P); err[4] = max(err[4], sh)
check('E1 found by search over all references: the null lines select sinh 2t = c sinh 2rho and the energy is least at tanh 2t = c tanh 2rho, while every event of T0 keeps its chance (for a mark with a phase c is Re c + i Im c/cosh^4 2rho)', err[0] < 1e-9 and max(err[1:3]) < 2e-5 and err[3] < 1e-8 and err[4] < 1e-10, 'errors %.0e, %.0e; least energy %.0e; events %.0e' % (err[1], err[2], err[3], err[4]))
tp = lambda c, rho: math.asinh(c * math.sinh(2 * rho)) / 2; te = lambda c, rho: math.atanh(c * math.tanh(2 * rho)) / 2; rho = math.atanh(0.5)
check('E2 the numbers for tanh rho = 1/2 and c = 1/2: 0.303 and 0.209 on the way to T, and near T0 the two part with 2c(1-c^2) rho^3', abs(math.tanh(tp(0.5, rho)) - 0.302776) < 1e-6 and abs(math.tanh(te(0.5, rho)) - 0.208712) < 1e-6 and abs((tp(0.5, 0.01) - te(0.5, 0.01)) / (2 * 0.5 * 0.75 * 1e-6) - 1) < 1e-3)
lev = [0, 0]
for _ in range(6):                                             # a list of lowest waves: each pulls with tanh d if chances count and with sinh 2d if energies do
    Tl = [ref(ball(0.6)) for _ in range(3)]; p = rng.dirichlet(np.ones(3)); cosh = lambda T: np.array([abs(ip(T, a_)) for a_ in Tl])
    for q_, (cost, pull) in enumerate(((lambda T: p @ np.log(cosh(T) ** 2), lambda d: np.tanh(d)), (lambda T: p @ (2 + 3 * (cosh(T) ** 2 - 1)), lambda d: np.sinh(2 * d)))):
        u, _ = best(cost); T = ref(u); tot_ = 0
        for w_, a_ in zip(p, Tl): v_ = ip(T, a_); d = math.acosh(max(1, abs(v_))); dirn = a_ * (-abs(v_) / v_) - math.cosh(d) * T; tot_ = tot_ + w_ * pull(np.array(d)) * dirn / math.sinh(d)
        lev[q_] = max(lev[q_], np.linalg.norm(tot_))
check('E3 the law of the lever for a list: at the selected reference the pulls w tanh d add up to zero, and where the energy is least the pulls w sinh 2d', max(lev) < 1e-4, 'left over %.0e and %.0e' % tuple(lev))
# the two-dimensional space of the lowest waves of T and its mirror image
def span(r):
    q = ((1 - r * r) / (1 + r * r)) ** 3; z = Zq[:, 0]; cf = (1 - r * r) ** 3; fs = [1 / (1 - r * z) ** 2, 1 / (1 + r * z) ** 2]; gs = [1 / (1 - r * z) ** 3, 1 / (1 + r * z) ** 3]; rs = [r, -r]
    raw = np.array([[cf * fs[i].conj() * fs[j] / (1 - rs[i] * rs[j]) for j in range(2)] for i in range(2)]); rawE = np.array([[2 * cf * gs[i].conj() * gs[j] for j in range(2)] for i in range(2)])
    V = np.array([[1, 1], [1, -1]]) / np.sqrt(2 * np.array([1 + q, 1 - q])); return q, np.einsum('ai,abn,bj->ijn', V, raw, V), np.einsum('ai,abn,bj->ijn', V, rawE, V)
r = 0.5; q, MP, ME = span(r); S, Ch = math.sinh(2 * rho), math.cosh(2 * rho); aa = math.sqrt(1 - q * q); dens = lambda M_, s_: np.einsum('ijn,ji->n', M_, s_).real
bloch = lambda s_: np.array([2 * s_[0, 1].real, 2 * s_[0, 1].imag, (s_[0, 0] - s_[1, 1]).real]); Rlin = lambda s_: S / aa * (bloch(s_)[0] + 1j * bloch(s_)[1] / Ch ** 4)
e4 = e5 = 0
for _ in range(5):
    m = cvec(4).reshape(2, 2); s_ = m @ m.conj().T; s_ /= np.trace(s_).real; P, G = dens(MP, s_), dens(ME, s_); u, _ = best(lambda T: Wq @ (P * np.log(Dop(T)))); e4 = max(e4, abs(2 * u[0] / (1 - abs(u[0]) ** 2) - Rlin(s_))); e5 = max(e5, abs(2 / 3 * (Wq @ (G * Zq[:, 0])) - Rlin(s_)))
check('E4 for every state made of the two waves the number R = sinh 2t of the selected reference, with its direction, is linear in the state, and two thirds of the mean place of its energy at T0', e4 < 3e-5 and e5 < 1e-9, 'search %.0e, energy %.0e' % (e4, e5))
worst = [0, 0]; top = 0
for c in (0.0, 0.5, 0.9):
    amp = np.array([[math.sqrt((1 + q) / 2), 0], [c * math.sqrt((1 - q) / 2), math.sqrt((1 - c * c) * (1 - q) / 2)]]); s0 = amp @ amp.conj().T; R0 = Rlin(s0)
    for j in range(300):
        nn = 2 + j % 4; U = np.linalg.qr(cvec(2 * nn).reshape(nn, 2))[0]; bs = (amp @ U.conj().T).T; ps = (np.abs(bs) ** 2).sum(1); Rs = np.array([Rlin(np.outer(b_, b_.conj()) / p_) for b_, p_ in zip(bs, ps)])
        worst[0] = max(worst[0], abs(ps @ Rs - R0)); var = ps @ np.abs(Rs - R0) ** 2; worst[1] = max(worst[1], var - (1 - c * c) * S ** 2)
    top = max(top, abs(((1 + c) / 2 * (S - c * S) ** 2 + (1 - c) / 2 * (-S - c * S) ** 2) - (1 - c * c) * S ** 2))
check('E5 in 900 readings of the mark the mean of R over the outcomes stays where it is without a reading, and its mean square deviation is at most (1-c^2) sinh^2 2rho, which the reading that tells T from its mirror image has', worst[0] < 1e-9 and worst[1] < 1e-9 and top < 1e-9)
pe = (1 + q) / 2; Ee = 2 + 1.5 * S ** 2 / (1 + q); Eo = 2 + 1.5 * S ** 2 / (1 - q); T_ = ref([0.5, 0]); P_e, P_o = dens(MP, np.diag([1, 0])), dens(MP, np.diag([0, 1])); up_e, _ = best(lambda T: Wq @ (P_e * np.log(Dop(T)))); up_o, _ = best(lambda T: Wq @ (P_o * np.log(Dop(T))))
check('E6 one mark with c = 0 and two readings. Even or odd, with the chances 0.608 and 0.392: both outcomes select T0, and at T their energies are 4.193 and 5.401. The sum or the difference of the two states of the mark, one half each: T or its mirror image, with the energies 2 and 22/3. Without the outcome all is the same, 14/3', abs(pe - 0.608) < 1e-9 and np.linalg.norm(up_e) < 1e-4 and np.linalg.norm(up_o) < 1e-4 and abs(Wq @ (dens(ME, np.diag([1, 0])) * Dop(T_)) - Ee) < 1e-8 and abs(Wq @ (dens(ME, np.diag([0, 1])) * Dop(T_)) - Eo) < 1e-8 and abs(Ee - 4.192982) < 1e-6 and abs(Eo - 5.401361) < 1e-6 and abs(pe * Ee + (1 - pe) * Eo - 14 / 3) < 1e-9 and abs((2 + 2 + 3 * S ** 2) / 2 - 14 / 3) < 1e-9)
e7 = [0, 0]
for _ in range(4):                                             # a mark of any level whose overlaps depend on the difference of the levels alone: a spread of the date at T0
    bt = rng.uniform(0, 2 * np.pi, 4) * 0.5; w_ = rng.dirichlet(np.ones(4)); r = 0.45; Tl = [ref([r * np.exp(1j * b_), 0]) for b_ in bt]; c1 = w_ @ np.exp(1j * bt)
    N = 60; d = np.arange(N); amp = np.sqrt((1 - r * r) ** 3 * (d + 1) * (d + 2) / 2) * r ** d; sig = sum(p_ * np.outer(amp * np.exp(1j * b_ * d), (amp * np.exp(1j * b_ * d)).conj()) for p_, b_ in zip(w_, bt)); mk = np.outer(amp, amp) * (w_ @ np.exp(1j * bt[:, None, None] * (d[None, :, None] - d[None, None, :])).reshape(4, -1)).reshape(N, N)
    u, _ = best(lambda T: sum(p_ * (2 + 3 * (abs(ip(T, a_)) ** 2 - 1)) for p_, a_ in zip(w_, Tl))); e7[0] = max(e7[0], np.abs(sig - mk).max()); e7[1] = max(e7[1], abs(2 * u[0] / (1 + abs(u[0]) ** 2) - c1 * math.tanh(2 * math.atanh(r))))
check('E7 any mark of the level whose overlaps depend on the difference of two levels alone is a spread of the date at T0. The energy is then least at tanh 2t = |c1| tanh 2rho, with the overlap c1 of neighbors, the mean of exp(i date)', e7[0] < 1e-12 and e7[1] < 2e-5)

e8 = 0
for kk in (2, 3, 5):                                           # spin one half, light, a gravitational wave; the overlap of the mark with a phase
    for r, c in ((0.5, 0.5 + 0j), (0.4, 0.3 + 0.7j)):
        rh = math.atanh(r); S_, C_ = math.sinh(2 * rh), math.cosh(2 * rh); P = chance(r, c, kk); u, _ = best(lambda T: Wq @ (P * np.log(Dop(T)))); e8 = max(e8, abs(2 * u[0] / (1 - abs(u[0]) ** 2) - S_ * (c.real + 1j * c.imag / C_ ** (kk + 1))), abs(Wq @ P - 1), -P.min())
check('E8 the law for the null lines holds for the weights 2, 3 and 5, with Re c + i Im c/cosh^(k+1) 2rho for an overlap with a phase, and no chance is negative', e8 < 2e-5, 'error %.0e' % e8)

# ---------------------------------------------------------------- F. the energies of light are one element of active space
def packet(N=4, kk=3):                                         # a wave aligned with the view, norm one in the weight kk, by degrees
    c = [(d, j, cvec(1)[0]) for d in range(N + 1) for j in range(d + 1)]; nr = math.sqrt(sum(abs(v) ** 2 for *_, v in c)); c = [(d, j, v / nr) for d, j, v in c]; f = 0
    for d, j, v in c: co = math.prod((kk + i) / (i + 1) for i in range(d)); f = f + v * math.sqrt(co * math.comb(d, j)) * Zq[:, 0] ** j * Zq[:, 1] ** (d - j)
    return c, f
f1 = f2 = f3 = f4 = 0; mn = 9
for _ in range(5):
    T = ref(ball(0.55)); f1 = max(f1, np.abs(element(2 / Dop(T) ** 3) - CT(T)).max()); c, f = packet(); rho_ = 2 * np.abs(f) ** 2; X = element(rho_)
    f2 = max(f2, abs(np.trace(X)), np.abs(X @ J - (X @ J).conj().T).max(), abs(2 / 3 * pairing(CT(ref([0, 0])), X) - sum(abs(v) ** 2 * (d + 2) for d, j, v in c)), abs(2 / 3 * pairing(CT(T), X) - Wq @ (rho_ * Dop(T)))); mn = min(mn, np.linalg.eigvalsh(X @ J)[0])
    g = change(0.25); ev = np.linalg.eigvals(X).real; u, Em = best(lambda T_: 2 / 3 * pairing(CT(T_), X)); f3 = max(f3, abs(Em + ev.min()), np.linalg.norm(X @ ref(u) + Em * ref(u)))
check('F1 the energies that all references of a view find for light are one element X of active space, E(T) = 2/3 B(C_T, X), and for the lowest photon of T it is C_T itself', f1 < 1e-8 and f2 < 1e-9 and mn > 0, 'errors %.0e, %.0e' % (f1, f2))
check('F2 the energy of a photon is least at the centrade of X with the negative norm, and it is there minus the eigenvalue', f3 < 1e-4, 'left over %.0e' % f3)
for _ in range(20):
    Tl = [ref(ball(0.8)) for _ in range(4)]; p = rng.dirichlet(np.ones(4)); X = sum(w_ * CT(a_) for w_, a_ in zip(p, Tl)); f4 = max(f4, abs(pairing(X, X) - 3 - 4.5 * sum(p[i] * p[j] * (abs(ip(Tl[i], Tl[j])) ** 2 - 1) for i in range(4) for j in range(4))))
check('F3 a list of lowest photons has the element sum p_i C_(T_i), and B(X,X) = 3 + 9/2 sum p_i p_j sinh^2 d_ij: three only for a list of one', f4 < 1e-8)
low = 9
for _ in range(200):
    nn = 1 + rng.integers(3); Xs = [element(2 * np.abs(packet(1 + int(rng.integers(3)))[1]) ** 2) for _ in range(nn)] if _ < 40 else None
    if Xs is None: break
    X = sum(w_ * x_ for w_, x_ in zip(rng.dirichlet(np.ones(nn)), Xs)); Em = -np.linalg.eigvals(X).real.min(); low = min(low, pairing(X, X) - 0.75 * Em ** 2, Em - 2)
check('F3b for every state of one photon B(X,X) is at least 3/4 of the square of its least energy, and that is at least 2: so B(X,X) >= 3, and three, or the element of a reference, only for a lowest photon', low > -1e-9 and abs(pairing(CT(ref(ball())), CT(ref(ball()))) - 3) > 1e-3, 'least excess %.3f' % low)
check('F4 for light alone the energy is the generator of the cubic\'s own turns with nothing left over: on the weight k the element C_T/3 has the values d + 2k/3 and the energy is d + (k+1)/2, equal for k = 3', [kk for kk in range(1, 12) if Fr(2 * kk, 3) == Fr(kk + 1, 2)] == [3])
r = 0.5; c = 0.5; Tp, Tm = ref([r, 0]), ref([-r, 0]); X = (1 + c) / 2 * CT(Tp) + (1 - c) / 2 * CT(Tm); TP, TE = ref([math.tanh(tp(c, rho)), 0]), ref([math.tanh(te(c, rho)), 0])
check('F5 in the case of E1 the energy is least at the centrade of X, and the null lines select the reference whose element has the same odd part as X at T0. The square of the least energy over the lowest, (2E-1)^2/9, exceeds one by (1-c^2) sinh^2 2rho, the greatest spread of E5', abs((X @ TE)[0] * TE[2] - (X @ TE)[2] * TE[0]) < 1e-9 and np.abs((CT(TP) - X)[:2, 2]).max() < 1e-9 and abs(((2 * (2 / 3 * pairing(CT(TE), X)) - 1) / 3) ** 2 - 1 - (1 - c * c) * S ** 2) < 1e-9)
eq = []
for _ in range(20):                                            # the eight numbers at T0: energy, three turns, four moves
    c_, f = packet(3); rho_ = 2 * np.abs(f) ** 2; X = element(rho_); Y = X @ J; n3 = [Wq @ (rho_ * np.einsum('ni,ij,nj->n', Zq[:, :2].conj(), s_, Zq[:, :2]).real) for s_ in sg]; E0 = Wq @ rho_; mv = np.array([Wq @ (rho_ * Zq[:, i]) for i in range(2)])
    eq.append(max(np.abs(Y[:2, :2] - (E0 * np.eye(2) + sum(a_ * b_ for a_, b_ in zip(n3, sg))) / 2).max(), np.abs(Y[:2, 2] - mv).max(), abs(Y[2, 2] - E0)))
check('F6 the eight numbers of X at a reference are the energy, the three parts of its mean direction along the circles, and the four of its mean place among the lifts', max(eq) < 1e-9)

# ---------------------------------------------------------------- G. two readings of one mark
X1, X2 = CT(Tp), CT(Tm)
Xe, Xo = element(dens(ME, np.diag([1, 0]))), element(dens(ME, np.diag([0, 1]))); mix = pe * Xe + (1 - pe) * Xo
spread = lambda L: sum(p_ * abs(X_i[0, 2]) ** 2 for p_, X_i in L)
check('G1 let a field follow the mean element of each outcome. Without the outcome the mean field is the same for both readings of the mark, and its spread is not: zero for even and odd, and sinh^2 2rho in units of (3/2)^2 for the two places. So a probe beside the photon would show which reading was made, before word can arrive', np.abs(mix - (X1 + X2) / 2).max() < 1e-8 and spread([(pe, Xe), (1 - pe, Xo)]) < 1e-12 and abs(spread([(0.5, X1), (0.5, X2)]) - (1.5 * S) ** 2) < 1e-9)
Tl = [ref(ball(0.7)) for _ in range(6)]; feat = lambda T, D=3: np.array([(T[0] / T[2]) ** i * (T[1] / T[2]) ** j * ((T[0] / T[2]).conj()) ** k_ * ((T[1] / T[2]).conj()) ** l_ for i in range(D) for j in range(D) for k_ in range(D) for l_ in range(D)])
P1, P2 = dens(MP, np.diag([1, 0])), dens(MP, np.diag([0, 1])); up_, dn_ = chance(r, 1 + 0j), chance(r, -1 + 0j)
check('G3 what is read with chances that are linear in the state shows nothing: the chances of all null lines, without the outcome, are the same for both readings of the mark', np.abs(pe * P1 + (1 - pe) * P2 - (up_ + dn_) / 2).max() < 1e-9)
check('G2 different lists of lowest waves are different states: six of them are linearly independent. So there is one list at most, however a mark is read', np.linalg.matrix_rank(np.array([feat(T) * 1.0 for T in Tl]), tol=1e-8) == 6)

print('%d of %d checks passed' % (ok, tot))
if ok != tot: sys.exit(1)
