"""Tests of the local field and scalar proposals in Line-Records. Run with Python,
NumPy and SciPy. The quadratures below form actual 24 by 24 responses from records.
No measured electroweak parameters are used in these tests."""
import itertools
from fractions import Fraction as F
from math import cos,sin,sqrt,pi,tanh,atan,atanh
import numpy as np
from scipy.integrate import quad
from scipy.linalg import block_diag,expm
from scipy.special import ive
from scipy.spatial.transform import Rotation
if not __debug__: raise RuntimeError("Run with assertions enabled")
def near(a,b,tol=3.e-11):
    np.testing.assert_allclose(a,b,atol=tol,rtol=tol)
def unit(x):
    return x/np.linalg.norm(x,axis=-1,keepdims=True)
rng=np.random.default_rng(678767)
e3=np.eye(3)
octa=np.vstack([e3,-e3])
tetra=unit(np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]))
phi=(1+sqrt(5))/2
ico=unit(np.array([np.roll([0,a,b*phi],r) for r in range(3) for a,b in itertools.product([-1,1],repeat=2)]))
planes=np.eye(6)
def features(u,m):
    return (u[...,None]*np.c_[-np.ones(len(m)),m][:,None,:]).reshape(-1,24)/sqrt(2)
def gram(U,M):
    X=features(U,M)
    return X.T@X/len(X)
target=np.tile([1/12]+[1/36]*3,6)
rescale=1/np.sqrt(target)
def normalize(G):
    return rescale[:,None]*G*rescale[None,:]
def designs():
    for m in [tetra,octa,ico]:
        near(m.mean(axis=0),np.zeros(3))
        near(m.T@m,len(m)*e3/3)
        G=gram(planes.repeat(len(m),axis=0),np.tile(m,(6,1)))
        near(G,np.diag(target))
        assert np.linalg.matrix_rank(G)==24
    # The trace equality holds even for correlated or anisotropic records.
    u=unit(rng.normal(size=(39,6)))
    m=unit(rng.normal(size=(39,3)))
    G=gram(u,m).reshape(6,4,6,4)
    near(G[:,0,:,0],sum(G[:,a,:,a] for a in (1,2,3)))
    print("24 and 36 record constructions, direct 6 x 6 block trace identity passed.")
def responses(D):
    # Independent icosahedral samples a, b. u=(a,b)/sqrt(2) in the two Hodge triples.
    a,b=np.repeat(ico,12,axis=0),np.tile(ico,(12,1))
    u=np.column_stack([a,b])/sqrt(2)
    near(np.einsum('ij,ij->i',a,a)-np.einsum('ij,ij->i',b,b),0)
    return gram(np.tile(u,(len(D),1)),(D@a.T).transpose(0,2,1).reshape(-1,3))
def h(delta):
    return (1+2*cos(delta)+2*cos(2*delta))/5
def spectrum(d):
    return np.sort([1+2*d]+5*[1+d/5]+3*[1-d]+15*[1])
def triangle(ell):
    return 4*atan(tanh(ell/2)**2)
def loops():
    for delta in np.linspace(0,pi,19):
        D=Rotation.from_rotvec(ico*delta).as_matrix()
        G=responses(D)
        near(np.linalg.eigvalsh(normalize(G)),spectrum(h(delta)))
        near(np.linalg.eigvalsh(normalize(responses(D[:1]))),spectrum(1))
    for angle in [72,120,144]:
        d=angle*pi/180
        length=2*atanh(sqrt(np.tan(d/4)))
        near(triangle(length),d)
        print('angle, leg, quadrupole',angle,length,h(d))
        D=Rotation.from_rotvec(ico*d).as_matrix()
        if angle!=120:near(responses(D),np.diag(target))
        else:
            near(np.mean(D,axis=0),0)
            near(np.linalg.eigvalsh(normalize(responses((D[:,None]@D[None,:]).reshape(-1,3,3)))),spectrum(.04))
            near(np.linalg.matrix_power(D[0],3),e3)
    # A discrete test of the three exact missing modes
    G=responses(e3[None,:,:])
    assert np.linalg.matrix_rank(G,tol=1.e-10)==21
    for i in range(3):
        A=np.zeros((6,4))
        A[(i+1)%3,(i+2)%3+1]=1
        A[(i+2)%3,(i+1)%3+1]=-1
        near(G@A.ravel(),0)
    for t in [.1,.5,1,2,5,10]:
        f=lambda d: np.exp(2*t*(np.cos(d)-1))*np.sin(d/2)**2
        mean=quad(lambda d:h(d)*f(d),0,pi)[0]/quad(f,0,pi)[0]
        near(mean,(ive(2,2*t)-ive(3,2*t))/(5*(ive(0,2*t)-ive(1,2*t))))
    print("24-mode spectra, singular subspace, loop composition and Fisher averages passed.")
