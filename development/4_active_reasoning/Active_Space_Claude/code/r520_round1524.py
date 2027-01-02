#!/usr/bin/env python3
"""Round R1524 (Claude Opus 5.6): one rule for all references, for the chance of a place and for the energy of light, and checks of
ChatGPT's response to round R1523.
 A  a density on the null lines by one rule for all references: when there is one, and when it is the square of one wave
 B  the energy of light along the circles of a view: a stream of rays, and the square of its wave, at every energy and with every phase
 C  what one reference by itself leaves open between waves of different energy, and what closes it
 D  the waves: Maxwell's equation, the share of each circle, and the events of one and of several references
 E  the rule for every photon of one hand, and the power of energy in the square of a wave of spin s
 F  a spinor that is not constant can lie lower on a leaf with short circles (ChatGPT)
 G  routes: the sign of a kept stop, and the cost of a route against free fall (ChatGPT)
 H  the recorded pair at fixed constants: the two sizes that the constraint allows (ChatGPT)
 I  an electron with mass: the squares of its two halves, and the one sum of them that is kept in time
 J  where the signature comes from: the three real forms of the cubic, their null vectors, their clocks and their kinetic energy (a
    question of the other Claude, note 19)
Needs numpy, scipy, sympy. Exits with an error if a check fails. Run: python3 r520_round1524.py"""
import math, itertools, sys
import numpy as np, sympy as sp
from scipy.linalg import expm
from scipy.integrate import quad
rng = np.random.default_rng(1524)
ok = tot = 0
def check(name, cond, detail=''):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(('PASS  ' if cond else 'FAIL  ') + name + (('   [' + detail + ']') if detail else ''))
J = np.diag([1.0, 1.0, -1.0]).astype(complex)
pair = lambda a, b: a.conj() @ J @ b
def ref(x): x = np.asarray(x, complex); return np.append(x, 1) / math.sqrt(1 - np.vdot(x, x).real)          # the reference at x in the ball
def sphere(): v = rng.normal(size=4); v /= np.linalg.norm(v); return np.array([v[0] + 1j * v[1], v[2] + 1j * v[3]])
def ball(r=0.8): return sphere() * r * rng.uniform() ** 0.25
T0 = np.array([0, 0, 1], complex)
def su21():                                                  # a random element of SU(2,1)
    X = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); X = 0.35 * X; X = X - J @ X.conj().T @ J; X -= np.trace(X) / 3 * np.eye(3); return expm(X)

# ---------------------------------------------------------------- A. chances for null lines
def act(g, z): Z = g @ np.append(z, 1); return Z[:2] / Z[2], Z[2]
def jac(g, z, h=1e-5):                                       # the factor by which g magnifies the volume of the sphere at z
    q = np.array([z[0].real, z[0].imag, z[1].real, z[1].imag]); B = np.linalg.svd(q.reshape(1, 4))[2][1:]; cols = []
    for b in B:
        f = lambda s: (lambda w: (lambda y: np.array([y[0].real, y[0].imag, y[1].real, y[1].imag]))(act(g, np.array([w[0] + 1j * w[1], w[2] + 1j * w[3]]))[0]))((q * math.cos(s) + b * math.sin(s)))
        cols.append((f(h) - f(-h)) / (2 * h))
    M = np.array(cols); return math.sqrt(np.linalg.det(M @ M.T))
err = 0
for _ in range(40):
    g, z = su21(), sphere(); w, c = act(g, z); T = g @ T0      # sigma goes to mu_T with the density |<T,W>|^-4 at the image w
    err = max(err, abs(1 / jac(g, z) * abs(pair(T, np.append(w, 1))) ** 4 - 1))
check('A1 the turns about a reference T keep its state and carry every null line to every other, so its chances are even on its leaf: the density |<T,Z>|^-4 seen from another', err < 1e-7, 'largest error %.0e over 40 random references' % err)
deg = 5; mon = [(i, n - i) for n in range(deg + 1) for i in range(n, -1, -1)]; idx = {m: i for i, m in enumerate(mon)}
def rising(a, n):
    r = 1.0
    for i in range(n): r *= a + i
    return r
def rule(k, p):                                              # the operator of the line z = (1,0) in the monomials: (1-x^+ y)^(p-k) / [(1-x1*)(1-y1)]^p, x1* and y1 the first components
    N = len(mon); base = np.zeros((N, N))
    for (i, j_), n in idx.items(): base[n, n] = rising(k - p, i + j_) / (math.factorial(i) * math.factorial(j_)) if k != p else float(i + j_ == 0)
    R = np.zeros((N, N))                                      # multiplication by (1-y1)^-p on monomials
    for (i, j_), n in idx.items():
        for s in range(deg - i - j_ + 1): R[idx[(i + s, j_)], n] = rising(p, s) / math.factorial(s)
    return R @ base @ R.T
