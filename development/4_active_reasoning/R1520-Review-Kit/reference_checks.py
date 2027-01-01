"""R1520 proposed supplement. Run python reference_checks.py with numpy, scipy, mpmath."""
from math import asinh, atanh, cosh, sinh, tanh, log, pi, sqrt, exp
import numpy as np
from scipy.optimize import minimize_scalar
import mpmath as mp

def sech(x):
    return 1/cosh(x)

def loss(y,w,R):
    return 2*((1-w)*log(cosh(y))+w*log(cosh(y-R)))

def radius(w,R):
    return (R-asinh((1-2*w)*sinh(R)))/2

def recentered(x,w,u,v):
    z=x[0]+1j*x[1]
    return ((1-w)*2*log(abs(1+u*z))+2*w*log(abs(1-v*z))-log(1-x@x))

def hessian(f):
    e=np.eye(4)*0.0003
    return np.array([[(f(i+j)+f(-i-j)-f(i-j)-f(j-i))/(4*i@i) for j in e] for i in e])

rows=0
for R in [.15,1.,3.,5.,8.]:
    for w in [.01,.1,.39,.48,.5,.52,.67,.96]:
        y=radius(w,R)
        u,v=tanh(y),tanh(R-y)
        sol=minimize_scalar(loss,args=(w,R),bounds=(0,R),method="bounded",options={"xatol":1e-12})
        assert abs(sol.x-y)<2e-6
        assert abs((1-w)*u-w*v)<1e-12
        h=hessian(lambda x:recentered(x,w,u,v))
        assert np.max(np.abs(h-np.diag([2*(1-u*v),2*(1+u*v),2,2])))<3e-6
        assert abs((1-u*v)/(1+u*v)-sqrt(1-4*w*(1-w)*tanh(R)**2))<1e-12
        rows+=1
print(rows,'finite target optimizations and four-direction Hessians checked.')
for R in [.5,1,2,4,8]:
    print('half share, range',R,'minimum at',radius(.5,R),'stiffness ratio',sech(R))
for w in [.02,.08,.2,.3,.45]:
    y=atanh(w/(1-w))
    d=(1-2*w)*log(1-2*w)-2*(1-w)*log(1-w)
    assert abs(loss(0,w,24)-loss(radius(w,24),w,24)-d)<1e-12
    assert abs(exp(-2*y)-(1-2*w))<1e-12
    h=hessian(lambda x:recentered(x,w,tanh(y),1.))
    assert abs(h[0,0]/h[1,1]-(1-2*w))<2e-6
print('Sharp limit of displacement, gain and stiffness ratio checked.')
for q in [0,.2,-.5,.92,.999]:
    M=1.
    delta=sqrt(M*M-q*q)
    rp,rm=M+delta,M-delta
    for r in [rp+.01,rp+.5,rp+5]:
        w=delta/(r-rm)
        y=atanh(w/(1-w))
        vec=np.array([r-M,delta])/sqrt((r-rp)*(r-rm))
        t=np.array([sinh(y),cosh(y)])
        J=np.diag([1.,-1.])
        assert abs(t@J@vec)<1e-11
        assert abs(t@J@t+1)<1e-11
        assert abs((1-rm/r)**2*(1-tanh(y))/(1+tanh(y))-(1-2*M/r+q*q/r**2))<1e-12
print('Companion negative lines and lapse checked.')
for w in [.08,.17,.28,.4]:
    d=(1-2*w)*log(1-2*w)-2*(1-w)*log(1-w)
    def shift(t):return -log(1-t*t)+2*w*log(1-t)
    assert abs(shift(w/(1-w))+d)<1e-12
    q=2*np.sin(np.arcsin(w/(1-w))/3)
    assert abs(q*(3-q*q)-2*w/(1-w))<1e-12
    def rest(y):return -2*w*y+(1-w)*(tanh(y/2)**2+4*log(cosh(y/2)))
    sol=minimize_scalar(rest,bounds=(0,5),method='bounded',options={'xatol':1e-12})
    assert abs(2*atanh(q)-sol.x)<1e-6
print('Real-plane variants checked.')
mp.mp.dps=35
for B,k in [(4,2),(2,2),(2,4),(2.5,1.2)]:
    B,k=mp.mpf(B),mp.mpf(k)
    P=B+k
    for R in [.3,1.,2.]:
        b=mp.tanh(R)
        def vol(x):return mp.pi**2*mp.gamma(P-2)/mp.gamma(P)*mp.sech(R)**(2*x)*mp.hyp2f1(x,x,P,b*b)
        # Integrate the second complex coordinate explicitly, then use angular mean
        # of the first coordinate for an independent remaining radial quadrature.
        exact=mp.quad(lambda x:(1-x)**(P-2)*mp.hyp2f1(k,k,1,b*b*x),[0,1])
        exact*=mp.pi**2/(P-2)*mp.sech(R)**(2*k)
        assert abs(vol(k)/exact-1)<mp.mpf('1e-18')
        assert abs(vol(B)/vol(k)-1)<mp.mpf('1e-18')
print('Finite-target volumes checked for B greater than, equal to and below k.')
