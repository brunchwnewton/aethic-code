"""active_room_checks.py -- R1433, relabelled in R1434: independent checks of Paper I, Section sec:cosine (Proposition
prop:roomarea, the device of eq:complement, the fourth-power rival of Theorem thm:weight, and the room of sec:roomtest),
Proposition prop:signloop (loops of the selected reference that reverse a comparison), Proposition prop:strictflow with
Remark rem:groupflow (motions that keep the relative connection), and Proposition prop:darkvariation with Example ex:straight
(stationary action in a dark port). In R1433 these statements were Propositions prop:area, prop:prequant and Remarks rem:room
and rem:leak; R1434 merged that round into ChatGPT's interference edition, whose statements are the ones named above.
Check A6 tests the formula of the note for a marker of overlap s, which the merged Section sec:cosine does not state.

Written for the round that took up two research notes of ChatGPT (Active-Space-Room-Closure.md and
Active-Space-Aethic-Weight.md, 21 December 2026). Each statement is recomputed here by a route of its own where one exists:
transport phases from Paper I's Bargmann products in C^{2,1} as well as from the line integral of lambda, the weights of the
loops against Paper I's explicit three-probe weights and against a direct minimization of Paper I's cost, and the bounds of
ideal polygons by integrating their area. NumPy, SciPy and SymPy; about a minute.

Conventions of Paper I: <x, y> = x^dagger J y with J = diag(1, 1, -1); a reference T is a negative unit vector; in the chart
T = (zeta, 1)/sqrt(1 - |zeta|^2); lambda = Im <T, dT> = Im(conj(zeta) dzeta)/(1 - |zeta|^2); psi = loop integral of lambda;
a fixed probe returns with the transported phase exp(-2 i psi), and a transported frame of the odd part, in a complex line,
as h = diag(exp(-2 i psi), exp(-i psi)) on the directions along and across the line (Proposition prop:refloop(c)).

Run:  python3 active_room_checks.py
"""
import math
import sys
import time

import numpy as np
import sympy as sp
from scipy import integrate, optimize

T0 = time.time()
rng = np.random.default_rng(20261221)
OK = []
J3 = np.diag([1.0, 1.0, -1.0])


def report(label, cond):
    OK.append(bool(cond))
    print(('PASS ' if cond else 'FAIL ') + label)


def ip(x, y):
    return np.conj(x) @ J3 @ y


# ============================================================= A. the readout as an area (Section sec:cosine: prop:roomarea, eq:complement, thm:weight, sec:roomtest)
I2 = np.eye(2)
Jq = np.array([[0.0, -1.0], [1.0, 0.0]])


def Rot(t):
    return math.cos(t) * I2 + math.sin(t) * Jq


worst = 0.0
for n in range(1, 33):
    for _ in range(32):
        a = rng.uniform(0, 1, n)
        th = rng.uniform(-math.pi, math.pi, n)
        M = sum(a[p] * Rot(th[p]) for p in range(n))
        K = np.cos(th[None, :] - th[:, None])
        worst = max(worst, abs(np.linalg.det(M) - a @ K @ a))
        assert np.min(np.linalg.eigvalsh(K)) > -1e-12
report('A1. det(sum a_p R(theta_p)) = sum_pq a_p a_q cos(theta_q - theta_p), 1..32 routes: max error %.1e; the cosine tables are '
       'positive semidefinite' % worst, worst < 1e-12)

g = 1 / math.sqrt(2)
B = g * np.block([[I2, I2], [I2, -I2]])
al = 0.7
Mr = 1.3 * Rot(0.4)
out = B @ np.block([[I2, np.zeros((2, 2))], [np.zeros((2, 2)), Rot(al)]]) @ B @ np.vstack([Mr, np.zeros((2, 2))])
Mp, Mm = out[:2], out[2:]
report('A2. the balanced comparison B undoes itself (|B^2 - I| = %.1e); B, a turn of one channel and B give (I +- R(alpha))M/2, of '
       'radii r|cos(alpha/2)| and r|sin(alpha/2)|' % np.abs(B @ B - np.eye(4)).max(),
       np.allclose(B @ B, np.eye(4)) and np.allclose(Mp, 0.5 * (I2 + Rot(al)) @ Mr) and np.allclose(Mm, 0.5 * (I2 - Rot(al)) @ Mr)
       and abs(math.sqrt(abs(np.linalg.det(Mp))) - 1.3 * abs(math.cos(al / 2))) < 1e-12
       and abs(math.sqrt(abs(np.linalg.det(Mm))) - 1.3 * abs(math.sin(al / 2))) < 1e-12)

