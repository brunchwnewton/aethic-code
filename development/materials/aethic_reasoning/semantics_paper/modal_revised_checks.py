# modal_revised_checks.py: checks of the statements added in modal_revised.tex (the December 2026 revision of
# 'Counterfactual Evaluation by Reopening Information States').
# It has its own small implementation of the six steps of the paper's Section 2: a finite set W of lawful total assignments,
# closure by forced entries, declared grounds, the three named scopes, the protected content, the inclusion-maximal closed
# restrictions (ties kept unless a policy is passed), and the residue as the lawful assignments extending a selected
# intermediate and satisfying the antecedent. It does not replace counterfactual_check.py, the submission's script.
# Python 3, standard library only. Run: python3 -I modal_revised_checks.py   (a few seconds)
# Written by Claude (Anthropic) in the revision round of December 13, 2026: the first part while Opus 5.5 and then
# Fable 5.2 were serving, the second part (from 'further checks') under Fable 5.2.
import itertools, random
from fractions import Fraction as Fr
random.seed(1343)

class Model:
    def __init__(self, dom, law, grounds):
        self.attrs = sorted(dom)
        self.dom = dom
        self.W = [dict(zip(self.attrs, v)) for v in itertools.product(*[dom[a] for a in self.attrs])
                  if law(dict(zip(self.attrs, v)))]
        self.gr = {a: set(grounds.get(a, ())) for a in self.attrs}
    def ext(self, S):                      # legal worlds extending a set of entries
        return [w for w in self.W if all(w[a] == v for a, v in S)]
    def cl(self, S):
        E = self.ext(S)
        assert E, 'inconsistent'
        return frozenset((a, E[0][a]) for a in self.attrs if all(w[a] == E[0][a] for w in E))
    def supp(self, Q):
        out, todo = set(), list(Q)
        while todo:
            q = todo.pop()
            for g in self.gr[q]:
                if g not in out:
                    out.add(g); todo.append(g)
        return out
    def deps(self, Q):
        out, ch = set(), True
        while ch:
            ch = False
            for a in self.attrs:
                if a not in out and (self.gr[a] & (set(Q) | out)):
                    out.add(a); ch = True
        return out
    def reopen(self, A, Q, scope='min', fine=False):
        Q = set(Q)
        blank = set(Q)
        if scope in ('uni', 'bi'):
            blank |= self.deps(Q)
        if scope == 'bi':
            blank |= self.supp(Q)
        K = self.cl(frozenset(e for e in A if e[0] not in blank and e[0] not in self.supp(Q)))
        if any(a in blank for a, _ in K):
            return blank, K, []
        rest = sorted(A - K)
        cands = set()
        for r in range(len(rest) + 1):
            for sub in itertools.combinations(rest, r):
                B = self.cl(K | frozenset(sub))
                if not B <= A or any(a in blank for a, _ in B):
                    continue
                if fine and any(not any(w[a] == v for w in self.ext(B)) for a in blank for v in self.dom[a]):
                    continue
                cands.add(B)
        mx = [B for B in cands if not any(B < C for C in cands)]
        return blank, K, mx
    def pockets(self, Bs, X):
        out = set()
        for B in Bs:
            for w in self.ext(B):
                if all(w[a] in vs for a, vs in X.items()):
                    out.add(tuple(w[a] for a in self.attrs))
        return out
    def query(self, A, X, scope='min', fine=False, pick=None):
        _, _, mx = self.reopen(A, X.keys(), scope, fine)
        if pick:
            mx = pick(mx)
        return self.pockets(mx, X), mx

def proj(P, i):
    return {p[i] for p in P}
B2 = (0, 1)

# 1. the main witness, at Cl(s) and at Cl(s, not x), three scopes, two blank tests
M = Model({'s': B2, 'x': B2, 'y': B2, 'z': B2}, lambda w: (not w['s'] or w['y']) and (not (w['x'] and w['s']) or w['z']),
          {'y': ['s']})
