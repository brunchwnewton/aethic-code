"""Two references share one event: checks for the paper active_event.
Run: python r520_event.py      (needs numpy and scipy)"""
import itertools
from collections import Counter, defaultdict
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


class Names:
    """Null lines by number: two vectors are one line when their representatives (z, 1) agree to 1e-9."""
    def __init__(self):
        self.p = np.zeros((0, 2), complex)

    def __call__(self, Z):
        z = Z[:2] / Z[2]
        if len(self.p):
            d = np.abs(self.p - z).max(1); i = int(np.argmin(d))
            if d[i] < 1e-9: return i
        self.p = np.vstack([self.p, z]); return len(self.p) - 1


def report(nm, T, L):
    """The events at T of a list of null lines, without order."""
    R = refl(T); return Counter(frozenset((nm(Z), nm(R @ Z))) for Z in L)


def recover(R):
    """Two unordered lists of events give the null lines. A line can be on the list only if both of its events are reported.
    An event with one open line gives the number of that line. Take it off and go on. What is left has a loop."""
    val = {(j, e): c for j in (0, 1) for e, c in R[j].items()}; ends = defaultdict(dict)
    for (j, e) in val:
        for i in e: ends[i][j] = (j, e)
    lines = {i: tuple(x.values()) for i, x in ends.items() if len(x) == 2}; at = defaultdict(set)
    for i, x in lines.items():
        for n in x: at[n].add(i)
    out = Counter(); todo = list(val)
    while todo:
        n = todo.pop()
        if val[n] == 0 or len(at[n]) == 1:
            c = val[n]
            for i in list(at[n]):
                out[i] += c
                for m in lines[i]:
                    if m != n: val[m] -= c; todo.append(m)
                    at[m].discard(i)
            val[n] = 0
    return +out, [v for v in val.values() if v]


def unmatched():
    """Reports that nobody has matched. Own random numbers, so that the checks above keep theirs."""
    global rng
    rng = np.random.default_rng(1498); bad = 0
    for _ in range(200):
        nm = Names(); Ts = [rand_ref(), rand_ref()]; L = [rand_null() for _ in range(12)]; L += [L[0], L[3], L[3]]              # general position, with repetitions
        Z = rand_null(); chain = [Z]
        for i in range(9): Z = refl(Ts[i % 2]) @ Z; Z = Z / Z[2]; chain.append(Z)
        L += [chain[i] for i in rng.choice(10, 7)]; L = [L[i] for i in rng.permutation(len(L))]                                  # and some on one chain
        found, rest = recover([report(nm, T, L) for T in Ts]); bad += found != Counter(nm(Z) for Z in L) or bool(rest)
    ok('200 lists of 22 null lines, reported to two references without order and without a matching: the two lists of events give back every one (wrong %d)' % bad, bad == 0)
    nm = Names(); T, T2, T3 = ref([.2, .1j]), ref([-.3j, .25]), ref([.1, -.4]); T2, rho, u = pair(T, T2); P, M = T + u, T - u; L = [P, P, P, M, rand_null()]
    found, rest = recover([report(nm, t, L) for t in (T, T2)]); r3 = report(nm, T3, L); e = lambda Z: frozenset((nm(Z), nm(refl(T3) @ Z)))
    ok('of three N+ and one N- only the sum comes back (%s), and a third reference counts them apart (%d and %d)' % (rest, r3[e(P)], r3[e(M)]), rest == [4, 4] and (r3[e(P)], r3[e(M)]) == (3, 1))
    nm = Names(); Ts = [rand_ref(.5), rand_ref(.5)]; Z = rand_null(); chain = [Z]
    for i in range(19): Z = refl(Ts[i % 2]) @ Z; Z = Z / Z[2]; chain.append(Z)
    A, B = chain[0::2], chain[1::2]; d = [sum((report(nm, t, A) - report(nm, t, B)).values()) for t in Ts]
    ok('the odd and the even lines of a chain of 20 have none in common, and their reports differ at the one reference in %d and at the other in %d of 10 events' % tuple(d), d == [0, 1] and not {nm(Z) for Z in A} & {nm(Z) for Z in B})
    n = 60; L = [rand_null() for _ in range(n)]; T, T2 = rand_ref(), rand_ref(); a, b = [np.cross(T, Z) for Z in L], [np.cross(T2, Z) for Z in L]; hit, miss = 0, 9
    for i in range(n):
        for j in range(n):
            p = np.cross(a[i], b[j]); q = abs(ip(p, p)) / np.vdot(p, p).real                                                   # where the two complex lines meet
            if i == j: hit = max(hit, q)
            else: miss = min(miss, q)
    ok('spin rays as well: the rays of one null line at two references meet in a null line (worst %.0e), and of %d other pairs none does (nearest %.0e)' % (hit, n * (n - 1), miss), hit < 1e-11 and miss > 1e-6)
    w = 0
    for _ in range(40):
        T = rand_ref(); z = cvec(3); z = z + T * ip(T, z); z /= np.sqrt(ip(z, z).real); u = cvec(3); u = u + T * ip(T, u); u /= np.sqrt(ip(u, u).real); r = 1e-4
        T2 = np.cosh(r) * T + np.sinh(r) * u; a1 = ip(lift(T2, T + z), lift(T2, T - z)); w = max(w, abs(np.sqrt(max(1 - abs(a1) ** 2, 0)) / (2 * r * np.sqrt(1 - abs(ip(u, z)) ** 2)) - 1))
    ok('a small move by rho parts the two rays of an event by the angle 2 rho sqrt(1 - |c|^2) (worst relative %.0e); for c = 0 the transition probability is 0 at tanh rho = 1/sqrt 2 and %.3f at 0.95' % (w, (2 * .95 ** 2 - 1) ** 2), w < 1e-3)


