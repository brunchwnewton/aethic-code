"""R1470: one network, read by bodies, by the legs of a vertex and by one quantum. Checks of active_vertex, Section "One network in three readings".
NumPy only, about ten seconds.
Tags: (a) counted networks are diagrams of a free field on the leaf, (b) one half and the spins, (c) where one quantum lives."""
import itertools
from math import factorial
import numpy as np
from numpy.polynomial.legendre import leggauss

rng = np.random.default_rng(11)
res = []


def report(tag, text, good):
    res.append(bool(good))
    print(('  ok   ' if good else '  FAIL ') + '(%s) ' % tag + text)


# ================================================================ (a) counted networks are diagrams
print('A. counted networks and the free field on the leaf')


def tables(rows, cols):
    """all tables N_ij >= 0 with zero diagonal and the given sums"""
    n = len(rows)

    def rec(i, left):
        if i == n:
            if not any(left): yield []
            return
        def fill(j, rest, row):
            if j == n:
                if rest == 0: yield row
                return
            for v in ([0] if j == i else range(min(rest, left[j]) + 1)):
                yield from fill(j + 1, rest - v, row + [v])
        for row in fill(0, rows[i], []):
            for more in rec(i + 1, [a - b for a, b in zip(left, row)]): yield [row] + more
    yield from rec(0, list(cols))


def permanent(A):
    """Ryser's formula"""
    n = len(A); tot = 0.0
    for m in range(1, 1 << n):
        S = [j for j in range(n) if m >> j & 1]
        tot += (-1)**(n - len(S))*np.prod(A[:, S].sum(1))
    return tot


def sphere(n):
    x = rng.normal(size=(n, 4)); return x/np.linalg.norm(x, axis=1)[:, None]


def green(X):
    d = np.linalg.norm(X[:, None] - X[None], axis=2); np.fill_diagonal(d, 1); G = 1/d; np.fill_diagonal(G, 0); return G


worst = 0
for kp, km in (((3, 2, 2, 1), (2, 2, 2, 2)), ((2, 2, 3), (3, 2, 2)), ((4, 3, 3), (3, 4, 3)), ((2, 2, 2, 2, 2), (2, 2, 2, 2, 2))):
    n = len(kp); eps = .7
    C = 2*green(sphere(n))/eps
    ip = [i for i in range(n) for _ in range(kp[i])]; im = [i for i in range(n) for _ in range(km[i])]
    corr = permanent(C[np.ix_(ip, im)])/np.prod([factorial(a) for a in kp + km])      # < prod phi_+^{k+} phi_-^{k-} > over the factorials, all matchings of ends
    tot = sum(np.prod([C[i, j]**N[i][j]/factorial(N[i][j]) for i in range(n) for j in range(n)]) for N in tables(kp, km))
    worst = max(worst, abs(corr/tot - 1))
report('a1', 'the weighted number of networks with given sums is the correlation function of the operators phi_+^k+ phi_-^k-: %.0e' % worst, worst < 1e-10)


def view(x, b):
    """a change of view: boost of the light cone (x, 1) along b (|b| < 1); returns places and factors"""
    b = np.asarray(b); g = 1/np.sqrt(1 - b@b); w = x@b
    t = g*(1 - w)
    y = x + ((g - 1)*w/(b@b) - g)[:, None]*b
    return y/t[:, None], t


kp, km = (3, 2, 2, 1), (2, 2, 2, 2)
X = sphere(4); Y, om = view(X, np.array([.3, -.4, .2, .35]))
val = lambda X: sum(np.prod([(2*G_[i, j])**N[i][j]/factorial(N[i][j]) for i in range(4) for j in range(4)]) for G_ in [green(X)] for N in tables(kp, km))
w_ = np.array([(a + b)/2 for a, b in zip(kp, km)])
rat = val(Y)/val(X)/np.prod(om**w_)
report('a2', 'under a change of view a body has the weight (k+ + k-)/2, its mass in units of epsilon: %.0e' % abs(rat - 1), abs(rat - 1) < 1e-10)

