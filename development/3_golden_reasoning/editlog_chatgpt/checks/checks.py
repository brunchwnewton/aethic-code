from pathlib import Path
from fractions import Fraction as Q
from math import exp, log, isclose
from random import Random
# Direct probability arithmetic in finite examples
e=Q(1,10000)
r=Q(99,100)
d2=e*r/(1+e)
d3=(1+e)*r/(2+e)
assert d2==Q(99,1000100) and d3==Q(990099,2000100)
print('two and three laws, departure risk in percent:',100*float(d2),100*float(d3))
p,s1,s0=Q(1,10),Q(9,10),Q(1,10)
pg=p*s1/(p*s1+(1-p)*s0)
assert pg/p==5 and (1-pg)/(1-p)==Q(5,9)
rng=Random(1522)
for i in range(10000):
    rand=lambda:Q(rng.randint(0,1000),1000)
    b=Q(rng.randint(1,1000),1000)
    o,v=100*rand(),100*rand()
    q,u=rand(),rand()
    l,r,g=q*rand(),u*rand(),b+(1-b)*rand()
    d1,d2=rand(),rand()
    delta=Q(rng.randint(1,999),1000)
    bound=(o*q+v*u)/(b+o*q+v*u)
    assert (o*l*d1+v*r*d2)/(g+o*l+v*r)<=bound
    assert (bound<=delta)==(o*q+v*u<=b*delta/(1-delta))
print('10,000 exact rational checks of the three-law ceiling passed.')
# P(T>t|m) = integral over U = 1/D^2 in (0,1).
# For t >= 1, t P(T>t|m) = 1/t + int_{1/t}^t exp((-v+sqrt(v/t))/m) dv.
# Simpson quadrature after the substitution v=x^2; tail beyond 90 negligible for m <= 2.
from math import sqrt
def clock(t,m):
    n=12000
    a,b=sqrt(1/t),sqrt(min(t,90))
    w=(b-a)/n
    def f(x):return 2*x*exp((-x*x+x/sqrt(t))/m)
    return 1/t+w/3*(f(a)+f(b)+sum((2+2*(j%2))*f(a+j*w) for j in range(1,n)))
print('t, t*S0, t*S1, P(X=1|T>t), P(D>t|T>t)')
for t in [10,100,10000,1000000,10**10]:
    a,b=clock(t,1),clock(t,2)
    print(t,*(round(s,10) for s in (a,b,b/(a+b),2/(t*(a+b)))))
assert abs(b/(a+b)-2/3)<1e-5 and 2/(t*(a+b))<1e-9
