#!/usr/bin/env python3
"""r515 -- the readout from the cubic: the Born weight and the cosine kernel from the Peirce grading of N.
NumPy only; seeded generator; residual prints against fixed bounds; no printed time.

The question: the geometry (r510, r513-r514) supplies kernel values; the weight law of the path-kernel paper's (K1) -- a quadratic
pair sum, no third-order interference -- is still an axiom.  Does the 3x3 algebra supply a quadratic readout of its own?

Conventions.  J = R I + L, L as in r504: X = [[a + ib, z, d], [w, -2a, z~], [f, w~, a - ib]] plus t I.  The spotlight c = E22 with
coefficient alpha = X22 (Peirce-1); its block x = rows and columns {e1, e3} (Peirce-0); its spinor column psi = (X12, X32) and row
eta = (X21, X23) (Peirce-1/2).  r508's frame for the block: x = a I + b (i s3) + N (i s2) + M s1, det x = a^2 + b^2 + N^2 - M^2, M the
block's time.  J~ = s1 on the block; h = x J~ is Hermitian with det h = -det x.

Sections:
  1. The Schur form: N(X) = det X = alpha det x + W_x(psi), W_x(psi) = -eta adj(x) psi, and on PG's real slice eta = psi^dag J~.
  2. The Peirce phase: conjugation by diag(1, e^{i phi}, 1) is an automorphism of the slice fixing alpha and x and turning psi by a
     phase, so in a cubic the odd part enters only through the Hermitian form W_x: N(X0 + t Psi) has no t and no t^3 term, and
     Sorkin's third-order interference of W_x vanishes identically.
  3. W_x is positive definite exactly when the block point x is future-timelike, negative definite when past-timelike, indefinite
     when spacelike.
  4. The pair kernel read through W_x is v cos(arg <psi_i, psi_j>_x), and exactly cos(theta) for a phase difference: the cosine kernel.
  5. W_x(psi) = -2 g(x, p(psi)), p(psi) = psi psi^dag J~ the spinor's future null momentum and g the polar form of det: the energy the
     block point measures.  At rest W = M psi^dag psi, and the visibility of two spinors is cos(Theta/2), Theta the angle between
     their null momenta in x's rest frame.
  6. One slot gives a rank-two Gram: det Gamma = 0, so the archive's holonomy identity is an equality fixing the triangle phase by the
     visibilities, and that phase is half the solid angle of the rest-frame triangle -- the spin-1/2 coherent kernel
     kappa = cos(Theta/2) e^{i Phi_P} of the path-kernel paper's internal factor, read off the cubic.
"""
import numpy as np

rng = np.random.default_rng(515)
NPASS = [0, 0]


def check(name, ok, detail=''):
    NPASS[1] += 1
    NPASS[0] += bool(ok)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('  ' + detail) if detail else ''))


def hdr(s):
    print('\n' + s)


def cap(x, e):
    return ('below 1e%d' % e) if abs(x) < 10.0 ** e else '%.3g' % x


s1 = np.array([[0, 1], [1, 0]], complex); s2 = np.array([[0, -1j], [1j, 0]], complex); s3 = np.array([[1, 0], [0, -1]], complex)
I2 = np.eye(2, dtype=complex)
Jt = s1.copy()                                                       # the antidiagonal J~ on the block


def Xv(v, t=0.0):
    a, b, d, f, x, y, r, tt = v
    w, z = x + 1j * y, r - 1j * tt
    return np.array([[a + 1j * b, z, d], [w, -2 * a, np.conj(z)], [f, np.conj(w), a - 1j * b]], dtype=complex) + t * np.eye(3)


blk = lambda X: X[np.ix_([0, 2], [0, 2])]
col = lambda X: X[[0, 2], 1]
row = lambda X: X[1, [0, 2]]
adj = lambda x: np.array([[x[1, 1], -x[0, 1]], [-x[1, 0], x[0, 0]]])
Hmat = lambda x: -Jt @ adj(x)                                      # W_x(psi) = psi^dag H psi
W = lambda x, p: (p.conj() @ Hmat(x) @ p).real
cspin = lambda: rng.normal(size=2) + 1j * rng.normal(size=2)


