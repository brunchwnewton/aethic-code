#!/usr/bin/env python3
"""r520_round1509.py -- checks for round R1509 (December 29, 2026).

Paper I, Subsection 6.4: the step as one matrix, its clock and its momentum; the amplitude of a step that the rule for
stops without a record leaves, its chances and its mean over all axes.  Paper I, Section 8: the chance and the action of
a leaf.  Paper II: the propagators of all helicities as means over the axes, and three counts of names.  The paper on
records, Section 8: what a record leaves of the sum over all places, and what gravity counts of it.

The matrix of the step, the four axes, the momentum, the wider range and the counts of names are ChatGPT's (its review
of R1508); they are checked anew here.  Needs Python with NumPy.
"""
import math
from fractions import Fraction as Fr
import numpy as np
rng = np.random.default_rng(1509); n_ok = n_all = 0
def check(name, ok, note=''):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok); print(('PASS  ' if ok else 'FAIL  ') + name + (('  [' + note + ']') if note else ''))
sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex); one = np.eye(2); J = np.diag([1., 1, -1])
dot = lambda v: np.tensordot(v, sig, 1)
def sph(): v = rng.normal(size=3); return v / np.linalg.norm(v)
def su2(): v = rng.normal(size=4); v /= np.linalg.norm(v); return v[0] * one + 1j * dot(v[1:])
def turn(e, a): return math.cos(a) * one + 1j * math.sin(a) * dot(e)
def spinor(n): return np.linalg.eigh(dot(n))[1][:, 1]                          # the unit spinor along n
def fun(f, H): w, U = np.linalg.eigh(H); return U @ np.diag(f(w)) @ U.conj().T  # a function of a Hermitian matrix
ip = lambda a, b: a.conj() @ J @ b

print('A. The step as one matrix D = b - c e.sigma')
def pair(A, B, n): v = spinor(n); return np.vdot(A[0] @ v, B[0] @ v) - np.exp(1j * (A[1] - B[1]))   # <Z_A, Z_B> with the common phase about n
Th = lambda A, B, n: np.angle(-1j * pair(A, B, n))
err = np.zeros(6)
for _ in range(2000):
    c = rng.uniform(.02, math.pi - .02); b = rng.uniform(c + 5e-3, 2 * math.pi - c - 5e-3); e = sph(); q = su2(); t0 = rng.uniform(0, 6); A, B = (q, t0), (q @ turn(e, c), t0 + b)
    D = b * one - c * dot(e); C = fun(lambda w: 1 / np.tan(w / 2), D); l = math.sqrt(b * b - c * c)
    n = sph(); v = spinor(n); r = -1 / math.tan(Th(A, B, n)); err[0] = max(err[0], abs(r - (v.conj() @ C @ v).real) / (1 + abs(r)))
    N = [sph() for _ in range(4)]; R = np.c_[np.ones(4), N]
    if np.linalg.cond(R) < 50:                                                 # four axes in general position give the step
        x = np.linalg.solve(R, [-1 / math.tan(Th(A, B, m)) for m in N]); D2 = fun(lambda w: 2 * np.arctan2(1, w), x[0] * one + dot(x[1:])); err[1] = max(err[1], abs(D2 - D).max() / (1 + abs(C).max()))
    err[2] = max(err[2], abs(np.linalg.det(D).real - l * l), abs(4 * Th(A, B, e) * Th(A, B, -e) - l * l))
    m = rng.uniform(.2, 3); P = m * l * np.linalg.inv(D); F = lambda Q: -.5 * np.trace(Q @ D).real
    err[3] = max(err[3], abs(np.linalg.det(P).real - m * m), abs(F(P) + m * l))
    g = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); g /= np.sqrt(np.linalg.det(g)); err[4] = max(err[4], F(m * g @ g.conj().T) + m * l)
    k = m * math.sqrt(Th(A, B, -e) / Th(A, B, e)); err[5] = max(err[5], abs(k * Th(A, B, e) + m * m / k * Th(A, B, -e) + m * l))
check('-cot Theta_n = v_n^+ cot(D/2) v_n for every axis n, and four axes give D', err[0] < 1e-9 and err[1] < 1e-8, '%.0e, %.0e' % (err[0], err[1]))
check('det D = l^2 = 4 Theta_e Theta_{-e} for every step with c < b < 2 pi - c', err[2] < 1e-9, '%.0e' % err[2])
check('the largest value of -tr(PD)/2 over all P > 0 with det P = m^2 is -m l, at P = m l D^{-1}', err[3] < 1e-9 and err[4] < 1e-9, '%.0e; no random P above it' % err[3])
check('it is the largest value over k > 0 of k Theta_e + (m^2/k) Theta_{-e}', err[5] < 1e-9, '%.0e' % err[5])

