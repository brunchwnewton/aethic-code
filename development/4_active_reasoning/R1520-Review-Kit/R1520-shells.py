"""Supplementary checks. Run with python R1520-shells.py. Requires NumPy, SciPy and SymPy."""
import math
import numpy as np
import sympy as sp
from scipy.special import roots_legendre

x=sp.symbols('x', positive=True)
F=((-sp.Rational(3,2)+2*sp.cos(x)-sp.cos(2*x)/2)/x**4
   +(2*sp.sin(x)-sp.sin(2*x))/(3*x**3)
   +(sp.cos(x)/3-sp.cos(2*x)/12-sp.Rational(1,4))/x**2
   +(-sp.sin(x)/3+sp.sin(2*x)/6)/x)
b=x*sp.sin(x)-2*(1-sp.cos(x))
assert sp.trigsimp(sp.expand_trig(sp.diff(F,x)+(sp.cos(x)-sp.cos(2*x))/(3*x)-b**2/x**5))==0
assert sp.limit(F,x,0)==sp.Rational(1,12)
print('I_b antiderivative and boundary term verified.')

def fraction(D,mu=None,weighted=False):
    """mu=None is one positive Weyl branch. Otherwise fill positive Dirac energies."""
    # Relative angular measure proportional to G dOmega is 3u^2 du, u=cos(chi/2).
    u,w=roots_legendre(2*D+8)
    u=(u+1)/2
    w=w*1.5*u**2
    z=2*u**2-1
    s=np.sqrt((1-z)*(1+z))
    # Each row tracks the I, sigma_x and sigma_z coefficients of the chiral factor.
    A=np.zeros((3,len(z)))
    B=np.zeros_like(A)
    prev,cur=np.zeros_like(z),np.ones_like(z)
    dprev,dcur=prev.copy(),prev.copy()
    n=0.
    for d in range(D+1):
        nxt=2*z*cur-prev
        dnxt=2*z*dcur-dprev+2*cur
        energy=d+1.5
        h=energy if weighted else 1.
        n+=h*(d+1)*(d+2)
        if mu is None:
            A[0]+=h*(d+2)*cur
            B[0]-=h*s*dcur
        else:
            assert not weighted
            n+=(d+1)*(d+2)
            aa,bb=(d+2)*cur,-s*dcur
            am,bm=(d+1)*nxt,s*dnxt
            eig=math.hypot(energy,mu)
            A[0]+=aa+am
            B[0]+=bb+bm
            A[1]+=(aa+am)*mu/eig
            B[1]+=(bb+bm)*mu/eig
            A[2]+=(aa-am)*energy/eig
            B[2]+=(bb-bm)*energy/eig
        prev,cur=cur,nxt
        dprev,dcur=dcur,dnxt
    result=(w@np.sum(A*A+B*B,axis=0))/(2*n*n*(1 if mu is None else 2))
    return n,float(result)

for D,mu,expected in ((0,None,1/2),(1,None,5/28),(2,None,5381/57750),(0,1e12,3/10),(1,1e12,23/210)):
    n,observed=fraction(D,mu)
    print('D, mu, n, expected, obtained:',D,mu,n,expected,observed)
    assert abs(observed-expected)<1e-10
assert abs(fraction(1,weighted=True)[1]-67/378)<1e-10
for mu in (0,.3,1,1.5,5,100):
    _,result=fraction(0,mu)
    assert abs(result-(.25+.05*mu**2/(mu**2+2.25)))<1e-12
print('Finite mass formula and alternative D=1 statistic verified.')
C=3**(4/3)*(1+2*math.log(2))/16
for mu,target in [(None,C),(1.,C/2**(1/3)),(1e12,9/16*1.5**(1/3))]:
    vals=[]
    for D in (100,200,400):
        n,r=fraction(D,mu)
        vals.append(n**(2/3)*r)
    print('mu, coefficients D=100/200/400, limit:',mu,vals,target)
    assert abs(vals[-1]-target)<.0003
print('All supplementary checks passed.')

