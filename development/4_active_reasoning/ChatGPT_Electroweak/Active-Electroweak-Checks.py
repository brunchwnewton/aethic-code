"""Independent numerical checks for Active-Electroweak.md.

Run with python Active-Electroweak-Checks.py using numpy and scipy.
These are local mathematical consistency checks. They do not fit any data.
"""
import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.linalg import expm, expm_frechet

rng = np.random.default_rng(1177)
J = np.diag([1., 1., -1.])
I = np.eye(2, dtype=complex)
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
u, v = I.T
P, Q = np.diag([1., 0.]), np.diag([0., 1.])
n_checks = 0

def check(a, b, tol=3e-11):
    global n_checks
    assert_allclose(a, b, rtol=tol, atol=tol)
    n_checks += 1

def adj(x):
    return x.conj().T

def unit():
    z = rng.normal(size=2) + 1j*rng.normal(size=2)
    return z/np.linalg.norm(z)

def outer(x, y):
    return np.outer(x, y.conj())

def herm():
    a = rng.normal(size=4)
    return I*a[0]+np.einsum("k,kij->ij", a[1:], S)

def boost(direction, angle):
    X = np.zeros((3,3), complex)
    X[:2,2] = direction * np.exp(1j*angle)
    X[2,:2] = X[:2,2].conj()
    return X

def rel(g, dg):
    omega = J @ adj(g) @ J @ dg
    return -1j*(omega[:2,:2]-omega[2,2]*I), omega[:2,2]

# Check relative transport for general reference paths, projected curvature
# using Maurer-Cartan and the U(2) transformation on the selected frame.
for _ in range(40):
    frame = expm(boost(unit(), .32)*rng.uniform(-1,1))
    velocities = []
    for k in range(2):
        M = boost(unit(), rng.normal())
        M[:2,:2] = 1j*herm()
        M[2,2] = -np.trace(M[:2,:2])
        velocities.append(M)
    X,Y = velocities
    a,s = rel(frame, frame@X)
    b,t = rel(frame, frame@Y)
    dalpha = rel(frame, -frame@(X@Y-Y@X))[0]
    F = dalpha+1j*(a@b-b@a)
    H = 1j*(outer(s,t)-outer(t,s))
    check(F, H+np.trace(H)*I)
    check(F, adj(F))
    # Direct Fourier measurement of a two-component transported lift
    T = frame[:,2]
    z = unit()
    Z = T+frame[:,:2]@z
    phase = np.exp(2j*np.pi*np.arange(128)/128)
    r = .53
    for k in range(2):
        f = frame[:,k]
        x = np.cosh(r)*T + np.sinh(r)*f
        y = -1j*(np.cosh(r)*T - np.sinh(r)*f)
        L = np.log(np.real(phase*(x.conj()@J@Z))**2+np.real(phase*(y.conj()@J@Z))**2)
        check(np.mean(L*phase**2), -np.tanh(r)*z[k].conjugate())
    # Transform the frame, including a space-dependent change of basis
    R = expm(1j*herm())
    dR = R@(1j*herm())
    G = np.eye(3, dtype=complex)
    dG = np.zeros_like(G)
    G[:2,:2],dG[:2,:2] = R,dR
    rephased = rel(frame@G, frame@X@G+frame@dG)[0]
    check(rephased, adj(R)@a@R-1j*adj(R)@dR)

# Exact disk formula tested via derivatives of matrix exponentials
for _ in range(40):
    f = unit()
    rho, phi, dr, dp = rng.normal(size=4)*.65
    M = boost(f,phi)
    g,dg = expm_frechet(rho*M,dr*M+rho*dp*boost(f,phi+np.pi/2))
    check(adj(g)@J@g,J)
    check(rel(g,dg)[0],(I+outer(f,f))*np.sinh(rho)**2*dp)

# The two chosen disks. Check each branch and finite mismatch variations.
for w, f, target in [(1/3,u,-Q),(2/3,v,P)]:
    C = w*(I+P)-(1-w)*(I+Q)
    check(C,target)
    check(C@f,[0,0])
    check(w*np.linalg.norm((I+P)@f)**2+(1-w)*np.linalg.norm((I+Q)@f)**2,2.)
