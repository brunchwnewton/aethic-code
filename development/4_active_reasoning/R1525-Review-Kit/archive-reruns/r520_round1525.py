#!/usr/bin/env python3
"""Round R1525 (Claude Opus 5.6): why the chance of a place is the square of the wave, without putting the second power in.
 A  the premise of R1524: a list of states with shares is not yet a density matrix
 B  a density that depends on the wave at the place alone, by one rule for all references: the power is two for every spin
 C  an electron with mass: boosts alone, and what is kept in time
 D  the sums over all places for the weights one, two and three in closed form (the other Claude, note 20)
 E  why there is one rule for a null line and not for a reference (the other Claude, note 20)
 F  the references of all views: spin one half has a chance at a place, light an energy and no chance, a gravitational wave neither
 G  a photon for the references of one view: its chance, its potential and its field, and the sums over all places (after ChatGPT's review of R1524)
 H  one bit on record: what the events of one reference hide and those of another show (after the same review)
 I  sums of null lines, the kinetic term of the cubic, and a clock for all places (after the same review)
Needs numpy, scipy, sympy. Exits with an error if a check fails. Run: python3 r520_round1525.py"""
import math, itertools, sys
import numpy as np, sympy as sp
from scipy.linalg import expm
from scipy.optimize import brentq
rng = np.random.default_rng(1525)
ok = tot = 0
def check(name, cond, detail=''):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(('PASS  ' if cond else 'FAIL  ') + name + (('   [' + detail + ']') if detail else ''))
J = np.diag([1.0, 1.0, -1.0]).astype(complex)
pair = lambda a, b: a.conj() @ J @ b
def ref(x): x = np.asarray(x, complex); return np.append(x, 1) / math.sqrt(1 - np.vdot(x, x).real)
def sphere(): v = rng.normal(size=4); v /= np.linalg.norm(v); return np.array([v[0] + 1j * v[1], v[2] + 1j * v[3]])
def ball(r=0.8): return sphere() * r * rng.uniform() ** 0.25
def rising(a, n):
    r = 1.0
    for i in range(n): r *= a + i
    return r
sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
S4 = [np.eye(2, dtype=complex)] + sig; sb = [S4[0]] + [-s for s in sig]
def cvec(n): return rng.normal(size=n) + 1j * rng.normal(size=n)
def mat(x): return sum(x[i] * S4[i] for i in range(4))                     # an event as a Hermitian matrix, x0 + x.s
def vec(X): return np.array([np.trace(X @ S4[i]) / 2 for i in range(4)])
def outerpow(v, m):
    t = v
    for _ in range(m - 1): t = np.multiply.outer(t, v)
    return t

# ---------------------------------------------------------------- A. the premise
e0, e1 = np.array([1, 0], complex), np.array([0, 1], complex)
four = lambda v: abs(v[0]) ** 4 / (abs(v[0]) ** 4 + abs(v[1]) ** 4); two = lambda v: abs(v[0]) ** 2
w1, w2 = np.array([math.cos(0.3), math.sin(0.3)]), np.array([math.cos(0.3), -math.sin(0.3)]); share = [math.cos(0.3) ** 2, math.sin(0.3) ** 2]
same = np.allclose((np.outer(w1, w1) + np.outer(w2, w2)) / 2, share[0] * np.outer(e0, e0) + share[1] * np.outer(e1, e1))
d4 = abs((four(w1) + four(w2)) / 2 - (share[0] * four(e0) + share[1] * four(e1))); d2 = abs((two(w1) + two(w2)) / 2 - (share[0] * two(e0) + share[1] * two(e1)))
check('A1 a rule with the fourth power can also give a list of states the mean of their chances, but then two lists with one density matrix have different chances; so "a mixture of states has the mixture of their chances" is not enough for the mean of an operator', same and d4 > 0.05 and d2 < 1e-12, 'difference %.3f with the fourth power, %.0e with the second' % (d4, d2))

# ---------------------------------------------------------------- B. the power
q, n, s, m = sp.symbols('q n s m', positive=True)
sol = sp.solve([q * (s + 1) - (3 + n), q * s - (1 + n)], [q, n], dict=True)
check('B1 a density of rays, each counted with the nth power of its energy, that is a power q of the size of a wave of spin s: q(s+1) = 3+n under a change of scale and q s = 1+n under a boost give q = 2 and n = 2s-1 for every spin', len(sol) == 1 and sp.simplify(sol[0][q] - 2) == 0 and sp.simplify(sol[0][n] - (2 * s - 1)) == 0)
w = (m - 1) / 2 + s                                            # in m dimensions of space a wave without mass has the weight (m-1)/2 + s
sol2 = sp.solve([q * w - (m + n), q * s - (1 + n)], [q, n], dict=True)
check('B2 the power is two in any number m of dimensions of space: across a ray there are m-1 directions, and the wave falls with the power (m-1)/2 of a length', len(sol2) == 1 and sp.simplify(sol2[0][q] - 2) == 0)
def herm(a=1.0): h = cvec(4).reshape(2, 2) * a; return (h + h.conj().T) / 2
def change(a=0.35):                                            # a change of reference with a factor that differs from event to event: X -> (AX+B)(CX+D)^-1 in U(2,2)
    u, b, c = cvec(4).reshape(2, 2) * a, herm(a), herm(a); return expm(np.block([[u, b], [c, -u.conj().T]]))
