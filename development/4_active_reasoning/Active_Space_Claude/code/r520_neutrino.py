#!/usr/bin/env python3
"""r520 -- what is held of a neutrino: names at the ends, masses in between
(paper "Unitarity in Response to Records", active_held, Section 9, Proposition "Names at the ends, masses in between", and the paragraphs after it).

Names e, mu, tau are the unit vectors of C^3; R is a Hermitian matrix (squares of masses in eV^2); a ray of the energy E over the distance L has the measure
L/E, and W = exp(-i R L/(2 E hbar c)). Measured values: JUNO, arXiv:2609.37895 (sin^2 theta_12, both differences of squares); Particle Data Group 2024 (sin^2 theta_13);
sin^2 theta_23 = 1/2 is a round number. m_1 = 0 unless said. NumPy and SciPy, a second.
Usage:  python r520_neutrino.py
"""
import math
import sys

import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(1501)
OK = []
HC = 1.973269804e-7                                                            # hbar c in eV m
S12, S13, S23, D21, D31 = .3036, .022, .5, 7.388e-5, 2.509e-3


def check(name, good):
    OK.append(bool(good))
    print('%-4s %s' % ('ok' if good else 'FAIL', name))


def haar(n=3):
    q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    return q * (np.diag(r) / abs(np.diag(r)))


def lines(s12, s13, s23, delta=0.):
    """The states of definite mass as columns, their components on e, mu, tau as rows."""
    a, b, c = (np.arcsin(np.sqrt(x)) for x in (s12, s13, s23))
    r23 = np.array([[1, 0, 0], [0, np.cos(c), np.sin(c)], [0, -np.sin(c), np.cos(c)]], complex)
    r13 = np.array([[np.cos(b), 0, np.sin(b) * np.exp(-1j * delta)], [0, 1, 0], [-np.sin(b) * np.exp(1j * delta), 0, np.cos(b)]])
    r12 = np.array([[np.cos(a), np.sin(a), 0], [-np.sin(a), np.cos(a), 0], [0, 0, 1]], complex)
    return r23 @ r13 @ r12


def tilt(v, beta):
    return np.eye(len(v)) + (np.exp(-1j * beta) - 1) * np.outer(v, v.conj())


U = lines(S12, S13, S23)
M2 = np.array([0, D21, D31])
R = U @ np.diag(M2) @ U.conj().T
angle = lambda m2, L, E: m2 * L / (2 * E * HC)                                 # in radians, L in m, E in eV


def flavor():
    worst = 0
    for _ in range(50):
        steps = [haar() for _ in range(6)]
        frames = [np.eye(3)] + [haar() for _ in range(5)] + [np.eye(3)]
        plain = np.linalg.multi_dot(steps[::-1])
        other = np.linalg.multi_dot([frames[i + 1] @ steps[i] @ frames[i].conj().T for i in range(6)][::-1])
        worst = max(worst, abs(abs(plain) ** 2 - abs(other) ** 2).max())
    check('(a) frames of one\'s own at five places on the way leave every chance between the names as it is: %.0e' % worst, worst < 1e-12)
    p = abs(plain) ** 2
    check('(a) the chances over the names add up to one at either end', abs(p.sum(0) - 1).max() < 1e-12 and abs(p.sum(1) - 1).max() < 1e-12)


def masses():
    worst = lines_ = 0
    for _ in range(50):
        V, m2, lam = haar(), rng.uniform(0, 3, 3), rng.uniform(0, 9)
        r = V @ np.diag(m2) @ V.conj().T
        W = expm(-1j * r * lam / 2)
        prod = np.linalg.multi_dot([tilt(V[:, i], m2[i] * lam / 2) for i in range(3)])
        worst = max(worst, abs(W - prod).max(), abs(W @ expm(-1j * r * .7) - expm(-1j * r * (lam + 1.4) / 2)).max())
        lines_ = max(lines_, max(np.linalg.norm(W @ V[:, i] - np.exp(-1j * m2[i] * lam / 2) * V[:, i]) for i in range(3)))
    check('(b) the passage is the product of three tilts by m^2 lambda/2 about orthogonal lines, and stretches add up: %.0e' % worst, worst < 1e-12)
    check('(b) these lines are its centrades: %.0e' % lines_, lines_ < 1e-12)
    m, E, L = .05, 1e6, 1.
    exact = L * m * m / (E + math.sqrt(E * E - m * m)) / HC                     # (E - p) L/hbar c without loss of digits
    check('(b) a quantum of 0.05 eV and 1 MeV falls behind the ray by the phase m^2 L/2E: ratio - 1 = %.0e' % (exact / angle(m * m, L, E) - 1), abs(exact / angle(m * m, L, E) - 1) < 1e-12)


