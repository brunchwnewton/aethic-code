"""Light in active space: checks for Paper II, Proposition prop:light, and for the paragraph on transverse light and the W and Z.
Run: python r520_light.py      (needs numpy and sympy)
Units: c = G_N = 1, Gaussian fields, signature (-,+,+,+)."""
import numpy as np
import sympy as sp

rng = np.random.default_rng(1446)
S = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
EPS = np.array([[0, -1], [1, 0]], float)
J = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], float)          # the form of Paper II, Section 4: 2 Re(conj(a1) b3) + ...
RES = []


def ok(text, cond):
    RES.append(bool(cond)); print('  %s %s' % ('ok  ' if cond else 'FAIL', text))


def lift():
    v = rng.normal(size=2) + 1j * rng.normal(size=2)
    return v / np.linalg.norm(v)


def arrow(z):
    return np.array([(z.conj() @ s @ z).real for s in S])


def mvec(z):                                                    # m(z) = z^+ sigma eps conj(z) = e + i e'
    return np.array([z.conj() @ s @ EPS @ z.conj() for s in S])


def product(x, y):                                              # the symmetric product with product(z, z) = conj(m(z))
    return np.array([x @ s.conj() @ EPS @ y for s in S])


def null():
    """X(P, b) = [[P, b], [-b^+, -tr P]] of Paper I: the blocks of X^2 = 0."""
    w, least = 0, 9
    X = lambda P, b: np.block([[P, b[:, None]], [-b.conj()[None, :], np.array([[-np.trace(P)]])]])
    bar = lambda P: np.trace(P) * np.eye(2) - P
    for _ in range(300):
        z, om = lift(), rng.uniform(.2, 3); P, b = om * np.outer(z, z.conj()), -om * z
        w = max(w, np.abs(X(P, b) @ X(P, b)).max(), np.abs(bar(P) @ b).max(), abs(np.linalg.det(P)), np.abs(P - np.outer(b, b.conj()) / np.trace(P)).max(),
                np.abs(P - om / 2 * (np.eye(2) + sum(a_ * s_ for a_, s_ in zip(arrow(z), S)))).max(), abs(arrow(z) @ product(b, b)))
        A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); P = A + A.conj().T; b = rng.normal(size=2) + 1j * rng.normal(size=2)
        Q = X(P, b) @ X(P, b)                                        # the blocks for any element
        w = max(w, np.abs(Q[:2, :2] - (P @ P - np.outer(b, b.conj()))).max(), np.abs(Q[:2, 2] + bar(P) @ b).max(), abs(Q[2, 2] - (np.trace(P) ** 2 - b.conj() @ b)))
        D = np.linalg.det(X(P, b)); w = max(w, abs(D - (-np.trace(P) * np.linalg.det(P) + b.conj() @ bar(P) @ b)))
        c = lift(); least = min(least, np.linalg.norm(bar(np.outer(z, z.conj())) @ c) ** 2 / max(1 - abs(z.conj() @ c) ** 2, 1e-12))
    ok('(n) X^2 = 0 in blocks: P = b b^+/tr P, a null momentum along n, and Pbar b = 0, Weyl\'s equation; the field built on b is at right angles to n (worst %.0e, least %.3f)' % (w, least), w < 1e-12 and least > .999)


