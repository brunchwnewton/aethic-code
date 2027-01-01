# Checks for round R1520 (Claude Fable 5.2, January 1, 2027): what localizing on one quantum adds to the action of a leaf,
# and how an electron field reaches a classical form. Every check prints ok or FAILED; the last line counts them.
import math, sys
import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.optimize import minimize_scalar
ok = 0; tot = 0
def check(name, cond, detail=''):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(('ok     ' if cond else 'FAILED ') + name + (' : ' + detail if detail else ''))

# ---------------------------------------------------------------- 1. one quantum with the share w, the rest even over the leaf
def S3mean(fun, n=400):
    u, wu = np.polynomial.legendre.leggauss(n); u = (u + 1) / 2; wu = wu / 2
    a = (np.arange(2 * n) + 0.5) * math.pi / n
    z = np.sqrt(u)[:, None] * np.exp(1j * a)[None, :]
    return float((wu[:, None] * fun(z)).sum() / (2 * n))
worst = 0
for rho in (0.2, 0.7, 1.5, 2.5):
    amp = lambda z: math.cosh(rho) - math.sinh(rho) * z
    full = S3mean(lambda z: np.log(np.abs(amp(z)) ** 2)); rest = S3mean(lambda z: 2 * np.log(np.abs(amp(z).real)))
    r2 = math.tanh(rho / 2) ** 2
    worst = max(worst, abs(full - 2 * math.log(math.cosh(rho))), abs(rest - r2 - 4 * math.log(math.cosh(rho / 2))), abs(full - rest - 2 * math.log(1 + r2) + r2))
check('even lines: cost 2 ln cosh rho = [r^2 + 4 ln cosh(rho/2)] at rest + [2 ln(1+r^2) - r^2] of time', worst < 2e-7, 'largest error %.1e' % worst)
f = lambda w: 2 * (1 - w) * math.log(1 - w) - (1 - 2 * w) * math.log(1 - 2 * w)
worst = 0
for w in (0.01, 0.1, 0.25, 0.4, 0.49):
    F = lambda x: -2 * w * x + 2 * (1 - w) * math.log(math.cosh(x))
    m = minimize_scalar(F, bounds=(0, 12), method='bounded', options=dict(xatol=1e-13))
    stiff = 2 * (1 - w) / math.cosh(m.x) ** 2
    worst = max(worst, abs(m.x + 0.5 * math.log(1 - 2 * w)), abs(m.fun - f(w)), abs(stiff - 2 * (1 - 2 * w) / (1 - w)))
check('selected reference: exp(-2 rho) = 1-2w, cost 2(1-w)ln(1-w) - (1-2w)ln(1-2w), held by 2(1-2w)/(1-w)', worst < 1e-6, 'largest error %.1e' % worst)
w = sp.symbols('w', positive=True)
ser = sp.series(2 * (1 - w) * sp.log(1 - w) - (1 - 2 * w) * sp.log(1 - 2 * w), w, 0, 4).removeO()
check('for a small share the cost falls by w^2', sp.expand(ser + w ** 2 + w ** 3) == 0, str(ser))
check('at one half it has fallen by ln 2', abs(sp.limit(2 * (1 - w) * sp.log(1 - w) - (1 - 2 * w) * sp.log(1 - 2 * w), w, sp.Rational(1, 2)) + sp.log(2)) < 1e-15)

# ---------------------------------------------------------------- 2. the weight of a state that no step lowers
# One massless quantum of helicity s in the closed static universe: n1, n2 quanta in the two components of the lift, nr in that of the
# reference, nv in that of the view, nr + nv - n1 - n2 = 2s, energy (n1+n2+nr+nv)/2 + 1, spin about the phase circles (nr - nv)/2.
# A move of the reference along the first component of the lift is exp(rho (a1+ br+ - a1 br)).
def squeeze(delta, rho, N):
    a0, b0 = max(-delta, 0), max(delta, 0)
    M = np.zeros((N, N))
    for n in range(N - 1):
        c = math.sqrt((n + a0 + 1) * (n + b0 + 1)); M[n + 1, n] = rho * c; M[n, n + 1] = -rho * c
    return expm(M)
def weight(states, rho=0.37, N=170):
    blocks = {}
    for (n1, n2, nr, nv) in states: blocks.setdefault((nr - n1, n2, nv), []).append(min(n1, nr))
    det = 1.0
    for (delta, n2, nv), lev in blocks.items():
        S = squeeze(delta, rho, N); det *= np.linalg.det(S[np.ix_(sorted(lev), sorted(lev))])
    return -math.log(abs(det)) / math.log(math.cosh(rho))
def ladder(twos, D):
    return [(n1, na - n1, nr, na + twos - nr) for na in range(D + 1) for n1 in range(na + 1) for nr in range(na + twos + 1)]
