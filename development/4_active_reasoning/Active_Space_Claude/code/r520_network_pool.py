"""R1470: what the count of relations sums over, and the networks beside the most likely one. Checks of active_network, Proposition 4(c), Proposition 5(b), (e) and (f),
Proposition 12(c) for light, and Proposition 13. NumPy only, a few seconds.
Tags: (a) the pool: permutations of line ends and their tables, (b) the number of networks and the stationary action, (c) a probe reads the scale of space,
(d) the action as the torsion of a lane, (e) weak waves give every table near that of a round leaf,
(f) any masses and charges at given places, by the two equations of Schroedinger's problem,
(g) the same sum with a phase: the pairing and the cubic of active space, and photons that leave by one port."""
import itertools
from collections import Counter, defaultdict
from math import exp, factorial, lgamma, log
import numpy as np

rng = np.random.default_rng(5)
res = []
I3 = np.eye(3)


def report(tag, text, good):
    res.append(bool(good))
    print(('  ok   ' if good else '  FAIL ') + '(%s) ' % tag + text)


def sphere(n):
    x = rng.normal(size=(n, 4)); return x/np.linalg.norm(x, axis=1)[:, None]


def green(X):
    d = np.linalg.norm(X[:, None] - X[None], axis=2); np.fill_diagonal(d, 1); G = 1/d; np.fill_diagonal(G, 0); return G


