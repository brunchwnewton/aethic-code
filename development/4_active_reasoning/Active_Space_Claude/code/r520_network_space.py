"""R1468: the space of networks. Checks of active_network, Section 5 (Propositions "Which tables are networks" and
"Groups, necks and partings"). NumPy only; about ten seconds.

A network of n bodies at rest on a closed leaf: places x_i, numbers p_i+, p_i- > 0, relations M_ij = 2 G(x_i, x_j) p_i+ p_j-,
G the inverse of the chord. Sums: m_i + q_i = sum_j M_ij, m_i - q_i = sum_j M_ji. The relations do not change under a
change of view, so parts C and D use the flat picture, G = 1/|x - y| for places in R^3.
Tags: (a) which tables are networks, (b) links as boosts, (c) cuts and necks, (d) partings at given masses and charges."""
import itertools
import numpy as np

rng = np.random.default_rng(11)
res = []


def report(tag, text, good):
    res.append(bool(good))
    print(('  ok   ' if good else '  FAIL ') + '(%s) ' % tag + text)


def kern(X):
    d = np.linalg.norm(X[:, None] - X[None], axis=2)
    np.fill_diagonal(d, 1.0)
    G = 1/d
    np.fill_diagonal(G, 0.0)
    return G


def sphere(n):
    v = rng.normal(size=(n, 4))
    return v/np.linalg.norm(v, axis=1)[:, None]


def mq(M):
    return (M.sum(1) + M.sum(0))/2, (M.sum(1) - M.sum(0))/2


def solve(G, m, q, w=None, tol=1e-13):
    """The network with the sums m, q at the places behind G: the minimum of sum M_ij - (m+q).ln p+ - (m-q).ln p-."""
    n = len(m)
    r, c = m + q, m - q
    w = np.zeros(2*n) if w is None else w.copy()
    nn = np.concatenate([np.ones(n), -np.ones(n)])/np.sqrt(2*n)

    def parts(w):
        M = 2*G*np.exp(np.add.outer(w[:n], w[n:]))
        return M, M.sum() - r@w[:n] - c@w[n:], np.concatenate([M.sum(1) - r, M.sum(0) - c])
    M, F, g = parts(w)
    for it in range(4000):
        if abs(g).max() < tol*m.max():
            break
        H = np.block([[np.diag(M.sum(1)), M], [M.T, np.diag(M.sum(0))]]) + M.sum()*np.outer(nn, nn)
        s = np.linalg.solve(H, -g)
        s -= nn*(nn@s)
        s *= min(1.0, 3/abs(s).max())
        t = 1.0
        while True:
            M2, F2, g2 = parts(w + t*s)
            if F2 <= F + 1e-4*t*(g@s) or abs(g2).max() < abs(g).max() or t < 1e-10:
                break
            t /= 2
        w, M, F, g = w + t*s, M2, F2, g2
    return M, w, abs(g).max()/m.max()


def cut(M, A):
    B = [i for i in range(len(M)) if i not in A]
    plus, minus = M[np.ix_(A, B)].sum(), M[np.ix_(B, A)].sum()
    return (plus + minus)/2, (plus - minus)/2


# ================================================================ (a) which tables are networks
print('A. which tables are networks')
n = 7
X = sphere(n)
G = kern(X)
pp, pm = rng.uniform(.3, 2, n), rng.uniform(.3, 2, n)
M = 2*G*np.outer(pp, pm)
tri = max(abs(np.log(M[i, j]*M[j, k]*M[k, i]/(M[j, i]*M[k, j]*M[i, k]))) for i, j, k in itertools.combinations(range(n), 3))
report('a1', 'seven charged bodies: the products around all 35 triangles agree in both senses to %.0e' % tri, tri < 1e-12)
off = ~np.eye(n, dtype=bool)
C = np.zeros((n, n))
C[off] = np.sqrt((M*M.T)[off])
N = np.zeros((n, n))
N[off] = 1/C[off]**2


def inertia(N):
    ev = np.linalg.eigvalsh(N)
    tol = 1e-9*abs(ev).max()
    return int((ev > tol).sum()), int((ev < -tol).sum())


