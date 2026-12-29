# R1098: the checks of R1097 (r1097/evidence_checks.py, parts A and B, seeds 108701 and 109701), rerun unchanged, and part C, the checks of the
# second review of the evidence paper (seed 109801): the rule of Dubois and Prade at the second tier where no focal set is a single value, by the size of
# the frame; the example on five values on larger frames; the effective filling of an Aethus on one attribute.
# R1097: checks of the statements of the evidence-theory paper (evidence.tex) as revised in R1097, and of the statements carried from it into the
# brief, the pocket guide, the tree paper, the union paper and the long paper. Exact rational arithmetic throughout.
# Part A repeats the checks of R1087 (r1087/evidence_checks.py, seed 108701), now under the convention that the state on every value of the attribute
# asserts nothing and is not an item of a closure (the long paper's Definitions of state and of closure). Part B adds the checks of R1097 (seed 109701).
# One attribute X with a finite set of values (pins). An Aethus on X is the closure of a representation: a set of asserted states (fillings) and of held
# irreducibility pins e_Q. Closure rules on one attribute: narrowing; propagation through the pins' pairwise disjointness (a held determinate state
# excludes every other pin; an exclusion narrows every state); elimination; invalidation (empty filling; e_Q with a nonempty filling strictly inside Q).
# Elimination is run in three forms: "stated" (the long paper's rule), "restricted" (not at an excluded pin) and "none"; the paper's statements are
# checked under the stated rule.
# Test domains (also written to evidence_checks.json):
#  - closure lemma and its part (iii), and the fibres of the closure map on conflicting pairs: every unordered pair of disjoint nonempty sets of values
#    on frames of 2, 3, 4 and 5 values (1 + 6 + 25 + 90 = 122 pairs), and every pair of such pairs on each frame;
#  - the unit convention: every representation of at most three states not containing the full set, on frames of 2, 3 and 4 values;
#  - random pairs of mass functions with 1 to 4 focal sets and weights drawn from 1..9, on frames of 2, 3, 4 and 5 values (counts in the output);
#  - every family of valid fillings containing the single values, on frames of 2, 3 and 4 values (2, 16 and 2048 families), with every nonempty set R.
import itertools, random, json
from fractions import Fraction as Fr
def subsets(Om, nonempty=True):
    L = sorted(Om); out = []
    for r in range(1 if nonempty else 0, len(L) + 1): out += [frozenset(c) for c in itertools.combinations(L, r)]
    return out
def closure_lit(Om, states, pins, elim="stated"):
    S = set(frozenset(s) for s in states); E = set(); bad = False
    while True:
        new = set()
        for a in S:
            for b in S: new.add(a & b)                                   # narrowing
        for s in S:
            if len(s) == 1:
                (q,) = tuple(s); E |= {p for p in Om if p != q}           # propagation through disjointness
        for s in list(S | new):
            for p in E: new.add(s - {p})                                 # an exclusion narrows every state
        for p in Om:                                                     # elimination
            if elim != "none" and all(r in E for r in Om if r != p) and (elim == "stated" or p not in E): new.add(frozenset([p]))
        if frozenset() in S | new: bad = True
        for Q in pins:                                                   # invalidation by an irreducibility pin
            if any(t and t < Q for t in S | new): bad = True
        if new <= S: break
        S |= new
    F = frozenset(Om) - E
    for s in S: F &= s
    valid = not bad and len(F) > 0
    return (frozenset(S), frozenset(E), frozenset(pins), valid), F
CACHE = {}
def closure(Om, states, pins, elim="stated"):
    # the convention: the state on every value asserts nothing and is not an item
    Om = frozenset(Om); st = frozenset(frozenset(s) for s in states if frozenset(s) != Om); k = (Om, st, frozenset(pins), elim)
    if k not in CACHE: CACHE[k] = closure_lit(Om, st, pins, elim)
    return CACHE[k]
def maximal_states(cl): S = [s for s in cl[0] if s]; return {s for s in S if not any(s < t for t in S)}
def maximal_broad(cl): S = [s for s in cl[0] if len(s) >= 2]; return frozenset(s for s in S if not any(s < t for t in S))
cnt = {}
def ok(name, cond):
    cnt[name] = cnt.get(name, 0) + 1
    assert cond, name
def zeta_vec(F, V): return {Q: Fr(1) for Q in V if Q <= F}
def realize(term_weights, Om, V):
    out = {}
    for (states, pins), w in term_weights.items():
        cl, F = closure(Om, states, pins)
        if any(Q not in V for Q in pins): continue                       # a declared-invalid irreducible state
        if not cl[3]: continue
        vec = {Q: Fr(1) for Q in pins} if pins else zeta_vec(F, V)
        if pins: assert F == next(iter(pins))
        for Q, c in vec.items(): out[Q] = out.get(Q, 0) + w*c
    return {Q: c for Q, c in out.items() if c}
def body(m): return {((S,), ()): w for S, w in m.items() if w}
def key(st, pins):
    o = lambda s: (len(s), sorted(s)); return (tuple(sorted(set(st), key=o)), tuple(sorted(set(pins), key=o)))
def product(x, y):
    out = {}
    for (s1, p1), w1 in x.items():
        for (s2, p2), w2 in y.items():
            k = key(set(s1) | set(s2), set(p1) | set(p2)); out[k] = out.get(k, 0) + w1*w2
    return out
def conj(m1, m2):
    out = {}
    for S, a in m1.items():
        for S2, b in m2.items(): out[S & S2] = out.get(S & S2, 0) + a*b
    return {k: v for k, v in out.items() if v}
def dempster(m1, m2):
    c = conj(m1, m2); K = c.get(frozenset(), 0)
    return ({T: v/(1 - K) for T, v in c.items() if T and v} if K < 1 else None), K
def tbm(m1, m2): return conj(m1, m2)
def yager(m1, m2, Om):
    c = conj(m1, m2); y = {T: v for T, v in c.items() if T}; K = c.get(frozenset(), 0)
    if K: y[frozenset(Om)] = y.get(frozenset(Om), 0) + K
    return y
def dubois_prade(m1, m2):
    out = {}
    for S, a in m1.items():
        for S2, b in m2.items():
            T = (S & S2) or (S | S2); out[T] = out.get(T, 0) + a*b
    return out
def commonality(m, P): return {Q: sum((w for S, w in m.items() if Q <= S), Fr(0)) for Q in P}
def moebius(c, P): return {S: sum(((-1)**len(Q - S))*c.get(Q, 0) for Q in P if S <= Q) for S in P}
def rand_mass(P, k):
    F = random.sample(P, k); w = [Fr(random.randint(1, 9)) for _ in F]; t = sum(w); return {S: x/t for S, x in zip(F, w)}
