#!/usr/bin/env python3
"""r520_round1517.py   (December 30, 2026)

Checks for the corrections of R1517, after ChatGPT's review of R1515 and R1516.

A  The correlation of a massless quantum on the leaf, harmonic by harmonic, by integration, on the sphere of lifts
   and on the leaf of lines (network paper).
B  The second charge as an operation on the names, and the anomalies of the fifteen states (Paper II).
C  Matter that its pressure holds at rest: the sum of the tides (network paper, Paper III).
D  A smooth leaf on which a pressure holds the matter, with every equation checked. The example is ChatGPT's
   (review of R1516); the checks are written anew, in other coordinates.
E  A share of the records and the reference that it selects (records paper).

Then what holds of ChatGPT's note "Before the scaffolding settles", each claim computed anew and in another way:

F  The hands of the five multiplets of a family from the anomalies (Paper II).
G  The one invariant connection of the lifts over the references, and what it can turn (Paper II).
H  Three null lines with k counts each: the contrast of a phase that reads a ratio of clocks, for all references
   that the counts leave, and the weight of three records as a function of the phase of their cubic (network paper).
I  The sum over all counts as a determinant, the sum of chains as a field with a lower mass term (network paper).
J  Potentials from several frames: six give all sixteen components to first order, sixteen give them exactly.
K  The square of the profile of a record seen from a reference.

And of ChatGPT's note "How much of a quantum Lagrangian can the scaffolding supply?":

L  One mass and one derivative on two admitted spaces that turn: the link of the two hands from the kernel between
   two references, equal masses for both right-handed slots, one law at two distances with different overlaps of
   the records and opposite responses, and the turn that a moving marker adds (Paper II).

And of a second review by ChatGPT, of the papers as they stand on the author's site:

M  Three reports and how well they fix a list: for two references at the distance one, at a right angle in one
   complex line, the best power lies between ln 3/4 and ln 3/ln(3/q) (event paper; the bound from above is ChatGPT's).
N  The heat of one quantum is an even mixture of references once it is divided by its trace (records paper).

Needs NumPy and SciPy. About a minute.
"""
import itertools
import math

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.special import gamma, loggamma
from scipy.stats import qmc

good = all_ = 0


def ok(name, val, note=""):
    global good, all_
    all_ += 1
    good += bool(val)
    print(("  ok    " if val else "  FAILS ") + name + ("  [" + note + "]" if note else ""))


def correlation():
    print("A. The correlation of a massless quantum, harmonic by harmonic (l = 1)")
    C = lambda c: 1 / (16 * math.pi ** 2 * math.sin(c / 2) ** 2)                 # G^2/(4 pi^2), G the inverse chord
    Z = lambda j, c: math.sin((j + 1) * c) / ((j + 1) * math.sin(c))             # the zonal harmonic of degree j
    out = []
    for j in range(6):
        v = quad(lambda c: C(c) * Z(j, c) * 4 * math.pi * math.sin(c) ** 2, 0, math.pi)[0]
        out.append(v * 2 * (j + 1))
    ok("on harmonics of degree j the correlation is 1/(2(j+1)): the inverse of twice it is j+1, not twice its inverse", np.allclose(out, 1, atol=1e-9), "integral times 2(j+1): " + ", ".join("%.6f" % v for v in out))
    Cl = lambda c: 1 / (4 * math.pi ** 2 * math.sin(c) ** 2)                     # the flat correlation at the distance sin chi
    same = max(abs((C(c) + C(math.pi - c)) / Cl(c) - 1) for c in np.linspace(0.02, 1.55, 60))
    out = []
    for j in (0, 2, 4, 6):                                                      # the leaf of lines has the even harmonics
        v = quad(lambda c: Cl(c) * Z(j, c) * 4 * math.pi * math.sin(c) ** 2, 0, math.pi / 2)[0]
        out.append(v * 2 * (j + 1))
    ok("on the leaf of lines the two lifts add up to 1/(4 pi^2 sin^2 chi), the flat correlation at the distance sin chi of a place from the other line, with the same 1/(2(j+1))", same < 1e-12 and np.allclose(out, 1, atol=1e-9), "even degrees 0 to 6, integral times 2(j+1): " + ", ".join("%.6f" % v for v in out))


def modes(n):
    a, z, e = np.array([[0, 1], [0, 0.0]]), np.diag([1, -1.0]), np.eye(2)
    out = []
    for i in range(n):
        m = np.array([[1.0]])
        for j in range(n):
            m = np.kron(m, z if j < i else (a if j == i else e))
        out.append(m)
    return out


def charges():
    print("B. The second charge as an operation on the names")
    ar, ac, b1, b2, b3 = modes(5)                                               # two slots of the lifts, three names
    I = np.eye(32)
    nr, nc = ar.T @ ar, ac.T @ ac
    k = b1.T @ b1 + b2.T @ b2 + b3.T @ b3
    Q, X, R3 = k / 3 - nc, k / 3 - I / 2, (I - nr - nc) / 2
    Jr = ar + ar.T                                                              # the product with the neutral vector together with its removal
    Jc = 1j * (b1 + b1.T) @ (b2 + b2.T) @ (b3 + b3.T)
    fine = np.allclose(Jc @ Jc, I) and np.allclose(Jr @ Jr, I) and np.allclose(Jr @ Jc + Jc @ Jr, 0)
    fine &= np.allclose(Jc @ k @ Jc, 3 * I - k) and np.allclose(Jc @ Q @ Jc, Q - 2 * X) and np.allclose(Jc @ (R3 + X) @ Jc, R3 - X) and np.allclose(Jr @ Q @ Jr, Q)
    fine &= np.allclose(Jc @ nr @ Jc, nr) and np.allclose(Jc @ nc @ Jc, nc)
    ok("complementing the names is an operation J_C with J_C^2 = 1 that keeps the lifts, turns Q into Q - (B-L) and the hypercharge into R3 - X, and J_r J_C = -J_C J_r", fine)
    st = [(kk, r_, c_) for kk, mult in ((0, 1), (2, 3)) for r_ in (0, 1) for c_ in (0, 1) for _ in range(mult)]   # the sixteen of a family
    kk, r_, c_ = (np.array(v, float) for v in zip(*st))
    sign = np.where((r_ + c_) % 2 == 1, 1.0, -1.0)                              # left minus right
    r3, x = (1 - r_ - c_) / 2, kk / 3 - 0.5
    keep = ~((kk == 0) & (r_ + c_ == 0))                                        # without the right-handed neutrino
    tr = lambda h, m: ((sign * h)[m].sum(), (sign * h ** 3)[m].sum())
    y, yo = r3 + x, r3 - x
    all16 = np.ones(16, bool)
    ok("the fifteen states have the traces (0, 0) for the hypercharge and (1, 1) for its complement; the sixteen have (0, 0) for both, as B-L alone has", np.allclose(tr(y, keep), (0, 0)) and np.allclose(tr(yo, keep), (1, 1)) and np.allclose(tr(y, all16), (0, 0)) and np.allclose(tr(yo, all16), (0, 0)) and np.allclose(tr(2 * x, all16), (0, 0)) and np.allclose(tr(2 * x, keep), (-1, -1)), "first and third power, left minus right; B-L on the fifteen: -1 and -1")
    worst = 0
    rng = np.random.default_rng(1517)
    for _ in range(50):
        a, b = rng.normal(size=2)
        t1, t3 = tr(a * r3 + b * x, keep)
        worst = max(worst, abs(t1 - (a - b) / 2), abs(t3 - (a - b) ** 3 / 8))
    ok("for a R3 + b X the fifteen have (a-b)/2 and (a-b)^3/8, the value on the right-handed neutrino and its cube", worst < 1e-12)


