#!/usr/bin/env python3
"""r520 -- one hole: whose traces count, why a hole gives off light and how many states it has, the sum over edges from what is not on record, one fixed law with nothing averaged,
what a body that falls in finds, and how soon what fell in is in the light (paper "What the Information Paradox Forgets", active_paradox).

Numerical checks of Propositions 2 to 11 of the paper, each against a bound, and its second figure. NumPy and SciPy, and Matplotlib for the figure. About half a minute.
Usage:  python r520_one_hole.py [FIGURE.png]
"""
import itertools
import math
import sys

import numpy as np

rng = np.random.default_rng(20261226)
OK = []


def check(name, value, bound, text=''):
    good = bool(value < bound)
    OK.append(good)
    print('%-4s %-112s %9.1e  (bound %.0e) %s' % ('ok' if good else 'FAIL', name, value, bound, text))


cr = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
H = lambda a: a.conj().T


def states(n, m):
    z = cr(m, n)
    return z / np.linalg.norm(z, axis=1, keepdims=True)


def light(psi, k):
    """State of the light, for a pure state of light (k states) and everything else."""
    x = psi.reshape(k, -1)
    return x @ H(x)


def cycles(p):
    seen, c = set(), 0
    for i in range(len(p)):
        if i not in seen:
            c += 1
            while i not in seen:
                seen.add(i)
                i = p[i]
    return c


def summed(N, k, W):
    """A test of the light on N copies, summed over all ways in which the copies can share their edges."""
    num = den = 0.0
    for p in itertools.permutations(range(N)):
        inv = [p.index(i) for i in range(N)]
        num += float(W) ** cycles(p) * float(k) ** cycles([(inv[i] + 1) % N for i in range(N)])
        den += float(k * W) ** cycles(p)
    return num / den


spread = lambda k, W: math.sqrt(2 * (W * W - 1) * (k * k - 1) / ((k * W + 1) ** 2 * (k * W + 2) * (k * W + 3))) / summed(2, k, W)
marked = lambda k, W: k * (W * W - 1) / (k * k * W * W - 1)                          # copies that each carry a mark of their own


def swap(p, n):
    """The operator that moves the amplitudes of len(p) copies with n states each."""
    N = len(p)
    x = np.arange(n ** N).reshape((n,) * N).transpose(p).reshape(-1)
    return np.eye(n ** N)[x]


# ---------------------------------------------------------------------------------------------- 2. reach and room
def reach_and_room():
    k, W = 4, 6
    psi = states(k * W, 1)[0].reshape(k, W)
    ks = cr(3, W, W)
    s = sum(H(a) @ a for a in ks)
    ev, u = np.linalg.eigh(s)
    ks = [a @ u @ np.diag(ev ** -.5) @ H(u) for a in ks]                             # any treatment of everything else: read, scrambled or thrown away
    after = sum((psi @ a.T) @ H(psi @ a.T) for a in ks)
    check('2  nothing done to everything else changes the light', np.abs(after - psi @ H(psi)).max(), 1e-13)
    p = np.abs(np.linalg.norm(psi, axis=1)) ** 2
    g = psi / np.sqrt(p)[:, None]
    check('2  purity of the light = sum of p_n p_m |<g_n|g_m>|^2', abs(np.trace(light(psi.reshape(-1), k) @ light(psi.reshape(-1), k)).real - (np.outer(p, p) * abs(g @ H(g)) ** 2).sum()), 1e-13)
    low = 1.0
    for k in (8, 16, 40):
        for z in states(k * W, 300):
            low = min(low, np.trace(light(z, k) @ light(z, k)).real - 1 / W)
    check('2  W states of everything else: the purity is at least 1/W, however many alternatives there are', -low, 1e-12, 'least excess %.4f' % low)
    f = np.exp(2j * np.pi * np.outer(range(5), range(5)) / 5) / math.sqrt(5)
    fr = np.vstack([np.eye(5), f])                                                   # ten alternatives in five states, spread evenly
    check('2  and exactly 1/W is reached', abs((abs(fr @ H(fr)) ** 2).mean() - 1 / 5), 1e-13)


# ---------------------------------------------------------------------------------------------- 3. where the light comes from
def unitary(n):
    q, r = np.linalg.qr(cr(n, n))
    return q * (np.diag(r) / abs(np.diag(r)))


def ring_with_a_door(m, L=12, J2=.73, D=.61, D2=.37, t=40.0):
    """One fixed law without a random number: twelve sites are the hole and one site is outside, and the number m of up spins is kept, as energy is.
    Returns |U|^2, the numbers of states with the quantum inside and outside, and which states have it outside."""
    st = [sum(1 << i for i in c) for c in itertools.combinations(range(L + 1), m)]
    at = {s: i for i, s in enumerate(st)}
    h = np.zeros((len(st),) * 2)
    for s, i in at.items():
        for d, J, z in ((1, 1.0, D), (2, J2, D2)):
            for q in range(L + 1 - d):
                a, b = (s >> q) & 1, (s >> (q + d)) & 1
                h[i, i] += z * (a - .5) * (b - .5)
                if a != b:
                    h[at[s ^ (1 << q) ^ (1 << (q + d))], i] += J / 2
    e, x = np.linalg.eigh(h)
    return abs((x * np.exp(-1j * t * e)) @ x.T) ** 2, ((np.array(st) >> L) & 1).astype(bool)


def swallowed(om, l, s, a=-70.0, b=700.0, h=.05):
    """The part of a wave of spin s = 1 or 2 with the frequencies om that a hole at rest swallows (G = c = M = 1; the equation of Regge and Wheeler, fourth-order Runge-Kutta)."""
    N = int(round((b - a) / h))
    g = np.linspace(a, b, 2 * N + 1)
    u = np.where(g < 4, np.minimum(g / 2 - 1, 0.0), np.log(np.maximum(g / 2 - 1, 1e-3)))
    for _ in range(60):
        u -= (2 + 2 * np.exp(u) + 2 * u - g) / (2 * np.exp(u) + 2)
    r = 2 + 2 * np.exp(u)
    V = np.exp(u) / (1 + np.exp(u)) * (l * (l + 1) / r ** 2 + 2 * (1 - s * s) / r ** 3)
    y, d, w2 = np.exp(-1j * om * a), -1j * om * np.exp(-1j * om * a), om ** 2
    for k in range(N):
        A, B, C = V[2 * k] - w2, V[2 * k + 1] - w2, V[2 * k + 2] - w2
        p1, q1 = d, A * y
        p2, q2 = d + h / 2 * q1, B * (y + h / 2 * p1)
        p3, q3 = d + h / 2 * q2, B * (y + h / 2 * p2)
        p4, q4 = d + h * q3, C * (y + h * p3)
        y, d = y + h / 6 * (p1 + 2 * p2 + 2 * p3 + p4), d + h / 6 * (q1 + 2 * q2 + 2 * q3 + q4)
    q = np.sqrt(np.maximum(w2 - V[-1], 1e-12))
    dq = -(V[-1] - V[-3]) / (g[-1] - g[-3]) / (2 * q)
    return np.clip(4 * q * om / abs(d + dq / (2 * q) * y - 1j * q * y) ** 2, 0, 1)


