"""Tests for the pre-resolve section of From centrades to lepton masses.
Run with Python 3, NumPy and SciPy. No external data or file writes.
"""
from itertools import combinations
import numpy as np
from numpy.linalg import matrix_rank as rank, norm
from numpy.testing import assert_allclose as close
from scipy.linalg import expm
from scipy.optimize import minimize

I=np.eye(4)
e0,e1,e2,e3=I
rng=np.random.default_rng(709728)
def skew(x,y):
    return np.outer(y,x)-np.outer(x,y)
def A(k,l):
    return skew(I[k],I[l])
L=[A(k,l) for k,l in combinations(range(4),2)]
def W(a,b):
    return expm(1j*(a*A(0,1)+b*A(2,3)))
def g(c):
    return expm(1j*sum(d*h for d,h in zip(c,L)))

def residual(Z,wt,U):
    coords=U.T@Z
    return np.sum(wt*np.sum(coords.imag**2,axis=0))
def balance(Z,wt,U):
    q=U.T@Z
    return (q.imag*wt)@q.real.T-(q.real*wt)@q.imag.T
def midpoint(a,w0,w1):
    return np.arctanh(w1*np.sinh(2*a)/(w0+w1*np.cosh(2*a)))/2
def Jbasis(s):
    return np.array([A(0,1)+s*A(2,3),A(0,2)+s*A(3,1),A(0,3)+s*A(1,2)])
def clock(Z,wt,U,s):
    q=U.T@Z
    x,y=q.real,q.imag
    axes=Jbasis(s)@x
    v=np.sum(axes*y,axis=1)/norm(x,axis=0)
    S=(v*wt)@v.T
    eig,R=np.linalg.eigh(S)
    J=np.einsum('k,kij->ij',R[:,-1],Jbasis(s))
    close(J@J,-I,atol=1.e-13)
    leftover=residual(Z,wt,U)-eig[-1]
    proj=J@x/norm(x,axis=0)
    close(leftover,np.sum(wt*norm(y-proj*(y*proj).sum(axis=0),axis=0)**2),atol=1.e-13)
    return eig,leftover,J

def readout(U,k,J):
    # Four signed real components in a B-orthonormal chart.
    # Physical columns q+i*p in the ambient computational basis.
    C=U.T@np.column_stack([I,1j*I])
    return np.vstack([(J@I[k])@C.imag,np.delete(C.real,k,axis=0)])
def group_lie(Z):
    def stabilizer(z):
        X=np.stack([(h@z) for h in L],axis=1)
        M=np.linalg.svd(X)[2].conj().T[:,3:]
        return list(np.einsum('hl,hij->lij',M,np.array(L)))
    H,K=[stabilizer(z) for z in Z.T[:2]]
    span=H+K
    return tuple(rank(np.array(S).reshape(len(S),16)) for S in (H,span,span+[x@y-y@x for x in H for y in K]))

P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
E=np.eye(2)
def adj(M):
    return np.swapaxes(M.conj(),-1,-2)
def matrix(z):
    return E*z[0]-1j*np.einsum('k,kij->ij',z[1:],P)
def act(M,X):
    return M@X@adj(M)
def hyper(X):
    return X/np.sqrt(np.linalg.det(X).real)
def modes_test(Z):
    matrices=np.array([matrix(z) for z in Z.T])
    wt=np.array([1.2,.7,1.7,.9])
    for _ in range(120):
        A,B=[expm(np.einsum('k,kij->ij',rng.normal(size=3)/3,P)) for i in range(2)]
        H,K=[act(M,E) for M in [A,B]]
        S=sum(w*act(M,K) for M,w in zip(matrices,wt))
        best=hyper(S)
        def val(H):
            return np.trace(np.linalg.solve(H,S)).real/4-sum(wt)/2
        assert val(H)>=val(best)-1.e-14
        close(val(best),(np.sqrt(np.linalg.det(S).real)-sum(wt))/2)
        for z,M in zip(Z.T,matrices):
            local=np.linalg.solve(A,M@B)
            y1=(np.trace(local@adj(local)).real/2-1)/2
            y2=(np.trace(np.linalg.solve(H,act(M,K))).real/2-1)/2
            close(y1,y2,atol=1.e-12)
            coeff=np.r_[np.trace(local)/2,1j*np.trace(P@local,axis1=1,axis2=2)/2]
            close(coeff@coeff,1.,atol=4e-13)
            close(norm(coeff.imag)**2,y2,atol=1.e-12)
            close(act(np.linalg.inv(M),act(M,K)),K,atol=1.e-12)
    # Controlled continuous closure. SU(2) from two rotation axes plus its
    # conjugate by a z boost and Lie brackets give all real directions.
    D=expm(.45*P[2])
    L=np.concatenate([1j*P,D@(1j*P)@np.linalg.inv(D)])
    def rrank(Y):
        Y=np.array(Y).reshape(len(Y),4)
        return rank(np.hstack([Y.real,Y.imag]))
    assert rrank(L)==5 and rrank(list(L)+[x@y-y@x for x in L for y in L])==6
    close(np.trace(act(D,E))/2,np.cosh(.9))
    print('120 hyperbolic graph tests and 480 displacement identities passed. Dense example Lie rank 6.')

