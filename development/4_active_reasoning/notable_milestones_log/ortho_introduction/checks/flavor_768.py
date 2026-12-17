"""Verification for Entry 768. Python 3 and NumPy only.
No input files, network or curve fitter. The inverse problem reads three
PDG central values. These are reconstructions, not predicted pole masses.
"""
from itertools import permutations, product
from math import sqrt, pi, cos
import numpy as np
if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
def close(a,b,t=3e-12):
    np.testing.assert_allclose(a,b,rtol=t,atol=t)
def compose(g,h):
    return tuple(g[k-1] for k in h)
def closure(*gens):
    S={(1,2,3,4)}
    while True:
        T=S|{compose(g,h) for g in gens for h in S}
        if T==S:return S
        S=T
def pairing(a,b,c,d):
    return frozenset((frozenset((a,b)),frozenset((c,d))))
match=[pairing(1,2,3,4),pairing(1,3,2,4),pairing(1,4,2,3)]
def induced(g):
    return tuple(match.index(frozenset(frozenset(g[a-1] for a in e) for e in m)) for m in match)
id4=(1,2,3,4)
E=(3,4,1,2)
A=(2,1,3,4)
B=(1,3,2,4)
J=compose(E,A)
K=compose(B,compose(J,B))
C=compose(J,K)
old=closure(E,A)
all4=set(permutations(id4))
assert len(old)==8 and old=={g for g in all4 if induced(g)[0]==0}
assert len(closure(E,A,B))==24
assert J==(4,3,1,2) and K==(4,1,2,3)
assert compose(J,J)==(2,1,4,3) and compose(K,K)==E
assert C==(2,4,3,1) and induced(C)==(1,2,0)
assert compose(C,compose(C,C))==id4
assert len({induced(g) for g in all4})==6
assert len([g for g in all4 if induced(g)==(0,1,2)])==4
quarts=[g for g in all4 if len(closure(g))==4]
assert len(quarts)==6
for j,k in product(quarts,repeat=2):
    assert (len(closure(compose(j,k)))==3)==(compose(j,j)!=compose(k,k))
print('24 slot relabelings, 8 stabilizers, 4-element kernel and all 36 ordered quarter pairs passed.')

# Explicit real split Clifford algebra via exterior multiplication and contraction on R^4.
def ext(i):
    L=np.zeros((16,16),int)
    for a in range(16):
        if not (a>>i)&1:
            L[a|(1<<i),a]=(-1)**((a&((1<<i)-1)).bit_count())
    return L
ex=[ext(i) for i in range(4)]
ga=[q+q.T for q in ex]+[q-q.T for q in ex]
vol=np.eye(16,dtype=int)
for i,a in enumerate(ga):
    vol=vol@a
    for j,b in enumerate(ga):
        close(a@b+b@a,2*(i==j)*(1 if i<4 else -1)*np.eye(16))
close(vol@vol,np.eye(16))
assert np.trace(vol)==0
for a in ga:close(a@vol,-vol@a)
# Restrict to the complexified four SU(2) doublet factors. Compute torus
# weights in Spin(4) x Spin(4) directly from the 16 Clifford components.
H=[.5j*ga[i]@ga[i+1] for i in (0,2,4,6)]
Q=[H[0]+H[1],H[0]-H[1],H[2]+H[3],H[2]-H[3]]
def pair_weights(i,j):
    return {tuple((a if k==i else b if k==j else 0) for k in range(4))
            for a,b in product((-1,1),repeat=2)}
blocks=[]
for chirality in [1,-1]:
    weights=set()
    for signs in product((-1,1),repeat=4):
        P=(np.eye(16)+chirality*vol)/2
        for a,hh in zip(signs,H):P=P@(.5*np.eye(16)+a*hh)
        if abs(np.trace(P))>.5:
            weights.add(tuple(int(np.trace(P@q).real.round()) for q in Q))
    assert len(weights)==8
    blocks.append(weights)
assert pair_weights(0,2)|pair_weights(1,3) in blocks
assert pair_weights(0,3)|pair_weights(1,2) in blocks
print('Cl(4,4), chiral signs and two half-spin decompositions passed.')

# Internal quarter turns. Conjugating the Pauli directions cycles x -> y -> z.
P=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
Qx,Qy,Qz=[(np.eye(2)-1j*s)/sqrt(2) for s in P]
rot=Qx@Qy
close(np.linalg.matrix_power(rot,3),-np.eye(2))
for i,s in enumerate(P):
    close(rot@s@rot.conj().T,P[(i+1)%3])
# The full 4-dimensional tensor product has two copies of the trivial
# character and a conjugate pair for this order-three adjoint action.
print('Internal spin lift and cyclic adjoint action passed.')