def pure():
    v = rng.normal(size=3) + 1j * rng.normal(size=3)
    check('(c) without R every line is left alone and every name arrives as it was sent', np.allclose(expm(-1j * 0 * R) @ v, v))
    lam = np.linspace(0, 40, 7)
    same = max(abs(abs(expm(-1j * x * (R / D31 + .7 * np.eye(3)))) ** 2 - abs(expm(-1j * x * R / D31)) ** 2).max() for x in lam)
    equal = max(abs(abs(expm(-1j * x * .7 * np.eye(3))) ** 2 - np.eye(3)).max() for x in lam)
    check('(c) a common part of the squared masses changes no chance between names (%.0e), and three equal masses leave every name as it was sent (%.0e)' % (same, equal), max(same, equal) < 1e-12)
    R1 = np.diag([1., 2, 8]); mix = np.array([1, 1, 0]) / np.sqrt(2); v = (lambda q: q / np.linalg.norm(q))(rng.normal(size=3) + 1j * rng.normal(size=3))
    names = max(abs(abs(expm(-1j * x * R1)) ** 2 - np.eye(3)).max() for x in (.1, 2., 3.74))
    lost = max(1 - abs(mix @ expm(-1j * x * R1) @ mix) ** 2 for x in (.1, 2., 3.74))
    rays = max(1 - abs(v.conj() @ expm(-1j * x * 5 * np.eye(3)) @ v) ** 2 for x in (.1, 2., 3.74))
    check('(c) rates 1, 2, 8 on the names: every name arrives as itself (%.0e) and a mixture of names does not (%.2f); with equal rates every mixture does (%.0e)' % (names, lost, rays), names < 1e-12 and lost > .5 and abs(rays) < 1e-12)
    w0, V0 = np.linalg.eigh(R + 1e-5 * np.eye(3))
    bad = []
    for eps in (1e-2, 1e-6, 1e-10):
        w, V = np.linalg.eigh((R + 1e-5 * np.eye(3)) * eps)
        bad.append(max(abs(abs(V.conj().T @ V0) - np.eye(3)).max(), abs(np.sqrt(w / w0 / eps) - 1).max()))
    check('(c) R shrunk to 1e-10 of its size: masses go as the root of the factor, the lines stay: %.0e' % max(bad), max(bad) < 1e-9)
    z = np.array([1., 0.])
    A = np.diag([0., 1.])                                                      # the electromagnetic turn on radius and charge
    check('(d) the electromagnetic turn leaves the lift of the neutrino alone, for every R', np.allclose(expm(1.3j * A) @ z, z) and np.allclose(np.kron(expm(-.4j * R / D31), expm(1.3j * A)) @ np.kron(U[:, 0], z), np.kron(expm(-.4j * R / D31) @ U[:, 0], z)))


def seesaw():
    m, M = 1., 1e4
    w = np.linalg.eigvalsh([[0, m], [m, M]])
    check('a partner of the mass M that shows in no turn: masses %.8f and %.4f, against m^2/M = %.8f' % (abs(w[0]), w[1], m * m / M), abs(abs(w[0]) * M / m ** 2 - 1) < 1e-6)
    md, MR = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)), np.diag(rng.uniform(1, 3, 3)) * 1e4
    full = np.block([[np.zeros((3, 3)), md], [md.T, MR]])
    N = -md @ np.linalg.inv(MR) @ md.T
    a, b = np.sort(np.linalg.svd(full)[1])[:3], np.sort(np.sqrt(np.linalg.eigvalsh(N @ N.conj().T)))
    check('three names: the light masses are the roots of N N* with N = -m M^-1 m^T, to %.0e' % max(abs(a / b - 1)), max(abs(a / b - 1)) < 1e-6)