def future_block():
    a, b, N = rng.normal(size=3) * 0.6
    M = np.sqrt(a * a + b * b + N * N) + rng.uniform(0.1, 2.0)
    return a * I2 + b * (1j * s3) + N * (1j * s2) + M * s1


def rest_map(x):                                                     # A with A h A^dag = lam I, h = x J~
    h = x @ Jt
    lam = np.sqrt(np.linalg.det(h).real)
    ev, U = np.linalg.eigh(h / lam)
    return U @ np.diag(ev ** -0.5) @ U.conj().T, lam


def bloch(p):
    return np.array([(p.conj() @ s @ p).real for s in (s1, s2, s3)]) / (p.conj() @ p).real


print('r515 -- the readout from the cubic: the Born weight and the cosine kernel from the Peirce grading')

# =================================================================================================== 1
hdr('1. The Schur form of the cubic at a spotlight')
e1 = 0.0
for _ in range(50):
    X = Xv(rng.normal(size=8), rng.normal())
    x = blk(X)
    e1 = max(e1, abs(np.linalg.det(X) - (X[1, 1] * np.linalg.det(x) + (col(X).conj() @ Hmat(x) @ col(X)))),
             abs(row(X) @ adj(x) @ col(X) + col(X).conj() @ Hmat(x) @ col(X)), np.abs(row(X) - col(X).conj() @ Jt).max())
check('on PG\'s real slice N(X) = det X = alpha det x + W_x(psi) at the spotlight E22, with W_x(psi) = -eta adj(x) psi and the row tied '
      'to the column, eta = psi^dag J~ (residual %s)' % cap(e1, -12), e1 < 1e-12)

# =================================================================================================== 2
hdr('2. The Peirce phase: the odd part enters the cubic only quadratically')
eu = 0.0; e2 = 0.0; e3 = 0.0
for _ in range(50):
    X = Xv(rng.normal(size=8), rng.normal()); ph = rng.uniform(-np.pi, np.pi)
    Y = np.diag([1, np.exp(1j * ph), 1]) @ X @ np.diag([1, np.exp(-1j * ph), 1])
    eu = max(eu, np.abs(blk(Y) - blk(X)).max(), abs(Y[1, 1] - X[1, 1]), np.abs(col(Y) - np.exp(-1j * ph) * col(X)).max(),
             np.abs(row(Y) - col(Y).conj() @ Jt).max(), abs(np.linalg.det(Y) - np.linalg.det(X)))
    v = rng.normal(size=8); X0 = Xv(np.r_[v[:4], 0, 0, 0, 0], rng.normal())
    Psi = Xv(np.r_[0, 0, 0, 0, v[4:]])
    ts = np.array([-2.0, -1.0, 0.0, 1.0, 2.0])
    vals = np.array([np.linalg.det(X0 + t * Psi).real for t in ts])
    c = np.polyfit(ts, vals, 3)                                      # t^3, t^2, t, 1
    scale = 1 + np.abs(c).max()
    e2 = max(e2, abs(c[0]) / scale, abs(c[2]) / scale)
    x = blk(X0)
    ps = [cspin() for _ in range(3)]
    I3 = (W(x, ps[0] + ps[1] + ps[2]) - W(x, ps[0] + ps[1]) - W(x, ps[0] + ps[2]) - W(x, ps[1] + ps[2])
          + W(x, ps[0]) + W(x, ps[1]) + W(x, ps[2]))
    e3 = max(e3, abs(I3) / (1 + abs(W(x, ps[0]))), np.abs(Hmat(x) - Hmat(x).conj().T).max())
