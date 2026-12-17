"""Checks for From centrades to lepton masses. Python 3, NumPy, SciPy.
No files or web access required. All masses in MeV unless specified.
Run with python records_masses.py (assertions enabled).
"""
import numpy as np
from scipy.linalg import block_diag
from scipy.special import i0e, i1e, softmax
from scipy.optimize import brentq
from scipy.integrate import quad, quad_vec
from numpy.linalg import norm
from numpy.testing import assert_allclose as close

I = np.eye(3)
eye4 = np.eye(4)
n = np.ones(3)/np.sqrt(3.)
P = np.roll(I, 1, axis=0)
j = np.arange(3)
omega = np.exp(2j*np.pi/3)
c = 1/np.sqrt(2.)
delta = 2/9
theta = delta + j*2*np.pi/3
x = 1 + 2*c*np.cos(theta)
rho0 = x/3
# PDG 2026 https://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf
obs = np.array([1776.93, .51099895069, 105.6583755])  # tau, e, mu
err = np.array([.09, .00000000016, .0000023])
ratio = lambda a: a[1]/a[2]
unit = lambda a: a/norm(a)
rng = np.random.default_rng(767768)

def gen(v):
    J = np.zeros((4,4))
    J[0,1:], J[1:,0] = -v,v
    return J

def rot(v,theta):
    J=gen(v)
    return eye4 + np.sin(theta)*J + (1-np.cos(theta))*J@J

def tilt(a,b,theta):
    return block_diag(rot(a,theta),rot(b,theta))

def lie_rank(A,B):
    gs = [block_diag(gen(a),gen(b)) for a,b in zip(A,B)]
    basis = []
    def add(X):
        for v in basis:
            X=X-(X*v).sum()*v
        if norm(X)>1.e-9:
            basis.append(X/norm(X))
    for X in gs: add(X)
    for X in basis:    # Newly independent directions are queued in this list.
        for Y in gs: add(X@Y-Y@X)
    return len(basis)

def check_tilts():
    # (p0,z1,z2,z3,w,x1,x2,x3). O0 is (p0,x1,x2,x3).
    G=np.diag([-1]*4+[1]*4)
    Pi=np.diag([1,0,0,0,0,1,1,1])
    H=Pi[[0,5,6,7]]
    A=I.copy()
    B=I.copy()
    B[1]=[.5,np.sqrt(3)/2,0]
    assert [lie_rank(A,D) for D in [I,-P,B]]==[6,6,12]
    print("dimensions of tilt algebras: matched 6, mismatched 12")
    # Exact integer test of all three-centrade assignments, then numerical Lie closure.
    from itertools import product
    A0=np.array([[1,2,4],[1,3,-2],[-1,2,1]])
    prob=0.
    for ks in product(range(3),repeat=3):
        B0=np.array([np.roll(a,-k) for a,k in zip(A0,ks)])
        det=lambda T: T[0]@np.cross(T[1],T[2])
        assert det(A0)!=0 and det(B0)!=0
        lock=np.array_equal(A0@A0.T,B0@B0.T)
        assert lock==(len(set(ks))==1)
        assert lie_rank([unit(r) for r in A0],[unit(r) for r in B0])==(6 if lock else 12)
        if not lock: prob+=np.prod(rho0[list(ks)])
    close(prob,1-sum(rho0**3))
    close(prob,(8-6*c**2-2*c**3*np.cos(3*delta))/9)
    print("27 assignments checked. Independent probability of full access",prob)
    for k in range(120):
        R=np.linalg.qr(rng.normal(size=(3,3)))[0]
        L=R@A
        assert lie_rank(L,L@R)==6 and lie_rank(L,B)==12
        th=rng.uniform(.2,1.4,size=3)
        U=[tilt(a,b,t) for a,b,t in zip(L,B,th)]
        for u in U:
            close(u.T@G@u,G,atol=2e-15)
            close(H@u.T@G@u@H.T,np.diag([-1,1,1,1]),atol=2e-15)
        D=[(Pi+eps*(np.eye(8)-Pi))@u.T for u,eps in zip(U,[.2,.65,.8])]
        T=lambda i,k:D[i]@np.linalg.inv(D[k])
        close(T(2,1)@T(1,0),T(2,0),atol=1.e-13)
        p,q=[unit(rng.normal(size=4)) for _ in range(2)]
        t0,X=p[0],q[1:]
        y=np.array([H@u.T@np.r_[p,q] for u in U])
        z=np.linalg.solve(L,(y[:,0]-t0*np.cos(th))/np.sin(th))
        w=((B@X)*np.cos(th)-(B*y[:,1:]).sum(axis=1))/np.sin(th)
        close(z,p[1:],atol=2.e-14)
        close(w,q[0],atol=2.e-14)
        assert np.linalg.matrix_rank(np.vstack([H]+[H@u.T for u in U]))==8
        assert np.linalg.matrix_rank(np.vstack([H]+[H@u.T for u in U[:2]]))==7
    # Even an unconditioned round lift can escape the locked orbit.
    O=np.r_[1,0,0,0,0,0,1,0]
    Y=tilt(I[1],B[1],np.pi/2)@O
    close(Y[:4]@Y[4:],.25,atol=1.e-14)
    print("120 multi-centrade reconstructions, chart compositions and signatures passed")