def proportional(x, y):
    x = {k: v for k, v in x.items() if v}; y = {k: v for k, v in y.items() if v}
    if not x or not y: return not x and not y
    if set(x) != set(y): return False
    k0 = next(iter(x)); return all(x[k]*y[k0] == y[k]*x[k0] for k in x) and x[k0]*y[k0] > 0
def tier1(m1, m2, Om):
    t = {}
    for (st, pins), w in product(body(m1), body(m2)).items():
        cl, F = closure(Om, st, pins); t[cl] = t.get(cl, 0) + w
    return {k: v for k, v in t.items() if v}
def filling(cl, Om):
    F = frozenset(Om) - cl[1]
    for t in cl[0]: F &= t
    return F
random.seed(108701)
# ============================== Part A: the checks of R1087, under the convention
Om = frozenset("MCT"); zpairs = [(frozenset("M"), frozenset("C")), (frozenset("M"), frozenset("T")), (frozenset("T"), frozenset("C"))]
zst = {pair: closure(Om, pair, [], "stated")[0] for pair in zpairs}; zre = {pair: closure(Om, pair, [], "restricted")[0] for pair in zpairs}
ok("A. Zadeh: the three conflicts are one Aethus under the stated rule", len(set(zst.values())) == 1)
ok("A. Zadeh: that Aethus holds the determinate state at every value", all(frozenset(v) in zst[zpairs[0]][0] for v in "MCT"))
ok("A. Zadeh: three Aethae under the restricted rule", len(set(zre.values())) == 3)
for n in (2, 3, 4):
    Om = frozenset("abcd"[:n]); P = subsets(Om); seen = {}; seen_r = {}; singles = {frozenset([p]) for p in Om}
    for S, S2 in itertools.combinations_with_replacement(P, 2):
        cl, F = closure(Om, [S, S2], [], "stated"); clr, Fr_ = closure(Om, [S, S2], [], "restricted"); cln, Fn = closure(Om, [S, S2], [], "none")
        ok("A. validity is a nonempty intersection", cl[3] == bool(S & S2)); ok("A. the filling is the intersection", F == (S & S2))
        ok("A. validity and filling do not depend on the form of elimination", (cl[3], F) == (clr[3], Fr_) == (cln[3], Fn))
        ok("A. on one attribute the restricted rule is no elimination", clr == cln)
        if S & S2: ok("A. on a valid Aethus the three forms of elimination agree", cl == clr == cln)
        else:
            ok("A. restricted rule: the pair is the maximal states of an invalid term", maximal_states(clr) == {S, S2})
            ok("A. restricted rule: distinct pairs give distinct invalid terms", seen_r.setdefault(clr, (S, S2)) == (S, S2))
            broad = [T for T in (S, S2) if len(T) >= 2]
            if len(broad) == 2:
                ok("A. Lemma 1 (i): two broad states hold the two and the empty filling, and exclude nothing", cl[0] == frozenset([S, S2, frozenset()]) and not cl[1])
                kk = ("pair", frozenset([S, S2]))
            else:
                inside = {T for B in broad for T in subsets(B)}
                ok("A. Lemma 1 (ii): every determinate state, and the states inside the broad member", cl[0] == frozenset(singles | inside | {frozenset()}) and cl[1] == Om)
                kk = ("broad", broad[0]) if broad else ("bot",)
            ok("A. Lemma 1: the invalid Aethus is indexed by the broad members of the pair", seen.setdefault(cl, kk) == kk)
    ok("A. Lemma 1: the index is one-to-one", len(set(seen.values())) == len(seen))
for n in (2, 3, 4):
    Om = frozenset("abcd"[:n]); P = subsets(Om); Vall = set(P); Vcl = {Q for Q in P if len(Q) == 1}
    for Q, Q2 in itertools.product(P, P):
        cl, F = closure(Om, [Q, Q2], [Q, Q2] if Q != Q2 else [Q])
        ok("A. irreducible states are orthogonal idempotents", cl[3] == (Q == Q2))
    for trial in range(60 if n < 4 else 25):
        m1, m2 = rand_mass(P, random.randint(1, min(4, len(P)))), rand_mass(P, random.randint(1, min(4, len(P))))
        x, y = body(m1), body(m2); xy = product(x, y)
        grouped = {}
        for (st, pins), w in xy.items():
            cl, F = closure(Om, st, pins); grouped[F] = grouped.get(F, 0) + w
        ok("A. tier 1 grouped by filling is the conjunctive rule", {k: v for k, v in grouped.items() if v} == conj(m1, m2))
        mc = {T: v for T, v in conj(m1, m2).items() if T and v}
        ok("A. tier 2 is the conjunctive rule with the conflict removed", realize(xy, Om, Vall) == realize(body(mc), Om, Vall))
        q1, q2 = commonality(m1, P), commonality(m2, P)
        ok("A. coefficients are the commonality function", realize(x, Om, Vall) == {Q: c for Q, c in q1.items() if c})
        ok("A. joint assertion multiplies commonalities", realize(xy, Om, Vall) == {Q: q1[Q]*q2[Q] for Q in P if q1[Q]*q2[Q]})
        ok("A. Moebius inversion recovers the masses", {S: v for S, v in moebius(q1, P).items() if v} == {S: v for S, v in m1.items() if v})
        d, K = dempster(m1, m2)
        if K < 1: ok("A. tier 3 is Dempster's rule", proportional(realize(xy, Om, Vall), realize(body(d), Om, Vall)) and sum(d.values()) == 1)
        else: ok("A. total conflict is the invalid class", realize(xy, Om, Vall) == {})
        R = random.choice(P); dc, Kc = dempster(m1, {R: Fr(1)})
        if Kc < 1: ok("A. conditioning is joint assertion with a state", proportional(realize(product(x, body({R: Fr(1)})), Om, Vall), realize(body(dc), Om, Vall)))
        pl1 = {a: sum((w for S, w in m1.items() if a in S), Fr(0)) for a in Om}; pl2 = {a: sum((w for S, w in m2.items() if a in S), Fr(0)) for a in Om}
        ok("A. classical class is the contour", realize(x, Om, Vcl) == {frozenset([a]): v for a, v in pl1.items() if v})
        ok("A. classical product is the product of contours", realize(xy, Om, Vcl) == {frozenset([a]): pl1[a]*pl2[a] for a in Om if pl1[a]*pl2[a]})
        if K < 1:
            pld = {a: sum((w for S, w in d.items() if a in S), Fr(0)) for a in Om}; Z = sum(pl1[a]*pl2[a] for a in Om)
            if Z: ok("A. plausibility transformation commutes with Dempster's rule", all(pld[a]/sum(pld.values()) == pl1[a]*pl2[a]/Z for a in Om))
        t1 = tier1(m1, m2, Om); yag = {}
        for cl, w in t1.items():
            k = filling(cl, Om) if cl[3] else Om; yag[k] = yag.get(k, 0) + w
        ok("A. Yager's rule from the first tier", {k: v for k, v in yag.items() if v} == yager(m1, m2, Om))
    Pb = [S for S in P if len(S) >= 2]
    for trial in range(60 if n >= 3 else 5):
        m1, m2 = rand_mass(Pb, random.randint(1, min(4, len(Pb)))), rand_mass(Pb, random.randint(1, min(4, len(Pb))))
        dp = {}
        for cl, w in tier1(m1, m2, Om).items():
            if cl[3]: F = filling(cl, Om); dp[F] = dp.get(F, 0) + w
            else:
                mx = maximal_states(cl); assert len(mx) == 2; S1, S2 = tuple(mx); dp[S1 | S2] = dp.get(S1 | S2, 0) + w
        ok("A. Dubois-Prade's rule from the first tier, no single-value focal sets", {k: v for k, v in dp.items() if v} == dubois_prade(m1, m2))
    for Q in P:
        inv = moebius({Q: 1}, P)
        ok("A. irreducible state outside the cone iff two or more values", (min(inv.values()) < 0) == (len(Q) >= 2))
        if len(Q) >= 2: ok("A. its Moebius inverse alternates", all(inv[S] == (-1)**len(Q - S) for S in P if S <= Q) and all(inv[S] == 0 for S in P if not S <= Q))
    for Q in P:
        e = {}
        for S in P:
            if S <= Q:
                for Q2, c in zeta_vec(S, Vall).items(): e[Q2] = e.get(Q2, 0) + (-1)**len(Q - S)*c
        ok("A. Moebius idempotents are the irreducible states", {k: v for k, v in e.items() if v} == {Q: 1})
    for R, S in itertools.product(P, P):
        ok("A. evidence narrows a broad state", realize(product(body({R: Fr(1)}), body({S: Fr(1)})), Om, Vall) == {Q: Fr(1) for Q in P if Q <= (R & S)})
        ok("A. evidence contradicts or keeps an irreducible state", realize(product(body({R: Fr(1)}), {((S,), (S,)): Fr(1)}), Om, Vall) == ({S: Fr(1)} if S <= R else {}))
