"""Checks for active_network, Section 9 (Back to active space). NumPy and SymPy, a few seconds.
Tags: (a) the mass term of the links is the density of the bodies, (b) the masses as sums over links, (c) one object behind both,
(d) every observer and spacetime, (e) the propagator of a body itself, (f) events and observers from all views together."""
import itertools
import math
import numpy as np
import sympy as sp

rng = np.random.default_rng(7); OK = []


def report(tag, text, good):
    OK.append(bool(good)); print('  %s (%s) %s' % ('ok  ' if good else 'FAIL', tag, text))


def places(n):
    x = rng.normal(size=(n, 4)); return x/np.linalg.norm(x, axis=1)[:, None]


def chord(x, y=None):
    c = np.linalg.norm(x[:, None] - (x if y is None else y)[None], axis=2)
    if y is None: np.fill_diagonal(c, np.inf)
    return 1/c


print('(a) the mass term of the links')
c = sp.symbols('chi', positive=True)
psi = sp.Rational(3, 2) + sp.Rational(3, 10)*sp.cos(c) + sp.Rational(1, 20)*sp.cos(2*c)
lap = lambda q: sp.diff(sp.sin(c)**2*sp.diff(q, c), c)/sp.sin(c)**2
laph = lambda q: sp.diff(psi**2*sp.sin(c)**2*sp.diff(q, c), c)/(psi**6*sp.sin(c)**2)
Rh = psi**-5*(-8*lap(psi) + 6*psi)
F = sp.exp(sp.cos(c))*(2 + sp.sin(c)**2)
bad = (-laph(F/psi) + Rh/8*(F/psi)) - psi**-5*(-lap(F) + sp.Rational(3, 4)*F)
bad = max(abs(float(bad.subs(c, v))) for v in (.4, 1.1, 2.3, 2.9))
report('a1', 'the propagator of the round leaf, carried to the space of the bodies, has there the mass term R/8: %.0e' % bad, bad < 1e-12)
t, w = np.polynomial.legendre.leggauss(200); t, w = (t + 1)*np.pi/2, w*np.pi/2
dens = sp.lambdify(c, (-8*lap(psi) + 6*psi)/(32*sp.pi)); fpsi = sp.lambdify(c, psi); fR = sp.lambdify(c, Rh*psi**6)
shell = 4*np.pi*np.sin(t)**2*w; mass = (2*dens(t)*fpsi(t)*shell).sum(); term = (fR(t)/8*shell).sum()
report('a2', 'summed over the space it is 2 pi times the mass of all bodies: ratio over 2 pi %.12f' % (term/mass/2/np.pi), abs(term/mass/2/np.pi - 1) < 1e-10)

print('(b) the masses as sums over links')
n = 40; x = places(n); z = places(6); p = rng.uniform(.2, 3, n); g = chord(x); f = g@p; m = 2*p*f; Gh = g/np.outer(f, f)
gz = chord(z, x); fz = gz@p; s1, s2 = Gh@m, (gz/np.outer(fz, f))@m
bad = max(abs(s1 - 2).max(), abs(s2 - 2).max())
report('b1', 'masses times propagators add up to 2 at every body and at every empty place, 40 bodies: %.0e' % bad, bad < 1e-12)
pair = (np.outer(m, m)*Gh)[np.triu_indices(n, 1)].sum()
report('b2', 'the masses add up to the energies of all pairs: ratio %.12f' % (pair/m.sum()), abs(pair/m.sum() - 1) < 1e-12)
pp, pm = rng.uniform(.2, 3, n), rng.uniform(.2, 3, n); fp, fm = g@pp, g@pm; mp, mm = 2*pp*fm, 2*pm*fp
bad = max(abs((gz/np.outer(gz@pm, fp))@mm - 2).max(), abs((gz/np.outer(gz@pp, fm))@mp - 2).max())
report('b3', 'with charge the same holds for each kind of line end by itself: %.0e' % bad, bad < 1e-12)
X = 3*rng.normal(size=(n, 3)); d = np.linalg.norm(X[:, None] - X[None], axis=2); np.fill_diagonal(d, np.inf); f0 = 1 + (p/d).sum(1); m0 = 2*p*f0
bad = abs((1/d/np.outer(f0, f0))@m0 - (2 - 2/f0)).max()
report('b4', 'in open space the sum falls short of 2 by 2/psi, the share of the far boundary: %.0e' % bad, bad < 1e-12)

print('(c) one object')
q = np.linspace(1e-6, np.pi - 1e-6, 20001); h = q[1] - q[0]; mid = (q[1:] + q[:-1])/2
S = lambda u: (4*np.pi*(np.sin(mid)**2*(np.diff(u)/h)**2).sum()*h + 4*np.pi*np.trapezoid(np.sin(q)**2*.75*u**2, q))/(2*np.pi)
u0 = fpsi(q); v = np.cos(q) + .4; e = 1e-3
first = (S(u0*(1 + e*v)) - S(u0*(1 - e*v)))/(2*e); want = 4*np.pi*np.trapezoid(np.sin(q)**2*2*(2*dens(q)*u0)*v, q)
report('c1', 'the action is the mass of all bodies (%.6f and %.6f), and its first change with the scale is twice their density (%.6f and %.6f)' % (S(u0), mass, first, want), abs(S(u0)/mass - 1) < 1e-5 and abs(first/want - 1) < 1e-5)

