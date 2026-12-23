"""What fixes the weight of a kernel: checks for Paper II, Propositions prop:weight and prop:centron(f) and the world closed on two quanta.
Run: python r520_quanta.py      (needs numpy, scipy and sympy)"""
import itertools
import numpy as np
import sympy as sp
from scipy.sparse import csr_matrix, identity, kron
from scipy.sparse.linalg import expm_multiply

rng = np.random.default_rng(14481)
RES = []
J = np.diag([1., 1., -1.])


def ok(text, cond):
    RES.append(bool(cond)); print('  %s %s' % ('ok  ' if cond else 'FAIL', text))


def fields():
    """f a polynomial in z = (z1, z2) on the leaf, xi the constant spinor of a lane along its phase circles: f xi ... xi solves the massless equation."""
    x = sp.symbols('x0:4', real=True); q0 = sp.Matrix([[x[0] + sp.I * x[3], sp.I * x[1] + x[2]], [sp.I * x[1] - x[2], x[0] - sp.I * x[3]]])       # q = x0 + i x.sigma
    s = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
    def vec(M):                                                                                              # coordinates of a matrix a + i b.sigma
        return [sp.simplify((M[0, 0] + M[1, 1]) / 2), sp.simplify((M[0, 1] + M[1, 0]) / (2 * sp.I)), sp.simplify((M[0, 1] - M[1, 0]) / 2), sp.simplify((M[0, 0] - M[1, 1]) / (2 * sp.I))]
    X = []
    for a in range(3):
        v = vec(q0 * (sp.I * s[a])); X.append(lambda f, v=v: sp.expand(sum(v[j] * sp.diff(f, x[j]) for j in range(4))))
    # lifts of the lane: the column of q that a right turn about the third axis multiplies by a phase
    z1, z2 = q0[0, 0], q0[1, 0]; good = True; en = []
    for (m, n) in ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (2, 1)):
        f = sp.expand(z1 ** m * z2 ** n); d = m + n
        psi = sp.Matrix([f, 0]); D = sp.zeros(2, 1)
        for a in range(3): D += -sp.I * s[a] * sp.Matrix([X[a](psi[0]), X[a](psi[1])])
        r = sp.simplify(D + sp.Rational(3, 2) * psi - (d + sp.Rational(3, 2)) * psi); good &= r == sp.zeros(2, 1)              # Weyl: energy d + 3/2
        F = [f, sp.I * f, 0]                                                                                     # Maxwell: F = f (e1 + i e2) in the lane's frame
        div = sp.expand(sum(X[a](F[a]) for a in range(3)))
        eps = sp.LeviCivita
        for sg in (1, -1):                                                                                       # [X_a, X_b] = -2 eps X_c for right multiplication; the curl adds 2 F
            curl = [sp.expand(sg * sum(eps(a, b, c) * X[b](F[c]) for b in range(3) for c in range(3)) + 2 * F[a]) for a in range(3)]
            if all(sp.expand(curl[a] - (d + 2) * F[a]) == 0 for a in range(3)): en.append((d, sg)); break
        else: good = False
        good &= div == 0
    com = X[0](X[1](x[0])) - X[1](X[0](x[0])) + 2 * X[2](x[0])
    ok('(a) for every polynomial f in the lift, f xi is a massless wave of spin one half with the energy d + 3/2, and f (e1 + i e2) one of light with d + 2, d the degree (curl sign %s; [X1, X2] = -2 X3: %s)' % ({q for _, q in en}, sp.expand(com) == 0), good and len({q for _, q in en}) == 1 and sp.expand(com) == 0)