def pressure():
    print("C. Matter that its pressure holds at rest (G = c = 1, a round leaf, an example that depends on the angle alone)")
    e = 1e-4
    rho = lambda c: 0.02 * (1.2 + math.cos(2 * c) + 0.4 * math.cos(4 * c))        # even under the opposite point, positive
    drho = lambda c: (rho(c + e) - rho(c - e)) / (2 * e)
    out = []
    for kap, gam in ((0.0, 2.0), (0.5, 2.0), (0.2, 4 / 3)):
        p = lambda r: kap * r ** gam
        dp = lambda r: kap * gam * r ** (gam - 1)
        # the rate of clocks from dp = -(rho + p) d ln N, with N = 1 where rho is least
        r0 = rho(math.pi / 2)
        lnN = lambda c: -quad(lambda r: dp(r) / (r + p(r)), r0, rho(c))[0]
        N = lambda c: math.exp(lnN(c))
        lapN = lambda c: (math.sin(c + e) ** 2 * (N(c + 2 * e) - N(c)) - math.sin(c - e) ** 2 * (N(c) - N(c - 2 * e))) / (4 * e * e) / math.sin(c) ** 2
        lhs = quad(lambda c: rho(c) * lapN(c) * math.sin(c) ** 2, 1e-3, math.pi - 1e-3, limit=200)[0]
        rhs = quad(lambda c: N(c) * dp(rho(c)) * drho(c) ** 2 / (rho(c) + p(rho(c))) * math.sin(c) ** 2, 0, math.pi, limit=200)[0]
        out.append((kap, gam, lhs, rhs))
    fine = abs(out[0][2]) < 1e-9 and abs(out[0][3]) < 1e-12 and all(abs(l / r - 1) < 2e-3 and r > 0 for _, _, l, r in out[1:])
    ok("the integral of rho times the Laplacian of N is that of N p' |grad rho|^2/(rho + p): zero for dust, positive with pressure", fine, "; ".join("p = %.1f rho^%.2f: %.3e, %.3e" % t for t in out))