def given_off():
    W = [40, 15, 9, 5]                                                               # the hole alone, and three smaller holes with a quantum each
    ed = np.cumsum([0] + W)
    B = [slice(ed[i], ed[i + 1]) for i in range(4)]
    U = unitary(sum(W))
    P = abs(U) ** 2                                                                  # P[end, beginning]
    check('3a any unitary law: a hole gives off as much, in all, as it is made from', abs(P[:, B[0]].sum() - P[B[0], :].sum()), 1e-12)
    P = abs(U.T @ U) ** 2                                                            # the same law when it is read backwards
    check('3a a law that is the same backwards: (given off)/(taken in) = W(M - E)/W(M) for each quantum', max(abs(P[B[j], B[0]].sum() / W[0] / (P[B[0], B[j]].sum() / W[j]) - W[j] / W[0]) for j in (1, 2, 3)), 1e-12)
    worst, scatter = 0.0, []
    for m in (3, 4, 5, 6):
        P, out = ring_with_a_door(m)
        e, a = P[np.ix_(out, ~out)].sum(0), P[np.ix_(~out, out)].sum(0)
        worst = max(worst, abs(e.mean() / a.mean() - math.comb(12, m - 1) / math.comb(12, m)))
        scatter.append(e.std() / e.mean())
    check('3a the same for one fixed law with no random number', worst, 1e-10, 'single starts lie within %.0f %% to %.0f %% of the mean' % (100 * scatter[0], 100 * scatter[-1]))
    n0, x, G = 3.0, 1.7, .6                                                          # a mode that gains in proportion to n + 1 and loses in proportion to n
    N, s = 400, -math.log(1 - G)
    b = 1 / math.expm1(x)
    up, down = b, b + 1
    R = np.diag([-(up * (n + 1) + down * n) for n in range(N)]) + np.diag([up * (n + 1) for n in range(N - 1)], -1) + np.diag([down * n for n in range(1, N)], 1)
    p = np.zeros(N); p[3] = 1.0
    for _ in range(4000):
        k1 = R @ p; k2 = R @ (p + s / 8000 * k1); k3 = R @ (p + s / 8000 * k2); k4 = R @ (p + s / 4000 * k3)
        p = p + s / 24000 * (k1 + 2 * k2 + 2 * k3 + k4)
    check('3d a wave of which the part G is swallowed: n goes to (1 - G) n + G/(e^x - 1)', abs(p @ np.arange(N) - (1 - G) * n0 - G * b), 1e-8)
    P = abs(unitary(120)[:, :40]) ** 2
    check('3e when the hole is gone no state of the light has a chance above 1/W', P.mean(1).max(), 1 / 40 + 1e-12)


def number_of_states():
    """Fill a hole that turns and is charged, by small steps (dM, dJ, dQ): the turns 2 pi (dM - Omega dJ - Phi dQ)/kappa, which are the line ends of what falls in, against A/4."""
    def hole(M, J, Q):
        a = J / M
        d = math.sqrt(M * M - a * a - Q * Q)
        s = (M + d) ** 2 + a * a
        return 4 * math.pi * s, d / s, a / s, Q * (M + d) / s
    worst = 0.0
    for u, v in ((5, 3), (2, 9), (0, 0)):                                            # three ways to fill it
        s = np.linspace(0, 1, 20001)
        M = .1 + .9 * s
        J, Q = .4 * M * M * np.sin(u * s), .6 * M * np.sin(v * s)
        n = 0.0
        for i in range(len(s) - 1):
            A, k, om, phi = hole(*[(x[i] + x[i + 1]) / 2 for x in (M, J, Q)])
            n += 2 * math.pi * ((M[i + 1] - M[i]) - om * (J[i + 1] - J[i]) - phi * (Q[i + 1] - Q[i])) / k
        gain = (hole(M[-1], J[-1], Q[-1])[0] - hole(M[0], J[0], Q[0])[0]) / 4
        worst = max(worst, abs(n / gain - 1))
    check('3c the turns of all that has fallen in add up to A/4, for a hole that turns and is charged, in whatever order it is filled', worst, 1e-7)


def one_quantum():
    """What a quantum of a real hole takes from A/4 hbar, which is E/T, and the entropy of the light for each unit that the hole loses."""
    om = np.linspace(.02, 1.3, 260)
    x, tot = 8 * math.pi * om, np.zeros(3)
    for name, s in (('photons', 1), ('gravitons', 2)):
        acc = np.zeros(3)
        for l in range(s, s + 4):
            n = swallowed(om, l, s) / np.expm1(x)
            w = 2 * (2 * l + 1) * (om[1] - om[0]) / (2 * math.pi)
            acc += w * np.array([n.sum(), (x * n).sum(), ((n + 1) * np.log1p(n) - np.where(n > 0, n * np.log(np.maximum(n, 1e-300)), 0)).sum()])
        tot += acc
        print('     %s: the mean quantum takes %.2f' % (name, acc[1] / acc[0]))
    check('3d photons and gravitons: entropy of the light per unit lost by the hole, against 1.4847 (Page 2013)', abs(tot[2] / tot[1] - 1.4847), 1e-3, '%.4f' % (tot[2] / tot[1]))
    check('3d the power in photons and gravitons, against 3.75e-5 hbar/M^2 (Page 1976)', abs(tot[1] / (8 * math.pi) / 3.750e-5 - 1), 3e-3, 'one quantum in %.0f M, for the sun in %.0f ms' % (1 / tot[0], 4.925490947e-3 / tot[0]))
    S = 4 * math.pi * 6.6743e-11 * 1.98847e30 ** 2 / (1.054571817e-34 * 2.99792458e8)
    print('     mass of the sun: A/4 hbar = %.2e; two equal halves take %.2e of it' % (S, S / 2))


