"""Which alternatives a field averages: checks for Paper II, Proposition prop:ownfield.
Run: python r520_ownfield.py      (needs numpy and scipy)"""
import itertools
import numpy as np
from scipy.special import erf

rng = np.random.default_rng(14472)
RES = []


def ok(text, cond):
    RES.append(bool(cond)); print('  %s %s' % ('ok  ' if cond else 'FAIL', text))


def qm(a, b):
    return np.array([a[0] * b[0] - a[1:] @ b[1:], *(a[0] * b[1:] + b[0] * a[1:] + np.cross(a[1:], b[1:]))])


def icosians():
    """The 120 unit quaternions of the binary icosahedral group: places on the leaf that a group of shifts carries into each other."""
    f = (1 + 5 ** .5) / 2; out = [s * e for e in np.eye(4) for s in (1, -1)] + [np.array(s) / 2 for s in itertools.product((1, -1), repeat=4)]
    even = [p for p in itertools.permutations(range(4)) if np.linalg.det(np.eye(4)[list(p)]) > 0]
    for s in itertools.product((1, -1), repeat=3):
        v = np.array([s[0] * f, s[1], s[2] / f, 0]) / 2
        out += [v[list(p)] for p in even]
    return np.unique(np.round(np.array(out), 12), axis=0)


