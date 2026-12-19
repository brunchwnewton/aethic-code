"""Reproduction for the two v0.7 chapters. Python 3 + SymPy, NumPy, SciPy.
The ODE uses c and dc directly. The area and phase predictions are independent.
"""
import sympy as s
import numpy as np
from scipy.integrate import solve_ivp,quad
from itertools import combinations
if not __debug__: raise RuntimeError('Use assertions.')
j=s.I; I=s.eye(3); J=I[:,::-1]; E=I[:,0]*I[2,:]
x,y,m,q,a,t,h=s.symbols('x y m q a t h',real=True)
def zero(A):
    for u in (list(A) if isinstance(A,s.MatrixBase) else [A]):
        assert s.cancel(s.expand(u))==0,s.factor(u)
def comm(A,B):return A*B-B*A
def proj(v):return (v*v.H*J/(v.H*J*v)[0]).applyfunc(s.cancel)
c0=I[:,1]*I[1,:]
z=x+j*y
c=proj(s.Matrix([z,1,0]))
S=2*c-I
zero(c*c-c);zero(S*S-I);zero(S.H*J*S-J);zero(S.det()-1)
R=t*(I-c)+t**-2*c
zero(R.det()-1);zero(R.subs(t,-1)-S);zero(R.subs(t,j)**2-S)
zero((R-t*I)*t**2-(1-t**3)*c)
zero(R*(I-c)-t*(I-c))
print('Phase lift, block, centre and antipode identities passed.')
A=[comm(c,c.diff(k)) for k in [x,y]]
Y=s.Matrix([[0,z,0],[0,0,-s.conjugate(z)],[0,0,0]])
g=I+Y+Y**2/2; gi=I-Y+Y**2/2
zero(g.H*J*g-J);zero(g*c0*gi-c)
for k,B,T in zip([x,y],A,[j*y,-j*x]):
    zero(2*B-S*S.diff(k));zero(B.H*J+J*B)
    zero(c.diff(k)+comm(B,c));zero(gi*B*g+gi*g.diff(k)-T*E)
    zero(c*B*c);zero((I-c)*B*(I-c))
F=comm(c.diff(x),c.diff(y))
zero(A[1].diff(x)-A[0].diff(y)+comm(*A)-F);zero(F+2*j*E)
zero(c*F);zero(F*c);zero(F**2)
Q=I+j*h*E
zero(Q*c*Q.inv()-c)
V=s.Matrix([[0,0,0],[1,0,0],[0,1,0]])
zero(Q*V*Q.inv()-V-j*h*(I[:,0]*I[1,:]-I[:,1]*I[2,:]))
print('Half current, parallel projector, complex null curvature and shear passed.')
# Full orbit at e2: the four off-block directions and their brackets.
Ds=[proj(s.Matrix([t*u,1,t*v])).diff(t).subs(t,0) for u,v in [(1,0),(j,0),(0,1),(0,j)]]
def flatten(B):
    return s.Matrix([s.re(u) for u in B]+[s.im(u) for u in B])
def stack(mats):return s.Matrix.hstack(*[flatten(B) for B in mats])
C=stack(comm(u,v) for u,v in combinations(Ds,2))
assert stack(Ds).rank()==C.rank()==C.row_join(stack([j*E,j*(c0-I/3)])).rank()==4
print('Curvature spans stabilizer rank 4 including the shear and relative phase.')
# Ernst profile, x=r-m, y=a cos(theta), d^2=m^2-q^2-a^2.
N=x*x+y*y+q*q-m*m
p=proj(s.Matrix([z+m,q,(z-m)/2]))
zero((p*comm(p.diff(x),p.diff(y))).trace()-2*j*(q*q-m*m)/N**2)
e=(z-m)/(z+m);phi=q/(z+m)
for f in [e,phi]:
    d=x*x-m*m+q*q+a*a
    def dot(f,b):return d*f.diff(x)*b.diff(x)+(a*a-y*y)*f.diff(y)*b.diff(y)
    lap=(d*f.diff(x)).diff(x)+((a*a-y*y)*f.diff(y)).diff(y)
    zero(N/((z+m)*(s.conjugate(z)+m))*lap-dot(e,f)-2*s.conjugate(phi)*dot(phi,f))
print('Both stationary Ernst potential equations and projected curvature passed.')
# Transport around rectangles by direct parallel transport in the ambient basis.
Jn=np.fliplr(np.eye(3)); Id=np.eye(3,dtype=complex)
def integrate(path,v,dv,mult=1):
    U=Id.copy()
    for s0,s1 in zip(path,path[1:]):
        dz=s1-s0
        def rhs(t,u):
            b=v(s0+t*dz)[:,None];db=dv(dz)[:,None]
            H=b@b.conj().T@Jn; dH=(db@b.conj().T+b@db.conj().T)@Jn
            c=H/np.trace(H); dc=(dH-c*np.trace(dH))/np.trace(H)
            return (mult*(dc@c-c@dc)@u.reshape(3,3)).ravel()
        sol=solve_ivp(rhs,[0,1],U.ravel(),method='DOP853',rtol=2e-12,atol=2e-14)
        assert sol.success
        U=sol.y[:,-1].reshape(3,3)
    return U
v=lambda z:np.array([z,1,0]);dv=lambda d:np.array([d,0,0])
errors=[]
for z0 in (1+.1j,1.7-.3j):
    for w,b in [(.4,.25),(.1,-.3),(-.2,.3),(.4,0)]:
        path=[z0,z0+w,z0+w+1j*b,z0+1j*b,z0]
        for scale in [1,2]:
            U=integrate(path,v,dv,scale)
            target=Id+2j*w*b*np.array(E,complex)*(scale==1)
            errors.append(np.max(np.abs(U-target)))