Om = frozenset("MCT"); P = subsets(Om)
zm1 = {frozenset("M"): Fr(99, 100), frozenset("T"): Fr(1, 100)}; zm2 = {frozenset("C"): Fr(99, 100), frozenset("T"): Fr(1, 100)}
terms = []
for (st, pins), w in product(body(zm1), body(zm2)).items():
    cl, F = closure(Om, st, pins); terms.append(("".join(sorted("".join(sorted(s)) for s in st)), float(w), cl[3]))
ok("A. Zadeh: the first tier is two terms, 0.9999 on one invalid Aethus and 0.0001 on the tumor", sorted((w, cl[3]) for cl, w in tier1(zm1, zm2, Om).items()) == [(Fr(1, 10000), True), (Fr(9999, 10000), False)])
d, K = dempster(zm1, zm2)
ok("A. Zadeh conflict", K == Fr(9999, 10000)); ok("A. Zadeh Dempster", d == {frozenset("T"): 1})
dpz = dubois_prade(zm1, zm2)
ok("A. Zadeh: the rule of Dubois and Prade sends the three conflicts to three unions", dpz == {frozenset("MC"): Fr(9801, 10000), frozenset("MT"): Fr(99, 10000), frozenset("CT"): Fr(99, 10000), frozenset("T"): Fr(1, 10000)})
out = {"zadeh_terms": sorted(terms), "zadeh_K": float(K)}
Om = frozenset("abc"); P = subsets(Om)
w1 = {frozenset("ab"): Fr(6, 10), Om: Fr(4, 10)}; w2 = {frozenset("bc"): Fr(7, 10), frozenset("a"): Fr(3, 10)}
q1, q2 = commonality(w1, P), commonality(w2, P); qq = {Q: q1[Q]*q2[Q] for Q in P}; mm = moebius(qq, P)
ok("A. worked example", {k: v for k, v in mm.items() if v} == conj(w1, w2))
out["worked"] = {"q1": {"".join(sorted(Q)): float(v) for Q, v in q1.items()}, "q2": {"".join(sorted(Q)): float(v) for Q, v in q2.items()},
                 "product": {"".join(sorted(Q)): float(v) for Q, v in qq.items()}, "masses": {"".join(sorted(S)): float(v) for S, v in mm.items() if v}}
# ============================== Part B: the checks of R1097
random.seed(109701); dom = {}
# --- B1. the unit: the state on every value is not an item of a closure
Om = frozenset("abc"); S = frozenset("ab")
ok("B1. literally, [X:S] and [X:S].[X:Omega] have different closures (Omega = abc, S = ab)", closure_lit(Om, [S], [])[0] != closure_lit(Om, [S, Om], [])[0])
ok("B1. literally, the two have one filling", closure_lit(Om, [S], [])[1] == closure_lit(Om, [S, Om], [])[1])
ok("B1. under the convention they are one Aethus", closure(Om, [S], []) == closure(Om, [S, Om], []))
ok("B1. under the convention [X:Omega] is the closure of no states", closure(Om, [Om], []) == closure(Om, [], []))
for n in (2, 3, 4):
    Om = frozenset("abcd"[:n]); P = [Q for Q in subsets(Om) if Q != Om]; reps = 0
    for r in (1, 2, 3):
        for R in itertools.combinations(P, r):
            reps += 1; cl, F = closure_lit(Om, R, [])
            ok("B1. no closure rule concludes the state on every value, so the convention is the removal of that state from the representation", Om not in cl[0])
            ok("B1. under the convention [X:Omega] is the unit at the first tier", closure(Om, list(R) + [Om], []) == closure(Om, R, []))
    dom["unit_representations_n%d" % n] = reps