# ---------------------------------------------------------------------------------------------- 4. the sum from what is not on record
def the_sum():
    worst = 0.0
    for n, N in ((2, 2), (2, 3), (3, 2), (3, 3)):
        P = {p: swap(p, n) for p in itertools.permutations(range(N))}
        A = np.array([q.reshape(-1) for q in P.values()]).T                          # all that commutes with every change of basis made alike on all copies
        com = np.linalg.svd(A, full_matrices=False)
        B = com[0][:, com[1] > 1e-9]
        left = sum(np.kron(q, np.eye(n ** N)) for q in P.values()) / len(P)          # an exchange of the amplitude sides alone
        inv = B.T @ left @ B
        w = np.linalg.eigvalsh((inv + inv.T) / 2)
        one = int((abs(w - 1) < 1e-9).sum())
        S = sum(P.values())
        rho = S / math.prod(n + i for i in range(N))
        worst = max(worst, abs(one - 1), abs(np.trace(rho) - 1), abs(np.trace(S) - math.prod(n + i for i in range(N))))
    check('4  no preferred state, no record of which amplitude meets which conjugate: one state is left, the sum over all ways', worst, 1e-9)
    worst = 0.0
    for k, W, N in ((2, 2, 2), (2, 2, 3), (3, 2, 2), (2, 3, 2)):
        n = k * W
        rho = sum(swap(p, n) for p in itertools.permutations(range(N))) / math.prod(n + i for i in range(N))
        t = tuple((i + 1) % N for i in range(N))
        order = [2 * i for i in range(N)] + [2 * i + 1 for i in range(N)]
        r = rho.reshape((k, W) * (2 * N)).transpose(order + [2 * N + i for i in order]).reshape(k ** N * W ** N, -1)
        r = np.einsum('aibi->ab', r.reshape(k ** N, W ** N, k ** N, W ** N))
        worst = max(worst, abs(np.trace(swap(t, k) @ r) - summed(N, k, W)), abs(np.trace(r @ swap(t, k)) - summed(N, k, W)))
    check('4  and a test of its light finds sum W^c(pi) k^c(pi^-1 tau) / sum (Wk)^c(pi)', worst, 1e-12)
    check('4  two copies: (W + k)/(Wk + 1)', max(abs(summed(2, k, W) - (W + k) / (W * k + 1)) for k, W in ((3, 5), (8, 8), (64, 4))), 1e-13)
    k, W = [1, 3, 6, 10], [24, 12, 5, 2]                                             # the light has the energy E in k_E states, and then the hole has W_E left
    d = sum(a * b for a, b in zip(k, W))
    z = states(d, 40000)
    i, has, two, three = 0, [], 0.0, 0.0
    for a, b in zip(k, W):
        x = z[:, i:i + a * b].reshape(-1, a, b)
        i += a * b
        R = np.einsum('xas,xbs->xab', x, x.conj())
        has.append(np.einsum('xaa->x', R).real.mean())
        two += np.einsum('xab,xba->x', R, R).real.mean()
        three += np.einsum('xab,xbc,xca->x', R, R, R).real.mean()
    ways = lambda N, a, b: summed(N, a, b) * math.prod(a * b + i for i in range(N))
    check('4  light with energies: the energy E has the chance k_E W_E/d', max(abs(h * d / (a * b) - 1) for h, a, b in zip(has, k, W)), 1e-2)
    check('4  and a test finds the same sum over ways for each energy (two and three copies)',
          max(abs(two * math.prod(d + i for i in range(2)) / sum(ways(2, a, b) for a, b in zip(k, W)) - 1),
              abs(three * math.prod(d + i for i in range(3)) / sum(ways(3, a, b) for a, b in zip(k, W)) - 1)), 1e-2)


# ---------------------------------------------------------------------------------------------- 5. one hole or many
def one_or_many():
    k, W = 6, 4
    R = np.array([light(s, k) for s in states(k * W, 60000)])
    pur = np.einsum('xab,xba->x', R, R).real
    check('5  one state for all copies, open which: the sum over the ways (two and three copies)',
          max(abs(pur.mean() / summed(2, k, W) - 1), abs(np.einsum('xab,xbc,xca->x', R, R, R).real.mean() / summed(3, k, W) - 1)), 1e-2)
    own2 = np.einsum('xab,xba->x', R[::2], R[1::2]).real.mean()
    own3 = np.einsum('xab,xbc,xca->x', R[::3], R[1::3], R[2::3]).real.mean()
    check("5  a state of its own for each copy: Hawking's k^(1-N)", max(abs(own2 * k - 1), abs(own3 * k * k - 1)), 1e-2)
    check('5  the purity of one state scatters about the sum as the formula says', abs(pur.std() / pur.mean() / spread(k, W) - 1), 2e-2, 'relative %.4f, bound sqrt 2/(W + k) = %.4f' % (pur.std() / pur.mean(), math.sqrt(2) / (W + k)))
    check('5  and by less than sqrt 2/(W + k)', max(spread(a, b) * (a + b) / math.sqrt(2) for a in (2, 3, 8, 50) for b in (2, 5, 64, 1000)), 1)
    dim = lambda n, M: math.comb(n + M - 1, M)
    check('5  M copies found in one state: the next is in it with the chance (M + 1)/(M + n)', max(abs(dim(n, M) / dim(n, M + 1) - (M + 1) / (M + n)) for n in (2, 24, 1000) for M in (0, 1, 7, 500)), 1e-13)
    a, b = states(k * W, 40000), states(k * W, 40000)
    b = b - (a.conj() * b).sum(1, keepdims=True) * a
    b /= np.linalg.norm(b, axis=1, keepdims=True)
    A, B = a.reshape(-1, k, W), b.reshape(-1, k, W)
    x = (abs(np.einsum('xar,xas->xrs', A.conj(), B)) ** 2).sum((1, 2)).mean()
    check('5  copies with different marks: k(W^2 - 1)/(k^2 W^2 - 1)', abs(x / marked(k, W) - 1), 1e-2)
    worst = 0
    for c in (0.1, 0.3, 0.6, 0.9):
        B = (math.sqrt(c) * a + math.sqrt(1 - c) * b).reshape(-1, k, W)
        x = (abs(np.einsum('xar,xas->xrs', A.conj(), B)) ** 2).sum((1, 2)).mean()
        worst = max(worst, abs(x / (c * summed(2, k, W) + (1 - c) * marked(k, W)) - 1), abs(c * summed(2, k, W) + (1 - c) * marked(k, W) - (k * (W * W - 1) + c * W * (k * k - 1)) / (k * k * W * W - 1)))
    check('5  copies whose starts agree with the chance c, under one law: c of the one and 1 - c of the other', worst, 1e-2)