# ================================================================ (a) the pool
print('A. ways to join line ends')
bad = 0; ntab = []
for kp, km in (((2, 1, 3), (1, 3, 2)), ((2, 2, 2), (3, 1, 2)), ((1, 2, 1, 2), (2, 1, 2, 1))):
    n, K = len(kp), sum(kp)
    ip = [i for i in range(n) for _ in range(kp[i])]; im = [i for i in range(n) for _ in range(km[i])]
    perms = list(itertools.permutations(range(K))); index = {s: a for a, s in enumerate(perms)}
    table = lambda s: tuple(np.bincount([ip[a]*n + im[b] for a, b in enumerate(s)], minlength=n*n))
    T = [table(s) for s in perms]; cnt = Counter(T)
    bad += sum(v != np.prod([factorial(k) for k in kp + km])//np.prod([factorial(m) for m in N]) for N, v in cnt.items())
    # double cosets: orbits under the exchange of neighboring ends at one body, on either side
    par = list(range(len(perms)))
    def find(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for a, s in enumerate(perms):
        for q in range(K - 1):
            if ip[q] == ip[q + 1]: t = list(s); t[q], t[q + 1] = t[q + 1], t[q]; par[find(a)] = find(index[tuple(t)])
            if im[q] == im[q + 1]: t = tuple(q + 1 if b == q else q if b == q + 1 else b for b in s); par[find(a)] = find(index[t])
    ntab.append((len(cnt), len(set(find(a) for a in range(len(perms))))))
report('a1', 'behind a table N stand prod k!/prod N! of the K! ways to join K line ends', bad == 0)
report('a2', 'the tables are the double cosets of the permutations by the exchanges of ends at one body: ' + ', '.join('%d and %d' % v for v in ntab), all(a == b for a, b in ntab))

# ================================================================ (b) the number of networks and the stationary action
print('B. the number of networks and the least value of the action')


def lnZ(C, kp, km):
    """logarithm of the sum over tables of prod C^N/N! with the given sums and no line from a body to itself, row by row"""
    n = len(kp); st = {tuple(km): 1.0}; scale = 0.0
    for i in range(n):
        new = defaultdict(float)
        def rec(j, rest, cur, w):
            if j == n:
                if rest == 0: new[tuple(cur)] += w
                return
            t = w
            for v in range((0 if j == i else min(rest, cur[j])) + 1):
                c = cur.copy(); c[j] -= v
                rec(j + 1, rest - v, c, t); t *= C[i, j]/(v + 1)
        for left, w in st.items(): rec(0, kp[i], list(left), w)
        top = max(new.values()); scale += log(top); st = {a: b/top for a, b in new.items()}
    return scale + log(st[(0,)*n])


def saddle(C, kp, km):
    """p_+-, by turns, and the least value of sum M/eps - sum k ln p"""
    kp, km = np.array(kp, float), np.array(km, float); a = b = np.ones(len(kp))
    for _ in range(40000):
        a_ = kp/(C@b); b_ = km/(a_@C); done = max(abs(a_/a - 1).max(), abs(b_/b - 1).max()) < 1e-13
        a, b = a_, b_
        if done: break
    return a, b, a@C@b - kp@np.log(a) - km@np.log(b)


eps, rows = .7, []
while len(rows) < 150:
    n = int(rng.integers(3, 5)); kp, km = rng.integers(1, 7, n), rng.integers(1, 7, n); K = kp.sum()
    if K != km.sum() or max(kp + km) >= K: continue
    C = 2*green(sphere(n))/eps; ks = np.concatenate([kp, km])
    gap = saddle(C, kp, km)[2] - lnZ(C, list(kp), list(km))
    waerden = K*log(K) + K - lgamma(K + 1) + sum(lgamma(k + 1) - k*log(k) for k in ks)
    rows.append((gap, waerden, sum(1 + log(k)/2 for k in ks)))
R = np.array(rows)
report('b1', '150 sets of counts: the logarithm of the number of networks is below the least value of the action by %.2f to %.2f, never by more than van der Waerden allows (at most %.3f of it), and so by less than the sum of 1 + ln k/2'
       % (R[:, 0].min(), R[:, 0].max(), (R[:, 0]/R[:, 1]).max()), R[:, 0].min() > 0 and (R[:, 0] < R[:, 1]).all() and (R[:, 1] < R[:, 2]).all())


r2 = np.random.default_rng(1498); w = 0                                            # random numbers of its own
for _ in range(60):
    n = 3; k0 = r2.integers(1, 5, 3); k1 = r2.permutation(k0)
    if max(k0 + k1) >= k0.sum(): continue
    x = r2.normal(size=(n, 4)); C = 2*green(x/np.linalg.norm(x, axis=1)[:, None])/eps; a, b, least = saddle(C, k0, k1); L = a[:, None]*C*b[None]; chance = 0.0
    for N01 in range(k0[0] + 1):                                                    # all tables with these sums
        N02 = k0[0] - N01; N21 = k1[1] - N01; N20 = k0[2] - N21; N10 = k1[0] - N20; N12 = k0[1] - N10
        t = {(0, 1): N01, (0, 2): N02, (2, 1): N21, (2, 0): N20, (1, 0): N10, (1, 2): N12}
        if min(t.values()) >= 0: chance += exp(sum(m*log(L[q]) - L[q] - lgamma(m + 1) for q, m in t.items()))
    w = max(w, abs(least - lnZ(C, list(k0), list(k1)) + log(chance)), abs(sum(L[i, j] for i in range(3) for j in range(3)) - k0.sum()))
report('b1a', 'the least value less the logarithm of the number is minus the logarithm of the chance that independent relations with the means of the most likely network have its sums, and at the least value the integral of the action is the number of relations: %.0e' % w, w < 1e-9)
one = np.ones((3, 3)) - np.eye(3); a, b, least = saddle(one, [3]*3, [3]*3); z = lnZ(one, [3]*3, [3]*3); lab = z + 6*log(6)
report('b1b', 'three places alike with three ends of each kind at each: number of networks %.5f, joined ends told apart %.0f; logarithms %.4f and %.4f, least value %.4f' % (exp(z), exp(lab), z, lab, least), abs(exp(z) - 7/27) < 1e-12 and z < least < lab)


def lnZ3(C, kp, km):
    """the same for three bodies, where a table has one free number, for large counts"""
    t = []
    for a in range(min(kp[0], km[1]) + 1):
        N02 = kp[0] - a; N21 = km[1] - a; N20 = kp[2] - N21; N10 = km[0] - N20; N12 = kp[1] - N10
        v = [(a, C[0, 1]), (N02, C[0, 2]), (N21, C[2, 1]), (N20, C[2, 0]), (N10, C[1, 0]), (N12, C[1, 2])]
        if min(z[0] for z in v) >= 0: t.append(sum(m*log(g) - lgamma(m + 1) for m, g in v))
    if not t: return -np.inf
    m = max(t); return m + log(sum(exp(u - m) for u in t))


X = sphere(3); C = 2*green(X)/eps; bp, bm = np.array([2, 2, 3]), np.array([3, 2, 2]); out = []
for f in (1, 8, 64, 512):
    S = saddle(C, bp*f, bm*f)[2]; out.append((S - lnZ3(C, bp*f, bm*f), abs(S)))
print('       three bodies, 7, 56, 448 and 3584 relations: gap %s; gap over the action %s' % (' '.join('%.2f' % v[0] for v in out), ' '.join('%.4f' % (v[0]/v[1]) for v in out)))
report('b2', 'the gap grows as the logarithm of the counts and the action as the counts', out[-1][0]/out[-1][1] < 2e-3 and abs((out[3][0] - out[2][0])/log(8) - 2.5) < .02)

# ================================================================ (c) a probe reads the scale of space
print('C. a probe with one line end of each kind at an empty place')
x = sphere(1)[0]; c = 2/np.linalg.norm(X - x, axis=1)/eps; out = []
for f in (1, 2, 4, 8, 16, 32, 64):
    kp, km = bp*f, bm*f; z = lnZ3(C, kp, km); E = np.eye(3, dtype=int)
    grow = sum(c[i]*c[j]*exp(lnZ3(C, kp - E[i], km - E[j]) - z) for i in range(3) for j in range(3))
    a, b, _ = saddle(C, kp, km); out.append(grow/((c@a)*(c@b)))
print('       growth of the number of networks over 4 psi_+ psi_-/eps^2, counts doubled each time: ' + ' '.join('%.4f' % v for v in out))
rate = (1 - out[-2])/(1 - out[-1])
report('c1', 'for large counts the probe multiplies the number of networks by 4 psi_+ psi_-/eps^2, the scale of space at its place, with a rest that halves as the counts double (%.2f)' % rate, abs(1 - out[-1]) < 3e-3 and 1.9 < rate < 2.1)

# ================================================================ (d) the action as the torsion of a lane
print('D. torsion of the frame of a lane, stretched with the metric h = (psi_+ psi_-)^2 ds^2')
# unit quaternions; left-invariant frame E_a(q) = q i_a, right-invariant i_a q; both orthonormal, with [E_a, E_b] = +-2 eps_abc E_c
UN = [np.array(v, float) for v in ((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))]
qm = lambda a, b: np.array([a[0]*b[0] - a[1:]@b[1:], *(a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:]))])
pts4, wt = sphere(7), rng.uniform(.4, 1.6, (2, 7))
psi = lambda z, s: wt[s]@(1/np.linalg.norm(pts4 - z/np.linalg.norm(z), axis=1))           # sums of propagators; any positive functions would do
psig = lambda z, s: 1.3 + psi(z, s) + .3*np.sin(2*z[s])*z[3 - s]                              # and one that solves no equation


def torsion(z, lane, Phi, st=1e-5):
    """torsion -[e_b, e_c] of the parallel frame e_a = E_a/Phi of the metric Phi^2 ds^2, by differences of the frame as vectors in R^4, in its own components"""
    frame = (lambda y: np.array([qm(y, u) for u in UN])) if lane == 0 else (lambda y: np.array([qm(u, y) for u in UN]))
    def e(y): y = y/np.linalg.norm(y); return frame(y)/Phi(y)
    move = lambda y, v: (y + v)/np.linalg.norm(y + v)
    e0 = e(z); T = np.zeros((3, 3, 3)); co = frame(z)*Phi(z)                                  # the dual frame, as vectors along the sphere
    for b in range(3):
        for c in range(3):
            br = (e(move(z, st*e0[b]))[c] - e(move(z, -st*e0[b]))[c] - e(move(z, st*e0[c]))[b] + e(move(z, -st*e0[c]))[b])/(2*st)
            T[:, b, c] = -co@br
    return T


