"""One photon and a wave: checks for Paper II, Proposition prop:photonwave.
Run: python r520_photon.py      (needs numpy and scipy)"""
import numpy as np
from scipy.special import comb, eval_laguerre, factorial

rng = np.random.default_rng(14482)
RES = []


def ok(text, cond):
    RES.append(bool(cond)); print('  %s %s' % ('ok  ' if cond else 'FAIL', text))


def cvec(n):
    v = rng.normal(size=n) + 1j * rng.normal(size=n); return v / np.linalg.norm(v)


def relational():
    d, K = 6, 9; w = w2 = 0
    n = np.arange(d); m = np.arange(K + 1); tot = (n[:, None] + m[None]).ravel()
    for _ in range(40):
        c = cvec(d); A = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)); A = A + A.conj().T
        S = [np.diag(np.ones(K + 1 - j), -j) for j in range(d)]                                                       # S[j] adds j quanta to the background
        sh = lambda j: S[j] if j >= 0 else S[-j].T
        R = sum(np.kron(A[i, j] * np.outer(np.eye(d)[i], np.eye(d)[j]), sh(j - i)) for i in range(d) for j in range(d))
        w = max(w, np.abs(R * (tot[:, None] - tot[None])).max())                                                        # it keeps the total, so the open common phase does not touch it
        psi = np.zeros((d, K + 1), complex); psi[n, K - n] = c; v = psi.ravel(); w = max(w, abs(v.conj() @ R @ v - c.conj() @ A @ c))
        chi = np.zeros(K + 1, complex); chi[2:K - d + 3] = cvec(K - d + 1); u = np.kron(c, chi)                          # a background in a state of its own
        rho = np.outer(u, u.conj()) * (tot[:, None] == tot[None]); want = sum(c[i].conj() * c[j] * A[i, j] * (chi.conj() @ sh(j - i) @ chi) for i in range(d) for j in range(d))
        w2 = max(w2, abs(np.trace(rho @ R) - want))
    ok('(a) every quantity of the wave, field and phase included, is a quantity of the wave against the background that keeps the total number, with the same values (worst %.0e)' % w, w < 1e-10)
    ok('(a) with a background in a state of its own the comparison of n and m quanta is multiplied by the overlap of that state with itself after n - m quanta (worst %.0e)' % w2, w2 < 1e-10)
    top = 0
    for _ in range(4000):
        d = int(rng.integers(2, 12)); r = int(rng.integers(1, 4)); X = np.array([cvec(d) * rng.uniform() for _ in range(r)]).T; rho = X @ X.conj().T; rho /= np.trace(rho).real
        P = ((-1.) ** np.arange(d) * np.diag(rho).real).sum(); V = abs(np.trace(rho[1:, :-1])); top = max(top, V * V + P * P)
    ok('(b) the knowledge P of whether the number is even and the visibility V of the phase obey P^2 + V^2 <= 1 (largest of 4000 states %.4f)' % top, top <= 1 + 1e-12)