def pointwise():
    w = 0
    for _ in range(300):
        z = lift(); n, m = arrow(z), mvec(z); e = m.real
        w = max(w, np.abs(m.conj() - (e + 1j * np.cross(n, e))).max(), np.abs(product(z, z) - m.conj()).max())
        # any E at a right angle to B, of the same length, comes from exactly one pair +-z
        E = rng.normal(size=3); k = np.cross(E, rng.normal(size=3)); k /= np.linalg.norm(k); B = np.cross(k, E)
        F = E + 1j * B
        up = (np.eye(2) + sum(a * s for a, s in zip(k, S))) / 2        # projector on the ray with the arrow k
        z0 = up @ lift(); z0 /= np.linalg.norm(z0)
        c = (F @ product(z0, z0).conj()) / 2 / np.linalg.norm(E)       # F = |E| c conj(m(z0)), |c| = 1
        z1 = np.sqrt(c) * z0
        w = max(w, abs(abs(c) - 1), np.abs(np.linalg.norm(E) * product(z1, z1) - F).max(), np.abs(product(-z1, -z1) - product(z1, z1)).max(),
                np.abs(arrow(z1) - k).max(), np.abs(mvec(z1).real - E / np.linalg.norm(E)).max())
        zp = EPS @ z.conj()
        w = max(w, np.abs(product(z, zp) + n).max(), np.abs(product(zp, zp) + mvec(z)).max())
    ok('(a) E + iB of light is |E| conj(m(z)) for one pair +-z, with n the direction of travel and e that of E (300 fields, worst %.0e)' % w, w < 1e-12)
    ok('(t) the product of the two columns z and eps conj(z) is the arrow, -n: the polarization along the path needs both columns (worst %.0e)' % w, w < 1e-12)


def waves():
    w = 0
    for _ in range(100):
        z0 = lift(); n = arrow(z0); mb = mvec(z0).conj(); om = rng.uniform(.5, 3); a, b = rng.normal(size=2) + 1j * rng.normal(size=2)
        f = lambda u: a * np.exp(-1j * om * u) + b * np.exp(1j * om * u)
        x, t = rng.normal(size=3), rng.normal(); u = t - n @ x
        df = -1j * om * a * np.exp(-1j * om * u) + 1j * om * b * np.exp(1j * om * u)
        curl = np.cross(-n, mb) * df                                    # d_j F = -n_j f' conj(m)
        w = max(w, np.abs(1j * df * mb - curl).max(), abs(n @ mb))      # i d_t F = curl F, div F = 0
        # circular: the event runs once round in a period and in a wavelength
        for s in (1, -1):
            ev = lambda u_: np.exp(-1j * s * om * u_ / 2) * z0
            F = lambda u_: np.exp(-1j * s * om * u_) * mb
            w = max(w, np.abs(product(ev(u), ev(u)) - F(u)).max(), np.abs(ev(u + 2 * np.pi / om) + ev(u)).max())
            half = abs((ev(u + np.pi / om).conj() @ ev(u)).real); w = max(w, half)      # after half a period: the event opposite on the circle
        # Jones vector: f(phi) from the polarization p of Proposition prop:spingravity(c)
        p = lift(); ph = rng.uniform(0, 7)
        val = (p[0] * np.exp(-1j * ph)).real + 1j * (p[1] * np.exp(-1j * ph)).real
        right, left = (p[0] + 1j * p[1]) / 2, (p[0] - 1j * p[1]) / 2
        w = max(w, abs(val - right * np.exp(-1j * ph) - left.conjugate() * np.exp(1j * ph)),
                abs(abs(val) ** 2 - .5 * (1 + (p @ p * np.exp(-2j * ph)).real)))
    ok('(b) F = f(u) conj(m(z0)) solves Maxwell; circular light carries the event once round its phase circle in one period, linear light is two such in opposite senses (worst %.0e)' % w, w < 1e-10)


