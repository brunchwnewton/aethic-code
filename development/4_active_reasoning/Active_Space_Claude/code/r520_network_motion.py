"""R1469: the network in motion. Checks of active_network, Section 6 (blow-ups, clocks, body and background, momentum on the links).
NumPy only, about ten seconds; with --figure FILE it also draws the figure of that section (Matplotlib).

Flat picture: places x_k in R^3, one body may stand at infinity (its kernel is 1). psi+- = sum p_k+- G_k, h = (psi+ psi-)^2 dx^2,
relations M_kl = 2 G p_k+ p_l-, shares s_k+- = p_k+- G_k/psi+-, v_k = grad ln G_k, e = -grad ln(psi+/psi-).
Tags: (a) the law of the sums in any motion, (b) clocks and pulls, (c) body and background, (d) Newton and the next order,
(e) momentum on the links and the rates of the relations, (f) what drives waves."""
import itertools
import sys
import numpy as np
from numpy.polynomial.chebyshev import chebpts2
from numpy.polynomial.legendre import leggauss, legval

rng = np.random.default_rng(5)
res = []
I3 = np.eye(3)


def report(tag, text, good):
    res.append(bool(good))
    print(('  ok   ' if good else '  FAIL ') + '(%s) ' % tag + text)


tf = lambda T: T - np.trace(T)/3*I3
sym = lambda a, b: (np.outer(a, b) + np.outer(b, a))/2


class Net:
    """n bodies, the last one at infinity."""
    def __init__(self, X, pp, pm):
        self.X, self.pp, self.pm, self.n = np.asarray(X, float), np.asarray(pp, float), np.asarray(pm, float), len(pp)

    def kern(self, x):
        """G, gradient and Hessian of every kernel at x"""
        d = x - self.X
        r = np.linalg.norm(d, axis=1)
        G = np.append(1/r, 1.0)
        g = np.vstack([-d/r[:, None]**3, np.zeros(3)])
        H = np.concatenate([(3*d[:, :, None]*d[:, None, :]/r[:, None, None]**5 - I3/r[:, None, None]**3), np.zeros((1, 3, 3))])
        return G, g, H

    def M(self):
        n = self.n
        G = np.zeros((n, n))
        r = np.linalg.norm(self.X[:, None] - self.X[None], axis=2)
        np.fill_diagonal(r, 1)
        G[:-1, :-1] = 1/r
        np.fill_diagonal(G, 0)
        G[-1, :-1] = G[:-1, -1] = 1
        return 2*G*np.outer(self.pp, self.pm)

    def fields(self, x, N):
        """what is needed at x for the clocks N_k: direct evaluation of dK/dt, and the sum over the relations"""
        G, g, H = self.kern(x)
        out = {}
        w, dw, ddw, lp, dlp, ddlp, S, U = [], [], [], [], [], [], [], None
        for p in (self.pp, self.pm):
            f, df, ddf = p@G, p@g, np.tensordot(p, H, 1)
            nu, dnu, ddnu = (p*N)@G, (p*N)@g, np.tensordot(p*N, H, 1)
            w.append(nu/f)
            dw.append(dnu/f - nu*df/f**2)
            ddw.append(ddnu/f - 2*sym(dnu, df)/f**2 - nu*ddf/f**2 + 2*nu*np.outer(df, df)/f**3)
            dlp.append(df/f)
            ddlp.append(ddf/f - np.outer(df, df)/f**2)
            S.append(p*G/f)
        u = g/G[:, None]
        F2 = (self.pp@G)*(self.pm@G)                       # h = F2^2 delta
        df_, ddf_ = dlp[0] + dlp[1], ddlp[0] + ddlp[1]
        ric = -(ddf_ - np.outer(df_, df_)) - (np.trace(ddf_) + df_@df_)*I3
        n_, dn, ddn = (w[0] + w[1])/2, (dw[0] + dw[1])/2, (ddw[0] + ddw[1])/2
        phi = (w[0] - w[1])/2
        dphi = (dw[0] - dw[1])/2
        e = -(dlp[0] - dlp[1])                             # covariant components of the field
        DDn = ddn - 2*sym(df_, dn) + (df_@dn)*I3
        direct = -DDn + n_*(ric + 2*np.outer(e, e) - (e@e)*I3)
        # sums over the relations k -> l
        T, Fv = np.zeros((3, 3)), np.zeros(3)
        for k in range(self.n):
            for l in range(self.n):
                c = S[0][k]*S[1][l]*(N[k] + N[l])
                d = u[k] - u[l]
                T += c*np.outer(d, d)
                Fv += c*d/2
        pair = -1.5*tf(T) - 4*tf(sym(e, Fv)) - (e@Fv)*I3/3
        return dict(direct=direct, pair=pair, F=Fv, force=dphi - n_*e, N=n_, e=e, S=S, F2=F2, trace=np.trace(direct), dN=dn, u=u)


