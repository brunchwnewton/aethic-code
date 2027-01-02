"""R1524 Prop. 14(d), exact degree multipliers of a density integrated on S^3.
The unnormalized kernel is (1-x)^(-k) and the vacuum multiplier is normalized
to one. Results only for the sector of states with one view.
"""
from sympy import binomial as b, Integer, Rational, symbols, hyper, hyperexpand, simplify

def coeff(k,d):
    if k == 0: return Integer(d==0)
    return b(k+d-1,d)
def multiplier(k,p,d):
    return sum(coeff(k-p,d-i)*coeff(p,i)**2/(i+1) for i in range(d+1))/coeff(k,d)
x=symbols('x')
for p in (2,3,5):
    print('Integrated outer factors, p =',p,':',hyperexpand(hyper([p,p],[2],x)).factor())
n=0
for d in range(20):
    for k in range(2,12):
        assert multiplier(k,2,d)==1
        n+=1
        if k>=3:
            assert multiplier(k,3,d)==1+Rational(3*d,2*k)
            n+=1
            assert (multiplier(k,3,d)==1+Rational(2*d,k+1)) == (k==3 or d==0)
            n+=1
    e=d+3
    assert multiplier(5,5,d)==Rational(e**3-e,24)
    n+=1
print('PASS',n,'exact comparisons')
for k in [2,3,4,5]:
    print('k =',k,'square multipliers, d = 0,..,5:',[multiplier(k,k,d) for d in range(6)])