def totals():
    """Two lists of events are the reports of one list of null lines exactly when their running totals along every chain interlace."""
    bad = back = 0; yes = 0
    for _ in range(400):
        n = int(rng.integers(2, 7)); nm = Names(); Ts = [rand_ref(.5), rand_ref(.5)]; Z = rand_null(); chain = [Z]
        for i in range(2 * n): Z = refl(Ts[i % 2]) @ Z; Z = Z / Z[2]; chain.append(Z)              # links 0..2n; neighbors share an event of T, then of T'
        k = rng.integers(0, 4, 2 * n + 1); k[0] = k[-1] = 0                                          # numbers on the links, none far out
        L = [Z for Z, c in zip(chain, k) for _ in range(int(c))]; r = [report(nm, t, L) for t in Ts]
        ev = lambda t, i: frozenset((nm(chain[i]), nm(chain[i + 1])))
        e = np.array([r[0][ev(0, 2 * j)] for j in range(n)]); f = np.array([r[1][ev(1, 2 * j + 1)] for j in range(n)]); A, B = np.cumsum(e), np.cumsum(f)
        back += not (np.all(A - np.r_[0, B[:-1]] == k[1::2]) and np.all(B - A == k[2::2]))
        e2 = np.maximum(e + rng.integers(-1, 2, n) * (rng.random(n) < .4), 0); f2 = f.copy(); A, B = np.cumsum(e2), np.cumsum(f2)
        rule = bool(np.all(np.r_[0, B[:-1]] <= A) and np.all(A <= B) and A[-1] == B[-1])
        M = np.zeros((2 * n, 2 * n - 1)); c = np.r_[e2, f2].astype(float)                            # unknown numbers on the links 1..2n-1
        for j in range(n):
            for i in (2 * j, 2 * j + 1, 2 * j + 2):
                if 0 < i < 2 * n and i < 2 * j + 2: M[j, i - 1] = 1
                if 0 < i < 2 * n and i > 2 * j: M[n + j, i - 1] = 1
        x, *_ = np.linalg.lstsq(M, c, rcond=None); exists = bool(np.linalg.norm(M @ x - c) < 1e-9 and x.min() > -1e-9); bad += rule != exists; yes += exists
    ok('running totals: on 400 chains the differences of the totals are the numbers of the null lines (wrong %d), and two altered lists have a common list in %d cases, exactly where the totals interlace (wrong %d)' % (back, yes, bad), back == 0 and bad == 0 and 40 < yes < 360)
    from scipy.spatial import cKDTree
    n, eps = 6000, .05; T, T2 = ref([0, 0]), ref([.5, .2j]); z = rng.normal(size=(2, n, 4)); z /= np.linalg.norm(z, axis=2)[..., None]
    null = lambda v: np.c_[v[:, 0] + 1j * v[:, 1], v[:, 2] + 1j * v[:, 3], np.ones(len(v))]; flat = lambda Z: (lambda w: np.c_[w.real, w.imag])(Z[:, :2] / Z[:, 2:])
    a, b = null(z[0]), null(z[1]); ta = cKDTree(np.r_[flat(a), flat(a @ refl(T).T)]); tb = cKDTree(np.r_[flat(b), flat(b @ refl(T2).T)])
    hits = ta.count_neighbors(tb, eps); want = 8 / (3 * np.pi) * eps ** 3 * n * n
    ok('null lines spread evenly, lifts equal within 0.05: %d of 36 million pairs of events share a null line by mistake, 8 eps^3/3 pi gives %.0f' % (hits, want), abs(hits / want - 1) < .1)


