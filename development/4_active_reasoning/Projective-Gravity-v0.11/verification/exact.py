"""Symbolic reductions used in Part H. Requires SymPy. Run with assertions enabled."""
import sympy as s
if not __debug__:raise RuntimeError()
p,t,r,sq,z,w,h=s.symbols('p t r q z w h',positive=True)
q=sq
def zero(a):
    e=s.simplify(s.trigsimp(a))
    assert e==0,e
F=-p*s.sinh(t)*r/2+p*s.log(s.cosh(2*r))/4+(1-p)*s.log(s.cosh(r))
zero(s.diff(F,r)+p*s.sinh(t)/2-p*s.tanh(2*r)/2-(1-p)*s.tanh(r))
# Limit via q = exp(-2 rho)
R=p/2*(1-q**2)/(1+q**2)+(1-p)*(1-q)/(1+q)
zero(R.subs(q,0)-1+p/2);zero(R.diff(q).subs(q,0)+2*(1-p))
# Screen compressor in transported oriented frames
I=s.Matrix([[0,-1],[1,0]]);P=s.diag(2*q*q-1,1)
C=(P-I*P*I)/2
assert C==q*q*s.eye(2)
zero(C.det()-q**4)
# Two normal widths
zero(1/s.cos(r)**2/(s.tan(r)/r)-2*r/s.sin(2*r))
# D_L H/c for w=1,2 and quadratic coefficient for general weight
D=w*(1+z)**2*(1-(1+z)**(-2/w))/2
for k in (1,2): zero(D.subs(w,k)-z-k*z**2/2)
zero(D.diff(z).subs(z,0)-1)
zero(D.diff(z,2).subs(z,0)/2-s.Rational(3,2)+1/w)
# Posterior count slopes. b_l = ln(1+l(l+1)*h)
zero(s.exp(s.log(1+6*h))-1-3*(s.exp(s.log(1+2*h))-1))
# Positive-negative lift factors and contact derivative
zero((s.cosh(r)-s.sinh(r))*(s.cosh(r)+s.sinh(r))-1)
print('Symbolic identities verified: cost / critical expansion / tangent map / ratio of widths / both clock curves / slopes / lift factors.')