print('(d) spacetime')
T, X1 = sp.symbols('T X1'); a = sp.Function('a')(T); k = 3; r = c
box0 = lambda q_: -sp.diff(q_, T, 2) + lap(q_)                                                  # static closed space, R = 6
boxa = lambda q_: (-sp.diff(a**2*sp.diff(q_, T), T) + a**2*lap(q_))/a**4
Ra = 6*(sp.diff(a, T, 2) + a)/a**3
U = sp.sin(T)*sp.cos(c) + T**2*sp.cos(2*c)
rest = sp.simplify((boxa(U/a) - Ra/6*U/a) - (box0(U) - U)/a**3)
report('d1', 'the wave propagator that respects changes of scale has the mass term R/6 in an expanding closed space: remainder %s' % rest, rest == 0)
bad = 0
for eta in (.5, 1.5, 2.5, 4., 5.5):                                                             # bodies of the density nd on the unit sphere, light paths with a change of sign at each focus
    y, wy = np.polynomial.legendre.leggauss(80); one = lambda lo, hi: ((hi - lo)/2*wy*4*np.pi*np.sin((hi + lo)/2 + (hi - lo)/2*y)).sum() if hi > lo else 0.
    nd = 3/(4*np.pi); total = nd*(one(0, min(eta, np.pi)) - (one(2*np.pi - eta, np.pi) if eta > np.pi else 0.))
    bad = max(bad, abs(total/3/(1 - np.cos(eta)) - 1))
report('d2', 'closed universe of dust: a third of the sum over the bodies on the light cone is the scale, at five times: %.0e' % bad, bad < 1e-12)

print('(e) the propagator of a body itself')
M = np.array([[0, .5, .3], [.5, 0, .7], [.3, .7, 0]]); tt = 1.3; pairs = [(i, j) for i in range(3) for j in range(3) if i != j]; total = 1
for i, j in pairs: total = total*sum((-1j*M[i, j]*tt)**N/math.factorial(N) for N in range(30))
direct = np.prod(np.exp(-1j*M.sum(1)*tt)); bad = abs(total - direct)
low = sum(np.prod([(-1j*M[i, j]*.2)**N/math.factorial(N) for (i, j), N in zip(pairs, Ns)]) for Ns in itertools.product(range(7), repeat=6))
bad = max(bad, abs(low - np.prod(np.exp(-1j*M.sum(1)*.2))))
report('e1', 'the phases of all bodies are a sum over networks, -i for each relation: %.0e' % bad, bad < 1e-6)
s0 = np.eye(2); sg = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)]
Z = np.zeros((2, 2)); g0 = np.block([[Z, s0], [s0, Z]]); gi = [np.block([[Z, s], [-s, Z]]) for s in sg]
P = 2.0*g0 - sum(v_*g_ for v_, g_ in zip((.3, -.2, .4), gi)); mm_ = .6; inv = np.linalg.inv(P)
series = sum(np.linalg.matrix_power(inv*mm_, N) for N in range(80))@inv; bad = abs(series - np.linalg.inv(P - mm_*np.eye(4))).max()
half = np.diag([1, 1, -1, -1]); flips = abs(half@inv@half + inv).max()                          # a massless step keeps the half, the mass alone changes it
report('e2', "Dirac's propagator is the sum over massless steps with turns of weight m: %.0e; without turns the two halves do not meet: %.0e" % (bad, flips), bad < 1e-12 and flips < 1e-14)
print('(f) events and observers from all views together, C^{2,2}')
H = np.diag([1, 1, -1, -1]).astype(complex); ip = lambda a_, b_: a_.conj()@H@b_
unitary = lambda: np.linalg.qr(rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)))[0]
event = lambda: np.vstack([np.eye(2), unitary()])
rank = lambda A: int(np.linalg.matrix_rank(A, tol=1e-9))
real = lambda A: np.r_[A.real.ravel(), A.imag.ravel()]


def view():
    while True:
        e_ = rng.normal(size=4) + 1j*rng.normal(size=4)
        if ip(e_, e_).real > 0: return e_


bad, one = 0, True
for _ in range(200):
    L, e_ = event(), view(); fn = np.array([ip(e_, L[:, 0]), ip(e_, L[:, 1])]); Zl = L@np.array([-fn[1], fn[0]])
    one &= abs(fn).max() > 1e-6; bad = max(bad, abs(ip(Zl, Zl)), abs(ip(e_, Zl)))
report('f1', 'every view has exactly one null line at every event, 200 pairs: %.0e' % bad, one and bad < 1e-10)
U = unitary(); q_ = unitary(); L1, L2 = (np.vstack([np.eye(2), v_]) for v_ in (U, U@q_@np.diag([1, np.exp(1.1j)])@q_.conj().T))
report('f2', 'two events on one light ray share a line and others do not: joint ranks %d and %d' % (rank(np.hstack([L1, L2])), rank(np.hstack([L1, event()]))), rank(np.hstack([L1, L2])) == 3)
gens = []
for i, j, u_ in itertools.product(range(4), range(4), (1, 1j)):
    E_ = np.zeros((4, 4), complex); E_[i, j] = u_; gens.append(real(E_ - H@E_.conj().T@H))
_, sv, vt = np.linalg.svd(np.array(gens)); gens = [(v_[:16] + 1j*v_[16:]).reshape(4, 4) for v_ in vt[:(sv > 1e-9).sum()]]
Q, _ = np.linalg.qr(event()); off = np.eye(4) - Q@Q.conj().T
_, sv, vt = np.linalg.svd(np.array([real(off@b_@Q) for b_ in gens]).T); keep = vt[(sv > 1e-9).sum():]
act = rank(np.array([real(Q.conj().T@sum(x_*b_ for x_, b_ in zip(kk, gens))@Q) for kk in keep]))
report('f3', 'the changes of reference have %d dimensions, those that keep an event %d, so events have %d; on the lines of the event they act with %d, all of GL(2,C)' % (len(gens), len(keep), len(gens) - len(keep), act), (len(gens), len(keep), act) == (16, 12, 8))
print('\n%d of %d checks hold.' % (sum(OK), len(OK)))