sig = inertia(N)
report('a2', 'the matrix 1/c_ij^2 has %d positive and %d negative eigenvalues, the other %d vanish' % (sig[0], sig[1], n - sum(sig)), sig == (1, 4))
ev, V = np.linalg.eigh(-2*N)
order = np.argsort(-abs(ev))[:5]
neg = [k for k in order if ev[k] < 0]
pos = [k for k in order if ev[k] > 0]
P = np.column_stack([V[:, k]*np.sqrt(ev[k]) for k in pos] + [V[:, neg[0]]*np.sqrt(-ev[neg[0]])])
P *= np.sign(P[0, 4])
x = P[:, :4]/P[:, 4:5]
a = 1/P[:, 4]
t = np.ones(n)
t[1:] = M[1:, 0]/M[0, 1:]
M2 = 2*kern(x)*np.outer(np.sqrt(a*t), np.sqrt(a/t))
report('a3', 'places and factors rebuilt from the table alone: all lie on one half of the cone, |x| - 1 up to %.0e, relations back to %.0e'
       % (abs(np.linalg.norm(x, axis=1) - 1).max(), abs(M2/np.where(off, M, 1) - 1)[off].max()), (P[:, 4] > 0).all() and abs(M2 - M).max() < 1e-9*M.max())
S = np.exp(rng.normal(size=(n, n)))
S = np.where(off, 1/(S*S.T), 0.0)
report('a4', 'a table with random sizes and rapidities from a potential: signature %s, so it is no network' % (inertia(S),), inertia(S) != (1, 4))
agree = both = 0
for trial in range(4000):
    s = np.exp(1.3*rng.normal(size=(4, 4)))
    s = np.triu(s, 1)
    s = s + s.T
    a_, b_, c_ = s[0, 1]*s[2, 3], s[0, 2]*s[1, 3], s[0, 3]*s[1, 2]
    pt = a_ <= b_ + c_ and b_ <= a_ + c_ and c_ <= a_ + b_
    ok4 = inertia(s**2)[0] == 1
    agree += pt == ok4
    both += pt
report('a5', 'four bodies: one positive eigenvalue exactly when Ptolemy holds for the products of opposite 1/c: %d of 4000 random tables agree (%d are networks)' % (agree, both), agree == 4000)

# ================================================================ (b) links as boosts
print('B. links as boosts')
D = np.zeros((n, n))
D[off] = 0.5*np.log((M/np.where(off, M.T, 1))[off])
m, q = mq(M)
report('b1', 'm_i = sum c cosh D and q_i = sum c sinh D to %.0e' % max(abs((C*np.cosh(D)).sum(1) - m).max(), abs((C*np.sinh(D)).sum(1) - q).max()),
       max(abs((C*np.cosh(D)).sum(1) - m).max(), abs((C*np.sinh(D)).sum(1) - q).max()) < 1e-12)
phi = []
for i in range(n):
    y = X[i] + 1e-7*rng.normal(size=4)
    y /= np.linalg.norm(y)
    g = 1/np.linalg.norm(X - y, axis=1)
    phi.append(np.log((g@pp)/(g@pm)))
phi = np.array(phi)
err = abs(D - 0.5*np.subtract.outer(phi, phi))[off].max()
report('b2', 'the rapidity of a link is half the difference of the electric potential ln(psi+/psi-) read next to its two bodies: %.0e' % err, err < 1e-5)
report('b3', 'sqrt(m^2 - q^2) is at least the sum of the sizes of the links of a body (least excess %.3f)' % (np.sqrt(m*m - q*q) - C.sum(1)).min(), (np.sqrt(m*m - q*q) >= C.sum(1) - 1e-12).all())
p0, sdir = rng.uniform(.3, 2, n), rng.normal(size=n)
for dl in (1e-2, 1e-3):
    Mw = 2*G*np.outer(p0*np.exp(dl*sdir/2), p0*np.exp(-dl*sdir/2))
    mw, qw = mq(Mw)
    Cw = 2*G*np.outer(p0, p0)
    kir = 0.5*(Cw.sum(1)*dl*sdir - Cw@(dl*sdir))
    e1 = abs(qw - kir).max()/abs(qw).max()
    e2 = (mw.sum() - Cw.sum())/(0.5*qw@(dl*sdir)) - 1
    print('       potential differences of the order %.0e: Kirchhoff q = (1/2) L phi to %.1e, mass above the neutral network over (1/2) sum q phi: 1 + %.1e' % (dl, e1, e2))
    last = (e1, e2)
