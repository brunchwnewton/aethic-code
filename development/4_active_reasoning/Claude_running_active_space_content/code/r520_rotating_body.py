#!/usr/bin/env python3
"""Paper II, Proposition "The rotating body": the field of Kerr and Newman as the charged body's vector at a complex radius.

    python3 r520_rotating_body.py

Needs numpy, scipy and sympy. Every line of the output is an identity, checked in symbols or to rounding error.
The form is J = E13 + E22 + E31 of Paper II; v0 = (1, 0, 1/2) is the line of flat space and w = (M, Q, -M/2).
"""
import numpy as np
import scipy.linalg as sl
import sympy as sp


def main():
    out = []

    def ok(name, val):
        out.append((name, bool(val)))

    zero = lambda e: sp.simplify(sp.expand(e)) == 0
    r, a, c, M, Q, x, mu, nu, xi, ze = sp.symbols('r a c M Q x mu nu xi zeta', real=True)
    J = sp.Matrix([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
    form = lambda u, v: (u.H * J * v)[0]
    v0 = sp.Matrix([1, 0, sp.Rational(1, 2)])
    w = sp.Matrix([M, Q, -M / 2])
    n = sp.Matrix([1, 0, -sp.Rational(1, 2)])
    e2 = sp.Matrix([0, 1, 0])
    vec = lambda R, M=M, Q=Q: sp.Matrix([R, Q, (R - 2 * M) / 2])
    R = r - sp.I * a * c                                   # c = cos(theta)
    Sig = r ** 2 + a ** 2 * c ** 2
    gtt = -(1 - (2 * M * r - Q ** 2) / Sig)                # the component of the metric of Kerr and Newman
    N = form(vec(R), vec(R))

    # (a) a complex radius
    ok('(a) v(R)^dagger J v(R) = Sigma - 2Mr + Q^2 = -g_tt Sigma for R = r - i a cos(theta)', zero(N - (Sig - 2 * M * r + Q ** 2)) and zero(N + gtt * Sig))
    ok('(a) it is |R - M|^2 - (M^2 - Q^2), and on the axis the radial polynomial r^2 - 2Mr + a^2 + Q^2',
       zero(N - ((r - M) ** 2 + a ** 2 * c ** 2 - (M ** 2 - Q ** 2))) and zero(N.subs(c, 1) - (r ** 2 - 2 * M * r + a ** 2 + Q ** 2)))
    ok('(a) the potentials of Ernst: Re(1 - 2M/R) + |Q/R|^2 = -g_tt', zero(sp.re(sp.expand_complex(1 - 2 * M / R)) + Q ** 2 / Sig + gtt))
    ok('(a) v(R) = (R - M) v0 + w with w = v(M); v0.v0 = 1, v0.w = 0, w.w = -(M^2 - Q^2)',
       all(zero(e) for e in (vec(R) - ((R - M) * v0 + w))) and form(v0, v0) == 1 and zero(form(v0, w)) and zero(form(w, w) + M ** 2 - Q ** 2))
    rng = np.random.default_rng(7)
    Jn = np.array(J.tolist(), float)
    worst = 0.0
    for _ in range(200):
        Mn, Qn = rng.uniform(0.5, 2), rng.uniform(-0.4, 0.4)
        dl = np.sqrt(Mn ** 2 - Qn ** 2)
        Rn = complex(rng.uniform(-6, 6), rng.uniform(-3, 3))
        if abs(abs(Rn - Mn) - dl) < 0.05:
            continue
        v0n = np.array([1, 0, 0.5], complex)
        wn = np.array([Mn, Qn, -Mn / 2], complex)
        Yn = np.outer(wn, v0n.conj() @ Jn) - np.outer(v0n, wn.conj() @ Jn)
        tau = np.arctanh(dl / (Rn - Mn) + 0j) / dl
        g = sl.expm(tau * Yn) @ v0n
        vR = np.array([Rn, Qn, (Rn - 2 * Mn) / 2])
        worst = max(worst, np.abs(np.outer(g, vR) - np.outer(vR, g)).max() / (np.linalg.norm(g) * np.linalg.norm(vR)))
    ok('(a) the line of R is exp(tau Y) v0 at the complex parameter tanh(delta tau)/delta = 1/(R - M) (200 random cases, worst %.1e)' % worst, worst < 1e-10)

    # (b) spin is a displacement in the ortho block
    ok('(b) x^2 + y^2 + (z - i a)^2 = R^2 with x^2 + y^2 = (r^2 + a^2) sin^2(theta), z = r cos(theta)', zero((r ** 2 + a ** 2) * (1 - c ** 2) + (r * c - sp.I * a) ** 2 - R ** 2))
    xx, yy, zz = sp.symbols('x1 x2 x3', real=True)
    s1, s2, s3 = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])
    W = xx * s1 + yy * s2 + (zz - sp.I * a) * s3
    R2 = xx ** 2 + yy ** 2 + (zz - sp.I * a) ** 2
    ok("(b) -det(P + iP') = (x - i a)^2 for P = x.sigma, P' = -a sigma_3, and (P + iP')^2 = R^2", zero(-W.det() - R2) and all(zero(e) for e in (W * W - R2 * sp.eye(2))))
    ok('(b) near the ring R^2 = 2a(xi - i zeta) + xi^2 + zeta^2: a simple zero', zero((a + xi) ** 2 + (ze - sp.I * a) ** 2 - (2 * a * (xi - sp.I * ze) + xi ** 2 + ze ** 2)))
    an, eps = 1.3, 0.2
    t = np.linspace(0, 2 * np.pi, 20001)
    R2n = (an + eps * np.cos(t)) ** 2 + (eps * np.sin(t) - 1j * an) ** 2
    Rt = np.sqrt(np.abs(R2n)) * np.exp(1j * np.unwrap(np.angle(R2n)) / 2)
    ok('(b) one circuit of the ring carries R to -R (|R_end + R_start| = %.1e)' % abs(Rt[-1] + Rt[0]), abs(Rt[-1] + Rt[0]) < 1e-9)

    # (d) the static limit is a phase circle; the line of mass
    ok('(d) the pole of the horizon is a null line', zero(N.subs({c: 1, r: M + sp.sqrt(M ** 2 - a ** 2 - Q ** 2)})))
    ok('(d) relative to the line of mass n = (1, 0, -1/2): n.n = -1 and v(R) = M n + (R - M) v0 + Q e2',
       form(n, n) == -1 and zero(form(n, v0)) and zero(form(n, e2)) and all(zero(e) for e in (vec(R) - ((R - M) * v0 + M * n + Q * e2))))

    # (e) the second sheet is a sign
    U = sp.eye(3) - 2 * v0 * v0.H * J
    Y = w * v0.H * J - v0 * w.H * J
    ok('(e) the reflection in the line of flat space is in U(2,1), carries v(R) to v(2M - R) and Y to -Y',
       all(zero(e) for e in (U.H * J * U - J)) and all(zero(e) for e in (U * vec(R) - vec(2 * M - R))) and all(zero(e) for e in (U * Y * U.inv() + Y)))
    ok('(e) v(-R; M, Q) = -v(R; -M, -Q)', all(zero(e) for e in (vec(-R) + vec(R, -M, -Q))))
    u = x * v0 + (mu + sp.I * nu) * n
    rr = x + mu
    ok('(e) a turn gives the potential of Taub and NUT: Re(2 u3/u1) = (r^2 - 2 mu r - nu^2)/(r^2 + nu^2)',
       zero(sp.re(sp.expand_complex(2 * u[2] / u[0])) - (rr ** 2 - 2 * mu * rr - nu ** 2) / (rr ** 2 + nu ** 2)))

    # (f) the cubic
    ok('(f) Y^3 = (M^2 - Q^2) Y and det Y = 0', all(zero(e) for e in (Y ** 3 - (M ** 2 - Q ** 2) * Y)) and zero(Y.det()))
    worst = 0.0
    for _ in range(300):
        A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        X = (A + A.conj().T) / 2
        X -= np.trace(X).real / 3 * np.eye(3)
        B = 0.5 * np.trace(X @ X).real
        D = np.linalg.det(X).real
        th = np.arccos(np.clip(1.5 * np.sqrt(3) * D / B ** 1.5, -1, 1)) / 3
        lam = np.sort(2 * np.sqrt(B / 3) * np.cos(th + 2 * np.pi * np.arange(3) / 3))
        worst = max(worst, np.abs(lam - np.linalg.eigvalsh(X)).max())
    ok('(f) eigenvalues of a traceless matrix: 2 sqrt(B/3) cos(theta + 2 pi k/3), cos(3 theta) = (3 sqrt(3)/2) D/B^(3/2), B = tr X^2/2 (300 random cases, worst %.1e)' % worst, worst < 1e-10)
    Yn = np.array(Y.subs({M: 1.0, Q: 0.3}).tolist(), complex)
    ok('(f) the eigenvalues of Y are -delta, 0 and delta', np.allclose(np.sort(np.linalg.eigvals(Yn).real), [-np.sqrt(0.91), 0, np.sqrt(0.91)]))

    for name, b in out:
        print('  ok  ' if b else '  NO  ', name)
    print('%d of %d hold' % (sum(b for _, b in out), len(out)))
    return all(b for _, b in out)


if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
