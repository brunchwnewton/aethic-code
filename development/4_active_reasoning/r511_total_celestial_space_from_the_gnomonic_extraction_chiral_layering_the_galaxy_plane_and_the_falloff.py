#!/usr/bin/env python3
"""r511 -- total celestial space extracted from the 3x3 object through the gnomonic map, its lanes as the two chiralities, SO(4) and the
layering of images, the galaxy's plane against PG's selected plane, the falloff, and galaxies indexed by the two chiral rotations.
NumPy and SciPy only; seeded generator; residual prints against fixed bounds; no printed time.

Conventions.  L as in r504: X = [[a + ib, z, d], [w, -2a, z~], [f, w~, a - ib]], w = x + iy, z = r - it; the Ernst spotlight c = E22, its
block x = rows and columns {e1, e3} = a I + b (i s3) + N (i s2) + M s1 with d = M + N, f = M - N (r508's frame: M is the block's time,
det x = a^2 + b^2 + N^2 - M^2).  The Euclidean real form E = span{I, i s3, i s2, i s1} with coordinates (a, b, N, tau), M = i tau; its
quaternion units q1 = i s3, q2 = i s2, q3 = i s1 (q1 q2 = q3).  The observer sits at the unit, x = I.  A ray of the leaf is x cos t + w sin t,
its labels u = x^-1 w and v = w x^-1 (section XL.5).

Sections:
  1. The gnomonic extraction: from X in L take the spotlight block x; G(X) = 2x/tr x - I, its traceless part over its half trace, is the
     gnomonic chart of the leaf from the unit -- projective, so Law I(a)'s pair X, -X lands on one point; great circles go to lines,
     |G| = tan r; the same map is the Beltrami chart of the rendered block's quadric det = l^2, the Wick rotation of the leaf's.
  2. Total celestial space: a ray's gnomonic line has Pluecker coordinates (e, m), |e|^2 + |m|^2 = 1, and its two labels are u = e - m and
     v = e + m: the sky direction e is the symmetric part, the moment the antisymmetric part, |m| = sin(delta).  With time, the light rays of
     the leaf spacetime R x S^3 are the null twistors (a, b), |a| = |b|, and the two labels are the Bloch vectors of the twistor's two halves,
     the relative phase the time offset; the partner moves each light ray half a circuit along itself.
  3. Covariance and layering: SO(4) acts on the labels by two independent chiral rotations.  Layering by the sky direction (the archive's
     quotient) has parallel lines as layers and is kept only by rotations about the observer; layering by one chiral label has Clifford
     parallels as layers -- pairwise skew, an elliptic linear congruence -- and is kept by all of SO(4), the other chirality re-indexing
     rays inside each layer without moving the sky.  The chiral readout displaces an off-observer ray by exactly its offset delta.
  4. The galaxy's plane and the selected plane: L's trace form on the block is Q = (tr x)^2 - det x; P1 meets the block in {A, M} and P1's
     complement meets it in {b, N}.  The waist S^3 ^ J0, where the leaf and the rendered block share their real points, is a great sphere
     through the observer whose tangent plane is P1-complement's {b, N} and whose normal is the block's time M, Wick-rotated; the tied
     (rendered) rotations fix its two poles; with the selection's complex structure the left multiplication by the pole, the selection's
     time at the observer is M itself.  The flavor permutation keeps {A, M} and turns {b, N} a quarter turn into the ortho (r504).
  5. The falloff: continued to imaginary distance along the normal, the chiralities' relative Berry phase becomes a real exponential,
     |e^{i Phi}| = e^{-2 p2 tau}; and a uniformly uncertain tilt seen through the gnomonic chart is Cauchy-distributed, whose characteristic
     function is exactly e^{-gamma |z|} (Gaussian and uniform rates give no exponential).
  6. Galaxies indexed by the two chiral rotations: a rotation x -> a x - x b of the leaf turns its two invariant planes at |a| + |b| and
     ||a| - |b||; it has a fixed plane (a disk) exactly when |a| = |b| and is isoclinic (Hopf, no plane) when one vanishes; about the axis k
     the imbalance drifts the disk along its normal at the rate a - b, 2 pi rho per revolution, rho = (a - b)/(a + b) invariant under SO(4).
"""
import numpy as np
from scipy.linalg import null_space, expm
from scipy.integrate import quad

rng = np.random.default_rng(511)
NPASS = [0, 0]


def check(name, ok, detail=''):
    NPASS[1] += 1
    NPASS[0] += bool(ok)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('  ' + detail) if detail else ''))