# a probe with one line: where does it end?
X = sphere(4)[:3]; x = sphere(1)[0]
G = green(X); gx = 1/np.linalg.norm(X - x, axis=1)
base_ = np.array([2, 2, 3])
out = []
for f in (1, 2, 4, 8, 16):
    k = base_*f
    def lnZ(rows, cols):
        # three bodies: tables have one free number; sum in logs
        r, c = rows, cols; terms = []
        for a in range(min(r[0], c[1]) + 1):                     # N01 = a, N02 = r0 - a, N21 = c1 - a, N20 = r2 - N21, N10 = c0 - N20, N12 = r1 - N10
            N = [a, r[0] - a, c[1] - a]; N20 = r[2] - N[2]; N10 = c[0] - N20; N12 = r[1] - N10
            v = [(a, G[0, 1]), (N[1], G[0, 2]), (N[2], G[2, 1]), (N20, G[2, 0]), (N10, G[1, 0]), (N12, G[1, 2])]
            if min(z[0] for z in v) < 0: continue
            terms.append(sum(n_*np.log(2*g_) - np.sum(np.log(np.arange(1, n_ + 1))) for n_, g_ in v))
        m = max(terms); return m + np.log(sum(np.exp(t - m) for t in terms))
    # phi_-(x) with phi_+ at one body more: a line from x takes one + end of the body i
    kp1 = k.copy(); kp1[0] += 1                                  # one more + end somewhere, to pair with the probe
    w = np.array([gx[i]*np.exp(lnZ(kp1 - np.eye(3, dtype=int)[i], k)) for i in range(3)])
    p = w/w.sum()
    # shares on the network with these sums
    q = np.ones(3)
    for _ in range(4000): q = np.sqrt(q*(k/(2*(G@q))))
    sh = q*gx/(q@gx)
    out.append(abs(p - sh).max())
print('       three bodies with 4, 4 and 6 line ends times 1, 2, 4, 8, 16: chance that a line from an empty place ends at each, less its share: ' + ', '.join('%.4f' % v for v in out))
report('a3', 'for many counts the chance that a line from a place ends at a body is the share of the body there, with a rest that halves as the counts double', out[-1] < 2e-2 and 1.8 < out[-2]/out[-1] < 2.2)

# free paths from a place that come to a body: walk on spheres in the flat picture, bodies as small balls of radius eta p_i
P = np.array([[1.2, .3, -.4], [-.8, 1.1, .5], [.2, -1.3, .9]]); p_ = np.array([1., .6, 1.5]); x = np.array([.1, .2, .1])
eta, npath = .01, 1500000
pos = np.tile(x, (npath, 1)); hit = np.zeros(3)
for step in range(4000):
    d = np.stack([np.linalg.norm(pos - c, axis=1) - eta*b for c, b in zip(P, p_)], 1)
    i = d.argmin(1); m = d[np.arange(len(d)), i]
    done = m < 1e-4*eta
    for j in range(3): hit[j] += np.sum(done & (i == j))
    far = np.linalg.norm(pos, axis=1) > 300
    keep = ~(done | far); pos, m = pos[keep], m[keep]
    if not len(pos): break
    v = rng.normal(size=pos.shape); pos = pos + v*(m/np.linalg.norm(v, axis=1))[:, None]
fr = hit/hit.sum(); sh = p_/np.linalg.norm(P - x, axis=1); sh /= sh.sum()
err = np.sqrt(fr*(1 - fr)/hit.sum())
print('       %d of %d free paths come to a body: parts %s, shares %s' % (hit.sum(), npath, ' '.join('%.3f' % v for v in fr), ' '.join('%.3f' % v for v in sh)))
report('a4', 'of the paths from a place that end at a body the part of each body is its share, within %.1f standard errors and the size of the balls' % (abs(fr - sh)/err).max(), abs(fr - sh).max() < .012)

# the few other lines: G/(psi psi) is the propagator of the field on the space that the bodies make
cen, pw = P, p_
psi = lambda z: 1 + pw@(1/np.linalg.norm(cen - z, axis=1))
y0 = np.array([.7, -.6, -.3]); g_ = lambda z: 1/np.linalg.norm(z - y0)/(psi(z)*psi(y0))
z0 = np.array([-.3, .1, -.7]); st = 1e-2
def d1(f, z, a): e = np.eye(3)[a]*st; return (8*(f(z + e) - f(z - e)) - f(z + 2*e) + f(z - 2*e))/(12*st)
lap = sum((-g_(z0 + 2*st*e) + 16*g_(z0 + st*e) - 30*g_(z0) + 16*g_(z0 - st*e) - g_(z0 - 2*st*e))/(12*st**2) for e in np.eye(3))
sc = lap + 2*sum(d1(lambda z: np.log(psi(z)), z0, a)*d1(g_, z0, a) for a in range(3))      # psi^4 Laplacian of h = psi^4 dx^2
report('a5', 'a line between two empty places, read on the space of the bodies, solves the field equation of that space: %.0e' % abs(sc/lap), abs(sc/lap) < 1e-5)