check('the Peirce phase -- conjugation by diag(1, e^{i phi}, 1) -- is an automorphism of the slice that fixes alpha and the block, turns '
      'psi by e^{-i phi} and keeps N (residual %s); so in a cubic the odd part can enter only as psi-bar psi: N(X0 + t Psi) is exactly '
      'quadratic in t, no t and no t^3 term (relative residual %s), W_x is Hermitian, and Sorkin\'s third-order interference of the '
      'readout W_x vanishes identically (residual %s)' % (cap(eu, -12), cap(e2, -10), cap(e3, -12)),
      eu < 1e-12 and e2 < 1e-10 and e3 < 1e-12)

# =================================================================================================== 3
hdr('3. Positivity is the time orientation of the block point')
counts = {'future': [0, 0], 'past': [0, 0], 'spacelike': [0, 0]}
for _ in range(3000):
    a, b, N, M = rng.normal(size=4) * rng.uniform(0.2, 2)
    x = a * I2 + b * (1j * s3) + N * (1j * s2) + M * s1
    d = a * a + b * b + N * N - M * M
    if abs(d) < 1e-3:
        continue
    ev = np.linalg.eigvalsh(Hmat(x))
    kind = 'spacelike' if d > 0 else ('future' if M > 0 else 'past')
    want = {'future': ev.min() > 0, 'past': ev.max() < 0, 'spacelike': ev.min() < 0 < ev.max()}[kind]
    counts[kind][0] += 1; counts[kind][1] += bool(want)
check('the readout W_x is positive definite exactly when the block point x is future-timelike, negative definite when past-timelike and '
      'indefinite when spacelike (%s): read at a future-timelike block point the cubic gives nonnegative weights, and their positivity '
      'is the time orientation' % ', '.join('%s %d of %d' % (k, v[1], v[0]) for k, v in counts.items()),
      all(v[0] == v[1] and v[0] > 100 for v in counts.values()))

# =================================================================================================== 4
hdr('4. The cosine kernel')
e4 = 0.0; e5 = 0.0
for _ in range(100):
    x = future_block()
    p = cspin(); th = rng.uniform(-np.pi, np.pi); q = np.exp(1j * th) * p
    K = (W(x, p + q) - W(x, p) - W(x, q)) / (2 * np.sqrt(W(x, p) * W(x, q)))
    e4 = max(e4, abs(K - np.cos(th)))
    q2 = cspin()
    hpq = p.conj() @ Hmat(x) @ q2
    K2 = (W(x, p + q2) - W(x, p) - W(x, q2)) / (2 * np.sqrt(W(x, p) * W(x, q2)))
    vv = abs(hpq) / np.sqrt(W(x, p) * W(x, q2))
    e5 = max(e5, abs(K2 - vv * np.cos(np.angle(hpq))), max(0.0, vv - 1))
check('read this way, the pair kernel K = (W(psi_i + psi_j) - W_i - W_j)/(2 sqrt(W_i W_j)) is exactly cos(theta) for amplitudes differing '
      'by a phase e^{i theta} (residual %s), and in general v cos(arg W_x(psi_i, psi_j)) with visibility v <= 1 (residual %s): the '
      'archive\'s cosine kernel of section XXVI.4 is the cubic\'s odd part read at a future-timelike block point' % (cap(e4, -12),
                                                                                                                   cap(e5, -12)),
      e4 < 1e-12 and e5 < 1e-12)

# =================================================================================================== 5
hdr('5. The readout is the energy the block point measures; the visibility is cos(Theta/2)')
e6 = 0.0; e7 = 0.0; e8 = 0.0
for _ in range(100):
    x = future_block(); p = cspin(); q = cspin()
    P = np.outer(p, p.conj()) @ Jt
    Mp = (P[0, 1] + P[1, 0]).real / 2
    g = 0.5 * np.trace(adj(x) @ P)
    e6 = max(e6, abs(W(x, p) + 2 * g.real), abs(g.imag), abs(np.linalg.det(P)), abs(P[0, 0] - np.conj(P[1, 1])),
             abs(P[0, 1].imag), abs(P[1, 0].imag), 0.0 if Mp > 0 else 1.0)
    M = rng.uniform(0.2, 3.0)
    A, lam = rest_map(x)
    e7 = max(e7, np.abs(Hmat(M * s1) - M * I2).max(), np.abs(A @ (x @ Jt) @ A.conj().T - lam * I2).max())
    n1, n2 = bloch(A @ p), bloch(A @ q)
    vv = abs(p.conj() @ Hmat(x) @ q) / np.sqrt(W(x, p) * W(x, q))
    e8 = max(e8, abs(vv * vv - (1 + n1 @ n2) / 2))
