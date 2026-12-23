"""R1453: the electromagnetic field as an imprint of active space, and null directions before Pythagoras.

Checks of three passages written in round R1453:
  Paper II, opening of Section 5 ("The electromagnetic field as an imprint of active space", "Electric and magnetic");
  Paper II, Proposition "Light", part (f) (Maxwell's equations without a symmetry);
  Paper I, Subsection 2.3 ("Null directions before Pythagoras").
Needs Python with NumPy and SciPy. Runs in a few seconds.
"""
import numpy as np
from scipy import integrate

rng = np.random.default_rng(1453)
ok_all = []


def report(tag, text, err, tol=1e-9):
    ok = bool(err < tol)
    ok_all.append(ok)
    print(f"({tag}) {text}: {err:.2e}  {'holds' if ok else 'FAILS'}")


s0 = np.eye(2, dtype=complex)
sig = [np.array([[0, 1], [1, 0]], dtype=complex), np.array([[0, -1j], [1j, 0]], dtype=complex),
       np.array([[1, 0], [0, -1]], dtype=complex)]
eps = np.array([[0, 1], [-1, 0]], dtype=complex)
Jad = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], dtype=complex)   # the form of Paper II, Section 5
Jd = np.diag([1.0, 1.0, -1.0]).astype(complex)                     # the form of Paper I


def ip(a, b, J=Jad):
    return np.conj(a) @ J @ b


# ---------------------------------------------------------------- the imprint
# (E1) the line of the field of Kerr and Newman is that of (1, Phi, E/2) with Ernst's potentials
err = 0.0
for _ in range(50):
    M, Q = rng.uniform(0.5, 2.0), rng.uniform(-1, 1)
    R = rng.uniform(2.5, 9.0) - 1j * rng.uniform(-1, 1)            # R = r - i a cos(theta)
    v0, w = np.array([1, 0, 0.5], dtype=complex), np.array([M, Q, -M / 2], dtype=complex)
    v = (R - M) * v0 + w
    Phi, Ern = Q / R, 1 - 2 * M / R
    err = max(err, np.abs(v / R - np.array([1, Phi, Ern / 2])).max())
    f = 1 - (2 * M * R.real - Q**2) / abs(R)**2                    # -g_tt
    err = max(err, abs(ip(v, v).real / abs(R)**2 - f), abs(Ern.real + abs(Phi)**2 - f))
report("E1", "line of Kerr-Newman = line of (1, Phi, E/2); its norm is -g_tt", err)

# (E2) duality is the ortho tilt about the line of charge e = (0,1,0); gravity alone stays in the plane of components 1 and 3
err = 0.0
ehat = np.array([0, 1, 0], dtype=complex)
Pi = np.outer(ehat, np.conj(ehat) @ Jad) / ip(ehat, ehat)
for _ in range(50):
    beta = rng.uniform(0, 2 * np.pi)
    Phi = rng.normal() + 1j * rng.normal()
    Ern = rng.normal() + 1j * rng.normal()
    v = np.array([1, Phi, Ern / 2])
    Rt = np.eye(3) + (np.exp(-1j * beta) - 1) * Pi                  # R_l(beta) = exp(-i beta Pi_l)
    v2 = Rt @ v
    err = max(err, np.abs(v2 - np.array([1, np.exp(-1j * beta) * Phi, Ern / 2])).max(), abs(ip(v2, v2) - ip(v, v)))
    # a body: w = M n + Q e; the tilt turns the phase of Q alone, and Im(conj(Q1) Q2) of two bodies stays
    n = np.array([1, 0, -0.5], dtype=complex)
    Q1, Q2 = rng.normal() + 1j * rng.normal(), rng.normal() + 1j * rng.normal()
    w1, w2 = 1.3 * n + Q1 * ehat, 0.7 * n + Q2 * ehat
    err = max(err, abs(ip(Rt @ w1, Rt @ w2) - ip(w1, w2)), abs(ip(w1, w2) - (np.conj(Q1) * Q2 - 1.3 * 0.7)))
report("E2", "the tilt about the line of charge turns Phi by a phase and keeps all pairings", err)

# (E3) closed leaf: a difference of the electric potential 2 artanh(b/a) is twice the distance of the two lines
err = 0.0
for _ in range(200):
    a1, a2 = rng.uniform(0.5, 3, 2)
    b1, b2 = a1 * rng.uniform(-0.95, 0.95), a2 * rng.uniform(-0.95, 0.95)
    p1, p2 = np.array([a1, b1, -a1 / 2], dtype=complex), np.array([a2, b2, -a2 / 2], dtype=complex)
    d = np.arccosh(abs(ip(p1, p2)) / np.sqrt(ip(p1, p1).real * ip(p2, p2).real))
    dphi = 2 * np.arctanh(b1 / a1) - 2 * np.arctanh(b2 / a2)
    err = max(err, abs(abs(dphi) - 2 * d))
