"""Numerical pressure, harmonic and Ward checks independent of the author's scripts.
Python 3, numpy, scipy. Run with OPENBLAS_NUM_THREADS=1. Norms hbar=c=ell=1,
Haar probability measure. These are finite checks of the argument in the note.
"""
import math
import numpy as np
import scipy
from scipy.linalg import expm
from scipy.spatial.transform import Rotation
from numpy.polynomial.legendre import leggauss
rng = np.random.default_rng(231523)
print("numpy",np.__version__,"scipy",scipy.__version__)
stats={}
def check(key,err,tol=3e-10):
    er=float(np.max(np.abs(err)))
    if not er<tol: raise AssertionError((key,er,tol))
    num,worst=stats.get(key,(0,0))
    stats[key]=num+1,max(er,worst)
def vnorm(v):
    return v/np.linalg.norm(v)
def vec(n):
    return vnorm(rng.normal(size=n)+1j*rng.normal(size=n))
def spins(d):
    m=np.arange(d+1)*(-1.)+d/2
    plus=np.diag(np.sqrt(np.arange(1,d+1)*np.arange(d,0,-1)),1)
    return np.array([(plus+plus.T)/2,(plus-plus.T)/(2j),np.diag(m)])
J=spins(2)
def dot(a,b):return np.einsum("i,i...->...",a,b)
def coherent(d,v):  # up along v
    return np.linalg.eigh(dot(v,spins(d)))[1][:,-1]
def proj(v):return np.outer(v,v.conj())
def cg(d): # unit-norm rows. Highest weight column via J_tot^2 at fixed m=1.
    A=np.array([np.kron(x,np.eye(d+3)) for x in spins(d)])
    B=np.array([np.kron(np.eye(d+1),x) for x in spins(d+2)])
    G=A+B
    ii=np.where(np.diag(G[2])==1)[0]
    vals,U=np.linalg.eigh(sum(g@g for g in G)[np.ix_(ii,ii)])
    check("CG eigenvalue",vals[0]-2)
    u=np.zeros((d+1)*(d+3),complex)
    u[ii]=U[:,0]
    u*=np.sign(u[d*(d+3)].real)
    lower=(G[0]-1j*G[1])/math.sqrt(2)
    C=np.stack([u,lower@u,lower@lower@u]).conj()
    check("intertwining",J@C-C@G)
    check("coisometry",C@C.conj().T-np.eye(3))
    check("curl identity",2*C-2*sum(J[i]@C@A[i] for i in range(3))-(d+2)*C)
    return C*np.sqrt((d+1)*(d+3)/3)
def stress(am):
    rho=np.vdot(am,am).real
    F=np.array([np.vdot(am,j@am).real for j in J])
    P=np.array([[np.vdot(am,(x@y+y@x)@am).real for y in J] for x in J])-rho*np.eye(3)
    return rho,F,P
def checks(d):
    C=cg(d)
    md=spins(d)
    # direct quadrature on the sphere of the other Hopf directions
    moment=np.zeros((4,d+1,d+1),complex)
    qn=2*d+7
    for x,w in zip(*leggauss(d+3)):
        for phi in np.arange(qn)*2*np.pi/qn:
            v=np.array([math.sqrt(1-x*x)*math.cos(phi),math.sqrt(1-x*x)*math.sin(phi),x])
            Q=proj(coherent(d,v))*(d+1)
            moment+=np.einsum('i,jk->ijk',np.r_[1,v],Q)*(w/2/qn)
    check("energy",moment[0]-np.eye(d+1))
    check("other three charges",moment[1:]-md/(1+d/2))
    # rank via generic spin coherent projectors
    keys=[proj(coherent(d+2,vnorm(rng.normal(size=3)))).ravel() for _ in range(3*(d+3)**2)]
    check("tomographic rank",np.linalg.matrix_rank(keys)-(d+3)**2)
    for _ in range(12):
        n=vnorm(rng.normal(size=3))
        om=rng.normal(size=3)
        R=Rotation.from_rotvec(om).as_matrix()
        v=-R@n
        L=expm(1j*dot(om,md))
        M=C@np.kron(L,np.eye(d+3))
        a=vec(d+1)
        amp=M@np.kron(a,coherent(d+2,n))
        rho,F,P=stress(amp)
        check("local coherent density",rho-(d+1)*abs(np.vdot(coherent(d,v),a))**2)
        check("null flux",F-rho*n)
        check("null pressure",P-rho*proj(n))
        b=vnorm(rng.normal(size=3))
        check("localized lobe",np.linalg.norm(M@np.kron(coherent(d,b),coherent(d+2,n)))**2-(d+1)*((1+b@v)/2)**d)
        # General entangled input in the shell, not necessarily a null field.
        amp=M@vec(M.shape[1])
        rho,F,P=stress(amp)
        check("trace",rho-np.trace(P))
        w=0.93*b
        check("causal measured flux",max(0,np.linalg.norm(F-P@w)-(rho-F@w)))
        # finite-difference curl using q -> q exp(+i h sigma_i), in signed right axes.
        h=1.e-5
        derivs=np.array([C@np.kron((expm(-2j*h*j)-expm(2j*h*j))/(2*h)@L,np.eye(d+3)) for j in md])
        check("curl finite difference",2*M-1j*sum(s@D for s,D in zip(J,derivs))-(d+2)*M,2e-7)
    return C
