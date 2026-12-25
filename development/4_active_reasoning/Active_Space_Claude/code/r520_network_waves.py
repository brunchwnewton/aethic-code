"""R1470: waves in the network. Checks of active_network, Section 7 (relations of a body to itself, what is carried and what is read, twins,
short and long waves, a fast body, lanes). NumPy only, about one minute; with --figure FILE it also draws the figure of that section (Matplotlib).

Leaves are given by g = e^{2q}(d rho^2 + dz^2) + rho^2 d phi^2 with one body at the origin and one at infinity (r, theta, phi; t = ln r, y = cos theta),
and by a field E, a one-form. For a body k the functions u_k, v_k solve (D^2 - R/8) u = 0 with D = grad - E/2 for u and grad + E/2 for v.
S_kl and J_kl are the fields of the relation of k to l, for k = l the field of the relation of a body to itself.
Tags: (a) the field of a relation, (b) the pull and the motion, (c) carried and read, (d) twins and stretched phase circles,
(e) short waves, (f) long waves and six places, (g) a fast body, (h) one lane or two."""
import itertools
import sys
import numpy as np
from numpy.polynomial.chebyshev import chebpts2
from numpy.polynomial.legendre import leggauss, legval, legder

rng = np.random.default_rng(7)
res = []
I3 = np.eye(3)


def report(tag, text, good):
    res.append(bool(good))
    print(('  ok   ' if good else '  FAIL ') + '(%s) ' % tag + text)


tf = lambda T: T - np.trace(T)/3*I3
sy = lambda a, b: (np.outer(a, b) + np.outer(b, a))/2


def cheb(nr):
    xc = chebpts2(nr)[::-1]
    c = np.ones(nr); c[0] = c[-1] = 2; c *= (-1.)**np.arange(nr)
    X = np.tile(xc, (nr, 1)).T
    D = np.outer(c, 1/c)/(X - X.T + np.eye(nr)); D -= np.diag(D.sum(1))
    return xc, D


