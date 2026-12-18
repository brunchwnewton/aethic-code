# Metric convention when applicable: contrast = 2*weight - 1 (Entry 782).
"""Independent paired metric and orbit checks for Leaf-Dynamics. Run with SymPy."""
import sympy as s
from sympy import sin,cos,sqrt,pi
u,b,l,h,j,m,x=s.symbols('sigma alpha contrast h j m x',positive=True)
S=sin(u)**2+h
T=sin(b)**2+j
U=j-h
D=sin(u)**2+sin(b)**2*cos(2*u)-l*sin(2*b)*sin(u)*cos(2*u)
N,V=D+h,D+j
Q={u:pi/4}
assert s.trigsimp(D-s.Rational(1,2)+cos(2*u)*(l*sin(2*b)*sin(u)+cos(2*b)/2))==0
assert s.simplify(D.diff(b).subs(Q))==0
assert s.simplify(D.diff(u).subs(Q)-cos(2*b)-sqrt(2)*l*sin(2*b))==0
rest=s.atan(sqrt(2)*l)
for z in [u,b,h,j]:
 assert s.simplify((-N/S).diff(z).subs(Q).subs(b,rest))==0
# Verify both inverse blocks symbolically before substituting angle functions.
a,r,d,w=s.symbols('a r d w')
t,dr,dy,phi=s.symbols('t dr dy phi')
p,q,v,f=s.symbols('p q v f')
for sign in [1,-1]:
 k=t+a*phi
 g=2*k*dr-d*k*k/r+sign*r*(dy*dy/w+w*(phi-k/r)**2)
 L=f-a*p
 H2=2*q*(p+L/r)+(d*q*q+sign*(w*v*v+L*L/w))/r
 assert (s.hessian(g,(t,dr,dy,phi))*s.hessian(H2,(p,q,v,f))/4-s.eye(4)).applyfunc(s.cancel)==s.zeros(4)
 if sign==1:
  expr=H2.subs({a:h,r:S,d:V,w:U})
  assert s.simplify(expr.diff(j)-(q*q+v*v-(f-h*p)**2/U**2)/S)==0
  assert s.simplify(expr.diff(b)-q*q*D.diff(b)/S)==0
  assert s.simplify(expr.subs({q:1,p:-(1+V/S)/2,f:-h*(1+V/S)/2,v:0})+1)==0
F=1-2*m/x+4*m*x
speed=x*F.diff(x)/(2*F)
assert s.cancel(speed.diff(x)*(x*F)**2-m*(2*x*x-16*m*x-1))==0
assert s.simplify(speed.diff(x).subs(x,4*m+sqrt(16*m*m+s.Rational(1,2))))==0
print('Both inverse blocks, launch derivatives, stationary orbit and speed minimum passed.')