def stretched(s_, antipode, t0=2e-4):
    """propagator on the three-sphere with phase circles stretched by s: regular part at one place, or between opposite places"""
    n = min(int(np.sqrt(36*max(1, s_**2)/t0)/min(1, s_)) + 2, 4000); tot = 0.0; b = 1 - s_**-2
    for N_ in range(1, n):
        m = np.arange(-(N_ - 1), N_, 2.0); d = N_**2 - s_**2/4 - b*m*m
        tot += (-1)**((N_ - 1)*antipode)*N_*np.sum(np.exp(-t0*d)/d)
    vol = 2*np.pi**2*s_; R = 8 - 2*s_**2; c = (4*np.pi)**-1.5
    return 4*np.pi*(tot/vol + (0 if antipode else c*(R/24*2*np.sqrt(t0) - 2/np.sqrt(t0))))


row = [(s_, stretched(s_, 0), stretched(s_, 1)) for s_ in (1.0, 1.2, 1.4, 1.6)]
print('       two equal bodies at opposite places, phase circles stretched by 1, 1.2, 1.4, 1.6: part of the line ends whose line returns to its own body ' + ', '.join('%.3f' % abs(a/(a + g)) for _, a, g in row))
report('a6', 'a line that returns to its own body counts zero on the round leaf (%.0e) and more than zero with a wave' % abs(row[0][1]), abs(row[0][1]) < 1e-5 and all(r[1] > 0 for r in row[1:]))

# ================================================================ (b) one half and the spins
print('B. one half and the spins')
bad = 0
for a in range(0, 11):
    for b in range(0, 11):
        for c in range(0, 11):                                   # twice the spins
            if (a + b + c) % 2: continue
            k = (a + 1, b + 1, c + 1); K = sum(k)
            bad += all(2*v < K for v in k) != (c <= a + b and a <= b + c and b <= a + c)
report('b1', 'three quanta with the weights 2s+1: no leg has half of the weight exactly when the spins obey the triangle rule, for all spins up to 5: %d exceptions' % bad, bad == 0)
bad = 0
def exists(sums):
    n = len(sums)
    def rec(left):
        i = max(range(n), key=lambda j: left[j])
        if left[i] == 0: return True
        j = max((q for q in range(n) if q != i), key=lambda q: left[q])
        if left[j] == 0: return False
        l = list(left); l[i] -= 1; l[j] -= 1; return rec(l)
    return rec(list(sums))
for n in (3, 4, 5):
    for sums in itertools.product(range(0, 7), repeat=n):
        bad += exists(sums) != (sum(sums) % 2 == 0 and 2*max(sums) <= sum(sums))
report('b2', 'lines between legs with 2s ends each, none from a leg to itself, exist exactly when the number of ends is even and no leg has more than half: %d exceptions' % bad, bad == 0)
print('       weights 2, 2, 3 (two electrons, one photon): relations 1/2 between the electrons and 3/2 from each to the photon; 2, 2, 5: %s; 3, 3, 5: %s' % tuple('none' if 2*max(k) >= sum(k) else 'allowed' for k in ((2, 2, 5), (3, 3, 5))))
# the sums hold in the mean at the vertex: legs on a real plane, contact vertex from the integral over references
z = np.array([[1., 0], [-.5, .8660254037844386], [-.6, -.8], [0., 1.]]); kk = np.array([3., 3., 2., 2.])


