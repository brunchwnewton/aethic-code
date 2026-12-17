"""Checks for Law I with several centrades. Python 3, NumPy, SciPy, SymPy."""
import numpy as np
from numpy.testing import assert_allclose as close
from scipy.integrate import quad
import sympy as sy
from itertools import product

def F(c):
    return (2*c*c-1)/np.sqrt(1-c*c)

def avg(chi,d):
    D,E=np.cos(chi)*np.cos(d),np.sin(chi)*np.sin(d)
    return quad(lambda t:F(D+t*E),-1,1,epsabs=2.e-12,epsrel=2.e-12)[0]/2

def checks():
    rng=np.random.default_rng(540557)
    x=sy.symbols('x',real=True)
    f=(2*x**2-1)/sy.sqrt(1-x*x)
    close_0=lambda v:sy.simplify(v)==0
    assert close_0((1-x*x)*sy.diff(f,x,2)-3*x*sy.diff(f,x)+3*f)
    assert close_0(sy.diff(f,x)-x*(3-2*x**2)/(1-x*x)**sy.Rational(3,2))
    assert close_0((1-x*x)*(-x*sy.diff(f,x)+f)+1/sy.sqrt(1-x*x))
    # derivative jump at d is -1/sin^2 d
    d=sy.symbols('d',positive=True)
    fd=sy.cos(2*d)/sy.sin(d)
    assert sy.trigsimp((sy.cos(d)*sy.diff(fd,d)+sy.sin(d)*fd)*sy.sin(d)**2+1)==0
    for _ in range(220):
        a,b=rng.uniform(-1.2,1.2,2)
        phi=rng.uniform(-3.1,3.1)
        z=np.cos(phi+1j*(a-b))
        for m in [z,-z]:
            close(abs(abs(1+m)-abs(1-m))/2,abs(np.cos(phi)),atol=1.e-14)
            close((abs(1+m)+abs(1-m))/2,np.cosh(a-b))
        # Hyperbolic axis distance and minimum over H, at an axial K
        # and at an off-axis K. a-b is the signed relative clock.
        gamma=phi+1j*(a-b)
        g=np.diag([np.exp(1j*gamma),np.exp(-1j*gamma)])
        close(np.trace(g)/2,z)
        T=rng.uniform(.1,1.7)
        K=np.array([[np.cosh(T),np.sinh(T)],[np.sinh(T),np.cosh(T)]])
        C=np.trace(np.linalg.solve(K,g@K@g.conj().T)).real/2
        close(C,np.cosh(2*(a-b))*np.cosh(T)**2-np.cos(2*phi)*np.sinh(T)**2)
        w1,w2=rng.uniform(.1,2,2)
        def cost(H):
            S=w1*H+w2*g@H@g.conj().T
            return (np.sqrt(np.linalg.det(S).real)-w1-w2)/2
        predicted=(np.sqrt(w1*w1+w2*w2+2*w1*w2*np.cosh(2*(a-b)))-w1-w2)/2
        close(cost(np.eye(2)),predicted,atol=1.e-13)
        assert cost(K)>predicted-1.e-13
    print("220 complex pair inversions, axial minima, translations and twists checked")
    # Rank reduction from adding more simultaneously real anchors.
    I=np.eye(3)
    R1=np.diag([1,-1,-1])
    R2=np.diag([-1,1,-1])
    assert [3-np.linalg.matrix_rank(np.vstack([r-I for r in rs])) for rs in [[I],[I,R1],[I,R1,R2]]]==[3,1,0]
    print("Coincident, one-axis and two-axis common hard background dimensions 3, 1, 0")
    # The infimum of a parabolic displacement is zero although there is no fixed point.
    for a in [.1,1.,4.]:
        K=np.diag([np.exp(a),np.exp(-a)])
        P=np.array([[1.,1.],[0,1.]])
        close(np.trace(np.linalg.solve(K,P@K@P.T))/2,1+np.exp(-2*a)/2)

    for _ in range(200):
        chi,d=rng.uniform(.06,1.5,2)
        if abs(chi-d)<.015:
            d+=.03
        close(avg(chi,d),np.cos(min(chi,d))*F(np.cos(max(chi,d))),atol=2.e-11,rtol=0.)
    print("200 projective angular averages and the distributional jump passed")
    # Potential for two equal weights at projective distance pi/3.
    d=np.pi/3
    for chi in [1.28,1.4,1.56]:
        ratio=np.tan(chi)*(-(avg(chi+1.e-6,d)-avg(chi-1.e-6,d))/2.e-6)
        close(ratio,np.cos(d)*(1/np.sin(chi)+2*np.sin(chi)),rtol=1.e-7)
    print("d = pi/3, equal masses. Exterior plateau in units GM/ell",3*(1+np.cos(d)))
    # Smooth mixed derivative in the Einstein constraint about the unit sphere.
    s,t,u,v,w,Du,Dv,Dw,R,T=sy.symbols('s t u v w Du Dv Dw R T')
    psi=1+s*u+t*v+s*t*w
    lhs=-8*(s*Du+t*Dv+s*t*Dw)+6*psi-6*psi**5-(s*R+t*T)/psi
    at=lambda expr:expr.subs({s:0,t:0})
    assert close_0(at(sy.diff(lhs,s))+8*(Du+3*u)+R)
    assert close_0(at(sy.diff(lhs,t))+8*(Dv+3*v)+T)
    assert close_0(at(sy.diff(lhs,t,s))+8*(Dw+3*w)+120*u*v-R*v-T*u)
    # Constant source control, sets A_i=16 pi G rho_i/ell in scaled units.
    # At A1=A2=1, u=v=-1/24 gives w=-7/576.
    w0=sy.simplify(-(120*sy.Rational(1,24)**2+sy.Rational(1,12))/24)
    assert w0==-sy.Rational(7,576)
    print("Einstein constraint first and mixed second terms passed, uniform w12 =",w0)
    for N in range(1,9):
        for _ in range(15):
            inertia=np.exp(rng.normal(size=N))
            D=np.diag(inertia)
            Q=D-np.outer(inertia,inertia)/sum(inertia)
            assert np.linalg.matrix_rank(Q,tol=1.e-10)==N-1
            close(Q@np.ones(N),0,atol=1.e-13)
            path=rng.normal(size=(5,N))
            path[1]=path[0]+1.7
            d=path[:,None,:]-path[None,:,:]
            Gamma=np.exp(-np.einsum('abi,ij,abj->ab',d,Q,d)/8)
            assert np.linalg.eigvalsh(Gamma).min()>-1.e-12
            close(Gamma[0],Gamma[1],atol=1e-14)
            if N==1:close(Gamma,1.)
            h=path[0]
            close(h@Q@h,sum(inertia*(h-(h@inertia)/sum(inertia))**2),atol=2.e-13)
    print("120 shell, reference-rank and interference kernel checks passed")
    # Existential support versus independent witness and multiplicity.
    # A anchors H=K. B anchors H=K+1 on a hyperbolic axis in rapidities.
    grid=[-1,0,1]
    pairs=list(product(grid,repeat=2))
    A={(l,r) for l,r in pairs if l==r}
    B={(l,r) for l,r in pairs if l==r+1}
    assert (len(A),len(B),len(A&B))==(3,2,0)
    print('Finite constraint control: sizes 3, 2, common 0. All checks passed.')
if __name__=='__main__':
    assert __debug__
    checks()
