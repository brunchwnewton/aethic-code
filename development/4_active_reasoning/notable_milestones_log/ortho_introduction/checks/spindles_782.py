"""Entry 782. Independent tensor, feedback, transport and population checks.
Run with Python 3, NumPy, SciPy, assertions enabled. No lepton masses as inputs.
"""
import numpy as np
from numpy import pi, sin, cos, sqrt, eye, diag
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.optimize import minimize_scalar
from scipy.spatial.transform import Rotation
if not __debug__: raise RuntimeError("Please enable assertions")
rng=np.random.default_rng(782)
I=eye(3); H=np.array([[1,1],[1,-1]])/sqrt(2)
J=np.array([[0.,-1],[1,0]])
X=np.array([[0.,1],[1,0]])
F=np.exp(-2j*pi*np.outer(np.arange(3),np.arange(3))/3)/sqrt(3)
def near(x,y,t=3e-10):np.testing.assert_allclose(x,y,rtol=t,atol=t)
def adj(x):return x.conj().T
def sq(v):return np.outer(v,v)
def unit(x):return x/np.linalg.norm(x)
def metric(x,p,h,j,w):
    s,t=sin(x)**2,sin(p)**2
    S,T,U=s+h,t+j,j-h
    a,b=(x,p) if U>0 else (p,x)
    D=s+t-2*s*t-(2*w-1)*sin(2*b)*sin(a)*cos(2*a)
    V,N=D+j,D+h
    e=eye(8);k=e[0]+h*e[3];l=e[4]+j*e[7]
    L=np.outer(k,e[1])+np.outer(l,e[5])
    return (L+L.T-V/S*sq(k)-N/T*sq(l)+S/U*sq(e[2])-T/U*sq(e[6])
            +S*U*sq(e[3]-k/S)-T*U*sq(e[7]-l/T))
def paired(x,p,h,j):
    e=eye(8)
    return sin(x)*sin(p)*np.stack([cos(p)*(e[4]+j*e[7])/(sin(p)**2+j),
                                     cos(x)*(e[0]+h*e[3])/(sin(x)**2+h)])
def reflect(x,p,h,j,lam):
    a,b=(x,pi-p) if j>h else (pi-x,p)
    k=[-1,-1,1,-1];q=[1]*4
    L=diag(q+k if j>h else k+q)
    for u in (lam,0.,1.,.5):
        near(L.T@metric(a,b,h,j,1-u)@L,metric(x,p,h,j,u))
    near(paired(a,b,h,j)@L,paired(x,p,h,j))
    Y=rng.normal(size=(8,8));Y-=Y.T.copy()
    def C(x,p,Y):
        return sin(p)*(sin(x)**2+h)*Y[5,0]-sin(x)*(sin(p)**2+j)*Y[1,4]
    near(C(a,b,L.T@Y@L),-C(x,p,Y))
def grav():
    for i in range(100):
        x,p,h=rng.uniform(.2,1.2,3);j=h+rng.uniform(.12,.6)
        if i%2: h,j=j,h
        lam=rng.uniform(-.7,3)
        reflect(x,p,h,j,lam)
        fn=lambda u:metric(x,p,h,j,u)
        A=rng.uniform(.1,3);g0=fn(0);g1=fn(1);g=fn(lam);mid=fn(.5)
        near(g,lam*g1+(1-lam)*g0)
        near(np.linalg.inv(g),lam*np.linalg.inv(g1)+(1-lam)*np.linalg.inv(g0))
        near(np.linalg.det(A*g)/np.linalg.det(mid),A**8)
        N=np.linalg.solve(mid,(g1-g0)/2)
        near(N@N,0)
        assert np.linalg.matrix_rank(N,tol=1e-11)==2
        near(mid@expm((2*lam-1)*N),g)
        near(np.linalg.solve(mid,g),eye(8)+(2*lam-1)*N)
        near(np.sqrt(np.linalg.det(A*g)/np.linalg.det(mid)),A**4)
        near(np.sqrt(np.linalg.det(A*g[:4,:4])/np.linalg.det(mid[:4,:4])),A**2)
        near(np.linalg.det(g),((sin(x)**2+h)*(sin(p)**2+j))**2)
    for q2 in [.01,.15,.25,.5,.9,.98]:
        for j in [0,.05,.9]:
            a=q2+j;b=1-2*q2
            r=2*a/(6*a+b+sqrt((6*a+b)**2+8*a*b))
            f=lambda x:(a+b*x*x)/(2*sqrt(q2*(1-q2))*x*(1-2*x*x))
            d=f(sqrt(r))
            assert 0<r<.5 and d>1
            near(minimize_scalar(f,bounds=(1e-9,1/sqrt(2)-1e-9),method='bounded',options={'xatol':1e-14}).fun,d)
            near(2*b*sqrt(r)-2*d*sqrt(q2*(1-q2))*(1-6*r),0)
            if q2==.25 and j==.05: print("analytic example, double root at sin^2 sigma and weight",r,(1+d)/2)
    print("Both chambers, nilpotent shear, inverse, volume and 18 horizon minima passed.")
