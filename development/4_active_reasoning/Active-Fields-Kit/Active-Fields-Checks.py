"""Independent finite checks accompanying Active-Fields.md. Requires Python, NumPy, SciPy.
No data downloads. The mathematical arguments in the note are needed for the infinite limits.
"""
from fractions import Fraction as F
import itertools
import sys
import numpy as np
import scipy
from scipy.integrate import solve_ivp, quad
from scipy.linalg import eigvalsh

print("Python",sys.version.split()[0],"NumPy",np.__version__,"SciPy",scipy.__version__)
rng = np.random.default_rng(1514)
def close(a,b,tol=1e-10):
    assert np.allclose(a,b,atol=tol,rtol=tol), (a,b)
def avgq(f):
    return quad(lambda x: 2/np.pi*np.sqrt(1-x*x)*f(x),-1.,1.,
                epsabs=2e-13,epsrel=2e-13,limit=150)[0]
def cheb(j,x):
    return np.sin((j+1)*np.arccos(x))/np.sqrt(1-x*x)
print("\n1. Uniform-axis integral, regulated positive-frequency series, link square")
nodes,weights=np.polynomial.legendre.leggauss(180)
for beta,chi in rng.uniform([-.7,.12],[1.4,2.7],size=(24,2)):
    r=.75*np.exp(-1j*beta)
    mean=np.sum(weights/(1-r*(np.cos(chi)+1j*nodes*np.sin(chi)))**2)/2
    n=np.arange(1,200)
    close(r*mean,np.sum(r**n*np.sin(n*chi)/np.sin(chi)))
    close(r*mean,r/(1-2*r*np.cos(chi)+r*r))
    close(1/(2*(1-np.cos(chi))),1/(2*np.sin(chi/2))**2)
print("24 pairs pass. Projective cross term at chi=pi/2, unit radius, omitting 1/(4 pi^2)")
g=1/np.sqrt(2)
print("square then sum:",round(2*g*g,8),"sum then square:",round((2*g)**2,8))
print("\n2. Static kernel selection. Zonal harmonics, independent quadrature")
for j in range(6):
    lam=j*(j+2)
    for n,m in [(1,j+1),(3,4),(5,5),(3,6),(4,7)]:
        val=avgq(lambda x:cheb(n-1,x)*cheb(m-1,x)*cheb(j,x))
        allowed=(abs(n-m)<=j<=n+m-2 and (n+m+j)%2==0)
        close(val,int(allowed))
        if j<=1: close(val*(3*(n-m)**2-lam),0)
    assert ((j+1)==(1+F(lam,3)))==(j<=1)
assert (F(3*4-8,6)/4)==F(1,6)
print("The constant mode couples with zero residual only for j=0,1 among j=0..5.")
print("\n3. Exact second-order log coefficient vs harmonic-shell energy increments")
# P has spectrum n, R=1. A normalized u has mean square 1.
for j in [0,1,2,3,4,7,12,24]:
    lam=j*(j+2)
    shifts=range(-j,j+1,2)
    D=lambda p:F(p*p,2)-F(lam,6)
    symbol=sum(D(p)**2 for p in shifts)/((j+1)*16)
    target=F(lam*(lam-3),720)
    assert symbol==target
    # One high shell n, summing over all allowed intermediate m=n+p.
    n=100000
    scaled=sum(n**2*float(D(p))**2/(4*(j+1)*(2*n+p)**2) for p in shifts)
    close(scaled,float(target),1e-7)
    print("j=%2d   exact=%-10s   n*increment at n=100000  %.10g"%(j,str(target),scaled))
print("\n4. Nonlinear static log coefficient from large zonal harmonic matrices")
# Unit S3. Fixed angular momentum l block of S2 harmonics has multiplicity 2l+1.
# x=cos(chi) has Gegenbauer tridiagonal entries; use w=1+e(4x^2-1).
# K_nm includes the exactly local Delta w term. Use an output shell well below the cutoff.
def root(A):
    v,Q=np.linalg.eigh(A)
    assert v[0]>0
    return (Q*np.sqrt(v))@Q.T