ia = {a: i for i, a in enumerate(M.attrs)}
n12 = 0
for A in (M.cl({('s', 1)}), M.cl({('s', 1), ('x', 0)})):
    for scope in ('min', 'uni', 'bi'):
        for fine in (False, True):
            P1, m1 = M.query(A, {'x': {1}}, scope, fine)
            P2, m2 = M.query(A, {'x': {1}, 'y': {1}}, scope, fine)
            assert len(m1) == 1 and len(m2) == 1
            assert m1[0] == frozenset({('s', 1), ('y', 1)}) and m2[0] == frozenset()
            assert {(p[ia['s']], p[ia['z']]) for p in P1} == {(1, 1)}
            assert {(p[ia['s']], p[ia['z']]) for p in P2} == {(1, 1), (0, 1), (0, 0)}
            assert all(p[ia['y']] == 1 for p in P1) and P1      # X |~ Y, residue nonempty
            n12 += 1
assert n12 == 12
# transitivity at minimal scope from Cl(s)
A = M.cl({('s', 1)})
Pa, _ = M.query(A, {'y': {0}})
Pb, _ = M.query(A, {'s': {0}})
assert Pa and all(p[ia['s']] == 0 for p in Pa) and Pb and all(p[ia['y']] == 1 for p in Pb) and not all(p[ia['y']] == 1 for p in Pa)
Pc, _ = M.query(A, {'s': {0}}, 'uni')
assert not all(p[ia['y']] == 1 for p in Pc)                    # at unidirectional scope y is cleared
# the Veltman-type completion
laws = lambda w: (not w['s'] or w['y']) and (not (w['x'] and w['s']) or w['z'])
assert [w for w in M.W if w['s'] == 1 and w['z'] == 0] == [{'s': 1, 'x': 0, 'y': 1, 'z': 0}]
assert {'s': 0, 'x': 1, 'y': 0, 'z': 0} in M.W
print('M main witness: 12 combinations of state, scope and blank test agree; transitivity fails from Cl(s) at minimal scope')

# 2. the Cut example with three priorities
C = Model({'p': B2, 'r': B2, 'x': B2, 'y': B2}, lambda w: (not w['p'] or w['y']) and (not (w['p'] and w['r']) or not w['x']),
          {'x': ['p', 'r'], 'y': ['p']})
ic = {a: i for i, a in enumerate(C.attrs)}
A = C.cl({('p', 1), ('r', 1)})
pr = lambda P: {(p[ic['p']], p[ic['r']]) for p in P}
for scope in ('min', 'uni'):
    _, _, mx = C.reopen(A, ['x'], scope)
    assert set(mx) == {frozenset({('p', 1), ('y', 1)}), frozenset({('r', 1), ('y', 1)})}
    _, _, mxy = C.reopen(A, ['x', 'y'], scope)
    assert mxy == [frozenset({('r', 1)})]
    keep = lambda e: (lambda mx: [B for B in mx if e in B])
    Pxy, _ = C.query(A, {'x': {1}, 'y': {1}}, scope)
    assert pr(Pxy) == {(0, 1)}
    Pp, _ = C.query(A, {'x': {1}}, scope, pick=keep(('p', 1)))
    Pt, _ = C.query(A, {'x': {1}}, scope)
    Pr_, _ = C.query(A, {'x': {1}}, scope, pick=keep(('r', 1)))
    assert pr(Pp) == {(1, 0)} and pr(Pt) == {(1, 0), (0, 1)} and pr(Pr_) == {(0, 1)}
    for P in (Pp, Pt, Pr_):
        assert all(p[ic['x']] == 1 and p[ic['y']] == 1 for p in P)
    # tie row: Cut fails for r; every old universal single-coordinate consequence survives
    assert not all(p[ic['r']] == 1 for p in Pt) and all(p[ic['r']] == 1 for p in Pxy)
    assert all(proj(Pxy, i) <= proj(Pt, i) for i in range(4))
_, _, mb = C.reopen(A, ['x'], 'bi'); _, _, mb2 = C.reopen(A, ['x', 'y'], 'bi')
assert all(('p', 1) not in B and ('r', 1) not in B for B in mb + mb2)
# the tie rows restated jointly are inconsistent, their residues are not
assert not C.ext({('p', 1), ('r', 1), ('x', 1)})
print('M Cut example: keep p: 10 then 01; tie: 10,01 then 01; keep r: 01 then 01; bidirectional clears both grounds')

