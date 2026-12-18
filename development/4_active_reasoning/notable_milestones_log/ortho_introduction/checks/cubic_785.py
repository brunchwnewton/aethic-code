"""Entry 785. Run in the checks directory with Python, SymPy, NumPy and SciPy.
Independent checks of the cubic, curvature, projected connection and spectra.
"""
from itertools import combinations
import sympy as sy
from sympy import Matrix, Rational as R
from invariants import Jet
from engine import jetmat, curvature, block
import numpy as np
from numpy import pi, sin, cos, sqrt
from scipy.optimize import brentq
if not __debug__:raise RuntimeError('Use assertions')
point=[(R(3,5),R(4,5)),(R(7,24),R(25,24)),(R(5,13),R(12,13)),(R(3,4),R(5,4))]
def geom(pt=point,contrast=R(5,4)):
    def pair(i,s,c):
        b=1 if i%2 else -1
        assert c*c-b*s*s==1
        return Jet({():s,(i,):c,(i,i):b*s/2}), Jet({():c,(i,):b*s,(i,i):b*c/2})
    (x,cx),(y,cy),(p,cp),(v,cv)=[pair(i,*z) for i,z in enumerate(pt)]
    s,t,h,j=x*x,p*p,y*y,v*v
    S,T,U=s+h,t+j,j-h
    D=s+t-2*s*t-2*contrast*p*cp*x*(1-2*s)
    N,V=D+h,D+j
    A,B=block(s,h,U,N),block(t,j,-U,V)
    g=[r+[0]*4 for r in A]+[[0]*4+r for r in B]
    # B's dy coefficient has opposite sign and its angular square uses -U
    coords=[None,0,1,None,None,2,3,None]
    G,d,dd=jetmat(g,coords)
    inv=G.inv()
    def first(d,i):
        return Matrix(8,8,lambda a,c:(d[i][a,c]+d[c][a,i]-d[a][i,c])/2)
    gam=[inv*first(d,i) for i in range(8)]
    def dg(i,k):return inv*(first(dd[i],k)-d[i]*gam[k])
    def riem(i,k):return dg(i,k)-dg(k,i)+gam[i]*gam[k]-gam[k]*gam[i]
    ij=list(combinations(range(8),2))
    rr=[riem(i,k) for i,k in ij]
    rm=[G*m for m in rr]
    assert all(m==-m.T for m in rm)
    Rm=Matrix(28,28,lambda a,b:rm[b][ij[a]])
    assert Rm==Rm.T
    def cur(i,j):
        if i==j:return sy.zeros(8)
        return rr[ij.index((i,j))] if i<j else -rr[ij.index((j,i))]
    assert Matrix(8,8,lambda i,j:sum(cur(a,j)[a,i] for a in range(8)))==curvature(G,d,dd)[0]
    prime=1009
    def val(q):return int(q.p)*pow(int(q.q),-1,prime)%prime
    red=Rm.applyfunc(val)
    # Determinant witness. Replace column (1,5) by the lowered bracket.
    A0,B0=cur(0,2),cur(0,3)
    bracket=G*(A0*B0-B0*A0)
    red[:,ij.index((1,5))]=Matrix([val(bracket[i,j]) for i,j in ij])
    det=int(red.det(method='domain-ge'))%prime
    print('Curvature plus bracket, determinant mod',prime,det)
    assert det==800
    # projected Levi-Civita connection of polar and azimuthal screen
    k=[1,0,0,h]
    om=[y*cy/S*((1-N/S)*k[i]+int(i==1)-(s+j)*int(i==3)) for i in range(4)]
    for i in range(8):
        check=(G[3,:]-h.val()*G[0,:]).dot(gam[i][:,2])/S.val()
        assert check==(om[i].val() if i<4 else 0)
    def cur4(potential):
        def diff(f,i):return Jet(0) if coords[i] is None else f.der(coords[i])
        F=[[diff(potential[j],i)-diff(potential[i],j) for j in range(4)] for i in range(4)]
        Z=[[Jet({():inv[i,j],(0,):-(inv*d[1]*inv)[i,j],(1,):-(inv*d[2]*inv)[i,j]}) for j in range(4)] for i in range(4)]
        density=[[S*sum(Z[i][a]*F[a][b]*Z[j][b] for a in range(4) for b in range(4)) for j in range(4)] for i in range(4)]
        return [sum(diff(density[i][j],i).val() for i in range(4))/S.val() for j in range(4)]
    em=[-x*p*cx*k[i]/S for i in range(4)]
    print("screen current",cur4(om))
    assert any(cur4(om)) and cur4(em)==[0]*4