def main():
    # (a) additivity fixes the field in which a route is weighed; the law of Schrodinger and Newton is not additive
    n = 60; x = np.linspace(-1, 1, n); U = -1 / np.sqrt((x[:, None] - x[None]) ** 2 + .01); own, mean = 0, 9
    H = -(np.eye(n, k=1) + np.eye(n, k=-1) - 2 * np.eye(n)) * 8
    def run(psi, law, t=.3, N=300):
        for _ in range(N):
            V = {'mean': U @ np.abs(psi) ** 2, 'own': np.diag(U)}[law]                                    # the mean of all alternatives, or in each alternative the field about its own place
            d = t / N; half = np.exp(-.5j * d * V); psi = half * (E @ (np.exp(-1j * d * ev) * (E.T @ (half * psi))))
        return psi
    ev, E = np.linalg.eigh(H)
    for _ in range(4):
        a, b = [np.exp(-((x - c) / .2) ** 2) * np.exp(1j * rng.uniform(0, 6)) for c in (-.5, .45)]; nn = np.sqrt((abs(a + b) ** 2).sum()); a, b = a / nn, b / nn
        d = lambda law: np.linalg.norm(run(a + b, law) - run(a, law) - run(b, law))
        own, mean = max(own, d('own')), min(mean, d('mean'))
    ok('(a) with the field of each alternative about its own place the responses of two groups of alternatives add (%.0e); with the mean of all alternatives they do not (at least %.2f)' % (own, mean), own < 1e-10 and mean > .05)

    # (b) the energy in the own field is the same at every place of the leaf
    P = icosians(); chi = np.arccos(np.clip(P @ P.T, -1, 1)); w = 0
    for law in ('events', 'rays and events'):
        c = np.clip(chi, .3, np.pi - .3); K = -np.cos(2 * c) / np.sin(c)
        if law != 'events':                                                                                 # a law with the phase circles of one lane in it, which the shifts of that lane's group still carry along
            Z = P[:, 0] + 1j * P[:, 1], P[:, 2] + 1j * P[:, 3]; K = K + .4 * np.abs(Z[0][:, None].conj() * Z[0][None] + Z[1][:, None].conj() * Z[1][None]) ** 2
        f = np.exp(-3 * chi ** 2); e = np.einsum('qa,ab,qb->q', f, K, f); w = max(w, np.ptp(e) / abs(e.mean()))
    ok('(b) the energy of a body in its own field is the same at all %d places, for a law of distances and for one with phase circles in it (spread %.0e)' % (len(P), w), len(P) == 120 and w < 1e-12)

    # (c) a second body: the mean to first order, and one purity for both
    w1 = w2 = w3 = 0
    for _ in range(40):
        a, b = [rng.normal(size=9) + 1j * rng.normal(size=9) for _ in range(2)]; a /= np.linalg.norm(a); b /= np.linalg.norm(b); th = rng.normal(size=(9, 9)); wa, wb = abs(a) ** 2, abs(b) ** 2
        def red(e):
            M = a[:, None] * b[None] * np.exp(-1j * e * th); return M @ M.conj().T, M.T @ M.conj()
        r1, r2 = red(.7); w1 = max(w1, abs(np.trace(r1 @ r1) - np.trace(r2 @ r2)))
        c = th - (wa @ th)[None] - (th @ wb)[:, None] + wa @ th @ wb; v = wa @ c ** 2 @ wb
        for e, tol in ((1e-2, None), (5e-3, None)):
            r1, r2 = red(e); w2 = max(w2, abs((1 - np.trace(r2 @ r2).real) / e ** 2 - 2 * v) / e)
            mb = b * np.exp(-1j * e * (wa @ th)); w3 = max(w3, np.abs(r2 - np.outer(mb, mb.conj())).max() / e ** 2)
    ok('(c) both bodies have one purity (%.0e); it is 1 - 2<theta_c^2> up to third order (constant %.1f); the second body moves in the mean potential up to second order (constant %.1f)' % (w1, w2, w3), w1 < 1e-12 and w2 < 60 and w3 < 60)

    # (d) N bodies in one state
    w = 0; S = rng.normal(size=(5, 5)); S = S + S.T; h1 = rng.normal(size=(5, 5)); h1 = h1 + h1.T
    for N in (1, 2, 3, 4):
        f = rng.normal(size=5) + 1j * rng.normal(size=5)
        def energy(f):
            f = f / np.linalg.norm(f); T = f
            for _ in range(N - 1): T = np.multiply.outer(T, f)
            e = 0
            for i in range(N): e += np.real(np.vdot(T, np.moveaxis(np.tensordot(h1, T, (1, i)), 0, i)))
            for i, j in itertools.combinations(range(N), 2):
                sh = [1] * N; sh[i] = sh[j] = 5; e += (np.abs(T) ** 2 * S.reshape(sh)).sum()
            return e
        g = f / np.linalg.norm(f); want = N * (np.real(g.conj() @ h1 @ g) + (N - 1) / 2 * abs(g) ** 2 @ S @ abs(g) ** 2); w = max(w, abs(energy(f) - want))
    ok('(d) N bodies in one state have the energy N<h> + N(N-1)/2 <U>, so each moves in N - 1 times the mean field, and one alone in none (worst %.0e)' % w, w < 1e-10)

    # (e) between two nodes: the amplitude-weighted mean of 1/r for a free electron
    s = 1.0; w = 0; tail = []
    for r in (4., 8., 16., 32.):
        z = r / np.sqrt(2j * s); closed = erf(z) / r; eps = .05; v = 1j * s + eps * s
        u = np.linspace(1e-9, 150, 3000001); I = lambda q: np.exp(-(u - q) ** 2 / (2 * v)) - np.exp(-(u + q) ** 2 / (2 * v))       # radial form of the Gaussian mean, at a variance with a small real part
        num = np.trapezoid(I(r), u) / (np.sqrt(2 * np.pi * v) * r); w = max(w, abs(num - erf(r / np.sqrt(2 * v)) / r) * r); tail.append(abs(closed * r - 1) * r / np.sqrt(2 * s / np.pi))
    ok('(e) the mean of 1/r over all free routes between two nodes is erf(r/sqrt(2 i s))/r (worst %.0e): the field of a point on the straight route, but for a term sqrt(2s/pi)/r that oscillates (ratios %s)' % (w, ', '.join('%.2f' % t for t in tail)),
       w < 1e-6 and abs(tail[-1] - 1) < .02)

    G, hb = 6.67430e-11, 1.054571817e-34; M, R, d, t = 1e-14, 450e-6, 250e-6, 2.5
    D = G * M * M * t / hb * (1 / (R + d) + 1 / (R - d) - 2 / R); psi = np.exp(1j * np.array([[0, D / 2], [D / 2, 0]])) / 2; rho = psi @ psi.conj().T
    print('      two masses of 1e-14 kg at 450 micrometers, alternatives 250 micrometers apart, 2.5 s: phase %.2f rad, purity %.4f, against 1 - phase^2/8 = %.4f' % (D, np.trace(rho @ rho).real, 1 - D * D / 8))
    print('%d of %d hold' % (sum(RES), len(RES)))
    return all(RES)


if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