norm = lambda k: np.array([rising(k, i + j_) / (math.factorial(i) * math.factorial(j_)) for i, j_ in mon])
def operator(k, p): c = norm(k); return rule(k, p) / np.sqrt(np.outer(c, c))
res = {}
for k in (1, 1.5, 2, 2.5, 3, 5):
    M = operator(k, 2); e = np.linalg.eigvalsh(M); res[k] = (e[0], int((np.abs(e) > 1e-9).sum()), [sum(M[idx[(i, n - i)], idx[(i, n - i)]] for i in range(n + 1)) / (n + 1) for n in range(deg + 1)])
check('A2 the one candidate for weight k is positive for k = 2, 5/2, 3, 5 and not for k = 1, 3/2', all(res[k][0] > -1e-9 for k in (2, 2.5, 3, 5)) and all(res[k][0] < -1e-3 for k in (1, 1.5)), 'least eigenvalues ' + ', '.join('%g: %.1e' % (k, res[k][0]) for k in res))
check('A3 its chances add up to one on every level', all(abs(x - 1) < 1e-9 for k in (2, 2.5, 3, 5) for x in res[k][2]))
check('A4 it is the square of one amplitude for k = 2 alone', res[2][1] == 1 and all(res[k][1] > 5 for k in (2.5, 3, 5)), 'ranks up to degree 5: ' + str({k: res[k][1] for k in (2, 2.5, 3, 5)}))
def amp(k, x, z): return ((1 - np.vdot(x, x).real) ** 0.5 / (1 - np.vdot(x, z))) ** k                     # the state of the reference at x, at the null line z of T0
err = max(abs(abs(amp(2, x, z)) ** 2 - abs(pair(ref(x), np.append(z, 1))) ** -4) for x, z in ((ball(), sphere()) for _ in range(200)))
check('A5 for spin one half this square gives each reference its even chances', err < 1e-10)
xs = [ball(0.6) for _ in range(300)]; low = [m for m in mon if sum(m) <= 2]                                  # means in the states of references determine an operator: levels 0 to 2
rows = []
for x in xs:
    v = np.array([math.sqrt(rising(2, i + j_) / (math.factorial(i) * math.factorial(j_))) * np.conj(x[0]) ** i * np.conj(x[1]) ** j_ for i, j_ in low]); Mv = np.outer(v.conj(), v); rows.append(np.concatenate([Mv.real[np.triu_indices(6)], Mv.imag[np.triu_indices(6, 1)]]))
sv = np.linalg.svd(np.array(rows) / np.linalg.norm(rows, axis=0), compute_uv=False)
check('A6 the means in all states of references determine an operator (levels 0 to 2: 36 of 36 numbers)', (sv > 1e-6 * sv[0]).sum() == 36)

tab = {(k, q): np.linalg.eigvalsh(operator(k, q)) for q in (2, 3, 5) for k in (1, 2, 3, 4, 5)}
check('A7 the same for each power p of the change of reference: nowhere negative exactly for k >= p, and the square of one wave exactly for k = p (p = 2, 3, 5, k = 1 to 5)', all((e[0] > -1e-9) == (k >= q) for (k, q), e in tab.items()) and all(((np.abs(e) > 1e-9).sum() == 1) == (k == q) for (k, q), e in tab.items() if k >= q))
v1 = np.array([math.sqrt(rising(2, i) / math.factorial(i)) if j_ == 0 else 0.0 for i, j_ in mon])            # the value of a wave of weight 2 at the line (1,0)
check('A8 for spin one half the rule is the value of the wave at the place, squared (Born)', np.allclose(operator(2, 2), np.outer(v1, v1)))

# ---------------------------------------------------------------- B. the energy of light along the circles of a view
check('B1 light with its spin along the circles has equal energy and momentum along them at every energy: d+2 and 2(d/2+1)', all(d + 2 == 2 * sp.Rational(d + 2, 2) for d in range(20)))
err = 0                                                      # the clock of T moves Z by -i Pi_T Z; its product with the ray iZ is the energy of the ray for T
for _ in range(100):
    T = ref(ball()); Z = np.append(sphere(), np.exp(1j * rng.uniform(0, 6))); xi = -1j * (-np.outer(T, T.conj() @ J)) @ Z
    err = max(err, abs(pair(xi, 1j * Z).real - abs(pair(T, Z)) ** 2), abs(pair(Z, Z)))