def act(g, X): return (g[:2, :2] @ X + g[:2, 2:]) @ np.linalg.inv(g[2:, :2] @ X + g[2:, 2:])
def size(S, A0, c, X): M_ = X - A0; return np.linalg.norm(M_ @ c) ** round(2 * S) / abs(np.linalg.det(M_)) ** round(2 * S + 1)
def field(S, A0, c, X): M_ = X - A0; return outerpow(M_ @ c, round(2 * S)) / np.linalg.det(M_) ** round(2 * S + 1)
spins = (0.5, 1, 1.5, 2); A0 = -1j * np.eye(2); eq = 0
for S in spins:
    for _ in range(10):
        x, c = rng.normal(size=4), cvec(2); h = 1e-4; E4 = np.eye(4) * h
        res = sum(np.tensordot(S4[i], (field(S, A0, c, mat(x + E4[i])) - field(S, A0, c, mat(x - E4[i]))) / (2 * h), axes=(1, 0)) for i in range(4))
        eq = max(eq, np.abs(res).max() / np.abs(field(S, A0, c, mat(x))).max())
def jets(g, X, kap, h=1e-5):                                   # lengths and the Doppler factor from the map itself
    dX = h * herm(); dY = (act(g, X + dX) - act(g, X - dX)) / 2; Om = math.sqrt(abs(np.linalg.det(dY) / np.linalg.det(dX)))
    dn = h * np.outer(kap, kap.conj()); dN = (act(g, X + dn) - act(g, X - dn)) / 2; return Om, (np.trace(dN) / np.trace(dn)).real / Om
spread = {0.0: 0.0, 0.5: 9.0, -0.5: 9.0}; om = []
for S in spins:
    for _ in range(6):
        g, c = change(), cvec(2); A1, c1 = act(g, A0), (g[2:, :2] @ A0 + g[2:, 2:]) @ c; r = []
        for _ in range(25):
            X = herm(1.2); Om, Dp = jets(g, X, (X - A0) @ c); om.append(Om); r.append((size(S, A1, c1, act(g, X)) / size(S, A0, c, X) * Om ** (S + 1) / Dp ** S, Om))
        r = np.array(r)
        for dl in spread:
            v = np.log(r[:, 0] * r[:, 1] ** dl); spread[dl] = max(spread[dl], np.ptp(v)) if dl == 0 else min(spread[dl], np.ptp(v))
check('B3 exact waves of spin 1/2, 1, 3/2 and 2 at two references whose lengths differ from event to event: the size changes by Omega^(-s-1) D^s, and by no other power of Omega', eq < 1e-5 and spread[0.0] < 1e-4 and spread[0.5] > 0.05 and spread[-0.5] > 0.05, 'Omega from %.2f to %.2f; spread of the ratio %.0e, with another power at least %.2f' % (min(om), max(om), spread[0.0], min(spread[0.5], spread[-0.5])))
er = ee = 0
for _ in range(12):                                            # parallel rays y + t n: their number in a volume of the other reference, and the rate of a phase there
    g = change(0.3); x = rng.normal(size=4) * 0.6; kap = cvec(2); kap /= np.linalg.norm(kap); nn = np.array([np.vdot(kap, s_ @ kap).real for s_ in sig]); Om, Dp = jets(g, mat(x), kap); t0 = vec(act(g, mat(x)))[0].real
    def pos(y):
        f = lambda t: vec(act(g, mat(np.append(x[0] + t, x[1:] + y + t * nn))))[0].real - t0
        t_ = brentq(f, -0.02, 0.02, xtol=1e-15); return vec(act(g, mat(np.append(x[0] + t_, x[1:] + y + t_ * nn))))[1:].real
    h = 1e-4; jac = np.array([(pos(h * e) - pos(-h * e)) / (2 * h) for e in np.eye(3)]); er = max(er, abs(1 / abs(np.linalg.det(jac)) / (Om ** -3 * Dp) - 1))
    gi = np.linalg.inv(g); Xp = act(g, mat(x)); ph = lambda Y: (lambda z: (z[0] - z[1:] @ nn).real)(vec(act(gi, Y))); ee = max(ee, abs((ph(Xp + h * S4[0]) - ph(Xp - h * S4[0])) / (2 * h) / (Dp / Om) - 1))
check('B4 counted one by one, rays have the density Omega^-3 D and the energy Omega^-1 D at the other reference', er < 1e-4 and ee < 1e-5, 'errors %.0e, %.0e' % (er, ee))
ea = 0; eo = 9
for S in spins:
    for _ in range(8):
        x, c = rng.normal(size=4) * 0.7, cvec(2)
        def ray(y): k_ = (mat(np.append(x[0], y)) - A0) @ c; return np.array([np.vdot(k_, s_ @ k_).real for s_ in sig]) / np.vdot(k_, k_).real
        t_ = rng.uniform(0.5, 2); h = 1e-4; n0 = ray(x[1:]); jac = np.eye(3) + t_ * np.array([(ray(x[1:] + h * e) - ray(x[1:] - h * e)) / (2 * h) for e in np.eye(3)]); area = abs(np.linalg.det(jac)); r_ = size(S, A0, c, mat(np.append(x[0] + t_, x[1:] + t_ * n0))) / size(S, A0, c, mat(x))
        ea = max(ea, abs(r_ ** 2 * area - 1)); eo = min(eo, abs(r_ ** 3 * area - 1))
