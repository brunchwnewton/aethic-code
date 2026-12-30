"""Finite and Fourier tests for Electroweak-Comparisons.md. Python 3 + NumPy."""
import numpy as np

def eq(x,y,tol=1e-10):
    np.testing.assert_allclose(x,y,rtol=tol,atol=tol)
def herm_U():
    z=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    q,r=np.linalg.qr(z)
    return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
def logdet(A):
    vals=np.linalg.eigvalsh(A)
    assert vals.min()>0
    return np.sum(np.log(vals))
def tensor(U):
    x=np.eye(4,dtype=complex)
    x[1:3,1:3]=U
    x[3,3]=np.linalg.det(U)
    return x

rng=np.random.default_rng(11703)
t,s=.06,.10
edges=[(0,1),(1,2),(2,3),(3,0)]
def graph(h,U):
    A=np.zeros((8,8),complex)
    B=np.zeros((8,4),complex)
    for e,(i,j) in enumerate(edges):
        A[2*i:2*i+2,2*j:2*j+2]=U[e]
        B[2*i:2*i+2,e]=h[i]
        B[2*j:2*j+2,e]=h[j]
    return A+A.conj().T,B
for trial in range(48):
    h=np.stack([herm_U()[:,0] for _ in range(4)])
    U=[herm_U() for _ in edges]
    G=[herm_U() for _ in range(4)]
    A,B=graph(h,U)
    a,b=graph([G[i]@h[i] for i in range(4)],
               [G[i]@U[e]@G[j].conj().T for e,(i,j) in enumerate(edges)])
    D=np.eye(8)-t*A
    M=np.block([[D,-s*B],[-s*B.conj().T,np.eye(4)]])
    assert np.max(np.abs(np.linalg.eigvalsh(M-np.eye(12))))<1.
    eq(logdet(M),logdet(D-s*s*B@B.conj().T))
    eq(logdet(M),logdet(np.eye(8)-t*a-s*s*b@b.conj().T))
    mismatch=sum(np.linalg.norm(h[i]-U[e]@h[j])**2 for e,(i,j) in enumerate(edges))
    H=np.eye(12)-M
    eq(-np.trace(H@H@H).real/3,t*s*s*(mismatch-8))
    # Held singlets leave a source 2s h at each degree-two site.
    eq(B@np.ones(4),2*h.ravel())
    L=2*np.eye(8)-A
    hv=h.ravel()
    c=1-2*t
    cost=4/c-(hv.conj()@np.linalg.solve(D,hv)).real
    eq(cost,t/c**2*(hv.conj()@L@np.linalg.solve(np.eye(8)+t/c*L,hv)).real)
    assert cost>0
    hol=U[0]@U[1]@U[2]@U[3]
    eq(np.trace(tensor(hol)),np.linalg.det(np.eye(2)+hol))
    # Eight directed starting conventions for a square.
    A4=np.zeros((16,16),complex)
    for e,(i,j) in enumerate(edges):
        A4[4*i:4*i+4,4*j:4*j+4]=tensor(U[e])
    A4+=A4.conj().T.copy()
    A0=np.kron(np.roll(np.eye(4),1,axis=1),np.eye(4))
    A0=A0+A0.T
    eq(np.trace(np.linalg.matrix_power(A0,4)-np.linalg.matrix_power(A4,4)).real/4,
       2*(4-np.trace(tensor(hol)).real))
