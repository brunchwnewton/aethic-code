"""Tests of the mixed Ricci identity, pairing projection and curvature limits.
Use h,j and s,t as formal variables before differentiating by the four angles.
"""
from sympy import symbols, eye, trace, factor, simplify, limit, Rational as Q
s,t,h,j,d,dx,dp=symbols('s t h j d dx dp')
S,T,U=s+h,t+j,j-h
I=eye(4)
tau,K,Y,phi=[I[:,i] for i in range(4)]
def block(s,h,u):
    k=tau+h*phi
    w=K-u*phi
    return k*w.T+w*k.T-(d+h)/(s+h)*k*k.T+(s+h)*(Y*Y.T/u+u*phi*phi.T)
g=block(s,h,U)
b=block(t,j,-U)
Gi=g.inv().applyfunc(factor)
Bi=b.inv().applyfunc(factor)
M=(Gi*g.diff(j)).applyfunc(factor)
L=(Bi*b.diff(h)).applyfunc(factor)
div1=factor((S*M[2,2]).diff(h)/S-trace(M*Gi*g.diff(h))/2)
div2=factor((T*L[2,2]).diff(j)/T-trace(L*Bi*b.diff(j))/2)
assert div1==div2==0
assert factor(trace(M*M)-2/U**2)==factor(trace(L*L)-2/U**2)==0
Rhv=factor((div1+div2-M[2,2]*L[2,2])/2)
assert factor(Rhv-1/(2*U**2))==0
# These traces are the possible mixed angular-radial corrections.
Mp=(Gi*g.diff(d)).applyfunc(factor)
Lx=(Bi*b.diff(d)).applyfunc(factor)
for mat in (M*Gi*g.diff(s),M*Mp,Lx*Bi*b.diff(j),L*Bi*b.diff(t),L*Lx,Mp*Gi*g.diff(h)):
    assert factor(trace(mat))==0
print('R_yv / (h_y*j_v) =',Rhv)
# Ordinary projection of -[K,L]. The cross-bracket terms are principal.
V=d+j
W=phi-h*tau
Nul=(s*tau+phi+V*K/2)/S
sx,ddx=symbols('sx ddx')
br=sx*Nul.diff(s)+ddx*Nul.diff(d)
assert factor((W.T*g*W)[0]-S*U)==0
assert factor(-(W.T*g*br)[0]/(S*U)-sx/S**2)==0
print('Transverse Nijenhuis coefficient = sin(2x)/S^2')
# Scalar, ambient derivatives on the equal-radius path, and slope dependence.
c,u=symbols('c u')
R=6*((d+h)/S+(d+j)/T)+2*(j*(1+j)/T-h*(1+h)/S)/U
def diag(f):
    return factor(f.subs({t:s,j:h+u}))
def at_edge(f):
    return limit(diag(f),u,0)
R0=12*(d+h)/S+2*(s*(1+2*h)+h*h)/S**2
assert factor(at_edge(R)-R0)==0
slope=limit(factor(R.subs({j:h+u,t:s-c*u})),u,0)
assert factor(slope-R0-2*c*h*(1+h)/S**2)==0
rx=at_edge(U*(R.diff(s)*sx+R.diff(d)*dx))
rp=at_edge(U*(R.diff(t)*sx+R.diff(d)*dp))
assert factor(rx-2*h*(1+h)*sx/S**2)==0 and factor(rx+rp)==0
assert at_edge(U*R.diff(h))==at_edge(U*R.diff(j))==0
val=R0.subs({d:0,s:Q(9,34),h:Q(1,24)})
deriv=factor((d+h)/S*(rx**2+rp**2)).subs({d:0,s:Q(9,34),h:Q(1,24),sx:Q(15,17)})
assert val==Q(4862,625) and deriv==Q(353736,1953125)
print('Equal radius limits of R and U^2*norm(grad R)^2',val,deriv)
print('All mixed, pairing and curvature-limit checks passed.')