check('B5 along each ray of such a wave, for every spin, the square of its size times the area across the rays stays the same', ea < 1e-5 and eo > 1e-2)
def total(A_, c, pw, N=(140, 48, 64)):                         # the sum of |wave|^pw over the space of a reference, at the time of the wave's center
    U_, V_ = (A_ + A_.conj().T) / 2, (A_.conj().T - A_) / 2j; cen, R = vec(U_).real, np.trace(V_).real / 2
    a, wa = np.polynomial.legendre.leggauss(N[0]); b, wb = np.polynomial.legendre.leggauss(N[1]); ph = 2 * math.pi * np.arange(N[2]) / N[2]
    rr = R * (1 + a) / (1 - a); wr = wa * 2 * R / (1 - a) ** 2 * rr ** 2; RR, CC, PP = np.meshgrid(rr, b, ph, indexing='ij'); st = np.sqrt(1 - CC ** 2); d3 = [RR * st * np.cos(PP), RR * st * np.sin(PP), RR * CC]
    Ms = cen[0] * S4[0] + sum((cen[i + 1] + d3[i])[..., None, None] * sig[i] for i in range(3)) - A_; v = Ms @ c; f = np.linalg.norm(v, axis=-1) / abs(np.linalg.det(Ms)) ** 2
    return float(np.einsum('i,j,ijk->', wr, wb, f ** pw) * 2 * math.pi / N[2])
t2, t3 = [], []
for _ in range(6):
    g, c = change(0.3), cvec(2); c /= np.linalg.norm(c); N0 = np.linalg.inv(g[2:, :2] @ A0 + g[2:, 2:]); K = abs(np.linalg.det(N0)) ** 2
    t2.append(total(act(g, A0), np.linalg.inv(N0) @ c, 2) * K ** 2 / (math.pi ** 2 / 4)); t3.append(total(act(g, A0), np.linalg.inv(N0) @ c, 3) * K ** 3 / total(A0, c, 3))
check('B6 for a quantum of spin one half the squares add up to the same at every reference, and the third powers do not', max(abs(v - 1) for v in t2) < 1e-6 and max(abs(v - 1) for v in t3) > 0.05, 'squares within %.0e, third powers from %.2f to %.2f' % (max(abs(v - 1) for v in t2), min(t3), max(t3)))
check('B7 no power of the size of a light wave is a chance: a change of scale would ask for 3/2 and a boost for 1', sp.Rational(3, 2) != 1 and sp.solve([q * 2 - 3, q * 1 - 1], [q]) == [])
def mean_power(k, d, pw): c2 = rising(k, d) / math.factorial(d); return c2 ** (pw / 2) / (1 + d * pw / 2)      # mean over the leaf of |f|^pw for f = c z1^d of norm one in the weight k
tot_ = {k: [mean_power(k, d, 4 / k) for d in range(4)] for k in (1, 2, 3, 5)}
check('B8 for the references of one view a change of scale and the Doppler factor go together, so there a chance could be the power 4/k of the size; for spin one half that is the square, and only then does it add up to one for every state', np.allclose(tot_[2], 1) and all(abs(tot_[k][1] - 1) > 0.02 for k in (1, 3, 5)), 'sums for the wave z1: ' + ', '.join('k=%d: %.3f' % (k, tot_[k][1]) for k in tot_))

# ---------------------------------------------------------------- C. an electron with mass
err = 0
for _ in range(100):                                           # SL(2,C) carries any spinor into any other, so a vector that depends on one spinor is a fixed multiple of its null vector
    l0, l1 = cvec(2), cvec(2); M0 = np.column_stack([l0, [-l0[1].conj(), l0[0].conj()]]); M1 = np.column_stack([l1, [-l1[1].conj(), l1[0].conj()]])
    M0[:, 1] /= np.vdot(l0, l0).real; M1[:, 1] /= np.vdot(l1, l1).real; g = M1 @ np.linalg.inv(M0); err = max(err, abs(np.linalg.det(g) - 1), np.abs(g @ l0 - l1).max())
check('C1 the changes of observer carry every spinor into every other', err < 1e-9)
def vecrep(X):                                                 # action on a vector through x^mu s_mu -> exp(X) x exp(X)^+
    M_ = np.zeros((4, 4))
    for j_ in range(4): Y = X @ S4[j_] + S4[j_] @ X.conj().T; M_[:, j_] = [np.trace(Y @ S4[i]).real / 2 for i in range(4)]
    return M_
stab = [np.array([[0, 1], [0, 0]], complex), np.array([[0, 1j], [0, 0]], complex)]                                # they leave (1,0) as it is
nul = np.linalg.svd(np.vstack([vecrep(X) for X in stab])); dimfix = int((nul[1] < 1e-12).sum()); fix = nul[2][-1] / nul[2][-1][0]
check('C2 the changes that leave a spinor as it is leave one vector as it is, its null vector: so a chance and its flow that depend on one half of the wave alone are its square and no other power', dimfix == 1 and np.allclose(fix, [1, 0, 0, 1]))
def derivs(mm, l, r):                                          # random first derivatives at a place that obey i sbar.d l = m r and i s.d r = m l
    dl = np.array([cvec(2) for _ in range(4)]); dr = np.array([cvec(2) for _ in range(4)])
    dl[0] = -1j * mm * r - sum(sb[i] @ dl[i] for i in (1, 2, 3)); dr[0] = -1j * mm * l - sum(S4[i] @ dr[i] for i in (1, 2, 3)); return dl, dr