def feedback():
    for i in range(100):
        n=1+i%6
        u=rng.normal(size=n)
        v=rng.uniform(-1.45,1.45,n)
        w=rng.dirichlet(np.ones(n))
        B=np.stack([np.exp(-u/2),np.exp(u/2+1j*v)])
        D=(B*w)@adj(B)
        a=sqrt((w@np.exp(-u))*(w@np.exp(u)))
        b=w@cos(v); c=w@sin(v)
        L=diag(np.sqrt(a/D.diagonal().real))
        M=H@L@D@L@H/2
        near(M,[[.5*(a+b),.5j*c],[-.5j*c,.5*(a-b)]])
        near(np.linalg.det(D),sum(2*w[j]*w[k]*(np.cosh(u[j]-u[k])-cos(v[j]-v[k])) for j in range(n) for k in range(j)))
        lam=M[0,0].real/b;g=c/b
        near(2*lam-1,a/b)
        near(4*lam*(lam-1)-g*g,np.linalg.det(D)/b**2)
        assert lam>=1-1e-12
        near((a-b)/(-2*b),1-lam)
        near(np.sin(pi-v),np.sin(v));near(np.cos(pi-v),-np.cos(v))
        if n==1:near(4*lam*(lam-1),g*g)
    # independent two-branch minimization at the example in the text
    v=np.arctan(2*sqrt(3));Tc=2*sin(v)**2
    T=Tc*.5/np.arctanh(.5)
    def free(z):
        w=(1+z)/2
        return (1-z*z)*sin(v)**2+T*(w*np.log(w)+(1-w)*np.log1p(-w))
    for sign in [-1,1]:
        b=sorted((sign*1e-8,sign*(1-1e-8)))
        y=minimize_scalar(free,bounds=b,method='bounded',options={'xatol':1e-13}).x
        near(y,sign*.5,1e-7)
        assert free(y)<free(0)
        near(y*np.tan(v),sign*sqrt(3),1e-7)
    print("100 record matrices, determinant identity and opposite stable orientations passed.")
def plane(A):
    M=eye(3,dtype=complex)
    M[1:,1:]=A
    return M
def solve(g,t0,t1):
    def rhs(t,U):
        n=np.array([0,cos(t),sin(t)])
        v=np.array([0,-sin(t),cos(t)])
        dP=np.outer(n,v)+np.outer(v,n)
        return (1j*g*dP@U.reshape(3,3)).ravel()
    sol=solve_ivp(rhs,[t0,t1],I.astype(complex).ravel(),method='DOP853',rtol=1e-12,atol=1e-14)
    assert sol.success
    return sol.y[:,-1].reshape(3,3)
def echo(g,t):
    return plane(expm((J+1j*g*X)*t)@expm((-J+1j*g*X)*t))
def bag(g,t):
    r=sqrt(1+g*g);s=sin(t*r);c=cos(t*r)
    a=1-2*g*g*s*s/(r*r);b=2*g*c*s/r;d=2*g*s*s/(r*r)
    return plane([[a-1j*d,1j*b],[1j*b,a+1j*d]])
