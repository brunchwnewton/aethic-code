# Metric convention when applicable: contrast = 2*weight - 1 (Entry 782).
"""Checks for Bi-Electromagnetism.md. Run with assertions, SymPy and NumPy.
Use x=sigma, p=alpha, v=eta. All algebra is local on regular patches.
The final check assumes *both* frozen curvatures for every opposite row.
"""
import sympy as sp
import numpy as np
from sympy import Matrix, eye, sin, cos, sinh, cosh, sqrt, diff, pi, symbols
if not __debug__:
    raise RuntimeError("Run without -O.")
def check(expr):
    for a in list(expr) if isinstance(expr,sp.MatrixBase) else [expr]:
        a=sp.cancel(a)
        if a!=0:
            assert sp.simplify(sp.trigsimp(a))==0,a
x,p,y,v=symbols('x p y v',real=True)
contrast=sp.Symbol('contrast',positive=True)
r,q=sin(x),sin(p)
K=r*q
check(r*diff(K,x)-q*sin(2*x)/2)
check(q*diff(K,p)-r*sin(2*p)/2)
check(K.subs({x:p,p:x},simultaneous=True)-K)
f,g=sp.Function('f')(p),sp.Function('g')(x)
check(diff(cos(x)*f,p)-diff(cos(p)*g,x)-cos(x)*cos(p)*(diff(f,p)/cos(p)-diff(g,x)/cos(x)))
print('Paired potentials and weighted reciprocity passed.')

# Lepton charges, exchange, diagonal parent, and neutral kinetic directions.
I=eye(2)
B=Matrix([[0,1],[1,0]])
G=sp.diag(1,-1)
Qp,Qm=(G-I)/2,(-G-I)/2
check(B*Qp*B-Qm)
check(Qp*Qm)
check(Qp+Qm+I)
a,b=symbols('a b')
check(Qp*a+Qm*b-(-(a+b)*I+(a-b)*G)/2)
lad=Matrix([[0,1],[0,0]])
check(Qp*lad-lad*Qp-lad)
check(Qm*lad-lad*Qm+lad)
assert Matrix.hstack(Qp.reshape(4,1),Qm.reshape(4,1)).rank()==2
gg,gr,gx,k,w,z=symbols('g gR gX k w z',positive=True)
H=Matrix([[k*gg,-k*gr,0],[0,w*gr,-w*gx],[0,z*gr,z*gx]])
Dp=sp.diag(-1,-1,1)
L=Matrix([1/gg,1/gr,1/gx])
R=Dp*L
Mp=H.subs(z,0)
Mm=H.subs(w,0)
check(Mp*L)
check(Mm*R)
check(Dp*(Mp.T*Mp)*Dp-(Mm.T*Mm).subs(z,w))
check((H.T*H/2).det()-k**2*w**2*z**2*gg**2*gr**2*gx**2/2)
check((L.T*H.T*H*L)[0]/2-2*z*z)
check(L.dot(R)-(gx**-2-gg**-2-gr**-2))
for eps,n in [(1,L),(-1,R)]:
    for T,R0 in [(G/2,sp.zeros(2)),(sp.zeros(2),G/2)]:
        check(n[0]*gg*T+n[1]*gr*R0-n[2]*gx*I/2-(Qp if eps==1 else Qm))
print('Both lepton chiralities, charge commutators, exchange and neutral determinant passed.')
s2=0.23129
e0=np.sqrt(4*np.pi/127.930)
gl=e0/np.sqrt(s2)
gR=e0/np.sqrt(.5-s2)
gX=e0*np.sqrt(2.)
N=np.array([[1/gl,1/gR,1/gX],[-1/gl,-1/gR,1/gX]])*e0
assert np.allclose(N@N.T,np.eye(2))
for name,wp,wm in [('neither',0,0),('ordinary',20,0),('ortho',0,20),('both',20,20)]:
    hc=np.array([[gl,-gR,0],[0,wp*gR,-wp*gX],[0,wm*gR,wm*gX]])
    vals,vec=np.linalg.eigh(hc.T@hc/2)
    assert sum(abs(vals)<1.e-10)==2-int(wp>0)-int(wm>0)
    print(name,'mass squared:',vals.round(8))
    if bool(wp)!=bool(wm):
        coeff=(N[int(bool(wp))]@vec)**2
        print('opposite-direction squared projections',coeff.round(8))
        assert np.allclose(coeff,[0,.302363,.697637],atol=1e-6)

# Vacuum-lift obstruction. Verify all required densitized mixed components
# from both inverse blocks with independent symbols (no trigonometric fitting).
s,t,h,j,D=symbols('s t h j D')
S,T,U=s+h,t+j,j-h
V,N=D+j,D+h
def inverse(s,h,u,V):
    a,b,c,d=[eye(4)[:,i] for i in range(4)]
    k=a+h*d
    G=k*b.T+b*k.T-V*k*k.T/(s+h)+(s+h)*c*c.T/u+(s+h)*u*(d-k/(s+h))*(d-k/(s+h)).T
    L=(s*a+d)*b.T+b*(s*a+d).T+V*b*b.T+u*c*c.T+(d-h*a)*(d-h*a).T/u
    check(L*G-(s+h)*eye(4))
    return L
