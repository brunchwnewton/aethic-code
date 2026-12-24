#!/usr/bin/env python3
"""r520 -- one function, cos(2x)/sin(x), for a point mass, for a galaxy and for Hubble's law (December 22, 2026).

F3(x) = cos 2x / sin x is the potential of a point mass on the leaf, x the angle from the mass (Paper III, Section 2).

The law of galaxies (Paper III, Section 3):
    V^2(R) = b(R) + the rays of the same matter with F3,        c H0 = 9 G M_b / l^2.
b is the Newtonian squared speed of the cataloged stars and gas. The rays are the matter spread evenly along the phase circle of the
leaf. The phase average of F3 at the ray angle d is -P_{1/2}(-cos 2d), a Legendre function, so that a compact galaxy has
    V^2 = b + (G M_b/l) g(R/l),    g(t) = (2/pi) [E + t^2 (K - E)],   K and E the complete elliptic integrals of modulus^2 1/(1+t^2),
which rises from 2/pi to 3/2.  9 G M_b/l^2 is the acceleration constant of the point law itself (Paper III, Proposition 2).

  1  identities: the two poles of the function and the stereographic radius; the redshift of a neutral body as a distance in active
     space; the phase average and g(t); a block and i times it, and the boosts;
  2  the 1,079 withheld outer speeds of 132 SPARC galaxies, H0 = 70 km/s/Mpc, against the empirical relation, for three stellar
     mass-to-light ratios, with the bootstrap over galaxies;
  3  our own galaxy, and the speeds that weak lensing infers between 50 and 300 kpc, for lens galaxies taken as points and for lens
     galaxies as wide as the SPARC galaxies of their mass: far out the rays of a wide disk are weaker than those of a point;
  4  the constant k in c H0 = k G M_b/l^2 that each of the three returns, for F3 and for the other even function
     F0 = (1 - 2x/pi) cot x;
  5  where galaxies stand: distance, redshift, distance from the antipode on the leaf;
  6  galaxies farther out, where the speed depends on their size, and the Solar System on our leaf;
  7  other galaxies as other views of one leaf (Paper III, Section 6): what a bare closed sphere would show, the turn between the two
     lanes, the one event that two views share, and the tilts that one phase for all would force;
  8  disks and ellipticals: how N arrivals that add thin a round image to a plane, and the shares of ellipticals, lenticulars and
     spirals in clusters, nearby and at redshift one half, when each arrival is the last with one chance p for each place;
  9  the axis: the output of the same comparison that is bright along the normal, and where jets lie;
 10  the pull toward the plane near the Sun: what the rays' gradient pushes and what the leaf returns.
     The views as the positive lines of C^(2,2), their algebra, the orbits off the plane and the one function of all leaves are checked in section 1.

Usage:  python r520_one_function.py --cache DIR [--data DIR] [--figures DIR]
        (DIR with r520_kernel_img.npz, which r520_sparc_leaf_fits.py builds; NumPy, SciPy and SymPy, and Matplotlib with
        r520_figures.py for the figures; about two minutes)
"""
import argparse
import math
import os
import sys

import numpy as np
from scipy.special import ellipe, ellipk, lpmv

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r520_events_and_rays as ER                                                    # noqa: E402

HN, M, G, C, SI = ER.HN, ER.M, ER.G, ER.C, ER.SI
K3, K0, H70 = 9.0, 4.0, 70.0
P = lambda x: lpmv(0, 0.5, np.clip(x, -1 + 1e-12, 1.0))


def dP(x, h=1e-6):
    a, b = np.clip(x + h, -1 + 1e-12, 1.0), np.clip(x - h, -1 + 1e-12, 1.0)
    return (P(a) - P(b)) / (a - b)


def g(t):
    t = np.asarray(t, float)
    m = 1 / (1 + t * t)
    return 2 / math.pi * (ellipe(m) + t * t * (ellipk(m) - ellipe(m)))


def rays(at, R, S, Mc, l, j=-1):
    """Squared speed of the matter as rays with F3: the addition theorem of the Legendre functions splits it at the radius."""
    x = np.cos(2 * np.arctan(R / l))
    w = (1 + (R / l) ** 2) ** (-(3 - j) / 2)
    inner, outer = np.zeros_like(R), np.zeros_like(R)
    for k, s in S.items():
        n = Mc[k] / ER.running(R, s * w)[-1]
        inner += n * ER.running(R, s * w * P(x))
        q = n * ER.running(R, s * w * P(-x))
        outer += q[-1] - q
    d = np.arctan(np.asarray(at) / l)
    y, s2 = np.cos(2 * d), 2 * np.sin(2 * d)
    return G / l * np.tan(d) * s2 * (dP(-y) * np.interp(at, R, inner) - dP(y) * np.interp(at, R, outer))


def extent(R, S, Mc, l):
    """Far from its matter the rays' part of the squared speed is that of a point mass times this factor, the mean of P_1/2(cos 2d')
    over the matter with the area of the rays. It is one for a point."""
    w, y = (1 + (R / l) ** 2) ** -2.0, np.cos(2 * np.arctan(R / l))
    return sum(Mc[k] * ER.running(R, s * w * P(y))[-1] / ER.running(R, s * w)[-1] for k, s in S.items()) / sum(Mc.values())


def law(gal, PP, h0=H70, k=K3, f=3):
    R, S, Mc, b = PP[gal['name']]
    l = ER.radius(sum(Mc.values()), h0, k)
    return np.sqrt(np.clip(b + (rays if f == 3 else ER.rays)(gal['R'], R, S, Mc, l), 0.0, None))


