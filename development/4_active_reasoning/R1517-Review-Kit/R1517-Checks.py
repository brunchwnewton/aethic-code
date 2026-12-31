"""Independent tests for R1517-Review.md. Run with Python 3 and NumPy. No data files."""
from fractions import Fraction as F
from itertools import product
from math import sqrt, pi, sin, cos, atan, cosh, sinh, tanh, exp, tan, factorial
import numpy as np
rng = np.random.default_rng(1729)
def near(a,b,tol=1e-10):
    np.testing.assert_allclose(a,b,rtol=tol,atol=tol)
# Electroweak quantum numbers without rounding
s = [(r,c,j) for r,c in product(range(2),repeat=2) for j in range(4)]
def numbers(state):
    r,c,j=state
    Y=F(j,3)-F(r+c,2)
    Q=F(j,3)-c
    BL=F(2*j,3)-1
    return Y,Q,BL,Q-BL
pairs=[(x,y) for x,y in product(s,repeat=2)
       if numbers(y)[2]-numbers(x)[2]==2 and numbers(x)[0]==numbers(y)[0]]
assert pairs==[((0,0,0),(1,1,3))]
assert all(abs(numbers(x)[1])+abs(numbers(x)[3])==1 for x in s)
irreps={}
for u,j in product(range(3),range(4)):
    key=((1,2,1)[u],(1,3,-3,1)[j],F(j,3)-F(u,2))
    irreps.setdefault(key,[]).append((u,j))
assert [x for x in irreps.values() if len(x)>1]==[[(0,0),(2,3)]]
print('Unique change by two units:',pairs,'commutant dimension',sum(len(v)**2 for v in irreps.values()))
hands=[v for v in product((-1,1),repeat=5)
       if sum(a*b for a,b in zip(v,(1,32,-4,-9,-36)))==0]
assert hands==[(-1,1,1,-1,1),(1,-1,-1,1,-1)]
for a,b in product(range(-3,4),repeat=2):
    for k in (1,3):
        tr=0
        for r,c,j in s:
            if j not in (0,2) or r==c==j==0:continue
            H=F(a*(1-r-c),2)+F(b,2)*numbers((r,c,j))[2]
            tr+=(-1)**(r+c+1)*(1 if j==0 else 3)*H**k
        assert tr==F(a-b,2)**k
print('Ordinary hand solutions:',hands,'and second-charge traces verified')
# Exterior powers, order r,c,n1,n2,n3; masks 0,...,31
def wedge(i):
    x=np.zeros((32,32),complex)
    for col in range(32):
        if not (col>>i)&1:
            x[col | 1<<i,col]=(-1)**((col&((1<<i)-1)).bit_count())
    return x
A=[wedge(i) for i in range(5)]
J=A[0]@A[1]@A[2]@A[3]@A[4]
unit=np.eye(32)
near(J,np.outer(unit[31],unit[0]))
Qo=np.diag([float(numbers((i&1,(i>>1)&1,(i>>2).bit_count()))[3]) for i in range(32)])
near(Qo@J-J@Qo,-2*J)
near(J@J.T+J.T@J,unit[[0,31]].T@unit[[0,31]])
for _ in range(12):
    h=rng.normal(size=2)+1j*rng.normal(size=2)
    creation=h[0]*A[0]+h[1]*A[1]
    C=creation+creation.conj().T
    near(C@C,np.vdot(h,h)*unit)
    L=C@J@C
    near(L,np.outer(creation.conj().T@unit[31],(creation@unit[0]).conj()))
    near(np.linalg.svd(L,compute_uv=False),np.vdot(h,h)*unit[0])
C=A[0]+A[0].T
near(C@J@C@unit[1],unit[30])
near(C@J@C@unit[2],np.zeros(32))
B=8.
d=.4
K=d*C+B*(J+J.T)
Lidx=list(range(1,31))
Hidx=[0,31]
def extract(i,j):return K[np.ix_(i,j)]
schur=extract(Lidx,Lidx)-extract(Lidx,Hidx)@np.linalg.inv(extract(Hidx,Hidx))@extract(Hidx,Lidx)
near(schur[29,0],-d*d/B)
near(abs(schur[2,1]),d)
print('32-state exterior calculation, rank-one neutral map and Schur complement verified')
for d,B in product([0.,.2,1,3.4],[0.,.01,1,10,40]):
    M=np.array([[0.,d],[d,B]])
    a=sqrt(B*B+4*d*d)
    near(np.linalg.eigvalsh(M),[(B-a)/2,(B+a)/2])
    near((a-B)*(a+B)/4,d*d)
    for s0 in (.002,.5,1,100):
        near((M@np.linalg.inv(s0*np.eye(2)+M@M))[0,0],
             -d*d*B/((s0+d*d)**2+s0*B**2))