def hdr(s):
    print('\n' + s)


def cap(x, e):
    return ('below 1e%d' % e) if abs(x) < 10.0 ** e else '%.3g' % x


def r6(x):
    return float(np.round(x, 6)) + 0.0


s1 = np.array([[0, 1], [1, 0]], complex); s2 = np.array([[0, -1j], [1j, 0]], complex); s3 = np.array([[1, 0], [0, -1]], complex)
I2 = np.eye(2, dtype=complex)
qb = [I2, 1j * s3, 1j * s2, 1j * s1]                              # E: quaternion basis 1, q1, q2, q3
J0b = [I2, 1j * s3, 1j * s2, s1]                                  # the rendered block: a, b, N, M (time)


def Xmat(a, b, d, f, w, z):
    return np.array([[a + 1j * b, z, d], [w, -2 * a, np.conj(z)], [f, np.conj(w), a - 1j * b]], dtype=complex)


def Xv(v):
    a, b, d, f, x, y, r, t = v
    return Xmat(a, b, d, f, x + 1j * y, r - 1j * t)


G8 = np.zeros((8, 8)); G8[0, 0], G8[1, 1] = 3, -1; G8[2, 3] = G8[3, 2] = 0.5; G8[4, 6] = G8[6, 4] = 1; G8[5, 7] = G8[7, 5] = 1
Qf = lambda X: 0.5 * np.trace(X @ X).real
block = lambda X: X[np.ix_([0, 2], [0, 2])]
coords4 = lambda x, basis: np.linalg.lstsq(np.array([np.r_[b_.real.ravel(), b_.imag.ravel()] for b_ in basis]).T,
                                             np.r_[x.real.ravel(), x.imag.ravel()], rcond=None)[0]
quat = lambda v: sum(c * b_ for c, b_ in zip(v, qb))              # 4-vector -> element of E
vec4 = lambda x: coords4(x, qb)
gnom = lambda x: (2 * x / np.trace(x) - I2)                          # traceless part over half trace
gcoord = lambda x, basis: coords4(gnom(x), basis)[1:]


def unit4():
    v = rng.normal(size=4); return v / np.linalg.norm(v)


def ortho_pair():
    x = unit4(); w = rng.normal(size=4); w -= (w @ x) * x; w /= np.linalg.norm(w); return x, w


print('r511 -- total celestial space from the gnomonic extraction, chiral layering, the galaxy plane and the falloff')

# =================================================================================================== 1
hdr('1. The gnomonic extraction from the 3x3 object')
e1 = 0.0
for _ in range(20):
    X = Xv(rng.normal(size=8)); lam = rng.normal() * 3
    e1 = max(e1, np.abs(gnom(block(lam * X)) - gnom(block(X))).max(), np.abs(gnom(block(-X)) - gnom(block(X))).max())
blk_ok = all(np.abs(block(Xv(np.eye(8)[k])) - B_).max() < 1e-15 for k, B_ in ((0, I2), (1, 1j * s3)))
blk_ok &= np.abs(block(Xv(np.eye(8)[2] + np.eye(8)[3])) - s1).max() < 1e-15 and np.abs(block(Xv(np.eye(8)[2] - np.eye(8)[3])) - 1j * s2).max() < 1e-15
e2 = 0.0; e3 = 0.0
for _ in range(30):
    x, w = ortho_pair()
    if x[0] < 0:
        x = -x
    ts = np.linspace(-0.6, 0.6, 7)
    pts = np.array([gcoord(quat(x * np.cos(t) + w * np.sin(t)), qb) for t in ts if abs((x * np.cos(t) + w * np.sin(t))[0]) > 0.2])
    if len(pts) >= 3:
        sv = np.linalg.svd(pts[1:] - pts[0], compute_uv=False)
        e2 = max(e2, sv[1] / sv[0])
    p = unit4(); p = p if p[0] > 0 else -p
    e3 = max(e3, abs(np.linalg.norm(gcoord(quat(p), qb)) - np.tan(np.arccos(p[0]))))