print('B. The amplitude of a step')
x, wx = np.polynomial.legendre.leggauss(56); x = (x + 1) / 2; wx = wx / 2; a = 2 * np.pi * np.arange(60) / 60
XX, AA, BB = np.meshgrid(x, a, a, indexing='ij'); W = np.stack([np.sqrt(XX) * np.exp(1j * AA), np.sqrt(1 - XX) * np.exp(1j * BB)], -1).reshape(-1, 2); dW = (np.broadcast_to(wx[:, None, None], XX.shape) / 3600).reshape(-1)
z0, z1 = su2()[:, 0], su2()[:, 0]; ta, tb, eps = .3, 1.7, .4; res = {}
for p in (1, 1.5, 2, 2.5, 3):
    f = lambda s: (1 - s)**(-p)
    res[p] = max(abs((f(np.exp(-1j * (tb - t) - eps) * (W @ z1.conj())) * f(np.exp(-1j * (t - ta) - eps) * (W.conj() @ z0)) * dW).sum() / f(np.exp(-1j * (tb - ta) - 2 * eps) * (z1.conj() @ z0)) - 1) for t in (.5, 1., 1.4))
check('the sum over all places of a stop is the direct step for the inverse square of the pairing, whatever the date of the stop, and for no other power tried', res[2] < 1e-12 and min(res[p] for p in res if p != 2) > 1e-2, ', '.join('%s: %.1e' % (p, res[p]) for p in res))
m = 0
for d in range(6):
    for d2 in range(6): m = max(m, abs(((W @ z1.conj())**d * (W.conj() @ z0)**d2 * dW).sum() - (d == d2) * (z1.conj() @ z0)**d / (d + 1)))
check('the mean of (z\'^+ w)^d (w^+ z)^d2 over the places w is (z\'^+ z)^d/(d+1) for d2 = d and 0 else', m < 1e-12, '%.0e' % m)
def event(): v = rng.normal(size=4); z = v[:2] + 1j * v[2:]; return z / np.linalg.norm(z), rng.uniform(0, 6)
vec = lambda E: np.r_[E[0], np.exp(-1j * E[1])]; Am = lambda E1, E0: (1 - np.exp(-1j * (E1[1] - E0[1])) * (E1[0].conj() @ E0[0]))**(-2)
m = m2 = 0
for N in (2, 3, 4, 5):
    for _ in range(300):
        E = [event() for _ in range(N)]; P = 1; M = np.eye(3)
        for i in range(N): P *= Am(E[i], E[(i + 1) % N]); M = M @ np.outer(vec(E[i]), vec(E[i]).conj()) @ J
        m = max(m, abs(P * np.trace(M)**2 - 1))
for _ in range(2000):
    A, B, C = event(), event(), event(); T = ip(vec(A), vec(B)) * ip(vec(B), vec(C)) * ip(vec(C), vec(A)); m2 = max(m2, abs(np.exp(1j * np.angle(Am(C, B) * Am(B, A) / Am(C, A))) + np.exp(2j * np.angle(-1j * T))))
check('around a closed chain of 2 to 5 events the product of the amplitudes is tr(X_1 ... X_N)^{-2}', m < 1e-10, '%.0e' % m)
check('a stop that is kept turns the amplitude by twice the angle b of the three events, and half a turn', m2 < 1e-10, '%.0e' % m2)
t = su2()[:, 0] * .6; T = np.r_[t, 1] / .8; m = m2 = 0
for b in (0, .7, 2.9):
    Aw = (1 - np.exp(-1j * b) * (W.conj() @ t))**(-2); sh = abs(Aw)**2 * .64**2; m = max(m, abs((sh * dW).sum() - 1)); m2 = max(m2, abs(sh * abs(np.c_[W, np.full(len(W), np.exp(-1j * b))] @ (J @ T.conj()))**4 - 1).max())
