"""Exact checks for the localization weight in the P1 matrix coframe."""
import sympy as s
if not __debug__: raise RuntimeError('Run with assertions enabled')
a,q,m,n,x,y,r,t,C,l=s.symbols('a q m n x y r t C l',real=True)
w=x+s.I*y
z0=r+s.I*t
z=z0+(l-s.Rational(1,2))*C*w.conjugate()
def L(b,k,w,z):
    return s.Matrix([[a+s.I*b,z,m+k],[w,-2*a,z.conjugate()],[m-k,w.conjugate(),a-s.I*b]])
E=s.zeros(3);E[0,2]=1
J=s.eye(3)[:,::-1]
def zero(u): assert s.expand(u)==0
def mz(X): assert X.expand()==s.zeros(3)
for b,k in [(q,n),(n,-q),(-n,q)]:
    X=L(b,k,w,z)
    Xp,Xm=X.subs(l,1),X.subs(l,0)
    A=Xp-Xm
    mz(X-l*Xp-(1-l)*Xm)
    mz(A**2-C**2*(x*x+y*y)*E)
    mz(A**3);mz(E**2);mz(E.T*J-J*E)
    Q=(X*X).trace()/2
    D=X.det()
    zero(Q.diff(l)-2*C*(x*x+y*y))
    zero(D.diff(l,2)-C*(m-k)*Q.diff(l))
    zero(D-l*D.subs(l,1)-(1-l)*D.subs(l,0)+l*(1-l)*C**2*(x*x+y*y)*(m-k))
    R=X.subs({y:-y,t:-t,C:-C,n:-n,l:1-l},simultaneous=True)
    zero((R**2).trace()/2-Q)
    if b==q:
        zero(R.det()-D-4*q*s.im(z*w).expand(complex=True)-2*n*(z*z.conjugate()-w*w.conjugate()))
    else:
        mz(R-X.conjugate());zero(R.det()-D)
print('Exact coframe, common null line, affine metric, cubic correction and three reflection tests passed.')