print("48 four-site networks pass the triangle, square, Schur, frame and held-record tests.")
# Probe the exact finite hopping response using independent determinant differences.
def stiffness(size,t,s):
    assert 8*t+16*s*s<1
    x=np.arange(size)*(2*np.pi/size)
    c=np.cos(x)
    v=np.sin(x)[:,None,None,None]
    side=c[:,None,None]+c[None,:,None]+c[None,None,:]
    C=c[:,None,None,None]+side
    cw=c[:,None,None,None]
    d=1-2*t*C
    r=2*s*s*(4+C)
    p=1/(d-r)
    q=1/d
    ip=2*t*s*s*np.mean(v*v*p*p)
    ix=ip+2*t*t*np.mean(v*v*(p-q)**2)
    def coeff(e):
        l=2*t*(cw*(1-np.cos(e))+v*np.sin(e))
        z=np.log1p(p*l).mean()
        ph=np.log1p(q*l).mean()
        u=2*t*cw*(1-np.cos(e))
        x=np.log1p((p+q)*u+p*q*(u*u-(2*t*v*np.sin(e))**2)).mean()
        return np.array([ph,z,x])/e**2
    step=.004
    diff=(4*coeff(step/2)-coeff(step))/3
    return np.array([0,ip,ix]),diff
for v in (.04,.10):
    exact,num=stiffness(32,t,v)
    eq(exact,num,2e-10)
    assert exact[2]>exact[1]>0
    print("Summed singlets, t=%.2f s=%.2f, 32^4 momenta"%(t,v))
    print("   photon, parallel, perpendicular")
    print("   predicted",exact)
    print("   determinant differences",num)
    print("   stiffness ratio %.9f"%(exact[2]/exact[1]))
# Constant X in one lattice direction. Fixed h=(1,0). Direct zero-mode inversion.
I=np.eye(2)
c=1-8*t
k=8*s
def held_cost(X):
    z,U=np.linalg.eigh(X)
    D=c*I+2*t*U@np.diag(1-np.cos(z))@U.conj().T
    return k**2*(1/c-np.linalg.inv(D)[0,0].real)
C=k**2*t/c**2
for X,x in [(np.diag([1,0]),C),(np.diag([0,1]),0),(np.array([[0,1],[1,0]]),C)]:
    y=(4*held_cost(X*.001)/.001**2-held_cost(X*.002)/.002**2)/3
    eq(x,y,1e-8)
print("Held singlets, t=.06 s=.10. Coefficients",0,C,C)
for case,T,Y,target in [
    ("Doublet",[.5,-.5],[-.5,-.5],.5),
    ("Exterior doublet",[0,.5,-.5,0],[0,-.5,-.5,-1],.25),
    ("Family",[.5,-.5]*4+[0]*8,[-.5]*2+[1/6]*6+[1,0]+[-2/3,1/3]*3,3/8)]:
    a=np.dot(T,T)
    b=np.dot(Y,Y)
    eq(a/(a+b),target)
    print(case, "sin^2(theta) from equal internal trace",target)
print("All checks passed. These are mathematical comparisons, without any fitted data.")

print("\nHandedness, anomaly traces and distinguishing the two returns")
# Order vacuum, r, c, r wedge c. a_r^dagger c = r wedge c.
r=np.zeros((4,4))
r[1,0]=r[3,2]=1
f=np.zeros((4,4))
f[2,0]=1
f[3,1]=-1
L=r@f.T
R=f.T@r.T
N=r@r.T+f@f.T
J=r+r.T
L3=(r@r.T-f@f.T)/2
R3=(np.eye(4)-N)/2
eq(J@J,np.eye(4))
eq(J@L@J,R)
eq(N@L-L@N,0)
eq(N@R-R@N,-2*R)
eq(L@R-R@L,0)
eq(J@L3@J,R3)
num=0
for k in (0,2):
    Q=k/3*np.eye(4)-f@f.T
    X=(k/3-.5)*np.eye(4)
    eq(J@Q@J,Q)
    eq(Q,L3+R3+X)
    eq(J@(Q-2*X)@J,Q-2*X)
for a in range(-4,5):
    for b in range(-4,5):
        H=np.concatenate([np.diag(a*R3+b*(k/3-.5)*np.eye(4)) for k in (0,2,2,2)])
        chir=np.tile([-1,1,1,-1],4)
        for d in [1,3]:
            eq(chir@H**d,0.)
            eq(chir[1:]@(H[1:]**d),((a-b)/2)**d)
        num+=1
