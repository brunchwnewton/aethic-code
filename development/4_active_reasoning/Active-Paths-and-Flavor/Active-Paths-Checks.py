"""Pair-first tests for Active-Paths.md. Python 3, NumPy, SymPy and mpmath."""
import numpy as np
import sympy as sp
import mpmath as mp

names=set()
def check(name,ok):
    if not ok:
        raise AssertionError(name)
    names.add(name)
def close(name,a,b,tol=1.e-10):
    check(name,np.allclose(a,b,atol=tol,rtol=tol))
def exact(name,x):
    check(name,sp.simplify(x)==sp.zeros(*x.shape) if isinstance(x,sp.MatrixBase) else sp.simplify(x)==0)

# Local signs on the event quotient and the two terms of a scalar comparison.
rng=np.random.default_rng(1242)
r=rng.random(5)
theta=rng.random(5)*6
z=r*np.exp(1j*theta)
h=np.exp(1j*(theta[:,None]-theta[None,:]))
close('fusion',h[:,2,None]*h[2,None,:],h)
close('pair count',abs(z.sum())**2,r@h.real@r)
close('rephase',abs(z.sum()),abs(np.exp(.347j)*z.sum()))
close('one history',abs(z[0])**2,r[0]**2)

# Free displacement comparison
eta=np.diag([-1.,1.,1.,1.])
def interval(a): return np.sqrt(-a@eta@a)
def detour(a,b): return interval(a+b)-interval(a)-interval(b)
def timelike():
    v=rng.normal(size=3)
    return np.r_[np.sqrt(v@v+rng.uniform(.1,3.)**2),v]
B=np.eye(4)
B[0,0]=B[1,1]=np.cosh(.54)
B[1,0]=B[0,1]=np.sinh(.54)
for _ in range(60):
    a,b,c=timelike(),timelike(),timelike()
    close('elimination order',detour(a,b)+detour(a+b,c),detour(b,c)+detour(a,b+c))
    close('Lorentz',detour(a,b),detour(B@a,B@b))
    close('no bend',detour(a,2.7*a),0.)
    close('telescope',detour(a,b)+detour(a+b,c),interval(a+b+c)-sum(map(interval,(a,b,c))))
    check('sign',detour(a,b)>=-1.e-13)
# Check the longitudinal contraction and integrability of the transverse Hessian.
tau,coef=sp.symbols('tau k',positive=True)
f=-coef/tau
exact('radial ODE',tau*sp.diff(f,tau)+f)
x,t=sp.symbols('x t',positive=True)
L=sp.sqrt(t*t-x*x)
P=sp.Matrix([-t,x])
exact('mixed Hessian in one spatial cut',
      sp.hessian(coef*L,[t,x])+coef/L*(sp.diag(-1,1)+P*P.T/L**2))
# Inertial limit of the relative phase.
a,b,v,w,c,m=sp.symbols('a b v w c m',positive=True)
def length(T,X): return c*T*sp.sqrt(1-X**2/(c*T)**2)
rel=m*c*(length(a+b,a*v+b*w)-length(a,a*v)-length(b,b*w))
exact('Galilean limit',sp.limit(rel,c,sp.oo)-m*a*b*(v-w)**2/(2*(a+b)))
# Center and difference in one discrete time step
X,Y,A,D=sp.symbols('X Y A D',real=True)
exact('free difference',(Y+D/2-X-A/2)**2-(Y-D/2-X+A/2)**2-2*(Y-X)*(D-A))

# Proper-time triangle in a product of time with a round three-sphere.
mp.mp.dps=70
ell,k,rho,q=map(mp.mpf,('2.3','1.7','.73','.6'))
def section(r,rapid):
    s=mp.sinh(rapid)
    a=r*abs(s)/ell
    b=r*mp.sqrt(4*s*s+q*q)/ell
    cosine=mp.cos(a)*mp.cos(b)+mp.sin(a)*mp.sin(b)*2*abs(s)/mp.sqrt(4*s*s+q*q)
    ang=mp.acos(cosine)
    uv=mp.sqrt((r*mp.cosh(rapid))**2-(ell*ang)**2)
    flat=r*mp.sqrt(1-q*q)
    diff=k*(flat-uv)
    return -6*flat*diff/(k*r**4*q*q)
print('Round product test, ell=2.3. Curvature from proper-time comparison.')
errs=[]
for r in map(mp.mpf,['.2','.1','.05','.025','.0125','.00625']):
    k0=section(r,mp.mpf(0))
    check('rest planes flat',abs(k0)<mp.mpf('1e-49'))
    kp=(section(r,rho)+section(r,-rho))/2
    kij=(kp-mp.cosh(rho)**2*k0)/mp.sinh(rho)**2
    R=6*(kij-k0)
    errs.append(abs(R-6/ell**2))
    print('  size %s  R %s  error %s'%(r,mp.nstr(R,14),mp.nstr(errs[-1],5)))
