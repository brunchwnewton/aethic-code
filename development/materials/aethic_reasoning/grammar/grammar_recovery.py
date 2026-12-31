"""Additional checks for The Grammar of Actuality, December 2026 revision.

Run with Python 3.9+ without -O. Standard library only. Independent of grammar_checks.py.
Terms are nonzero n-bit masks, families are bitsets with bit Q-1 for term Q.
No assumptions about correlations between different attributes are used.
"""
from itertools import combinations
from fractions import Fraction
import sys


def subsets(mask):
    d = mask
    while True:
        yield d
        if not d:
            return
        d = (d - 1) & mask


def terms(family):
    while family:
        low = family & -family
        yield low.bit_length()
        family ^= low


def pack(qs):
    return sum(1 << (q - 1) for q in qs)


def size(q):
    return bin(q).count("1")


def observations(omega, support):
    """Failure has its own code. Five tests add singleton membership.
    Falsity is the complement of coverage; classical truth means singleton coverage.
    """
    if support == 0:
        return None, None
    union, inter, singletons = 0, omega, 0
    for q in terms(support):
        union |= q
        inter &= q
        if size(q) == 1:
            singletons |= q
    return (union, inter), (union, inter, singletons)


def family_core(support, budget):
    """Independently compute the formula by hitting strict-superset differences."""
    qs = list(terms(support))
    necessary = []
    for q in qs:
        extras = [r ^ q for r in qs if r != q and r & q == q]
        available = 0
        for extra in extras:
            available |= extra
        if any(size(t) <= budget + 1 and all(t & x for x in extras)
               for t in subsets(available)):
            necessary.append(q)
    return pack(necessary)


def check(n):
    omega = (1 << n) - 1
    all_terms = range(1, omega + 1)
    full = pack(all_terms)
    singles = pack(q for q in all_terms if size(q) == 1)
    reports = [observations(omega, f) for f in range(full + 1)]
    filters = {(s, d): pack(q for q in all_terms if q & s == s and not q & d)
               for d in range(omega + 1) for s in subsets(omega ^ d)}
    admissible = {t: filters[0, t] for t in range(omega + 1)}
    supersets = {q: filters[q, 0] ^ pack([q]) for q in all_terms}

    def signature(family, masks, five):
        return tuple(reports[family & mask][int(five)] for mask in masks)

    def check_class(b, five):
        masks = [v for (s, d), v in filters.items() if size(d) <= b]
        extended = [v for (s, d), v in filters.items() if size(d) <= b + 1]
        groups = {}
        feasibility_to_answers = {}
        for f in range(1, full + 1):
            key = signature(f, masks, five)
            core = 0
            for d, m in admissible.items():
                if size(d) > b + 1:
                    continue
                family = f & m
                core |= pack(q for q in terms(family) if not family & supersets[q])
            assert core == family_core(f, b)
            feasible = tuple(bool(f & mask) for mask in extended)
            if five:
                core |= f & singles
                feasible += (f & singles,)
            # Compare both directions. Verify the least support in each class.
            assert feasibility_to_answers.setdefault(feasible, key) == key
            assert groups.setdefault(key, (core, feasible)) == (core, feasible)
            assert core != 0 and core & f == core
            assert signature(core, masks, five) == key
        return len(groups)

    for b in range(n - 1):
        for five in (False, True):
            number = check_class(b, five)
            cutoff = max(0, n - 2 - int(five))
            assert (number == full) == (b >= cutoff)
            print(f"n={n}, b={b}, {'five' if five else 'basic'}: {number:,} classes")

    for five in (False, True):
        r_min = n - 1
        b_min = max(0, n - 2 - int(five))
        masks = [v for (s, d), v in filters.items()
                 if size(s) <= r_min and size(d) <= b_min]
        assert len({signature(f, masks, five) for f in range(1, full + 1)}) == full
        # Meet the other bound with no restriction at all. These failures imply
        # failure for weaker queries, just as success at the minima implies it above.
        small_r = [v for (s, d), v in filters.items() if size(s) < r_min]
        assert signature(full, small_r, five) == signature(full ^ pack([omega]), small_r, five)
        if b_min:
            q = 3 if five else 1
            small_b = [v for (s, d), v in filters.items() if size(d) < b_min]
            assert signature(full, small_b, five) == signature(full ^ pack([q]), small_b, five)
    print(f"n={n}: both simultaneous bounds and sharpness checks passed")


def examples():
    def keep(t, s="", d=""):
        return [q for q in t if set(s) <= set(q) and set(q).isdisjoint(d)]

    def tests(t, x):
        return (any(x in q for q in t), all(x in q for q in t),
                all(x not in q for q in t), x in t, all(x == q for q in t))

    keys = ["ab", "bc"]
    assert tests(keys, "b") == (True, True, False, False, False)
    assert tests(keys, "a") == (True, False, False, False, False)
    assert not keep(keys, "ac")
    a = ["de", "abde", "acde", "bcde"]
    b = ["ade", "bde", "cde", "abcde"]
    assert all(tests(a, x) == tests(b, x) for x in "abcde")
    assert all(len(keep(a, pair)) == len(keep(b, pair)) for pair in combinations("abcde", 2))
    assert tests(keep(a, "ab"), "c")[2] and tests(keep(b, "ab"), "c")[1]
    for k in range(2, 9):
        common = 3 << k
        families = [pack((common | q) for q in range(1 << k) if size(q) % 2 == j)
                    for j in (0, 1)]
        assert all(size(q) >= 2 for f in families for q in terms(f))
        for s in range(1 << (k+2)):
            if size(s) > k-1:
                continue
            kept = [[q for q in terms(f) if s & q == s] for f in families]
            assert len(kept[0]) == len(kept[1])
            if size(s) <= k-2:
                assert observations(common + (1 << k) - 1, pack(kept[0])) == \
                       observations(common + (1 << k) - 1, pack(kept[1]))
            elif not s & common:
                x = ((1 << k) - 1) ^ s
                assert {tuple(bool(q & x) for q in branch) for branch in kept} == {(True,), (False,)}
    for first, second, alphabet in [(["ab", "ac", "bc", "abc", "a", "b", "c"],
                                      ["ab", "ac", "bc", "abc"], "abc"),
                                     (["ab", "abc", "abd"], ["abc", "abd"], "abcd")]:
        for j in range(len(alphabet)+1):
            for s in combinations(alphabet, j):
                a, b = keep(first, s), keep(second, s)
                assert bool(a) == bool(b)
                if a:
                    end = 5 if len(alphabet) == 4 else 3
                    assert all(tests(a, x)[:end] == tests(b, x)[:end] for x in alphabet)
        x = alphabet[-2]
        assert not tests(keep(first, d=alphabet[-1]), x)[1]
        assert tests(keep(second, d=alphabet[-1]), x)[1]
    exact = ["a", "b", "ab"]
    assert Fraction(len(keep(exact, "a")), len(exact)) == Fraction(2, 3)
    print("Keys, pair counts, parity (k=2..8), two reductions and exact masses passed.")


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Assertions must be enabled. Omit -O.")
    examples()
    for n in (2, 3, 4):
        check(n)
    print("All checks passed.")