# the rendered quadric det = 1 in J0 (de Sitter): plane sections through the origin are its geodesics; their Beltrami images are lines
e4 = 0.0
for _ in range(30):
    P = rng.normal(size=(2, 4)); P[:, 0] = np.abs(P[:, 0]) + 1.0
    pts = []
    for t in np.linspace(-0.4, 0.4, 7):
        y = P[0] * np.cos(t) + P[1] * np.sin(t)
        dt = y[0] ** 2 + y[1] ** 2 + y[2] ** 2 - y[3] ** 2
        if dt > 0:
            xb = sum(c * b_ for c, b_ in zip(y / np.sqrt(dt), J0b))
            pts.append(gcoord(xb, J0b))
    pts = np.array(pts)
    if len(pts) >= 3:
        sv = np.linalg.svd(pts[1:] - pts[0], compute_uv=False); e4 = max(e4, sv[1] / sv[0])
check('from X in L take the spotlight block x (coordinates a, b, N, M); G(X) = 2x/tr x - I, the block\'s traceless part over its half trace, '
      'is projective, G(lambda X) = G(X), so Law I(a)\'s pair X and -X land on one point (residual %s): it is the gnomonic chart of the leaf '
      'from the unit -- great circles of the Euclidean leaf go to straight lines (worst rank ratio %s), |G| = tan r with r the leaf distance '
      '(residual %s) -- and the same map is the Beltrami chart of the rendered block\'s quadric det = l^2, de Sitter space, whose geodesics '
      'it also sends to lines (%s): G_E = (b, N, tau)/a and G_L = (b, N, M)/a, Wick rotations of each other' % (cap(e1, -14), cap(e2, -12),
                                                                                                              cap(e3, -12), cap(e4, -12)),
      blk_ok and e1 < 1e-14 and e2 < 1e-12 and e3 < 1e-12 and e4 < 1e-12)

# =================================================================================================== 2
hdr('2. Total celestial space: Pluecker lines, chiral Bloch pairs, null twistors')
e5 = 0.0
for _ in range(50):
    x, w = ortho_pair()
    X_, W_ = quat(x), quat(w)
    u = vec4(np.linalg.inv(X_) @ W_)[1:]; v = vec4(W_ @ np.linalg.inv(X_))[1:]
    e = x[0] * w[1:] - w[0] * x[1:]; m = np.cross(x[1:], w[1:])
    ts = np.linspace(0, 2 * np.pi, 4001)
    delta = np.min(np.arccos(np.clip(np.abs(x[0] * np.cos(ts) + w[0] * np.sin(ts)), -1, 1)))
    ds = np.arccos(np.clip(np.sqrt(x[0] ** 2 + w[0] ** 2), -1, 1))     # exact closest approach to the observer (+-1)
    e5 = max(e5, np.abs(u - (e - m)).max(), np.abs(v - (e + m)).max(), abs(e @ e + m @ m - 1), abs(e @ m),
             abs(np.linalg.norm(m) - np.sin(ds)), abs(u @ v - np.cos(2 * ds)), abs(delta - ds) * (abs(delta - ds) > 1e-5))
check('a ray\'s gnomonic line has Pluecker coordinates (e, m) = (x0 w - w0 x, x x w), |e|^2 + |m|^2 = 1, e.m = 0, and the archive\'s two labels '
      'are u = x^-1 w = e - m and v = w x^-1 = e + m: the sky direction e is the symmetric part, the moment m the antisymmetric part, with '
      '|m| = sin(delta) and u.v = cos(2 delta), delta the closest approach to the observer (Law I(a)\'s pair counted once); rays through the '
      'observer have u = v (tied), lines at gnomonic infinity u = -v', e5 < 1e-12, 'residual ' + cap(e5, -12))
bloch = lambda z: np.array([(z.conj() @ s @ z).real for s in (s1, s2, s3)])
e6 = 0.0
for _ in range(30):
    a = rng.normal(size=2) + 1j * rng.normal(size=2); a /= np.linalg.norm(a)
    b = rng.normal(size=2) + 1j * rng.normal(size=2); b /= np.linalg.norm(b)
    n0 = np.outer(b, a.conj()) + np.outer(np.array([-b[1].conj(), b[0].conj()]), np.array([-a[1].conj(), a[0].conj()]).conj())
    xi = -1j * (2 * np.outer(a, a.conj()) - I2)
    n = lambda t: n0 @ expm(t * xi)
    t = rng.uniform(0, 6)
    nt = n(t); ndot = nt @ xi
    uu = np.linalg.inv(nt) @ ndot; vv = ndot @ np.linalg.inv(nt)
    Ucomp = lambda Y: np.array([(-0.5 * np.trace(Y @ (-1j * s))).real for s in (s1, s2, s3)])
    al = rng.uniform(0, 3)
    shift = n0 @ expm((t - al) * xi)                                  # the twistor (a, e^{i al} b) gives the same ray shifted by al in time
    e6 = max(e6, np.abs(n0 @ a - b).max(), abs(np.linalg.det(n0) - 1), np.abs(nt @ a - np.exp(-1j * t) * b).max(),
             np.abs(Ucomp(uu) - bloch(a)).max(), np.abs(Ucomp(vv) - bloch(b)).max(),
             np.abs(shift @ a - np.exp(-1j * t) * np.exp(1j * al) * b).max(), np.abs(-nt - n(t - np.pi)).max())