def conditioning():
    # Direct tensor quadrature. Gauss nodes on the polar coordinate, evenly
    # spaced azimuths, icosahedral initial directions in both Hodge triples.
    x,w=np.polynomial.legendre.leggauss(10)
    alpha=2*pi*np.arange(18)/18
    z,ph=np.meshgrid(x,alpha)
    m=np.stack([np.cos(ph)*np.sqrt(1-z*z),np.sin(ph)*np.sqrt(1-z*z),z],axis=-1).reshape(-1,3)
    w=np.tile(w/36,18)
    a,b=np.repeat(ico,12,axis=0),np.tile(ico,(12,1))
    u=np.column_stack([a,b])/sqrt(2)
    t=a@m.T
    V=features(np.repeat(u,len(m),axis=0),np.tile(m,(len(a),1)))
    for r in range(13):
        K=(r+1)*((1+t)/2)**r
        d=r*(r-1)/((r+2)*(r+3))
        near(K@w,1)
        near((K*t)@w,r/(r+2))
        near((K*(3*t*t-1)/2)@w,d)
        G=V.T@(((K*w).ravel()/len(a))[:,None]*V)
        near(np.linalg.eigvalsh(normalize(G)),spectrum(d))
        if r<2:near(G,np.diag(target))
    c=unit(rng.normal(size=a.shape))
    K=(1+t)*(1+c@m.T)
    K/= (K@w)[:,None]
    q=np.einsum('ik,kp,kq->ipq',K*w,m,m)
    ac=np.einsum('ip,iq->ipq',a,c)
    f=np.sum(a*c,axis=1)[:,None,None]
    near(q-e3/3,(ac+ac.transpose(0,2,1)-2*f*e3/3)/(15*(1+f/3)))
    for r in [-1,-.5,0,.4,1]:
        p=1+r*t
        near((p*w)@m,r*a/3)
        near((p*t**4)@w,.2)
        near((p*w)@(1+m@m.T),1+r/3*t)
        near(V.T@(((w*p).ravel()/len(a))[:,None]*V),np.diag(target))
    for deg in (72,144):
        c=cos(deg*pi/180)
        near(quad(lambda x:(c+(1-c)*x*x)**4,0,1)[0],11/63)
    print("Affine memory, two-preparation tensor, repeated likelihoods to 12, fourth moments passed.")


def boltzmann():
    # Independently integrate a sphere for each fixed orientation.
    from scipy.special import logsumexp
    z,w=np.polynomial.legendre.leggauss(32)
    p,x=np.meshgrid(np.arange(48)*2*pi/48,z)
    m=np.stack([np.sqrt(1-x*x)*np.cos(p),np.sqrt(1-x*x)*np.sin(p),x],axis=-1).reshape(-1,3)
    w=np.repeat(w/96,48)
    def costs(B,W,a,xi):
        # Units Lambda^4 = 1. Full line and prior, no projection on W in this sum.
        prior=w*(1+xi*np.array([1.,-1.])[:,None]*(m@a))
        R=(B-m@W)**2/4
        lz=logsumexp(-R+np.log(prior),axis=1)
        fa=np.log(2.)-np.logaddexp(lz[0],lz[1])
        fb=-np.mean(lz)
        q=prior*.5*np.exp(fa-R)
        near(q.sum(),1.)
        near(np.sum(q*(R+np.log(2*q/prior))),fa)
        prior2=prior*.5
        r=.82*q+.18*prior2
        near(np.sum(r*(R+np.log(r/prior2)))-fa,np.sum(r*np.log(r/q)))
        near(fb-fa,np.log(np.cosh(.5*(lz[0]-lz[1]))))
        assert fb>=fa-1.e-13
        return fa,fb
    for _ in range(40):
        a=unit(rng.normal(size=3))
        W=unit(rng.normal(size=3))*rng.uniform(.4,1.6)
        xi=rng.uniform(-1.,1.)
        B=rng.uniform(-1.6,1.6)
        fa,fb=costs(B,W,a,xi)
        y=np.linalg.norm(W)
        near(fa,-np.log(quad(lambda t:np.exp(-.25*(B-y*t)**2)/2,-1,1)[0]))
        for A,V,j in [(B,W,0),(0,W,xi),(B,np.cross(a,W),xi),(B,0*W,xi)]:
            f,g=costs(A,V,a,j)
            near(f,g)
        near(costs(B,0*W,a,xi)[0],B**2/4)
        # Extrapolate the quartic at multiple small field strengths.
        delta=np.array([.09,.07,.05,.04])
        data=np.array([costs(t*B,t*W,a,xi) for t in delta])
        c2=(B*B+y*y/3)/4
        d4=(data-c2*delta[:,None]**2)/delta[:,None]**4
        A4,B4=np.polynomial.polynomial.polyfit(delta**2,d4,3)[0]
        near(A4,-B*B*y*y/24-y**4/360,4.e-8)
        near(B4-A4,(xi*B*(a@W))**2/72,4.e-8)
    for D,expected in [(np.eye(3),1.),(np.diag([1,-1,-1]),7/15)]:
        near(np.mean(np.sum(ico*(ico@D.T),axis=1)**2),expected)
    print("Variational entropy cost, exact orientation gap, quartic coefficients and half-turn passed.")


