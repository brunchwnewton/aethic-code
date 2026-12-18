"""Entry 797. Rebuild the selector test directly from the 30 material records."""
from pathlib import Path
import csv
import sympy as s
import numpy as np
from itertools import combinations
if not __debug__:raise RuntimeError('Enable assertions')
base=Path(__file__).resolve().parents[1]
def check(X):
    assert all(s.simplify(t)==0 for t in X),X
def z(x):
    assert s.simplify(x)==0,x
def near(x,y):np.testing.assert_allclose(x,y,atol=1.e-9,rtol=1.e-9)
I=s.I
a,b,d,f,x,y,r,t=coords=s.symbols('a b d f x y r t',real=True)
v=s.Matrix(coords)
w=x+I*y
zz=r-I*t
X=s.Matrix([[a+I*b,zz,d],[w,-2*a,zz.conjugate()],[f,w.conjugate(),a-I*b]])
G=s.hessian((X*X).trace()/2,coords)/2
D=X.det().expand()
def mat(v):return X.xreplace(dict(zip(coords,v)))
def vec(X):return s.Matrix([(X[0,0]+X[2,2])/2,(X[0,0]-X[2,2])/(2*I),X[0,2],X[2,0],(X[1,0]+X[2,1])/2,(X[1,0]-X[2,1])/(2*I),(X[0,1]+X[1,2])/2,(X[1,2]-X[0,1])/(2*I)])
def star(A,B):return (A*B+B*A)/2-s.eye(3)*(A*B).trace()/3
E=s.eye(8)
J=s.eye(3)[:,::-1]
K=s.zeros(8);K[6,4]=K[7,5]=1
A0=s.diag(1,-2,1)
M=s.Matrix([[0,0,1],[0,0,0],[1,0,0]])
U=mat(E[:,6]);V=mat(E[:,4])
check(star(U,V)+A0/6);check(star(U,U)+star(V,V)-M)
# Lie algebra of conjugations preserving the normalized shear.
L=[]
for j in range(8):
    Y=I*mat(E[:,j])
    ad=s.Matrix.hstack(*[vec(Y*mat(e)-mat(e)*Y) for e in E.columnspace()])
    L.append((ad*K-K*ad).reshape(64,1))
Z=s.Matrix.hstack(*L)
assert Z.rank()==6 and Z[:,0]==Z[:,2]==s.zeros(64,1)
print("Normalized shear centralizer dimension 2.")
# Check all phases using the rational parametrization of the unit circle.
u,h=s.symbols('u h',real=True)
C=(1-u**2)/(1+u**2);S=2*u/(1+u**2)
g=(s.eye(3)+I*h*U**2)*s.diag(1,C+I*S,1)
gi=J*g.H*J
check(gi*g-s.eye(3))
T=s.Matrix.hstack(*[vec(g*mat(e)*gi) for e in E.columnspace()])
check(T*K-K*T)
basis=T*s.Matrix.hstack(vec(A0),vec(M),vec(V),vec(U))
L0=s.Matrix([[1,0,0,0,0,0,0,0],
             [0,-h,s.Rational(1,2),(1+h*h)/2,0,0,0,0],
             [0,0,0,0,C,S,0,0],[0,0,0,0,h*S,-h*C,C,S]])
metric=s.diag(3,1,0,0);metric[2,3]=metric[3,2]=1
check(basis.T*G* basis-metric);check(basis.T*G-metric*L0)
check(L0*basis-s.eye(4))
check(g*V*gi-mat(s.Matrix([0,0,0,0,C,S,h*S,-h*C])))
print('Projector, signatures, shear and four readouts verified.')
# Recompute cubic gradients and all fixed-metric orientation responses.
data=s.Matrix([list(map(s.Rational,p[1:9])) for p in list(csv.reader((base/'checks/thirty_records.csv').open()))[1:]])
A=[];R=[]
for k in range(30):
    pt=data[k,:].T;H=mat(pt)
    check(H**3)
    cov=s.Matrix([D.diff(j).xreplace(dict(zip(coords,pt))) for j in coords])
    grad=G.inv()*cov
    A.append([grad[i]*pt[j]-grad[j]*pt[i] for i,j in combinations(range(8),2)])
    R.append(list(cov))
