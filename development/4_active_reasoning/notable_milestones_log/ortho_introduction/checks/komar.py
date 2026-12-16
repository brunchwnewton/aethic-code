"""Exact finite-leaf changes of chart, fluxes, and angular momentum checks.
Use u=sin(r/ell)^2 ell^2, w=ell sin(r/ell)cos(r/ell), z=cos(theta).
Here k=1/ell^2, C^2=1+k*a^2. Radial differentiation respects these relations.
"""
import sympy as s
u,w,z,a,k,C,Q,M,R=s.symbols('u w z a k C Q M R',real=True)
P=1-z**2
B=u+a**2
S=u+a**2*z**2
D=1+k*a**2*z**2
c2=1-2*k*u
L=2*M*w-Q**2*c2
de=B-L
H=L/S
def dr(f):
    return 2*w*s.diff(f,u)+c2*s.diff(f,w)
def zero(f):
    f=s.together(f).as_numer_denom()[0].expand()
    f=s.rem(s.rem(f,C**2-(1+k*a**2),C),w**2-u*(1-k*u),w)
    assert s.factor(f)==0, s.factor(f)
def zm(A):
    for el in A:
        zero(el)
e=s.eye(4)
v,r,theta,psi=[e[:,i] for i in range(4)]
def sq(t):return t*t.T
K=v-a*P*psi/C
gin=-sq(v)+K*r.T+r*K.T+P*B*sq(psi)/C**2+S*sq(theta)/D+H*sq(K)
J=e+B/de*v*r.T+a*C/de*psi*r.T
g=-de/S*sq(K)+S/de*sq(r)+S/D*sq(theta)+P/S*sq(a*v-B/C*psi)
zm(J.T*gin*J-g)
zm(J.T*K-K-S/de*r)
gi=s.zeros(4)
gi[0,0]=-(B**2-a**2*P*de)/(S*de)
gi[0,3]=gi[3,0]=-a*C*L/(S*de)
gi[3,3]=C**2*(de-a**2*P)/(P*S*de)
gi[1,1]=de/S
gi[2,2]=D/S
zm(g*gi-e)
zero(g.det()+S**2*P/(C**2*D))
print('Ingoing to circular chart, radial gauge term, inverse and determinant passed.')
def form(X):
    return s.Matrix(4,4,lambda i,j:dr(X[j])*r[i]-s.sqrt(P)*s.diff(X[j],z)*theta[i])
def ext(X):
    d=form(X)
    return d-d.T
def density(H):
    return S*s.sqrt(P)/(C*s.sqrt(D))*gi*H*gi
A=-Q*w/S*K
F=ext(A)
E=density(F).applyfunc(s.factor)
zero(F[1,0]-Q*(u-a**2*z**2*c2)/S**2)
zero(F[2,3]-2*Q*w*a*B*z*s.sqrt(P)/(C*S**2))
for col in range(4):
    zero(dr(E[1,col])-s.sqrt(P)*s.diff(E[2,col],z))
antiderivative=Q*B*z*s.sqrt(D)/(C*S)
zero(E[0,1]-s.sqrt(P)*s.diff(antiderivative,z))
zero(A[3].subs(z,0)-Q*a*w/(C*u))
assert A[3].subs(z,1)==A[3].subs(z,-1)==0
print('All four Maxwell divergences vanish. Flux derivative and magnetic cap passed.')
Kstar=density(ext(g[:,3])).applyfunc(s.factor)
zero(Kstar[0,1]-a*P*s.sqrt(P)/(C**2*s.sqrt(D))*(H*dr(B)-B*dr(H)))
tot=Kstar+4*A[3]*E
# With regular polar caps the angular boundary term integrates to zero.
zero(dr(tot[0,1])-s.sqrt(P)*s.diff(tot[0,2],z)
     +4*k*a*L*P*s.sqrt(P)/(C**2*s.sqrt(D)))
print('Axial Komar integrand and radial balance including electromagnetic surface term passed.')
zz={u:R**2/(1+k*R**2),w:R/(1+k*R**2)}
d=1+k*(a**2-Q**2)
zero(de.subs(zz)*(1+k*R**2)-(d*R**2-2*M*R+a**2+Q**2))
zero(H.subs(zz).subs(a,0)-(2*M/R-Q**2/R**2+k*Q**2))
zero(d*(a**2+Q**2)-(a**2+Q**2+k*(a**4-Q**4)))
print('Gnomonic roots, static lapse and extremal threshold passed.')

# Integrated radial balance. w'=1-2ku and u'=2w.
zero(dr(M*u-Q**2*w)-L)
# At sigma=pi/2, w=0, k*u=1, the electromagnetic surface term vanishes.
edge=(tot[0,1]-2*a*M*P*s.sqrt(P)/D**s.Rational(3,2)).subs({w:0,u:1/k})
zero(edge)
b=s.symbols('b',positive=True)
I1=((1+2*b*b)*s.asinh(b)-b*s.sqrt(1+b*b))/b**3
I3=2*(b*s.sqrt(1+b*b)-s.asinh(b))/b**3
assert s.limit(I1,b,0)==s.limit(I3,b,0)==s.Rational(4,3)
for power,Iint,primitive in [(1,I1,((2*b*b+1)*s.asinh(b*z)-b*z*s.sqrt(1+b*b*z*z))/(2*b**3)),
                             (3,I3,(b*z*(1+b*b)/s.sqrt(1+b*b*z*z)-s.asinh(b*z))/b**3)]:
    assert s.simplify(s.diff(primitive,z)-P/(1+b*b*z*z)**s.Rational(power,2))==0
    assert s.simplify(primitive.subs(z,1)-primitive.subs(z,-1)-Iint)==0
print('Integrated angular-momentum balance and equatorial reference value passed.')
