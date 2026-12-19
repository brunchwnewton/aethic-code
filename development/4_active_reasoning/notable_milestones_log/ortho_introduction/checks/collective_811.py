"""Entry 811. Exact checks for the pair, the partial trace and the fixed vertical test.
Run with Python, SymPy, NumPy, SciPy. Standard row-major flattening.
No data files. Coefficients are rational until explicitly converted to float.
"""
from itertools import combinations_with_replacement, combinations
import sympy as s
import numpy as np
from scipy.linalg import expm, orth, null_space
if not __debug__: raise RuntimeError('Use assertions')
I=s.eye(8)
j=s.I
a,m,u,v,b,n,t,y=coords=s.symbols('a m u v b n t y',real=True)
X=s.Matrix([[a+j*b,u-j*t,m+n],[v+j*y,-2*a,u+j*t],[m-n,v-j*y,a-j*b]])
E=[X.diff(x) for x in coords]
A,M,U,V,B0,N,Ut,Vt=E
J=s.eye(3)[:,::-1]
def B(x,y):return (x*y).trace()/2
G=s.Matrix(8,8,lambda k,l:B(E[k],E[l]))
gi=G.inv()
def mat(x):return sum([p*q for p,q in zip(x,E)],s.zeros(3))
def vec(X):return gi*s.Matrix([B(x,X) for x in E])
def star(x,y):return (x*y+y*x)/2-2*B(x,y)*s.eye(3)/3
def op(f):return s.Matrix.hstack(*[vec(f(e)) for e in E])
L=[op(lambda e:star(x,e)) for x in E]
ad=[op(lambda e:j*(x*e-e*x)) for x in E]
p=I[:,:4]; q=I[:,4:]; P=p*p.T
def tangent(ad):return s.Matrix.hstack(*[(q.T*x*p).reshape(16,1) for x in ad])
O=tangent(ad)
gp=G[:4,:4];gq=G[4:,4:]
def W(P):
    S=P*gi
    return sum([S[k,l]*L[k][:,l] for k in range(8) for l in range(8)],s.zeros(8,1))
def dP(K):return q*K*p.T+p*gp.inv()*K.T*gq*q.T
Z=s.eye(16)
def lin(f):return s.Matrix.hstack(*[f(z.reshape(4,4)) for z in Z.columnspace()])
dW=lin(lambda K:W(dP(K)))
assert mat(W(P))==-A/3 and W(I)==s.zeros(8,1)
assert (dW.rank(),(dW*O).rank(),O.rank())==(6,4,8)
assert mat(W(P))+s.eye(3)/3==s.diag(0,1,0)
print('Star trace: W(P)=-A/3. Raw / orbit derivative ranks 6 / 4.')
# Every invariant scalar is stationary here. The fixed covector equations have full rank.
sym=[op(lambda x:x.conjugate()),op(lambda x:J*x*J),
     op(lambda x:s.diag(1,-1,1)*x*s.diag(1,-1,1))]
def move(R):return s.kronecker_product(R[4:,4:],R[:4,:4].inv().T)
assert all(R.T*G*R==G and R*P==P*R for R in sym)
assert s.Matrix.vstack(*[move(R).T-Z for R in sym]).rank()==16
# Normal leakage map, rank-one minors and determinant of the remaining column.
indices=list(combinations_with_replacement(range(4),2))
leaks=s.Matrix.hstack(*[q.T*vec(star(E[j1],E[j2])) for j1,j2 in indices])
pivot=indices.index((2,2))
assert leaks.rank()==1 and mat(q*leaks[:,pivot])==N/2
def incidence(K):
    def column(u,v):
        return q.T*vec(star(mat(q*K[:,u]),E[v])+star(E[u],mat(q*K[:,v])))-K*p.T*vec(star(E[u],E[v]))
    D=s.Matrix.hstack(*[column(u,v) for u,v in indices])
    r=leaks[1,pivot]*D-D[:,pivot]*leaks[1,:]
    r[1,:]=s.zeros(1,10) # pivot row has identically vanishing wedge
    dn=q*D[:,pivot]-p*gp.inv()*K.T*gq*leaks[:,pivot]
    detrow=((N/2)**2*mat(dn)).trace()
    return r.reshape(40,1).col_join(s.Matrix([detrow]))