# --- B2. the closure lemma on frames of 2 to 5 values, with part (iii), and the fibres of the closure map
fibres_all = {}; npairs = 0
for n in (2, 3, 4, 5):
    Om = frozenset("abcde"[:n]); P = subsets(Om); singles = {frozenset([p]) for p in Om}
    pairs = [(S, S2) for S, S2 in itertools.combinations(P, 2) if not (S & S2)]; npairs += len(pairs); dom["disjoint_pairs_n%d" % n] = len(pairs)
    prod = {}
    for S, S2 in pairs:
        cl, F = closure(Om, [S, S2], []); cll, Fl = closure_lit(Om, [S, S2], [])
        ok("B2. the convention does not change the closure of a conflicting pair", cl == cll)
        ok("B2. a conflicting pair is invalid", not cl[3])
        broad = frozenset(T for T in (S, S2) if len(T) >= 2)
        if len(broad) == 2: ok("B2. Lemma (i)", cl[0] == frozenset([S, S2, frozenset()]) and not cl[1])
        else:
            inside = {T for B in broad for T in subsets(B)}
            ok("B2. Lemma (ii)", cl[0] == frozenset(singles | inside | {frozenset()}) and cl[1] == Om)
        ok("B2. Lemma (iii): the broad members of the pair are the maximal states of two or more values held", maximal_broad(cl) == broad)
        prod[(S, S2)] = (cl, broad)
    for (p1, (c1, b1)), (p2, (c2, b2)) in itertools.combinations(prod.items(), 2):
        ok("B2. Lemma (iii): two conflicting products are one Aethus exactly when the pairs have the same broad members", (c1 == c2) == (b1 == b2))
    fib = {}
    for (S, S2), (cl, b) in prod.items(): fib.setdefault(cl, set()).update({(S, S2), (S2, S)})
    fibres_all[n] = (Om, fib)
    dom["conflict_aethae_n%d" % n] = len(fib)
ok("B2. 122 unordered pairs of disjoint nonempty sets on frames of 2 to 5 values", npairs == 122)
dom["disjoint_pairs_total"] = npairs
# --- B3. recoverability: a rule that reassigns by pairs is a function of the first tier exactly when its destination is constant on the fibres
rules = {"TBM": lambda S, S2, Om: frozenset(), "Yager": lambda S, S2, Om: frozenset(Om), "Dubois-Prade": lambda S, S2, Om: S | S2}
def reassign(m1, m2, d, Om):
    out = {}
    for S, a in m1.items():
        for S2, b in m2.items():
            T = (S & S2) if (S & S2) else d(S, S2, Om); out[T] = out.get(T, 0) + a*b
    return {k: v for k, v in out.items() if v}
for n, (Om, fib) in fibres_all.items():
    for name, d in rules.items():
        for cl, prs in fib.items():
            const = len({d(S, S2, Om) for S, S2 in prs}) == 1
            broad = maximal_broad(cl)
            if name != "Dubois-Prade": ok("B3. the destinations of the transferable belief model and of Yager's rule are constant on every fibre", const)
            else:
                expect = len(broad) == 2 or (len(broad) == 1 and len(Om - next(iter(broad))) == 1) or (len(broad) == 0 and n == 2)
                ok("B3. the union is constant on a fibre exactly when the fibre is one pair of broad sets, or one single value is left outside the broad member, or the frame has two values", const == expect)
                if not const:   # necessity: the categorical witnesses
                    (S, S2), (R, R2) = next((p, q) for p in prs for q in prs if d(*p, Om) != d(*q, Om))
                    a, b = ({S: Fr(1)}, {S2: Fr(1)}), ({R: Fr(1)}, {R2: Fr(1)})
                    ok("B3. necessity: two categorical pairs with one first tier and different results of the rule of Dubois and Prade", tier1(*a, Om) == tier1(*b, Om) and dubois_prade(*a) != dubois_prade(*b))
def decode(t1, Om, fib, d):
    out = {}
    for cl, w in t1.items():
        if cl[3]: T = filling(cl, Om)
        else:
            dests = {d(S, S2, Om) for S, S2 in fib[cl]}; assert len(dests) == 1; T = next(iter(dests))
        out[T] = out.get(T, 0) + w
    return {k: v for k, v in out.items() if v}
ncases = {}
for n, (Om, fib) in fibres_all.items():
    P = subsets(Om); Pb = [S for S in P if len(S) >= 2]; cases = 0; groups = {}
    sample = [({S: Fr(1)}, {S2: Fr(1)}) for S in P for S2 in P]                   # every pair of categorical mass functions
    for trial in range({2: 200, 3: 400, 4: 400, 5: 150}[n]):
        PP = random.choice([P, Pb])
        sample.append((rand_mass(PP, random.randint(1, min(4, len(PP)))), rand_mass(PP, random.randint(1, min(4, len(PP))))))
    for m1, m2 in sample:
        cases += 1; t1 = tier1(m1, m2, Om)
        for name in ("TBM", "Yager"):
            ok("B3. sufficiency: the transferable belief model and Yager's rule read from the first tier", decode(t1, Om, fib, rules[name]) == reassign(m1, m2, rules[name], Om))
        ok("B3. the reassignment of the transferable belief model is the conjunctive rule", reassign(m1, m2, rules["TBM"], Om) == tbm(m1, m2))
        ok("B3. the reassignment of Yager is Yager's rule", reassign(m1, m2, rules["Yager"], Om) == yager(m1, m2, Om))
        dd, K = dempster(m1, m2); tb = decode(t1, Om, fib, rules["TBM"]); Kt = tb.get(frozenset(), 0)
        ok("B3. Dempster's rule read from the first tier, through the transferable belief model", K == Kt and (dd is None if K == 1 else dd == {T: v/(1 - Kt) for T, v in tb.items() if T}))
        if all(len(S) >= 2 for S in list(m1) + list(m2)):
            ok("B3. sufficiency: the rule of Dubois and Prade read from the first tier where no focal set is a single value", decode(t1, Om, fib, rules["Dubois-Prade"]) == dubois_prade(m1, m2))
        g = frozenset(t1.items()); r = (frozenset(tbm(m1, m2).items()), frozenset(yager(m1, m2, Om).items()), frozenset(dubois_prade(m1, m2).items()))
        groups.setdefault(g, set()).add(r)
    ok("B3. on the sample, the transferable belief model and Yager's rule are functions of the first tier", all(len({r[0] for r in v}) == 1 and len({r[1] for r in v}) == 1 for v in groups.values()))
    if n >= 3: ok("B3. on the sample, the rule of Dubois and Prade is not a function of the first tier", any(len({r[2] for r in v}) > 1 for v in groups.values()))
    ncases["recoverability_n%d" % n] = cases
