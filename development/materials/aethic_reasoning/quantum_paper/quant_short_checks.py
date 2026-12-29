# Checks for "What Record Projectors Preserve on Finite Path Spaces": the separation theorem, the ray criterion, the criterion
# for labelled probabilities, and the numbers of the interferometer and of the four-slit example.
# Exact arithmetic on Gaussian integers; random models with sectors of dimension one to three; all subsets enumerated.
# Standard library only.
# Run: python3 quant_short_checks.py
import itertools, random, math, cmath
random.seed(1350)

def rand_partition(n):
    labels = [0]
    for _ in range(n - 1):
        labels.append(random.randint(0, max(labels) + 1))
    return labels

def gi():   # a small Gaussian integer, zero fairly often
    return random.choice([0, 0, 1, -1, 1j, -1j, 1 + 1j, 2, -2, 1 - 1j])

def model(n):
    labels = rand_partition(n)
    k = max(labels) + 1
    dims = [random.randint(1, 3) for _ in range(k)]
    offs = [sum(dims[:j]) for j in range(k)]
    D = sum(dims)
    vecs = []
    for p in range(n):
        v = [0] * D
        j = labels[p]
        if random.random() < 0.25 and p > 0 and labels[p - 1] == j:      # a multiple of the previous route in the same cell
            c = random.choice([1, -1, 2, 1j])
            v = [c * z for z in vecs[p - 1]]
        else:
            for t in range(dims[j]):
                v[offs[j] + t] = gi()
        vecs.append(v)
    return labels, k, offs, dims, vecs

def n2(v):
    return sum(int(z.real) ** 2 + int(z.imag) ** 2 for z in v)

def parallel(v, w):      # both nonzero
    i = next(i for i, a in enumerate(v) if a)
    return w[i] != 0 and all(a * w[i] == b * v[i] for a, b in zip(v, w))

stats = {'models': 0, 'raw_yes': 0, 'ray_yes': 0, 'prob_yes': 0}
for trial in range(6000):
    n = random.randint(2, 6)
    labels, k, offs, dims, vecs = model(n)
    full = (1 << n) - 1
    cells = [sum(1 << p for p in range(n) if labels[p] == j) for j in range(k)]
    D = len(vecs[0])
    def phi(mask):
        v = [0] * D
        for p in range(n):
            if mask >> p & 1:
                v = [a + b for a, b in zip(v, vecs[p])]
        return tuple(v)
    V = {s: phi(s) for s in range(1, full + 1)}
    def verdict(s):
        if s in cells: return 'whole'
        return 'part' if any(s & c == s for c in cells) else 'spanning'
    # the projector identity on all subsets (sectors of different cells are orthogonal by construction)
    for s in V:
        for j in range(k):
            proj = tuple(z if offs[j] <= i < offs[j] + dims[j] else 0 for i, z in enumerate(V[s]))
            assert proj == phi(s & cells[j])
    # the separation theorem, squared and exact
    pairs = [(s, t) for s, t in itertools.combinations(V, 2) if verdict(s) != verdict(t)]
    gap2 = min(n2(tuple(a - b for a, b in zip(V[s], V[t]))) for s, t in pairs)
    m_all = min(n2(V[s]) for s in V if s != full)
    m_cell = min(n2(V[s]) for s in V if s != full and any(s & c == s for c in cells))
    assert gap2 == m_all == m_cell, (labels, vecs)
    # the same minimum for the two-valued question, whole cell or not
    gap2b = min(n2(tuple(a - b for a, b in zip(V[s], V[t]))) for s, t in itertools.combinations(V, 2) if (verdict(s) == 'whole') != (verdict(t) == 'whole'))
    assert gap2b == gap2
    raw_ok = all(V[s] != V[t] for s, t in pairs)
    assert raw_ok == (m_all > 0)
    stats['models'] += 1; stats['raw_yes'] += raw_ok
    if not any(V[full]):
        continue
    pos = [s for s in V if any(V[s])]
    ray_ok = all(not parallel(V[s], V[t]) for s, t in itertools.combinations(pos, 2) if verdict(s) != verdict(t))
    cond1 = len(pos) == len(V)
    cond2 = all(not (any(V[s]) and any(V[c]) and parallel(V[s], V[c])) for c in cells for s in V if s != c and s & c == s)
    assert ray_ok == (cond1 and cond2), (labels, vecs, ray_ok, cond1, cond2)
    def probs(s):
        return tuple(sum(int(z.real) ** 2 + int(z.imag) ** 2 for z in V[s][offs[j]:offs[j] + dims[j]]) for j in range(k))
    P = {s: probs(s) for s in pos}
    def prop(a, b):
        i = next(i for i, x in enumerate(a) if x)
        return b[i] != 0 and all(x * b[i] == y * a[i] for x, y in zip(a, b))
    prob_ok = all(not prop(P[s], P[t]) for s, t in itertools.combinations(pos, 2) if verdict(s) != verdict(t))
    assert prob_ok == (k == n and all(any(v) for v in vecs)), (labels, vecs)
    stats['ray_yes'] += ray_ok; stats['prob_yes'] += prob_ok
