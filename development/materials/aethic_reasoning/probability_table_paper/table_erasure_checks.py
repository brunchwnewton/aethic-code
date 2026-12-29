#!/usr/bin/env python3
"""table_erasure_checks.py -- exact checks for "What a Probability Table Leaves Out" (table_erasure.tex).

Standard library only; exact rational arithmetic; runs in a few seconds.

A state is a list of entries on binary attributes.  An entry is (scope, admitted combinations, weights on
them).  The law is the product of the weights on the jointly admitted assignments, normalized; it does not
exist when the normalizer is zero.  An entry EXCLUDES v if it does not admit v's restriction, NULLS v if it
admits it at weight zero, and ANNIHILATES v in either case.  N(v) is the set of entries that annihilate v
and Nh(v) the set that exclude it.

  1  Proposition 3: states with one table give one law under every added entry, and their normalizers
     vanish together
  2  Proposition 4: reweighting.  Supports lie in the admissible set; positive weights attain it; with
     only the entries of S reweighted, v can get probability exactly when Nh(v) is empty and N(v) is in S
  3  Proposition 5: replacement of the entries of S by full positive entries gives v probability exactly
     when N(v) is contained in S
  4  Corollary 9: settling in a mechanism history; the row that the observational law leaves open
  5  the two-bit example, cell by cell
  6  Proposition 11 and the cancelling chain: separation gives independence under every reweighting; the
     chain's independence fails under a change of one weight; an exclusion can give independence without
     separation
and, added in R1394 after the review of Dec 18 2026:
  7  the conventions: the weight is zero outside the admissible set without any local weight being read
     there; a mechanism history in which every attribute is an output has normalizer 1, settling as a
     replacement on the original scope by a point kernel gives the truncated product, and an attribute that
     is no entry's output doubles the sum; a constraint written twice costs two replacements
  8  one joint law written as a chain, a fork and a reversed chain, with cancelling and with non-cancelling
     weights: which settlings can move which endpoint
"""
from fractions import Fraction as F
from itertools import product, combinations
import random
random.seed(1391)

ok_all = True
def check(name, cond):
    global ok_all
    ok_all = ok_all and bool(cond)
    print(('PASS  ' if cond else 'FAIL  ') + name)

def assignments(n): return list(product((0, 1), repeat=n))
def restrict(v, scope): return tuple(v[i] for i in scope)

class State:
    def __init__(self, n, entries): self.n, self.entries = n, entries
    def adm(self):
        return [v for v in assignments(self.n) if all(restrict(v, s) in a for s, a, w in self.entries)]
    def weight(self, v):
        x = F(1)
        for s, a, w in self.entries:
            if restrict(v, s) not in a: return F(0)
            x *= w[restrict(v, s)]
        return x
    def law(self):
        z = sum(self.weight(v) for v in assignments(self.n))
        if z == 0: return None
        return {v: self.weight(v) / z for v in assignments(self.n)}
    def N(self, v):
        return {i for i, (s, a, w) in enumerate(self.entries) if restrict(v, s) not in a or w[restrict(v, s)] == 0}
    def Nh(self, v):
        return {i for i, (s, a, w) in enumerate(self.entries) if restrict(v, s) not in a}

def rand_entry(n, zero_prob=0.25):
    k = random.choice([1, 2]) if n > 1 else 1
    scope = tuple(sorted(random.sample(range(n), k)))
    combos = list(product((0, 1), repeat=k))
    adm = set(c for c in combos if random.random() < 0.8) or {combos[0]}
    w = {c: (F(0) if random.random() < zero_prob else F(random.randint(1, 5), random.randint(1, 5))) for c in adm}
    return (scope, adm, w)

def harden(st):       # same table: every nulled combination excluded outright
    return State(st.n, [(s, {c for c in a if w[c] > 0}, {c: w[c] for c in a if w[c] > 0}) for s, a, w in st.entries])
def merge(st):        # same table: one entry over all attributes
    scope = tuple(range(st.n)); adm = set(st.adm())
    return State(st.n, [(scope, adm, {v: st.weight(v) for v in adm})])
def soften(st):       # same table: every exclusion turned into a zero weight
    out = []
    for s, a, w in st.entries:
        combos = list(product((0, 1), repeat=len(s)))
        out.append((s, set(combos), {c: (w[c] if c in a else F(0)) for c in combos}))
    return State(st.n, out)