# the five-value example and the three-value example
Om = frozenset("abcde"); P = subsets(Om); f = frozenset
g1 = {f("ab"): Fr(1)}; g2 = {f("bc"): Fr(1, 2), f("cd"): Fr(1, 2)}; g2p = {f("bc"): Fr(1, 2), f("ce"): Fr(1, 2)}
(d1, K1), (d2, K2) = dempster(g1, g2), dempster(g1, g2p)
ok("B3. five values: both conflicts are one half", K1 == K2 == Fr(1, 2))
ok("B3. five values: one conjunctive combination, a half on b and a half on the empty set", conj(g1, g2) == conj(g1, g2p) == {f("b"): Fr(1, 2), f(): Fr(1, 2)})
ok("B3. five values: Dempster gives b unit mass in both", d1 == d2 == {f("b"): Fr(1)})
ok("B3. five values: one Yager combination", yager(g1, g2, Om) == yager(g1, g2p, Om))
t1a, t1b = tier1(g1, g2, Om), tier1(g1, g2p, Om)
ok("B3. five values: different first tiers", t1a != t1b)
inv_a = [cl for cl in t1a if not cl[3]]; inv_b = [cl for cl in t1b if not cl[3]]
ok("B3. five values: the invalid terms hold ab, cd and ab, ce with the empty filling", len(inv_a) == len(inv_b) == 1 and inv_a[0][0] == frozenset([f("ab"), f("cd"), f()]) and inv_b[0][0] == frozenset([f("ab"), f("ce"), f()]))
ok("B3. five values: one class at the second tier and so at the third", realize(product(body(g1), body(g2)), Om, set(P)) == realize(product(body(g1), body(g2p)), Om, set(P)) == {f("b"): Fr(1, 2)})
ok("B3. five values: the rule of Dubois and Prade sends the disputed half to abcd and to abce", dubois_prade(g1, g2) == {f("b"): Fr(1, 2), f("abcd"): Fr(1, 2)} and dubois_prade(g1, g2p) == {f("b"): Fr(1, 2), f("abce"): Fr(1, 2)})
Om3 = frozenset("abc")
ok("B3. three values: a against b and a against c are one Aethus, the bottom", tier1({f("a"): Fr(1)}, {f("b"): Fr(1)}, Om3) == tier1({f("a"): Fr(1)}, {f("c"): Fr(1)}, Om3))
ok("B3. three values: the rule of Dubois and Prade needs ab and ac", dubois_prade({f("a"): Fr(1)}, {f("b"): Fr(1)}) == {f("ab"): 1} and dubois_prade({f("a"): Fr(1)}, {f("c"): Fr(1)}) == {f("ac"): 1})
# --- B4. what the second and third tiers keep
for n in (2, 3, 4):
    Om = frozenset("abcd"[:n]); P = subsets(Om); Vall = set(P); c = 0
    for trial in range({2: 100, 3: 200, 4: 120}[n]):
        m1, m2 = rand_mass(P, random.randint(1, min(4, len(P)))), rand_mass(P, random.randint(1, min(4, len(P))))
        c += 1; real = realize(product(body(m1), body(m2)), Om, Vall)
        ms = {S: v for S, v in moebius(real, P).items() if v}; Krec = 1 - sum(ms.values()); cj = conj(m1, m2); K = cj.get(frozenset(), 0)
        ok("B4. the second tier gives the conjunctive masses on the nonempty sets", ms == {T: v for T, v in cj.items() if T})
        ok("B4. the second tier gives the conflict, one less the total weight on the states", Krec == K)
        tb = dict(ms)
        if Krec: tb[frozenset()] = Krec
        ok("B4. the transferable belief model from the second tier", tb == tbm(m1, m2))
        yg = dict(ms)
        if Krec: yg[Om] = yg.get(Om, 0) + Krec
        ok("B4. Yager's rule from the second tier", yg == yager(m1, m2, Om))
        dd, _ = dempster(m1, m2)
        if K < 1:
            ok("B4. the normalized element of the class is the focal-mass vector, with normalizer the total focal mass", {S: v/(1 - Krec) for S, v in ms.items()} == dd and sum(ms.values()) == 1 - K)
    ncases["second_tier_n%d" % n] = c
Om = frozenset("abcde"); P = subsets(Om)
ok("B4. the rule of Dubois and Prade is not a function of the second tier (the five-value pair)", realize(product(body(g1), body(g2)), Om, set(P)) == realize(product(body(g1), body(g2p)), Om, set(P)) and dubois_prade(g1, g2) != dubois_prade(g1, g2p))
Om = frozenset("ab"); P = subsets(Om)
x1, x2 = ({f("a"): Fr(1)}, {f("a"): Fr(1)}), ({f("a"): Fr(1, 2), f("b"): Fr(1, 2)}, {f("a"): Fr(1)})
r1, r2 = realize(product(body(x1[0]), body(x1[1])), Om, set(P)), realize(product(body(x2[0]), body(x2[1])), Om, set(P))
ok("B4. the third tier does not keep the conflict: one class, conflicts 0 and one half", proportional(r1, r2) and dempster(*x1)[1] == 0 and dempster(*x2)[1] == Fr(1, 2) and tbm(*x1) != tbm(*x2))
Om = frozenset("abc"); P = subsets(Om); Vcl = {Q for Q in P if len(Q) == 1}
y1 = ({f("ab"): Fr(1)}, {f("ab"): Fr(1, 2), f("c"): Fr(1, 2)}); y2 = ({f("a"): Fr(1, 2), f("b"): Fr(1, 2)}, {f("ab"): Fr(1)})
ok("B4. on a classical attribute the second tier does not keep the conflict: one class, conflicts one half and 0",
   realize(product(body(y1[0]), body(y1[1])), Om, Vcl) == realize(product(body(y2[0]), body(y2[1])), Om, Vcl) == {f("a"): Fr(1, 2), f("b"): Fr(1, 2)}
   and dempster(*y1)[1] == Fr(1, 2) and dempster(*y2)[1] == 0)
# --- B5. Bayes' rule: a prior and a likelihood; two posteriors from one prior count it twice
Om = frozenset("ab"); P = subsets(Om); Vall = set(P); a_, b_ = f("a"), f("b")
prior = {a_: Fr(2, 10), b_: Fr(8, 10)}; lik = {a_: Fr(9, 10), b_: Fr(3, 10)}
xy = product(body(prior), body(lik)); valid = {}; invalid = Fr(0)
for (st, pins), w in xy.items():
    cl, F = closure(Om, st, pins)
    if cl[3]: valid[F] = valid.get(F, 0) + w
    else: invalid += w