report('b4', 'weak fields: both errors fall as the square of the potential', last[0] < 1e-6 and abs(last[1]) < 1e-6)

# ================================================================ (c) cuts and necks
print('C. cuts and necks')
subsets = [list(s) for k in range(1, n) for s in itertools.combinations(range(n), k)]
mu = {tuple(s): cut(M, s) for s in subsets}
mu[()] = mu[tuple(range(n))] = (0.0, 0.0)
worst = dict(sym=0.0, bind=0.0, charge=np.inf, heavy=np.inf)
for s in subsets:
    comp = [i for i in range(n) if i not in s]
    worst['sym'] = max(worst['sym'], abs(mu[tuple(s)][0] - mu[tuple(comp)][0]), abs(mu[tuple(s)][1] + mu[tuple(comp)][1]))
    worst['bind'] = max(worst['bind'], abs(mu[tuple(s)][0] - (m[s].sum() - M[np.ix_(s, s)].sum())), abs(mu[tuple(s)][1] - q[s].sum()))
    worst['charge'] = min(worst['charge'], mu[tuple(s)][0] - abs(mu[tuple(s)][1]))
    if len(s) > 1:
        worst['heavy'] = min(worst['heavy'], mu[tuple(s)][0] - (2*m[s].max() - m[s].sum()))
report('c1', 'all %d groups of seven bodies: the cut is the same from both sides and is the mass of the group less its inner relations (%.0e, %.0e)'
       % (len(subsets), worst['sym'], worst['bind']), max(worst['sym'], worst['bind']) < 1e-12)
report('c2', 'no group is overcharged, and the cut of a group of two or more exceeds what its heaviest member lacks: least margins %.3f and %.3f' % (worst['charge'], worst['heavy']),
       worst['charge'] > 0 and worst['heavy'] > 0)
sub = 0.0
sets = [frozenset(s) for s in subsets]
for A_ in sets[::3]:
    for B_ in sets[::5]:
        sub = min(sub, mu[tuple(sorted(A_))][0] + mu[tuple(sorted(B_))][0] - mu[tuple(sorted(A_ & B_))][0] - mu[tuple(sorted(A_ | B_))][0])
report('c3', 'mu(A) + mu(B) >= mu(A and B) + mu(A or B) on %d pairs of groups (least margin %.0e)' % (len(sets[::3])*len(sets[::5]), sub), sub > -1e-12)

yA = rng.uniform(-1, 1, (3, 3))
yA /= max(1.0, np.linalg.norm(yA, axis=1).max())
YB = rng.normal(size=(3, 3))
YB *= (rng.uniform(1.5, 3, 3)/np.linalg.norm(YB, axis=1))[:, None]
piA = np.array([[.9, .5], [.6, .4], [.8, .5]])
sgB = np.array([[.7, 1.1], [.5, .9], [.6, .8]])
xs, wts = np.polynomial.legendre.leggauss(40)
az = (np.arange(80) + .5)*2*np.pi/80
dirs = np.array([[np.sqrt(1 - u*u)*np.cos(f), np.sqrt(1 - u*u)*np.sin(f), u] for u in xs for f in az])
wq = np.repeat(wts, 80)*2*np.pi/80
ratios = []
for eps in (1e-2, 1e-3, 1e-4):
    Xf = np.vstack([eps*yA, YB])
    pP = np.concatenate([np.sqrt(eps)*piA[:, 0], sgB[:, 0]])
    pM = np.concatenate([np.sqrt(eps)*piA[:, 1], sgB[:, 1]])
    Mf = 2*kern(Xf)*np.outer(pP, pM)
    muA, QA = cut(Mf, [0, 1, 2])

    def area(lr):
        pts = np.exp(lr)*dirs
        g = 1/np.linalg.norm(pts[:, None] - Xf[None], axis=2)
        return np.exp(2*lr)*(wq*((g@pP)*(g@pM))**2).sum()
    lr = np.linspace(np.log(4*eps), np.log(.3), 400)
    k = int(np.argmin([area(v) for v in lr]))
    fine = np.linspace(lr[max(k - 1, 0)], lr[min(k + 1, 399)], 200)
    amin = min(area(v) for v in fine)
    ratios.append(amin/(4*np.pi*(muA + np.sqrt(muA**2 - QA**2))**2))
    print('       eps = %.0e: cut mass %.4f, charge %.4f; least area of a sphere about the group, at the radius %.3g, over 4 pi (mu + sqrt(mu^2 - Q^2))^2: %.5f'
          % (eps, muA, QA, np.exp(lr[k]), ratios[-1]))