def measures():
    """The statement for measures. For Z = a(T+u) + b(T-u) + cP put h = |a/b|. The reflections at T and at T' take ln h to -ln h and to
    4 rho - ln h, so the null lines with 1 < h < exp(2 rho) meet every chain once, and totals can be taken over parts of this set."""
    global rng
    rng = np.random.default_rng(1504); w = 0; once = 0; n_try = 300
    for _ in range(n_try):
        while True:
            T, T2 = rand_ref(.7), rand_ref(.7); T2, rho, u = pair(T, T2)
            if rho > .3: break
        h = lambda Z: abs(ip(T - u, Z)) / abs(ip(T + u, Z)); R, R2 = refl(T), refl(T2); Z = rand_null()
        w = max(w, abs(h(R2 @ R @ Z) / h(Z) / np.exp(4 * rho) - 1), abs(h(R @ Z) * h(Z) - 1), abs(h(R2 @ Z) * h(Z) / np.exp(4 * rho) - 1))
        orbit = [Z]; A = B = Z
        for i in range(60):
            A = (R, R2)[i % 2] @ A; A = A / A[2]; B = (R2, R)[i % 2] @ B; B = B / B[2]; orbit += [A, B]
        once += sum(1 < h(W) < np.exp(2 * rho) for W in orbit) == 1
    ok('for Z = a(T+u) + b(T-u) + cP the number h = |a/b| is inverted by the reflection at T, taken to exp(4 rho)/h by that at T\' and multiplied by exp(4 rho) by both (worst %.0e), '
       'and of 121 null lines of a chain exactly one has 1 < h < exp(2 rho) (%d of %d chains)' % (w, once, n_try), w < 1e-9 and once == n_try)

    def place(Z, T, u, rho, R, R2):
        """The null line of the chain of Z with 1 < h < exp(2 rho), the kind of Z (0: it links the events e_j and e'_j, 1: e'_j and e_(j+1)) and j."""
        L = np.log(abs(ip(T - u, Z)) / abs(ip(T + u, Z))); q = int(np.floor(L / (2 * rho))); kind = q % 2; j = -q // 2 if kind == 0 else (q - 1) // 2
        x = R2 @ Z if kind else Z; G = R @ R2                                       # G = (reflection at T)(reflection at T') takes ln h to ln h - 4 rho
        Gi = np.linalg.inv(G)
        for _ in range(abs(j)): x = (Gi if j > 0 else G) @ x
        return x / x[2], kind, j

    bad = 0; cases = 0; miss_chain = []; miss_set = []
    for _ in range(120):
        while True:
            T, T2 = rand_ref(.6), rand_ref(.6); T2, rho, u = pair(T, T2)
            if rho > .4: break
        R, R2 = refl(T), refl(T2); arg = (T, u, rho, R, R2); L = [rand_null() for _ in range(30)]
        for Z in list(L[:8]):                                                       # some chains with several lines, some lines twice
            W = Z
            for i in range(int(rng.integers(1, 5))): W = (R, R2)[i % 2] @ W; W = W / W[2]
            L += [W, Z]
        inE = lambda x: (x[0] / x[2]).real > 0                                       # a part E of the set that meets every chain once
        def totals(L1, L2):
            """Running totals over E of the report of L1 at T and of the report of L2 at T'. Each event is placed by its other null line."""
            nu, nup = Counter(), Counter()
            for Z in L1:
                x, kind, j = place(R @ Z, *arg)
                if inE(x): nu[j if kind == 0 else j + 1] += 1
            for Z in L2:
                x, kind, j = place(R2 @ Z, *arg)
                if inE(x): nup[j] += 1
            lo = min(list(nu) + list(nup) + [0]) - 1; hi = max(list(nu) + list(nup) + [0]) + 1; js = range(lo, hi + 1)
            A = np.cumsum([nu[j] for j in js]); Ap = np.cumsum([nup[j] for j in js]); return js, A, Ap
        js, A, Ap = totals(L, L); direct = Counter()
        for Z in L:
            x, kind, j = place(Z, *arg)
            if inE(x): direct[(kind, j)] += 1
        for i, j in enumerate(js):
            if i == 0: continue
            bad += A[i] - Ap[i - 1] != direct[(0, j)] or Ap[i] - A[i] != direct[(1, j)]; cases += 2
        L1 = [Z for Z in L if inE(place(Z, *arg)[0])]; L2 = [Z for Z in L if not inE(place(Z, *arg)[0])]
        js, A, Ap = totals(L1, L2); miss_set.append((A[-1] - Ap[-1]) / max(len(L1), 1))
    ok('totals over a part E of that set: in 120 lists of 46 null lines the differences of the running totals over E are the numbers of the lines in each image of E (wrong %d of %d)' % (bad, cases), bad == 0)
    n = 4000; T, T2 = ref([0, 0]), ref([.5, .2j]); T2, rho, u = pair(T, T2); R, R2 = refl(T), refl(T2); arg = (T, u, rho, R, R2); L = [rand_null() for _ in range(n)]
    xs = [place(Z, *arg)[0] for Z in L]; inE = lambda x: (x[0] / x[2]).real > 0; n1 = sum(inE(x) for x in xs)
    chains = Counter(tuple(np.round(x[:2] / x[2], 8)) for x in xs)
    ok('a report at T from null lines whose chains meet E and a report at T\' from the others, each line with the weight 1/n, n = %d: no chain holds more than %.1e of either, '
       'so chain by chain the totals miss by that at most, and over E they are %.2f against 0 (120 smaller lists: %.2f)' % (n, max(chains.values()) / n, n1 / n, min(miss_set)),
       max(chains.values()) == 1 and n1 > 0 and min(miss_set) == 1)