# 3. the projection counterexample from the operator, and the projection tests
C2 = Model({'p': B2, 'r': B2, 'x': B2, 'y': B2},
           lambda w: (not w['p'] or w['y']) and (not w['r'] or w['y']) and (not (w['p'] and w['r']) or not w['x']),
           {'x': ['p', 'r'], 'y': ['p', 'r']})
A = C2.cl({('p', 1), ('r', 1)})
U, _ = C2.query(A, {'x': {1}})
V, _ = C2.query(A, {'x': {1}, 'y': {1}})
assert pr(U) == {(1, 0), (0, 1)} and pr(V) == {(1, 0), (0, 1), (0, 0)} and U < V
assert all(proj(U, i) == proj(V, i) for i in range(4))
assert any(p[ic['p']] == 0 and p[ic['r']] == 0 for p in V) and not any(p[ic['p']] == 0 and p[ic['r']] == 0 for p in U)
def boxes(doms):
    for ch in itertools.product(*[[frozenset(c) for r in range(1, len(d) + 1) for c in itertools.combinations(d, r)] for d in doms]):
        yield ch
nproj = 0
doms = [(0, 1), (0, 1, 2), (0, 1)]
allpts = list(itertools.product(*doms))
for trial in range(400):
    Us = set(random.sample(allpts, random.randint(1, 5))); Vs = set(random.sample(allpts, random.randint(1, 5)))
    would = lambda P, Z: all(all(p[i] in Z[i] for i in range(3)) for p in P)
    cm = all(would(Vs, Z) for Z in boxes(doms) if would(Us, Z))
    cut = all(would(Us, Z) for Z in boxes(doms) if would(Vs, Z))
    assert cm == all(proj(Vs, i) <= proj(Us, i) for i in range(3))
    assert cut == all(proj(Us, i) <= proj(Vs, i) for i in range(3))
    nproj += 1
print('M projection: the operator gives residues 10,01 and 10,01,00 with equal projections; the two projection tests hold on %d random pairs' % nproj)

# 4. minimal points of a fixed comparison: if all of m(X) satisfy Y then m(X) is inside m(X and Y)
for trial in range(2000):
    n = random.randint(1, 6)
    better = {(i, j) for i in range(n) for j in range(n) if random.random() < 0.3}      # any relation, no smoothness
    X = {i for i in range(n) if random.random() < 0.7}; Y = {i for i in range(n) if random.random() < 0.6}
    m = lambda S: {i for i in S if not any((j, i) in better for j in S)}
    if m(X) <= Y:
        assert m(X) <= m(X & Y)
print('M Cut corollary: m(X) inside m(X and Y) whenever m(X) satisfies Y, on 2000 random comparisons')

# 5. law-free product models at minimal scope
ncase = 0
def lawfree(doms_):
    global ncase
    names = [chr(97 + i) for i in range(len(doms_))]
    Mo = Model(dict(zip(names, doms_)), lambda w: True, {})
    subsets_ = lambda d: [set(c) for r in range(1, len(d)) for c in itertools.combinations(d, r)]
    queries = []
    for k in range(1, len(names) + 1):
        for at in itertools.combinations(names, k):
            for vs in itertools.product(*[subsets_(Mo.dom[a]) for a in at]):
                queries.append(dict(zip(at, vs)))
    for r in range(len(names) + 1):
        for at in itertools.combinations(names, r):
            for vals in itertools.product(*[Mo.dom[a] for a in at]):
                A = frozenset(zip(at, vals))
                for X in queries:
                    PX, _ = Mo.query(A, X)
                    for Y in queries:
                        if not all(all(p[names.index(a)] in vs for a, vs in Y.items()) for p in PX):
                            continue
                        XY = dict(X)
                        for a, vs in Y.items():
                            XY[a] = XY.get(a, set(Mo.dom[a])) & vs
                        if any(not v for v in XY.values()):
                            continue
                        PXY, _ = Mo.query(A, XY)
                        assert all(proj(PX, i) <= proj(PXY, i) for i in range(len(names)))        # Cut
                        cm = all(proj(PXY, i) <= proj(PX, i) for i in range(len(names)))
                        new = [a for a in XY if a not in X]
                        assert cm == all(len(XY[a]) == 1 for a in new)
                        ncase += 1
