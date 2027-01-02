"""Independent tests of the proposed cubic positivity and clock identities.
Run python -I -B check_clock.py. Requires only NumPy.
"""
import numpy as np
from numpy.linalg import det, norm, eigvalsh
rng=np.random.default_rng(1524007)
J=np.diag([1.,1.,-1.])
I=np.eye(3)
sig=np.array([[[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]])
errs={}
def check(name,r,tol=1e-9):
    n,mx=errs.get(name,(0,0.))
    e=np.max(np.abs(r))
    assert e<tol,(name,e)
    errs[name]=(n+1,max(mx,e))
def rand(*sizes): return rng.normal(size=sizes)+1j*rng.normal(size=sizes)
def unit(z): return z/norm(z,axis=-1,keepdims=True)
def ray(b):
    t=unit(rand(2))*np.sinh(b)
    return np.r_[t,np.cosh(b)]
def clock(t): return (I+3*np.outer(t,t.conj())@J)/2
def decompose(Y,r):
    v,Q=np.linalg.eigh(Y)
    W=Q[:,-r:]*np.sqrt(v[-r:])
    _,U=np.linalg.eigh(W.conj().T@J@W)
    m=np.arange(r)
    F=np.exp(2j*np.pi*np.outer(m,m)/r)/np.sqrt(r)
    cols=W@U@F
    check("Fourier decomposition",cols@cols.conj().T-Y)
    check("null columns",np.diag(cols.conj().T@J@cols))
def population(z,w):
    Z=np.c_[z,np.ones(len(w))]
    return ((Z.T*w)@Z.conj())@J
def Hess(X,H):
    K=np.linalg.solve(X,H)
    return np.trace(K@K)
def comm(z): return np.outer(z,z.conj())
for _ in range(80):
    z=unit(rand(7,2)); w=rng.random(7);w/=w.sum()
    X=population(z,w)
    b=w@z
    A=(z.T*w)@z.conj()
    r=np.einsum('ijk,kj->i',sig,A).real
    R=np.einsum('i,ijk->jk',r,sig)
    check("Schur determinant",-det(X)-det(A-comm(b)))
    check("mixed term",-4*det(X)-(1-r@r-2*norm(b)**2+2*np.vdot(b,R@b)))
    for rank in [1,2,3]:
        decompose(population(z[:rank],w[:rank])@J,rank)
    z2=np.concatenate([z,-z]); w2=np.tile(w,2)/2
    X2=population(z2,w2)
    D=det(X2)
    check("balanced purity",-4*D-2*(1-np.trace(A@A)))
    check("reference projector",(X2@X2-X2-D*I)/(2-D)-np.diag([0,0,1]))
    s=rng.uniform()
    U=np.linalg.qr(rand(2,2))[0]
    X3=population(np.vstack([U,-U]),np.tile([1+s,1-s],2)/4)
    check("marker length",-4*det(X3)-(1-s*s))
    T=ray(rng.uniform(0.,1.5)); S=ray(rng.uniform(0.,1.5))
    XT=clock(T); XS=clock(S)
    check("determinant of clock",det(XT)+.25)
    h=abs(np.vdot(T,J@S))
    KL=4*np.log(h)
    check("Bregman and KL",np.trace(np.linalg.solve(XT,XS))-3-4.5*np.expm1(KL/2))
    dT=rand(3);dT+=T*np.vdot(T,J@dT)
    dX=1.5*(np.outer(dT,T.conj())+np.outer(T,dT.conj()))@J
    check("ambient Hessian on clock orbit",Hess(XT,dX)-9*np.vdot(dT,J@dT))
    dY=np.zeros((3,3),complex)
    dY[:2,:2]=R/2;dY[:2,2]=b;dY[2,:2]=b.conj()
    check("normalized tangent Hessian",Hess(clock(np.array([0.,0.,1.])),dY@J)-2*r@r-4*norm(b)**2)
for k,(n,e) in errs.items():print('%-38s trials=%3d max error %.3g'%(k,n,e))
print('PASS',len(errs),'groups,',sum(n for n,_ in errs.values()),'comparisons')