def stable():
    """Three references off one geodesic fix a population stably, two do not."""
    def tv(nm, Ts, mu):                                                     # mu = list of (line, number); sums of |numbers| of the events at each reference
        out = []
        for T in Ts:
            c = {}
            for Z, q in mu: k = frozenset((nm(Z), nm(refl(T) @ Z))); c[k] = c.get(k, 0) + q
            out.append(sum(abs(v) for v in c.values()))
        return out
    c3, s3 = np.cos(2 * np.pi / 3), np.sin(2 * np.pi / 3); tri = lambda r: [ref([np.tanh(r), 0]), ref([np.tanh(r) * c3, np.tanh(r) * s3]), ref([np.tanh(r) * c3, -np.tanh(r) * s3])]; rows = []
    for n in (5, 10, 20):
        nm = Names(); T, T2, T3 = ref([0, 0]), ref([.6, 0]), ref([.1 + .3j, .4]); Z = rand_null(); mu = []
        for _ in range(n): M = refl(T) @ Z; M = M / M[2]; mu += [(Z, 1 / n), (M, -1 / n)]; Z = refl(T2) @ M; Z = Z / Z[2]
        rows.append(tv(nm, (T, T2, T3), mu))
    ok('two lists of n lines without a common one agree at one reference and differ in one line of n at the other: %s; a third reference sees all of the difference (%s)' % ([round(r[1] / 2, 3) for r in rows], [round(r[2] / 2, 3) for r in rows]),
       all(abs(r[0]) < 1e-9 and abs(r[1] / 2 - 1 / n) < 1e-9 and abs(r[2] / 2 - 1) < 1e-9 for r, n in zip(rows, (5, 10, 20))))
    side = .97; r = np.arcsinh(np.sinh(side / 2) / s3); Ts = tri(r); n = 200000; z = rng.normal(size=(n, 4)); z /= np.linalg.norm(z, axis=1)[:, None]; Z = np.c_[z[:, 0] + 1j * z[:, 1], z[:, 2] + 1j * z[:, 3], np.ones(n)]
    half = lambda Z, T: (lambda a: 2 * a.real / (1 + abs(a) ** 2) >= np.tanh(2 * r) - 1e-12)(Z[:, :2] @ (T[:2] / np.linalg.norm(T[:2])).conj())
    D = [half(Z, T) for T in Ts]; full = []
    for T, d in zip(Ts, D): M = Z @ refl(T).T; M = M / M[:, 2:]; full.append(bool(np.all(d | half(M, T))))
    ok('three references with the sides 0.97 have disjoint halves, one each (in common: %d of %d lines; a half and its image are everything: %s)' % (sum((D[i] & D[j]).sum() for i, j in ((0, 1), (0, 2), (1, 2))), n, full), all(full) and not any((D[i] & D[j]).any() for i, j in ((0, 1), (0, 2), (1, 2))))
    low = 9.
    for _ in range(300):
        nm = Names(); Zs = [rand_null() for _ in range(3)]
        for _ in range(9): Zs.append((lambda M: M / M[2])(refl(Ts[int(rng.integers(3))]) @ Zs[int(rng.integers(len(Zs)))]))
        seen, mu = set(), []
        for Z1 in Zs:
            if nm(Z1) not in seen: seen.add(nm(Z1)); mu.append((Z1, rng.normal()))
        for _ in range(60): i = int(rng.integers(len(mu))); trial = mu[:i] + [(mu[i][0], rng.normal())] + mu[i + 1:]; mu = min((mu, trial), key=lambda m: sum(tv(nm, Ts, m)) / sum(abs(q) for _, q in m))
        low = min(low, sum(tv(nm, Ts, mu)) / sum(abs(q) for _, q in mu))
    ok('there the differences of the three reports add up to no less than the difference of the lists (least %.3f of it on 300 lists made to be hard)' % low, low >= 1 - 1e-9)


