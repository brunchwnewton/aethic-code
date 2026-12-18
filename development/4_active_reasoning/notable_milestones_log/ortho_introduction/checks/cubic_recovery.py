"""Check the split cubic, its reconstructed metric, two charts and mass response."""
import sympy as s
import numpy as np
from itertools import combinations_with_replacement, combinations
if not __debug__:raise RuntimeError('Run with assertions enabled')
def algebra():
    a,b,d,f,x,y,r,t=v=s.symbols('a b d f x y r t',real=True)
    w=x+s.I*y;z=r-s.I*t
    L=s.Matrix([[a+s.I*b,z,d],[w,-2*a,s.conjugate(z)],[f,s.conjugate(w),a-s.I*b]])
    J=s.eye(3)[:,::-1]
    assert J*L==L.H*J
    Q=s.expand((L*L).trace()/2)
    G=s.hessian(Q,v)/2
    D=s.expand(L.det())
    # Orthogonal change from the null frame to the two positive axes and the negative one.
    M=s.Matrix([[1/s.sqrt(2),0,1/s.sqrt(2)],[0,1,0],[1/s.sqrt(2),0,-1/s.sqrt(2)]])
    assert M.T*J*M==s.diag(1,1,-1)
    m,n=(d+f)/2,(d-f)/2
    tau=(m-a)/2
    R=s.Matrix([[(3*a+m)/2,(z+w.conjugate())/s.sqrt(2)],[(z.conjugate()+w)/s.sqrt(2),-(3*a+m)/2]])
    c=s.Matrix([s.I*b-n,(w-z.conjugate())/s.sqrt(2)])
    B=(R+tau*s.eye(2)).row_join(c).col_join((-c.H).row_join(s.Matrix([[-2*tau]])))
    assert (M.T*L*M-B).expand()==s.zeros(3)
    rr=(R*R).trace()/2
    cc=(c.H*c)[0]
    assert (Q-3*tau**2-rr+cc).expand()==0
    assert (D+2*tau**3-2*tau*rr-tau*cc+(c.H*R*c)[0]).expand()==0
    assert (D-(L**3).trace()/3).expand()==0
    assert (L**3-Q*L-D*s.eye(3)).expand()==s.zeros(3)
    print('Matrix basis, trace cube, orientation term and characteristic identity passed.')
    H=s.hessian(D,v)
    detH=H.det(method="domain-ge")
    assert s.expand(detH+s.Rational(1024,3)*G.det()*Q*D**2)==0
    div,rem=s.div(s.expand(-3*detH/1024),D**2,*v)
    assert rem==0
    P=s.hessian(div,v)/2
    assert P==G.det()*G
    assert P.det()==G.det()**9
    grad=G.inv()*s.Matrix([D.diff(u) for u in v])
    assert s.expand((grad.T*G*grad)[0]-s.Rational(4,3)*Q**2)==0
    assert (G.inv()*H).trace()==0
    X=L**2-2*Q*s.eye(3)/3
    assert ((X*X).trace()/2-Q**2/3).expand()==0
    assert (X.det()-D**2+2*Q**3/27).expand()==0
    assert s.expand(D.diff(d)-2*a*f-x*x-y*y)==0
    # Linearized action on all coefficients, with exact rational arithmetic.
    exps=[s.prod(v[i] for i in m) for m in combinations_with_replacement(range(8),3)]
    def col(expr):
        p=s.Poly(s.expand(expr),*v)
        return [p.coeff_monomial(e) for e in exps]
    full=[col(vi*D.diff(vj)) for vi in v for vj in v]
    fixed=[col(grad[i]*v[j]-grad[j]*v[i]) for i,j in combinations(range(8),2)]
    for cols,rank in [(full,56),(fixed,20)]:
        assert s.Matrix(cols).rank()==rank
    print('Exact Hessian factorization, reconstruction, harmonic, gradient and shear tests passed.')
    print('Ranks on the cubic coefficients under GL(8) and fixed-metric changes: 56 and 20.')
def near(x,y):
    np.testing.assert_allclose(x,y,rtol=1e-9,atol=1e-9)