def reduction():
    u, V, x, y = sp.symbols('u V x y', real=True)
    g11, g12, g22, A1, A2 = [sp.Function(n)(u) for n in ('g11', 'g12', 'g22', 'A1', 'A2')]
    X = [u, V, x, y]
    g = sp.Matrix([[0, -1, 0, 0], [-1, 0, 0, 0], [0, 0, g11, g12], [0, 0, g12, g22]]); gi = g.inv()
    Ga = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in range(4)) / 2 for c in range(4)] for b in range(4)] for a in range(4)]
    ric = lambda b, c: sum(sp.diff(Ga[a][b][c], X[a]) - sp.diff(Ga[a][b][a], X[c]) + sum(Ga[a][a][d] * Ga[d][b][c] - Ga[a][c][d] * Ga[d][b][a] for d in range(4)) for a in range(4))
    Ruu = sp.simplify(ric(0, 0))
    others = [sp.simplify(ric(i, j)) for i in range(4) for j in range(i, 4) if (i, j) != (0, 0)]
    det = g11 * g22 - g12 ** 2; al = sp.sqrt(det); d = lambda q: sp.diff(q, u)
    E2 = (g22 * d(A1) ** 2 - 2 * g12 * d(A1) * d(A2) + g11 * d(A2) ** 2) / det                       # |E|^2 = g^ab A_a' A_b'
    k, om = g11, g12 / g11
    dPhi = (d(A1), (k / al) * (d(A2) - om * d(A1)))                                                 # real and imaginary part of Phi'
    grav = (d(k) / (2 * k), k * d(om) / (2 * al))                                                    # velocity along v0
    speed2 = grav[0] ** 2 + grav[1] ** 2 + (dPhi[0] ** 2 + dPhi[1] ** 2) / k
    focus = -(k / al) * d(d(al) / k)
    test = {g11: 1 + u / 3 + u ** 2 / 7, g12: u / 5 - u ** 3 / 9, g22: 2 - u / 4 + u ** 2 / 3, A1: sp.sin(2 * u) / 3, A2: sp.cos(3 * u) / 4 + u / 5}
    val = lambda e: float(e.subs(test).doit().subs(u, sp.Rational(3, 10)))
    ok('(c) |Phi\'|^2 over the square of the Killing field is |E|^2', abs(val((dPhi[0] ** 2 + dPhi[1] ** 2) / k - E2)) < 1e-12 and sp.simplify((dPhi[0] ** 2 + dPhi[1] ** 2) / k - E2) == 0)
    ok('(c) only R_uu is not zero, and R_uu = 2|E|^2 is the same equation as -(k/a)(a\'/k)\' = 2|l\'|^2 (difference %.0e)' % abs(val((Ruu - 2 * E2) - (focus - 2 * speed2))),
       all(o == 0 for o in others) and abs(val((Ruu - 2 * E2) - (focus - 2 * speed2))) < 1e-12)
    # the speed is that of the line of v = (1, Phi, E/2) in the metric of the space of references
    w = 0
    for _ in range(200):
        kap, dk, tw = rng.uniform(.3, 2), rng.normal(), rng.normal(); Phi, dP = rng.normal(size=2) + 1j * rng.normal(size=2)
        sig = dk + 1j * tw; dErn = -sig - 2 * np.conj(Phi) * dP; Ern = -kap - abs(Phi) ** 2 + 1j * rng.normal()
        v, dv = np.array([1, Phi, Ern / 2]), np.array([0, dP, dErn / 2])
        vv, vd, dd = v.conj() @ J @ v, v.conj() @ J @ dv, dv.conj() @ J @ dv
        w = max(w, abs(vv + kap), abs((abs(vd) ** 2 - vv * dd) / vv ** 2 - (abs(sig) ** 2 / (4 * kap ** 2) + abs(dP) ** 2 / kap)))
    ok('(c) the line of (1, Phi, E/2) is negative, of norm minus the square of the Killing field, and its speed is the one above (worst %.0e)' % w, w < 1e-11)
    # light alone: a front b(u)^2 (dx^2 + dy^2)
    b = sp.Function('b')(u); sub = {g11: b ** 2, g12: 0, g22: b ** 2}
    lin = sp.simplify(Ruu.subs(sub).doit() + 2 * sp.diff(b, u, 2) / b)
    gb = g.subs(sub); inv = gb.inv()
    G2 = [[[sum(inv[a, q] * (sp.diff(gb[q, i], X[j]) + sp.diff(gb[q, j], X[i]) - sp.diff(gb[i, j], X[q])) for q in range(4)) / 2 for j in range(4)] for i in range(4)] for a in range(4)]
    def riem(a, i, j, l):
        return sp.diff(G2[a][i][l], X[j]) - sp.diff(G2[a][i][j], X[l]) + sum(G2[a][j][q] * G2[q][i][l] - G2[a][l][q] * G2[q][i][j] for q in range(4))
    Rl = lambda a, i, j, l: sum(gb[a, q] * riem(q, i, j, l) for q in range(4))
    R2 = sp.Matrix(4, 4, lambda i, j: sp.simplify(sum(riem(a, i, a, j) for a in range(4)))); Rs = sp.simplify(sum(inv[i, j] * R2[i, j] for i in range(4) for j in range(4)))
    weyl = [sp.simplify(Rl(a, i, j, l) - (gb[a, j] * R2[i, l] - gb[a, l] * R2[i, j] - gb[i, j] * R2[a, l] + gb[i, l] * R2[a, j]) / 2 + Rs * (gb[a, j] * gb[i, l] - gb[a, l] * gb[i, j]) / 6)
            for a in range(4) for i in range(4) for j in range(4) for l in range(4) if a < i and j < l]
    ok("(d) light alone: b'' = -|E|^2 b, whatever the polarization does, and no Weyl curvature", lin == 0 and all(q == 0 for q in weyl))