ok("B5. the product has the valid terms 0.18 and 0.24 and the weight 0.78 on contradictions", valid == {a_: Fr(18, 100), b_: Fr(24, 100)} and invalid == Fr(78, 100))
ok("B5. the contradictions are one Aethus", len({closure(Om, st, pins)[0] for (st, pins) in xy if not closure(Om, st, pins)[0][3]}) == 1)
post = {a_: Fr(3, 7), b_: Fr(4, 7)}
ok("B5. the third tier is the posterior 3/7, 4/7", proportional(realize(xy, Om, Vall), realize(body(post), Om, Vall)))
likm = {a_: Fr(3, 4), b_: Fr(1, 4)}
ok("B5. the mass function proportional to the likelihood has the same class at the third tier", proportional(realize(body(lik), Om, Vall), realize(body(likm), Om, Vall)) and dempster(prior, likm)[0] == post)
lik2 = {a_: Fr(5, 10), b_: Fr(7, 10)}; post2 = dempster(prior, {k: v/sum(lik2.values()) for k, v in lik2.items()})[0]
ok("B5. the second posterior is 5/33, 28/33", post2 == {a_: Fr(5, 33), b_: Fr(28, 33)})
ok("B5. two posteriors from one prior combine to 15/127, 112/127", dempster(post, post2)[0] == {a_: Fr(15, 127), b_: Fr(112, 127)})
ok("B5. the posterior on both observations is 15/43, 28/43, the first posterior with the second likelihood", dempster(post, {k: v/sum(lik2.values()) for k, v in lik2.items()})[0] == {a_: Fr(15, 43), b_: Fr(28, 43)})
for n in (2, 3, 4):
    Om = frozenset("abcd"[:n]); S1 = [f(p) for p in sorted(Om)]
    for trial in range(40):
        pr = rand_mass(S1, n); L = {S: Fr(random.randint(1, 9), 10) for S in S1}; Z = sum(pr[S]*L[S] for S in S1)
        ok("B5. on single values the third tier is prior times likelihood, normalized", dempster(pr, {k: v/sum(L.values()) for k, v in L.items()})[0] == {S: pr[S]*L[S]/Z for S in S1})
# --- B6. ignorance and indifference over every family of valid fillings
fam = {}
for n in (2, 3, 4):
    Om = frozenset("abcd"[:n]); P = subsets(Om); singles = [Q for Q in P if len(Q) == 1]; multi = [Q for Q in P if len(Q) >= 2]; nf = 0
    for r in range(len(multi) + 1):
        for extra in itertools.combinations(multi, r):
            V = set(singles) | set(extra); nf += 1
            for R in P:
                ign = realize(body({R: Fr(1)}), Om, V); uni = realize(body({f([p]): Fr(1, len(R)) for p in R}), Om, V)
                crit = not any(len(Q) >= 2 and Q <= R for Q in V)
                ok("B6. ignorance over R and the uniform distribution on R are one class at the third tier exactly when no valid filling of two or more values lies in R", proportional(ign, uni) == crit)
                if not crit:
                    Q = next(Q for Q in V if len(Q) >= 2 and Q <= R)
                    bay = rand_mass(singles, random.randint(1, len(singles)))
                    ok("B6. where one does, ignorance has coefficient one there and no Bayesian body has any", ign.get(Q) == 1 and realize(body(bay), Om, V).get(Q, 0) == 0)
    fam["n%d" % n] = nf
ok("B6. the families: 2, 16 and 2048", fam == {"n2": 2, "n3": 16, "n4": 2048})
dom["families"] = fam
# --- B7. a proper family: the restricted zeta map has rank |V|, and an explicit pair of non-negative weightings with one realization
def rank(M):
    M = [row[:] for row in M]; r = 0; cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                fct = Fr(M[i][c], 1) / M[r][c]; M[i] = [x - fct*y for x, y in zip(M[i], M[r])]
        r += 1
    return r
for n in (2, 3, 4):
    Om = frozenset("abcd"[:n]); P = subsets(Om); singles = [Q for Q in P if len(Q) == 1]; multi = [Q for Q in P if len(Q) >= 2]
    for r in range(len(multi) + 1):
        for extra in itertools.combinations(multi, r):
            V = sorted(set(singles) | set(extra), key=lambda s: (len(s), sorted(s)))
            M = [[Fr(1) if Q <= S else Fr(0) for S in P] for Q in V]
            ok("B7. the restricted zeta map has rank |V|", rank(M) == len(V))
            ok("B7. its columns at V are unit triangular when ordered by size", all((Q <= S) == (Q == S) for i, Q in enumerate(V) for S in V[:i + 1]))
            for Q0 in (Q for Q in P if Q not in V):
                even = {S: Fr(1) for S in P if S <= Q0 and len(Q0 - S) % 2 == 0}; odd = {S: Fr(1) for S in P if S <= Q0 and len(Q0 - S) % 2 == 1}
                ok("B7. the even and the odd sums below a filling outside V are different non-negative weightings with one realization",
                   even and odd and set(even).isdisjoint(odd) and realize(body(even), Om, set(V)) == realize(body(odd), Om, set(V)))
                ok("B7. with every filling valid they would differ at that filling", realize(body(even), Om, set(P)).get(Q0, 0) - realize(body(odd), Om, set(P)).get(Q0, 0) == 1)
# --- B8. the enlarged frame of exact fillings
for n in (2, 3, 4):
    Om = frozenset("abcd"[:n]); P = subsets(Om); singles = [Q for Q in P if len(Q) == 1]; multi = [Q for Q in P if len(Q) >= 2]
    for trial in range(40):
        V = set(singles) | set(random.sample(multi, random.randint(0, len(multi)))); m = rand_mass(P, random.randint(1, min(4, len(P))))
        E = {S: frozenset(Q for Q in V if Q <= S) for S in P}
        mstar = {}
        for S, w in m.items(): mstar[E[S]] = mstar.get(E[S], 0) + w
        contour = {Q: sum((w for ev, w in mstar.items() if Q in ev), Fr(0)) for Q in V}
        ok("B8. a body of evidence realizes the contour, on the frame of exact fillings, of its masses carried to the events of those fillings", realize(body(m), Om, V) == {Q: c for Q, c in contour.items() if c})
        ok("B8. that contour is the commonality function on V", {Q: c for Q, c in contour.items() if c} == {Q: c for Q, c in commonality(m, P).items() if c and Q in V})
        R = random.choice(P); Q = random.choice(sorted(V, key=lambda s: (len(s), sorted(s))))
        ok("B8. joint assertion with a state is conditioning on its event: it keeps the point mass at Q exactly when Q is in the event", realize(product(body({R: Fr(1)}), {((Q,), (Q,)): Fr(1)}), Om, V) == ({Q: Fr(1)} if Q in E[R] else {}))