maps=[checks(d) for d in range(7)]
# Full three-sphere quadrature for the dipole sum rule. No oscillator factors used.
def sympower(q,d):
    # coefficients of (a x+c y)^(d-k) (b x+d y)^k on normalized symmetric powers
    if d==0:return np.ones((1,1),complex)
    r=np.zeros((d+1,d+1),complex)
    for k in range(d+1):
        for i in range(d-k+1):
            for h in range(k+1):
                r[i+h,k]+=math.sqrt(math.comb(d,k)/math.comb(d,i+h))*math.comb(d-k,i)*math.comb(k,h)*q[0,0]**(d-k-i)*q[1,0]**i*q[0,1]**(k-h)*q[1,1]**h
    return r
nmax=4
Ns=[(d+1)*(d+3) for d in range(nmax+1)]
T=sum(Ns)
idx=np.cumsum([0]+Ns)
dip=np.zeros((4,T,T),complex)
eng=np.zeros((T,T),complex)
g=2*nmax+3
for x,w in zip(*leggauss(nmax+2)):
    for a in np.arange(g)*2*np.pi/g:
        for b in np.arange(g)*2*np.pi/g:
            z=np.sqrt((1+x)/2)*np.exp(1j*a)
            y=np.sqrt((1-x)/2)*np.exp(1j*b)
            q=np.array([[z,y],[-y.conjugate(),z.conjugate()]])
            U=np.hstack([math.sqrt(d+2)*maps[d]@np.kron(sympower(q.conj().T,d),np.eye(d+3)) for d in range(nmax+1)])
            mat=U.conj().T@U*w/(2*g*g)
            eng+=mat
            dip+=np.einsum("i,jk->ijk",[z.real,z.imag,y.real,y.imag],mat)
energies=np.repeat(np.arange(2,nmax+3),Ns)
check("integrated full energy",eng-np.diag(energies))
check("dipole selection",dip*(abs(energies[None,:]-energies[:,None])!=1))
def block(i):return slice(idx[i],idx[i+1])
for d in range(nmax):
    hi=dip[:,block(d+1),block(d)]
    check("dipole up norm",sum(a.conj().T@a for a in hi)-(d+2)*(d+4)/2*np.eye(Ns[d]))
    check("dipole down norm",sum(a@a.conj().T for a in hi)-(d+1)*(d+3)/2*np.eye(Ns[d+1]))
    check("highest dipole element",abs((hi[0]+1j*hi[1])[(d+1)*(d+4),d*(d+3)])-np.sqrt((d+1)*(d+3)))
def ward(D):
    H=np.diag(energies)
    return sum(X@(H@X-X@H)-(H@X-X@H)@X for X in D)-4*H
# omit upper boundary in finite compression
check("Ward full matrices below cutoff",ward(dip)[:idx[-2],:idx[-2]])
for r in [0.,.3,.8,1.]:
    rr=r**abs(energies[None,:]-energies[:,None])
    check("Ward defect for partial coherence",ward(rr*dip)[block(0),block(0)]-8*(r**2-1)*np.eye(3))
    check("Gram positivity",min(0,np.linalg.eigvalsh(rr)[0]))
# Berger metric. Weyl matrix in the d=1 Peter-Weyl block.
sigma=2*spins(1)
for t in [1.,1/3,1.5,4.,5.]:
    constant=1/t+t/2
    weyl=constant*np.eye(4)+sum(np.kron(P,P)/scale for P,scale in zip(sigma,(1,1,t)))
    check("Berger eigenvalues",np.linalg.eigvalsh(weyl)-sorted([t/2-2,t/2+2,t/2+2/t,t/2+2/t]))
    if t==1/3: print("t=1/3, constant",constant,"d=1 spectrum",np.linalg.eigvalsh(weyl))
for name,(n,err) in stats.items(): print(f"{name:38s} {n:4d}  max abs error {err:.3g}")
print("PASS",len(stats),"groups,",sum(v[0] for v in stats.values()),"comparisons")