def tilt():
    n, v0, e = np.array([1, 0, -.5]), np.array([1, 0, .5]), np.array([0, 1, 0])
    w = max(abs(n @ J @ n + 1), abs(v0 @ J @ v0 - 1), abs(e @ J @ e - 1), abs(n @ J @ v0), abs(n @ J @ e), abs(v0 @ J @ e))
    P = -np.outer(n, n @ J)
    w2 = 0
    for _ in range(100):
        hp, hx, a1, a2 = 1e-6 * rng.normal(size=4); be = rng.uniform(0, 6.28); c, s = np.cos(be), np.sin(be); Rm = np.array([[c, -s], [s, c]])
        co = lambda H, A: (-(H[0, 0] + 1j * H[0, 1]) / 2, A[0] + 1j * A[1])                             # coordinates along v0 and e
        H, A = np.array([[hp, hx], [hx, -hp]]), np.array([a1, a2])
        p, q = co(H, A); p2, q2 = co(Rm @ H @ Rm.T, Rm @ A)
        w2 = max(w2, abs(p2 - np.exp(2j * be) * p) / abs(p), abs(q2 - np.exp(1j * be) * q) / abs(q))
        v = np.array([1, q, (-1 - 2 * -p.real * 1 - abs(q) ** 2 + 2j * p.imag) / 2])                     # E = -k - |Phi|^2 + i chi, k = 1 + h11
        z = v / (-(n @ J @ v)) - n
        w2 = max(w2, abs(v0 @ J @ z - p) / 1e-6 * 1e-6, abs(e @ J @ z - q))
        R = np.eye(3) + (np.exp(-1j * be) - 1) * P
        vt = R @ v; zt = vt / (-(n @ J @ vt)) - n
        w2 = max(w2, abs(e @ J @ zt - np.exp(1j * be) * (e @ J @ z)), abs(v0 @ J @ zt - np.exp(1j * be) * (v0 @ J @ z)))
    ok('(d) weak waves: light moves the reference along e by A1 + iA2, a gravitational wave along v0 by -(h11 + ih12)/2; a turn by b gives exp(ib) and exp(2ib), the tilt exp(ib) for both (worst %.0e)' % max(w, w2), max(w, w2) < 1e-9)


