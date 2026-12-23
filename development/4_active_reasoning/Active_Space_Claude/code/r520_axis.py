"""R1452: a spin measured twice, at any distance, and what a magnetic field changes (Paper II, after Proposition 39). hbar = q = 1. Needs numpy and scipy, a few seconds."""
import numpy as np
from scipy.linalg import expm
RES = []; rng = np.random.default_rng(23); SIG = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; one = np.eye(2)


def ok(text, cond):
    RES.append(bool(cond)); print('  %s   %s' % ('ok' if cond else 'NO', text))


def unit(v):
    return v / np.linalg.norm(v)


def spinor(n):
    w, V = np.linalg.eigh(sum(a * s for a, s in zip(n, SIG))); return V[:, 1]


def free():
    """Free flight on a line: the state stays (place) x (spin)."""
    x = np.linspace(-90, 90, 36001); h = x[1] - x[0]; k = 2 * np.pi * np.fft.fftfreq(len(x), h); f0 = np.exp(-(x + 40) ** 2 / 4 + 3j * x) / (2 * np.pi) ** .25; worst = 0; far = []
    for t in (0, 5, 12, 20):
        f = np.fft.ifft(np.fft.fft(f0) * np.exp(-1j * k * k * t / 2)); far.append(np.sum(x * np.abs(f) ** 2) * h + 40)
        for _ in range(5):
            n = unit(rng.normal(size=3)); u = spinor(n); st = f[:, None] * u[None, :]; again = np.sum(np.abs(st @ u.conj()) ** 2) * h; worst = max(worst, abs(again - 1))
    ok('(a) free flight over %s: the same component is found again with probability one (worst %.0e)' % (', '.join('%.0f' % d for d in far), worst), worst < 1e-9 and far[-1] > 50)
    psi = (np.kron([1, 0], [0, 1]) - np.kron([0, 1], [1, 0])) / np.sqrt(2); worst = 0                        # a pair with total spin zero, its parts at any distance
    for _ in range(200):
        u = spinor(unit(rng.normal(size=3))); worst = max(worst, abs(np.kron(u, u).conj() @ psi) ** 2)
    ok('(a) a pair of total spin zero: equal results along one axis have probability zero, and no distance enters the state (%.0e)' % worst, worst < 1e-12)


def lanes():
    """On the leaf (unit quaternions): a frame of one lane is q s_a, of the other s_a q. Directions agree within a lane and differ between the lanes by the turn 2 chi about the path."""
    worst = along = 0
    for _ in range(300):
        n = unit(rng.normal(size=3)); chi = rng.uniform(0, np.pi); q = np.cos(chi) * one + 1j * np.sin(chi) * sum(a * s for a, s in zip(n, SIG))                                                                 # the place at the distance chi in the direction n
        R = np.array([[np.trace(SIG[a] @ q.conj().T @ SIG[b] @ q).real / 2 for b in range(3)] for a in range(3)])                                                                                               # s_b q = q (q^-1 s_b q): right frame in terms of the left one
        ang = np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1)); want = 2 * chi if 2 * chi <= np.pi else 2 * np.pi - 2 * chi; worst = max(worst, abs(ang - want)); along = max(along, np.abs(R @ n - n).max())
    pc = 3.0857e16; ell = 10.5e3 * pc
    ok('(b) between two places at the distance chi the two lanes disagree on a direction by the turn 2 chi about the path (%.0e) and agree along the path (%.0e); for a leaf of 10.5 kpc that is %.1e rad per meter' % (worst, along, 2 / ell), worst < 1e-7 and along < 1e-12)


def field():
    n = 60; a = np.diag(np.sqrt(np.arange(1, n)), 1).astype(complex); B = .7; I = np.eye(n); px, py = np.sqrt(B / 2) * (a + a.conj().T), np.sqrt(B / 2) * (a - a.conj().T) / 1j; keep = slice(0, n - 4)      # moves across a field along the third axis
    w = np.abs((px @ py - py @ px - 1j * B * I)[keep, keep]).max(); pis = [px, py, .4 * I]; A = sum(np.kron(q, m) for q, m in zip(pis, SIG)); sq = sum(np.kron(q @ q, one) for q in pis); idx = np.arange(2 * (n - 4))
    e = np.abs((A @ A - sq + B * np.kron(I, SIG[2]))[np.ix_(idx, idx)]).max(); free = [rng.normal() for _ in range(3)]; A0 = sum(p * s for p, s in zip(free, SIG)); e0 = np.abs(A0 @ A0 - sum(p * p for p in free) * one).max()
    ok('(c) without a field (A.pi)^2 = pi_1^2 + pi_2^2 + pi_3^2 (%.0e); with one the moves do not commute, [pi_1, pi_2] = i B (%.0e), and what is left over is -B.A (%.0e)' % (e0, w, e), max(w, e, e0) < 1e-9)
    worst = 0
    for _ in range(200):                                                                                     # H = -(g/4m) B.sigma turns the spin at the rate g B/2m
        m, g, t = rng.uniform(.5, 2), 2., rng.uniform(0, 9); Bv = rng.normal(size=3); b = np.linalg.norm(Bv); n0 = unit(rng.normal(size=3)); u = spinor(n0); H = -(g / 4 / m) * sum(x * s for x, s in zip(Bv, SIG)); p = abs(u.conj() @ expm(-1j * H * t) @ u) ** 2
        s2 = 1 - (n0 @ Bv / b) ** 2; worst = max(worst, abs(p - (1 - s2 * np.sin(b * t / 2 / m) ** 2)))
    ok('(d) in a field B the second measurement agrees with the chance 1 - sin^2(angle between axis and field) sin^2(q B t/2m) (worst %.0e)' % worst, worst < 1e-12)
    H = A @ A / 2; c = np.abs(H @ A - A @ H).max(); ge = 2 * 1.00115965218
    H2 = sq / 2 - ge / 4 * B * np.kron(I, SIG[2]); d = (H2 @ A - A @ H2); dd = np.abs(d[np.ix_(idx, idx)]).max()
    ok("(e) with g = 2 the spin along the particle's own motion commutes with the energy in a field (%.0e); with the electron's measured moment it does not (%.1e), and that remainder is what experiments on g - 2 read" % (c, dd), c < 1e-9 and dd > 1e-4)


if __name__ == '__main__':
    free(); lanes(); field(); print('%d of %d hold' % (sum(RES), len(RES)))