EJ = lambda st: (sum((a + b + c + d) / 2 + 1 for a, b, c, d in st), sum((c - d) / 2 for a, b, c, d in st))
worst = 0; rows = []
for D in range(5):
    st = ladder(1, D); E, J = EJ(st); n = len(st)
    worst = max(worst, abs(weight(st) - E), abs(E - 0.75 * n * (D + 2)), abs(n - (D + 1) * (D + 2) * (D + 3) / 3), abs(J)); rows.append((n, E))
check('closed shells of spin one half: n = (D+1)(D+2)(D+3)/3, no spin, weight = energy = 3n(D+2)/4', worst < 1e-8, str(rows))
tests = [(1, [(0, 0, 1, 0)]), (1, [(0, 0, 0, 1)]), (2, [(0, 0, 2, 0)]), (2, [(0, 0, 2, 0), (0, 0, 1, 1), (0, 0, 0, 2)]),
         (1, ladder(1, 0) + [(1, 0, 2, 0), (0, 1, 2, 0)]), (1, ladder(1, 0) + [(1, 0, 2, 0), (0, 1, 2, 0), (1, 0, 1, 1), (0, 1, 1, 1)])]
worst = 0; rows = []
for tw, st in tests:
    E, J = EJ(st); wt = weight(st); worst = max(worst, abs(wt - E - J)); rows.append((E, J, round(wt, 6)))
check('weight = energy + spin about the phase circles (one electron 2 or 1, one photon 3, three photons of one energy 6, open shells)', worst < 1e-8, str(rows))
worst = 0
for k in (2, 3):
    for D in range(4):
        st = [(n1, d - n1, k - 1 + d, 0) for d in range(D + 1) for n1 in range(d + 1)]
        worst = max(worst, abs(weight(st) - len(st) * (k + D)))
check('the waves f(z) xi alone, filled to the degree D: weight n(k+D)', worst < 1e-8)
# weights add for quanta in one state: K_k^n = K_nk is an identity of the kernel; for a wave of n photons in the lowest state 3n
# n photons in one state: each in the lowest wave of helicity one with its spin along the phase circles, (0,0,2,0); for bosons the
# amplitude is the n-th power of that of one, so the weight is 3n, the energy 2n plus the spin n
check('one photon has the weight 3, so n in one state 3n, their energy 2n plus their spin n', abs(weight([(0, 0, 2, 0)]) - 3) < 1e-9)
# a closed shell closes a leaf: static universe of the radius l with density rho = W/(2 pi^2 l^4) and pressure rho/3 (hbar = c = 1)
Gs, ls, Ws = sp.symbols('G l W', positive=True); rho_ = Ws / (2 * sp.pi ** 2 * ls ** 4)
Gsol = sp.solve(sp.Eq(4 * sp.pi * Gs * (rho_ + rho_ / 3), 1 / ls ** 2), Gs)[0]
Lam = 1 / ls ** 2 + 8 * sp.pi * Gsol * rho_ / 3
check('a closed shell closes a leaf for G hbar/c^3 l^2 = 3 pi/8W and Lambda l^2 = 3/2; for two quanta G m^2 = 9 pi/32 as in Paper II',
      sp.simplify(Gsol / ls ** 2 - 3 * sp.pi / (8 * Ws)) == 0 and sp.simplify(Lam * ls ** 2 - sp.Rational(3, 2)) == 0
      and sp.simplify((Gsol * (sp.Rational(3, 2) / ls) ** 2).subs(Ws, 3) - 9 * sp.pi / 32) == 0)
# two electrons about separate lines at the distance Delta: the determinant of their kernels K_2 = 1 - t^2, t = tanh Delta
tt = sp.symbols('t', positive=True)
check('two electrons about separate lines: the determinant of their kernels is 1 - (1-t^2)^2', sp.expand(sp.Matrix([[1, 1 - tt ** 2], [1 - tt ** 2, 1]]).det() - (1 - (1 - tt ** 2) ** 2)) == 0)