check('with time: the light rays of the leaf spacetime R x S^3 (unit speed great circles n(t)) are the null twistors (a, b), |a| = |b|, '
      'n(t) a = e^{-it} b; the two lane labels n^-1 n\' and n\' n^-1 are the Bloch vectors of the twistor\'s two halves a and b -- the two '
      'chiral Bloch spheres -- and the relative phase of b is the time offset; the partner -n(t) = n(t - pi) moves each light ray half a '
      'circuit along itself.  So total celestial space (the rays with a distance along each) is the space of null twistors of the leaf',
      e6 < 1e-12, 'residual ' + cap(e6, -12))

# =================================================================================================== 3
hdr('3. Covariance and layering: by the sky direction or by one chirality')
SU2 = lambda: expm(sum(rng.normal() * q for q in qb[1:]))
lab = lambda X_, W_: (vec4(np.linalg.inv(X_) @ W_)[1:], vec4(W_ @ np.linalg.inv(X_))[1:])
def ray_from(u, v):
    # a ray with labels (u, v): any x with x u x^-1 = v, then w = x u
    U, V = quat(np.r_[0, u]), quat(np.r_[0, v])
    ax = np.cross(u, v); s_ = np.linalg.norm(ax); c_ = u @ v
    if s_ < 1e-14:
        x = I2
    else:
        th = np.arctan2(s_, c_) / 2; ax = ax / s_
        x = np.cos(th) * I2 + np.sin(th) * quat(np.r_[0, ax])
    return x, x @ U
eV = eC = 0.0; brokeV = []; insideC = 0.0
for _ in range(30):
    s = rng.normal(size=3); s /= np.linalg.norm(s)
    m1 = np.cross(s, rng.normal(size=3)); m1 *= 0.6 / np.linalg.norm(m1); m2 = np.cross(s, rng.normal(size=3)); m2 *= 0.3 / np.linalg.norm(m2)
    eA, eB = s * np.sqrt(1 - m1 @ m1), s * np.sqrt(1 - m2 @ m2)
    rays = [ray_from(eA - m1, eA + m1), ray_from(eB - m2, eB + m2)]      # two rays in one vectorial layer (same sky direction s)
    g, h = SU2(), SU2()
    gd = SU2()
    new_diag = [lab(gd @ x @ np.linalg.inv(gd), gd @ w @ np.linalg.inv(gd)) for x, w in rays]
    sd = [(u_ + v_) / np.linalg.norm(u_ + v_) for u_, v_ in new_diag]
    eV = max(eV, np.abs(sd[0] - sd[1]).max())
    new_anti = [lab(g @ x @ g, g @ w @ g) for x, w in rays]          # an anti-diagonal element (g, g^-1): it moves the observer
    sa = [(u_ + v_) / np.linalg.norm(u_ + v_) for u_, v_ in new_anti]
    brokeV.append(np.abs(sa[0] - sa[1]).max())
    u0 = rng.normal(size=3); u0 /= np.linalg.norm(u0)
    vA, vB = rng.normal(size=3), rng.normal(size=3); vA /= np.linalg.norm(vA); vB /= np.linalg.norm(vB)
    raysC = [ray_from(u0, vA), ray_from(u0, vB)]                    # two rays in one chiral layer (same label u)
    newC = [lab(g @ x @ np.linalg.inv(h), g @ w @ np.linalg.inv(h)) for x, w in raysC]
    eC = max(eC, np.abs(newC[0][0] - newC[1][0]).max())
    newL = [lab(g @ x, g @ w) for x, w in raysC]                       # the left factor alone: the sky label u does not move
    insideC = max(insideC, np.abs(newL[0][0] - u0).max(), np.abs(newL[1][0] - u0).max())
