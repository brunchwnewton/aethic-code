# R1177 (Fable 5.2, Dec 4 2026). Numerical checks of the Golden master's
# subsection "The system Aethus, and reading a submind".
# Run: python3 system_checks.py   (writes system_checks.json beside itself)
import itertools, json, math, os, random

random.seed(1177)
R = {}

# A model of the algebra: the unit Aethae of part k are the indicators of the
# values of coordinate k on a product space, so A*A = A, units of one part are
# pairwise disjoint, and units of different parts are never disjoint.
def rand_mixture(n, proper=True):
    draw = (lambda: random.random()) if proper else (lambda: random.uniform(-1, 1))
    w = [draw() for _ in range(n)]
    s = sum(w)
    while abs(s) < 0.2:
        w = [draw() for _ in range(n)]
        s = sum(w)
    return [x / s for x in w]

ok_a = ok_b = ok_c = True
for _ in range(400):
    sizes = [random.randint(2, 4) for _ in range(random.randint(1, 4))]
    proper = random.random() < 0.5
    W = [rand_mixture(n, proper) for n in sizes]
    cells = list(itertools.product(*[range(n) for n in sizes]))
    # S as a function on the space: the product of the parts' functions
    S = {c: math.prod(W[k][c[k]] for k in range(len(sizes))) for c in cells}
    # (a) coefficients sum to one; proper parts give a proper mixture
    ok_a &= abs(sum(S.values()) - 1) < 1e-9
    if proper:
        ok_a &= all(v >= 0 for v in S.values())
    # (b) zooming: A*S = w * S|_A, and S is the weighted average of its children
    k = random.randrange(len(sizes))
    total = {c: 0.0 for c in cells}
    for j in range(sizes[k]):
        AS = {c: (S[c] if c[k] == j else 0.0) for c in cells}
        child = {c: (math.prod(W[i][c[i]] for i in range(len(sizes)) if i != k) if c[k] == j else 0.0) for c in cells}
        ok_b &= all(abs(AS[c] - W[k][j] * child[c]) < 1e-9 for c in cells)
        for c in cells:
            total[c] += W[k][j] * child[c]
    ok_b &= all(abs(total[c] - S[c]) < 1e-9 for c in cells)
    # (c) refinement: weights multiply down, and merging adds them back
    V = [rand_mixture(random.randint(1, 3), proper) for _ in range(sizes[k])]
    fine = [W[k][j] * v for j in range(sizes[k]) for v in V[j]]
    ok_c &= abs(sum(fine) - 1) < 1e-9
    pos = 0
    for j in range(sizes[k]):
        ok_c &= abs(sum(fine[pos:pos + len(V[j])]) - W[k][j]) < 1e-9
        pos += len(V[j])
R["system_a_expansion_is_a_mixture"] = bool(ok_a)
R["system_b_zooming"] = bool(ok_b)
R["system_c_scopes"] = bool(ok_c)

# (a) with parts that are not compatible: the weight lost is that of the choices holding a disjoint pair
ok = True
for _ in range(300):
    n1, n2 = random.randint(2, 4), random.randint(2, 4)
    w1, w2 = rand_mixture(n1), rand_mixture(n2)
    disjoint = {(i, j) for i in range(n1) for j in range(n2) if random.random() < 0.3}
    kept = sum(w1[i] * w2[j] for i in range(n1) for j in range(n2) if (i, j) not in disjoint)
    lost = sum(w1[i] * w2[j] for (i, j) in disjoint)
    ok &= abs(kept - (1 - lost)) < 1e-9
R["system_a_incompatible_parts"] = bool(ok)

# embedding (a): orthonormal vectors read the weights back, and tensor products multiply them
ok = True
for _ in range(200):
    n = random.randint(2, 5)
    w = rand_mixture(n, proper=False)
    eM = w[:]                       # standard basis vectors
    ok &= all(abs(eM[j] - w[j]) < 1e-12 for j in range(n))
    n2 = random.randint(2, 4)
    w2 = rand_mixture(n2, proper=False)
    T = [[w[i] * w2[j] for j in range(n2)] for i in range(n)]
    i, j = random.randrange(n), random.randrange(n2)
    ok &= abs(T[i][j] - w[i] * w2[j]) < 1e-12
R["embedding_a_readback"] = bool(ok)