def chain(L, J=.8, g=.9):
    """One fixed law, with no random number in it: a ring of L qubits, a coupling J, a field that never repeats along the ring, then a turn by g. It acts on a state, or on many as columns."""
    s = 1.0 - 2 * ((np.arange(2 ** L)[None] >> np.arange(L - 1, -1, -1)[:, None]) & 1)
    field = .8 + .4 * np.cos(2 * np.pi * (math.sqrt(5) - 1) / 2 * np.arange(L))
    d = np.exp(-1j * (J * (s * np.roll(s, -1, 0)).sum(0) + field @ s))
    c, i = math.cos(g), -1j * math.sin(g)

    def kick(v):
        shape = v.shape
        v = (v.T * d).T
        for j in range(L):
            v = v.reshape(2 ** j, 2, -1)
            v = np.stack([c * v[:, 0] + i * v[:, 1], i * v[:, 0] + c * v[:, 1]], 1)
        return v.reshape(shape)
    return kick


def meet(v, w, a):
    """Tr rho_v rho_w for the first a qubits."""
    x, y = v.reshape(2 ** a, -1), w.reshape(2 ** a, -1)
    if x.shape[1] <= x.shape[0]:
        return float((abs(H(x) @ y) ** 2).sum())
    return float(((x @ H(x)) * (y @ H(y)).T).sum().real)


def shared_with(v, L):
    """What one late qubit shares (second Renyi entropies, bits) with the hole and with the early light, as the early light grows from 0 to L - 1 qubits."""
    S = [0.0] + [-math.log2(meet(v, v, a)) for a in range(1, L)] + [0.0]
    f = lambda a: -math.log2((2 ** a + 2 ** (L - a)) / (2 ** L + 1))
    out = []
    for a in range(L):
        x = v.reshape(2 ** a, 2, -1)
        q = np.einsum('abc,adc->bd', x, x.conj())
        s = -math.log2(float((abs(q) ** 2).sum()))
        out.append((s + S[a + 1] - S[a], s + S[a] - S[a + 1], f(1) + f(a + 1) - f(a)))
    return np.array(out)


def one_law(L=16, start=60, times=200):
    kick = chain(L)
    v, w = np.zeros(2 ** L, complex), np.zeros(2 ** L, complex)
    v[0] = w[1] = 1                                                                  # w: one qubit differs at the start, the mark
    for _ in range(start):
        v, w = kick(v), kick(w)
    late = shared_with(v, L)
    P, Q = np.zeros((times, L - 1)), np.zeros((times, L - 1))
    for t in range(times):
        for a in range(1, L):
            P[t, a - 1], Q[t, a - 1] = meet(v, v, a), meet(v, w, a)
        for _ in range(3):
            v, w = kick(v), kick(w)
    return P, Q, late


def fixed_law(L=16):
    P, Q, late = one_law(L)
    s = np.array([summed(2, 2 ** a, 2 ** (L - a)) for a in range(1, L)])
    f = np.array([spread(2 ** a, 2 ** (L - a)) for a in range(1, L)])
    m = np.array([marked(2 ** a, 2 ** (L - a)) for a in range(1, L)])
    rms = np.sqrt(((P / s - 1) ** 2).mean(0))
    check('5  one state of one fixed law, nothing averaged, against the sum: largest deviation for any size of the light', abs(P[0] / s - 1).max(), 1e-2)
    check('5  its deviations have the predicted size', abs(rms / f - 1).max(), .15, 'ratios %.2f to %.2f' % ((rms / f).min(), (rms / f).max()))
    check('5  two starts that differ in one qubit, mean over the times, against copies with different marks', abs(Q.mean(0) / m - 1).max(), .15)
    check('7  one state of the same law: what a late qubit shares with the hole, against the sum (bits)', abs(late[:, 0] - late[:, 2]).max(), 1e-2)
    check('7  it has one partner: what it shares with the hole and with the early light adds up to two bits', abs(late[:, 0] + late[:, 1] - 2).max(), 1e-3)
    k, W = 2 ** 8, 2 ** 3
    print('     eleven qubits, eight of them as the light: alike %.4f, with different marks %.5f' % (summed(2, k, W), marked(k, W)))
    return P, Q, s, f, m, rms, late


# ---------------------------------------------------------------------------------------------- 6. records of one's own
def own_records():
    k, D, R = 6, 4, 3
    S = np.array([light(s, k) for s in states(k * D * R, 20000)])
    check("6  a record with R values beside the hole counts as D R states", abs(np.einsum('xab,xba->x', S, S).real.mean() / summed(2, k, D * R) - 1), 1e-2)
    worst = 0
    for R in (1, 2, 5):
        V = cr(R, 12)                                                                # twelve alternatives of a closed universe, and the record that is held in it
        worst = max(worst, abs(np.linalg.matrix_rank(H(V) @ V) - R))
    check('6  a closed universe has one state without a record and R with one of R values', worst, .5)
    R1, R2, Q = 6, 4, 2                                                              # two observers whose records agree on something with Q values
    both = [(a, b) for a in range(R1) for b in range(R2) if a % Q == b % Q]
    V = cr(len(both), 40)
    check('6  two observers who share a record with Q values: R1 R2/Q states for an index that holds both records', abs(np.linalg.matrix_rank(H(V) @ V) - R1 * R2 / Q), .5)


# ---------------------------------------------------------------------------------------------- 7. a body that falls in
# On the geometry: early light n (K states), a late quantum a (r states), and their partners m and c behind the horizon. A state is an array G[n, a, m, c].
# The hole keeps of the partners (m, c) the trace V[:, m, c]. First comes what is held, then V.
geometry = lambda K, r: np.einsum('nm,ac->namc', np.eye(K), np.eye(r)) / math.sqrt(K * r)
joined = lambda G, V: np.einsum('namc,smc->nas', G, V)
weight = lambda G, V: float((abs(joined(G, V)) ** 2).sum())


def tied(r):
    """r^2 states in which two systems of r states are fully tied, orthogonal to each other; the first one is the empty horizon."""
    X, Z = np.roll(np.eye(r), 1, 0), np.diag(np.exp(2j * np.pi * np.arange(r) / r))
    return np.array([np.linalg.matrix_power(X, p) @ np.linalg.matrix_power(Z, q) for p in range(r) for q in range(r)]) / math.sqrt(r)


def across(G, T):
    """The late quantum and its partner behind the horizon are found in the tied state T."""
    return np.einsum('nm,ac->namc', np.einsum('namc,ac->nm', G, T.conj()), T)


