"""Independent P1 mixed-current, radial flux, line-mode and two-gauge checks."""
import sympy as s
from sympy import Matrix, sin, cos, diff, simplify, expand, pi, symbols
if not __debug__: raise RuntimeError("Run with assertions enabled")
x,y,p,v,D=symbols('sigma y alpha eta D',real=True)
X,Y,P,Z=symbols('s h t j',positive=True)
S,T,U=X+Y,P+Z,Z-Y
N,V=D+Y,D+Z
def block(a,b,d,u):
    t,r,w,o=[s.eye(4)[:,i] for i in range(4)]
    k=t+b*o
    c=a+b
    g=k*r.T+r*k.T-d/c*k*k.T+c/u*w*w.T+c*u*(o-k/c)*(o-k/c).T
    inv=((a*t+o)*r.T+r*(a*t+o).T+d*r*r.T+u*w*w.T+(o-b*t)*(o-b*t).T/u)/c
    assert (g*inv-s.eye(4)).applyfunc(s.cancel)==s.zeros(4)
    return inv
inv=s.diag(block(X,Y,V,U),block(P,Z,N,-U))
t,r,w,o,a,b,c,d=[s.eye(8)[:,i] for i in range(8)]
A,B=symbols('A B')
def wedge(k,l):return k*l.T-l*k.T
mix=-A*wedge(b,t+Y*o)-B*wedge(r,a+Z*d)
raised=(S*T*inv*mix*inv).applyfunc(s.cancel)
assert s.cancel(raised[5,3]-T*B)==s.cancel(raised[1,7]-S*A)==0
assert s.cancel(raised[5,1]-(T*B*V-S*A*N))==0
assert s.cancel(raised[5,0]-X*T*B)==s.cancel(raised[1,4]-P*S*A)==0
assert (raised+raised.T)==s.zeros(8)
assert sum(e!=0 for e in raised)==10
assert simplify(diff(cos(x)*sin(p)*cos(p),p)-cos(x)*cos(2*p))==0
assert simplify(diff(cos(p)*sin(x)*cos(x),x)-cos(p)*cos(2*x))==0
print('Inverse blocks and raised mixed field for arbitrary D passed.')
# Rotating sphere flux integrand as a total derivative in mu=cos(theta).
z,h,j=symbols('z h j',positive=True)
R=h+j*z*z
primitive=z*s.sqrt(1+j*z*z)/R
assert simplify(diff(primitive,z)-(h-j*z*z*(1-2*h))/(s.sqrt(1+j*z*z)*R**2))==0
assert simplify((h+j)/(2*s.sqrt(1+j))*(primitive.subs(z,1)-primitive.subs(z,-1)))==1
assert simplify(diff(sin(x)**2*diff(-cos(x)/sin(x),x),x))==0
assert simplify(diff(sin(x)**2*diff(-cos(x),x),x)-3*sin(x)**2*cos(x))==0
# Laplacian on S^3 for axisymmetric harmonics in z=cos(sigma).
lap=lambda f: (1-z*z)*diff(f,z,2)-3*z*diff(f,z)
for n in range(1,22,2):
 f=s.chebyshevu(n,z)
 assert expand(lap(f)+((n+1)**2-1)*f)==0
for m in [0,1,4,16,64]:
 f=sum(s.binomial(2*k,k)/4**k*z**(2*k+1) for k in range(m+1))
 assert expand(lap(f)+(2*m+1)*(2*m+3)*s.binomial(2*m,m)/4**m*z**(2*m+1))==0
 print(m, [round(float(((1-z*z)**s.Rational(3,2)*diff(f,z)).subs(z,cos(pi*i/180))),6) for i in (15,30,45,90)])
l,r=symbols('l r')
u=Matrix([l,r])
assert u*u.T*Matrix([r,-l])==s.zeros(2,1)
print('Flux, harmonic lifts, finite-mode sources and gauge null direction passed.')
# Lepton selector in a parity-conjugate two-sheet frame.
I2,I4,I8=map(s.eye,(2,4,8))
G=s.diag(1,-1)
X=s.Matrix([[0,1],[1,0]])
kron=s.kronecker_product
g0=kron(X,I2)
g5=s.diag(-1,-1,1,1)
B=kron(X,g0)
gate=(I8+kron(G,g5))/2
assert gate**2==B*gate*B==gate
ladder=kron(s.Matrix([[0,1],[0,0]]),g0)
assert gate*ladder==ladder*gate
for eps in (1,-1):
    neutral=(I2+eps*G)/2
    charged=I2-neutral
    Q=-charged
    align=kron(charged,I4)+kron(neutral,g0)
    assert X*Q*X==-neutral
    assert Q*neutral==s.zeros(2)
    assert align**2==I8
    assert align*gate*align==kron(I2,(I4-eps*g5)/2)
    assert align*ladder*align==kron(s.Matrix([[0,1],[0,0]]),I4)
    assert Q*neutral+neutral*Q==s.zeros(2)
print('Charge exchange, neutral kernel and both aligned weak projectors passed.')
