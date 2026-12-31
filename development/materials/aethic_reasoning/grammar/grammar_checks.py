"""Checks for the statuses of a pin: actual, true, classically true and false.

They cover Propositions "Where the statuses of a pin agree", "What passes to a child" and "What later requirements show" and
the table of "The Grammar of Actuality, in One Place" in the long Aethic paper (1_Aethic_Reasoning.tex), and Theorems 1 to 3
of the short paper "The Grammar of Actuality" (grammar_actuality.tex), whose numbering is used below. Standard library only,
a few seconds.

A term is a nonempty set of alternatives, coded as the bits of an integer. A state is a nonempty set of terms.
Every statement below is tested on every state over two, three and four alternatives (3, 7 and 15 possible terms, so
7, 127 and 32,767 states), the statements about refinement on every pair of a state and a refinement of it, and part (iii)
of the third theorem on its two families for k from 2 to 8.
"""
from collections import Counter
from fractions import Fraction


def states(n):
    """Every state on n alternatives, as a tuple of terms."""
    terms = range(1, 1 << n)
    for code in range(1, 1 << len(terms)):
        yield tuple(t for i, t in enumerate(terms) if code >> i & 1)


def union(s):
    u = 0
    for t in s:
        u |= t
    return u


def common(s):
    c = -1
    for t in s:
        c &= t
    return c


def bits(x):
    return [1 << i for i in range(x.bit_length()) if x >> i & 1]


def single(t):
    return t & (t - 1) == 0


def actual(s, a):
    return any(t & a for t in s)


def true(s, a):
    return all(t & a for t in s)


def classically_true(s, a):
    return all(t == a for t in s)


def false(s, a):
    return not any(t & a for t in s)


def excludes(s, a, b):
    """Some term has a, some term has b, and no term has both."""
    return actual(s, a) and actual(s, b) and not any(t & a and t & b for t in s)


def determinate(s):
    return len(s) == 1 and single(s[0])


def family(s):
    """The narrowest name for the way the terms group the alternatives."""
    if len(s) == 1:
        return "agreeing"                       # one term; the determinate state is the case of one alternative
    if all(single(t) for t in s):
        return "classical"
    if sum(bin(t).count("1") for t in s) == bin(union(s)).count("1"):
        return "disagreeing"
    return "hybrid"


def coincidence(n):
    """Theorem 1, on every state."""
    omega = [1 << i for i in range(n)]
    count = 0
    for s in states(n):
        act = {a for a in omega if actual(s, a)}
        tru = {a for a in omega if true(s, a)}
        cla = {a for a in omega if classically_true(s, a)}
        fal = {a for a in omega if false(s, a)}
        assert cla <= tru <= act and fal == set(omega) - act
        assert (act == tru) == (len(s) == 1)
        assert (tru == cla) == (determinate(s) or common(s) == 0)
        assert (act == cla) == determinate(s)
        pairs = [(a, b) for a in act for b in act if a < b]
        assert all(excludes(s, a, b) for a, b in pairs) == all(single(t) for t in s)
        count += 1
    return count


def refinement(n):
    """Theorem 2 and its corollary, on every pair of a state and a refinement."""
    omega = [1 << i for i in range(n)]
    all_terms = list(range(1, 1 << n))
    m = len(all_terms)
    # for every state, coded by m bits: which alternatives some term has, every term has, and the only alternative there is
    some, every, sole = [0] * (1 << m), [(1 << n) - 1] * (1 << m), [0] * (1 << m)
    for code in range(1, 1 << m):
        low = code & -code
        rest, t = code ^ low, all_terms[low.bit_length() - 1]
        some[code] = some[rest] | t
        every[code] = every[rest] & t
        sole[code] = t if rest == 0 and single(t) else 0
    singles = sum(1 << i for i, t in enumerate(all_terms) if single(t))
    pairs = 0
    for code in range(1, 1 << m):
        always_actual, ever_true, can_settle = (1 << n) - 1, 0, False
        sub = code
        while sub:
            assert every[code] & ~every[sub] == 0           # what is true stays true
            assert some[sub] & ~some[code] == 0             # what is false stays false
            assert sole[code] == 0 or sole[sub] == sole[code]   # what is classically true stays so
            always_actual &= some[sub]
            ever_true |= every[sub]
            can_settle |= sole[sub] != 0
            pairs += 1
            sub = (sub - 1) & code
        assert always_actual == every[code]                 # true: actual in every refinement
        assert ever_true == some[code]                      # actual: true in some refinement
        assert can_settle == bool(code & singles)           # blank for good: no term is a single alternative
        for a in omega:                                     # actual and not true: refined either way
            if some[code] & a and not every[code] & a:
                with_a = sum(1 << i for i, t in enumerate(all_terms) if code >> i & 1 and t & a)
                without = code ^ with_a
                assert every[with_a] & a and without and not some[without] & a
    return pairs