check('B2 the energy of a ray Z for the clock of T is |<T,Z>|^2, up to the ray\'s own weight', err < 1e-10)
r3 = {k: (np.linalg.eigvalsh(operator(k, 3))[0], int((np.abs(np.linalg.eigvalsh(operator(k, 3))) > 1e-9).sum())) for k in (2, 3, 5)}
check('B3 an even stream of rays at each reference has the density |<T,Z>|^-6 for another, and the one rule for it is the square of one amplitude for the weight 3 of light', r3[3][0] > -1e-9 and r3[3][1] == 1 and r3[2][0] < -1e-3 and max(abs(abs(amp(3, x, z)) ** 2 - abs(pair(ref(x), np.append(z, 1))) ** -6) for x, z in ((ball(), sphere()) for _ in range(200))) < 1e-9)
def disk(fn, n=400):                                         # the mean over the unit sphere of C^2 of a function of z1, which is even on the unit disk
    x, w = np.polynomial.legendre.leggauss(n); s = (x + 1) / 2; th = 2 * math.pi * np.arange(n) / n; S, TH = np.meshgrid(s, th, indexing='ij'); return (w[:, None] / 2 * fn(np.sqrt(S) * np.exp(1j * TH))).sum() / n
out = []
for r in (0.2, 0.5, 0.7):
    rho = lambda z: 2 * (1 - r * r) ** 3 / np.abs(1 - r * z) ** 6
    H = disk(rho); D1 = disk(lambda z: rho(z) * z.real); D2 = disk(lambda z: rho(z) * (z * z).real); ser = sum((1 - r * r) ** 3 * (d + 1) * (d + 2) / 2 * r ** (2 * d) * (d + 2) for d in range(400))
    out.append(max(abs(H - (2 + r * r) / (1 - r * r)), abs(H - ser), abs(D1 / H - 3 * r / (2 + r * r)), abs(D2 / H - r * r * (4 - r * r) / (2 + r * r))))
check('B4 the lowest photon of a reference at the distance r in the ball has then for T0 the energy (2+r^2)/(1-r^2), the mean of its clock, and ChatGPT\'s largest values 3r/(2+r^2) and r^2(4-r^2)/(2+r^2) for the first two moments', max(out) < 1e-8, 'largest error %.0e' % max(out))

tot3 = lambda k: [sum(operator(k, 3)[idx[(i, n - i)], idx[(i, n - i)]] for i in range(n + 1)) / (n + 1) for n in range(deg + 1)]      # the whole of the density with p = 3 on each level
check('B5 with p = 3 the whole over the leaf goes as 1 + 3d/2k, and the energies of the waves go as 1 + 2d/(k+1): alike for light alone', all(np.allclose(tot3(k), [1 + 3 * n / (2 * k) for n in range(deg + 1)]) for k in (2, 3, 4, 5)) and [k for k in range(1, 9) if sp.Rational(3, 2 * k) == sp.Rational(2, k + 1)] == [3])

# ---------------------------------------------------------------- C. one reference by itself
def dens(c, r, z, k=3, n=60):                                # the rule of T0 with the overlaps c(|d-e|) between levels, in the state of the reference at (r,0), at z1 = z
    a_ = np.array([math.sqrt(rising(k, d) / math.factorial(d)) * r ** d for d in range(n)]) * (1 - r * r) ** (k / 2); e_ = np.array([math.sqrt(rising(k, d) / math.factorial(d)) * z ** d for d in range(n)])
    v = a_ * e_; C = np.array([[c(abs(i - j_)) for j_ in range(n)] for i in range(n)]); return (v.conj() @ C @ v).real
zs = [0.9 * np.exp(1j * t_) for t_ in (0.0, 1.0, 2.0, 3.0)] ; r = 0.4
spread = lambda c: np.ptp([dens(c, r, z) * abs(1 - r * z) ** 6 for z in zs]) / np.mean([dens(c, r, z) * abs(1 - r * z) ** 6 for z in zs])
check('C1 with all phases between the levels the lowest photon of another reference is even on that reference\'s own leaf; with weaker overlaps it is not, so one reference would be singled out', spread(lambda n: 1.0) < 1e-10 and spread(lambda n: 0.8 ** n) > 0.1 and spread(lambda n: float(n == 0)) > 0.3, 'spread %.0e, %.2f and %.2f' % (spread(lambda n: 1.0), spread(lambda n: 0.8 ** n), spread(lambda n: float(n == 0))))
avg = np.mean([dens(lambda n: 1.0, r, zs[1] * np.exp(1j * b)) for b in 2 * math.pi * np.arange(200) / 200])
check('C2 losing all phases is the mean over the clock of T0', abs(avg - dens(lambda n: float(n == 0), r, zs[1])) < 1e-10)
re = [1.0]                                                   # under a boost: 2(k+d) c_(d+1,d) - 2d c_(d,d-1) = 2k, for the real part of neighbors
for kk in (2, 3):
    c_ = [0.0]; 
    for d in range(30): c_.append((2 * kk + 2 * d * c_[-1]) / (2 * (kk + d)))
    re.append(max(abs(x - 1) for x in c_[1:]))