def run():
    a,b=.9,.6
    Z=np.column_stack([e0,W(a,0)@e1,W(0,b)@e2,e3])
    close(np.diag(Z.T@Z),np.ones(4),atol=1.e-14)
    close(Z[:,0]@Z[:,1],-1j*np.sinh(a))
    close(Z[:,2]@Z[:,3],1j*np.sinh(b))
    modes_test(Z)
    assert group_lie(Z)==(3,5,6)
    print("Two stabilizers: complex dimensions 3, 5, 6 after brackets.")
    for _ in range(32):
        wt=np.exp(rng.normal(size=4))
        U=W(midpoint(a,wt[0],wt[1]),midpoint(b,wt[3],wt[2]))
        close(balance(Z,wt,U),np.zeros((4,4)),atol=3.e-14)
        # A general six-dimensional perturbation, including off-plane mixing.
        V=expm(sum((r+1j*s)*h for (r,s),h in zip(.27*rng.normal(size=(6,2)),L)))
        close(residual(V@Z,wt,V@U),residual(Z,wt,U),atol=2e-13)
        close(balance(V@Z,wt,V@U),0,atol=3.e-13)
        assert residual(Z,wt,U@g(rng.normal(size=6)))>residual(Z,wt,U)
        for s in [1,-1]:
            ev,left,J=clock(Z,wt,U,s)
            close(left,0,atol=1.e-13)
            close(ev[:2],0,atol=1.e-14)
        fit=minimize(lambda c: residual(Z,wt,g(c)),np.zeros(6),method="BFGS",tol=2.e-9)
        close(fit.fun,residual(Z,wt,U),atol=2.e-11)
    print("32 weighted fits verified in six dimensions and after a complex basis change.")
    G0=np.diag([1]*4+[-1]*4)
    J=Jbasis(1)[0]
    for _ in range(160):
        alpha,t,r=rng.uniform(-1,1,3)
        if abs(t)<.03: t=.03
        V=g(.3*rng.normal(size=6))
        Y=readout(V,0,J)
        Y1=readout(V@W(alpha,t),1,J)
        Y2=readout(V@W(alpha,0),1,J)
        close(Y@G0@Y.T,np.diag([-1,1,1,1]),atol=5.e-13)
        close(Y1@G0@Y1.T,np.diag([-1,1,1,1]),atol=5.e-13)
        assert rank(Y)==4 and rank(np.vstack([Y,Y2]))==6
        M=np.vstack([Y,Y1])
        close(abs(np.linalg.det(M)),np.cosh(alpha)**2*np.sinh(t)**2,atol=3e-13)
        v=rng.normal(size=8)
        close(np.linalg.solve(M,M@v),v,atol=2.e-12)
        close(W(alpha,t)@e1,W(alpha,r)@e1,atol=1e-14)
        # Check induced interval, including the clock at nonzero u.
        n=rng.normal(size=4)
        n/=norm(n)
        d=rng.normal(size=4)
        d-=n*(d@n)
        du=rng.normal()
        D=np.cosh(r)*d+np.sinh(r)*du*n+1j*J@(np.sinh(r)*d+np.cosh(r)*du*n)
        close((V@D).T@(V@D),D@D,atol=1.e-12)
        close((D@D).real,d@d-du**2,atol=2.e-13)
    print("160 two-spotlight determinants, reconstructions, background intervals and rank controls passed.")
    print("rank 6 at b=0. Rank 8 at a=.9, b=.6. Absolute determinant",np.cosh(a)**2*np.sinh(b)**2)
    # A data set that cannot be flattened onto one clock family.
    D=np.zeros((4,4))
    D[0,1]=D[1,0]=D[1,2]=D[2,1]=1.
    wt=1-np.sum(D*D,axis=0)/9
    Z=(I+1j*D/3)/np.sqrt(wt)
    assert rank(Z)==4
    close(np.diag(Z.T@Z),1)
    close(balance(Z,wt,I),0,atol=1.e-15)
    for s in [1,-1]:
        eig,left,J=clock(Z,wt,I,s)
        close(eig,[0,1/9,3/9],atol=1.e-14)
        close(left,1/9)
    print("Imperfect common clock. Total 4/9. Residual 1/9 for either orientation.")
    print("All complex-mode checks passed.")

if __name__=='__main__':
    assert __debug__
    run()