w=np.exp(2j*pi/3)
T=np.roll(np.eye(3),-1,axis=0)
Z=np.diag([1,w,w*w])
basis=np.array([[w**(i*j) for j in range(3)] for i in range(3)])/sqrt(3)
I=np.eye(3)
close(T@Z,w*Z@T)
close(T@basis,basis@Z)
close(Z@basis,basis@T.T)
mirror=I[[0,2,1]]
signs=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
def avg(X):
    return sum(np.diag(v)@X@np.diag(v) for v in signs)/4
def triangle(p,q,phases=(0.,0.)):
    def rays(r,phase):
        return np.array([[sqrt(r),sqrt(1-r)*w**j*np.exp(1j*phase)] for j in range(3)])
    U,V=rays(p,phases[0]),rays(q,phases[1])
    L=np.asarray([np.outer(u,v.conj()) for u,v in zip(U,V)])
    X=np.array([[np.vdot(a,b) for b in L] for a in L])
    return X,L,U,V
def weights(p,q):
    return np.array([p*q+(1-p)*(1-q),p*(1-q),(1-p)*q])
def circ(h):
    return I+h*T+h.conjugate()*T.T
def hol(X):return X[0,1]*X[1,2]*X[2,0]
def recover(d,f,g):
    disc=d*d-4*f*g
    if disc < -1e-13:raise ValueError("No two-spinor solution with those labels")
    for k in (1,-1):
        z=(d+k*sqrt(max(0,disc)))/2
        yield z+f,z+g
rng=np.random.default_rng(768)
for _ in range(256):
    p,q=rng.uniform(size=2)
    X,L,U,V=triangle(p,q,rng.uniform(-pi,pi,2))
    h=(p+(1-p)*w)*(q+(1-q)*w.conjugate())
    x,y=2*p-1,2*q-1
    close(h,(1+3*x*y+1j*sqrt(3)*(y-x))/4)
    close(abs(h)**2,(1+3*x*x)*(1+3*y*y)/16)
    close(X,circ(h))
    ell=weights(p,q)
    close(basis.conj().T@X@basis,np.diag(3*ell))
    close(X@X,basis@np.diag((3*ell)**2)@basis.conj().T)
    close(np.dot(ell,ell),(1+2*abs(h)**2)/3)
    close(np.linalg.det(X),1-3*abs(h)**2+2*(h**3).real)
    close(np.linalg.det(X),27*np.prod(ell))
    close(hol(X),h**3)
    close(hol(X),hol(U.conj()@U.T)*np.conj(hol(V.conj()@V.T)))
    close(triangle(q,p)[0],mirror@X@mirror.T)
    close(triangle(1-q,1-p)[0],X)
    for a,b in recover(*ell):close(ell,weights(a,b))
    phases=np.diag(np.exp(1j*rng.uniform(0,2*pi,3)))
    close(hol(phases.conj().T@X@phases),hol(X))
    close(avg(X),I)
    # A single readout retains the three spectral poles with equal weights.
    D=X@X
    z=1.4+.7j
    close(avg(np.linalg.inv(z*I-D)),np.mean(1/(z-(3*ell)**2))*I)
    close(avg(D),np.trace(D)*I/3)
    close((X+X.conj())/2,circ(h.real))
    close(T@D,D@T)
    # Projector neutrality commutes with the flavor mass.
    charge=-np.kron(np.diag([0,1]),I)
    Y=np.kron(np.eye(2),D)
    close(Y@charge,charge@Y)
    for j in range(3):
        a=2*pi*j/3+np.angle(h)
        close((1+cos(a-pi/4))*(1+cos(a+pi/4)),.5*(1+sqrt(2)*cos(a))**2)
print('256 pairs of seeds: Gram, loop, pole, charge, rephasing, inversion and two-factor checks passed.')

# Reproduce all mass numbers in the note, in tau, electron, muon order.
data=np.array([1776.93,.51099895069,105.6583755])
errs=np.array([.09,.00000000016,.0000023])
def inversions(m):
    v=np.sqrt(m)
    d,f,g=v/v.sum()
    h=d+w.conjugate()*f+w*g
    return np.r_[np.dot(v,v)/v.sum()**2,abs(h)**2,np.angle(h),3*np.angle(h)]
r=np.sqrt(data)
parts=r/r.sum()
delta=2/9
k=inversions(data)
errors=np.linalg.norm([(inversions(data+u)-inversions(data-u))/2 for u in np.diag(errs)],axis=0)
print('PDG 2026 K, |h|^2, delta, Phi',k,'approx standard errors',errors)
print('Fractions',parts,'mass coefficient MeV',(r.sum()/3)**2)
for a,b in recover(*parts):
    print('Inverse weights %.12f %.12f'%(a,b))
    X=triangle(a,b)[0]
    close((r.sum()/3)**2*np.diag(basis.conj().T@X@X@basis),data,t=2.e-12)
    close(hol(X),X[0,1]**3)