# ================================================================ (a) the law of the sums in any motion
print('A. the law of the sums in any motion')
# (a1) the identity behind it: the scalar curvature of (u v)^2 h
worst = 0
for _ in range(20):
    c = rng.normal(size=(5, 10))*.2
    x0 = rng.normal(size=3)
    mon = lambda x: np.array([1, x[0], x[1], x[2], x[0]**2, x[1]**2, x[2]**2, x[0]*x[1], x[1]*x[2], x[0]*x[2]])
    gr = lambda a, x: np.array([a[1] + 2*a[4]*x[0] + a[7]*x[1] + a[9]*x[2], a[2] + 2*a[5]*x[1] + a[7]*x[0] + a[8]*x[2], a[3] + 2*a[6]*x[2] + a[8]*x[1] + a[9]*x[0]])
    lap = lambda a: 2*(a[4] + a[5] + a[6])
    g_, L_ = [gr(a, x0) for a in c], [lap(a) for a in c]   # logs of F (h = F^4), u, v are quadratic
    ef = np.exp(c@mon(x0))
    lapl = lambda i: L_[i] + g_[i]@g_[i]                    # (lap f)/f for f = exp(quadratic)
    F = ef[0]
    Dh = lambda i: F**-4*(lapl(i) + 2*g_[0]@g_[i])          # Laplacian of h on u, over u
    R = -8*lapl(0)*F**-4
    # total factor F sqrt(uv)
    gt = g_[0] + (g_[1] + g_[2])/2
    lt = L_[0] + (L_[1] + L_[2])/2 + gt@gt
    Rnew = -8*lt*F**-4/(ef[1]*ef[2])**2
    rhs = (R - 4*(Dh(1) + Dh(2)) + 2*F**-4*(g_[1] - g_[2])@(g_[1] - g_[2]))/(ef[1]*ef[2])**2
    worst = max(worst, abs(Rnew - rhs)/max(1, abs(Rnew)))
report('a1', 'scalar curvature of (uv)^2 h = (uv)^-2 [R - 4(Lap u/u + Lap v/v) + 2|d ln(u/v)|^2]: %.0e' % worst, worst < 1e-12)

# (a2) two charged bodies with energy between them, no waves: A'' + 2A'/r = -s A^3 B^2, B the same with A and B exchanged
s_ = lambda r: .35*np.exp(-(np.log(r) - .2)**2/.3)/r**2      # s (AB)^2, so that A and B obey linear equations
t = np.linspace(-16, 16, 160001)                              # t = ln r
dt = t[1] - t[0]


def lin(y0, dy0):                                             # y'' + y' = -q(t) y in t = ln r, q = r^2 s_
    q = lambda tt: np.exp(2*tt)*s_(np.exp(tt))
    f = lambda tt, y: np.array([y[1], -y[1] - q(tt)*y[0]])
    y = np.array([y0, dy0], float)
    out = [y]
    for k in range(len(t) - 1):
        a = f(t[k], y); b = f(t[k] + dt/2, y + dt/2*a); c1 = f(t[k] + dt/2, y + dt/2*b); d = f(t[k] + dt, y + dt*c1)
        y = y + dt/6*(a + 2*b + 2*c1 + d)
        out.append(y)
    return np.array(out)[:, 0]


r = np.exp(t)
reg, sing = lin(1.0, 0.0), lin(np.exp(16.0), -np.exp(16.0))    # regular, and 1/r at the origin
P1, C1 = np.array([.9, .4]), np.array([1.1, 1.7])              # A = P1[0]/r + C1[0] + ..., B likewise, at the origin
A, B = P1[0]*sing + C1[0]*reg, P1[1]*sing + C1[1]*reg
inf = lambda y: (y[-1] + (y[-1] - y[-2])/dt, -(y[-1] - y[-2])/dt*r[-1]*1.0)   # y -> a + b/r
def tail(y):
    k = [-1, -20001]
    b_ = (y[k[1]] - y[k[0]])/(1/r[k[1]] - 1/r[k[0]])
    return y[k[0]] - b_/r[k[0]], b_
def head(y):                                                   # y -> b/r + a at the origin
    k = [0, 20000]
    b_ = (y[k[1]] - y[k[0]])/(1/r[k[1]] - 1/r[k[0]])
    return y[k[0]] - b_/r[k[0]], b_
(a0A, p1p), (a0B, p1m) = head(A), head(B)
(p2p, bA), (p2m, bB) = tail(A), tail(B)
# body 1 at the origin, body 2 at infinity; masses and charges of the two far sides (charge with the sign shown to the leaf)
m1, q1 = p1m*a0A + p1p*a0B, p1p*a0B - p1m*a0A
m2, q2 = p2m*bA + p2p*bB, p2p*bB - p2m*bA
# blow-ups: u1 = p1+/(r A), u2 = p2+/A, v likewise; relations from their values at the other far side
M12, M21 = 2*p1p*p2m, 2*p2p*p1m
integ = lambda f: 4*np.pi*np.sum((f[1:] + f[:-1])/2*np.diff(t))
ss = s_(r)                                                     # s dV = s_ (AB) r^3 dt
I1u, I1v = integ(ss*A*B*r**3*p1p/(r*A))/(2*np.pi), integ(ss*A*B*r**3*p1m/(r*B))/(2*np.pi)
I2u, I2v = integ(ss*A*B*r**3*p2p/A)/(2*np.pi), integ(ss*A*B*r**3*p2m/B)/(2*np.pi)
err = [m1 + q1 - M12 - I1u, m1 - q1 - M21 - I1v, m2 + q2 - M21 - I2u, m2 - q2 - M12 - I2v]
print('       two charged bodies with energy between them: m1 %.4f q1 %+.4f, m2 %.4f q2 %+.4f; relations %.4f and %.4f; energy read by them %.4f %.4f %.4f %.4f'
      % (m1, q1, m2, q2, M12, M21, I1u, I1v, I2u, I2v))