def charts():
    I=np.eye(3);J=np.diag([1,1,-1])
    R=np.array([[0,-1,0],[1,0,0],[0,-1,1]])
    near(np.linalg.matrix_power(R,4),I)
    assert not np.allclose(R@R,I)
    rng=np.random.default_rng(788)
    for _ in range(200):
        c=rng.uniform(.03,1.46);C=np.cos(c);S=np.sin(c)
        a,b=rng.uniform(-np.pi,np.pi,2)
        xi=np.exp(1j*np.array([a,b]))*np.array([C,S])
        Z=np.r_[xi,1]
        L=np.outer(Z,Z.conj())@J
        near(J@L,L.conj().T@J)
        near(L@L,0)
        near(np.trace(L),0)
        P=np.outer(xi,xi.conj())
        near(P@P,P)
        tr=np.diag([.5,.5,-1])
        spin=L.copy();spin[:2,2]=spin[2,:2]=0
        near(np.trace(tr@tr)/2,.75)
        near(np.trace((spin-tr)@(spin-tr))/2,.25)
        near(np.trace((L-spin)@(L-spin))/2,-1)
        w,v=xi[1]/xi[0],1/xi[0]
        near(abs(v)**2-abs(w)**2,1)
        ZZ=Z/xi[0]
        near(np.outer(ZZ,ZZ.conj())@J,L/C**2)
        dc,da,db=rng.normal(size=3)
        eta=C*C*da+S*S*db
        dx=np.array([xi[0]*(-S/C*dc+1j*da),xi[1]*(C/S*dc+1j*db)])
        dz=np.r_[dx,0]
        dL=(np.outer(dz,Z.conj())+np.outer(Z,dz.conj()))@J
        near(np.trace(dL@dL)/2,-eta**2)
        dw=w*(dc/(C*S)+1j*(db-da));dv=v*(S/C*dc-1j*da)
        near((np.conj(w)*dw-np.conj(v)*dv).imag,eta/C**2)
        near(abs(dw)**2-abs(dv)**2,(np.vdot(dx,dx)-2*da*eta)/C**2)
        # Coordinate order T, a, b, chi. Complementary order gamma, U, Phi, chi.
        g=np.diag([-1,C*C,S*S,1])
        h=np.diag([-1/C**2,1,(S/C)**2,1/C**2])
        near(h,g/C**2)
        A=np.eye(4);A[:3,:3]=R
        near(A.T@h@A,A.T@g@A/C**2)
        hvar=np.arcsinh(np.tan(c))
        near(np.cosh(hvar),1/C)
        # The two chart antipodes, expressed in the initial homogeneous coordinates.
        am=np.diag([-1,-1,1]);ap=np.diag([1,-1,-1])
        near(am@ap,ap@am);near(am@am,I);near(ap@ap,I)
        proj=lambda Z:Z[:2]/Z[2]
        near(proj(am@Z),-xi);near(proj(ap@Z),[-xi[0],xi[1]])
        near((am@Z)[1:]/(am@Z)[0],[w,-v])
        # Metric of the log-radius extension read from each complement.
        for eps,W,dW,K in ((-1,xi,dx,np.eye(2)),(1,np.array([w,v]),np.array([dw,dv]),np.diag([1,-1]))):
            near(np.vdot(W,K@W),-eps)
            near(np.vdot(W,K@dW).real,0)
            du=rng.normal()
            near(np.vdot(dW+du*W,K@(dW+du*W)).real+2*eps*du**2,np.vdot(dW,K@dW).real+eps*du**2)
    print('200 null lines, Hopf and chart identities, antipodes and fourth-power test passed.')
def mass():
    x,e=s.symbols('x e',real=True)
    F=2*x**2/(s.sqrt(1+e*(1+x)**2)+s.sqrt(1+e*(1+2*x-x**2)))
    ff=s.lambdify((x,e),F,'numpy')
    f2=s.lambdify((x,e),s.diff(F,x,2),'numpy')
    grid=np.linspace(0,1+np.sqrt(2),513)
    for eps in [0,1.8215371357400225e-5,.001,.01]:
        assert np.min(f2(grid,eps))>1.48
        for th in np.linspace(.001,np.pi/12-.001,80):
            phi=th+np.arange(3)*2*np.pi/3
            xx=1+np.sqrt(2)*np.cos(phi)
            div=(ff(xx,eps)/(3*(xx-1)**2-1.5)).sum()
            assert div>.74
            direct=ff(xx,eps)@(-np.sqrt(2)*np.sin(phi))
            near(direct,-3*np.sin(3*th)/np.sqrt(2)*div)
            near(np.prod(xx),np.cos(3*th)/np.sqrt(2)-.5)
        print('gap ratio',eps,'minimum sampled mass response second derivative',np.min(f2(grid,eps)))
if __name__=='__main__':
    algebra()
    charts()
    mass()


def spindles():
    rng=np.random.default_rng(785)
    om=np.exp(2j*np.pi/3)
    def frame(x):
        u,v=x
        N=np.array([u*u-v*v,1j*(u*u+v*v),-2*u*v])
        A,B=N.real,N.imag
        C=np.cross(A,B)
        F=np.column_stack([C,N/np.sqrt(2),N.conj()/np.sqrt(2)])
        E=F@om**np.outer(np.arange(3),np.arange(3))/np.sqrt(3)
        near(E.imag,0); near(E.T@E,np.eye(3))
        near(np.abs(E.T@F)**2,1/3)
        near(C,[2*(u.conjugate()*v).real,2*(u.conjugate()*v).imag,abs(u)**2-abs(v)**2])
        near(N@N,0);near(N.conj()@N,2)
        return np.stack([A,B,C]),F,E.real
    for _ in range(128):
        x=rng.normal(size=2)+1j*rng.normal(size=2)
        x=x/np.linalg.norm(x)
        M,F,E=frame(x)
        _,F2,E2=frame(x*np.exp(1j*np.pi/3))
        near(E2,np.roll(E,-1,axis=1))
        near(abs(F.conj().T@F2),np.eye(3))
        near(frame(-x)[0],M)
        delta,nu=rng.uniform(-np.pi,np.pi),rng.uniform(0.,2.)
        M2,_,_=frame(x*np.exp(-.5j*delta))
        vals=np.sqrt(3)*E.T@(M[2]+nu*M2[0])
        near(vals,1+np.sqrt(2)*nu*np.cos(delta+2*np.pi*np.arange(3)/3))
        near(vals@vals,3*(1+nu**2))
        S=np.outer(x,x);near(S@S.conj().T,np.outer(x,x.conj()))
    ph=np.arange(3)*np.pi/3
    near(np.mean(np.exp(2j*ph)),0);near(np.mean(np.exp(6j*ph)),1)
    print('128 sign quotients, triads, cycles, spectrum projections and blizzard harmonics passed.')