check('SO(4) acts on a ray\'s labels by two independent chiral rotations.  Layering by the sky direction s = (u + v)/|u + v| -- the '
      'archive\'s celestial space proper, whose layers are parallel lines in the observer\'s gnomonic chart -- is kept by the rotations about '
      'the observer (residual %s) but not by the rest: moving the observer separates rays that were layered together (in every trial; '
      'median separation %.3f).  '
      'Layering by one chiral label is kept by every element of SO(4) (residual %s), and the other chirality\'s SU(2) moves rays inside each '
      'layer without moving the sky at all (residual %s): the extra rotations become re-indexing within a layer' % (cap(eV, -12), float(np.median(brokeV)),
                                                                                                                 cap(eC, -12), cap(insideC, -12)),
      eV < 1e-12 and min(brokeV) > 1e-6 and np.median(brokeV) > 0.05 and eC < 1e-12 and insideC < 1e-12)
recipC = 1e9; recipV = 0.0; dispC = 0.0
for _ in range(200):
    u0 = rng.normal(size=3); u0 /= np.linalg.norm(u0)
    vA, vB = rng.normal(size=3), rng.normal(size=3); vA /= np.linalg.norm(vA); vB /= np.linalg.norm(vB)
    (eA, mA), (eB, mB) = ((u0 + vA) / 2, (vA - u0) / 2), ((u0 + vB) / 2, (vB - u0) / 2)
    recipC = min(recipC, abs(eA @ mB + eB @ mA) / (np.linalg.norm(np.cross(vA, vB)) + 1e-300) * (np.linalg.norm(vA - vB) > 1e-3) + 1e9 * (np.linalg.norm(vA - vB) <= 1e-3))
    s = rng.normal(size=3); s /= np.linalg.norm(s)
    m1 = np.cross(s, rng.normal(size=3)); m1 *= rng.uniform(0, 0.9) / np.linalg.norm(m1)
    m2 = np.cross(s, rng.normal(size=3)); m2 *= rng.uniform(0, 0.9) / np.linalg.norm(m2)
    recipV = max(recipV, abs(s * np.sqrt(1 - m1 @ m1) @ m2 + s * np.sqrt(1 - m2 @ m2) @ m1))
    ee, mm = (u0 + vA) / 2, (vA - u0) / 2
    dlt = np.arcsin(np.linalg.norm(mm))
    dispC = max(dispC, abs(np.arccos(np.clip(u0 @ ee / np.linalg.norm(ee), -1, 1)) - dlt) if np.linalg.norm(ee) > 1e-6 else 0)
check('in the gnomonic chart the two layerings differ in kind: a sky-direction layer is a pencil of parallel lines, which all meet at one '
      'point at infinity (reciprocal product e1.m2 + e2.m1 = 0, worst %s), while a chiral layer is a family of Clifford parallels, pairwise '
      'skew (reciprocal product never zero, smallest normalized value %.3f) -- an elliptic linear congruence; and a chiral readout shows an '
      'off-observer ray at exactly its offset delta from its sky direction (residual %s), the two chiralities on opposite sides: below l '
      'the two layerings agree to first order, at l they differ by the Hopf twist' % (cap(recipV, -14), recipC, cap(dispC, -10)),
      recipV < 1e-14 and recipC > 0.01 and dispC < 1e-10)

# =================================================================================================== 4
hdr('4. The galaxy\'s plane and PG\'s selected plane')
eq = 0.0
for _ in range(20):
    v = rng.normal(size=8); v[4:] = 0
    X = Xv(v); xb = block(X)
    eq = max(eq, abs(Qf(X) - ((np.trace(xb) ** 2).real - np.linalg.det(xb).real)))
detb = lambda c: c[0] ** 2 + c[1] ** 2 + c[2] ** 2 - c[3] ** 2         # (a, b, N, M)
Qb = lambda c: 3 * c[0] ** 2 - c[1] ** 2 - c[2] ** 2 + c[3] ** 2
eq2 = max(abs(Qb(c) - (4 * c[0] ** 2 - detb(c))) for c in rng.normal(size=(20, 4)))
P1 = np.array([np.eye(8)[0], np.eye(8)[2] + np.eye(8)[3], np.eye(8)[4], np.eye(8)[6]]).T
P1perp = null_space(P1.T @ G8)
BLK = np.array([np.eye(8)[k] for k in range(4)]).T
inter = lambda A_, B_: null_space(np.c_[A_, -B_]).shape[1]
d1, d2 = inter(P1, BLK), inter(P1perp, BLK)
def span_in(vecs, A_):
    return all(np.linalg.matrix_rank(np.c_[A_, v_]) == A_.shape[1] for v_ in vecs)