def smooth():
    print("D. A smooth leaf on which a pressure holds the matter (l = G = hbar = 1, the leaf of lines; the example is ChatGPT's)")
    theirs = {0.05: (0.00027243, 4.8510711e-6), 0.01: (0.00001093, 1.7737349e-7), 0.001: (1.0941e-7, 1.7398075e-9)}
    worst = dict(tf=0.0, R=0.0, lap=0.0, E2=0.0, cons=0.0)
    rows, positive = [], True
    for eps in (0.05, 0.01, 0.001):
        s, t = math.sqrt(eps), math.sqrt(2 * eps)

        def F(x, A=1.0):                                                        # h = q/f^2 with q the round metric, N = w/f, x = cos chi
            x = np.asarray(x, float)
            f, f1 = (1 + eps) * np.cosh(s * x), (1 + eps) * s * np.sinh(s * x)
            f2 = eps * f
            w, w1 = A * np.cosh(t * x), A * t * np.sinh(t * x)
            w2 = 2 * eps * w
            N = w / f
            N1 = w1 / f - w * f1 / f ** 2
            N2 = w2 / f - 2 * w1 * f1 / f ** 2 - w * f2 / f ** 2 + 2 * w * f1 ** 2 / f ** 3
            g = 1 - x * x
            R = 6 * f ** 2 + 4 * f * (f2 * g - 3 * x * f1) - 6 * f1 ** 2 * g           # the curvature of the leaf
            lap = f ** 2 * (N2 * g - 3 * x * N1) - f * f1 * N1 * g                  # the Laplacian of N on it
            rho = (R - 6) / (16 * math.pi)                                          # first equation
            p = (lap - 3 * (1 - N)) / (12 * math.pi * N) - rho / 3                   # second equation, with rho + 3p
            E2 = 2 / 3 * f ** 2 * f2 ** 2 * g ** 2                                    # the square of the trace-free Ricci tensor
            return dict(f=f, f1=f1, f2=f2, N=N, N1=N1, N2=N2, R=R, lap=lap, rho=rho, p=p, E2=E2)

        one = F(1.0)
        A = float(3 / ((3 - 4 * math.pi * one["rho"]) * one["N"] + one["lap"]))     # no pressure at the pole
        G = lambda x: F(x, A)
        # the same from the metric a^2 dchi^2 + b^2 dOmega^2 with a = 1/f and b = sin chi/f, as a warped product
        for c in np.linspace(0.05, 1.55, 16):
            g = {k_: float(v) for k_, v in G(math.cos(c)).items()}
            sn, cs = math.sin(c), math.cos(c)
            fc, fcc = -sn * g["f1"], sn ** 2 * g["f2"] - cs * g["f1"]                 # derivatives by chi
            a0, a1 = 1 / g["f"], -fc / g["f"] ** 2
            b0, b1 = sn / g["f"], cs / g["f"] - sn * fc / g["f"] ** 2
            b2 = -sn / g["f"] - 2 * cs * fc / g["f"] ** 2 - sn * fcc / g["f"] ** 2 + 2 * sn * fc ** 2 / g["f"] ** 3
            N0, N1, N2 = g["N"], -sn * g["N1"], sn ** 2 * g["N2"] - cs * g["N1"]
            Rcc = -2 * b2 / (a0 ** 2 * b0) + 2 * a1 * b1 / (a0 ** 3 * b0)
            Rtt = -b2 / (a0 ** 2 * b0) + a1 * b1 / (a0 ** 3 * b0) + (1 - b1 ** 2 / a0 ** 2) / b0 ** 2
            Hcc = (N2 - a1 / a0 * N1) / a0 ** 2
            Htt = b1 * N1 / (a0 ** 2 * b0)
            worst["tf"] = max(worst["tf"], abs(N0 * (Rcc - Rtt) - (Hcc - Htt)) / eps)       # third equation, its part without trace
            worst["R"] = max(worst["R"], abs(Rcc + 2 * Rtt - float(g["R"])) / eps)
            worst["lap"] = max(worst["lap"], abs(Hcc + 2 * Htt - float(g["lap"])) / eps)
            worst["E2"] = max(worst["E2"], abs(2 / 3 * (Rcc - Rtt) ** 2 - float(g["E2"])) / eps ** 2)
        h = 5e-3                                                                # derivatives by x, to fourth order
        dx = lambda key: (lambda x: (8 * (G(x + h)[key] - G(x - h)[key]) - (G(x + 2 * h)[key] - G(x - 2 * h)[key])) / (12 * h))
        px, rx = dx("p"), dx("rho")
        xs = np.linspace(0.02, 0.98, 49)
        g = G(xs)
        worst["cons"] = max(worst["cons"], float(np.max(np.abs(px(xs) + (g["rho"] + g["p"]) * g["N1"] / g["N"])) / eps ** 2))   # dp = -(rho + p) d ln N
        xs = np.linspace(0, 1, 2001)
        g = G(xs)
        positive &= bool(g["rho"].min() > 0 and g["p"].min() > -1e-9 * g["p"].max() and g["N"].min() > 0 and A > 0)
        vol = lambda x: 4 * math.pi * float(G(x)["f"]) ** -3 * math.sqrt(max(1 - x * x, 0.0))    # the leaf of lines: x from 0 to 1
        tides = quad(lambda x: float(G(x)["N"] * G(x)["E2"]) * vol(x), 0, 1, epsabs=0, epsrel=1e-13)[0] / (240 * math.pi ** 2)
        dens = quad(lambda x: float(G(x)["rho"] * G(x)["lap"]) / (4 * math.pi) * vol(x), 0, 1, epsabs=0, epsrel=1e-13)[0] * 2 / 45

        def held(x):
            g = G(x)
            return float(g["N"] * px(x) * rx(x) * g["f"] ** 2 * (1 - x * x) / (g["rho"] + g["p"])) * vol(x)
        press = quad(held, 0, 1, epsabs=0, epsrel=1e-8)[0] / (90 * math.pi)
        rows.append((eps, float(g["p"].max()), tides, dens, press))
    ok("the leaf q/f^2 with the rate w/f solves the three equations with a positive density and pressure, and the pressure holds the matter", worst["tf"] < 1e-11 and worst["R"] < 1e-11 and worst["lap"] < 1e-11 and worst["E2"] < 1e-11 and worst["cons"] < 1e-8 and positive, "largest misses over the order of each term: part without trace %.0e, curvature %.0e, Laplacian %.0e, tides %.0e, dp + (rho + p) d ln N %.0e" % (worst["tf"], worst["R"], worst["lap"], worst["E2"], worst["cons"]))
    for r in rows:
        print("        eps = %-6g largest p = %.5e   sum by the tides %.7e   by the two densities %.7e   by the pressure %.7e" % r)
    ok("the sum of the tides is the same by the tides, by the two densities and by the pressure, and it is not zero", all(abs(d / t_ - 1) < 1e-9 and abs(pr / t_ - 1) < 1e-8 and t_ > 0 for _, _, t_, d, pr in rows))
    digits = {0.05: "%.8f", 0.01: "%.8f", 0.001: "%.4e"}                             # as ChatGPT printed them
    ok("these are ChatGPT's values, to the digits printed there", all(digits[e_] % pm == digits[e_] % theirs[e_][0] and "%.7e" % t_ == "%.7e" % theirs[e_][1] for e_, pm, t_, _, _ in rows), "0.05: 0.00027243, 4.8510711e-06; 0.01: 0.00001093, 1.7737349e-07; 0.001: 1.0941e-07, 1.7398075e-09")
    eps = 0.001
    lead = [abs(r[2] * 576 / r[0] ** 2 - 1) / r[0] for r in rows]
    ok("to lowest order the sum is eps^2/576, with the density of first and the pressure of second order", all(v < 3 for v in lead) and rows[2][1] / (11 * eps ** 2 / (32 * math.pi)) - 1 < 1e-2, "sum times 576/eps^2: " + ", ".join("%.4f" % (r[2] * 576 / r[0] ** 2) for r in rows) + "; largest p over 11 eps^2/32 pi: %.4f" % (rows[2][1] / (11 * eps ** 2 / (32 * math.pi))))


def shares():
    print("E. A share of the records (records paper)")
    worst, near = 0.0, []
    for a in (0.1, 0.3, 0.5, 0.8):
        xb = lambda d: brentq(lambda y: a * math.tanh(d - y) - (1 - a) * math.tanh(y), 0, d, xtol=1e-15, rtol=1e-15)
        for d in (0.05, 0.7, 2.0):
            y = xb(d)
            xa = d - y
            num = (xb(d + 1e-5) - xb(d - 1e-5)) / 2e-5
            form = a / math.cosh(xa) ** 2 / (a / math.cosh(xa) ** 2 + (1 - a) / math.cosh(y) ** 2)
            worst = max(worst, abs(num - form))
        near.append(xb(1e-3) / 1e-3 / a)
    ok("where a tanh x_a = (1-a) tanh x_b the selected reference moves by a sech^2 x_a/(a sech^2 x_a + (1-a) sech^2 x_b) of a move of the body, the share a for near places", worst < 1e-8 and np.allclose(near, 1, atol=1e-5), "largest miss %.0e; near places, over a: " % worst + ", ".join("%.6f" % v for v in near))