def shell_values(e,which,buffer):
    top=max(which)+buffer
    totals=np.zeros(len(which))
    for l in range(max(which)):
        n=np.arange(l+1,top+1,dtype=float)
        # Include the virtual step to top+1 when evaluating x^2.
        a=.5*np.sqrt((n-l)*(n+l+1)/(n*(n+1)))
        x=np.diag(a,1)+np.diag(a,-1)
        I=np.eye(len(n))
        w=I+e*(4*(x@x)[:-1,:-1]-I)
        K=(n[:,None]**2+n[None,:]**2)*w/2-8*(w-I)/6
        u=root(w)
        inv=np.linalg.inv(u)
        B=inv@root(u@K@u)@inv
        close(B@w@B,K,1e-8)
        # w^{1/2} (B-P) P^{-1} (B-P) w^{1/2}/4.
        T=(u@(B-np.diag(n)))/np.sqrt(n)
        diagonal=np.sum(T*T,axis=1)/4
        for i,b in enumerate(which):
            if b>l: totals[i]+=(2*l+1)*diagonal[b-l-1]*b
    return totals
for e in [.14,-.11]:
    # |Hess^0 w|^2=(2/3)(1-x^2)^2(w'')^2, Vol(S3)=2pi^2.
    anomaly=avgq(lambda x:2./3*(1-x*x)**2*(8*e)**2/(1+e*(4*x*x-1)))/480
    which=[12,24,48,80]
    shell=shell_values(e,which,18)
    print("e=% .3f    integrated anomaly=%.12g"%(e,anomaly))
    print("  modes",which,"   n*increments",shell)
    assert abs(shell[-1]/anomaly-1)<.002
    close(shell,shell_values(e,which,24),1e-10)
print("\n5. Static tidal and density identities with a nontrivial spatial conformal factor")
# Only the spatial trace-free equation and definitions of densities are imposed here.
# This does not assert a solution with all the Paper III sources.
for c in [.22,-.13]:
    def ode(x,Y): return (Y[1],4*c/(1+c*x*x)*Y[0])
    sol=solve_ivp(ode,[0,1],[1,0],rtol=1e-12,atol=1e-14,dense_output=True,method="DOP853")
    def integrands(x):
        x=abs(x)
        f=1+c*x*x
        fp=2*c*x
        w,wp=sol.sol(x)
        wpp=4*c*w/f
        N=w/f
        Np=wp/f-w*fp/f**2
        Npp=wpp/f-2*wp*fp/f**2-2*c*w/f**2+2*w*fp**2/f**3
        d=1-x*x
        R=6*f*f+4*f*(d*2*c-3*x*fp)-6*d*fp**2
        lapN=f*f*(d*Npp-3*x*Np-d*fp/f*Np)
        rho=(R-6)/(16*np.pi)
        rhoeff=lapN/(4*np.pi)
        H2=2/3*d*d*wpp*wpp
        return np.array([H2/w/(960*np.pi**2), 2/45*rho*rhoeff/f**3,lapN/f**3])
    a,b,zero=[avgq(lambda x: integrands(x)[i])*2*np.pi**2 for i in range(3)]
    close(a,b,1e-12)
    close(zero,0.,1e-11)
    print("c=% .3f    Hessian %.12g     rho rho_eff %.12g"%(c,a,b))
print("\n6. Family character, third order cancellation, and normalization")
odd=[s for s in itertools.product([0,1],repeat=5) if sum(s)%2]
even=[s for s in itertools.product([0,1],repeat=5) if sum(s)%2==0]
for _ in range(60):
    h=rng.integers(-12,13,5)
    h[-1]=-h[:-1].sum()
    x=np.array(odd)@h
    assert x.sum()==0 and (x**3).sum()==0 and (x*x).sum()==4*h@h
    a=h*rng.uniform(0,.55)
    eo=np.exp(1j*(np.array(odd)@a)).mean()
    ee=np.exp(1j*(np.array(even)@a)).mean()
    close(eo,np.cos(a/2).prod()+1j*np.sin(a/2).prod())
    close(ee,eo.conjugate())