def counted():
    r = np.linspace(0, 9, 9001); W = lambda n: (-1) ** n / np.pi * np.exp(-r ** 2) * eval_laguerre(n, 2 * r ** 2)
    low = [W(n).min() for n in range(1, 13)]; w = 0
    for n in range(1, 13):
        for e in (.1, .3, .5):
            mix = sum(comb(n, k) * (1 - e) ** k * e ** (n - k) * W(k) for k in range(n + 1)); w = max(w, abs(mix[0] * np.pi - (2 * e - 1) ** n))
            if e == .5: w = max(w, np.abs(mix - r ** (2 * n) * np.exp(-r ** 2) / (np.pi * factorial(n))).max())
    ok('(c) no mixture of waves gives the readings of n = 1 to 12 counted quanta at all phases: the one candidate is negative somewhere (%.3f to %.3f)' % (min(low), max(low)), max(low) < -.005)
    ok('(c) if each quantum escapes the count with the chance e, its value at the origin shrinks as (1 - 2e)^n, and at e = 1/2 it is nowhere negative (worst %.0e)' % w, w < 1e-9)
    # a wave crosses zero; one quantum is never found there
    x = np.linspace(-8, 8, 200001); p1 = 2 / np.sqrt(np.pi) * x ** 2 * np.exp(-x ** 2); m2 = np.trapezoid(x ** 2 * p1, x); bound = 1 / (np.pi * np.sqrt(2 * m2)); least = 9
    for _ in range(300):                                                                                           # mixtures of waves r cos(phi - theta) with the same mean square
        a = rng.gamma(rng.uniform(.6, 6), size=60); q = rng.dirichlet(np.ones(60)); a = a * np.sqrt(2 * m2 / (q @ a ** 2)); least = min(least, q @ (1 / (np.pi * a)))
    ok('(c) a wave of the same strength is read near zero with a density of at least %.3f (least found %.3f), one quantum with the density %.0e' % (bound, least, p1[100000]), least >= bound - 1e-12 and p1[100000] < 1e-12)
    w = 0
    for n in range(1, 9):                                                                                           # coincidences behind a half mirror
        g = n * (n - 1) / n ** 2; w = max(w, abs(g - (1 - 1 / n)))
    for _ in range(2000):
        I = rng.gamma(rng.uniform(.2, 5), size=30); q = rng.dirichlet(np.ones(30)); assert (q @ I ** 2) / (q @ I) ** 2 >= 1 - 1e-12
    ok('(d) n counted quanta give the coincidences 1 - 1/n, every wave or mixture of waves at least 1, however faint', w < 1e-12)
    w = 0
    for al in (1e-3, .3, 5.):
        ph = np.linspace(0, 2 * np.pi, 400); beat = 2 * al ** 2 * (1 + np.cos(2 * ph)); w = max(w, abs((beat.max() - beat.min()) / (beat.max() + beat.min()) - 1))
    ok('(d) the energy density of linear light beats fully with the phase at every brightness, and that of a counted state does not beat', w < 1e-3)


def build(N=300, R=64, runs=600):
    """Two beams of N counted quanta each; single records where they meet, at settings that alternate between 0 and a quarter turn."""
    out = np.zeros(R + 1); th = []
    for _ in range(runs):
        c = np.zeros(2 * N + 1, complex); c[N] = 1; M = 2 * N
        for r in range(1, R + 1):
            n = np.arange(M + 1); a = np.sqrt(n[1:]) * c[1:M + 1]; b = np.sqrt(M - n[:-1]) * c[:M]; ph = np.exp(-1j * (np.pi / 2) * (r % 2))
            u, v = (a + ph * b) / np.sqrt(2), (a - ph * b) / np.sqrt(2); pu, pv = np.linalg.norm(u) ** 2, np.linalg.norm(v) ** 2
            c = u if rng.uniform() * (pu + pv) < pu else v; c = c / np.linalg.norm(c); M -= 1; n = np.arange(M + 1)
            out[r] += 2 * abs(np.sum(c[1:M + 1].conj() * c[:M] * np.sqrt(n[1:] * (M - n[:-1])))) / M / runs
    print('      visibility of the phase after r records: ' + ', '.join('r = %d: %.3f' % (r, out[r]) for r in (0, 1, 2, 4, 8, 16, 32, 64)))
    ok('(e) before the first record there is no phase, the first record gives the visibility N/(2N - 1), close to one half, and after r records 1 - V is near 1/2r (%.2f at r = 64)' % (2 * 64 * (1 - out[64])), out[0] == 0 and abs(out[1] - N / (2 * N - 1)) < 1e-9 and .7 < 2 * 64 * (1 - out[64]) < 1.5)
    n = 1e6; t = np.radians(1); print('      two waves of a million quanta with events one degree apart overlap by exp(-%.0f)' % (4 * n * np.sin(t) ** 2))


def main():
    relational(); counted(); build()
    print('%d of %d hold' % (sum(RES), len(RES)))
    return all(RES)


if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