def pair(T, S):
    """the torsion scalar, as a product of two torsions"""
    return np.einsum('abc,abc', T, S)/4 + np.einsum('abc,cba', T, S)/2 - np.einsum('aab->b', T)@np.einsum('aab->b', S)


worst = two = 0
for f in (psi, psig):
    for lane in (0, 1):
        for z in sphere(12):
            E = np.array([qm(z, u) for u in UN]); st = 1e-5
            g = np.array([[(f((z + st*u)/np.linalg.norm(z + st*u), s) - f((z - st*u)/np.linalg.norm(z - st*u), s))/(2*st) for u in E] for s in (0, 1)])
            a, b = f(z, 0), f(z, 1); Phi = a*b
            Th = torsion(z, lane, lambda y: f(y, 0)*f(y, 1)); Tp, Tm = (torsion(z, lane, lambda y, s=s: f(y, s)**2) for s in (0, 1))
            lhs = (-pair(Th, Th) - 2*np.sum((g[0]/a - g[1]/b)**2)/Phi**2)*Phi**3/(16*np.pi); rhs = (g[0]@g[1] + .75*a*b)/(2*np.pi)
            worst = max(worst, abs(lhs - rhs)/(abs(g[0]@g[1]) + .75*a*b)); two = max(two, abs(-pair(Tp, Tm)*Phi**3/(16*np.pi) - rhs)/(abs(g[0]@g[1]) + .75*a*b))
report('d1', '(-T - 2 e^2) sqrt h/16 pi = (d psi_+ . d psi_- + 3/4 psi_+ psi_-)/2 pi, for the frame of either lane and any positive psi_+-: %.0e' % worst, worst < 1e-6)
report('d2', 'electric term included, it is the torsion of the frame stretched by psi_+^2 times that of the frame stretched by psi_-^2: %.0e' % two, two < 1e-6)

worst = 0
for D in (.6, 1.7, 2.9):                                                                       # two places at the distance D on the unit sphere
    tc, wc = np.polynomial.legendre.leggauss(160); val = 0
    for c, w in zip(tc, wc):                                                                   # polar coordinates about x_i, over the half nearer to x_i; the halves are alike
        top = np.arctan2(1 - np.cos(D), np.sin(D)*c) if c > 0 else np.pi/2 + np.arctan2(-np.sin(D)*c, 1 - np.cos(D)) if D < np.pi else np.pi
        top = min(top % np.pi if top % np.pi > 0 else np.pi, np.pi)
        ch = (tc + 1)/2*top; wh = wc/2*top
        cosj = np.cos(ch)*np.cos(D) + np.sin(ch)*np.sin(D)*c; sj = np.sqrt(np.maximum(2 - 2*cosj, 1e-300)); si = 2*np.sin(ch/2)
        Gi, Gj = 1/si, 1/sj                                                                    # G' = -cos(chi/2)/4 sin^2(chi/2) along chi; dG_j = G_j^3 d cos(chi_j)
        dGi = -np.cos(ch/2)/(4*np.sin(ch/2)**2); dGj = Gj**3*(-np.sin(ch)*np.cos(D) + np.cos(ch)*np.sin(D)*c)
        val += w*np.sum(wh*2*np.pi*np.sin(ch)**2*(dGi*dGj + .75*Gi*Gj))
    worst = max(worst, abs(2*val/(2*np.pi)*(2*np.sin(D/2))/2 - 1))
report('d3', 'the part of one link in this action, taken over the whole leaf, is its relation 2 G p_i p_j: %.0e' % worst, worst < 1e-3)
report('d4', 'a smooth round leaf of the radius l holds (1/16 pi) 6/l^2 2 pi^2 l^3 = %.6f l, 3 pi/4 = %.6f' % (6*2*np.pi**2/(16*np.pi), 3*np.pi/4), abs(6*2*np.pi**2/(16*np.pi) - 3*np.pi/4) < 1e-12)

# ================================================================ (e) the other networks are waves
print('E. weak waves and the tables near that of a round leaf')
t_, w_ = np.polynomial.legendre.leggauss(60); th = np.pi*(t_ + 1)/2; A, WA = (1 - np.cos(th))/2, w_*np.pi/2*np.sin(th)/2


def grav(x, y, c, k):
    """change of the propagator from y to x by the wave c cos(k.x) of gravity"""
    d = x - y; r = np.linalg.norm(d); w = np.linalg.norm(k)*r*np.sqrt(A*(1 - A))
    return -.5/r**3*(d@c@d)*np.sum(WA*(1 + w)*np.exp(-w)*np.cos(k@y + A*(k@d)))


def light(x, y, e, k):
    """the same by the transverse field e cos(k.x) of light: half the voltage from y to x, weighed with e^-w"""
    d = x - y; r = np.linalg.norm(d); w = np.linalg.norm(k)*r*np.sqrt(A*(1 - A))
    return .5/r*(e@d)*np.sum(WA*np.exp(-w)*np.cos(k@y + A*(k@d)))


x, y, k = np.array([.7, .2, -.4]), np.array([-.3, .5, .6]), np.array([1.1, -.7, 1.6]); e = np.cross(k, [.3, 1., -.2]); e /= np.linalg.norm(e); st = 2e-2
lap = sum((-light(x + 2*st*v, y, e, k) + 16*light(x + st*v, y, e, k) - 30*light(x, y, e, k) + 16*light(x - st*v, y, e, k) - light(x - 2*st*v, y, e, k))/(12*st**2) for v in I3)
rhs = -np.cos(k@x)*(e@(x - y))/np.linalg.norm(x - y)**3
report('e1', 'light on a link: half the voltage along it, weighed with e^-w, solves the equation of the propagator: %.0e' % abs(lap/rhs - 1), abs(lap/rhs - 1) < 1e-6)