def neutral_response():
    for s in (1.e-3,.05,.6,1.,3.,10.,48.):
        w=lambda t:np.exp(-s*s*t*t)
        norm=quad(w,0,1)[0]
        left=quad(lambda t:t*(2-3*t)*w(t),0,1,epsabs=1.e-14)[0]
        right=2*s*s*quad(lambda t:t**3*(1-t)*w(t),0,1,epsabs=1.e-17)[0]
        assert left>0
        near(left,right)
        def cost(z):
            return -np.log(quad(lambda t:np.exp(-(-s*t+(2-3*t)*z/sqrt(3))**2),0,1)[0])
        h=1.e-4
        derivative=(cost(-2*h)-8*cost(-h)+8*cost(h)-cost(2*h))/(12*h)
        near(derivative,-2*s/sqrt(3)*left/norm,3.e-9)
    a,b=np.repeat(ico,12,axis=0),np.tile(ico,(12,1))
    u=np.column_stack([a,b])/sqrt(2)
    for _ in range(30):
        EM=rng.normal(size=6)
        S=EM@EM
        star=EM*np.r_[np.ones(3),-np.ones(3)]
        P=EM@star
        f=u@EM
        near(np.mean(f**2),S/6.)
        near(np.mean(f**4),(4*S**2-P**2)/60)
        # Euclidean quartic after multiplying by 9/e^2, e = Lambda = 1.
        def q(EM,Z):
            B=u@(EM-Z/sqrt(3))
            W=u@(EM+sqrt(3)*Z)
            return -9*np.mean(B*B*W*W/24+W**4/360)
        near(q(EM,np.zeros(6)),-(4*S*S-P*P)/150)
        h=1.e-20
        A=np.array([q(EM+1j*h*i,np.zeros(6)).imag/h for i in planes])
        Z=np.array([q(EM,1j*h*i).imag/h for i in planes])
        near(A,(-8*S*EM+2*P*star)/75)
        near(Z,3*sqrt(3)/8*A)
    assert F(4,150)*4==F(8,75)
    for K in np.geomspace(1.e-4,1.e4,100):
        # Static wave along axis 1, current transverse to it, mZ=1.
        J=np.array([1.,0.,.4,-.7])
        A=-J/K**2
        Z=-3*sqrt(3)/8*J/(K**2+1)
        near(Z,3*sqrt(3)/8*K**2/(K**2+1)*A)
    near([3*sqrt(3)/8*k*k/(1+k*k) for k in [.1,1,10]],[.00643,.32476,.64309],5.e-6)
    print("Seven finite-amplitude neutral variations, Euclidean plane invariants and both quartic derivatives passed.")


def eliminate():
    # Independent KKT solve for partial agreement, including nonuniform probabilities
    for j in range(18):
        n=5+(j%4)
        v=unit(rng.normal(size=(n,6)))
        w=rng.uniform(.02,1,n)
        w/=np.sum(w)
        x=rng.normal(size=6)
        k=rng.uniform(0,25)
        H=np.kron(np.diag(w)+k*(np.diag(w)-np.outer(w,w)),np.eye(6))
        J=block_diag(*v)
        rhs=v@x
        mul=np.linalg.solve(J@np.linalg.solve(H,J.T),rhs)
        Y=np.linalg.solve(H,J.T@mul)
        A=v.T@(w[:,None]*v)
        T=(1+k)*np.linalg.solve(np.eye(6)+k*A,A)
        near(x@T@x,Y@H@Y)
        near(T@x,w@Y.reshape(n,6))
        near(J@Y,rhs)
        if n<6:assert np.linalg.matrix_rank(T)==n
    for k in [0,.1,1,4,50,1e4]:
        for d in [1,6]:
            A=d*target
            B=(1+k)*A/(1+k*A)
            weak=B[1]/(B[0]+B[1])
            near(weak,(12+d*k)/(48+2*d*k))
            near((B[0]-B[1])/(B[0]+B[1]),12/(24+d*k))
        x=rng.uniform(.1,1)
        H=np.eye(2)+k/2*np.array([[1,-1],[-1,1]])
        y=np.linalg.solve(H[1:,1:],-H[1:,:1]*x)[0,0]
        near(y/x,k/(k+2))
        near([x,y]@H@[x,y],(1+k/(2+k))*x*x)
    print("Independent constrained minimizations, gauge weights and scalar responses passed.")