check('W_x(psi) = -2 g(x, p(psi)) with g(x, y) = tr(adj(x) y)/2 the polar form of det and p(psi) = psi psi^dag J~ a future-pointing null '
      'element of the block (residual %s) -- the readout is the energy of the spinor\'s null momentum as measured by the block point; '
      'at rest, x = M s1, it is M psi^dag psi (residual %s); and the visibility of two spinors is v = cos(Theta/2), Theta the angle '
      'between their null momenta in the rest frame of x, v^2 = (1 + n_i . n_j)/2 (residual %s)' % (cap(e6, -12), cap(e7, -12),
                                                                                                     cap(e8, -12)),
      e6 < 1e-12 and e7 < 1e-12 and e8 < 1e-12)

# =================================================================================================== 6
hdr('6. One slot: a rank-two Gram, and the holonomy is half the solid angle')
e9 = 0.0; e10 = 0.0; e11 = 0.0
for _ in range(200):
    x = future_block(); ps = [cspin() for _ in range(3)]
    H = Hmat(x); Wv = [W(x, p) for p in ps]
    G = np.array([[ps[i].conj() @ H @ ps[j] / np.sqrt(Wv[i] * Wv[j]) for j in range(3)] for i in range(3)])
    v01, v12, v20 = abs(G[0, 1]), abs(G[1, 2]), abs(G[2, 0])
    zeta = np.angle(G[0, 1] * G[1, 2] * G[2, 0])
    arch = 1 - (v01 ** 2 + v12 ** 2 + v20 ** 2) + 2 * v01 * v12 * v20 * np.cos(zeta)
    A, lam = rest_map(x)
    n = [bloch(A @ p) for p in ps]
    Om = 2 * np.arctan2(n[0] @ np.cross(n[1], n[2]), 1 + n[0] @ n[1] + n[1] @ n[2] + n[2] @ n[0])
    cosT = [n[0] @ n[1], n[1] @ n[2], n[2] @ n[0]]
    e9 = max(e9, abs(np.linalg.det(G)), abs(arch))
    e10 = max(e10, abs(np.angle(np.exp(1j * (zeta - Om / 2)))))
    e11 = max(e11, abs(4 * np.prod([np.sqrt((1 + cc) / 2) for cc in cosT]) * np.cos(Om / 2) - (1 + sum(cosT))))
check('three spinors in one slot have a rank-two Gram, det Gamma = 0 (residual %s), so the archive\'s identity of section XXVI.7, '
      'det Gamma = 1 - sum v^2 + 2 v12 v23 v31 cos zeta, holds as an equality that fixes the holonomy by the three visibilities; that '
      'holonomy is zeta = arg(Gamma12 Gamma23 Gamma31) = +Omega/2, Omega the solid angle of the rest-frame triangle (residual %s), so '
      'in-phase transport around 1 -> 2 -> 3 -> 1 picks up -Omega/2, r510\'s Berry phase; with v = cos(Theta/2) the equality is the '
      'spherical-triangle identity cos(Omega/2) = (1 + sum cos Theta)/(4 prod cos(Theta/2)) (residual %s)' % (cap(e9, -12),
                                                                                                                cap(e10, -10),
                                                                                                                cap(e11, -12)),
      e9 < 1e-12 and e10 < 1e-10 and e11 < 1e-12)
print('\nchecks passed: %d of %d' % tuple(NPASS))