Y=np.array(odd)@np.array([-3,-3,2,2,2])/6
T=np.array(odd)@np.array([1,-1,0,0,0])/2
close(T@T/(T@T+Y@Y),3/8)
k=np.sum(np.array(odd)[:,2:],axis=1)
close(Y@(T*T),0)
close((2*k/3-1)@(T*T),0)
close(np.where(k==0,1,1/3)@(T*T),1)  # singlets have zero T_3
print("60 traceless generators, sin^2(theta) =",T@T/(T@T+Y@Y))
print("\n7. Four-edge cycle determinant and open-walk inverse")
# A single elementary oriented square plus its reverse. One phase on the fourth edge.
def adjacency(th):
    A=np.diag(np.ones(3,dtype=complex),1)
    A[3,0]=np.exp(1j*th)
    return A+A.conj().T
t=.09
for theta in [.2,.7,1.9]:
    A=adjacency(theta)
    B=adjacency(0)
    I=np.eye(4)
    close(sum(np.linalg.matrix_power(t*A,k) for k in range(25)),np.linalg.inv(I-t*A))
    close(np.trace(np.linalg.matrix_power(B,4)-np.linalg.matrix_power(A,4)).real/4,
          2*(1-np.cos(theta)))
    delta=sum(t**k*(np.trace(np.linalg.matrix_power(B,k)-np.linalg.matrix_power(A,k))).real/k
              for k in range(1,25))
    close(delta,np.log(eigvalsh(I-t*A)).sum()-np.log(eigvalsh(I-t*B)).sum())
    print("phase %4.1f    determinant cost %.10g   order-4 %.10g"%(theta,delta,2*t**4*(1-np.cos(theta))))
print("\n8. Unobserved-layer elimination on local radial graphs")
# l=0 sector of S3 in the variable sin(chi)*phi, Dirichlet endpoints, ell=1.
# P^2 is the local second difference. Delta w is estimated from P^2 and sin(chi).
# Build a one-slab precision. Join two slabs by eliminating the middle values, then
# double the thickness repeatedly. No target vacuum precision is used in that step.
def eliminate(M,e):
    dx=np.pi/(M+1)
    x=np.arange(1,M+1)*dx
    s=np.sin(x)
    v1=np.sqrt(2/(M+1))*s
    v3=np.sqrt(2/(M+1))*np.sin(3*x)
    w=1+e*(4*np.cos(x)**2-1)
    J=(2*np.eye(M)-np.diag(np.ones(M-1),1)-np.diag(np.ones(M-1),-1))/dx**2
    lap=(w*(J@s)-J@(w*s))/s
    K=.5*(w[:,None]+w[None,:])*J+np.diag(lap/6)
    dt=.15*dx
    D=np.diag(1/(dt*w))
    A=D+dt*K/2
    while dt<24:
        Q=D@np.linalg.solve(2*A,D)
        A,D=A-Q,Q
        dt*=2
    assert np.linalg.norm(D)<1e-6
    # Independent fixed-point formula, only for validation.
    r=np.sqrt(w)
    Kt=r[:,None]*K*r[None,:]
    tau=.15*dx
    check=root(Kt+(tau**2/4)*Kt@Kt)/r[:,None]/r[None,:]
    close(A,check,1e-9)
    return v3@A@v1
e=.0003
for m in (15,31,63,127,255,511):
    deriv=(eliminate(m,e)-eliminate(m,-e))/(2*e)
    print("sites %3d   dB_31/de %.10f   continuum %.10f"%(m,deriv,1/6))
assert abs(deriv-1/6)<2e-5
print("All finite checks passed.")