n1 = n2 = n2s = n3 = 0
g1 = g2 = g2s = g3 = True
for trial in range(5000):
    n = random.choice([2, 3])
    A = State(n, [rand_entry(n) for _ in range(random.choice([1, 2, 3]))])
    LA = A.law()
    if LA is None: continue
    # 1
    for B in (harden(A), merge(A), soften(A), merge(harden(A))):
        LB = B.law()
        g1 &= (LB == LA)
        c = rand_entry(n)
        UA, UB = State(n, A.entries + [c]).law(), State(n, B.entries + [c]).law()
        g1 &= ((UA is None) == (UB is None)) and UA == UB
        n1 += 1
    # 2: all entries reweighted
    for _ in range(3):
        R = State(n, [(s, a, {c: F(random.randint(0, 4)) for c in a}) for s, a, w in A.entries])
        L = R.law()
        if L is not None: g2 &= {v for v in L if L[v] > 0} <= set(A.adm())
    Rpos = State(n, [(s, a, {c: F(random.randint(1, 4)) for c in a}) for s, a, w in A.entries])
    L = Rpos.law()
    g2 &= (L is None and not A.adm()) or (L is not None and {v for v in L if L[v] > 0} == set(A.adm()))
    n2 += 1
    idx = range(len(A.entries))
    for r in range(len(A.entries) + 1):
        for S in combinations(idx, r):
            S = set(S)
            # 2: only the entries of S reweighted, to positive weights
            Rs = State(n, [(s, a, ({c: F(random.randint(1, 4)) for c in a} if i in S else w)) for i, (s, a, w) in enumerate(A.entries)])
            L = Rs.law()
            for v in assignments(n):
                got = L is not None and L[v] > 0
                g2s &= got == (not A.Nh(v) and A.N(v) <= S); n2s += 1
            # 3: the entries of S replaced by full positive entries
            Rep = []
            for i, (s, a, w) in enumerate(A.entries):
                if i in S:
                    combos = list(product((0, 1), repeat=len(s)))
                    Rep.append((s, set(combos), {c: F(random.randint(1, 4)) for c in combos}))
                else: Rep.append((s, a, w))
            L = State(n, Rep).law()
            g3 &= (L is not None) == any(A.N(v) <= S for v in assignments(n))
            for v in assignments(n):
                got = L is not None and L[v] > 0
                g3 &= got == (A.N(v) <= S); n3 += 1

print('1-3. The three propositions on random states')
check('Proposition 3: %d pairs of states with one table; the laws under an added entry agree and the normalizers vanish together' % n1, g1)
check('Proposition 4: %d states; supports of reweightings lie in the admissible set, and positive weights attain it' % n2, g2)
check('Proposition 4, partial: %d cases; reweighting S revives v exactly when no entry excludes v and N(v) lies in S' % n2s, g2s)
check('Proposition 5: %d cases; replacing S revives v exactly when N(v) lies in S' % n3, g3)

print('4. Settling in a mechanism history')
def settle_law(mechs, k, x, n):
    """mechs: list of (family index, input indices, table: inputs -> probability of value 1)"""
    law = {}
    for v in assignments(n):
        p = F(1)
        for j, (fam, inp, tab) in enumerate(mechs):
            if j == k:
                p *= F(int(v[fam] == x))
            else:
                q = tab[restrict(v, inp)]
                p *= q if v[fam] == 1 else 1 - q
        law[v] = p
    return law
def obs_law(mechs, n):
    law = {}
    for v in assignments(n):
        p = F(1)
        for fam, inp, tab in mechs:
            q = tab[restrict(v, inp)]
            p *= q if v[fam] == 1 else 1 - q
        law[v] = p
    return law