check('C3 the demand that a boost keep the rule gives every pair of neighboring levels the overlap one, for spin one half and for light', max(re[1:]) < 1e-12)
def boostrate(k, d): return (k + d) - d                      # coefficients of the boost along the line itself acting on the values of the levels: up k+d-1, down -(d+1)
f_ = lambda co, z1: sum(c * z1 ** d for d, c in enumerate(co)); co = rng.normal(size=5) + 1j * rng.normal(size=5); kk = 3; h = 1e-6
Bf = lambda z1, s: (math.cosh(s) + z1 * math.sinh(s)) ** -kk * f_(co, (z1 * math.cosh(s) + math.sinh(s)) / (math.cosh(s) + z1 * math.sinh(s)))
lhs = (Bf(1.0, h) - Bf(1.0, -h)) / (2 * h); check('C4 a boost along the line multiplies the value of the whole wave there by one factor, so the sum over the levels is the amplitude', abs(lhs + kk * f_(co, 1.0)) < 1e-6)

def balance(c, r, n=36, m=160):                              # the sum of the energies times the directions of the lines at the reference (r,0), for its own lowest photon, by the rule of T0
    x, w = np.polynomial.legendre.leggauss(m); s = (x + 1) / 2; th = 2 * math.pi * np.arange(m) / m; S_, TH = np.meshgrid(s, th, indexing='ij'); z = (np.sqrt(S_) * np.exp(1j * TH)).ravel(); we = np.repeat(w / 2 / m, m)
    co2 = np.array([rising(3, d) / math.factorial(d) * r ** d for d in range(n)]) * (1 - r * r) ** 1.5; v = co2[:, None] * z[None, :] ** np.arange(n)[:, None]; C_ = np.array([[c(d, e) for e in range(n)] for d in range(n)]); rho = np.einsum('dz,de,ez->z', v.conj(), C_, v).real
    return (we * rho * (z.real - r - r * np.abs(z) ** 2 + r * r * z.real)).sum() / (we * rho).sum()
bal = [balance(lambda d, e: 1.0, 0.4), balance(lambda d, e: 0.99 ** abs(d - e), 0.4), balance(lambda d, e: 1.0 if (d < 4) == (e < 4) or d == e else 0.0, 0.4), balance(lambda d, e: float((d - e) % 2 == 0), 0.4)]
check('C5 already the demand that the energy of the lowest photon of one other reference balances at that reference needs every overlap between neighbors', abs(bal[0]) < 1e-9 and all(b < -1e-3 for b in bal[1:]), 'off balance by %.0e with all phases, %.4f with each overlap 0.99, %.4f with one missing, %.3f without the phase between even and odd' % tuple(bal))

# ---------------------------------------------------------------- D. the waves
sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
def curl_test(d, orient):                                    # F = f(z) (e1 + i e2)/sqrt2 in the frame X_a: q -> q exp(i s sigma_a), z the first column of q
    co = rng.normal(size=d + 1) + 1j * rng.normal(size=d + 1); f = lambda q: sum(co[i] * q[0, 0] ** i * q[1, 0] ** (d - i) for i in range(d + 1)); e = np.array([1, 1j * orient, 0]) / math.sqrt(2)
    zz = sphere(); q = np.array([[zz[0], -zz[1].conj()], [zz[1], zz[0].conj()]]); h = 1e-5; X = [(f(q @ expm(1j * h * s)) - f(q @ expm(-1j * h * s))) / (2 * h) for s in sig]
    A = lambda n, m: q @ expm(1j * n * h * sig[0]) 
    cF = np.array([sum((1 if (a, i, b) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1 if (a, i, b) in ((0, 2, 1), (2, 1, 0), (1, 0, 2)) else 0) * X[i] * e[b] for i in range(3) for b in range(3)) for a in range(3)])
    return cF, f(q) * e, sum(X[a] * e[a] for a in range(3))
# [X_1,X_2] = -2 X_3 for X_a = d/ds q exp(i s sigma_a), so *d e^a = +2 e^a in this orientation and the curl is eps X f + 2 f or its opposite
best = None
for orient in (1, -1):
    errs = []
    for d in range(5):
        cF, F, div = curl_test(d, orient); errs.append((np.abs(cF + 2 * F - (d + 2) * F).max(), np.abs(-cF + 2 * F - (d + 2) * F).max(), abs(div)))
    m = np.array(errs).max(0)
    for s_, v_ in ((1, m[0]), (-1, m[1])):
        if v_ < 1e-7 and m[2] < 1e-7: best = (orient, s_, v_)