report('a2', 'm + q = relations out + energy weighed by u, m - q = relations in + energy weighed by v, for both bodies: %.0e' % max(map(abs, err)), max(map(abs, err)) < 2e-6*m1)
report('a3', 'the charges of the two add up to zero: %.0e; body 2 has %.3f of the mass, more than one half once energy is added' % (abs(q1 + q2), m2/(m1 + m2)), abs(q1 + q2) < 1e-6)


# (a4) with waves: h = psi^4 [e^{2q}(d rho^2 + dz^2) + rho^2 d phi^2], a shell of waves between two bodies, plus energy S
def waves(amp, S0=0.0, nr=90, nl=14):
    y, w = leggauss(40)
    PL = np.array([legval(y, np.eye(nl)[l]) for l in range(nl)])
    xc = chebpts2(nr)[::-1]                                   # x = (r-1)/(r+1) from 1 to -1
    N_ = nr - 1
    c = np.ones(nr); c[0] = c[-1] = 2; c *= (-1)**np.arange(nr)
    Xc = np.tile(xc, (nr, 1)).T
    D = np.outer(c, 1/c)/(Xc - Xc.T + np.eye(nr)); D -= np.diag(D.sum(1))
    D2 = D@D
    # with r = (1+x)/(1-x): r d/dr = (1-x^2)/2 d/dx =: a D
    a = (1 - xc**2)/2
    rdr = a[:, None]*D
    lap0 = rdr@rdr + rdr                                      # r^2 Lap on radial functions
    with np.errstate(divide='ignore'):
        lr = np.log((1 + xc)/(1 - xc))
    env = lambda l: np.where(np.isfinite(l), np.exp(-np.clip((np.where(np.isfinite(l), l, 0) - .3)**2/.35, 0, 700)), 0)
    # q = amp sin^2 th (1 + .5 cos th) E(ln r); r^2 (q_rho rho + q_zz) = q_tt + q_theta theta with t = ln r (two-dimensional Laplacian)
    f = (1 - y**2)*(1 + .5*y)
    th2 = lambda: (lambda c_: (np.gradient(0*c_)))(y)
    # d^2/dtheta^2 of f(cos theta) = (1-y^2) f_yy - y f_y
    fy, fyy = -2*y - 1.5*y**2 + .5, -2 - 3*y
    fth = (1 - y**2)*fyy - y*fy
    lt = np.where(np.isfinite(lr), lr, 0)
    E0 = env(lr)
    z = (lt - .3)/.35
    Ett = E0*(4*z**2 - 2/.35)
    q2 = amp*(np.outer(Ett, f) + np.outer(E0, fth))            # r^2 q_2(r, theta)
    Srt = S0*np.outer(E0, 1 + .3*y)                            # r^2 S
    proj = lambda F: np.einsum('rk,lk,mk,k,l->rlm', F, PL, PL, w, (2*np.arange(nl) + 1)/2)
    def solve(F, sing):                                       # r^2 Lap y + F y = 0 with y = 1/r + g (sing) or 1 + g
        V = proj(F)
        A_ = np.zeros((nr*nl, nr*nl)); b_ = np.zeros(nr*nl)
        rr = np.where(xc > -1, (1 + xc)/np.where(xc < 1, 1 - xc, 1e-300), 0)
        for l in range(nl):
            for m in range(nl):
                blk = np.diag(V[:, l, m])
                if l == m:
                    blk = blk + lap0 - l*(l + 1)*np.eye(nr)
                A_[l*nr:(l + 1)*nr, m*nr:(m + 1)*nr] = blk
            src = V[:, l, 0]*(np.where(rr > 0, 1/np.where(rr > 0, rr, 1), 0) if sing else 1)
            b_[l*nr:(l + 1)*nr] = -src
            # ends: g -> 0 at infinity; at the origin only l = 0 may stay
            A_[l*nr, :] = 0; A_[l*nr, l*nr] = 1; b_[l*nr] = 0
            if l:
                A_[(l + 1)*nr - 1, :] = 0; A_[(l + 1)*nr - 1, (l + 1)*nr - 1] = 1; b_[(l + 1)*nr - 1] = 0
            else:                                             # regular at the origin: dg/dx = finite is automatic; use r g'' + 2 g' = 0 -> g' = 0 in r
                A_[nr - 1, :] = 0; A_[nr - 1, :nr] = D[-1]; b_[nr - 1] = 0
        g = np.linalg.solve(A_, b_).reshape(nl, nr)
        coef = -(D[0]@g[0])*2                                 # g -> coef/r at infinity: 1/r = (1-x)/(1+x) ~ (1-x)/2
        return g, coef, g[0][-1]
    g1, c1, a1 = solve(q2/4, True)                             # alpha_1 = 1/r + g1
    g2, c2, a2 = solve(q2/4, False)                            # alpha_2 = 1 + g2
    out = dict(M12=1 + c1, M21=1 + a2, M11=a1, M22=c2)
    # with energy S: psi1, psi2 solve the equation with q2/4 + S; the sum rules
    if S0:
        G1, C1_, A1_ = solve(q2/4 + Srt, True)
        G2, C2_, A2_ = solve(q2/4 + Srt, False)
        p1, p2 = .8, 1.3
        rr = np.where(xc > -1, (1 + xc)/np.where(xc < 1, 1 - xc, 1e-300), 0)
        val = lambda g, s: (g.T@PL) + (np.where(rr > 0, 1/np.where(rr > 0, rr, 1), 0)[:, None] if s else 1)
        psi = p1*val(G1, True) + p2*val(G2, False)
        # psi = residue/r + ... at 0 with residue p1 and constant p1 A1 + p2 (1 + A2); at infinity p2 + (p1 (1 + C1) + p2 C2)/r
        m1_, m2_ = 2*p1*(p1*A1_ + p2*(1 + A2_)), 2*p2*(p1*(1 + C1_) + p2*C2_)
        xg, wg = leggauss(200)
        al1, al2 = p1*val(g1, True), p2*val(g2, False)
        # integral of S psi alpha d^3x = 2 pi int r^2 dr dy S psi alpha, r^2 S known: dr = 2/(1-x)^2 dx
        from numpy.polynomial import chebyshev as Ch
        def cint(F):
            F = np.nan_to_num(F, nan=0, posinf=0, neginf=0)
            ck = Ch.chebfit(xc, F, nr - 1)
            return (Ch.chebval(xg, ck)*wg).sum()
        jac = np.where(xc < 1, 2/np.where(xc < 1, (1 - xc)**2, 1), 0)
        J1 = cint((Srt*psi*al1@w)*jac)*2*np.pi/(2*np.pi)
        J2 = cint((Srt*psi*al2@w)*jac)*2*np.pi/(2*np.pi)
        out.update(err1=m1_ - (2*p1*p2*out['M21'] + 2*p1*p1*out['M11'] + J1), err2=m2_ - (2*p1*p2*out['M12'] + 2*p2*p2*out['M22'] + J2), m1=m1_, m2=m2_, J1=J1, J2=J2, p=(p1, p2))
    return out


