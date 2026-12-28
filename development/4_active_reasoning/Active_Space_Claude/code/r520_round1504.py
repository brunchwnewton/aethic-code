"""Checks for the statements added in round R1504 (December 28, 2026), paper by paper.
Run: python r520_round1504.py      (needs numpy, scipy and sympy; a few seconds)

  1  Paper IV, the guide: the two parts of the leaf's function near the mass and far out, and what each gives to the circular speed
  2  Paper IV: the chance of the fit to the 13 clustering distances, with two fitted numbers
  3  Paper II: the dust that compensates a center on the events, for the two kernels
  4  Paper I: two rates keep a readout and give no single cosine
  5  the count paper: the second variation of the chance in the logarithms of the strengths, and what happens at half of the ends
  6  the count paper: the weighted number of networks as a permanent, and van der Waerden's bound
  7  the paradox paper: a state of two copies that does not depend on their order and is changed by the exchange of the amplitudes alone
  8  the vertex paper: three real massless momenta on their shells are parallel, and the light-front vertex vanishes
  9  the paper on unitarity: a qubit of which one record is made
The checks of the event paper's statement for measures are in r520_event.py.
"""
import itertools
import math

import numpy as np
import sympy as sp
from scipy import stats

rng = np.random.default_rng(1504)
RES = []


def ok(text, cond):
    RES.append(bool(cond)); print('  %s %s' % ('ok  ' if cond else 'FAIL', text))


def sphere(n):
    z = rng.normal(size=(n, 4)); return z / np.linalg.norm(z, axis=1)[:, None]


def green(X):
    """The inverse chord between places of the unit three-sphere, zero for a place with itself."""
    d = np.linalg.norm(X[:, None] - X[None], axis=2); np.fill_diagonal(d, 1); g = 1 / d; np.fill_diagonal(g, 0); return g


def scale(C, kp, km, rounds):
    a = np.ones(len(kp)); b = np.ones(len(kp))
    with np.errstate(all='ignore'):
        for _ in range(rounds):
            a = kp / (C @ b); b = km / (a @ C)
    return a, b


def leaf():
    print('1. the leaf\'s function')
    x, chi, t, y = sp.symbols('x chi t y', positive=True)
    Fx = sp.Rational(1, 2) * (x + 1 / x) - 4 / (x + 1 / x); F3 = 1 / sp.sin(chi) - 2 * sp.sin(chi)
    near = sp.series(Fx, x, 0, 3).removeO(); far = sp.series(Fx.subs(x, 1 / y), y, 0, 3).removeO()
    ok('F3 = (x + 1/x)/2 - 4/(x + 1/x) with x = tan(chi/2) is cos 2chi / sin chi; near the mass it is %s, far out %s in 1/x' % (near, far.subs(y, x)),
       sp.simplify(F3.subs(chi, 2 * sp.atan(x)) - Fx) == 0 and sp.simplify(F3 - sp.cos(2 * chi) / sp.sin(chi)) == 0
       and sp.simplify(near - (1 / (2 * x) - sp.Rational(7, 2) * x)) == 0 and sp.simplify(far - (1 / (2 * y) - sp.Rational(7, 2) * y)) == 0)
    first, second = (x + 1 / x) / 2, -4 / (x + 1 / x)
    ok('the first part is 1/sin chi, Newton\'s 1/2x near the mass, and the second is -2 sin chi, which is -4x there: the second outweighs the first in the linear term alone',
       sp.simplify(first - (1 / sp.sin(chi)).subs(chi, 2 * sp.atan(x))) == 0 and sp.simplify(second + (2 * sp.sin(chi)).subs(chi, 2 * sp.atan(x))) == 0
       and sp.series(first, x, 0, 2).removeO() == 1 / (2 * x) + x / 2 and sp.series(second, x, 0, 2).removeO() == -4 * x)
    U1 = sp.simplify(-sp.tan(chi) * sp.diff(1 / sp.sin(chi), chi)); U2 = sp.simplify(-sp.tan(chi) * sp.diff(-2 * sp.sin(chi), chi))
    ok('circular speed squared over GM/l: the first part gives %s and the second %s, at the equator 1 and 2; together (1 + 3t^2)/(t sqrt(1 + t^2)) with t = tan chi' % (U1, U2),
       sp.limit(U1, chi, sp.pi / 2) == 1 and sp.limit(U2, chi, sp.pi / 2) == 2 and sp.simplify((U1 + U2).subs(chi, sp.atan(t)) - (1 + 3 * t ** 2) / (t * sp.sqrt(1 + t ** 2))) == 0)