g4 = True; laws_obs = set(); vals = []
for alpha in (F(0), F(1, 3), F(1, 2), F(1)):
    # X fair; Y copies X; Z has inputs (X, Y): Z = X on matching inputs, P(Z=0 | X=0, Y=1) = alpha, P(Z=0 | X=1, Y=0) = 1/2
    mechs = [(0, (), {(): F(1, 2)}),
             (1, (0,), {(0,): F(0), (1,): F(1)}),
             (2, (0, 1), {(0, 0): F(0), (1, 1): F(1), (0, 1): 1 - alpha, (1, 0): F(1, 2)})]
    O = obs_law(mechs, 3); laws_obs.add(tuple(sorted(O.items())))
    D = settle_law(mechs, 1, 1, 3)                                   # settle Y = 1
    g4 &= sum(D.values()) == 1
    pz0 = sum(p for v, p in D.items() if v[2] == 0)
    vals.append(pz0); g4 &= (pz0 == alpha / 2)
    g4 &= D[(0, 1, 0)] == alpha / 2 and O[(0, 1, 0)] == 0             # an assignment of observational probability zero, revived
    DX = settle_law(mechs, 0, 0, 3)                                   # settle X = 0: Y's mechanism still nulls (0, 1, .)
    g4 &= DX[(0, 1, 0)] == 0 and DX[(0, 1, 1)] == 0
check('one observational law for four values of the open row; settling Y = 1 gives P(Z = 0) = alpha/2; settling X leaves the assignment at zero',
      g4 and len(laws_obs) == 1 and len(set(vals)) == 4)

print('5. The two-bit example')
allc = set(product((0, 1), repeat=2))
soft = State(2, [((0, 1), allc, {(0, 0): F(1, 2), (1, 1): F(1, 2), (0, 1): F(0), (1, 0): F(0)})])
fair = lambda i: ((i,), {(0,), (1,)}, {(0,): F(1, 2), (1,): F(1, 2)})
tie = ((0, 1), {(0, 0), (1, 1)}, {(0, 0): F(1), (1, 1): F(1)})
softtie = ((0, 1), allc, {(0, 0): F(1), (1, 1): F(1), (0, 1): F(0), (1, 0): F(0)})
hard = State(2, [fair(0), fair(1), tie])
table = {(0, 0): F(1, 2), (1, 1): F(1, 2), (0, 1): F(0), (1, 0): F(0)}
check('the two states have one table', soft.law() == hard.law() == table)
check('the probe (0,1): admissible in the soft state, not in the hard one', (0, 1) in soft.adm() and (0, 1) not in hard.adm())
check('annihilators of (0,1): one entry in each state, nulling in the one and excluding in the other',
      soft.N((0, 1)) == {0} and soft.Nh((0, 1)) == set() and hard.N((0, 1)) == {2} and hard.Nh((0, 1)) == {2})
nomatch = ((0, 1), {(0, 1), (1, 0)}, {(0, 1): F(1), (1, 0): F(1)})
s2, h2 = State(2, soft.entries + [nomatch]), State(2, hard.entries + [nomatch])
check('an added entry that excludes the matches: no law in either; the admissible set is the two mismatches in the soft state and empty in the hard one',
      s2.law() is None and h2.law() is None and s2.adm() == [(0, 1), (1, 0)] and h2.adm() == [])
pos = ((0, 1), allc, {c: F(1) for c in allc})
check('reweighting the joint entry to positive weights: the soft state gives the mismatches probability, the hard one cannot',
      State(2, [pos]).law()[(0, 1)] > 0 and State(2, [fair(0), fair(1), (tie[0], tie[1], {(0, 0): F(3), (1, 1): F(2)})]).law()[(0, 1)] == 0)
check('replacing the joint entry by a full positive one: the mismatches get probability in both',
      State(2, [pos]).law()[(0, 1)] > 0 and State(2, [fair(0), fair(1), pos]).law()[(0, 1)] > 0)
point1 = ((1,), {(0,), (1,)}, {(0,): F(0), (1,): F(1)})
check('replacing another entry and keeping the tie: the mismatches stay at zero',
      State(2, [fair(0), point1, tie]).law() == {(0, 0): F(0), (0, 1): F(0), (1, 0): F(0), (1, 1): F(1)})
double = State(2, [fair(0), fair(1), tie, softtie])
check('with both a tie and a nulling entry, no single replacement revives the mismatch, and replacing both does',
      double.N((0, 1)) == {2, 3}
      and State(2, [fair(0), fair(1), pos, softtie]).law()[(0, 1)] == 0
      and State(2, [fair(0), fair(1), tie, pos]).law()[(0, 1)] == 0
      and State(2, [fair(0), fair(1), pos, pos]).law()[(0, 1)] > 0)

