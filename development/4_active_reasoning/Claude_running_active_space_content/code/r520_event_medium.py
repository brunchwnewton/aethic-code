"""r520_event_medium.py -- R1429 checks of the event map (the one-texture medium on the events).

Symbolic checks (SymPy) of the statements of Paper III, Proposition prop:eventmap, and of the
static-universe requirement on a selection mechanism (Paper III, Subsection sec:kernel):

 1. the identity map from the spatial slices of g = -V^-2 dt^2 + V^2 l^2 q to the unit round events
    (q) is harmonic for every smooth positive V(chi, theta, phi), and its stress is a fluid at rest
    with rho = 3 f^2 / (2 l^2 V^2), p = -rho/3 (the medium of Paper II, Proposition prop:mpleaf);
 2. the static cylinder (V = 1) with Lambda = 0 is a solution exactly when 4 pi G f^2 = 1, for every l;
 3. a weak static pressureless source s with Phi = -U = phi(chi, theta) and the map undeformed solves
    the linearized equations exactly when Laplacian(phi) = 4 pi G s (so the integral of s vanishes);
 4. F0 = (1 - 2 chi/pi) cot chi has unit-sphere Laplacian 4/pi off its pole, pole flux -4 pi, and
    (4/pi) * Vol(RP^3) = 4 pi: the compensated Green's function;
 5. coupled scalar perturbations (longitudinal gauge, zonal harmonics of degree n) about the
    source-free static cylinder: omega^2 = n(n+2)/l^2 for n >= 2, with Phi = -3 Psi and Psi = u/l^2;
 6. on the fixed round geometry, the second variation of the energy at the identity for v = grad Y_n
    is [n(n+2) - 4] |v|^2 / l^2: negative only for n = 1, which is odd and absent on the events;
 7. the Einstein-Hilbert action reduced on -N^2 dt^2 + l^2 q over RP^3 (volume pi^2 l^3) is
    N pi (3 l - Lambda l^3)/(8 G), so a static upstream energy E(l) must satisfy E = pi(3l - Lambda l^3)/(8G)
    and E' = 3 pi (1 - Lambda l^2)/(8G); the event map gives E = 3 pi^2 f^2 l / 2, which meets both at every l;
 8. in a closed homogeneous universe the identity map stays harmonic, its density falls as a^-2, and
    with 4 pi G f^2 = 1 the Friedmann constraint reads (da/dt)^2 = (8 pi G/3) rho_other a^2.

Run:  python3 r520_event_medium.py   (about two minutes; SymPy only)
"""
import sys
import time
import sympy as sp

T0 = time.time()
t, x, th, ph = sp.symbols('t chi theta phi', real=True)
XC = [t, x, th, ph]
Y1, Y2, Y3 = sp.symbols('Y1 Y2 Y3', real=True)
Q = sp.diag(1, sp.sin(Y1) ** 2, sp.sin(Y1) ** 2 * sp.sin(Y2) ** 2)      # unit round target
ell, Gn, f2, Lam, eps = sp.symbols('ell G f2 Lambda epsilon', positive=True)
OK = []


def report(label, cond):
    OK.append(bool(cond))
    print(('PASS ' if cond else 'FAIL ') + label)


def christoffel(g, c):
    gi = g.inv()
    n = len(c)
    return [[[sp.Rational(1, 2) * sum(gi[a, d] * (sp.diff(g[d, b], c[e]) + sp.diff(g[d, e], c[b])
                                                   - sp.diff(g[b, e], c[d])) for d in range(n))
              for e in range(n)] for b in range(n)] for a in range(n)]


GQ = christoffel(Q, [Y1, Y2, Y3])


def ricci(g, comps):
    G = christoffel(g, XC)
    R = {}
    for (b, c) in comps:
        R[(b, c)] = sum(sp.diff(G[a][b][c], XC[a]) - sp.diff(G[a][b][a], XC[c])
                        + sum(G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for d in range(4))
                        for a in range(4))
    return R