rows = []
for _ in range(60):                                            # J = A L + B R with A and B functions of zeta = r^+ l: the divergence is linear in A, B and their derivatives at a fixed zeta
    l = cvec(2); r = cvec(2); r = r * np.conj((0.7 + 0.2j) / (r.conj() @ l)); dl, dr = derivs(1.0, l, r)
    L = np.array([(l.conj() @ sb[i] @ l).real for i in range(4)]); R = np.array([(r.conj() @ S4[i] @ r).real for i in range(4)])
    dL = sum(2 * (l.conj() @ sb[i] @ dl[i]).real for i in range(4)); dR = sum(2 * (r.conj() @ S4[i] @ dr[i]).real for i in range(4)); dz = np.array([dr[i].conj() @ l + r.conj() @ dl[i] for i in range(4)])
    rows.append([dL, dR, 2 * (L @ dz).real, -2 * (L @ dz).imag, 2 * (R @ dz).real, -2 * (R @ dz).imag])
sv = np.linalg.svd(np.array(rows)); ker = int((sv[1] < 1e-9 * sv[1][0]).sum()); kv = sv[2][-1]
check('C3 for both halves l and r the only flow that depends on the wave at the place, that all observers agree on and that is kept in time is |l|^2 + |r|^2 with its current, Dirac\'s, also if its factors may depend on the product of the halves (Holland 2003 proves it in general)', ker == 1 and np.allclose(kv / kv[0], [1, 1, 0, 0, 0, 0], atol=1e-8), 'one solution of six unknowns, (%s)' % ', '.join('%.0f' % abs(v) if abs(v) > 1e-6 else '0' for v in kv / kv[0]))

# ---------------------------------------------------------------- D. sums over all places
def mean(fn, N=400):
    x_, w_ = np.polynomial.legendre.leggauss(N); s_ = (x_ + 1) / 2; th = 2 * math.pi * np.arange(N) / N; S_, TH = np.meshgrid(s_, th, indexing='ij'); return (w_[:, None] / 2 * fn(np.sqrt(S_) * np.exp(1j * TH))).sum() / N
err = 0
for r_ in (0.3, 0.55, 0.8):
    c_ = {k: mean(lambda z, k=k: (1 - r_ ** 2) ** k / abs(1 - r_ * z) ** (2 * k)) for k in (1, 2, 3)}; ch = 1 / math.sqrt(1 - r_ ** 2)
    err = max(err, abs(c_[1] - (1 - r_ ** 2) * math.log(1 / (1 - r_ ** 2)) / r_ ** 2), abs(c_[2] - 1), abs(c_[3] - (3 * ch ** 2 - 1) / 2))
r1, r2 = math.sqrt(0.64 / 3.64), math.sqrt(5.34 / 8.34)        # the two distances at which the weight three gives 1.32 and 3.67
g1 = [(1 - r_ ** 2) * math.log(1 / (1 - r_ ** 2)) / r_ ** 2 for r_ in (r1, r2)]
check('D1 the square of the lowest wave of a reference at the distance rho, summed over all places of the first: ln(cosh^2)/sinh^2 for the weight one, 1 for two, (3 cosh^2 - 1)/2 for three', err < 1e-8, 'where the last is 1.32 and 3.67 the first is %.2f and %.2f; the other Claude found 0.91 and 0.58 by sampling' % tuple(g1))

# ---------------------------------------------------------------- E. a null line and a reference
def cross(T, Y, T2): return pair(T, Y) * pair(Y, T2) / pair(T, T2) / pair(Y, Y)
T, T2, Y = ref(ball()), ref(ball()), ref(ball()); inv = 0; var = []
for _ in range(50):
    X = cvec(9).reshape(3, 3) * 0.3; X = X - J @ X.conj().T @ J; g = expm(X); inv = max(inv, abs(cross(g @ T, g @ Y, g @ T2) / cross(T, Y, T2) - 1)); var.append(cross(T, ref(ball()), T2))
Zs = [np.append(sphere(), 1) for _ in range(50)]
check('E1 three vectors have one invariant without weight; it exists for a reference between two others and takes many values, and for a null line its denominator is zero', inv < 1e-9 and np.ptp(np.abs(var)) > 0.1 and max(abs(pair(Z, Z)) for Z in Zs) < 1e-12)
def level_rule(k, h, x, y, N=60):                              # at the first reference: sum over the levels d of h(d) times the projection, between the lowest states at x and y
    t = np.vdot(x, y); nx, ny = (1 - np.vdot(x, x).real) ** (k / 2), (1 - np.vdot(y, y).real) ** (k / 2); return nx * ny * sum(h(d) * rising(k, d) / math.factorial(d) * t ** d for d in range(N))
hs = (lambda d: float(d == 0), lambda d: 0.5 ** d, lambda d: 1 / (1 + d)); xa = ball(0.6); vals = [level_rule(2, h, xa, xa).real for h in hs]
u_, _ = np.linalg.qr(cvec(4).reshape(2, 2)); turn = max(abs(level_rule(2, h, u_ @ xa, u_ @ xa) - level_rule(2, h, xa, xa)) for h in hs)
check('E2 for a reference in the place of the null line every function of its energy gives a rule that is alike for all, so there the square is one of many', turn < 1e-12 and len({round(v, 6) for v in vals}) == 3 and all(0 <= v <= 1 + 1e-9 for v in vals), 'three of them for one state: %.3f, %.3f, %.3f' % tuple(vals))

# ---------------------------------------------------------------- F. every quantum of spin one half without mass
def sym(vs):
    m_ = len(vs); out_ = 0
    for p in itertools.permutations(range(m_)):
        t_ = vs[p[0]]
        for i in p[1:]: t_ = np.multiply.outer(t_, vs[i])
        out_ = out_ + t_
    return out_ / math.factorial(m_)