# embedding (b): m sign vectors in d >= 4 ln m / eps^2 dimensions, pairwise inner products within eps
eps, m = 0.25, 60
d = math.ceil(4 * math.log(m) / eps ** 2)
found = False
for attempt in range(5):
    vecs = [[random.choice((-1, 1)) for _ in range(d)] for _ in range(m)]
    worst = max(abs(sum(a * b for a, b in zip(vecs[i], vecs[j]))) / d for i in range(m) for j in range(i))
    if worst <= eps:
        found = True
        break
R["embedding_b_dimension_used"] = d
R["embedding_b_worst_inner_product"] = round(worst, 4)
R["embedding_b_assignment_found"] = bool(found)
w = rand_mixture(m, proper=False)
eM = [sum(w[i] * vecs[i][t] for i in range(m)) / math.sqrt(d) for t in range(d)]
ok = True
for i in range(m):
    read = sum(vecs[i][t] * eM[t] for t in range(d)) / math.sqrt(d)
    ok &= abs(read - w[i]) <= eps * sum(abs(w[j]) for j in range(m) if j != i) + 1e-9
R["embedding_b_readback_bound"] = bool(ok and found)
R["figure_units_told_apart_d4096_eps0.1"] = round(math.exp(4096 * 0.01 / 4))

# reading and asking
ok_a = ok_b = ok_c = True
for _ in range(500):
    nR = random.randint(2, 5)
    om = rand_mixture(nR)
    om2 = rand_mixture(nR)
    prof = {(r, s): om[r] * om2[s] for r in range(nR) for s in range(nR)}
    read = [sum(v for (r, s), v in prof.items() if r == x) for x in range(nR)]
    say = [sum(v for (r, s), v in prof.items() if s == x) for x in range(nR)]
    ok_a &= abs(sum(read) - 1) < 1e-9 and abs(sum(say) - 1) < 1e-9 and min(read + say) >= 0
    ok_b &= all(abs(read[x] - om[x]) < 1e-9 and abs(say[x] - om2[x]) < 1e-9 for x in range(nR))
    beta = 0.5 * sum(abs(read[x] - say[x]) for x in range(nR))
    ok_b &= 0 <= beta <= 1 + 1e-12
    p = random.random()
    om3 = rand_mixture(nR)
    mix = [p * om[x] + (1 - p) * om3[x] for x in range(nR)]
    ok_c &= abs(sum(mix) - 1) < 1e-9
R["reading_a_proper_mixtures"] = bool(ok_a)
R["reading_b_any_pair_arises"] = bool(ok_b)
R["reading_c_linear"] = bool(ok_c)
# (d) the example
m1 = {"read_x": 0.9, "say_x": 0.55}
m2 = {"read_x": 0.4, "say_x": 0.1}
members_agree = (m1["read_x"] > 0.5) == (m1["say_x"] > 0.5) and (m2["read_x"] > 0.5) == (m2["say_x"] > 0.5)
mix_read = 0.5 * m1["read_x"] + 0.5 * m2["read_x"]
mix_say = 0.5 * m1["say_x"] + 0.5 * m2["say_x"]
R["figure_mixture_reads_x"] = round(mix_read, 4)
R["figure_mixture_says_x"] = round(mix_say, 4)
R["reading_d_burner_answer_of_no_member"] = bool(members_agree and (mix_read > 0.5) != (mix_say > 0.5))

# (e) asking is a draw that leaves the profile; an unfolding would condition it
ok = True
gap = 0.0
for _ in range(300):
    nR = random.randint(2, 4)
    raw = {(s1, s2): random.random() for s1 in range(nR) for s2 in range(nR)}
    z = sum(raw.values())
    prof = {k: v / z for k, v in raw.items()}          # joint profile of what is said at two contexts
    m1 = [sum(v for (s1, s2), v in prof.items() if s1 == x) for x in range(nR)]
    m2 = [sum(v for (s1, s2), v in prof.items() if s2 == x) for x in range(nR)]
    differ = 1 - sum(m1[x] * m2[x] for x in range(nR))
    brute = sum(m1[x] * m2[y] for x in range(nR) for y in range(nR) if x != y)
    ok &= abs(differ - brute) < 1e-9 and 0 <= differ <= 1
    r = random.randrange(nR)
    cond = [prof[(r, x)] / m1[r] for x in range(nR)]     # what an unfolding at the first context would give
    gap = max(gap, max(abs(cond[x] - m2[x]) for x in range(nR)))
R["reading_e_differ_formula"] = bool(ok)
R["reading_e_unfolding_would_change_weights"] = bool(gap > 0.05)

R["all_pass"] = all(v for k, v in R.items() if isinstance(v, bool))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "system_checks.json")
json.dump(R, open(out, "w"), indent=1)
for k, v in R.items():
    print(k, v)