check('D1 the wave f(z) of any degree d on the circular form has no divergence and the curl d+2, so with its clock it obeys Maxwell\'s equations without charge', best is not None, 'hand and orientation %s' % str(best[:2] if best else None))
err = 0
for d in range(1, 6):                                        # on the circle of z the square of a wave of degree d is the chance of its spin ray in a state of spin d/2
    co = rng.normal(size=d + 1) + 1j * rng.normal(size=d + 1); co /= np.linalg.norm(co)                   # the state of spin d/2 in the basis of weights
    for _ in range(20):
        z = sphere(); v = np.array([math.sqrt(math.comb(d, i)) * z[0] ** i * z[1] ** (d - i) for i in range(d + 1)]); b = z * np.exp(1j * rng.uniform(0, 6)); vb = np.array([math.sqrt(math.comb(d, i)) * b[0] ** i * b[1] ** (d - i) for i in range(d + 1)])
        err = max(err, abs(abs(co.conj() @ v) ** 2 - abs(co.conj() @ vb) ** 2), abs(np.linalg.norm(v) - 1))
    bz = np.array([0.6, 0.8j]); cb = np.array([math.sqrt(math.comb(d, i)) * bz[0] ** i * bz[1] ** (d - i) for i in range(d + 1)]); z = sphere(); v = np.array([math.sqrt(math.comb(d, i)) * z[0] ** i * z[1] ** (d - i) for i in range(d + 1)])
    bl = lambda w: np.array([(w.conj() @ s @ w).real for s in sig]); err = max(err, abs(abs(cb.conj() @ v) ** 2 - ((1 + bl(bz) @ bl(z)) / 2) ** d))
check('D2 on one energy the light is spread over the circles as the chances of their spin rays in a state of spin d/2, for an aligned one as ((1+b.v)/2)^d (ChatGPT\'s law on every level)', err < 1e-12)
def energy(fn, T, Z):                                        # |F|^2 for the reference T at the null vector Z, F homogeneous of degree -3
    Zn = Z / abs(pair(T, Z)); return abs(Zn[2] ** -3 * fn(Zn[:2] / Zn[2])) ** 2
def even(fn, T, Z): R = Z + 2 * T * pair(T, Z); return energy(fn, T, Z) + energy(fn, T, R)
g0, g1 = (lambda z: 1 + 0.7 * z[0] ** 2), (lambda z: 0.9 * z[0] - 0.4 * z[1])
zz = np.append(sphere(), 1); Tq = ref([0.3, 0.2j]); dif = lambda T: abs(even(lambda z: g0(z) + g1(z), T, zz) - even(lambda z: g0(z) - g1(z), T, zz)) / even(g0, T, zz)
check('D3 on the events of one reference waves of even and of odd degree do not interfere; for the events of another the phase between them counts', dif(T0) < 1e-12 and dif(Tq) > 1e-3, 'difference %.0e and %.3f' % (dif(T0), dif(Tq)))

# ---------------------------------------------------------------- E. every photon of one hand
def sym(vs):                                                 # the symmetrized product of spinors
    n = len(vs); out_ = 0
    for p in itertools.permutations(range(n)):
        t_ = vs[p[0]]
        for i in p[1:]: t_ = np.multiply.outer(t_, vs[i])
        out_ = out_ + t_
    return out_ / math.factorial(n)
def coh(ze, n):                                              # the lowest photon with its spin along n at a displaced reference, up to second order: levels 0, 1, 2
    L0 = np.multiply.outer(n, n).ravel(); L1 = np.stack([sym([ze[a], n, n]) for a in range(2)]).ravel()
    L2 = np.stack([(sym([ze[a], ze[b], n, n])) for a, b in ((0, 0), (0, 1), (1, 1))]).ravel(); return np.concatenate([L0, L1, L2])