def coh(ze, nn): return np.concatenate([nn, np.stack([sym([ze[a_], nn]) for a_ in range(2)]).ravel(), np.stack([sym([ze[a_], ze[b_], nn]) for a_, b_ in ((0, 0), (0, 1), (1, 1))]).ravel()])
vs = np.array([coh(cvec(4).reshape(2, 2) * 0.8, cvec(2)) for _ in range(600)]); U = np.linalg.svd(vs, full_matrices=False); rk = int((U[1] > 1e-9 * U[1][0]).sum()); co_ = vs @ U[2][:rk].conj().T
iu = np.triu_indices(rk); io = np.triu_indices(rk, 1); Q = np.array([np.concatenate([np.outer(c.conj(), c).real[iu], np.outer(c.conj(), c).imag[io]]) for c in co_]); Q /= np.linalg.norm(Q, axis=1)[:, None]; s_ = np.linalg.svd(Q, compute_uv=False)
check('F1 the lowest quanta of spin one half of all references of all views span all of one hand (levels 0 to 2: 2+6+12) and fix every operator on them', rk == 20 and int((s_ > 1e-9 * s_[0]).sum()) == 400, 'dimension %d, %d of 400 numbers' % (rk, int((s_ > 1e-9 * s_[0]).sum())))

def W_(S, X, A, c): M_ = X - A; return outerpow(M_ @ c, round(2 * S)) / np.linalg.det(M_) ** round(2 * S + 1)           # lowest wave of spin S of a reference A (a complex event) with the spinor c
def ov(S, A, c, B, e): M_ = B - A.conj().T; return (c.conj() @ M_ @ e) ** round(2 * S) / np.linalg.det(M_) ** round(2 * S + 1)   # overlap of two such waves, up to a constant
def tube(): return herm(0.8) - 1j * (lambda h: h @ h.conj().T + 0.3 * np.eye(2))(cvec(4).reshape(2, 2) * 0.6)
nr = []
for _ in range(5): A_, c = tube(), cvec(2); nr.append(total(A_, c, 2) / abs(ov(0.5, A_, c, A_, c)))
def box(fn, B, h=2e-3):                                        # wave operator in the complex event B, relative to the size of its terms
    f0 = fn(B); T_ = [(fn(B + h * S4[i]) - 2 * f0 + fn(B - h * S4[i])) / h ** 2 for i in range(4)]; return np.abs(T_[0] - T_[1] - T_[2] - T_[3]).max() / max(np.abs(t).max() for t in T_)
res = {}
for nm, S, Sr in (('chance, spin 1/2', 0.5, 0.5), ('energy, light', 1, 1), ('chance, light', 1, 0.5), ('energy, gravitational wave', 2, 1)):
    v = []                                                     # asked for: the rays of the lowest wave of each reference, with the right sum. Between two references: the ray wave of spin Sr times the ratio of overlaps
    for _ in range(12): A_, B_, c, e, X = tube(), tube(), cvec(2), cvec(2), herm(0.8); v.append(box(lambda B: W_(Sr, X, B, e) * ov(S, A_, c, B, e) / ov(Sr, A_, c, B, e), B_))
    res[nm] = (min(v), max(v))
check('F2 between two references of any views the mean of an operator obeys the wave equation in each. What all references ask for does so for the chance of spin one half and the energy of light, and not for the chance of light or the energy of a gravitational wave (Weinberg and Witten 1980)', np.ptp(nr) / np.mean(nr) < 1e-6 and res['chance, spin 1/2'][1] < 1e-3 and res['energy, light'][1] < 1e-3 and res['chance, light'][0] > 0.005 and res['energy, gravitational wave'][0] > 0.005, '; '.join('%s: %.0e to %.0e' % (a_, *b_) for a_, b_ in res.items()))

# ---------------------------------------------------------------- G. a photon for the references of one view
from fractions import Fraction as Fr
def co(a, d):                                                  # coefficient of t^d in (1-t)^-a
    r = Fr(1)
    for i in range(d): r = r * (a + i) / (i + 1)
    return r
