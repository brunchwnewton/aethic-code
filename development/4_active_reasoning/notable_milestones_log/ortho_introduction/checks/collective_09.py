"""Positive calibration, phase compatibility and small-patch tests.
Python 3 + NumPy + SciPy + SymPy. Tests of fitted stationary points supplement the analytic minimum proof.
"""
import numpy as np
import sympy as sy
from scipy.optimize import minimize
from itertools import combinations
if not __debug__:raise RuntimeError('Enable assertions.')
rng=np.random.default_rng(1909)
def ok(a,b=0,tol=2.e-10):assert np.max(abs(a-b))<tol,(a,b)
def lifts(z):
 return np.stack([np.ones_like(z),z],axis=1)/np.sqrt(1+abs(z[:,None])**2)
def gram(z):return z.conj()@z.T
def cost(G,w,b):
 theta=np.angle(G)+b[:,None]-b[None,:]
 W=w[:,None]*w[None,:]*abs(G)
 return np.sum(2*W*np.sin(theta/2)**2),2*np.sum(W*np.sin(theta),axis=1)
def opt(G,w,scale):
 # Gauge last phase to zero. Restrict to coordinates near the aligned optimum.
 def target(x):
  v,grad=cost(G,w,np.append(x,0)*scale)
  return v/scale**2,grad[:-1]/scale
 y=minimize(target,np.zeros(len(w)-1),jac=True,method='BFGS',tol=1e-11)
 assert np.linalg.norm(y.jac)<1e-6
 return y.fun
errors=[]
for k in range(2,9):
 for j in range(8):
  v=rng.normal(size=(k,2));v/=np.max(np.linalg.norm(v,axis=1))
  z=v[:,0]+1j*v[:,1];w=rng.random(k)+.3;w/=w.sum()
  u=v-w@v;Sigma=(u.T*w)@u
  triangle=sum(w[i]*w[j]*w[l]*np.linalg.det([v[i]-v[l],v[j]-v[l]])**2 for i,j,l in combinations(range(k),3))
  ok(np.linalg.det(Sigma),triangle)
  err=[]
  for e in [.03,.003]:
   G=gram(lifts(e*z))
   err.append(abs(opt(G,w,e**2)-triangle))
   ok((1-w@abs(G)@w)/e**2,np.trace(Sigma),2.1*e**2)
  errors.append(err)
assert np.max(errors,axis=0)[1]<5e-6
print('56 small patches, max scaled residual |D/epsilon^4 - det|',np.max(errors,axis=0))
g=sy.symbols('t',real=True)
ok(float(sy.simplify(sy.im((1+g-sy.I*g)**2*(1+2*sy.I*g))-2*g*g)))
omega=np.exp(2j*np.pi*np.arange(3)/3)
w=np.full(3,1/3)
for s in np.linspace(-1,1,151):
 psi=np.stack([np.ones(3)*np.sqrt((1+s)/2),omega*np.sqrt((1-s)/2)],axis=1)
 G=gram(psi)
 b=np.angle(omega) if s<0 else np.zeros(3)
 I=1/2+abs(s)/2;U=(1+np.sqrt(1+3*s*s))/3
 ok(w@abs(G)@w,U);ok(cost(G,w,b)[0],U-I)
 ok(np.linalg.norm((w*np.exp(-1j*b))@psi)**2,I)
 # Check 200 other phase settings and 200 different analyzers.
 p=rng.uniform(-np.pi,np.pi,(200,3))
 Y=rng.normal(size=(200,2))+1j*rng.normal(size=(200,2))
 Y/=np.linalg.norm(Y,axis=1)[:,None]
 assert np.max(np.linalg.norm((w*np.exp(-1j*p))@psi,axis=1)**2)<=I+1e-12
 assert np.max((abs(Y.conj()@psi.T)@w)**2)<=I+1e-12
print('151 analytic cyclic optima tested with 30200 other settings of each type.')
z=np.stack([np.cos(np.arange(4)*np.pi/4),np.sin(np.arange(4)*np.pi/4)],axis=1)
G=gram(z);ok(np.prod([G[i,(i+1)%4] for i in range(4)]),-.25)
for i,j,k in combinations(range(4),3):ok(G[i,j]*G[j,k]*G[k,i])
print('Orthogonal diagonals and sign-obstructed four-cycle passed.')
J=np.eye(3)[:,::-1]
def fit(A):
 vals,V=np.linalg.eigh(A)
 L=(V*(1/np.sqrt(vals)))@V.conj().T
 y,u=np.linalg.eigh(L@J@L)
 assert y[0]<0<y[1]
 return L@u[:,0]/np.sqrt(-y[0]),-1/y[0]
def metric(T):return J+2*J@np.outer(T,T.conj())@J
for i in range(100):
 A,B=np.exp(rng.uniform(-3,3,2))
 M=np.diag([A,1.,B])
 T,c=fit(J@M@J);ok(c,np.sqrt(A*B))
 ok(metric(T),np.diag([np.sqrt(B/A),1,np.sqrt(A/B)]))
 Z=rng.normal(size=(3,6))+1j*rng.normal(size=(3,6))
 K=J@Z@Z.conj().T@J
 T,c=fit(K)
 ok(K@T,-c*J@T);ok(T.conj()@J@T,-1)
 H=metric(T)
 assert np.linalg.eigvalsh(H)[0]>0
 V=np.array([[z,1,0] for z in rng.normal(size=5)+1j*rng.normal(size=5)])
 VV=np.stack([np.ones(5),np.sqrt(2)*(V@J@T.conj())],axis=1)
 ok(V.conj()@H@V.T,gram(VV))
print("100 balanced and 100 general negative-line calibrations passed.")

