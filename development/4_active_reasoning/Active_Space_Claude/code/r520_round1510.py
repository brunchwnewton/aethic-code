#!/usr/bin/env python3
"""r520_round1510.py -- checks for round R1510 (December 29, 2026).

The paper on records, Section 8, Proposition 18: a record indexes a whole spacetime, a mixture is a list of spacetimes,
and a mean over it is a source at the places of none of them.

A. The part of Einstein's tensor that crosses a surface has no second derivative across it, so a source cannot jump
   there, and |T> and |T_0> differ in what crosses every date.
B. Two states that differ at one date differ as much at every date.  For its own reference T the state |T> is alike at
   all places and dates; for every other it prefers one place at each date.
C. A mixture of states |T> determines its references and their chances; the heat of one quantum is a shell of them.
D. The mean chance over finitely many is even at a reference only if the list is symmetric about it.
E. In the network a mean adds the relation of a body to itself in the other spacetime.
F. How far the spacetimes of a hot list lean to one side, for N quanta.

A state |T> is the vector of the amplitudes A(Z,T) = (1 - zeta)^(-2), zeta = e^(-i beta) z^+ t for T = (t,1) and
Z = (z, e^(-i beta)).  Needs Python with NumPy and SciPy.
"""
import math
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(1510); n_ok = n_all = 0
def check(name, ok, note=''):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok); print(('PASS  ' if ok else 'FAIL  ') + name + (('  [' + note + ']') if note else ''))
J = np.diag([1., 1, -1]); ip = lambda a, b: a.conj() @ J @ b
def vec(n): v = rng.normal(size=n) + 1j * rng.normal(size=n); return v / np.linalg.norm(v)
def lift(t): return np.append(t, 1) / math.sqrt(1 - np.linalg.norm(t)**2)                       # the unit reference vector over the point t of the ball
def ref(r): return lift(r * vec(2))
def dist(S, T): return math.acosh(max(1, abs(ip(S, T))))
def frame(T):                                                                                   # columns: an orthonormal basis of the plane orthogonal to T, then T
    B = []
    for e in np.eye(3)[:2]:
        v = e + T * ip(T, e)
        for b in B: v = v - b * ip(b, v)
        B.append(v / math.sqrt(ip(v, v).real))
    return np.stack(B + [T], 1)
def grid(n, m):                                                                                 # a quadrature on the sphere of lifts
    x, w = np.polynomial.legendre.leggauss(n); x = (x + 1) / 2; w = w / 2; a = 2 * np.pi * np.arange(m) / m
    X, A, B = np.meshgrid(x, a, a, indexing='ij')
    return np.stack([np.sqrt(X) * np.exp(1j * A), np.sqrt(1 - X) * np.exp(1j * B)], -1).reshape(-1, 2), (np.broadcast_to(w[:, None, None], X.shape) / m**2).reshape(-1)
def share(W, T): return abs(W.conj() @ T[:2] - T[2])**(-4.)                                      # |<Z,T>|^(-4) at the null lines (w,1), for a unit vector T

print('A. Not at a date')
def einstein(g, d, dd):                                                                         # G_{ab} at a point from g, d[c,a,b] = d_c g_ab and dd[c,e,a,b] = d_c d_e g_ab
    gi = np.linalg.inv(g); low = lambda q: .5 * (np.einsum('...bac->...abc', q) + np.einsum('...cab->...abc', q) - q)
    G = np.einsum('ae,ebc->abc', gi, low(d)); dgi = -np.einsum('ab,cbe,ef->caf', gi, d, gi)
    dG = np.einsum('xae,ebc->xabc', dgi, low(d)) + np.einsum('ae,xebc->xabc', gi, low(dd))      # dG[x,a,b,c] = d_x Gamma^a_{bc}
    R = np.einsum('aabc->bc', dG) - np.einsum('caba->bc', dG) + np.einsum('aae,ebc->bc', G, G) - np.einsum('ace,eba->bc', G, G)
    return R - .5 * g * np.sum(gi * R)