P1blk_ok = span_in([np.eye(8)[0], np.eye(8)[2] + np.eye(8)[3]], P1) and span_in([np.eye(8)[1], np.eye(8)[2] - np.eye(8)[3]], P1perp)
check('L\'s trace form on the spotlight block is Q = (tr x)^2 - det x, so on the block\'s traceless directions Q = -det (residuals %s, %s): '
      'the selected plane P1 meets the block in the %d-plane {A, M} (the unit direction and the block\'s time), and P1\'s complement meets it '
      'in the %d-plane {b, N}, spacelike for the rendered metric det' % (cap(eq, -12), cap(eq2, -12), d1, d2),
      eq < 1e-12 and eq2 < 1e-12 and d1 == 2 and d2 == 2 and P1blk_ok)
EJ0 = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]], float).T      # in (a, b, N, tau): the real-in-both directions a, b, N
waist_tan = [np.array([0, 1, 0, 0.]), np.array([0, 0, 1, 0.])]
normal = np.array([0, 0, 0, 1.])
gwaist = max(abs(gcoord(quat(p_), qb)[2]) for p_ in [np.r_[unit3[0], unit3[1], unit3[2], 0] for unit3 in
                                                    [np.abs(v_) / np.linalg.norm(v_) for v_ in rng.normal(size=(20, 3))]])
tied = lambda g: (g, s1 @ g @ s1)
fix_ok = 0.0; pres_ok = 0.0
for _ in range(20):
    g = expm(sum(rng.normal() * q for q in qb[1:]))
    gg, hh = tied(g)
    act = lambda X_: gg @ X_ @ np.linalg.inv(hh)
    fix_ok = max(fix_ok, np.abs(act(1j * s1) - 1j * s1).max())
    pw = quat(np.r_[rng.normal(size=3), 0])
    pres_ok = max(pres_ok, abs(vec4(act(pw))[3]))
    sharp = lambda y: s1 @ y.conj().T @ s1
    pres_ok = max(pres_ok, np.abs(act(s1 @ s1) - act(s1 @ s1)).max(), abs(np.linalg.det(hh) - 1),
                  np.abs(np.linalg.inv(hh) - sharp(gg)).max())
Zsel = lambda uu, n: (np.cosh(uu) * n + 1j * np.sinh(uu) * (1j * s1) @ n)
dZ = (Zsel(1e-6, I2) - Zsel(-1e-6, I2)) / 2e-6
sel_ok = np.abs(dZ + s1).max() < 1e-9
eESU = 0.0
for _ in range(10):
    n = expm(sum(rng.normal() * q for q in qb[1:])); dn = n @ sum(rng.normal() * q for q in qb[1:]); uu = rng.normal()
    Zu = (Zsel(uu + 1e-6, n) - Zsel(uu - 1e-6, n)) / 2e-6
    Zn = np.cosh(uu) * dn + 1j * np.sinh(uu) * (1j * s1) @ dn
    pol = lambda X_, Y_: 0.5 * (np.linalg.det(X_ + Y_) - np.linalg.det(X_) - np.linalg.det(Y_))
    eESU = max(eESU, abs(pol(Zu, Zu).real + 1), abs(pol(Zu, Zn).real), abs(pol(Zn, Zn).real - np.linalg.det(dn).real),
               abs(np.linalg.det(Zsel(uu, n)) - 1))
check('the waist S^3 ^ J0, where the Euclidean leaf and the rendered block share their real points, is a great sphere through the observer, a '
      'plane in its gnomonic chart (worst normal coordinate %s); its tangent plane there is {b, N}, exactly the block\'s share of P1\'s complement, '
      'and its normal is the block\'s time M, Wick-rotated (tau).  The tied, rendered rotations x -> g x (s1 g s1)^-1 fix the waist\'s two poles '
      '+-i s1 and keep it (residuals %s, %s); and with the selection\'s complex structure the left multiplication by the pole, the archive\'s '
      'Z(u, n) = l(cosh u n + i sinh u J n) is the Einstein static universe with time at the observer along -s1 = -M: the selection\'s real time '
      'and the leaf\'s normal are one block direction, real in the rendering and Wick-rotated on the leaf' % (cap(gwaist, -14), cap(fix_ok, -12),
                                                                                                             cap(pres_ok, -12)),
      gwaist < 1e-14 and fix_ok < 1e-12 and pres_ok < 1e-12 and sel_ok and eESU < 1e-8)