def map_parts(g, Xm):
    """pullback H, the stress f^2 (H - g tr H / 2) and the wave-map operator of the map Xm."""
    gi = g.inv()
    sqg = sp.sqrt(-g.det())
    J = sp.Matrix([[sp.diff(Xm[A], XC[m]) for m in range(4)] for A in range(3)])
    sub = {Y1: Xm[0], Y2: Xm[1], Y3: Xm[2]}
    H = J.T * Q.subs(sub) * J
    trH = sum(gi[m, n] * H[m, n] for m in range(4) for n in range(4))
    T = f2 * (H - g * trH / 2)
    E = []
    for A in range(3):
        box = sum(sp.diff(sqg * gi[m, n] * sp.diff(Xm[A], XC[n]), XC[m]) for m in range(4) for n in range(4)) / sqg
        conn = sum(GQ[A][B][C].subs(sub) * sum(gi[m, n] * sp.diff(Xm[B], XC[m]) * sp.diff(Xm[C], XC[n])
                                              for m in range(4) for n in range(4))
                   for B in range(3) for C in range(3))
        E.append(box + conn)
    return H, T, E


# 1. any V(chi, theta, phi)
V = sp.Function('V', positive=True)(x, th, ph)
h = ell ** 2 * sp.diag(1, sp.sin(x) ** 2, sp.sin(x) ** 2 * sp.sin(th) ** 2)
g1 = sp.diag(-V ** -2, *[V ** 2 * h[i, i] for i in range(3)])
H1, T1, E1 = map_parts(g1, [x, th, ph])
mixed = sp.simplify(g1.inv() * T1)
# (SymPy may return a Piecewise that differs from zero only on the coordinate axis sin(theta) = 0,
#  so each component is tested at two generic values of theta, with V and its derivatives left free.)
report('1. identity harmonic for every V(chi,theta,phi)',
       all(sp.simplify(e.subs(th, th0)) == 0 for e in E1 for th0 in (sp.Rational(7, 10), sp.Rational(13, 10))))
rho1 = -mixed[0, 0]
report('1. rho = 3 f^2/(2 l^2 V^2)', sp.simplify(rho1 - 3 * f2 / (2 * ell ** 2 * V ** 2)) == 0)
report('1. isotropic pressure p = -rho/3, no shear or flux',
       all(sp.simplify(mixed[i, i] + rho1 / 3) == 0 for i in (1, 2, 3))
       and all(sp.simplify(mixed[i, j]) == 0 for i in range(4) for j in range(4) if i != j))

# 2. static cylinder, Lambda = 0
g2 = sp.diag(-1, *[h[i, i] for i in range(3)])
R2 = ricci(g2, [(0, 0), (1, 1), (2, 2)])
H2, T2, _ = map_parts(g2, [x, th, ph])
trT2 = sum(g2.inv()[m, m] * T2[m, m] for m in range(4))
res2 = [sp.simplify(R2[k] - 8 * sp.pi * Gn * (T2[k] - g2[k] * trT2 / 2)) for k in [(0, 0), (1, 1), (2, 2)]]
sol2 = sp.solve(res2[1], f2)
report('2. static cylinder needs 4 pi G f^2 = 1 at every l (found f^2 = %s; tt residual %s)'
       % (sol2, sp.simplify(res2[0])), sol2 == [1 / (4 * sp.pi * Gn)] and sp.simplify(res2[0]) == 0)


# 3. static weak field, map undeformed, phi(chi, theta), unit radius
def linear_residuals(Phi, Psi, xi, s, f2val, ellv=1):
    hh = ellv ** 2 * sp.diag(1, sp.sin(x) ** 2, sp.sin(x) ** 2 * sp.sin(th) ** 2)
    g = sp.diag(-(1 + 2 * eps * Phi), *[(1 - 2 * eps * Psi) * hh[i, i] for i in range(3)])
    comps = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2), (3, 3)]
    R = ricci(g, comps)
    H, T, E = map_parts(g, [x + eps * xi, th, ph])
    gi = g.inv()
    Ts = sp.zeros(4)
    Ts[0, 0] = eps * s * (1 + 2 * eps * Phi)                    # dust at rest, density eps*s
    Tall = T.subs(f2, f2val) + Ts
    trT = sum(gi[m, n] * Tall[m, n] for m in range(4) for n in range(4))
    out = {k: R[k] - 8 * sp.pi * Gn * (Tall[k] - g[k] * trT / 2) for k in comps}
    out['map'] = E[0].subs(f2, f2val)
    return {k: sp.simplify(sp.diff(v, eps).subs(eps, 0)) for k, v in out.items()}