def sums():
    """Sums of functions of the events, on the circle of null lines with real coordinates: three references reach everything, two only what is alike on the two ends."""
    from scipy.optimize import linprog
    x = np.r_[np.arange(181) * 2 * np.pi / 181, 0, np.pi]; Ts = [ref([0, 0]), ref([.6, 0]), ref([0, .6])]
    def angle(T):                                                             # the direction of the lift at T, twice it is a function of the event
        r = np.linalg.norm(T[:2] / T[2]); d = np.angle((T[0] + 1j * T[1]).real + 1j * T[1].real) if r else 0.; c, s = np.cosh(np.arctanh(r)), np.sinh(np.arctanh(r))
        return np.arctan2(np.sin(x - d), np.cos(x - d) * c - s)
    def miss(h, refs, K):
        B = np.column_stack([np.ones(len(x))] + [g(2 * k * angle(T)) for T in refs for k in range(1, K + 1) for g in (np.cos, np.sin)]); n = B.shape[1]; one = np.ones((len(x), 1))
        return linprog(np.r_[np.zeros(n), 1], A_ub=np.vstack([np.hstack([B, -one]), np.hstack([-B, -one])]), b_ub=np.r_[h, -h], bounds=[(-300, 300)] * n + [(0, None)], method='highs').fun
    a = [miss(np.sin(3 * x), Ts[:2], K) for K in (1, 2, 4, 8, 16)]; b = [miss(np.cos(3 * x), Ts[:2], K) for K in (1, 4, 8)]; c = [miss(np.cos(3 * x), Ts, K) for K in (1, 2, 4)]
    ok('sums of functions of the events: for two references sin 3x, alike on the two ends, is missed by %s and cos 3x, which is not, by %s; for three cos 3x is missed by %s' % tuple([round(float(q), 3) for q in r] for r in (a, b, c)),
       all(p > q for p, q in zip(a, a[1:])) and a[-1] < .4 and min(b) > 1 - 1e-6 and c[-1] < 1e-2)


def main():
    setup(); axis(); theorem(); split(); moves(); records(); selected(); unmatched(); totals(); measures(); stable(); sums()
    print('%d of %d hold' % (sum(RES), len(RES)))
    return all(RES)


if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