def multiplier(k, p, d): return sum(co(p, a) ** 2 / (a + 1) * co(k - p, d - a) for a in range(d + 1)) / co(k, d)      # sum over all places of the rule (d), on the degree d, the lowest wave set to one
en = {k: all(multiplier(k, 3, d) == 1 + Fr(2 * d, k + 1) for d in range(8)) for k in range(3, 10)}
check('G1 the sums over all places: the rule for a chance gives 1 for every wave, the rule for an energy gives 1+3d/2k, and that is the energy 1+2d/(k+1) of the wave for light alone (k = 3)', all(multiplier(k, 2, d) == 1 for k in range(2, 10) for d in range(8)) and all(multiplier(k, 3, d) == 1 + Fr(3 * d, 2 * k) for k in range(3, 10) for d in range(8)) and en == {k: k == 3 for k in range(3, 10)})
sq = lambda k, d: co(k, d) / (d + 1)                           # sum over all places of the square of a wave of norm one
Ed = lambda k, d: d + Fr(k + 1, 2)
check('G2 over all places the square of a wave adds up to 1 for spin one half, E/2 for light and (E^3-E)/24 for a gravitational wave, with the energy E in units of hbar c/l', all(sq(2, d) == 1 and sq(3, d) == Ed(3, d) / 2 and sq(5, d) == (Ed(5, d) ** 3 - Ed(5, d)) / 24 and sq(4, d) == (Ed(4, d) ** 2 - Fr(1, 4)) / 6 for d in range(12)))
hd = lambda d: (d + 1) * (d + 2) / 2
def chance_element(d, e, z): return sum((d - L + 1) * (e - L + 1) * np.conj(z) ** (d - L) * z ** (e - L) for L in range(min(d, e) + 1)) / math.sqrt(hd(d) * hd(e))      # the rule K2 K1 K2 between waves z1^d and z1^e
zz = [math.sqrt(x_) * np.exp(1.1j) for x_ in (0.0, 0.1, 0.37, 1.0)]
g3 = max(abs(chance_element(1, 1, z) - (1 + 4 * abs(z) ** 2) / 3) for z in zz); x_ = sp.symbols('x'); cc = sp.integrate((1 + 4 * x_) / 3, (x_, 0, sp.Rational(1, 10))); ce = sp.integrate(2 * x_, (x_, 0, sp.Rational(1, 10)))
check('G3 for the wave z1 of a photon the chance of a place is (1+4x)/3 and the energy there 2x of the whole, with x = |z1|^2: where x < 1/10 lie 4 per cent of the chance and 1 per cent of the energy', g3 < 1e-12 and cc == sp.Rational(1, 25) and ce == sp.Rational(1, 100))
def qmat(z): return np.array([[z[0], z[1]], [-np.conj(z[1]), np.conj(z[0])]])
eps = np.array([[0, 1], [-1, 0]], complex)
def fq(Q, a_, u): x = Q.conj().T @ a_; return x[0] * u[1] - x[1] * u[0]
def triplet(u): return np.array([u @ eps @ s_ @ u for s_ in sig])                                                   # the vector of the spinor u u, a null complex vector
def potential(Q, t, terms): return sum(cc_ * np.exp(-1j * (d + 2) * t) * (d + 1) / math.sqrt(hd(d)) * fq(Q, a_, u) ** d * triplet(u) for d, a_, u, cc_ in terms)     # the part of the chance that leaves nothing behind
def fieldF(Q, t, terms): return sum(cc_ * np.exp(-1j * (d + 2) * t) * math.sqrt(2 * hd(d)) * fq(Q, a_, u) ** d * triplet(u) for d, a_, u, cc_ in terms)               # the field, normalized to the energy
def along(fn, Q, j, h=1e-5): stp = lambda s_: Q @ (math.cos(s_) * np.eye(2) + 1j * math.sin(s_) * sig[j]); return (fn(stp(h)) - fn(stp(-h))) / (2 * h)
lev = np.zeros((3, 3, 3)); 
for i, j, k in itertools.permutations(range(3)): lev[i, j, k] = np.linalg.det(np.eye(3)[[i, j, k]])
def curl(fn, Q): dv = np.array([along(fn, Q, j) for j in range(3)]); return np.einsum('ijk,jk->i', lev, dv) + 2 * fn(Q), np.trace(dv)
unit = lambda v: v / np.linalg.norm(v); e1_ = e2_ = e3_ = 0
for _ in range(6):
    terms = [(d, unit(cvec(2)), unit(cvec(2)), cvec(1)[0]) for d in range(5) for _ in range(2)]; Q = qmat(sphere()); t = rng.uniform(); h = 1e-5
    dP = (potential(Q, t + h, terms) - potential(Q, t - h, terms)) / (2 * h); F_ = fieldF(Q, t, terms); e1_ = max(e1_, np.abs(1j / math.sqrt(2) * dP - F_).max() / np.abs(F_).max())
    cF, dv = curl(lambda q_: fieldF(q_, t, terms), Q); dF = (fieldF(Q, t + h, terms) - fieldF(Q, t - h, terms)) / (2 * h); e2_ = max(e2_, np.abs(cF - 1j * dF).max() / np.abs(cF).max(), abs(dv) / np.abs(cF).max())
    cA, dv = curl(lambda q_: potential(q_, t, terms), Q); e3_ = max(e3_, np.abs(cA - 1j * dP).max() / np.abs(cA).max(), abs(dv) / np.abs(cA).max())
check('G4 the part of a photon\'s chance that leaves nothing behind is the square of a field without divergence whose rate is the field E+iB for every packet of one hand: the potential A. Both obey Maxwell\'s equations on the leaf', max(e1_, e2_, e3_) < 1e-7, 'errors %.0e, %.0e, %.0e' % (e1_, e2_, e3_))
chan0 = lambda d: 2 * (d + 1) / (d + 2) / (d + 1)                # the part of the chance on the degree d that leaves nothing behind, over all places: |Phi_0|^2 = 2 (d+1)/(d+2) x^d
check('G5 in a wave of the energy E this part is the share 2/E of the chance', all(abs(chan0(d) - 2 / (d + 2)) < 1e-12 and abs((d + 1) ** 2 / hd(d) - 2 * (d + 1) / (d + 2)) < 1e-12 for d in range(12)))
check('G6 on the circle z1 = 0 the wave z1^d vanishes with its derivatives below the order d, and the chance there is 2/(d+1)(d+2)', all(abs(chance_element(d, d, 0j) - 1 / hd(d)) < 1e-12 for d in range(6)))