print("Mirror J and charge algebra passed. Mixed and cubic trace pairs:",num)
# Auxiliary returns to the left/right channel from two independent matter copies.
# Check entire log determinant of simulated graph, not just the product formula.
U=[herm_U() for _ in edges]
h=np.stack([herm_U()[:,0] for _ in range(4)])
A,B=graph(h,U)
D=np.eye(8)-t*A
M=B.conj().T@np.linalg.solve(D,B)
lam=np.linalg.eigvalsh(M)
s2=.40/lam.max()
plain=2*logdet(D)
for eta in [0,.6,.95,1]:
    val=[]
    vl=np.array([1.,0.])
    vr=np.array([eta,np.sqrt(1-eta**2)])
    for x in np.linspace(0,1,21):
        y=1-x
        bl=np.sqrt(s2*x)*np.kron(vl[np.newaxis,:],B)
        br=np.sqrt(s2*y)*np.kron(vr[np.newaxis,:],B)
        z=np.zeros_like(D)
        mat=np.block([[D,z,-bl],[z,D,-br],[-bl.conj().T,-br.conj().T,np.eye(8)]])
        Fm=logdet(mat)-plain
        eq(Fm,np.log(1-s2*lam+(s2*lam)**2*x*y*(1-eta**2)).sum())
        val.append(Fm)
    eq(val,val[::-1])
    if eta==1: eq(val,np.full(len(val),val[0]))
    else:
        assert all(f0>val[0] for f0 in val[1:-1])
    print("eta %.2f, middle minus endpoint cost %.10g"%(eta,val[10]-val[0]))
# Neutral mass matrix for the two complementary doublets.
gl,gr,gx=.61,.65,.52
gy=(gr**-2+gx**-2)**-.5
l=np.array([gl,0,-gx])
r=np.array([0,gr,-gx])
for ratio in [1.,10.,100.,1000.]:
    mat=(np.outer(l,l)+ratio**2*np.outer(r,r))/4
    eq(mat@np.array([1/gl,1/gr,1/gx]),0,1e-9)
    light=np.linalg.eigvalsh(mat)[1]
    print("v_R/v_L",ratio,"m_Z^2 relative to limiting doublet mass",4*light/(gl**2+gy**2))
eq(4*light/(gl**2+gy**2),1,5e-7)
print("All tests including parity passed.")

print("\nInhomogeneous choices and boundaries")
import itertools
def local_cost(x,eta):
    x=np.asarray(x)
    Wl=np.kron(np.array([[1.],[0.]]),np.diag(np.sqrt(x)))
    Wr=np.kron(np.array([[eta],[np.sqrt(1-eta**2)]]),np.diag(np.sqrt(1-x)))
    K=Wl@M@Wl.T+Wr@M@Wr.T
    return logdet(np.eye(8)-s2*K)
def inverse_root(H):
    vals,U=np.linalg.eigh(H)
    return (U/np.sqrt(vals))@U.conj().T
G=np.eye(4)-s2*M
T=inverse_root(G[:2,:2])@(s2*M[:2,2:])@inverse_root(G[2:,2:])
sv=np.linalg.svd(T,compute_uv=False)
for eta in [0.,.60,.95,1.]:
    base=local_cost(np.zeros(4),eta)
    vals=np.array([local_cost(x,eta)-base for x in itertools.product([0,.25,.5,.75,1],repeat=4)])
    assert vals.min()>-1e-12
    assert np.sum(vals<1e-10)==(2 if eta<1 else 5)
    delta=local_cost([1,1,0,0],eta)-base
    eq(delta,np.sum(np.log(1/(1-sv**2))))
    print("eta %.2f, wall cost %.10g, minimizers on grid %d"%(eta,delta,np.sum(vals<1e-10)))
print("Spatial comparison checks passed.")