W = waves(.6, .5)
print('       a shell of waves of the amplitude 0.6 between two bodies: relation %.6f and %.6f from the two sides (1 without waves), self relations %.6f and %.6f'
      % (W['M12'], W['M21'], 2*W['M11'], 2*W['M22']))
report('a4', 'the relation is the same read from either side: %.0e' % abs(W['M12'] - W['M21']), abs(W['M12'] - W['M21']) < 1e-6)
report('a5', 'm = relation + self relation + energy weighed by the share, with waves and energy: %.0e and %.0e of %.3f and %.3f' % (abs(W['err1']), abs(W['err2']), W['m1'], W['m2']),
       max(abs(W['err1']), abs(W['err2'])) < 1e-5)
sm = [waves(a) for a in (.1, .2, .4, -.4)]
report('a6', 'the self relations are positive for either sign of the wave and grow as its square: %s' % ', '.join('%.2e' % (2*v['M11']) for v in sm),
       all(v['M11'] > 0 and v['M22'] > 0 for v in sm) and abs(sm[1]['M11']/sm[0]['M11'] - 4) < .3)

# ================================================================ (b) clocks and pulls
print('B. clocks and pulls')
wd = wt = wf = wn = 0
for _ in range(40):
    n = rng.integers(3, 7)
    net = Net(rng.normal(size=(n - 1, 3)), rng.uniform(.2, 2, n), rng.uniform(.2, 2, n))
    N = rng.normal(size=n)
    f = net.fields(rng.normal(size=3), N)
    sc = abs(f['direct']).max()
    wd = max(wd, abs(tf(f['direct']) - tf(f['pair'])).max()/sc)
    wt = max(wt, abs(f['trace'] + f['e']@f['F'])/sc)
    wf = max(wf, abs(f['F'] - f['force']).max()/max(1, abs(f['F']).max()))
    ne = Net(net.X, net.pp, net.pp)
    g = ne.fields(rng.normal(size=3), N)
    wn = max(wn, abs(g['direct'] - g['pair']).max()/abs(g['direct']).max())
report('b1', 'neutral bodies, any clocks: dK/dt = -3 sum over links (N_k + N_l) s_k s_l [(d ln s_k/s_l)^2]_0, without a trace: %.0e' % wn, wn < 1e-9)
report('b2', 'charged bodies: dK/dt and the force dPhi - N e are sums over the relations, each with N_k + N_l: %.0e, %.0e, trace %.0e' % (wd, wf, wt), max(wd, wt, wf) < 1e-9)
two = Net(rng.normal(size=(1, 3)), [.7, 1.1], [.4, .9])
f = two.fields(rng.normal(size=3), np.array([-1., 1.]))
mp = Net(rng.normal(size=(4, 3)), [.7, .4, .9, .5, 1.], [0, 0, 0, 0, 1.])
g = mp.fields(rng.normal(size=3), np.array([-1., -1, -1, -1, 1]))
report('b3', 'opposite clocks: two bodies stand still (%.0e), and so do extremal bodies of one sign about one other (%.0e)' % (abs(f['direct']).max(), abs(g['direct']).max()),
       max(abs(f['direct']).max(), abs(g['direct']).max()) < 1e-12)
net = Net(rng.normal(size=(3, 3)), *([rng.uniform(.3, 1.5, 4)]*2))
Mx = net.M()
Q = np.diag(Mx.sum(1)) + Mx
N = rng.normal(size=4)
quad = sum(Mx[k, l]*(N[k] + N[l])**2 for k in range(4) for l in range(k))
report('b4', 'N.(diag m + M).N = sum over links of M_kl (N_k + N_l)^2; its least eigenvalue for four bodies is %.3f > 0, for two %.0e' %
       (np.linalg.eigvalsh(Q)[0], abs(np.linalg.eigvalsh(np.array([[1., 1], [1, 1]]))[0])), abs(N@Q@N - quad) < 1e-12 and np.linalg.eigvalsh(Q)[0] > 0)

