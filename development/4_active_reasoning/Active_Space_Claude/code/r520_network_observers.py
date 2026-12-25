"""R1471: a network for every observer. Checks of active_network, Section 8 (Propositions "What all references agree on", "Every observer counts" and
"An observer for every place"). NumPy only, a few seconds; with --figure FILE it also draws the figure of that section (Matplotlib).
Tags: (a) what all references agree on is a network, (b) lines from light, (c) the law at the place of an observer who moves,
(d) the relation between the changes of the two kinds of lines is Einstein's action, (e) at rest it is the action of the count."""
import itertools
import sys
import numpy as np

rng = np.random.default_rng(42)
res = []
ETA = np.diag([-1., 1, 1, 1])


def report(tag, text, good):
    res.append(bool(good))
    print(('  ok   ' if good else '  FAIL ') + '(%s) ' % tag + text)


# ================================================================ (a) what all references agree on
print('A. invariants and networks')


def tables(rows, cols):
    """tables N_ij >= 0 with zero diagonal and the given sums"""
    n = len(rows)

    def rec(i, left):
        if i == n:
            if not any(left): yield ()
            return

        def fill(j, rest, row):
            if j == n:
                if rest == 0: yield row
                return
            for v in ([0] if j == i else range(min(rest, left[j]) + 1)): yield from fill(j + 1, rest - v, row + (v,))
        for row in fill(0, rows[i], ()):
            for more in rec(i + 1, [a - b for a, b in zip(left, row)]): yield (row,) + more
    yield from rec(0, list(cols))


M = 48; ang = np.exp(2j*np.pi*np.arange(M)/M); a_, b_ = np.meshgrid(ang, ang, indexing='ij'); X3 = np.array([a_, b_, 1/(a_*b_)])


def hom(p, X):
    """sum of all monomials of the degree p"""
    out = 0*X[0]
    for i in range(p + 1):
        for j in range(p - i + 1): out = out + X[0]**i*X[1]**j*X[2]**(p - i - j)
    return out if p >= 0 else 0*X[0]


chi = lambda p, q: hom(p, X3)*hom(q, 1/X3) - hom(p - 1, X3)*hom(q - 1, 1/X3)                  # character of the functions on null lines with p and q ends
haar = abs((X3[0] - X3[1])*(X3[1] - X3[2])*(X3[2] - X3[0]))**2/6
invariants = lambda kp, km: int(round((np.prod([chi(p, q) for p, q in zip(kp, km)], axis=0)*haar).mean().real))
J3 = np.diag([1., 1., -1.])


def null_lines(n):
    Z = rng.normal(size=(n, 2)) + 1j*rng.normal(size=(n, 2)); Z /= np.linalg.norm(Z, axis=1)[:, None]
    return np.c_[Z, np.exp(2j*np.pi*rng.uniform(size=n))]


good, lines = True, []
for kp, km in (((1, 1), (1, 1)), ((1,)*3, (1,)*3), ((2, 1, 2), (1, 2, 2)), ((2, 2, 2), (2, 2, 2)), ((1,)*4, (1,)*4), ((2, 1, 1, 1), (1, 2, 1, 1)), ((2, 2, 1, 1), (2, 2, 1, 1)), ((1,)*5, (1,)*5)):
    n = len(kp); T = list(tables(kp, km)); A = np.zeros((3*len(T) + 5, len(T)), complex)
    for r in range(len(A)):
        Z = null_lines(n); g = Z.conj()@J3@Z.T
        for c, N in enumerate(T): A[r, c] = np.prod([g[i, j]**N[i][j] for i in range(n) for j in range(n) if N[i][j]])
    s = np.linalg.svd(A/np.linalg.norm(A, axis=0), compute_uv=False); rk = int(np.sum(s > 1e-9*s[0])); inv = invariants(kp, km); good &= rk == inv
    lines.append('%d of %d' % (rk, len(T)))
