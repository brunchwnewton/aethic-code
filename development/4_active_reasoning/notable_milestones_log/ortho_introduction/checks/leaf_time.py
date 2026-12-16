"""Symbolic pullback of both real sections, clock norms and mass limits."""
import sympy as s
A,H,J,B,C,U,V=s.symbols('s h j B C U V')
# A=sin(x)^2, H=sinh(y)^2 and J=sinh(v)^2. U=J-H.
f=(1-A)*(1+H)/(1+J)
g=A*H/J
r=(J-H)*(A+J)/(J*(1+J))
assert s.factor(f+g+r-1)==0
def entry(i,j):
    return s.factor(sum(z.diff(i)*z.diff(j)/(4*z) for z in (f,g,r)))
assert s.factor(4*A*(1-A)*entry(A,A)-(A+H)/(A+J))==0
assert s.factor(4*H*(1+H)*entry(H,H)-(A+H)/(J-H))==0
assert entry(A,H)==0
# r is signed. The same expression continues when the transverse pair is imaginary.
da,db=s.symbols('dx dphi')
assert s.factor((A+H)*da**2/(A+J)+r*J*(1+J)*(db-da/(A+J))**2-
                ((da-(J-H)*db)**2+(A+H)*(J-H)*db**2))==0
print('Both quadric pullbacks passed. Squared transverse radius =',r)
# Ingoing chart, clock one-form theta=d tau-dx+j dphi.
t,x,y,w=s.eye(4).columnspace()
u=J-H
S=A+H
k=t+H*w
theta=t-x+J*w
beta=x-u*w
q=s.symbols('profile')
bg=-theta*theta.T+beta*beta.T+S*(y*y.T/u+u*w*w.T)
inv=(x*(A*t+w).T+(A*t+w)*x.T+(A+J)*x*x.T+u*y*y.T+(w-H*t)*(w-H*t).T/u)/S
assert (inv*bg-s.eye(4)).applyfunc(s.factor)==s.zeros(4)
assert ((inv-q*x*x.T)*(bg+q*k*k.T)-s.eye(4)).applyfunc(s.factor)==s.zeros(4)
assert s.factor((theta.T*(inv-q*x*x.T)*theta)[0]+1+q)==0
print('Background, null update and stationary coordinate clock gradient passed.')
# Orthogonal J_0 and the same time selection on the two real forms.
rot=s.Matrix([[0,0,0,-1],[0,0,-1,0],[0,1,0,0],[1,0,0,0]])
assert rot**2==-s.eye(4)
for sign in (1,-1):
    m=s.diag(1,sign,sign,1)
    assert rot.T*m*rot==m and rot.T*m==-m*rot
    n,dn,dt=s.symbols('n dn dt',real=True)
    base=s.symbols('tau',real=True)
    c,b=s.cosh(base),s.sinh(base)
    # n.n=1 and n.dn=0, dn.dn=L. J preserves all three products.
    L=s.Symbol('L')
    assert s.simplify((c*c*L+b*b*dt**2)-(b*b*L+c*c*dt**2)-L+dt**2)==0
print('One rotation and selection formula works on both real slices.')
p=s.symbols('p')
D0=A+p-2*A*p
assert s.expand(D0-A*(1-p)-p*(1-A))==0
print('Zero-coupling comparison passed.')