class Leaf:
    """q = sum f(t) g(y) with g a polynomial (coefficients, lowest first, with the factor 1-y^2); E_t = sum f g, E_theta = - sin(theta) sum f g.
    f may be a function of t or its values on the Chebyshev nodes in x = (r-1)/(r+1)"""
    def __init__(self, q=(), Et=(), Eh=(), nr=80, nl=18, ny=40, ng=240):
        self.nr, self.nl = nr, nl
        xc, D = self.xc, self.D = cheb(nr)
        self.Dt = Dt = ((1 - xc**2)/2)[:, None]*D
        self.lap = Dt@Dt + Dt
        self.y, self.wy = leggauss(ny)
        y = self.y
        I = np.eye(nl)
        self.PL = np.array([legval(y, I[l]) for l in range(nl)])
        self.PLy = np.array([legval(y, legder(I[l])) if l else 0*y for l in range(nl)])
        self.PLyy = np.array([legval(y, legder(I[l], 2)) if l > 1 else 0*y for l in range(nl)])
        self.s2, self.s = 1 - y**2, np.sqrt(1 - y**2)
        with np.errstate(divide='ignore'):
            self.tn = np.log((1 + xc)/(1 - xc))
        # evaluation points: Gauss points in x, for integrals; the inner Chebyshev nodes, for equations
        self.xg, self.wg = leggauss(ng)
        wb = np.ones(nr); wb[0] = wb[-1] = .5; wb *= (-1.)**np.arange(nr)
        Pm = wb/(self.xg[:, None] - xc[None, :]); Pm = Pm/Pm.sum(1)[:, None]
        self.dt = 2*self.wg/(1 - self.xg**2)
        self.gauss = dict(P=Pm, r=((1 + self.xg)/(1 - self.xg))[:, None])
        self.nodes = dict(P=np.eye(nr)[1:-1], r=((1 + xc)/np.where(xc < 1, 1 - xc, 1))[1:-1][:, None])
        self.qt, self.Ett, self.Eht = [self.terms(T) for T in (q, Et, Eh)]
        for G in (self.gauss, self.nodes):
            G['q'] = self.on(self.qt, G['P']); G['Et'] = self.on(self.Ett, G['P']); G['Eh'] = self.on(self.Eht, G['P'])
        self.full = {k: self.on(T, np.eye(nr)) for k, T in (('q', self.qt), ('Et', self.Ett), ('Eh', self.Eht))}
        self.L = self.full['q']['L']

    def terms(self, T):
        out = []
        for f, g in T:
            if callable(f):
                v = np.zeros(self.nr); ok = np.isfinite(self.tn); v[ok] = f(self.tn[ok]); f = v
            out.append((np.asarray(f, float), np.polynomial.Polynomial(g)))
        return out

    def on(self, T, P):
        y = self.y
        z = np.zeros((P.shape[0], len(y)))
        o = {k: z.copy() for k in ('0', 't', 'tt', 'y', 'yy', 'ty', 'L')}
        for f, p in T:
            F, Ft, Ftt = P@f, P@(self.Dt@f), P@(self.Dt@(self.Dt@f))
            g0, g1, g2 = p(y), p.deriv()(y), p.deriv(2)(y)
            for k, A, B in (('0', F, g0), ('t', Ft, g0), ('tt', Ftt, g0), ('y', F, g1), ('yy', F, g2), ('ty', Ft, g1)):
                o[k] = o[k] + np.outer(A, B)
            o['L'] = o['L'] + np.outer(Ftt, g0) + np.outer(F, self.s2*g2 - y*g1)      # q_tt + q_theta theta = r^2 Delta_2 q
        return o

    def pot(self, sign):
        """r^2 e^{2q} (E^2/4 - R/8 -+ div E/2) and the two first-order coefficients"""
        Et, Eh, y, s2 = self.full['Et'], self.full['Eh'], self.y, self.s2
        div = Et['t'] + Et['0'] + s2*Eh['y'] - 2*y*Eh['0']
        return self.L/4 + (Et['0']**2 + s2*Eh['0']**2)/4 - sign*div/2, -sign*Et['0'], -sign*s2*Eh['0']

    def solve(self, kind, sign=1, extra=0.0):
        """u = base + g with base 1, 1/r or z; g -> 0 at infinity and regular at the origin; extra is added to the potential"""
        nr, nl, xc, D = self.nr, self.nl, self.xc, self.D
        F, ct, cy = self.pot(sign); F = F + extra
        two = (2*np.arange(nl) + 1)/2
        pr = lambda C, Q: np.einsum('rk,lk,mk,k,l->rlm', C, self.PL, Q, self.wy, two)
        V, Vt, Vy = pr(F, self.PL), pr(ct, self.PL), pr(cy, self.PLy)
        with np.errstate(divide='ignore', invalid='ignore'):
            ir = (1 - xc)/(1 + xc); rr = (1 + xc)/(1 - xc)
        if kind == '1': S = -F
        elif kind == '1/r':
            S = np.empty_like(F); S[:-1] = -(F - ct)[:-1]*ir[:-1, None]; S[-1] = -2*(D[-1]@(F - ct))
        else:
            C = F*self.y + ct*self.y + cy
            S = np.empty_like(F); S[1:] = -C[1:]*rr[1:, None]; S[0] = 2*(D[0]@C)
        Sl = np.einsum('rk,lk,k,l->lr', S, self.PL, self.wy, two)
        A = np.zeros((nr*nl, nr*nl)); b = Sl.reshape(-1).copy()
        for l in range(nl):
            for m in range(nl):
                blk = np.diag(V[:, l, m] + Vy[:, l, m]) + Vt[:, l, m][:, None]*self.Dt
                if l == m: blk = blk + self.lap - l*(l + 1)*np.eye(nr)
                A[l*nr:(l + 1)*nr, m*nr:(m + 1)*nr] = blk
        rowb = D[-1]@b[:nr]                                    # l = 0 at the origin: the equation differentiated there
        A[0] = 0; A[0, 0] = 1; b[0] = 0
        A[nr - 1] = 0; A[nr - 1, :nr] = 2*D[-1]; A[nr - 1, nr - 1] += D[-1]@V[:, 0, 0]; b[nr - 1] = rowb
        return dict(g=np.linalg.solve(A, b).reshape(nl, nr), kind=kind, sign=sign)

    def val(self, u, G):
        g, P, Dt, r, Y = u['g'], G['P'], self.Dt, G['r'], self.y[None, :]
        gt = g@Dt.T; gtt = gt@Dt.T
        o = dict(u=(g@P.T).T@self.PL, t=(gt@P.T).T@self.PL, tt=(gtt@P.T).T@self.PL, y=(g@P.T).T@self.PLy, yy=(g@P.T).T@self.PLyy, ty=(gt@P.T).T@self.PLy)
        one = np.ones_like(r*Y)
        if u['kind'] == '1': o['u'] = o['u'] + 1
        elif u['kind'] == '1/r': o['u'] = o['u'] + one/r; o['t'] = o['t'] - one/r; o['tt'] = o['tt'] + one/r
        else:
            for k, f in (('u', r*Y), ('t', r*Y), ('tt', r*Y), ('y', r*one), ('ty', r*one)): o[k] = o[k] + f
        return o

    def ends(self, u):
        """constant at the origin and coefficient of 1/r at infinity of g"""
        return u['g'][0, -1], -2*(self.D[0]@u['g'][0])

    # tensors in the orthonormal frame (t, theta, phi) without the factor e^{-2q}/r^2: components tt, theta theta, t theta, phi phi
    def hess(self, v, G):
        q, y, s = G['q'], self.y[None, :], self.s[None, :]
        wt, wh, vt, vh = 1 + q['t'], -s*q['y'], v['t'], -s*v['y']
        return (v['tt'] - wt*vt + wh*vh, self.s2*v['yy'] - y*v['y'] - wh*vh + wt*vt, -s*v['ty'] - wt*vh - wh*vt, vt - y*v['y'])

    def S(self, u, v, G):
        q, y, s = G['q'], self.y[None, :], self.s[None, :]
        yq = y*q['y']
        ric = (-q['L'] + q['t'] + yq, -q['L'] - q['t'] - yq, q['t']*y/s - s*q['y'], 0)
        Hu, Hv = self.hess(u, G), self.hess(v, G)
        d = lambda f: (f['t'], -s*f['y'])
        du, dv, E = d(u), d(v), (G['Et']['0'], -s*G['Eh']['0'])
        j = [v['u']*du[i] - u['u']*dv[i] for i in (0, 1)]
        o2 = lambda a, b: (a[0]*b[0], a[1]*b[1], (a[0]*b[1] + a[1]*b[0])/2, 0)
        A, B, C = o2(du, dv), o2(E, j), o2(E, E)
        w = u['u']*v['u']
        T = [w*ric[i] - u['u']*Hv[i] - v['u']*Hu[i] + 6*A[i] + 4*B[i] - 2*w*C[i] for i in range(4)]
        tr = (T[0] + T[1] + T[3])/3
        return [T[0] - tr, T[1] - tr, T[2], T[3] - tr]

    def J(self, u, v, G):
        s, w = self.s[None, :], u['u']*v['u']
        return [v['u']*u['t'] - u['u']*v['t'] - w*G['Et']['0'], -s*(v['u']*u['y'] - u['u']*v['y'] - w*G['Eh']['0'])]

    dot = staticmethod(lambda A, B: A[0]*B[0] + A[1]*B[1] + 2*A[2]*B[2] + A[3]*B[3])

    def int(self, F):
        """int F dt dy d phi over the Gauss grid"""
        return 2*np.pi*np.sum(self.dt[:, None]*self.wy[None, :]*F)

    def relations(self):
        """tables M_kl of the bodies 1 (origin) and 2 (infinity), both with p = 1, and the functions"""
        U = [self.solve('1/r', 1), self.solve('1', 1)]
        W = [self.solve('1/r', -1), self.solve('1', -1)]
        (a1, c1), (a2, c2) = self.ends(U[0]), self.ends(U[1])
        (b1, d1), (b2, d2) = self.ends(W[0]), self.ends(W[1])
        return np.array([[a1 + b1, 2*(1 + c1)], [2*(1 + a2), c2 + d2]]), np.array([[a1 + b1, 2*(1 + b2)], [2*(1 + d1), c2 + d2]]), U, W


# ================================================================ (a) the field of a relation
print('A. the field of a relation, also of a body to itself')
bump = lambda t0, w, k=0.0, ph=0.0: (lambda t: np.exp(-(t - t0)**2/w)*np.cos(k*t + ph))
q0 = [(lambda t: .55*bump(.3, .5)(t), [1, .5, -1, -.5]), (lambda t: .3*bump(-.6, .4)(t), [1, 0, -1])]
Et0 = [(lambda t: .7*bump(.1, .6)(t), [.4, 1.]), (lambda t: .5*bump(.5, .5)(t), [1.])]
Eh0 = [(lambda t: .8*bump(-.2, .6)(t), [1., .3])]
base = Leaf(q0, Et0, Eh0)
M, Mb, U, W = base.relations()
report('a1', 'strong waves of gravity and light: M_12 = %.6f and M_21 = %.6f, each the same from both ends: %.0e; self relations %.4f and %.4f'
       % (M[0, 1], M[1, 0], abs(M - Mb).max(), M[0, 0], M[1, 1]), abs(M - Mb).max() < 1e-7 and min(M[0, 0], M[1, 1]) > 0)