report('a1', 'null lines of C^{2,1} with given ends: the independent networks are as many as the quantities that all references agree on, in eight cases (' + ', '.join(lines) + ' networks)', good)
good = True
for n in range(3, 9):                                                                          # numbers g_ij, less those of n null lines up to U(2,1)
    Z = null_lines(n); f = lambda v: (lambda W: np.concatenate([(g_ := W.conj()@J3@W.T)[np.triu_indices(n)].real, g_[np.triu_indices(n)].imag]))(Z + (v[:3*n] + 1j*v[3*n:]).reshape(n, 3))
    st = 1e-5; D = np.array([(f(st*e) - f(-st*e))/(2*st) for e in np.eye(6*n)]).T
    diag = [k for k, (i, j) in enumerate(zip(*np.triu_indices(n))) if i == j]; q = np.linalg.svd(D[diag], full_matrices=True)[2][len(diag):]    # motions that keep the lines null
    s = np.linalg.svd(D@q.T, compute_uv=False); good &= n*(n - 1) - int(np.sum(s > 1e-7*s[0])) == (n - 3)**2
report('a2', 'the numbers g_ij of n null lines obey (n-3)^2 conditions, for n = 3 to 8: a Hermitian matrix of the rank three', good)
EPS2 = np.array([[0, 1], [-1, 0]], complex); o = rng.normal(size=(4, 2)) + 1j*rng.normal(size=(4, 2)); br = lambda x, y: x@EPS2@y
nq = 24; xg, wg = np.polynomial.legendre.leggauss(nq); al = 4*np.pi*np.arange(nq)/nq; av = np.zeros((2,)*4, complex)
for x, w in zip(xg, wg):                                                                       # average over all rotations of an observer
    cb, sb = np.sqrt((1 + x)/2), np.sqrt((1 - x)/2)
    for p in al:
        for q in al:
            U = np.array([[cb*np.exp(1j*(p + q)/2), sb*np.exp(1j*(p - q)/2)], [-sb*np.exp(-1j*(p - q)/2), cb*np.exp(-1j*(p + q)/2)]]); v = o@U.T
            av += w/2/nq**2*np.einsum('a,b,c,d->abcd', *v)
E1, E2 = np.einsum('ab,cd->abcd', EPS2, EPS2), np.einsum('ac,bd->abcd', EPS2, EPS2); c1, c2 = br(o[0], o[1])*br(o[2], o[3]), br(o[0], o[2])*br(o[1], o[3])
Gm = np.array([[4, 2], [2, 4.]]); cf = np.linalg.solve(Gm, [c1, c2])
report('a3', 'four null directions averaged over all turns of an observer leave only their ways to be joined in pairs: %.0e' % abs(av - cf[0]*E1 - cf[1]*E2).max(), abs(av - cf[0]*E1 - cf[1]*E2).max() < 1e-12)

# ================================================================ (b) lines from light
print('B. the weight of a relation, from light')
worst = 0
for _ in range(50):
    w = rng.normal(size=4); v = rng.normal(size=3); v *= rng.uniform(0, .99)/np.linalg.norm(v); u = np.array([1, *v])/np.sqrt(1 - v@v)
    root = np.sqrt((2*w@ETA@u)**2 - 4*(u@ETA@u)*(w@ETA@w))                                     # |ds^2/dt| at the two events of y's line that a light ray joins to x
    worst = max(worst, abs(2/root*np.sqrt(w@ETA@w + (w@ETA@u)**2) - 1))
report('b1', 'the two light rays from an event to a place of an observer, counted with delta(s^2), make one over the distance in the observer\'s own space, for 50 observers: %.0e' % worst, worst < 1e-10)


def light_sum(ch, s):
    """all light paths between two places of the closed unit leaf, damped by e^{-s length}: amplitude 1/sin, a sign at each focus, e^{i length/2}"""
    n = np.arange(int(40/s)); a, b = ch + 2*np.pi*n, 2*np.pi*(n + 1) - ch
    return np.sum(np.exp((.5j - s)*a) - np.exp((.5j - s)*b)).real/np.sin(ch)