check('the shares |A(W,T)|^2/A(T,T) of the places have the sum one at every date and are |<T,W>|^{-4}, the even count of the events of T', m < 1e-10 and m2 < 1e-10, '%.0e, %.0e' % (m, m2))
cs, wc = np.polynomial.legendre.leggauss(80); ph = 2 * np.pi * np.arange(80) / 80; CS, PH = np.meshgrid(cs, ph, indexing='ij'); V = np.stack([np.sqrt((1 + CS) / 2), np.sqrt((1 - CS) / 2) * np.exp(1j * PH)], -1).reshape(-1, 2); dn = np.repeat(wc / 2, 80) / 80
quad = lambda M: np.einsum('ni,ij,nj->n', V.conj(), M, V); m = m2 = m3 = 0
for _ in range(40):
    c = rng.uniform(.1, 3); b = rng.uniform(.1, 6); e = sph(); q = su2(); q2 = q @ turn(e, c); u = np.exp(-1j * b - .3); M = one - u * q2.conj().T @ q; mean = (quad(M)**(-2.) * dn).sum()
    m = max(m, abs(mean * np.linalg.det(M) - 1)); m2 = max(m2, abs(np.linalg.det(M) - (1 - 2 * u * math.cos(c) + u * u))); m3 = max(m3, abs(mean * u - 1 / (1 / u + u - 2 * math.cos(c))))
check('the mean over all axes is 1/det(1 - e^{-iD}), and e^{-ib} times it is 1/2(cos b - cos c)', max(m, m2, m3) < 1e-9, '%.0e' % max(m, m2, m3))
lam = rng.normal(size=2) + 1j * rng.normal(size=2) + 3; check('with two eigenvalues this is Feynman\'s formula for two denominators', abs(((wc / 2) * ((1 + cs) / 2 * lam[0] + (1 - cs) / 2 * lam[1])**(-2.)).sum() * lam.prod() - 1) < 1e-12)
D = .9 * one - .4 * dot(sph()); g = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); g /= np.sqrt(np.linalg.det(g)); r = {p: abs((quad(g @ D @ g.conj().T)**(-p + 0j) * dn).sum() / (quad(D)**(-p + 0j) * dn).sum()) for p in (1, 1.5, 2, 2.5, 3)}
check('the even mean of the inverse square of v^+ D v is the same for a moving observer, and of no other power tried', abs(r[2] - 1) < 1e-8 and min(abs(r[p] - 1) for p in r if p != 2) > 1e-3, ', '.join('%s: %.3f' % (p, r[p]) for p in r))
m = 0
for d in range(8):
    c = rng.uniform(.1, 3); m = max(m, abs(((d + 1) * quad(turn(sph(), c))**d * dn).sum() - math.sin((d + 1) * c) / math.sin(c)))
check('level d of the mean is sin((d+1)c)/sin c, the projector on its (d+1)^2 waves divided by d+1: the weight 1/2E', m < 1e-10, '%.0e' % m)
def comm(c, chi, b, e=1e-2): G = lambda s: np.exp(-1j * c * (s * b - 1j * e)) / (1 - 2 * np.exp(-1j * (s * b - 1j * e)) * math.cos(chi) + np.exp(-2j * (s * b - 1j * e))); return abs(G(1) - G(-1))
v = [comm(c, 2., .8, 1e-7) for c in (0, .5, 1, 1.5, 2)]
check('two events that no light joins commute only with the factor e^{-icb}, c = 1', v[2] < 1e-5 and min(v[:2] + v[3:]) > .1, ', '.join('%.2f' % s for s in v))
def G4(c, b, n=60, e=.5): d = np.arange(n) + 1; return (np.exp(-1j * d * b - e * d) * np.sin(d * c) / math.sin(c)).sum() / (4 * np.pi**2)
c = 1.1; d = np.arange(60) + 1; lhs = (2 * d * (np.exp(-1j * d * 1.3 - .5 * d) / (4 * np.pi**2)) * (1 / (4 * np.pi**2)) * 2 * np.pi**2 * np.sin(d * c) / math.sin(c) / d).sum()
check('the mean composes with i d/db acting to both sides, as relativistic propagators do', abs(lhs - G4(c, 1.3)) < 1e-14)

print('C. Every helicity')
def symp(M, k):                                                               # the symmetric power of a matrix as a tensor of k factors
    T = np.ones((1, 1)); [T := np.kron(T, M) for _ in range(k)]; return T
def proj(k):                                                                  # the projector on the symmetric tensors
    from itertools import permutations
    n = 2**k; P = np.zeros((n, n)); idx = [np.unravel_index(i, (2,) * k) for i in range(n)]
    for s in permutations(range(k)):
        for i, t in enumerate(idx): P[np.ravel_multi_index(tuple(t[j] for j in s), (2,) * k), i] += 1 / math.factorial(k)
    return P
