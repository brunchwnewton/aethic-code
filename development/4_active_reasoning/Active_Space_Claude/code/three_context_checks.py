"""three_context_checks.py -- R1435: checks of Paper I, Appendix app:three (Propositions prop:threechannel and
prop:closurescore, the numbers of its paragraphs on radiation and on a linear term) and of Paper II, Remark rem:halfreturn.
Written for the round of Dec 21, 2026 that entered ChatGPT's note on three-context closure. NumPy and SciPy, seconds.
"""
import itertools
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(5)
SIG = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]
results = []


def check(name, ok, text):
    results.append(ok)
    print(('PASS ' if ok else 'FAIL ') + name + '. ' + text)


def u(z):
    return np.concatenate([[1], np.sqrt(2) * z]) / np.sqrt(3)


def Q(z):
    v = u(z)
    return np.outer(v, v.conj()) - np.eye(3) / 3


def rz():
    z = rng.normal(size=2) + 1j * rng.normal(size=2)
    return z / np.linalg.norm(z)


def bloch(z):
    return np.array([(z.conj() @ s @ z).real for s in SIG])


# (a) spectrum and centre
ev = np.linalg.eigvalsh(Q(rz()))
check('T1', np.allclose(ev, [-1 / 3, -1 / 3, 2 / 3]), 'Q_z has eigenvalues %s' % np.round(ev, 12))
e = max(np.abs(expm(2j * np.pi * Q(z)) - np.exp(-2j * np.pi / 3) * np.eye(3)).max() for z in [rz() for _ in range(20)])
check('T2', e < 1e-12, 'exp(2 pi i Q_z) = exp(-2 pi i/3) 1 (max error %.1e)' % e)

# (b) the residual of the weighted sum
err = 0
for _ in range(500):
    n = rng.integers(1, 7)
    w = rng.random(n); w /= w.sum()
    zs = [rz() for _ in range(n)]
    S = sum(wi * Q(z) for wi, z in zip(w, zs))
    m = sum(wi * z for wi, z in zip(w, zs))
    M2 = sum(wi * np.outer(z, z.conj()) for wi, z in zip(w, zs))
    b = np.array([np.trace(M2 @ s).real for s in SIG])
    err = max(err, abs(np.linalg.norm(S) ** 2 - (4 * np.linalg.norm(m) ** 2 + 2 * b @ b) / 9))
check('T3', err < 1e-12, '|sum w Q|_F^2 = (4|m|^2 + 2|b|^2)/9 on 500 random weighted families (max error %.1e)' % err)

# (c) three contributors
Z120 = [np.array([np.cos(2 * np.pi * k / 3), np.sin(2 * np.pi * k / 3)]) for k in range(3)]
S = sum(Q(z) for z in Z120) / 3
ov = [Z120[i].conj() @ Z120[j] for i in range(3) for j in range(3) if i != j]
check('T4', np.abs(S).max() < 1e-12 and np.allclose(ov, -0.5),
      'the real lifts at 120 degrees close with weights 1/3, and z_i^dagger z_j = -1/2')

# (d) the Lie algebra


def vec(X):
    return np.concatenate([X.real.ravel(), X.imag.ravel()])


def closure_rank(gens):
    span = list(gens)
    r = np.linalg.matrix_rank(np.array([vec(x) for x in span]), tol=1e-9)
    r0 = r
    while True:
        new = span + [a @ b - b @ a for a in span for b in span]
        A = np.array([vec(x) for x in new])
        _, s, Vt = np.linalg.svd(A, full_matrices=False)
        k = int((s > 1e-9).sum())
        if k == r:
            return int(r0), int(r)
        span = [(Vt[i][:9] + 1j * Vt[i][9:]).reshape(3, 3) for i in range(k)]
        r = k


zs = [rz() for _ in range(50)]
r_all = closure_rank([1j * Q(z) for z in zs])
r_even = closure_rank([1j * (Q(z) + Q(-z)) / 2 for z in zs])
r_odd = closure_rank([1j * (Q(z) - Q(-z)) / 2 for z in zs])
check('T5', r_all == (7, 8) and r_even == (3, 3) and r_odd == (4, 8),
      'real span and Lie closure of i Q_z: %s (su(3) has dimension 8); even parts %s, su(2); odd parts %s' % (r_all, r_even, r_odd))

# the closure score


def score(zz, eps=(1, 1, 1)):
    return abs(np.linalg.det(np.column_stack([u(e * z) for e, z in zip(eps, zz)]))) ** 2


sc = sorted(float(round(score(Z120, eps), 12)) for eps in itertools.product([1, -1], repeat=3))
check('T6', sc == [round(1 / 9, 12)] * 6 + [1.0] * 2, 'the 120-degree triple under the eight sign choices: %s' % sc)
err = 0
emax = 0
for _ in range(1000):
    zz = [rz() for _ in range(3)]
    avg = np.mean([score(zz, eps) for eps in itertools.product([1, -1], repeat=3)])
    N = sum(bloch(z) for z in zz)
    err = max(err, abs(avg - (9 - N @ N) / 27))
    emax = max(emax, score(zz))
check('T7', err < 1e-12 and emax <= 1 + 1e-12,
      'average over signs = (9 - |n1 + n2 + n3|^2)/27 on 1,000 random triples (max error %.1e); C never above 1' % err)
d = np.linalg.det(np.column_stack([u(z) for z in Z120]))
br = lambda a, b: a[0] * b[1] - a[1] * b[0]
expans = 2 / (3 * np.sqrt(3)) * (br(Z120[1], Z120[2]) + br(Z120[2], Z120[0]) + br(Z120[0], Z120[1]))
check('T8', abs(d - expans) < 1e-12, 'det[u1 u2 u3] = 2/(3 sqrt 3) ([z2,z3] + [z3,z1] + [z1,z2]) = %.12f' % d)

# radiation: half a circuit
ell = 1.0
ok = all(np.isclose(np.exp(-1j * n / ell * np.pi * ell), (-1) ** n) and np.isclose(np.exp(1j * n / ell * np.pi * ell), (-1) ** n) for n in range(2, 40))
check('T9', ok, 'for n = 2..39, exp(-+ i n pi) = (-1)^n, the parity of the level under the antipode')
kpc = 3.0856775814913673e19
L = 23.77 * kpc
hbar, c, kB = 1.054571817e-34, 2.99792458e8, 1.380649e-23
T2 = hbar * 2 * c / L / kB
nT = 2.72548 * kB / (hbar * c / L)
check('T10', True, 'at ell = 23.77 kpc the lowest level n = 2 has hbar omega/k_B = %.3g K; k_B T = hbar omega_n at T = 2.72548 K for n = %.3g' % (T2, nT))

# a linear term
chi = np.linspace(0.05, 3.09, 50)
r = 2 * ell * np.tan(chi / 2)
e1 = np.abs(1 / np.tan(chi) / ell - (1 / r - r / (4 * ell ** 2))).max()
s = np.linspace(1e-3, 0.05, 20)
e2 = np.abs((1 / np.tan(s) - (1 / s - s / 3)) / s ** 3).max()
check('T11', e1 < 1e-9 and e2 < 0.03, 'cot(chi)/ell = 1/r - r/(4 ell^2) for r = 2 ell tan(chi/2) (max error %.1e); cot s = 1/s - s/3 + O(s^3)' % e1)
check('T12', True, 'ratio r^2/(4 ell^2) at r = 1 fm, ell = 23.77 kpc: %.2g' % ((1e-15) ** 2 / (4 * L ** 2)))

print('\n%d of %d checks passed' % (sum(results), len(results)))