lines, good = [], True
for n in (6, 7, 8, 9):
    X = rng.normal(size=(n, 3)); G = green(X); off = G > 0; D2 = np.zeros((n, n)); D2[off] = G[off]**-2
    ev, V = np.linalg.eigh(D2); N = V[:, abs(ev) < 1e-9*abs(ev).max()]; iu = np.triu_indices(N.shape[1]); rg, rl = [], []
    for _ in range(24):
        k = 1.3*rng.normal(size=3); kh = k/np.linalg.norm(k); a = np.cross(kh, rng.normal(size=3)); a /= np.linalg.norm(a); b = np.cross(kh, a)
        for c in (np.outer(a, a) - np.outer(b, b), np.outer(a, b) + np.outer(b, a)):
            dG = np.array([[grav(X[i], X[j], c, k) if i != j else 0 for j in range(n)] for i in range(n)])
            dD = np.zeros((n, n)); dD[off] = -2*G[off]**-3*dG[off]; rg.append((N.T@dD@N)[iu])
        for e in (a, b):
            r = np.array([[light(X[i], X[j], e, k)/G[i, j] if i != j else 0 for j in range(n)] for i in range(n)])
            rl.append([r[0, i] + r[i, j] + r[j, 0] for i in range(1, n) for j in range(i + 1, n)])
    sg, sl = np.linalg.svd(np.array(rg), compute_uv=False), np.linalg.svd(np.array(rl), compute_uv=False)
    rk = (int(np.sum(sg > 1e-9*sg[0])), int(np.sum(sl > 1e-9*sl[0]))); want = ((n - 4)*(n - 5)//2, (n - 1)*(n - 2)//2)
    lines.append('%d bodies %d and %d' % (n, *rk)); good &= rk == want
report('e2', 'numbers of a table that places cannot supply, given by waves of gravity and of light: ' + ', '.join(lines) + '; all (n-4)(n-5)/2 and (n-1)(n-2)/2 of them', good)


def S_pair(z, a, b):
    u = (z - b)/((z - b)@(z - b)) - (z - a)/((z - a)@(z - a)); T = np.outer(u, u)/np.linalg.norm(z - a)/np.linalg.norm(z - b); return T - np.trace(T)/3*I3


lines, good = [], True
for n in (6, 7):
    X = 1.2*rng.normal(size=(n, 3)); p = rng.uniform(.5, 1.5, n); pairs = list(itertools.combinations(range(n), 2))
    c0 = max(rng.normal(size=(400, 3)), key=lambda z: np.linalg.norm(X - z, axis=1).min()*(np.linalg.norm(z) < 1)); near = np.linalg.norm(X - c0, axis=1).min()
    u = rng.normal(size=(400, 3)); pts = c0 + .5*near*u/np.linalg.norm(u, axis=1)[:, None]*rng.uniform(0, 1, 400)[:, None]**(1/3)
    F = np.array([np.concatenate([S_pair(z, X[i], X[j]).ravel() for z in pts]) for i, j in pairs])
    def shares(z):
        q = p/np.linalg.norm(X - z, axis=1); g = (X - z)*(q/np.linalg.norm(X - z, axis=1)**2)[:, None]; P = q.sum(); return (g*P - q[:, None]*g.sum(0))/P**2
    gr = [shares(z) for z in pts]; B = np.array([np.concatenate([np.cross(g[i], g[j]) for g in gr]) for i, j in pairs])
    s, t = (np.linalg.svd(Q/np.linalg.norm(Q, axis=1)[:, None], compute_uv=False) for Q in (F, B)); m = (n - 1)*(n - 2)//2
    lines.append('%d bodies %.0e, and %d of the curls (%.0e, next %.0e)' % (n, s[-1]/s[0], np.sum(t > 1e-10*t[0]), t[m - 1]/t[0], t[m]/t[0])); good &= s[-1] > 1e-6*s[0] and np.sum(t > 1e-10*t[0]) == m
report('e3', 'in a small ball between the bodies the fields S_kl of all links are independent (least over greatest singular value): ' + '; '.join(lines), good)
ok = all(n*n - 3*n + 1 == (3*n - 10) + (n - 4)*(n - 5)//2 + (n - 1)*(n - 2)//2 for n in range(4, 500)); n = 100
report('e4', 'n^2 - 3n + 1 = (3n - 10) + (n-4)(n-5)/2 + (n-1)(n-2)/2; for 100 bodies %d = %d + %d + %d' % (n*n - 3*n + 1, 3*n - 10, (n - 4)*(n - 5)//2, (n - 1)*(n - 2)//2), ok)

# ================================================================ (f) any matter at rest
print('F. any masses and charges at given places')
n = 1500; X = sphere(n); G = green(X); m = 10**rng.uniform(-2, 2, n); q = m*np.tanh(rng.normal(size=n)*1.5)
lo, hi = -5., 5.                                                                          # shift the charges until they add up to zero, each still below its mass
z = np.arctanh(np.clip(q/m, -.999999, .999999))
for _ in range(200):
    mid = (lo + hi)/2; lo, hi = (mid, hi) if np.sum(m*np.tanh(z + mid)) < 0 else (lo, mid)
q = m*np.tanh(z + mid); mp, mm = m + q, m - q; mm *= mp.sum()/mm.sum(); a = b = np.ones(n)
for it in range(4000):                                                                         # the two equations by turns, as for Schroedinger's problem
    a = mp/(2*(G@b)); b_ = mm/(2*(G@a)); done = abs(b_/b - 1).max() < 1e-13; b = b_
    if done: break
err = max(abs(2*a*(G@b)/mp - 1).max(), abs(2*b*(G@a)/mm - 1).max())
c0 = np.exp(rng.normal(size=n)); a2, b2 = c0, 1/c0
for _ in range(4000):
    a2 = mp/(2*(G@b2)); b_ = mm/(2*(G@a2)); done = abs(b_/b2 - 1).max() < 1e-13; b2 = b_
    if done: break
same = abs((a2*b2)/(a*b) - 1).max()
report('f1', '%d bodies at random places, masses over four powers of ten, charges up to %.4f of the mass: one network has them all (%.0e, in %d steps), and another start gives the same (%.0e)' % (n, (abs(q)/m).max(), err, it + 1, same), err < 1e-10 and same < 1e-10)

# ================================================================ (g) the same sum with a phase
print('G. ways to join with complex weights')
ways = lambda g: sum(np.prod([g[i, s[i]] for i in range(len(g))]) for s in itertools.permutations(range(len(g))))
J = np.diag([1., 1., -1.]); worst = [0, 0]
for _ in range(200):
    Z = rng.normal(size=(3, 2)) + 1j*rng.normal(size=(3, 2)); Z = np.c_[Z, np.linalg.norm(Z, axis=1)*np.exp(2j*np.pi*rng.uniform(size=3))]     # three null lines of C^{2,1}
    g = Z.conj()@J@Z.T; Xm = sum(np.outer(z, z.conj())@J for z in Z); ring = 2*(g[0, 1]*g[1, 2]*g[2, 0]).real; size = abs(g[0, 1]*g[1, 2]*g[2, 0])
    worst[0] = max(worst[0], abs(ways(g) - ring)/size, abs(np.linalg.det(Xm) - ring)/size)
    X2 = sum(np.outer(z, z.conj())@J for z in Z[:2]); worst[1] = max(worst[1], abs(ways(g[:2, :2]) - np.trace(X2@X2)/2)/abs(g[0, 1])**2)
report('g1', 'three centrades with one line end of each kind: the ways to join them are the two senses of a ring, and their sum is the cubic det(X1 + X2 + X3): %.0e; for two it is the pairing tr X^2/2: %.0e' % tuple(worst), max(worst) < 1e-9)


def together(U, phi):
    """chance that photons with the inner states phi_j, one into each port, all leave by port 0, from the symmetrized state"""
    n, d = phi.shape; T = np.zeros((d,)*n, complex)
    for s in itertools.permutations(range(n)):
        t = U[0, s[0]]*phi[s[0]]
        for k in s[1:]: t = np.multiply.outer(t, U[0, k]*phi[k])
        T += t
    return (abs(T)**2).sum()/factorial(n)


worst = 0; lines = []
for n in (2, 3, 4):
    U = np.linalg.qr(rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)))[0]; phi = rng.normal(size=(n, 3)) + 1j*rng.normal(size=(n, 3)); phi /= np.linalg.norm(phi, axis=1)[:, None]
    g = phi.conj()@phi.T; a, b = together(U, phi), np.prod(abs(U[0])**2)*ways(g).real; worst = max(worst, abs(a/b - 1)); lines.append('%d photons %.6f' % (n, a))
report('g2', 'photons that all leave by one port: the chance is the strengths of the ways there times the sum over the n! ways to join them, each with the product of the overlaps (%s): %.0e' % (', '.join(lines), worst), worst < 1e-12)
g = g[:3, :3]; an = np.angle(g[0, 1]*g[1, 2]*g[2, 0]); r = abs(g[0, 1]*g[1, 2]*g[2, 0])
report('g3', 'for three the six ways are each photon with itself, the pairs and the ring, 1 + sum |g|^2 + 2 |g12 g23 g31| cos a with a = %.3f' % an, abs(ways(g) - (1 + abs(g[0, 1])**2 + abs(g[1, 2])**2 + abs(g[2, 0])**2 + 2*r*np.cos(an))) < 1e-12)

# ---- h: the action as the logarithm of a number, the same action with the fields, and the table read as a rule for means
import itertools
from math import factorial, pi
rh = np.random.default_rng(1499)
X3 = rh.normal(size=(3, 4)); X3 /= np.linalg.norm(X3, axis=1)[:, None]; G3 = np.array([[0 if i == j else 1 / np.linalg.norm(X3[i] - X3[j]) for j in range(3)] for i in range(3)])
pp, pm, ep = rh.uniform(.4, 1, 3), rh.uniform(.4, 1, 3), .9; M3 = 2 * G3 * pp[:, None] * pm; off3 = [(i, j) for i in range(3) for j in range(3) if i != j]
tot = np.prod([sum((M3[q] / ep) ** n / factorial(n) for n in range(60)) for q in off3])
report('h1', 'with the strengths held and the ends open, the networks of three bodies add up to exp(sum M/eps): %.0e' % abs(tot / np.exp(M3.sum() / ep) - 1), abs(tot / np.exp(M3.sum() / ep) - 1) < 1e-12)
from scipy.optimize import minimize as mini
w = 0
for _ in range(20):                                                       # bodies with charge: strengths p in the count, fields psi in the action of the leaf
    n = int(rh.integers(3, 7)); X_ = rh.normal(size=(n, 4)); X_ /= np.linalg.norm(X_, axis=1)[:, None]; G_ = np.array([[0 if i == j else 1 / np.linalg.norm(X_[i] - X_[j]) for j in range(n)] for i in range(n)])
    N_ = rh.uniform(.2, 1, (n, n)); np.fill_diagonal(N_, 0); up_, um_ = N_.sum(1), N_.sum(0)
    fun = lambda a: (lambda P, Q: (2 * P @ G_ @ Q - up_ @ a[:n] - um_ @ a[n:], np.r_[2 * P * (G_ @ Q) - up_, 2 * Q * (G_ @ P) - um_]))(np.exp(a[:n]), np.exp(a[n:]))
    a = mini(fun, np.zeros(2 * n), jac=True, method='BFGS', options=dict(gtol=1e-12)); P, Q = np.exp(a.x[:n]), np.exp(a.x[n:]); fields = 2 * P @ G_ @ Q - up_ @ np.log(G_ @ Q) - um_ @ np.log(G_ @ P)
    w = max(w, abs(a.fun + fields - (2 * up_.sum() - up_ @ np.log(up_ / 2) - um_ @ np.log(um_ / 2))))
report('h2', 'the count with its strengths and the same action with its fields, at the common leaf, add up to a number that the ends alone fix (20 lists with charge): %.0e' % w, w < 1e-9)
# the table on the sphere: psi = 1 + a.X + X.B.X, p = (-Laplacian + 3/4) psi / 4 pi, with a test function g of the same kind
quad_ = lambda: (lambda B: (B + B.T) / 2 - np.eye(4) * np.trace(B) / 4)(rh.normal(size=(4, 4)))
a1, B1, a2, B2, a0, B0 = .02 * rh.normal(size=4), .008 * quad_(), .02 * rh.normal(size=4), .008 * quad_(), rh.normal(size=4), quad_()
val = lambda X, a, B, c=1.: c + X @ a + np.einsum('...i,ij,...j->...', X, B, X); lap = lambda X, a, B: -3 * (X @ a) - 8 * np.einsum('...i,ij,...j->...', X, B, X)
grad = lambda X, a, B: (lambda v: v - np.einsum('...i,...i->...', v, X)[..., None] * X)(a + 2 * X @ B); dot = lambda u, v: np.einsum('...i,...i->...', u, v)
def undone(X, s):                                                         # what P^-1 makes of g by the claim, s = +1 for the relations that leave, -1 for those that arrive
    f1, f2 = val(X, a1, B1), val(X, a2, B2); g1, g2, g0 = grad(X, a1, B1), grad(X, a2, B2), grad(X, a0, B0); Phi = f1 * f2; gP = f1[..., None] * g2 + f2[..., None] * g1
    p1, p2 = (.75 * f1 - lap(X, a1, B1)) / 4 / pi, (.75 * f2 - lap(X, a2, B2)) / 4 / pi; dens = (2 * p2 * f1 if s > 0 else 2 * p1 * f2) / Phi ** 3          # rho - rho_q, or rho + rho_q
    lh = (Phi * lap(X, a0, B0) + dot(gP, g0)) / Phi ** 3; eg = dot(-(g1 / f1[..., None] - g2 / f2[..., None]), g0) / Phi ** 2
    return val(X, a0, B0) + (-lh - s * eg) / (2 * pi * dens), p1, p2
gl, gw = np.polynomial.legendre.leggauss(40); ch, wc = (gl + 1) * pi / 2, gw * pi / 2; ph = np.arange(40) * 2 * pi / 40; w = 0; least = 9
for _ in range(6):
    x = rh.normal(size=4); x /= np.linalg.norm(x); E3 = np.linalg.svd(x[None])[2][1:]; C, T_, H = np.meshgrid(ch, gl, ph, indexing='ij'); WW = np.sin(C) ** 2 * wc[:, None, None] * gw[None, :, None] * 2 * pi / 40
    n3 = np.stack([np.sqrt(1 - T_ ** 2) * np.cos(H), np.sqrt(1 - T_ ** 2) * np.sin(H), T_], -1); Yy = np.cos(C)[..., None] * x + np.sin(C)[..., None] * (n3 @ E3); Gk = 1 / (2 * np.sin(C / 2))
    for s in (1, -1):
        f_, p1, p2 = undone(Yy, s); p_ = p2 if s > 0 else p1; w = max(w, abs((Gk * p_ * f_ * WW).sum() / (Gk * p_ * WW).sum() - val(x, a0, B0))); least = min(least, p_.min())
report('h3', 'the table read as a rule for means, with charge: 2 pi (rho -+ rho_q)(P^-1 - 1) = -Laplacian of the metric -+ e.grad, tested by integrating over the relations at 6 places (worst %.0e, strengths positive: %s)' % (w, least > 0), w < 1e-9 and least > 0)

# ---- the shares as chances of a path that wanders on the leaf with the electric field as a wind (Section on the network in motion)
n = 4; Y3 = rh.normal(size=(n, 3)); Pp, Pm = rh.uniform(.4, 1, n), rh.uniform(.4, 1, n)      # a leaf at rest seen from one of its points: psi = sum p/|x - x_j|, metric (psi+ psi-)^2 dx^2
dist = lambda x: np.linalg.norm(x - Y3, axis=1); fp, fm = (lambda x: (Pp / dist(x)).sum()), (lambda x: (Pm / dist(x)).sum())
v_, u_ = (lambda j, x: Pm[j] / dist(x)[j] / fm(x)), (lambda j, x: Pp[j] / dist(x)[j] / fp(x)); hh = 1e-3; I_ = np.eye(3)
gr = lambda f, x: np.array([(8 * (f(x + hh * e) - f(x - hh * e)) - f(x + 2 * hh * e) + f(x - 2 * hh * e)) / 12 / hh for e in I_])
la = lambda f, x: sum((16 * (f(x + hh * e) + f(x - hh * e)) - f(x + 2 * hh * e) - f(x - 2 * hh * e) - 30 * f(x)) / 12 / hh ** 2 for e in I_)
w = 0
for _ in range(20):
    x = rh.normal(size=3) * 1.5
    if dist(x).min() < .3: continue
    Ph = lambda y: fp(y) * fm(y); wind = gr(lambda y: np.log(fm(y) / fp(y)), x)                          # E = grad ln(psi- / psi+)
    for j in range(n):
        for f, sgn in ((lambda y: v_(j, y), 1), (lambda y: u_(j, y), -1)): w = max(w, abs((la(f, x) + gr(lambda y: np.log(Ph(y)), x) @ gr(f, x) + sgn * wind @ gr(f, x)) / Ph(x) ** 2))
Mq = np.array([[0 if i == j else 2 * Pp[i] * Pm[j] / np.linalg.norm(Y3[i] - Y3[j]) for j in range(n)] for i in range(n)]); w2 = w3 = 0
for i in range(n):
    d_ = 1e-6; x = Y3[i] + d_ * np.array([.6, .48, .64]); r_ = d_ * fp(x) * fm(x); w2 = max(w2, max(abs(2 * r_ * v_(j, x) / Mq[i, j] - 1) for j in range(n) if j != i))
    a_, b_ = r_ * sum(u_(j, x) for j in range(n) if j != i), r_ * sum(v_(j, x) for j in range(n) if j != i)     # chances of not coming back, against the wind and with it
    w3 = max(w3, abs(a_ + b_ - (Mq[i].sum() + Mq[:, i].sum()) / 2), abs(b_ - a_ - (Mq[i].sum() - Mq[:, i].sum()) / 2))
report('h4', 'a path with the wind E comes out at j with the chance v_j: the shares solve its equation (worst %.0e); from the radius r on the far side of i the chance is M_ij/2r (%.0e), and r times the sum and the difference of the chances of not coming back are the mass and the charge (%.0e)' % (w, w2, w3), w < 1e-6 and w2 < 1e-4 and w3 < 1e-4)

# ---- two blow-ups together (Section on the network in motion): the cylinder between two bodies, and the round sphere as a mean of inverse lengths
w = w2 = w3 = w4 = 0
for _ in range(20):
    n = int(rh.integers(2, 7)); X_ = rh.normal(size=(n, 4)); X_ /= np.linalg.norm(X_, axis=1)[:, None]; Pp, Pm = rh.uniform(.3, 1.5, n), rh.uniform(.3, 1.5, n); a_ = Pp * Pm; M_ = np.array([[0 if i == j else 2 * Pp[i] * Pm[j] / np.linalg.norm(X_[i] - X_[j]) for j in range(n)] for i in range(n)])
    lam = lambda x: a_ / ((x - X_) ** 2).sum(1); b = .5 * np.sqrt(M_[0, 1] * M_[1, 0])
    # the cylinder: with N the unit normal field of the spheres that part the two places, lam1 lam2 ds^2 = b^2 (dt^2 + dOmega^2), t = half the log of the ratio of the lengths
    x = rh.normal(size=4); x /= np.linalg.norm(x); V = np.linalg.svd(x[None])[2][1:]; t = lambda y: .5 * np.log(lam(y / np.linalg.norm(y))[1] / lam(y / np.linalg.norm(y))[0]); h = 1e-5
    grad_t = np.array([(t(x + h * v) - t(x - h * v)) / 2 / h for v in V]); size = np.sqrt(lam(x)[0] * lam(x)[1]); w = max(w, abs(np.linalg.norm(grad_t) / size * b - 1))
    # its scalar curvature is 2/b^2: for exp(2 f) ds^2 in three dimensions it is exp(-2 f) (6 - 4 Lap f - 2 |grad f|^2)
    f_ = lambda y: .5 * np.log(lam(y)[0] * lam(y)[1]); h_ = 1e-3; arc = lambda v, q: np.cos(q) * x + np.sin(q) * v; gf = np.array([(f_(arc(v, h)) - f_(arc(v, -h))) / 2 / h for v in V]); lf = sum((-f_(arc(v, 2 * h_)) + 16 * f_(arc(v, h_)) - 30 * f_(x) + 16 * f_(arc(v, -h_)) - f_(arc(v, -2 * h_))) / 12 / h_ ** 2 for v in V)
    w = max(w, 1e-3 * abs((6 - 4 * lf - 2 * gf @ gf) / size ** 2 * b * b / 2 - 1))
    # the mean of the inverse lengths: 1/lam = 2 (1 - x.x_i)/a_i, a round sphere with the radius from the table
    we = rh.dirichlet(np.ones(n)); A_ = 2 * (we / a_).sum(); Bv = 2 * (we / a_) @ X_; inv = (we / lam(x)).sum(); w2 = max(w2, abs(inv - A_ + Bv @ x)); r2 = 16 * sum(we[i] * we[j] / (M_[i, j] * M_[j, i]) for i in range(n) for j in range(i)); w2 = max(w2, abs((A_ ** 2 - Bv @ Bv) / r2 - 1))
    P_ = np.c_[X_, np.ones(n)] / a_[:, None]; v5 = we @ P_; w2 = max(w2, abs(-4 * (v5[:4] @ v5[:4] - v5[4] ** 2) / r2 - 1))
    # scalar curvature of (1/inv)^2 ds^2, by the formula for a change of scale in three dimensions, with derivatives of inv along great circles
    f = lambda y: A_ - Bv @ y; d1 = np.array([(f(np.cos(h) * x + np.sin(h) * v) - f(np.cos(h) * x - np.sin(h) * v)) / 2 / h for v in V]); h_ = 1e-3; lap_ = sum((f(np.cos(h_) * x + np.sin(h_) * v) - 2 * f(x) + f(np.cos(h_) * x - np.sin(h_) * v)) / h_ ** 2 for v in V); w3 = max(w3, abs((6 * f(x) ** 2 + 4 * f(x) * lap_ - 6 * d1 @ d1) / 6 / r2 - 1))
    # two bodies: the throat m + sqrt(M12 M21) cosh t
    p1, m1, p2, m2 = Pp[0], Pm[0], Pp[1], Pm[1]; ch = rh.uniform(.2, 2.9); G1, G2 = 1 / 2 / np.sin(ch / 2), 1 / 2 / np.cos(ch / 2); M12, M21 = p1 * m2, p2 * m1; tt = np.log(np.tan(ch / 2)) - .5 * np.log(p1 * m1 / p2 / m2); w4 = max(w4, abs((p1 * G1 + p2 * G2) * (m1 * G1 + m2 * G2) * np.sin(ch) / ((M12 + M21) / 2 + np.sqrt(M12 * M21) * np.cosh(tt)) - 1))
sizes = []
for n in (50, 400):
    r_ = []
    for _ in range(6):
        X_ = rh.normal(size=(n, 4)); X_ /= np.linalg.norm(X_, axis=1)[:, None]; leaf = 1 / np.sqrt((2 * np.ones(n)).sum() ** 2 - ((2 * X_).sum(0) ** 2).sum()) * n; Y_ = rh.normal(size=(400, 4)); Y_ /= np.linalg.norm(Y_, axis=1)[:, None]
        r_.append(np.median((1 / np.linalg.norm(Y_[:, None] - X_[None], axis=2)).sum(1)) ** 2 / leaf / n ** 2)
    sizes.append(np.mean(r_))
report('h5', 'the geometric mean of two blow-ups is a cylinder of the radius sqrt(M_ij M_ji)/2 (worst %.0e); a mean of the inverse lengths is round with 1/l^2 = 16 sum w_i w_j/(M_ij M_ji), the square of sum w_i P_i (worst %.0e, curvature %.0e); two bodies have the throat m + sqrt(M12 M21) cosh t (%.0e)' % (w, w2, w3, w4), w < 1e-7 and w2 < 1e-9 and w3 < 1e-4 and w4 < 1e-10)
report('h6', 'n alike bodies with equal weights: their space is larger than this sphere by %.2f and %.2f times n^2 for n = 50 and 400' % tuple(sizes), all(1 < x < 2 for x in sizes))

# which weights: the reference that balances shares below one half has the direction of sum w_i P_i for w_i = share/(-<T,P_i>), and the sizes of the blow-ups drop out
eta5 = np.diag([1., 1, 1, 1, -1]); ip = lambda a, b: a @ eta5 @ b; w = w2 = 0
def balance(P, m):
    T = np.r_[np.zeros(4), 1.]
    for _ in range(400):
        q = -(P @ eta5 @ T); g = (m / q) @ P; g = g + ip(g, T) * T                                   # the part of sum m P/(-<T,P>) across T is minus the slope of the cost
        T = T + .7 * g; T = T / np.sqrt(-ip(T, T))
    return T, m / -(P @ eta5 @ T)
for _ in range(20):
    n = int(rh.integers(4, 9)); X_ = rh.normal(size=(n, 4)); X_ /= np.linalg.norm(X_, axis=1)[:, None]; m = rh.dirichlet(5 * np.ones(n))
    if m.max() > .4: continue
    P_ = np.c_[X_, np.ones(n)] * rh.uniform(.3, 3, n)[:, None]; T, we = balance(P_, m); w = max(w, abs(we @ P_ - T).max()); c_ = rh.uniform(.2, 5, n); T2, w5 = balance(P_ * c_[:, None], m); w2 = max(w2, abs(T2 - T).max(), abs(w5 * c_ - we).max())
report('h7', 'a balance fixes the ratios of the weights and not the radius: T = sum w_i P_i with w_i = share/(-<T,P_i>) (worst %.0e), and blowing up the patches by any factors leaves T where it is (%.0e)' % (w, w2), w < 1e-9 and w2 < 1e-9)

# a second radius: the mean over the unit sphere of the length psi_+ psi_- of a probe (Proposition "Counted relations", (e))
from scipy.integrate import dblquad, quad as quad1
Iex = lambda al: (np.pi - al) / (np.pi * np.cos(al / 2))
def Inum(al):
    f = lambda ph, th: np.sin(th) ** 2 * np.sin(ph) / (np.pi * np.sqrt(2 - 2 * np.cos(th)) * np.sqrt(max(2 - 2 * (np.cos(al) * np.cos(th) + np.sin(al) * np.sin(th) * np.cos(ph)), 1e-300)))
    return dblquad(f, 0, np.pi, 0, np.pi, epsabs=1e-9, epsrel=1e-9)[0]
w8 = max(abs(Inum(al) - Iex(al)) for al in (.3, 1.2, 2.5)); mean2 = quad1(lambda a_: 2 / np.pi * np.sin(a_) ** 2 * Iex(a_), 0, np.pi)[0]
report('h8', 'the mean over the unit sphere of 1/(|x - X_i| |x - X_j|) is (pi - alpha)/(pi cos(alpha/2)) (quadrature, worst %.0e), and over the place of the second body (8/3pi)^2 (%.0e)' % (w8, abs(mean2 - (8 / 3 / np.pi) ** 2)), w8 < 1e-6 and abs(mean2 - (8 / 3 / np.pi) ** 2) < 1e-9)
rows = []
for n in (400, 3000):
    X_ = rh.normal(size=(n, 4)); X_ /= np.linalg.norm(X_, axis=1)[:, None]; C_ = np.clip(X_ @ X_.T, -1, 1); A_ = np.arccos(C_); np.fill_diagonal(A_, 0.)
    I_ = (np.pi - A_) / (np.pi * np.cos(A_ / 2)); np.fill_diagonal(I_, 1.); probe = I_.sum(); harm = .5 / np.sqrt(1 - np.linalg.norm(X_.mean(0)) ** 2)
    G_ = 1 / np.sqrt(np.maximum(2 - 2 * C_, 1e-300)); np.fill_diagonal(G_, 0.); Ms = 2 * G_.sum(); rows.append((probe / harm / n ** 2, (probe - n) / Ms, probe <= n + 2 / np.pi * Ms))
aa = np.linspace(1e-6, np.pi - 1e-6, 20001)
report('h9', 'n bodies alike at random places: this radius is %.4f and %.4f n^2 times that of the inverse lengths for n = 400 and 3000 (128/9pi^2 = %.4f), and n + %.4f and %.4f times the sum of the relations (4/3pi = %.4f); it never exceeds n + 2/pi times that sum' % (
    rows[0][0], rows[1][0], 128 / 9 / np.pi ** 2, rows[0][1], rows[1][1], 4 / 3 / np.pi), abs(rows[1][0] / (128 / 9 / np.pi ** 2) - 1) < .01 and abs(rows[1][1] / (4 / 3 / np.pi) - 1) < .01 and rows[0][2] and rows[1][2] and ((np.pi - aa) / np.pi * np.tan(aa / 2)).max() <= 2 / np.pi + 1e-12)

print('\n%d of %d checks hold.' % (sum(res), len(res)))