A=s.Matrix(A);R=s.Matrix(R)
assert A[:20,:].rank()==A.rank()==20
B=s.eye(30)[20:,:]-s.eye(30)[:10,:]
check(B*A);check(B*R)
C0=B.T*B/2
check(C0*C0-C0)
D0=R.copy()
D0[:10,:]=-D0[:10,:]/2;D0[20:,:]=D0[20:,:]/2
D0[10:20,:]=s.zeros(10,8)
R0=R[:10,:]
H=R0.T*R0
check(2*D0.T*C0*D0-H)
assert H.det()==150088974336
W=s.Matrix([[168,8],[8,104]])
Z=s.Matrix([[176,16],[16,32]])
C=s.Matrix([[-136,-8],[-24,-56]])
check(H[4:,4:]-W.row_join(C).col_join(C.T.row_join(Z)))
print('Shared response cancels after relaxation. Relative stiffness rank',H.rank())
J2=s.Matrix([[0,1],[-1,0]])
F=W+Z+h*(C*J2+J2.T*C.T)+h**2*J2.T*Z*J2
ev=s.Symbol('ev')
f0=(F-ev*s.eye(2)).det()
poly=s.Poly(s.resultant(f0,f0.diff(h),ev),h)
assert poly.count_roots(-s.oo,s.oo)==2
assert s.gcd(s.Poly(F[0,1],h),s.Poly(F[0,0]-F[1,1],h)).degree()==0
for root,mul in poly.intervals(eps=s.Rational(1,10**14)):
    t0=float(sum(root)/2)
    k,vv=np.linalg.eigh(np.array(F.subs(h,t0),float))
    deriv=np.diag(vv.T@np.array(F.diff(h).subs(h,t0),float)@vv)
    j=np.argmin(abs(deriv));near(deriv[j],0.)
    print("stationary branch",j,"h",t0,"angle",np.degrees(np.arctan2(vv[1,j],vv[0,j]))%180,"cost",k[j])
ref=s.diag(1,-1)
turn=-J2
def rot(H0):return turn.T*(H0+ref*H0*ref)*turn/2
assert rot(W)==s.diag(104,168) and rot(C)==s.diag(-56,-136) and rot(Z)==s.diag(32,176)
rh,q=s.symbols('rh q',real=True)
def mix(L):
    T=rot(L)
    return (1+rh)*T/2+(1-rh)*turn.T*T*turn/2
w,c,z0=map(mix,[W,C,Z])
T=q*s.eye(2)+h*J2
T0=w+z0+c*T+T.T*c.T+T.T*z0*T
n=s.Matrix([ (1-u**2)/(1+u**2),2*u/(1+u**2)])
z(((n.T*T0.subs(q,0)*n)[0]-(240-104*rh*(n[0]**2-n[1]**2)+160*rh*h*n[0]*n[1]+(104+72*rh*(n[0]**2-n[1]**2))*h*h)))
Tmin=w+z0-c*z0.inv()*c.T
z(Tmin[1,1]-Tmin[0,0]-16*rh*(828*rh**2-1933)/((9*rh-13)*(9*rh+13)))
print('Balanced, conflicting and simultaneous response formulas passed.')
def read(ang,h):
    c=np.cos(ang);s=np.sin(ang)
    return np.array([[1,0,0,0,0,0,0,0],[0,-h,.5,(1+h*h)/2,0,0,0,0],[0,0,0,0,c,s,0,0],[0,0,0,0,h*s,-h*c,c,s]])