# ================================================================ (c) body and background
print('C. body and background')
gold = (1 + 5**.5)/2
ico = np.array([[0, a, b] for a in (1, -1) for b in (gold, -gold)])
ico = np.vstack([ico, ico[:, [1, 2, 0]], ico[:, [2, 0, 1]]])
ico /= np.linalg.norm(ico, axis=1)[:, None]
octa = np.vstack([I3, -I3])
for name, pts, power in (('six in an octahedron', octa, 4), ('twelve in an icosahedron', ico, 6)):
    dev, tide = [], []
    x_dir = np.array([.3, .5, .81]); x_dir /= np.linalg.norm(x_dir)
    for eps in (.2, .1, .05):
        x = eps*x_dir
        d = np.linalg.norm(x - pts, axis=1)
        dev.append(abs((1/d).mean() - 1))
        net = Net(np.vstack([[0, 0, 0.], pts]), np.append(np.append(.02, np.ones(len(pts))), 1e-9), np.append(np.append(.02, np.ones(len(pts))), 1e-9))
        N = np.append(np.append(-1., np.ones(len(pts))), 1.)
        tide.append(abs(net.fields(x, N)['direct']).max())
    po, pt = np.log2(dev[1]/dev[2]), np.log2(tide[1]/tide[2])
    print('       background of %s: psi within it is even to %.1e, %.1e, %.1e at 0.2, 0.1, 0.05 of its distance; what still moves with opposite clocks %.1e, %.1e, %.1e' % (name, *dev, *tide))
    report('c%d' % (1 if power == 4 else 2), 'unevenness falls with the power %.2f (%d expected), the motion left with %.2f' % (po, power, pt), abs(po - power) < .1)
net = Net(rng.normal(size=(4, 3)), *([rng.uniform(.3, 1.5, 5)]*2))
x = rng.normal(size=3)
A_ = np.array([1, 1, 0, 0, 0], bool)
f1 = net.fields(x, np.where(A_, -1., 1.))
G, g, H = net.kern(x)
sh, u = net.pp*G/(net.pp@G), g/G[:, None]
inner = sum(sh[k]*sh[l]*tf(np.outer(u[k] - u[l], u[k] - u[l]))*(2 if not A_[k] else -2) for k in range(5) for l in range(k) if A_[k] == A_[l])
report('c3', 'opposite clocks for a group and the rest: only the links inside either side still pull, with opposite signs: %.0e' % abs(f1['direct'] + 3*inner).max(), abs(f1['direct'] + 3*inner).max() < 1e-12)

# ================================================================ (d) Newton's law and the next order
print('D. two slow bodies, read from the far side of a third')


def grid(a, nx=240, ny=160, nph=12):
    """prolate spheroidal quadrature about the foci z = +-a: points, weights"""
    y, wy = leggauss(ny)
    s, ws = leggauss(nx)
    s, ws = (s + 1)/2, ws/2
    xi = 1 + (s/(1 - s))**2*1.0                               # xi from 1 to infinity
    dxi = 2*s/(1 - s)**3*ws
    X, Y = np.meshgrid(xi, y, indexing='ij')
    W_ = np.outer(dxi, wy)*a**3*(X**2 - Y**2)
    rho = a*np.sqrt(np.clip((X**2 - 1)*(1 - Y**2), 0, None))
    z = a*X*Y
    ph = 2*np.pi*(np.arange(nph) + .5)/nph
    P = np.stack([np.multiply.outer(rho, np.cos(ph)), np.multiply.outer(rho, np.sin(ph)), np.repeat(z[:, :, None], nph, 2)], -1)
    return P, np.repeat(W_[:, :, None], nph, 2)*2*np.pi/nph, a*(X + Y)[:, :, None], a*(X - Y)[:, :, None]


def BY(P, x0, mom):
    """the tensor of Bowen and York with the momentum mom at x0"""
    d = P - x0
    r = np.linalg.norm(d, axis=-1)
    n = d/r[..., None]
    pn = n@mom
    A_ = n[..., :, None]*mom + mom[:, None]*n[..., None, :]
    return 1.5/r[..., None, None]**2*(A_ - (I3 - n[..., :, None]*n[..., None, :])*pn[..., None, None])


def static_energy(m1_, m2_, D):
    a, b = m1_/2, m2_/2
    for _ in range(100):
        a, b = m1_/2/(1 + b/D), m2_/2/(1 + a/D)
    return 2*a + 2*b


def order2(p1, p2, mom, D):
    """the energy that the third body reads, at second order in the momenta +-mom, for given masses on the far sides"""
    P, W_, r1, r2 = grid(D/2, 400, 260)                       # r1 from z = -D/2, r2 from z = +D/2
    x1, x2 = np.array([0, 0, -D/2]), np.array([0, 0, D/2])
    psi = 1 + p1/r1 + p2/r2
    A2 = ((BY(P, x1, mom) - BY(P, x2, mom))**2).sum((-1, -2))
    T = [(W_*A2*psi**-7*f_).sum()/(16*np.pi) for f_ in (p1/r1, p2/r2, np.ones_like(psi))]
    m1_, m2_ = 2*p1*(1 + p2/D), 2*p2*(1 + p1/D)
    h = 1e-4
    dE = [(static_energy(m1_ + h, m2_, D) - static_energy(m1_ - h, m2_, D))/2/h, (static_energy(m1_, m2_ + h, D) - static_energy(m1_, m2_ - h, D))/2/h]
    return T, m1_, m2_, T[2] - dE[0]*T[0] - dE[1]*T[1]


