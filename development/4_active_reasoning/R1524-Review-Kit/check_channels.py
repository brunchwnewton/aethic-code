"""Extra R1524 checks: all-axis probability channels and fixed-data balance.
Run with python -I -B check_channels.py (NumPy only). Use ell=c=hbar=1,
Haar probability measure on SU(2), x-axis labels in a signed Hopf frame.
"""
import math
import numpy as np
from numpy.polynomial.legendre import leggauss

rng=np.random.default_rng(152406)
errs={}
def check(label,x,tol=1.e-9):
    e=float(np.max(abs(np.asarray(x))))
    if not e<tol: raise AssertionError((label,e,tol))
    n,worst=errs.get(label,(0,0.0))
    errs[label]=(n+1,max(e,worst))
def spinor():
    z=rng.normal(size=2)+1j*rng.normal(size=2)
    return z/np.linalg.norm(z)
def sympow(z,n):
    return np.array([np.sqrt(math.comb(n,k))*z[0]**(n-k)*z[1]**k for k in range(n+1)])
def J(n):
    k=np.arange(1,n+1)
    plus=np.diag(np.sqrt(k*(n+1-k)),1)
    return np.array([plus+plus.T,1j*(plus.T-plus),np.diag(n-2*np.arange(n+1))])/n
sigma=J(1)
def h(d):
    return (d+1)*(d+2)/2
def point(z1,z2):
    return np.array([[z1,z2],[-np.conj(z2),np.conj(z1)]])
def basis(d,a,u,q):
    x=q.conj().T@a
    z=x[0]*u[1]-x[1]*u[0]
    return z, [np.outer(sympow(a,l),sympow(u,l+2)) for l in range(d+1)]
def channels(terms,q,t,dt=0):
    N=max(d for d,*_ in terms)
    out=[np.zeros((l+1,l+3),complex) for l in range(N+1)]
    F=np.zeros(3,complex)
    for d,a,u,c in terms:
        z,B=basis(d,a,u,q)
        amp=c*np.exp(-1j*(d+2)*t)
        F+=amp*np.sqrt(2*h(d))*z**d*sympow(u,2)
        for l in range(d+1):
            out[l]+=amp*((-1j*(d+2))**dt)*(d-l+1)/np.sqrt(h(d))*z**(d-l)*B[l]
    return out,F
def current(terms,q,t):
    V,F=channels(terms,q,t)
    p=sum(np.vdot(X,X).real for X in V)
    j=sum(np.einsum("la,iab,lb->i",X.conj(),J(l+2),X).real for l,X in enumerate(V))
    return p,j
# Direct sphere integration using Euler angles and uniform |q_11|^2.
D=5
g=2*D+3
terms=[(d,spinor(),spinor(),rng.normal()+1j*rng.normal()) for d in range(D+1) for _ in range(2)]
norm=sum(np.vdot(sympow(a,d),sympow(b,d))*np.vdot(sympow(u,d+2),sympow(v,d+2))*np.conj(c)*f
         for d,a,u,c in terms for e,b,v,f in terms if d==e).real
terms=[(d,a,u,c/np.sqrt(norm)) for d,a,u,c in terms]
ints=np.zeros(D+1)
for x,w in zip(*leggauss(D+2)):
    for th in np.arange(g)*2*np.pi/g:
        for ph in np.arange(g)*2*np.pi/g:
            q=point(np.sqrt((1+x)/2)*np.exp(1j*th),np.sqrt((1-x)/2)*np.exp(1j*ph))
            V,_=channels(terms,q,.23)
            ints+=np.array([np.vdot(X,X).real for X in V])*w/(2*g*g)
check("full packet normalization",ints.sum()-1)
for l in range(D+1):
    wt=sum((d-l+1)/h(d)*np.vdot(sympow(a,d),sympow(b,d))*np.vdot(sympow(u,d+2),sympow(v,d+2))*np.conj(c)*f
            for d,a,u,c in terms for e,b,v,f in terms if d==e and d>=l)
    check("integrated channel weight",ints[l]-wt)
for _ in range(10):
    q=point(*spinor())
    t=rng.random()
    p,j=current(terms,q,t)
    check("causal flux",max(0,np.linalg.norm(j)-p))
    dV,F=channels(terms,q,t,1)
    check("Maxwell field from direct channel",1j*dV[0][0]/np.sqrt(2)-F)
    h0=2.e-5
    tp=(current(terms,q,t+h0)[0]-current(terms,q,t-h0)[0])/(2*h0)
    div=0
    for i,s in enumerate(sigma):
        qa=q@(np.cos(h0)*np.eye(2)+1j*np.sin(h0)*s)
        qb=q@(np.cos(h0)*np.eye(2)-1j*np.sin(h0)*s)
        div+=(current(terms,qa,t)[1][i]-current(terms,qb,t)[1][i])/(2*h0)
    check("continuity on mixed-axis packet",tp+div,1.e-7)
    u=spinor()
    n=np.einsum("a,iab,b->i",u.conj(),sigma,u).real
    aligned=[(d,a,u,c) for d,a,_,c in terms]
    p,j=current(aligned,q,t)
    check("aligned flux",j-p*n)
# Test chance balance by direct integration over z in disk, independent of the sums.
for r in (.21,.42,.6):
    x,w=leggauss(52)
    grid=np.arange(128)*2*np.pi/128
    z=(np.sqrt((1+x[:,None])/2)*np.exp(1j*grid)).ravel()
    m=np.repeat(w/(2*128),128)
    f=(z-r)/(1-r*z)
    Dopp=abs(1-r*z)**2/(1-r*r)
    e=2/Dopp**3
    check("fixed raw energy drift",m@(e*f)/(m@e)-r/(2+r*r))
    check("reweighted energy drift",m@(e*f*Dopp))
    N=64
    s=np.arange(N)
    a=(1-r*r)**3 * r**(2*s)*h(s)
    mark=rng.normal(size=(N,3))+1j*rng.normal(size=(N,3))
    mark/=np.linalg.norm(mark,axis=1)[:,None]
    for u in (np.ones((N,1)),mark):
        C=u.conj()@u.T
        P=np.zeros(z.shape)
        for l in range(N):
            if r**(2*l)<1.e-17:break
            A=np.zeros((z.size,u.shape[1]),complex)
            # Horner expansion of the Lth channel
            for i in range(N-1,l-1,-1):
                A*= (r*z)[:,None]
                A+= (i-l+1)*u[i]
            P+=(1-r*r)**3*r**(2*l)*np.sum(abs(A)**2,axis=1)
        check("kernel chance normalization",m@P-1)
        for k in (1,2,4):
            check("chance moments",m@(P*z**k)-r**k*a[:-k]@C.diagonal(-k))
        defect=-(1-r*r)*sum(r**(2*k-1)*(a[:-k]@(1-C.diagonal(-k))) for k in range(1,N))
        check("fixed logarithmic drift",m@(P*f)-defect)
for key,(n,e) in errs.items():print(f"{key:42s} {n:3d}  {e:.3g}")
print("PASS",len(errs),"groups,",sum(n for n,e in errs.values()),"comparisons")