print('  target 6/ell^2 =',mp.nstr(6/ell**2,14))
check('convergence',all(3.95<a/b<4.1 for a,b in zip(errs,errs[1:])))
check('R from timelike probes',errs[-1]<mp.mpf('1.e-5'))
# Polarization identity works also with mixed time-space curvature.
R0,R1,R01,h=sp.symbols('R0 R1 R01 h',real=True)
boost=lambda s:sp.cosh(h)**2*R0+sp.sinh(h)**2*R1+s*2*sp.cosh(h)*sp.sinh(h)*R01
exact('boost identity',((boost(1)+boost(-1))/2-sp.cosh(h)**2*R0)/sp.sinh(h)**2-R1)

# Metric branch variation and detector conditioning. Work in units hbar=1.
u,delta,p,w=sp.symbols('u delta p w',real=True)
phase=p*(u+delta/2)-w*(u-delta/2)
exact('common derivative',sp.diff(phase,u)-(p-w))
exact('relative derivative',sp.diff(phase,delta)-(p+w)/2)
for a in (.15,.5,.83):
    v=np.sqrt([a,1-a])
    G=np.diag([2.,-1.])
    state=lambda y:v*np.exp(1j*G.diagonal()*y)
    y=.6
    def probe(E):
        def Z(d): return np.vdot(state(y-d/2),E@state(y+d/2))
        prob=Z(0).real
        resp=(-1j*(Z(1.e-6)-Z(-1.e-6))/(2.e-6*prob)).real
        expected=np.vdot(state(y),E@G@state(y)).real/prob
        close('postselected insertion',resp,expected,1.e-8)
        return prob,resp
    P=np.ones((2,2))*.5
    prob,read=probe(P)
    pr2,rd2=probe(np.eye(2)-P)
    close('unconditioned probability',prob+pr2,1.)
    close('complete source',prob*read+pr2*rd2,probe(np.eye(2))[1],1.e-8)
    close('pure source',probe(np.eye(2))[1],2*a-(1-a),1.e-8)
# Same retained density, different stress response
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
for sign in [-1,1]:
    v=np.array([1.,0.,0.,sign])/np.sqrt(2)
    close('partial state',v.reshape(2,2)@v.reshape(2,2).T,.5*np.eye(2))
    close('hidden comparison',v@(np.kron(Z,np.eye(2))+.2*np.kron(X,X))@v,sign*.2)
# Paper I's joint family with varying distinguishability.
s,th=sp.symbols('s theta',real=True)
K=sp.cos(delta)+sp.I*s*sp.sin(delta)
W=-sp.I*sp.log(K)
exact('marker current',sp.diff(W,delta).subs(delta,0)-s)
exact('marker variance',sp.diff(W,delta,2).subs(delta,0)-sp.I*(1-s*s))
exact('mixed curvature',sp.diff(W,delta,s).subs(delta,0)-1)
for v in [-.9,-.25,0,.67,.97]:
    t=(1+v)/2
    state=lambda u,b:np.array([np.sqrt((1+u)/2)*np.exp(1j*b),
                                np.sqrt((1-u)/2)*np.exp(-1j*b)])
    psi=state(v,.656)
    tang=np.stack([psi*np.array([.5/(1+v),-.5/(1-v)]),psi*np.array([1j,-1j])])
    Q=tang.conj()@(np.eye(2)-np.outer(psi,psi.conj()))@tang.T
    close('metric',Q.real,np.diag([1/(4*(1-v**2)),1-v**2]))
    close('metric determinant',np.linalg.det(Q.real),.25)
    close('curvature',2*Q[0,1].imag,1.)
    for t0 in [-.2,.36]:
        KK=sp.N(K.subs({s:v,delta:t0}))
        close('finite marker',np.vdot(psi,state(v,.656+t0)),complex(KK))
    # Vertical stationarity in the toy selection rule
    ksel=.7
    theta=.5*np.arcsin(v/(2*ksel))
    for lift in [-4.,0.,.7,5.]:
        slope=.42
        r=v*lift-2*ksel*np.sin(2*theta)*(lift-slope)
        close('independent lift',r,v*slope)
# A stationary scalar selector can make the effective response non-affine.
u,y,o,k=sp.symbols('u y o k',real=True,nonzero=True)
S=u*y*o-k*y**2/2
ystar=u*o/k
exact('selection equation',sp.diff(S,y).subs(y,ystar))
exact('envelope',sp.diff(S.subs(y,ystar),u)-u*o**2/k)
exact('common slope',sp.diff(S,u).subs(y,ystar)-sp.diff(S.subs(y,ystar),u))
for axis in [Z,X]:
    _,e=np.linalg.eigh(axis)
    weights=[(v@Z@v)**2 for v in e.T]
    close('non-affine response',sum(weights),2 if axis is Z else 0)
# Matrix proper-length rates, factorization and the relativistic frequency.
U=np.array([[3,4],[-4,3]])/5.
rates=np.array([.3,1.7])
def leg(l):return U@np.diag(np.exp(-1j*l*rates))@U.T
a,b=timelike(),timelike()
close('matrix bend',leg(interval(a+b)).conj().T@leg(interval(b))@leg(interval(a)),leg(-detour(a,b)))
E,m1,m2=sp.symbols('E m1 m2',positive=True)
exact('equal energy',sp.limit(E*(sp.sqrt(E**2-m1**2)-sp.sqrt(E**2-m2**2)),E,sp.oo)-(m2**2-m1**2)/2)
print('PASS. %d named checks.'%len(names))