def requirements(n):
    """Theorem 3, parts (i) and (ii), on every state. To require a set S of alternatives is to keep the terms that have
    all of S. The answers after S are what is actual and what is true among the terms kept, or None if none is kept."""
    by_answers, by_intersections, least = {}, {}, {}
    for s in states(n):
        answers = []
        for needed in range(1 << n):
            kept = [t for t in s if t & needed == needed]
            answers.append((union(kept), common(kept)) if kept else None)
        meets = set(s)
        while True:                                         # close the terms under intersection
            more = {x & y for x in meets for y in meets} - meets
            if not more:
                break
            meets |= more
        by_answers.setdefault(tuple(answers), []).append(frozenset(s))
        by_intersections.setdefault(frozenset(meets), []).append(frozenset(s))
        kept = []
        for t in s:                                         # the terms that are no intersection of other terms
            above = [u for u in s if u & t == t and u != t]
            if not above or common(above) != t:
                kept.append(t)
        least[frozenset(s)] = frozenset(kept)
    assert sorted(map(sorted, map(lambda c: [sorted(x) for x in c], by_answers.values()))) == \
        sorted(map(sorted, map(lambda c: [sorted(x) for x in c], by_intersections.values())))
    for group in by_answers.values():                       # one least state in each group, contained in all of it
        smallest = {least[s] for s in group}
        assert len(smallest) == 1
        core = smallest.pop()
        assert core in group and all(core <= s for s in group)
    return len(by_answers)


def parity(k):
    """Theorem 3, part (iii): the even and the odd subsets of k alternatives, two common alternatives added to each.
    Returns the size of the smallest requirement after which the two states give different answers."""
    everything, both = (1 << k + 2) - 1, 0b11 << k
    even = [x | both for x in range(1 << k) if bin(x).count("1") % 2 == 0]
    odd = [x | both for x in range(1 << k) if bin(x).count("1") % 2 == 1]
    first = None
    for needed in range(everything + 1):
        size = bin(needed).count("1")
        kept = [[t for t in s if t & needed == needed] for s in (even, odd)]
        answers = [(union(x), common(x)) if x else None for x in kept]
        if size < k - 1:
            assert answers[0] == answers[1] and len(kept[0]) == len(kept[1])
        if answers[0] != answers[1]:
            first = size if first is None else min(first, size)
        if size == k - 1 and needed & both == 0:            # one alternative is left over: true in one, false in the other
            left = (1 << k) - 1 & ~needed
            assert sorted(bool(a[1] & left) for a in answers) == [False, True]
            assert sorted(bool(a[0] & left) for a in answers) == [False, True]
    return first


def evidence(n):
    """The statuses read from the belief function with equal masses on the terms."""
    omega = [1 << i for i in range(n)]
    for s in states(n):
        mass = Fraction(1, len(s))
        for a in omega:
            plausibility = sum(mass for t in s if t & a)
            belief = sum(mass for t in s if t & ~a == 0)
            assert actual(s, a) == (plausibility > 0)
            assert true(s, a) == (plausibility == 1)
            assert classically_true(s, a) == (belief == 1)


def main():
    for n in (2, 3, 4):
        full = Counter(family(s) for s in states(n) if union(s) == (1 << n) - 1)
        print(f"{n} alternatives: {coincidence(n)} states, Theorem 1 holds on each; "
              f"{sum(full.values())} cover every alternative: {dict(full)}")
    for n in (2, 3, 4):
        print(f"{n} alternatives: {refinement(n)} pairs of a state and a refinement, Theorem 2 holds on each")
    for n in (2, 3, 4):
        print(f"{n} alternatives: Theorem 3 holds, {requirements(n)} states can be told apart by requiring presence")
    for k in range(2, 9):
        assert parity(k) == k - 1
    print("Even and odd subsets of k alternatives, for k from 2 to 8: the first requirement that tells them apart has k - 1.")
    d, e, a, b, c = 8, 16, 1, 2, 4                          # the case k = 3, the example of ChatGPT's note
    even, odd = (d | e, a | b | d | e, a | c | d | e, b | c | d | e), (a | d | e, b | d | e, c | d | e, a | b | c | d | e)
    assert [true(even, x) for x in (a, b, c, d, e)] == [true(odd, x) for x in (a, b, c, d, e)]
    kept = [tuple(t for t in s if t & a and t & b) for s in (even, odd)]
    assert false(kept[0], c) and true(kept[1], c)
    print("de + abde + acde + bcde and ade + bde + cde + abcde: one list of answers, and c false or true once a and b are required.")

    for n in (2, 3, 4):
        evidence(n)
    print("The statuses agree with plausibility and belief on every state.")

    a, b, c = 1, 2, 4
    table = {"agreeing": (a | b | c,), "classical": (a, b, c), "disagreeing": (a | b, c), "hybrid": (a | b, b | c),
             "plain": tuple(range(1, 8))}
    name = {a: "a", b: "b", c: "c"}
    print("The five states of Table 1:")
    for label, s in table.items():
        assert all(actual(s, x) for x in (a, b, c)) and not any(classically_true(s, x) for x in (a, b, c))
        print(f"  {label:12s} true: {[name[x] for x in (a, b, c) if true(s, x)]}, excluding: "
              f"{[name[x] + name[y] for x, y in ((a, b), (a, c), (b, c)) if excludes(s, x, y)]}")
    ring = (a | b, b | c, a | c)
    assert not any(excludes(ring, x, y) for x, y in ((a, b), (a, c), (b, c))) and (a | b | c) not in ring
    print("ab + bc + ac: no two alternatives exclude each other, and no term has all three.")


if __name__ == "__main__":
    main()
