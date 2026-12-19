"""Reproducible checks for the active-reasoning manuscript. Python 3 + NumPy.

Run with python check_active.py in the extracted packet. These are algebra and
consistency checks. They cannot test the proposed physical interpretation.
"""
from collections import Counter
from fractions import Fraction as F
import numpy as np

rng = np.random.default_rng(19122026)
counts = Counter()
errors = Counter()

def check(group, x, y, tol=3e-10):
    xx, yy = np.asarray(x), np.asarray(y)
    delta = np.max(np.abs(xx - yy))
    if not np.allclose(xx, yy, atol=tol, rtol=tol):
        raise AssertionError((group, x, y, delta))
    counts[group] += 1
    errors[group] = max(errors[group], float(delta))

def require(test):
    if not test:
        raise AssertionError("a required inequality failed")

def vector(n):
    v = rng.normal(size=n) + 1j*rng.normal(size=n)
    return v / np.linalg.norm(v)

def outer(x):
    return np.outer(x, x.conj())

one = np.eye(2, dtype=complex)
zero = 0*one
pauli = np.array([[[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]],complex)
sigma = lambda p: np.einsum("i,ijk->jk",p,pauli)
J = np.diag([1.,1.,-1.])
pT = np.diag([0.,0.,1.])
B = lambda a,b: np.trace(a @ b)/2
norm = np.linalg.norm
dot = np.vdot

def block(P,b):
    x = np.zeros((3,3),complex)
    x[:2,:2], x[:2,2], x[2,:2], x[2,2] = P,b,-b.conj(),-np.trace(P)
    return x

def O(z):
    return block(zero,-z)

def E(z):
    return block(outer(z),np.zeros(2))

def q(z):
    a,b = z
    return np.array([[a,-b.conjugate()],[b,a.conjugate()]])

def n(z):
    return np.array([dot(z,r@z).real for r in pauli])

def frame(A):
    return np.array([[B(x,A@y@A.conj().T).real for y in pauli] for x in pauli])

def tag(z,s):
    return np.concatenate([np.sqrt((1+s)/2)*q(z)[:,0],np.sqrt((1-s)/2)*q(z)[:,1]])

def coframe(z):
    return np.r_[z,1.]

# Basis for the cubic Hessian independent of the random test coordinates.
basis = [block(P,np.zeros(2)) for P in [one,*pauli]]
basis += [O(phase*e) for e in one for phase in (1,1j)]
G = np.array([[B(x,y) for x in basis] for y in basis]).real
require(np.sum(np.linalg.eigvalsh(G)<0)==4)

def check_cubic(X):
    H=np.array([[np.trace((X@Y+Y@X)@Z) for Z in basis] for Y in basis])
    D=np.linalg.det(X)
    check("Cubic and Hessian",D,np.trace(X@X@X)/3)
    check("Cubic and Hessian",np.linalg.det(H),-1024/3*np.linalg.det(G)*B(X,X)*D**2)
    check("Cubic and Hessian",X.conj().T@J,J@X)

for step in range(120):
    z,w,v = [vector(2) for _ in range(3)]
    a=dot(z,w)
    X=E(z)+O(z)
    check("Singular lifts",X,outer(coframe(z))@J)
    check("Singular lifts",X@X,np.zeros_like(X))
    check("Singular lifts",2*B(X,E(w)+O(w)),abs(1-a)**2)
    check("Parity and spin",-B(O(z),O(w)),a.real)
    check("Parity and spin",2*B(E(z),E(w))-1,abs(a)**2)
    check("Parity and spin",-1j*(pT@O(z)-O(z)@pT),O(1j*z))
    check("Parity and spin",-B(O(z),O(w))-1j*B(O(1j*z),O(w)),a)
    check("Parity and spin",(1+n(z)@n(w))/2,abs(a)**2)

    dz = v-z*dot(z,v).real
    theta=dot(z,dz).imag
    dE=block(np.outer(z,dz.conj())+np.outer(dz,z.conj()),np.zeros(2))
    dX=dE+O(dz)
    check("Differential metrics",B(dX,dX),-theta**2)
    check("Differential metrics",B(dE,dE),norm(dz)**2-theta**2)
    s=rng.uniform(-.99,.99)
    check("Joint state",dot(tag(z,s),tag(w,s)),a.real+1j*s*a.imag)
    check("Joint state",norm(tag(dz,s))**2-abs(dot(tag(z,s),tag(dz,s)))**2,
          norm(dz)**2-(s*theta)**2)
    alpha = rng.uniform(0,np.pi/4)
    ml,mr = np.array([np.cos(alpha),np.sin(alpha)]),np.array([np.cos(alpha),-np.sin(alpha)])
    contrast = sum(abs(np.linalg.eigvalsh(outer(ml)-outer(mr))))/2
    check("Joint state",contrast**2+dot(mr,ml)**2,1.)
    check("Joint state",abs(dot(tag(z,dot(mr,ml)),tag(1j*z,dot(mr,ml))))**2,1-contrast**2)

    D=dot(v,z)
    V=dot(v,w)*dot(w,z)
    W=lambda t: abs(D+np.exp(1j*t)*V)**2
    M=np.array(list(map(n,[z,w,v])))
    check("Loop phase",W(-np.pi/2)-W(np.pi/2),-np.linalg.det(M))
    check("Loop phase",(W(-np.pi/2)-W(np.pi/2))**2,np.linalg.det(M@M.T))
    R=frame(q(z)).T@frame(q(w))
    Fmat=(R+1)/2
    check("Triads", (np.trace(Fmat)-1)/2,a.real**2)
    check("Triads", np.linalg.det(R),1.)
    r=rng.uniform(.05,1.,6)
    phi=rng.normal(size=6)
    u=sum((rr*O(np.exp(1j*pp)*z) for rr,pp in zip(r,phi)))
    check("Action plane",-B(u,u),r@np.cos(phi[:,None]-phi[None,:])@r)
    Jreal=lambda b: float(norm(b)**2)
    xx,yy,zz=rng.normal(size=(3,2))
    check("Action plane",Jreal(xx+yy+zz)-Jreal(xx+yy)-Jreal(yy+zz)-Jreal(zz+xx)
          +Jreal(xx)+Jreal(yy)+Jreal(zz),0.)
    # Lorentz transformation of a Weyl symbol and its two determinant readings.
    p=rng.uniform(-1,1,4)
    P=p[0]*one+sigma(p[1:])
    adj=np.trace(P)*one-P
    b=w
    check_cubic(block(P,b))
    compare=lambda P,b: np.linalg.det(block(P,b))-np.linalg.det(block(P,0*b))
    check("Weyl symbol",compare(P,b),dot(b,adj@b))
    check("Weyl symbol",compare(adj,b),dot(b,P@b))
    check("Weyl symbol", P@adj,(p[0]**2-p[1:]@p[1:])*one)
    check("Weyl symbol", (one-outer(z))@z,0.)
    A=q(v)@np.diag(np.exp([.35,-.35]))@q(z)
    check("Weyl symbol",compare(A@P@A.conj().T,A@b),compare(P,b))
    m=rng.random()
    momentum=-p[1:]  # p is covariant, (energy, -physical spatial momentum)
    H=np.block([[-sigma(momentum),m*one],[m*one,sigma(momentum)]])
    E0=np.sqrt(p[1:]@p[1:]+m*m)
    check("Dirac and return",H@H,E0**2*np.eye(4))
    Gamma=np.block([[zero,P],[adj,zero]])
    check("Dirac and return",Gamma@Gamma,np.linalg.det(P)*np.eye(4))
    g0=np.block([[zero,one],[one,zero]])
    check("Dirac and return",g0@(Gamma-m*np.eye(4)),p[0]*np.eye(4)-H)
    b4=vector(4)
    spec,U=np.linalg.eigh(H)
    t1,t2=rng.normal(size=2)
    at=lambda t: U@(np.exp(-1j*t*spec)*(U.conj().T@b4))
    check("Dirac and return",dot(at(t1),at(t2)).real,np.cos(E0*(t1-t2)))
    check("Dirac and return",at(t2),np.cos(E0*t2)*b4-1j*np.sin(E0*t2)*H@b4/E0)

def rank_of_gap(nmat):
    # Real vector space of all Hermitian unknowns and their anticommutators.
    size=len(nmat[0])
    herm=[]
    for i in range(size):
        y=np.zeros((size,size),complex)
        y[i,i]=1
        herm.append(y)
        for j in range(i):
            for c in [1.,1j]:
                z=np.zeros_like(y)
                z[i,j]=c
                herm.append(z+z.conj().T)
    cols=[]
    for M in herm:
        v=np.array([a@M+M@a for a in nmat]).ravel()
        cols.append(np.r_[v.real,v.imag])
    return len(herm)-np.linalg.matrix_rank(cols)
check("Allowed gap dimensions",rank_of_gap(pauli),0)
check("Allowed gap dimensions",rank_of_gap([np.block([[-a,zero],[zero,a]]) for a in pauli]),2)
f=lambda t:(np.cos(t)+np.cos(3*t))/2
check("Higher harmonic control",f(2*np.pi/3),.25)
check("Higher harmonic control",2*f(np.pi/3)**2-1,-7/8)

first=np.array([[1.,0],[-1.,0],[1j,0],[-1j,0],[0,1.],[0,-1.]])
for r in np.linspace(-.34,.34,81):
    eps=(2*r/(1+r*r)+r)/6
    weights=np.ones(6)/6
    weights[:2]+=[eps,-eps]
    require(weights.min()>0)
    t=np.arctanh(r)
    c,h=np.cosh(t),np.sinh(t)
    boost=np.array([[c,0,-h],[0,1,0],[-h,0,c]])
    check("Re-centering",boost.T@J@boost,J)
    L=np.array([boost@coframe(z) for z in first])
    u=L[:,:2]/L[:,2,None]
    check("Re-centering",weights@u,np.zeros(2))
    check("Re-centering",np.linalg.norm(u,axis=1),np.ones(6))
    cost=weights@np.log(abs(L[:,2])**2)
    check("Re-centering",cost,-4*eps*t+np.log(np.cosh(2*t))/3+2*np.log(np.cosh(t))/3)
    a,b=dot(u[2],u[3]),dot(u[4],u[5])
    check("Joint re-centering prediction",abs(a),1.)
    check("Joint re-centering prediction",abs(a.real),abs(1-16*(1-abs(b))/(3-abs(b))**2))
    for j in range(3):
        v=vector(2)
        hess=2*weights@(1-np.real((u@v.conj())**2))
        require(hess>0.)
        x=2e-4
        cost0=lambda y: weights@np.log(abs(np.cosh(y)-(u@v.conj())*np.sinh(y))**2)
        check("Second variation",(cost0(x)+cost0(-x))/x**2,hess,tol=2e-7)
r=F(1,3)
tau=2*r/(1+r**2)
eps=(r+tau)/6
require(eps==F(7,45) and tau==F(3,5))
a=abs(2*tau**2-1)
b=(1-2*r**2)**2
require(a==F(7,25) and b==F(49,81))
check("Moment control",first.T@first.conj()/6,np.diag([2/3,1/3]))
angles=np.arange(3)*2*np.pi/3
matrix=np.array([np.ones(3),np.sqrt(2)*np.cos(angles),np.sqrt(2)*np.sin(angles)])
check("Moment control",matrix@matrix.T/3,np.eye(3))
# A common unitary change of the old calibration acts equivariantly on the
# negative-line fit. Use one generic 2-by-2 unitary and carry the boost along.
rot=np.exp(.73j)*q(vector(2))
fullrot=np.eye(3,dtype=complex)
fullrot[:2,:2]=rot
shift=np.arctanh(1/3)
c,h=np.cosh(shift),np.sinh(shift)
boost=np.array([[c,0,-h],[0,1,0],[-h,0,c]])
def project(frame,source):
    v=(frame@source.T).T
    return v[:,:2]/v[:,2,None]
source=np.array(list(map(coframe,first)))
left=project(boost,source)
right=project(fullrot@boost@fullrot.conj().T,source@fullrot.T)
require(np.max(abs(left.conj()@left.T-right.conj()@right.T))<1e-11)
require(abs(abs(dot(left[4],left[5]))**2-49/81)<1e-12)
require(abs(abs(dot(left[4],left[4]))**2-1)<1e-12)
print("Active reasoning | local consistency checks")
print("Change of unitary frame and hidden probe comparisons verified.")
print("Exact rational example: epsilon =",eps,"cos(delta_A) =",a,"F_B =",b)
for key in counts:
    print(f"{key:33s} {counts[key]:5d}   max absolute residual {errors[key]:.3g}")
print(sum(counts.values()),"numeric comparisons passed, plus exact rational identities and inequalities.")
print("Algebraic checks only. No empirical or selection assumptions are tested.")