def transport():
    near(abs(F)**2,1/3)
    near(adj(F)@F,I)
    for i in range(35):
        g=rng.uniform(-3,3)
        t=rng.uniform(.01,pi*.5)
        out=solve(g,0,t)
        near(solve(g,t,0)@out,I)
        near(solve(-g,t,0).conj()@out,I)
        U=solve(-g,t,0)@out
        near(U,echo(g,t)); near(U,bag(g,t))
        near(np.linalg.det(U),1)
        near(adj(U)@U,I)
        # In a fixed sign regime the phase gauge reduces open transport to real.
        h=np.arctan(g);e=I[1];n=np.array([0,cos(t),sin(t)])
        M=expm(-1j*h*sq(n))@out@expm(1j*h*sq(e))
        near(M.imag,0)
        near(M,plane(expm((1-sqrt(1+g*g))*t*J)))
        near(abs(adj(F)@U@F)**2,abs(adj(F)@bag(g,t)@F)**2)
        R=Rotation.random(random_state=rng).as_matrix()
        near(adj(R@F)@(R@U@R.T)@(R@F),adj(F)@U@F)
        phi=2*np.arctan(g); t=pi/(2*sqrt(1+g*g));U=echo(g,t)
        near(abs(U@F)**2,1/3)
        near(abs(adj(F)@U@F)**2,(1+2*cos(2*pi*(np.arange(3)[:,None]-np.arange(3))/3-phi))**2/9)
        near(np.linalg.eigvalsh(U@diag([1,2,5])@adj(U)),[1,2,5])
    U=echo(sqrt(3),pi/4);near(U@F,np.roll(F,-1,axis=1))
    near(U@U@U,I)
    T=np.roll(I,1,axis=0)
    near(U@T@adj(U),np.exp(-2j*pi/3)*T)
    for angle in [.17, .35, 1.14]:
        eta=.5*np.arcsinh(sqrt(3)*sin(2*angle))
        near(np.tan(np.angle(np.tan(angle+1j*eta))),sqrt(3))
    t=.25;j=(sqrt(13)/2-1)/2
    x=minimize_scalar(lambda x:(j+t+(1-2*t)*x*x)/(2*sqrt(t*(1-t))*x*(1-2*x*x)),bounds=(1e-6,1/sqrt(2)-1e-6),method='bounded').fun
    near((x+1)/2,2.0457667267,1.e-8)
    near(np.arccosh(x/2),1.0022822228,1.e-8)
    for r in [1,2]:
        g=np.tan(r*pi/6);U=echo(g,pi/(2*sqrt(1+g*g)))
        near(U@U.T@F.conj(),F[:,(r-np.arange(3))%3])
    V=echo(1/sqrt(3),pi*sqrt(3)/4)
    near(abs(adj(F)@V@F[:,0])**2,[4/9,4/9,1/9])
    for n in range(1,9):
        g=np.tan(pi/(3*n))
        near(np.linalg.matrix_power(echo(g,pi/(2*sqrt(1+g*g))),n)@F,np.roll(F,-1,axis=1))
    print("35 independent round trips, phase gauges, cyclic action, mirror and repeated weak steps passed.")
def rank(gens):
    return np.linalg.matrix_rank(np.array([np.r_[m.real.ravel(),m.imag.ravel()] for m in gens]),tol=1.e-9)
def closure(gens):
    prev=0
    while rank(gens)>prev:
        prev=rank(gens)
        gens=gens+[a@b-b@a for j,a in enumerate(gens) for b in gens[:j]]
    return prev
def algebra():
    for g in [.12,1/sqrt(3),sqrt(3),4.]:
        sets=[]
        for sig in [-1,1]:
            # Curvature at axis e1 plus curvature transported back from points on arcs
            G=expm(1j*np.arctan(sig*g)*sq(I[1]))
            R=[np.outer(I[i],I[j])-np.outer(I[j],I[i]) for i,j in [(0,1),(0,2),(1,2)]]
            bases=[G@A@adj(G) for A in R]
            assert closure(bases)==3
            S=adj(solve(sig*g,0,.3/sqrt(1+g*g)))
            A=plane(expm(.3/sqrt(1+g*g)*J))
            transported=S@A@R[1]@adj(A)@adj(S)
            assert closure([R[1].astype(complex),transported])==3
            sets+=bases
        assert closure(sets)==8
    print("Fixed and switched transport algebra ranks 3 and 8 passed.")
if __name__=="__main__":
    grav();feedback();transport();algebra()

