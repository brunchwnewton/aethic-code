"""Local tests of transport between P1 spotlights. Python 3 + NumPy.
The hyperbolic factors index ordinary background choices. Eight-vectors
belong to a separate local comparison of P1 frames. No input files.
"""
import numpy as np
from numpy.testing import assert_allclose as close

def test(x,y,atol=8e-11):
    close(x,y,atol=atol,rtol=2.e-12)

I=np.eye(3)
E=np.eye(4)
x,y,z=I
o=E[0]
eta=np.diag([-1.,1.,1.,1.])
G=np.kron(np.diag([1.,-1.]),eta)
rng=np.random.default_rng(519728)
A=np.diag([1.,-1.,-1.])
def cross(k):
    return np.cross(k,I).T

def rot(k,t):
    J=cross(k)
    return I+np.sin(t)*J+(1-np.cos(t))*J@J

def above(R):
    F=E.copy()
    F[1:,1:]=R
    return F

def polar(v,L):
    return np.r_[np.cosh(L),v*np.sinh(L)]

def along(p,q):
    # Restricted to vectors tangent at p.
    return E+np.outer(p+q,eta@q)/(1-p@eta@q)

def loop(vertices):
    V=E[:,1:]
    p=o
    for q in [*vertices,o]:
        V=along(p,q)@V
        test(q@eta@V,0)
        test(V.T@eta@V,I)
        p=q
    test(V[0],0)
    return V[1:]

def comparison(R):
    F=above(R)
    return np.block([[0*E,F],[F.T,0*E]])

def tilt(R,t):
    F=above(R)
    return np.block([[np.cos(t)*E,-np.sin(t)*F],[np.sin(t)*F.T,np.cos(t)*E]])

def J(m):
    return np.block([[np.zeros((1,1)),-m[None,:]],[m[:,None],cross(m)]])

def split(m):
    return above(2*np.outer(m,m)-I)

def row_pair(U,V):
    return np.block([[above(U),0*E],[0*E,above(V)]])

def unit(v):
    return v/np.linalg.norm(v)

def check_planes():
    for _ in range(120):
        m=unit(rng.normal(size=3))
        R=rot(unit(rng.normal(size=3)),rng.normal())
        S=split(m)
        B=(E+S)/2+1j*(E-S)/2
        test(J(m)@J(m),-E)
        test(J(m)@S,S@J(m))
        test(S@B.conj(),B)
        test(B.T@B,S)
        test(above(R)@S@above(R).T,split(R@m))
        test(split(-m),S)
        n=unit(np.cross(m,unit(rng.normal(size=3))))
        r,t=rng.uniform(.01,1.3,2)
        w=r*np.exp(1j*t)
        Z=np.cos(w)*o+np.sin(w)*np.r_[0,n]
        test(Z@Z,1)
        w=1j*r
        Z=np.cos(w)*o+np.sin(w)*np.r_[0,n]
        test(S@Z.conj(),Z)
        angle=rng.uniform(.05,np.pi-.05)
        # Two real anchors select the common plane. Flipping signs is harmless.
        k=np.cos(angle)*o+np.sin(angle)*np.r_[0,m]
        for sign in [1,-1]:
            P=np.column_stack([o,sign*k])
            test(2*P@np.linalg.inv(P.T@P)@P.T-E,S)
    print('120 aligned compact/split pairs and complex continuations verified.')

def check_rows():
    for _ in range(160):
        R,U,V=[rot(unit(rng.normal(size=3)),rng.normal()) for j in range(3)]
        W=row_pair(U,V)
        test(W.T@G@W,G)
        test(comparison(R)@comparison(R),np.eye(8))
        test(comparison(R).T@(-G)@comparison(R),G)
        test(W@comparison(R)@W.T,comparison(U@R@V.T))
        t=rng.uniform(-np.pi,np.pi)
        T=tilt(R,t)
        test(T.T@T,np.eye(8))
        test(T[:,:4].T@G@T[:,:4],np.cos(2*t)*eta)
        test(T.T@(T@G@T.T)@T,G)
        test(tilt(R,np.pi/2)@tilt(R,np.pi/2),-np.eye(8))
        test(tilt(R,np.pi/2)@G@tilt(R,np.pi/2).T,-G)
        test(W@tilt(R,t)@W.T,tilt(U@R@V.T,t))
    print('160 local eight-dimensional swap and tilt tests passed.')

def check_loops():
    for ca in [1.,np.sqrt(3),2+np.sqrt(3)]:
        L=np.arccosh(ca)
        U,V=loop([polar(x,L),polar(y,L)]),loop([polar(x,L),polar(-y,L)])
        w=2*np.arctan(np.tanh(L/2)**2)
        test(U,rot(z,-w))
        test(V,rot(z,w))
        test(U@V.T,rot(z,-2*w))
        print('cosh L %.9f, area %.6f deg, relative rotation %.6f deg' %
              (ca,np.degrees(w),np.degrees(2*w)))
    test(np.linalg.matrix_power(U@V.T,3),I)
    test((U@V.T@x)@x,-.5)
    test(((U@V.T)@A@V@U.T),split(U@V.T@x)[1:,1:])
    # Equivalent 120-degree rotation around the (1,1,1) axis cycles three labels.
    test(rot(unit(x+y+z),2*np.pi/3),np.roll(I,1,axis=0))
    for _ in range(160):
        u=unit(rng.normal(size=3))
        v=unit(np.cross(u,unit(rng.normal(size=3))))
        a,b=rng.uniform(.01,2.2,2)
        p,q=polar(u,a),polar(v,b)
        R=rot(unit(rng.normal(size=3)),rng.normal())
        W=above(R)
        U=loop([p,q])
        V=loop([W.T@p,W.T@q])
        test(U@R@V.T,R)
        test(U,rot(np.cross(u,v),-2*np.arctan(np.tanh(a/2)*np.tanh(b/2))))
        test(loop([q,p]),U.T)
        test(loop([p,polar(u,a+b),p]),I)
        # Change graph along their common geodesic. Loop uses a half-turn
        # about u on one of the graphs. A relative rotation remains.
        D=rot(u,np.pi)
        V=loop([p,above(D)@q])
        test(V,U.T)
        test(U@V.T,U@U)
        test(U@D@V.T,D)
        # Conjugation of the comparison defect under independent frame changes.
        L0=rot(unit(rng.normal(size=3)),rng.normal())
        R0=rot(unit(rng.normal(size=3)),rng.normal())
        C=L0@R0.T
        B=(L0@U@L0.T)@C@(R0@V.T@R0.T)@C.T
        test(B,L0@(U@V.T)@L0.T)
        test(B.trace(),(U@V.T).trace())
    print('160 matched, switched, reversed, collinear and frame-changed loops verified.')

def ranks():
    # Generator pair is represented as its two rotation vectors.
    def close_lie(M):
        basis=[]
        def offer(col):
            for v in basis:col=col-v*(col@v)
            if np.linalg.norm(col)>1.e-10:basis.append(unit(col))
        for R in [I,M]:
            for v in I:offer(np.r_[v,R.T@v])
        first=len(basis)
        for v in basis:
            for w in basis:offer(np.r_[np.cross(v[:3],w[:3]),np.cross(v[3:],w[3:])])
        return first,len(basis)
    assert close_lie(I)==(3,3)
    for a in [np.pi/12,np.pi/3,np.pi/2,np.pi]:
        assert close_lie(rot(x,a))==(5,6)
    print('Paired control ranks, one graph 3, two distinct graphs 5 then 6 after brackets.')

if __name__=='__main__':
    assert __debug__
    check_planes()
    check_rows()
    check_loops()
    ranks()