dq = [(lambda t: bump(.1, .3)(t), [1, -.4, -1, .4])]
dEt, dEh = [(lambda t: bump(-.1, .4)(t), [1, -.7])], [(lambda t: bump(.4, .4)(t), [.5, 1.])]
e_ = 1e-2
sc = lambda T, c: [((lambda t, f=f: c*f(t)), g) for f, g in T]
worst = 0
G = base.gauss
uv = [base.val(x, G) for x in U], [base.val(x, G) for x in W]
for what in ('q', 'E'):
    A = [Leaf(q0 + (sc(dq, s*e_) if what == 'q' else []), Et0 + (sc(dEt, s*e_) if what == 'E' else []), Eh0 + (sc(dEh, s*e_) if what == 'E' else [])).relations()[0] for s in (1, -1, 2, -2)]
    num = (8*(A[0] - A[1]) - (A[2] - A[3]))/(12*e_)
    for k in range(2):
        for l in range(2):
            u, v = uv[0][k], uv[1][l]
            if what == 'q':                                    # delta h = 2 dq (1 - phi phi), so S.dh = -2 dq S_phi phi
                f = base.on(base.terms(dq), G['P'])['0']
                th = base.int(-2*f*base.S(u, v, G)[3]*G['r'])/(16*np.pi)
            else:
                j = base.J(u, v, G)
                a, b = base.on(base.terms(dEt), G['P'])['0'], base.on(base.terms(dEh), G['P'])['0']
                th = -base.int((j[0]*a - base.s*j[1]*b)*G['r'])/(4*np.pi)
            worst = max(worst, abs(th - num[k, l])/abs(num).max())
    print('       change of the four relations with %s: %s' % ('the shape of the leaf' if what == 'q' else 'the electric field', ' '.join('%+.6f' % x for x in num.ravel())))
report('a2', 'each relation changes as dM = int S.dh/16 pi - int J.dE/4 pi, the self relations too: %.0e' % worst, worst < 1e-6)

# ================================================================ (b) the pull and the motion
print('B. what pulls, and motion on a leaf with waves')
worst = 0
for _ in range(50):                                            # an identity at a point, for any 2-jets with sum u = sum v = 1
    n = rng.integers(1, 6)
    Ric = rng.normal(size=(3, 3)); Ric = Ric + Ric.T
    E, N = rng.normal(size=3), rng.normal(size=n)
    def jets():
        a, d, H = rng.normal(size=n), rng.normal(size=(n, 3)), rng.normal(size=(n, 3, 3))
        H = H + H.transpose(0, 2, 1)
        a[-1] = 1 - a[:-1].sum(); d[-1] = -d[:-1].sum(0); H[-1] = -H[:-1].sum(0)
        return a, d, H
    (u, du, Hu), (v, dv, Hv) = jets(), jets()
    tot, cur = np.zeros((3, 3)), np.zeros(3)
    for k in range(n):
        for l in range(n):
            c = (N[k] + N[l])/2
            tot += c*tf(u[k]*v[l]*(Ric + 2*np.outer(E, E)) - u[k]*Hv[l] - v[l]*Hu[k] + 6*sy(du[k], dv[l]))
            cur += c*(v[l]*du[k] - u[k]*dv[l] - u[k]*v[l]*E)
    L_, dPh, HL = N@(u + v)/2, N@(du - dv)/2, np.tensordot(N, Hu + Hv, 1)/2
    worst = max(worst, abs(tot - tf(L_*Ric - HL + 2*L_*np.outer(E, E))).max(), abs(cur - (dPh - L_*E)).max())
report('b1', 'dK/dt = [N Ric - DDN + 2 N E E]_0 and dA/dt = dPhi - N E are sums over all relations, self relations included, each with (N_k+N_l)/2: %.0e' % worst, worst < 1e-12)

# motion: K = - sum_{k<=l} pi_kl S_kl on a leaf with waves, neutral; the constraint is solved for the conformal factor
lw = Leaf(q0)
Uw = [lw.solve('1/r'), lw.solve('1')]
p = np.array([.9, 1.2])


def scaled(o, c):
    return {k: c*v for k, v in o.items()}


def motion(pi, N):
    out = {}
    Fl = {}
    for name, G in (('nodes', lw.nodes), ('gauss', lw.gauss)):
        u = [scaled(lw.val(Uw[k], G), p[k]) for k in (0, 1)]
        Fl[name] = u, [lw.S(u[0], u[1], G), lw.S(u[0], u[0], G), lw.S(u[1], u[1], G)]
    comb = lambda T: [-sum(pi[a]*T[a][i] for a in range(3)) for i in range(4)]
    G = lw.nodes
    Kn = comb(Fl['nodes'][1])
    k2 = lw.dot(Kn, Kn)*np.exp(-2*G['q']['0'])/G['r']**2/8      # r^2 e^{2q} |K|^2/8
    pad = lambda F: np.vstack([0*F[:1], F, 0*F[:1]])
    inv = 1/G['r']
    # Newton for Psi = p1/r + p2 + g: r^2 Lap Psi + L/4 Psi + k2 Psi^-7 = 0
    g = p[0]*Uw[0]['g'] + p[1]*Uw[1]['g']
    val = lambda g: p[0]*inv + p[1] + (g@G['P'].T).T@lw.PL
    for it in range(30):
        Ps = val(g)
        ex = pad(-7*k2*Ps**-8)
        rhs = pad(-7*k2*Ps**-7 - k2*Ps**-7)                     # linearized: Lap P + (L/4 - 7 k2 P0^-8) P = - 8 k2 P0^-7
        gn = linear(lw, ex, rhs, p)
        d = abs(gn - g).max(); g = gn
        if d < 1e-13: break
    a, c = p[1] + g[0, -1], p[0] - 2*(lw.D[0]@g[0])
    m = np.array([2*p[0]*a, 2*p[1]*c])
    # lapse: X = N Psi solves the linearized equation, X = N1 p1/r + ..., N2 p2 + ...
    Ps = val(g)
    X = linear(lw, pad(-7*k2*Ps**-8), 0*pad(k2), N*p)
    G = lw.gauss
    Pg = p[0]/G['r'] + p[1] + (g@G['P'].T).T@lw.PL
    Xg = N[0]*p[0]/G['r'] + N[1]*p[1] + (X@G['P'].T).T@lw.PL
    ug, Sg = Fl['gauss']
    Kg = comb(Sg)
    w = np.exp(-2*G['q']['0'])/G['r']
    rate = [-lw.int(w*Xg*Pg**-7*lw.dot(Kg, S_))/(8*np.pi) for S_ in Sg]      # dM_kl/dt = -(1/8 pi) int N K.S_kl
    kin = [lw.int(w*ug[k]['u']*Pg**-7*lw.dot(Kg, Kg))/(16*np.pi) for k in (0, 1)]
    return m, rate, kin


