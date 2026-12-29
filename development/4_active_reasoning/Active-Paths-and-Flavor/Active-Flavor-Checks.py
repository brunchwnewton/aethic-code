"""Active Flavor, 2026-12-29. Run with Python 3.10+, numpy and sympy.
No datasets or network access needed. Inputs and conventions in Active-Flavor.md.
The numerical examples are inverse constructions, not out-of-sample fits.
"""
from itertools import combinations, product
import numpy as np
import sympy as sy

J = np.diag([1., 1., -1.])
edges = ([0,1,2],[1,2,0])
omega = np.exp(2j*np.pi/3)
checks = {}
def ck(name, cond):
    if not cond:
        raise AssertionError(name)
    checks[name] = checks.get(name,0)+1
def close(name,a,b,eps=2e-11):
    ck(name,np.allclose(a,b,atol=eps,rtol=eps))
def dagger(a):
    return a.conjugate().T
def triangle(a):
    return np.prod(a[edges])
def norm(a):
    d = np.sqrt(np.diag(a).real)
    return a/np.outer(d,d)
def herm(z):
    a = np.zeros((3,3),complex)
    a[edges] = z
    return a + dagger(a)
def target(angles,masses):
    s,t,u,delta=angles
    c,b,a=np.sqrt(1.-np.array([s,t,u])**2)
    p=np.exp(1j*delta)
    V=np.array([[c*a,s*a,u/p],[-s*b-c*t*u*p,c*b-s*t*u*p,t*a],
                [s*t-c*b*u*p,-c*t-s*b*u*p,b*a]])
    close('unitarity',dagger(V)@V,np.eye(3))
    return V@np.diag(masses)@dagger(V)
def jarlskog(H):
    # Nondegenerate 3 by 3 Hermitian matrix, other species in its mass basis.
    y=np.linalg.eigvalsh(H)
    return triangle(H).imag/np.prod(y-np.roll(y,-1))
def rephase(a,b):
    """Find diagonal D with D a D^dagger = b using edges 12 and 23."""
    u=b[edges]/a[edges]
    d=np.diag([u[0]/abs(u[0]),1.,(u[1]/abs(u[1])).conjugate()])
    return d@a@dagger(d)
def data(H):
    z=norm(H)[edges]
    return abs(z),np.angle(np.prod(z))
def bisection(f,lo,hi):
    s=f(lo)
    ck('bracket',s*f(hi)<0)
    for _ in range(75):
        mid=(lo+hi)/2
        if s*f(mid)>0:
            lo=mid
        else:
            hi=mid
    return (lo+hi)/2
def amplitudes(t,theta):
    assert 0<=theta<=2*np.pi/3+1e-14
    u2=t*(np.cos(theta)+np.sin(theta)/np.sqrt(3))
    v2=2*t*np.sin(theta)/np.sqrt(3)
    return np.sqrt(max(0,u2)), np.sqrt(max(0,v2))
def cap(t):
    if t<=1/3: return np.pi/3
    def margin(a):
        u,v=amplitudes(t,a)
        return 1-(u*u+v*v+u*v)
    return bisection(margin,0,np.pi/3)
def params(H):
    (r,s,t),phi=data(H)
    u,v=amplitudes(t,abs(phi))
    g=u-np.sqrt(r*s)
    # sign minimizes the maximum modulus among the three residuals
    return r,s,t,phi,u,v,g,(1-r)*(1-s)-g*g-v*v-abs(g)*v
def contexts(H):
    r,s,t,phi,u,v,g,margin=params(H)
    v=v if g<=0 else -v
    ans=[]
    for k in range(3):
        f=omega**(-k if phi>=0 else k)
        ans.append(np.eye(3)+herm([np.sqrt(r)*f,np.sqrt(s)*f,u*f+v*f.conjugate()]))
    close('mean diagonal',np.mean(ans,axis=0),np.eye(3))
    close('sharp determinant',min(np.linalg.det(m).real for m in ans),margin)
    return ans
def kernel(packets):
    return sum(a*np.conj(b) for a,b in zip(packets,packets[1:]+packets[:1]))/len(packets)
