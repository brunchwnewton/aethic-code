"""Two references share one event: checks for the paper active_event.
Run: python r520_event.py      (needs numpy and scipy)"""
import itertools
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize

rng = np.random.default_rng(14491)
RES = []
J = np.diag([1., 1., -1.])
ip = lambda a, b: a.conj() @ J @ b


def ok(text, cond):
    RES.append(bool(cond)); print('  %s %s' % ('ok  ' if cond else 'FAIL', text))


def cvec(n=2):
    return rng.normal(size=n) + 1j * rng.normal(size=n)


def ref(zeta):
    zeta = np.asarray(zeta, complex); return np.r_[zeta, 1] / np.sqrt(1 - np.linalg.norm(zeta) ** 2)


def rand_ref(r=.85):
    z = cvec(); return ref(z / np.linalg.norm(z) * r * np.sqrt(rng.uniform()))


def rand_null():
    z = cvec(); return np.r_[z / np.linalg.norm(z), 1]


def refl(T):
    """The reflection that fixes T and reverses what is orthogonal to it."""
    return -np.eye(3) - 2 * np.outer(T, T.conj() @ J)


def apart(A, B):
    """Zero exactly when A and B span one line."""
    return np.linalg.norm(np.cross(A, B)) / (np.linalg.norm(A) * np.linalg.norm(B))


def lift(T, Z):
    return Z / (-ip(T, Z)) - T


def gap(T, ZN, ZM):
    """Zero exactly when the two null lines are one event at T; the same for every element of U(2,1)."""
    return abs(ip(lift(T, ZN), lift(T, ZM)) + 1)


def pair(T, Tp):
    """Phase of T' with <T,T'> = -cosh(rho), and the unit vector u with T' = cosh(rho) T + sinh(rho) u."""
    c0 = ip(T, Tp); Tp = Tp * (-np.conj(c0) / abs(c0)); rho = np.arccosh(abs(c0)); return Tp, rho, (Tp - np.cosh(rho) * T) / np.sinh(rho)


def group():
    S = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); return expm(.6j * J @ (S + S.conj().T) / 2)


def setup():
    w = 0
    for _ in range(300):
        T, Z = rand_ref(), rand_null(); R = refl(T); z = lift(T, Z)
        w = max(w, np.abs(R.conj().T @ J @ R - J).max(), np.abs(R @ R - np.eye(3)).max(), np.abs(R @ T - T).max(), abs(ip(T, z)), abs(ip(z, z) - 1), apart(R @ Z, T - z),
                np.abs(refl(np.exp(.7j) * T) - R).max())
    ok('the reflection at a reference keeps the form, is an involution, does not depend on the phase of the reference, and takes the lift z to -z (worst %.0e)' % w, w < 1e-9)


def axis():
    w = 0; off = 9; drift = 9
    for _ in range(200):
        ZN, ZM = rand_null(), rand_null(); ZM = ZM * (-2 / ip(ZN, ZM))                     # <ZN, ZM> = -2
        for t in rng.uniform(-2, 2, 4):
            G = (np.exp(t) * ZN + np.exp(-t) * ZM) / 2; w = max(w, abs(ip(G, G) + 1), apart(refl(G) @ ZN, ZM))
            z = lift(G, ZN); v = cvec(3); v = v + G * ip(G, v); v = v - z * np.real(ip(z, v))   # a direction at G other than the axis
            v = v / np.sqrt(ip(v, v).real); T2 = np.cosh(.3) * G + np.sinh(.3) * v; drift = min(drift, gap(T2, ZN, ZM)); w = max(w, gap(G, ZN, ZM))
        off = min(off, gap(rand_ref(), ZN, ZM))
        T = rand_ref(); z = lift(T, ZN); w = max(w, abs(ip(T + z, T - z) + 2), np.abs(T - ((T + z) + (T - z)) / 2).max())
    ok('two null lines are one event at every reference of their axis (worst %.0e) and at no other: the overlap of their lifts differs from -1 by at least %.3f at random references, and by at least %.4f after a step of 0.3 off the axis, where 2 tanh^2(0.3) = %.4f' % (w, off, drift, 2 * np.tanh(.3) ** 2), w < 1e-9 and off > 1e-3 and drift > 2 * np.tanh(.3) ** 2 - 1e-9)