def shape(m):
    y=np.sqrt(m)
    return np.array([sum(m)/sum(y)**2,np.angle(y@omega**(-j))])

def log_shape(rho):
    b=2*np.log(rho)@omega**(-j)/3
    return abs(b),np.angle(b)

def weights(kappa,beta):
    return softmax(kappa*np.cos(beta+2*np.pi*j/3))

def rd(q):
    # matrix sending r to the quaternion product r*q
    t,u,v,w=q
    return np.array([[t,-u,-v,-w],[u,t,w,-v],[v,-w,t,u],[w,v,-u,t]])

def quadrature(s):
    """Return log(Haar integral relative to peak), diagonal of E[qq^T].
    Use the unit-quaternion Hopf coordinates, with t=1-R33.
    """
    s1,s2,s3=s
    rate=max(1.,s3+min(s1,s2))
    def integrand(y):
        t=y/rate
        a=(s1+s2)*(2-t)/2
        b=(s1-s2)*t/2
        phase_a,phase_b=i1e(a)/i0e(a),i1e(b)/i0e(b)
        Z=np.exp(-(s3+min(s1,s2))*t)*i0e(a)*i0e(b)
        return Z*np.array([(2-t)*(1+phase_a),t*(1+phase_b),
                           t*(1-phase_b),(2-t)*(1-phase_a)])/4
    h=quad_vec(integrand,0.,min(2*rate,62.),epsabs=1.e-18,epsrel=3.e-12)[0]
    return np.log(sum(h)/(2*rate)),h/sum(h)

def records(w,u,v,nu=.5):
    a,b=[unit(n+C/w**nu) for C in [u,v]]
    assert min(a)>0 and min(b)>0
    logZ,Qs=[],[]
    for k in j:
        bk=np.roll(b,-k)
        s=4*w*a*bk
        ll,m=quadrature(s)
        logZ.append(ll-2*w*norm(a-bk)**2)
        Q=rd(np.r_[np.cos(np.pi*k/3),-n*np.sin(np.pi*k/3)])
        Qs.append((Q*m)@Q.T)
    rho=softmax(logZ)
    return rho,np.einsum('i,ijk->jk',rho,Qs),Qs