def clustering():
    print('2. the clustering distances (chi^2 from r520_static_sky.py, section D)')
    a, b = stats.chi2.sf(40.7, 11), stats.chi2.sf(10.5, 11)
    ok('13 distances, two fitted numbers (density and length of the pattern), 11 degrees of freedom: the static sky with chi^2 = 40.7 has the chance %.1e, 3 in 100,000; '
       'the flat model with 10.5 has %.2f' % (a, b), 2.5e-5 < a < 3.5e-5 and .4 < b < .6)


def dust():
    print('3. the dust that compensates a center on the events (unit radius, mass m = 1)')
    chi = sp.symbols('chi', positive=True)
    F0 = (1 - 2 * chi / sp.pi) * sp.cos(chi) / sp.sin(chi); F3 = sp.cos(2 * chi) / sp.sin(chi)
    lap = lambda F: sp.simplify(sp.diff(sp.sin(chi) ** 2 * sp.diff(F, chi), chi) / sp.sin(chi) ** 2)
    tot = lambda F, a, b: sp.simplify(sp.integrate(-lap(F) * sp.sin(chi) ** 2, (chi, a, b)))       # density -Laplacian/4 pi, volume element 4 pi sin^2
    ok('Laplacian of F0 is %s and of F3 it is %s times F3; the dust weighs %s and %s in all; for F3 it is positive within chi < pi/4, %s there and %s beyond'
       % (lap(F0), sp.simplify(lap(F3) / F3), tot(F0, 0, sp.pi / 2), tot(F3, 0, sp.pi / 2), tot(F3, 0, sp.pi / 4), tot(F3, sp.pi / 4, sp.pi / 2)),
       lap(F0) == 4 / sp.pi and sp.simplify(lap(F3) / F3) == -3 and tot(F0, 0, sp.pi / 2) == -1 and tot(F3, 0, sp.pi / 2) == -1 and tot(F3, 0, sp.pi / 4) == sp.sqrt(2) - 1)


def rates():
    print('4. two rates')
    def G(s):
        c1, s1, c2, s2 = math.cos(s), math.sin(s), math.cos(2 * s), math.sin(2 * s)
        return np.array([[c1, -s1, 0, 0], [s1, c1, 0, 0], [0, 0, c2, -s2], [0, 0, s2, c2]])
    u = np.array([1, 0, 1, 0.]) / math.sqrt(2); ss = np.linspace(0, 7, 400); f = np.array([u @ G(s) @ u for s in ss]); v = rng.normal(size=4)
    w = np.abs(f - (np.cos(ss) + np.cos(2 * ss)) / 2).max(); keep = max(abs((G(s) @ v) @ (G(s) @ v) - v @ v) for s in ss)
    miss = min(np.abs(f - np.cos(k * ss)).max() for k in np.linspace(.1, 3, 2901))
    ok('planes turned at the rates 1 and 2 keep the readout (%.0e), a vector with equal shares has the pair function (cos s + cos 2s)/2 (%.0e), '
       'and no single cosine comes nearer to it than %.2f' % (keep, w, miss), keep < 1e-12 and w < 1e-12 and miss > .5)