# ------------------------------------------------------------------------------------------------------------- 1
def identities(p):
    import sympy as sp
    c, x, m, r, Q, rs, li, h, a = sp.symbols('chi x M r Q r_s l_i rho alpha', positive=True)
    n = 0

    def ok(text, good):
        nonlocal n
        n += bool(good)
        p('  %-104s %s' % (text, 'yes' if good else 'NO'))
    F3, w = lambda u: sp.cos(2 * u) / sp.sin(u), x + 1 / x
    half = 2 * sp.atan(x)
    zero = lambda e: all(abs(sp.N(e.subs(x, v), 30)) < 1e-20 for v in (sp.Rational(1, 7), sp.Rational(3, 5), sp.Rational(9, 4), 31))
    ok('x = tan(chi/2): x + 1/x = 2/sin chi', zero(w - 2 / sp.sin(half)))
    ok('cos 2chi/sin chi = (x + 1/x)/2 - 4/(x + 1/x)', zero(F3(half) - (w / 2 - 4 / w)))
    ok('the metric of 2025 is Schwarzschild\'s factor at r times the same factor at l_i^2/r', sp.simplify((1 - rs / r) * (1 - rs * r / li ** 2) - (1 - rs / r) * (1 - rs / (li ** 2 / r))) == 0)
    for name, F in (('F3', F3), ('F0', lambda u: (1 - 2 * u / sp.pi) * sp.cot(u)), ('1/sin', lambda u: 1 / sp.sin(u))):
        ok('%s: the value over x at the far end is 1/2, as x times the value at the near end' % name,
           abs(float(sp.N(F(half).subs(x, 10 ** 9), 40) / 10 ** 9) - 0.5) < 1e-8 and abs(float(sp.N(F(half).subs(x, sp.Integer(10) ** -9), 40)) * 1e-9 - 0.5) < 1e-8)
    J, v0 = sp.Matrix([[0, 0, 1], [0, 1, 0], [1, 0, 0]]), sp.Matrix([1, 0, sp.Rational(1, 2)])
    v = sp.Matrix([1, Q / r, (1 - 2 * m / r) / 2])
    N = sp.simplify((v.T * J * v)[0])
    ch = (v.T * J * v0)[0] / sp.sqrt(N)
    ok('v = (r, Q, (r - 2M)/2): its square is r^2 - 2Mr + Q^2', sp.simplify(r ** 2 * N - (r ** 2 - 2 * m * r + Q ** 2)) == 0)
    ok('a neutral body: e^rho = (1 - 2M/r)^(-1/2), rho the distance between the lines of r and of infinity', sp.simplify((ch + m / r / sp.sqrt(N)).subs(Q, 0) - N.subs(Q, 0) ** sp.Rational(-1, 2)) == 0)
    ok('a charged body: sinh^2 rho = (M^2 - Q^2)/(r^2 - 2Mr + Q^2)', sp.simplify(ch ** 2 - 1 - (m ** 2 - Q ** 2) / (r ** 2 * N)) == 0)
    s = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
    u = [sp.Rational(2, 3), sp.Rational(-1, 3), sp.Rational(2, 3)]
    ns = sum((q * t for q, t in zip(u, s)), sp.zeros(2))
    leaf = sp.cos(c) * sp.eye(2) + sp.I * sp.sin(c) * ns
    ok('cos chi + i sin chi n.sigma is unitary with determinant one: a point of the leaf', sp.simplify(leaf * leaf.H - sp.eye(2)) == sp.zeros(2) and sp.simplify(leaf.det() - 1) == 0)
    boost = sp.simplify(leaf.subs(c, -sp.I * h / 2))
    ok('at chi = -i rho/2 it is cosh(rho/2) + sinh(rho/2) n.sigma, Hermitian', sp.simplify((boost - sp.cosh(h / 2) * sp.eye(2) - sp.sinh(h / 2) * ns).rewrite(sp.exp)) == sp.zeros(2))
    ev = sorted(float(q) for q in np.linalg.eigvalsh(np.array(boost.subs(h, sp.Rational(7, 10)).evalf(), dtype=complex)))
    ok('its square stretches the light rays along n by e^rho and e^-rho', abs(ev[1] ** 2 - math.exp(0.7)) < 1e-12 and abs(ev[0] ** 2 - math.exp(-0.7)) < 1e-12)
    A = np.random.default_rng(1).normal(size=(2, 2, 2)) @ np.array([1, 1j])
    H, K = (A + A.conj().T) / 2, (A - A.conj().T) / 2j
    ok('Re det(H + iK) = det H - det K for Hermitian H, K', abs(np.linalg.det(A).real - np.linalg.det(H).real + np.linalg.det(K).real) < 1e-12)
    al = (np.arange(200000) + 0.5) / 200000 * 2 * np.pi
    d = np.array([0.05, 0.3, 0.8, 1.2, 1.5])
    th = [np.arccos(np.cos(q) * np.cos(al)) for q in d]
    ok('the phase average of F3 at the ray angle d is -P_1/2(-cos 2d)', max(abs(np.mean(np.cos(2 * t) / np.sin(t)) + P(-np.cos(2 * q))) for t, q in zip(th, d)) < 1e-6)
    t = np.array([0.03, 0.3, 1.0, 3.0, 30.0])
    ok('its circular speed is g(t) = (2/pi)[E + t^2 (K - E)]', np.max(np.abs(np.tan(np.arctan(t)) * 2 * np.sin(2 * np.arctan(t)) * dP(-np.cos(2 * np.arctan(t))) - g(t))) < 1e-5)
    ok('g rises from 2/pi to 3/2', abs(g(1e-5) - 2 / math.pi) < 1e-8 and abs(g(1e4) - 1.5) < 1e-7)
    X, h_ = np.concatenate([[0.0], np.geomspace(1e-5, 300, 9000)]), 2.5
    l = 3.5
    nd, nf = 700, 361
    dd, ff = (np.arange(nd) + 0.5) / nd * np.pi / 2, (np.arange(nf) + 0.5) / nf * np.pi
    ww = np.exp(-np.minimum(l * np.tan(dd) / h_, 700)) * np.cos(dd) ** 4 * np.tan(dd) / np.cos(dd) ** 2
    ww /= ww.sum()

    def phi(q):
        z = np.cos(2 * q) * np.cos(2 * dd)[:, None] + np.sin(2 * q) * np.sin(2 * dd)[:, None] * np.cos(ff)[None, :]
        return float((ww[:, None] * P(-z)).sum() / nf)
    worst = max(abs(math.tan(q) * (phi(q + 2e-3) - phi(q - 2e-3)) / 4e-3 - float(rays([l * math.tan(q)], X, dict(d=np.exp(-X / h_) * X), dict(d=1.0), l)[0]) * l / G) for q in (0.4, 0.8, 1.1, 1.3))
    ok('the rays of an exponential disk against direct integration, largest difference %.0e of GM/l' % worst, worst < 2e-3)
    X1, X2, X3, D, L = sp.symbols('X1 X2 X3 D l', positive=True)
    f = -sp.log(1 + ((X1 - D) ** 2 + X2 ** 2 + X3 ** 2) / (4 * L ** 2))
    lap, gr = (sum(k) for k in zip(*[(sp.diff(f, k, 2), sp.diff(f, k) ** 2) for k in (X1, X2, X3)]))
    ok('(1 + |X-D|^2/4l^2)^-2 |dX|^2 has the scalar curvature 6/l^2: the leaf of another galaxy on the same conformal sphere', sp.simplify(-sp.exp(-2 * f) * (4 * lap + 2 * gr) * L ** 2 - 6) == 0)
    rng = np.random.default_rng(3)
    lift = lambda Y: np.concatenate([(1 - (Y ** 2).sum(-1, keepdims=True) / 4) / (1 + (Y ** 2).sum(-1, keepdims=True) / 4), Y / (1 + (Y ** 2).sum(-1, keepdims=True) / 4)], -1)
    e = rng.normal(size=3)
    e /= np.linalg.norm(e)
    Y = lift(np.linspace(0.01, 40, 200)[:, None] * e)[:, 1:]
    ok('great circles through our center are straight lines of the chart', np.abs(Y - (Y @ e)[:, None] * e).max() < 1e-14)
    e = rng.normal(size=(200000, 3))
    Y = np.array([100.0, 0, 0]) + 2 * e / np.linalg.norm(e, axis=1, keepdims=True)
    ok('the hemisphere of a leaf at the distance D fills the half-angle arcsin(2l/D)', abs(np.arccos(Y[:, 0] / np.linalg.norm(Y, axis=1)).max() - math.asin(0.02)) < 1e-6)
    unit = lambda v_: v_ / np.linalg.norm(v_, axis=-1, keepdims=True)
    o, q = unit(rng.normal(size=4)), unit(rng.normal(size=(2000, 4)))                 # an observer and many sources on the bare sphere
    ang = lambda y: np.arccos(np.clip(y @ o, -1, 1))
    way = lambda y: unit(y - (y @ o)[:, None] * o)                                    # the direction in which the lift y is seen from o
    ok('a source is seen in opposite directions at chi and pi - chi, with equal sin chi: equal size and brightness',
       np.abs(way(q) + way(-q)).max() < 1e-12 and np.abs(ang(q) + ang(-q) - np.pi).max() < 1e-12 and np.abs(np.sin(ang(q)) - np.sin(ang(-q))).max() < 1e-12)
    end = np.cos(np.pi) * o + np.sin(np.pi) * way(q)
    ok('light that leaves the observer in any direction is back at its own event, the other lift, after half a great circle', np.abs(end + o).max() < 1e-12)
    one = lambda v_: np.concatenate([np.zeros_like(v_[..., :1]), v_], -1)               # a vector at the center as an imaginary quaternion

    def mul(a_, b_):
        return np.concatenate([a_[..., :1] * b_[..., :1] - (a_[..., 1:] * b_[..., 1:]).sum(-1, keepdims=True),
                               a_[..., :1] * b_[..., 1:] + b_[..., :1] * a_[..., 1:] + np.cross(a_[..., 1:], b_[..., 1:])], -1)
    n_, c_, v_ = unit(rng.normal(size=(500, 3))), rng.uniform(0, np.pi, 500)[:, None], rng.normal(size=(500, 3))
    z_ = np.concatenate([np.cos(c_), np.sin(c_) * n_], -1)
    turned = np.cos(2 * c_) * v_ + np.sin(2 * c_) * np.cross(n_, v_) + (1 - np.cos(2 * c_)) * (n_ * v_).sum(-1, keepdims=True) * n_
    ok('the copies of a frame that the two lanes carry to cos chi + n sin chi differ by the turn 2 chi about n, at both lifts',
       max(np.abs(mul(y, one(v_)) - mul(one(turned), y)).max() for y in (z_, -z_)) < 1e-12)
    sight = np.concatenate([-np.sin(c_), np.cos(c_) * n_], -1)
    k_ = one(np.tile([0.0, 0.0, 1.0], (500, 1)))
    ok('a normal carried from the center by either lane keeps its angle to the line of sight', max(np.abs((y * sight).sum(-1) - n_[:, 2]).max() for y in (mul(z_, k_), mul(k_, z_))) < 1e-12)
    far_, h2 = np.array([7.0, 2.0, -3.0]), 4.0                                          # another center D, and 4 l^2 with l = 1
    anti = lambda y, o_: o_ - h2 * (y - o_) / ((y - o_) ** 2).sum(-1, keepdims=True)
    e_ = np.array([far_ / 2 * (1 + s_ * math.sqrt(1 + 4 * h2 / (far_ @ far_))) for s_ in (-1, 1)])
    ok('the pair D/2 (1 -+ sqrt(1 + 16 l^2/D^2)) is one event for the view at 0 and for the view at D', np.abs(anti(e_, 0 * far_) - e_[::-1]).max() < 1e-12 and np.abs(anti(e_, far_) - e_[::-1]).max() < 1e-12)
    tau_ = 2 * math.asinh(math.sqrt(far_ @ far_) / (2 * math.sqrt(h2)))             # distance of the two views: sinh(tau/2) = D/4l, h2 = 4 l^2
    dir_ = far_ / math.sqrt(far_ @ far_)
    fac_ = lambda y_: (1 + (y_ @ y_) / h2) / (1 + ((y_ - far_) @ (y_ - far_)) / h2)
    ok('its lifts are +-2l e^(+-tau/2) along D, sinh(tau/2) = D/4l, and there the two views read lengths in the ratio e^(+-tau)',
       np.abs(e_[1] - math.sqrt(h2) * math.exp(tau_ / 2) * dir_).max() < 1e-10 and np.abs(e_[0] + math.sqrt(h2) * math.exp(-tau_ / 2) * dir_).max() < 1e-10
       and abs(math.log(fac_(e_[1])) - tau_) < 1e-10 and abs(math.log(fac_(e_[0])) + tau_) < 1e-10)
    y = rng.normal(size=(5000, 3)) * 10
    for _ in range(40):
        y = anti(anti(y, far_), 0 * far_)
    ok('it is the only one: the product of the two antipodal maps moves every other point toward one of its ends', np.abs(y - e_[0]).max() < 1e-12)
    u_ = (np.arange(400000) + 0.5) / 200000 - 1                                       # the cosine of the angle from the normal, even over all directions
    uu = rng.uniform(-1, 1, 400)
    direct = lambda q_, sign: np.abs(sum((sign * -np.exp(1j * np.pi * uu)) ** j_ for j_ in range(q_))) ** 2 / q_ ** 2
    ok('N arrivals with the factor -e^(i pi u): taken with alternating signs they give the share of the plane, taken as they come the share of the axis',
       max(max(np.abs(direct(q_, -1) - share(uu, q_)).max(), np.abs(direct(q_, 1) - axis_share(uu, q_)).max()) for q_ in (1, 2, 3, 6, 11, 40)) < 1e-9)
    outs = lambda q_, v_: np.array([np.abs(sum(np.exp(1j * (np.pi * v_ - 2 * np.pi * j_ / q_) * n_) for n_ in range(q_))) ** 2 / q_ ** 2 for j_ in range(q_)])
    cone = lambda q_, j_: ((2 * j_ / q_ + 1) % 2) - 1                                   # the cone of output j, cos(alpha) = 2j/N modulo 2
    ok('the N outputs of the comparison that has the plane\'s output add to one in every direction, and each receives 1/N of all directions',
       max(np.abs(outs(q_, uu).sum(0) - 1).max() for q_ in (2, 5, 12)) < 1e-9 and max(np.abs(outs(q_, u_).mean(1) - 1 / q_).max() for q_ in (3, 8)) < 1e-9
       and np.abs(outs(7, uu)[0] - share(uu, 7)).max() < 1e-9)
    ok('output j takes everything on its cone cos(alpha) = 2j/N and nothing on the cones of the others',
       all(np.abs(outs(q_, np.array([cone(q_, j_) for j_ in range(q_)])) - np.eye(q_)).max() < 1e-9 for q_ in (2, 5, 6, 9, 20)))
    ok('for even N the output N/2 is the sum of the arrivals as they come: one on the normal in both senses, first zeros at 1 - |u| = 2/N; for N = 2 the two shares add to one',
       all(np.abs(outs(q_, uu)[q_ // 2] - axis_share(uu, q_)).max() < 1e-9 and abs(axis_share(np.array([1.0, -1.0, 1 - 2 / q_, 2 / q_ - 1]), q_) - [1, 1, 0, 0]).max() < 1e-9 for q_ in (2, 6, 20))
       and np.abs(share(uu, 2) + axis_share(uu, 2) - 1).max() < 1e-12)
    ok('for odd N no output has the normal for its cone: the two outermost stand at |u| = 1 - 1/N with the share (N sin(pi/2N))^-2 on the normal, and the plain sum overlaps the plane\'s by 1/N',
       all(abs(max(abs(cone(q_, j_)) for j_ in range(q_)) - (1 - 1 / q_)) < 1e-12 and np.abs(np.sort(outs(q_, np.array([1.0]))[:, 0])[-2:] - 1 / (q_ * math.sin(math.pi / 2 / q_)) ** 2).max() < 1e-9
           and abs(abs(sum((-1) ** n_ for n_ in range(q_))) / q_ - 1 / q_) < 1e-12 for q_ in (3, 5, 9, 21)))
    worst = 0.0
    for _ in range(12):                                                               # with a marker of overlap s: transport of the rays of the joint state round the leaf, both ways
        s_, al, far_ = rng.uniform(-1, 1), rng.uniform(0, np.pi), rng.uniform(0.3, 2.8)
        z0 = unit(rng.normal(size=2) + 1j * rng.normal(size=2))
        w0 = unit(rng.normal(size=2) + 1j * rng.normal(size=2))
        w0 = w0 - (z0.conj() @ w0) * z0
        v0 = np.cos(al) * 1j * z0 + np.sin(al) * unit(w0)                             # a unit tangent at the angle al from the phase direction
        joint = lambda y: np.concatenate([math.sqrt((1 + s_) / 2) * y, math.sqrt((1 - s_) / 2) * np.array([-y[1].conj(), y[0].conj()])])
        def carried(length, sense):
            t_ = np.linspace(0, length, 4001)
            states = [joint(np.cos(q_) * z0 + sense * np.sin(q_) * v0) for q_ in t_]
            c_ = 1.0 + 0j
            for a_, b_ in zip(states[:-1], states[1:]):
                c_ *= (b_.conj() @ a_) / abs(b_.conj() @ a_)
            return c_ * states[-1]
        one_, two_ = carried(far_, 1), carried(np.pi - far_, -1)
        worst = max(worst, abs((one_.conj() @ two_) + np.exp(1j * np.pi * s_ * np.cos(al))))
    ok('with a marker of overlap s the two paths meet with the factor -e^(i pi s u), largest difference %.0e' % worst, worst < 1e-5)
    ok('N arrivals that add leave the share 1/N of all directions, and N = 1 leaves every direction alike',
       max(abs(share(u_, q_).mean() - 1 / q_) for q_ in (1, 2, 3, 5, 12)) < 1e-9 and np.abs(share(u_, 1) - 1).max() < 1e-12)
    twistors(ok)
    leaf_checks(ok, sp)
    p('  %d identities hold' % n)


# ------------------------------------------------------------------------------------------------------------- 2
def sample(p, gals, fc, PPs):
    n = np.array([q['N'] - q['ntrain'] for q in fc])
    boots = np.random.default_rng(1439).integers(0, len(fc), (4000, len(fc)))
    sq = lambda f: np.array([np.sum((f(q) - q['V'])[q['ntrain']:] ** 2) for q in fc])
    grid = np.arange(30, 151, 2.5)
    p('\n2. withheld outer speeds of %d galaxies (%d speeds), H0 = 70 km/s/Mpc, k = 9' % (len(fc), n.sum()))
    for u, PP in PPs.items():
        a, e = ER.errors(lambda q: law(q, PP), gals, fc), ER.errors(lambda q: ER.empirical(q, PP), gals, fc)
        s, t = sq(lambda q: law(q, PP)), sq(lambda q: ER.empirical(q, PP))
        q_ = np.sqrt(s[boots].sum(1) / t[boots].sum(1))
        H = np.array([sq(lambda q: law(q, PP, h0=h)) for h in grid])
        best = grid[np.argmin(np.array([x[boots].sum(1) for x in H]), 0)]
        off = np.array([np.mean(np.log10(law(q, PP)[q['ntrain']:] / q['V'][q['ntrain']:])) for q in fc])
        lm = np.array([math.log10(sum(PP[q['name']][2].values())) for q in fc])
        sd = lm - np.array([math.log10(2 * math.pi * q['Rd'] ** 2) for q in fc])
        p('  stellar ratio %.1f: outer %.2f, inner %.2f, all radii of 175 galaxies %.2f km/s; empirical relation %.2f, %.2f, %.2f' % ((u,) + a + e))
        p('      ratio of the outer errors %.3f, 95%% %.3f to %.3f; better in %d of %d; H0 returned %.1f, 95%% %.0f to %.0f'
          % ((math.sqrt(s.sum() / t.sum()),) + tuple(np.percentile(q_, [2.5, 97.5])) + (int(np.sum(s < t)), len(fc), grid[int(np.argmin(H.sum(1)))]) + tuple(np.percentile(best, [2.5, 97.5]))))
        p('      mean log10(law/observed) %+.3f, scatter %.3f dex; slope with log mass %+.3f, with log surface density %+.3f' % (off.mean(), off.std(), np.polyfit(lm, off, 1)[0], np.polyfit(sd, off, 1)[0]))
    return sq, boots


# ------------------------------------------------------------------------------------------------------------- 3, 4
def own(star, R, k=K3, f=3):
    d, K = HN.visible(star), HN.K
    m = d[0][0] + d[1][0] + HN.BULGE
    l = ER.radius(m, H70, k)
    X = np.concatenate([[0.0], np.geomspace(1e-4, 300, 6000)])
    S = {i: np.exp(-X / h) * X for i, (_, h, _) in enumerate(d)}
    S['bulge'] = np.exp(-X / 0.05) * X
    return (rays if f == 3 else ER.rays)(R, X, S, {0: d[0][0], 1: d[1][0], 'bulge': HN.BULGE}, l), m, l


RL = 1 / ((1 / 50.0 - 1 / 300.0) / math.log(6.0))                                    # the radius of the mean of 1/R, uniform in log R


def far(m, k=K3, f=3, h0=H70, x=1.0):
    gm = G * np.asarray(m, float)
    l = np.sqrt(k * gm / (C * h0 / 1000.0))
    return np.sqrt(gm / RL + gm / l * (x * g(RL / l) if f == 3 else 2 / math.pi))


def wide(PP, lm, k=K3, width=0.2):
    """extent() of the SPARC galaxies within 0.2 dex of a mass, each on its own leaf: 16, 50 and 84 percent, and their number."""
    q = [(R, S, Mc) for R, S, Mc, _ in PP.values() if Mc and abs(math.log10(sum(Mc.values())) - lm) < width]
    return tuple(np.percentile([extent(R, S, Mc, ER.radius(sum(Mc.values()), H70, k)) for R, S, Mc in q], [16, 50, 84])) + (len(q),)


def far_empirical(m):
    gm = G * m
    return math.sqrt(gm / RL * float(M.nu_rar(np.array([gm / RL ** 2 * SI / 1.2e-10]))[0]))


def outside(p, data, sq, boots, fc, PP):
    E = M.eilers(data)
    at = (5.3, 8.122, 15.2, 21.2)
    at_ = lambda y: np.round(np.interp(at, E['R'], y)).astype(int)
    rms = lambda v: math.sqrt(np.mean((v - E['V']) ** 2))
    p('\n3. our own galaxy, H0 = 70, k = 9: speeds at %s kpc; observed %s' % (', '.join('%g' % q for q in at), at_(E['V'])))
    grid, ret = {3: np.arange(3, 40, 0.05), 0: np.arange(1, 12, 0.02)}, {3: [], 0: []}
    for star in (38.0, 34.0, 42.0):
        vn = ER.own(star, E['R'])[2]
        vr, m, l = own(star, E['R'])
        emp = np.sqrt(vn * M.nu_rar(vn / E['R'] * SI / 1.2e-10))
        p('  stars %.0f Msun/pc^2: M_b = %.2e Msun, l = %.2f kpc; visible %s, rays %s, together %s, rms %.1f km/s; empirical relation %s, rms %.1f'
          % (star, m, l, at_(np.sqrt(vn)), at_(np.sqrt(vr)), at_(np.sqrt(vn + vr)), rms(np.sqrt(vn + vr)), at_(emp), rms(emp)))
        for f in (3, 0):
            ks = grid[f]
            e = [rms(np.sqrt(vn + own(star, E['R'], k, f)[0])) for k in ks]
            ret[f].append(ks[int(np.argmin(e))])
    p('   weak lensing, 50 to 300 kpc (statistical errors; 0.1 dex in the stellar mass moves a speed by 6 percent):')
    for lm, v, e in ER.LENSING:
        a, b = float(far(10 ** lm)), far_empirical(10 ** lm)
        p('     M_b = %.2e Msun: measured %.0f +- %.0f; the law %.0f (%+.0f%%); empirical relation %.0f (%+.0f%%)' % (10 ** lm, v, e, a, 100 * (a / v - 1), b, 100 * (b / v - 1)))
    p('     with the lens galaxies as wide as the SPARC galaxies of their mass:')
    for lm, v, e in ER.LENSING:
        q = wide(PP, lm)
        a, lo, hi = (float(far(10 ** lm, x=y)) for y in (q[1], q[0], q[2]))
        p('     M_b = %.2e Msun: factor %.2f (%d galaxies, %.2f to %.2f); the law %.0f (%+.0f%%), %.0f to %.0f' % (10 ** lm, q[1], q[3], q[0], q[2], a, 100 * (a / v - 1), lo, hi))
    chi = lambda k, f: sum(((v - float(far(10 ** lm, k, f))) / e) ** 2 for lm, v, e in ER.LENSING)
    chiw = lambda k: sum(((v - float(far(10 ** lm, k, x=wide(PP, lm, k)[1]))) / e) ** 2 for lm, v, e in ER.LENSING)
    p('     chi^2 of the four: the law %.1f for points and %.1f for wide galaxies, empirical relation %.1f; F0 with k = 4 %.1f' % (chi(K3, 3), chiw(K3), sum(((v - far_empirical(10 ** lm)) / e) ** 2 for lm, v, e in ER.LENSING), chi(K0, 0)))
    p('\n4. the constant k in c H0 = k G M_b/l^2 at H0 = 70 that each returns (k scales with H0)')
    out = {}
    for f, ks in ((3, np.arange(4, 24.1, 0.25)), (0, np.arange(1, 9.01, 0.1))):
        H = np.array([sq(lambda q: law(q, PP, k=k, f=f)) for k in ks])
        b = ks[np.argmin(np.array([x[boots].sum(1) for x in H]), 0)]
        i = int(np.argmin(H.sum(1)))
        c = np.array([chi(k, f) for k in grid[f]])
        good = grid[f][c < c.min() + 1]
        out[f] = [(ks[i],) + tuple(np.percentile(b, [2.5, 97.5])), (grid[f][int(np.argmin(c))], grid[f][int(np.argmin(c))] - 2 * (grid[f][int(np.argmin(c))] - good[0]), grid[f][int(np.argmin(c))] + 2 * (good[-1] - grid[f][int(np.argmin(c))])),
                  (ret[f][0],) + tuple(sorted(ret[f][1:]))]
        p('  F%d: SPARC, stellar ratio 0.5: %.2f (95%% %.2f to %.2f), least outer error %.2f km/s; weak lensing %.2f (two errors %.2f to %.2f), chi^2 %.1f; our galaxy %.2f (%.2f to %.2f for 34 to 42 Msun/pc^2 of stars)'
          % ((f,) + out[f][0] + (math.sqrt(H[i].sum() / sum(q['N'] - q['ntrain'] for q in fc)),) + out[f][1] + (c.min(),) + out[f][2]))
    c, ks = np.array([chiw(k) for k in np.arange(4, 14.01, 0.1)]), np.arange(4, 14.01, 0.1)
    i, good = int(np.argmin(c)), ks[c < c.min() + 1]
    out['wide'] = (ks[i], ks[i] - 2 * (ks[i] - good[0]), ks[i] + 2 * (good[-1] - ks[i]))
    p('  F3, weak lensing with the lens galaxies as wide as the SPARC galaxies of their mass: %.1f (two errors %.1f to %.1f), chi^2 %.1f; H0 with k = 9: %.0f (%.0f to %.0f)'
      % (out['wide'] + (c.min(), 630 / ks[i], 630 / out['wide'][2], 630 / out['wide'][1])))
    p('  with k = 9 they return H0 = %s; far out V^4 = G M_b c H0/4, a0 = %.2e m/s^2' % (', '.join('%.0f (%.0f to %.0f)' % (70 * 9 / q[0], 70 * 9 / q[2], 70 * 9 / q[1]) for q in out[3]), C * 0.07 * SI / 4))
    return E, out


# ------------------------------------------------------------------------------------------------------------- 5
def places(p, m=6.03e10):
    L, li, rs = C / H70 * 1e3, math.sqrt(G * m / (C * 0.07)), 2 * G * m / C ** 2
    p('\n5. where galaxies stand: M_b = %.2e Msun, l = %.2f kpc, l_i = l/3 = %.2f kpc, c/H0 = %.2f Gpc, r_s = %.0f AU' % (m, 3 * li, li, L / 1e6, rs * 1e3 * 206264.8))
    for z in ((1 - 2e3 * 100 / L) ** -0.5 - 1, 0.1, 0.5, 1.0, 2.0, 10.0):
        q = math.log(1 + z)
        D = L * math.exp(-q) * math.sinh(q)
        p('  z = %-7.4g  active-space distance %.3f  apparent (angular-diameter) distance %7.0f Mpc  angle delta %5.1f deg  on the leaf %.3g pc = %.0f AU from the antipode'
          % (z, q, D / 1e3, math.degrees(math.atan(math.sinh(q))), li ** 2 / D * 1e3, li ** 2 / D * 1e3 * 206264.8))
    D = 1e5
    p('  a disk 15 kpc in radius at 100 Mpc: %.2f arcminutes; its image on our leaf %.1f AU across' % (math.degrees(15 / D) * 60, 30 * (li / D) ** 2 * 1e3 * 206264.8))
    p('  a clock at %.3f pc from the center: redshift %.2g with the whole galaxy as one body, %.2g with a black hole of 4.3e6 Msun alone' % (li ** 2 / D * 1e3, rs * D / li ** 2 / 2, rs * D / li ** 2 / 2 * 4.3e6 / m))
    p('  the microwave background at z = 6.34 by the law of Tolman: %.1f K' % (2.7255 * 7.34))
    p('  half a great circle of the leaf: %.0f thousand light years' % (math.pi * 3 * li * 3.2616))


def local(p, PP, m=6.03e10):
    l, top = ER.radius(m, H70, K3), (C * 0.07 * SI / 4 / 1.2e-10) ** 0.25
    at = np.array([30.0, 50.0, 100.0])
    sp_ = {s: np.sqrt(ER.own(s, at)[2] + own(s, at)[0]) for s in (38.0, 34.0, 42.0)}
    p('\n6. our galaxy farther out: %s km/s at 30, 50, 100 kpc (%s with stars of 34, %s with stars of 42 Msun/pc^2); a point of the same mass: %s'
      % (tuple(', '.join('%.0f' % q for q in sp_[s]) for s in (38.0, 34.0, 42.0)) + (', '.join('%.0f' % math.sqrt(G * m / q + G * m / l * float(g(q / l))) for q in at),)))
    p('   every leaf has M_b/l^2 = %.0f Msun/pc^2; far out a point turns %.3f times as fast as the empirical relation says, whatever its mass' % (C * 0.07 / (9 * G) / 1e6, top))
    X = np.concatenate([[0.0], np.geomspace(1e-4, 200, 8000)])
    p('   an exponential disk of the scale h: V^4 far out = f^2 G M_b c H0/4 with f = %s'
      % ', '.join('%.2f at h/l = %g' % (extent(X, {0: np.exp(-X / h) * X}, {0: 1.0}, 1.0), h) for h in (0.1, 0.2, 0.5, 1.0)))
    q = [(math.log10(sum(Mc.values())), math.sqrt(extent(R, S, Mc, ER.radius(sum(Mc.values()), H70, K3)))) for R, S, Mc, _ in PP.values() if Mc]
    a, b = np.array(q).T
    for lo, hi in ((8.0, 10.2), (10.2, 12.0)):
        s = (a >= lo) & (a < hi)
        p('   SPARC, log M_b %.1f to %.1f, %d galaxies: far speed over the empirical relation %.2f, 10 to 90 percent %.2f to %.2f' % ((lo, hi, s.sum(), top * np.median(b[s])) + tuple(top * np.percentile(b[s], [10, 90]))))
    AU, GMs, kpc = 1.495978707e11, 1.32712440018e20, 3.0856775814913673e19
    L, Me = l * kpc, 5.9722e24
    p('   the Solar System on this leaf: 2GM/l^2 of the Sun %.2e m/s^2, 9GM/l^2 %.2e; Kepler\'s third law changed by %.1e at the Earth, %.1e at Neptune'
      % (2 * GMs / L ** 2, 9 * GMs / L ** 2, 2 * (AU / L) ** 2, 2 * (30.07 * AU / L) ** 2))
    p('   Mercury regresses %.1e rad per orbit; constant attraction of Sun and Earth %.1f kN, %.1f kN along the geodesic; wide binaries %.1e at 10 kAU, %.1e at 30 kAU; coupling of the pair %.1e'
      % (3 * math.pi * (0.387098 * AU / L) ** 2, 2 * GMs * Me / L ** 2 / 1e3, 1.5 * GMs * Me / L ** 2 / 1e3, 2 * (1e4 * AU / L) ** 2, 2 * (3e4 * AU / L) ** 2, (AU / L) ** 2))


def latitude(ra, dec):
    """Galactic latitude in degrees of a position of the equinox 2000; the pole is at 192.85948, +27.12825."""
    a, d, a0, d0 = map(math.radians, (ra, dec, 192.85948, 27.12825))
    return math.degrees(math.asin(math.sin(d) * math.sin(d0) + math.cos(d) * math.cos(d0) * math.cos(a - a0)))


def views(p, gals, m=6.03e10):
    li = math.sqrt(G * m / (C * 0.07))
    l, c0 = 3 * li, math.atan(8.122 / (3 * li))
    p('\n7. other galaxies as other views of one leaf')
    p('  if light only ran around the bare leaf: the galactic center at %.1f and, in the opposite direction, at %.1f deg along the leaf, the second %.0f thousand years older; our own place in every direction, %.0f thousand light years away'
      % (math.degrees(c0), 180 - math.degrees(c0), (math.pi - 2 * c0) * l * 3.2616, math.pi * l * 3.2616))
    for D in (1e3, 1e4, 1e5, 1e6):
        p('  a galaxy at %4g Mpc: the lanes have turned by one full turn less %.3g arcsec; the event shared with it is %.2g pc from either center (%.2g pc with the chart true to scale near us)'
          % (D / 1e3, 2 * li ** 2 / D / l * 206264.8, li ** 2 / D * 1e3, 4 * l * l / D * 1e3))
    for name, ra, dec, i, src in (('NGC 4565', 189.0866, 25.9877, 87.5, 'Zschaechner et al. 2012'), ('NGC 253', 11.8880, -25.2882, 76.0, 'Lucero et al. 2015')):
        b = latitude(ra, dec)
        p('  %s: galactic latitude %+.1f deg; one phase for all galaxies would tilt it by %.1f deg; measured %.1f deg (%s)' % (name, b, 90 - abs(b), i, src))
    mb = np.array([q['Mb'] for q in gals if q['calib']])
    p('  the visible masses of the %d galaxies with a flat speed run from %.2g to %.2g Msun, a factor of %.0f' % (len(mb), mb.min(), mb.max(), mb.max() / mb.min()))


def axis_share(u, n):
    """The same arrivals taken as they come: bright along the normal, in both senses."""
    c = np.cos(np.pi / 2 * np.asarray(u, float))
    near = np.abs(c) < 1e-12
    return np.where(near, 1.0, (np.sin(n * np.pi / 2 * (1 + np.asarray(u, float))) / (n * np.where(near, 1.0, c))) ** 2)


def axis(p, m=6.03e10):
    l = ER.radius(m, H70, K3)
    cap = lambda n: math.degrees(math.acos(1 - 2 / n))
    p('\n9. the axis: the outputs of N arrivals stand on the cones cos(alpha) = 2j/N; the outermost stand about the normal')
    p('  even N, the output on the normal: first zero at 1 - cos(alpha) = 2/N: %s' % '; '.join('N = %g: %.1f deg' % (n, cap(n)) for n in (4, 6, 10, 20, 60)))
    p('  odd N, the two outermost outputs: on the cone at arccos(1 - 1/N), the largest out to arccos(1 - 2/N), share on the normal (N sin(pi/2N))^-2: %s'
      % '; '.join('N = %d: %.1f deg, %.1f deg, %.3f' % (n, math.degrees(math.acos(1 - 1 / n)), cap(n), 1 / (n * math.sin(math.pi / 2 / n)) ** 2) for n in (3, 5, 9, 21)))
    p('  the plane output of the same N fills |cos(alpha)| < 2/N: %s' % '; '.join('N = %d: %.1f deg from the plane' % (n, math.degrees(math.asin(2 / n))) for n in (5, 10, 20, 60)))
    p('  the axis of our galaxy as a closed line: %.1f kpc; the phase error of a path of length s along the normal is s/l: %s' % (math.pi * l, '; '.join('%g kpc: %.2f' % (q, q / l) for q in (1.0, 8.6, 12.5, 46.0, 146.0))))
    p('  measured (Tate et al. 2026): the jets of 25 double radio sources in spirals fit an even spread within 30 deg of the pole that ends at 60 deg; the one jet outside belongs to the smallest source, 12.5 kpc long')
    p('  measured (Kinney et al. 2000): the jets of Seyfert nuclei, at most 8.6 kpc long, are compatible with random directions (67 to 81%); in the plane only is rejected (0.8%)')


def offplane(p):
    """The law of galaxies off the plane near the Sun, and the space of views (Paper III, Sections 3 and 6)."""
    p('\n10. off the plane, at 1.1 kpc and 8 kpc from the center, in Msun/pc^2: the gradient of the rays pushes away, the leaf returns as much to a star that turns with the rays\' part of the speed')
    h, R = HN.ZT, HN.R0
    for star in (34.0, 38.0, 42.0):
        v2, mb, l = own(star, np.array([R]))
        d = HN.visible(star)
        v_vis, kz = HN.flat_space(d)
        unit = math.tan(h / l) / l / (2 * math.pi * G) / 1e6
        push, back = float(v2[0]) * unit, (v_vis ** 2) * unit
        p('  stars %.0f: rays\' gradient %.1f, returned by the leaf %+.1f; the pull is that of the visible matter, %.1f (%+.1f errors of 68 +- 4); if the visible part of the speed felt the leaf too, %+.1f more: %.1f (%+.1f)'
          % (star, -push, push, kz, (kz - 68) / 4, back, kz + back, (kz + back - 68) / 4))
    p('  the phase circle through the Sun leans from the normal by arctan(R/l) = %.1f deg' % math.degrees(math.atan(R / own(38.0, np.array([R]))[2])))


def twistors(ok):
    """Views with a normal as the positive lines of C^(2,2), a pair (pi, omega) of quaternions with i acting from the right."""
    mul = lambda a, b: np.array([a[0] * b[0] - a[1:] @ b[1:], *(a[0] * b[1:] + b[0] * a[1:] + np.cross(a[1:], b[1:]))])
    con = lambda a: a * np.array([1, -1, -1, -1])
    inv = lambda a: con(a) / (a @ a)
    I, J = np.array([0, 1.0, 0, 0]), np.array([0, 0, 1.0, 0])
    form = lambda Z, W: complex(*(mul(con(Z[0]), W[1]) + mul(con(Z[1]), W[0]))[:2])
    view = lambda D, l, s: (s, mul(np.r_[2 * l, -D], s))
    normal = lambda s: -mul(mul(s, I), inv(s))
    turn = lambda k, v: mul(mul(k, v), inv(k))
    rng, e1, e2, e3, e4 = np.random.default_rng(7), 0.0, 0.0, 0.0, 0.0
    for _ in range(500):
        D, D2, X = rng.normal(size=(3, 3)) * 3
        l, l2 = rng.uniform(0.3, 3, 2)
        s = rng.normal(size=4)
        e = view(D, l, s)
        w = mul(e[1], inv(e[0]))
        e1 = max(e1, abs(form(e, e) - 4 * l * (s @ s)), abs(w[0] / 2 - l), np.abs(w[1:] + D).max())
        k = np.r_[2 * l, X - D]
        r = mul(mul(k, s), J)
        z = (r, -mul(np.r_[0, X], r))
        e2 = max(e2, abs(form(e, z)) / (k @ k) / (s @ s), abs(form(z, z)) / (r @ r), np.abs(turn(r, I) - turn(k, normal(s))).max())
        # the lane carried to X in the stereographic chart: the left-invariant field with the value u at the center
        q0 = np.r_[2 * l, X - D] / np.linalg.norm(k)                                   # half the turn: q0^2 is the point of the unit sphere over X
        q, u, t = mul(q0, q0), normal(s), 1e-6
        chart = lambda y: 2 * y[1:] / (1 + y[0])
        f = lambda t: chart(mul(q, np.r_[math.cos(t), math.sin(t) * u[1:]]))
        v = f(t) - f(-t)
        e3 = max(e3, np.abs(v / np.linalg.norm(v) - turn(k, u)[1:]).max())
        k2 = np.r_[2 * (l + l2), D2 - D]
        T, n = view(D2, l2, mul(mul(k2, s), J)), np.r_[0, D2 - D] / np.linalg.norm(D2 - D)
        e4 = max(e4, abs(form(e, T)) / (k2 @ k2) / (s @ s), abs(normal(T[0]) @ n + normal(s) @ n))
    ok('a view (center, radius, normal) is one positive line of C^(2,2), and comes back from it', e1 < 1e-10)
    ok('the null line orthogonal to it over X has the normal turned about the line of sight by chi', e2 < 1e-10)
    ok('that is the normal as one lane carries it to X, in the stereographic chart', e3 < 1e-6)
    ok('of the views at D\' one is orthogonal to it, and its normal makes the same angle with the line of sight', e4 < 1e-10)
    # the algebra of all views: X = [[a, -w^dagger J], [w, B0 - a/3]] on C^4 with K = diag(-1, J)
    Jm, K = np.diag([1.0, 1.0, -1.0]), np.diag([-1.0, 1.0, 1.0, -1.0])
    cx = lambda *sh: rng.normal(size=sh) + 1j * rng.normal(size=sh)
    def count(extra):
        rows = []
        for i_ in range(4):
            for j_ in range(4):
                for c_ in (1, 1j):
                    M_ = np.zeros((4, 4), complex)
                    M_[i_, j_] = c_
                    R_ = M_.conj().T @ K - K @ M_
                    rows.append(np.concatenate([R_.real.ravel(), R_.imag.ravel(), [np.trace(M_).real, np.trace(M_).imag]] + extra(M_)))
        return 32 - int((np.linalg.svd(np.array(rows).T, compute_uv=False) > 1e-10).sum())
    dims = (count(lambda M_: []), count(lambda M_: [M_[1:, 0].real, M_[1:, 0].imag]), count(lambda M_: [M_[1:, 0].real, M_[1:, 0].imag, [M_[0, 0].real, M_[0, 0].imag]]))
    ok('the Hermitian traceless matrices of C^(2,2) are 15 = 8 (active space) + 1 (phase) + 6 (its vectors)', dims == (15, 9, 8))
    qmul = lambda x, y, e_: (x[0] * y[0] + e_ * x[1] * np.conj(y[1]), x[0] * y[1] + x[1] * np.conj(y[0]))      # c + d j, j^2 = e_, j c = conj(c) j
    qn = lambda x, e_: abs(x[0]) ** 2 - e_ * abs(x[1]) ** 2
    def fdet(S_, d_, e_):                                                                                    # Freudenthal's determinant; j-parts t12 = d3, t23 = d1, t31 = d2
        z12, z23, z31 = (S_[0, 1], d_[2]), (S_[1, 2], d_[0]), (S_[2, 0], d_[1])
        return ((S_[0, 0] * S_[1, 1] * S_[2, 2]).real - S_[0, 0].real * qn(z23, e_) - S_[1, 1].real * qn(z31, e_) - S_[2, 2].real * qn(z12, e_)
                + 2 * qmul(qmul(z12, z23, e_), z31, e_)[0].real)
    e5 = e6 = e7 = 0.0
    for _ in range(200):
        S_ = cx(3, 3)
        S_ = S_ + S_.conj().T
        H_ = Jm @ S_
        a_ = np.trace(H_).real / 2
        B0, w_ = H_ - 2 * a_ / 3 * np.eye(3), cx(3)
        X_ = np.zeros((4, 4), complex)
        X_[0, 0], X_[0, 1:], X_[1:, 0], X_[1:, 1:] = a_, -(w_.conj() @ Jm), w_, B0 - a_ / 3 * np.eye(3)
        cube = np.trace(X_ @ X_ @ X_).real / 3
        e5 = max(e5, np.abs(X_.conj().T @ K - K @ X_).max(), abs(np.trace(X_)), abs(cube - (np.linalg.det(H_) - w_.conj() @ Jm @ H_ @ w_).real) / (1 + abs(cube)))
        e6 = max(e6, abs(cube + fdet(S_, w_.conj(), 1)) / (1 + abs(cube)), abs(fdet(S_, w_.conj(), -1) - (np.linalg.det(S_) - w_.conj() @ S_ @ w_).real) / (1 + abs(cube)))
        D, l, s = rng.normal(size=3) * 2, rng.uniform(0.3, 3), rng.normal(size=4)
        hq = lambda Z, W: mul(con(Z[0]), W[1]) + mul(con(Z[1]), W[0])
        e = view(D, l, s)
        ej = (mul(e[0], J), mul(e[1], J))
        q = np.r_[0, rng.normal(size=3)]
        de = (mul(e[0], q), mul(e[1], q))                                                                    # a turn of the normal
        c0, c1 = form(e, de) / form(e, e), form(ej, de) / form(ej, ej)
        left = [de[k_] - mul(e[k_], np.r_[c0.real, c0.imag, 0, 0]) - mul(ej[k_], np.r_[c1.real, c1.imag, 0, 0]) for k_ in (0, 1)]
        de = (np.zeros(4), mul(np.r_[2 * rng.normal(), rng.normal(size=3)], s))                              # a move of the center and the radius
        perp = [de[k_] - mul(e[k_], hq(e, de) / hq(e, e)[0]) for k_ in (0, 1)]
        e7 = max(e7, abs(form(e, ej)), abs(form(ej, ej) - form(e, e)), np.abs(left).max(), np.abs(hq(e, perp)).max())
    ok('its cubic is tr X^3/3 = det H - <w, J H w>, H = B0 + 2a/3', e5 < 1e-10)
    ok('that is minus the determinant of the Hermitian 3 x 3 matrix J H with the further parts conj(w) j, j^2 = +1 (j^2 = -1: the other sign)', e6 < 1e-10)
    ok('a turn of the normal moves the view along e j alone; a move of center and radius moves it in the complement of e and e j', e7 < 1e-9)
    e8 = 0.0
    for _ in range(300):
        D, l, s = rng.normal(size=3) * 2, rng.uniform(0.3, 3), rng.normal(size=4)
        e = view(D, l, s)
        ej = (mul(e[0], J), mul(e[1], J))
        D2, l2 = rng.normal(size=3) * 3, rng.uniform(0.3, 3)
        T = view(D2, l2, mul(mul(np.r_[2 * (l + l2), D2 - D], s), J))                     # the reference of this active space with the center D2 and the radius l2
        ch = 1 + ((D - D2) @ (D - D2) + 4 * (l - l2) ** 2) / (8 * l * l2)                # cosh of the distance of the two views
        e8 = max(e8, abs(form(e, T)), abs(abs(form(ej, T)) ** 2 / (form(ej, ej).real * form(T, T).real) - (ch + 1) / 2) / ch)
    ok('a reference of an active space stands from the reference e j at half its distance in the space of views', e8 < 1e-10)



def leaf_checks(ok, sp):
    """The rays off the plane (Proposition prop:offplane) and one function for all leaves (Proposition prop:oneleaf)."""
    from scipy.integrate import solve_ivp
    rng = np.random.default_rng(21)
    w = 0.0
    for _ in range(2000):                                                              # (a) the ray of a point of the image, l = 1
        R, Z, ph = rng.uniform(0.05, 20), rng.uniform(-15, 15), rng.uniform(0, 2 * math.pi)
        z = np.array([1 + 1j * Z, R * np.exp(1j * ph)])
        z0 = np.array([1.0, R / math.sqrt(1 + Z * Z) * np.exp(1j * (ph - math.atan(Z)))])
        w = max(w, 1 - abs(np.vdot(z0, z)) / math.sqrt(np.vdot(z, z).real * np.vdot(z0, z0).real))
    ok('the lift of the image point (R, phi, Z) has the ray of the plane\'s point at R l/sqrt(l^2 + Z^2), phi - arctan(Z/l)', w < 1e-12)
    w = 0.0
    for _ in range(2000):                                                              # (b) the phase rotation carries the plane to the plane Z = l tan(theta)
        R, ph, th = rng.uniform(0.05, 20), rng.uniform(0, 2 * math.pi), rng.uniform(-1.4, 1.4)
        z = np.exp(1j * th) * np.array([1.0, R * np.exp(1j * ph)])
        z = z / z[0].real
        w = max(w, abs(z[0].imag - math.tan(th)), abs(abs(z[1]) - R / math.cos(th)) / R)
    ok('the phase rotation by theta carries the plane of the disk to the plane Z = l tan(theta), with the radii stretched by 1/cos(theta)', w < 1e-10)
    pot = lambda d_: float(P(-math.cos(2 * d_)))                                       # the rays' potential of a central body, in G M/l
    dpot = lambda d_: (pot(d_ + 1e-6) - pot(d_ - 1e-6)) / 2e-6
    w = 0.0
    for _ in range(200):                                                               # (c) the push of the gradient along the normal of the leaf
        chi, s_ = rng.uniform(0.1, 1.4), rng.uniform(0.01, 1.2)
        d_ = lambda q_: math.asin(math.sin(chi) * math.cos(q_))
        push = -(pot(d_(s_ + 1e-6)) - pot(d_(s_ - 1e-6))) / 2e-6
        w = max(w, abs(push / (math.tan(d_(s_)) * dpot(d_(s_)) * math.tan(s_)) - 1), abs(math.tan(d_(s_)) - math.tan(chi) / math.sqrt(1 + (1 + math.tan(chi) ** 2) * math.tan(s_) ** 2)))
    ok('the rays push away from the plane with V_rays^2(R_e) tan(h/l)/l, with Z = sqrt(l^2 + R^2) tan(h/l)', w < 1e-6)

    def rhs(t, y):                                                                     # a star on the unit leaf in the potential pot(d), cos d = |z1|
        z, v = y[:4], y[4:]
        c_ = math.hypot(z[0], z[1])
        d_ = math.acos(min(1.0, c_))
        gr = np.zeros(4)
        gr[:2] = -dpot(d_) / math.sin(d_) * z[:2] / c_
        gr = gr - (gr @ z) * z
        return np.r_[v, -gr - (v @ v) * z]
    w = [0.0, 0.0, 0.0]
    for chi in (0.3, 0.66, 1.0):
        v0 = math.sqrt(math.tan(chi) * dpot(chi))
        for th in (0.1, 0.4, 0.9):
            f_ = complex(math.cos(th), math.sin(th))
            a_, b_, c_ = f_ * math.cos(chi), f_ * math.sin(chi), f_ * 1j * v0
            T_ = 3 * 2 * math.pi * math.sin(chi) / v0
            sol = solve_ivp(rhs, (0, T_), [a_.real, a_.imag, b_.real, b_.imag, 0.0, 0.0, c_.real, c_.imag], rtol=1e-11, atol=1e-13, dense_output=True)
            Y = sol.sol(np.linspace(0, T_, 400))
            w = [max(w[0], np.abs(Y[1] / Y[0] - math.tan(th)).max()), max(w[1], np.abs(np.hypot(Y[2], Y[3]) / Y[0] - math.tan(chi) / math.cos(th)).max()), max(w[2], np.abs(np.sqrt((Y[4:] ** 2).sum(0)) - v0).max())]
    ok('a circular orbit of the rays, carried by the phase rotation, stays at its height, radius and speed for three turns (integrated on the leaf)', max(w) < 1e-8)
    x0, x1, x2, x3, r, a, k = sp.symbols('x0 x1 x2 x3 r a k', positive=True)
    rho = sp.sqrt(x1 ** 2 + x2 ** 2 + x3 ** 2)
    fn = x0 ** 2 / rho - rho
    ok('s^2/rho - rho is harmonic on R^4 off the line, and it is |X| cos 2chi/sin chi', sp.simplify(sum(sp.diff(fn, q, 2) for q in (x0, x1, x2, x3))) == 0
       and abs(float((fn - sp.sqrt(x0 ** 2 + rho ** 2) * (2 * x0 ** 2 / (x0 ** 2 + rho ** 2) - 1) / (rho / sp.sqrt(x0 ** 2 + rho ** 2))).subs({x0: 0.7, x1: 0.3, x2: 1.1, x3: 0.4}))) < 1e-12)
    ok('u(r) F with a kernel F of weight k is harmonic for u = r^k and r^-(k+2): G M = A l^(k+1) or B l^-(k+1), and V^(2+2/k) ~ M',
       sp.simplify((sp.diff(r ** a, r, 2) + 3 * sp.diff(r ** a, r) / r - k * (k + 2) * r ** a / r ** 2) / r ** (a - 2) - (a - k) * (a + k + 2)) == 0)
    ok('near the center the rays of a compact body are an isothermal sphere, g(0) = 2/pi; where ellipticals are rare there are m - 1 lenticulars to each',
       abs(float(g(1e-7)) - 2 / math.pi) < 1e-9 and abs((1 - 1e-7 - (1 - 1e-7) ** 4.5) / 1e-7 - 3.5) < 1e-5)


def share(u, n):
    """Paper III, Proposition 14(d): what is left in the direction at the cosine u from the normal when n arrivals add."""
    s = np.sin(np.pi / 2 * u)
    near = np.abs(s) < 1e-12
    return np.where(near, 1.0, (np.sin(n * np.pi / 2 * u) / (n * np.where(near, 1.0, s))) ** 2)


# Shares of ellipticals, lenticulars and spirals with their errors, by the logarithm of the local density in galaxies per square Mpc, as tabulated
# in Dressler et al. (1997): the 55 nearby clusters of Dressler (1980), data for Figure 1, and ten clusters at 0.36 < z < 0.57, data for Figure 4.
NEAR = np.array([[-.05, .000, .000, .460, .148, .540, .148], [.15, .110, .039, .289, .053, .601, .059], [.35, .090, .021, .320, .032, .589, .034], [.55, .119, .016, .346, .023, .535, .025],
                 [.75, .133, .014, .348, .020, .519, .021], [.95, .177, .014, .391, .018, .432, .019], [1.15, .182, .014, .425, .018, .392, .018], [1.35, .196, .015, .443, .019, .361, .018],
                 [1.55, .225, .018, .473, .021, .302, .020], [1.75, .287, .024, .454, .026, .259, .023], [1.95, .376, .033, .448, .034, .176, .026], [2.15, .398, .050, .521, .051, .081, .028],
                 [2.35, .360, .096, .561, .100, .079, .055], [2.55, .500, .134, .429, .132, .071, .069]])
DEEP = np.array([[1.35, .437, .159, .137, .090, .426, .186], [1.55, .355, .100, .238, .087, .407, .126], [1.75, .334, .054, .138, .039, .528, .061], [1.95, .318, .036, .184, .030, .498, .041],
                 [2.15, .370, .033, .182, .026, .448, .036], [2.35, .478, .041, .216, .033, .305, .041], [2.55, .485, .055, .184, .041, .331, .055], [2.75, .770, .084, .230, .084, .000, .000]])
chain = lambda m: lambda q: (q, 1 - q - (1 - q) ** m, (1 - q) ** m)                 # one chance q for each place, one exponent m for all
fixed = lambda k: lambda q: (q / (1 + k), q * k / (1 + k), 1 - q)                   # the early types q of each place, one ratio k of lenticulars to ellipticals


def deviance(T, model):
    """Twice the log of the likelihood ratio against free shares, with the q of each row at its best and with the numbers of galaxies that the tabulated errors imply."""
    from scipy.optimize import minimize_scalar
    f, e, out = T[:, 1::2], T[:, 2::2], 0.0
    for a, b in zip(f, e):
        n = np.mean(a[b > 0] * (1 - a[b > 0]) / b[b > 0] ** 2) * a
        out += minimize_scalar(lambda q: -2 * sum(u * math.log(max(v, 1e-300) * n.sum() / u) for u, v in zip(n, model(q)) if u > 0), bounds=(1e-6, 1 - 1e-6), method='bounded', options=dict(xatol=1e-7)).fun
    return out


def exponent(T, grid=np.arange(1.05, 9.0, 0.05), model=chain):
    """The best constant, the range within a deviance of four of it, and the least deviance."""
    d = np.array([deviance(T, model(m)) for m in grid])
    good = grid[d < d.min() + 4]
    return grid[int(d.argmin())], good[0], good[-1], d.min()


def types(p):
    p('\n8. disks and ellipticals: each arrival is the last with the chance f_E, and a spiral has more than m arrivals, so f_S = (1 - f_E)^m')
    for name, T in (('55 nearby clusters', NEAR), ('ten clusters at 0.36 < z < 0.57', DEEP)):
        m, lo, hi, d = exponent(T)
        k, _, _, dk = exponent(T, np.arange(0.1, 4.0, 0.05), fixed)
        p('  %s: m = %.2f (two errors %.2f to %.2f), deviance %.1f for %d degrees of freedom; a fixed ratio S0/E = %.2f instead: %.1f' % (name, m, lo, hi, d, len(T) - 1, k, dk))
        p('    log10 density    %s' % ' '.join('%5.2f' % v for v in T[:, 0]))
        for t, v in (('ellipticals', T[:, 1]), ('spirals', T[:, 5]), ('from the rule', (1 - T[:, 1]) ** m)):
            p('    %-16s %s' % (t, ' '.join('%5.3f' % q for q in v)))
    m, a, b = exponent(NEAR)[0], 68 / 871, 611 / 871
    err = m * (1 - a) ** (m - 1) * math.sqrt(a * (1 - a) / 871) * 871
    p('  the nearby volume of ATLAS3D, 871 galaxies: 68 ellipticals, 192 lenticulars, 611 spirals; the rule gives %.0f +- %.0f spirals and %.0f lenticulars from the ellipticals; m = %.2f' % (871 * (1 - a) ** m, err, 871 * (1 - a - (1 - a) ** m), math.log(b) / math.log(1 - a)))
    old = (('field', 10, 70), ('spiral-rich clusters', 15, 50), ('spiral-poor', 20, 30), ('regular', 35, 20)), (('emptiest regions', 3, 90), ('field', 10, 80), ('spiral-rich clusters', 17, 50), ('spiral-poor', 25, 25), ('cD clusters', 33, 22))
    for t, rows in zip(('Bahcall (1999), Table 4', 'Whitmore (1990), Section 3.1'), old):
        p('  older compilations, %s: %s' % (t, '; '.join('%s E %d, S %d per 100: m = %.1f' % (n_, e_, s_, math.log(s_ / 100) / math.log(1 - e_ / 100)) for n_, e_, s_ in rows)))
    for t, e_, s_ in (('the two emptiest bins', 4 / 213, 177 / 213), ('all 871, 36 without rotation', 36 / 871, b), ('at 50 per square Mpc, before the core of Virgo', 0.04, 0.69 - 0.11 * math.log10(50))):
        p('  told by rotation (Cappellari et al. 2011), %s: %.1f%% without rotation, %.0f%% spirals, m = %.1f' % (t, 100 * e_, 100 * s_, math.log(s_) / math.log(1 - e_)))


def kinds(folder):
    """From a round image to a plane, and the shares of the types in clusters."""
    import matplotlib.pyplot as plt
    import r520_figures as F
    F.house_style()
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.4, 2.75), gridspec_kw=dict(width_ratios=[1.0, 1.18]))
    w = np.linspace(0, 2 * np.pi, 2401)
    for n, col, lw, ls in ((1, F.BRICK, 1.9, '-'), (5, F.TEAL, 1.6, '-'), (20, F.PURPLE, 1.6, '-')):
        r = share(np.sin(w), n)
        a.plot(r * np.cos(w), r * np.sin(w), color=col, lw=lw, ls=ls, zorder=2 + n / 100)
    r = axis_share(np.sin(w), 20)
    a.plot(r * np.cos(w), r * np.sin(w), color=F.OCHRE, lw=1.5, ls=(0, (4, 2)), zorder=2.5)
    a.annotate('', xy=(0, 1.34), xytext=(0, 1.04), arrowprops=dict(arrowstyle='-|>', color=F.INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7))
    a.text(0.07, 1.24, 'normal', color=F.INK, fontsize=8, va='center')
    a.text(-1.72, 1.10, '20, the other\noutput: an axis', color='#8a5a12', fontsize=8, va='center', ha='left')
    a.plot([-0.36, -0.11], [1.00, 0.93], color='#8a5a12', lw=0.6)
    a.annotate('', xy=(1.5, 0), xytext=(1.06, 0), arrowprops=dict(arrowstyle='-', color=F.INK, lw=0.9, shrinkA=0, shrinkB=0))
    a.text(1.56, 0, 'plane', color=F.INK, fontsize=8, va='center')
    for x_, y_, t_, c_ in ((0.80, 0.86, 'one arrival: round', F.BRICK), (-1.34, 0.44, '5', F.TEAL)):
        a.text(x_, y_, t_, color=c_, fontsize=8, va='center', ha='left' if x_ > 0 else 'center')
    a.plot([-1.27, -0.74], [0.37, 0.135], color=F.TEAL, lw=0.6)
    a.text(-1.72, -0.52, '20:\na plane', color=F.PURPLE, fontsize=8, va='center')
    a.plot([-1.24, -0.93], [-0.36, -0.03], color=F.PURPLE, lw=0.6)
    a.set_xlim(-1.75, 2.0)
    a.set_ylim(-1.15, 1.42)
    a.set_aspect('equal')
    a.axis('off')
    a.set_title('What N arrivals leave')
    x = np.linspace(0, 0.9, 300)
    b.plot([0, 0.9], [1, 0.1], color=F.MUTED, lw=1.0, ls=(0, (1, 1.5)), zorder=1)
    for T, col, mk, ms, name in ((NEAR, F.TEAL, 'o', 3.8, '55 nearby clusters'), (DEEP, F.PURPLE, 's', 3.4, 'ten at redshift 0.5')):
        m = exponent(T)[0]
        b.plot(x, (1 - x) ** m, color=col, lw=1.6, zorder=2)
        b.errorbar(T[:, 1], T[:, 5], xerr=T[:, 2], yerr=T[:, 6], fmt=mk, ms=ms, color=col, ecolor=col, elinewidth=0.6, mec='white', mew=0.4, zorder=3, label=r'%s: $m=%.1f$' % (name, m))
    b.plot([68 / 871], [611 / 871], 'D', ms=5.5, color=F.POINT, mec='white', mew=0.6, zorder=5, ls='none', label='nearby volume')
    b.text(0.575, 0.47, 'no lenticulars', color=F.INK, fontsize=8, va='center', ha='left')
    b.legend(loc='upper right', handletextpad=0.2, borderaxespad=0.1, labelspacing=0.3)
    b.set_xlim(-0.015, 0.88)
    b.set_ylim(-0.02, 1.03)
    b.set_xticks([0, 0.2, 0.4, 0.6, 0.8])
    b.set_xlabel('share of ellipticals')
    b.set_ylabel('share of spirals')
    b.set_title('Types of galaxies in clusters')
    fig.tight_layout(w_pad=0.6)
    fig.savefig(os.path.join(folder, 'fig_types.png'))
    return fig


def crossover(folder):
    """The step from our galaxy to another: the turn between the lanes along a line of sight, and the halves of two views."""
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Ellipse, Polygon
    import r520_figures as F
    F.house_style()
    fig = plt.figure(figsize=(6.4, 4.3))
    a, b = fig.add_axes([0, 0.525, 1, 0.425]), fig.add_axes([0, 0, 1, 0.485])
    left, right, dark = F.OCHRE, F.NAVY, '#8a5a12'
    arrow = lambda ax, p0, p1, col, w, size, z: ax.annotate('', xy=p1, xytext=p0, arrowprops=dict(arrowstyle='-|>', color=col, lw=w, shrinkA=0, shrinkB=0, mutation_scale=size), zorder=z)
    at = np.linspace(1.0, 11.8, 7)
    for i, x in enumerate(at):
        chi = math.pi * i / 6
        a.add_patch(Circle((x, 0), 0.62, fc=('#e3f1f1' if i < 3 else '#ece7f5' if i > 3 else '#f0f2f4'), ec=(F.TEAL if i < 3 else F.PURPLE if i > 3 else F.MUTED), lw=0.8))
        for s_, col, w, h, size in ((1, left, 3.0, 0.52, 11), (-1, right, 1.3, 0.56, 7)):
            arrow(a, (x, 0), (x + h * math.sin(s_ * chi), h * math.cos(chi)), col, w, size, 3 + (s_ < 0))
        a.text(x, -0.78, ('0', '1/6', '1/3', '1/2 turn', '2/3', '5/6', '1 turn')[i], ha='center', va='top', fontsize=8, color=F.INK)
    for lo, hi, col, t in ((at[0], at[3], F.TEAL, 'our galaxy: first names'), (at[3], at[6], F.PURPLE, 'the same events: second names')):
        a.plot([lo + 0.06, hi - 0.06], [-1.36, -1.36], color=col, lw=2.6, solid_capstyle='butt')
        a.text((lo + hi) / 2, -1.52, t, color=col, ha='center', va='top', fontsize=8)
    for x, t in ((at[0], 'our center'), (at[3], 'the equator'), (at[6], 'the antipode')):
        a.text(x, 0.74, t, ha='center', va='bottom', fontsize=8, color=F.NAVY)
    for x, t, col, w, size, c_ in ((8.7, 'left lane', left, 3.0, 11, dark), (10.95, 'right lane', right, 1.3, 7, right)):
        arrow(a, (x, 1.45), (x + 0.5, 1.45), col, w, size, 3)
        a.text(x + 0.62, 1.45, t, color=c_, ha='left', va='center', fontsize=8)
    a.set_xlim(0.1, 12.7)
    a.set_ylim(-2.05, 1.62)
    a.text(0.2, 1.45, 'One full turn between the lanes', fontsize=9, weight='bold', color=F.NAVY, va='center')
    D = np.array([10.4, 0.0])
    t = math.asin(2 / D[0])
    r = math.sqrt(D[0] ** 2 - 4)
    b.add_patch(Polygon([(0, 0), (r * math.cos(t), r * math.sin(t)), (r * math.cos(t), -r * math.sin(t))], closed=True, fc='#f3f4f6', ec='none', zorder=0))
    for s_ in (1, -1):
        b.plot([0, r * math.cos(t)], [0, s_ * r * math.sin(t)], color=F.MUTED, lw=0.9, zorder=1)
    for (x, y), col, tint, turn, wide, name in (((0, 0), F.TEAL, '#e3f1f1', 0, 0.16, 'our half'), (D, F.PURPLE, '#ece7f5', 62, 0.42, 'its half'), ((15.3, 0.75), F.PURPLE, '#ece7f5', -28, 0.72, 'the half of a third')):
        b.add_patch(Circle((x, y), 2, fc=tint, ec=col, lw=1.3, zorder=2))
        b.add_patch(Ellipse((x, y), 2.5, 2 * wide, angle=turn, fc=col, alpha=0.30, ec='none', zorder=3))
        q = math.radians(turn + 90)
        arrow(b, (x, y), (x + 1.35 * math.cos(q), y + 1.35 * math.sin(q)), col, 1.2, 8, 4)
        b.text(x, y - 2.15, name, color=col, ha='center', va='top', fontsize=8)
    e = [D[0] / 2 * (1 + s_ * math.sqrt(1 + 16 / D[0] ** 2)) for s_ in (-1, 1)]
    b.plot(e, [0, 0], 'D', ms=5, color=F.POINT, mec='white', mew=0.7, zorder=6)
    for x in e:
        b.annotate('', xy=(x, -0.14), xytext=(5.2, -1.72), arrowprops=dict(arrowstyle='-', color=F.POINT, lw=0.6, shrinkA=0, shrinkB=3), zorder=5)
    b.text(5.2, -1.80, 'one event, the only one\nthat both agree on', ha='center', va='top', fontsize=8, color=F.NAVY)
    b.text(5.0, 1.52, 'we see its half\nunder ' + r'$\arcsin(2\ell/|D|)$', ha='center', va='bottom', fontsize=8, color=F.INK)
    b.set_xlim(-2.4, 17.7)
    b.set_ylim(-3.05, 3.55)
    b.text(-2.24, 3.2, 'Two views, two halves of one sphere', fontsize=9, weight='bold', color=F.NAVY, va='center')
    for x in (a, b):
        x.set_aspect('equal', anchor='W')
        x.axis('off')
    fig.savefig(os.path.join(folder, 'fig_crossover.png'))
    return fig


def figures(folder, data, E, out, PP):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Arc
    import r520_figures as F
    F.house_style()
    # -------- one function, two ends
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.1, 2.75), gridspec_kw=dict(width_ratios=[0.8, 1.2]))
    q = np.linspace(0, 2 * np.pi, 400)
    a.plot(np.cos(q), np.sin(q), color=F.MUTED, lw=1.1)
    for lo, hi, col in ((215, 325, F.TEAL), (62, 118, F.PURPLE)):
        w = np.radians(np.linspace(lo, hi, 100))
        a.plot(np.cos(w), np.sin(w), color=col, lw=3.2, solid_capstyle='round')
    a.plot([-1.0, 1.0], [0, 0], color=F.GRIDC, lw=1.0, zorder=0)
    a.plot([0], [-1], 'o', ms=6, color=F.TEAL, mec='white', mew=0.8, zorder=5)
    a.plot([0], [1], 'o', ms=6, color='white', mec=F.PURPLE, mew=1.5, zorder=5)
    a.text(0, -1.17, 'our center', color=F.TEAL, ha='center', va='top', fontsize=8)
    a.text(0, -0.72, 'our stars', color=F.TEAL, ha='center', va='bottom', fontsize=8)
    a.text(0, 1.17, 'the antipode: the same event', color=F.PURPLE, ha='center', va='bottom', fontsize=8)
    a.text(0, 0.70, 'other galaxies', color=F.PURPLE, ha='center', va='top', fontsize=8)
    a.text(0, 0.05, 'equator', color=F.INK, ha='center', va='bottom', fontsize=8)
    a.set_xlim(-1.55, 1.55)
    a.set_ylim(-1.5, 1.5)
    a.set_aspect('equal')
    a.axis('off')
    a.set_title('The leaf, closed')
    x = np.geomspace(0.03, 33, 600)
    w = x + 1 / x
    b.axhline(0, color=F.GRIDC, lw=0.9, zorder=0)
    b.plot(x, w / 2, color=F.OCHRE, lw=1.3, ls=(0, (4, 2)))
    n, f = x <= 1, x >= 1
    b.plot(x[n], (w / 2 - 4 / w)[n], color=F.TEAL, lw=2.1)
    b.plot(x[f], (w / 2 - 4 / w)[f], color=F.PURPLE, lw=2.1)
    b.set_xscale('log')
    b.set_xticks([0.1, 1, 10])
    b.set_xticklabels(['0.1', '1\nequator', '10'])
    b.set_xlim(0.03, 33)
    b.set_ylim(-2.6, 13.5)
    b.set_xlabel(r'apparent distance $x=\tan(\chi/2)$, antipode at infinity')
    b.set_ylabel(r'$\cos2\chi/\sin\chi$')
    b.set_title('The same function, read outward')
    b.text(0.115, 9.6, 'near us:\nNewton, then\nflat curves', color=F.TEAL, fontsize=8, va='center')
    b.text(7.9, 9.6, 'far away:\ngrows as $x$,\nHubble\'s law', color=F.PURPLE, fontsize=8, va='center', ha='right')
    b.text(1.0, 3.0, r'$\frac{1}{2}(x+1/x)$', color='#8a5a12', fontsize=9, ha='center', va='center')
    fig.tight_layout(w_pad=1.2)
    fig.savefig(os.path.join(folder, 'fig_one_function.png'))
    one = fig
    # -------- the law
    r = np.linspace(4.0, 25.0, 85)
    vn = ER.own(38.0, r)[2]
    vr = own(38.0, r)[0]
    lo, hi = (np.sqrt(ER.own(s, r)[2] + own(s, r)[0]) for s in (34.0, 42.0))
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(6.6, 2.7), gridspec_kw=dict(width_ratios=[1.12, 1.0, 1.0]))
    a.fill_between(r, lo, hi, color=F.TEAL, alpha=0.18, lw=0)
    a.plot(r, np.sqrt(vn + vr), color=F.TEAL, lw=1.9)
    a.plot(r, np.sqrt(vn), color=F.BRICK, lw=1.2, ls=(0, (4, 2)))
    a.plot(r, np.sqrt(vr), color=F.PURPLE, lw=1.4, ls=(0, (1, 1.2)))
    a.errorbar(E['R'], E['V'], yerr=[E['sm'], E['sp']], fmt='o', ms=2.2, color=F.POINT, lw=0.6, zorder=5)
    a.set_xlabel('radius (kpc)')
    a.set_ylabel('circular speed (km/s)')
    a.set_xlim(3.4, 26)
    a.set_ylim(80, 292)
    a.set_title('Our galaxy')
    for q_, y_, t_, c_ in ((8.6, 262, 'the law', F.TEAL), (16.2, 238, 'measured', F.POINT), (17.6, 160, 'rays', F.PURPLE), (9.6, 97, 'visible matter', F.BRICK)):
        a.text(q_, y_, t_, color=c_, fontsize=8, va='center')
    m = np.geomspace(7e9, 3.2e11, 60)
    b.plot(m, far(m), color=F.TEAL, lw=1.9, label='law, points')
    b.plot([10 ** q_[0] for q_ in ER.LENSING], [float(far(10 ** q_[0], x=wide(PP, q_[0])[1])) for q_ in ER.LENSING], color=F.TEAL, lw=1.0,
           marker='o', ms=4.6, mfc='white', mew=1.1, label='law, disks')
    b.plot(m, [far_empirical(q_) for q_ in m], color=F.OCHRE, lw=1.2, ls=(0, (4, 2)), label='empirical')
    b.plot(m, far(m, K0, 0), color=F.MUTED, lw=1.4, ls=(0, (1, 1.2)), label=r'with $F_0$')
    b.errorbar([10 ** q_[0] for q_ in ER.LENSING], [q_[1] for q_ in ER.LENSING], yerr=[q_[2] for q_ in ER.LENSING], fmt='o', ms=3.6, color=F.POINT, lw=0.9, zorder=5)
    b.set_xscale('log')
    b.set_xticks([1e10, 1e11])
    b.set_xticklabels([r'$10^{10}$', r'$10^{11}$'])
    b.set_xlabel(r'visible mass ($M_\odot$)')
    b.set_ylabel('speed at 50 to 300 kpc (km/s)')
    b.set_xlim(7e9, 3.2e11)
    b.set_ylim(78, 318)
    b.set_title('Weak lensing')
    b.legend(loc='upper left', handlelength=1.8, borderaxespad=0.2, labelspacing=0.25)
    names = ['132 galaxies', 'weak lensing', 'our galaxy']
    for f_, base, col, mk in ((3, 0.0, F.TEAL, 'o'), (0, 0.0, F.MUTED, 's')):
        for i, (v, lo_, hi_) in enumerate(out[f_]):
            c.plot([lo_, hi_], [2 - i, 2 - i], color=col, lw=1.6)
            c.plot([v], [2 - i], mk, ms=5, color=col, mec='white', mew=0.7, zorder=5)
    c.plot(out['wide'][1:], [0.80, 0.80], color=F.TEAL, lw=1.6)
    c.plot(out['wide'][:1], [0.80], 'o', ms=4.6, mfc='white', mec=F.TEAL, mew=1.1, zorder=5)
    c.axvline(9, color=F.TEAL, lw=0.9, ls=(0, (4, 2)), zorder=0)
    c.set_xscale('log')
    c.set_xticks([2, 4, 9, 16])
    c.set_xticklabels(['2', '4', '9', '16'])
    c.minorticks_off()
    c.set_xlim(1.5, 19)
    c.set_ylim(-0.6, 3.05)
    c.set_yticks([])
    for i, t_ in enumerate(names):
        c.text(1.65, 2 - i + 0.26, t_, color=F.NAVY, fontsize=8, va='center')
    c.text(9.6, 2.82, r'$F_3$', color=F.TEAL, fontsize=9, ha='left', va='center')
    c.text(2.65, 2.82, r'$F_0$', color=F.INK, fontsize=9, ha='center', va='center')
    c.set_xlabel(r'$k$ in $cH_0=k\,GM_b/\ell^2$')
    c.set_title('Constant returned')
    fig.tight_layout(w_pad=0.9)
    fig.savefig(os.path.join(folder, 'fig_events_rays.png'))
    return one, fig, crossover(folder), kinds(folder)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--cache', required=True)
    ap.add_argument('--data', default=os.path.join(HERE, 'data'))
    ap.add_argument('--figures')
    a = ap.parse_args(argv)
    gals = M.load(a.data)
    fc = [q for q in gals if q['ntrain'] is not None]
    KI = M.KernelImg(dict(np.load(os.path.join(a.cache, 'r520_kernel_img.npz'))))
    PPs = {u: ER.prepare(gals, KI, u) for u in ER.RATIOS}
    print('1. identities')
    identities(print)
    sq, boots = sample(print, gals, fc, PPs)
    E, out = outside(print, a.data, sq, boots, fc, PPs[0.5])
    places(print)
    local(print, PPs[0.5])
    views(print, gals)
    types(print)
    axis(print)
    offplane(print)
    return figures(a.figures, a.data, E, out, PPs[0.5]) if a.figures else None


if __name__ == '__main__':
    main()