def spectral():
    import record_running as rr
    from scipy.integrate import solve_ivp
    meas=np.array([1776.93,.51099895069,105.6583755])
    ratio=meas[1]/meas[2]
    def mass(ph,eps=0):
        th=ph+2*pi*np.arange(3)/3
        x=1+sqrt(2)*cos(th)
        Ap,Am=[1+cos(th+t) for t in (pi/4,-pi/4)]
        assert np.allclose(2*Ap*Am,x*x)
        y=2*x*x/(sqrt(1+eps*(Ap+Am)**2)+sqrt(1+eps*(Ap-Am)**2))
        if eps>1e-10:
            for a,b,m in zip(Ap,Am,y):
                M=np.array([[0,sqrt(eps)*a],[sqrt(eps)*b,1]])
                np.testing.assert_allclose(m,2*np.linalg.svd(M,compute_uv=False)[1]/eps,rtol=1.e-8,atol=1.e-14)
        return y
    def rat(ph,eps=0):
        _,e,m=mass(ph,eps)
        return e/m
    ph=2/9
    eps=brentq(lambda e:rat(ph,e)-ratio,0,.01,xtol=1.e-16)
    k=meas[1]/mass(ph,eps)[1]
    gap=2*k/eps
    mfit=k*mass(ph,eps)
    print('epsilon, k, gap MeV, tau',eps,k,gap,mfit[0])
    def inverse(m):
        return m.sum()/sqrt(m).sum()**2,np.angle(sqrt(m)@np.exp(-2j*pi*np.arange(3)/3))
    print('ideal x',sqrt(mass(ph)), 'light fraction',mass(ph)[1]/6)
    print('K, delta from fit and measured',inverse(mfit),inverse(meas))
    target=.23122
    vis=3*target/(1-target)
    print('weak visibility and predicted flavor phase and ratio',vis,vis*ph,rat(vis*ph),ratio)
    r2=brentq(lambda u:rat(ph*u)-ratio,.99,1,xtol=5.e-16)
    print('visibility floor',r2,1-r2,'weak x',r2/(3+r2))
    for loop in [1,2]:
        at=rr.runner(loop)
        mq=rr.quarter(at)
        sol=solve_ivp(rr.beta,[0,np.log(gap/1000/rr.START)],rr.REFERENCE,args=(loop,),method='DOP853',rtol=3e-13,atol=1e-14)
        assert sol.success
        x=rr.weak(sol.y[:,-1])
        print(loop,'loop gauge crossing GeV, x at gap, required visibility, mismatch ΔY-3ΔW',mq,x,3*x/(1-x),1/sol.y[0,-1]**2-3/sol.y[1,-1]**2)
    def phi(k):return abs((k*ph+pi/3)%(2*pi/3)-pi/3)
    def score(k):
        y=mass(phi(k))
        return y.min()/y.sum()
    S1=score(1)
    candidates=[n for n in range(2,500) if phi(n)<pi/12 and score(n)<S1]
    n=candidates[0]
    bound=(S1-score(n))/(n-1)
    top=max([((S1-score(l))/(l-1),l) for l in candidates])
    print('k, delta, score, critical cost',n,phi(n),score(n),bound,top)
    print('competitors',[(n,phi(n),score(n)) for n in candidates[:4]])
    assert S1/499<top[0]
    print('cutoff',1+S1/top[0])
    # Coherence, maximum and the qubit design
    def coh(r):return np.linalg.norm(r-np.diag(np.diag(r)))**2
    pauli=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    for v in (1.,.4,0.):
        lines=[(np.eye(2)+s*v*a)/2 for a in pauli for s in [-1,1]]
        assert abs(np.mean(list(map(coh,lines)))-v*v/3)<1.e-14
        r=(1-v)*np.eye(3)/3+v*np.ones((3,3))/3
        assert abs(coh(r)-2*v*v/3)<1.e-14
    Y=np.diag([-.5,-.5,1.]);T=np.diag([.5,-.5,0])
    assert np.trace(Y@Y)==3*np.trace(T@T)
    assert np.allclose(Y+T,np.diag([0,-1,1]))