print('6. Independence: separated, and cancelled')
g6 = True; n6 = 0
for trial in range(400):
    # three attributes, entries on {0,2} and {1,2} only: attribute 2 separates 0 from 1
    def e2(i):
        adm = set(c for c in allc if random.random() < 0.85) or {(0, 0)}
        return ((i, 2), adm, {c: F(random.randint(0, 4)) for c in adm})
    L = State(3, [e2(0), e2(1)]).law()
    if L is None: continue
    for c in (0, 1):
        pc = sum(p for v, p in L.items() if v[2] == c)
        if pc == 0: continue
        for a in (0, 1):
            for b in (0, 1):
                pab = sum(p for v, p in L.items() if v == (a, b, c))
                pa = sum(p for v, p in L.items() if v[0] == a and v[2] == c)
                pb = sum(p for v, p in L.items() if v[1] == b and v[2] == c)
                g6 &= (pab * pc == pa * pb)
    n6 += 1
check('%d random reweightings, exclusions included: the separating attribute screens the other two in every one' % n6, g6)
pcA = {0: (F(4, 10), F(2, 10), F(4, 10)), 1: (F(2, 10), F(6, 10), F(2, 10))}
pb = [F(1, 10), F(5, 10), F(9, 10)]
eff = lambda pb_: [sum(pcA[a][c] * pb_[c] for c in range(3)) for a in (0, 1)]
check('the cancelling chain: P(B = 1) = 1/2 under both settings of A', eff(pb) == [F(1, 2), F(1, 2)])
pb2 = [F(1, 10), F(5, 10), F(8, 10)]
check('one weight changed from 0.9 to 0.8: the two settings give 0.46 and 0.48', eff(pb2) == [F(46, 100), F(48, 100)])
fixed = True
for trial in range(200):
    adm = {(0, 0), (0, 1)}                                    # an exclusion that fixes attribute 0 at the value 0
    L = State(2, [((0, 1), adm, {c: F(random.randint(1, 5)) for c in adm})]).law()
    px0 = sum(p for v, p in L.items() if v[0] == 0)
    fixed &= (px0 == 1)
check('an exclusion that fixes an attribute: independent of its neighbour under every reweighting, though joined to it', fixed)

# ---- added in R1394 (Dec 18 2026), after the review of that day
print('7. Conventions: the weight outside the admissible set, mechanism histories, settling on the original scope, a constraint written twice')
class Guard(dict):                                            # a weight that refuses to be read at a combination its entry does not admit
    def __missing__(self, key): raise KeyError('a local weight was read outside its admitted set')
g7 = True
for trial in range(2000):
    n = random.choice([2, 3])
    st = State(n, [(s_, a_, Guard(w_)) for s_, a_, w_ in (rand_entry(n) for _ in range(random.choice([1, 2, 3])))])
    try:
        for v in assignments(n):
            g7 &= (st.weight(v) == 0) if v not in st.adm() else True
    except KeyError:
        g7 = False
check('2000 random states: the weight is zero outside the admissible set and no local weight is read at an excluded combination', g7)
def history_state(mechs, n, settle=None):
    """a mechanism history as a State: entry k has scope (inputs of k, output k), admits every combination, row sums one"""
    ent = []
    for j, (fam, inp, tab) in enumerate(mechs):
        scope = tuple(inp) + (fam,); combos = list(product((0, 1), repeat=len(scope)))
        if settle is not None and settle[0] == j:
            w = {c: F(int(c[-1] == settle[1])) for c in combos}             # the point kernel, the same at every value of the inputs
        else:
            w = {c: (tab[c[:-1]] if c[-1] == 1 else 1 - tab[c[:-1]]) for c in combos}
        ent.append((scope, set(combos), w))
    return State(n, ent)
g7b = True
for alpha in (F(0), F(1, 3), F(1, 2), F(1)):
    mechs = [(0, (), {(): F(1, 2)}), (1, (0,), {(0,): F(0), (1,): F(1)}),
             (2, (0, 1), {(0, 0): F(0), (1, 1): F(1), (0, 1): 1 - alpha, (1, 0): F(1, 2)})]
    H = history_state(mechs, 3)
    g7b &= sum(H.weight(v) for v in assignments(3)) == 1 and H.law() == obs_law(mechs, 3)
    for k in range(3):
        for x in (0, 1):
            Hs = history_state(mechs, 3, settle=(k, x))
            g7b &= sum(Hs.weight(v) for v in assignments(3)) == 1 and Hs.law() == settle_law(mechs, k, x, 3)
    extra = history_state(mechs, 4)                                          # a fourth attribute that is no entry's output
    g7b &= sum(extra.weight(v) for v in assignments(4)) == 2