def theorem():
    w = w2 = w3 = 0; found = []; least = 9
    for _ in range(120):
        T, Tp = rand_ref(), rand_ref(); Tp, rho, u = pair(T, Tp); Np, Nm = T + u, T - u
        w = max(w, abs(ip(T, u)), abs(ip(u, u) - 1), apart(refl(T) @ Np, Nm), apart(refl(Tp) @ Np, Nm), abs(abs(ip(T, Tp)) - np.cosh(rho)))
        G = refl(Tp) @ refl(T); P = np.linalg.solve(J, np.cross(T, u)).conj()                              # the vector orthogonal to T and u
        w = max(w, np.abs(G @ Np - np.exp(2 * rho) * Np).max(), np.abs(G @ Nm - np.exp(-2 * rho) * Nm).max(), np.abs(G @ P - P).max(), abs(ip(T, P)), abs(ip(u, P)))
        ev = np.linalg.eigvals(G); w = max(w, np.abs(np.sort(np.abs(ev)) - np.array([np.exp(-2 * rho), 1, np.exp(2 * rho)])).max() / np.exp(2 * rho)); assert ip(P, P).real > 0
        # every other event of T is split at T'
        for _ in range(40):
            Z = rand_null(); d = apart(refl(T) @ Z, refl(Tp) @ Z); least = min(least, d / min(apart(Z, Np), apart(Z, Nm)))
        # a search for common events from random starts ends at the two lines of the axis
        f = lambda a: apart(refl(T) @ np.r_[np.cos(a[0]) * np.exp(1j * a[1]), np.sin(a[0]) * np.exp(1j * a[2]), 1], refl(Tp) @ np.r_[np.cos(a[0]) * np.exp(1j * a[1]), np.sin(a[0]) * np.exp(1j * a[2]), 1])
        if len(found) < 60:
            r = minimize(f, rng.uniform(0, 6, 3), method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-13, 'maxiter': 4000}); a = r.x
            Z = np.r_[np.cos(a[0]) * np.exp(1j * a[1]), np.sin(a[0]) * np.exp(1j * a[2]), 1]
            if r.fun < 1e-6: found.append(min(apart(Z, Np), apart(Z, Nm)))
        # (c): the product of the two involutions carries every other null line to one end of the axis
        Z = rand_null(); V = Z.copy()
        for _ in range(int(40 / rho) + 40): V = G @ V; V = V / np.linalg.norm(V)
        w2 = max(w2, apart(V, Np))
        # (d): a third reference off the geodesic separates the two ends; one on it does not
        T3 = rand_ref(); s = rng.uniform(-2, 2); w3 = max(w3, apart(refl(np.cosh(s) * T + np.sinh(s) * u) @ Np, Nm)); assert apart(refl(T3) @ Np, Nm) > 1e-4
    ok('(a) the ends of the geodesic through two references are one event at both; the product of the two reflections has them as eigenlines with the values e^{2 rho}, e^{-2 rho}, and 1 on a positive vector (worst %.0e)' % w, w < 1e-8)
    ok('(a) no other event is common: the distance of the two events of a null line, over its distance from the ends, is at least %.2f in 4800 trials, and %d searches for a common event all end at the ends (worst %.0e)' % (least, len(found), max(found)), least > 1e-3 and len(found) > 20 and max(found) < 1e-5)
    ok('(c) the product of the two involutions carries every other null line to one end of the axis (worst %.0e), so a continuous label that both event maps determine is constant' % w2, w2 < 1e-6)
    ok('(d) the two ends are told apart by every third reference off the geodesic and by none on it (worst on it %.0e)' % w3, w3 < 1e-8)


