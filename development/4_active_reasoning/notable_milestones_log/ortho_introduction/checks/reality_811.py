"""Independent finite tests for Common-Reality. Needs NumPy and SciPy."""
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(811)
I=np.eye(4)
def eq(a,b,tol=2e-9):
    assert np.allclose(a,b,atol=tol,rtol=tol),np.linalg.norm(np.asarray(a)-np.asarray(b))
def rt(A):
    d,v=np.linalg.eigh((A+A.conj().T)/2)
    assert np.min(d)>0
    return (v*np.sqrt(d))@v.conj().T
def fit(M):
    b=rt(M.conj())
    r=np.linalg.inv(b)
    return r@rt(b@M@b)@r
def randomO():
    a=.19*rng.normal(size=(4,4))+.105j*rng.normal(size=(4,4))
    return expm(a-a.T)
def turn(a):
    r=I.astype(complex)
    r[:2,:2]=[[np.cosh(a),-1j*np.sinh(a)],[1j*np.sinh(a),np.cosh(a)]]
    return r
for trial in range(50):
    w=rng.uniform(.15,1,8)
    Z=np.stack([randomO()[:,i%4] for i in range(8)],axis=1)*np.sqrt(w)
    M=Z@Z.conj().T
    C=fit(M)
    eq(C@M.conj()@C,M)
    eq(C@C.conj(),I)
    G=rt(C)
    eq(G.T@G,I)
    z=G.T@Z
    x,y=z.real,z.imag
    eq(x@y.T,y@x.T)
    F=(y*y).sum()
    eq(np.linalg.svd(Z.T@Z,compute_uv=False).sum(),w.sum()+2*F)
    eq(np.trace(C.conj()@M),w.sum()+2*F)
    eq((x*y).sum(axis=0),np.zeros(8))
    n=x/np.linalg.norm(x,axis=0)
    r=np.arcsinh(np.linalg.norm(y,axis=0)/np.sqrt(w))
    eq(np.cosh(r)*n*np.sqrt(w),x)
    eq(np.sum(abs(z/np.sqrt(w)-n)**2,axis=0),2*np.cosh(r)*(np.cosh(r)-1))
    O=randomO()
    eq(fit(O@M@O.conj().T),O@C@O.conj().T)
    assert (abs(O@z)**2).sum()>=w.sum()+2*F-1e-11
    D=O@O.conj().T
    gamma=.7
    C2=fit(M+gamma/2*D)
    def joint(E):
        A=E.conj()@D
        eq(np.trace(A),np.trace(D.conj()@E))
        return (.5*np.trace(E.conj()@M)+gamma/8*np.trace(A+D.conj()@E-2*I)).real
    assert joint(C2)<=min(joint(C),joint(D))+1e-10
    R=expm((O.real-O.real.T))
    U=G@R@O.T
    eq(U@D@U.conj().T,C)
    eq(G.T@U@O,R)
print('50 spanning ensembles passed conjugation, stationarity, minimum, polar flattening, covariance, coupling and transport.')
for a in [-.9,0,.4]:
    for b in [-.4,.2,.8]:
        for p in [.05,.3,.5,.8,.95]:
            Z=np.column_stack([np.sqrt(p)*turn(a)[:,0],np.sqrt(1-p)*turn(b)[:,1],I[:,2:]])
            t=.25*np.log((p*np.exp(2*a)+(1-p)*np.exp(2*b))/(p*np.exp(-2*a)+(1-p)*np.exp(-2*b)))
            eq(fit(Z@Z.conj().T),turn(2*t))
            eq(p*np.sinh(2*(a-t))+(1-p)*np.sinh(2*(b-t)),0)
            F=p*np.sinh(a-t)**2+(1-p)*np.sinh(b-t)**2
            eq(1+2*F,np.sqrt(1+4*p*(1-p)*np.sinh(a-b)**2))
print('45 two-tilt trials passed full four-axis optimization.')
for i in range(12):
    def pos(n):
        A=rng.normal(size=(n,n))
        return A.T@A+np.eye(n)
    K,R,J,d=pos(16),pos(6),rng.normal(size=(6,16)),rng.normal(size=6)
    g=1+i
    f=np.linalg.solve(np.eye(6)/g+np.linalg.inv(R)+J@np.linalg.inv(K)@J.T,d)
    x=-np.linalg.solve(K,J.T@f); y=np.linalg.solve(R,f)
    eq(d+J@x-y,f/g)
    eq(x@K@x+y@R@y+f@f/g,d@f)
    k=rng.uniform(.1,4,7)
    a=rng.normal(size=(7,6))
    B=np.roll(np.eye(7),-1,axis=0)-np.eye(7)
    X=np.linalg.lstsq(np.sqrt(k[:,None])*B,np.sqrt(k[:,None])*a,rcond=None)[0]
    eq((a-B@X)*k[:,None],a.sum(axis=0)/np.sum(1/k))
    eq(np.sum(k[:,None]*(a-B@X)**2),np.linalg.norm(a.sum(axis=0))**2/np.sum(1/k))
print('12 coupled Hessian and 12 cycle tests passed.')

a,b,p=.75,-.45,.60
t=.25*np.log((p*np.exp(2*a)+(1-p)*np.exp(2*b))/(p*np.exp(-2*a)+(1-p)*np.exp(-2*b)))
F=p*np.sinh(a-t)**2+(1-p)*np.sinh(b-t)**2
for theta in np.linspace(0.,np.pi/2,51):
    z1=turn(a)[:,0]
    z2=turn(b)@(I[:,0]*np.cos(theta)+I[:,1]*np.sin(theta))
    eq(z1@z2,np.cos(theta)*np.cosh(a-b)+1j*np.sin(theta)*np.sinh(a-b))
    Z=np.column_stack([np.sqrt(p)*z1,np.sqrt(1-p)*z2,I[:,2:]])
    assert np.linalg.matrix_rank(Z)==4
    eq(fit(Z@Z.conj().T),turn(2*t))
    eq(np.linalg.norm((turn(-t)@Z).imag)**2,F)
    def flat(z):
        u=(turn(-t)@z).real
        return u/np.linalg.norm(u)
    eq(flat(z1)@flat(z2),np.cos(theta))
print('51 separations from coincidence to orthogonality leave the fit and minimum unchanged.')