def electroweak():
    w = 0
    for _ in range(300):
        g, gp = rng.uniform(.2, 2, 2); z = lift(); T = [s / 2 for s in S]
        gens = [1j * t @ z for t in T] + [.5j * z]                                                      # SU(2) and hypercharge 1/2
        M = np.array([np.r_[v.real, v.imag] for v in gens]).T; W = np.diag([1 / g ** 2] * 3 + [1 / gp ** 2])
        d = lift(); d = d - (z.conj() @ d).real * z; D = np.r_[d.real, d.imag]                           # a tangent vector of the sphere
        Wi = np.linalg.inv(W); K = M @ Wi @ M.T; least = D @ np.linalg.pinv(K) @ D                       # least gauge norm that moves z by d
        eta = (z.conj() @ d).imag; s2 = gp ** 2 / (g ** 2 + gp ** 2)
        w = max(w, abs(least - 4 / g ** 2 * (np.linalg.norm(d) ** 2 - s2 * eta ** 2)) * g ** 2)
        mass = np.diag([g] * 3 + [gp]) @ (M.T @ M) @ np.diag([g] * 3 + [gp]); ev = np.sort(np.linalg.eigvalsh(mass))
        w = max(w, abs(ev[0]), abs(ev[1] - ev[2]), abs(ev[1] / ev[3] - (1 - s2)))
        ph = np.r_[np.array([arrow(z)[i] for i in range(3)]), -1.0]                                       # turn about n with the counter-turn of the phase
        w = max(w, np.abs(M @ ph).max())
    ok('(w) the least gauge norm that moves the Higgs doublet z is (4/g^2)(|dz|^2 - s^2 eta^2) with s = sin(theta_W); one massless field, the turn about n with a counter-turn of the phase; m_W/m_Z = sqrt(1 - s^2) (worst %.0e)' % w, w < 1e-9)
    r = 80.3692 / 91.1880
    print('  measured m_W/m_Z = %.5f, so s = %.4f' % (r, np.sqrt(1 - r * r)))


def halves():
    """Why light has spin one: the odd part is spin one half, and the even part is what products of two odd elements give."""
    w = 0
    X = lambda P, b: np.block([[P, b[:, None]], [-b.conj()[None, :], np.array([[-np.trace(P)]])]])
    O = lambda b: X(np.zeros((2, 2)), b)
    span = []
    for _ in range(200):
        b, c = rng.normal(size=2) + 1j * rng.normal(size=2), rng.normal(size=2) + 1j * rng.normal(size=2)
        M = O(b) @ O(c) + O(c) @ O(b); w = max(w, np.abs(M[:2, 2]).max(), np.abs(M[2, :2]).max())        # odd times odd is even
        P = -(M[:2, :2] - np.trace(M) / 3 * np.eye(2)); span.append(np.r_[P.real.ravel(), P.imag.ravel()])
        A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); P = A + A.conj().T; A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); V = A + A.conj().T
        bar = lambda H: np.trace(H) * np.eye(2) - H
        odd = lambda H, x: (np.linalg.det(X(H, x)) - np.linalg.det(X(H, 0 * x))).real                       # the part of the cubic that contains the odd part
        w = max(w, abs(odd(P, b) - (b.conj() @ bar(P) @ b).real), abs(odd(P - .7 * V, b) - odd(P, b) + .7 * (b.conj() @ bar(V) @ b).real))
        a = rng.uniform(0, 6.28); u = arrow(lift()); U = np.cos(a / 2) * np.eye(2) - 1j * np.sin(a / 2) * sum(x * y for x, y in zip(u, S))
        w = max(w, abs(odd(U @ P @ U.conj().T, U @ b) - odd(P, b)))
    full = np.cos(np.pi) * np.eye(2)                                                                         # a full turn: -1 on the odd part, 1 on the even part
    rank = np.linalg.matrix_rank(np.array(span), tol=1e-9)
    b = lift(); w = max(w, np.abs(full @ b + b).max(), np.abs(full @ P @ full.conj().T - P).max(), np.abs(product(-b, -b) - product(b, b)).max())
    ok('(s) products of two odd elements fill the even part, of dimension %d = 1 + 3; the cubic holds the odd part in one term, two lifts and one even element, and a potential enters it beside the momentum; a full turn changes the sign of one lift and of no even element (worst %.0e)' % (rank, w), w < 1e-10 and rank == 4)


def main():
    halves(); null(); pointwise(); waves(); reduction(); tilt(); electroweak()
    print('%d of %d hold' % (sum(RES), len(RES)))
    return all(RES)


if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