def cubic_checks():
    a,b,d,f,u,v,r,s,t,xi=sy.symbols('a b d f u v r s t xi',real=True)
    ii=sy.I
    w=u+ii*v
    z=r-ii*s
    L=Matrix([[a+ii*b,z,d],[w,-2*a,z.conjugate()],[f,w.conjugate(),a-ii*b]])
    J=Matrix([[0,0,1],[0,1,0],[1,0,0]])
    G=3*a*a-b*b+2*u*r+2*v*s+d*f
    C=L.det().expand()
    assert L.H*J==J*L and L.trace()==0
    assert ((t*sy.eye(3)+L).det()-t**3+t*G-C).expand()==0
    assert ((t*sy.eye(3)+L)**3).trace().expand()==(3*t**3+6*t*G+3*C).expand()
    L2=L.subs({r:r+xi*u,s:s+xi*v})
    assert ((L2*L2).trace()/2-G-2*xi*(u*u+v*v)).expand()==0
    assert (L2.det()-C-xi*(L**2*(L2-L).diff(xi)).trace()-xi**2*f*(u*u+v*v)).expand()==0
    # Test the actual input coframe and the derivative of the screen connection.
    rng=np.random.default_rng(785)
    for _ in range(120):
        sig,al,y,eta,l=rng.uniform([.1,.1,-.3,.45,.25],[3.,1.4,.3,1.,2.])
        h,j,ss,tt=np.sinh(y)**2,np.sinh(eta)**2,sin(sig)**2,sin(al)**2
        S,T,U=ss+h,tt+j,j-h
        tau,dx,dy,dp,ttau,da,de,dt=rng.normal(size=8)
        k=tau+h*dp;kt=ttau+j*dt
        u0,v0=k/sqrt(S),kt/sqrt(T)
        cp=sin(2*al)*sin(sig)*cos(2*sig)
        h1=np.sinh(2*y)
        def D(l):return ss+tt-2*ss*tt-(2*l-1)*cp
        def om(l):return h1/(2*S)*((1-(D(l)+h)/S)*k+dx-(ss+j)*dp)
        Ae=sin(sig)*sin(al)*cos(sig)*k/S
        np.testing.assert_allclose(om(l+1)-om(l),2*h1*cos(al)*cos(2*sig)/(S*cos(sig))*Ae,atol=2.e-12)
        V,N=D(l)+j,D(l)+h
        w0=u0+1j*v0
        z0=sqrt(S)*dx-V*u0/2-1j*(sqrt(T)*da-N*v0/2)
        p=sqrt(S/U)*dy;q=sqrt(T/U)*de
        m=sqrt(S*U)*(dp-k/S);n=sqrt(T*U)*(dt-kt/T)
        A=p/sqrt(3)
        H=np.array([[A+1j*q,z0,m+n],[w0,-2*A,z0.conjugate()],[m-n,w0.conjugate(),A-1j*q]])
        g=2*k*dx-V*k*k/S+S*(dy*dy/U+U*(dp-k/S)**2)+2*kt*da-N*kt*kt/T-T*(de*de/U+U*(dt-kt/T)**2)
        np.testing.assert_allclose(np.trace(H@H)/2,g,atol=1.e-11)
    for ph in np.linspace(-pi,pi,120):
        A=-cos(ph)/sqrt(2);m=sqrt(1.5)*sin(ph)
        B=np.array([[A,0,m],[0,-2*A,0],[m,0,A]])
        x=1+sqrt(2)*cos(ph+2*pi*np.arange(3)/3)
        np.testing.assert_allclose(np.linalg.eigvalsh(np.eye(3)+B),sorted(x),atol=3.e-15)
        np.testing.assert_allclose(np.linalg.det(B),cos(3*ph)/sqrt(2),atol=2.e-15)
        np.testing.assert_allclose(np.trace(B@B),3.)
    print('Cubic polynomial, weight shift, 120 screen spectra and 120 P1 frames passed.')
if __name__=='__main__':
    cubic_checks()
    geom()
    spectral()


