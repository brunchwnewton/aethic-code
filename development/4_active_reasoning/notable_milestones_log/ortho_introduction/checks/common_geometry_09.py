"""Run with Python 3, numpy, scipy, sympy. No input data. Assertions required."""
from itertools import product
import numpy as np
import sympy as sy
from scipy.linalg import eigh

if not __debug__: raise RuntimeError("Checks require assertions")
rng=np.random.default_rng(8409)
P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
I=np.eye(2)
def vec(n):
 x=rng.normal(size=n);return x/np.linalg.norm(x)
def mat(x):
 return x[0]*I+1j*np.einsum('i,ijk->jk',x[1:],P)
def turn(i,t):
 return np.cos(t)*I+1j*np.sin(t)*P[i]
def rho(x):return np.outer(x,x.conj())
def bloch(x):return np.einsum('ijk,k,j->i',P,x,x.conj()).real
def joint(q,s):
 return (q*np.sqrt([(1+s)/2,(1-s)/2])).T.flatten()
def close(a,b,tol=1e-11):
 e=np.max(np.abs(a-b));assert e<tol,(a,b,e);return e
metric_error=0.
for _ in range(200):
 p,q=mat(vec(4)),mat(vec(4))
 M=p.conj().T@q
 col=M[:,0]
 u=np.linalg.eigh(P)[1][:,:,1]
 probs=abs(np.einsum('ij,jk,ik->i',u.conj(),M,u))**2
 c2=(np.trace(M).real/2)**2
 close((probs.sum()-1)/2,c2)
 close(abs(col[0])**2,(1+bloch(col)[2])/2)
 close(probs[2],abs(col[0])**2)
 close(abs(col[0]),np.real(np.exp(-1j*np.angle(col[0]))*col[0]))
 # Resolve the ambiguity of the axis from two actual labels.
 labs=np.array([bloch(q@z) for z in u])
 close(np.cross(labs[0],labs[1]),labs[2])
 s=rng.uniform(-.9,.9)
 a=joint(q,s)
 close(abs(np.vdot(joint(p,s),a))**2,(1-s*s)*c2+s*s*probs[2])
 C=joint(q,0).reshape(2,2).T
 close(C@C.conj().T,I/2)
 close(C@u[1],q@u[1]/np.sqrt(2))
 # Numerical tangent derivatives of the projective state in 4 directions.
 eps=1.e-5
 D=np.stack([(joint(q@turn(k,eps),s)-joint(q@turn(k,-eps),s))/(2*eps) for k in range(3)]
    +[(joint(q,s+eps)-joint(q,s-eps))/(2*eps)],axis=1)
 G=D.conj().T@(np.eye(4)-rho(a))@D
 metric_error=max(metric_error,close(G.real,np.diag([1.,1.,1-s*s,.25/(1-s*s)]),2e-8))
 close(1j*a.conj()@D,[0,0,-s,0],1e-8)
 close(np.linalg.det(G.real),.25,1e-8)
print("200 round tests and four-direction finite differences, worst metric error %.3g"%metric_error)
for s in np.linspace(-1,1,101):
 n=16384
 z=joint(I,s);step=np.vdot(joint(turn(2,np.pi/n),s),z)
 last=np.vdot(z,joint(turn(2,np.pi),s))
 close(last*(step/abs(step))**n,np.exp(1j*np.pi*(1-s)),2e-8)
print("101 closed fiber Berry phases including endpoint transition passed.")
Q=[I]+list(1j*P)
for s in np.linspace(-1,1,41):
 close(sum(rho(joint(q,s)) for q in Q)/4,np.diag([1+s,1+s,1-s,1-s])/4)