# ============================== Part C: the checks of R1098
random.seed(109801); dom["C"] = {}
# --- C1. the rule of Dubois and Prade at the second tier, where no focal set is a single value
nC1 = 0
for n in (2, 3, 4):
    Om = frozenset("abcd"[:n]); P = subsets(Om); broad = [S for S in P if len(S) >= 2]
    dis = [(S, T) for S in broad for T in broad if not (S & T)]
    ok("C1. on four values or fewer two disjoint sets of two or more values are complementary pairs of two values, whose union is the frame",
       all(len(S) == 2 and len(T) == 2 and (S | T) == Om for S, T in dis))
    ok("C1. on two or three values no two sets of two or more values are disjoint", n == 4 or not dis)
    groups = {}
    for S in broad:
        for T in broad:
            c = conj({S: Fr(1)}, {T: Fr(1)}); k2 = tuple(sorted(((tuple(sorted(X)), v) for X, v in c.items() if X)))
            groups.setdefault(k2, set()).add(tuple(sorted((tuple(sorted(X)), v) for X, v in dubois_prade({S: Fr(1)}, {T: Fr(1)}).items())))
    ok("C1. on the categorical pairs the rule of Dubois and Prade is constant on each class at the second tier", all(len(g) == 1 for g in groups.values()))
    for trial in range(400):
        m1 = rand_mass(broad, random.randint(1, len(broad))); m2 = rand_mass(broad, random.randint(1, len(broad))); nC1 += 1
        ok("C1. there the rule of Dubois and Prade is Yager's rule, a function of the second tier", dubois_prade(m1, m2) == yager(m1, m2, Om))
dom["C"]["C1"] = "frames of 2, 3, 4 values: every pair of sets of two or more values, every categorical pair, and %d random pairs without single-value focal sets" % nC1
# --- C2. the example on five values, on frames of five to seven values
for n in (5, 6, 7):
    Om = frozenset("abcdefg"[:n]); P = subsets(Om); f = lambda s: frozenset(s)
    m1 = {f("ab"): Fr(1)}; m2 = {f("bc"): Fr(1, 2), f("cd"): Fr(1, 2)}; m2p = {f("bc"): Fr(1, 2), f("ce"): Fr(1, 2)}
    ok("C2. the two pairs have one conjunctive combination", conj(m1, m2) == conj(m1, m2p))
    ok("C2. and one class at the second tier", realize(product(body(m1), body(m2)), Om, set(P)) == realize(product(body(m1), body(m2p)), Om, set(P)))
    ok("C2. and the rule of Dubois and Prade differs", dubois_prade(m1, m2) != dubois_prade(m1, m2p))
    ok("C2. the rule of Dubois and Prade sends the disputed half to abcd and to abce", dubois_prade(m1, m2).get(f("abcd")) == Fr(1, 2) and dubois_prade(m1, m2p).get(f("abce")) == Fr(1, 2))
dom["C"]["C2"] = "frames of 5, 6, 7 values"
# --- C3. the effective filling: the intersection of the frame with the fillings of the states held
nC3 = 0
for n in (2, 3, 4):
    Om = frozenset("abcd"[:n]); P = [S for S in subsets(Om) if S != Om]
    reps = [()] + [(S,) for S in P] + list(itertools.combinations(P, 2)) + list(itertools.combinations(P, 3))
    for st in reps:
        cl, F = closure(Om, st, ()); nC3 += 1
        prem = frozenset(Om)
        for s in st: prem &= s
        ok("C3. the effective filling is the intersection of the frame with the fillings of the held states", F == filling(cl, Om))
        if cl[3]:
            ok("C3. on a valid Aethus it is the intersection of the premises", F == prem)
            ok("C3. and narrowing puts the state on it in the closure beside the premises", F == Om or F in cl[0])
        else:
            ok("C3. an Aethus without irreducibility pins is invalid exactly when its effective filling is empty", F == frozenset() and prem == frozenset())
    for a in reps[:40]:
        for b in reps[:40]:
            (ca, Fa), (cb, Fb) = closure(Om, a, ()), closure(Om, b, ()); (cab, Fab) = closure(Om, tuple(a) + tuple(b), ())
            ok("C3. a joint assertion of two Aethae without pins has the intersection of their effective fillings as its own", Fab == Fa & Fb)
dom["C"]["C3"] = "every representation of at most three states, not the full set, on frames of 2, 3, 4 values (%d), and pairs of the first 40 on each frame" % nC3
# --- C4. Example 1: two observations independent given the value
prior = (Fr(2, 10), Fr(8, 10)); L1 = (Fr(9, 10), Fr(3, 10)); L2 = (Fr(5, 10), Fr(7, 10))
both = [prior[i]*L1[i]*L2[i] for i in (0, 1)]; t = sum(both)
ok("C4. with the observations independent given the value, the posterior on both is 15/43 and 28/43", [x/t for x in both] == [Fr(15, 43), Fr(28, 43)])
p1 = [prior[i]*L1[i] for i in (0, 1)]; p1 = [x/sum(p1) for x in p1]; c = [p1[i]*L2[i] for i in (0, 1)]
ok("C4. and it is the combination of the first posterior with the second likelihood", [x/sum(c) for x in c] == [Fr(15, 43), Fr(28, 43)])
# ============================== Part D: the checks of R1099
random.seed(109901); dom["D"] = {}
f = lambda s: frozenset(s)
def second_tier_masses(m1, m2, Om):
    P = subsets(Om); r = realize(product(body(m1), body(m2)), Om, set(P)); return {S: v for S, v in moebius(r, P).items() if v}
# --- D1. a rule that reassigns by pairs is a function of the second tier exactly where its destination is constant
nD1 = 0
for n in (2, 3, 4, 5):
    Om = frozenset("abcde"[:n]); P = subsets(Om)
    dis = [(S, T) for S in P for T in P if not (S & T)]
    for S, T in dis:
        ok("D1. every categorical conflicting pair has the class of zero at the second tier", realize(product(body({S: Fr(1)}), body({T: Fr(1)})), Om, set(P)) == {})
    for trial in range(60 if n < 5 else 25):
        m1, m2 = rand_mass(P, random.randint(1, min(4, len(P)))), rand_mass(P, random.randint(1, min(4, len(P)))); nD1 += 1
        st = second_tier_masses(m1, m2, Om); K = 1 - sum(st.values())
        ok("D1. the second tier gives the mass of every nonempty intersection and the conflict", st == {T: v for T, v in conj(m1, m2).items() if T} and K == conj(m1, m2).get(frozenset(), 0))
        for dest in (frozenset(), Om, random.choice(P)):
            read = dict(st)
            if K: read[dest] = read.get(dest, 0) + K
            ok("D1. sufficiency: with one common destination the rule is read from the second tier", read == reassign(m1, m2, lambda a, b, O: dest, Om))