r1, r2 = math.sqrt(3) / 2, 0.5
w4 = lambda r: r ** 4
before = w4(r2) / (w4(r1) + w4(r2))
after = w4(r2) / (3 * w4(0.5) + w4(r2))
G4 = lambda t: t ** 2 / (t ** 2 + (1 - t) ** 2)
report('A3. a fourth power gives the untouched output %.4f before and %.4f after the other is resolved into three equal parts '
       '(area: %.2f both); G4(1/4) = %.3f against G4(1/2)^2 = %.3f' % (before, after, r2 ** 2, G4(0.25), G4(0.5) ** 2),
       abs(before - 0.1) < 1e-12 and abs(after - 0.25) < 1e-12 and abs(G4(0.25) - 0.1) < 1e-12)

# the room: t = |z+|^2 of a uniform point of S^3 is uniform (exponential ratio), and the binary partition
x, y, t, u = sp.symbols('x y t u', positive=True)
cdf = sp.integrate(sp.integrate(sp.exp(-x - y), (y, x * (1 - t) / t, sp.oo)), (x, 0, sp.oo))
report('A4. for a uniform point of S^3, P(|z+|^2 <= t) = %s' % sp.simplify(cdf), sp.simplify(cdf - t) == 0)
Z = rng.normal(size=(400000, 4))
Z /= np.linalg.norm(Z, axis=1, keepdims=True)
zp, zm = np.abs(Z[:, 0] + 1j * Z[:, 1]), np.abs(Z[:, 2] + 1j * Z[:, 3])
bad, dev = 0, 0.0
for d in np.linspace(-math.pi, math.pi, 49):
    bp, bm = 0.5 * abs(1 + np.exp(1j * d)), 0.5 * abs(1 - np.exp(1j * d))
    plus, minus = zp < bp, zm < bm
    bad += int(np.sum(plus == minus))
    dev = max(dev, abs(plus.mean() - (1 + math.cos(d)) / 2))
report('A5. demands from S^3 against the pair (I +- R(delta))/2: exactly one output compatible for all but %d of 19.6 million '
       'draws (ties); plus fraction within %.4f of (1 + cos delta)/2' % (bad, dev), bad <= 2 and dev < 0.004)

a_, b_, s_, d_, gm = sp.symbols('a b s delta gamma', real=True)
m1 = sp.Matrix([1, 0])
m2 = sp.Matrix([s_ * sp.exp(sp.I * gm), sp.sqrt(1 - s_ ** 2)])     # m2^dagger m1 = s e^{-i gamma}; conjugate convention below
row = (a_ * m1.H + b_ * sp.exp(sp.I * d_) * m2.H) / sp.sqrt(2)
# numerically at random values (SymPy does not simplify the conjugated square root): the image of the unit ball of C^2 under the
# functional w -> row w is the disk of radius |row|, attained at w = row^dagger/|row|
errA6 = 0.0
for _ in range(200):
    av, sv, dv, gv = rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(-math.pi, math.pi), rng.uniform(-math.pi, math.pi)
    bv = math.sqrt(1 - av ** 2)
    m1v = np.array([1, 0], dtype=complex)
    m2v = np.array([sv * np.exp(1j * gv), math.sqrt(1 - sv ** 2)])           # m2^dagger m1 = s e^{-i gamma}
    rowv = (av * m1v.conj() + bv * np.exp(1j * dv) * m2v.conj()) / math.sqrt(2)
    wbest = rowv.conj() / np.linalg.norm(rowv)
    errA6 = max(errA6, abs(abs(rowv @ wbest) ** 2 - 0.5 * (1 + 2 * av * bv * sv * math.cos(dv - gv))))
report('A6. with markers of overlap s (m2^dagger m1 = s e^{-i gamma}), the image radius squared is (1 + 2 a b s cos(delta - gamma))/2 '
       'for a^2 + b^2 = 1 (max error %.1e); with the overlap written s e^{+i gamma} the fringe is at delta + gamma, as in the note' % errA6,
       errA6 < 1e-12)