# r504's flavor permutation on the block
U3 = np.array([[1, 0, 1], [0, np.sqrt(2), 0], [1, 0, -1]]) / np.sqrt(2)
Cyc = np.roll(np.eye(3), 1, axis=0)
CU = U3 @ Cyc @ U3.T
vec16 = lambda X: np.r_[X.real.ravel(), X.imag.ravel()]
QLr = np.linalg.qr(np.array([vec16(Xv(np.eye(8)[k])) for k in range(8)]).T)[0]
QLi = np.linalg.qr(np.array([vec16(1j * Xv(np.eye(8)[k])) for k in range(8)]).T)[0]
realfrac = lambda v: np.linalg.norm(QLr.T @ vec16(CU @ Xv(v) @ CU.T)) / np.linalg.norm(vec16(CU @ Xv(v) @ CU.T))
orthofrac = lambda v: np.linalg.norm(QLi.T @ vec16(CU @ Xv(v) @ CU.T)) / np.linalg.norm(vec16(CU @ Xv(v) @ CU.T))
kept = [np.eye(8)[0], np.eye(8)[2] + np.eye(8)[3]]; turned = [np.eye(8)[1], np.eye(8)[2] - np.eye(8)[3]]
check('the flavor permutation (r504) keeps the block\'s P1 share {A, M} in the real slice and turns its complement share {b, N} -- the '
      'waist\'s plane -- by a full quarter turn into the ortho iL (real fractions %s; ortho fractions %s): the eigenvalue cycle exchanges which '
      'plane of the block is real' % ([r6(realfrac(v)) for v in kept], [r6(orthofrac(v)) for v in turned]),
      all(abs(realfrac(v) - 1) < 1e-12 for v in kept) and all(abs(orthofrac(v) - 1) < 1e-12 for v in turned))

# =================================================================================================== 5
hdr('5. The falloff')
k_ = 1j * s3 * 0 + qb[3]                                             # the galaxy axis k = q3 (left-trivialized)
c_ = np.cos(0.4) * qb[1] + np.sin(0.4) * qb[2]                    # a centre on k's rotating circle
ipq = lambda A_, B_: (-0.5 * np.trace(A_ @ B_))
taus = np.linspace(0, 1.3, 1301)
path = [c_ @ expm(1j * t * k_) for t in taus]                    # continued along the normal to imaginary distance
dpath = [p_ @ (1j * k_) for p_ in path]
integ = [ipq(np.linalg.inv(p_) @ d_, k_) - ipq(d_ @ np.linalg.inv(p_), k_) for p_, d_ in zip(path, dpath)]
Phi = np.trapezoid(integ, taus) if hasattr(np, 'trapezoid') else np.trapz(integ, taus)
p2_normal = 0.5 * (ipq(k_, k_) - ipq(c_ @ k_ @ np.linalg.inv(c_), k_)).real
check('along the normal from a galaxy centre the two chiralities disagree most (p2 = %.6f); continued to imaginary distance tau -- the '
      'rendering\'s direction, by section 4 -- their relative Berry phase becomes Phi = 2 i p2 tau (%.6f i at tau = 1.3), so |e^{i Phi}| = '
      'e^{-2 p2 tau}: the oscillating lane phase of the leaf is a real exponential in the rendering, the form of tunnelling under a barrier'
      % (r6(p2_normal), r6(Phi.imag)), abs(p2_normal - 1) < 1e-12 and abs(Phi.real) < 1e-9 and abs(Phi.imag - 2 * 1.3) < 1e-9)
gam = 1.0
rows5 = []
ok5 = True
for z in (0.5, 1.0, 2.0, 3.0):
    cauchy = 2 * quad(lambda x: 1 / (np.pi * (1 + x * x)), 0, np.inf, weight='cos', wvar=gam * z)[0]
    gauss = np.exp(-0.5 * (gam * z) ** 2)
    unif = np.sin(gam * z) / (gam * z)
    ok5 &= abs(cauchy - np.exp(-gam * z)) < 1e-9
    rows5.append('z = %.1f: Cauchy %.6f = e^-z %.6f; Gaussian %.6f; uniform %.6f' % (z, r6(cauchy), r6(np.exp(-gam * z)), r6(gauss), r6(unif)))
for rw in rows5:
    print('     ' + rw)
check('a tilt angle that is uniformly uncertain, seen through the gnomonic chart (rate = gamma tan(alpha)), is Cauchy-distributed, and the '
      'ensemble\'s coherence <e^{i rate z}> is then exactly e^{-gamma |z|}; a Gaussian spread of rates gives a Gaussian, a uniform spread a sinc: '
      'only the gnomonic image of a uniform angle gives the pure exponential, its scale 1/gamma set by the width of the uncertain tilt', ok5)