m = 0
for k in (1, 2, 3, 4):
    M = one - .7 * np.exp(-.9j) * su2(); vv = np.einsum('ni,nj->nij', V, V.conj()); T = np.zeros((2**k,) * 2, complex); q = quad(M)**(-k - 2.) * dn
    vk = V
    for _ in range(k - 1): vk = np.einsum('ni,nj->nij', vk, V).reshape(len(V), -1)
    T = np.einsum('n,ni,nj->ij', q, vk, vk.conj()); R = proj(k) @ symp(np.linalg.inv(M), k) @ proj(k) / ((k + 1) * np.linalg.det(M)); m = max(m, abs(T - R).max() / abs(R).max())
check('the mean of (v v^+)^{2s} (v^+ M v)^{-2s-2} is Sym^{2s}(M^{-1})/((2s+1) det M) for s = 1/2, 1, 3/2, 2', m < 1e-8, '%.0e' % m)
def field(k, b, Q):                                                           # e^{-i(s+1)b} Sym^{2s}(M^{-1})/det M with M = 1 - e^{-ib} Q, first index at the arrival
    M = one - np.exp(-1j * b) * Q; S = np.linalg.inv(M); S = S if k == 1 else proj(k) @ symp(S, k) @ proj(k); return np.exp(-1j * (k / 2 + 1) * b) * S / np.linalg.det(M)
h = 1e-4; m = 0
for k, c0 in ((1, 1.5), (2, 2.)):
    Q = su2(); b = 1.1 - .4j; dt = (field(k, b + h, Q) - field(k, b - h, Q)) / (2 * h); H = c0 * field(k, b, Q)
    for i in range(3): H = H - 1j * np.kron(sig[i], np.eye(2**(k - 1))) @ (field(k, b, Q @ turn(np.eye(3)[i], h)) - field(k, b, Q @ turn(np.eye(3)[i], -h))) / (2 * h)
    m = max(m, abs(1j * dt - H).max() / abs(H).max())
check('it solves Weyl\'s equation for s = 1/2, and the same equation in one index with the constant 2 for light', m < 1e-5, '%.0e' % m)

print('D. The chance and the action of a leaf')
def su21():                                                                   # a random element of SU(2,1)
    A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); A = A - J @ A.conj().T @ J; A = .35 * (A - np.trace(A) / 3 * np.eye(3)); T = np.eye(3, dtype=complex); S = T.copy()
    for i in range(1, 60): S = S @ A / i; T = T + S
    return T
m = m2 = 0
for _ in range(60):
    g = su21(); T = g[:, 2]; gi = np.linalg.inv(g); z = event()[0]; f = lambda y: (lambda s: s[:2] / s[2])(gi @ np.r_[y, 1]); fr = [1j * z, np.array([-z[1].conj(), z[0].conj()])]; fr.append(1j * fr[1]); y0 = f(z); f0 = [1j * y0, np.array([-y0[1].conj(), y0[0].conj()])]; f0.append(1j * f0[1])
    dz = [(f(z + 1e-6 * u) - f(z - 1e-6 * u)) / 2e-6 for u in fr]; Jm = np.array([[(w.conj() @ d_).real for d_ in dz] for w in f0]); m = max(m, abs(abs(np.linalg.det(Jm)) * abs(ip(T, np.r_[z, 1]))**4 - 1))
check('the leaf of T magnifies the volume at a null line by the chance |<T,Z>|^{-4} of the event for the source T', m < 1e-6, '%.0e' % m)
g = su21(); T = g[:, 2]; Z = [np.r_[event()[0], 1] for _ in range(7)]; mass = .37
JT = -sum(mass * math.log(abs(ip(T, z))**(-4)) / 3 for z in Z); lp = sum(math.log(abs(ip(T, z))**(-4)) for z in Z); F = sum(math.log(abs(ip(T, z))**2) for z in Z) / 7
check('with the mass m for each record the action J of a leaf is m/3 times minus the logarithm of the chance: (2/3) M F(T) = -(m/3) log p', abs(JT + mass / 3 * lp) < 1e-12 and abs(JT - 2 / 3 * 7 * mass * F) < 1e-12)

print('E. What pruning leaves')
f = lambda y, s: (1 - y @ s.conj())**(-2.); n2 = lambda h: (abs(h)**2 * dW).sum(); DEG = 10; idx = [(d - k, k) for d in range(DEG + 1) for k in range(d + 1)]
mono = lambda z: np.stack([z[..., 0]**i * z[..., 1]**j * math.sqrt(math.factorial(i + j + 1) / (math.factorial(i) * math.factorial(j))) for i, j in idx], -1); B0 = mono(W)
check('no record: the sum over all places of |W><W| is the identity (degrees up to %d)' % DEG, abs((B0.conj().T * dW) @ B0 - np.eye(len(idx))).max() < 1e-12)
def su21s(s):                                                                 # a small move of the reference
    A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); A = A - J @ A.conj().T @ J; A = s * (A - np.trace(A) / 3 * np.eye(3)); T = np.eye(3, dtype=complex); S = T.copy()
    for i in range(1, 60): S = S @ A / i; T = T + S
    return T