i1=inverse(s,h,U,V)
i2=inverse(t,j,-U,N)
# Intrinsic exterior Maxwell divergence with arbitrary D, for either
# sign of the opposite angular difference. S and T factor in the full density.
def row_test(L,ss,hh):
    ds,dh,Dx,Q=symbols("ds dh Dx Q")
    def der(expr,i):
        if i==1:
            return ds*diff(expr,ss)+2*(1-2*ss)*diff(expr,ds)+Dx*diff(expr,D)
        if i==2:
            return dh*diff(expr,hh)+2*(1+2*hh)*diff(expr,dh)
        return sp.S.Zero
    pot=-Q*ds*Matrix([1,0,0,hh])/(2*(ss+hh))
    ff=Matrix(4,4,lambda i,k:der(pot[k],i)-der(pot[i],k))
    dens=(L*ff*L/(ss+hh)).applyfunc(sp.cancel)
    for k0 in range(4):
        num=sp.cancel(sum(der(dens[i,k0],i) for i in range(4))).as_numer_denom()[0]
        num=sp.rem(num,ds**2-4*ss*(1-ss),ds)
        check(sp.rem(num,dh**2-4*hh*(1+hh),dh))
row_test(i1,s,h)
row_test(i2,t,j)
print("All eight intrinsic Maxwell components passed for arbitrary radial D.")
A,C,m,r0,b0,w0=symbols('A C m r0 b0 w0')
fp,fv,dp,dv,g1,g2,gy,gd=symbols('fp fv dp dv g1 g2 gy gd')
ctt,cto,cot,coo=symbols('ctt cto cot coo')
# Rows t,x,y,phi. Columns t~,p,v,phi~. Correction plus the known mixed tensor.
mixed=Matrix([[ctt,fp+A/S,fv,cto],
              [g1-C/T,m,r0,g2-C*j/T],
              [gy,b0,w0,gd],
              [cot,dp+A*h/S,dv,coo]])
L12=i1*mixed*i2
p0=-(L12[0,1]-s*L12[3,1])
v0=-(L12[0,2]-s*L12[3,2])
x0=L12[1,0]-t*L12[1,3]
y0=L12[2,0]-t*L12[2,3]
check(U*p0/S-(N*(dp-h*fp)+t*(cot-h*ctt)+coo-h*cto))
check(v0/S+(dv-h*fv))
check(U*x0/T-(V*(g2-j*g1)+s*(cto-j*ctt)+coo-j*cot))
check(y0/T-(gd-j*gy))
print('Cyclic Maxwell components from the general translation-invariant mixed form passed.')
sub={ctt:0,cot:0,cto:0,fp:0,dp:0,g1:0,g2:0}
L12=L12.subs(sub)
check(-L12[3,1]-(C-N*m-coo/U))
check(-L12[3,2]-(U*r0+dv-h*fv))
check(L12[1,3]-(A+V*m-coo/U))
check(L12[2,3]-(U*b0-gd+j*gy))
check(-L12[1,1]-(V*C-N*A-V*N*m-coo))
check(-L12[1,2]-U*(V*r0+s*fv+dv))
check(L12[2,1]-U*(N*b0+t*gy+gd))
print('Radial and angular mixed-density identities passed.')
# Coefficient comparisons. For each pair of harmonics the Wronskian is
# nonzero on a dense set, forcing the indicated cyclic corrections to vanish.
P=sin(x)*cos(2*x)
check(cos(2*x)*diff(P,x)-P*diff(cos(2*x),x)-cos(x)*cos(2*x)**2)
check(cos(2*p)*diff(sin(2*p),p)-sin(2*p)*diff(cos(2*p),p)-2)
D=sin(x)**2+sin(p)**2*cos(2*x)-contrast*sin(2*p)*P
h,j=sinh(y)**2,sinh(v)**2
V,N,U=D+j,D+h,j-h
# Keep arbitrary relative signs and magnitudes on the two frozen Maxwell fields.
a1,a2=symbols('a1 a2',real=True)
A=a1*cos(p)*sin(x)*cos(x)
C=a2*cos(x)*sin(p)*cos(p)
m,r0,b0=[sp.Function(q)(x,y,p,v) for q in ['m','r','b']]
s,t=sin(x)**2,sin(p)**2
Jphi=diff(C-N*m,p)+diff(U*r0,v)
Jother=diff(A+V*m,x)+diff(U*b0,y)
Jx=diff(V*C-N*A-V*N*m,p)+diff(U*(V*r0+s*fv+dv),v)
Jp=-diff(V*C-N*A-V*N*m,x)+diff(U*(N*b0+t*gy+gd),y)
check(Jx-V*Jphi-(diff(V,p)*(C-N*m)-diff(N*A,p)+diff(V,v)*U*r0+diff(U,v)*(s*fv+dv)))
check(Jp-N*Jother-(diff(N,x)*(A+V*m)-diff(V*C,x)+diff(N,y)*U*b0+diff(U,y)*(t*gy+gd)))
sheet={x:pi/4,y:0}
d=cos(2*p)+sqrt(2)*contrast*sin(2*p)
check(diff(D,x).subs(sheet)-d)
check(diff(D,p).subs(sheet))
check(diff(N,y).subs(sheet))
check(N.subs(sheet)-sp.Rational(1,2))
m0=((diff(V*C,x).subs(sheet)/d-A.subs(sheet))/V.subs(sheet))
Ur0=diff(N*A,p).subs(sheet)/diff(j,v)-(s*fv+dv).subs(sheet)
residual=(diff((C-N*m0).subs(sheet),p)+diff(Ur0,v)).subs(p,pi/4)
expected=(a1/(sinh(2*v)**2*cosh(2*v))+a2/(2*contrast**2))/(2*sqrt(2))
check(sp.expand_trig(residual-expected).rewrite(sp.exp).expand().normal())
print('Forced angular residual at the two quarter turns:',expected)