worst = 0
for p1, p2 in ((.5, .5), (.5, .9)):
    for mom, name in ((np.array([1., 0, 0]), 'across'), (np.array([0, 0, 1.]), 'along ')):
        v = []
        for D in (50., 100., 200.):
            T, m1_, m2_, E2 = order2(p1, p2, mom, D)
            v.append((E2 - .5/m1_ - .5/m2_)*D)
        c = 2*np.array(v[1:]) - np.array(v[:-1])
        c = c[1] + (c[1] - c[0])/3
        M1, M2 = 2*p1, 2*p2
        eih = -.5*(3*M2/M1 + 3*M1/M2 + 7 + mom[2]**2)
        worst = max(worst, abs(c/eih - 1))
        print('       masses %.1f and %.1f, momenta %s their line: the term P^2/r beyond Newton %.3f, Einstein-Infeld-Hoffmann %.3f' % (M1, M2, name, c, eih))
        if p1 == p2 and mom[2] == 0:
            first = T[0], T[2], E2
print('       of the energy of motion P^2/m of one body its own far side reads %.4f, the third body %.4f' % (first[0], first[1]/2))
report('d1', "the energy between them is Newton's: 5/8 - 1/8 = 1/2 of P^2/m for each body (%.4f at the distance 200)" % (first[2]/2), abs(first[2]/2 - .5) < .02)
report('d2', 'the pull that depends on the velocities is that of Einstein, Infeld and Hoffmann: to %.1e' % worst, worst < 4e-3)
# one fast body: the term in P^4
yy, wy = leggauss(6)
tt = np.linspace(-14, 14, 28001)
rr = np.exp(tt)
ddt = tt[1] - tt[0]
P2_ = (3*yy**2 - 1)/2
psi0 = 1 + .5/rr


def green(Src):                                                # Lap u = -Src, components l = 0 and 2
    out, m0 = np.zeros_like(Src), None
    for l, Pl in ((0, np.ones_like(yy)), (2, P2_)):
        s = (Src*Pl*wy).sum(1)*(2*l + 1)/2
        a_, b_ = s*rr**(l + 3), s*rr**(2 - l)
        ci = np.concatenate([[0], np.cumsum((a_[1:] + a_[:-1])/2*ddt)])
        co = np.concatenate([np.cumsum(((b_[1:] + b_[:-1])/2*ddt)[::-1])[::-1], [0]])
        out += ((ci/rr**(l + 1) + co*rr**l)/(2*l + 1))[:, None]*Pl
        if l == 0:
            m0 = ci[-1], co[0]
    return out, m0


aa = 4.5*(1 + 2*yy**2)/rr[:, None]**4
u1_, (i1, z1) = green(aa*psi0[:, None]**-7/8)
_, (i2, z2) = green(-7/8*aa*psi0[:, None]**-8*u1_)
a2_ = 2*i1 - z1
a4_ = 2*i2 - z2 + a2_*z1
print('       one body without waves: E = m + %.4f P^2/m %+.4f P^4/m^3' % (a2_, a4_))
report('d3', 'a fast body is not without waves: %.4f in place of -1/8 at the fourth power, too much energy' % a4_, abs(a2_ - .5) < 1e-4 and a4_ > -.125 + .02)