for sig in ([(0, 1), (0, 1)], [(0, 1), (0, 1, 2)], [(0, 1, 2), (0, 1, 2)], [(0, 1), (0, 1), (0, 1)]):
    lawfree(sig)
T = Model({'t': (0, 1, 2), 'x': B2}, lambda w: True, {})
A = frozenset({('x', 0), ('t', 1)})
P1, _ = T.query(A, {'x': {1}}); P2, _ = T.query(A, {'x': {1}, 't': {1, 2}})
assert {p[0] for p in P1} == {1} and {p[0] for p in P2} == {1, 2}
P1f, _ = T.query(A, {'x': {1}}, fine=True); P2f, _ = T.query(A, {'x': {1}, 't': {1, 2}}, fine=True)
assert (P1f, P2f) == (P1, P2)
print('M law-free: t = 1 follows on x, t = 2 possible on x and t in {1,2}; Cut always, Cautious Monotony exactly when each newly '
      'targeted coordinate is restated by one value, on %d eligible ordered pairs over four signatures' % ncase)

# 6. the support construction on every closure system on one to three labelled points
def moore(n):
    G = frozenset(range(n))
    allsub = [frozenset(c) for r in range(n + 1) for c in itertools.combinations(range(n), r)]
    for r in range(len(allsub)):
        for fam in itertools.combinations([s for s in allsub if s != G], r):
            F = set(fam) | {G}
            if all((a & b) in F for a in F for b in F):
                yield G, F
nsys = ncases = nfeas = ngreat = 0
for n in (1, 2, 3):
    for G, Fam in moore(n):
        nsys += 1
        cl = lambda S: min((c for c in Fam if S <= c), key=len)
        A = G
        subs = [frozenset(c) for r in range(n + 1) for c in itertools.combinations(sorted(A), r)]
        for Fm in subs:                                      # entries that must go
            for K0 in subs:                                  # initially protected, closed below
                K = cl(K0)
                ncases += 1
                inter = [B for B in Fam if K <= B <= A and not (B & Fm)]
                edges = set()
                for f in Fm:
                    sup = [S for S in subs if f in cl(S)]
                    for S in sup:
                        if not any(T < S for T in sup):
                            edges.add(S - K)
                feas = frozenset() not in edges
                assert feas == bool(inter)
                if not feas:
                    continue
                nfeas += 1
                hit = [E for E in subs if E <= A - K and all(E & e for e in edges)]
                minhit = [E for E in hit if not any(D < E for D in hit)]
                mx = [B for B in inter if not any(B < C for C in inter)]
                assert sorted(map(sorted, mx)) == sorted(sorted(A - E) for E in minhit)
                L = frozenset(v for e in edges if len(e) == 1 for v in e)
                great = all(L & e for e in edges)
                assert great == (len(mx) == 1)
                if great:
                    assert mx[0] == A - L
                    ngreat += 1
assert nsys == 70
print('M support theorem: %d closure systems, %d cases, %d feasible, %d with a greatest intermediate' % (nsys, ncases, nfeas, ngreat))