eps, c_ = sp.symbols('epsilon c', real=True)
F = sp.integrate(1 + eps * (6 * t ** 2 - 6 * t + 1), (t, 0, u))
contrast = sp.expand(2 * F.subs(u, (1 + sp.cos(d_)) / 2) - 1)
alt = (1 - eps / 8) * sp.cos(d_) + eps / 8 * sp.cos(3 * d_)
report('A7. a room law 1 + eps(6t^2 - 6t + 1) gives P+ - P- = (1 - eps/8) cos delta + (eps/8) cos 3 delta: %s'
       % (sp.simplify(sp.expand_trig(contrast - alt)) == 0), sp.simplify(sp.expand_trig(contrast - alt)) == 0)

bs = sp.symbols('b1:5', positive=True)
tt = sp.symbols('tt', positive=True)
pj = [sp.simplify(sp.integrate(bj ** 2 * sp.exp(-tt * sum(bi ** 2 for bi in bs)), (tt, 0, sp.oo))) for bj in bs]
report('A8. the least-cost rule over n outputs gives shares b_j^2 / sum b_i^2: %s' % (sp.simplify(sum(pj) - 1) == 0),
       all(sp.simplify(p - bj ** 2 / sum(bi ** 2 for bi in bs)) == 0 for p, bj in zip(pj, bs)))

signs = [(s1 * s2 + s2 * s3 + s3 * s1) for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)]
report('A9. three classical signs: the sum of their pair products is at least %d, so pair contrasts of -1/2 (sum -3/2) have no '
       'such model' % min(signs), min(signs) == -1)

# ============================================================= B. loops of the selected reference (Proposition prop:signloop)


def T_of(v):
    v = np.atleast_1d(v)
    return np.stack([v, np.zeros_like(v), np.ones_like(v)], axis=1) / np.sqrt(1 - np.abs(v) ** 2)[:, None]


def psi_bargmann(vs):
    """psi from Paper I's formula, extended to a closed polygon of references: -arg((-1)^n prod <T_k, T_k+1>)."""
    T = T_of(vs)
    prods = np.einsum('ki,ij,kj->k', np.conj(T), J3, np.roll(T, -1, axis=0))
    return -np.sum(np.angle(-prods))


def psi_line(vs):
    """psi as the integral of lambda = Im(conj(v) dv)/(1 - |v|^2), by the midpoint rule on the polygon."""
    v0, v1 = vs, np.roll(vs, -1)
    vm, dv = 0.5 * (v0 + v1), v1 - v0
    return float(np.sum(np.imag(np.conj(vm) * dv) / (1 - np.abs(vm) ** 2)))


for rho, want in ((1 / math.sqrt(17), math.pi / 8), (1 / math.sqrt(5), math.pi / 2)):
    vs = rho * np.exp(2j * math.pi * np.arange(20000) / 20000)
    pb, pl = psi_bargmann(vs), psi_line(vs)
    report('B1. circle of radius %.6f: psi = %.9f (Bargmann products), %.9f (integral of lambda), 2 pi rho^2/(1 - rho^2) = %.9f; '
           'one-probe phase exp(-2 i psi) = %s' % (rho, pb, pl, 2 * math.pi * rho ** 2 / (1 - rho ** 2),
                                                    np.round(np.exp(-2j * pb), 6)),
           abs(pb - want) < 1e-6 and abs(pl - want) < 1e-6)


def lifts(a, v):
    return (a[None, :] - v[:, None]) / (1 - np.conj(v)[:, None] * a[None, :])


def mv_weights(u):
    """the mean value coordinates of the origin in the polygon of the unit lifts u (cyclic order)."""
    gaps = np.angle(np.roll(u, -1, axis=1) * np.conj(u)) % (2 * math.pi)
    tg = np.tan(gaps / 2)
    w = tg + np.roll(tg, 1, axis=1)
    return w / w.sum(axis=1, keepdims=True), gaps


# Paper I's three-probe weights at rho = 1/sqrt 17 against the mean value coordinates
rho = 1 / math.sqrt(17)
a3 = np.exp(2j * math.pi * np.arange(3) / 3)
vs = rho * np.exp(1j * np.linspace(0, 2 * math.pi, 721)[:-1])
w_mv, _ = mv_weights(lifts(a3, vs))
xk = np.real(np.conj(a3)[None, :] * vs[:, None])
U = 1 + rho ** 2
w_I = (U - 2 * xk) * (U + 4 * xk) / (3 * (1 - rho ** 2) ** 2)
report('B2. three probes at rho = 1/sqrt 17: the mean value coordinates equal Paper I\'s weights (U-2x)(U+4x)/(3(1-rho^2)^2) to %.1e'
       % np.abs(w_mv - w_I).max(), np.abs(w_mv - w_I).max() < 1e-12)