def second_variation():
    print('5. the count: second variation, and half of the ends')
    def ell(w, C, kp, km):
        n = len(kp); return -(C * np.exp(w[:n, None] + w[None, n:])).sum() + kp @ w[:n] + km @ w[n:]
    worst = 0; nulls = []; top = []
    for n in (3, 4, 5, 6):
        C = 2 * green(sphere(n)) / .7; kp = rng.integers(1, 6, n).astype(float); km = rng.permutation(kp); w = rng.normal(size=2 * n) * .3
        L = C * np.exp(w[:n, None] + w[None, n:]); H = np.zeros((2 * n, 2 * n))
        for i in range(n):
            for j in range(n):
                if i != j:
                    e = np.zeros(2 * n); e[i] = 1; e[n + j] = 1; H -= L[i, j] * np.outer(e, e)
        h = 1e-4; E = np.eye(2 * n); Hn = np.zeros_like(H)
        for a in range(2 * n):
            for b in range(2 * n):
                Hn[a, b] = (ell(w + h * E[a] + h * E[b], C, kp, km) - ell(w + h * E[a] - h * E[b], C, kp, km) - ell(w - h * E[a] + h * E[b], C, kp, km) + ell(w - h * E[a] - h * E[b], C, kp, km)) / (4 * h * h)
        ev = np.linalg.eigvalsh(H); worst = max(worst, np.abs(H - Hn).max() / np.abs(H).max()); nulls.append(int((np.abs(ev) < 1e-9 * np.abs(ev).max()).sum())); top.append(ev[ev < -1e-9 * np.abs(ev).max()].max())
        worst = max(worst, np.abs(H @ np.r_[np.ones(n), -np.ones(n)]).max())
    ok('in the logarithms of the strengths the logarithm of the chance has the second variation -sum M_ij (du_i + dv_j)^2/eps (finite differences agree to %.0e); '
       'it vanishes for the factor of p+ with its inverse for p- alone (%s) and is negative otherwise' % (worst, nulls), worst < 1e-6 and nulls == [1] * 4 and max(top) < 0)
    C = 2 * green(sphere(4)) / .7; out = []
    for kp, km in (([2, 2, 3, 1], [3, 2, 1, 2]), ([4, 1, 2, 1], [4, 2, 1, 1]), ([5, 1, 1, 1], [4, 2, 1, 1])):
        kp, km = np.array(kp, float), np.array(km, float); r = []
        for rounds in (100, 10000):
            a, b = scale(C, kp, km, rounds); L = a[:, None] * C * b[None]; r.append((np.abs(L.sum(1) - kp).max() + np.abs(L.sum(0) - km).max(), L[1:, 1:].sum()))
        out.append(r)
    ok('every body below half of the ends: the sums are met (%.0e); one body with just half: they are missed by %.0e after 100 rounds and %.0e after 10,000, '
       'and the relations among the others go to zero (%.0e); one body above half: no table has these sums, and the fit runs away'
       % (out[0][1][0], out[1][0][0], out[1][1][0], out[1][1][1]), out[0][1][0] < 1e-12 and 50 < out[1][0][0] / out[1][1][0] < 200 and out[1][1][1] < 1e-3 and not out[2][1][0] < 1e-3)


def permanent():
    print('6. the count: networks and a permanent')
    def perm(B):
        tot = 0.0
        for p in itertools.permutations(range(B.shape[0])):
            v = 1.0
            for r, c in enumerate(p):
                v *= B[r, c]
                if v == 0: break
            tot += v
        return tot

    def tables(kp, km):
        n = len(kp); cells = [(i, j) for i in range(n) for j in range(n) if i != j]

        def rec(idx, N):
            if idx == len(cells):
                if all(sum(N[i]) == kp[i] for i in range(n)) and all(sum(N[i][j] for i in range(n)) == km[j] for j in range(n)): yield [r[:] for r in N]
                return
            i, j = cells[idx]
            for v in range(min(kp[i] - sum(N[i]), km[j] - sum(N[r][j] for r in range(n))) + 1):
                N[i][j] = v; yield from rec(idx + 1, N)
            N[i][j] = 0
        yield from rec(0, [[0] * n for _ in range(n)])
    worst = 0; rows = []
    for kp, km in (([2, 1, 1], [1, 2, 1]), ([2, 2, 1], [1, 2, 2]), ([1, 1, 1, 1], [1, 1, 1, 1]), ([3, 1, 2], [2, 3, 1]), ([2, 2, 3], [3, 2, 2])):
        n = len(kp); C = 2 * green(sphere(n)) / .7; K = sum(kp)
        Z = sum(np.prod([C[i, j] ** N[i][j] / math.factorial(N[i][j]) for i in range(n) for j in range(n) if i != j]) for N in tables(kp, km))
        r_ = [i for i in range(n) for _ in range(kp[i])]; c_ = [j for j in range(n) for _ in range(km[j])]
        B = np.array([[C[r, c] if r != c else 0.0 for c in c_] for r in r_]); worst = max(worst, abs(Z * np.prod([math.factorial(k) for k in kp + km]) / perm(B) - 1))
        a, b = scale(C, np.array(kp, float), np.array(km, float), 20000); L = a[:, None] * C * b[None]; least = L.sum() - np.array(kp) @ np.log(a) - np.array(km) @ np.log(b)
        D = np.array([[L[r, c] / (kp[r] * km[c]) if r != c else 0.0 for c in c_] for r in r_])
        waerden = K * math.log(K) + K - math.lgamma(K + 1) + sum(math.lgamma(k + 1) - k * math.log(k) for k in kp + km)
        rows.append((least - math.log(Z), waerden, sum(1 + math.log(k) / 2 for k in kp + km), max(np.abs(D.sum(0) - 1).max(), np.abs(D.sum(1) - 1).max()), perm(D) * K ** K / math.factorial(K)))
    ok('times the factorials of the ends the weighted number of networks is the permanent of the matrix with 2G_ij/eps for a plus end of i and a minus end of j, zero for j = i '
       '(five sets of counts, worst %.0e)' % worst, worst < 1e-12)
    ok('at the least value the matrix of the M_ij/(eps k_i+ k_j-) has the sums one in rows and columns (%.0e), its permanent is K!/K^K times %s, never less than one, '
       'and the least value exceeds the logarithm of the number by %s, below van der Waerden\'s %s and the sum of 1 + ln k/2, %s'
       % (max(r[3] for r in rows), ' '.join('%.2f' % r[4] for r in rows), ' '.join('%.2f' % r[0] for r in rows), ' '.join('%.2f' % r[1] for r in rows), ' '.join('%.2f' % r[2] for r in rows)),
       max(r[3] for r in rows) < 1e-9 and all(r[4] >= 1 and 0 < r[0] <= r[1] < r[2] for r in rows))