def hands():
    print("F. The hands of a family from its anomalies (the argument is ChatGPT's)")
    # dimension, R3, X = (B-L)/2, colour triplets, weak doublets; no hand is given yet
    M = [(6, 0.0, 1 / 6, 2, 3), (3, 0.5, 1 / 6, 1, 0), (3, -0.5, 1 / 6, 1, 0), (2, 0.0, -0.5, 0, 1), (1, -0.5, -0.5, 0, 0)]
    dim, r3, x, col, wk = (np.array(v, float) for v in zip(*M))
    y = r3 + x
    signs = list(itertools.product((1, -1), repeat=5))
    left = [sg for sg in signs if abs(np.dot(np.array(sg) * dim, y ** 3)) < 1e-12]
    std = [(1, -1, -1, 1, -1), (-1, 1, 1, -1, 1)]
    ok("of the 32 ways to give a hand to the five multiplets, the cubic sum of the hypercharge vanishes for doublets left and singlets right, for the mirror, and for no other", sorted(left) == sorted(std), "left as +1, for the quark doublet, the upper and the lower quark, the lepton doublet and the charged lepton: " + str(left))
    found = []
    for sg in signs:
        sg_ = np.array(sg, float)
        if abs(np.dot(sg_, col)) > 1e-12:                                       # the cubic sum of the names
            continue
        L = np.array([[np.dot(sg_ * w, r3), np.dot(sg_ * w, x)] for w in (wk, col, dim)])   # weak, names and gravity with H = a R3 + b X
        cubic = lambda a, b: np.dot(sg_ * dim, (a * r3 + b * x) ** 3)
        u, sv, vt = np.linalg.svd(L)
        rank = int((sv > 1e-12).sum())
        if rank == 2:
            continue
        if rank == 1:
            a, b = vt[1]
            if abs(cubic(a, b)) < 1e-12:
                found.append((sg, round(a / b, 9) if abs(b) > 1e-9 else None))
        else:
            co = np.polyfit([-2, -1, 1, 2], [cubic(a, 1.0) for a in (-2, -1, 1, 2)], 3)
            for rt in np.roots(co):
                if abs(rt.imag) < 1e-9:
                    found.append((sg, round(rt.real, 9)))
            if abs(cubic(1.0, 0.0)) < 1e-12:
                found.append((sg, None))
    ok("with any H = a R3 + b X in place of the hypercharge and every hand free, all anomalies cancel only for a = b with those two", sorted(found) == sorted((sg, 1.0) for sg in std), "solutions as (hands, a/b): " + str(found))


def connection():
    print("G. The one connection of the lifts over the references (ChatGPT's argument)")
    J = np.diag([1, 1, -1.0])

    def B(u):
        u = np.asarray(u, complex).reshape(2, 1)
        m = np.zeros((3, 3), complex)
        m[:2, 2:] = u
        m[2:, :2] = u.conj().T
        return m
    R = lambda m: m[:2, :2] - m[2, 2] * np.eye(2)                                # how a change that keeps the reference turns the lifts
    refl = np.diag([-1, -1, 1.0])
    rng = np.random.default_rng(7)
    fine = True
    for _ in range(20):
        u, v = rng.normal(size=2) + 1j * rng.normal(size=2), rng.normal(size=2) + 1j * rng.normal(size=2)
        fine &= np.allclose(B(u).conj().T @ J + J @ B(u), 0)
        fine &= np.allclose(refl @ B(u) @ refl, -B(u))                           # the reflection in a reference reverses every move
        c = B(u) @ B(v) - B(v) @ B(u)
        K = np.outer(u, v.conj()) - np.outer(v, u.conj())
        fine &= np.allclose(c[:2, :2], K) and np.isclose(c[2, 2], -np.trace(K)) and np.allclose(c[:2, 2], 0) and np.allclose(R(c), K + np.trace(K) * np.eye(2))
    fine &= np.allclose(R(1j * np.diag([1, 1, -2.0])), 3j * np.eye(2)) and np.allclose(refl[:2, :2] / refl[2, 2], -np.eye(2))   # and every lift, so no map of the lifts
    ok("the reflection in a reference reverses every move and every lift, so two connections that the symmetry keeps cannot differ; the curvature of two moves u, v is u v* - v u* plus its trace", fine)
    e1, e2 = np.array([1, 0]), np.array([0, 1])
    Ks = [R(B(a) @ B(b) - B(b) @ B(a)) for a, b in ((e1, 1j * e1), (e2, 1j * e2), (e1, e2), (e1, 1j * e2))]
    rank = np.linalg.matrix_rank(np.array([np.concatenate([k_.real.ravel(), k_.imag.ravel()]) for k_ in Ks]))
    ar, ac = modes(2)
    ops = [ar.T @ ar, ar.T @ ac, ac.T @ ar, ac.T @ ac]
    num = ar.T @ ar + ac.T @ ac
    pair = [ar.T @ ac.T, ac @ ar]
    fine = rank == 4 and all(np.allclose(o @ num, num @ o) for o in ops) and all(abs(np.trace(o.T @ q_)) < 1e-12 for o in ops for q_ in pair) and all(not np.allclose(q_ @ num, num @ q_) for q_ in pair)
    fine &= all(abs((2 * k_ - 3 * n_) / 6 - (k_ / 3 - n_ / 2)) < 1e-12 for k_ in range(4) for n_ in range(3))
    ok("its curvature is all of u(2); on the exterior algebra of the lifts it keeps the number of factors, so it gives the weak turns and never the product with the area or its removal; its center acts as k/3 - n/2, the hypercharge", fine)


