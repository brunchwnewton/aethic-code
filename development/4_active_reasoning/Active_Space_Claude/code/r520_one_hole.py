#!/usr/bin/env python3
"""r520 -- one hole or many: whose traces count, the sum over edges from what is not on record, and one fixed law with nothing averaged
(paper "What the Information Paradox Forgets", active_paradox).

Numerical checks of Propositions 2 to 5 of the paper, each against a bound, and its second figure. NumPy, and Matplotlib for the figure. About half a minute.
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


# ---------------------------------------------------------------------------------------------- 3. the sum from what is not on record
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
    check('3  no preferred state, no record of which amplitude meets which conjugate: one state is left, the sum over all ways', worst, 1e-9)
    worst = 0.0
    for k, W, N in ((2, 2, 2), (2, 2, 3), (3, 2, 2), (2, 3, 2)):
        n = k * W
        rho = sum(swap(p, n) for p in itertools.permutations(range(N))) / math.prod(n + i for i in range(N))
        t = tuple((i + 1) % N for i in range(N))
        order = [2 * i for i in range(N)] + [2 * i + 1 for i in range(N)]
        r = rho.reshape((k, W) * (2 * N)).transpose(order + [2 * N + i for i in order]).reshape(k ** N * W ** N, -1)
        r = np.einsum('aibi->ab', r.reshape(k ** N, W ** N, k ** N, W ** N))
        worst = max(worst, abs(np.trace(swap(t, k) @ r) - summed(N, k, W)), abs(np.trace(r @ swap(t, k)) - summed(N, k, W)))
    check('3  and a test of its light finds sum W^c(pi) k^c(pi^-1 tau) / sum (Wk)^c(pi)', worst, 1e-12)
    check('3  two copies: (W + k)/(Wk + 1)', max(abs(summed(2, k, W) - (W + k) / (W * k + 1)) for k, W in ((3, 5), (8, 8), (64, 4))), 1e-13)
    m, W = 7.0, 90.0
    check("3  a test of m alternatives differs from Hawking's 1/m by the factor 1 + (m^2 - 1)/(Wm + 1)", abs(m * (W + m) / (W * m + 1) - 1 - (m * m - 1) / (W * m + 1)), 1e-13)


# ---------------------------------------------------------------------------------------------- 4. one hole or many
def one_or_many():
    k, W = 6, 4
    R = np.array([light(s, k) for s in states(k * W, 60000)])
    pur = np.einsum('xab,xba->x', R, R).real
    check('4  one state for all copies, open which: the sum over the ways (two and three copies)',
          max(abs(pur.mean() / summed(2, k, W) - 1), abs(np.einsum('xab,xbc,xca->x', R, R, R).real.mean() / summed(3, k, W) - 1)), 1e-2)
    own2 = np.einsum('xab,xba->x', R[::2], R[1::2]).real.mean()
    own3 = np.einsum('xab,xbc,xca->x', R[::3], R[1::3], R[2::3]).real.mean()
    check("4  a state of its own for each copy: Hawking's k^(1-N)", max(abs(own2 * k - 1), abs(own3 * k * k - 1)), 1e-2)
    check('4  the purity of one state scatters about the sum as the formula says', abs(pur.std() / pur.mean() / spread(k, W) - 1), 2e-2, 'relative %.4f, bound sqrt 2/(W + k) = %.4f' % (pur.std() / pur.mean(), math.sqrt(2) / (W + k)))
    check('4  and by less than sqrt 2/(W + k)', max(spread(a, b) * (a + b) / math.sqrt(2) for a in (2, 3, 8, 50) for b in (2, 5, 64, 1000)), 1)
    dim = lambda n, M: math.comb(n + M - 1, M)
    check('4  M copies found in one state: the next is in it with the chance (M + 1)/(M + n)', max(abs(dim(n, M) / dim(n, M + 1) - (M + 1) / (M + n)) for n in (2, 24, 1000) for M in (0, 1, 7, 500)), 1e-13)
    a, b = states(k * W, 40000), states(k * W, 40000)
    b = b - (a.conj() * b).sum(1, keepdims=True) * a
    b /= np.linalg.norm(b, axis=1, keepdims=True)
    A, B = a.reshape(-1, k, W), b.reshape(-1, k, W)
    x = (abs(np.einsum('xar,xas->xrs', A.conj(), B)) ** 2).sum((1, 2)).mean()
    check('4  copies with different marks: k(W^2 - 1)/(k^2 W^2 - 1)', abs(x / marked(k, W) - 1), 1e-2)


def chain(L, J=.8, g=.9):
    """One fixed law, with no random number in it: a ring of L qubits, a coupling J, a field that never repeats along the ring, then a turn by g."""
    s = 1.0 - 2 * ((np.arange(2 ** L)[None] >> np.arange(L - 1, -1, -1)[:, None]) & 1)
    field = .8 + .4 * np.cos(2 * np.pi * (math.sqrt(5) - 1) / 2 * np.arange(L))
    d = np.exp(-1j * (J * (s * np.roll(s, -1, 0)).sum(0) + field @ s))
    c, i = math.cos(g), -1j * math.sin(g)

    def kick(v):
        v = v * d
        for j in range(L):
            v = v.reshape(2 ** j, 2, -1)
            v = np.stack([c * v[:, 0] + i * v[:, 1], i * v[:, 0] + c * v[:, 1]], 1)
        return v.reshape(-1)
    return kick


def meet(v, w, a):
    """Tr rho_v rho_w for the first a qubits."""
    x, y = v.reshape(2 ** a, -1), w.reshape(2 ** a, -1)
    if x.shape[1] <= x.shape[0]:
        return float((abs(H(x) @ y) ** 2).sum())
    return float(((x @ H(x)) * (y @ H(y)).T).sum().real)


def one_law(L=16, start=60, times=200):
    kick = chain(L)
    v, w = np.zeros(2 ** L, complex), np.zeros(2 ** L, complex)
    v[0] = w[1] = 1                                                                  # w: one qubit differs at the start, the mark
    for _ in range(start):
        v, w = kick(v), kick(w)
    P, Q = np.zeros((times, L - 1)), np.zeros((times, L - 1))
    for t in range(times):
        for a in range(1, L):
            P[t, a - 1], Q[t, a - 1] = meet(v, v, a), meet(v, w, a)
        for _ in range(3):
            v, w = kick(v), kick(w)
    return P, Q


def fixed_law(L=16):
    P, Q = one_law(L)
    s = np.array([summed(2, 2 ** a, 2 ** (L - a)) for a in range(1, L)])
    f = np.array([spread(2 ** a, 2 ** (L - a)) for a in range(1, L)])
    m = np.array([marked(2 ** a, 2 ** (L - a)) for a in range(1, L)])
    rms = np.sqrt(((P / s - 1) ** 2).mean(0))
    check('4  one state of one fixed law, nothing averaged, against the sum: largest deviation for any size of the light', abs(P[0] / s - 1).max(), 1e-2)
    check('4  its deviations have the predicted size', abs(rms / f - 1).max(), .15, 'ratios %.2f to %.2f' % ((rms / f).min(), (rms / f).max()))
    check('4  two starts that differ in one qubit, mean over the times, against copies with different marks', abs(Q.mean(0) / m - 1).max(), .15)
    k, W = 2 ** 8, 2 ** 3
    print('     eleven qubits, eight of them as the light: alike %.4f, with different marks %.5f' % (summed(2, k, W), marked(k, W)))
    return P, Q, s, f, m, rms


# ---------------------------------------------------------------------------------------------- 5. records of one's own
def own_records():
    k, D, R = 6, 4, 3
    S = np.array([light(s, k) for s in states(k * D * R, 20000)])
    check("5  a record with R values beside the hole counts as D R states", abs(np.einsum('xab,xba->x', S, S).real.mean() / summed(2, k, D * R) - 1), 1e-2)
    worst = 0
    for R in (1, 2, 5):
        V = cr(R, 12)                                                                # twelve alternatives of a closed universe, and the record that is held in it
        worst = max(worst, abs(np.linalg.matrix_rank(H(V) @ V) - R))
    check('5  a closed universe has one state without a record and R with one of R values', worst, .5)


# ---------------------------------------------------------------------------------------------- the figure
def figure(name, data, L=16):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    INK, BLUE, RED = '#222222', '#0072B2', '#C04F15'
    PT = 8.5
    P, Q, s, f, m, rms = data
    with plt.rc_context({'font.size': PT, 'axes.titlesize': PT + .5, 'axes.linewidth': .8, 'savefig.dpi': 400}):
        fig, ax = plt.subplots(1, 2, figsize=(6.6, 2.75), gridspec_kw=dict(wspace=.36, width_ratios=(1.25, 1)))
        a = ax[0]
        x = np.linspace(0, L, 400)
        k, W = 2 ** x, 2 ** (L - x)
        a.plot(x, -np.log2((W + k) / (W * k + 1)), color=BLUE, lw=1.6)
        a.plot(x, x, color=RED, lw=1.6)
        n = np.arange(1, L)
        a.plot(n, -np.log2(P[0]), 'o', color=BLUE, ms=4.2, mec='white', mew=.5, zorder=4)
        a.plot(n, -np.log2(Q[0]), 's', color='white', ms=3.8, mec=RED, mew=1.0, zorder=4)
        a.set_xlim(0, L + .4); a.set_ylim(0, L + 1.2)
        a.set_xticks([0, 4, 8, 12, 16]); a.set_yticks([0, 4, 8, 12, 16])
        a.set_xlabel('qubits that are light, of 16'); a.set_ylabel('entropy found by the test (bits)')
        a.text(8.0, 12.6, 'copies with\ndifferent marks', color=RED, ha='right', va='center')
        a.text(8.1, 3.0, 'copies alike', color=BLUE, ha='center', va='center')
        a.set_title('one fixed law, nothing averaged', loc='left', pad=5, color=INK)
        b = ax[1]
        y = np.linspace(1, L - 1, 200)
        b.semilogy(y, [spread(2 ** q, 2 ** (L - q)) for q in y], color=BLUE, lw=1.6)
        b.semilogy(n, rms, 'o', color=BLUE, ms=4.2, mec='white', mew=.5, zorder=4)
        b.set_xlim(0, L); b.set_xticks([0, 4, 8, 12, 16]); b.set_ylim(2e-5, 6e-3)
        b.set_xlabel('qubits that are light, of 16'); b.set_ylabel('relative distance from the sum')
        b.set_title('how far one state is', loc='left', pad=5, color=INK)
        for q, l in zip(ax, 'ab'):
            q.spines[['top', 'right']].set_visible(False)
            q.text(-.17 if l == 'a' else -.27, 1.04, l, transform=q.transAxes, fontweight='bold', fontsize=PT + 1.5, va='bottom', ha='left', color=INK)
        fig.savefig(name, bbox_inches='tight')
    return fig


if __name__ == '__main__':
    reach_and_room(); the_sum(); one_or_many()
    data = fixed_law()
    own_records()
    if len(sys.argv) > 1:
        figure(sys.argv[1], data)
    print('%d of %d checks hold' % (sum(OK), len(OK)))
