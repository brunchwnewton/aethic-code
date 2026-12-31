#!/usr/bin/env python3
"""r520_round1516.py   (December 30, 2026)

Checks for what R1516 adds to Paper II ("Three names"), and for ChatGPT's note on the two possible weak currents.

A  The two hands on the exterior algebra of the lifts: the turns of the lifts, and the product with the area and its
   removal; the product with the neutral vector exchanges them; what keeps the number of factors.
B  The charges of a family: the hypercharge as the turn that leaves the empty slot alone, the anomalies of the
   fifteen states without that slot, and the second charge as the charge with the names complemented.
C  The angle as a count, and the area of two lifts of a rendering.
D  ChatGPT's model in which records select a hand (in the record, not in the paper).

Needs NumPy and SciPy. A few seconds.
"""
import math

import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(1516)
good = all_ = 0


def ok(name, val, note=''):
    global good, all_
    all_ += 1
    good += bool(val)
    print(('  ok    ' if val else '  FAILS ') + name + ('  [' + note + ']' if note else ''))


def modes(n):
    """the removal of one factor in each of n slots, as matrices on the exterior algebra"""
    a, z, e = np.array([[0, 1], [0, 0.0]]), np.diag([1, -1.0]), np.eye(2)
    out = []
    for i in range(n):
        m = np.array([[1.0]])
        for j in range(n):
            m = np.kron(m, z if j < i else (a if j == i else e))
        out.append(m)
    return out


com = lambda x, y: x @ y - y @ x


def hands():
    print('A. The two hands on the exterior algebra of the lifts')
    ar, ac = modes(2)
    N = ar.T @ ar + ac.T @ ac
    L = [ar.T @ ac, ac.T @ ar, (ar.T @ ar - ac.T @ ac) / 2]                      # raises, lowers, third: turns of the lifts
    R = [ac @ ar, ar.T @ ac.T, (np.eye(4) - N) / 2]                              # removal of the area, product with it, third
    su2 = lambda T: np.allclose(com(T[0], T[1]), 2 * T[2]) and np.allclose(com(T[2], T[0]), T[0]) and np.allclose(com(T[2], T[1]), -T[1])
    ok('the turns of the lifts and the product with the area r^c and its removal are two copies of su(2) that commute: spin(4)', su2(L) and su2(R) and all(np.allclose(com(x, y), 0) for x in L for y in R))
    ok('the first keep the number of factors, the second change it by two', all(np.allclose(com(N, x), 0) for x in L) and np.allclose(com(N, R[0]), -2 * R[0]) and np.allclose(com(N, R[1]), 2 * R[1]))
    J = ar + ar.T                                                               # the product with the neutral vector and its removal
    img = [J @ x @ J for x in L]
    ok('the product with the neutral vector together with its removal is its own inverse and exchanges the two copies', np.allclose(J @ J, np.eye(4)) and all(any(np.allclose(i, s * r) for s in (1, -1)) for i, r in zip(img, R)) and np.allclose(com(J, ac.T @ ac), 0))
    al = np.linspace(0, 2 * math.pi, 16, endpoint=False)
    mean = lambda A: sum(expm(1j * a * N) @ A @ expm(-1j * a * N) for a in al) / len(al)
    ok('what keeps the number of factors holds the first copy whole and nothing of the raising and lowering of the second', all(np.allclose(mean(x), x) for x in L) and np.allclose(mean(R[0]), 0) and np.allclose(mean(R[1]), 0))