# =================================================================================================== 6
hdr('6. Galaxies indexed by the two chiral rotations')
def gen4(a, b):
    A_, B_ = quat(np.r_[0, a]), quat(np.r_[0, b])
    return np.array([vec4(A_ @ quat(e) - quat(e) @ B_) for e in np.eye(4)]).T
e6a = 0.0; simple_ok = True; iso_ok = True; inv_ok = 0.0
for _ in range(20):
    a, b = rng.normal(size=3), rng.normal(size=3)
    M4 = gen4(a, b)
    rates = sorted(np.round(np.abs(np.linalg.eigvals(M4).imag), 10))
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    e6a = max(e6a, abs(rates[-1] - (na + nb)), abs(rates[0] - abs(na - nb)), np.abs(M4 + M4.T).max())
    bb = b * na / nb
    simple_ok &= null_space(gen4(a, bb)).shape[1] == 2 and null_space(gen4(a, b)).shape[1] == 0
    Mi = gen4(a, np.zeros(3)); xx = unit4()
    orb = [expm(t * Mi) @ xx for t in np.linspace(0, 2 * np.pi / na, 9)]
    iso_ok &= np.abs(orb[-1] - orb[0]).max() < 1e-9 and null_space(Mi).shape[1] == 0
    g, h = expm(sum(rng.normal() * q for q in qb[1:])), expm(sum(rng.normal() * q for q in qb[1:]))
    ag = vec4(g @ quat(np.r_[0, a]) @ np.linalg.inv(g))[1:]; bh = vec4(h @ quat(np.r_[0, b]) @ np.linalg.inv(h))[1:]
    rates2 = sorted(np.abs(np.linalg.eigvals(gen4(ag, bh)).imag))
    inv_ok = max(inv_ok, abs(rates2[-1] - rates[-1]), abs(rates2[0] - rates[0]))
check('a rotation of the leaf, x -> a x - x b with (a, b) in su(2) + su(2) -- one generator from each chirality -- turns its two invariant '
      'planes at |a| + |b| and ||a| - |b|| (residual %s); it has a fixed plane, a disk and its axis, exactly when |a| = |b|, and is isoclinic -- '
      'one lane\'s Hopf flow, every orbit a great circle, no plane singled out -- when one generator vanishes; re-indexing by SO(4), '
      '(a, b) -> (g a g^-1, h b h^-1), keeps both rates (residual %s)' % (cap(e6a, -9), cap(inv_ok, -9)),
      e6a < 1e-9 and simple_ok and iso_ok and inv_ok < 1e-9)
rowsg = []
ok6 = True
kq = np.array([0, 0, 1.0])
for al, be in ((1.0, 1.0), (1.0, 0.9), (1.0, 0.5), (1.0, 0.0)):
    M4 = gen4(al * kq, be * kq)
    T = 2 * np.pi / (al + be)
    centre = np.array([1.0, 0, 0, 0])
    tr = [expm(t * M4) @ centre for t in np.linspace(0, T, 201)]
    drift = np.arctan2(tr[-1][3], tr[-1][0]) % (2 * np.pi)
    rho = (al - be) / (al + be)
    diskpt = np.array([0, 1.0, 0, 0])
    lift = max(abs((expm(t * M4) @ diskpt)[3]) for t in np.linspace(0, T, 201))
    ok6 &= abs(drift - 2 * np.pi * rho) < 1e-9 or (abs(rho) < 1e-12 and abs(np.sin(drift)) < 1e-9)
    ok6 &= lift < 1e-12
    rowsg.append('(a, b) = (%.1f, %.1f) k: rho = %.4f, the centre\'s drift along the normal per revolution %.6f = 2 pi rho' % (al, be, rho, r6(drift % (2 * np.pi)) if rho > 0 else 0.0))
for rw in rowsg:
    print('     ' + rw)
check('about the axis k, a galaxy\'s two chiral rotation rates (a, b) split into the disk\'s rotation at a + b and a drift of the whole disk '
      'along its normal at a - b (the disk plane itself stays invariant): per revolution the centre moves 2 pi rho along the normal, '
      'rho = (a - b)/(a + b), from 0 for the balanced, purely planar rotation to 2 pi for one lane alone', ok6)
print('\nchecks passed: %d of %d' % tuple(NPASS))
