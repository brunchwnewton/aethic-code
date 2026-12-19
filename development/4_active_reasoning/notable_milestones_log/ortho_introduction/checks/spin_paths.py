"""Independent finite-path and geometric phase checks. Python 3 and NumPy."""
import numpy as np
from itertools import product
if not __debug__:raise RuntimeError("Enable assertions")
rng=np.random.default_rng(842)
P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def spin(n):
 x,y,z=n
 return np.array([1+z,x+1j*y])/np.sqrt(2*(1+z))
def step(axis,t):
 u=axis/np.linalg.norm(axis)
 return np.eye(2)*np.cos(t/2)+1j*np.sin(t/2)*np.einsum('i,ijk->jk',u,P)
Z=np.array([spin(np.array(n)/np.sqrt(3)) for n in product([-1,1],repeat=3) if np.prod(n)>0])
assert np.linalg.norm(Z.T@Z.conj()/2-np.eye(2))<1e-14
worst=0
for trial in range(20):
 U=[step(rng.normal(size=3),rng.normal()) for _ in range(6)]
 initial,final=Z[0],Z[2]
 y=initial
 for u in U:y=u@y
 exact=final.conj()@y
 paths=0j
 for seq in product(range(4),repeat=5):
  pts=[initial]+[Z[k]*rng.choice([-1,1])*np.exp(1j*rng.uniform(-3,3)) for k in seq]+[final]
  paths+=np.prod([pts[i+1].conj()@u@pts[i] for i,u in enumerate(U)])/32
 worst=max(worst,abs(paths-exact))
assert worst<1e-12
print('20 noncommuting tests with 1024 paths each, random lifts. Max amplitude error',worst)
for axis,phase in [(2,1),(0,-1)]:
 z=np.array([step(np.eye(3)[axis],-t)[:,0] for t in np.linspace(0,2*np.pi,513)])
 overlap=np.sum(z[1:].conj()*z[:-1],axis=1)
 loop=np.vdot(z[0],z[-1])*np.prod(overlap/abs(overlap))
 assert abs(loop-phase)<1e-12 and np.linalg.norm(z[-1]+z[0])<1e-12
print('Both antipodal returns, geometric phases 0 and pi passed.')
for theta in np.linspace(.01,3.13,31):
 phi=np.linspace(0,2*np.pi,16385)
 z=np.stack([np.full_like(phi,np.cos(theta/2)),np.exp(1j*phi)*np.sin(theta/2)],axis=1)
 phase=np.angle(np.prod(np.sum(z[1:].conj()*z[:-1],axis=1)))
 assert abs(np.exp(1j*phase)-np.exp(-1j*np.pi*(1-np.cos(theta))))<5e-8
print('31 latitude phases passed within 5e-8.')
for t in np.linspace(0,4*np.pi,301):
 assert abs(abs(step(np.eye(3)[0],t)[1,0])**2-np.sin(t/2)**2)<1e-14
print('301 spin flip probabilities passed.')