print('separation theorem, ray criterion and probability criterion hold on %(models)d random models '
      '(verdict recoverable from the vector in %(raw_yes)d, from the ray in %(ray_yes)d, from labelled probabilities in %(prob_yes)d)' % stats)

# the interferometer: routes u_b, d_b to the bright port b and u_k, d_k to the port k
def interferometer(delta):
    e = cmath.exp(1j * delta)
    routes = {'ub': (0.5, 0), 'db': (e / 2, 0), 'uk': (0, 0.5), 'dk': (0, -e / 2)}
    names = list(routes)
    cellsI = [{'ub', 'db'}, {'uk', 'dk'}]
    def phi(S): return tuple(sum(routes[p][i] for p in S) for i in range(2))
    def verdict(S):
        if S in cellsI: return 'whole'
        return 'part' if any(S <= c for c in cellsI) else 'spanning'
    subs = [set(c) for r in range(1, 5) for c in itertools.combinations(names, r)]
    gap = min(math.sqrt(sum(abs(a - b) ** 2 for a, b in zip(phi(S), phi(T)))) for S, T in itertools.combinations(subs, 2) if verdict(S) != verdict(T))
    Wb = sum(abs(z) ** 2 for z in phi(cellsI[0])); Wk = sum(abs(z) ** 2 for z in phi(cellsI[1]))
    return gap, Wb, Wk, phi(set(names)), phi(cellsI[0])
for delta in [0.0, 1e-3, 0.3, math.pi / 2, 2.0, math.pi]:
    gap, Wb, Wk, fX, fB = interferometer(delta)
    assert abs(gap - min(0.5, abs(math.cos(delta / 2)), abs(math.sin(delta / 2)))) < 1e-12
    assert abs(Wb - math.cos(delta / 2) ** 2) < 1e-12 and abs(Wk - math.sin(delta / 2) ** 2) < 1e-12
gap, Wb, Wk, fX, fB = interferometer(0.0)
assert gap == 0 and all(abs(a - b) < 1e-15 for a, b in zip(fX, fB)) and abs(fX[0] - 1) < 1e-15
gap, Wb, Wk, _, _ = interferometer(1e-3)
assert abs(gap - 1e-3 / 2) < 1e-9 and abs(Wk - 1e-6 / 4) < 1e-12
assert abs(interferometer(math.pi / 2)[0] - 0.5) < 1e-12
print('interferometer: separation min(1/2, |cos(d/2)|, |sin(d/2)|) at six phases; at d = 0 the full route set and the bright cell '
      'have one vector; near 0 the separation is |d|/2 and the dark weight d^2/4; at pi/2 it is 1/2')
# hidden cancellation inside a bright cell: contributions 1, -1, 1 at one endpoint
assert 1 - 1 + 1 == 1 and (-1) + 1 == 0
# four slits in two cells: 2 whole, 4 proper parts, 9 spanning
cells4 = [{0, 1}, {2, 3}]
cnt = {'whole': 0, 'part': 0, 'spanning': 0}
for r in range(1, 5):
    for c in itertools.combinations(range(4), r):
        S = set(c)
        cnt['whole' if S in cells4 else ('part' if any(S <= x for x in cells4) else 'spanning')] += 1