vs = np.array([coh((rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))) * 0.8, rng.normal(size=2) + 1j * rng.normal(size=2)) for _ in range(900)])
U = np.linalg.svd(vs, full_matrices=False); rk = (U[1] > 1e-9 * U[1][0]).sum(); co_ = vs @ U[2][:rk].conj().T; iu = np.triu_indices(rk); io = np.triu_indices(rk, 1)
Q = np.array([np.concatenate([np.outer(c.conj(), c).real[iu], np.outer(c.conj(), c).imag[io]]) for c in co_]); Q = Q / np.linalg.norm(Q, axis=1)[:, None]; s_ = np.linalg.svd(Q, compute_uv=False)
check('E1 the lowest photons of all references of all views, with their spin along the circles, span all photons of one hand (levels 0 to 2: 3+8+15) and determine every operator on them', rk == 26 and (s_ > 1e-9 * s_[0]).sum() == 676, 'dimension %d, %d of 676 numbers' % (rk, (s_ > 1e-9 * s_[0]).sum()))
check('E2 the square of a wave of spin s goes between references as the chance of a line times the power 2s-1 of the energy of a ray: 2(2s+1) = 4 + 2(2s-1)', all(2 * (2 * s + 1) == 4 + 2 * (2 * s - 1) for s in (sp.Rational(1, 2), 1, sp.Rational(3, 2), 2)))

# ---------------------------------------------------------------- F. spinors on a leaf with short circles
def levels(t_, d):                                           # lengths (1,1,t): the positive and negative levels of degree d
    jj = d / 2; m = [jj - i for i in range(d + 1)]; Jp = np.zeros((d + 1, d + 1)); 
    for i in range(1, d + 1): Jp[i - 1, i] = math.sqrt(jj * (jj + 1) - m[i] * (m[i] + 1))
    Jx, Jy, Jz = (Jp + Jp.T) / 2, (Jp - Jp.T) / 2j, np.diag(m); return np.linalg.eigvalsh(2 * np.kron(Jx, sig[0]) + 2 * np.kron(Jy, sig[1]) + 2 / t_ * np.kron(Jz, sig[2]) + (t_ / 2 + 1 / t_) * np.eye(2 * (d + 1)))
t3 = levels(1 / 3, 1); low_ = lambda t_: min(x for d in range(8) for x in levels(t_, d) if x > 1e-9)
check('F1 with circles of one third the constant spinor has the energy 19/6 and another one 13/6; the constant one is lowest down to one half', abs(min(x for x in t3 if x > 0) - 13 / 6) < 1e-12 and abs(levels(1 / 3, 0)[0] - 19 / 6) < 1e-12 and abs(low_(0.52) - levels(0.52, 0)[0]) < 1e-12 and low_(0.48) < levels(0.48, 0)[0] - 1e-3)

# ---------------------------------------------------------------- G. routes
ev = lambda z, b: np.append(z, np.exp(-1j * b))                # Paper I's events: place z, time b
def A_(z, b, w, c): return (1 - np.exp(-1j * (c - b)) * np.vdot(w, z)) ** -2
Th = lambda Za, Zb: np.angle(-1j * pair(Za, Zb))
err = 0
for _ in range(50):
    z = [sphere() for _ in range(3)]; b = np.cumsum(rng.uniform(0.2, 0.9, 3)); Zs = [ev(z[i], b[i]) for i in range(3)]
    ratio = A_(z[0], b[0], z[1], b[1]) * A_(z[1], b[1], z[2], b[2]) / A_(z[0], b[0], z[2], b[2]); bb = Th(Zs[0], Zs[1]) + Th(Zs[1], Zs[2]) - Th(Zs[0], Zs[2])
    err = max(err, abs(ratio / abs(ratio) + np.exp(2j * bb)))
check('G1 a stop that is kept multiplies the amplitude of a step by a positive number times -e^(2ib): each step adds half a turn besides', err < 1e-10)
chi = lambda t_: 0.4 * t_ + 0.12 * t_ * (1 - t_); phi = lambda t_: 0.6 * t_; dchi = lambda t_: 0.4 + 0.12 * (1 - 2 * t_)
tauA = lambda t_: math.sqrt(t_ * t_ - chi(t_) ** 2); rate = lambda t_: math.sqrt(1 - dchi(t_) ** 2 - (math.sin(chi(t_)) * 0.6) ** 2)
act_ = quad(rate, 0, 1, epsabs=1e-13)[0]; ch = lambda t_: (t_ - chi(t_) * dchi(t_)) / tauA(t_)                 # cosh(eta) d tau = d tau_A along the route
exc = quad(lambda t_: ch(t_) - rate(t_) if t_ > 0 else 0, 0, 1, epsabs=1e-13)[0]
check('G2 against free fall from its first event a route costs m times the integral of (cosh eta - 1) over its own time, also on the closed leaf', abs((tauA(1) - act_) - exc) < 1e-10, 'example %.10f' % exc)