def split():
    w = 0; rows = []
    for _ in range(400):
        T, Tp = rand_ref(), rand_ref(); Tp, rho, u = pair(T, Tp); z = cvec(3); z = z + T * ip(T, z); z = z / np.sqrt(ip(z, z).real); c = ip(u, z)
        a = ip(lift(Tp, T + z), lift(Tp, T - z)); A = np.cosh(rho) ** 2 - abs(c) ** 2 * np.sinh(rho) ** 2; B = c.imag * np.sinh(2 * rho)
        w = max(w, abs(a - (1 - 2 / (A + 1j * B))), abs(abs(a) ** 2 - (1 - 4 * (A - 1) / (A * A + B * B))), abs(a.real - (1 - 2 * A / (A * A + B * B))))
        for cc in (np.exp(1j * rng.uniform(0, 6)),):                                                               # on the phase circle of u the ray is kept
            zz = cc * u; aa = ip(lift(Tp, T + zz), lift(Tp, T - zz)); w = max(w, abs(abs(aa) - 1), abs(aa + 1) if abs(cc.imag) < 1e-12 else 0)
    T = np.array([0, 0, 1.]); e1, e2 = np.eye(3)[0], np.eye(3)[1]
    for r in (1 / 3, 1 / np.sqrt(2)):
        rho = np.arctanh(r); Tp = np.cosh(rho) * T + np.sinh(rho) * e1; g = np.eye(3); g[0, 0] = g[2, 2] = np.cosh(rho); g[0, 2] = g[2, 0] = np.sinh(rho)
        l = [np.linalg.solve(g, lift(Tp, T + s * e2)) for s in (1, -1)]; a = ip(l[0], l[1]); rows.append((r, l[0][:2].real, a.real))
    print('      the event of the lifts +-e2: at tanh(rho) = 1/3 its lifts are (%.4f, +-%.4f), overlap %.4f; at 1/sqrt(2) they are (%.4f, +-%.4f), overlap %.1e' % (rows[0][1][0], rows[0][1][1], rows[0][2], rows[1][1][0], rows[1][1][1], rows[1][2]))
    ok('the two lifts of a former event have the overlap 1 - 2/(A + iB) at the second reference, and are one ray there exactly on the phase circle of the axis (worst %.0e); at cosh^2(rho) = 2 the event across the axis becomes two orthogonal rays' % w,
       w < 1e-9 and abs(rows[0][2] + 7 / 9) < 1e-12 and abs(rows[1][2]) < 1e-12 and abs(np.arccosh(np.sqrt(2)) - np.log(1 + np.sqrt(2))) < 1e-12)


def moves():
    w = 0
    for _ in range(300):
        g, T, Z = group(), rand_ref(), rand_null(); w = max(w, np.abs(g.conj().T @ J @ g - J).max(), apart(refl(g @ T) @ (g @ Z), g @ refl(T) @ Z))
    ok('moving the reference and the null lines together keeps every coincidence: the involution at gT of gN is g of the involution at T of N (worst %.0e)' % w, w < 1e-8)
    w = 0
    for _ in range(300):                                                                                         # the real slice: events are the chords through the reference
        x = rng.uniform(-1, 1, 2) * .6; T = ref(x); f = rng.uniform(0, 2 * np.pi); N = np.array([np.cos(f), np.sin(f), 1.]); M = refl(T) @ N; M = (M / M[2])
        w = max(w, abs(M.imag).max(), abs(M[0].real ** 2 + M[1].real ** 2 - 1), abs((M[0].real - N[0]) * (x[1] - N[1]) - (M[1].real - N[1]) * (x[0] - N[0])))
    r = 1 / np.sqrt(2); M = refl(ref([r, 0])) @ np.array([0, 1, 1.]); M = M / M[2]
    ok('in the real slice the partner of a null line at a reference is the other end of the chord through the reference (worst %.0e); from (0, 1) through (1/sqrt 2, 0) it is (%.4f, %.4f)' % (w, M[0].real, M[1].real),
       w < 1e-9 and abs(M[0].real - 2 * r / (1 + r * r)) < 1e-12 and abs(M[1].real - (r * r - 1) / (1 + r * r)) < 1e-12)