check('a mechanism history has normalizer 1; settling as a replacement on the original scope by the point kernel gives the truncated product, normalizer 1; an attribute that is no output doubles the sum', g7b)
twice = State(2, [fair(0), fair(1), tie, tie])
check('the tie written twice: the table is unchanged, the mismatch has two annihilators, and replacing one copy leaves it at zero',
      twice.law() == table and twice.N((0, 1)) == {2, 3} and State(2, [fair(0), fair(1), tie, pos]).law()[(0, 1)] == 0
      and State(2, [fair(0), fair(1), pos, pos]).law()[(0, 1)] > 0)

print('8. One joint law as a chain, a fork and a reversed chain (the corollary on inherited calculus in the parent paper)')
def three_histories(pA, pC_A, pB_C):
    """joint of (A, C, B) from the chain A -> C -> B; returns the laws of B under settled A and of A under settled B in each history"""
    nA, nC, nB = len(pA), len(pC_A[0]), len(pB_C[0])
    J = {(a, c, b): pA[a] * pC_A[a][c] * pB_C[c][b] for a in range(nA) for c in range(nC) for b in range(nB)}
    pC = [sum(J[(a, c, b)] for a in range(nA) for b in range(nB)) for c in range(nC)]
    pB = [sum(J[(a, c, b)] for a in range(nA) for c in range(nC)) for b in range(nB)]
    pA_C = [[sum(J[(a, c, b)] for b in range(nB)) / pC[c] for a in range(nA)] for c in range(nC)]
    pC_B = [[sum(J[(a, c, b)] for a in range(nA)) / pB[b] for c in range(nC)] for b in range(nB)]
    # each history reproduces the joint
    same = all(J[(a, c, b)] == pC[c] * pA_C[c][a] * pB_C[c][b] == pB[b] * pC_B[b][c] * pA_C[c][a]
               for a in range(nA) for c in range(nC) for b in range(nB))
    chain_B = [[sum(pC_A[a][c] * pB_C[c][b] for c in range(nC)) for b in range(nB)] for a in range(nA)]     # settle A in A -> C -> B
    fork_B = [pB for a in range(nA)]                                                                          # settle A in A <- C -> B
    rev_B = [pB for a in range(nA)]                                                                           # settle A in A <- C <- B
    chain_A = [pA for b in range(nB)]; fork_A = [pA for b in range(nB)]                                       # settle B in the first two
    rev_A = [[sum(pC_B[b][c] * pA_C[c][a] for c in range(nC)) for a in range(nA)] for b in range(nB)]         # settle B in the third
    return same, chain_B, fork_B, rev_B, chain_A, fork_A, rev_A
half = [F(1, 2), F(1, 2)]
pC_A = [[F(4, 10), F(2, 10), F(4, 10)], [F(2, 10), F(6, 10), F(2, 10)]]
for label, last in (('cancelling', F(9, 10)), ('not cancelling', F(8, 10))):
    pB_C = [[1 - q, q] for q in (F(1, 10), F(5, 10), last)]
    same, chain_B, fork_B, rev_B, chain_A, fork_A, rev_A = three_histories(half, pC_A, pB_C)
    moved_B = chain_B[0] != chain_B[1]; moved_A = rev_A[0] != rev_A[1]
    check('%s weights: the three histories have one joint law; settling A moves B only in the chain (%s there); settling B moves A only in the reversed chain (%s there)'
          % (label, 'it does' if moved_B else 'it does not, the paths cancelling', 'it does' if moved_A else 'it does not'),
          same and fork_B[0] == fork_B[1] and rev_B[0] == rev_B[1] and chain_A[0] == chain_A[1] and fork_A[0] == fork_A[1]
          and moved_B == (label == 'not cancelling') and (moved_A == (label == 'not cancelling')))

print()
print('ALL CHECKS PASSED' if ok_all else 'SOME CHECK FAILED')