def linear(L, extra, rhs, q_):
    """r^2 Lap Y + (L/4 + extra) Y = rhs with Y = q1/r + q2 + g"""
    nr, nl, xc, D = L.nr, L.nl, L.xc, L.D
    two = (2*np.arange(nl) + 1)/2
    F = L.L/4 + extra
    V = np.einsum('rk,lk,mk,k,l->rlm', F, L.PL, L.PL, L.wy, two)
    S = rhs.copy()
    S[1:-1] += -F[1:-1]*(q_[0]*((1 - xc[1:-1])/(1 + xc[1:-1]))[:, None] + q_[1])
    b = np.einsum('rk,lk,k,l->lr', S, L.PL, L.wy, two).reshape(-1)
    A = np.zeros((nr*nl, nr*nl))
    for l in range(nl):
        for m in range(nl):
            blk = np.diag(V[:, l, m])
            if l == m: blk = blk + L.lap - l*(l + 1)*np.eye(nr)
            A[l*nr:(l + 1)*nr, m*nr:(m + 1)*nr] = blk
    rowb = D[-1]@b[:nr]
    A[0] = 0; A[0, 0] = 1; b[0] = 0
    A[nr - 1] = 0; A[nr - 1, :nr] = 2*D[-1]; b[nr - 1] = rowb
    return np.linalg.solve(A, b).reshape(nl, nr)


Mw = lw.relations()[0]*np.outer(p, p)
pi, N = np.array([.35, .5, -.4]), np.array([.7, 1.3])
m, rate, kin = motion(pi, N)
err = [m[0] - Mw[0, 1] - Mw[0, 0] - kin[0], m[1] - Mw[0, 1] - Mw[1, 1] - kin[1]]
print('       masses in motion %.5f and %.5f; relation %.5f, self relations %.5f and %.5f, energy of motion %.5f and %.5f' % (*m, Mw[0, 1], Mw[0, 0], Mw[1, 1], *kin))
report('b2', 'H = sum N_k m_k is the network with its self relations and the energy of motion weighed by sum N_k u_k: %.0e' % max(map(abs, err)), max(map(abs, err)) < 1e-6)
h_ = 1e-3
num = []
for a in range(3):
    d = np.zeros(3); d[a] = h_
    num.append((N@motion(pi + d, N)[0] - N@motion(pi - d, N)[0])/(2*h_))
report('b3', 'dM_kl/dt = dH/dpi_kl for the relation and for both self relations: %s against %s' % (' '.join('%.6f' % x for x in num), ' '.join('%.6f' % x for x in rate)),
       max(abs(np.array(num) - rate)) < 1e-6)

# ================================================================ (c) what is carried and what is read
print('C. a body as it is read at a place, and as it is carried there')


class Metric:
    """h = 1 + a cubic polynomial of x with random coefficients"""
    def __init__(self, amp):
        self.a = rng.normal(size=(3, 3, 3))*amp; self.b = rng.normal(size=(3, 3, 3, 3))*amp; self.c = rng.normal(size=(3, 3, 3, 3, 3))*amp
        ax = lambda T: T + np.swapaxes(T, 0, 1)
        self.a, self.b, self.c = ax(self.a), ax(self.b), ax(self.c)
        self.b = (self.b + np.swapaxes(self.b, 2, 3))/2
        self.c = sum(np.transpose(self.c, (0, 1) + p_) for p_ in ((2, 3, 4), (2, 4, 3), (3, 2, 4), (3, 4, 2), (4, 2, 3), (4, 3, 2)))/6

    def jets(self, x):
        h = I3 + self.a@x + self.b@x@x + self.c@x@x@x
        d = self.a + 2*self.b@x + 3*self.c@x@x                  # d[a,b,k]
        dd = 2*self.b + 6*self.c@x                              # dd[a,b,k,l]
        return h, d, dd

    def geo(self, x):
        h, d, dd = self.jets(x)
        hi = np.linalg.inv(h)
        low = (np.transpose(d, (0, 2, 1)) + d - np.transpose(d, (2, 0, 1)))/2
        G = np.einsum('ad,dbc->abc', hi, low)
        dhi = -np.einsum('ae,efk,fd->adk', hi, d, hi)
        dlow = (np.transpose(dd, (0, 2, 1, 3)) + dd - np.transpose(dd, (2, 0, 1, 3)))/2
        dG = np.einsum('adk,dbc->abck', dhi, low) + np.einsum('ad,dbck->abck', hi, dlow)
        Ric = np.einsum('abca->bc', dG) - np.einsum('abac->bc', dG) + np.einsum('aad,dbc->bc', G, G) - np.einsum('acd,dba->bc', G, G)
        P = Ric - np.einsum('ab,ab', hi, Ric)/4*h
        return h, hi, G, Ric, P


met = Metric(.06)
x0 = np.array([.1, -.2, .15])
h, hi, Gm, Ric, P = met.geo(x0)
st = 1e-3
dP = np.zeros((3, 3, 3))
for k in range(3):
    e = np.zeros(3); e[k] = st
    dP[:, :, k] = (8*(met.geo(x0 + e)[4] - met.geo(x0 - e)[4]) - (met.geo(x0 + 2*e)[4] - met.geo(x0 - 2*e)[4]))/(12*st)
nP = dP.transpose(2, 0, 1) - np.einsum('dab,dc->abc', Gm, P) - np.einsum('dac,bd->abc', Gm, P)            # nabla_a P_bc
Cot = nP - nP.transpose(1, 0, 2)                                                                          # Cotton tensor C_abc


def conn(x, v, V):
    """- (A_a v^a) V for V = (sigma, mu_b, rho), the connection that carries a body from place to place"""
    h, hi, G, _, P = met.geo(x)
    s_, mu, ro = V[0], V[1:4], V[4]
    return np.concatenate([[mu@v], np.einsum('dab,d,a->b', G, mu, v) - (h@v)*ro - (P@v)*s_, [v@P@hi@mu]])


def around(i, j, size, V, n=12):
    corners = [np.zeros(3), I3[i], I3[i] + I3[j], I3[j], np.zeros(3)]
    V = V.copy()
    for a, b in zip(corners[:-1], corners[1:]):
        v = (b - a)*size; dt_ = 1/n
        for k in range(n):
            y = x0 + a*size + k*dt_*v
            k1 = conn(y, v, V); k2 = conn(y + dt_/2*v, v, V + dt_/2*k1); k3 = conn(y + dt_/2*v, v, V + dt_/2*k2); k4 = conn(y + dt_*v, v, V + dt_*k3)
            V = V + dt_/6*(k1 + 2*k2 + 2*k3 + k4)
    return V


V0 = rng.normal(size=5)
worst = place = 0
for i, j in ((0, 1), (1, 2), (2, 0)):
    f = lambda z: (around(i, j, z, V0) - V0)/z**2
    d = (8*f(.01) - 6*f(.02) + f(.04))/3                        # the limit of small circuits
    want = np.concatenate([[0], V0[0]*Cot[i, j], [-Cot[i, j]@hi@V0[1:4]]])
    sg = np.sign(want@d)
    worst = max(worst, abs(d - sg*want).max()/abs(want).max()); place = max(place, abs(d[0])/abs(want).max())