rng=np.random.default_rng(797)
for _ in range(150):
    a1,a2,a3=rng.random(3)*np.pi
    h1,h2,h3=rng.normal(size=3)
    r1,r2,r3=read(a1,h1),read(a2,h2),read(a3,h3)
    assert np.linalg.matrix_rank(np.vstack([r1,r2]))==7
    test=np.vstack([r1,r2,r3])[[0,1,5,9,2,6,3,7]]
    near(abs(np.linalg.det(test)),.25*abs((h2-h1)*(h3-h1)*(h3-h2))*np.sin(a2-a1)**2)
    w0=rng.random(5);w0/=w0.sum()
    ang=rng.uniform(0,np.pi,5);d0=np.c_[np.cos(2*ang),np.sin(2*ang)]
    avg=w0@d0
    near(sum(w0*np.sum((d0-avg)**2,axis=1)),1-avg@avg)
    # Varying the two record weights in the normalized relative doublet
    p=rng.random();v1,v2=d0[:2];dir0=(v1-v2)/np.linalg.norm(v1-v2)
    def rel(p):
        avg=p*v1+(1-p)*v2
        y=np.r_[np.sqrt(p)*(v1-avg),np.sqrt(1-p)*(v2-avg)]
        return y/np.linalg.norm(y)
    near(rel(p),np.r_[np.sqrt(1-p)*dir0,-np.sqrt(p)*dir0])
    x0=rng.normal();coupling=rng.normal()
    near((np.sqrt(1-p)*coupling+x0/(2*np.sqrt(1-p)))**2+(np.sqrt(p)*coupling-x0/(2*np.sqrt(p)))**2,coupling**2+x0**2/(4*p*(1-p)))
print('150 multi-view determinant, record variance and gradient checks passed.')
m=s.symbols('m',positive=True)
S0=s.diag(1,0)
# Two equal contributions with misaligned neutral mass axes
e=s.Matrix([(1-u**2)/(1+u**2),2*u/(1+u**2)])
z((m*(S0+e*e.T)/2).det()-m*m*e[1]**2/4)
print("Neutral mass-axis test passed.")
# The same axis spread in two different roles
wt=s.symbols('wt',real=True)
z((m*(wt*S0+(1-wt)*e*e.T)).det()-m*m*wt*(1-wt)*e[1]**2)
for _ in range(150):
    axes=rng.uniform(0,np.pi,7)
    labels=np.c_[np.cos(axes),np.sin(axes)]
    weights=rng.random(7);weights/=weights.sum()
    P=labels.T@np.diag(weights)@labels
    order=abs(weights@np.exp(2j*axes))
    variance=1-order**2
    near(P-P@P,variance*np.eye(2)/4)
    near(np.linalg.det(P),variance/4)
    near(np.linalg.eigvalsh(P),[(1-order)/2,(1+order)/2])
    near(np.linalg.eigvalsh(variance*np.diag([0,1])),[0,variance])
    residue=np.outer([variance,1-variance],[variance,1-variance])
    near(residue[0,0]*residue[1,1],residue[0,1]**2)
print('150 common-axis and independent-label neutral-sector comparisons passed.')
# Entry 798. Free-plane entropy threshold and fixed-plane control.
q,beta,c=s.symbols('q beta c',real=True,positive=True)
kl=((1+q)*s.log(1+q)+(1-q)*s.log(1-q))/2
cost=240-104*s.sqrt(c*c+(1-c*c)*q*q)+kl/beta
z(cost.diff(q,2).subs(q,0)-(1/beta-104*(1-c*c)/c))
z(kl.diff(q)-(s.log(1+q)-s.log(1-q))/2)
def entropy(x):
    return ((1+x)*np.log1p(x)+(1-x)*np.log1p(-x))/2
grid=np.linspace(-.99999,.99999,20001)
for deg in (25,45,60,75):
    co=np.cos(np.deg2rad(deg))
    for ratio in (.5,1,1.1,2,3):
        inv=ratio*co/(104*(1-co**2))
        def free(x):return 240-104*np.sqrt(co**2+(1-co**2)*x*x)+entropy(x)/inv
        if ratio<=1:opt=0
        else:
            lo,hi=0,1
            for _ in range(65):
                mid=(hi+lo)/2
                if np.arctanh(mid)*np.sqrt(co**2+(1-co**2)*mid**2)>ratio*co*mid:hi=mid
                else:lo=mid
            opt=(lo+hi)/2
        assert free(opt)<=np.min(free(grid))+1.e-9
        near(free(opt),free(-opt))
        assert np.argmin(240-104*co+entropy(grid)/inv)==10000
        if deg==60 and ratio==2: near(opt,.715670850392681)
print('Free and fixed localization entropy tests passed.')
