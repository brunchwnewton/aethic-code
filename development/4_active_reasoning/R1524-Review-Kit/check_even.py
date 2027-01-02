"""R1524 supplementary tests, no dependence on the author's scripts.
Normalized Haar: z = z_1 is uniform on the unit disk. ell = hbar = 1.
Uses random *complex* Gram matrices, dephasing and parity markers.
"""
import math, numpy as np
from numpy.polynomial.legendre import leggauss
from collections import defaultdict
rng=np.random.default_rng(152424)
stat=defaultdict(lambda:[0,0])
def check(k,x,tol=1e-10):
    e=np.max(np.abs(x))
    if not e<tol: raise AssertionError((k,e,tol))
    stat[k][0]+=1
    stat[k][1]=max(stat[k][1],e)
def make(kind,N):
    if kind=='common':
        return np.ones((N,1))
    if kind=='parity':
        return np.eye(2)[np.arange(N)%2]
    if kind=='phases':
        return np.exp(1j*np.arange(N)[:,None]*.21)
    if kind=='random':
        v=rng.normal(size=(N,4))+1j*rng.normal(size=(N,4))
        return v/np.linalg.norm(v,axis=1)[:,None]
    if kind=='fine':
        v=np.ones((N,1))
        v[min(N-1,4)]=-1
        return v
def test(r,kind):
    N=math.ceil(math.log(1.e-15)/math.log(r))+15
    u=make(kind,N)
    C=u.conj()@u.T
    a=np.arange(N)
    x,w=leggauss(36)
    z=(np.sqrt((1+x[:,None])/2)*np.exp(2j*np.pi*np.arange(144)/144)).ravel()
    w=np.repeat(w/2/144,144)
    mean=lambda mat:w@mat
    # Construct the direct energy and the traced probability from their
    # distinct amplitudes. The inner product of markers is not imposed a second time.
    h=(a+1)*(a+2)/2
    V=(r*z[:,None])**a
    amp=(V*h)@u
    rho=2*(1-r*r)**3*np.sum(abs(amp)**2,axis=1)
    P=np.zeros(len(z))
    for l in range(N):
        v=(V[:,:N-l]*(a[:N-l]+1))@u[l:]
        P+=r**(2*l)*np.sum(abs(v)**2,axis=1)
    P*=(1-r*r)**3
    H=(2+r*r)/(1-r*r)
    check("total energy",mean(rho)-H)
    check("total chance",mean(P)-1)
    w1=(z-r)/(1-r*z)
    D=abs(1-r*z)**2/(1-r*r)
    phi=0.
    for shift in range(1,N):
        coeff=(1-r*r)**3*h[:-shift]*r**(2*a[:-shift])
        phi+=2*r**(2*shift)/shift*(coeff@(1-np.diag(C,-shift).real))
    check("likelihood excess",mean((P-D**-2)*np.log(D))-phi)
    m=mean(abs(w1)**2*P)
    # Computed independently from the squared distances of marker vectors.
    delta=0.
    for l in range(N):
        U=u[l:]
        b=a[:N-l]+1
        # each new term b brings in all a < b.
        pair=np.sum(abs(U[:,None]-U[None,:])**2,axis=-1)
        cum=np.cumsum(np.tril(pair,-1)@b*b)
        delta+=np.sum(r**(2*(l+b-1))*cum/(b*(b+1)))
    delta*=(1-r*r)**4
    check("even chance sum of squares",m-.5-delta)
    # det of q,-q event symmetrization is m(1-m)
    check("cubic deficit",4*m*(1-m)-(1-4*delta**2))
    a2=h*(1-r*r)**3*r**(2*a)
    E=mean(D*rho)
    deficit=np.sum(a2[:-1]*(a[:-1]+3)*(1-np.diag(C,-1).real))
    check("transported energy",E-2-2*r*r*deficit/(1-r*r))
    check("even energy moment",mean(D*rho*(1-abs(w1)**2))-1)
    check("reference weighted energy balance",mean(w1.real*D*rho)+r*(1+r*r)/(1-r*r)*deficit)
    if kind=='common':
        check("fixed raw energy as a log weight",mean(w1*rho)/H-r/(2+r*r))
        check("coherent chance balance",mean(w1*P))
    if kind=='parity':
        v=(2*r/(1+r*r))**2
        gap=.25-.5*(1-v)*(v+(1-v)*np.log1p(-v))/v**2
        check("parity mixture",m-.5-gap)
    # Projected closed-lift polynomial moment m_C, even at origin.
    m0=mean(z**2*P)
    if kind in ('common','parity'):
        check("matching even data at old origin",m0-r*r)
    check("normalized markers",np.diag(C)-1)
    if abs(r-.5)<1e-12:
        print(f"{kind:12s}  own mean |w1|^2, probability={m:.10f}   energy={1-1/E:.10f}  E'={E:.9f}")
for r in [.14,.35,.5,.64]:
    for kind in ['common','parity','phases','fine','random']:
        test(r,kind)
# Dirac ultralocal quadratic forms. The identity and chirality span the
# commutant of the spatial alphas, only the identity when beta is included.
sig=[np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.diag([1,-1])]
alpha=[np.kron(sig[2],s) for s in sig]
beta=np.kron(sig[0],np.eye(2))
for g,k in [(alpha,2),(alpha+[beta],1)]:
    A=np.vstack([np.kron(np.eye(4),m)-np.kron(m.T,np.eye(4)) for m in g])
    check("Dirac commutant dimension",16-np.linalg.matrix_rank(A)-k)
for k,(n,err) in stat.items(): print(f'{k:49s} {n:3d} {err:.3g}')
print("PASS",len(stat),"groups,",sum(n for n,_ in stat.values()),"comparisons")