ratios=[parts[i]**2/(4*parts[(i+1)%3]*parts[(i+2)%3]) for i in range(3)]
print('Orthogonal control, required 1:',ratios)
assert min(abs(z-1) for z in ratios)>.12
# Orthogonal selectors obey the constraint identically.
for p in np.linspace(.01,.99,51):
    d,f,g=weights(p,1-p)
    close(d*d,4*f*g)
    X,L,U,V=triangle(p,1-p,(0,pi))
    close(np.trace(L,axis1=1,axis2=2),0)
s=r[1];y=r[2]
tau=(2*(s+y)+sqrt(3*(s*s+4*s*y+y*y)))**2
print('Koide alone, heavy root in MeV',tau)
template=1+sqrt(2)*np.cos(delta+np.arange(3)*2*pi/3)
mt=data[1]*(template/template[1])**2
print('Ideal template using electron scale',mt,'muon error in MeV',mt[2]-data[2])
R=(template[2]/template[1])**2
gap=(data[2]**2-R*data[1]**2)/(R*data[1]-data[2])
coef=data[1]*(1+data[1]/gap)/template[1]**2
pred=2*coef*template**2/(1+np.sqrt(1+4*coef*template**2/gap))
close(pred[1:],data[1:])
print('Single equal-hop finite-gap check, gap in TeV, tau in MeV',gap/1e6,pred[0])
for angle in np.linspace(0,pi/12,37):
    h=np.exp(1j*angle)/sqrt(2)
    X=circ(h)
    close(np.trace(X@X)/np.trace(X)**2,2/3)
    close(np.linalg.det(X),-.5+cos(3*angle)/sqrt(2))
    assert np.linalg.eigvalsh(X)[0]>-1e-12
print('Positive Koide arc and determinant endpoint passed.')


# Projective half-angle scaling on each seed. This is a new matching
# to the dilation parameter in 767, not a consequence of the metric.
p0,q0=next(recover(*parts))
def move(p,eps):
    return p/(p+(1-p)*eps**2)
def rap(p):
    return .5*np.log(p/(1-p))
A,B=rap(p0),rap(q0)
sig,delta_r=A+B,A-B
print('Half log odds A, B, sum, difference:',A,B,sig,delta_r)
close(np.cosh(sig),np.sqrt(ratios[0]))
close(np.exp(4*delta_r),data[1]/data[2])
for eps in [.125,.25,.5,1.,2.,4.,8.]:
    p,q=move(p0,eps),move(q0,eps)
    d,f,g=weights(p,q)
    aa,bb=rap(p),rap(q)
    close(aa+bb,sig-2*np.log(eps))
    close(aa-bb,delta_r)
    close(f*f/(g*g),data[1]/data[2])
    close(d*d/(f*g),4*np.cosh(aa+bb)**2)
    close(np.array([d,f,g])*4*np.cosh(aa)*np.cosh(bb),
          [2*np.cosh(aa+bb),np.exp(aa-bb),np.exp(bb-aa)])
    close(move(move(p0,eps),.56),move(p0,.56*eps))
    print('eps %g, tau/sqrt(e mu) = %.7f, e/mu = %.10f'%(eps,d*d/(f*g),f*f/(g*g)))
print('Common and relative localization identities passed.')


# Bloch tetrahedron, exact maximal product bound and signed quarter-turn comparison.
tet=signs/sqrt(3)
close(tet@tet.T,4*np.eye(4)/3-np.ones((4,4))/3)
def cost_product(ns):
    return np.prod([(1-ns[i]@ns[j])/2 for j in range(4) for i in range(j)])
close(cost_product(tet),(2/3)**6)
for seed in rng.normal(size=(200,4,3)):
    assert cost_product(seed/np.linalg.norm(seed,axis=1)[:,None]) <= (2/3)**6+1e-12
for i,j,k in [(1,2,3),(2,3,1),(3,1,2)]:
    close((tet[0]+tet[i])@(tet[0]+tet[j]),0)
def xyz(U):
    return np.array([np.trace(s@U)/2 for s in P]).real
for j in range(4):
    n=tet[j]
    S=sum(r*z for r,z in zip(n,P))
    close(xyz(rot@S@rot.conj().T),tet[[0,2,3,1][j]])
for a,b in product([1/3,2/3],repeat=2):
    close(np.dot(weights(a,b),weights(a,b)),11/27)
close(np.dot(weights(1,(1+1/sqrt(3))/2),weights(1,(1+1/sqrt(3))/2)),2/3)
# A change of polar chart can move the apparent partner without breaking the deck law.
def F(angle):return angle+.21*np.sin(angle)
def partner(x):
    a,b=0.,pi
    for _ in range(65):
        z=(a+b)/2
        if F(z)<pi-F(x):a=z
        else:b=z
    return (a+b)/2
for x in np.linspace(0,pi,81):
    close(F(x)+F(partner(x)),pi)
    close(partner(partner(x)),x)
print('Tetrahedron, reference-node rotation, symmetric-sector controls and skew partner passed.')