report('c4', 'the neck about a group is that of Reissner and Nordstrom with the mass and the charge of the cut: the ratio tends to one', abs(ratios[-1] - 1) < 3e-3 and abs(ratios[-1] - 1) < abs(ratios[0] - 1))

# ================================================================ (d) partings at given masses and charges
print('D. a group draws away, masses and charges held')


def parting(tag, mA, qA, mB, qB, text):
    kA, kB = len(mA), len(mB)
    y = rng.uniform(-1, 1, (kA, 3))
    y /= max(1.0, np.linalg.norm(y, axis=1).max())
    Y = rng.normal(size=(kB, 3))
    Y *= (rng.uniform(1.5, 3, kB)/np.linalg.norm(Y, axis=1))[:, None]
    m_, q_ = np.concatenate([mA, mB]), np.concatenate([qA, qB])
    star = max(abs(qA.sum()), 2*mA.max() - mA.sum(), 2*mB.max() - mB.sum(), 0.0)
    A = list(range(kA))
    w, rows = None, []
    for eps in 10.0**-np.arange(1, 9):
        Mx, w, resid = solve(kern(np.vstack([eps*y, Y])), m_, q_, w)
        muA, QA = cut(Mx, A)
        blk = Mx[:kA, kA:]
        fac = max(abs(blk[a1, b1]*blk[a2, b2]/(blk[a1, b2]*blk[a2, b1]) - 1) for a1, a2 in itertools.combinations(range(kA), 2) for b1, b2 in itertools.combinations(range(kB), 2)) if kA > 1 and kB > 1 else 0.0
        rows.append((eps, muA, QA, fac, resid))
    (e1, u1, _, _, _), (e2, u2, QA, fac, resid) = rows[-3], rows[-1]
    rate = np.log((u1 - star)/(u2 - star))/np.log(e1/e2) if min(u1, u2) - star > 1e-11 else float('nan')
    print('       %s: masses %s | %s, charge of the group %+.2f' % (text, mA, mB, qA.sum()))
    print('         eps      cut mass      cut - limit   cross relations off a product')
    for eps, muA, QA_, fac_, _ in rows[1::2]:
        print('         %.0e    %.8f    %.2e      %.1e' % (eps, muA, muA - star, fac_))
    report(tag, 'the cut tends to %.2f = max(|Q|, what a body lacks on either side), from above, as eps^%.2f; sums held to %.0e' % (star, rate, resid),
           abs(u2 - star) < 2e-3*max(1.0, star) + 3e-4 and u2 >= star - 1e-10 and resid < 1e-10 and abs(QA - qA.sum()) < 1e-10 and fac < 1e-5)
    return rate


z3 = np.zeros(3)
r1 = parting('d1', np.array([1, 1.2, .9]), z3, np.array([2, 1.5, 1.7]), z3, 'each side can close by itself')
r2 = parting('d2', np.array([3., 1.]), np.zeros(2), np.array([2, 2, 2.5]), z3, 'the group has a body too heavy for it')
r3 = parting('d3', np.array([1, 1, 1.3]), z3, np.array([4, 1.5]), np.zeros(2), 'the rest has a body too heavy for it')
r4 = parting('d4', np.array([1, 1.2, .9]), np.array([.3, .2, .1]), np.array([2, 1.5, 1.7]), np.array([-.2, -.3, -.1]), 'a charged group')
r5 = parting('d5', np.array([3., 1.]), np.array([.4, -.1]), np.array([2, 2, 2.5]), np.array([-.1, -.1, -.1]), 'charge, and a body too heavy for the group')
r6 = parting('d6', np.array([1, 1, 1.3]), np.array([.5, .4, .3]), np.array([4, 1.5]), np.array([-1, -.2]), 'charge, and a body too heavy for the rest')
report('d7', 'where both sides close by themselves the neck vanishes as the square root of eps (%.3f)' % r1, abs(r1 - .5) < .02)

print('\n%d of %d checks hold.' % (sum(res), len(res)))