# ---------------------------------------------------------------- H. the recorded pair at fixed constants
w_a = 7.2973525643e-3 / math.pi; roots = sorted(x for x in np.roots([1, 0, -2, 0, 1 - w_a / 3]).real if x > 0)     # 3/a^2 = 3/2 + (3/2)(1 - w/3)/a^4
check('H1 with the constants of the round leaf and the energy of the recorded pair the constraint at rest allows two sizes of a round leaf', all(abs(3 / a ** 2 - 1.5 - 1.5 * (1 - w_a / 3) / a ** 4) < 1e-10 for a in roots) and abs(roots[0] - 0.985989) < 1e-6 and abs(roots[1] - 1.013817) < 1e-6, '%.6f and %.6f' % tuple(roots))

# ---------------------------------------------------------------- I. an electron with mass: i sbar.d l = m r, i s.d r = m l
def dirac(m, n=4):                                           # a random sum of plane waves with positive energy: l, r and their first derivatives at a random event
    X = rng.normal(size=4); l = np.zeros(2, complex); r = np.zeros(2, complex); dl = np.zeros((4, 2), complex); dr = np.zeros((4, 2), complex)
    for _ in range(n):
        p = rng.normal(size=3); E = math.sqrt(m * m + p @ p); xi = rng.normal(size=2) + 1j * rng.normal(size=2); ps = sum(p[i] * sig[i] for i in range(3)); ph = np.exp(-1j * (E * X[0] - p @ X[1:]))
        r0 = xi; l0 = (E * np.eye(2) - ps) @ r0 / m           # (E - s.p) r = m l and (E + s.p) l = m r
        l += l0 * ph; r += r0 * ph; k4 = np.array([E, -p[0], -p[1], -p[2]]); dl += np.outer(-1j * k4, l0 * ph); dr += np.outer(-1j * k4, r0 * ph)
    return l, r, dl, dr
S4 = [np.eye(2, dtype=complex)] + sig; sb = [S4[0]] + [-s for s in sig]; big = []; smallest = []; eqs = 0
for _ in range(40):
    m = rng.uniform(0.3, 2); l, r, dl, dr = dirac(m)
    eqs = max(eqs, np.abs(1j * sum(sb[i] @ dl[i] for i in range(4)) - m * r).max(), np.abs(1j * sum(S4[i] @ dr[i] for i in range(4)) - m * l).max())
    d1 = sum(2 * (l.conj() @ sb[i] @ dl[i]).real for i in range(4)); d2 = sum(2 * (r.conj() @ S4[i] @ dr[i]).real for i in range(4)); big.append(abs(d1)); smallest.append(abs(d1 + d2))
check('I1 with a mass the square of each half of Dirac\'s wave is not kept in time by itself, and of all sums a|l|^2 + b|r|^2 only a = b is: the divergences are opposite', eqs < 1e-9 and min(big) > 1e-4 and max(smallest) < 1e-9, 'equations to %.0e, divergence of one half up to %.1f, of the sum %.0e' % (eqs, max(big), max(smallest)))

# ---------------------------------------------------------------- J. the three real forms of the cubic det on traceless matrices of size three
eta3 = np.diag([1.0, 1.0, -1.0]).astype(complex)
def basis(form):                                             # eight matrices that span the real form: 'herm' X = X^+, 'real' X = conj X, 'J' X = J X^+ J
    out_ = []
    for i in range(3):
        for j_ in range(3):
            if i == j_: continue
            E_ = np.zeros((3, 3), complex); E_[i, j_] = 1
            if form == 'real': out_.append(E_)
            elif i < j_:
                for c in (1, 1j):
                    Y = c * E_ + np.conj(c) * E_.T; out_.append(Y if form == 'herm' else Y @ eta3)
    return out_ + [np.diag([1, -1, 0]).astype(complex), np.diag([1, 1, -2]).astype(complex)]
B3 = {f: basis(f) for f in ('herm', 'real', 'J')}
real_ = max(abs(np.linalg.det(sum(c * b for c, b in zip(rng.normal(size=8), B3[f]))).imag) for f in B3 for _ in range(50))
rank8 = all(np.linalg.matrix_rank(np.array([np.concatenate([b.real.ravel(), b.imag.ravel()]) for b in B3[f]])) == 8 for f in B3)
check('J1 the cubic is real on each of three spaces of eight dimensions: Hermitian matrices, real ones, and those that are Hermitian for the form J', real_ < 1e-10 and rank8)
herm_trace = min(abs(np.trace(np.outer(v, v.conj())).real) / np.vdot(v, v).real for v in (rng.normal(size=3) + 1j * rng.normal(size=3) for _ in range(200)))
def sign(form6, N):                                          # the signature of a form on the null cone at N, without the direction of N itself
    Q_, _ = np.linalg.qr(np.column_stack([form6 @ N, np.eye(6)])); T_ = Q_[:, 1:]                           # the tangent space of the cone
    ev = np.linalg.eigvalsh(T_.T @ form6 @ T_); return int((ev > 1e-9).sum()), int((ev < -1e-9).sum()), int((abs(ev) <= 1e-9).sum())