def charges():
    print('B. The charges of a family')
    st = [(k, nr, nc) for k, mult in ((0, 1), (2, 3), (3, 1), (1, 3)) for nr in (0, 1) for nc in (0, 1) for _ in range(mult)]
    k, nr, nc = (np.array(v, float) for v in zip(*st))
    Q, BL, T3L, T3R = k / 3 - nc, 2 * k / 3 - 1, (nr - nc) / 2, (1 - nr - nc) / 2
    Y = T3R + BL / 2
    ok('the hypercharge k/3 - N/2 is T3_R + (B-L)/2, and the charge is T3_L + Y', np.allclose(Y, k / 3 - (nr + nc) / 2) and np.allclose(Q, T3L + Y))
    Qo = Q - BL
    ok('the second charge Q - (B-L) is the charge with the names complemented, k -> 3 - k, and is T3_L + T3_R - (B-L)/2', np.allclose(Qo, (3 - k) / 3 - nc) and np.allclose(Qo, T3L + T3R - BL / 2))
    par = (k == 0) | (k == 2)                                                   # the sixteen particles of a family
    left = (nr + nc) % 2 == 1
    sign = np.where(left, 1.0, -1.0)
    empty = par & (k == 0) & (nr + nc == 0)
    worst16 = worst15 = 0
    for _ in range(81):
        a, b = rng.normal(size=2)
        H = a * T3R + b * BL / 2
        worst16 = max(worst16, abs((sign * H)[par].sum()), abs((sign * H ** 3)[par].sum()))
        m = par & ~empty
        worst15 = max(worst15, abs((sign * H)[m].sum() - (a - b) / 2), abs((sign * H ** 3)[m].sum() - ((a - b) / 2) ** 3))
    ok('with the empty slot no turn a T3_R + b (B-L)/2 has an anomaly; without it the fifteen have its charge (a-b)/2 and the cube of it', worst16 < 1e-12 and worst15 < 1e-12 and abs(Y[empty][0]) < 1e-15, 'so only the hypercharge, a = b, is left')


def angle():
    print('C. The angle as a count, and the area of two lifts')
    worst = 0
    for _ in range(20):
        S = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
        H = S + S.conj().T
        h = np.linalg.eigvalsh(H)
        ext = np.array([0, h[0], h[1], h[0] + h[1]])                             # neither, one, the other, both
        z = rng.normal(size=(400000, 2)) + 1j * rng.normal(size=(400000, 2))
        z /= np.linalg.norm(z, axis=1)[:, None]
        mc = np.mean(np.einsum('ni,ij,nj->n', z.conj(), H, z).real ** 2)
        tr = (H @ H).trace().real + H.trace().real ** 2
        worst = max(worst, abs((ext ** 2).sum() - tr) / tr, abs(6 * mc - tr) / tr)
    ok('the trace of a squared turn over neither, radius, charge and both is tr H^2 + (tr H)^2, six times its mean square over the lifts', worst < 0.01, 'largest relative miss %.0e (sampled)' % worst)
    def sin2(states):                                                           # (T3, Y, how many)
        t3, y = sum(m * t * t for t, y_, m in states), sum(m * y_ * y_ for t, y_, m in states)
        return t3 / (t3 + y)
    lep = [(0.5, -0.5, 1), (-0.5, -0.5, 1), (0, 0, 1), (0, -1, 1)]
    qu = [(0.5, 1 / 6, 3), (-0.5, 1 / 6, 3), (0, 2 / 3, 3), (0, -1 / 3, 3)]
    v = (sin2(lep[:2]), sin2(lep), sin2(lep + qu))
    ok('counted over the doublet, over the four leptons and over a family the angle has sin^2 = 1/2, 1/4 and 3/8', np.allclose(v, (0.5, 0.25, 0.375)), '%.4f, %.4f, %.4f' % v)
    worst = 0
    for _ in range(50):
        n = rng.integers(2, 6)
        w = rng.dirichlet(np.ones(n))
        z = rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2))
        z /= np.linalg.norm(z, axis=1)[:, None]
        rho = (w[:, None, None] * z[:, :, None] * z[:, None, :].conj()).sum(0)
        area = sum(w[i] * w[j] * abs(z[i, 0] * z[j, 1] - z[i, 1] * z[j, 0]) ** 2 for i in range(n) for j in range(n))
        worst = max(worst, abs(area - (1 - (rho @ rho).trace().real)), abs(area - 2 * np.linalg.det(rho).real))
    f = lambda s2: (1 - 3 * s2 / (1 - s2)) / 2
    ok('two lifts drawn from one rendering span the mean square area 1 - tr rho^2 = 2 det rho, which is (1 - 3 tan^2 theta)/2', worst < 1e-12, 'nothing at 30 degrees; %.4f for sin^2 = 0.231 and %.4f for 0.238' % (f(0.231), f(0.238)))