sym = lambda q: q + np.swapaxes(q, -1, -2); m0 = 0; m1 = 9
for _ in range(200):
    g = np.diag([-1., 1, 1, 1]) + .075 * sym(rng.normal(size=(4, 4))); d = sym(rng.normal(size=(4, 4, 4))); dd = sym(rng.normal(size=(4,) * 4)); dd = dd + dd.transpose(1, 0, 2, 3)
    d2 = dd.copy(); d2[0, 0] += sym(rng.normal(size=(4, 4))); D = np.linalg.inv(g) @ (einstein(g, d, d2) - einstein(g, d, dd)); m0 = max(m0, abs(D[0]).max()); m1 = min(m1, abs(D[1:, 1:]).max())
check('what crosses a surface, G^0_a, does not change with the second derivatives across it, while the rest does', m0 < 1e-9 and m1 > .1, '%.0e against at least %.2f' % (m0, m1))
dd = np.zeros((4,) * 4); dd[1, 1, 2, 2] = dd[1, 1, 3, 3] = dd[2, 2, 3, 3] = -2.                  # -dt^2 + dc^2 + sin^2 c (dh^2 + sin^2 h dk^2) at c = h = pi/2
check('(the tensor is right: the closed static universe of radius one has G = diag(3,-1,-1,-1))', np.allclose(einstein(np.diag([-1., 1, 1, 1]), np.zeros((4,) * 3), dd), np.diag([3., -1, -1, -1])))
m = 0
for r in (.2, .5, .8):
    d = np.arange(6000); q = (d + 1) * r**(2. * d); m = max(m, abs((q * (d + 1)).sum() / q.sum() / math.cosh(2 * math.atanh(r)) - 1))
check('the quantum of |T> has the energy cosh 2r for the clock of T_0, in units of that of |T_0>', m < 1e-9, '%.0e' % m)

print('B. The whole')
m = 0; W, dW = grid(28, 32); f = lambda T, s: (1 - (W.conj() @ T[:2]) / T[2] * np.exp(-1j * s))**(-2.) / T[2].real**2     # |T> at the date s
for _ in range(6):
    S, T = ref(rng.uniform(.1, .6)), ref(rng.uniform(.1, .6)); o = [(f(S, s).conj() * f(T, s) * dW).sum() for s in (0, 1.1, 4.)]; m = max(m, abs(o[1] - o[0]), abs(o[2] - o[0]), abs(abs(o[0]) - abs(ip(S, T))**(-2.)))
check('the overlap of |S> and |T> is the same at every date, of size |<S,T>|^(-2)', m < 1e-8, '%.0e' % m)
m = np.zeros(4)
for _ in range(300):
    T = ref(rng.uniform(.05, .9)); F = frame(T); a, b = vec(2), vec(2); s, t = rng.uniform(0, 6, 2)
    Z = F @ np.append(a, np.exp(-1j * s)); Y = F @ np.append(b, np.exp(-1j * t))                # two events of the closed universe of T
    U = lambda v: np.stack([v, [-v[1].conj(), v[0].conj()]], 1); K = np.zeros((3, 3), complex); K[:2, :2] = U(b) @ U(a).conj().T; K[2, 2] = np.exp(-1j * (t - s)); g = F @ K @ np.linalg.inv(F)
    m = np.maximum(m, [abs(g.conj().T @ J @ g - J).max(), abs(g @ Z - Y).max(), abs(abs(ip(T, g @ T)) - 1), abs(abs(ip(Z, T)) - 1)])
check('a motion that keeps the line of T takes any event of its closed universe to any other, and |A(Z,T)| = 1 at all of them', m.max() < 1e-9, '%.0e' % m.max())
m = 0; e = 9
for _ in range(20):
    r = rng.uniform(.1, .6); T = ref(r); m = max(m, abs((share(W, T) * dW).sum() - 1))
    for s in rng.uniform(0, 6, 5):
        at = lambda z: abs(ip(np.append(z, np.exp(-1j * s)), T))**(-4.); top = at(np.exp(-1j * s) * T[:2] / np.linalg.norm(T[:2])); e = min(e, top - max(at(vec(2)) for _ in range(200))); m = max(m, abs(top / math.exp(4 * math.atanh(r)) - 1))
