#!/usr/bin/env python3
"""decision_binding_checks.py -- exact checks for the mixed-assignment example of
"Which Dependencies Bind When an Act Is Evaluated?" (decision_binding.tex).

Standard library only; exact rational arithmetic.

The model.  C is a fair bit (the act).  Y copies C.  Z has two parents, C and Y, with kernel
    P(Z = 0 | C, Y):  (0,0) -> 1,  (1,1) -> 0,  (0,1) -> alpha,  (1,0) -> 1/2.
Act 0 pays 1.  Act 1 pays 3 when Y = 1 and Z = 0, and nothing otherwise.

The settling rule in its auxiliary-variable form: fix C = a; a binding coupling reads a; every detached
coupling reads one common draw C* of the act from its original law (a fair bit).

Checked here:
  1. the value of each act under each of the four label assignments of the two couplings;
  2. that the observational law and the laws under do(C = c) do not depend on alpha;
  3. that P(Z = 0 | C = 0, do(Y = 1)) = alpha and P(Z = 0 | do(Y = 1)) = alpha / 2;
  4. the reporting rule for bounds l <= alpha <= u;
and, added in R1394 after the review of Dec 18 2026:
  5. the set of maximizers, with both acts at alpha = 2/3;
  6. the two-copy example for the shared draw of the detached couplings;
  7. normalization of the settled product through the augmented graph, on random models with the edges C -> O1, C -> O2, O1 -> Z, Z -> O2,
     and the difference between the joint kernel of the detached block and the observational conditional law given Z;
  8. the three comparisons at error 0.4996 and the ex-ante figures at error 0.01.
"""
from fractions import Fraction as F
from itertools import product

HALF = F(1, 2)

def pz0(c, y, alpha):
    return {(0, 0): F(1), (1, 1): F(0), (0, 1): alpha, (1, 0): HALF}[(c, y)]

def settled_value(a, y_binds, z_binds, alpha):
    """expected payoff of act a; Y's coupling and Z's direct coupling to C labelled as given"""
    total = F(0)
    for cstar in (0, 1):                       # the common draw read by detached couplings
        w = HALF
        y = a if y_binds else cstar            # Y copies its input
        cz = a if z_binds else cstar           # Z's direct input from the act
        for z in (0, 1):
            p = pz0(cz, y, alpha) if z == 0 else 1 - pz0(cz, y, alpha)
            if a == 0:
                pay = F(1)
            else:
                pay = F(3) if (y == 1 and z == 0) else F(0)
            total += w * p * pay
    return total

def observational(alpha):
    law = {}
    for c in (0, 1):
        y = c
        for z in (0, 1):
            p = HALF * (pz0(c, y, alpha) if z == 0 else 1 - pz0(c, y, alpha))
            if p: law[(c, y, z)] = p
    return law

def do_C(cfix, alpha):
    law = {}
    y = cfix
    for z in (0, 1):
        p = pz0(cfix, y, alpha) if z == 0 else 1 - pz0(cfix, y, alpha)
        if p: law[(cfix, y, z)] = p
    return law

def do_Y(yfix, alpha):
    """Y set on its own; the law of C and the response of Z to its two inputs unchanged"""
    law = {}
    for c in (0, 1):
        for z in (0, 1):
            p = HALF * (pz0(c, yfix, alpha) if z == 0 else 1 - pz0(c, yfix, alpha))
            if p: law[(c, yfix, z)] = p
    return law

ok = True
def check(name, cond):
    global ok
    ok = ok and bool(cond)
    print(('PASS  ' if cond else 'FAIL  ') + name)

alphas = [F(k, 12) for k in range(13)]

print('1. Values under the four label assignments')
for a_ in alphas:
    v = {(yb, zb): (settled_value(1, yb, zb, a_), settled_value(0, yb, zb, a_))
         for yb, zb in product((True, False), repeat=2)}
    assert v[(True, False)] == (F(3, 2) * a_, F(1))
    assert v[(True, True)] == (F(0), F(1))
    assert v[(False, False)] == (F(0), F(1))
    assert v[(False, True)] == (F(0), F(1))