# ---------------------------------------------------------------- H. one bit on record
x_, w_ = np.polynomial.legendre.leggauss(60); Zd = (np.sqrt((1 + x_[:, None]) / 2) * np.exp(2j * np.pi * np.arange(160) / 160)).ravel(); Wd = np.repeat(w_ / 320, 160)     # z1 is even on the unit disk
def packet(r, marks):                                          # the lowest photon of the reference at r, with a mark m_d on its level d at the first reference: chance and energy at the places of the first
    N = len(marks); d = np.arange(N); V = (r * Zd[:, None]) ** d; a2 = (1 - r * r) ** 3 * (d + 1) * (d + 2) / 2 * r ** (2.0 * d)
    rho = 2 * (1 - r * r) ** 3 * (np.abs((V * ((d + 1) * (d + 2) / 2)) @ marks) ** 2).sum(1)
    P = sum(r ** (2 * L) * (np.abs((V[:, :N - L] * (d[:N - L] + 1)) @ marks[L:]) ** 2).sum(1) for L in range(N)) * (1 - r * r) ** 3; return P, rho, a2
def readings(r, marks):
    P, rho, a2 = packet(r, marks); w1_ = (Zd - r) / (1 - r * Zd); Dp = np.abs(1 - r * Zd) ** 2 / (1 - r * r); return dict(P=P, rho=rho, a2=a2, one=Wd @ P, first=Wd @ (np.abs(Zd) ** 2 * P), second=Wd @ (np.abs(w1_) ** 2 * P), E=Wd @ (Dp * rho), drift=(Wd @ (w1_ * P)).real, zero=(Wd @ (Zd * P)).real)
n_ = 60; coh_ = np.ones((n_, 1)); par = np.eye(2)[np.arange(n_) % 2]; rnd = np.array([unit(cvec(3)) for _ in range(n_)]); e_ = [0, 0, 0]; low = [9, 9, 9]
for r_ in (0.3, 0.5, 0.6):
    for mk in (coh_, par, rnd):
        R_ = readings(r_, mk); C_ = mk.conj() @ mk.T; d = np.arange(n_ - 1); E_th = 2 + 2 * r_ ** 2 / (1 - r_ ** 2) * (R_['a2'][:-1] * (d + 3) * (1 - np.diag(C_, -1).real)).sum()
        dr = -(1 - r_ ** 2) * sum(r_ ** (2 * h - 1) * (R_['a2'][:n_ - h] * (1 - np.diag(C_, -h).real)).sum() for h in range(1, n_))
        sec = (1 - r_ ** 2) ** 4 * sum(r_ ** (2 * (L + m_)) / ((m_ + 1) * (m_ + 2)) * sum((a_ + 1) * (b_ + 1) * np.linalg.norm(mk[L + a_] - mk[L + b_]) ** 2 for a_ in range(m_ + 1) for b_ in range(a_ + 1, m_ + 1)) for L in range(14) for m_ in range(14 - L)) if r_ < 0.4 else None
        e_[0] = max(e_[0], abs(R_['one'] - 1), abs(R_['E'] - E_th)); e_[1] = max(e_[1], abs(R_['drift'] - dr))
        if sec is not None: e_[2] = max(e_[2], abs(R_['second'] - 0.5 - sec))
        if mk is not coh_: low = [min(low[0], R_['E'] - 2), min(low[1], -R_['drift']), min(low[2], R_['second'] - 0.5)]
check('H1 the lowest photon of a reference T, with marks on its levels at another reference T0: its energy at T is the lowest, its places select T, and its events at T are even only if no mark tells any two levels apart. Each loss of a phase raises the energy and pulls the selected reference toward T0', max(e_) < 1e-9 and min(low) > 1e-3, 'errors %.0e, %.0e, %.0e of the three sums of squares' % tuple(e_))
A_, B_ = readings(0.5, coh_), readings(0.5, par); opp = lambda P: (P.reshape(60, 160) + np.roll(P.reshape(60, 160), 80, axis=1)).ravel()
check('H2 one bit, whether the level at T0 is even or odd: every event of T0 keeps its chance, the places now select T0 itself, and at T the energy rises from 2 to 14/3 and the mean square of a coordinate from 1/2 to 0.630 (distance artanh 1/2)', np.abs(opp(A_['P']) - opp(B_['P'])).max() < 1e-12 and abs(B_['zero']) < 1e-12 and abs(A_['drift']) < 1e-12 and abs(A_['E'] - 2) < 1e-9 and abs(B_['E'] - 14 / 3) < 1e-9 and abs(A_['second'] - 0.5) < 1e-9 and abs(B_['second'] - 0.630378) < 1e-5, 'mean squares at T0 %.6f and %.6f, at T %.6f and %.6f' % (A_['first'], B_['first'], A_['second'], B_['second']))
e4 = max(abs(readings(r_, par)['E'] / 2 - 1 - 0.75 * math.sinh(2 * math.atanh(r_)) ** 2) for r_ in (0.2, 0.3, 0.5))
check('H3 with this bit on record the wave is an even mixture of the lowest waves of T and of its mirror image at T0, and the energy at T is 1 + (3/4) sinh^2(2 rho) times the lowest', e4 < 1e-9 and np.abs(opp(A_['P']) / 2 - B_['P']).max() < 1e-12)
Th = np.diag((-1.0) ** np.arange(n_)); z_ = 0.4 + 0.3j; Mz = lambda z: np.array([[chance_element(d, e, z) for e in range(12)] for d in range(12)])
check('H4 the reflection at T0 takes each lift to the opposite one and multiplies the degree d by (-1)^d: to read events of T0 is to read a quantum of which it is on record whether its level is even or odd', np.abs(Th[:12, :12] @ Mz(z_) @ Th[:12, :12] - Mz(-z_)).max() < 1e-12)

