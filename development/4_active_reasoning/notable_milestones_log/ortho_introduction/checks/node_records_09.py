"""Reproduce spin, polarized light and finite record tests. Python 3 + NumPy."""
from itertools import product
import numpy as np
if not __debug__:raise RuntimeError("Assertions must be enabled")
rng=np.random.default_rng(9021)
P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def unit(x):return x/np.linalg.norm(x)
def ray():return unit(rng.normal(size=2)+1j*rng.normal(size=2))
def projector(z):return np.outer(z,z.conj())
def n(z):return np.einsum('aij,i,j->a',P,z.conj(),z).real
def eps(z):return np.einsum('i,aij,j->a',z,1j*P[1]@P,z)/np.sqrt(2)
def ok(x,y=0,tol=2.e-11):assert np.max(np.abs(np.asarray(x)-y))<tol,(x,y)
def E(z,c):return c[0]*eps(z)+c[1]*eps(z).conj()
ok(np.sum(P@P,axis=0)/4,.75*np.eye(2))
for _ in range(200):
 z=ray();c=ray();d=n(z);e=eps(z);a=rng.uniform(-3,3)
 ok(e,eps(-z));ok(n(-z),d);ok(e@e);ok(e@d);ok(np.vdot(e,e),1.)
 ok(1j*np.cross(d,e),e);ok(eps(z*np.exp(1j*a)),e*np.exp(2j*a))
 field=E(z,c);b=np.cross(d,field)
 ok(E(z*np.exp(1j*a),c*np.exp(np.array([-2j*a,2j*a]))),field)
 ok((projector(field)+projector(b)).real,np.eye(3)-np.outer(d,d))
 ok(np.cross(field,b.conj()).real,d)
 # Differentiate moving spinor and polarization at the same time.
 eps0=1.e-5
 dz=ray();dc=ray()
 def angular(x,plus,minus):return 1j*np.vdot(x,plus-minus)/(2*eps0)
 zp,zm=[unit(z+t*dz) for t in (eps0,-eps0)]
 cp,cm=[unit(c+t*dc) for t in (eps0,-eps0)]
 ok(angular(field,E(zp,cp),E(zm,cm)),
    angular(c,cp,cm)+2*n(c)[2]*angular(z,zp,zm),3e-9)
 # Test projections of moving linear polarization.
 def axis(beta):return E(z,np.exp(np.array([-1j*beta,1j*beta]))/np.sqrt(2))
 ok(abs(np.vdot(axis(0),axis(a)))**2,np.cos(a)**2)
print('200 spinor squares, transversality, moving basis, Malus and Maxwell stress controls passed.')
# Compare a closed spinor triangle and a helicity triangle with the same axes.
def phase(z):
 a=np.prod([np.vdot(z[(i+1)%len(z)],t) for i,t in enumerate(z)])
 return a/abs(a)
t=[unit(np.array(v)) for v in ([1,0],[1,1],[1,1j])]
ok(phase(t),np.exp(-1j*np.pi/4));ok(phase(list(map(eps,t))),-1j)
ok(phase([eps(v).conj() for v in t]),1j)
# Parallel transport via ambient rotations taking consecutive points into one another.
eye=np.eye(4);y=eye[:,1:].copy()
p=eye[:,0]
for tau in np.linspace(0,np.pi,201)[1:]:
 q=eye[:,0]*np.cos(tau)+eye[:,1]*np.sin(tau)
 k=np.outer(q,p)-np.outer(p,q)
 y=(eye+k+k@k/(1+p@q))@y
 p=q