g = su21s(.15); ZZ = np.c_[W, np.ones(len(W))] @ np.linalg.inv(g).T; t = np.array([.2 + .1j, -.15j]); U = ZZ[:, 2]**(-2.) * f(ZZ[:, :2] / ZZ[:, 2:], t); gT = g @ np.r_[t, 1]; F2 = f(W, gT[:2] / gT[2])
check('a change of reference keeps the norm and takes the amplitude from T to that from gT', abs(n2(U) / n2(f(W, t)) - 1) < 1e-9 and abs(abs((U.conj() * F2 * dW).sum())**2 / (n2(U) * n2(F2)) - 1) < 1e-9)
u1, u2 = (np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))[0] for _ in range(2)); rk = []
for d in range(5):
    s = [i for i, q in enumerate(idx) if sum(q) == d]; Ms = [((B0.conj().T * dW) @ mono(W @ u.T))[np.ix_(s, s)] for u in (u1, u2)]; words = [np.eye(d + 1, dtype=complex)]
    for _ in range(8): words += [M @ w for w in words[-60:] for M in Ms]
    rk.append(int(np.linalg.matrix_rank(np.array([w.reshape(-1) for w in words[:900]]), tol=1e-8)))
check('the motions that keep a reference act on each degree d without a smaller part, so only d = 0, the amplitude from that reference, is a single term that they keep', rk == [(d + 1)**2 for d in range(5)], 'dimensions %s' % rk)
S, T = su21s(.25)[:, 2], su21s(.25)[:, 2]; s_, t_ = S[:2] / S[2], T[:2] / T[2]
check('a node at T leaves of the norm of a quantum from S the share |<S,T>|^{-4}', abs(abs((f(W, s_).conj() * f(W, t_) * dW).sum())**2 / (n2(f(W, s_)) * n2(f(W, t_))) - abs(ip(S, T))**(-4)) < 1e-9, '%.6f' % abs(ip(S, T))**(-4))
m = 0
for eps in (.1, .5, 2.):
    d = np.arange(3000); q = (d + 1) * np.exp(-2 * eps * d); r = math.atanh(math.exp(-eps)); m = max(m, abs((q * (d + 1.5)).sum() / q.sum() - math.cosh(2 * r) - .5))
check('a date blurred by eps puts the reference at the distance r, tanh r = e^{-eps}, and a quantum of spin 1/2 from it has the mean energy cosh 2r + 1/2', m < 1e-8, '%.0e' % m)
check('two bodies at one time: the square of their weight G = 1/2sin(c/2) is the mean over all axes of the amplitude of the step between them', max(abs((1 / (2 * math.sin(c / 2)))**2 - (quad(one - turn(sph(), c))**(-2.) * dn).sum().real) * (2 * math.sin(c / 2))**2 for c in (1.2, 2., 3.)) < 1e-6)

print('F. Names')
fam = [(Fr(1, 2), Fr(0), 1), (Fr(-1, 2), Fr(-1), 1), (Fr(0), Fr(-1), 1), (Fr(0), Fr(0), 1), (Fr(1, 2), Fr(2, 3), 3), (Fr(-1, 2), Fr(-1, 3), 3), (Fr(0), Fr(2, 3), 3), (Fr(0), Fr(-1, 3), 3)]
cnt = lambda w: sum(w(n) * t * t for t, q, n in fam) / sum(w(n) * q * q for t, q, n in fam)
check('sin^2 is 1/4 over the states without a name, 3/8 over all states, 9/28 with one state for each set of names', (cnt(lambda n: int(n == 1)), cnt(lambda n: n), cnt(lambda n: 1)) == (Fr(1, 4), Fr(3, 8), Fr(9, 28)))
rho = np.eye(3) / 3; U = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))[0]
check('a quark with all names alike shows none and still counts: the state 1/3 is unchanged by every change of names, and <Q^2> = 4/9 for an up quark', np.allclose(U @ rho @ U.conj().T, rho) and Fr(2, 3)**2 == Fr(4, 9))
print('%d of %d checks passed' % (n_ok, n_all))