def three_records():
    print("H. Three null lines with k counts each, and all the references that they leave")

    def contrast(k, q):                                                         # the third line at 1, the two compared at 0 and infinity, U = R e^{i theta}
        def inner(th, q_):
            f = lambda s_: math.cos(2 * q_ * s_) / (2 * math.cosh(s_) - 2 * math.cos(th)) ** k
            pts = sorted({min(th, 30.0), min(5 * th, 30.0), 1.0})
            return 2 * quad(f, 0, 60, points=pts, limit=400, epsabs=1e-300, epsrel=1e-9)[0]
        I = lambda q_: quad(lambda th: math.sin(th) ** (3 * k - 2) * inner(th, q_), 0, math.pi, limit=200, epsabs=0, epsrel=1e-10)[0]
        return I(q) / I(0.0)
    form = lambda k, q: abs(gamma(k / 2 + 1j * q) * gamma(k) / (gamma(k + 1j * q) * gamma(k / 2))) ** 2
    worst, rows = 0.0, []
    for k in (1, 2, 3, 4, 6):
        for q in (0.5, 1.0, 2.0):
            v = contrast(k, q)
            worst = max(worst, abs(v - form(k, q)))
            if q == 1.0:
                rows.append("k = %d: %.6f" % (k, v))
    prod = lambda r, q: np.prod([j * j / (j * j + q * q) for j in range(r, 2 * r)])
    fine = worst < 1e-7 and all(abs(form(2 * r, q) - prod(r, q)) < 1e-12 for r in (1, 2, 3, 5) for q in (0.3, 1.0, 4.0)) and all(abs(form(1, q) - math.tanh(math.pi * q) / (math.pi * q)) < 1e-12 for q in (0.3, 1.0, 4.0))
    ok("on one complex line a phase q ln(ratio of the squared clock factors at two of the lines) keeps the contrast |Gamma(k/2 + iq) Gamma(k)/(Gamma(k + iq) Gamma(k/2))|^2: tanh(pi q)/(pi q) for one count each, 1/(1 + q^2) for two, the product of j^2/(j^2 + q^2) from k/2 to k - 1 for even k", fine, "at q = 1 by integration, " + ", ".join(rows) + "; largest miss %.0e" % worst)
    big = [(k, math.exp(2 * (loggamma(k / 2 + 1j * u * math.sqrt(k)).real + loggamma(k).real - loggamma(k + 1j * u * math.sqrt(k)).real - loggamma(k / 2).real)) / math.exp(-u * u)) for k in (10, 100, 10000) for u in (1.0,)]
    ok("for many counts the contrast is exp(-q^2/k): the two limits do not commute", abs(big[2][1] - 1) < 1e-3 and abs(big[1][1] - 1) < 2e-2, "contrast over exp(-q^2/k) at q^2 = k: " + ", ".join("k = %d: %.4f" % b_ for b_ in big))
    # the weight of all references for three records of weight two, and the phase of their cubic
    L = lambda kk: 1.0 if abs(kk) < 1e-9 else math.pi * kk / math.sinh(math.pi * kk)
    F = lambda q, al: quad(lambda kk: L(kk) * L(kk + q) * L(kk - q) * math.cosh(2 * al * kk), -40, 40, limit=400, epsabs=0, epsrel=1e-12)[0] / (2 * math.pi)
    fine = abs(F(0, 0) - (0.75 - math.pi ** 2 / 16)) < 1e-10 and abs(F(0, math.pi / 2) - 0.25) < 1e-10
    a3 = [2 * math.pi * j / 3 for j in range(3)]
    bb = math.sqrt(3) / 2
    triples = {"three real lifts": [np.array([math.cos(a), math.sin(a)], complex) for a in a3],
               "three on one complex line": [np.array([np.exp(1j * a), 0]) for a in a3],
               "the same pairings, off the line": [np.array([math.sqrt(bb) * np.exp(1j * a), math.sqrt(1 - bb)]) for a in a3]}
    theirs = {"three real lifts": (0.6922193, 0.3359314), "three on one complex line": (0.5483114, 0.5), "the same pairings, off the line": (1.2997010, 0.5)}
    u = qmc.Sobol(4, scramble=True, seed=1517).random_base2(22)                   # points of the ball of references
    rad = u[:, 0] ** 0.25
    c1 = np.sqrt(u[:, 1])
    t = rad[:, None] * np.stack([c1 * np.exp(2j * math.pi * u[:, 2]), np.sqrt(1 - c1 ** 2) * np.exp(2j * math.pi * u[:, 3])], axis=1)
    vol = math.pi ** 2 / 2
    rows = []
    for name, zs in triples.items():
        ip = lambda i, j: np.vdot(zs[i], zs[j]) - 1
        C = ip(0, 1) * ip(1, 2) * ip(2, 0)
        al = abs(np.angle(-C))
        A = [np.abs(1 - t.conj() @ z) ** 2 / (1 - rad ** 2) for z in zs]
        w = (1 - rad ** 2) ** -3 / (A[0] * A[1] * A[2]) ** 2
        Z = vol * w.mean()
        V = abs((w * np.exp(1j * np.log(A[0] / A[1]))).mean()) / w.mean()
        Zf = 6 * math.pi ** 2 / abs(C) ** 2 * F(0, al)
        Vf = F(1.0, al) / (F(0, al) * abs(gamma(2 + 1j)) ** 4)
        fine &= abs(Zf - theirs[name][0]) < 5e-7 and abs(Vf - theirs[name][1]) < 5e-7 and abs(Z / Zf - 1) < 2e-2 and abs(V - Vf) < 1e-2
        rows.append("%s (phase %.4f): weight %.7f by the formula, %.4f by 4 million references; contrast at q = 1: %.7f, %.4f" % (name, al, Zf, Z, Vf, V))
    for r_ in rows:
        print("        " + r_)
    ratio = 6 * math.pi ** 2 * F(0, math.pi / 2) / (6 * math.pi ** 2 * F(0, 0))
    ok("the weight of all references for three records is 6 pi^2 F(alpha)/|c|^2 with alpha the phase of minus their cubic c: at equal pairings a triple on one complex line weighs 4/(12 - pi^2) of a real one; these are ChatGPT's values", fine and abs(ratio - 4 / (12 - math.pi ** 2)) < 1e-9, "F(0) = 3/4 - pi^2/16, F(pi/2) = 1/4, ratio %.6f" % ratio)