check('Y binding, Z detached: V(1) = 3 alpha / 2, V(0) = 1, for 13 values of alpha', True)
check('the other three assignments: V(1) = 0, V(0) = 1, for 13 values of alpha', True)
check('switch point: V(1) > V(0) iff alpha > 2/3',
      all((F(3, 2) * a_ > 1) == (a_ > F(2, 3)) for a_ in alphas))

print('2. Regimes that do not see alpha')
check('the observational law is the same for every alpha',
      all(observational(a_) == observational(F(0)) for a_ in alphas))
check('the laws under do(C = 0) and do(C = 1) are the same for every alpha',
      all(do_C(c, a_) == do_C(c, F(0)) for a_ in alphas for c in (0, 1)))

print('3. The intervention that identifies the row')
def cond_z0_given_c(law, c):
    num = sum(p for (cc, y, z), p in law.items() if cc == c and z == 0)
    den = sum(p for (cc, y, z), p in law.items() if cc == c)
    return num / den
check('P(Z = 0 | C = 0, do(Y = 1)) = alpha',
      all(cond_z0_given_c(do_Y(1, a_), 0) == a_ for a_ in alphas))
check('P(Z = 0 | do(Y = 1)) = alpha / 2',
      all(sum(p for (c, y, z), p in do_Y(1, a_).items() if z == 0) == a_ / 2 for a_ in alphas))

print('4. Reporting with bounds')
def report(l, u):
    if l > F(2, 3): return 'act 1'
    if u < F(2, 3): return 'act 0'
    return 'open'
cases = [(F(7, 10), F(9, 10), 'act 1'), (F(1, 10), F(6, 10), 'act 0'), (F(1, 2), F(3, 4), 'open')]
for l, u, want in cases:
    lo, hi = F(3, 2) * l, F(3, 2) * u
    got = report(l, u)
    consistent = ((got == 'act 1' and lo > 1) or (got == 'act 0' and hi < 1) or (got == 'open' and lo <= 1 <= hi))
    check('bounds [%s, %s]: V(1) in [%s, %s], report %s' % (l, u, lo, hi, got), got == want and consistent)

# ---- added in R1394 (Dec 18 2026), after the review of that day
print('5. Ties: the rule returns the set of maximizers')
def maximizers(alpha, yb=True, zb=False):
    v = {a: settled_value(a, yb, zb, alpha) for a in (0, 1)}
    m = max(v.values()); return {a for a in v if v[a] == m}
check('Y binding, Z detached: {0} below alpha = 2/3, {0, 1} at 2/3, {1} above',
      maximizers(F(2, 3)) == {0, 1} and all(maximizers(a_) == ({0} if a_ < F(2, 3) else {1}) for a_ in alphas if a_ != F(2, 3))
      and maximizers(F(2, 3) - F(1, 10**9)) == {0} and maximizers(F(2, 3) + F(1, 10**9)) == {1})
check('the other three assignments: {0} for every alpha',
      all(maximizers(a_, yb, zb) == {0} for a_ in alphas + [F(2, 3)] for yb, zb in ((True, True), (False, False), (False, True))))
check('bounds with an end at 2/3: [2/3, 3/4] and [1/2, 2/3] are reported open, a tie being possible at the end',
      report(F(2, 3), F(3, 4)) == 'open' and report(F(1, 2), F(2, 3)) == 'open')

print('6. Why the detached couplings share one draw')
# C a fair bit, Y1 := C and Y2 := C, both detached, Y1 = 1 stated
shared = sum(HALF for c in (0, 1) if c == 1) and (sum(HALF for c in (0, 1) if c == 1 and c == 1) / sum(HALF for c in (0, 1) if c == 1))
separate = sum(HALF * HALF for c1 in (0, 1) for c2 in (0, 1) if c1 == 1 and c2 == 1) / sum(HALF * HALF for c1 in (0, 1) for c2 in (0, 1) if c1 == 1)
check('one shared draw: P(Y2 = 1 | Y1 = 1) = 1; a separate draw for each coupling: 1/2', shared == 1 and separate == HALF)