# 7. the kernel example; the two-coordinate equivalence; Oswald
Kx = Model({'p': B2, 'r': B2, 'x': B2}, lambda w: not (w['p'] and w['r']) or w['x'], {'x': ['p', 'r']})
A = frozenset({('p', 1), ('r', 1), ('x', 1)})
_, _, mx = Kx.reopen(A, ['x'])
assert set(mx) == {frozenset({('p', 1)}), frozenset({('r', 1)})}
br = [Kx.pockets([B], {'x': {1}}) for B in mx]
assert sorted(sorted((p[0], p[1]) for p in b) for b in br) == [[(0, 1), (1, 1)], [(1, 0), (1, 1)]]
w_branch = sum(Fr(1, 2) * Fr(1, len(b)) for b in br if (1, 1, 1) in b)
w_point = Fr(1, len(set().union(*br)))
assert (w_branch, w_point) == (Fr(1, 2), Fr(1, 3))
Eq = Model({'a': B2, 'b': B2}, lambda w: w['a'] == w['b'], {'a': ['b']})
A = frozenset({('a', 1), ('b', 1)})
assert Eq.reopen(A, ['a'])[2] == [frozenset()] and Eq.reopen(A, ['b'])[2] == []
Os = Model({'D': B2, 'O': B2, 'S': B2}, lambda w: w['D'] == int(w['O'] or w['S']), {'D': ['O']})
A = Os.cl({('D', 1)})
io = {a: i for i, a in enumerate(Os.attrs)}
sel = [w for w in Os.ext(A) if w['O'] == 0]
assert all(w['S'] == 1 for w in sel)
Po, _ = Os.query(A, {'O': {0}}, 'uni')
assert {p[io['S']] for p in Po} == {0, 1}
print('M: kernel example 1/2 against 1/3; the law-equivalent pair (first reopens, second infeasible); Oswald (selection forces S, reopening admits both)')

# 8. grades from one weight: the cycle condition
def consistent(supports, grades):
    pts = sorted(set().union(*supports)); wt = {}
    for start in pts:
        if start in wt:
            continue
        wt[start] = Fr(1); todo = [start]
        while todo:
            u = todo.pop()
            for S, g in zip(supports, grades):
                if u in S:
                    for v in S:
                        val = wt[u] * g[v] / g[u]
                        if v not in wt:
                            wt[v] = val; todo.append(v)
                        elif wt[v] != val:
                            return False
    return True
tri = [{0, 1}, {1, 2}, {2, 0}]
bad = [{0: Fr(2, 3), 1: Fr(1, 3)}, {1: Fr(2, 3), 2: Fr(1, 3)}, {2: Fr(2, 3), 0: Fr(1, 3)}]
assert not consistent(tri, bad)
for trial in range(300):
    w = {i: Fr(random.randint(1, 9)) for i in range(5)}
    sup = [set(random.sample(range(5), random.randint(2, 4))) for _ in range(4)]
    gr = [{i: w[i] / sum(w[j] for j in S) for i in S} for S in sup]
    assert consistent(sup, gr)
print('M grades: ratios 2, 2, 2 around a triangle admit no single weight; restrictions of one weight always pass')

# ---------------- further checks ----------------
random.seed(13432)
def boxes(doms):
    opts = [[frozenset(c) for r in range(1, len(d) + 1) for c in itertools.combinations(d, r)] for d in doms]
    return itertools.product(*opts)

def would(P, Z):
    return all(all(p[i] in Z[i] for i in range(len(Z))) for p in P)

def random_model():
    dom = {'a': (0, 1), 'b': (0, 1), 'c': (0, 1), 'd': (0, 1, 2)}
    full = list(itertools.product(*[dom[k] for k in sorted(dom)]))
    keep = {w for w in full if random.random() < 0.75}
    if not keep:
        keep = {random.choice(full)}
    names = sorted(dom)
    order = names[:]; random.shuffle(order)
    grounds = {}
    for i, a in enumerate(order):                     # acyclic declared grounds
        gs = [g for g in order[:i] if random.random() < 0.35]
        if gs:
            grounds[a] = gs
    return Model(dom, lambda w: tuple(w[k] for k in names) in keep, grounds), dom, names

def proper_subsets(d):
    return [set(c) for r in range(1, len(d)) for c in itertools.combinations(d, r)]