def null_check(a):
    s,U=np.linalg.eigh(a)
    ck('positive packet',s[0]>0)
    S=(U*np.sqrt(s))@dagger(U)
    vals,W=np.linalg.eigh(S@J@S)
    F=omega**np.outer(np.arange(3),np.arange(3))/np.sqrt(3)
    z=S@W@F
    close('null columns',np.diag(dagger(z)@J@z),0)
    weights=abs(z[2,:])**2
    close('normalized weights',weights.sum(),1)
    Z=z/z[2,:]
    close('null records reconstruct',Z@np.diag(weights)@dagger(Z),a)
    X=a@J
    close('J-Hermitian',dagger(X)@J,J@X)
    close('traceless',np.trace(X),0)
    close('cubic',np.linalg.matrix_power(X,3),
          .5*np.trace(X@X)*X+np.linalg.det(X)*np.eye(3))

# Huang & Zhou Tables 2-3, full SM at M_Z. MeV. PDG 2025 Eq (12.28).
charged=np.array([.48307,101.766,1728.56])
q=np.sqrt(charged)/np.mean(np.sqrt(charged))
beta=q[2]-1
x=(1-q[0])/beta
m=np.array([x,1-x,1.])
D=np.diag(np.sqrt(m))
close('affine charged roots',q,1-beta*m*J.diagonal())
print('Calibration x = %.9f, beta = %.9f'% (x,beta))
ckm=(.22501,.04183,.003732,1.147)
down=np.array([2.67,53.16,2839.])
Md=target(ckm,down)
Hd=target(ckm,down**2)
close('squaring check',Md@Md,Hd)
print('J_CKM computed = %.8g'%jarlskog(Md))
close('J unchanged after squaring',jarlskog(Md),jarlskog(Hd))
def show(label,H):
    (r,s,t),phi=data(H)
    print('%s  edges %.7f %.7f %.7f  phase %.6f deg'%
          (label,r,s,t,np.rad2deg(phi)))
