# R1174, extended in R1175 (Fable 5.2, Dec 4 2026). Numerical checks of the
# Golden master's Proposition "One association suffices", Lemma "The repeated
# promise", Proposition "The unkeepable offer" and Proposition "Blind spots".
# Run: python3 selector_checks.py   (writes selector_checks.json beside itself)
import itertools, json, math, os, random

random.seed(1174)
R = {}

def support(offer, P):
    return sum(1 for Pi in P if Pi & offer) / len(P)

# (a) monotone in the offer, for arbitrary primary sets; greatest at V
ok = True
for _ in range(400):
    nV = random.randint(3, 9)
    V = list(range(nV))
    P = [set(v for v in V if random.random() < random.uniform(0.02, 0.4)) for _ in range(300)]
    O = set()
    last = 0.0
    order = V[:]
    random.shuffle(order)
    gains = []
    for v in order:
        s = support(O | {v}, P)
        ok &= s >= last - 1e-15
        gains.append(s - last)
        O |= {v}
        last = s
    ok &= abs(last - max(support(set(c), P) for r in range(nV + 1) for c in itertools.combinations(V, r) if nV <= 6 or r == nV)) < 1e-15
R["a_monotone_and_greatest_at_V"] = bool(ok)

# (a) submodular: the gain of an entry does not increase as the offer grows
ok = True
for _ in range(300):
    V = list(range(6))
    P = [set(v for v in V if random.random() < 0.25) for _ in range(200)]
    for v in V:
        rest = [u for u in V if u != v]
        A = set(random.sample(rest, random.randint(0, 3)))
        B = A | set(random.sample(rest, random.randint(0, 5)))
        gA = support(A | {v}, P) - support(A, P)
        gB = support(B | {v}, P) - support(B, P)
        ok &= gB <= gA + 1e-15
R["a_gain_does_not_increase"] = bool(ok)

# (a),(c) product formula and its nesting over kinds, against simulation
ok = True
worst = 0.0
for _ in range(40):
    K = random.randint(2, 4)
    kinds = [[random.uniform(0.01, 0.2) for _ in range(random.randint(1, 6))] for _ in range(K)]
    flat = [p for k in kinds for p in k]
    S = 1 - math.prod(1 - p for p in flat)
    Q = [1 - math.prod(1 - p for p in k) for k in kinds]
    ok &= abs(S - (1 - math.prod(1 - q for q in Q))) < 1e-12
    n = 40000
    hit = 0
    first_entry = 0
    first_kind = 0
    for _ in range(n):
        draw = [[random.random() < p for p in k] for k in kinds]
        if any(any(d) for d in draw):
            hit += 1
            first_entry += draw[0][0]
            first_kind += any(draw[0])
    worst = max(worst, abs(hit / n - S), abs(first_entry / hit - kinds[0][0] / S), abs(first_kind / hit - Q[0] / S))
R["ac_product_formula_nested"] = bool(ok)
R["ac_simulation_worst_abs_error"] = round(worst, 4)
R["ac_simulation_within_0.02"] = bool(worst < 0.02)

# (c) two independent supporters: same set of kinds, same set of entries (exact)
def same_set_prob(q):
    m = len(q)
    tot = 0.0
    S = 1 - math.prod(1 - x for x in q)
    for mask in range(1, 2 ** m):
        pr = 1.0
        for k in range(m):
            pr *= q[k] if mask >> k & 1 else 1 - q[k]
        tot += (pr / S) ** 2
    return tot

ok = True
slack = 1.0
for _ in range(3000):
    m = random.randint(1, 8)
    q = [random.uniform(0.001, 0.5) for _ in range(m)]
    o = [x / (1 - x) for x in q]
    bound = max(o) / sum(o)
    val = same_set_prob(q)
    ok &= val <= bound + 1e-12
    slack = min(slack, bound - val)
R["c_same_set_bound_holds"] = bool(ok)
R["c_same_set_least_slack"] = round(slack, 6)

# the worked figures: twenty-three entries at three in a hundred
S23 = 1 - 0.97 ** 23
R["figure_support_23_at_0.03"] = round(S23, 4)
R["figure_share_of_one_entry"] = round(0.03 / S23, 4)
R["figure_same_entries_bound"] = round(1 / 23, 4)

# (b) contradictory entries: no loss among single-association selectors
ok = True
for _ in range(300):
    V = list(range(8))
    P = [set(v for v in V if random.random() < 0.2) for _ in range(200)]
    O = set(random.sample(V, 3))
    pair = set(random.sample(V, 2))
    ok &= support(O | pair, P) >= support(O, P) - 1e-15
R["b_pair_never_loses_support"] = bool(ok)

# Lemma, the repeated promise
def cap(w, a, b, n, k):
    return w * (a + k) / (a + b + n - 1)

ok = True
for _ in range(2000):
    a = random.uniform(0.2, 5)
    b = random.uniform(0.2, 5)
    w = 1.0
    theta = random.uniform(0.02, 0.95)
    caps = [cap(w, a, b, n, 0) for n in range(1, 400)]
    ok &= all(caps[i] > caps[i + 1] for i in range(len(caps) - 1))
    closed = [n for n in range(1, 400) if cap(w, a, b, n, 0) >= theta]
    lim = a * (w / theta) - (a + b)
    pred = [n for n in range(1, 400) if n - 1 <= lim + 1e-12]
    ok &= closed == pred