# ================================================================ (e) momentum on the links and the rates of the relations; (f) waves
print('E. momentum on the links')
wedge = lambda a, b: np.outer(a, b) - np.outer(b, a)
iu = np.triu_indices(5, 1)
rows, good = [], True
for n in range(4, 10):
    x = rng.normal(size=(n, 4))
    x /= np.linalg.norm(x, axis=1)[:, None]
    PP = np.hstack([x, np.ones((n, 1))])*rng.uniform(.5, 2, n)[:, None]
    A_, emb = np.zeros((10, 5*n)), np.zeros((10*n, 5*n))       # charges P_i ^ Y_i of the bodies, and their sum
    for i in range(n):
        for a in range(5):
            c = wedge(PP[i], np.eye(5)[a])[iu]
            A_[:, 5*i + a] = c
            emb[10*i:10*i + 10, 5*i + a] = c
    _, s, Vt = np.linalg.svd(A_)
    allowed = emb@Vt[(s > 1e-10).sum():].T
    L = np.zeros((10*n, n*(n - 1)//2))
    for m, (i, j) in enumerate(itertools.combinations(range(n), 2)):
        c = wedge(PP[i], PP[j])[iu]
        L[10*i:10*i + 10, m], L[10*j:10*j + 10, m] = c, -c
    rk = [np.linalg.matrix_rank(q, tol=1e-9) for q in (allowed, L, np.hstack([L, allowed]))]
    rows.append('%d: %d by %d links' % (n, rk[0], n*(n - 1)//2))
    good &= rk[0] == rk[1] == rk[2] == 4*n - 10
report('e0', 'all momenta that add up to zero are carried by the links; their number, 4n - 10, for n = %s' % ', '.join(rows), good)


def links(X, p):
    X, p = np.asarray(X, float), np.asarray(p, float)
    s = lambda x: np.append(p[:-1]/np.linalg.norm(x - X, axis=1), p[-1])
    def T(x, k, l):
        d = x - X
        w = np.vstack([-d/np.linalg.norm(d, axis=1)[:, None]**2, np.zeros(3)])
        w = w[k] - w[l]
        q = s(x)
        return q[k]*q[l]*(np.outer(w, w) - w@w*I3/3)
    return s, T


def deriv(f, x, h):
    return np.array([(8*(f(x + h*e) - f(x - h*e)) - (f(x + 2*h*e) - f(x - 2*h*e)))/(12*h) for e in I3])


s_n, T_n = links(rng.normal(size=(3, 3)), [.7, 1.1, .5, .9])
x = np.array([.35, -.8, 1.4])
dv = max(abs(np.einsum('aab->b', deriv(lambda y: T_n(y, k, l), x, 1e-3))).max()/abs(deriv(lambda y: T_n(y, k, l), x, 1e-3)).max() for k in range(4) for l in range(k))
report('e00', 'the tensor of every link solves the momentum constraint: %.0e' % dv, dv < 1e-9)
print('       three bodies on one line, any clocks:')


def three(D, p, scale=1.0):
    P, W_, r1, r2 = grid(D/2, 260, 200, 1)
    P = P.copy()
    x1, x2 = np.array([0, 0, -D/2]), np.array([0, 0, D/2])
    G = [1/r1, 1/r2, np.ones_like(r1)]
    v = [-(P - x1)/r1[..., None]**2, -(P - x2)/r2[..., None]**2, np.zeros_like(P)]
    ps = [p[k]*G[k] for k in range(3)]
    psi = sum(ps)
    T = {}
    for k, l in ((0, 1), (0, 2), (1, 2)):
        d = v[k] - v[l]
        t2 = d[..., :, None]*d[..., None, :]
        T[k, l] = (ps[k]*ps[l])[..., None, None]*(t2 - (d**2).sum(-1)[..., None, None]*I3/3)
    return P, W_, ps, psi, v, T


D, p = 2.0, (.8, 1.1, 1.3)
P, W_, ps, psi, v, T = three(D, p)
sg = [q/psi for q in ps]
dl = lambda k: v[k] - sum(sg[j][..., None]*v[j] for j in range(3))
ds = [sg[k][..., None]*dl(k) for k in range(3)]
N = np.array([.4, -1.1, 1.7])
Nx = sum(N[k]*sg[k] for k in range(3))
Ab = -3*sum((N[k] + N[l])*T[k, l] for k, l in T)              # conformal, dK/dt = psi^-2 Ab
dot = lambda a, b: (a*b).sum((-1, -2))
rate1, rate2 = {}, {}
for (i, j) in T:
    # -2 pi M'' = int X^ab [2 N ds_i ds_j + (1/4) s_i s_j X_ab] dV
    q = np.einsum('...a,...ab,...b->...', ds[i], Ab, ds[j])
    rate1[i, j] = -(W_*(2*Nx*q*psi**-4 + .25*sg[i]*sg[j]*dot(Ab, Ab)*psi**-6)).sum()/(2*np.pi)
    # phase space: M'' = -(9/8pi) sum (N_k + N_l) int N psi^-6 T_kl : T_ij
    rate2[i, j] = (W_*Nx*psi**-6*dot(Ab, 3*T[i, j])).sum()/(8*np.pi)
dev = max(abs(rate1[k]/rate2[k] - 1) for k in T)
print('       second rates of the relations from the field equations: %s; from masses as Hamiltonians: %s' % (', '.join('%.6f' % rate1[k] for k in T), ', '.join('%.6f' % rate2[k] for k in T)))
report('e1', 'the relations change as the masses, taken as Hamiltonians with the clocks as weights, say: %.0e' % dev, dev < 2e-3)
bal = []
for j in range(3):
    lhs = sum(rate1[tuple(sorted((i, j)))] for i in range(3) if i != j)
    bal.append(abs(lhs + (W_*dot(Ab, Ab)*psi**-6*sg[j]).sum()/(8*np.pi))/abs(lhs))
report('e2', 'what the relations of a body lose is its share of the energy of motion, body by body: %.0e' % max(bal), max(bal) < 2e-3)


worst = 0
for D_, p_ in ((2., (.3, 1.1, .8)), (5., (.5, .5, 1.))):
    P, W_, ps, psi, v, T = three(D_, p_)
    f_ = lambda k, i, B: (3/(8*np.pi))*(W_*psi**-7*ps[k]*dot(sum(T[tuple(sorted((i, l)))] for l in range(3) if l != i), B)).sum()
    for B in T.values():
        for i, k in ((0, 1), (0, 2), (1, 2)):
            worst = max(worst, abs(f_(k, i, B)/f_(i, k, B) - 1))
report('e3', 'the clocks of any two bodies agree: {m_i, m_k} = 0 at first order in the momenta, whatever these are: %.0e' % worst, worst < 1e-9)

print('F. what drives waves')


def cotton(hf, x, h=2e-2):
    """linear Cotton tensor of flat space plus hf: it vanishes when the leaf stays conformal to the round sphere"""
    dd = lambda y: deriv(lambda z: deriv(hf, z, h), y, h)
    def schouten(y):
        H = dd(y)
        R = .5*(np.einsum('kikj->ij', H) + np.einsum('kjki->ij', H) - np.einsum('kkij->ij', H) - np.einsum('abii->ab', H))
        return R - np.trace(R)*I3/4
    dS = deriv(schouten, x, h)
    eps = np.zeros((3, 3, 3))
    eps[0, 1, 2] = eps[1, 2, 0] = eps[2, 0, 1] = 1
    eps[0, 2, 1] = eps[2, 1, 0] = eps[1, 0, 2] = -1
    return abs(np.einsum('acd,cdb->ab', eps, dS)).max()/abs(dS).max()


cv = []
for X_, p_ in (([[0, 0, 0.]], [.7, 1.]), ([[0, 0, 0.], [1.1, 0, .2]], [.7, .5, 1.])):
    s_n, T_n = links(X_, p_)
    n = len(p_)
    hf = lambda y: s_n(y).sum()**-6*sum(2*T_n(y, k, l) for k in range(n) for l in range(k))
    cv.append(cotton(hf, np.array([.6, .5, .9])))
report('f1', 'from rest the leaf of two bodies stays round in its angles (%.0e), that of three does not (%.0e): the motion of three drives waves' % tuple(cv), cv[0] < 1e-6 and cv[1] > 1e-3)

print('\n%d of %d checks hold.' % (sum(res), len(res)))


def figure(name):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size': 8, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': .7, 'legend.frameon': False})
    blue, red, gray, green_ = '#0072B2', '#C04F15', '#6B6B6B', '#1B7F5C'
    fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.55), gridspec_kw=dict(width_ratios=(1.05, 1.05, 1.0), wspace=.42))
    n12 = len(ico)
    X = np.vstack([[0, 0, 0.], ico])
    p = np.append(np.append(.02, np.ones(n12)/n12), 1e-12)
    nt = Net(X, p, p)
    xd = np.array([.3, .5, .81])
    xd /= np.linalg.norm(xd)
    rs = np.logspace(-3, -.12, 220)
    sb = np.array([(lambda G: p[0]*G[0]/(p@G))(nt.kern(a*xd)[0]) for a in rs])
    a = ax[0]
    a.semilogx(rs, np.ones_like(rs), color=gray, ls='--', lw=1.4)
    a.semilogx(rs, 1 - 2*sb, color=blue, lw=1.8)
    a.axhline(0, color='k', lw=.5)
    k = np.argmin(abs(1 - 2*sb))
    a.plot(rs[k], 0, 'o', color='white', mec=blue, ms=5, mew=1.3)
    a.annotate('neck', (rs[k], 0), (rs[k]*.12, .3), fontsize=7.5, arrowprops=dict(arrowstyle='-', lw=.6, color='k'))
    a.text(1.2e-3, 1.08, 'sum: all fall', color=gray, fontsize=7.5)
    a.text(.055, -.72, 'difference:\nthe body\nstands still', color=blue, fontsize=7.5, va='center')
    a.set_ylim(-1.1, 1.3)
    a.set_yticks([-1, 0, 1])
    a.set_xlabel('distance from the body')
    a.set_ylabel('rate of clocks')
    b = ax[1]
    for pts, c, mk, lab in ((octa, red, 's', 'six bodies'), (ico, blue, 'o', 'twelve')):
        n = len(pts)
        q = np.append(np.append(.02, np.ones(n)/n), 1e-12)
        nt2 = Net(np.vstack([[0, 0, 0.], pts]), q, q)
        rr2 = np.logspace(-1.7, -.22, 14)
        opp = np.append(np.append(-1., np.ones(n)), 1.)
        rat = [abs(nt2.fields(a_*xd, opp)['direct']).max()/abs(nt2.fields(a_*xd, np.ones(n + 2))['direct']).max() for a_ in rr2]
        b.loglog(rr2, rat, color=c, marker=mk, ms=3.2, lw=1.2)
        b.text(rr2[7]*(.62 if mk == 's' else 1.25), rat[7]*(4 if mk == 's' else .25), lab, color=c, fontsize=7.5, ha='right' if mk == 's' else 'left')
    b.set_xlabel('distance from the body')
    b.set_ylabel('pull left, opposite clocks')
    b.set_ylim(1e-9, 3)
    b.set_xticks([.02, .05, .1, .2, .5], ['0.02', '0.05', '0.1', '0.2', '0.5'])
    b.minorticks_off()
    c = ax[2]
    W = waves(1.5, .2)
    rel, slf, en = [2*W['p'][0]*W['p'][1]*W['M12']]*2, [2*W['p'][0]**2*W['M11'], 2*W['p'][1]**2*W['M22']], [W['J1'], W['J2']]
    tot = [W['m1'], W['m2']]
    y0 = np.array([1, 0])
    left = np.zeros(2)
    for part, col, lab, ha in ((rel, blue, 'relation', None), (en, red, 'energy', None), (slf, green_, 'waves', None)):
        c.barh(y0, part, left=left, height=.5, color=col, ec='white', lw=1)
        for k in (0, 1):
            if part[k] > .8:
                c.text(left[k] + part[k]/2, y0[k], lab, color='white', ha='center', va='center', fontsize=7)
        if lab == 'waves':
            c.annotate('waves', (left[0] + part[0]/2, .74), (left[0] + .35, .5), fontsize=7.5, color=green_, ha='left', va='center', arrowprops=dict(arrowstyle='-', lw=.6, color=green_))
        left += part
    c.set_yticks(y0, ['body 1', 'body 2'])
    c.tick_params(axis='y', length=0)
    c.set_xlabel('mass')
    c.set_ylim(-.5, 1.6)
    for a_, s, ttl in zip(ax, 'abc', ('Two times for one body', 'An even background', 'Three parts of a mass')):
        a_.set_title(ttl, loc='left', fontsize=8.5, pad=8)
        a_.text(-.02, 1.075, s, transform=a_.transAxes, fontweight='bold', fontsize=9.5, ha='right')
    fig.savefig(name, dpi=400, bbox_inches='tight')
    return fig, W


if '--figure' in sys.argv:
    figure(sys.argv[sys.argv.index('--figure') + 1])
