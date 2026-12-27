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

print('\n%d of %d checks hold.' % (sum(res), len(res)))