def gram_vertex(gm, kk, n=400000, seed=3):
    """<R_jl> with R = u_j t_l gamma_jl over the density prod (u t)^(k-1) exp(- sum R): sampled by Gibbs steps, t and u in turn"""
    r = np.random.default_rng(seed); m = len(kk); ch = 4000
    u, t = np.ones((ch, m)), np.ones((ch, m)); acc = np.zeros((m, m)); c = 0
    for it in range(n//ch + 60):
        t = r.gamma(kk, size=(ch, m))/(u@gm)                     # rate of t_l: sum_j u_j gamma_jl
        u = r.gamma(kk, size=(ch, m))/(t@gm.T)
        s = u.sum(1, keepdims=True); u, t = u/s, t*s
        if it >= 60: acc += np.einsum('cj,cl->jl', u, t)*gm; c += ch
    return acc/c


gm = 1 - z@z.T; np.fill_diagonal(gm, 0)
Rm = gram_vertex(gm, kk)
report('b3', 'at a vertex with the weights 3, 3, 2, 2 the mean relations of a leg add up to its weight: %s' % ' '.join('%.3f' % v for v in Rm.sum(1)), abs(Rm.sum(1) - kk).max() < .02 and abs(Rm.sum(0) - kk).max() < .02)

# ================================================================ (c) where one quantum lives
print('C. where one quantum lives')


def numbers(n):
    """relations and views of n neutral bodies: rank of the map from places and weights to the relations"""
    X, q = rng.normal(size=(n, 3)), rng.uniform(.5, 2, n)
    def rel(v):
        Y, w = v[:3*n].reshape(n, 3), v[3*n:]
        return np.array([w[i]*w[j]/np.linalg.norm(Y[i] - Y[j]) for i in range(n) for j in range(i)])
    v0 = np.concatenate([X.ravel(), q]); J = np.array([(rel(v0 + e) - rel(v0 - e))/2e-5 for e in 1e-5*np.eye(4*n)])
    return np.linalg.matrix_rank(J, 1e-6) if n > 1 else 0


row = [(n, numbers(n)) for n in range(1, 8)]
print('       bodies, numbers, of these relations, of these view: ' + '; '.join('%d: %d = %d + %d' % (n, 4*n, r, 4*n - r) for n, r in row))
report('c1', 'of the 4n numbers of n bodies the relations hold 0, 1, 3, 6 and 4n - 10 beyond; one body is all view', [r for _, r in row] == [0, 1, 3, 6, 10, 14, 18])


def metric(v):
    """the space of references: ball in C^2, cosh of the distance = |<T,T'>|"""
    z = v[:2] + 1j*v[2:]; f = 1 - np.vdot(z, z).real
    E = [np.array([1, 0], complex), np.array([0, 1], complex), np.array([1j, 0]), np.array([0, 1j])]
    return np.array([[(np.vdot(a, b)/f + np.vdot(a, z)*np.vdot(z, b)/f**2).real for b in E] for a in E])


v0 = np.array([.2, -.3, .15, .25]); st = 2e-3
def der(F, v):
    out = []
    for e in st*np.eye(4): out.append((8*(F(v + e) - F(v - e)) - F(v + 2*e) + F(v - 2*e))/(12*st))
    return np.array(out)                                         # first index: derivative
def chris(v):
    g = metric(v); d = der(metric, v)
    low = (np.einsum('bdc->dbc', d) + np.einsum('cdb->dbc', d) - d)/2
    return np.einsum('ad,dbc->abc', np.linalg.inv(g), low)
g = metric(v0); Gm = chris(v0); dG = der(chris, v0)
Rie = np.einsum('cabd->abcd', dG) - np.einsum('dabc->abcd', dG) + np.einsum('ace,ebd->abcd', Gm, Gm) - np.einsum('ade,ebc->abcd', Gm, Gm)
Ric = np.einsum('abad->bd', Rie)
e1 = abs(Ric + 6*g).max()
L = np.linalg.inv(np.linalg.cholesky(g))                         # rows: orthonormal frame
W = np.einsum('ae,ebcd->abcd', g, Rie); W = np.einsum('ai,bj,ck,dl,ijkl->abcd', L, L, L, L, W)
d_ = np.eye(4); Rs = -24.
S0 = np.einsum('ac,bd->abcd', d_, d_) - np.einsum('ad,bc->abcd', d_, d_)
Wy = W - Rs/12*S0                                                # Einstein: Weyl = Riemann less the constant part
ep = np.zeros((4,)*4)
for pm in itertools.permutations(range(4)): ep[pm] = np.linalg.det(d_[list(pm)])
dual = np.einsum('abef,efcd->abcd', ep, Wy)/2
h1, h2 = abs(Wy + dual).max()/2, abs(Wy - dual).max()/2
report('c2', 'the space of references has Ric = -6 g (%.0e); of the two hands of its Weyl curvature one is zero (%.0e) and the other is not (%.2f)' % (e1, min(h1, h2), max(h1, h2)), e1 < 1e-5 and min(h1, h2) < 1e-5 and max(h1, h2) > .5)
rr, ww = leggauss(200); rr, ww = (rr + 1)/2, ww/2
born = []
for k in (3, 5, 6):                                              # dT = 2 pi^2 r^3 dr/(1-r^2)^3, |K|^2 = (1-r^2)^k
    born.append((k - 1)*(k - 2)/np.pi**2*np.sum(ww*2*np.pi**2*rr**3*(1 - rr**2)**(k - 3)))
w0 = np.array([.4, .2 - .3j]); Z = rng.normal(size=(400000, 4)); Z /= np.linalg.norm(Z, axis=1)[:, None]; Z = Z[:, :2] + 1j*Z[:, 2:]
b2 = np.mean((1 - np.vdot(w0, w0).real)**2/abs(1 - Z@w0.conj())**4)
report('c3', 'the squared overlaps of one quantum with all its references add up to one for the weights 3, 5, 6 (%.0e), and for the weight 2 over the places of the leaf (%.4f)' % (max(abs(np.array(born) - 1)), b2), max(abs(np.array(born) - 1)) < 1e-10 and abs(b2 - 1) < .01)
print('\n%d of %d checks hold.' % (sum(res), len(res)))