for trial in range(12):
 s=rng.uniform(.05,.95);basis=np.array([joint(q,b) for q in Q for b in [s,-s]])
 close(basis.T@basis.conj()/2,np.eye(4))
 initial,final=joint(mat(vec(4)),s),joint(mat(vec(4)),-s)
 U=[np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0] for _ in range(4)]
 out=initial
 for u0 in U:out=u0@out
 amp=0j
 for seq in product(range(8),repeat=3):
  v=[initial]+[basis[k]*rng.choice([-1,1]) for k in seq]+[final]
  amp+=np.prod([np.vdot(v[i+1],U[i]@v[i]) for i in range(4)])/8
 close(amp,np.vdot(final,out))
print("41 frame averages and 12 four-state propagators, 512 paths apiece, passed.")
# Direct substitution into the original separated differential operator.
x=sy.symbols('s',real=True)
tested=0
for m in [-5,-3,-1,1,3,5]:
 for j in range(5):
  a,b=abs(m-1)//2,abs(m+1)//2;k=abs(m)+2
  R=(1-x)**sy.Rational(a,2)*(1+x)**sy.Rational(b,2)*sy.jacobi(j,a,b,x)
  H=-4*sy.diff((1-x*x)*sy.diff(R,x),x)+(k*(k+2)-m*m+(m-x)**2/(1-x*x))*R
  E=k*(k+2)-m*m+(abs(m)+2*j)*(abs(m)+2*j+2)-1
  assert sy.cancel(sy.together((H-E*R)/R))==0
  tested+=1
print(tested,"regular radial functions satisfy the original equation exactly.")
# Rayleigh-Ritz with a polynomial basis, no input of the predicted eigenvalues.
# Differentiate the endpoint factor directly and integrate the kinetic form.
s,w=np.polynomial.legendre.leggauss(110)
for m in (-3,-1,1,3):
 k=abs(m)
 a,b=abs(m-1)/2,abs(m+1)/2
 fac=(1-s)**(a/2)*(1+s)**(b/2)
 pol=np.polynomial.legendre.Legendre
 R=np.array([pol.basis(j)(s) for j in range(11)])*fac
 dR=R*(-a/(2*(1-s))+b/(2*(1+s)))+fac*np.array([pol.basis(j).deriv()(s) for j in range(11)])
 V=k*(k+2)-m*m+(m-s)**2/(1-s*s)
 N=(R*w)@R.T
 H=(dR*(4*(1-s*s)*w))@dR.T+(R*(V*w))@R.T
 spec,Y=eigh(H,N)
 close(spec[:6],[k*(k+2)-m*m+(k+2*j)*(k+2*j+2)-1 for j in range(6)],1e-8)
 if abs(m)==1:
  X=(R*(s*w))@R.T
  Y0=Y[:,0]
  prob=w*(Y0@R)**2
  close(prob@s,m/3)
  close(prob@(s*s),1/3)
  close(abs(Y[:,1]@X@Y0)**2,2/9)
  close(Y[:,2:].T@X@Y0,np.zeros(9))
  determinant=s*s/16
  close(prob@determinant-(prob@s)**2/16,1/72)
  h=.015
  split=[eigh(H-u*X,N,eigvals_only=True)[0] for u in [h,-h]]
  close((split[0]-split[1])/(2*h),-m/3,3e-7)
  close((sum(split)-8)/(2*h*h),-1/54,3e-7)
  print("m=%+d, Ritz energies"%m,spec[:3],"mean %.10f, quadratic bias coefficient %.10f"%(prob@s,(sum(split)-8)/(2*h*h)))
print("Kinetic, signed moment, coupling and cubic averaging tests passed.")


rays=[]
for t in product([-1,1],repeat=3):
 if np.prod(t)<0:continue
 eig,Y=np.linalg.eigh(np.einsum('i,ijk->jk',np.array(t)/np.sqrt(3),P))
 rays.append(Y[:,1])
V=np.array(rays).conj()/np.sqrt(2)
close(V.conj().T@V,I)
A=V@V.conj().T
assert np.linalg.matrix_rank(A)==2
close(A@A,A)
step=V@mat(vec(4))@V.conj().T
close(step.conj().T@step,A)
print("Four tetrahedral sample labels represent a two-dimensional unitary sector.")