def spin_two():
    """h = f (e1 + i e2)(e1 + i e2) on the leaf: without trace and divergence, and curl h = (d + 3) h."""
    x = sp.symbols('x0:4', real=True); q0 = sp.Matrix([[x[0] + sp.I * x[3], sp.I * x[1] + x[2]], [sp.I * x[1] - x[2], x[0] - sp.I * x[3]]])
    s = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
    vec = lambda M: [sp.expand((M[0, 0] + M[1, 1]) / 2), sp.expand((M[0, 1] + M[1, 0]) / (2 * sp.I)), sp.expand((M[0, 1] - M[1, 0]) / 2), sp.expand((M[0, 0] - M[1, 1]) / (2 * sp.I))]
    V = [vec(q0 * (sp.I * s[a])) for a in range(3)]; X = lambda a, f: sp.expand(sum(V[a][j] * sp.diff(f, x[j]) for j in range(4)))
    e, R, m, good = sp.LeviCivita, range(3), [1, sp.I, 0], True
    cov = lambda c, h, a, b: X(c, h[a][b]) - sum(-e(c, a, k) * h[k][b] - e(c, b, k) * h[a][k] for k in R)      # the Levi-Civita connection in the lane's frame
    for (p, n) in ((0, 0), (1, 0), (0, 1), (1, 1), (2, 0)):
        f = sp.expand(q0[0, 0] ** p * q0[1, 0] ** n); h = [[f * m[a] * m[b] for b in R] for a in R]
        good &= all(sp.expand(sum(cov(a, h, a, b) for a in R)) == 0 for b in R) and sp.expand(sum(h[a][a] for a in R)) == 0
        good &= all(sp.expand(sum(e(a, c, d) * cov(c, h, d, b) for c in R for d in R) - (p + n + 3) * h[a][b]) == 0 for a in R for b in R)
    ok('(a) f (e1 + i e2)(e1 + i e2) is a gravitational wave of the leaf with the energy d + 3', good)


def ladder():
    """One quantum of helicity s: the modes a (positive) and b1, b2 (negative); the overlaps of the transformed lowest states are the kernels."""
    N = 26; a = csr_matrix(np.diag(np.sqrt(np.arange(1, N)), 1)); I = identity(N, format='csr'); worst = 0
    A, B1, B2 = kron(kron(a, I), I, format='csr'), kron(kron(I, a), I, format='csr'), kron(kron(I, I), a, format='csr')
    for nu in (0, 1, 2, 4):                                                                                       # nu = 2 s
        low = np.zeros(N ** 3, complex); low[nu * N * N] = 1; S = []
        for _ in range(3):
            c = (rng.normal(size=2) + 1j * rng.normal(size=2)) * .17
            G = (c[0] * A.T @ B1.T + c[1] * A.T @ B2.T); G = G - G.conj().T
            t = np.linalg.norm(c); T = np.r_[c / t * np.sinh(t), np.cosh(t)]                                       # the reference to which the same move takes e3
            S.append((expm_multiply(G.tocsc(), low), T))
        for (u, T), (v, V) in itertools.combinations(S, 2):
            want = (-(T.conj() @ J @ V)) ** (-(nu + 1.)); got = np.vdot(u, v); worst = max(worst, min(abs(got - want), abs(got - np.conj(want))))
    ok('(a) the states of one massless quantum of helicity s that keep off the direction e overlap as the kernel of weight k = 2 s + 1 (s = 0, 1/2, 1, 2; worst %.0e)' % worst, worst < 1e-7)


def sphere(n=44):
    """Quadrature on the leaf: z = (cos a e^{ip}, sin a e^{iq})."""
    x, w = np.polynomial.legendre.leggauss(n); u = (x + 1) / 2; w = w / 2; p = 2 * np.pi * np.arange(n) / n
    U, P, Q = np.meshgrid(u, p, p, indexing='ij'); W = np.broadcast_to(w[:, None, None], U.shape) / n ** 2
    return np.array([np.sqrt(1 - U) * np.exp(1j * P), np.sqrt(U) * np.exp(1j * Q)]).reshape(2, -1), W.ravel()


def places():
    z, W = sphere(); Z = np.vstack([z, np.ones(z.shape[1])]); out = {}
    h = lambda w: 1 + .7 * w[0] - .4j * w[1] + .3 * w[0] * w[1]                                                  # some amplitude on the leaf
    for k in (1, 2, 3):
        dev = 0
        for _ in range(8):
            c = (rng.normal(size=2) + 1j * rng.normal(size=2)) * .22; O = np.zeros((3, 3), complex); O[:2, 2] = c; O[2, :2] = c.conj()
            e, V = np.linalg.eigh(O); g = (V * np.exp(e)) @ V.conj().T                                              # a move of the reference
            Y = g @ Z; tau = Y[2]; f = tau ** (-k) * h(Y[:2] / tau); dev = max(dev, abs((W * abs(f) ** 2).sum() / (W * abs(h(z)) ** 2).sum() - 1))
        out[k] = dev
    ok('(b) the total of |f|^2 over the leaf is the same for every reference at the weight 2, and at no other (changes %s)' % ', '.join('k = %d: %.0e' % kv for kv in out.items()), out[2] < 1e-9 and out[1] > .02 and out[3] > .02)
    w = 0
    for _ in range(20):
        T = []
        for _ in range(2):
            y = (rng.normal(size=2) + 1j * rng.normal(size=2)); y *= rng.uniform(.1, .5) / np.linalg.norm(y); T.append(np.r_[y, 1] / np.sqrt(1 - np.linalg.norm(y) ** 2))
        K = lambda A, B: (-(A.conj() @ J @ B)) ** (-2.)
        s = (W * K(T[0], Z) * (-(Z.conj().T @ J @ T[1])) ** (-2.)).sum(); w = max(w, abs(s / K(T[0], T[1]) - 1))
    ok('(b) at the weight 2 the sum over all references between two nodes becomes the sum over the places of the leaf (worst %.0e)' % w, w < 1e-9)


