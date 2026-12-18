# Metric convention when applicable: contrast = 2*weight - 1 (Entry 782).
"""Entry 767. Run with Python 3, SymPy, NumPy and SciPy. No project imports.
Check full curvature by differentiating the 8-metric, then solve Jacobi's
initial-value equations separately and compare with the formula in the note.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp, quad
from numpy.linalg import norm
from math import sin, cos, tan, pi
if not __debug__:
    raise RuntimeError('Enable assertions')
def close(x,y,tol=3e-10):
    assert np.allclose(x,y,atol=tol,rtol=tol), (x,y)
def block(s,h,U,V,sgn):
    k=sp.Matrix([1,0,0,h])
    w=sp.eye(4)[:,3]-k/(s+h)
    r,y=sp.eye(4)[:,1:3].columnspace()
    return k*r.T+r*k.T-V/(s+h)*k*k.T+sgn*(s+h)*(y*y.T/U+U*w*w.T)
s,h,t,j,D,sx,hy,tp,jv,dx,dp,dxx,dpp,dxp=sp.symbols('s h t j D sx hy tp jv dx dp dxx dpp dxp')
g=block(s,h,j-h,D+j,1)
b=block(t,j,j-h,D+h,-1)
G=sp.diag(g,b)
data={1:{s:sx,sx:2-4*s,D:dx,dx:dxx,dp:dxp},2:{h:hy,hy:2+4*h},
      5:{t:tp,tp:2-4*t,D:dp,dp:dpp,dx:dxp},6:{j:jv,jv:2+4*j}}
def der(M,i):
    return sum((M.diff(k)*v for k,v in data.get(i,{}).items()),sp.zeros(*M.shape))
d0=[der(G,i) for i in range(8)]
dd0=[[der(Q,i) for Q in d0] for i in range(8)]
E=sp.eye(8)
R=sp.Rational
def geometry(sample):
    def sub(M):return M.xreplace(sample)
    G0=sub(G)
    d=[sub(Q) for Q in d0]
    dd=[[sub(Q) for Q in row] for row in dd0]
    Gi=G0.inv()
    # Gamma[i] maps a vector w to Gamma(∂i,w).
    def first(d,i):
        return sp.Matrix(8,8,lambda a,c:(d[i][a,c]+d[c][a,i]-d[a][i,c])/2)
    Gam=[Gi*first(d,i) for i in range(8)]
    def dg(i,k):return Gi*(first(dd[i],k)-d[i]*Gam[k])
    def tidal(k):
        active=[i for i,z in enumerate(k) if z]
        directional=sum((k[i]*Gam[i] for i in active),sp.zeros(8))
        # R(u,k)k in coordinates; do not hold a row fixed during differentiation.
        return sp.Matrix.hstack(*[sum((k[i]*((dg(a,i)-dg(i,a))*k) for i in active),sp.zeros(8,1))
            +(Gam[a]*directional-directional*Gam[a])*k for a in range(8)])
    h0=sample[h]
    W=sp.Matrix.hstack(E[:,2],E[:,3]-h0*E[:,0],E[:,4:])
    key=E[:,1]
    assert (key.T*G0*W).is_zero_matrix
    assert (Gam[1]*key).is_zero_matrix and (Gam[1]*E[:,5]).is_zero_matrix
    assert (Gam[1][4:,:4]).is_zero_matrix
    assert (Gam[1]*E[:,4:]-E[:,4:]*Gam[1][4:,4:]).is_zero_matrix
    T=sample[t]+sample[j]
    N=sp.eye(4)[:,1]*sp.Matrix([[1,0,0,sample[j]]])
    Op=tidal(key)
    assert G0*Op==Op.T*G0
    screen=(W.T*G0*W).inv()*W.T*G0*Op*W
    target=sp.diag(sp.eye(2),sample[dxx]*N/(2*T))
    assert screen==target and (N*N).is_zero_matrix
    assert screen.trace()==2
    # Variation in either source parameter has zero horizontal trace.
    for i in [5,6]:
        assert (Gi[:4,:4]*d[i][:4,:4]).trace()==0
    # An initially horizontal null geodesic with p_sigma=1 and L=p_y=0.
    S=sample[s]+h0
    P=sp.Matrix([-(sample[D]+sample[j])/(2*S),1,0,-h0*(sample[D]+sample[j])/(2*S),0,0,0,0])
    v=Gi*P
    assert (P.T*v)[0]==0
    acc=-sum((v[i]*Gam[i]*v for i in range(8)),sp.zeros(8,1))
    assert acc[6]==(sample[j]-h0)*sample[jv]/(2*S*T)
    assert acc[6]!=0
    # A diagonal null ray also allowed by the 8D geometry.
    assert (Gam[1]*E[:,5]+Gam[5]*E[:,1]).is_zero_matrix
    assert tidal(E[:,1]+E[:,5]).trace()==4
    print('Exact screen, tilt, trace and null escape:',sample[s],sample[dxx],acc[6])
# Arbitrary jets for D check independence of the profile. Second point at the double quarter turn.
geometry({s:R(9,25),sx:R(24,25),t:R(25,169),tp:R(120,169),h:R(49,576),hy:R(175,288),
          j:R(9,16),jv:R(15,8),D:R(5,7),dx:R(-3,7),dp:R(2,5),dxx:R(13,9),dpp:R(-9,7),dxp:R(7,3)})
geometry({s:R(1,2),sx:1,t:R(1,2),tp:1,h:0,hy:0,j:R(9,16),jv:R(15,8),
          D:R(1,2),dx:sp.sqrt(2),dp:0,dxx:2*sp.sqrt(2),dpp:0,dxp:-2})
# Ordinary curvature coefficient for all S>0.
assert sp.cancel(-(1-2*s)/(s+h)+(s*(1-s)+h*(1+h))/(s+h)**2-1)==0
print('Universal angular focusing identity passed.')
def jacobi(x,alpha,j,contrast,L):
    T=sin(alpha)**2+j
    def d(z):return .5-cos(2*z)*(.5*cos(2*alpha)+contrast*sin(2*alpha)*sin(z))
    def d1(z):return sin(2*z)*cos(2*alpha)+.5*contrast*sin(2*alpha)*(cos(z)-3*cos(3*z))
    def d2(z):return 2*cos(2*z)*cos(2*alpha)+.5*contrast*sin(2*alpha)*(9*sin(3*z)-sin(z))
    N=np.zeros((4,4));N[1,:]=[1,0,0,j]
    I=np.eye(6)
    def rhs(u,state):
        pair=state.reshape(12,12)
        H=np.zeros_like(I);H[:2,:2]=np.eye(2);H[2:,2:]=d2(x+u)*N/(2*T)
        return np.vstack([pair[6:],-H@pair[:6]]).ravel()
    Z=solve_ivp(rhs,[0,L],np.eye(12).ravel(),method='DOP853',atol=2e-14,rtol=4e-14).y[:,-1].reshape(12,12)
    C,B=Z[:6,:6],Z[:6,6:]
    gamma=quad(lambda u:(L-u)**2*d2(x+u)/(2*T),0,L)[0]
    close(gamma,(2*quad(d,x,x+L)[0]-2*L*d(x)-L**2*d1(x))/(2*T))
    expected=np.zeros_like(I)
    expected[:2,:2]=np.eye(2)*tan(L)
    expected[2:,2:]=L*np.eye(4)+gamma*N
    close(np.linalg.solve(C,B),expected)
    close(np.linalg.det(C),cos(L)**2)
    close(np.linalg.det(B),L**4*sin(L)**2)
    print('Screen transfer passed, u = %.5f, tan u = %.7f, shear = %.9f'%(L,tan(L),gamma))
for L in [.01,pi/4,1.42,1.72]:
    jacobi(pi/4,pi/6,9/16,1.25,L)

def lanes(p,q):
    f=p[0]*q[1:]-q[0]*p[1:]
    g=np.cross(p[1:],q[1:])
    w=np.hypot(norm(f),norm(g))
    return f/w,g/w
def qmul(p,q):
    return np.r_[p[0]*q[0]-p[1:]@q[1:],p[0]*q[1:]+q[0]*p[1:]+np.cross(p[1:],q[1:])]
def qbar(p):return np.r_[p[0],-p[1:]]
rng=np.random.default_rng(767)
unit=lambda x:x/norm(x)
for _ in range(240):
    p,q=map(unit,rng.normal(size=(2,4)))
    J,K=lanes(p,q)
    close(J@K,0)
    close([norm(J+K),norm(J-K)],[1,1])
    # Make an orthonormal basis by a split boost.
    w=-np.arctanh(p@q)/2
    a=unit(np.cosh(w)*p+np.sinh(w)*q)
    c=unit(np.sinh(w)*p+np.cosh(w)*q)
    close(a@c,0)
    close(lanes(a,c),(J,K))
    close(qmul(c,qbar(a)),np.r_[0,J+K])
    close(qmul(qbar(a),c),np.r_[0,J-K])
    # Twist, oriented affine line, and closest point.
    foot=np.cross(J,K)/(J@J)
    close(norm(foot),norm(K)/norm(J))
    for W in p,q:
        close(np.cross(W[1:]-foot*W[0],J),np.zeros(3))
    n=unit(J)
    loc=unit(np.r_[1,foot])
    close(lanes(loc,np.r_[0,n]),(J,K))
    # The same ray relative to a node on it has agreeing axes.
    right=qmul(qbar(loc),np.r_[0,n])
    close(lanes(loc,qmul(loc,right)),(J,K))
    close(qmul(qmul(loc,np.r_[0,J-K]),qbar(loc)),np.r_[0,J+K])
    z=rng.uniform(.01,1)
    mat=np.diag([1,z,z,z])
    A,B=lanes(mat@p,mat@q)
    close([A,B],np.array([J,z*K])/np.hypot(norm(J),z*norm(K)))
    close(norm(B)/norm(A),z*norm(K)/norm(J))
    # The anisotropic readout first acts on the plane.
    M=rng.normal(size=(4,4));M=M.T@M+np.eye(4)
    na,ka=lanes(M@p,M@q)
    W=M@p
    close(np.cross(W[1:]-np.cross(na,ka)/(na@na)*W[0],na),np.zeros(3))
    # The fixed-energy null family has q0=0, not necessarily p.q=0.
    W=rng.normal(size=3)
    def lift(z):
        a=np.r_[1,z*W];b=np.r_[0,n*norm(a)]
        close(a@a,b@b)
        return lanes(a,b)
    F,H=lift(1);A,B=lift(z)
    close([A,B],np.array([F,z*H])/np.hypot(norm(F),z*norm(H)))
print('240 sky, boost, node, incidence, frame, chart and null family tests passed.')
# Angular averaging loses the first harmonic but retains a finite quadratic.
theta=np.arange(512)*2*pi/512
vec=np.stack([np.sin(theta),np.cos(theta)],axis=1)
close(vec.mean(0),[0,0]);close(vec.T@vec/len(theta),np.eye(2)/2)
# Referenced records do not stiffen their own common axis.
n=np.eye(3)[0]
def stiff(ms):
    return np.eye(3)+sum((np.eye(3)-np.outer(m,m) for m in ms),np.zeros((3,3)))
close(n@np.linalg.solve(stiff([n]*100),n),1)
close(n@np.linalg.solve(stiff(list(np.eye(3))*4),n),1/9)
for kappa in [0,1,3,8,99,4000]:
    mat=np.array([[1.,1.],[1.,4+kappa]])
    val,V=np.linalg.eigh(mat)
    low=val[0]
    residue=V[1,0]**2
    gap=3+kappa
    close(residue,(1-gap/np.hypot(gap,2))/2)
    close(low,1-1/(4+kappa-low))
    close(np.linalg.inv(2*np.eye(2)+mat)[1,1],residue/(2+low)+(1-residue)/(2+val[1]))
    close(np.linalg.eigvalsh(mat+np.diag([0.,1e-5]))[0]-np.linalg.eigvalsh(mat-np.diag([0.,1e-5]))[0],2e-5*residue,1e-12)
print('Twist variance, directional record stiffness and spectral derivative checks passed.')
# Integrate one nonprincipal null launch for the relative co-metric.
# Coordinates alternate cyclic and noncyclic as in the P1 note.
def H(state,mu):
    _,x,y,_,_,a,v,_=state[:8]
    p,r,w,f,q,l,z,o=state[8:]
    s,t,h,j=np.sin(x)**2,np.sin(a)**2,np.sinh(y)**2,np.sinh(v)**2
    D=s+t-2*s*t-np.sin(2*a)*np.sin(x)*np.cos(2*x)
    S,T,U=s+h,t+j,j-h
    L,M=f-h*p,o-j*q
    return (r*(p+L/S)+((D+j)*r*r+U*w*w+L*L/U)/(2*S)
           +mu*(l*(q+M/T)+((D+h)*l*l-U*z*z-M*M/U)/(2*T)))
state0=np.array([0,pi/4,0,0,0,pi/4,np.arcsinh(.75),0,-17/16,1,0,0,0,0,0,0])
def shoot(mu):
    def rhs(u,state):
        grad=np.imag(H(state[:,None]+1e-24j*np.eye(16),mu))/1e-24
        return np.r_[grad[8:],-grad[:8]]
    close(rhs(0,state0)[14],-15/8)
    Z=solve_ivp(rhs,[0,.25],state0,method='DOP853',atol=1e-13,rtol=1e-13,dense_output=True)
    assert Z.success
    close(H(Z.y,mu),0)
    close(Z.y[[8,11,12,15],:],state0[[8,11,12,15],None])
    close(2*(Z.sol(1e-4)[6]-state0[6])/1e-8,mu*135/136,5e-4)
    return Z.y[:,-1]
fixed=shoot(0)
close(fixed[4:8],state0[4:8])
for mu in [1.,.25,.0625,.015625,0.]:
    end=shoot(mu)
    print('mu %.6f  delta_eta %.9f  eta momentum %.9f  delta_sigma_vs_held %.9f'%
          (mu,end[6]-state0[6],end[14],end[1]-fixed[1]))

def rot(axis,angle):
    a=unit(axis)
    X=np.array([np.cross(a,v) for v in np.eye(3)]).T
    return np.eye(3)+sin(angle)*X+(1-cos(angle))*(X@X)
R1=rot(np.eye(3)[0],.83)
R2=rot(np.eye(3)[2],1.27)
M=np.vstack([R1-np.eye(3),R2-np.eye(3)])
assert np.linalg.matrix_rank(M)==3
for _ in range(200):
    a,b=map(unit,rng.normal(size=(2,3)))
    R3=rot(rng.normal(size=3),1.9)
    J0,J1,J2,J3=[(a+R@b)/2 for R in [np.eye(3),R1,R2,R3]]
    rb=np.linalg.lstsq(M,2*np.r_[J1-J0,J2-J0],rcond=None)[0]
    ra=2*J0-rb
    close(ra,a);close(rb,b)
    close((ra+R3@rb)/2,J3)
# Two distinct unit pairs are indistinguishable to a whole common-axis family.
for ang in [0,.6,1.7,3.14]:
    Rz=rot(np.eye(3)[2],ang)
    close(np.array([.8,0,.6])+Rz@np.array([0,.8,-.6]),
          np.array([.8,0,-.6])+Rz@np.array([0,.8,.6]))
print('200 three-node reconstructions, fourth-node predictions and coaxial controls passed.')

# Unresolved positions on great circles cap the largest shape eigenvalue.
M=np.zeros((4,4))
for _ in range(150):
    W=rng.normal(size=(4,2))
    P=W@np.linalg.solve(W.T@W,W.T)
    close(P@P,P)
    B=np.linalg.qr(W)[0]
    pts=vec@B.T
    close(pts.T@pts/len(pts),P/2)
    M+=P/300
close(np.trace(M),1)
assert np.max(np.linalg.eigvalsh(M))<=.5+1e-13
A=unit(rng.normal(size=4))
close(np.linalg.eigvalsh(np.outer(A,A)),[0,0,0,1])
close(np.outer(A,A),np.outer(-A,-A))
print('150 circle averages, shape bound and point-source controls passed.')
# Fixed norms, distinct relative alignments. The first agreement need not mean
# that the complementary spatial momentum actually vanishes.
q=np.array([0.,np.sqrt(2.),0.,0.])
p0=np.array([1.,1.,0.,0.])
p1=np.array([1.,0.,1.,0.])
for p0i,d in [(p0,0.),(p1,1.)]:
    close(p0i@p0i,q@q)
    a0,b0=lanes(unit(p0i),unit(q))
    close(norm(b0)/norm(a0),d)
print('Frame dependence at equal split norms passed.')