def references():
    from scipy.optimize import minimize_scalar
    for t in [.05,.25,.5,.9,.97]:
        for j in [.01,.25,.8]:
            def req(x):
                return (j+t+(1-2*t)*x**2)/(2*sqrt(t*(1-t))*x*(2*x*x-1))
            xs=np.linspace(1/sqrt(2)+1e-5,1.,101)
            assert np.all(np.diff(req(xs))<0)
            np.testing.assert_allclose(req(1.),(1-t+j)/(2*sqrt(t*(1-t))))
            if t==.5 and j==.25:
                pos=minimize_scalar(lambda x:-req(x),bounds=(1.e-6,.707),method='bounded')
                np.testing.assert_allclose([pos.fun,req(1.)],[9*sqrt(6)/8,.75])
    for sig in np.linspace(.1,pi-.1,13):
        for al in [.4,.7,1.1]:
            def D(l,t):
                return sin(sig)**2+sin(t)**2*cos(2*sig)-(2*l-1)*sin(2*t)*sin(sig)*cos(2*sig)
            for l in [-.4,.2,.5,1,1.2]:
                np.testing.assert_allclose(D(l,al),l*D(1,al)+(1-l)*D(0,al),atol=2.e-15)
                np.testing.assert_allclose(D(l,al),D(1-l,pi-al),atol=2.e-15)
    print('Signed thresholds, reflection and reference interpolation passed.')
def spires():
    N=12
    # Rows of F are conditional on initial label 0, columns are final labels.
    # Joint departures on one edge start at the pair (0,0).
    e=np.eye(N)[0];u=np.ones(N)/N
    joint=(np.outer(e,u)+np.outer(u,e))/2
    row=joint[0]/joint[0].sum()
    T=np.array([np.roll(row,i) for i in range(N)])
    r=1/(N+1)
    a=2*pi*np.arange(N)/N
    z=np.exp(1j*a)
    w=cos(a+.27)/sqrt(2)
    np.testing.assert_allclose([w.mean(),(w*w).mean()],[0,.25],atol=1.e-14)
    beta=a/3;theta=beta+2/9
    np.testing.assert_allclose(cos(3*(theta-beta)),cos(2/3))
    for L in range(1,13):
        A=np.linalg.matrix_power(T,L)
        np.testing.assert_allclose(A@z,r**L*z,atol=1.e-14)
        np.testing.assert_allclose(A.diagonal(),(1+(N-1)*r**L)/N)
        if L==4:
            info=np.sum(A*np.log(A*N))/N
            np.testing.assert_allclose(info,6.741634e-9,rtol=1e-6)
            print('4-link success and mutual information',A[0,0],info)
    W=[]
    for k in (1,20,86):
        delta=abs((k*2/9+pi/3)%(2*pi/3)-pi/3)
        t,e,m=(1+sqrt(2)*cos(delta+np.arange(3)*2*pi/3))**2
        W.append(np.exp(-e/.1)-np.exp(-m/.1))
    assert W[0]<W[1]<W[2]
    print('Detector weights',W)
if __name__=='__main__':
    references()
    spires()


def coherent():
    rng=np.random.default_rng(787)
    Z=np.kron(np.diag([1.,-1.]),np.eye(2))
    for w in np.linspace(1.,5.,81):
        r=1/(2*w-1)
        y=rng.uniform(-1,1)*sqrt(1-r*r)
        rho=np.array([[1+r,1j*y],[-1j*y,1-r]])/2
        e,V=np.linalg.eigh(rho)
        pure=(V@np.diag(sqrt(e.clip(min=0)))).ravel()
        final=Z@pure
        m,b=rng.normal(size=2)
        H=m*np.eye(4)+b*Z
        weak=np.vdot(final,H@pure)/np.vdot(final,pure)
        np.testing.assert_allclose(weak,w*(m+b)+(1-w)*(m-b),atol=1e-12)
        for eps in (0.,.1,1.,3.):
            amp=np.vdot(final,np.exp(-1j*eps*H.diagonal())*pure)
            np.testing.assert_allclose(amp,np.exp(-1j*eps*m)*(r*cos(eps*b)-1j*sin(eps*b)),atol=1e-12)
            np.testing.assert_allclose(abs(amp)**2,r*r+(1-r*r)*sin(eps*b)**2,atol=1e-12)
    print('81 channel pairs, reciprocal contrast and 324 finite-probe comparisons passed.')
if __name__=='__main__':coherent()