H=lin(incidence)
assert (H[:-1,:].rank(),H.rank())==(7,8) and H*O==s.zeros(41,8)
assert H.T.rref()[1]==(0,2,3,5,6,8,9,40)
print('Stationarity, rank-one normal test 7, determinant adds 1. Kernel = orbit.')
# Exact pair of unmarked cubic tensors. R transports only the second star.
R=s.diag(s.eye(4),s.Matrix([[13,8,4,-16],[-24,13,16,12],[-16,-4,17,8],[-12,16,8,25]])/19)
assert R.T*G*R==G and R.det()==1
def moved(R,tensors):
    S=R.inv()
    return [R*sum([a*b for a,b in zip(S[:,j],tensors)],s.zeros(8))*S for j in range(8)]
L2=moved(R,L)
ad2=[R*x*R.inv() for x in ad]
O2=tangent(ad2)
assert O2==move(R)*O
assert O.row_join(O2).det()==s.Rational(764411904,130321)
assert H.col_join(H*move(R).inv()).rank()==16
assert (p.row_join(I[:,5])).row_join(R[:,5]).rank()==6
assert R*W(P)==W(P)
T=gi*s.Matrix(8,8,lambda k,l:(L[k]*L2[l]).trace())
T=(T+gi*T.T*G)/2
poly=T.charpoly()
intervals=[(0,5),(60,70),(90,110),(115,130),(230,245),(250,265),(340,355),(365,380)]
assert all(s.Poly(poly.as_expr()).count_roots(s.Rational(lo,100),s.Rational(hi,100))==1 for lo,hi in intervals)
assert gi*s.Matrix(8,8,lambda k,l:(L[k]*L[l]).trace())==s.Rational(5,3)*I
print('Transversality determinant', O.row_join(O2).det(), 'and eight simple real comparator roots certified.')
# Lie closure by exact ranks
def flatten(elements):return s.Matrix.hstack(*[x.reshape(64,1) for x in elements])
D0=flatten(ad+ad2)
D1=flatten(ad+ad2+[x*z-z*x for x in ad for z in ad2])
assert D0.rank()==16 and D1.rank()==28
print('Simultaneous algebra intersection 0, span 16, with first brackets 28.')
# Projector metric from mixed comparison. Numerical checks in Euclidean coordinates.
arr=lambda h:np.array(h,float)
ev,F=np.linalg.eig(arr(T))
assert np.isreal(ev).all()
F=F[:,ev.argsort()]
F=F/np.sqrt(np.abs(np.diag(F.T@arr(G)@F)))
S=np.linalg.inv(F)
Hplus=S.T@S
def design(ads):
    return np.column_stack([(S@arr(x*P-P*x)@F).ravel() for x in ads])
D=np.column_stack((design(ad),-design(ad2)))
eig=np.linalg.eigvalsh(D.T@D)
assert eig.min()>1.e-7
print('Pair score Hessian extrema (coordinate dependent):',eig[[0,-1]])
clock=np.linalg.eigvals(np.linalg.solve(Hplus[:4,:4],arr(gp))).real
assert sum(clock<0)==1
print('Restricted comparison eigenvalues:', np.sort(clock))
# Explicit nonadditivity on the product orbit under two perturbations.
# P_c = exp(K)*P*exp(-K), P_2 = exp(B)*R*... etc. For tests solve graph equality.
from scipy.optimize import root
aps=np.array([arr(x) for x in ad]);bps=np.array([arr(x) for x in ad2])
def graph(C):return C[4:,:4]@np.linalg.inv(C[:4,:4])
def tilt(K):return np.block([[np.zeros((4,4)),-np.linalg.solve(arr(gp),K.T@arr(gq))],[K,np.zeros((4,4))]])
def solve(x,y):
    a=expm(x*tilt(np.eye(4)))
    b=expm(y*tilt(np.diag([1,-1,1,-1])))
    def gr(c):return graph(a@expm(np.einsum('i,ijk->jk',c[:8],aps))),graph(b@expm(np.einsum('i,ijk->jk',c[8:],bps)))
    ss=root(lambda c:np.subtract(*gr(c)).ravel(),np.zeros(16),tol=1.e-11)
    assert np.linalg.norm(ss.fun)<1.e-11
    return gr(ss.x)[0]