R["lemma_decreasing_and_closure_count"] = bool(ok)

# posterior mean against simulation of the keeping-rate model
a, b, n, k = 1.5, 2.0, 7, 2
num = den = 0
for _ in range(400000):
    r = random.betavariate(a, b)
    kept = sum(random.random() < r for _ in range(n - 1))
    if kept == k:
        den += 1
        num += random.random() < r
R["lemma_posterior_mean_formula"] = round((a + k) / (a + b + n - 1), 4)
R["lemma_posterior_mean_simulated"] = round(num / den, 4)
R["lemma_posterior_within_0.01"] = bool(abs(num / den - (a + k) / (a + b + n - 1)) < 0.01)

# the worked figure: uniform prior, w / theta = 4.5
closed = [n for n in range(1, 50) if cap(1.0, 1, 1, n, 0) >= 1 / 4.5]
R["figure_uniform_prior_closed_promises"] = closed
tot_bound = sum(cap(1.0, 1, 1, n, 0) for n in range(1, 101))
R["figure_capacity_of_100_unkept_record_responsive"] = round(tot_bound, 3)
R["figure_capacity_of_100_unkept_instance_bound"] = 100.0

# Proposition, the unkeepable offer
ok = True
worst = 0.0
for _ in range(60):
    nF = random.randint(1, 8)
    nW = random.randint(1, 8)
    pF = [random.uniform(0.01, 0.2) for _ in range(nF)]
    pW = [random.uniform(0.01, 0.2) for _ in range(nW)]
    SV = 1 - math.prod(1 - p for p in pF + pW)
    SF = 1 - math.prod(1 - p for p in pF)
    form = math.prod(1 - p for p in pF) * (1 - math.prod(1 - p for p in pW))
    ok &= abs((SV - SF) - form) < 1e-12 and SV >= SF
    n = 30000
    only_w = 0
    for _ in range(n):
        inF = any(random.random() < p for p in pF)
        inW = any(random.random() < p for p in pW)
        only_w += (inW and not inF)
    worst = max(worst, abs(only_w / n - form))
R["unkeepable_gain_formula"] = bool(ok)
R["unkeepable_simulation_worst_abs_error"] = round(worst, 4)
R["unkeepable_simulation_within_0.02"] = bool(worst < 0.02)
R["figure_support_ten_keepable_ten_unkeepable"] = round(1 - 0.97 ** 20, 4)
R["figure_support_ten_keepable_only"] = round(1 - 0.97 ** 10, 4)
# (b): a promise of feasibility below theta / w closes no feasibility-responsive agent
ok = True
for _ in range(2000):
    w = random.uniform(0.5, 2)
    theta = random.uniform(0.05, w)
    phi = random.uniform(0, 1)
    ok &= ((w * phi >= theta) == (phi >= theta / w))
    ok &= not (w * 0.0 >= theta)
R["unkeepable_b_threshold"] = bool(ok)

# Proposition, blind spots
ok = True
worst = 0.0
for _ in range(30):
    T = random.randint(2, 12)
    r = [random.uniform(0.02, 0.3) for _ in range(T)]
    D = set(random.sample(range(T), random.randint(1, T - 1)))
    some = 1 - math.prod(1 - x for x in r)
    seen = 1 - math.prod(1 - r[t] for t in D)
    elsewhere = 1 - math.prod(1 - r[t] for t in range(T) if t not in D)
    ok &= some >= max(r) - 1e-12
    n = 30000
    c_some = c_seen = c_unseen = c_unseen_else = 0
    c_t_given = c_given = 0
    for _ in range(n):
        d = [random.random() < x for x in r]
        c_some += any(d)
        s = any(d[t] for t in D)
        c_seen += s
        if not s:
            c_unseen += 1
            c_unseen_else += any(d[t] for t in range(T) if t not in D)
        if not any(d[1:]):
            c_given += 1
            c_t_given += d[0]
    worst = max(worst, abs(c_some / n - some), abs(c_seen / n - seen), abs(c_unseen_else / max(c_unseen, 1) - elsewhere))
    if c_given > 2000:
        worst = max(worst, abs(c_t_given / c_given - r[0]))
R["blindspots_bounds"] = bool(ok)
R["blindspots_simulation_worst_abs_error"] = round(worst, 4)
R["blindspots_simulation_within_0.03"] = bool(worst < 0.03)
R["figure_thirty_topics_some"] = round(1 - 0.9 ** 30, 4)
R["figure_thirty_topics_unseen_but_elsewhere"] = round(1 - 0.9 ** 29, 4)
# the tracker's counts in the lemma's posterior mean, uniform prior
R["figure_rate_settled_only_16_of_27"] = round(16 / 27, 4)
R["figure_rate_all_tracked_16_of_77"] = round(16 / 77, 4)

R["all_pass"] = all(v for k, v in R.items() if isinstance(v, bool))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "selector_checks.json")
json.dump(R, open(out, "w"), indent=1)
for k, v in R.items():
    print(k, v)
