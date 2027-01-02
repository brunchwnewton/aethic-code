"""Independent regression tests for Prop.14(d), normalized coherent family, and its scope."""
import numpy as np
from math import comb,sqrt
rng=np.random.default_rng(2401456)
def sym(z,d):
    return np.array([sqrt(comb(d,i))*z[0]**(d-i)*z[1]**i for i in range(d+1)])
def rand():
    v=rng.normal(size=2)+1j*rng.normal(size=2)
    return v/np.linalg.norm(v)
def packet():
    x,u=rand()*rng.uniform(.12,.84),rand()
    return np.concatenate([sqrt(comb(d+2,2))*np.kron(sym(x,d),sym(u,d+2)) for d in range(3)])*(1-np.vdot(x,x).real)**1.5
probes=np.array([packet() for _ in range(1100)])
a,b=np.triu_indices(26)
r,s=np.triu_indices(26,1)
M=np.einsum('ni,nj->nij',probes.conj(),probes)
tomo=np.hstack([M[:,a,b].real,M[:,r,s].imag])
rank=lambda m: int(np.linalg.matrix_rank(m,tol=1e-9))
print("Realizable probes",rank(probes),rank(tomo))
assert rank(probes)==26 and rank(tomo)==676
print("singular extremes",np.linalg.svd(tomo,compute_uv=False)[[0,-1]])
# p=2 desired extension to k=1 fails already at the level perpendicular to Z.
for k,p in [(1,2),(1,3),(2,2),(3,2),(3,3)]:
    entry=(k-p)/k
    print("k,p,degree-one transverse element",k,p,entry)
    assert (entry>=0)==(k>=p)
# Aligned probabilities for degrees d=0,...,12. Haar marginal x=|z|^2 is uniform.
nodes,w=np.polynomial.legendre.leggauss(40)
x=(nodes+1)/2
for d in range(13):
    h=comb(d+2,2)
    prob=sum((a+1)**2*x**a for a in range(d+1))/h
    energy=(d+1)*x**d
    assert abs(.5*(w@prob)-1)<1e-13 and abs(.5*(w@energy)-1)<1e-13
t=.1
print("x<1/10, d=1", (t+2*t*t)/3,t*t)
# General scalar fixed-view weights k>=2. Verify event-level loss in a compact finite sum.
for k in [2,3,4,5]:
 for r in [.3,.59]:
    N=96
    F=np.arange(N)
    b=[comb(k+L-3,L) if k>2 else int(L==0) for L in range(N)]
    G=(1-r*r)**(k-2)*sum(c*r**(2*L) for L,c in enumerate(b))
    assert abs(G-1)<1.e-11
    # Each level at fixed k splits into through-degree m and residual L, d=m+L
    for d in range(25):
        assert sum((d-L+1)*b[L] for L in range(d+1))==comb(k+d-1,d)
print("PASS aligned projection rank, sign obstruction, node profiles, residual multiplicities")

