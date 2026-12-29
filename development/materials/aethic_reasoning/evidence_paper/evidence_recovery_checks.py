# Checks for "Dempster's Rule as a Quotient" (first titled "Recovering Conflict from Evidence Products and Their Quotients"): the results added after the reviews of
# December 13, 2026 (Example ex:regrouped, Remark rem:unions, Lemma lem:allframe, Propositions prop:linear, prop:dest-nd,
# prop:dest-first, prop:restricted, prop:neutral and prop:rank), and Lemma lem:dkwitness with Proposition prop:restricted-k,
# added after the review of December 14, 2026. Standard library only; exact rational arithmetic; no random sampling.
# Run: python3 evidence_recovery_checks.py        The earlier statements are checked by evidence_checks.py.
import itertools, math
from fractions import Fraction as Fr


def subsets(X, nonempty=True):
    X = sorted(X)
    out = []
    for r in range(1 if nonempty else 0, len(X) + 1):
        out += [frozenset(c) for c in itertools.combinations(X, r)]
    return out


def conj(m1, m2):
    """Unnormalized conjunctive combination, the empty set included."""
    out = {}
    for S, x in m1.items():
        for T, y in m2.items():
            out[S & T] = out.get(S & T, 0) + x * y
    return {S: v for S, v in out.items() if v != 0}


def conflicts(m1, m2):
    out = {}
    for S, x in m1.items():
        for T, y in m2.items():
            if not (S & T):
                out[(S, T)] = out.get((S, T), 0) + x * y
    return out


def lin(*terms):
    out = {}
    for c, m in terms:
        for S, v in m.items():
            out[S] = out.get(S, 0) + c * v
    return {S: v for S, v in out.items() if v != 0}


def cat(F):
    return {frozenset(F): Fr(1)}


def in_Dk(m, Om, k):
    """A mass function with positive mass on the frame and no focal set of fewer than k values."""
    return (sum(m.values()) == 1 and all(v > 0 for v in m.values()) and frozenset() not in m
            and all(S <= Om for S in m) and m.get(Om, 0) > 0 and all(len(S) >= k for S in m))


def s_(F, Om):
    return lin((Fr(1, 2), cat(Om)), (Fr(1, 2), cat(F)))


def commonality(u, R):
    return sum(v for S, v in u.items() if R <= S)


def find(par, x):
    while par[x] != x:
        par[x] = par[par[x]]
        x = par[x]
    return x


# 1. Example ex:regrouped
Om = frozenset('abcde')
A, B, C = frozenset('abc'), frozenset('bcde'), frozenset('de')
left = (conj(s_(A, Om), s_(B, Om)), s_(C, Om))
right = (s_(A, Om), conj(s_(B, Om), s_(C, Om)))
for m in left + right:
    assert in_Dk(m, Om, 2)
assert conj(*left) == conj(*right)
assert conj(*left)[Om] == Fr(1, 8) and conj(*left)[frozenset()] == Fr(1, 4)
assert conflicts(*left) == {(A, C): Fr(1, 8), (frozenset('bc'), C): Fr(1, 8)}
assert conflicts(*right) == {(A, C): Fr(1, 4)}
dp = lambda m1, m2: lin(*[(w, {S | T: 1}) for (S, T), w in conflicts(m1, m2).items()])
assert dp(*left) == {Om: Fr(1, 8), B: Fr(1, 8)} and dp(*right) == {Om: Fr(1, 4)}
print('Example ex:regrouped: one conjunctive combination (1/8 on the frame, conflict 1/4); Dubois-Prade additions '
      '1/8 at the frame and 1/8 at B against 1/4 at the frame')

# 2. Proposition prop:linear: the kernel directions h_Q
for n in range(1, 6):
    X = frozenset(range(n))
    S_all = subsets(X)
    for Q in S_all:
        h = {S: (-1) ** (len(S) + 1) if S <= Q else 0 for S in S_all}
        assert sum(h.values()) == 1
        for R in S_all:
            assert sum(h[S] for S in S_all if R <= S) == ((-1) ** (len(Q) + 1) if R == Q else 0)