def light_paths(ch):
    """the sum without damping, from four small dampings"""
    v = [light_sum(ch, s) for s in (.02, .01, .005, .0025)]; v = [2*b - a for a, b in zip(v, v[1:])]; v = [(4*b - a)/3 for a, b in zip(v, v[1:])]
    return (8*v[1] - v[0])/7


worst = max(abs(light_paths(ch)*2*np.sin(ch/2) - 1) for ch in np.linspace(.2, 3.0, 15))
report('b2', 'all light paths between two places of the closed leaf add up to the inverse chord: %.0e' % worst, worst < 1e-6)

# ================================================================ (c) the law at the observer's place
print('C. observers who move through dust')
rho = 1/(6*np.pi); aF = lambda t: t**(2/3.)                                                     # flat space filled with dust, at the time 1


def geodesic(x, k, n=50):
    h = 1.0/n; y = np.r_[x, k]
    f = lambda y: np.r_[y[4:], -aF(y[0])**2*2/(3*y[0])*(y[5:]@y[5:]), -4/(3*y[0])*y[4]*y[5:]]
    for _ in range(n):
        q1 = f(y); q2 = f(y + h/2*q1); q3 = f(y + h/2*q2); q4 = f(y + h*q3); y = y + h/6*(q1 + 2*q2 + 2*q3 + q4)
    return y[:4]


def own_space(sp):
    """scalar curvature, at the observer's place, of the leaf that geodesics make at right angles to an observer with the speed sp"""
    gam = 1/np.sqrt(1 - sp**2); e = np.array([[gam*sp, gam, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1.]]); Ex = lambda v: geodesic(np.array([1., 0, 0, 0]), v@e)

    def hij(v, q=2e-3):
        """metric of the space that geodesics at right angles to the observer make"""
        Dm = np.array([(8*(Ex(v + s) - Ex(v - s)) - Ex(v + 2*s) + Ex(v - 2*s))/(12*q) for s in q*np.eye(3)]); return Dm@np.diag([-1, *[aF(Ex(v)[0])**2]*3])@Dm.T
    st = .04/gam; I = np.eye(3)*st; H0 = hij(np.zeros(3))

    def dd(i, j):
        if i == j: return (-hij(2*I[i]) + 16*hij(I[i]) - 30*H0 + 16*hij(-I[i]) - hij(-2*I[i]))/(12*st**2)
        f2 = lambda s: (hij(s*(I[i] + I[j])) - hij(s*(I[i] - I[j])) - hij(s*(I[j] - I[i])) + hij(-s*(I[i] + I[j])))/(4*s*s*st**2)
        return (4*f2(1) - f2(2))/3
    DD = [[dd(i, j) for j in range(3)] for i in range(3)]
    return sum(DD[i][j][i, j] - DD[j][j][i, i] for i in range(3) for j in range(3))


lines, worst = [], 0
for sp in (0., .5, .8, .95):
    R3, want = own_space(sp), 16*np.pi*rho/(1 - sp**2)
    lines.append('%.2f: %.4f and %.4f' % (sp, R3, want)); worst = max(worst, abs(R3/want - 1))
report('c1', 'speed, curvature of the observer\'s own space there, and 16 pi times the energy density there: ' + '; '.join(lines), worst < 2e-4)

# ================================================================ (d) the smallest network with an observer for every place
print('D. two kinds of lines, with an observer for every place')
SIG = np.array([np.eye(2), [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], np.diag([1, -1])], complex)
LC = np.zeros((4,)*4)
for p in itertools.permutations(range(4)): LC[p] = np.linalg.det(np.eye(4)[list(p)])
BAS = [s for s in SIG[1:]] + [1j*s for s in SIG[1:]]


def dif(f, x, h=1e-3):
    return np.array([(8*(f(x + e) - f(x - e)) - f(x + 2*e) + f(x - 2*e))/(12*h) for e in h*np.eye(4)])


theta = lambda tet, x: np.einsum('am,aij->mij', tet(x), SIG)                                    # the two columns are the lines phi_+ and phi_-


