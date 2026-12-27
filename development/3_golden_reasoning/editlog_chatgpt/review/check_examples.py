"""Exact finite checks for the proposed additions to the two Golden manuscripts.

These are mathematical illustrations. They supply no frequencies for real
biospheres. No older version, other dependency or network access is needed.
"""
from fractions import Fraction as F
from itertools import product

# Unresolved histories are included in "never depart" at every weight.
n = 100
for lost in range(n + 1):
    for won in range(n - lost + 1):
        d, g, r = F(lost, n), F(won, n), F(n - lost - won, n)
        assert 1 - d == g + r and g == 1 - d - r
        for cap in (d, (1+d) / 2, F(1)):
            assert 1 - d >= 1 - cap and g >= 1 - cap - r
print('Three outcomes: all 5,151 partitions of 100 histories passed.')
# A path with repeated retries has positive prefix mass at every
# finite length. Its mass is the limit of 3**(-n), which is zero.
for k in (1, 2, 5, 10, 20):
    retry = F(1, 3**k)
    win = sum(F(1, 3**j) for j in range(1,k+1))
    assert 2 * win + retry == 1
print('Independent trials: after 20 retries the prefix mass is', retry)
# E occurs in all histories that never depart. The baseline is the
# same within each calculation. The two allocations differ in s.
for successes in (1,99,100):
    total, records = 10**6, 100
    s, u = F(successes,total), F(records,total)
    likelihood = F(records-successes,total-successes)
    posterior = F(records-successes,records)
    assert likelihood == (u-s)/(1-s) <= u
    assert posterior == 1-s/u
    assert posterior == likelihood * (1-s) / u
    for j in range(101):
        delta = F(j,100)
        assert (posterior <= delta) == (s >= (1-delta)*u)
    print(f'{successes} of {records} never depart. P(E|departure) = {likelihood}, P(departure|E) = {posterior}.')
# Every assignment of a binary record on each group of at most four
# equally weighted histories. The difference is bounded by the
# delayed group's share of T survivors.
for both,lag in product(range(1,5),range(5)):
    for a,b in product(range(both+1),range(lag+1)):
        assert abs(F(a,both)-F(a+b,both+lag)) <= F(lag,both+lag)
print('Bound on prediction differences: finite partitions passed.')
# Times t=k log 2 produce exact survival 2**(-k) for a unit exponential.
# A fair bit visible at time zero delays T by log 2 on the ones.
for k in (1,2,8,20,1000):
    p0 = F(1,2**k)
    p1 = F(1,2**(k-1))
    assert p0 / (p0+p0) == F(1,2)
    assert p1 / (p1+p0) == F(2,3)
    assert F(2,3)-F(1,2) <= 1 - p0/((p0+p1)/2)
print('Exponential example: 1/2 and 2/3 at all checked horizons.')
# With Pareto survival S_T(t)=(1+t)^(-2) and lead at most 1 the
# upper bound 1-((1+t)/(2+t))^2 tends to zero.
for t in (1,10,100,1000,10**6):
    upper = 1-F(t+1,t+2)**2
    assert 0 < upper < F(2,t+2)
print('Bounded lead, Pareto example: bound below 2/(t+2) at all checked horizons.')