for i in range(25):
    D,B=(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)) for _ in range(2))
    M=np.block([[np.zeros((3,3)),D],[D.T,B+B.T]])
    near(np.linalg.det(M),-np.linalg.det(D)**2)
    near(np.prod(np.linalg.svd(M,compute_uv=False)),abs(np.linalg.det(D))**2)
print('Masses, violating response and six-state determinant verified. Example B in TeV:',(.511e6**2/.05-.05)/1e12)
r=np.array([.2,(sqrt(97)-1)/10])
near(r*(1-r*r),.192)
print('Frozen example R_W, mass slopes, overlap:',1-r*r,(1-r*r)*(1-3*r*r),np.prod(1-r*r)/(1-np.prod(r))**2)
a=.002
b=.008
for k in (1,2,5):
    controls=[]
    for t in [0,.1,.5,1.,pi/2]:
        z=np.array([3*a,-a,-2*a,b*np.exp(1j*t),-b*np.exp(1j*t)])
        near(sum(z),0)
        h=np.mean(sqrt(k)*z*(1-abs(z)**2)**k)
        if k==1:near(h,-18*a**3/5,1e-15)
        vals=((1-abs(z[0])**2)*(1-abs(z[3:])**2)/abs(1-z[0].conj()*z[3:])**2)**k
        near(vals,((1-9*a*a)*(1-b*b)/(1+(3*a*b)**2-np.array([1,-1])*6*a*b*cos(t)))**k)
        controls.append((h,abs(z),vals))
    for x,y in zip(controls,controls[1:]):
        near(x[0],y[0],1e-15)
        near(x[1],y[1],1e-15)
    assert np.ptp(controls[0][2])>1e-4 and np.ptp(controls[-1][2])<1e-14
    print('Five references k =',k,'h =',controls[0][0],'comparisons',controls[0][2],controls[-1][2])
# Counts and spectral conventions
p=2
coeff=F(1,factorial(p)**2)
assert [coeff*factorial(p)**i for i in (4,2,0)]==[4,1,F(1,4)]
for h in (.1,.4,.85):
    plain=sum(h**(2*k)/factorial(k)**2 for k in range(30))
    routed=1/(1-h*h)
    assert 0 < 1-plain/routed <= 2*(routed-1)**2
for n in range(1,41):
    g=2/(pi*(n*n-.25))
    near(1/n**2,pi/2*g/(1+pi*g/8))
print('Count factorials and open-chain normalization verified')
# Endpoint law: finite analytic-kernel boosts and first derivative
def unitvec():
    z=rng.normal(size=2)+1j*rng.normal(size=2)
    return z/np.linalg.norm(z)
def boost(z,v,t):
    h=np.vdot(v,z)
    return (z+v*((cosh(t)-1)*h+sinh(t)))/(sinh(t)*h+cosh(t))
for i in range(20):
    x,y,v=unitvec(),unitvec(),unitvec()
    w=np.vdot(y,x)
    def func(t):return np.vdot(boost(y,v,t),boost(x,v,t))
    eps=1e-5
    near((func(eps)-func(-eps))/(2*eps),(1-w)*(np.vdot(y,v)+np.vdot(v,x)),1e-8)
    t=.2
    near(1-func(t),(1-w)/((cosh(t)+sinh(t)*np.vdot(v,x))*(cosh(t)+sinh(t)*np.vdot(y,v))))
print('Reference boost derivative and finite endpoint law verified')
# Event bound arithmetic. See R1517-Event.md for the argument.

from math import atan, cos, cosh, exp, pi, sin, sinh, tan, tanh
C, S = cosh(4), sinh(4)
a = tanh(2)
assert 2*(1-a)/(1-.09*a) < .079
assert cosh(2)-.09*sinh(2) > 3.43
def f(t):
    return 2*atan(exp(-4)*tan(t/2))
assert f(3*pi/4) < .089 and f(pi/2+.09) < .09
assert f(pi/2+.04) < .04
def Q(b,t):
    return (C+S*cos(t))**(-b)+(C+S*sin(t))**(-b)+(C-S*sin(t))**(-b)
assert Q(.31193661,0)>1 and Q(.31201335,.04)<1
for t in (0,.04):
    lo,hi = 0.,1.
    for _ in range(55):
        b = (lo+hi)/2
        if Q(b,t)>1:
            lo = b
        else:
            hi = b
    print(t,lo,hi)