dom["D"]["D1"] = "frames of 2 to 5 values: every categorical conflicting pair, and %d random pairs of mass functions with the destinations the empty set, the frame and a random set" % nD1
# --- D2. the third tier and a neutral vacuous input
nD2 = 0
for n in (2, 3, 4):
    Om = frozenset("abcd"[:n]); P = subsets(Om)
    for trial in range(80):
        m1, m2 = rand_mass(P, random.randint(1, min(4, len(P)))), rand_mass(P, random.randint(1, min(4, len(P)))); dm, K = dempster(m1, m2)
        if dm is None: continue
        nD2 += 1; vac = {Om: Fr(1)}
        ok("D2. Dempster's rule has the vacuous mass function as a neutral input", dempster(dm, vac)[0] == dm)
        ok("D2. the pairs (m1, m2) and (m1 + m2 combined, vacuous) have one class at the third tier",
           proportional(realize(product(body(m1), body(m2)), Om, set(P)), realize(product(body(dm), body(vac)), Om, set(P))))
dom["D"]["D2"] = "%d random pairs with conflict less than one on frames of 2, 3, 4 values" % nD2
# --- D3. a second input with the first tier of Zadeh's example
Om = f("MCT"); z1 = {f("M"): Fr(99, 100), f("T"): Fr(1, 100)}; z2 = {f("C"): Fr(99, 100), f("T"): Fr(1, 100)}
y1 = {f("T"): Fr(1)}; y2 = {f("T"): Fr(1, 10000), f("M"): Fr(9999, 10000)}
ok("D3. the second pair has the first tier of Zadeh's example", tier1(z1, z2, Om) == tier1(y1, y2, Om))
ok("D3. and the rule of Dubois and Prade sends its 0.9999 to {M, T}", dubois_prade(y1, y2) == {f("T"): Fr(1, 10000), f("MT"): Fr(9999, 10000)})
ok("D3. while on Zadeh's pair it sends 0.9801 to {M, C}", dubois_prade(z1, z2).get(f("MC")) == Fr(9801, 10000))
# --- D4. reassignment between products is not associative: Yager's rule on three categorical reports
Om = f("abc"); A, B, C = ({f(x): Fr(1)} for x in "abc")
ok("D4. Yager's rule, the first two reports first, gives c", yager(yager(A, B, Om), C, Om) == C)
ok("D4. and the last two first gives a", yager(A, yager(B, C, Om), Om) == A)
# --- D5. the second tier determines the conflict on all pairs exactly when every nonempty filling is admitted
nD5 = 0
for n in (2, 3, 4):
    Om = frozenset("abcd"[:n]); P = subsets(Om); singles = [S for S in P if len(S) == 1]; others = [S for S in P if len(S) >= 2]
    for r in range(len(others) + 1):
        for extra in itertools.combinations(others, r):
            V = set(singles) | set(extra)
            for Q in others:
                if Q in V: continue
                nD5 += 1; q = len(Q); sub = [S for S in P if S <= Q]; N = len(sub); a = f(sorted(Q)[0]); eps = Fr(1, 2**q)
                m = {S: Fr(1, N) for S in sub}; second = {Q: 1 - eps, a: eps}
                u = {T: v for T, v in conj(m, second).items() if T}; K = conj(m, second).get(frozenset(), 0)
                ok("D5. the first pair has the conflict eps (2^(q-1) - 1)/(2^q - 1), positive", K == eps*(2**(q - 1) - 1)/N and K > 0)
                w = {S: u.get(S, 0) + K*(-1)**(len(S) + 1) for S in sub}
                ok("D5. the second first member is a mass function", all(v >= 0 for v in w.values()) and sum(w.values()) == 1)
                w = {S: v for S, v in w.items() if v}; cat = {Q: Fr(1)}
                ok("D5. the second pair has no conflict", conj(w, cat).get(frozenset(), 0) == 0)
                ok("D5. and the two pairs have one class at the second tier", realize(product(body(m), body(second)), Om, V) == realize(product(body(w), body(cat)), Om, V))
dom["D"]["D5"] = "every family of fillings containing the single values and every set of two or more values missing from it, on frames of 2, 3, 4 values (%d cases)" % nD5
Om = f("ab"); V = {f("a"), f("b")}; vac = {Om: Fr(1)}; uni = {f("a"): Fr(1, 2), f("b"): Fr(1, 2)}
g1 = {f("a"): Fr(1, 2), Om: Fr(1, 2)}; g2 = {f("b"): Fr(1, 2), Om: Fr(1, 2)}
ok("D5. on two values with single fillings only: one class, conflicts 0 and 1/4",
   realize(product(body(vac), body(uni)), Om, V) == realize(product(body(g1), body(g2)), Om, V) and conj(vac, uni).get(frozenset(), 0) == 0 and conj(g1, g2).get(frozenset(), 0) == Fr(1, 4))
# --- D6. on two values the rule of Dubois and Prade is Yager's on all pairs
Om = f("ab"); P = subsets(Om)
for trial in range(200):
    m1, m2 = rand_mass(P, random.randint(1, 3)), rand_mass(P, random.randint(1, 3))
    ok("D6. on two values the rule of Dubois and Prade agrees with Yager's on every pair", {k: v for k, v in dubois_prade(m1, m2).items() if v} == yager(m1, m2, Om))
# --- D7. ignorance and the uniform distribution at the second tier; a broad state and a filling inside it
for n in (2, 3, 4):
    Om = frozenset("abcd"[:n]); P = subsets(Om); V = {S for S in P if len(S) == 1}
    for R in P:
        ig = realize(body({R: Fr(1)}), Om, V); un = realize(body({f(x): Fr(1, len(R)) for x in R}), Om, V)
        ok("D7. on a classical attribute ignorance over R is |R| times the uniform distribution on R at the second tier", ig == {Q: len(R)*c for Q, c in un.items()})
    for S in P:
        if len(S) < 2: continue
        for x in S:
            ok("D7. a broad state jointly asserted with a single value inside it has the class of that value",
               realize(product(body({S: Fr(1)}), body({f(x): Fr(1)})), Om, set(P)) == {f(x): Fr(1)})
out["counts"] = cnt; out["test_domains"] = dom; out["cases"] = ncases
for k in sorted(cnt): print("%-150s %7d" % (k[:150], cnt[k]))
print("test domains:", json.dumps(dom)); print("random two-body cases:", json.dumps(ncases))
print("Zadeh, the four products of the expansion:", sorted(terms)); print("worked example:", out["worked"])
json.dump(out, open("evidence_checks.json", "w"), indent=1); print("all checks passed; checks run:", sum(cnt.values()))