def build(label,H):
    show(label,H)
    r,s,t,phi,u,v,g,margin=params(H)
    cs=contexts(H)
    ms=[D@c@D for c in cs]
    close('fixed cubic mean',sum(ms)/3,D@D)
    for a in ms: null_check(a)
    K=kernel(ms)
    close('Hermitian K',K,dagger(K))
    close('orientation',kernel(ms[::-1]),K.conjugate())
    ck('Schur positivity',np.linalg.eigvalsh(K)[0]>0)
    # Test projector formula including the sign factors from J.
    P=[np.diag(row) for row in np.eye(3)]
    Y=[a@J for a in ms]
    Ka=np.array([[sum(np.trace(p@Y[l]@q@Y[(l+1)%3]) for l in range(3))/3
                 for q in P] for p in P])
    close('projector comparison',Ka,J@K@J)
    # Non-diagonal adapted basis
    R=np.array([[1,1j,0],[1j,1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
    transform=lambda y:R@y@dagger(R)
    Kb=np.array([[sum(np.trace(transform(p)@transform(Y[l])@transform(q)@
                   transform(Y[(l+1)%3])) for l in range(3))/3 for q in P] for p in P])
    close('reference covariance',Ka,Kb)
    A=np.diag(np.sqrt(H.diagonal().real)/m)
    rec=rephase(A@Ka@A,H)
    err=np.max(abs(rec-H))/np.max(abs(H))
    close('full matrix reconstruction',rec/np.max(abs(H)),H/np.max(abs(H)))
    close('spectra',np.linalg.eigvalsh(rec),np.linalg.eigvalsh(H))
    close('J invariant',jarlskog(rec),jarlskog(H))
    print('  u,v magnitudes %.8f %.8f, det min %.8f, eigenvalue min %.8f'%
          (u,v,margin,min(np.linalg.eigvalsh(c)[0] for c in cs)))
    print('  max entry error / max target %.3g'%err)
    print('  diagonals',H.diagonal().real.round(7))
    # Reversal flips CP without changing the mean or individual spectra.
    close('CP reversal',jarlskog(Ka),-jarlskog(Ka.conj()))
    return ms
packets=build('Down mass (MeV)',Md)
show('Down mass squared',Hd)
caps=np.rad2deg([cap(r) for r in data(Hd)[0]])
print('Mass squared caps (degrees)',caps.round(6),'sum %.6f'%caps.sum())
ck('squared excluded',caps.sum()<abs(np.rad2deg(data(Hd)[1])))
print("Down unscaled diagonal ratios",np.array([(a[0,0].real+a[1,1].real)/a[2,2].real for a in [Md,Hd]]))
# A diagnostic with simultaneous independent +/-2 quoted errors in 7 inputs.
def gap(arg):
    z=target(arg[:4],arg[4:]**2)
    r,phi=data(z)
    return np.rad2deg(abs(phi)-sum(cap(a) for a in r))
base=np.array([*ckm,*down])
err=np.array([.00068,.00079,.000090,.026,.19,4.61,26.])
gaps=[gap(base+err*np.array(s)) for s in product([-2,2],repeat=7)]
print('128 corners (illustrative, degrees) gap range',np.round([min(gaps),max(gaps)],5))
# II.30(d) if these same conditional 2 by 2 moments are used with isotropic averaging.
r=data(Md)[0][0]
a=cap(r)
pmax=r*(np.cos(a)+np.sqrt(3)*np.sin(a))
def weak(p):
    s2=(2*x-1)**2+4*x*(1-x)*p
    return s2/(3+s2)
print('Weak sin^2 test pooled / witness / bound',np.round([weak(0),weak(r),weak(pmax)],7))
ck('weak benchmark mismatch',weak(pmax)<.23122)
# NuFIT 6.0 Table 1 normal ordering scenarios, meV.
for tag,sq,degrees,dm in [('IC19',(.307,.561,.02195),177,2534.),
                          ('IC24',(.308,.470,.02215),212,2513.)]:
    def nu(m1):
        return target((*np.sqrt(sq),np.deg2rad(degrees)),np.sqrt(m1*m1+np.array([0,74.9,dm])))
    def fm(m1):
        return params(nu(m1))[-1]
    build(tag+' m1=10 meV',nu(10.))
    print('  one margin zero (meV) %.6f'%bisection(fm,0,10))
    for a in [0.,1.,2.,5.,10.,20.]: contexts(nu(a))
    ck('different kernel from quarks',data(Md)[0][0]>.6 and data(nu(10.))[0][0]<.2)


# Two contexts, pure waves, opposite mixed windings and exact projector identities.
z=herm(np.array([1+1j,2-1j,1+.1j])*.02)
p=.37
two=[D@D+z,D@D-p/(1-p)*z]
close('two real', (two[0]*two[1].conj()).imag,0)
for sig in product([1,-1],repeat=3):
    c=[np.eye(3)+herm(.2*omega**(k*np.array(sig))) for k in range(3)]
    K=kernel(c)
    close('pure winding',triangle(K)/.2**6,omega**(-sum(sig)))
    ck('pure CP test',bool(abs(triangle(K).imag)>1e-10)==(abs(sum(sig))==1))
# Algebra of slots. The determinant of i[U,H] equals 2 Delta_U Im(H12 H23 H31).
U=np.diag([1.,3.,7.])
close('commutator determinant',np.linalg.det(1j*(U@Md-Md@U)),
      2*(1-3)*(3-7)*(7-1)*triangle(Md).imag)
C=np.diag([1.,omega,omega**2])
F=np.array([np.diag(np.linalg.matrix_power(C,i))/np.sqrt(3) for i in range(3)])
close('complement',dagger(F)@F,np.eye(3))
# Exact anomaly constraints and quark charges (including nu_R).
k,n=sy.symbols('k n', integer=True)
def a2(k): return -sy.Rational(1,2)+k/3
def a3(k): return 2*a2(k)**3-(k/3)**3-(k/3-1)**3
ck('anomaly polynomials',sy.expand(a3(k)+sy.Rational(3,2)*a2(k))==0)
ck('anomaly count',sy.expand(6*(a2(sy.Integer(0))+n*a2(k))-(n*(2*k-3)-3))==0)
ck('charges',sy.Rational(2,3)-1==-sy.Rational(1,3))
# Upper 2 by 2 balanced variations, one complex b direction pair, all variations.
# At diagonal M the map [G,H] -> F multiplies entries by nonzero real factors.
# Rational basis suffices for both real ranks.
def ranks(m):
    T=[sy.diag(1,-1,0)]
    for i,j in ((0,1),(0,2),(1,2)):
        for v in [1,sy.I]:
            t=sy.zeros(3)
            t[i,j]=v
            t[j,i]=sy.conjugate(v)
            T.append(t)
    def sol(t): return sy.Matrix(3,3,lambda i,j:t[i,j]/(m[i]+m[j]))
    def coords(a):
        ck('skew traceless',a+a.H==sy.zeros(3) and sy.trace(a)==0)
        return sy.Matrix([sy.im(a[0,0]),sy.im(a[1,1])]+
                         [r(a[i,j]) for i,j in combinations(range(3),2) for r in (sy.re,sy.im)])
    X=[sol(t) for t in T]
    return [sy.Matrix.hstack(*(coords(g*h-h*g) for g,h in combinations(X[:n],2))).rank()
            for n in (3,5,7)]
for a in [sy.Rational(3,5),sy.Rational(1,2)]:
    b=ranks([a,1-a,sy.Integer(1)])
    print('Exact curvature ranks at x=',a,b)
    ck('curvature ranks',b==[3,8,8])
# Fundamental and conjugate have the smallest nonzero Casimir in this sample.
def cas(p,q): return sy.Rational(p*p+q*q+p*q+3*(p+q),3)
ck('Casimir',min(cas(p,q) for p,q in product(range(7),repeat=2) if p+q)==sy.Rational(4,3))
# Three external fundamentals on a star. Directed edge charges measured mod 3.
# Cost 0 for no triality and 4/3 for the least nonzero one.
def network(sources):
    ans=[]
    E=[(0,3,1),(1,3,2),(2,3,3),(0,1,4),(1,2,6),(2,0,5)]
    for v in product(range(3),repeat=len(E)):
        b=np.array(sources)
        for q,(i,j,w) in zip(v,E):
            b[i]-=q
            b[j]+=q
        if np.all(b%3==0):
            ans.append(sum(w for q,(i,j,w) in zip(v,E) if q))
    return min(ans) if ans else None
ck('pair cost in units 4/3',network([1,-1,0,0])==3)
ck('junction cost in units 4/3',network([1,1,1,0])==6)
ck('no isolated net triality',network([1,0,0,0]) is None)
ck('lepton',network([0,0,0,0])==0)
# Constant-curvature radial expansion, and a tube-energy minimization.
R,L,g,B,A,cf=sy.symbols('R L g B A C_F',positive=True)
close_to_zero=sy.series(sy.cot(R/L)/L,R,0,5).removeO()
ck('Coulomb series',sy.simplify(close_to_zero-(1/R-R/(3*L**2)-R**3/(45*L**4)))==0)
E=g*g*cf/(2*A)+B*A
opt=g*sy.sqrt(cf/(2*B))
ck('tube optimum',sy.simplify(sy.diff(E,A).subs(A,opt))==0)
ck('tube tension',sy.simplify(E.subs(A,opt)-g*sy.sqrt(2*cf*B))==0)


# Post-hoc texture search. The solver uses no CKM phase input.
# Three isospectral packets, one real packet with one edge missing, two conjugate.
def block(u,signs=(-1,1,1),masses=down,sines=ckm[:3],xx=x,zero=2,details=False):
    f,delta=u
    H=target((*sines,delta),masses)
    rs,phi=data(H)
    diff=phi-np.pi/3
    if not (0<=f<=1 and diff>=0):
        return np.array([min(f,0)+max(f-1,0)+1,min(diff,0)-1])
    th=np.roll([f*diff,(1-f)*diff,np.pi/3],zero-2)
    a=np.sqrt(np.maximum(0.,rs*(np.cos(th)+np.sin(th)/np.sqrt(3))))
    b=np.sqrt(2*rs*np.sin(th)/np.sqrt(3))
    sign=np.roll([signs[0],signs[1],-1],zero-2)
    h=a+sign*b
    k=(np.sqrt(3)/2)*(a-sign*b)
    k[zero]*=signs[2]
    h[zero]=0.
    X=np.eye(3)+herm(h)
    Y=np.eye(3)+herm(-.5*h-1j*k)
    weights=np.array([xx*(1-xx),xx-1,-xx])
    if details:
        return [X,Y,Y.conj()],h,k,H
    return np.array([weights@(.75*h*h-k*k),(np.linalg.det(X)-np.linalg.det(Y)).real])
def predict(masses=down,sines=ckm[:3],xx=x,verbose=False):
    u=np.array([.35,1.17])
    fun=lambda v:block(v,masses=masses,sines=sines,xx=xx)
    for _ in range(16):
        if np.linalg.norm(fun(u))<3e-14: break
        Jac=np.column_stack([(fun(u+d)-fun(u-d))/(2e-6) for d in np.eye(2)*1e-6])
        u-=np.linalg.solve(Jac,fun(u))
    close('isospectral constraints',fun(u),0)
    cs,h,k,H=block(u,masses=masses,sines=sines,xx=xx,details=True)
    m=np.array([xx,1-xx,1.])
    ms=[c*np.sqrt(np.outer(m,m)) for c in cs]
    K=kernel(ms)
    close('isospectral edge formula',norm(K)[edges],-h*h/4-k*k/3+1j*h*k)
    close('isospectral mean',sum(ms)/3,np.diag(m))
    spec=lambda M:np.sort(np.real(np.linalg.eigvals(M@J)))
    for M in ms:
        close('spectra preserved',spec(M),spec(ms[0]))
        ck('positive isospectral records',np.linalg.eigvalsh(M)[0]>0)
    A=np.diag(np.sqrt(H.diagonal().real)/m)
    rec=rephase(A@K@A,H)
    close('isospectral recovery',rec/np.max(abs(H)),H/np.max(abs(H)))
    if verbose:
        for M in ms: null_check(M)
        print('Texture example: f, delta (rad)',u,'delta (degrees)',np.rad2deg(u[1]))
        print('  h,k',h,k,'eigenvalues of M_a J',spec(ms[0]))
        print('  min eigenvalue of normalized packet',min(np.linalg.eigvalsh(c)[0] for c in cs))
        print('  J',jarlskog(rec),'comparison phase (deg)',np.rad2deg(data(rec)[1]))
    return np.rad2deg(u[1])
predict(verbose=True)
print('One-at-a-time phase sensitivity (degrees)')
for j,dev in enumerate([.19,4.61,26,.00068,.00079,.00009]):
    p=np.r_[down,ckm[:3]]
    ds=[p+s*dev*np.eye(6)[j] for s in [-1,1]]
    print('  ',['md','ms','mb','s12','s23','s13'][j],np.round([predict(a[:3],a[3:]) for a in ds],5))
for xx in [.65,.675,.75]:
    print('  x',xx,'phase',round(predict(xx=xx),5))
# Optional repeat of the discrete exploratory grid. SciPy is needed only for --scan.
if __name__=='__main__' and '--scan' in __import__('sys').argv:
    from scipy.optimize import root
    for zero in [2,0,1]:
        for signs in product([1,-1],repeat=3):
            found=[]
            for f,delta in product([.01,.16,.4,.66,.95],[1.08,1.17,1.5,1.85,2.2,2.75,3.1]):
                ans=root(block,[f,delta],args=(signs,down,ckm[:3],x,zero),tol=1.e-11)
                if np.linalg.norm(ans.fun)>=1e-8 or any(np.linalg.norm(ans.x-a)<1e-5 for a in found):
                    continue
                found.append(ans.x)
                cs,_,_,_=block(ans.x,signs,down,ckm[:3],x,zero,True)
                if min(np.linalg.eigvalsh(c)[0] for c in cs)>0:
                    print('scan positive',zero,signs,ans.x,np.rad2deg(ans.x[1]))
print('PASS. %d named checks. Repeated numerical assertions are not separate results.'%len(checks))
