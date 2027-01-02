"""Independent quadrature for R1525's parity channel, extended to complex markers.
Run python -I -B parity_response.py with NumPy. No read or write dependencies.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from collections import defaultdict
stats=defaultdict(lambda:[0,0])
def check(name,x,tol=2.e-9):
    val=float(np.max(np.abs(x)))
    if not val<tol: raise AssertionError((name,val,tol))
    stats[name][0]+=1; stats[name][1]=max(stats[name][1],val)
x,w=leggauss(56)
z=np.sqrt((1+x[:,None])/2)*np.exp(2j*np.pi*np.arange(192)/192)
def avg(Y):
    return (w/2)@Y.mean(1)
def density(z,r,c,k,p):
    coeff=(1-r*r)**k
    app,amm=(1-r*z)**(-p),(1+r*z)**(-p)
    pp=coeff*abs(app)**2/(1-r*r)**(k-p)
    mm=coeff*abs(amm)**2/(1-r*r)**(k-p)
    mp=coeff*app.conj()*amm/(1+r*r)**(k-p)
    return ((1+c.real)*pp+(1-c.real)*mm)/2-c.imag*mp.imag
def point(a,sign):     # solve 2u / (1 + sign |u|^2) = a for |u| < 1
    return a/(1+np.sqrt(1-sign*abs(a)**2))
def trial(z,u):
    return abs(1-u.conjugate()*z)**2/(1-abs(u)**2)
samples=[1.,0.,-1.,1j,-1j,.5,.3+.7j,-.7+.05j]
for k in [2,3,4,5]:
    for r in [.1,.32,.5,.72]:
        rho=np.arctanh(r)
        lam=(1-r*r)/(1+r*r)
        for c in samples:
            q=lam**k
            F=density(z,r,c,k,2)
            check('chance normalization',avg(F)-1)
            check('chance positivity',min(0,F.min()))
            check('antipodal report fixed',F+density(-z,r,c,k,2)-density(z,r,1.,k,2)-density(-z,r,1.,k,2))
            for h in range(1,7):
                check('chance moments',avg(z**h*F)-r**h*(1 if h%2==0 else c.real+1j*q*c.imag))
            C=c.real+1j*lam**(k+1)*c.imag
            U=point(np.sinh(2*rho)*C,-1)
            check('fixed probability balance',avg((z-U)/(1-U.conjugate()*z)*F))
            if k!=3: continue
            G=2*density(z,r,c,3,3)
            check('old energy',avg(G)-(2+r*r)/(1-r*r))
            check('transported energy',avg(G*trial(z,r))-2-1.5*(1-c.real)*np.sinh(2*rho)**2)
            check('energy moment',avg(z*G)-3*r*C/(1-r*r))
            check('energy quadrupole',avg((1+abs(z)**2)*G)-3*(1+r*r)/(1-r*r))
            V=point(np.tanh(2*rho)*C,+1)
            check('energy balance',avg((z-V)/(1-V.conjugate()*z)*G*trial(z,V)))
            check('minimum energy',avg(G*trial(z,V))-(.5+1.5*np.sqrt(1+(1-abs(C)**2)*np.sinh(2*rho)**2)))
            check('same direction', (U*V.conjugate()).imag)
            check('radial ordering',max(0,abs(V)-abs(U)))
            if abs(C)>0:
                lam2=np.tanh(2*np.arctanh(abs(V)))/np.sinh(2*np.arctanh(abs(U)))
                check('joint parameter inversion',lam2-lam)
            if r==.5 and c in (1.,0.,.5,1j):
                print('r=.5, c=',c,' u_P=',np.round(U,7),' u_E=',np.round(V,7),' E(T)=',round(avg(G*trial(z,r)),7))
for k,(n,err) in stats.items():print(f'{k:34s} {n:4d} {err:.3g}')
print('PASS',len(stats),'groups,',sum(n for n,_ in stats.values()),'comparisons')
