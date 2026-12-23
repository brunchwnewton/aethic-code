"""localization_checks.py -- R1437: Claude's independent checks of the localization edition (Dec 21, 2026).
Paper I, Subsection sec:centradedef: the test for a map between renderings on finite examples.
Paper II, Subsection sec:visibility: the scalar result (what two sign quotients at distinct references miss) and the tensor
counterexample, tested against random smooth test fields made invariant under each event involution, with the involution's
differential taken by finite differences rather than from the closed formula. NumPy only, seconds.
"""
import numpy as np

rng = np.random.default_rng(1437)
res = []


def check(name, ok, text):
    res.append(bool(ok))
    print(('PASS ' if ok else 'FAIL ') + name + '. ' + text)


def B(z, t):
    a = np.tanh(t)
    return np.array([z[0] - a, z[1] / np.cosh(t)]) / (1 - a * z[0])


def r4(z):
    return np.r_[z.real, z.imag]


def c2(x):
    return np.array([x[0] + 1j * x[2], x[1] + 1j * x[3]])


t = 0.4
S = lambda z: -z
Sp = lambda z: B(-B(z, t), -t)          # the event involution of the moved reference, read in the first frame
U = lambda z, n=1: B(z, 2 * n * t)


def dmap(f, z, v, h=1e-6):
    x, w = r4(z), r4(v)
    return (r4(f(c2(x + h * w))) - r4(f(c2(x - h * w)))) / (2 * h)


# --- the test for a map between renderings, on finite examples
def key(M):
    M = np.asarray(M)
    return tuple(np.round(np.r_[M.real.ravel(), np.imag(M).ravel()], 7) + 0.0)


rays = lambda z: key(np.outer(z, z.conj()))
signs = lambda z: key(np.outer(r4(z), r4(z)))
pts = []
for _ in range(30):
    z = rng.normal(size=2) + 1j * rng.normal(size=2); z /= np.linalg.norm(z)
    pts += [z, -z, 1j * z]


def factors(p1, p2, pts=pts):
    seen = {}
    for z in pts:
        k = p1(z)
        if k in seen and seen[k] != p2(z):
            return False
        seen[k] = p2(z)
    return True


check('L1', factors(signs, rays) and not factors(rays, signs),
      'at one reference the ray report is a function of the sign report, and not conversely (z and iz)')
moved = lambda z: signs(B(z, t))
pts2 = pts + [B(-B(z, t), -t) for z in pts]  # add the partner of each lift under the moved reference's involution
check('L2', not factors(signs, moved, pts2) and not factors(moved, signs, pts2),
      'a moved reference defeats both implications: neither sign report is a function of the other')

# --- the involutions
err = 0
for _ in range(200):
    z = rng.normal(size=2) + 1j * rng.normal(size=2); z /= np.linalg.norm(z)
    err = max(err, np.abs(Sp(Sp(z)) - z).max(), np.abs(S(Sp(z)) - U(z)).max(), np.abs(S(U(S(z))) - U(z, -1)).max())
check('L3', err < 1e-12, "S' is an involution, S S' = U = B_{2t} and S U S = U^{-1} (max error %.1e)" % err)

# --- the scalar result: the only atoms invisible to both covers
e1 = np.array([1, 0j])
check('L4', np.allclose(Sp(e1), -e1) and np.allclose(Sp(-e1), e1),
      "both involutions exchange e1 and -e1, so b(delta_e1 - delta_-e1) is odd under both and invisible to both reports")
# a generic odd atom pair is seen by the moved reference
seen = []
for _ in range(500):
    z = rng.normal(size=2) + 1j * rng.normal(size=2); z /= np.linalg.norm(z)
    # mu = delta_z - delta_{-z} is odd under S; it is odd under S' only if S'(z) = -z
    seen.append(np.linalg.norm(Sp(z) + z))
check('L5', min(seen) > 1e-3, 'for 500 random z the atom pair delta_z - delta_-z is not odd under S\' (smallest gap %.3f)' % min(seen))

# --- the tensor counterexample: P = sum_n U^n_*(v v delta_z) - S_*(same), z = e2, v = i e2
z0 = np.array([0, 1 + 0j]); v0 = 1j * z0
N = 60
atoms = []
for n in range(-N, N + 1):
    p = U(z0, n); w = c2(dmap(lambda q: U(q, n), z0, v0))
    atoms.append((p, w, 1.0))
    atoms.append((-p, -w, -1.0))
norms = [np.linalg.norm(a[1]) for a in atoms[::2]]
check('L6', np.allclose(norms, [1 / np.cosh(2 * n * t) for n in range(-N, N + 1)], atol=1e-8) and all(a[0][1].real > 0 and abs(a[0][1].imag) < 1e-12 for a in atoms[::2]),
      'the pushed tangent at U^n z has length sech(2nt), and U^n z has positive real second coordinate, so the two orbits are disjoint')


def rand_field():
    """a random smooth symmetric 2-tensor field on R^4 restricted to the sphere: k(x)(a, a) = a^T A(x) a"""
    A0 = rng.normal(size=(4, 4)); A0 = A0 + A0.T
    A1 = rng.normal(size=(4, 4, 4)); A1 = A1 + A1.transpose(0, 2, 1)
    A2 = rng.normal(size=(4, 4, 4, 4)); A2 = A2 + A2.transpose(0, 1, 3, 2)
    return lambda x, a: a @ (A0 + np.tensordot(x, A1, 1) + np.tensordot(np.outer(x, x), A2, 2)) @ a


def invariant(k, f):
    """average of k with its pullback by the involution f: an f-invariant test field (the pullback of a base tensor)"""
    def h(z, w):
        return 0.5 * (k(r4(z), r4(w)) + k(r4(f(z)), dmap(f, z, w)))
    return h


worst = 0
scale = 0
for _ in range(5):
    k = rand_field()
    for f in (S, Sp):
        h = invariant(k, f)
        pair = sum(s * h(p, w) for p, w, s in atoms)
        one = sum(abs(h(p, w)) for p, w, s in atoms)
        worst = max(worst, abs(pair)); scale = max(scale, one)
check('L7', worst < 1e-6 * scale and scale > 1e-2,
      'P pairs to zero with test fields invariant under S and under S\' (largest |pairing| %.1e against a sum of magnitudes %.2f)' % (worst, scale))
k = rand_field()
gen = sum(s * k(r4(p), r4(w)) for p, w, s in atoms)
check('L8', abs(gen) > 1e-3, 'a generic test field that is not invariant does see P (pairing %.3f), so P is not zero' % gen)

# --- the restricted extraction: a response is a metric response exactly when it annihilates ker J
Jm = rng.normal(size=(3, 5))
ker = np.linalg.svd(Jm)[2][3:].T
l_good = rng.normal(size=3) @ Jm
l_bad = l_good + ker[:, 0]
m, *_ = np.linalg.lstsq(Jm.T, l_good, rcond=None)
check('L9', np.allclose(Jm.T @ m, l_good) and np.allclose(l_good @ ker, 0) and not np.allclose(l_bad @ ker, 0),
      'a functional on upstream variations factors through J exactly when it annihilates ker J')

print('\n%d of %d checks passed' % (sum(res), len(res)))