def cost(zeta, probes, w):
    z = np.stack([probes, np.zeros_like(probes)], axis=1)
    return -math.log(1 - np.sum(np.abs(zeta) ** 2)) + np.sum(w * np.log(np.abs(1 - np.conj(zeta) @ z.T) ** 2))


def check_loop(name, probes, path, want_psi):
    u = lifts(probes, path)
    w, gaps = mv_weights(u)
    resid = np.abs((w * u).sum(axis=1)).max()
    worst_gap = math.degrees(gaps.max())
    # the reference is the minimizer of the cost of Theorem thm:barycenter: minimize over the whole ball of C^2 at sampled points
    err = 0.0
    for k in np.linspace(0, len(path) - 1, 9).astype(int):
        f = lambda p: cost(np.array([p[0] + 1j * p[1], p[2] + 1j * p[3]]), probes, w[k]) \
            if np.sum(np.square(p)) < 0.999 else 1e9
        best = optimize.minimize(f, np.zeros(4), method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-14, maxiter=40000))
        err = max(err, abs(best.x[0] + 1j * best.x[1] - path[k]) + abs(best.x[2] + 1j * best.x[3]))
    pb, pl = psi_bargmann(path), psi_line(path)
    report('B3. %s: %d probes, weights %.4f .. %.4f, max |sum w u| %.1e, widest gap %.3f deg (< 180), selected reference found by '
           'minimizing the cost within %.1e; psi = %.9f (products), %.9f (integral); one-probe phase %s'
           % (name, len(probes), w.min(), w.max(), resid, worst_gap, err, pb, pl, np.round(np.exp(-2j * pb), 6)),
           w.min() > 0 and w.max() < 0.5 and resid < 1e-12 and worst_gap < 180 and err < 1e-5
           and abs(pb - want_psi) < 1e-6 and abs(pl - want_psi) < 1e-6)
    return pb


a5 = np.exp(2j * math.pi * np.arange(5) / 5)
circle5 = (1 / math.sqrt(5)) * np.exp(2j * math.pi * np.arange(40000) / 40000)
check_loop('circle of radius 1/sqrt 5', a5, circle5, math.pi / 2)


def geodesic(v, w, steps):
    """the geodesic of the disk from v to w (excluding w): through the automorphism that sends v to 0."""
    phi_w = (w - v) / (1 - np.conj(v) * w)
    s = np.arange(steps) / steps
    z = s * phi_w
    return (z + v) / (1 + np.conj(v) * z)


a4 = np.exp(2j * math.pi * np.arange(4) / 4)
rho_sq = math.sqrt(math.tan(math.pi / 8))
sq = rho_sq * a4
square = np.concatenate([geodesic(sq[k], sq[(k + 1) % 4], 10000) for k in range(4)])
check_loop('geodesic square, rho^2 = tan(pi/8)', a4, square, math.pi / 2)
edge = [-np.angle(1 - np.conj(sq[k]) * sq[(k + 1) % 4]) for k in range(4)]
report('B4. the edge formula: the integral of lambda along a geodesic from v to w is -arg(1 - conj(v) w); the square gives 4 arctan(rho^2) '
       '= %.9f = pi/2' % sum(edge), abs(sum(edge) - math.pi / 2) < 1e-12)
rho_p = math.sqrt((math.sqrt(5) - 1) / 2)
pv = rho_p * a5
pent = np.concatenate([geodesic(pv[k], pv[(k + 1) % 5], 16000) for k in range(5)])
psi_pent = check_loop('geodesic pentagon, rho^2 = (sqrt 5 - 1)/2', a5, pent, math.pi)

# widest gap over a centred circle: regular four and five probes, and four probes of random spacing
for n, want in ((4, 189.277501), (5, 161.544710)):
    an = np.exp(2j * math.pi * np.arange(n) / n)
    _, gaps = mv_weights(lifts(an, (1 / math.sqrt(5)) * np.exp(1j * np.linspace(0, 2 * math.pi, 200001))))
    formula = math.degrees(4 * math.atan((1 + 1 / math.sqrt(5)) / (1 - 1 / math.sqrt(5)) * math.tan(math.pi / (2 * n))))
    report('B5. %d regular probes, circle of radius 1/sqrt 5: widest gap over the loop %.6f deg (formula %.6f)'
           % (n, math.degrees(gaps.max()), formula), abs(math.degrees(gaps.max()) - formula) < 1e-4 and abs(formula - want) < 1e-5)