def places():
    """A hundred kilometers through rock, and the middle of the Sun."""
    GF, NA = 1.1663788e-23, 6.02214076e23                                      # eV^-2, and nucleons in a gram
    V = lambda rho_ye: math.sqrt(2) * GF * rho_ye * NA * 1e6 * HC ** 3          # sqrt(2) G_F n_e in eV, for density times electrons per nucleon in g/cm^3
    L, E = 1e5, 1e9
    a3, a2, ae = (math.degrees(x) for x in (angle(D31, L, E), angle(D21, L, E), V(2.7 * .5) * L / HC))
    check('100 km at 1 GeV: tilts of %.1f degrees about nu_3, %.2f about nu_2, and %.1f about the name e from the rock (V = %.2e eV)' % (a3, a2, ae, V(1.35)), abs(a3 - 36.4) < .1 and abs(a2 - 1.07) < .01 and abs(ae - 3) < .1)
    W = expm(-1j * (R / (2 * E) + np.diag([V(1.35), 0, 0])) * L / HC)
    print('     a mu arrives as mu with the chance %.3f, as e with %.4f' % (abs(W[1, 1]) ** 2, abs(W[0, 1]) ** 2))
    E = 8e6
    H = R / (2 * E) + np.diag([V(150 * .68), 0, 0])                            # density 150 g/cm^3, 0.68 electrons per nucleon in the middle of the Sun
    s = np.sort(abs(np.linalg.eigh(H)[1][0]) ** 2)[::-1]
    v = np.sort(abs(U[0]) ** 2)[::-1]
    check('middle of the Sun at 8 MeV: the shares of the name e in the three lines are %s, in empty space %s' % (np.round(s, 3), np.round(v, 3)), abs(s[0] - .9) < .03 and v[0] < .7)
    # what grows with what: a stream along the ray, a bend of the metric that tells names apart, and the squares of masses
    p = {}
    for k, f in (('stream, v_a A^a', lambda E_: 1.), ('metric, h_ab p^a p^b/2E', lambda E_: E_), ('squares of masses, m^2/2E', lambda E_: 1 / E_)):
        p[k] = math.log(f(2.) / f(1.)) / math.log(2)
    check('powers of the energy in the phase: %s' % ', '.join('%s %+d' % (k, round(x)) for k, x in p.items()), [round(x) for x in p.values()] == [0, 1, -1])


def cubic():
    worst = 0
    for _ in range(50):
        m, q = rng.uniform(0, 2), rng.normal(size=3)
        E = math.sqrt(m * m + q @ q)
        P = np.array([[E - q[2], -q[0] + 1j * q[1]], [-q[0] - 1j * q[1], E + q[2]]])
        X = np.zeros((3, 3), complex)
        X[:2, :2] = P
        X[2, 2] = -np.trace(P)
        worst = max(worst, abs(np.linalg.det(X).real + 2 * E * m * m))
    check('the cubic of a momentum is -2 E m^2: %.0e' % worst, worst < 1e-10)
    r = R - np.trace(R).real / 3 * np.eye(3)
    B, D = np.trace(r @ r).real / 2, np.linalg.det(r).real
    x = np.linalg.eigvalsh(r)
    check('the rates less their mean solve x^3 - B x - D = 0: %.0e' % max(abs(x ** 3 - B * x - D) / B ** 1.5), max(abs(x ** 3 - B * x - D)) / B ** 1.5 < 1e-12)
    top = lambda r_: np.linalg.det(r_).real / (2 * (np.trace(r_ @ r_).real / 6) ** 1.5)
    one = np.outer(U[:, 2], U[:, 2].conj()) - np.eye(3) / 3
    move = np.zeros((3, 3), complex)
    move[0, 2], move[2, 0] = .3 + .2j, .3 - .2j
    print('     D over the largest size that B allows: measured %.4f, a tilt about one line %.4f, a change of reference %.1f' % (top(r), top(one), np.linalg.det(move).real))
    check('measured it is 0.997, a tilt about one line has one and a change of reference zero', abs(top(r) - .997) < 5e-4 and abs(top(one) - 1) < 1e-12 and abs(np.linalg.det(move)) < 1e-15)
    t = np.trace(r @ one).real / np.trace(one @ one).real
    left = math.sqrt(np.trace((r - t * one) @ (r - t * one)).real / np.trace(r @ r).real)
    check('so the passage is nearly a tilt about nu_3: the two other rates differ by %.4f of the distance to the third, and %.1f percent of the size are left' % (D21 / D31, 100 * left), left < .035)