def mix(h):return sum([i*j*solve(i*h,j*h) for i in [-1,1] for j in [-1,1]])/(4*h*h)
m1,m2=mix(.0002),mix(.0001)
print('Mixed plane response (central differences):',np.linalg.norm(m1),np.linalg.norm(m2))
assert np.linalg.norm(m1-m2)<.001 and np.linalg.norm(m2)>1.e-4
# P1 translations in the original six-level source. Here r = (D+h)/2.
r=s.symbols("r",real=True)
vert=I[:,5].row_join(I[:,7]-r*I[:,6])
D=s.Matrix.hstack(*[(x[:4,:]*vert).reshape(8,1) for x in ad])
minor=D.extract(range(1,8),(0,1,2,3,4,6,7)).det()
assert s.factor(minor-6*(r**2-1)**2)==0
kernel=s.Matrix([-2*r/3,-1-r*r,0,0,0,1-r*r,0,0])
assert s.simplify(D*kernel)==s.zeros(8,1) and dW*O*kernel==s.zeros(8,1)
assert D.subs(r,1).rank()==D.subs(r,-1).rank()==6
K=j*mat(kernel)
assert K*J+J*K.H==s.zeros(3) and K*Ut-Ut*K != s.zeros(3)
assert s.simplify(K*(Vt-r*Ut)-(Vt-r*Ut)*K)==s.zeros(3)
assert K*A==A*K
print('Vertical derivative rank 7 (exceptional 6). Remaining generator stabilizes W and the second vertical.')
# MP and IWP orbit lift. Check target, extracted clock and the vertical obstruction.
x,z=s.symbols('x z',real=True)
c=x+j*z
Y=s.Matrix([[0,c,0],[0,0,-s.conjugate(c)],[0,0,0]])
g=s.eye(3)+Y+Y**2/2
ga=s.eye(3)-Y+Y**2/2
assert s.simplify(g.H*J*g)==J
tr=op(lambda X:g*X*ga)
P1=tr*P*gi*tr.T*G
Z1=s.Matrix([c,1,0])
assert s.simplify(mat(W(P1))-Z1*Z1.H*J+s.eye(3)/3)==s.zeros(3)
assert s.simplify((tr[:,5])[3]-x)==0
assert s.simplify((gi*tr.T*G*I[:,5])[3]+x)==0
print('Complex nilpotent orbit lift and old-fiber failure verified.')


# A third record that prefers a displaced copy of the first orbit.
# Build Hplus-orthonormal matrices from a common ambient calibration.
D1,D2=design(ad),design(ad2)
def diff(K):return (S@arr(dP(s.Matrix(K)))@F).ravel()
Zs=np.column_stack([diff(np.eye(16)[:,j].reshape(4,4)) for j in range(16)])
base=orth(Zs)
J1=orth(base.T@D1);J2=orth(base.T@D2)
normal1=null_space(J1.T).T;normal2=null_space(J2.T).T
cang=np.linalg.svd(J1.T@J2,compute_uv=False)
assert np.isclose(np.min(np.linalg.eigvalsh(normal1.T@normal1+normal2.T@normal2)),1-cang[0])
defrel=normal1.T@normal1@base.T@diff(np.eye(4))
defrel/=np.linalg.norm(defrel)
def comp(w):
    H=normal1.T@normal1*(1+w)+normal2.T@normal2
    x=np.linalg.solve(H,w*defrel)
    return np.linalg.norm(x),.5*(np.linalg.norm(normal1@x)**2+np.linalg.norm(normal2@x)**2+w*np.linalg.norm(normal1@(x-defrel))**2)
for w in [.25,1.,3.]:
    nx,cost=comp(w)
    assert abs(cost-.5*w/(1+w))<1e-10
    print('Third comparison weight',w,'shift per unit displacement',nx,'cost per displacement squared',cost)
print('Cosines of principal angles in pair norm',cang)
# Hopscotch transmission vs simultaneous alignment. Uniform sphere with u = n dot m.
for r0 in range(1,13):
    z0=s.symbols('z0')
    def mean(poly):
        return s.simplify((r0+1)*s.integrate(poly*z0**r0,(z0,0,1)))
    a=2*z0-1
    assert mean(a)==s.Rational(r0,r0+2)
    assert mean((3*a*a-1)/2)==s.Rational(r0*(r0-1),(r0+2)*(r0+3))
assert s.integrate(a*a,(z0,0,1))==s.Rational(1,3)
print('Serial and simultaneous witness moments passed.')