worst4 = 360.0
for _ in range(300):
    an = np.exp(1j * np.sort(rng.uniform(0, 2 * math.pi, 4)))
    _, gaps = mv_weights(lifts(an, (1 / math.sqrt(5)) * np.exp(1j * np.linspace(0, 2 * math.pi, 4001))))
    worst4 = min(worst4, math.degrees(gaps.max()))
report('B6. 300 random placements of four probes: the widest gap over the circle of radius 1/sqrt 5 is never below %.3f deg (> 180)'
       % worst4, worst4 > 180)

# ideal polygons: twice the Kahler area in curvature -4, i.e. half the area in curvature -1
for n in (3, 4, 5):
    c = math.cos(math.pi / n)

    def integrand(ph):
        rel = (ph % (2 * math.pi / n)) - math.pi / n
        rmax = c / math.cos(rel)
        return 1 / math.sqrt(1 - rmax ** 2) - 1          # Klein model, curvature -1: dA = r dr dphi / (1 - r^2)^(3/2)
    area = sum(integrate.quad(integrand, k * 2 * math.pi / n, (k + 1) * 2 * math.pi / n, limit=400)[0] for k in range(n))
    report('B7. ideal %d-gon: area %.6f = (n-2) pi in curvature -1, so a loop inside it has |psi| < %.6f = (n-2) pi/2'
           % (n, area, area / 2), abs(area - (n - 2) * math.pi) < 1e-6)

# frames: the directions along and across the disk, transported within the odd part, relative to the reference


def frame_relative(path):
    v = path
    D = np.sqrt(1 - np.abs(v) ** 2)
    T = T_of(v)
    e_par = np.stack([np.ones_like(v), np.zeros_like(v), np.conj(v)], axis=1) / D[:, None]
    e_perp = np.tile(np.array([0, 1, 0], dtype=complex), (len(v), 1))
    assert np.abs(np.einsum('ki,ij,kj->k', np.conj(T), J3, e_par)).max() < 1e-12
    ph = lambda X, sgn: -np.sum(np.angle(sgn * np.einsum('ki,ij,kj->k', np.conj(X), J3, np.roll(X, -1, axis=0))))
    tT = ph(T, -1)
    return ph(e_par, 1) - tT, ph(e_perp, 1) - tT


for name, path, trips in (('circle of radius 1/sqrt 5, two trips', circle5, 2), ('pentagon, one trip', pent, 1)):
    fp, fq = frame_relative(path)
    fp, fq = trips * fp, trips * fq
    psi_tot = trips * psi_bargmann(path)
    h = np.diag([np.exp(1j * fp), np.exp(1j * fq)])        # transport returns exp(i * phase)
    H = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
    out = H @ h @ (np.array([1, 1]) / math.sqrt(2))
    report('B8. %s: the frame returns as diag(exp(%.6f i), exp(%.6f i)) = diag(exp(-2 i psi), exp(-i psi)) with psi = %.6f, as in '
           'Proposition prop:refloop(c); read in the sum and difference basis of a fixed analyzer the output weights are %s (exchanged)'
           % (name, fp, fq, psi_tot, np.round(np.abs(out) ** 2, 9)),
           abs(fp + 2 * psi_tot) < 1e-6 and abs(fq + psi_tot) < 1e-6 and abs(abs(out[1]) ** 2 - 1) < 1e-9)

# ============================================================= C. motions that keep the comparison (Proposition prop:strictflow, Remark rem:groupflow)
# and, in C4, stationary action in a dark port (Proposition prop:darkvariation, Example ex:straight)
hb, Om, tau = sp.symbols('hbar Omega tau', positive=True)
z1, z2 = sp.symbols('z1 z2')
K = sp.diag(-sp.I * Om / 2, sp.I * Om / 2, 0)
Jm = sp.diag(1, 1, -1)
zz = sp.Matrix([z1, z2, 0])
T3 = sp.Matrix([0, 0, 1])
HK = -hb * sp.im(sp.expand((zz.H * Jm * K * zz)[0] + (T3.H * Jm * K * T3)[0]))
HK = sp.simplify(HK.subs({z1: sp.Symbol('x1', real=True) + sp.I * sp.Symbol('y1', real=True),
                          z2: sp.Symbol('x2', real=True) + sp.I * sp.Symbol('y2', real=True)}))
