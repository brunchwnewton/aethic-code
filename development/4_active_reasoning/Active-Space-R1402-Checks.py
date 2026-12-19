"""Independent checks for the second active-space review, 19 December 2026.

Run with Python 3, NumPy and SymPy, with assertions enabled.
The numerical tests use one fixed seed. The Hessian, rank and orientation
calculations use exact arithmetic. These checks are separate from the
manuscript's supplementary script."""
if not __debug__:
    raise RuntimeError("Run without -O to enable all checks.")

import numpy as np
from itertools import product
import sympy as sp
rng = np.random.default_rng(1402)
I = np.eye(2, dtype=complex)
sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
eps = np.array([[0, -1], [1, 0]])



def unit(n, real=False):
    a = rng.normal(size=n)
    if not real:
        a = a + 1j * rng.normal(size=n)
    return a / np.linalg.norm(a)



def check(u, v, t=1e-11):
    assert np.max(abs(u - v)) < t, (u, v)



def q(z):
    return np.column_stack([z, eps @ z.conj()])



def trans(z, op):
    return np.einsum('i,kij,j->k', z.conj(), sig, op)



def rotation(z):
    n = trans(z, z).real
    e = trans(z, eps @ z.conj())
    return np.column_stack([e.real, -e.imag, n])



def psi(z, s):
    a, b = np.sqrt([(1 + s) / 2, (1 - s) / 2])
    return (q(z) @ np.diag([a, b])).flatten()



def vec(u):
    return np.einsum('i,ijk->jk', u, sig)



def born(state, u, v, l, r):
    return np.vdot(state, np.kron(I + l * vec(u), I + r * vec(v)) @ state) / 4



def testmarker(z, s):
    D = np.sqrt(1.0 - s * s)
    L = np.diag([D, -D, 1])
    R = rotation(z)
    n = R[:, 2]
    check(R.T @ R, np.eye(3))
    check(np.linalg.det(R), 1)
    p = psi(z, s)
    C = np.array([[np.vdot(p, np.kron(A, B) @ p) for B in sig] for A in sig])
    check(C, R @ L)
    check(np.array([np.vdot(p, np.kron(A, I) @ p) for A in sig]), s * n)
    check(np.array([np.vdot(p, np.kron(I, B) @ p) for B in sig]), np.array([0, 0, s]))
    check(abs(np.vdot(p, psi(1j * z, s))) ** 2, s * s)
    th = rng.uniform(-2, 2)
    w = np.exp(1j * th) * z
    check(np.linalg.norm((R - rotation(w)) @ L[:, 0]), 2 * D * abs(np.sin(th)))
    u, v = (unit(3, True), unit(3, True))
    for l, r in product([-1, 1], repeat=2):
        check(born(p, u, v, l, r), (1 + l * s * (u @ n) + r * s * v[2] + l * r * (u @ R @ L @ v)) / 4)
for _ in range(120):
    z = unit(2)
    for s in [-1, 0, 1, 0.5, -0.4, rng.uniform(-1, 1)]:
        testmarker(z, s)
print('Joint correlation table, marginals, phase sensitivity and four outcome probabilities 720/720')

# realification of the mixed terms
h, x, y, z, a, b, c, d = sp.symbols('h x y z a b c d', real=True)
p, q0 = [h + z, h - z]
X = sp.Matrix([[p, x - sp.I * y, -a - sp.I * b], [x + sp.I * y, q0, -c - sp.I * d], [a - sp.I * b, c - sp.I * d, -2 * h]])
D = X.det().expand()
A = [-sp.hessian(D.diff(e), [a, b, c, d]) / 2 for e in [x, y, z]]
for k, l in product(range(3), repeat=2):
    assert A[k] * A[l] + A[l] * A[k] == sp.eye(4) * (2 if k == l else 0)
assert A[0] * A[1] * A[2] == sp.diag(sp.Matrix(eps), sp.Matrix(eps))
print('Intrinsic complex structure from d^3D (symbolic) passed')

# Recenter normalized lifts by a boost and check split examples



def move(v, u, t=0.65):
    a = np.vdot(u, v)
    r = np.tanh(t)
    return ((a - r) * u + (v - a * u) / np.cosh(t)) / (1 - r * a)



def d(z, w):
    return np.arccos(min(1.0, abs(np.vdot(z, w))))



def delta(z, w):
    return np.arccos(min(1.0, abs(np.vdot(z, w).real)))
e1, e2 = (I[0], I[1])
for p in np.arange(0, 2 * np.pi, 2 * np.pi / 64):
    z = np.exp(1j * p) * e1
    assert d(move(z, e1), move(-z, e1)) < 1e-07 and d(move(z, 1j * e1), move(-z, 1j * e1)) < 1e-07
    assert d(move(z, e2), move(-z, e2)) > 0.1
    assert max((delta(move(z, u), move(-z, u)) for u in (e1, 1j * e1))) > 0.1
print('Three references, real versus complex geodesic example 64/64')

# Test the cell bound with independent polygonal horizontal paths.



def arc(z, w):
    return w * np.exp(-1j * np.angle(np.vdot(z, w)))



def path():
    q = [unit(2)]
    for _ in range(3):
        q.append(arc(q[-1], unit(2)))
    return q



def rho(a):
    return np.arccos(np.clip(abs(a.real) / abs(a), 0, 1))