if __name__=='__main__':spindles()


def loop_tests():
    rng=np.random.default_rng(787)
    J=np.diag([1,1,-1])
    I=np.eye(3)
    tr=np.trace
    det=np.linalg.det
    Q=lambda X: tr(X@X)/2
    F=lambda X: np.sqrt(3)*(X@X-2*Q(X)*I/3)
    for _ in range(100):
        X=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
        X=J@(X+X.conj().T)
        X=X-tr(X)*I/3
        near(Q(F(X)),Q(X)**2)
        near(F(F(X)),3*np.sqrt(3)*det(X)*X-Q(X)*F(X))
        near(det(F(X)),3*np.sqrt(3)*det(X)**2-2*np.sqrt(3)/9*Q(X)**3)
        x,y=rng.uniform(-np.pi,np.pi,2)
        M=lambda th:np.diag(2*np.cos(th+np.arange(3)*2*np.pi/3)/np.sqrt(3))
        H=M(x)@M(y)
        near(np.sqrt(3)*(H-tr(H)*I/3),M(-x-y))
    print('100 general square-map identities and angular product tests passed.')
    for a in np.r_[np.linspace(.025,np.pi/2-.025,100),2/3,np.pi/3,np.pi/4]:
        s=np.tan(a/2)
        Z=np.array([[1,0,1],[-1,0,1],[1j*s,np.sqrt(1-s*s),1]],complex).T
        Z=Z@np.diag(np.sqrt([.5,.5,2/(1+s*s)]))
        H=Z.conj().T@J@Z
        near(abs(H),np.ones((3,3))-I)
        near(-H[0,1]*H[1,2]*H[2,0],np.exp(1j*a))
        for weights,neg in [([-1,-1,-1],0),([2,2,-.25],1)]:
            X=Z@np.diag(weights)@Z.conj().T@J/np.sqrt(2)
            near(Q(X),1.5)
            near(det(X),np.cos(a)/np.sqrt(2))
            w,V=np.linalg.eig(X)
            tgt=np.sqrt(2)*np.cos(a/3+np.arange(3)*2*np.pi/3)
            near(np.sort(w.real),np.sort(tgt))
            j=np.argmin(abs(w-tgt[neg]))
            norms=(V.conj().T@J@V).diagonal().real
            assert norms[j]<0 and (norms<0).sum()==1
        for y in [2-2*np.cos(a),2+2*np.cos(a),1]:
            G=np.zeros((4,4),complex)
            for i,j in combinations(range(4),2):
                G[i,j]=-(y if (i,j)==(0,2) else 1)*(np.exp(1j*a) if i else 1)
            G=G+G.conj().T
            near(det(G),(y-2)**2-4*np.cos(a)**2)
            if y==1:continue
            u,V=np.linalg.eigh(G)
            assert u[0]<0 and u[2]>0 and abs(u[1])<1e-10
            ix=[2,3,0]
            W=np.diag(np.sqrt(abs(u[ix])))@V[:,ix].conj().T
            K=W.conj().T@J@W
            near(K,G)
            for i,j,k in combinations(range(4),3):
                near(np.angle(-K[i,j]*K[j,k]*K[k,i]),a)
    print('103 loop phases, 206 sign assignments and 206 four-line Gram reconstructions passed.')
    for _ in range(100):
        z=rng.normal(size=(3,2))+1j*rng.normal(size=(3,2))
        z=z/np.linalg.norm(z,axis=1)[:,None]
        u,v=z.T
        n=np.array([2*(u.conj()*v).real,2*(u.conj()*v).imag,abs(u)**2-abs(v)**2]).T
        vals=[]
        for i in range(8):
            T=I
            for k in range(3):
                Z=np.r_[(-1)**((i>>k)&1)*z[k],1]
                T=T@np.outer(Z,Z.conj())@J
            vals.append(tr(T).real)
        near(np.mean(vals),(1+sum(n[j]@n[k] for j,k in combinations(range(3),2)))/4-1)
    import sympy as sp
    A,p,q=sp.symbols('A p q',real=True)
    expr=sp.sin(A-p)*sp.sin(A-q)-sp.sin(A)*sp.sin(A-p-q)-sp.sin(p)*sp.sin(q)
    assert sp.trigsimp(expr)==0
    print('100 antipodal averages and the exact five-line obstruction identity passed.')
if __name__=='__main__':loop_tests()