report('c1', 'carried round a small circuit a body comes back changed by the Cotton tensor (%.0e), and its value at the place itself is unchanged (%.0e)' % (worst, place), worst < 1e-2 and place < 1e-2)
worst = 0
for _ in range(20):
    u, du = rng.uniform(.5, 2), rng.normal(size=3); H = rng.normal(size=(3, 3)); H = H + H.T
    tr0 = lambda T: T - np.einsum('ab,ab', hi, T)/3*h
    S_ = tr0(u*u*Ric - 2*u*H + 6*np.outer(du, du))
    s_, ds, Hs = u**-2, -2*u**-3*du, -2*u**-3*H + 6*u**-4*np.outer(du, du)
    worst = max(worst, abs(tr0(Hs + s_*P) - S_/u**4).max())
report('c2', 'per step the carried and the read body differ by the field of the self relation, S_kk/u_k^4: %.0e' % worst, worst < 1e-12)

# ================================================================ (d) twins, and a leaf whose phase circles are stretched
print('D. twins, and a leaf whose phase circles are stretched by the factor s')


def twin(s_, odd_only=False, t0=2e-4):
    """regular part A of the propagator of a place back to itself, with 1/distance as the singular part, on the unit three-sphere
    with its phase circles stretched by s; with odd_only on the space of its antipodal pairs"""
    n = int(np.sqrt(36/t0)/min(1, s_)) + 2 if s_ < 1 else int(np.sqrt(36*s_**2/t0)) + 2
    n = min(n, 4000)
    tot = 0.0
    b = 1 - s_**-2
    for N_ in range(1, n, 2 if odd_only else 1):
        m = np.arange(-(N_ - 1), N_, 2.0)
        d = N_**2 - s_**2/4 - b*m*m
        tot += N_*np.sum(np.exp(-t0*d)/d)
    vol = 2*np.pi**2*s_/(2 if odd_only else 1)
    R = 8 - 2*s_**2
    c = (4*np.pi)**-1.5
    return 4*np.pi*(tot/vol + c*(R/24*2*np.sqrt(t0) - 2/np.sqrt(t0)))


a1, a2 = twin(1.0), twin(1.0, True)
report('d1', 'round leaf: a place has no relation to itself (%.0e); with antipodes taken as one place it has 1/2 (%.0e), that of two places at the distance 2' % (abs(a1), abs(a2 - .5)), abs(a1) < 1e-5 and abs(a2 - .5) < 1e-5)
ST = [.2, .4, .6, .8, .9, 1.1, 1.2, 1.4, 1.6, 1.8, 1.9]
AS = [twin(x) for x in ST]
k_ = [(twin(1 + e) + twin(1 - e))/(2*e*e) for e in (.04, .02)]
print('       stretch and self relation A: ' + ', '.join('%.1f %.4f' % x for x in zip(ST, AS)))
report('d2', 'every stretch or squeeze gives a positive self relation, near the round leaf %.5f (s-1)^2 (pi/5 = 0.62832); it grows without bound toward s = 2 (%.1f at 1.99)' % ((4*k_[1] - k_[0])/3, twin(1.99)), min(AS) > 0 and twin(1.99) > 30)

# ================================================================ (e) short waves
print('E. a short wave between two bodies')


def gains(t0, w, k, g_, kind='gravity', nr=200, nl=8):
    """what a weak short wave adds to M_11, M_12, M_22, all read at the body in the origin (M_22 on the leaf turned inside out),
    and int e u_k v_l dV with the density e of its potential energy, both bodies with p = 1"""
    eps = .1/k
    def ends(sgn, flip):
        f = bump(t0, w, k)
        T = sc([((lambda t: f(-t)) if flip else f, g_)], sgn*eps)
        L = Leaf(T, nr=nr, nl=nl) if kind == 'gravity' else Leaf((), (), T, nr=nr, nl=nl)
        v = [L.ends(L.solve(b, x))[0] for b in ('1/r', '1') for x in (1, -1)]
        return np.array([v[0] + v[1], v[2] + v[3]]), L
    A, B = [ends(x, False) for x in (1, -1)], [ends(x, True) for x in (1, -1)]
    m, mi = (A[0][0] + A[1][0])/2/eps**2, (B[0][0] + B[1][0])/2/eps**2
    L = A[0][1]; G = L.gauss
    e2 = ((G['q']['t']**2 + L.s2*G['q']['y']**2)/(32*np.pi) if kind == 'gravity' else L.s2*G['Eh']['0']**2/(8*np.pi))/eps**2
    return np.array([m[0], m[1], mi[0]]), np.array([L.int(e2/G['r']), L.int(e2), L.int(e2*G['r'])])


off = []
for k in (6., 12., 24.):
    o = [np.divide(*gains(.35, .25, k, g_, kind)) for kind, g_ in (('gravity', [1, .4, -1, -.4]), ('light', [1, .5]))]
    off.append(max(abs(np.concatenate(o) - 1)))
    print('       wave number %2d: what M_11, M_12, M_22 gain over int e u_k v_l dV: gravity %.4f %.4f %.4f, light %.4f %.4f %.4f' % (k, *o[0], *o[1]))
report('e1', 'a short wave of the potential energy density e adds int e u_k v_l dV to every relation, self relations included, for gravity as for light: off by %.3f, %.3f, %.3f' % tuple(off),
       off[2] < 5e-3 and off[2] < off[1]/3)
place_ = []
for t0_ in (-2., -1., -.4, 0., .5, 1.2, 2.2):
    d = gains(t0_, .04, 36., [1, 0, -1])[0]
    place_.append((1/(1 + np.exp(t0_)), (d[0] + d[2])/(d[0] + d[2] + 2*d[1])))
print('       share of body 1 at the wave, part of the energy in the self relations: ' + ', '.join('%.3f %.3f' % x for x in place_))
wk = max(abs(b - (a*a + (1 - a)**2)) for a, b in place_)
report('e2', 'that part is u_1^2 + u_2^2, one half where the shares are equal (1/n for n equal shares): off by %.0e' % wk, wk < 1e-2)

# ================================================================ (f) long waves and six places
print('F. a wave between light bodies in flat surroundings')
xg_, wg_ = leggauss(60)
al, wal = (xg_ + 1)/2, wg_/2


def link(x, y, c, k):
    """first-order change of G = 1/|x-y| by the plane wave c_ab cos(k.z), c transverse and trace-free"""
    d = x - y; r = np.linalg.norm(d); kd = np.linalg.norm(k)*r*np.sqrt(al*(1 - al))
    return -.5*(d@c@d)/r**3*np.sum(wal*np.cos(k@y + al*(k@d))*(1 + kd)*np.exp(-kd))