for w,t in rng.random((80,2)):
    C = w*(I+P)-(1-w)*(I+Q)
    h = np.sqrt([t,1-t])
    check(np.linalg.norm(C@h)**2,(3*w-2+t)**2+t*(1-t))

# Four-generator resolution, including the explicit signed disk areas.
dirs = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
projectors = [(I+np.einsum('i,ijk->jk',n,S))/2 for n in dirs]
for _ in range(40):
    X = herm()
    a = np.trace(X).real/2
    b = np.array([np.trace(M@X).real/2 for M in S])
    coefficients = a/6+1.5*dirs@b
    Y = np.zeros_like(X)
    for proj, coefficient in zip(projectors,coefficients):
        check(proj@proj,proj)
        D = 4
        z = 8*D*coefficient
        hi, lo = (np.hypot(z,1)+np.array([z,-z]))/2
        Y += (I+proj)*(hi-lo)/(8*D)
    check(Y,X)

def split(X):
    a,b,c = X[0,0],X[1,1],X[0,1]
    return np.array([((2*y-1)*a-b)/e,2*a/gZ,np.sqrt(2)*c/g,np.sqrt(2)*c.conjugate()/g])

def combine(fields):
    A,Z,Wplus,Wminus = fields
    return np.array([[gZ*Z/2,g*Wplus/np.sqrt(2)],
                     [g*Wminus/np.sqrt(2),-e*A+gZ*(y-.5)*Z]])

# Mixing, charge, curvature commutators, masses, and a nonzero W pair
for y in [.13,.23122,.25]:
    g = .653
    gZ = g/np.sqrt(1-y)
    gp = gZ*np.sqrt(y)
    e = g*np.sqrt(y)
    Tz = P/2+(y-.5)*Q
    s2 = 3*y/(1-y)
    def K(X,Y):
        return (np.trace(X)*np.trace(Y)/4+
                s2/12*sum(np.trace(X@M)*np.trace(Y@M) for M in S))
    check(K(Tz,-Q),0.)
    check(-P,(1-2*y)*(-Q)-2*Tz)
    check(K(-P,-Q)/K(-Q,-Q),1-2*y)
    for r in [0., .71,1.]:
        N = np.array([[g**2,-g*gp*r],[-g*gp*r,gp**2]])/4
        check(np.linalg.det(N),g**2*gp**2*(1-r*r)/16)
        if r==1.:
            check(N@np.array([np.sqrt(y),np.sqrt(1-y)]),[0,0])
    for _ in range(30):
        X,Y = herm(),herm()
        check(combine(split(X)),X)
        A,Z,wp,wm = split(X)
        B,Z2,vp,vm = split(Y)
        check(np.linalg.norm(X@u)**2, gZ**2*abs(Z)**2/4+g*g*abs(wp)**2/2)
        pair = wp*vm-vp*wm
        curl = 1j*(X@Y-Y@X)
        up = 1j*((e*A+g**2/gZ*Z)*vp-(e*B+g**2/gZ*Z2)*wp)
        check(split(curl),[1j*e*pair,1j*g*g/gZ*pair,up,up.conjugate()])

# RP3. ell = 1. Evaluate the radial ODE, polar flux, regularity, mean and limits.
def green(chi,z):
    nu = np.lib.scimath.sqrt(z-1)
    return np.cosh(nu*(np.pi/2-chi))/np.cosh(nu*np.pi/2)/(4*np.pi*np.sin(chi))
def mean0(x):
    return ((1-2*x/np.pi)/np.tan(x)-1/np.pi)/(4*np.pi)
def integ(f):
    return quad(lambda x: 4*np.pi*np.sin(x)**2*f(x).real,0,np.pi/2)[0]