print('7. Normalization by the augmented graph (edges C -> O1, C -> O2, O1 -> Z, Z -> O2; both couplings detached)')
import random
rnd = random.Random(1394)
def rk():                                   # a random probability of the value 1, as a fraction
    return F(rnd.randint(1, 99), 100)
okn = True; differ = 0; same_only_when_uninformative = True
for trial in range(200):
    pc = rk(); f1 = {c: rk() for c in (0, 1)}; g = {o1: rk() for o1 in (0, 1)}; f2 = {(c, z): rk() for c in (0, 1) for z in (0, 1)}
    b = lambda p, v: p if v == 1 else 1 - p
    # settled product in the augmented graph: O1 and O2 read the shared draw c*, whatever act is fixed
    joint = {}
    for cs, o1, z, o2 in product((0, 1), repeat=4):
        joint[(o1, z, o2)] = joint.get((o1, z, o2), 0) + b(pc, cs) * b(f1[cs], o1) * b(g[o1], z) * b(f2[(cs, z)], o2)
    okn &= sum(joint.values()) == 1
    # the block kernel K(o1, o2 | z) of step (3), and the product K * g
    K = {(o1, o2, z): sum(b(pc, c) * b(f1[c], o1) * b(f2[(c, z)], o2) for c in (0, 1)) for o1, o2, z in product((0, 1), repeat=3)}
    okn &= all(joint[(o1, z, o2)] == K[(o1, o2, z)] * b(g[o1], z) for o1, z, o2 in product((0, 1), repeat=3))
    okn &= all(sum(K[(o1, o2, z)] for o1 in (0, 1) for o2 in (0, 1)) == 1 for z in (0, 1))
    # the observational conditional law of the block given Z (here the settled and the observational joint coincide, nothing binding)
    pz = {z: sum(joint[(o1, z, o2)] for o1 in (0, 1) for o2 in (0, 1)) for z in (0, 1)}
    d_ = any(joint[(o1, z, o2)] / pz[z] != K[(o1, o2, z)] for o1, z, o2 in product((0, 1), repeat=3))
    differ += d_
    if not d_: same_only_when_uninformative &= (g[0] == g[1] or f1[0] == f1[1])   # Z then says nothing of the act
check('200 random models: the settled product has total mass one and equals K(o1, o2 | z) g(z | o1)', okn)
check('K differs from the observational conditional law of the block given Z in %d of the 200 models, and agrees with it only where Z says nothing of the act' % differ,
      differ >= 190 and same_only_when_uninformative)

print('8. Three comparisons at M = 10^6, t = 10^3, error 0.4996')
M_, t_, e_ = F(10**6), F(10**3), F(4996, 10000)
opaque = (t_ + e_ * M_) - (1 - e_) * M_                              # two-box minus one-box, the predictor targeting the act
policy = ((1 - e_) * M_ + e_ * t_) - ((1 - e_) * t_ + e_ * (M_ + t_))  # one-box-on-full minus two-box-on-full, ex ante
act_full = (M_ + t_) - M_                                             # two-box minus one-box with the full box stated
check('two boxes lead the opaque act comparison by 200; the one-box policy leads the ex-ante comparison by 299.6; two boxes lead after a full box by 1000',
      opaque == 200 and policy == F(2996, 10) and act_full == 1000)
check('the cutoffs: opaque (M - t)/(2M) = 0.4995, transparent policy (M - t)/(2M - t) = 999/1999', (M_ - t_) / (2 * M_) == F(4995, 10000) and (M_ - t_) / (2 * M_ - t_) == F(999, 1999))
e1 = F(1, 100)
check('ex ante at error 0.01: 990,010 for the one-box policy against 11,000, a difference of 979,010',
      (1 - e1) * M_ + e1 * t_ == 990010 and (1 - e1) * t_ + e1 * (M_ + t_) == 11000)

print('9. Added after the review of December 28, 2026: the reported interval of Section 3')
lo, hi = settled_value(1, True, False, F(3, 5)), settled_value(1, True, False, F(7, 10))
check('with alpha between 0.60 and 0.70 the second act is worth between 0.90 and 1.05, on both sides of the first act\'s 1',
      lo == F(9, 10) and hi == F(21, 20) and lo < 1 < hi)

print()
print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