def with_light(G, r):
    """The late quantum is found tied to the part X of the early light, which has been taken out: n = (x, rest)."""
    K = G.shape[0]
    g = G.reshape((r, K // r) + G.shape[1:])
    return np.einsum('xa,jmc->xjamc', np.eye(r) / r, np.einsum('xjxmc->jmc', g)).reshape(G.shape)


def take_out(psi):
    """The change of the early light that brings out the partner X of the late quantum, for the state psi[n, a, s] of light and hole."""
    K, r, W = psi.shape
    e, u = np.linalg.eigh(np.einsum('nas,nat->st', psi, psi.conj()))
    rest = np.zeros((K // r, W), complex)
    for j, i in enumerate(np.argsort(e)[::-1][:min(K // r, W)]):
        rest[j] = math.sqrt(max(e[i], 0)) * u[:, i]
    goal = np.einsum('xa,js->xjas', np.eye(r) / math.sqrt(r), rest).reshape(K, r * W)
    a, _, b = np.linalg.svd(psi.reshape(K, r * W) @ H(goal))
    return H(a @ b)


def best(rho, r):
    """The chance, at least, with which a quantum of r states is found fully tied to what is outside rho (the state of the quantum and one part)."""
    n = len(rho) // r
    s = np.kron(np.eye(r) / r, np.einsum('iaib->ab', rho.reshape(r, n, r, n)))
    e, u = np.linalg.eigh(s)
    q = (u * np.sqrt(np.clip(e, 0, None))) @ H(u)
    return float(np.sqrt(np.clip(np.linalg.eigvalsh(q @ rho @ q), 0, None)).sum() ** 2)


def falls_in():
    empty, luck, yes_no, after, chances = 0.0, 0.0, 0.0, 0.0, []
    for K, r, W in ((64, 2, 4), (64, 2, 1), (16, 2, 16), (4, 2, 64), (81, 3, 3), (64, 4, 2)):
        psi = states(K * r * W, 1)[0].reshape(K, r, W)
        V, F, T = math.sqrt(K * r) * psi.transpose(2, 0, 1), geometry(K, r), tied(r)
        out = take_out(psi)
        for O in (np.eye(K), unitary(K), cr(K, K) / math.sqrt(2 * K), out):          # nothing, any change, any test, and the partner taken out of the early light
            G = np.einsum('nm,macd->nacd', O, F)
            empty = max(empty, weight(G - across(G, T[0]), V) / weight(G, V))
        G = np.einsum('nm,macd->nacd', out, F)
        g = with_light(G, r)                                                         # the tie to X is tested first ...
        f = weight(g, V)
        w = np.array([weight(across(g, x), V) for x in T])                           # ... and then the horizon
        luck = max(luck, abs(w / w.sum() - 1 / r ** 2).max())
        n = weight(g - across(g, T[0]), V)
        yes_no = max(yes_no, abs(w[0] / (w[0] + n) - 1 / (2 + f * r * r * (r * r - 2))))
        after = max(after, abs(weight(with_light(across(G, T[0]), r), V) - f))
        chances.append(f)
    check('7a the horizon is empty: weight of anything else, whatever was done to the early light, for six holes', empty, 1e-25)
    K, r, W, m = 16, 2, 16, 3000
    q, p = unitary(K)[:, :K // 2], unitary(r * r)[:, :r * r // 2]                    # a test of the early light, then one across the horizon
    G = np.einsum('nk,mk,macd->nacd', q, q.conj(), geometry(K, r)).transpose(0, 2, 1, 3).reshape(K, K, r * r)
    G = np.einsum('ij,kj,nmk->nmi', p, p.conj(), G).reshape(K, K, r, r).transpose(0, 2, 1, 3)
    c, k = float((abs(G) ** 2).sum()), K * r
    s = np.einsum('namc,napd->mcpd', G, G.conj()).reshape(k, k)
    x = np.array([weight(G, math.sqrt(k) * z.reshape(K, r, W).transpose(2, 0, 1)) for z in states(k * W, m)]) / c
    size = math.sqrt((k * np.trace(s @ s).real - c * c) / (k * W + 1)) / c
    check('7b a test chosen without regard to the state of the hole: in the mean the chance on the geometry', abs(x.mean() - 1), 5 * size / math.sqrt(m))
    check('7b one hole differs from it by less than the fraction 1/sqrt W, and by as much as the formula says', abs(x.std() / size - 1), 5e-2, '%.3f, 1/sqrt W = %.3f' % (x.std(), W ** -.5))
    r, worst = 2, 0.0
    for K, W, m in ((8, 16, 400), (16, 8, 400), (64, 2, 400), (3, 5, 4000)):
        x = states(r * K * W, m).reshape(m, r, K, W)
        a = np.einsum('xaks,xbkt->xasbt', x, x.conj()).reshape(m, r * W, r * W)
        worst = max(worst, abs((abs(a) ** 2).sum((1, 2)).mean() * r * W / (1 + (r * r * W * W - 1) / (r * K * W + 1)) - 1))
    check('7c purity of the late quantum with the hole: 1/(rW) times 1 + (r^2W^2 - 1)/(rKW + 1)', worst, 2e-2)
    K, W = 256, 2
    light_, hole, moved = [], [], []
    for z in states(r * K * W, 20):
        x = z.reshape(r, K, W)
        light_.append(best(np.einsum('aks,bkt->asbt', x, x.conj()).reshape(r * W, r * W), r))
        hole.append(best(np.einsum('aks,bls->akbl', x, x.conj()).reshape(r * K, r * K), r))
        psi = x.transpose(1, 0, 2)
        out, O = take_out(psi), unitary(r)
        inside = np.einsum('nm,mbs,ab->nas', out, psi, O.T)                          # a change O of the partner behind the horizon is O^T on the late quantum
        y = np.einsum('nm,mas->nas', out, psi).reshape(r, K // r, r, W)
        moved.append(np.linalg.norm(inside - np.einsum('xy,yjas->xjas', O, y).reshape(K, r, W)))
    T2 = tied(r)
    check('7c long after the middle the late quantum is tied to the early light, and to the hole only by luck', max(1 - np.mean(light_), abs(np.mean(hole) - 1 / r ** 2)), 1e-2, 'chances %.3f and %.3f' % (np.mean(light_), np.mean(hole)))
    check('7c a change of the partner behind the horizon and the same change of X come to the same for light and hole, up to sqrt(rW/K)', np.mean(moved), math.sqrt(r * W / K), '%.3f' % np.mean(moved))
    check('7d the tie to X found first: each of the r^2 tied states across the horizon then has the chance 1/r^2', luck, 1e-12, 'the tie to X had the chances %s' % ', '.join('%.2f' % c for c in chances))
    check('7d asked only yes or no, the horizon is then found empty with the chance 1/(2 + f r^2(r^2 - 2))', yes_no, 1e-12)
    check('7  the horizon found empty first: the tie to X has the chance that it had before', after, 1e-12)
    held, others = [], []
    for z in states(r * 512 * 2, 12):                                               # K = 512, W = 2: long after the middle
        psi = z.reshape(512, r, 2)
        V = math.sqrt(512 * r) * psi.transpose(2, 0, 1)
        G = np.einsum('nm,macd->nacd', take_out(psi), geometry(512, r))
        parts = [G * (np.arange(r) == j)[None, None, None, :] for j in range(r)]     # a body inside finds the partner in its state j
        held.append(sum(weight(with_light(g, r), V) for g in parts) / sum(weight(g, V) for g in parts))
        g = with_light(G, r)                                                         # somebody outside has found the tie to X
        f, e = weight(g, V) / weight(G, V), weight(across(g, T2[0]), V)
        others.append(abs(e / (e + weight(g - across(g, T2[0]), V)) - 1 / (2 + f * r * r * (r * r - 2))))
    check('7  an event held inside shows outside: the partner found in one of its r states leaves the tie to X the chance 1/r', abs(np.mean(held) - 1 / r), 1e-2, '%.3f for r = %d' % (np.mean(held), r))
    check('7  a test by somebody else counts: a body that never touched the light then finds the horizon empty with the chance of 7d', max(others), 1e-9)
    worst = 0.0
    for r in (2, 3, 4):
        f = np.eye(r).reshape(-1) / math.sqrt(r)
        P = np.kron(np.outer(f, f), np.eye(r))                                       # the quantum fully tied to A
        g = np.zeros((r ** 3, r))
        for a in range(r):
            g[np.arange(r) * r * r + a * r + np.arange(r), a] = 1 / math.sqrt(r)     # the quantum fully tied to B, with A in the state a
        worst = max(worst, abs(np.linalg.eigvalsh(P + g @ g.T).max() - 1 - 1 / r), abs(g.T @ P @ g - np.eye(r) / r ** 2).max())
    check('7  two systems side by side: the chances of two ties add up to at most 1 + 1/r, and after one is certain the other has 1/r^2', worst, 1e-12)


# ---------------------------------------------------------------------------------------------- 8. what fell in
def shares(m, W, K, r):
    """A thing with m states, tied to a record outside, falls into a hole of W states that has given off light with K states; the hole then gives off r states, and W1 = mW/r are left.
    The sum over the two ways: mean purity of the record with what is left, of what is left alone, and the excess of the first over 1/(m W1)."""
    d = m * W
    L = d / r
    one, joint = L * (r * r - 1) / (d * d - 1), r * (L * L - 1) / (d * d - 1)
    P = 1 / min(K, W)
    q = m * m * W * P
    return one / m + joint * P, one + joint * P / m, (q - 1) * (L * L - 1) / (d * d - 1)


def fallen(U, m, K, r):
    """The same two purities for one given law U on the states (thing, hole), with the light taken from the end."""
    d = len(U)
    W, L = d // m, d // r
    if K >= W:
        K = W
    x = U.reshape(L, r, m, W)[:, :, :, :K]                                           # (left, light; thing, hole): K equally likely states of the hole
    a = np.einsum('wask,vatk->swtv', x, x.conj()) / (m * K)
    b = np.einsum('swsv->wv', a)
    return float((abs(a) ** 2).sum()), float((abs(b) ** 2).sum())


def bits(joint, left, m):
    """What the record and what is left of the hole share (second Renyi entropies)."""
    return math.log2(m) - math.log2(left) + math.log2(joint)


def fell_in(L=10, kicks=20):
    worst, end = 0.0, 0.0
    for m, W, K, r in ((2, 32, 32, 2), (2, 32, 64, 8), (2, 32, 8, 8), (2, 32, 1, 16), (3, 27, 27, 9), (4, 16, 16, 16)):
        P = np.array([fallen(unitary(m * W), m, K, r) for _ in range(300)])
        joint, left, ex = shares(m, W, K, r)
        worst = max(worst, abs(P[:, 0].mean() / joint - 1), abs(P[:, 1].mean() / left - 1))
        end = max(end, abs(joint * m * (m * W // r) - 1 - ex) / (1 + ex), ex * r * r / (m * m * max(1, W / K) - 1))
    check('8  what fell in: mean purity of its record with what is left of the hole, the sum over two ways', worst, 2e-2)
    check('8  and this is (1 + eps)/(m W1) with eps below (q - 1)/r^2', end, 1 + 1e-12)
    kick, U = chain(L), np.eye(2 ** L, dtype=complex)
    for _ in range(kicks):
        U = kick(U)
    one = {}
    for K in (2 ** (L - 1), 1):                                                      # a hole past the middle of its evaporation, and a young one
        n = range(L)
        one[K] = np.array([[bits(*fallen(U, 2, K, 2 ** j), 2), bits(*shares(2, 2 ** (L - 1), K, 2 ** j)[:2], 2)] for j in n])
    check('8  one fixed law, a ring of ten qubits: what the thing shares with the hole as light comes out, against the sum (bits)', max(abs(x[:, 0] - x[:, 1]).max() for x in one.values()), 5e-2,
          'old hole, after 0 to 4 qubits: ' + ', '.join('%.2f' % x for x in one[2 ** (L - 1)][:5, 0]))
    return one


# ---------------------------------------------------------------------------------------------- 9 and 10. a hole that changes
def cold_hole():
    N = 4096
    t, k = 2 * np.pi * np.arange(N) / N, np.fft.fftfreq(N, 1 / N)

    def cost(e):
        """Minus the integral of Schwarz's derivative of tan(f/2) for the course f = t + e of a clock, over one turn."""
        D = lambda n: np.fft.ifft((1j * k) ** n * np.fft.fft(e)).real
        f = 1 + D(1)
        return -(D(3) / f - 1.5 * (D(2) / f) ** 2 + .5 * f ** 2).mean() * 2 * np.pi
    even = cost(0 * t)
    b = .6                                                                           # a change of reference of the line, far from one
    change = np.unwrap(2 * np.arctan2((1 + b) * np.sin(t / 2), (1 - b) * np.cos(t / 2))) - t
    check('10b a change of reference of the line costs nothing', abs(cost(change) - even), 1e-10)
    check('10b a wave of n periods on the clock costs in proportion to n^2(n^2 - 1)', max(abs((cost(1e-3 * np.cos(n * t)) - even) / 1e-6 - n * n * (n * n - 1) * np.pi / 2) / n ** 4 for n in (1, 2, 3, 4, 5)), 1e-3)
    s = np.linspace(0, 60, 600001)
    worst = 0.0
    for q in (.5, 1.0, 4.0):
        y = s * (np.exp(2 * np.pi * s - q * s * s / 2) - np.exp(-2 * np.pi * s - q * s * s / 2)) / 2
        worst = max(worst, abs(y.sum() * (s[1] - s[0]) / (.5 * (2 * np.pi / q) ** 1.5 * np.exp(2 * np.pi ** 2 / q)) - 1))
    check('10b the sum over clocks belongs to the density s sinh(2 pi s) ds', worst, 1e-8)
    Q, d = 1.0, 1e-3
    M = math.sqrt(Q * Q + d * d)
    check('10b and 2 pi s = 2 pi Q delta/hbar is half the difference of the two horizons, with E = delta^2/2Q', max(abs(math.pi * ((M + d) ** 2 - (M - d) ** 2) / 2 / (2 * math.pi * Q * d) - 1), abs((M - Q) / (d * d / 2 / Q) - 1)), 1e-5)
    # gravity in two dimensions with the law M(y) = y^2 + mu e^(-2 pi (1 - al) y): the closed form of Turiaci, Usatyuk and Weng (2021), eqs. (1.3) and (1.4), against the integral over all areas with M(y) <= M.
    # Expanded in mu it has finitely many terms, those with n (1 - al) < 1, and each is a Bessel function (from the review of December 26, 2026, recomputed here).
    from scipy.special import binom, gamma, iv
    x, wx = np.polynomial.legendre.leggauss(200)

    def term(n, a, u, down):
        """The n-th term of the condition for the lowest mass (down = 1), or of its derivative (down = 0)."""
        z = np.sqrt(u)
        return -binom(.5, n) * math.sqrt(math.pi) / gamma(n - .5) * (a / (2 * z)) ** (n - down) * iv(abs(n - down), a * z)
    simple, worst = 0.0, 0.0
    for mu, al in ((0.0, .5), (.05, .5), (.3, .6), (1.0, .7)):
        law = lambda y: y * y + mu * np.exp(-2 * np.pi * (1 - al) * y)
        a_ = [2 * np.pi * (1 - n * (1 - al)) for n in range(12) if n * (1 - al) < 1 - 1e-12]
        F = lambda u, down: sum(mu ** n * term(n, a, u, down) for n, a in enumerate(a_))
        y = np.linspace(-1, 2, 3000001)
        y0 = y[law(y).argmin()]
        low = E0 = law(y0)
        if mu:                                                                       # the lowest mass of the closed form, by bisection
            a, b = max(low - .1, 1e-6), low + .1
            for _ in range(60):
                E0 = (a + b) / 2
                a, b = (E0, b) if (F(E0, 1) > 0) == (F(a, 1) > 0) else (a, E0)
        for up in (.2, .6, 1.5):
            E = low + up
            s_ = math.sqrt(E - E0) * (x + 1) / 2
            exact = (wx * F(E - s_ ** 2, 0)).sum() * math.sqrt(E - E0)
            ends = []
            for a, b in ((y0 - 5, y0), (y0, y0 + 5)):                                # the two horizons
                for _ in range(60):
                    m = (a + b) / 2
                    a, b = (m, b) if (law(m) > E) == (law(a) > E) else (a, m)
                ends.append((a + b) / 2)
            d = abs(exact / ((math.exp(2 * np.pi * ends[1]) - math.exp(2 * np.pi * ends[0])) / (4 * np.pi)) - 1)
            simple, worst = (max(simple, d), worst) if mu == 0 else (simple, max(worst, d))
    check('10a gravity in two dimensions, simplest law: the closed form is the integral over all areas that the mass allows', simple, 1e-6)
    check('10a and with a lowest mass, as a charged hole has, it is this integral to five parts in 100,000 (nine cases)', worst, 5e-5, 'largest %.1e' % worst)
    M, Q, J = 1.0, .3, .2
    d = math.sqrt(M * M - Q * Q - J * J / M ** 2)
    ar = [4 * math.pi * ((M + e * d) ** 2 + J * J / M ** 2) for e in (1, -1)]
    check('10c the product of the two areas is (8 pi J)^2 + (4 pi Q^2)^2', abs(ar[0] * ar[1] / ((8 * math.pi * J) ** 2 + (4 * math.pi * Q * Q) ** 2) - 1), 1e-12)
    worst = 0.0
    for G_, l, M_, J_ in ((.1, 1.0, 3.0, 1.7), (.02, 2.0, 5.0, 0.0), (.3, .7, 1.0, .69)):       # a hole in three dimensions
        rr = [math.sqrt(4 * G_ * M_ * l * l * (1 + e * math.sqrt(1 - (J_ / (M_ * l)) ** 2))) for e in (1, -1)]
        EL, ER = (M_ * l + J_) / 2, (M_ * l - J_) / 2
        SL, SR = (2 * math.pi * math.sqrt(3 * l / (2 * G_) * E / 6) for E in (EL, ER))           # Cardy, with c = 3 l/2G
        worst = max(worst, abs(rr[0] - 2 * math.sqrt(G_ * l) * (math.sqrt(EL) + math.sqrt(ER))), abs(rr[1] - 2 * math.sqrt(G_ * l) * (math.sqrt(EL) - math.sqrt(ER))),
                    abs(SL + SR - 2 * math.pi * rr[0] / (4 * G_)), abs(SL - SR - 2 * math.pi * rr[1] / (4 * G_)),
                    abs(4 * math.sinh(SL) * math.sinh(SR) / (math.exp(SL + SR) - math.exp(SL - SR) - math.exp(SR - SL) + math.exp(-SL - SR)) - 1))
    check('10  three dimensions: r+- = 2 sqrt(G l)(sqrt E+ +- sqrt E-), the entropies of the legs add to A+/4 and differ by A-/4, and 4 sinh sinh is the sum of four terms', worst, 1e-9)
    worst, P = 0.0, np.linspace(0, 40, 400001)
    for b in (.4, .25, .7):                                                         # the sum over the clock of one leg (the vacuum character, turned) and its density
        for t in (.6, 1.0, 1.7):
            Qb = b + 1 / b
            u, v, g = 2 * math.pi * b * P, 2 * math.pi * P / b, 2 * math.pi * t * P * P + math.pi * Qb * Qb / (2 * t)      # in exponents, so that nothing overflows
            f = math.sqrt(2) * (np.exp(u + v - g) - np.exp(v - u - g) - np.exp(u - v - g) + np.exp(-u - v - g))
            miss = abs((f[:-1] + f[1:]).sum() * (P[1] - P[0]) / 2 / ((1 - math.exp(-2 * math.pi / t)) / math.sqrt(t)) - 1)
            assert np.isfinite(miss)
            worst = max(worst, miss)
    check('10  the exact sum over the clock of one leg has the density sinh(2 pi b P) sinh(2 pi P/b), with 2 pi P/b the entropy of the leg', worst, 1e-6)
    Mh, q = 30.0, np.linspace(-6, 6, 400001)
    dq = np.sqrt(Mh * Mh - q * q)
    wq = np.exp(np.pi * ((Mh + dq) ** 2 - 4 * Mh * Mh))
    wq /= wq.sum()
    check('10e nobody holds the charge: its mean square is hbar/4 pi, and the mean radius of the inner horizon is hbar/8 pi M', max(abs((wq * q * q).sum() * 4 * np.pi - 1), abs((wq * (Mh - dq)).sum() * 8 * np.pi * Mh - 1)), 1e-3)
    m = np.linspace(.05, 2, 200001)
    T = (1 - np.exp(-4 * np.pi * m * m)) / (8 * np.pi * m)
    n = np.arange(-60, 61)
    w = np.exp(-2 * np.pi * n * n * 7.2973525693e-3)
    print('     neutral hole in Planck units: largest temperature %.4f at the mass %.3f; charge that nobody holds: %.2f elementary charges' % (T.max(), m[T.argmax()], math.sqrt((n * n * w).sum() / w.sum())))
    kk, W, y, m = 5, np.array([12, 8, 4]), np.array([1.0, .35, 2.0]), 100000
    Z = lambda n: float((W * y ** n).sum())

    def lengths(p):
        seen, out = set(), []
        for i in range(len(p)):
            n = 0
            while i not in seen:
                seen.add(i)
                i, n = p[i], n + 1
            if n:
                out.append(n)
        return out
    x = cr(m, kk, W.sum()) * np.sqrt(np.repeat(y, W) / 2)
    R = np.einsum('xas,xbs->xab', x, x.conj())
    tr = np.einsum('xaa->x', R).real
    worst = 0.0
    for N, v in ((2, np.einsum('xab,xba->x', R, R).real), (3, np.einsum('xab,xbc,xca->x', R, R, R).real)):
        a = b = 0.0
        for p in itertools.permutations(range(N)):
            inv = [p.index(i) for i in range(N)]
            w = math.prod(Z(n) for n in lengths(p))
            a += w * kk ** cycles([(inv[i] + 1) % N for i in range(N)])
            b += w * kk ** cycles(p)
        worst = max(worst, abs(v.mean() / (tr ** N).mean() / (a / b) - 1))
    check('11 edges whose number of states is not sharp: an edge shared by n copies counts sum W_E y(E)^n (two and three copies)', worst, 1e-2)


# ---------------------------------------------------------------------------------------------- the figure
def figure(name, data, one, L=16, ten=10):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    INK, BLUE, RED, GREEN = '#222222', '#0072B2', '#C04F15', '#1B7F5C'
    PT = 9.0
    P, Q, s, f, m, rms, late = data
    dot = dict(ms=4.0, mec='white', mew=.5, zorder=4)
    with plt.rc_context({'font.size': PT, 'axes.titlesize': PT + .5, 'axes.labelsize': PT, 'xtick.labelsize': PT, 'ytick.labelsize': PT, 'axes.linewidth': .8, 'savefig.dpi': 400}):
        fig, ax = plt.subplots(1, 3, figsize=(8.2, 2.7), gridspec_kw=dict(wspace=.36, width_ratios=(1.15, 1, 1)))
        a, b, c = ax
        x = np.linspace(0, L, 400)
        k, W = 2 ** x, 2 ** (L - x)
        a.plot(x, -np.log2((W + k) / (W * k + 1)), color=BLUE, lw=1.6)
        a.plot(x, x, color=RED, lw=1.6)
        n = np.arange(1, L)
        a.plot(n, -np.log2(P[0]), 'o', color=BLUE, **dot)
        a.plot(n, -np.log2(Q[0]), 's', color='white', ms=3.6, mec=RED, mew=1.0, zorder=4)
        a.set_xlim(0, L + .4); a.set_ylim(0, L + 1.2)
        a.set_yticks([0, 4, 8, 12, 16])
        a.set_xlabel('qubits that are light'); a.set_ylabel('entropy found (bits)')
        a.text(10.6, 13.7, 'copies with\ndifferent marks', color=RED, ha='right', va='center')
        a.text(8.1, 3.0, 'copies alike', color=BLUE, ha='center', va='center')
        a.set_title('one law, nothing averaged', loc='left', pad=5, color=INK)
        g = lambda q: -np.log2((2 ** q + 2 ** (L - q)) / (2 ** L + 1))
        z = np.linspace(0, L - 1, 300)
        h = g(1.0) + g(z + 1) - g(z)
        b.plot(z, h, color=GREEN, lw=1.6); b.plot(z, 2 * g(1.0) - h, color=BLUE, lw=1.6)
        b.plot(np.arange(L), late[:, 0], 'o', color=GREEN, **dot); b.plot(np.arange(L), late[:, 1], 'o', color=BLUE, **dot)
        b.set_xlim(0, L); b.set_ylim(0, 2.15); b.set_yticks([0, 1, 2])
        b.set_xlabel('qubits that are early light'); b.set_ylabel('shared information (bits)')
        b.text(5.6, 1.12, 'with the\nhole', color=GREEN, ha='right', va='center')
        b.text(9.6, 1.0, 'with the\nearly light', color=BLUE, ha='left', va='center')
        b.set_title('what a late qubit is tied to', loc='left', pad=5, color=INK)
        y = np.linspace(0, ten - 1, 300)
        for K, col in ((2 ** (ten - 1), BLUE), (1, GREEN)):
            c.plot(y, [bits(*shares(2, 2 ** (ten - 1), K, 2 ** q)[:2], 2) for q in y], color=col, lw=1.6)
            c.plot(np.arange(ten), one[K][:, 0], 'o', color=col, **dot)
        c.set_xlim(0, ten); c.set_ylim(0, 2.15); c.set_yticks([0, 1, 2])
        c.set_xlabel('qubits given off after the fall'); c.set_ylabel('shared with the hole (bits)')
        c.text(1.75, .62, 'old\nhole', color=BLUE, ha='left', va='center')
        c.text(6.1, 1.3, 'young\nhole', color=GREEN, ha='left', va='center')
        c.set_title('a qubit that fell in', loc='left', pad=5, color=INK)
        for q, l in zip(ax, 'abc'):
            q.set_xticks([0, 4, 8, 12, 16] if l != 'c' else [0, 2, 4, 6, 8, 10]); q.spines[['top', 'right']].set_visible(False)
            q.text({'a': -.19, 'b': -.22, 'c': -.22}[l], 1.04, l, transform=q.transAxes, fontweight='bold', fontsize=PT + 1.5, va='bottom', ha='left', color=INK)
        fig.savefig(name, bbox_inches='tight')
    return fig


if __name__ == '__main__':
    reach_and_room(); given_off(); number_of_states(); one_quantum(); the_sum(); one_or_many()
    data = fixed_law()
    own_records(); falls_in()
    one = fell_in()
    cold_hole()
    if len(sys.argv) > 1:
        figure(sys.argv[1], data, one)
    print('%d of %d checks hold' % (sum(OK), len(OK)))