def turn(tet, x):
    """how neighboring observers are turned: the connection of SL(2,C) for which phi_+ and phi_- are carried along without torsion"""
    th = theta(tet, x); dth = dif(lambda y: theta(tet, y), x); A = np.zeros((24, 24)); b = np.zeros(24)
    for ip, (m, n) in enumerate(itertools.combinations(range(4), 2)):
        b[4*ip:4*ip + 4] = [-np.trace(s@(dth[m, n] - dth[n, m])).real/2 for s in SIG]
        for mu, oth, sg in ((m, n, 1), (n, m, -1)):
            for B in range(6): A[4*ip:4*ip + 4, 6*mu + B] += [np.trace(s@(BAS[B]@th[oth] + th[oth]@BAS[B].conj().T)).real/2*sg for s in SIG]
    c = np.linalg.solve(A, b)
    return np.array([sum(c[6*mu + B]*BAS[B] for B in range(6)) for mu in range(4)])


def smallest(tet, x):
    """[D phi_+, D phi_-], [D phi_+, D phi_+], [phi_+, F phi_-] and the three-form F phi, as numbers over d^4x"""
    th = theta(tet, x); w = turn(tet, x); dw = dif(lambda y: turn(tet, y), x); dth = dif(lambda y: theta(tet, y), x)
    F = np.array([[dw[m, n] - dw[n, m] + w[m]@w[n] - w[n]@w[m] for n in range(4)] for m in range(4)])
    Dp, Dm = (np.array([[dth[m, n][:, k] - dth[n, m][:, k] + w[m]@th[n][:, k] - w[n]@th[m][:, k] for n in range(4)] for m in range(4)]) for k in (0, 1))
    pair = lambda P, Q: np.einsum('mnrs,mnA,AB,rsB->', LC, P, EPS2, Q)/4
    return pair(Dp, Dm), pair(Dp, Dp), np.einsum('mnrs,mA,AB,nrBC,sC->', LC, th[:, :, 0], EPS2, F, th[:, :, 1])/2, np.einsum('mnrs,nrAB,sBC->mAC', LC, F, th)/2


def einstein(met, x):
    def Gam(y):
        D = dif(met, y); return .5*np.einsum('ab,bcd->acd', np.linalg.inv(met(y)), D.transpose(1, 0, 2) + D.transpose(1, 2, 0) - D)
    G, dG = Gam(x), dif(Gam, x); R = np.einsum('cabd->abcd', dG) - np.einsum('dabc->abcd', dG) + np.einsum('ace,ebd->abcd', G, G) - np.einsum('ade,ebc->abcd', G, G)
    Ric = np.einsum('abad->bd', R); g = met(x); S = np.sum(np.linalg.inv(g)*Ric); return Ric - S/2*g, S


k1, k2 = .15*rng.normal(size=(4, 4, 4)), .15*rng.normal(size=(4, 4, 4, 4))
wild = lambda x: np.eye(4) + np.einsum('amn,n->am', k1, x) + np.einsum('amnk,n,k->am', k2, x, x)  # a spacetime without any symmetry
wmet = lambda x: wild(x).T@ETA@wild(x)
e1 = e2 = e3 = 0
for _ in range(6):
    x = .2*rng.normal(size=4); act, same, curv, V = smallest(wild, x); Gt, S = einstein(wmet, x); vol = np.linalg.det(wild(x)); gi = np.linalg.inv(wmet(x))
    Gma = np.einsum('mn,an->ma', gi@Gt@gi, wild(x)); comp = np.array([[np.trace(SIG[a]@V[m])/2 for a in range(4)] for m in range(4)])/vol
    e1 = max(e1, abs(curv/(S*vol) - .5j)); e2 = max(e2, abs(comp - .5j*Gma).max()/abs(Gma).max()); e3 = max(e3, abs(same))
report('d1', 'in a spacetime without any symmetry the relation of D phi_+ to D phi_- is i/2 times R sqrt(-g), up to a differential: %.0e' % e1, e1 < 1e-6)
report('d2', 'its field equations F phi_+ = F phi_- = 0 are the vanishing of the Einstein tensor, all components: %.0e' % e2, e2 < 1e-6)
report('d3', 'one kind of line alone has no such relation: %.0e' % e3, e3 < 1e-12)