def selection():
    print("D. ChatGPT's model in which records select a hand")
    n, m, r = 6, 4, 3
    S = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    Dm = np.eye(n) + 0.3 * (S @ S.conj().T) / n                                  # the comparison matrix of either hand
    B = (rng.normal(size=(n, m)) + 1j * rng.normal(size=(n, m))) / math.sqrt(n)
    M = B.conj().T @ np.linalg.solve(Dm, B)
    s = math.sqrt(0.4 / np.linalg.eigvalsh(M).max())                             # the largest strength is 0.4
    a = s * s * np.linalg.eigvalsh(M)
    worst = 0
    costs = {}
    for eta in (0.0, 0.6, 0.95, 1.0):
        vL = np.zeros(r, complex)
        vL[0] = 1
        vR = np.array([eta, math.sqrt(1 - eta * eta), 0], complex)
        for x in np.linspace(0, 1, 11):
            CL = s * math.sqrt(x) * np.kron(vL.conj()[None, :], B)
            CR = s * math.sqrt(1 - x) * np.kron(vR.conj()[None, :], B)
            Z = np.zeros((n, n))
            full = np.block([[Dm, Z, -CL], [Z, Dm, -CR], [-CL.conj().T, -CR.conj().T, np.eye(r * m)]])
            F = np.linalg.slogdet(full)[1] - 2 * np.linalg.slogdet(Dm)[1]
            want = np.log(1 - a + a * a * (1 - eta * eta) * x * (1 - x)).sum()
            worst = max(worst, abs(F - want))
            costs[(eta, round(x, 1))] = F
    ok('its cost is the sum of ln[1 - a_j + a_j^2 (1 - eta^2) x (1 - x)] over the strengths a_j', worst < 1e-10, 'equal shares above one hand alone: ' + ', '.join('%.4f at overlap %.2f' % (costs[(e, 0.5)] - costs[(e, 0.0)], e) for e in (0.0, 0.6, 0.95, 1.0)))
    ok('so one hand alone costs least whenever the two returns can be told apart, and nothing chooses which', all(costs[(e, 0.5)] > costs[(e, 0.0)] + 1e-6 and abs(costs[(e, 0.0)] - costs[(e, 1.0)]) < 1e-10 for e in (0.0, 0.6, 0.95)) and abs(costs[(1.0, 0.5)] - costs[(1.0, 0.0)]) < 1e-10)
    A_, B_ = [0, 1], [2, 3]                                                      # two regions that take opposite hands
    DA, DB = np.eye(2) - s * s * M[np.ix_(A_, A_)], np.eye(2) - s * s * M[np.ix_(B_, B_)]
    wall = np.linalg.slogdet(DA)[1] + np.linalg.slogdet(DB)[1] - np.linalg.slogdet(np.eye(m) - s * s * M)[1]
    wa, Ua = np.linalg.eigh(DA)
    wb, Ub = np.linalg.eigh(DB)
    T = (Ua / np.sqrt(wa)) @ Ua.conj().T @ (s * s * M[np.ix_(A_, B_)]) @ (Ub / np.sqrt(wb)) @ Ub.conj().T
    ok('a boundary between two regions of opposite hands costs -ln det(1 - T^dagger T), whatever the overlap', abs(wall + np.linalg.slogdet(np.eye(2) - T.conj().T @ T)[1]) < 1e-10 and wall > 0, '%.5f in this example' % wall)


if __name__ == '__main__':
    hands()
    charges()
    angle()
    selection()
    print('%d of %d checks hold' % (good, all_))