kv = np.array([.6, -.8, 1.1]); a_ = np.cross(kv, [1., 0, 0]); a_ /= np.linalg.norm(a_); b_ = np.cross(kv, a_); b_ /= np.linalg.norm(b_)
cw = np.outer(a_, a_) - np.outer(b_, b_) + .7*(np.outer(a_, b_) + np.outer(b_, a_))
x, y = np.array([.4, .9, -.3]), np.array([-.7, .1, .5])
st = 2e-2
lap_ = sum((-link(x + 2*st*e, y, cw, kv) + 16*link(x + st*e, y, cw, kv) - 30*link(x, y, cw, kv) + 16*link(x - st*e, y, cw, kv) - link(x - 2*st*e, y, cw, kv))/(12*st**2) for e in I3)
d = x - y; r_ = np.linalg.norm(d)
rhs = 3*(d@cw@d)/r_**5*np.cos(kv@x)                             # d_a (gamma_ab d_b 1/r) for a transverse, trace-free gamma
report('f1', 'dM/M = -1/2 int gamma_nn (1+w) e^-w along the link, w = k d sqrt(a(1-a)), solves the equation of the propagator: %.0e' % abs(lap_/rhs - 1), abs(lap_/rhs - 1) < 1e-4)
long_ = link(x, y, cw, 1e-4*kv)/(-.5*(d@cw@d)/r_**3)
report('f2', 'a wave much longer than the link: dM/M = -gamma_nn/2: %.0e' % abs(long_ - 1), abs(long_ - 1) < 1e-3)
sh = [np.sum(wal*(1 + q_*np.sqrt(al*(1 - al)))*np.exp(-q_*np.sqrt(al*(1 - al)))) for q_ in (0., 2., 10., 50.)]
print('       weight of the wave on a link of length d, at k d = 0, 2, 10, 50: ' + ', '.join('%.3f' % v for v in sh) + ' (a short wave counts at the ends only)')
X6 = rng.normal(size=(6, 3))


def table(eps, X):
    n = len(X); C = np.zeros((n, n))
    for i in range(n):
        for j in range(i):
            G0 = 1/np.linalg.norm(X[i] - X[j])
            C[i, j] = C[j, i] = 1/(G0 + eps*link(X[i], X[j], cw, kv))**2
    return C


ev0 = np.linalg.eigvalsh(table(0, X6)); ev1 = np.linalg.eigvalsh(table(.02, X6)); n_ = lambda e: (int((e > 1e-9).sum()), int((e < -1e-9).sum()), int((abs(e) <= 1e-9).sum()))
sm = lambda e: min(abs(e))/max(abs(e))
report('f3', 'six light bodies: without a wave their table has rank five (least eigenvalue %.0e of the greatest), with one it has six (%.0e)' % (sm(ev0), sm(ev1)), sm(ev0) < 1e-12 and sm(ev1) > 1e-6)
# the pull of the links and the motion together are the source of the wave: half the second rate of the quadrupole
n = 4
mm, X, Vv = rng.uniform(.5, 2, n), rng.normal(size=(n, 3)), rng.normal(size=(n, 3))
acc = np.array([sum(mm[j]*(X[j] - X[i])/np.linalg.norm(X[j] - X[i])**3 for j in range(n) if j != i) for i in range(n)])
Qdd = sum(mm[i]*(2*np.outer(Vv[i], Vv[i]) + np.outer(X[i], acc[i]) + np.outer(acc[i], X[i])) for i in range(n))
src = sum(mm[i]*np.outer(Vv[i], Vv[i]) for i in range(n))
for i in range(n):
    for j in range(i):
        e = X[i] - X[j]; r = np.linalg.norm(e); src = src - 2*(mm[i]*mm[j]/(2*r))*np.outer(e, e)/r**2      # - 2 M_ij n n
report('f4', 'motion less twice the relations, along each link, is half the second rate of the quadrupole, the source of the wave: %.0e' % abs(src - Qdd/2).max(), abs(src - Qdd/2).max() < 1e-12)

# ================================================================ (g) a fast body
print('G. one fast body, with the wave that it carries')


def constants():
    """the first-order momentum constraint for q = f(r) sin^2 theta, its part along the momentum: numbers in front of f_t and f"""
    cth, wth = leggauss(16)
    K = dict(a=np.zeros(2), b=np.zeros(2), tau=0.0, quad=0.0)
    for ct, wt in zip(cth, wth):
        s1 = np.sqrt(1 - ct**2)
        n, P_, tt, rho = np.array([s1, 0, ct]), np.array([0, 0, 1.]), np.array([0, s1, 0]), np.array([s1, 0, 0])
        dtm = np.zeros((3, 3)); dtm[1, 0] = -1; dtm[0, 1] = 1
        A0 = 1.5*(np.outer(P_, n) + np.outer(n, P_) - (I3 - np.outer(n, n))*ct)           # Bowen and York, times 1/r^2
        G = s1**2*I3 - np.outer(tt, tt)
        d1 = np.einsum('c,ab->cab', n, G)
        d2 = 2*np.einsum('c,ab->cab', rho, I3) - np.einsum('ca,b->cab', dtm, tt) - np.einsum('cb,a->cab', dtm, tt)
        Sig = lambda d: np.einsum('abc,ac->b', d, A0) - .5*np.einsum('bac,ac->b', d, A0)
        for i, V in enumerate((-2*Sig(d1), 4*Sig(d1) - 2*Sig(d2))):
            I1, I2 = V[2]*wt/2, (V@n)*ct*wt/2
            bb = (3*I2 - I1)*1.5
            K['b'][i] += bb; K['a'][i] += I1 - bb/3
        K['tau'] += -6*np.einsum('ab,ab', G, A0)*ct*wt/2
        K['quad'] += wt/2*(4*np.einsum('ac,ab,cb', G, A0, A0) - 2*s1**2*np.einsum('ab,ab', A0, A0))
    return K