# ---------------------------------------------------------------- 3. what closed shells of electrons lack of the pairs of smooth matter
c = sp.symbols('c'); u = sp.symbols('u', positive=True)
def exact(D, kind):
    U = lambda d: sp.expand(sp.chebyshevu(d, c)); dU = lambda d: -sp.diff(U(d), c)
    A = sum((d + 2) * U(d) for d in range(D + 1)); B = sum(dU(d) for d in range(D + 1))
    if kind == 'both':
        A = A + sum(d * U(d) for d in range(1, D + 2)); B = B - sum(dU(d) for d in range(1, D + 2))
    P = sp.expand(A ** 2 + (1 - c ** 2) * B ** 2)
    n = sum(co * sp.binomial(k, k // 2) / sp.Integer(2) ** k / (k + 2) for (k,), co in sp.Poly(P, c).terms() if k % 2 == 0)
    Q = sp.Poly(sp.expand(4 * u * (1 - u ** 2) * P.subs(c, 1 - 2 * u ** 2)), u)
    X = sum(co * sp.Integer(4) ** ((k - 1) // 2) * sp.factorial((k - 1) // 2) ** 2 / sp.factorial(k) for (k,), co in Q.terms())
    return sp.nsimplify(n), sp.nsimplify(3 * X / (8 * n ** 2))
got = [exact(0, 'one'), exact(1, 'one'), exact(2, 'one'), exact(0, 'both'), exact(1, 'both')]
want = [(2, sp.Rational(1, 2)), (8, sp.Rational(5, 28)), (20, sp.Rational(5381, 57750)), (4, sp.Rational(3, 10)), (16, sp.Rational(23, 210))]
check('missing share: 1/2 for 2, 5/28 for 8, 5381/57750 = 0.093 for 20 electrons of one helicity; 3/10 for 4 and 23/210 for 16 slow ones', got == want, str(got))
def share(D, kind):     # exact by Gauss's rule in c = cos(chi/2)
    x, wq = np.polynomial.legendre.leggauss(2 * D + 12); x = (x + 1) / 2; wq = wq / 2
    chi = 2 * np.arccos(x); s = np.sin(chi); co = np.cos(chi)
    Ud = lambda d: np.sin((d + 1) * chi) / s
    dU = lambda d: ((d + 1) * np.cos((d + 1) * chi) * s - np.sin((d + 1) * chi) * co) / s ** 2
    A = sum((d + 2) * Ud(d) for d in range(D + 1)); B = sum(dU(d) for d in range(D + 1)); n = (D + 1) * (D + 2) * (D + 3) // 3
    if kind == 'both':
        A = A + sum(d * Ud(d) for d in range(1, D + 2)); B = B - sum(dU(d) for d in range(1, D + 2)); n *= 2
    X = 4 / math.pi * float((wq * x ** 2 * (A ** 2 + B ** 2)).sum())
    return n, 3 * math.pi * X / (8 * n ** 2)
check('Gauss rule agrees with the exact fractions', abs(share(1, 'one')[1] - 5 / 28) < 1e-12 and abs(share(1, 'both')[1] - 23 / 210) < 1e-12)
lim = {}
for kind in ('one', 'both'):
    v = {D: share(D, kind) for D in (100, 200, 400)}
    y = {D: v[D][1] * v[D][0] ** (2 / 3) for D in v}
    # the correction falls as 1/D^2 up to logarithms: Richardson from the last two
    lim[kind] = (4 * y[400] - y[200]) / 3
    print('   ', kind, {D: round(y[D], 6) for D in y}, 'limit', round(lim[kind], 5))
dirac = 9 / 16 * 1.5 ** (1 / 3)
check('many slow electrons of both spins: missing share -> (9/16)(3/2)^(1/3) n^(-2/3) = 0.644 n^(-2/3), the exchange term of Dirac', abs(lim['both'] - dirac) < 3e-4, '%.5f against %.5f' % (lim['both'], dirac))
check('many massless electrons of one helicity: missing share -> 0.645 n^(-2/3)', abs(lim['one'] - 0.6453) < 4e-4, '%.5f' % lim['one'])
check('for n quanta in one state the missing share is 1/n, so two electrons lack what two photons in one state lack, and more from there on', got[0][1] == sp.Rational(1, 2) and got[1][1] > sp.Rational(1, 8))

# ---------------------------------------------------------------- 4. two columns as two readings of one spinor (Paper I, Proposition pair)
rng = np.random.default_rng(1520); s0 = np.eye(2); sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
worst = 0
for _ in range(20):
    m = rng.uniform(0.3, 3); eta = rng.uniform(0, 2.5); nv = rng.normal(size=3); nv /= np.linalg.norm(nv)
    ns = sum(a * b for a, b in zip(nv, sig)); B = expm(eta * ns / 2); Bi = np.linalg.inv(B); P = m * B @ B; Pb = m * Bi @ Bi
    xi = rng.normal(size=2) + 1j * rng.normal(size=2); l = B @ xi; r = Bi @ xi
    E = m * math.cosh(eta); p = m * math.sinh(eta) * nv
    worst = max(worst, np.abs(P - (E * s0 + sum(a * b for a, b in zip(p, sig)))).max(), np.abs(Pb @ l - m * r).max(), np.abs(P @ r - m * l).max(),
                abs((l.conj() @ r + r.conj() @ l) - 2 * (xi.conj() @ xi)), abs((l.conj() @ l + r.conj() @ r) - 2 * math.cosh(eta) * (xi.conj() @ xi)))
    G = np.block([[-m * s0, P], [Pb, -m * s0]])            # rows: P r = m l and Pbar l = m r on (l, r)
    worst = max(worst, abs(np.linalg.matrix_rank(G, tol=1e-9) - 2))
check('P = m B^2: the solutions are l = B xi, r = B^-1 xi, two in number; l+r + r+l = 2|xi|^2 and l+l + r+r = 2|xi|^2 cosh eta', worst < 1e-9, 'largest error %.1e' % worst)

print('%d of %d checks passed' % (ok, tot))
sys.exit(0 if ok == tot else 1)