def ext(X):return block_diag(0,X,np.trace(X))
def adj(A):return np.conj(A.T)
def Clifford(z):
    # Exterior degree 0, 1a, 1b, 2
    L=np.zeros((4,4),complex)
    L[1:3,0]=z
    L[3,1:3]=[-z[1],z[0]]
    return L+adj(L)
def randomc():return rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
def algebra():
    sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
    P=(np.eye(2)+np.einsum('ia,ajk->ijk',tetra,sig))/2
    for _ in range(144):
        X,Y=randomc(),randomc()
        X=(X+adj(X))/2
        Y=(Y+adj(Y))/2
        dual=lambda x:np.trace(P@x,axis1=1,axis2=2)
        near(np.trace(ext(X)@ext(Y)),6*np.mean(dual(X)*dual(Y)))
        near(np.trace(ext(X)@ext(Y)),np.trace(X@Y)+np.trace(X)*np.trace(Y))
        eps=1.e-5
        near(np.angle(dual(expm(1j*eps*X)))/eps,dual(X).real,2.e-9)
        Z=randomc()
        z=Z[:,0]
        U=np.linalg.qr(Z)[0]
        # Weighted exterior norm. The neutral weight u cannot affect the gauge term.
        for u0 in (1.,2.13):
            W0=np.diag([u0,1,1,1])
            near(np.trace(W0@ext(X)@ext(Y)),np.trace(ext(X)@ext(Y)))
            near(np.trace(W0@Clifford(z)@Clifford(z)),(u0+3)*np.vdot(z,z))
            dz=1j*X@z
            DC=1j*(ext(X)@Clifford(z)-Clifford(z)@ext(X))
            near(DC,Clifford(dz))
            near(np.trace(W0@DC@DC),(u0+3)*np.vdot(dz,dz))
        V=block_diag(1,U,np.linalg.det(U))
        C=Clifford(z)
        near(C@C,np.vdot(z,z)*np.eye(4))
        near(adj(V)@V,np.eye(4))
        near(Clifford(U@z),V@C@adj(V))
        M=C[1:3,0:4:3]
        near(adj(M)@M,np.vdot(z,z)*np.eye(2))
        R=np.outer(z,z.conj())
        alt=np.trace(R)*np.eye(2)-R
        near(np.outer(M[:,1],M[:,1].conj()),alt)
        near(R@alt,0)
        # The Higgs map preserves unbroken charge for each choice of slots.
        n=z/np.linalg.norm(z)
        Q=np.outer(n,n.conj())-np.eye(2)
        near(ext(Q)@C,C@ext(Q))
        # Gauge mass matrix of the one active doublet; no charge-carrying
        # second kinetic term. If both columns have weight, the kernel is lost.
        g,gp=rng.uniform(.2,1.5,2)
        G=np.array([-gp*np.eye(2),*(g*sig)])/2
        G1=G@n
        G2=G@(M[:,1]/np.linalg.norm(z))
        m=(G1@adj(G1)).real
        near(np.linalg.eigvalsh(m),[0,g*g/4,g*g/4,(g*g+gp*gp)/4])
        assert np.linalg.eigvalsh(m+(G2@adj(G2)).real)[0]>1.e-5
        # Gauge moment costs add differently if a shared response is squared.
        r1=(G1@n.conj()).real
        r2=(G2@(M[:,1].conj()/np.linalg.norm(z))).real
        near(r1@r1,(g*g+gp*gp)/4)
        near((r1+r2)@(r1+r2),gp*gp)
    print("144 independent line moments, holonomies, exterior maps, photon counts and masses passed.")
def charges():
    q=F(2,3)
    assert 3*(q-F(1,2))-F(1,2)==0
    assert 2*(q-F(1,2))-q-(q-1)==0
    for power in [1,3]:
        s=sum(k*(2*(h-F(1,2))**power-h**power-(h-1)**power) for k,h in [(1,F(0)),(3,q)])
        assert s==0
    lepton=F(3,2)
    quarks=3*(2*F(1,6)**2+F(2,3)**2+F(1,3)**2)
    assert lepton+quarks==F(10,3)
    assert F(2)/(lepton+quarks+2)==F(3,8)
    assert F(1,2)/(lepton+F(1,2))==F(1,4)
    print("Anomaly sums, lepton and full-family index ratios passed.")
if __name__=='__main__':
    neutral_response()
    boltzmann()
    conditioning()
    designs()
    loops()
    algebra()
    charges()
    eliminate()