def propagator():
    """Feynman's function of a massless scalar in the closed static universe is 1/(4 pi^2) over -2 Re<Z,Z'>."""
    t, c = sp.symbols('t chi', real=True); D = 1 / (4 * sp.pi ** 2 * 2 * (sp.cos(t) - sp.cos(c)))
    eq = -sp.diff(D, t, 2) + sp.diff(sp.sin(c) ** 2 * sp.diff(D, c), c) / sp.sin(c) ** 2 - D
    r = max(abs(sp.N(eq.subs({t: a, c: b}))) for a, b in ((.3, 1.1), (1.7, .4), (2.2, 2.9), (.9, 2.)))
    w = 0
    for _ in range(50):
        z, y = [v / np.linalg.norm(v) for v in (rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))]; b1, b2 = rng.uniform(0, 6, 2)
        A, B = np.r_[z, np.exp(-1j * b1)], np.r_[y, np.exp(-1j * b2)]; w = max(w, abs(-2 * np.real(A.conj() @ J @ B) - 2 * (np.cos(b1 - b2) - np.real(z.conj() @ y))))
    e = 1e-3; near = float(D.subs({t: 2 * e, c: 5 * e}) * 4 * sp.pi ** 2 * ((5 * e) ** 2 - (2 * e) ** 2))
    ok("(44f) -2 Re<Z,Z'> = 2 (cos dt - cos chi), and 1/(4 pi^2) over it solves the conformal wave equation and has Feynman's form at short distance (worst %.0e, %.0e, ratio %.5f)" % (r, w, near), r < 1e-9 and w < 1e-12 and abs(near - 1) < 1e-4)


def world():
    """Two quanta of spin one half with opposite spins close a static world (Proposition prop:pairsolution at m = 0)."""
    al, hb, c, me = 7.2973525693e-3, 1.054571817e-34, 2.99792458e8, 9.1093837015e-31; rows = []
    for name, vol in (('lifts', 2 * np.pi ** 2), ('events', np.pi ** 2)):
        E = 1.5; rho = 2 * E / vol; p = rho / 3; G = 1 / (4 * np.pi * (rho + p)); Lam = 1 + 8 * np.pi * G * p                       # l = hbar = c = 1
        g = G * E ** 2; rows.append((name, 1 / G, g, 1 / (2 * g), np.sqrt(al / g), Lam)); assert abs(3 - Lam - 8 * np.pi * G * rho) < 1e-12
    for r in rows: print('      on the %s: (l/l_P)^2 = %.4f, G m^2/(hbar c) = %.4f, a/M = %.3f, Q/M = %.4f, Lambda l^2 = %.3f' % r)
    print('      radius of the frame in which the lowest wave of spin one half has the energy m c^2: %.3e m = %.2f reduced Compton wavelengths' % (1.5 * hb / (me * c), 1.5))
    ok('(pair) that world is made of pure numbers: (l/l_P)^2 = 8/pi and G m^2/(hbar c) = 9 pi/32 on the lifts, 16/pi and 9 pi/64 on the events', abs(rows[0][1] - 8 / np.pi) < 1e-12 and abs(rows[0][2] - 9 * np.pi / 32) < 1e-12 and abs(rows[1][1] - 16 / np.pi) < 1e-12 and abs(rows[1][2] - 9 * np.pi / 64) < 1e-12)


def main():
    fields(); spin_two(); ladder(); places(); propagator(); world()
    print('%d of %d hold' % (sum(RES), len(RES)))
    return all(RES)


if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