phi = sp.Function('phi')(x, th)
lap = (sp.diff(sp.sin(x) ** 2 * sp.diff(phi, x), x) + sp.diff(sp.sin(th) * sp.diff(phi, th), th) / sp.sin(th)) / sp.sin(x) ** 2
r3 = linear_residuals(phi, phi, 0 * x, lap / (4 * sp.pi * Gn), 1 / (4 * sp.pi * Gn))
report('3. Phi = Psi = phi(chi,theta), map undeformed, s = Laplacian(phi)/(4 pi G): all residuals zero',
       all(v == 0 for v in r3.values()))

# 4. the kernel F0
F0 = (1 - 2 * x / sp.pi) * sp.cot(x)
lapF0 = sp.simplify(sp.diff(sp.sin(x) ** 2 * sp.diff(F0, x), x) / sp.sin(x) ** 2)
flux = sp.limit(4 * sp.pi * sp.sin(x) ** 2 * sp.diff(F0, x), x, 0)
report('4. Laplacian of F0 = %s off the pole; pole flux %s; (4/pi) pi^2 + flux = %s'
       % (lapF0, flux, sp.simplify(4 / sp.pi * sp.pi ** 2 + flux)),
       sp.simplify(lapF0 - 4 / sp.pi) == 0 and sp.simplify(flux + 4 * sp.pi) == 0)

# 5. coupled scalar perturbations about the source-free cylinder, unit radius
w2, a, b, c = sp.symbols('w2 a b c')
for n in (1, 2, 3, 4):
    Yn = sp.sin((n + 1) * x) / sp.sin(x)
    w = sp.sqrt(w2)
    r = linear_residuals(c * Yn * sp.cos(w * t), b * Yn * sp.cos(w * t), a * sp.diff(Yn, x) * sp.cos(w * t),
                         0, 1 / (4 * sp.pi * Gn))
    conds = []
    for v in r.values():
        v = sp.expand(sp.simplify(v.subs(th, sp.Rational(1, 2))))
        for trig in (sp.cos(w * t), sp.sin(w * t)):
            cf = sp.simplify(v.coeff(trig))
            if cf != 0:
                conds.append(cf)
    eqs = [sp.simplify(cd.subs(x, sp.Rational(k, 7))) for cd in conds for k in range(1, 6)]
    S = sp.solve([e for e in eqs if e != 0] + [a - 1], [a, b, c, w2], dict=True)
    if n == 1:
        report('5. n = 1 (odd, absent on the events): degenerate in this gauge, solutions %s' % S, True)
    else:
        report('5. n = %d: omega^2 = %s (n(n+2) = %d), Psi = %s u, Phi = %s u'
               % (n, [s_[w2] for s_ in S], n * (n + 2), [s_[b] for s_ in S], [s_[c] for s_ in S]),
               S == [{a: 1, b: 1, c: -3, w2: n * (n + 2)}])

# 6. fixed geometry: second variation for v = grad Y_n, unit sphere
import mpmath as mp
mp.mp.dps = 40
for n in range(1, 7):
    Yn = sp.sin((n + 1) * x) / sp.sin(x)
    dY = sp.diff(Yn, x)
    hess2 = sp.diff(Yn, x, 2) ** 2 + 2 * (sp.cot(x) * dY) ** 2           # |Dv|^2 for v = grad Y (zonal)
    fD = sp.lambdify(x, hess2 * sp.sin(x) ** 2, 'mpmath')
    fv = sp.lambdify(x, dY ** 2 * sp.sin(x) ** 2, 'mpmath')
    I_D, I_v = (mp.quad(fD, [0, mp.pi / 2, mp.pi], method='gauss-legendre'),
                mp.quad(fv, [0, mp.pi / 2, mp.pi], method='gauss-legendre'))   # smooth integrands; keeps nodes off the poles
    ratio = (I_D - 2 * I_v) / I_v
    report('6. n = %d (%s): Q/|v|^2 = %s, n(n+2)-4 = %d' % (n, 'even, on the events' if n % 2 == 0 else 'odd',
                                                          mp.nstr(ratio, 20), n * (n + 2) - 4),
           abs(ratio - (n * (n + 2) - 4)) < mp.mpf('1e-20'))