def kerr(x, m=1.0, a=.6):
    """frame of a spinning black hole in Kerr's coordinates: g = eta + f l l"""
    X, Y, Z = x[1:]; r2 = (X*X + Y*Y + Z*Z - a*a)/2; r2 = r2 + np.sqrt(r2*r2 + a*a*Z*Z); r = np.sqrt(r2); f = 2*m*r**3/(r**4 + a*a*Z*Z)
    l = np.array([1, (r*X + a*Y)/(r2 + a*a), (r*Y - a*X)/(r2 + a*a), Z/r]); return np.eye(4) + f/2*np.outer(ETA@l, l)


e4 = 0
for _ in range(4):
    x = np.r_[0, 3 + 2*rng.uniform(size=3)]; V = smallest(kerr, x)[3]; w = turn(kerr, x); dw = dif(lambda y: turn(kerr, y), x); size = abs(np.array([[dw[m, n] - dw[n, m] + w[m]@w[n] - w[n]@w[m] for n in range(4)] for m in range(4)])).max()
    e4 = max(e4, abs(V).max()/size)
report('d4', 'a spinning black hole solves them: F phi is %.0e of the curvature F' % e4, e4 < 1e-6)

# ================================================================ (e) at rest
print('E. at rest')
qm = lambda a, b: np.array([a[0]*b[0] - a[1:]@b[1:], *(a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:]))])
quat = lambda y: np.array([1 - y@y, *(2*y)])/(1 + y@y)
grad3 = lambda f, y, h=1e-3: np.array([(8*(f(y + e) - f(y - e)) - f(y + 2*e) + f(y - 2*e))/(12*h) for e in h*np.eye(3)])


def lane(y, side):
    q = quat(y); qc = q*np.array([1, -1, -1, -1]); return np.array([(qm(qc, D) if side == 0 else qm(D, qc))[1:] for D in grad3(quat, y, 1e-4)]).T


P4 = rng.normal(size=(5, 4)); P4 /= np.linalg.norm(P4, axis=1)[:, None]; wq = rng.uniform(.4, 1.5, 5)
psi = lambda y: 1.2 + wq@(1/np.linalg.norm(P4 - quat(y), axis=1)) + .3*np.sin(3*quat(y)[2])
clock = lambda y: 1.1 + .4*np.cos(2*quat(y)[1]) + .2*quat(y)[3]
for tag, N, text in (('e1', lambda y: 1.0, 'for a leaf at rest and the frame of either lane it is, per unit of time, 4i (|d psi|^2 + 3/4 psi^2), the torsion action of the count'),
                     ('e2', clock, 'with clocks of the rate N it is 4i (d psi . d(N psi) + 3/4 psi N psi), a relation of two free fields')):
    worst = 0
    for side in (0, 1):
        def frame(x):
            E = np.zeros((4, 4)); E[0, 0] = N(x[1:]); E[1:, 1:] = psi(x[1:])**2*lane(x[1:], side); return E
        for _ in range(3):
            y = .4*rng.normal(size=3); L = lane(y, side); g1, g2 = (np.linalg.solve(L.T, grad3(f, y)) for f in (psi, lambda z: N(z)*psi(z)))
            worst = max(worst, abs(smallest(frame, np.r_[0, y])[0]/(4j*(g1@g2 + .75*psi(y)**2*N(y))*np.linalg.det(L)) - 1))
    report(tag, text + ': %.0e' % worst, worst < 1e-6)

print('\n%d of %d checks hold.' % (sum(res), len(res)))