check('for a reference at the distance r it has at every date one likeliest place, e^{4r} times the mean', m < 1e-6 and e > 0, '%.0e' % m)

print('C. A list')
low = 1
for n in (2, 5, 12, 30):
    L = [ref(rng.uniform(0, .85)) for _ in range(n)]; low = min(low, np.linalg.eigvalsh(np.array([[abs(ip(a, b))**(-4.) for b in L] for a in L]))[0])
check('the projections on the states of 30 random references are linearly independent, so two different finite lists are two different mixtures', low > 1e-9, 'least eigenvalue %.1e' % low)
def state(t, D): return np.array([math.sqrt((d + 1) * math.comb(d, a)) * t[0]**a * t[1]**(d - a) for d in range(D + 1) for a in range(d + 1)]) * (1 - np.linalg.norm(t)**2)   # |T> in the orthonormal monomials up to the degree D
D = 40; idx = {q: k for k, q in enumerate((a, d - a) for d in range(D + 1) for a in range(d + 1))}
def lower(j):                                                                                   # takes |T> to t_j |T>, up to the cut at the degree D
    M = np.zeros((len(idx),) * 2)
    for (a, b), i in idx.items():
        q = (a + 1, b) if j == 0 else (a, b + 1)
        if q in idx: M[i, idx[q]] = math.sqrt((a + b + 1) * math.comb(a + b, a) / ((a + b + 2) * math.comb(a + b + 1, q[0])))
    return M
M1, M2 = lower(0), lower(1); err = 0
for n in (2, 3, 5):
    L = [rng.uniform(.1, .6) * vec(2) for _ in range(n)]; p = rng.dirichlet(np.ones(n) * 3); rho = sum(q * np.outer(state(t, D), state(t, D).conj()) for q, t in zip(p, L))
    w, U = np.linalg.eigh(rho); V, w = U[:, -n:], w[-n:]; c = rng.normal(size=2); X = np.linalg.eig(V.conj().T @ (c[0] * M1 + c[1] * M2) @ V)[1]; Xi = np.linalg.inv(X)
    for t in np.stack([np.diag(Xi @ V.conj().T @ M @ V @ X) for M in (M1, M2)], 1):             # the references, read off the mixture alone, and their chances
        k = V.conj().T @ state(t, D); q = 1 / (k.conj() @ (k / w)).real; i = np.argmin([np.linalg.norm(t - s) for s in L]); err = max(err, np.linalg.norm(t - L[i]), abs(q - p[i]))
check('from the mixture alone the references and their chances come back, for lists of 2, 3 and 5', err < 1e-6, 'largest error %.0e' % err)
D = 9; W2, dW2 = grid(14, 24); err = 0
for eps in (.3, .7, 1.5):
    r = math.exp(-eps); S = np.stack([state(r * w, D) for w in W2]); heat = np.concatenate([[(1 - r * r)**2 * r**(2 * d)] * (d + 1) for d in range(D + 1)])
    err = max(err, abs((S.T * dW2) @ S.conj() - np.diag(heat)).max(), abs((1 + r * r) / (1 - r * r) - 1 / math.tanh(eps)), abs(math.cosh(2 * math.atanh(r)) - 1 / math.tanh(eps)))
check('the heat e^{-2 eps E} of one quantum is the even mixture of all |T> at the distance r, tanh r = e^{-eps}, with the mean energy coth eps = cosh 2r', err < 1e-10, '%.0e' % err)

print('D. No place for the mean')
def odd(mean, T, W, dW):                                                                        # half the total variation between the mean chance and its image under the reflection at T
    Z = np.c_[W, np.ones(len(W))]; Y = -Z - 2 * np.outer(Z @ (J @ T.conj()), T); return .5 * (abs(mean(W) - abs(Y[:, 2])**(-4.) * mean(Y[:, :2] / Y[:, 2:])) * dW).sum()
