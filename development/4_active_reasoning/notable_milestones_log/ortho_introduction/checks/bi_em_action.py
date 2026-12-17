"""Local variation checks for Bi-EM-Action, P1. Python + SymPy. No field ansatz
is substituted into the Lagrangian before obtaining the component equations.
Modulo identities use s=sin^2(x), h=sinh^2(y), and their first two derivatives.
"""
import sympy as sp
from sympy import Matrix, symbols, sin, cos, diff, pi
if not __debug__:
    raise RuntimeError("Enable assertions")
s,h,j,ds,dh,V,Dx=symbols('s h j sx hy V Vx')
S,U=s+h,j-h
dss=2-4*s
dhh=2+4*h
a,ax,ay,axx,axy,ayy=symbols('a ax ay axx axy ayy')
def derivative(f,i):
    rules={1:{s:ds,ds:dss,V:Dx,a:ax,ax:axx,ay:axy},
           2:{h:dh,dh:dhh,a:ay,ax:axy,ay:ayy}}.get(i,{})
    return sum((coeff*diff(f,u) for u,coeff in rules.items()),sp.S.Zero)
def check(f):
    for e in list(f) if isinstance(f,sp.MatrixBase) else [f]:
        rem=sp.cancel(e).as_numer_denom()[0]
        if rem.has(ds):rem=sp.rem(rem,ds**2-4*s*(1-s),ds)
        if rem.has(dh):rem=sp.rem(rem,dh**2-4*h*(1+h),dh)
        if rem!=0:
            assert sp.simplify(sp.trigsimp(rem))==0,(e,rem)
idx=range(4)
t,x,y,o=[sp.eye(4)[:,i] for i in idx]
k=t+h*o
m=k*x.T+x*k.T-V*k*k.T/S+S*y*y.T/U+S*U*(o-k/S)*(o-k/S).T
inv=((s*t+o)*x.T+x*(s*t+o).T+V*x*x.T+U*y*y.T+(o-h*t)*(o-h*t).T/U)/S
check(m*inv-sp.eye(4))
check(m.det()+S**2)
check(inv*k-x)
check(k.T*inv*k)
A=a*k/S
F=Matrix(4,4,lambda i,j:derivative(A[j],i)-derivative(A[i],j))
dens=(S*inv*F*inv).applyfunc(sp.cancel)
# Same row calculation covers the exchanged geometry with negative angular U.
check(k.T*dens-(ax-a*ds/S)*x.T)
check((S*inv*A)-a*x)
print("Inverse, volume, raised aligned potential, null norm, radial commutator direction passed.")
div=Matrix([sp.cancel(sum(derivative(dens[i,l],i) for i in idx)) for l in idx])
u=ay/S
B=ds*ax-dss*a+dh*ay
check(div[0]-s*div[3]+B/S)
check(div[1]-derivative(U*u,2))
check(div[2]+derivative(U*u,1))
check(S**2*div[3]+S*axx-2*ds*ax+4*(1+h-s)*a-dh*ay)
# D_i^2 Phi=0 in the vacuum forces the column ax n=0.
# For that column ax=0, (ay/S)_x=0 implies ay=0 on a dense set.
check(derivative(u,1).subs({ax:0,axy:0})+ay*ds/S**2)
check((S**2*div[3]).subs({ax:0,ay:0,axx:0})+4*(1+h-s)*a)
print("All four row equations and inactive column elimination passed.")
# B_y with u_x=0. Radial equation gives u_y=h_y u/U.
check((derivative(B,2)-S*(4*(1+2*h)*u+dh*derivative(u,2))).subs(axy,ds*ay/S))
check(4*(1+2*h)*U+dh**2-4*(j*(1+2*h)-h*h))
# Angular shape and full Maxwell solution, no condition on D(x,p).
q=sp.Symbol('q')
norm={a:q*ds/2,ax:q*dss/2,ay:0,axx:-2*q*ds,axy:0,ayy:0}
check(div.subs(norm))
print("Polar elimination and aligned Maxwell solution passed on either row.")
# Verify the scalar kinetic term is varied before alignment. Its current is
# proportional to the anticommutator with the condensate projector.
A11,A22,re,im=symbols('A11 A22 re im',real=True)
H=Matrix([[A11,re-sp.I*im],[re+sp.I*im,A22]])
I=sp.eye(2)
swap=Matrix([[0,1],[1,0]])
L=(sp.diag(1,0),sp.diag(0,1))
for P in L:
    check((I-P)*P)
    check(swap*P*swap-(I-P))
    for w in [A11,A22,re,im]:
        check(diff(sp.trace(P*H**2),w)-sp.trace((P*H+H*P)*H.diff(w)))
    # Mass from the scalar covariant derivative acts on 3/4 generators per row.
    assert sp.hessian(sp.trace(P*H**2),(A11,A22,re,im)).rank()==3
assert sp.hessian(sp.trace(H**2),(A11,A22,re,im)).rank()==4
print("Fundamental vector stabilizers, matrix variation and exchange passed.")
# Mixed term variation sign and independent gradients on the two time components.
R,Bb,T,kappa=symbols('r b T kappa')
fpx,fxp=symbols('Fp_tau Fx_tilde_tau')
C=Bb*S*fpx-R*T*fxp
mix=kappa*S*T*C**2/2
check(diff(mix,fpx)-kappa*S*T*Bb*S*C)
check(diff(mix,fxp)+kappa*S*T*R*T*C)
X,P,Y,W=symbols('x p y v',real=True)
f=sp.Function('f')(P,W)
g=sp.Function('g')(X,Y)
r,b=sin(X),sin(P)
C0=b*diff(r*cos(X)*f,P)-r*diff(b*cos(P)*g,X)
check(C0-r*b*(cos(X)*f.diff(P)-cos(P)*g.diff(X)))
K=sp.Function('K')(Y,W)
HH,JJ=sp.sinh(Y)**2,sp.sinh(W)**2
SS,TT=R**2+HH,Bb**2+JJ
check(SS**2*TT**2*diff(K/(SS*TT),Y,W) -
      (SS*TT*K.diff(Y,W)-SS*JJ.diff(W)*K.diff(Y)-TT*HH.diff(Y)*K.diff(W)+HH.diff(Y)*JJ.diff(W)*K))
