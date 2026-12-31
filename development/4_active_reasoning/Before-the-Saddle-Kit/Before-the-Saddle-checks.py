"""Run with Python 3, NumPy, SciPy and SymPy. No downloads or survey inputs."""
import itertools as it
import math
from fractions import Fraction as F
import numpy as np
import scipy as sp
from scipy.integrate import quad
from scipy.special import gamma, loggamma, gammaln
import sympy as sy

count = 0
def check(x):
    global count
    if not x:
        raise AssertionError("check " + str(count+1))
    count += 1
def near(x,y,tol=1e-9):
    check(abs(x-y) < tol*(1+abs(y)))
print("NumPy",np.__version__, "SciPy",sp.__version__,"SymPy",sy.__version__)

# Circle integral after integrating the horizontal coordinate.
# Independent real-space integration using u=logit(s) in the beta integral.
def beta_test(r,q):
    f = lambda u: np.cos(u*q)/np.cosh(u/2)**(2*r)
    num = quad(f,0,46,epsabs=1e-13)[0]
    den = quad(lambda u: np.cosh(u/2)**(-2*r),0,46)[0]
    return num/den*abs(gamma(2*r)/gamma(2*r+1j*q))**2
def V(r,q):
    return math.prod(j*j/(j*j+q*q) for j in range(r,2*r))
for r in (1,2,5,10):
    for q in (0,.5,1,2):
        near(beta_test(r,q),V(r,q))
    print("circle r, V(1)",r,V(r,1))
for r in (100,1000,10000):
    check(abs(V(r,math.sqrt(r))-math.exp(-.5))<1/r)

def L(x):
    return np.pi*x/np.sinh(np.pi*x) if x else 1.
def Fq(alpha,q):
    f=lambda k: L(k)*L(k-q)*L(k+q)*np.cosh(2*alpha*k)/np.pi
    return quad(f,0,32,epsabs=1e-13)[0]
def contrast(a,q):
    return Fq(a,q)/Fq(a,0)/abs(gamma(2+1j*q))**4
near(Fq(0,0),.75-np.pi**2/16)
near(Fq(np.pi/2,0),.25)
for q in (.1,.5,1,2,3):
    near(contrast(np.pi/2,q),V(1,q))
# Independent logit-space double integral reduced to y and x-y by Gauss quadrature.
nodes, wgts=np.polynomial.legendre.leggauss(370)
xx=nodes*28
f=lambda x:.25/np.cosh(x/2)**2
for a in (0,.5,1.):
    for q in (0.,.44,1.):
        w=28*wgts*f(xx)*np.exp(1j*q*xx)
        dbl=w @ (f(xx[:,None]-xx[None,:]-2j*a) @ w)
        near(dbl,Fq(a,q),2e-9)
for a,mag in [(0,1.5**3),(np.pi/2,3**1.5),(np.pi/2,1.5**3)]:
    print("triple angle, Z, V(1)",a,6*np.pi**2*Fq(a,0)/mag**2,contrast(a,1))
direct=np.pi**2/4*quad(lambda x:(1-x)*(1+x**3)/(1+x+x*x)**3,0,1)[0]
near(direct,np.pi**2/18)
# Balanced triangles and the circulation limit
for k in [1,2,100,1000]:
    j=np.arange(k+1)
    logp=-3*(gammaln(1+j)+gammaln(k+1-j))
    p=np.exp(logp-logp.max())
    p/=sum(p)
    u=2*j-k
    response=p@np.cos(u/np.sqrt(k))
    if k==1: near(response,np.cos(1))
    if k==2: near(response,(4+np.cos(np.sqrt(2)))/5)
    if k>=100:
        check(abs(response-np.exp(-1/6))<1/k)
        check(abs((p@u**2)/k-1/3)<1/k)

# Compare routed vs unit phases on a finite graph by independent angular quadrature.
for t in (.1,.45,.75):
    H=(np.ones((3,3))-np.eye(3))*t/2
    C=np.linalg.inv(np.eye(3)-H)
    phi=np.linspace(0,2*np.pi,192,endpoint=False)
    x,y=np.meshgrid(phi,phi)
    Z=np.mean(np.exp(t*(np.cos(x)+np.cos(y)+np.cos(x-y))))
    gap=1-Z*np.linalg.det(np.eye(3)-H)
    check(0<=gap<=np.sum((np.diag(C)-1)**2))
    print("triangle t, routing gap, repeat bound",t,gap,np.sum((np.diag(C)-1)**2))
for B in (3,5,32):
    for k in (1,2,4):
        moment=quad(lambda u:(B-1)*(1-u)**(B-2)*(B*u)**k,0,1)[0]
        near(moment,float(sy.factorial(k)*B**k/sy.rf(B,k)))
    for h in (.5,1):
        a=1.
        Z=a
        for j in range(1,2000):
            a*=(B*h/(B+j-1))**2
            Z+=a
            if a<1e-16:break
        check(Z>=1)