check(integ(mean0),0)
for z in [-3,-1.5,.2,1,9,100]:
    check(integ(lambda x: green(x,z)),1/z)
    check(4*np.pi*1e-9*green(1e-9,z),1,1e-7)
    h = 1e-4
    for x in [.23,.6,1.2]:
        f = lambda t: green(t,z)
        fp = (f(x+h)-f(x-h))/(2*h)
        fpp = (f(x+h)-2*f(x)+f(x-h))/h**2
        check(-fpp-2*fp/np.tan(x)+z*f(x),0,3e-6)
        check(f(x),f(np.pi-x))
        if z==-3:
            check(f(x),np.cos(2*x)/(4*np.pi*np.sin(x)))
        eps = .001
        check((green(x,eps)+green(x,-eps))/2,mean0(x),1e-8)
print(f"Passed {n_checks} numerical assertions.")
print("Two reference disks, neutral first branch, coefficients =",np.diag((I+P)/3-2*(I+Q)/3).real)
print("Projected massless limit and F3 checked. No data were used to fit a physical parameter.")

# Ray-preserving half period on the sign quotient. All lengths in units ell.
def ef(chi):
    return ((1-2*chi/np.pi)/np.sin(chi)**2 + 2/np.pi/np.tan(chi))/(4*np.pi)

def linked(chi,chi_star,m2,gap2):
    return (green(chi,m2)+green(chi,m2+gap2)
            +green(chi_star,m2)-green(chi_star,m2+gap2))/2

def reg(z):
    nu = np.lib.scimath.sqrt(z-1)
    return -nu*np.tanh(np.pi*nu/2)/(4*np.pi)

for t in np.linspace(.02,np.pi/2,32):
    h = 1e-6
    check(ef(t), (mean0(t-h)-mean0(t+h))/(2*h),2e-8)
    check(4*np.pi*np.sin(t)**2*ef(t),1-2*t/np.pi+np.sin(2*t)/np.pi)
for _ in range(50):
    x,y = unit(),unit()
    ov = x.conj()@y
    d,ds = np.arccos(abs(ov.real)),np.arccos(abs(ov.imag))
    check(np.cos(d)**2+np.cos(ds)**2,abs(ov)**2)
    M,D = rng.uniform(.2,24.,2)
    f,h = linked(d,ds,M,D),linked(ds,d,M,D)
    check(f+h,green(d,M)+green(ds,M))
    check(f-h,green(d,M+D)-green(ds,M+D))
    check(linked(d,ds,M,0),green(d,M))
    # Axis of the companion. Cancellation of poles leaves finite contrast.
    t = 1e-6
    check(green(t,M)-green(t,M+D),reg(M)-reg(M+D),2e-6)
    # Closing penalty as a matrix on two records plus a common Laplacian mode
    a = rng.uniform(.01,14.)
    H = (a+M)*np.eye(2)+D/2*np.array([[1,-1],[-1,1]])
    expected = np.ones((2,2))/(2*(a+M)) + np.array([[1,-1],[-1,1]])/(2*(a+M+D))
    check(np.linalg.inv(H),expected)
print(f"Total including electric flux and closing operator: {n_checks} numerical assertions.")


# Highly curved return geometry. Proper length L=1 and leaf radius ell=1.
# The two independent Jacobi fields in j''+Kj=0 have initial columns I.
from scipy.integrate import solve_ivp
def geometry(t, depth):
    a = depth**2-1
    s, c = np.sin(np.pi*t),np.cos(np.pi*t)
    D = 1+a*s**4
    D1 = 4*np.pi*a*s**3*c
    D2 = 4*np.pi**2*a*(3*s**2*c**2-s**4)
    return D**(-.5), D1, .5*D2/D-.75*(D1/D)**2

def closing(depth, lam):
    # Work with state (y,w*y'), w=(R/ell)^2. Boundary y(0)=1,y(1)=-1.
    def rhs(t,x):
        w = geometry(t,depth)[0]**2
        return (np.array([[0,1/w],[lam*w,0]])@x.reshape(2,2)).ravel()
    M=solve_ivp(rhs,(0,1),np.eye(2).ravel(),rtol=2e-12,atol=1e-13,
                method="DOP853").y[:,-1].reshape(2,2)
    p0=(-1-M[0,0])/M[0,1]
    p1=(M@np.array([1,p0]))[1]
    return -(p0+p1)*(5+3*depth**2)/32