# ---------------------------------------------------------------- I. sums of null lines and a clock
def three_lines(Y):                                            # Y >= 0 with tr(JY) = 0 as a sum of null lines: a unitary change of the columns of a root makes each of them null
    e_v, U_ = np.linalg.eigh(Y); r = int((e_v > 1e-10 * e_v.max()).sum()); Wm = U_[:, -r:] * np.sqrt(e_v[-r:]); g_, V_ = np.linalg.eigh(Wm.conj().T @ J @ Wm); Fo = np.exp(2j * np.pi * np.outer(np.arange(r), np.arange(r)) / r) / math.sqrt(r); return Wm @ V_ @ Fo
bad = 0; agree = True; npos = 0; BA = []
for i in range(3):
    for j in range(3):
        E_ = np.zeros((3, 3), complex); E_[i, j] = 1; BA += [E_ + J @ E_.conj().T @ J, 1j * (E_ - J @ E_.conj().T @ J)]
BA = [b - np.trace(b) / 3 * np.eye(3) for b in BA]; G_ = np.array([[np.trace(a_ @ b_.conj().T).real for a_ in BA] for b_ in BA]); ev, Ue = np.linalg.eigh(G_); BA = [sum(Ue[j, i] * BA[j] for j in range(18)) / math.sqrt(ev[i]) for i in range(18) if ev[i] > 1e-9]
def kinetic(X): Xi = np.linalg.inv(X); return np.array([[np.trace(Xi @ a_ @ Xi @ b_).real for a_ in BA] for b_ in BA])                                                # -dd ln|det| on the eight dimensions
for t in range(400):
    X = sum(v_ * b_ for v_, b_ in zip(rng.normal(size=8), BA))
    if t % 2: Zs3 = [np.append(sphere(), 1) * cvec(1)[0] for _ in range(3)]; X = rng.choice([-1, 1]) * sum(np.outer(Z, Z.conj()) @ J for Z in Zs3)
    Y = X @ J; ye = np.linalg.eigvalsh(Y); definite = ye[0] > 0 or ye[-1] < 0; pos = np.linalg.eigvalsh(kinetic(X))[0] > 0; agree &= (definite == pos); npos += pos
    if definite: Z3 = three_lines(Y if ye[0] > 0 else -Y); bad = max(bad, np.abs(Z3 @ Z3.conj().T - (Y if ye[0] > 0 else -Y)).max(), np.abs(np.einsum('ia,ij,ja->a', Z3.conj(), J, Z3)).max()); bad = max(bad, abs(Z3.shape[1] - 3))
check('I1 the kinetic term of the cubic is positive exactly at the sums of three independent null lines, up to a sign: as every momentum with a mass is a sum of two light rays', len(BA) == 8 and agree and 150 < npos < 400 and bad < 1e-9, '%d of 400 elements, every one of them written as such a sum' % npos)
sg = []
for t in range(60):
    U_, _ = np.linalg.qr(cvec(9).reshape(3, 3)); y_ = rng.normal(size=3); Y = U_ @ np.diag(y_) @ U_.conj().T; Yi = np.linalg.inv(Y); HB = [np.outer(np.eye(3)[i], np.eye(3)[j]) for i in range(3) for j in range(3)]; HB = [b_ + b_.T for b_ in HB[:1] + HB[1:3] + HB[4:6] + HB[8:]] + [1j * (b_ - b_.T) for b_ in (HB[1], HB[2], HB[5])]
    ev_ = np.linalg.eigvalsh(np.array([[np.trace(Yi @ a_ @ Yi @ b_).real for a_ in HB] for b_ in HB])); pq = int((y_ > 0).sum()); sg.append((int((ev_ > 0).sum()), int((ev_ < 0).sum())) == (pq ** 2 + (3 - pq) ** 2, 2 * pq * (3 - pq)))
Xr = rng.normal(size=(3, 3)); Xi = np.linalg.inv(Xr); RB = [np.outer(np.eye(3)[i], np.eye(3)[j]) for i in range(3) for j in range(3)]; er_ = np.linalg.eigvalsh(np.array([[np.trace(Xi @ a_ @ Xi @ b_) for a_ in RB] for b_ in RB]))
check('I2 before the trace is taken out, the kinetic term at Y = XJ with p positive and q negative eigenvalues has p^2+q^2 positive and 2pq negative directions, and for real matrices always six and three: so it is of one sign for J alone', all(sg) and ((er_ > 0).sum(), (er_ < 0).sum()) == (6, 3))
so3 = [np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 0]], float), np.array([[0, 0, 1], [0, 0, 0], [-1, 0, 0]], float), np.array([[0, 0, 0], [0, 0, 1], [0, -1, 0]], float)]
comm = lambda gens, n: n * n - np.linalg.matrix_rank(np.vstack([np.kron(np.eye(n), g_) - np.kron(g_.T, np.eye(n)) for g_ in gens]))
su2 = [np.block([[1j * s_ / 2, np.zeros((2, 1))], [np.zeros((1, 2)), np.zeros((1, 1))]]) for s_ in sig]
check('I3 what commutes with turns that carry every null line to every other: for real matrices only multiples of one (a real turn in three dimensions has an axis), for J one turn more, the ortho tilt, which is the clock', comm(so3, 3) == 1 and comm(su2, 3) == 2)

print('%d of %d checks passed' % (ok, tot))
if ok != tot: sys.exit(1)