def of(x): t = np.array([x[0] + 1j * x[1], x[2] + 1j * x[3]]); q = np.linalg.norm(t); return lift(t * (math.tanh(q) / q if q > 1e-12 else 1))
T1, T2 = ref(.6), ref(.6)
while abs(ip(T1, T2)) < 1.6: T2 = ref(.6)
ph = ip(T1, T2); T2 = T2 * (-abs(ph) / ph); mid = T1 + T2; mid = mid / math.sqrt(-ip(mid, mid).real); A = grid(16, 22); B = grid(30, 40); least = {}
for p in (.5, .6, .8):
    mean = lambda w: p * share(w, T1) + (1 - p) * share(w, T2)
    x = min((minimize(lambda x: odd(mean, of(x), *A), s, method='Nelder-Mead', options=dict(maxiter=900, xatol=1e-7, fatol=1e-10)) for s in [np.zeros(4)] + [rng.normal(size=4) * .3 for _ in range(4)]), key=lambda r: r.fun).x
    least[p] = (odd(mean, of(x), *B), dist(of(x), mid), odd(mean, mid, *B))
check('two states with equal chances: the mean is even at the reference halfway between them, and the search finds no other', least[.5][2] < 1e-9 and least[.5][1] < 1e-3, 'odd part %.0e there; the search ends at the distance %.0e from it' % (least[.5][2], least[.5][1]))
check('with unequal chances it is even at no reference', min(least[.6][0], least[.8][0]) > .01, 'least odd part %.3f for 0.6 and %.3f for 0.8, at the distance %.2f of the two' % (least[.6][0], least[.8][0], dist(T1, T2)))
f = lambda w: 1 + 2 * w[..., 0] - 3j * w[..., 1] + w[..., 0] * w[..., 1] - .5 * w[..., 1]**3; T = ref(.6); W3, dW3 = grid(40, 44); e = abs((f(W3) * share(W3, T) * dW3).sum() - f(T[:2] / T[2]))
check('the mean of a polynomial in the lift over the chance of |T> is its value at T', e < 1e-6, '%.0e' % e)
sh = sum(a * share(W2[::7], lift(.5 * v)) for v, a in zip(*grid(12, 20)))
check('a whole shell about T_0 has the even mean of |T_0> itself, so that (d) is for finite lists', abs(sh - 1).max() < 1e-3, '%.0e' % abs(sh - 1).max())

print('E. The size of the mistake')
def S3(): v = rng.normal(size=4); return v / np.linalg.norm(v)
G = lambda x, y: 1 / np.linalg.norm(x - y); mass = lambda P, X: sum(2 * P[i] * P[j] * G(X[i], X[j]) for i in range(len(P)) for j in range(len(P)) if i != j); m = 0
for _ in range(200):
    n = rng.integers(1, 6); X = [S3() for _ in range(n)]; P = list(rng.uniform(.1, 2, n)); x, y = S3(), S3(); p = rng.uniform(.1, 2); q = rng.uniform()
    a = mass(P + [q * p, (1 - q) * p], X + [x, y]); b = q * mass(P + [p], X + [x]) + (1 - q) * mass(P + [p], X + [y]); m = max(m, abs(a - b - 4 * q * (1 - q) * p * p * G(x, y)) / a)
check("the leaf with the mean of the two psi has the mean of the two masses and 4q(1-q)p^2 G(x,x') more", m < 1e-12, '%.0e' % m)

print('F. When the mean will do')
r = math.exp(-.4); o = []; lean = abs((W[:, :, None] * (share(W, T) * dW)[:, None, None]).sum(0)[:, 0] - T[:2] / T[2]).max()
for N in (1, 100, 10000): t = rng.normal(size=(400, N, 4)); t *= r / np.linalg.norm(t, axis=2, keepdims=True); o.append(math.sqrt((np.linalg.norm(t.mean(1), axis=1)**2).mean() * N) / r)
check('the mean lift of |T> is t, of size tanh r; for the heat of N quanta it is e^{-eps}/sqrt(N), in the root mean square over the list', lean < 1e-6 and max(abs(x - 1) for x in o) < .06, ', '.join('%.3f' % x for x in o) + ' of it for N = 1, 100, 10000')
print('%d of %d checks passed' % (n_ok, n_all))