for depth in (1.,2.,5.,10.,25.):
    shear = (5+3*depth**2)/8
    check(quad(lambda t: geometry(t,depth)[2]*geometry(t,depth)[0],0,1)[0],0,1e-9)
    def rhs(t,x):
        K=geometry(t,depth)[2]
        return (np.array([[0,1],[-K,0]])@x.reshape(2,2)).ravel()
    M = solve_ivp(rhs,(0,1),np.eye(2).ravel(),method="DOP853",rtol=1e-12,atol=1e-13).y[:,-1].reshape(2,2)
    check(M,[[1,shear],[0,1]],2e-8)
    check(closing(depth,0),1.,1e-9)
    vals = [closing(depth,x) for x in (.1,1.,4.)]
    assert 1<vals[0]<vals[1]<vals[2]
    if depth==1:
        check(vals[-1],1/np.tanh(1.))
    print("ell/b, shear/L, stiffness fraction, response at Omega L=2:",
          depth,shear,1/shear,vals[-1])
print(f"All {n_checks} numerical comparisons passed, including the curved return.")


# Rest-network blow-ups. Chord G_i and L_i=p_i+ p_i-, unrelated to L above.
for N in (2,3,8,17):
    for _ in range(12):
        X=rng.normal(size=(N,4))
        X/=np.linalg.norm(X,axis=1)[:,None]
        weights=rng.uniform(.1,2,N)
        weights/=weights.sum()
        p,r=rng.uniform(.2,2,(2,N))
        a=p*r
        A=2*(weights/a).sum()
        B=2*(weights/a)@X
        i,j=np.triu_indices(N,k=1)
        G=1/np.linalg.norm(X[i]-X[j],axis=1)
        mij,mji=2*G*p[i]*r[j],2*G*p[j]*r[i]
        check(A**2-B@B,np.sum(16*weights[i]*weights[j]/(mij*mji)))
        # Round scalar curvature computed via conformal change in dimension 3
        z=rng.normal(size=4)
        z/=np.linalg.norm(z)
        C=A-B@z
        check(6*C*C+4*C*3*(B@z)-6*(B@B-(B@z)**2),6*(A*A-B@B))
for _ in range(72):
    a,b,c,d=rng.uniform(.1,3,4) # p1+, p1-, p2+, p2-
    L1,L2=a*b,c*d
    m,q=(a*d+c*b)/2,(a*d-c*b)/2
    B=np.sqrt(L1*L2)/2
    t0=np.log(L1/L2)/2
    t=rng.uniform(-3,3)
    chi=2*np.arctan(np.exp(t))
    F,G=1/(2*np.sin(chi/2)),1/(2*np.cos(chi/2))
    s1,s2=L1*F**2,L2*G**2
    w=rng.uniform(.05,.95)
    ell=B/(2*np.sqrt(w*(1-w)))
    tw=t0+.5*np.log((1-w)/w)
    check(np.sqrt(s1*s2)*np.sin(chi),B)
    check(np.sin(chi)/(w/s1+(1-w)/s2),ell/np.cosh(t-tw))
    radius=(a*F+c*G)*(b*F+d*G)*np.sin(chi)
    check(radius,m+2*B*np.cosh(t-t0))
    check((c/(a+c*np.exp(t))-d/(b+d*np.exp(t)))*np.exp(t),-q/radius)
    check(m+2*B,m+np.sqrt(m*m-q*q))
# Coulomb-to-linear crossover on a fixed R x S^2 of unit radius.
for d in (.01,.05,.5,1.,2.,5.,10.):
    j=np.arange(1,10000,dtype=float)
    slope=(1+np.sum((2*j+1)*np.exp(-np.sqrt(j*(j+1))*d)))/(8*np.pi)
    if d==.01:
        check(slope*4*np.pi*d*d,1.,1e-4)
    if d==10:
        check(slope*8*np.pi,1.,3e-6)
print(f"All {n_checks} numerical comparisons passed, including network and tube limits.")