def all_counts():
    print("I. The sum over all counts (links weigh G, the inverse chord; a visit weighs t times the cell's share of the leaf)")
    k = 3                                                                       # a triangle with k ends of each kind at each body
    tabs = [n for n in itertools.product(range(k + 1), repeat=6) if n[0] + n[1] == n[2] + n[3] == n[4] + n[5] == k and n[2] + n[4] == n[0] + n[5] == n[1] + n[3] == k]
    # entries: 12, 13, 21, 23, 31, 32
    fine = True
    for ph in (0.3, 1.1):
        num = sum(np.exp(1j * ph * (n[0] + n[3] + n[4] - n[1] - n[2] - n[5]) / 3) / np.prod([math.factorial(v) for v in n]) for n in tabs)
        den = sum(1 / np.prod([math.factorial(v) for v in n]) for n in tabs)
        want = sum(math.comb(k, u) ** 3 * np.exp(1j * (2 * u - k) * ph) for u in range(k + 1)) / sum(math.comb(k, u) ** 3 for u in range(k + 1))
        fine &= abs(num / den - want) < 1e-12
    rng = np.random.default_rng(5)
    H = 0.12 * (rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))
    np.fill_diagonal(H, 0)
    tot = 0
    for n in itertools.product(range(7), repeat=6):
        rows_ = (n[0] + n[1], n[2] + n[3], n[4] + n[5])
        cols_ = (n[2] + n[4], n[0] + n[5], n[1] + n[3])
        if rows_ == cols_:
            hv = (H[0, 1], H[0, 2], H[1, 0], H[1, 2], H[2, 0], H[2, 1])
            tot += np.prod([h_ ** v / math.factorial(v) for h_, v in zip(hv, n)]) * np.prod([math.factorial(r_) for r_ in rows_])
    fine &= abs(tot - 1 / np.linalg.det(np.eye(3) - H)) < 1e-6
    ok("on a triangle the tables with a phase around it weigh as the cubes of the binomials, and the sum over all neutral tables, with k! for each body, is 1/det(1 - H)", fine)
    G = lambda c: 1 / (2 * math.sin(c / 2))
    Zh = lambda n, c: math.sin(n * c) / (n * math.sin(c))
    gn = [quad(lambda c: G(c) * Zh(n, c) * 4 * math.pi * math.sin(c) ** 2, 0, math.pi)[0] / (2 * math.pi ** 2) for n in range(1, 8)]
    fine = np.allclose(gn, [2 / (math.pi * (n * n - 0.25)) for n in range(1, 8)], atol=1e-10)
    g = lambda n: 2 / (math.pi * (n * n - 0.25))
    hs = sum(n * n * g(n) ** 2 for n in range(1, 200001)) + 4 / math.pi ** 2 / 200000.5
    G2 = quad(lambda c: G(c) ** 2 * 4 * math.pi * math.sin(c) ** 2, 0, math.pi)[0] / (2 * math.pi ** 2)
    fine &= abs(hs - 1) < 1e-9 and abs(G2 - 1) < 1e-10
    ok("on the leaf G has the values 2/(pi(n^2 - 1/4)) on the harmonics of degree n - 1, and their squares add up to one: the sum over all tables is finite once the link of a body with itself is left out", fine, "sum of n^2 g_n^2 = %.9f" % hs)
    t = 0.8
    fine = all(abs(g(n) / (1 - t * g(n)) - (2 / math.pi) / (n * n - 0.25 - 2 * t / math.pi)) < 1e-12 for n in range(1, 30))
    fine &= all(abs(1 / n ** 2 - (math.pi / 2) * g(n) / (1 + math.pi * g(n) / 8)) < 1e-12 for n in range(1, 30)) and abs(g(1) * 3 * math.pi / 8 - 1) < 1e-12
    logdet = sum(n * n * (-math.log(1 - t * g(n)) - t * g(n)) for n in range(1, 400001))
    pts = rng.normal(size=(2500, 4))
    pts /= np.linalg.norm(pts, axis=1)[:, None]
    d = np.linalg.norm(pts[:, None, :] - pts[None, :, :], axis=2)
    np.fill_diagonal(d, 1.0)
    Hm = t / d / len(pts)
    np.fill_diagonal(Hm, 0)
    num = -np.linalg.slogdet(np.eye(len(pts)) - Hm)[1]
    ok("the chains between two places add up to the kernel of (2/pi)/(-Laplacian + 3/4 - 2t/pi), which opens at t = 3 pi/8; twice the correlation of the massless quantum, squared, is pi/2 times this sum at t = -pi/8; and the logarithm of the sum over all tables is that of det_2(1 - tG)", fine and abs(num / logdet - 1) < 0.05, "at t = 0.8: %.5f by the harmonics, %.5f for 2500 places taken at random" % (logdet, num))
    ok("for the correlation in place of G the same sum diverges", abs(sum(n * n / (2 * n) ** 2 for n in range(1, 401)) - 100) < 1e-9, "the squares of 1/2n over the n^2 harmonics add up to L/4")


def frames():
    print("J. Potentials from several frames (ChatGPT's constructions, with a comparison of the frames supplied)")

    def B(u):
        u = np.asarray(u, complex).reshape(2, 1)
        m = np.zeros((3, 3), complex)
        m[:2, 2:] = u
        m[2:, :2] = u.conj().T
        return m
    R = lambda m: m[:2, :2] - m[2, 2] * np.eye(2)
    vec = lambda k_: np.array([k_[0, 0].imag, k_[1, 1].imag, k_[0, 1].real, k_[0, 1].imag])     # an element of u(2)
    e1, e2 = np.array([1, 0], complex), np.array([0, 1], complex)
    bs = [e1, e2, e1 + e2, e1 + 1j * e2, e1 - e2, e1 - 1j * e2]
    grads = [np.eye(4)[0], np.eye(4)[1], np.eye(4)[2], np.eye(4)[3], np.ones(4), np.arange(1.0, 5.0)]
    cols, ranks = [], []
    for b, gr in zip(bs, grads):
        for xi in (e1, 1j * e1, e2, 1j * e2):
            K = R(B(b) @ B(xi) - B(xi) @ B(b))
            assert np.allclose(K, -K.conj().T)
            cols.append(np.outer(vec(K), gr).ravel())
        ranks.append(int(np.linalg.matrix_rank(np.array(cols).T, tol=1e-9)))
    ok("to first order one frame gives three components of a potential with values in u(2), and six frames give all sixteen", ranks == [3, 6, 9, 12, 15, 16], "ranks " + str(ranks))
    worst = 0.0
    for (b, v), dd in zip(((e1, 1j * e1), (e2, 1j * e2), (e1, e2), (e1, 1j * e2)), (2, 2, 1, 1)):
        K = R(B(b) @ B(v) - B(v) @ B(b))
        for f in (-1.3, 0.2, 0.9):
            A = R(expm(-f * B(v)) @ B(b) @ expm(f * B(v)))
            worst = max(worst, np.abs(A - K * math.sinh(dd * f) / dd).max())
    ok("a frame exp(x B(b)) exp(f B(v)) has exactly the potential K sinh(d f)/d dx, so sixteen frames give any potential on a patch", worst < 1e-12, "largest miss %.0e" % worst)


def profile():
    print("K. The profile of a record seen from a reference at the distance |t| from the center")
    worst = 0.0
    xr, wr = np.polynomial.legendre.leggauss(400)
    rho, wr = (xr + 1) / 2, wr / 2
    phi = (np.arange(4000) + 0.5) * 2 * math.pi / 4000
    z = rho[:, None] * np.exp(1j * phi[None, :])
    wt = (rho * wr)[:, None] * (2 * math.pi / 4000) / math.pi                     # the first coordinate of a lift is spread evenly over the disk
    for x in (0.1, 0.4, 0.7):
        P = (1 - x) ** 2 / np.abs(1 - math.sqrt(x) * z) ** 4
        worst = max(worst, abs((P * wt).sum() - 1), abs((P ** 2 * wt).sum() / ((1 + 2 * x + x * x / 3) / (1 - x) ** 2) - 1))
    ok("the profile has the integral one and the mean square (1 + 2x + x^2/3)/(1 - x)^2 with x = |t|^2", worst < 1e-8, "largest miss %.0e" % worst)


def wedge_algebra(n):
    """creation operators on the exterior algebra of C^n, as real matrices"""
    return [m.T for m in modes(n)]