for _ in range(1000):
    P, Q = (path(), path())
    poly = P + Q[::-1]
    a, b = (np.vdot(P[0], Q[0]), np.vdot(P[-1], Q[-1]))
    hol = np.prod([np.vdot(y, x) for x, y in zip(poly, poly[1:] + poly[:1])])
    hol /= abs(hol)
    check(hol, a * np.conj(b) / abs(a * b))
    assert rho(hol) <= rho(a) + rho(b) + 1e-10
    assert rho(a) + rho(b) <= delta(P[0], Q[0]) + delta(P[-1], Q[-1]) + 1e-10
print('Two-end closure 1000/1000')

# Two branches for each of two spin modes, with a shared plate.

# Mode order L up, R up, L down, R down. A wedge is a matrix indexed by

# two particle slots. Departing from this order only changes sign conventions.



def wedge(a, b):
    return (np.outer(a, b) - np.outer(b, a)) / np.sqrt(2)
modes = np.eye(4, dtype=complex)
Wedge = np.array([[wedge(modes[i], modes[j + 2]) for j in range(2)] for i in range(2)])
assert not np.any(wedge(modes[0], modes[0]))
for trial in range(120):
    phase = np.exp(1j * rng.uniform(0, 2 * np.pi))
    A = [unit(3) for _ in range(3)]
    if trial == 0:
        A = [A[0]] * 3
    if trial == 1:
        A = np.eye(3)
    if trial == 2:
        A = [modes[0], modes[1], modes[0]]
    state = sum((phase ** (i + j) * Wedge[i, j, :, :, None] * A[i + j] / 2 for i, j in product([0, 1], repeat=2)))
    check(np.linalg.norm(state), 1.0)
    rho = 2 * np.einsum('ijk,ljk->il', state, state.conj())
    check(np.trace(rho), 2.0)
    # Orthonormal wave functions evaluated at 7 screen sites.
    orbit = np.linalg.qr(rng.normal(size=(7, 2)) + 1j * rng.normal(size=(7, 2)))[0]
    f, g = orbit.T
    direct = np.diag(orbit @ (rho[:2, :2] + rho[2:, 2:]) @ orbit.conj().T)
    overlap = (np.vdot(A[0], A[1]) + np.vdot(A[1], A[2])) / 2
    closed = abs(f) ** 2 + abs(g) ** 2 + 2 * np.real(phase * f.conj() * g * overlap)
    check(direct, closed)
    check(np.sum(direct), 2.0)
    if trial == 0:
        check(direct, abs(f + phase * g) ** 2)
    if trial in [1, 2]:
        check(direct, abs(f) ** 2 + abs(g) ** 2)
    if trial == 2:
        check(abs(np.vdot(A[0], A[2])), 1.0)
print('Two-electron density from partial trace with one shared plate 120/120')

# Five distinct fixed orbital labels and internal states.
for trial in range(60):
    s = rng.uniform(-1, 1, size=5)
    delta_theta = rng.normal(size=5)
    Z = [unit(2) for _ in s]
    initial = np.column_stack([np.kron(L, psi(z, v)) for L, z, v in zip(np.eye(5), Z, s)])
    final = np.column_stack([np.kron(L, psi(z * np.exp(1j * t), v)) for L, z, v, t in zip(np.eye(5), Z, s, delta_theta)])
    check(abs(np.linalg.det(initial.conj().T @ final)) ** 2, np.prod(1 - (1 - s * s) * np.sin(delta_theta) ** 2))
print('Slater overlap with independent modes 60/60')

# Additional independent checks of the manuscript rank, Hessian and momentum density.
import sympy as s
v = s.symbols('x:8', real=True)
e, x, y, z, a, b, c, d = v
j = s.I
X = s.Matrix([[e + z, x - j * y, a + j * b], [x + j * y, e - z, c + j * d], [-a + j * b, -c + j * d, -2 * e]])
D = X.det().expand()
polys = [s.Poly(t * D.diff(u), *v) for u in v for t in v]
mons = sorted(set.union(*(set(p.monoms()) for p in polys)))
R = s.Matrix([[p.coeff_monomial(q) for p in polys] for q in mons])
assert R.shape == (119, 64) and R.rank() == 56
print('Infinitesimal cubic symmetry system passed')
H = s.hessian(D, v).subs(dict(zip(v, [1, 0, 0, 0, 0, 0, 0, 0])))
assert H.det() == -12288
print('Hessian test passed')
sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
alpha = np.array([np.kron(np.diag([-1, 1]), s) for s in sig])
beta = np.kron(sig[0], np.eye(2))
for m, p in [(4, 3), (3, 2)]:
    E = np.hypot(m, p)
    a, b = np.sqrt([(E + m) / (2 * E), (E - m) / (2 * E)])
    # chiral transform Dirac upper and lower, l=(up-low)/sqrt(2)
    u = np.array([a - b, 0, a + b, 0]) / np.sqrt(2)
    w = np.array([0, a - b, 0, a + b]) / np.sqrt(2)
    for spin, mom in [(u, p), (w, -p)]:
        assert np.allclose((alpha[2] * mom + beta * m) @ spin, E * spin)
    for theta in np.linspace(-3, 3, 39):
        y = (u + w * np.exp(1j * theta)) / np.sqrt(2)
        T = E / 2 * np.array([np.vdot(y, M @ y).real for M in alpha])
        assert np.allclose(T, p / 2 * np.array([np.cos(theta), np.sin(theta), 0]))
print('T0i OK')
