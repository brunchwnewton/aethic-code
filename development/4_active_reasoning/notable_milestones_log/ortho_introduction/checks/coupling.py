"""P1 coupling at fixed profile settings and the analytic quarter-turn test."""
import sympy as s
if not __debug__: raise RuntimeError("Run with assertions enabled")
x,p,m,P,h,j,L,L0,S,T,k,l=s.symbols('x p m P h j L L0 S T k l',real=True)
Dbase=s.sin(x)**2+s.sin(p)**2*s.cos(2*x)
# P is arbitrary but independent of the coupling, including a fixed cap splice.
C=P*s.sin(2*p)
D=lambda weight:Dbase-(2*weight-1)*C
G=lambda a:-(D(a)+j)*k*k/S-(D(a)+h)*l*l/T
assert s.expand(G(L)-G(L0)-2*(L-L0)*C*(k*k/S+l*l/T))==0
assert s.expand(G(L)-L*G(1)-(1-L)*G(0))==0
assert s.expand(G(s.Rational(1,2))-(G(0)+G(1))/2)==0
xi=s.symbols('xi',real=True)
assert s.simplify(s.expand_trig(s.cosh(xi/2)**2-s.sinh(xi/2)**2)-1)==0
assert s.simplify(s.cosh(xi/2)**2+s.sinh(xi/2)**2-s.cosh(xi))==0
H=s.Matrix([[1,1],[1,-1]])/s.sqrt(2)
X=s.Matrix([[0,1],[1,0]])
assert H.T*H==s.eye(2) and H.T*s.diag(1,-1)*H==X
for i in range(2):
 assert (s.eye(2)+(-1)**i*X)/2==H[:,i]*H[:,i].T
w=-2*m*s.sin(x)*s.cos(2*x)
J=s.diff(w,x,2)+4*w
turn=s.pi/4
assert w.subs(x,turn)==0 and J.subs(x,turn)==4*s.sqrt(2)*m
assert s.simplify(s.diff(w,x,2).subs(x,turn)-4*s.sqrt(2)*m)==0
V=1/s.sin(x)+2*s.sin(x)
assert V.diff(x).subs(x,turn)==0 and V.diff(x,2).subs(x,turn)>0
print('Affine tensor coefficients, half angles, Pauli exchange, projectors and quarter turn passed.')