report("E3", "potential difference on the closed leaf = twice the distance in active space", err, 1e-7)

# (E4) two bodies whose charges differ in phase: the field has the momentum density Im(conj(Q1) Q2) grad(1/r1) x grad(1/r2)/4 pi
err = 0.0
for _ in range(100):
    Q1, Q2 = rng.normal() + 1j * rng.normal(), rng.normal() + 1j * rng.normal()
    x1, x2, x = rng.normal(size=3), rng.normal(size=3), 3 * rng.normal(size=3)
    g1, g2 = -(x - x1) / np.linalg.norm(x - x1)**3, -(x - x2) / np.linalg.norm(x - x2)**3
    F = -(Q1 * g1 + Q2 * g2)                                        # E + iB = -grad(Q1/r1 + Q2/r2)
    err = max(err, np.abs(np.cross(F.real, F.imag) - (np.conj(Q1) * Q2).imag * np.cross(g1, g2)).max())
report("E4", "E x B = Im(conj(Q1) Q2) grad(1/r1) x grad(1/r2)", err)

# (E5) its angular momentum about the axis has the size |Im(conj(Q1) Q2)|, whatever the distance
errs = []
for dist in (0.7, 2.0):
    def integrand(rho, z, dist=dist):
        r1 = np.sqrt(rho**2 + (z - dist / 2)**2)
        r2 = np.sqrt(rho**2 + (z + dist / 2)**2)
        return rho**3 / (r1**3 * r2**3)
    val = 0.0
    for z0, z1 in ((-np.inf, -dist / 2), (-dist / 2, dist / 2), (dist / 2, np.inf)):
        val += integrate.dblquad(integrand, z0, z1, 0, np.inf, epsabs=1e-10, epsrel=1e-10)[0]
    errs.append(abs(dist / 2 * val - 1.0))                          # L = (d/2) * integral * Im(conj(Q1) Q2)
report("E5", "angular momentum of that field = Im(conj(Q1) Q2), at two distances", max(errs), 1e-6)


# ---------------------------------------------------------------- Maxwell's equations without a symmetry
def Fvec(b, c):
    """The symmetric square of the odd part as a vector: F_j = b^T eps sigma_j c."""
    return np.array([b @ eps @ s @ c for s in sig])


def weyl_b(p, sign=+1):
    """b with (E - sign p.sigma) b = 0 and b^dagger b = 4 E^2, E = |p|."""
    E = np.linalg.norm(p)
    H = sum(pj * sj for pj, sj in zip(p, sig))
    val, vec = np.linalg.eigh(H)
    b = vec[:, 1] if sign > 0 else vec[:, 0]
    return 2 * E * b * np.exp(1j * rng.uniform(0, 2 * np.pi)), E


# (M1) F is symmetric, and a.sigma on either factor is i a x F on the square
err = 0.0
for _ in range(100):
    b, c = rng.normal(size=2) + 1j * rng.normal(size=2), rng.normal(size=2) + 1j * rng.normal(size=2)
    a = rng.normal(size=3)
    As = sum(aj * sj for aj, sj in zip(a, sig))
    err = max(err, np.abs(Fvec(b, c) - Fvec(c, b)).max(),
              np.abs(Fvec(As @ b, b) + Fvec(b, As @ b) - 2j * np.cross(a, Fvec(b, b))).max())
report("M1", "a.sigma on b (x) b is 2 i a x F on the field F", err)

# (M2) a null element X(P,b): X^2 = 0, and then E F = i p x F and p.F = 0
err = 0.0
for _ in range(100):
    p = rng.normal(size=3)
    b, E = weyl_b(p)
    P = E * s0 + sum(pj * sj for pj, sj in zip(p, sig))
    X = np.zeros((3, 3), dtype=complex)
    X[:2, :2], X[:2, 2], X[2, :2], X[2, 2] = P, b, -np.conj(b), -np.trace(P)
    F = Fvec(b, b)
    err = max(err, np.abs(X @ X).max() / E**2, np.abs(P - np.outer(b, np.conj(b)) / np.trace(P)).max(),
              np.abs(E * F - 1j * np.cross(p, F)).max() / E**3, abs(p @ F) / E**3)
report("M2", "X^2 = 0 gives E F = i p x F and p.F = 0 for the square of the lift", err)