def figure(name):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size': 8, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': .7, 'legend.frameon': False})
    blue, red, gray, green_ = '#0072B2', '#C04F15', '#6B6B6B', '#1B7F5C'
    fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.6), gridspec_kw=dict(width_ratios=(1.05, 1.0, 1.0), wspace=.42))
    a = ax[0]
    for d, v, col in ((1.0, 0.0, blue), (1.0, .5, red)):                                        # a place of an observer: the line x = d + v t; the event is (0, 0)
        up, dn = d/(1 - v), -d/(1 + v); t = np.array([-1.35, 2.35]); a.plot(d + v*t, t, color=col, lw=1.8, zorder=3)
        for tt in (up, dn): a.plot([0, abs(tt)], [0, tt], color='#B58900', lw=1.3, zorder=2); a.plot(abs(tt), tt, 'o', ms=4, color='#B58900', zorder=4)
        ts = v*d/(1 - v*v); a.plot([0, d + v*ts], [0, ts], color=col, lw=1.1, ls=(0, (3, 2)), zorder=2)
    a.plot(0, 0, 'o', ms=5, color='k', zorder=5); a.text(-.16, .20, 'event', ha='center', va='bottom', fontsize=7.5)
    a.text(.93, 1.62, 'place of an\nobserver\nat rest', color=blue, fontsize=7.5, ha='right', va='center'); a.text(1.22, -.62, 'and of one\nwho moves', color=red, fontsize=7.5, ha='left', va='center')
    a.text(.42, -.74, 'light', color='#8A6A00', fontsize=7.5, ha='right'); a.text(.62, -.13, 'r', color=blue, fontsize=8.5, style='italic', va='top', ha='center'); a.text(.82, .17, "r'", color=red, fontsize=8.5, style='italic', ha='center', va='center')
    a.set_xlim(-.55, 2.75); a.set_ylim(-1.4, 2.4); a.set_xticks([]); a.set_yticks([]); a.set_xlabel('space'); a.set_ylabel('time')
    b = ax[1]; sp = np.linspace(0, .97, 200); pts_ = (0., .3, .5, .65, .8, .9, .95)
    b.plot(sp, 1/(1 - sp**2), color=gray, lw=1.4); b.plot(pts_, [own_space(v)/(16*np.pi*rho) for v in pts_], 'o', color=red, ms=4.5, clip_on=False)
    b.set_yscale('log'); b.set_xlim(0, 1); b.set_ylim(.9, 20); b.set_yticks([1, 2, 5, 10, 20], ['1', '2', '5', '10', '20']); b.minorticks_off(); b.set_xticks([0, .5, 1], ['0', '0.5', '1'])
    b.set_xlabel('speed of the observer'); b.set_ylabel('over the value at rest')
    b.text(.37, 9.2, 'line: energy density\nof the dust', color=gray, fontsize=7.5, ha='center', va='center'); b.text(.37, 4.3, 'dots: curvature\nof own space', color=red, fontsize=7.5, ha='center', va='center')
    c = ax[2]; ch = np.linspace(.12, np.pi, 200); q = np.linspace(.3, 3.0, 10)
    c.plot(ch, 1/(2*np.sin(ch/2)), color=blue, lw=1.4); c.plot(q, [light_paths(v) for v in q], 'o', color=green_, ms=4.5)
    c.set_xlim(0, np.pi); c.set_ylim(0, 4); c.set_xticks([0, np.pi/2, np.pi], ['0', 'quarter', 'half turn']); c.set_yticks([0, 1, 2, 3, 4])
    c.set_xlabel('distance of two places'); c.set_ylabel('count')
    c.text(.62, 2.75, 'line: one over\nthe chord', color=blue, fontsize=7.5, ha='left', va='center'); c.text(1.35, 1.45, 'dots: all light paths\nround the leaf', color=green_, fontsize=7.5, ha='left', va='center')
    for a_, l, ttl in zip(ax, 'abc', ('Two light rays', "The observer's space", 'A closed leaf')):
        a_.set_title(ttl, loc='left', fontsize=8.5, pad=8); a_.text(-.02, 1.075, l, transform=a_.transAxes, fontweight='bold', fontsize=9.5, ha='right')
    fig.savefig(name, dpi=400, bbox_inches='tight')
    return fig


if '--figure' in sys.argv:
    figure(sys.argv[sys.argv.index('--figure') + 1])