def records():
    def comps(n, parts):
        p = list(range(n))
        def f(i):
            while p[i] != i: i = p[i]
            return i
        for part in parts:
            for block in part:
                for a in block[1:]: p[f(a)] = f(block[0])
        return [f(i) for i in range(n)]
    def rand_part(n):
        lab = rng.integers(0, 3, n); return [list(np.where(lab == k)[0]) for k in set(lab)]
    c = comps(4, ([[0, 1], [2], [3]], [[0], [1, 2], [3]])); good = c[0] == c[1] == c[2] != c[3]
    for _ in range(60):
        n = 6; P1, P2 = rand_part(n), rand_part(n); c = comps(n, (P1, P2)); blk = lambda P: {i: k for k, b in enumerate(P) for i in b}; b1, b2 = blk(P1), blk(P2)
        for lab in itertools.product(range(3), repeat=n):
            both = all(lab[i] == lab[j] for i in range(n) for j in range(n) if b1[i] == b1[j] or b2[i] == b2[j])
            good &= both == all(lab[i] == lab[j] for i in range(n) for j in range(n) if c[i] == c[j])
        good &= len({(b1[i], b2[i]) for i in range(n)}) >= max(len(P1), len(P2))
    # precedence: contract the common components; a strict common order exists exactly when the contracted arrows have no cycle
    def order_exists(c, arrows):
        nodes = sorted(set(c)); E = {(c[a], c[b]) for a, b in arrows}
        if any(a == b for a, b in E): return False
        left = set(nodes)
        while left:
            free = [v for v in left if not any(b == v and a in left for a, b in E)]
            if not free: return False
            left -= set(free)
        return True
    c = comps(4, ([[0, 1], [2], [3]], [[0], [1, 2], [3]])); good &= (not order_exists(c, [(0, 2)])) and order_exists(c, [(0, 3)])
    for _ in range(300):
        n = 5; c = comps(n, (rand_part(n), rand_part(n))); arrows = [tuple(rng.choice(n, 2, replace=False)) for _ in range(rng.integers(1, 4))]; nodes = sorted(set(c))
        brute = any(all(rk[nodes.index(c[a])] < rk[nodes.index(c[b])] for a, b in arrows) for rk in itertools.product(range(len(nodes)), repeat=len(nodes)))
        good &= brute == order_exists(c, arrows)
    ok('finite records: a label that each of two records determines is one that is constant on the components of their union, the pooled records give the intersections of the cells, and a strict common order exists exactly without a cycle', good)


def selected():
    w = 0; moved = []; kept = []
    for _ in range(12):
        m = 5; Z = [rand_null() for _ in range(m)]; wt = rng.dirichlet(np.ones(m) * 4)
        while wt.max() >= .45: wt = rng.dirichlet(np.ones(m) * 4)
        def best(wt):
            F = lambda x: np.inf if x @ x >= 1 else sum(q * np.log(abs(ip(ref(x[:2] + 1j * x[2:]), z)) ** 2) for q, z in zip(wt, Z))
            sols = [minimize(F, rng.uniform(-.3, .3, 4), method='Nelder-Mead', options={'xatol': 1e-11, 'fatol': 1e-14, 'maxiter': 20000}).x for _ in range(3)]
            return ref(sols[0][:2] + 1j * sols[0][2:]), max(np.abs(s - sols[0]).max() for s in sols)
        T, sp = best(wt); w = max(w, sp, np.abs(sum(q * lift(T, z) for q, z in zip(wt, Z))).max())
        w2 = wt * .8; w2[0] += .2                                                                                  # one record gains weight
        T2, sp2 = best(w2); T2, rho, u = pair(T, T2); moved.append(rho); kept.append(apart(refl(T2) @ (T + u), T - u))
        z = cvec(3); z = z + T * ip(T, z); z = z - u * ip(u, z); z = z / np.sqrt(ip(z, z).real); assert apart(refl(T2) @ (T + z), T - z) > 1e-4
    ok('records of weights below one half select one reference, where the weighted lifts sum to zero (worst %.0e); a change of the weights moves it (by %.2f to %.2f) and keeps exactly the event on the axis of the move (worst %.0e)' % (w, min(moved), max(moved), max(kept)), w < 1e-5 and min(moved) > .01 and max(kept) < 1e-5)


def main():
    setup(); axis(); theorem(); split(); moves(); records(); selected()
    print('%d of %d hold' % (sum(RES), len(RES)))
    return all(RES)


if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