# (M3) i p^ x has the eigenvalues 1, 0, -1; the square of the lift spans the first, that of the other column the last
err = 0.0
for _ in range(50):
    p = rng.normal(size=3)
    ph = p / np.linalg.norm(p)
    K = 1j * np.array([np.cross(ph, e) for e in np.eye(3)]).T
    ev = np.sort(np.linalg.eigvals(K).real)
    b, E = weyl_b(p)
    b2, _ = weyl_b(p, -1)
    F, F2 = Fvec(b, b), Fvec(b2, b2)
    err = max(err, np.abs(ev - np.array([-1, 0, 1])).max(), np.abs(K @ F - F).max() / E**2, np.abs(K @ F2 + F2).max() / E**2)
report("M3", "one field direction for each null momentum and each hand", err)

# (M4) sums of such waves in all directions solve Maxwell's four equations in empty space (finite differences)
waves = []
for _ in range(6):
    p = rng.normal(size=3)
    b, E = weyl_b(p)
    waves.append((p, E, Fvec(b, b) / E**2 * (rng.normal() + 1j * rng.normal()), +1))
    b2, _ = weyl_b(p, -1)
    waves.append((p, E, Fvec(b2, b2) / E**2 * (rng.normal() + 1j * rng.normal()), -1))


def field(x, t):
    F = np.zeros(3, dtype=complex)
    for p, E, A, hand in waves:
        term = A * np.exp(1j * (p @ x - E * t))
        F += term if hand > 0 else np.conj(term)                     # the other hand enters with its conjugate
    return F


def derivs(x, t, h=1e-4):
    dF = np.array([(field(x + h * e, t) - field(x - h * e, t)) / (2 * h) for e in np.eye(3)])   # dF[j, k] = d_j F_k
    curl = np.array([dF[1, 2] - dF[2, 1], dF[2, 0] - dF[0, 2], dF[0, 1] - dF[1, 0]])
    return (field(x, t + h) - field(x, t - h)) / (2 * h), curl, np.trace(dF)


err = 0.0
for _ in range(20):
    x, t = rng.normal(size=3), rng.normal()
    Ft, curl, div = derivs(x, t)
    Et, Bt, cE, cB = Ft.real, Ft.imag, curl.real, curl.imag
    err = max(err, np.abs(1j * Ft - curl).max(), abs(div), np.abs(Et - cB).max(), np.abs(Bt + cE).max())
report("M4", "i dF/dt = curl F and div F = 0, that is dE/dt = curl B, dB/dt = -curl E, div E = div B = 0", err, 1e-5)

# (M5) the same equation at frequency zero: F is a gradient, and its divergence, the charge, is left free
err = 0.0
for _ in range(20):
    Q = rng.normal() + 1j * rng.normal()
    xq, x, h = rng.normal(size=3), 2 + rng.normal(size=3), 1e-4

    def Fs(y):
        return Q * (y - xq) / np.linalg.norm(y - xq)**3              # -grad(Q/r)
    dF = np.array([(Fs(x + h * e) - Fs(x - h * e)) / (2 * h) for e in np.eye(3)])
    curl = np.array([dF[1, 2] - dF[2, 1], dF[2, 0] - dF[0, 2], dF[0, 1] - dF[1, 0]])
    err = max(err, np.abs(curl).max())
# flux of F through a sphere around the charge = 4 pi Q (Lebedev-free: Gauss-Legendre in cos(theta), uniform in phi)
ct, wt = np.polynomial.legendre.leggauss(40)
ph = np.linspace(0, 2 * np.pi, 80, endpoint=False)
Q, xq, rad, c0 = 0.8 - 0.3j, np.array([0.3, -0.2, 0.1]), 1.7, np.array([0.1, 0.1, -0.2])
flux = 0.0
for c, wgt in zip(ct, wt):
    for f in ph:
        nrm = np.array([np.sqrt(1 - c * c) * np.cos(f), np.sqrt(1 - c * c) * np.sin(f), c])
        y = c0 + rad * nrm
        flux += wgt * (2 * np.pi / len(ph)) * rad**2 * (Q * (y - xq) / np.linalg.norm(y - xq)**3) @ nrm
err = max(err, abs(flux - 4 * np.pi * Q))
report("M5", "a static field is a gradient (curl F = 0), and its flux is 4 pi Q with Q complex", err, 1e-6)

# ---------------------------------------------------------------- null directions before Pythagoras (Paper I)
def X_of(P, b):
    X = np.zeros((3, 3), dtype=complex)
    X[:2, :2], X[:2, 2], X[2, :2], X[2, 2] = P, b, -np.conj(b), -np.trace(P)
    return X