def admitted():
    print("L. One mass on two admitted spaces that turn (the construction is ChatGPT's)")
    # the kernel between two references as an overlap of unit vectors: |z;k> = (1-|z|^2)^(k/2) sum sqrt((k)_n/a!b!) z1^a z2^b |a,b>
    def ket(z, k, top=60):
        out = {}
        for a in range(top):
            for b in range(top - a):
                n = a + b
                c = math.exp(0.5 * (math.lgamma(k + n) - math.lgamma(k) - math.lgamma(a + 1) - math.lgamma(b + 1)))
                out[(a, b)] = (1 - np.vdot(z, z).real) ** (k / 2) * c * z[0] ** a * z[1] ** b
        return out
    rng = np.random.default_rng(11)
    worst = 0.0
    for k in (1, 2, 3):
        for _ in range(4):
            z, w = (0.45 * (rng.normal(size=2) + 1j * rng.normal(size=2)) / 2 for _ in range(2))
            kz, kw = ket(z, k), ket(w, k)
            ov = sum(np.conj(kz[key]) * kw[key] for key in kz)
            want = (1 - np.vdot(z, z).real) ** (k / 2) * (1 - np.vdot(w, w).real) ** (k / 2) / (1 - np.vdot(z, w)) ** k
            h = np.array([kw[(1, 0)] * np.conj(kw[(0, 0)]), kw[(0, 1)] * np.conj(kw[(0, 0)])])    # <j|w><w|0>: the marker |w><w| seen in the frame at the origin
            worst = max(worst, abs(ov - want), np.abs(h - math.sqrt(k) * (1 - np.vdot(w, w).real) ** k * w).max())
    ok("with the kernel of Paper II as an overlap of unit vectors, the marker of a second reference at z is seen in the frame of the first as the doublet h = sqrt(k) (1 - |z|^2)^k z, of the size sqrt(k) tanh(rho)/cosh(rho)^(2k)", worst < 1e-12, "largest miss %.0e" % worst)
    # the exterior algebra of a comparison space of five dimensions: W the frame (two columns), b the marker
    n = 5
    cr = [m.astype(complex) for m in wedge_algebra(n)]
    an = [m.conj().T for m in cr]
    vac = np.zeros(2 ** n, complex)
    vac[0] = 1
    wed = lambda v: sum(v[i] * cr[i] for i in range(n))
    con = lambda v: sum(np.conj(v[i]) * an[i] for i in range(n))
    cl = lambda v: wed(v) + con(v)                                              # product with v and its removal

    def spaces(W, b):
        VL = np.stack([wed(W[:, j]) @ vac for j in range(2)], axis=1)           # the doublet in degree one
        even = np.stack([vac, wed(W[:, 0]) @ wed(W[:, 1]) @ vac], axis=1)       # neither and both
        return VL, cl(b) @ even
    W = np.linalg.qr(rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2)))[0]
    comp = np.linalg.svd(np.eye(n) - W @ W.conj().T)[0][:, :3]                  # the rest of the comparison space
    worst, fine = 0.0, True
    for _ in range(5):
        h = rng.normal(size=2) + 1j * rng.normal(size=2)
        h *= rng.uniform(0.1, 0.9) / np.linalg.norm(h)
        a2 = np.vdot(h, h).real
        ns = [v / np.linalg.norm(v) for v in rng.normal(size=(3, 3))]
        bs = [W @ h + math.sqrt(1 - a2) * comp @ nv for nv in ns]
        VL, VR = spaces(W, bs[0])
        X = VL.conj().T @ VR
        ht = np.array([-np.conj(h[1]), np.conj(h[0])])
        worst = max(worst, np.abs(VL.conj().T @ VL - np.eye(2)).max(), np.abs(VR.conj().T @ VR - np.eye(2)).max(), np.abs(X - np.stack([h, ht], axis=1)).max(), np.abs(X.conj().T @ X - a2 * np.eye(2)).max())
        for i in range(3):
            for j in range(3):
                S = spaces(W, bs[i])[1].conj().T @ spaces(W, bs[j])[1]
                worst = max(worst, np.abs(S - (a2 + (1 - a2) * np.dot(ns[i], ns[j])) * np.eye(2)).max())
    ok("the left hand admitted as the frame and the right hand as neither and both, moved by the marker, give the link X = [h, h~] with X*X = |h|^2: one mass for both right-handed slots; markers that differ off the frame give the same law and the overlap a^2 + (1 - a^2) n.n' of the right hands", worst < 1e-12, "largest miss %.0e" % worst)
    r1, r2 = 0.2, (math.sqrt(97) - 1) / 10
    link = lambda r: r * (1 - r * r)
    over = (1 - r1 ** 2) * (1 - r2 ** 2) / (1 - r1 * r2) ** 2
    slope = lambda r: (1 - r * r) * (1 - 3 * r * r)
    num = [(link(math.tanh(math.atanh(r) + 1e-6)) - link(math.tanh(math.atanh(r) - 1e-6))) / 2e-6 for r in (r1, r2)]
    fine = abs(link(r1) - 0.192) < 1e-15 and abs(link(r2) - 0.192) < 1e-15 and abs(over - 0.30751157) < 5e-9 and abs(slope(r1) - 0.8448) < 1e-12 and abs(slope(r2) + 0.292717) < 5e-7 and np.allclose(num, [slope(r1), slope(r2)], atol=1e-8)
    ok("for k = 1 a second reference at tanh(rho) = 1/5 and one at (sqrt(97) - 1)/10 give the same link, 0.192 of the mass, with the overlap %.8f of their markers and the changes %+.4f and %+.4f of the link with the distance; N occupied states that see the change keep %.5f, %.5f, %.5f for N = 1, 2, 4" % (over, slope(r1), slope(r2), over, over ** 2, over ** 4), fine and abs(np.linalg.det(over * np.eye(4)) - over ** 4) < 1e-15)
    z1, z2, w1, w2 = np.array([0.2, 0]), np.array([-0.8, 0]), 0.8, 0.2
    hb = w1 * (1 - z1 @ z1) * z1 + w2 * (1 - z2 @ z2) * z2
    ok("two references in balance about the first, at 1/5 with the share 4/5 and at -4/5 with 1/5, leave the link 0.096", np.allclose(w1 * z1 + w2 * z2, 0) and np.allclose(hb, [0.096, 0]))
    # a marker that moves: the turn that it adds between neither and both
    h0 = np.array([0.3, 0.1 + 0.2j])
    dv = rng.normal(size=n) + 1j * rng.normal(size=n)
    b0 = W @ h0 + math.sqrt(1 - np.vdot(h0, h0).real) * comp[:, 0]
    dv = dv - b0 * np.vdot(b0, dv).real / 1.0                                   # keeps the length to first order
    e = 1e-6
    f = lambda t_: (b0 + t_ * dv) / np.linalg.norm(b0 + t_ * dv)
    VR0 = spaces(W, b0)[1]
    dVR = (spaces(W, f(e))[1] - spaces(W, f(-e))[1]) / (2 * e)
    AR = VR0.conj().T @ dVR
    u = W.conj().T @ ((f(e) - f(-e)) / (2 * e))
    dv2 = W @ (h0 * (0.7 + 0.4j))                                               # a move of the marker along the complex line of h
    g2 = lambda t_: (b0 + t_ * dv2) / np.linalg.norm(b0 + t_ * dv2)
    along = (VR0.conj().T @ ((spaces(W, g2(e))[1] - spaces(W, g2(-e))[1]) / (2 * e)))[1, 0]
    ok("a marker that moves across the line of h adds the turn h1 u2 - h2 u1 from neither to both, a charged turn of the right hand; along that line it adds none", abs(AR[1, 0] - (h0[0] * u[1] - h0[1] * u[0])) < 1e-8 and abs(AR[1, 0]) > 1e-3 and abs(along) < 1e-8, "%.6f%+.6fi against %.6f%+.6fi" % (AR[1, 0].real, AR[1, 0].imag, (h0[0] * u[1] - h0[1] * u[0]).real, (h0[0] * u[1] - h0[1] * u[0]).imag))