def where():
    e, same = np.array([1, 0, 0.]), np.ones(3) / math.sqrt(3)
    a = np.linalg.svd(np.array([e, same]))[2][2]                               # orthogonal to e and to (1,1,1)
    b = np.cross(same, a)
    T = np.stack([b, same, a], 1)
    s13, s12, s23 = T[0, 2] ** 2, T[0, 1] ** 2 / (1 - T[0, 2] ** 2), T[1, 2] ** 2 / (1 - T[0, 2] ** 2)
    check('one line without e, one the same for all names: (2,-1,-1)/sqrt 6 is left, sin^2 theta_13 = %.4f, theta_12 = %.4f, theta_23 = %.4f' % (s13, s12, s23), np.allclose(abs(b), np.array([2, 1, 1]) / math.sqrt(6)) and np.allclose([s13, s12, s23], [0, 1 / 3, 1 / 2]))
    print('     strays: theta_13 %.3f, theta_12 %.3f, and Weinberg\'s angle %.3f and %.3f' % (S13, 1 / 3 - S12, .25 - .2312, .25 - .2383))
    P = {'e': np.outer(e, e), 'same': np.outer(same, same)}
    swap = np.eye(3)[[0, 2, 1]]
    worst = 0
    for _ in range(50):                                                        # everything made of the common phase, the name e and the line of equal shares
        x = rng.normal(size=5)
        H = x[0] * np.eye(3) + x[1] * P['e'] + x[2] * P['same'] + x[3] * (P['e'] @ P['same'] + P['same'] @ P['e']) + x[4] * 1j * (P['e'] @ P['same'] - P['same'] @ P['e'])
        worst = max(worst, abs(H @ swap - swap @ H).max(), np.linalg.norm(H @ a - (a @ H @ a) * a), abs(expm(-1j * H)[0] @ a))
    check('whatever is made of the common phase, the name e and the line of equal shares treats mu and tau alike and leaves (0,1,-1)/sqrt 2 without e: %.0e' % worst, worst < 1e-12)
    rel, tau = 0, 0
    for _ in range(200):                                                       # the names e and mu turned against the lines, alike at both ends, by any angle and phase
        al, ph = rng.uniform(0, .6), rng.uniform(0, 6.28)
        V = np.array([[np.cos(al), np.sin(al) * np.exp(1j * ph), 0], [-np.sin(al) * np.exp(-1j * ph), np.cos(al), 0], [0, 0, 1]])
        Un = V.conj().T @ T
        q13 = abs(Un[0, 2]) ** 2
        rel, tau = max(rel, abs((1 - abs(Un[1, 2]) ** 2 / (1 - q13)) * (1 - q13) - .5)), max(tau, abs(abs(Un[2]) ** 2 - np.array([1, 2, 3]) / 6).max())
    check('names e and mu turned alike at both ends: the shares of tau stay 1/6, 1/3, 1/2 (%.0e) and cos^2 theta_23 cos^2 theta_13 = 1/2 (%.0e), so sin^2 theta_23 = %.4f' % (tau, rel, 1 - .5 / (1 - S13)), max(rel, tau) < 1e-12)
    print('     the measured theta_12 is %.1f standard errors from 1/3' % ((1 / 3 - S12) / .0064))
    blur = [abs(lines(x, 0., y)[0, 2]) for x, y in rng.uniform(size=(20, 2))]
    r = rng.normal(size=(400, 3)) * .15 + e
    r /= np.linalg.norm(r, axis=1)[:, None]
    check('renderings that disagree about the name e give it a share in that line: %.4f in the mean, against %.0e where they agree' % (np.mean((r @ a) ** 2), max(blur)), np.mean((r @ a) ** 2) > .005 and max(blur) < 1e-15)
    loose = [lines(x, 0., y) for x, y in rng.uniform(size=(50, 2))]
    check('the first demand alone leaves theta_12 and theta_23 open', max(abs(u[0, 2]) for u in loose) < 1e-15 and np.ptp([abs(u[0, 1]) ** 2 for u in loose]) > .8)
    s = abs(U[0]) ** 2
    print('     shares of e in nu_1, nu_2, nu_3: %.3f, %.3f, %.3f; with the normal order the squares of the masses rise as the shares fall' % tuple(s))
    check('shares of e fall from nu_1 to nu_3 as the rates rise', s[0] > s[1] > s[2] and M2[0] < M2[1] < M2[2])


if __name__ == '__main__':
    for f in (flavor, masses, pure, seesaw, places, cubic, where):
        f()
    print('%d of %d hold' % (sum(OK), len(OK)))
    sys.exit(0 if all(OK) else 1)