def copies():
    print('7. two copies')
    d = 3; I2 = np.eye(d * d) / d ** 2; S = np.zeros((d * d, d * d))
    for i in range(d):
        for j in range(d): S[i * d + j, j * d + i] = 1
    V, _ = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))); VV = np.kron(V, V); sym = (np.eye(d * d) + S) / (d * (d + 1))
    w1 = max(np.abs(S @ I2 @ S.T - I2).max(), np.abs(VV @ I2 @ VV.conj().T - I2).max()); c1 = np.abs(S @ I2 - I2).max()
    w2 = max(np.abs(S @ sym @ S.T - sym).max(), np.abs(VV @ sym @ VV.conj().T - sym).max(), np.abs(S @ sym - sym).max())
    ok('1/d^2 on two copies does not depend on their order and keeps a common change of basis (%.0e), and the exchange of the amplitudes alone changes it (by %.2f); '
       'the state (1 + S)/d(d+1) of the symmetric subspace is kept by all three (%.0e)' % (w1, c1, w2), w1 < 1e-12 and c1 > .1 and w2 < 1e-12)


def legs():
    print('8. three massless legs')
    w = 0; cv = lambda: rng.normal(size=2) + 1j * rng.normal(size=2)
    for _ in range(200):
        lam = cv(); Z1, Z2 = cv(); p1, p2 = abs(Z1) ** 2 * np.outer(lam, lam.conj()), abs(Z2) ** 2 * np.outer(lam, lam.conj())
        w = max(w, abs(np.linalg.det(p1 + p2)), abs(p1[0, 0].real * p2[0, 1] - p2[0, 0].real * p1[0, 1]))
    d = 9
    for _ in range(200):
        a, b = cv(), cv(); d = min(d, abs(np.linalg.det(np.outer(a, a.conj()) + np.outer(b, b.conj()))))
    q = lambda: rng.normal() + 1j * rng.normal(); e = 0                                     # light front: energy q qbar / p+; its balance is |P|^2/(p1+ p2+ (p1+ + p2+))
    for _ in range(200):
        p1, p2 = rng.uniform(.2, 2, 2); q1, q2 = q(), q(); P = p1 * q2 - p2 * q1
        e = max(e, abs(abs(q1) ** 2 / p1 + abs(q2) ** 2 / p2 - abs(q1 + q2) ** 2 / (p1 + p2) - abs(P) ** 2 / (p1 * p2 * (p1 + p2))))
    ok('two real massless momenta add up to a massless one only if they are parallel (sum of two that are not: determinant at least %.0e), and for parallel ones P = p1+ q2 - p2+ q1 = 0 (%.0e); '
       'on the light front the energy that is not conserved is |P|^2/(p1+ p2+ p3+) (%.0e), so the vertex vanishes where it is' % (d, w, e), w < 1e-10 and d > 1e-6 and e < 1e-10)


def qubit():
    print('9. a qubit and one record')
    plus = np.array([1, 1]) / math.sqrt(2); rho = np.outer(plus, plus); P = (np.diag([1., 0]), np.diag([0, 1.]))
    left = sum(p @ rho @ p for p in P); joint = sum(np.kron(p @ plus, e) for p, e in zip(P, np.eye(2)))
    ok('record left open: the even mixture, of purity %.2f, where a unitary map would keep 1; with the record counted in: a vector of length %.3f, (|00> + |11>)/sqrt 2'
       % (np.trace(left @ left), np.linalg.norm(joint)), abs(np.trace(left @ left) - .5) < 1e-12 and np.allclose(left, np.eye(2) / 2) and np.allclose(joint, np.array([1, 0, 0, 1]) / math.sqrt(2)))


def main():
    leaf(); clustering(); dust(); rates(); second_variation(); permanent(); copies(); legs(); qubit()
    print('%d of %d hold' % (sum(RES), len(RES)))
    return all(RES)


if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