n=np.arange(1.,200001)
g=2/(np.pi*(n*n-.25))
near(np.sum(n*n*g*g)+4/(np.pi**2*len(n)),1,1e-10)
near(np.max(abs((np.pi/2)*g/(1+np.pi*g/8)-1/n**2)),0)
near(np.sum(n**2/(2*n)**2),len(n)/4)
for x in (.2,.7,.95):
    j=np.arange(5000.)
    near((1-x)**4*np.sum(((j+3)*(j+2)*(j+1)/6)**2*x**j/(j+1)),
         (1+2*x+x*x/3)/(1-x)**2)
print("HS norm squared, 4D equal-time squared trace at 200000",np.sum(n*n*g*g),len(n)/4)

# Independent signs and hypercharge solve.
solutions=[]
standard=[]
for signs in it.product((1,-1),repeat=5):
    Q,u,d,l,e=signs
    if Q+32*u-4*d-9*l-36*e==0:
        standard.append(signs)
    if 2*Q+u+d or Q!=l:continue
    a=F(-2*l,e)-1 # normalize b=1, solve mixed gravitational anomaly
    Y=[F(1,6),F(1,6)+a/2,F(1,6)-a/2,F(-1,2),-(a+1)/2]
    for power in (1,3):
        trace=sum(s*mult*y**power for s,mult,y in zip(signs,[6,3,3,2,1],Y))
        if power==1:check(trace==0)
    if trace==0:
        solutions.append((signs,a))
    else:
        check(trace==-6*Q)
check(len(standard)==2 and solutions==[(s,F(1)) for s in standard])
print("signs Q,u,d,l,e and a/b",solutions)

# Exact linear algebra of a common frame with six rank-one reference gradients
I=sy.I
b=[sy.Matrix(v) for v in ((1,0),(0,1),(1,1),(1,I),(1,-1),(1,-I))]
basis=b[:2]+[I*v for v in b[:2]]
slopes=sy.eye(4).tolist()+[[1,1,1,1],[1,2,3,4]]
def coords(M):
    return sy.Matrix([sy.im(M[0,0]),sy.im(M[1,1]),sy.re(M[0,1]),sy.im(M[0,1])])
def Fvec(u,v):
    K=u*v.H-v*u.H
    return coords(K+sy.trace(K)*sy.eye(2))
responses=[]
for bi,slope in zip(b,slopes):
    block=sy.Matrix.hstack(*[Fvec(w,bi) for w in basis])
    check(block.rank()==3)
    responses.append(sy.kronecker_product(sy.Matrix(slope),block))
ranks=[sy.Matrix.hstack(*responses[:k]).rank() for k in range(1,7)]
print("exact ranks",ranks)
check(ranks==[3,6,9,12,15,16])
Lmat=sy.Matrix.hstack(*responses)
pivots=Lmat.rref()[1]
minor=Lmat[:,pivots].det()
print("16-column witness, determinant",pivots,minor)
check(minor!=0)
# Verify angular model and threshold test
def rweight(y,n):
    u=y*(1-y)
    return u/(1+u/2)**n
for n in [5,9,10,101]:
    y=.5 if n<=9 else .5-.5*np.sqrt(1-8/(n-1))
    grid=np.linspace(0,1,20001)
    check(np.max(rweight(grid,n))<=rweight(y,n)+1e-12)
    near(quad(lambda x:x*rweight(x,n),0,1)[0]/quad(lambda x:rweight(x,n),0,1)[0],.5)
print("minority mode at 101",y)


# Nonlinear 16-frame construction checked directly in complex 3-by-3 matrices.
from scipy.linalg import expm
def boost(v):
    T=np.zeros((3,3),complex)
    T[:2,2]=v
    T[2,:2]=np.conj(v)
    return T
def read(T):
    return T[:2,:2]-T[2,2]*np.eye(2)
e1=np.array([1,0],complex)
e2=np.array([0,1],complex)
pairs=[(e1,1j*e1,2),(e2,1j*e2,2),(e1,e2,1),(e1,1j*e2,1)]
rng=np.random.default_rng(406)
for x in (.0,.27,-.3):
    target=np.zeros((2,2),complex)
    actual=target.copy()
    for u,v,d in pairs:
        U,V=boost(u),boost(v)
        K=read(U@V-V@U)
        a=rng.normal()/7
        target+=a*K
        f=np.arcsinh(16*d*a)/d
        g=expm(x*U)@expm(f*V)
        dg=U@g+g@V*rng.normal()
        near(np.linalg.norm(g.conj().T@np.diag([1,1,-1])@g-np.diag([1,1,-1])),0)
        actual+=read(np.linalg.solve(g,dg))/16
    near(np.linalg.norm(actual-target),0)
print("Three nonlinear local coefficients checked, including a moving transverse frame")
print("All",count,"checks passed")