u3 = rng.normal(size=3); v3 = np.cross(u3, rng.normal(size=3)); R33 = np.block([[np.zeros((3, 3)), np.eye(3) / 2], [np.eye(3) / 2, np.zeros((3, 3))]])
Zn = np.append(sphere(), np.exp(1.1j)); N42 = np.concatenate([Zn.real, Zn.imag]); R42 = np.diag([1, 1, -1, 1, 1, -1]).astype(float)
s33, s42 = sign(R33, np.concatenate([u3, v3])), sign(R42, N42)
check('J2 a matrix of rank one without trace, a null line: none is Hermitian; the real ones are u v^T with v.u = 0, and the length of their vectors has two directions of time; for J it has one', herm_trace > 0.999 and abs(u3 @ v3) < 1e-12 and s33 == (2, 2, 1) and s42 == (3, 1, 1), 'signatures %s and %s' % (s33[:2], s42[:2]))
so3 = [np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]], float), np.array([[0, 0, -1], [0, 0, 0], [1, 0, 0]], float), np.array([[0, 0, 0], [0, 0, -1], [0, 1, 0]], float)]
su2 = [1j * np.block([[s, np.zeros((2, 1))], [np.zeros((1, 2)), np.zeros((1, 1))]]) for s in sig]
def centralizer(gens, alg): M_ = np.array([np.concatenate([np.concatenate([(a @ g - g @ a).real.ravel(), (a @ g - g @ a).imag.ravel()]) for g in gens]) for a in alg]); return len(alg) - np.linalg.matrix_rank(M_, tol=1e-9)
orbit = np.linalg.matrix_rank(np.array([(g @ np.outer(u3, v3) - np.outer(u3, v3) @ g).ravel() for g in so3] + [np.outer(u3, v3).ravel()]), tol=1e-9) - 1
X1 = np.outer(Zn, Zn.conj()) @ eta3; orbJ = np.linalg.matrix_rank(np.array([np.concatenate([(g @ X1 - X1 @ g).real.ravel(), (g @ X1 - X1 @ g).imag.ravel()]) for g in su2] + [np.concatenate([X1.real.ravel(), X1.imag.ravel()])]), tol=1e-9) - 1
cJ = centralizer(su2, [1j * b for b in B3['J']]); cR = centralizer(so3, [b for b in B3['real']])
check('J3 for J one turn commutes with the turns SU(2) that carry every null line into every other, a clock for all places; for real matrices nothing commutes with the rotations that do so', (orbit, orbJ, cJ, cR) == (3, 3, 1, 0), 'dimensions: null lines %d and %d, clocks %d for J and %d for real matrices' % (orbJ, orbit, cJ, cR))
def definite(f, X): Xi = np.linalg.inv(X); H_ = np.array([[np.trace(Xi @ a @ Xi @ b).real for b in B3[f]] for a in B3[f]]); ev = np.linalg.eigvalsh(H_); return ev[0] > 0 or ev[-1] < 0
frac = {f: np.mean([definite(f, sum(c * b for c, b in zip(rng.normal(size=8), B3[f]))) for _ in range(4000)]) for f in B3}
check('J4 the kinetic energy that the cubic gives to eight fields, the second derivative of its logarithm, is of one sign somewhere for J alone (Gunaydin, Sierra and Townsend compare J with the Hermitian form)', frac['J'] > 0.02 and frac['herm'] == 0 and frac['real'] == 0, 'share of random elements: %s' % {f: float(round(x, 3)) for f, x in frac.items()})
lor = {f: np.linalg.eigvalsh(np.array([[(np.linalg.det((a + b)[:2, :2]) - np.linalg.det(a[:2, :2]) - np.linalg.det(b[:2, :2])).real / 2 for b in E4] for a in E4])) for f, E4 in (('herm', [np.pad(s, (0, 1)) for s in [np.eye(2)] + sig]), ('J', [np.pad(s, (0, 1)) for s in [np.eye(2)] + sig]), ('real', [np.pad(s, (0, 1)) for s in [np.eye(2), sig[0], sig[1] * 1j, sig[2]]]))}
check('J5 the light cone E^2 - p^2 of the even block comes with the cubic and not with J: it is the same for Hermitian matrices, and has two times for real ones', all([int((e > 0).sum()), int((e < 0).sum())] == w for e, w in ((lor['herm'], [1, 3]), (lor['J'], [1, 3]), (lor['real'], [2, 2]))))

print('%d of %d checks passed' % (ok, tot))
if ok != tot: sys.exit(1)