assert cnt == {'whole': 2, 'part': 4, 'spanning': 9}
print('four slits in two cells: 2 whole cells, 4 proper parts, 9 spanning sets')

# ---- added after the second review (December 14, 2026) -------------------------------------------------------------
# (a) Without the projector hypothesis the search for dark subsets decides nothing: three single-route cells with the
#     contributions 1, 2, 3 at one endpoint. Every nonempty subset is bright, yet two candidates with different verdicts
#     have one vector.
vals = [1, 2, 3]
subs3 = [m for m in range(1, 8)]
def v3(m): return sum(vals[i] for i in range(3) if m >> i & 1)
def c3(m): return 'whole' if bin(m).count('1') == 1 else 'spanning'
assert min(abs(v3(m)) for m in subs3 if m != 7) == 1
assert v3(0b011) == v3(0b100) and c3(0b011) != c3(0b100)
print('control: contributions 1, 2, 3 in three cells at one endpoint: least norm 1, separation 0')

# (b) Under the endpoint model the minimum of the separation theorem is attained inside one endpoint; and
# (c) Corollary cor:readable: where the signature determines the endpoint (each cell on one endpoint), recovery from
#     the ray, recovery from the labelled probabilities, and "every cell a single bright route" are equivalent.
random.seed(1354)
nb = nc = 0
for trial in range(4000):
    n = random.randint(2, 6)
    labels = rand_partition(n)
    k = max(labels) + 1
    full = (1 << n) - 1
    cells = [sum(1 << p for p in range(n) if labels[p] == j) for j in range(k)]
    # (b): endpoints refine the cells (r factors through x), several routes per endpoint allowed
    ends = [(labels[p], random.randint(0, 1)) for p in range(n)]
    amps = [gi() for _ in range(n)]
    keys = sorted(set(ends))
    def phi_b(mask):
        return tuple(sum(amps[p] for p in range(n) if mask >> p & 1 and ends[p] == z) for z in keys)
    m_all = min(n2(phi_b(s)) for s in range(1, full))
    m_end = min(int(abs(sum(amps[p] for p in range(n) if s >> p & 1)) ** 2 + 0.5)
                for z in keys for s in range(1, full) if all(ends[p] == z for p in range(n) if s >> p & 1))
    assert m_all == m_end, (labels, ends, amps)
    nb += 1
    # (c): one endpoint per cell, so x = f o r
    amps = [gi() for _ in range(n)]
    def phi_c(mask):
        return tuple(sum(amps[p] for p in range(n) if mask >> p & 1 and labels[p] == j) for j in range(k))
    V = {s: phi_c(s) for s in range(1, full + 1)}
    if not any(V[full]):
        continue
    def verdict(s):
        if s in cells: return 'whole'
        return 'part' if any(s & c == s for c in cells) else 'spanning'
    pos = [s for s in V if any(V[s])]
    ray_ok = all(not parallel(V[s], V[t]) for s, t in itertools.combinations(pos, 2) if verdict(s) != verdict(t))
    P = {s: tuple(int(z.real) ** 2 + int(z.imag) ** 2 for z in V[s]) for s in pos}
    def prop(a, b):
        i = next(i for i, x in enumerate(a) if x)
        return b[i] != 0 and all(x * b[i] == y * a[i] for x, y in zip(a, b))
    prob_ok = all(not prop(P[s], P[t]) for s, t in itertools.combinations(pos, 2) if verdict(s) != verdict(t))
    single = (k == n and all(a != 0 for a in amps))
    assert ray_ok == prob_ok == single, (labels, amps, ray_ok, prob_ok, single)
    nc += 1
print('reduction of the minimum to single endpoints on %d random models; Corollary cor:readable on %d random models' % (nb, nc))
# (d) the contrasting example: two routes of one cell with orthogonal contributions e0, e1 and the identity as projection
a, b, w = (1, 0), (0, 1), (1, 1)
assert not parallel(a, b) and not parallel(a, w) and not parallel(b, w)      # three rays; the one label is certain for all
print('contrast: orthogonal contributions in one cell give three rays and one certain label')
print('all checks passed')
