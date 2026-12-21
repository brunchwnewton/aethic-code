"""Quadrature for unit-mass leaf and its gnomonic image. Run from study/."""
import numpy as np
from scipy.special import ellipkm1
from scipy.interpolate import RectBivariateSpline, CubicSpline
from pathlib import Path
from numpy import sin,cos,pi,tan,arctan,sqrt,exp,log
from threadpoolctl import threadpool_limits
K=np.geomspace(.002,2000,367)
X=np.geomspace(1.e-4,220,201)
def nodes(x,n):
    u,w=np.polynomial.legendre.leggauss(n);u=(1+u)/2;w=w/2
    # fixed panels near both ends, then dyadic refinement at the angular singularity
    br=np.array([.0005*2.**i for i in range(12)])
    b=np.r_[0.,pi/2,br,pi/2-br,x,x*(1-2.**(-np.arange(1,13))),x*(1+2.**(-np.arange(1,13)))]
    a=np.unique(b[(b>=0)&(b<=pi/2)])
    ends=a[1:,None];starts=a[:-1,None];d=ends-starts
    t=np.where(starts==x,u**3,np.where(ends==x,1-u**3,u))
    w=np.where((starts==x)|(ends==x),3*u*u,1)*w
    return (starts+d*t).ravel(),(d*w).ravel()
def potential(x,K,n=12,nphi=256):
    t,w=nodes(x,n);s=sin(t);c=cos(t)
    u=sin((x+t)/2);v=cos((x-t)/2)
    # angular mean of cos(2 theta)/sin theta. Split off the two 1/chord singularities.
    sing=(ellipkm1(np.maximum((sin((x-t)/2)/u)**2,1e-40))/u+
          ellipkm1(np.maximum((cos((x+t)/2)/v)**2,1e-40))/v)/pi
    q=cos(x)*c[:,None]+sin(x)*s[:,None]*cos((np.arange(nphi//2)+.5)*2*pi/nphi)
    z=sqrt(np.maximum(0.,1-q*q))
    # (1-2z^2-sqrt(1+z))/z, rationalized
    f=sing+(-2*z-1/(1+sqrt(1+z))).mean(axis=1)
    r=tan(x);rp=tan(t)
    g=2/pi*ellipkm1(np.maximum(((r-rp)/(r+rp))**2,1e-40))/(r+rp)
    Q=np.r_[s,tan(t)].reshape(2,-1)
    a=exp(-Q[:,None,:]*np.atleast_1d(K)[None,:,None])
    # a uniform great disk has constant potential, remove it in the force
    b=a.copy();b[0]-=exp(-np.atleast_1d(K))[:,None]
    w=w*s
    return np.array([b@(w*f),a@(w*g),a@w])
def direct(x,k,n=12,nphi=256,dh=1e-4):
    d=min(.02*x,dh)
    l=potential(x-d,k,n,nphi);h=potential(x+d,k,n,nphi)
    return -tan(x)*(h[:2]-l[:2])/np.array([2*d,tan(x+d)-tan(x-d)])[:,None,None]/((h[2]+l[2])/2)
def make():
    with threadpool_limits(limits=1):
        t=np.stack([direct(arctan(r),K) for r in X],axis=-1)
        def val(d):
            f,_,s=potential(pi/2-d,K)
            return f/s
        zero=val(0)
        def curv(d):return 2*(val(d)-zero)/d**2
        C=(4*curv(.005)-curv(.01))/3
        print('grid',t.shape,'C range',C.min(),C.max())
        np.savez('grid.npz',t=t,C=C,K=K,X=X)
        for k,r in [(1.,2.),(6.,.6),(.7,5.),(24.,.3),(12,2.5)]:
            actual=direct(arctan(r),[k],20,768,5e-5)[:,:,0]
            fit=np.array([[RectBivariateSpline(log(K),log(X),z).ev(log(k),log(r)) for z in q] for q in t])
            print('off-grid',k,r,'max abs err on four speeds squared',np.max(abs(fit-actual)))
            assert np.max(abs(fit-actual))<.001
if __name__=='__main__':make()
