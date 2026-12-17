"""Tests for the local paired electroweak proposal. Python 3 + NumPy.
All random parameters are numerical controls. No external data needed.
"""
import numpy as np
from fractions import Fraction as F
rng=np.random.default_rng(678487)
I=np.eye(2,dtype=complex)
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
adj=lambda x:x.conj().T
sq=lambda x:np.vdot(x,x).real
def near(x,y):
    np.testing.assert_allclose(x,y,atol=2.e-11,rtol=1.e-11)
def cmat():
    return rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
def unitary():
    return np.linalg.qr(cmat())[0]
def mass(g,gp,v,N,K):
    # direct Gram matrix of generators acting on each doublet
    G=np.array([*(g*sig/2),-gp*I/2])
    T=G@(v*N/np.sqrt(2))
    return 2*np.array([[np.trace(K@adj(a)@b).real for b in T] for a in T])
def checks():
    for k in range(360):
        g,gp,v=rng.uniform(.1,1.8,3)
        e=g*gp/np.hypot(g,gp)
        N=unitary()
        p=rng.random()
        overlap=(1. if k%3==0 else rng.random())*np.exp(2j*np.pi*rng.random())
        z=np.sqrt(p*(1-p))*overlap
        K=np.array([[p,z],[z.conjugate(),1-p]])
        rho=N@K@adj(N)
        r=np.trace(sig@rho,axis1=1,axis2=2).real
        S=2*K-I
        rr=r@r
        near(S@S,rr*I)
        near(1-rr,4*p*(1-p)*(1-abs(overlap)**2))
        near(1-rr,2*(1-np.trace(K@K)))
        M=mass(g,gp,v,N,K)
        formula=np.diag([g*g]*3+[gp*gp])
        formula[3,:3]=formula[:3,3]=-g*gp*r
        near(M,v*v/4*formula)
        gap=np.hypot(g**2-gp**2,2*g*gp*np.sqrt(rr))
        neutral=v*v/8*np.array([g*g+gp*gp-gap,g*g+gp*gp+gap])
        near(neutral.prod(),v**4*g*g*gp*gp/16*(1-rr))
        near(np.linalg.eigvalsh(M),np.sort([*(neutral),v*v*g*g/4,v*v*g*g/4]))
        if k%3==0:
            photon=e*np.r_[r/g,1/gp]
            near(M@photon,0)
            near(photon@photon,1)
            Q=(r@sig.reshape(3,4)).reshape(2,2)/2-I/2
            near(Q,rho-I)
            near(Q@rho,0)
            near(np.linalg.eigvalsh(Q),[-1,0])
            near(mass(g,gp,v,N,I-K)@np.r_[-photon[:3],photon[3]],0)
        # Low-energy commuting background, independently projected onto the two rows.
        for i in [0,1]:
            P=np.outer(N[:,i],N[:,i].conj())
            m=np.trace(sig@P,axis1=1,axis2=2).real
            Q=P-I
            near(Q@N[:,i],0)
            near(Q@N[:,1-i],-N[:,1-i])
            near((np.einsum('i,ijk->jk',m,sig)-I)/2,Q)
            near(np.linalg.eigvalsh(mass(g,gp,v,N,np.diag(I[i]))),
                 [0,g*g*v*v/4,g*g*v*v/4,(g*g+gp*gp)*v*v/4])
        a,b=rng.normal(size=2)
        sw,cw=e/g,e/gp
        W,B=sw*(a-b),cw*(a+b)
        near(g*W*sig[2]/2-gp*B*I/2,-e*np.diag([b,a]))
        near(sw*W+cw*B,a+(cw**2-sw**2)*b)
        near(cw*W-sw*B,-2*sw*cw*b)
        d=rng.normal(size=4)
        curv=(g*np.einsum('i,ijk->jk',d[:3],sig)-gp*d[3]*I)/2
        near(sq(curv-I*np.trace(curv)/2)/(2*g*g)+abs(np.trace(curv))**2/(4*gp*gp),d@d/4)
        # exact auxiliary closure, including nonorthogonal Phi
        Phi=cmat()
        M2=rng.uniform(.3,2)
        kap=rng.normal()+1j*rng.normal()
        X0=kap*Phi@S/M2
        X=cmat()
        def response(Y):
            return M2*sq(Y)-2*np.vdot(Y,kap*Phi@S).real
        near(response(X0),-abs(kap)**2/M2*rr*sq(Phi))
        near(response(X0+X)-response(X0),M2*sq(X))
        # spectator norm elimination near a broken minimum
        l,beta=rng.uniform(.05,2,2)
        s0=v*v/2
        h=s0*rng.uniform(-.95,.95)
        t=-(l-beta)*h/(l+beta)
        near(l*(h+t)**2+beta*(h-t)**2,4*l*beta*h*h/(l+beta))
        assert s0+t>0
    print('360 complex comparisons, 720 pure branches, neutral masses, normalization and scalar reductions passed.')
    # For one family including a neutral singlet, all right fields counted left-conjugated.
    Y=[(6,F(1,6)),(3,F(-2,3)),(3,F(1,3)),(2,F(-1,2)),(1,F(1)),(1,F(0))]
    for power in [1,3]:
        assert sum(n*y**power for n,y in Y)==0
    assert 3*F(1,6)+F(-1,2)==0 and 2*F(1,6)-F(2,3)+F(1,3)==0
    assert (3+1)%2==0
    print('One-family local anomaly sums and even doublet count passed.')
    # Noncommuting row generators and the unbroken generator of a conjugate doublet
    E=np.array([[0,1],[0,0]],complex)
    for sign in [1,-1]:
        Q=(sign*sig[2]-I)/2
        near(Q@E-E@Q,sign*E)
        near((sign*sig[2]+I)@I[(1+sign)//2],0)
    # Test the ordinary orbit followed by averaging versus adding constraints.
    g,gp,v=.65,.36,1.
    M1,M2=[mass(g,gp,v,I,np.diag(k)) for k in I]
    near(np.linalg.eigvalsh(M1)[0],0)
    near(np.linalg.eigvalsh(M2)[0],0)
    assert np.linalg.eigvalsh((M1+M2)/2)[0]>0
    s=.23129
    print("Illustrative alternative photon weights A and Z:",(1-2*s)**2,4*s*(1-s))
    # At fixed S a positive entropy coefficient destabilizes the pure endpoint.
    q=1.e-8
    cost=4*q*(1-q)
    entropy=-(q*np.log(q)+(1-q)*np.log1p(-q))
    assert cost-.25*entropy<0
    print('Alternative photons, charged generators and entropy control passed.')

def higgs_test():
    # Matrix [[0,a],[b,Lambda]], only a depends on the observed Higgs.
    for i in range(200):
        a,b,L=rng.uniform(.1,1.5,3)
        U,m,Vh=np.linalg.svd([[0.,a],[b,L]])
        pl=U[1,1]**2
        pr=Vh[1,1]**2
        near((a*a-m[1]**2)/(m[0]**2-m[1]**2),pl)
        near((U.T@np.array([[0.,a],[0.,0.]])@Vh.T)[1,1]/m[1],1-pl)
        near((U.T@np.array([[0.,a],[b,0.]])@Vh.T)[1,1]/m[1],2-pl-pr)
    t=1.8215371347745384e-5
    for i,label in enumerate(['tau','e','mu']):
        angle=2/9+i*2*np.pi/3
        a,b=np.sqrt(t)*(1+np.cos(angle+np.array([1,-1])*np.pi/4))
        U,m,Vh=np.linalg.svd([[0.,a],[b,1.]])
        pl=U[1,1]**2
        pr=Vh[1,1]**2
        near(U[0,1]**2,1-pl)
        print(label,'Higgs modifiers (first, second, both)',1-pl,1-pr,2-pl-pr)
    print('200 exact mass-basis Higgs-vertex comparisons passed.')


def neutral_current_tests():
    for _ in range(200):
        g,gp,v=rng.uniform(.1,1.6,3)
        gz=np.hypot(g,gp)
        e=g*gp/gz
        s,c=gp/gz,g/gz
        N=unitary()
        n,w=N.T
        q1,q2=-np.outer(w,w.conj()),-np.outer(n,n.conj())
        keys=N.T
        for i,phi in enumerate(keys*v/np.sqrt(2)):
            for j,q in enumerate([q1,q2]):
                D=-1j*e*q@phi
                J=1j*(np.vdot(phi,D)-np.vdot(D,phi))
                near(J,0 if i==j else -e*v*v)
        m=np.trace(sig@np.outer(n,n.conj()),axis1=1,axis2=2).real
        W=rng.normal(size=3)
        B=rng.normal()
        U=(g*np.einsum('i,ijk->jk',W,sig)-gp*B*I)/2
        phi=v*n/np.sqrt(2)
        D=-1j*U@phi
        near(1j*(np.vdot(phi,D)-np.vdot(D,phi)),v*v/2*(g*m@W-gp*B))
        near(sq(U@n),(gz**2*(c*m@W-s*B)**2+g*g*(W@W-(m@W)**2))/4)
        # Gauge-invariant current under a local unitary change of basis.
        V=unitary()
        K=cmat()
        dV=(K-adj(K))@V
        Ut=V@U@adj(V)-1j*dV@adj(V)
        near(dV@phi-1j*Ut@V@phi,V@D)
        m2=rng.normal(size=3)
        m2/=np.linalg.norm(m2)
        near(np.r_[c*m2,-s]@np.r_[s*m,c],-s*c*(1-m2@m))
        # Compare the field of an ordinary probe in a second vacuum.
        u=m@m2
        wg,ww,wz=(s*c*(1-u))**2,c*c*(1-u*u),(s*s+c*c*u)**2
        near(wg+ww+wz,1)
        z0=np.r_[c*m,-s]
        M2=mass(g,gp,v,I,(I+np.einsum('i,ijk->jk',m2,sig))/2)
        lam,T=np.linalg.eigh(M2)
        near((z0@T)**2@np.array([[1,0,0],[0,1,0],[0,1,0],[0,0,1]]),[wg,ww,wz])
        length=rng.uniform(.1,7)
        near((z0@T)**2@np.exp(-length*np.sqrt(np.maximum(lam,0)*(lam>1.e-12))),
             wg+ww*np.exp(-length*v*g/2)+wz*np.exp(-length*v*gz/2))
        # Integrability on a mixed slot for real local curvature components.
        c1,c2=unitary()[:,0]
        f1,f2=rng.normal(size=2)
        F=e*(q1*f1+q2*f2)
        near(sq(F@(c1*n+c2*w)),e**2*(abs(c1*f2)**2+abs(c2*f1)**2))
        near((q1*f1)@n,0)
        near((q2*f2)@w,0)
        # variational filter on canonically normalized physical amplitudes
        M=mass(g,gp,v,N,np.diag([1.,0.]))
        photon=np.r_[s*m,c]
        Z=np.r_[c*m,-s]
        t=rng.uniform(.1,10)
        R=np.linalg.inv(np.eye(4)+t*M)
        near(R@photon,photon)
        near(R@Z,Z/(1+t*v**2*gz**2/4))
        # Integrating out the heavy channel preserves the response to a metric parameter.
        a,b,j,k=rng.uniform(.1,1.6,4)
        Z0=j/a
        near(.5*b*Z0**2-k*Z0,.5*j**2*b/a**2-j*k/a)
    print('200 covariant currents, tilted propagators, curvature, cross readings, conditioning and stationary variation tests passed.')

def local_response():
    # Radial weight of the static propagator after x=m*d/xi.
    # Gauss-Laguerre integrates exp(-x) times the residual function.
    x,w=np.polynomial.laguerre.laggauss(48)
    for xi in [1.,.7,.3,.1,1.e-2,1.e-6]:
        for m in [.8,1.5,3.]:
            d=x*xi/m
            radial=(d/xi**2)*(xi/m)
            near(w@radial,1/m**2)
            near((w@(radial*d**2))/(w@radial),6*(xi/m)**2)
            for p in [0.,.05,.2,.4]:
                near(w@(radial*np.sinc(p*d/np.pi)),1/(m*m+xi*xi*p*p))
    # With no kinetic term, the response is independent of momentum.
    for m in [.8,1.5,3.]:
        q=np.arange(0.,10.)
        near(1/(m**2+0*q*q),np.ones_like(q)/m**2)
    print("Static normalization, second moments and 72 radial Fourier comparisons passed.")

if __name__=='__main__':
    assert __debug__
    checks()
    higgs_test()
    neutral_current_tests()
    local_response()

