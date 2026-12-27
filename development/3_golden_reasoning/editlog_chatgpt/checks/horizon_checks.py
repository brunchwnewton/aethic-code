"""Checks specific to the passage on horizons and the near-one corollary.

Uses the Python standard library. Closed forms provide independent numerical
cross-checks of examples. The proofs are in the papers.
"""
from math import exp, log, log10, log1p, isclose, inf, sqrt
from fractions import Fraction as F

def close(a,b,err=1e-10):
    assert isclose(a,b,rel_tol=err,abs_tol=err),(a,b)

def integrate(g,a,b,n=800):
    u=(b-a)/n
    return (g(a)+g(b)+sum((2+2*(i%2))*g(a+i*u) for i in range(1,n)))*u/3

c=2.4
for a in (.02,1,30):
    for H in (.1,.32,1):
        A=lambda t:c*exp(H*t)/a
        for t in (0,1,5):
            # Integrate from t to infinity by x=exp(-H(s-t)).
            chi=integrate(lambda x:c/(A(t-log(x)/H)*x*H) if x else a*exp(-H*t)/H,0,1)
            close(chi*A(t),c/H)
            close(exp(-integrate(lambda s:c/A(s),0,t)-chi),exp(-a/H))
    for p in (1.5,2,4):
        t0=3
        A=lambda s:c/a*(1+s/t0)**p
        for t in (0,2,13):
            # Infinite tail with s+t0=(t+t0)/x^2.
            g=lambda x:c/A((t+t0)/x**2-t0)*2*(t+t0)/x**3 if x else (2*c*(t+t0)/A(t) if p==1.5 else 0)
            R=A(t)*integrate(g,0,1)
            H=p/(t+t0)
            close(R,c*(t+t0)/(p-1))
            assert R>c/H
            close(H*R-c,c/(p-1))
print('Exponential and power-law horizon distances and derivatives checked.')
# Paths coincide up to the observation time. Two future exponential tails.
r=.8
weights=[.5,.5]
tails=[.1,2.3]
forecast=sum(w*exp(-s) for w,s in zip(weights,tails))
ratio=sum(w*exp(-r-s) for w,s in zip(weights,tails))/exp(-r)
close(forecast,ratio)
meanexp=exp(-sum(w*s for w,s in zip(weights,tails)))
assert ratio>meanexp
print('Conditional forecast and exponential of negative mean:',ratio,meanexp)
# One arrival clock with finite cumulative hazard 1. T/2 is an
# illustration of event inclusion, with no stopping-time assertion.
for e in (.15,.7,1.,2.):
    T=-log1p(-e) if e<1 else inf
    assert T/2<=T and (T/2==inf)==(T==inf)
    if T<inf:close(integrate(lambda x:exp(-x),0,T),e)
    assert min(T,1.)<=T
    if T==inf:assert min(T,1.)!=inf
print('Same never-event can have different finite dates. A strict subset is possible.')
# Recover the two orientations of signed odds using Bayes directly.
for k in (0,2,7):
    p=F(1,1+10**k)
    for g in (0,1,2,8):
        for s in (1,-1):
            l1,l2=(F(1),F(1,10**g)) if s==1 else (F(1,10**g),F(1))
            q=p*l1/(p*l1+(1-p)*l2)
            assert q/(1-q)==F(10)**(s*g-k)
            assert min(q,1-q)==F(1,1+10**abs(s*g-k))
# S uniform on [-M-k,M-k]. Expected mass on realized labels whose own
# share is <= 1-eps, by two truncated logistic integrals, endpoints null.
def lowmass(u,v,eps):
    z=min(v,log10((1-eps)/eps))
    if z<=u:return 0
    return (log1p(10**z)-log1p(10**u))/log(10)
for M in (.5,2,10,100):
    for k in (0,1,8,40):
        lo,hi=-M-k,M-k
        for eps in (.0001,.01,.05,.5,.8,.999):
            chance=(lowmass(lo,hi,eps)+lowmass(-hi,-lo,eps))/(hi-lo)
            assert 0<=chance<=min(1,log10(1/eps)/M)+1e-13
            if eps==.01 and k==0:
                print('spread, chance at most 99 percent, ceiling:',M,chance,min(1,2/M))
print('Both signs of contrast and the realized-share bound passed.')

# Independent histories drawn in one fixed landscape. For a uniform
# contrast, integrate 2*q*(1-q) directly. Saturates the bound as M grows.
for M in (1,5,10,50,100):
    for k in (0,2,M):
        q=lambda x:1/(1+10**(k-x))
        g=lambda x:2*q(x)*(1-q(x))
        val=integrate(g,-M,M,16000)/(2*M)
        exact=(q(M)-q(-M))/(M*log(10))
        close(val,exact,1e-9)
        assert val<=1/(M*log(10))+1e-11
        if k==0:
            avg=integrate(q,-M,M,16000)/(2*M)
            close(2*avg*(1-avg),.5)
            print('M, mismatch (shared), mismatch (fresh), shared ceiling:',M,val,.5,1/(M*log(10)))
print('Five questions with spread 100, guaranteed agreement at least',1-5/(100*log(10)))