def fast_body(nr, nb):
    """terms in P^4/m^3 of the energy of a body with the momentum P and its far side at rest: on a leaf without waves, and the change by
    the wave q = f(r) sin^2 theta that balances the self relations and the motion; f from nb functions. Units: m = 2 at P = 0"""
    xc, D = cheb(nr)
    Dt = ((1 - xc**2)/2)[:, None]*D
    lap, I = Dt@Dt + Dt, np.eye(nr)
    xg, wg = leggauss(400)
    wb = np.ones(nr); wb[0] = wb[-1] = .5; wb *= (-1.)**np.arange(nr)
    Pm = wb/(xg[:, None] - xc[None, :]); Pm /= Pm.sum(1)[:, None]
    rg = (1 + xg)/(1 - xg); dt = 2*wg/(1 - xg**2); s_ = 1/rg; psi0 = 1 + s_

    def solve(l, src):
        A = lap - l*(l + 1)*I; b = src.copy()
        if l == 0:
            rb = D[-1]@b
            A[0] = 0; A[0, 0] = 1; b[0] = 0; A[-1], b[-1] = 2*D[-1], rb
        return np.linalg.solve(A, b)
    base = -(9/16)*(1 + xc)**5*(1 - xc)**2/2**7
    p0, p2 = Pm@solve(0, base*5/3), Pm@solve(2, base*4/3)
    A2 = 4.5*rg**-4
    F2 = np.sum(dt*rg**3*(1 - s_)*psi0**-7*A2*5/3)/4
    F4 = np.sum(dt*rg**3*(1 - s_)*(-7)*psi0**-8*A2*(5/3*p0 + 4/15*p2))/4
    c4 = 8*F4 + 1/16                                           # the far side reads P^2/8m as a part of m
    if not nb: return F2, c4, 0.0
    K = constants()
    T = np.cos(np.outer(np.arange(nb), np.arccos(np.clip(xc, -1, 1))))
    ang = lambda y0, y2: 5/3*y0 + 4/15*y2
    av, W = [], []
    for Tn in T:
        f = (1 - xc**2)*Tn
        ft, ftt = Dt@f, Dt@(Dt@f)
        s0, s2 = (2/3)*(ftt - f), -(2/3)*ftt + (8/3)*f          # r^2 Delta_2 q, l = 0 and 2
        over = lambda v: np.append(v[:-1]*(1 - xc[:-1])/(1 + xc[:-1]), 2*(D[-1]@v))
        w0, w2, v0, v2 = solve(0, -s0/4), solve(2, -s2/4), solve(0, -over(s0)/4), solve(2, -over(s2)/4)
        Bt = (K['a'] - K['b'] + np.array([K['tau'], 0]))/4
        At = K['a'] - Bt
        M1 = D.copy(); rh = At[0]*(D@f) + At[1]*2*Tn; M1[0] = I[0]; rh[0] = 0
        Ab, Bb = np.linalg.solve(M1, rh), np.linalg.solve(Dt + 2*I, Bt[0]*ft + Bt[1]*f)
        al_, ka = Ab + Bb, -Ab + Bb
        be = K['tau']*f - 2*al_ - 3*ka
        extra = Pm@(3*(al_*8/3 + be*2/3) + K['quad']*f)/rg**4
        a0, a2_, b0, b2 = Pm@w0, Pm@w2, Pm@v0, Pm@v2
        dens = psi0**-7*A2*ang(a0 - b0, a2_ - b2) - 7*(1 - s_)*psi0**-8*A2*ang(a0 + b0, a2_ + b2) + (1 - s_)*psi0**-7*extra
        av.append(np.sum(dt*rg**3*dens)/4 + w0[-1]/4)           # the last term: the relation to infinity changes, at fixed mass
        W.append([Pm@z for z in (w0, w2, Dt@w0, Dt@w2, v0, v2, Dt@v0, Dt@v2)])
    av, W = np.array(av), np.array(W)
    q = dt*rg*4
    form = lambda o: sum(c*np.einsum('ik,jk,k->ij', W[:, o + i], W[:, o + i], q) for i, c in ((2, 1), (3, 1/5), (1, 6/5)))
    c = -np.linalg.solve(form(0) - form(4), av)                 # M_inf,inf - M_11 and the energy of motion in the time in which the body rests
    return F2, c4, 4*av@c


F2, c4, _ = fast_body(60, 0)
FB = [(nb, c4 + fast_body(max(40, 4*nb), nb)[2]) for nb in (2, 4, 6, 8, 12, 16, 24, 32)]
print('       P^2/2m: %.8f of it; term in P^4/m^3 without waves %.6f; with the wave from n functions: ' % (F2*4, c4) + ', '.join('%d %.6f' % x for x in FB))
report('g1', 'with the wave that it carries the energy of a fast body has the term %.7f P^4/m^3, the value of relativity is -1/8' % FB[-1][1], abs(FB[-1][1] + .125) < 1e-6)
# the same linear term from the field of the relation to a far body: K = - S[u_1, u_z] P/(2 m ...), for two functions
xc, _ = cheb(50)
K = []
for n in (0, 2):
    f = (1 - xc**2)*np.cos(n*np.arccos(np.clip(xc, -1, 1)))
    v = []
    for sg in (1, -1):
        L = Leaf([(sg*1e-3*f, [1, 0, -1])], nr=50, nl=6)
        u1, ui, uz = L.solve('1/r'), L.solve('1'), L.solve('z')
        G = L.gauss
        a, b, c = [L.val(z, G) for z in (u1, ui, uz)]
        S_ = L.S(a, c, G)
        k = 1/(2*(1 + L.ends(u1)[1]))
        v.append(L.int(np.exp(-2*G['q']['0'])/G['r']*(b['u'] - a['u'])*(a['u'] + b['u'])**-7*L.dot(S_, S_))*k**2/(16*np.pi) + L.ends(ui)[0]/4)
    K.append((v[0] - v[1])/2e-3)
print('       the momentum of a body as the field of its relation to a far one: work of the first and third function on the motion %.6f %.6f' % tuple(K))
report('g2', 'the same from the momentum constraint solved directly: 0.086388 and 0.047863', abs(K[0] - .086388) < 2e-6 and abs(K[1] - .047863) < 2e-6)

# ================================================================ (h) one lane or two
print('H. products of the frames of the two lanes on the three-sphere')
I4 = np.eye(4)
Lq = np.zeros((3, 4, 4)); Rq = np.zeros((3, 4, 4))
quat = lambda a, b: np.array([a[0]*b[0] - a[1:]@b[1:], *(a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:]))])
for a in range(3):
    i_ = np.zeros(4); i_[a + 1] = 1
    for m_ in range(4): Lq[a, :, m_] = quat(i_, I4[m_]); Rq[a, :, m_] = quat(I4[m_], i_)
cs = rng.normal(size=(3, 3)); cs = tf(cs + cs.T)


def field(c, A, B):
    """h(x) = sum c_ab sym (A_a x)(B_b x), quadratic in x, tangent to the sphere, and its derivative"""
    T = np.einsum('ab,amp,bnq->mnpq', c, A, B); T = (T + T.transpose(1, 0, 2, 3))/2; T = (T + T.transpose(0, 1, 3, 2))/2
    return (lambda x: np.einsum('mnpq,p,q->mn', T, x, x)), (lambda x: 2*np.einsum('mnpq,q->mnp', T, x))


eps4 = np.zeros((4,)*4)
for pm in itertools.permutations(range(4)):
    eps4[pm] = np.linalg.det(I4[list(pm)])