def unmatched():
    print("M. Three reports and how well they fix a list (the bound from above is ChatGPT's)")
    J = np.diag([1, 1, -1.0])
    theta = lambda T: (lambda Z: -Z - 2 * T * (T.conj() @ J @ Z))                 # the reflection in the reference T
    T1 = np.array([0, 0, 1], complex)
    T2 = np.array([math.sinh(1), 0, math.cosh(1)], complex)
    T3 = np.array([1j * math.sinh(1), 0, math.cosh(1)], complex)
    a = math.tanh(2)
    L = lambda u: (lambda z: (z + a * u) / (1 + a * np.conj(u) * z))             # a boost by two along u, on the circle of the complex line
    fine = True
    for z in np.exp(1j * np.linspace(0.1, 6.2, 17)):
        Z = np.array([z, 0, 1])
        fine &= abs(theta(T1)(Z)[0] / theta(T1)(Z)[2] + z) < 1e-12
        for T, u in ((T2, 1), (T3, 1j)):
            W_ = theta(T)(theta(T1)(Z))
            V_ = theta(T1)(theta(T)(Z))
            fine &= abs(W_[1]) < 1e-12 and abs(W_[0] / W_[2] - L(u)(z)) < 1e-12 and abs(V_[0] / V_[2] - L(-u)(z)) < 1e-12
    ok("the three reflections keep the circle of the complex line; the first turns it by a half, and with the two others it gives the boosts by two along 1 and i", fine)
    t = math.pi / 10
    q = 1 / (math.cosh(4) + math.sinh(4) * math.cos(t)) + 2 / (math.cosh(4) - math.sinh(4) * math.sin(t))
    z0 = np.exp(0.25j * math.pi)
    ang = lambda x, y: abs(np.angle(x / y))
    letters = (1, -1, 1j, -1j)
    level = [((), z0, -z0)]                                                     # words by their length: the letters, the two images
    H, inside, far, count = [], True, math.pi, 1
    for n in range(1, 9):
        level = [((u,) + w, L(u)(x), L(u)(y)) for w, x, y in level for u in letters if not w or u != -w[0]]
        count += len(level)
        inside &= len(level) == 4 * 3 ** (n - 1) and all(max(ang(x, w[0]), ang(y, w[0])) < t for w, x, y in level)
        far = min(far, min(ang(y, z0) for w, x, y in level))
        H.append(sum(ang(x, y) for w, x, y in level))
    fine = inside and all(H[i + 1] <= q * H[i] * (1 + 1e-12) for i in range(len(H) - 1)) and far >= math.pi / 4 - t and count == 2 * 3 ** 8 - 1
    ok("the images of two opposite points under the reduced words of n boosts stay within pi/10 of the last boost, and their distances add up to a sum that falls by q = %.6f or more with each letter, while one list keeps its first point at pi/4 - pi/10 or more from all of the other" % q, fine and abs(q - 0.12473416859) < 1e-10, "sums for n = 1 and 7: %.6f, %.5e (ChatGPT: 0.414204, 2.45518e-07)" % (H[0], H[6]))
    # the words of length up to n, and the same words after one more boost: what does not cancel has the lengths n and n + 1

    def red(w):
        out = []
        for u in w:
            if out and out[-1] == -u:
                out.pop()
            else:
                out.append(u)
        return tuple(out)
    n = 5
    ball = {()}
    lev = [()]
    for _ in range(n):
        lev = [(u,) + w for w in lev for u in letters if not w or u != -w[0]]
        ball |= set(lev)
    fine = True
    for g in (1, 1j):
        moved = {tuple(reversed(red(tuple(reversed((g,) + w))))) for w in ball}
        fine &= len(moved) == len(ball) and all(len(w) in (n, n + 1) for w in ball ^ moved)
    lo, hi = math.log(3) / 4, math.log(3) / math.log(3 / q)
    ok("a boost moves the words of length up to n onto themselves but for words of the lengths n and n + 1, so the reports of the two lists differ by the order of (q/3)^n while the lists differ by 3^-n: the best power lies between ln 3/4 = %.5f and ln 3/ln(3/q) = %.5f" % (lo, hi), fine and abs(lo - 0.27465307) < 1e-8 and abs(hi - 0.34545571) < 1e-8)


def heat():
    print("N. The heat of one quantum as a mixture of references (energy d + 1 with d + 1 states)")
    worst = 0.0
    for qq in (0.25, 0.6):
        Z = sum((d + 1) * qq ** (d + 1) for d in range(4000))
        worst = max(worst, abs(Z - qq / (1 - qq) ** 2), abs(Z - (4 / 9 if qq == 0.25 else Z)))
        for d in range(6):
            for a_ in range(d + 1):
                b_ = d - a_
                # the state at |z|^2 = q, weight two: (1-q)^2 (d+1)!/(a! b!) |z1|^(2a) |z2|^(2b), with the mean a! b!/(d+1)! q^d over the directions
                mix = (1 - qq) ** 2 * math.factorial(d + 1) / (math.factorial(a_) * math.factorial(b_)) * math.factorial(a_) * math.factorial(b_) / math.factorial(d + 1) * qq ** d
                worst = max(worst, abs(mix - qq ** (d + 1) / Z))
    ok("the even mixture of the references at tanh(rho)^2 = q has the weight (1 - q)^2 q^d on every state of the degree d, which is q^(d+1) over the trace q/(1 - q)^2 of the heat", worst < 1e-12, "the trace at q = 1/4 is 4/9, not one")


if __name__ == "__main__":
    correlation()
    charges()
    pressure()
    smooth()
    shares()
    hands()
    connection()
    three_records()
    all_counts()
    frames()
    profile()
    admitted()
    unmatched()
    heat()
    print("%d of %d checks hold" % (good, all_))