def check_records():
    k,beta=log_shape(rho0)
    v=unit(np.array([1.,-1.,0.]))*np.sqrt(k)/2
    u=v*np.cos(beta)+np.cross(n,v)*np.sin(beta)
    close(weights(k,beta),rho0,atol=1e-14)
    z=np.zeros(3)
    close(quadrature(z)[1],[.25]*4,atol=1e-15)
    print("target weights",rho0,"kappa,beta(rad,deg),length",k,beta,np.degrees(beta),norm(u))
    for w in [1,20,500,100000]:
        rho,Q,parts=records(w,z,z)
        ev=np.linalg.eigvalsh(Q)[::-1]
        close(ev[0::2],ev[1::2],atol=1e-14)
        close(rho,np.ones(3)/3)
        close(parts[0].diagonal()[1:],parts[0][1,1])
        print('symmetric w',w,'conditional eps',np.sqrt(parts[0][1,1]/parts[0][0,0]),'pooled',ev)
    C=np.stack([np.r_[1.,z],np.r_[0.,n]],axis=1)
    h=rho0@omega**(-j)
    goal=C@np.array([[1+h.real,h.imag],[h.imag,1-h.real]])@C.T/2
    close(h,c*np.exp(1j*delta))
    for w in [10.,100.,1000.,1.e4,1.e6,1.e7]:
        rho,Q,parts=records(w,u,v)
        ev=np.linalg.eigvalsh(Q)[::-1]
        close(records(w,v,u)[0],rho[[0,2,1]],atol=1e-12)
        print(f"w={w:g} weights",rho,"pooled eps",np.sqrt(ev[1]/ev[0]),"max |Q-Qinf|",np.max(np.abs(Q-goal)))
    close(Q,goal,atol=1e-6)
    close(rho,rho0,atol=1e-7)
    close(np.sqrt(ev[1]/ev[0]),np.sqrt(2.)-1,atol=1.e-6)
    signs=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]).T
    for k in j:
        a,b=[unit(n+f/10) for f in [u,v]]
        A=np.diag(a)@signs
        B=np.diag(b)@np.linalg.matrix_power(P,k)@signs
        M=100*A@B.T
        L,d,R=np.linalg.svd(M)
        Rhat=L@np.diag([1,1,np.linalg.det(L@R)])@R
        close(Rhat,np.linalg.matrix_power(P,-k),atol=1e-13)
        S=M@Rhat.T
        K=S.trace()*I-S
        for _ in range(24):
            axis=unit(rng.normal(size=3))
            ang=rng.uniform(-np.pi,np.pi)
            J=np.cross(axis,I).T
            rot3=I+np.sin(ang)*J+(1-np.cos(ang))*J@J
            close(400-np.trace((rot3@Rhat).T@M),
                  2*100*norm(a-np.roll(b,-k))**2+2*np.sin(ang/2)**2*axis@K@axis,atol=2e-12)
    for nu in [.25,.5,.75]:
        print('scaling power',nu,'large w weights',records(1.e6,u,v,nu)[0])
    beta40=np.deg2rad(40.)
    k40=brentq(lambda k: norm(weights(k,beta40))**2-2/3,.1,8.)
    r40=weights(k40,beta40)
    print('40 degrees',k40,np.angle(r40@omega**(-j)),ratio(r40**2),ratio(r40**2)/ratio(obs)-1)
    assert ratio(r40**2)>ratio(obs)
    d,f,g=rho0
    z=(d+np.sqrt(d*d-4*f*g))/2
    p,q=z+f,z+g
    close((p+(1-p)*omega)*(q+(1-q)*omega.conjugate()),h)
    print("comparison seeds",p,q)
    V=np.sqrt(rho0[:,None])*omega**(-np.outer(j,j))
    X=I+h*P.T+h.conjugate()*P
    close(V.conj().T@V,X,atol=1e-14)
    close(np.linalg.eigvalsh(X),np.sort(x))
    B=np.exp(1j*delta)*(c*np.eye(2)+1j*np.sqrt(1-c*c)*np.array([[0,1],[1,0]]))
    U=np.kron(P.T,B)
    close(U@U.conj().T,np.eye(6),atol=1e-14)
    def hop(angle):
        return I+(np.exp(1j*angle)*P.T+np.exp(-1j*angle)*P)/2
    close(hop(delta+np.pi/4)@hop(delta-np.pi/4),X@X/2,atol=1e-14)


def hops(same=False):
    if same:
        return x/np.sqrt(2.),x/np.sqrt(2.)
    return 1+np.cos(theta+np.pi/4),1+np.cos(theta-np.pi/4)

def suppression(t,a,b):
    return 2/(np.sqrt(1+t*(a+b)**2)+np.sqrt(1+t*(a-b)**2))

def fit(data,same=False):
    a,b=hops(same)
    t=brentq(lambda t: ratio(x*x*suppression(t,a,b))/ratio(data)-1,0.,.001,
             xtol=1.e-18,rtol=1.e-14)
    raw=x*x*suppression(t,a,b)
    scale=data[1]/raw[1]
    gap=2*scale/t
    g=gap*np.sqrt(t)
    return scale*raw,t,scale,gap,g