x = rng.normal(size=4); x /= np.linalg.norm(x)
Pr = I4 - np.outer(x, x)
out = {}
for name, A, B in (('left', Lq, Lq), ('right', Rq, Rq)):
    h_, dh = field(cs, A, B)
    H, dH = h_(x), dh(x)
    div = Pr@(np.einsum('mnm->n', dH) - np.einsum('mnp,m,p->n', dH, x, x))
    dHt = np.einsum('mnp,ma,nb,pc->abc', dH, Pr, Pr, Pr)        # covariant derivative on the sphere, up to terms along x
    cu = np.einsum('mrps,s,pnr->mn', eps4, x, dHt)
    cu = (cu + cu.T)/2
    lam = np.sum(cu*H)/np.sum(H*H)
    out[name] = (abs(np.trace(H)), abs(div).max(), lam, abs(cu - lam*H).max())
report('h1', 'the trace-free products of the frame of one lane are transverse waves with the curl %+.4f and %+.4f, one hand for each lane: %.0e' %
       (out['left'][2], out['right'][2], max(out[k][i] for k in out for i in (0, 1, 3))), max(out[k][i] for k in out for i in (0, 1, 3)) < 1e-12 and abs(out['left'][2] + out['right'][2]) < 1e-12)
cm = rng.normal(size=(3, 3))
Mq = np.einsum('ab,amn,bnp->mp', cm, Lq, Rq)                    # symmetric: the two lanes commute
worst = 0
for _ in range(10):
    x = rng.normal(size=4); x /= np.linalg.norm(x); Pr = I4 - np.outer(x, x)
    H = field(cm, Lq, Rq)[0](x)
    Y = x@Mq@x
    A = np.stack([(Pr*Y).ravel(), (Pr@Mq@Pr).ravel()], 1)
    sol, *_ = np.linalg.lstsq(A, H.ravel(), rcond=None); worst = max(worst, abs(A@sol - H.ravel()).max())
report('h2', 'the products of one lane with the other are a scale and a shift of places, no wave: %.0e' % max(worst, abs(Mq - Mq.T).max()), max(worst, abs(Mq - Mq.T).max()) < 1e-12)
th = .7
rot = lambda A: I4*np.cos(th) + np.sin(th)*A
sv = []
for A in (Lq, Rq):
    # the longest waves of a lane under the turn along the phase circles x -> (cos + sin R_3) x: which stay
    B = []
    for c in (np.diag([1, -1, 0.]), np.diag([1, 1, -2.]), sy(I3[0], I3[1]), sy(I3[0], I3[2]), sy(I3[1], I3[2])):
        T = np.einsum('ab,amp,bnq->mnpq', c, A, A); T = (T + T.transpose(1, 0, 2, 3))/2; T = (T + T.transpose(0, 1, 3, 2))/2
        O = rot(Rq[2])
        B.append((np.einsum('mnpq,ma,nb,pc,qd->abcd', T, O, O, O, O) - T).ravel())
    B1 = []
    for a in range(3):
        O = rot(Rq[2]); B1.append((O.T@A[a]@O - A[a]).ravel())
    sv.append((3 - np.linalg.matrix_rank(np.array(B1), 1e-9), 5 - np.linalg.matrix_rank(np.array(B), 1e-9)))
report('h3', 'of the longest waves of the two lanes the turn along the phase circles leaves %d and %d of 3 for light, %d and %d of 5 for gravity' % (sv[0][0], sv[1][0], sv[0][1], sv[1][1]), sorted(sv) == [(1, 1), (3, 5)])
print('\n%d of %d checks hold.' % (sum(res), len(res)))


def figure(name):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size': 8, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': .7, 'legend.frameon': False})
    blue, red, gray, green_ = '#0072B2', '#C04F15', '#6B6B6B', '#1B7F5C'
    fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.55), gridspec_kw=dict(width_ratios=(1.05, 1.0, 1.05), wspace=.42))
    a = ax[0]
    xs = np.concatenate([np.linspace(.17, .95, 30), np.linspace(.97, 1.03, 5), np.linspace(1.05, 1.9, 30)])
    a.plot(xs, [twin(v) for v in xs], color=blue, lw=1.8)
    a.plot(1, 0, 'o', color='white', mec=blue, ms=5, mew=1.3, clip_on=False, zorder=5)
    a.annotate('round leaf:\nnone', (1, .06), (1, .95), fontsize=7.5, ha='center', arrowprops=dict(arrowstyle='-', lw=.6, color='k'))
    a.set_xlim(0, 2); a.set_ylim(0, 2.6)
    a.set_xticks([0, .5, 1, 1.5, 2], ['0', '0.5', '1', '1.5', '2'])
    a.set_xlabel('stretch of the phase circles')
    a.set_ylabel('relation to itself')
    b = ax[1]
    xs = np.linspace(0, 1, 101); ys = xs**2 + (1 - xs)**2
    b.fill_between(xs, 0, ys, color=green_, alpha=.16, lw=0); b.fill_between(xs, ys, 1, color=blue, alpha=.13, lw=0)
    b.plot(xs, ys, color=green_, lw=1.4)
    b.plot([v[0] for v in place_], [v[1] for v in place_], 'o', color=green_, ms=4)
    b.text(.5, .22, 'each body\nto itself', color=green_, ha='center', va='center', fontsize=7.5)
    b.text(.5, .84, 'one to the other', color=blue, ha='center', va='center', fontsize=7.5)
    b.set_xlim(0, 1); b.set_ylim(0, 1)
    b.set_xticks([0, .5, 1], ['0', '0.5', '1']); b.set_yticks([0, .5, 1], ['0', '0.5', '1'])
    b.set_xlabel('share of body 1 at the wave')
    b.set_ylabel('part of the energy')
    c = ax[2]
    nb, v = [0] + [x[0] for x in FB if x[0] <= 16], [-c4] + [-x[1] for x in FB if x[0] <= 16]
    c.axhline(.125, color=gray, ls='--', lw=1.3)
    c.text(16, .1265, 'relativity: 1/8', color=gray, fontsize=7.5, ha='right', va='bottom')
    c.plot(nb, v, 'o-', color=red, ms=4, lw=1.3)
    c.annotate('no waves', (0, v[0]), (1.6, .0815), fontsize=7.5, va='center', color=red)
    c.set_xlabel('shapes that the wave may take')
    c.set_ylabel(r'term in $-P^4/m^3$')
    c.set_ylim(.07, .137); c.set_xlim(-.8, 16.8); c.set_xticks([0, 4, 8, 12, 16]); c.set_yticks([.08, .1, .12], ['0.08', '0.10', '0.12'])
    for a_, s, ttl in zip(ax, 'abc', ('Stretched phase circles', 'A short wave', 'A fast body')):
        a_.set_title(ttl, loc='left', fontsize=8.5, pad=8)
        a_.text(-.02, 1.075, s, transform=a_.transAxes, fontweight='bold', fontsize=9.5, ha='right')
    fig.savefig(name, dpi=400, bbox_inches='tight')
    return fig


if '--figure' in sys.argv:
    figure(sys.argv[sys.argv.index('--figure') + 1])