print('Proposition prop:linear: zeta_R . h_Q = (-1)^(|Q|+1) at R = Q and 0 elsewhere, frames of one to five values')

# 3. Proposition prop:dest-nd, |Omega| >= 2k + 1: connectivity, every step checked for |Omega| <= 6
verts, cases, steps = 0, 0, 0
for k in range(1, 5):
    for n in range(2 * k + 1, 9):
        Om = frozenset(range(n))
        S_k = [S for S in subsets(Om) if len(S) >= k]
        V = [(P, Q) for P in S_k for Q in S_k if not (P & Q)]
        idx = {v: i for i, v in enumerate(V)}
        par = list(range(len(V)))
        for (P, Q) in V:
            for Pp in S_k:
                if Pp < P:
                    par[find(par, idx[(P, Q)])] = find(par, idx[(Pp, Q)])
                    if n <= 6:
                        Bm = Pp | Q
                        L = (conj(s_(P, Om), s_(Bm, Om)), s_(Q, Om))
                        R = (s_(P, Om), conj(s_(Bm, Om), s_(Q, Om)))
                        assert all(in_Dk(m, Om, k) for m in L + R) and conj(*L) == conj(*R)
                        assert conflicts(*L) == {(P, Q): Fr(1, 8), (Pp, Q): Fr(1, 8)}
                        assert conflicts(*R) == {(P, Q): Fr(1, 4)}
                        steps += 1
            for Qp in S_k:
                if Qp < Q:
                    par[find(par, idx[(P, Q)])] = find(par, idx[(P, Qp)])
                    if n <= 6:
                        Bm = P | Qp
                        L = (s_(P, Om), conj(s_(Bm, Om), s_(Q, Om)))
                        R = (conj(s_(P, Om), s_(Bm, Om)), s_(Q, Om))
                        assert all(in_Dk(m, Om, k) for m in L + R) and conj(*L) == conj(*R)
                        assert conflicts(*L) == {(P, Q): Fr(1, 8), (P, Qp): Fr(1, 8)}
                        assert conflicts(*R) == {(P, Q): Fr(1, 4)}
                        steps += 1
        assert len({find(par, i) for i in range(len(V))}) == 1
        verts += len(V)
        cases += 1
assert cases == 12 and verts == 15814
print('Proposition prop:dest-nd, |Omega| >= 2k+1: %d cases with |Omega| <= 8, %d ordered pairs of disjoint sets, each '
      'graph of steps connected; %d steps checked by their pairs of reports on frames of at most six values'
      % (cases, verts, steps))

# 4. Proposition prop:dest-nd, |Omega| = 2k: the exchange and the pairs over two partitions
npairs = 0
for k in range(1, 6):
    n = 2 * k
    Om = frozenset(range(n))
    e = cat(Om)
    halves = [frozenset(c) for c in itertools.combinations(range(n), k) if 0 in c]
    for P in halves:
        sP, sQ = s_(P, Om), s_(Om - P, Om)
        assert in_Dk(sP, Om, k) and conj(sP, sQ) == conj(sQ, sP)
        assert conflicts(sP, sQ) == {(P, Om - P): Fr(1, 4)} and conflicts(sQ, sP) == {(Om - P, P): Fr(1, 4)}
    for P, Q in itertools.combinations(halves, 2):
        for X in (P, Om - P):
            for Y in (Q, Om - Q):
                assert X & Y
        Pv = lin((1, cat(P)), (1, cat(Om - P)))
        Qv = lin((1, cat(Q)), (1, cat(Om - Q)))
        p1 = (lin((Fr(1, 3), e), (Fr(1, 3), Pv)), lin((Fr(1, 9), e), (Fr(1, 9), Pv), (Fr(3, 9), Qv)))
        p2 = (lin((Fr(1, 3), e), (Fr(1, 3), Qv)), lin((Fr(1, 9), e), (Fr(1, 9), Qv), (Fr(3, 9), Pv)))
        assert all(in_Dk(m, Om, k) for m in p1 + p2)
        assert conj(Pv, Pv) == lin((1, Pv), (2, {frozenset(): 1}))
        expected = lin((Fr(1, 27), e), (Fr(3, 27), Pv), (Fr(3, 27), Qv), (Fr(2, 27), {frozenset(): 1}),
                       (Fr(3, 27), conj(Pv, Qv)))
        assert conj(*p1) == expected == conj(*p2)
        assert conflicts(*p1) == {(P, Om - P): Fr(1, 27), (Om - P, P): Fr(1, 27)}
        assert conflicts(*p2) == {(Q, Om - Q): Fr(1, 27), (Om - Q, Q): Fr(1, 27)}
        npairs += 1