check(C0.diff(Y,W))
const=sp.Symbol('c')
check(C0.subs({f:const*b,g:const*r}).doit())
check(C0.subs({f:b**3,g:r**3}).doit()-3*b*r*cos(X)*cos(P)*(b*b-r*r))
check(diff(R*Bb,R)-Bb)
check(diff(R*Bb,Bb)-R)
print("Mixed Euler terms, removal of the integration function, product and cubic control passed.")
# The opposite central character is allowed by writing each vector as a
# conjugate doublet. This is a representation identity even off the background.
J=Matrix([[0,1],[-1,0]])
check(J*(-H.T)*J.inv()-(H-sp.trace(H)*I))
# Scalar EOM at the constant orthogonal pair. The null ansatz makes A^2=0,
# and the divergence acts only on the radial derivative of the numerator.
check(sum(derivative((S*inv*A)[i],i) for i in idx)-ax)
# Densitized gauge currents live in the radial component for each row.
for P0 in L:
    for i in idx:
        check((S*inv*k/S)[i]*(P0*H+H*P0)-x[i]*(P0*H+H*P0))
    H0=(I-P0)*a
    check(H0*P0)
    check(H0*P0+P0*H0)
    check(H0*((I-P0)*ax)-((I-P0)*ax)*H0)
# A simple weight test. With weight w=1, equal *quadratic* fluxes solve C=0.
check((diff(sin(P)**2,P)*r*cos(X)-diff(sin(X)**2,X)*b*cos(P)))
cubic=sp.trigsimp(C0.subs({f:b**3,g:r**3}).doit())
check(cubic.subs({X:pi/4,P:pi/6})+3*sp.sqrt(3)/32)
print("Conjugate-doublet convention, constant selectors and alternative-weight control passed.")
# Test both the conformal generator and the rank of the new kinetic term.
check(diff(sin(X),X)*sin(X)-sin(X)*cos(X))
check(diff(sp.log(sp.tan(X/2)),X)*sin(X)-1)
rank_test=sp.hessian(mix,(fpx,fxp))
vec=Matrix([Bb*S,-R*T])
check(rank_test-kappa*S*T*vec*vec.T)
assert rank_test.rank()==1
# Independent check of a mixed-curvature ambiguity. The only changed component
# (up to antisymmetry) has indices (p,x). The first projector is unchanged.
gamma,dp,dx,p0,x0=symbols('gamma dp dx p0 x0')
chi=gamma*P*X
coords=sp.symbols('tau'),X,Y,sp.symbols('phi'),sp.symbols('tt'),P,W,sp.symbols('pp')
dA=Matrix([diff(chi,t) if i<4 else 0 for i,t in enumerate(coords)])
dF=Matrix(8,8,lambda i,j:diff(dA[j],coords[i])-diff(dA[i],coords[j]))
check(dF-gamma*(sp.eye(8)[:,5]*sp.eye(8)[:,1].T-sp.eye(8)[:,1]*sp.eye(8)[:,5].T))
check(sp.integrate(dA[1].subs(P,p0+dp)-dA[1].subs(P,p0),(X,x0,x0+dx))-gamma*dp*dx)
print("Radial dilation, rank-one mixed Hessian and mixed-loop phase passed.")
# Restrict to diag(E*A,A) on a pair z,Ez. Test the two contributions to
# the integral with independent row contractions and scalar norms, using
# trace-curvature variables obtained by exchanging the two row blocks.
Xz,Yz,Xw,Yw=symbols('Xz Yz Xw Yw')
row1,row2,opp1,opp2,kz,kw,uz,uw=symbols('M1 M2 N1 N2 kz kw uz uw')
Cz=Bb*S*(Xz+Yw)-R*T*(Yz+Xw)
Cw=R*T*(Xw+Yz)-Bb*S*(Yw+Xz)
check(Cz+Cw)
M,N=row1+row2,opp1+opp2
kin_z=-M/4-kz-uz
kin_w=-N/4-kw-uw
full_z=kin_z+kin_w+kappa*Cz**2/2
full_w=kin_w+kin_z+kappa*Cw**2/2
red_z=kin_z+kappa*Cz**2/4
red_w=kin_w+kappa*Cw**2/4
check(full_z+full_w-2*(red_z+red_w))
# For any variation, projection to the exchange-fixed subspace leaves
# the first variation of an invariant functional unchanged at a fixed pair.
# First-order Taylor coefficients at the fixed point are arbitrary.
delta_z,delta_w,f1,f2=symbols('dz dw f1 f2')
def first(u,v):
    return f1*u+f2*v
def sym_first(u,v):
    return first(u,v)+first(v,u)
avg=(delta_z+delta_w)/2
check(sym_first(delta_z,delta_w)-sym_first(avg,avg))
# The exchange-related addition A -> A+gamma*p*dx has vanishing added
# trace curvature yet distinct mixed holonomy eigenphases.
perm=sp.eye(8)[[4,5,6,7,0,1,2,3],:]
check(perm.T*dF*perm+dF)
assert dF[5,1]==gamma
print("Ordered-pair reduction, exchange averaging and opposite rectangle phases passed.")