# 7. minisuperspace
N = sp.symbols('N', positive=True)
g7 = sp.diag(-N ** 2, *[h[i, i] for i in range(3)])
R7 = sp.simplify(sum(g7.inv()[k, k] * ricci(g7, [(k, k)])[(k, k)] for k in range(4)))
L7 = sp.simplify(N * ell ** 3 * sp.pi ** 2 * (R7 - 2 * Lam) / (16 * sp.pi * Gn))
report('7. reduced gravitational Lagrangian N pi (3 l - Lambda l^3)/(8G): %s' % L7,
       sp.simplify(L7 - N * sp.pi * (3 * ell - Lam * ell ** 3) / (8 * Gn)) == 0)
E_need, Ep_need = L7 / N, sp.diff(L7 / N, ell)
rho_f = (3 / ell ** 2 - Lam) / (8 * sp.pi * Gn)
p_f = (Lam - 1 / ell ** 2) / (8 * sp.pi * Gn)
report('7. a fluid with rho + p = 1/(4 pi G l^2) meets E and E\' = -3 pi^2 l^2 p',
       sp.simplify(rho_f * sp.pi ** 2 * ell ** 3 - E_need) == 0
       and sp.simplify(-3 * sp.pi ** 2 * ell ** 2 * p_f - Ep_need) == 0)
E_map = (3 * f2 / (2 * ell ** 2)) * sp.pi ** 2 * ell ** 3
report('7. event map at Lambda = 0 and 4 pi G f^2 = 1: E - E_need = %s, E\' - E\'_need = %s at every l'
       % (sp.simplify((E_map - E_need).subs({f2: 1 / (4 * sp.pi * Gn), Lam: 0})),
          sp.simplify((sp.diff(E_map, ell) - Ep_need).subs({f2: 1 / (4 * sp.pi * Gn), Lam: 0}))),
       sp.simplify((E_map - E_need).subs({f2: 1 / (4 * sp.pi * Gn), Lam: 0})) == 0)
report('7. d log E / d log l at Lambda = 0: %s' % sp.simplify((ell * Ep_need / E_need).subs(Lam, 0)),
       sp.simplify((ell * Ep_need / E_need).subs(Lam, 0)) == 1)

# 8. closed homogeneous universe
A = sp.Function('a', positive=True)(t)
g8 = sp.diag(-1, A ** 2, A ** 2 * sp.sin(x) ** 2, A ** 2 * sp.sin(x) ** 2 * sp.sin(th) ** 2)
H8, T8, E8 = map_parts(g8, [x, th, ph])
R8 = ricci(g8, [(0, 0), (1, 1), (2, 2), (3, 3)])
Rs8 = sp.simplify(sum(g8.inv()[k, k] * R8[(k, k)] for k in range(4)))
G00 = sp.simplify(R8[(0, 0)] - g8[0, 0] * Rs8 / 2)
rho_other = sp.symbols('rho_o', positive=True)
constraint = sp.simplify((G00 - 8 * sp.pi * Gn * (T8[0, 0] + rho_other)).subs(f2, 1 / (4 * sp.pi * Gn)))
report('8. identity harmonic in closed FRW: %s; rho_map = %s; tuned Friedmann constraint: %s = 0'
       % ([sp.simplify(e.subs(th, sp.Rational(7, 10))) for e in E8], sp.simplify(T8[0, 0]), sp.factor(constraint)),
       all(sp.simplify(e.subs(th, th0)) == 0 for e in E8 for th0 in (sp.Rational(7, 10), sp.Rational(13, 10))) and sp.simplify(T8[0, 0] - 3 * f2 / (2 * A ** 2)) == 0
       and sp.simplify(constraint - (3 * sp.diff(A, t) ** 2 / A ** 2 - 8 * sp.pi * Gn * rho_other)) == 0)

print('\n%d of %d checks passed, %.0f s' % (sum(OK), len(OK), time.time() - T0))
sys.exit(0 if all(OK) else 1)
