"""Independent R1525 photon checks. Run with Python 3, NumPy, SymPy."""
from math import pi, factorial
import numpy as np
import sympy as sp

a,b,c,d = sp.symbols("a b c d")
at = {a:-sp.I,d:-sp.I,b:0,c:0}
det = a*d-b*c
m = a-sp.I
det_m = m*(d-sp.I)-b*c
for n,l in ((1,0),(2,0),(1,1),(2,2)):
    f = a**n/det**(n+1) * (m/det_m)**l
    v = (4*(sp.diff(f,a,d)-sp.diff(f,b,c))).subs(at)/f.subs(at)
    print(f"Wave test n={n} l={l}: {v} (predicted {-l})")
    assert sp.simplify(v+l) == 0

# Coefficients in the two reconstruction formulas, including L=0 from field.
for j in range(61):
    for L in range(j+1):
        n = j-L
        rising = sp.factorial(j)/sp.factorial(n)
        beta = lambda x,y: sp.factorial(x-1)*sp.factorial(y-1)/sp.factorial(x+y-1)
        if L:
            assert rising*(j+1)*beta(n+2,L)/sp.factorial(L-1) == n+1
        assert rising*(j+1)*(j+2)*beta(n+2,L+1)/sp.factorial(L) == n+1
print("Both kernels recover exact mode coefficients through d=60.")
rng = np.random.default_rng(1525)
def randc(n): return rng.normal(size=n)+1j*rng.normal(size=n)
unit = lambda x: x/np.linalg.norm(x)
eps = np.array([[0,1],[-1,0]])
sigma = np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
for _ in range(20):
    u = unit(randc(2))
    tr = np.array([u@eps@s@u for s in sigma])
    assert abs(np.vdot(tr,tr)-2)<1e-12
print("The raw spin triplet has norm squared 2. Divide by sqrt(2) for an isometry.")
# Independent generic-axis check: directional derivative at tZ via a discrete
# Cauchy integral. Contract all derivative indices into a random matrix.
quad,weights = np.polynomial.legendre.leggauss(12)
nodes,weights=(quad+1)/2,weights/2
angles=np.exp(2j*pi*np.arange(16)/16)
err=0.
for _ in range(5):
    v,w = unit(randc(2))
    Z=np.array([[v,w],[-w.conjugate(),v.conjugate()]])
    R=unit(randc((2,2)))
    terms=[(j,unit(randc(2)),unit(randc(2)),z) for j,z in enumerate(randc(7))]
    def signals(M):
        F=np.zeros((2,2),complex)
        A=np.zeros_like(F)
        for j,x,u,k in terms:
            term=k*np.outer(u,u)*(x@M@u)**j*(j+1)/np.sqrt((j+1)*(j+2)/2)
            A += term
            F += term*(j+2)/np.sqrt(2)
        return np.array([A,F])
    vals=np.array([[signals(t*Z+v*R) for v in angles] for t in nodes])
    for L in range(7):
        exact=sum(k*np.outer(u,u)*(x@Z@u)**(j-L)*(x@R@u)**L*(j-L+1)/np.sqrt((j+1)*(j+2)/2)
                  for j,x,u,k in terms if j>=L)
        D=np.einsum('ijklm,j->iklm',vals,angles**(-L))*factorial(L)/16
        estimates=[np.einsum('i,ijk->jk',weights*nodes*(1-nodes)**L,D[:,1])*np.sqrt(2)/factorial(L)]
        if L:
            estimates.append(np.einsum('i,ijk->jk',weights*nodes*(1-nodes)**(L-1),D[:,0])/factorial(L-1))
        err=max(err,*[np.linalg.norm(v-exact) for v in estimates])
assert err<1e-10
print(f"Mixed axes, Cauchy derivative plus quadrature: max absolute residual {err:.2g}")

# Collinear mode packet on a fixed Hopf axis. Haar projects to the unit disk.
ell=1.7
V=2*pi*pi*ell**3
z=np.sqrt(nodes[:,None])*angles
avg=lambda v: np.dot(weights,v.mean(axis=1))
k=unit(randc(7))
omega=(np.arange(len(k))+2)/ell
def channel(L,ko):
    return sum(c*(d-L+1)*z**(d-L)/np.sqrt((d+1)*(d+2)/2) for d,c in enumerate(ko) if d>=L)
P=sum(abs(channel(L,k))**2 for L in range(len(k)))
A=-.5j*np.sqrt(ell/V)*channel(0,k)
Adot=-.5j*np.sqrt(ell/V)*channel(0,-1j*omega*k)
symp=(1j*(A.conj()*Adot-Adot.conj()*A)).real
T=2*abs(Adot)**2
obs=[avg(P),V*avg(symp),V*avg(T)]
expected=[1,1,np.dot(abs(k)**2,omega)]
assert np.allclose(obs,expected,rtol=0,atol=1e-12)
print("Total P, symplectic norm, Maxwell energy", np.array(obs), "expected",np.array(expected))
assert 2*(1-sp.Rational(5,6))*(2-3*sp.Rational(5,6)) == -sp.Rational(1,6)
print("Local symplectic density at the two-mode witness = -1/6.")

# T from Hilbert variation of real Maxwell action at one point.
eta=np.diag([-1.,1.,1.,1.])
def lagr(H,F):
    return -.25*np.einsum("ac,bd,ab,cd",H,H,F,F)/np.sqrt(-np.linalg.det(H))
err=0
for _ in range(30):
    f=rng.normal(size=(4,4)); f=f-f.T
    h=rng.normal(size=(4,4)); h=(h+h.T)/2
    lower=f@eta@f.T-.25*eta*np.sum(f*(eta@f@eta))
    step=1e-5
    diff=(lagr(eta+step*h,f)-lagr(eta-step*h,f))/(2*step)
    err=max(err,abs(diff+.5*np.sum(lower*h)))
assert err<1e-7
print(f"Metric variation of real Maxwell action, max absolute residual {err:.2g}")