# (N1) on the even part: the pairing is 3E^2 + |p|^2, the determinant of the block is E^2 - |p|^2, and D = -tr P det P
err = 0.0
for _ in range(100):
    E, p = rng.normal(), rng.normal(size=3)
    P = E * s0 - sum(pj * sj for pj, sj in zip(p, sig))
    X = X_of(P, np.zeros(2))
    B = 0.5 * np.trace(X @ X).real
    D = np.linalg.det(X).real
    err = max(err, abs(B - (3 * E**2 + p @ p)), abs(np.linalg.det(P).real - (E**2 - p @ p)),
              abs(D + np.trace(P).real * np.linalg.det(P).real), abs(D - np.trace(X @ X @ X).real / 3))
report("N1", "even part: B = 3E^2 + |p|^2, det P = E^2 - |p|^2, D = -tr P det P", err)

# (N2) the second derivative of the cubic at the centrade of the reference is Lorentzian on the even part: -12, 4, 4, 4
C = X_of(s0, np.zeros(2))                                           # diag(1, 1, -2)
basis = [X_of(s0, np.zeros(2))] + [X_of(s, np.zeros(2)) for s in sig]
hess = np.array([[np.trace(C @ (Y @ Y2 + Y2 @ Y)).real for Y2 in basis] for Y in basis])
gram = np.array([[0.5 * np.trace(Y @ Y2).real for Y2 in basis] for Y in basis])
err = max(np.abs(hess - np.diag([-12, 4, 4, 4])).max(), np.abs(gram - np.diag([3, 1, 1, 1])).max())
report("N2", "Hessian of D on the even part = diag(-12, 4, 4, 4), pairing = diag(3, 1, 1, 1)", err)

# (N3) null vectors (z, exp(-i beta)) with |z| = 1 have the length |dz|^2 - d beta^2
err = 0.0
for _ in range(50):
    th, ph1, ph2, be = rng.uniform(0, np.pi), rng.uniform(0, 2 * np.pi), rng.uniform(0, 2 * np.pi), rng.uniform(0, 2 * np.pi)
    dth, d1, d2, dbe = rng.normal(size=4)

    def Zc(s):
        t_, a_, c_, e_ = th + s * dth, ph1 + s * d1, ph2 + s * d2, be + s * dbe
        return np.array([np.cos(t_ / 2) * np.exp(1j * a_), np.sin(t_ / 2) * np.exp(1j * c_), np.exp(-1j * e_)])
    h = 1e-5
    dZ = (Zc(h) - Zc(-h)) / (2 * h)
    dz = dZ[:2]
    err = max(err, abs(ip(Zc(0), Zc(0), Jd)), abs(ip(dZ, dZ, Jd).real - (np.vdot(dz, dz).real - dbe**2)))
report("N3", "on the null vectors the form leaves |dz|^2 - d beta^2", err, 1e-7)

# (N4) the three maps that the cubic gives on the odd part anticommute, and (A.pi)^2 is the sum of three squares
def odd(u):
    return X_of(np.zeros((2, 2)), u)


def A_of(Y, u):
    """B(A_Y u, v) = (1/2) d^3D(Y,u,v) = (1/2) tr(Y(uv+vu)) for all odd v; solved in a real basis of the odd part."""
    e = [np.array([1, 0], dtype=complex), np.array([1j, 0]), np.array([0, 1], dtype=complex), np.array([0, 1j])]
    U = odd(u)
    rhs = np.array([0.5 * np.trace(Y @ (U @ odd(v) + odd(v) @ U)).real for v in e])
    G = np.array([[0.5 * np.trace(odd(a) @ odd(c)).real for c in e] for a in e])
    coef = np.linalg.solve(G, rhs)
    return sum(cj * ej for cj, ej in zip(coef, e))


err = 0.0
Ys = [X_of(s, np.zeros(2)) for s in sig]
for _ in range(30):
    u = rng.normal(size=2) + 1j * rng.normal(size=2)
    pi = rng.normal(size=3)
    for j in range(3):
        err = max(err, np.abs(A_of(Ys[j], u) - sig[j] @ u).max())    # A_{Y_j} O_z = O_{sigma_j z}
    Au = sum(pi[j] * A_of(Ys[j], u) for j in range(3))
    AAu = sum(pi[j] * A_of(Ys[j], Au) for j in range(3))
    err = max(err, np.abs(AAu - (pi @ pi) * u).max())
report("N4", "the maps A_j come from the third derivative of D, and (A.pi)^2 = pi^2", err)

print(f"\n{sum(ok_all)} of {len(ok_all)} checks hold.")
