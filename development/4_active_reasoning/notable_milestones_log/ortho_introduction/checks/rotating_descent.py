"""Exact arbitrary-profile Ricci and Maxwell check for the projective branch.
Run python checks/rotating_descent.py with SymPy and assertions enabled.
Off the turning point use u=sin chi, z=-a_hat cos theta. The open patch
has cos chi>0. The smooth chi formulas in the note extend by continuity.
Cyclic coordinates T0,P0 obey dT0=dt-a_hat/C dphi, dP0=dphi/(a_hat*C).
The order is (T0,P0,u,z). The one-forms are dT0+z²dP0 and dT0-u²dP0.
"""
import sympy as sp
if not __debug__:
    raise RuntimeError("Enable Python assertions")
u,z,j,W,Du,Duu,q = sp.symbols('u z j W W_u W_uu q',real=True)
s,h=u*u,z*z
U,S=j-h,s+h
V=s+j+W
f=(V-U)/S
def du(e):
    return e.diff(u)+e.diff(W)*Du+e.diff(Du)*Duu
def dz(e):
    return e.diff(z)
def zero(e):
    return sp.S.Zero
der=(zero,zero,du,dz)
def simple(M):
    return M.applyfunc(sp.factor)
def vanishes(M):
    for e in M:
        assert sp.simplify(sp.factor(e))==0,e
T=sp.Matrix([[1,h,0,0],[1,-s,0,0],[0,0,1,0],[0,0,0,1]])
P=sp.diag(-V/S,0,S/V/(1-s),0)
H=sp.diag(0,U/S,0,S/U/(1+h))
g=T.T*(P+H)*T
inv=simple(T.inv()*(P+H).inv()*T.inv().T)
vanishes(g*inv-sp.eye(4))
ix=range(4)
dg=[simple(g.applyfunc(D)) for D in der]
# gamma[i][a,b] = Gamma^a_{ib}. Compute every entry of Ricci independently.
gamma=[simple(inv*sp.Matrix(4,4,lambda a,b:(dg[b][a,i]+dg[i][a,b]-dg[a][i,b])/2)) for i in ix]
tr=[sp.cancel(sp.trace(m)) for m in gamma]
def ric(i,k):
    val=sum(der[r](gamma[i][r,k])+tr[r]*gamma[i][r,k] for r in ix)
    val-=der[k](tr[i])+sp.trace(gamma[i]*gamma[k])
    return sp.cancel(sp.together(val))
R=sp.Matrix(4,4,ric)
# Convert to the diagonal coframe before comparing coefficients.
Y=sp.Matrix(g[:,0])
extra=simple(T.inv().T*(R-2*Y*Y.T-2*f*g)*T.inv())
b=((1-2*s)*W-u*(1-s)*Du)/S**2
c=-((1-s)*Duu-u*Du+4*W)/(2*S)-b
vanishes(extra-c*P-b*H)
# Ricci correction cP+bH gives Einstein correction -bP-cH.
assert sp.factor(sp.trace((P+H).inv()*extra)-2*(b+c))==0
assert sp.factor(du(S**2*b)-2*u*S*(b+c))==0
print("All Ricci entries and both stress operators passed for arbitrary W.")
# Charge profile has b=+q²/S², c=-q²/S².
def profile(w):
    return {W:w,Du:w.diff(u),Duu:w.diff(u,2)}
qc=profile(q*q*(1-2*s))
assert sp.factor(b.subs(qc)-q*q/S**2)==0 and sp.factor(c.subs(qc)+q*q/S**2)==0
L=sp.sqrt(1-s)
potential=-q*u*L/S*T[0,:].T
F=simple(sp.Matrix(4,4,lambda i,k:der[i](potential[k])-der[k](potential[i])))
vol=S/(L*sp.sqrt(1+h))
assert sp.factor(g.det()+vol**2)==0
D=simple(vol*inv*F*inv)
for k in ix:
    assert sp.simplify(sp.factor(sum(der[i](D[i,k]) for i in ix)))==0
# Avoid syntactically different square roots by using F^ab without a volume.
EM=2*(F*inv*F.T-g*sp.trace(F*(inv*F*inv).T)/4)
vanishes(T.inv().T*EM*T.inv()-q**2/S**2*(H-P))
print("Maxwell divergence and all stress components passed independently of W.")
# A sign-reversing partner on the circular chart, with z -> -z,
# leaves T and the metric even in z. dchi and dz reverse, K and L stay fixed.
A=sp.diag(1,1,-1,-1)
gchi=T.T*sp.diag(-V/S,U/S,S/V,S/U/(1+h))*T
vanishes(A.T*gchi.subs(z,-z)*A-gchi)
vanishes(A.T*(-potential.subs(z,-z))+potential)
print("Even radial metric and odd potential parity passed in the circular chart.")
m=sp.symbols('m')
clean=profile(-2*m*u*L)
even=profile(-2*m*u*(1-2*s))
for coefficient in [b,c]:
    assert sp.simplify(coefficient.subs(clean))==0
assert sp.factor(b.subs(even)-2*m*u**3*(2*s-3)/S**2)==0
assert sp.factor((b+c).subs(even)-m*u*(10*s-9)/S)==0
print("Old mass gives zero excess. Projective mass needs the stated extra stress.")
# Check the proposed material derivative in arbitrary diagonal-coframe components.
# This varies the inverse metric in each independent direction before specializing.
delta=sp.Matrix(4,4,lambda i,k:sp.Symbol('d%d%d'%tuple(sorted((i,k)))))
G=P+H
time=T[:,0]
v=G*time
ell0=(1-f)-b
# d(metric) = -G delta G. The material vector and covariant H are fixed.
dL=-(v.T*delta*v)[0]+(c-b)*sp.trace(delta*H)/2
stress=2*v*v.T+(1-f)*G-b*P-c*H
assert sp.simplify(-2*(dL-ell0*sp.trace(G*delta)/2)-sp.trace(stress*delta))==0
print("First variation of the reference-field realization passed.")