assert max(errors)<1e-9
print('16 closed ODE paths (half and full current), largest error %.3g'%max(errors))
for M,Q0 in [(1,.55),(.8,1.1),(1,1)]:
    v=lambda z:np.array([z+M,Q0,(z-M)/2]);dv=lambda d:np.array([d,0,d/2])
    X=2.;Y=.03;W=.7;B=.25;z0=X+1j*Y
    path=[z0,z0+W,z0+W+1j*B,z0+1j*B,z0]
    U=integrate(path,v,dv)
    delta=Q0**2-M**2
    angle=quad(lambda x:quad(lambda y:2*delta/(x*x+y*y+delta)**2,Y,Y+B)[0],X,X+W)[0]
    err=np.linalg.norm(U@v(z0)-np.exp(-1j*angle)*v(z0))
    assert err<2e-10 and np.linalg.norm(U-Id)>1e-5
    print('m=%.2f q=%.2f line angle %.9f, line error %.2g, ||U-I|| %.6g'%(M,Q0,-angle,err,np.linalg.norm(U-Id)))
# Eta difference and projective scalar sector energies.
zero((1+t)**3*s.diff(t**2/(1+t),t,2)-2)
assert s.simplify(s.zeta(-3)/2-s.Rational(1,240))==0
assert s.zeta(-3)*4==s.Rational(1,30)
assert s.zeta(-3)*(-7)/2==-s.Rational(7,240)
print('Spectral generating function and scalar vacuum energy sums passed.')
# Integrated anisotropic shear with constant pulled-back cubic.
a0=s.eye(8)[:,0];v0=s.eye(8)[:,1]
H=v0*a0.T;coords=s.Matrix(s.symbols('u0:8'))
zero(H**2);zero((coords+v0*coords[0]**2/2).jacobian(coords)-s.eye(8)-coords[0]*H)
print('Anisotropic exact-coframe counterexample passed.')

# Compare the two Lorentz forms and the native phase at one point.
A=s.diag(1,-2,1);M=E+E.T
U=s.Matrix([[0,1,0],[0,0,1],[0,0,0]]);V=U.T
image=a*A/s.sqrt(3)+x*M+y*(U+V)/s.sqrt(2)+q*(U-V)/s.sqrt(2)
zero(s.trace(image**2)/2-(a*a+x*x+y*y-q*q))
D=s.diag(1,j,1)
for W in [U,V]:
    other=D*W*D.inv()
    for K in [A,M,U,V]:zero(s.trace(other*K))
    zero(D*other*D.inv()+W)
zero(D*A*D.inv()-A);zero(D*M*D.inv()-M)
# Two paths, offset fitted once.
r,k,g=s.symbols('r k g',real=True)
cost=176*(r*(g+h)**2+(1-r)*(g+k)**2)
best=-(r*h+(1-r)*k)
zero(s.diff(cost,g).subs(g,best))
zero(cost.subs(g,best)-176*r*(1-r)*(h-k)**2)
print('Block isometry, quarter-turn obstruction and two-route selection passed.')
# No invariant three-positive plane for nonzero shear.
a,b,d,e,f,g,p,u=s.symbols('a b d e f g p u',real=True)
Y=s.Matrix([[a+j*b,d+j*e,f],[g+j*p,-2*a,d-j*e],[u,g-j*p,a-j*b]])
zero(Y.H*J-J*Y)
NY=comm(j*E,Y)
zero(comm(j*E,NY)-2*u*E)
zero(s.trace(NY**2)/2+u*u)
zero(NY.subs({u:0,g:0,p:0,b:0}))
assert s.Matrix([s.expand(v).as_real_imag()[i] for v in NY for i in (0,1)]).jacobian([a,b,d,e,f,g,p,u]).rank()==4
print('Nonpositive shear image, kernel dimension and nilpotence passed.')
# Direct weighted least squares against two geometric formulas.
rng=np.random.default_rng(841)
worst=0
for count in range(2,12):
 for repeat in range(30):
    v=rng.normal(size=(count,2));w=rng.uniform(.1,2,count);w/=sum(w)
    if repeat==0:v[:,1]=2*v[:,0]+.3
    if count==3 and repeat==1:v=np.array([[1.,0],[2.,0],[1.,1]]);w[:]=1/3
    ii,jj=np.triu_indices(count,1);W=np.sqrt(w[ii]*w[jj])
    C=np.eye(count)[jj]-np.eye(count)[ii]
    area=v[:,0,None]*v[:,1]-v[:,1,None]*v[:,0]
    rhs=W*area[ii,jj];L=W[:,None]*C
    offsets=np.linalg.lstsq(L,rhs,rcond=None)[0]
    U=v-w@v
    result=np.linalg.norm(L@offsets-rhs)**2
    triangles=sum(w[i]*w[k]*w[l]*(area[i,k]+area[k,l]+area[l,i])**2 for i,k,l in combinations(range(count),3))
    det=np.linalg.det((U.T*w)@U)
    err=max(abs(result-det),abs(result-triangles),np.max(np.abs(offsets-w@offsets-w@area)))
    worst=max(err,worst)
    assert err<1e-11
    if count==3 and repeat==1:assert abs(result-1/27)<1e-14
print('300 collective networks, largest offset or cost error %.3g'%worst)