x1, y1, x2, y2 = sp.symbols('x1 y1 x2 y2', real=True)
report('C1. K = diag(-i Omega/2, i Omega/2, 0) is in su(2,1) (K^dagger J + J K = 0) and H_K = %s = hbar Omega n3/2; the flow returns '
       'the lift multiplied by -1 after time 2 pi/Omega' % sp.factor(HK),
       sp.simplify(K.H * Jm + Jm * K) == sp.zeros(3) and sp.simplify(HK - hb * Om * (x1 ** 2 + y1 ** 2 - x2 ** 2 - y2 ** 2) / 2) == 0
       and sp.simplify(sp.exp(-sp.I * Om / 2 * 2 * sp.pi / Om) + 1) == 0)


def rand_su21():
    X = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    K = X - J3 @ X.conj().T @ J3                                      # K^dagger J + J K = 0
    return K - np.trace(K) / 3 * np.eye(3)


def rand_pair():
    zeta = rng.normal(size=2) + 1j * rng.normal(size=2)
    zeta *= 0.6 / np.linalg.norm(zeta)
    T = np.append(zeta, 1) / math.sqrt(1 - np.linalg.norm(zeta) ** 2)
    v = rng.normal(size=3) + 1j * rng.normal(size=3)
    v = v + ip(T, v) * T                                              # remove the component along T (<T,T> = -1)
    return T, v / math.sqrt(ip(v, v).real)


f_of = lambda L, T, z: np.imag(ip(z, L @ z) + ip(T, L @ T))
from scipy.linalg import expm
worst = 0.0
for _ in range(20):
    K1, L1 = rand_su21(), rand_su21()
    T, z = rand_pair()
    hstep = 1e-6
    g = expm(hstep * K1)
    gm = expm(-hstep * K1)
    XK_fL = (f_of(L1, g @ T, g @ z) - f_of(L1, gm @ T, gm @ z)) / (2 * hstep)
    worst = max(worst, abs(XK_fL + f_of(K1 @ L1 - L1 @ K1, T, z)))   # equivariance: X_K(f_L) = -f_[K,L], [K,L] = KL - LK
report('C2. for random K, L in su(2,1) at random pairs, X_K(f_L) = -f_[K,L] with f_L = Im(<z,Lz> + <T,LT>) (max error %.1e): the '
       'functions H_K = -hbar f_K satisfy i_X omega = dH for the flows of the group' % worst, worst < 1e-6)
th_, ph_ = sp.symbols('vartheta varphi', real=True)
A_s = sp.sin(th_ / 2) ** 2
flux = sp.integrate(sp.integrate(sp.diff(A_s, th_), (th_, 0, sp.pi)), (ph_, 0, 2 * sp.pi))
report('C3. on the sphere of rays at one reference, A = sin^2(theta/2) dphi and the integral of dA is %s: omega = hbar dA has '
       'period 2 pi hbar and is not exact' % flux, sp.simplify(flux - 2 * sp.pi) == 0)

ts, h_, e_, m_ = sp.symbols('t h e m', real=True)
f = ts ** 2 * (1 - ts) ** 2
I_f = sp.integrate(sp.diff(f, ts) ** 2, (ts, 0, 1))
S = lambda hh: sp.integrate(m_ / 2 * (1 + hh * sp.diff(f, ts)) ** 2, (ts, 0, 1))     # straight path of unit speed plus hh f
dS = sp.simplify(S(h_ + e_) - S(h_))
leak = lambda hv, ev: sp.sin(dS.subs({h_: hv, e_: ev, m_: 1}) / 2) ** 2
r0 = sp.limit(leak(0, e_) / leak(0, e_ / 2), e_, 0)
r1 = sp.limit(leak(1, e_) / leak(1, e_ / 2), e_, 0)
report('C4. free particle, offset t^2(1-t)^2: integral of f\'^2 = %s; S[x_h+e] - S[x_h] = %s; the dark port leaks %s times less '
       'when e is halved about the straight path and %s times less about a bent one' % (I_f, sp.factor(dS), r0, r1),
       I_f == sp.Rational(2, 105) and sp.simplify(dS - m_ / 105 * (2 * h_ * e_ + e_ ** 2)) == 0 and r0 == 16 and r1 == 4)

print('\n%d of %d checks passed, %.0f s' % (sum(OK), len(OK), time.time() - T0))
sys.exit(0 if all(OK) else 1)