def check_masses():
    np.set_printoptions(precision=11)
    baseline=np.array([2/3,delta])
    close(shape(x*x),baseline)
    print("x",x,"e/mu ideal, measured",ratio(x*x),ratio(obs),"ppm",1e6*(ratio(obs)/ratio(x*x)-1))
    print("scale from e only",obs[1]*(x/x[1])**2)
    diff=np.array([(shape(obs+e)-shape(obs-e))/2 for e in np.diag(err)])
    cov=diff.T@diff
    se=np.sqrt(np.diag(cov))
    print("observed offsets",shape(obs)-baseline,"s.d.",se,"correlation",cov[0,1]/np.prod(se))
    # Exchange of the two rows is allowed to reverse the cyclic orientation.
    F=I[[0,2,1]]
    def blocks(angle,gL,gR):
        A=lambda d:I+(np.exp(1j*d)*P.T+np.exp(-1j*d)*P)/2
        return np.block([[0*I,gL*A(angle+np.pi/4)],[gR*A(angle-np.pi/4),10*I]])
    W=block_diag(F,F)
    close(blocks(delta,2,2),W@blocks(-delta,2,2).conj().T@W)
    assert norm(blocks(delta,2,1)-W@blocks(-delta,2,1).conj().T@W)>1.
    for same in [True,False]:
        a,b=hops(same)
        close(a*b,x*x/2,atol=1.e-14)
        close(a*a+b*b,x*x if same else 1+2*x)
        masses,t,scale,gap,g=fit(obs,same)
        close(masses[1:],obs[1:],rtol=1e-13)
        propagated=norm([(fit(obs+e,same)[0][0]-fit(obs-e,same)[0][0])/2 for e in np.diag(err)[1:]])
        print("same" if same else "parity", "t,scale,Lambda(TeV),g(GeV)",t,scale,gap/1e6,g/1e3)
        print("light",masses,"offsets",shape(masses)-baseline,
              "tau error from e,mu",propagated,"tau difference in sigma",(masses[0]-obs[0])/np.hypot(err[0],propagated))
        print('effective shape',shape(masses))
        if not same:
            close(np.linalg.svd(gap/10*blocks(delta,10*g/gap,10*g/gap),compute_uv=False)[-3:],
                  np.sort(masses)[::-1],rtol=2.e-8)
        def admixture(u):
            # u=gap/Lambda'. Work in units of Lambda'.
            v=t*u*u
            R=suppression(v,a,b)
            m=v*a*b*R
            M=1/R
            return np.array([(v*A*A-m*m)/(M*M-m*m) for A in [a,b]])
        probs=admixture(1.)
        print("P_L,P_R",probs,"mass deficit ppm",1e6*(1-suppression(t,a,b)))
        for k in j:
            Mat=np.array([[0,g*a[k]],[g*b[k],gap]])
            U,sv,V=np.linalg.svd(Mat)
            close(sv[1],masses[k],rtol=3e-11)
            close(sv[0]*sv[1],g*g*a[k]*b[k],rtol=3.e-11)
            close(probs[:,k],[U[1,1]**2,V[1,1]**2],rtol=2.e-10)
            integral=quad(lambda u: admixture(u)[:,k].sum()/u,0.,1.,epsabs=1.e-15)[0]
            close(integral,-np.log(suppression(t,a,b)[k]),atol=8.e-16)
        for v in [1.e-4,.07,.6,3.]:
            du=1.e-5
            fd=(np.log(suppression(v*np.exp(-2*du),a,b))-np.log(suppression(v*np.exp(2*du),a,b)))/(2*du)
            close(fd,admixture(np.sqrt(v/t)).sum(axis=0),atol=3.e-10)
        W=a*a+b*b
        close(suppression(t,a,b),1-t*W/2+t*t*(3*W*W+x**4)/8,atol=(t*max((a+b)**2))**3,rtol=0)

if __name__=='__main__':
    assert __debug__
    np.set_printoptions(precision=9)
    check_tilts()
    check_records()
    check_masses()
    print("All checks passed.")