assert npairs == 8518
print('Proposition prop:dest-nd, |Omega| = 2k: the exchange on every partition into halves, k = 1..5, and the %d pairs '
      'of distinct partitions for k = 2..5, each with one conjunctive combination and conflict 2/27 on its own halves' % npairs)

# 5. Proposition prop:dest-first: the comparisons join exactly the first-tier classes (Lemma lem:pair (iii))
def first_tier(m1, m2, Om):
    out = {}
    for S, x in m1.items():
        for T, y in m2.items():
            if S & T:
                key = ('v', T) if S == Om else ('v', S) if T == Om else ('v2', frozenset([S, T]))
            else:
                key = ('c', frozenset(F for F in (S, T) if len(F) >= 2))
            out[key] = out.get(key, 0) + x * y
    return out

comps = 0
for n in range(2, 7):
    Om = frozenset(range(n))
    e = cat(Om)
    for k in range(1, n // 2 + 1):
        S_k = [S for S in subsets(Om) if len(S) >= k]
        V = [(P, Q) for P in S_k for Q in S_k if not (P & Q)]
        idx = {v: i for i, v in enumerate(V)}
        par = list(range(len(V)))
        for (P, Q) in V:
            assert first_tier(s_(P, Om), s_(Q, Om), Om) == first_tier(s_(Q, Om), s_(P, Om), Om)
            par[find(par, idx[(P, Q)])] = find(par, idx[(Q, P)])
            comps += 1
        if k == 1:
            for a, b in itertools.permutations(sorted(Om), 2):
                for T in subsets(Om - {a, b}):
                    p1 = (lin((Fr(1, 2), e), (Fr(1, 2), cat({a}))),
                          lin((Fr(1, 3), e), (Fr(1, 3), cat({b})), (Fr(1, 3), cat(T))))
                    p2 = (lin((Fr(1, 2), e), (Fr(1, 2), cat({b}))),
                          lin((Fr(1, 3), e), (Fr(1, 3), cat({a})), (Fr(1, 3), cat(T))))
                    assert all(in_Dk(m, Om, 1) for m in p1 + p2)
                    assert first_tier(*p1, Om) == first_tier(*p2, Om)
                    assert conflicts(*p1) == {(frozenset({a}), frozenset({b})): Fr(1, 6), (frozenset({a}), T): Fr(1, 6)}
                    assert conflicts(*p2) == {(frozenset({b}), frozenset({a})): Fr(1, 6), (frozenset({b}), T): Fr(1, 6)}
                    par[find(par, idx[(frozenset({a}), T)])] = find(par, idx[(frozenset({b}), T)])
                    comps += 1
        comp, classes = {}, {}
        for v in V:
            comp.setdefault(find(par, idx[v]), set()).add(v)
            classes.setdefault(frozenset(F for F in v if len(F) >= 2), set()).add(v)
        assert sorted(map(sorted, comp.values())) == sorted(map(sorted, classes.values()))
print('Proposition prop:dest-first: on frames of two to six values, %d comparisons join exactly the classes of '
      'conflicting pairs with one product' % comps)

# 6. Lemma lem:allframe, Propositions prop:restricted and prop:neutral: every set of two or more values on frames of two to six values
nQ = 0
for n in range(2, 7):
    Om = frozenset(range(n))
    e = cat(Om)
    N, eps = 2 ** n - 1, Fr(1, 2 ** n)
    m = {S: Fr(1, N) for S in subsets(Om)}
    r = lin((1 - eps, e), (eps, cat({0})))
    assert in_Dk(m, Om, 1) and in_Dk(r, Om, 1)
    prod = conj(m, r)
    K = prod[frozenset()]
    assert K == eps * (2 ** (n - 1) - 1) / N
    u = {S: v for S, v in prod.items() if S}
    assert all(u[S] >= (1 - eps) / N for S in subsets(Om)) and (1 - eps) / N - K == Fr(1, 2 * N)
    for Q in [S for S in subsets(Om) if len(S) >= 2]:
        h = {S: Fr((-1) ** (len(S) + 1)) for S in subsets(Q)}
        w = lin((1, u), (K, h))
        assert in_Dk(w, Om, 1) and min(w.values()) >= Fr(1, 2 * N) and conj(w, e) == w
        for R in subsets(Om):
            assert commonality(w, R) - commonality(u, R) == (K * (-1) ** (len(Q) + 1) if R == Q else 0)
        for d in subsets(Om, nonempty=False):
            assert lin((1, u), (K, {d: 1})) != w
        hp = {S: Fr(1 + (1 if (S <= Q and len(S) % 2) else 0)) for S in subsets(Om)}
        hm = {S: Fr(1 + (1 if (S <= Q and not len(S) % 2) else 0)) for S in subsets(Om)}
        p = {S: v / sum(hp.values()) for S, v in hp.items()}
        p2 = {S: v / sum(hm.values()) for S, v in hm.items()}
        assert in_Dk(p, Om, 1) and in_Dk(p2, Om, 1) and p != p2
        ratio = sum(hm.values()) / sum(hp.values())
        assert all(commonality(p, R) == ratio * commonality(p2, R) for R in subsets(Om) if R != Q)
        nQ += 1
assert nQ == 99
print('Lemma lem:allframe, Propositions prop:restricted and prop:neutral: the constructions for all %d sets of two or more '
      'values on frames of two to six values' % nQ)
# 7. Proposition prop:rank: the two rank examples on four values, and both directions on every family on two to four values
def rank_and_null(rows, ncol):
    M = [list(r) for r in rows]
    piv, rk = [], 0
    for c in range(ncol):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        M[rk] = [a / M[rk][c] for a in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        piv.append(c)
        rk += 1
    free = [c for c in range(ncol) if c not in piv]
    if not free:
        return rk, None
    v = [Fr(0)] * ncol
    v[free[0]] = Fr(1)
    for i, c in enumerate(piv):
        v[c] = -M[i][free[0]]
    return rk, v

def zeta(n, family, k):
    Om = frozenset(range(n))
    cols = [S for S in subsets(Om) if len(S) >= k]
    return cols, [[Fr(1) if R <= S else Fr(0) for S in cols] for R in family]

Om = frozenset(range(4))
fam = [S for S in subsets(Om) if S != Om]
cols, Z = zeta(4, fam, 2)
assert rank_and_null(Z, len(cols))[0] == 11 == len(cols)
cols, Z = zeta(4, fam, 1)
rk, hv = rank_and_null(Z, len(cols))
assert rk == 14 and len(cols) == 15
hOm = [Fr((-1) ** (len(S) + 1)) for S in cols]
lam = hv[0] / hOm[0]
assert all(a == lam * b for a, b in zip(hv, hOm))
ndef = nfull = 0
for n in range(2, 5):
    Om = frozenset(range(n))
    nonsing = [S for S in subsets(Om) if len(S) >= 2]
    for r in range(len(nonsing) + 1):
        for extra in itertools.combinations(nonsing, r):
            if n == 4 and r not in (0, 1, 2, 9, 10, 11):
                continue                                      # every family on two and three values; 135 families on four
            family = [frozenset([x]) for x in Om] + list(extra)
            for k in range(1, n + 1):
                cols, Z = zeta(n, family, k)
                rk, hv = rank_and_null(Z, len(cols))
                if hv is None:
                    nfull += 1
                    continue
                x = [Fr(1)] * len(cols)
                big = max(abs(a) for a in hv)
                y = [a + b / (2 * big) for a, b in zip(x, hv)]
                p = [a / sum(x) for a in x]
                q = [a / sum(y) for a in y]
                cp = [sum(v for v, S in zip(p, cols) if R <= S) for R in family]
                cq = [sum(v for v, S in zip(q, cols) if R <= S) for R in family]
                assert min(y) > 0 and p != q and all(a * cq[0] == b * cp[0] for a, b in zip(cp, cq))
                ndef += 1
print('Proposition prop:rank: four values without the frame row, rank 11 of 11 on the sets of two or more values and 14 of 15 on '
      'all, the lost direction h_Omega; %d rank-deficient cases each with two reports of D_k on one ray, %d of full rank' % (ndef, nfull))
# 8. Lemma lem:dkwitness and Proposition prop:restricted-k (added after the review of December 14, 2026): the two pairs
#    for every (n, k, Q) with 2 <= n <= 8, 2k <= n and Q of two or more values. On frames of two to six values the four
#    conjunctive combinations are formed from the definition; on seven and eight values the difference of the two
#    combinations is formed as -4 eta^2 (u . v), with u . v from the definition.
ncase = nfull = 0
for n in range(2, 9):
    Om = frozenset(range(n))
    for k in range(1, n // 2 + 1):
        allowed = [S for S in subsets(Om) if len(S) >= k]
        N = len(allowed)
        eta = Fr(1, 4 * N)
        r = {S: Fr(1, N) for S in allowed}
        for Q in [S for S in subsets(Om) if len(S) >= 2]:
            qs = sorted(Q)
            U = {qs[0]}
            for i in range(n):
                if len(U) < k and i != qs[0] and i != qs[1]:
                    U.add(i)
            U = frozenset(U)
            V = Om - U
            assert len(U) == k and len(V) >= k
            A, B = Q & U, Q & V
            assert A and B
            u, v = {}, {}
            for S in subsets(A, nonempty=False):
                u[V | S] = u.get(V | S, 0) + (-1) ** (len(A) - len(S))
            for T in subsets(B, nonempty=False):
                v[U | T] = v.get(U | T, 0) + (-1) ** (len(B) - len(T))
            assert sum(u.values()) == 0 and sum(v.values()) == 0
            assert all(len(S) >= k for S in u) and all(len(S) >= k for S in v)
            for R in subsets(Om, nonempty=False):
                assert commonality(u, R) == (1 if R & U == A else 0)
                assert commonality(v, R) == (1 if R & V == B else 0)
            reps = [lin((1, r), (eta, u), (eta, v)), lin((1, r), (-eta, u), (-eta, v)),
                    lin((1, r), (eta, u), (-eta, v)), lin((1, r), (-eta, u), (eta, v))]
            assert all(in_Dk(m, Om, k) and set(m) == set(allowed) and min(m.values()) >= Fr(1, 2 * N) for m in reps)
            if n <= 6:
                D = lin((1, conj(reps[0], reps[1])), (-1, conj(reps[2], reps[3])))
                nfull += 1
            else:
                D = lin((-4 * eta * eta, conj(u, v)))
            want = {S: -4 * eta * eta * (-1) ** (len(Q) - len(S)) for S in subsets(Q, nonempty=False)}
            assert D == want and D[frozenset()] != 0
            for R in subsets(Q):
                assert commonality(D, R) == (-4 * eta * eta if R == Q else 0)
            assert len([S for S in D if S]) >= 3       # so adding the two conflicts at one destination cannot cancel it
            ncase += 1
assert ncase == 1598 and nfull == 250
print('Lemma lem:dkwitness and Proposition prop:restricted-k: the two pairs for all %d cases (n, k, Q) with n <= 8, 2k <= n and '
      'Q of two or more values; the four combinations formed in full in the %d cases with n <= 6' % (ncase, nfull))
# 9. Fewer than 2k values (added after the second review of December 14, 2026): on three values with k = 2, two pairs
#    of D_2 with no conflict whose conjunctive commonalities differ at {1,2} and {2,3} and nowhere else; and the
#    alternating sum that recovers one omitted coordinate.
Om3 = frozenset({1, 2, 3})
def rep3(fr, a, b, c):
    return {Om3: Fr(fr), frozenset({2, 3}): Fr(a), frozenset({1, 3}): Fr(b), frozenset({1, 2}): Fr(c)}
pI = (rep3('3/8', '3/8', '1/8', '1/8'), rep3('1/8', '1/8', '3/8', '3/8'))
pII = (rep3('3/8', '1/8', '1/8', '3/8'), rep3('1/8', '3/8', '3/8', '1/8'))
assert all(in_Dk(m, Om3, 2) for m in pI + pII)
uI, uII = conj(*pI), conj(*pII)
assert frozenset() not in uI and frozenset() not in uII
dq = {R: commonality(uI, R) - commonality(uII, R) for R in subsets(Om3)}
assert dq[frozenset({1, 2})] == Fr(1, 16) and dq[frozenset({2, 3})] == Fr(-1, 16)
assert all(v == 0 for R, v in dq.items() if R not in (frozenset({1, 2}), frozenset({2, 3})))
for u in (uI, uII):
    assert sum((-1) ** len(R) * commonality(u, R) for R in subsets(Om3, nonempty=False)) == 0
print('Fewer than 2k values: the two pairs on three values with k = 2 (no conflict; commonalities differing by 1/16 and -1/16 at '
      '{1,2} and {2,3} alone); the alternating sum of the commonalities is zero')
# 10. Corollary cor:omitted (added after the reviews of December 28, 2026): the nullity of Z_{V,k} is the number of omitted
#     coordinates minus the rank of the matrix B with rows the nonempty sets of fewer than k values, columns the omitted sets
#     and entry one at containment. Every family on two, three and four values that retains the single values, every k.
def rank_of(rows):
    M = [[Fr(x) for x in r] for r in rows]
    r = 0
    for c in range(len(M[0]) if M else 0):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(r + 1, len(M)):
            if M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
        if r == len(M):
            break
    return r
def omitted_rank(Om, omitted, k):
    small = [S for S in subsets(Om) if len(S) < k]
    return rank_of([[1 if S <= Q else 0 for Q in omitted] for S in small]) if small and omitted else 0
fam = {}
for n in (2, 3, 4):
    Om = frozenset(range(1, n + 1))
    allsets, larger = list(subsets(Om)), [S for S in subsets(Om) if len(S) >= 2]
    fam[n] = 0
    for bits in range(2 ** len(larger)):
        omitted = [Q for i, Q in enumerate(larger) if bits >> i & 1]
        kept = [R for R in allsets if R not in omitted]
        for k in range(1, n + 1):
            cols = [S for S in allsets if len(S) >= k]
            nullity = len(cols) - rank_of([[1 if R <= S else 0 for S in cols] for R in kept])
            assert nullity == len(omitted) - omitted_rank(Om, omitted, k)
            fam[n] += 1
assert fam == {2: 4, 3: 48, 4: 8192}
Om4 = frozenset({1, 2, 3, 4})
square = [frozenset(q) for q in ({1, 2}, {2, 3}, {3, 4}, {1, 4})]
kite = [frozenset(q) for q in ({1, 2}, {2, 3}, {1, 3}, {1, 4})]
assert omitted_rank(Om4, square, 2) == 3 and omitted_rank(Om4, kite, 2) == 4
print('Corollary cor:omitted: the nullity equals the number of omitted coordinates minus the rank of B in all %d cases on two, three '
      'and four values (%d of them on four); on four values with k = 2, omitting {1,2}, {2,3}, {3,4}, {1,4} leaves no neutral '
      'decoder and omitting {1,2}, {2,3}, {1,3}, {1,4} leaves one' % (sum(fam.values()), fam[4]))
print('all checks passed')