ok(-eye[:,1:].T@y,np.diag([1,-1,-1]))
ok((-1j*P[0])@(-1j*P[0]),-np.eye(2))
print('Octant phases and the round projective tangent/screen return passed.')
# A compact spin profile of unit axial moment. Angular and radial quadrature.
x,g=np.polynomial.legendre.leggauss(24);r=(x+1)/2
p=np.arange(36)*2*np.pi/36
R,T,Phi=np.meshgrid(r,np.arccos(x),p,indexing='ij')
loc=np.stack([R*np.sin(T)*np.cos(Phi),R*np.sin(T)*np.sin(Phi),R*np.cos(T)],axis=-1)
dV=(g[:,None,None]/2*g[None,:,None]*(2*np.pi/36)*R**2)
norm=np.sum(dV*(1-R**2)**3)
J=np.array([.3,.7,-.2])
j=-3*(1-R**2)[...,None]**2*np.cross(loc,J)/norm
def total(v):return (dV[...,None]*v).sum(axis=(0,1,2))
ok(total(j));ok(total(np.cross(loc,j)),J)
x0=np.array([3.,1.,-4.])
ok(-4*total(j/np.linalg.norm(x0-loc,axis=-1)[...,None]),-2*np.cross(J,x0)/np.linalg.norm(x0)**3)
print('Compact test source has zero net momentum, correct angular momentum and signed exterior field.')
# Inverse tests on labelled transition probabilities, four-setting interference.
for _ in range(200):
 Z=np.array([ray() for _ in range(8)])
 dirs=np.stack([n(z) for z in Z])
 K=Z.conj()@Z.T
 C=2*abs(K)**2-1
 ok(C,dirs@dirs.T)
 assert np.linalg.matrix_rank(C,tol=1e-10)<=3
 V=K[2,1]*K[1,0];D=K[2,0]
 W=lambda b:abs(D+b*V)**2
 ok(W(1)-W(-1),1+C[0,1]+C[1,2]+C[2,0])
 ok(W(-1j)-W(1j),-np.linalg.det(dirs[:3]))
 ok((W(-1j)-W(1j))**2,np.linalg.det(C[:3,:3]))
 if np.linalg.cond(C[:3,:3])<1.e4:
  ok(C[:,:3]@np.linalg.solve(C[:3,:3],C[:3,:]),C)
 G=C[:2,:2]
 if np.linalg.cond(G)>1.e3:continue
 base=C[:,:2]@np.linalg.solve(G,C[:2,:])
 ht=dirs@unit(np.cross(*dirs[:2]))
 ok(C-base,np.outer(ht,ht))
# Negative parity cycle with two known anchors. Every single edge fits.
for i in range(3):
 pair=np.array([[np.sqrt(3)/2,0,(-1.)**j/2] for j in range(2)])
 ok((1+pair[0]@pair[1])/2,.75)
assert not any(all(s[i]*s[(i+1)%3]==-1 for i in range(3)) for s in product([1,-1],repeat=3))
a=.35;b=.4;V=lambda h:abs(1j*b+a*(1-np.exp(1j*h)))**2
ok((V(1.e-6)-V(-1.e-6))/2.e-6,-2*a*b,2.e-10)
print('200 common sphere tests, two- and three-anchor identities, incompatible cycle and dark-route derivative passed.')

# Exact bridge to the supplied two-tag preparation, and the random-tag control.
for alpha in np.linspace(0,np.pi/4,181):
 ML=np.array([np.cos(alpha),np.sin(alpha)])
 MR=ML*[1,-1]
 A=np.column_stack((ML,MR))/np.sqrt(2)
 B=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
 ok(A@B,np.diag(ML))
 D=np.sum(abs(np.linalg.eigvalsh(projector(ML)-projector(MR))))/2
 s=ML@MR
 ok(D**2,1-s*s)
 for beta in np.linspace(0,np.pi,13):
  rot=np.diag(np.exp(1j*beta*np.array([1,-1])))
  ok(abs(np.vdot(A,rot@A))**2,1-D**2*np.sin(beta)**2)
 # Classical random tag of probability 1-s with a readable label.
 prob0=np.array([s,1-s,0]);prob1=np.array([s,0,1-s])
 ok(.5*sum(abs(prob0-prob1)),1-s)
print('181 two-tag settings, 2353 axial comparisons and the exclusive chord passed.')