n_same = n_single = n_cmfail = n_cutfail = 0
for trial in range(1500):
    Mo, dom, names = random_model()
    w0 = random.choice(Mo.W)
    A = Mo.cl(frozenset((a, w0[a]) for a in names if random.random() < 0.6))
    doms = [dom[a] for a in names]
    for scope in ('min', 'uni'):
        for _ in range(6):
            ax, ay = random.sample(names, 2)
            X = {ax: random.choice(proper_subsets(dom[ax]))}
            Y = {ay: random.choice(proper_subsets(dom[ay]))}
            XY = dict(X); XY.update(Y)
            PX, mX = Mo.query(A, X, scope)
            PXY, mXY = Mo.query(A, XY, scope)
            if not mX or not mXY or not PX:
                continue
            iy = names.index(ay)
            if not all(p[iy] in Y[ay] for p in PX):        # premise X |~ Y
                continue
            # (a) same selected family: the two residues are equal
            if set(mX) == set(mXY):
                assert PX == PXY
                n_same += 1
            # (b) single intermediates: each rule holds for every consequent exactly when the residues are nested
            if len(mX) == 1 and len(mXY) == 1 and PXY:
                cm = all(would(PXY, Z) for Z in boxes(doms) if would(PX, Z))
                cut = all(would(PX, Z) for Z in boxes(doms) if would(PXY, Z))
                assert cm == (PXY <= PX) and cut == (PX <= PXY)
                n_single += 1
                n_cmfail += (not cm); n_cutfail += (not cut)
assert n_same > 200 and n_single > 500 and n_cmfail > 20
print('same selected family: residues equal in %d cases; single intermediates: each rule holds for every consequent exactly '
      'when the residues are nested, in %d cases (Cautious Monotony failing in %d, Cut in %d)' % (n_same, n_single, n_cmfail, n_cutfail))

# (c) the direct argument: universal truth at the minimal points of a comparison that is smooth on [[X]] gives Cautious Monotony
n_c = 0
for trial in range(4000):
    n = random.randint(2, 7)
    better = {(i, j) for i in range(n) for j in range(n) if i != j and random.random() < 0.3}     # (i, j): i is better than j
    X = {i for i in range(n) if random.random() < 0.7}
    Y = {i for i in range(n) if random.random() < 0.6}
    Z = {i for i in range(n) if random.random() < 0.6}
    m = lambda S: {i for i in S if not any((j, i) in better for j in S)}
    smooth_on_X = all(i in m(X) or any((j, i) in better for j in m(X)) for i in X)
    if not smooth_on_X or not (m(X) <= Y and m(X) <= Z):
        continue
    assert m(X & Y) <= Z
    n_c += 1
assert n_c > 300
print('the direct argument: Cautious Monotony holds in all %d random comparisons smooth on the antecedent set' % n_c)

# (d) the toss: the centering verdict depends on the declared arrow and the scope
T = Model({'toss': (0, 1), 'res': ('H', 'T')}, lambda w: True, {'res': ['toss']})
A = T.cl({('toss', 1), ('res', 'H')})
iT = {a: i for i, a in enumerate(T.attrs)}
Pm, _ = T.query(A, {'toss': {1}}, 'min')
Pu, _ = T.query(A, {'toss': {1}}, 'uni')
assert all(p[iT['res']] == 'H' for p in Pm) and Pm           # minimal scope: the stated result is protected
assert {p[iT['res']] for p in Pu} == {'H', 'T'}              # dependents cleared: would-heads fails
T2 = Model({'toss': (0, 1), 'res': ('H', 'T', 'none')}, lambda w: (w['toss'] == 1) == (w['res'] != 'none'), {'res': ['toss']})
A2 = T2.cl({('toss', 1), ('res', 'H')})
assert T2.reopen(A2, ['toss'], 'min')[2] == []               # a law from result to toss: infeasible at minimal scope
print('the toss: affirmed at minimal scope with no law from result to toss, infeasible there with one, rejected once dependents are cleared')

# (e) a downward-closed set need not be a selected deletion: independent q and r, target q
I2 = Model({'q': (0, 1), 'r': (0, 1)}, lambda w: True, {})
A = I2.cl({('q', 1), ('r', 1)})
assert I2.reopen(A, ['q'], 'min')[2] == [frozenset({('r', 1)})]
print('independent q and r, target q: the one maximal retention removes q alone')
print('all checks passed')
