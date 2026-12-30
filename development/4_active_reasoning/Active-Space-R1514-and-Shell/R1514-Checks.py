"""Independent computations for Active Space, R1514. Requires numpy, scipy, mpmath.
No external data. Units G=m=ell=1 in dimensionless checks.
"""
import itertools as it
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import roots_jacobi, roots_legendre, beta
import mpmath as mp
checked=0

def verify(name,got,want,tol=1e-9):
    global checked
    diff=np.max(abs(np.asarray(got)-np.asarray(want)))
    if not np.isfinite(diff) or diff>tol:
        raise AssertionError((name,diff,got,want))
    checked+=1
    print(f" {checked:2}. {name}   max err {diff:.3g}")

def radial(B,fun):
    t,w=roots_jacobi(180,B-3,1)
    return w@fun((t+1)/2)/sum(w)

def H(x):
    # exact Hopf response, using the uniformly convergent expansion around zero
    x=np.asarray(x)
    y=np.maximum(x,.025)
    series=sum(4*x**i/(i*(i+1)*(i+2)) for i in range(1,14))
    return np.where(x<.025,series,2*y-1+2*(1-y)**2*(-np.log1p(-y)-y)/y**2)

def test_refs():
    print('\nREFERENCES')
    # First complex coordinate w of a uniform vector on S^3 is uniform in the unit disk.
    u,w=roots_legendre(64)
    W=(w/2)[:,None]/512
    disk=np.sqrt((u[:,None]+1)/2)*np.exp(2j*np.pi*np.arange(512)/512)
    for t in [.1,.45,.76,.88]:
        P=(1-t*t)**2/abs(1-t*disk)**4
        avg=lambda f:(W*P*f).sum()
        verify(f't={t} conditional angular moments',
            [avg(disk**j) for j in range(8)],t**np.arange(8))
        verify('Hopf readout and information',
               [avg(2*abs(disk)**2-1),avg(np.log(P))],[H(t*t),-2*np.log(1-t*t)])
        phi=1.16
        verify('clock ratio',
          avg(abs(1-t*np.exp(1j*phi)*disk)**2/abs(1-t*disk)**2),
          1+6*t*t*np.sin(phi/2)**2/(1-t*t)**2,1e-8)
    print(' B, mean x, echo quadratic, Hopf, information (nats)')
    for B in [2.1,2.5,3,4,5,8,20,100]:
        D=6/(B*(B+1))
        hop=radial(B,lambda x:H(x)**2)
        print(' ',B,2/B,D,hop,2*(1/(B-2)+1/(B-1)))
        assert (4/9)*D<hop<D
        verify('moments, orders 1 to 7', [radial(B,lambda x:x**j) for j in range(1,8)],
               [np.prod((np.arange(j)+2)/(np.arange(j)+B)) for j in range(1,8)],1e-8)
    # Independent angular integration by 2F1 and 1D integration, general k.
    mp.mp.dps=33
    for B,k in [(5,2),(7,3),(8,5),(15,10),(11,1)]:
        def J(b,h):
            return mp.quad(lambda x:x*(1-x)**(b+h-3)*mp.hyp2f1(h,h,2,x), [0,.6,.92,1])
        z=J(B,k)
        z0=mp.gamma(B+k-2)*mp.gamma(B-k)/mp.gamma(B)**2
        g=k/B
        # Complex first moment / U from angular series for w conjugate
        e1=float(mp.quad(lambda x:x*(1-x)**(B+k-4)*(mp.hyp2f1(k,k,2,x)-
              mp.hyp2f1(k-1,k,2,x)),[0,.65,.9,1])/z)
        eu=float(J(B-1,k)/z)
        ea=float(J(B,k-1)/z)
        star=(eu-2*g*e1+g*g*(ea-eu+2*e1))/(1-g*g)-1
        predict=(2*B*B-2*B-k*k-2*k)/((B+k)*(B-k-1)*(B+k-3))
        verify(f'B={B}, k={k}, partitions, clock moments and displacement',
               [float(z/z0),eu,ea,float(J(B,k+1)/z),star],
               [1,(B-1)**2/((B-k-1)*(B+k-3)),(B-k)/(B+k-3),(B+k-2)/(B-k-1),predict])
    for d in [1.5,2,5]:
        B=1e6;k=B-d
        val=(2*B*B-2*B-k*k-2*k)/((B+k)*(B-k-1)*(B+k-3))
        verify('near-half scaling check',val,1/(4*(d-1)),1e-5)
    for B in [3.,4.,8.,25.]:
        p=np.array([(j+1)*(B-1)*(B-2)*beta(j+2,B) for j in range(10)])
        verify('ten degree probabilities from the radial integral',p,
            [radial(B,lambda x:(j+1)*(1-x)**2*x**j) for j in range(10)])
    a=np.arange(1.,11)
    for B in [3,5,11]:
        verify('date semigroup',
          np.prod([j/(j+a) for j in range(2,B)],axis=0),[radial(B,lambda x:x**d) for d in a])

def test_paths():
    print('\nPINNED COMPARISONS')
    a,b=roots_legendre(32)
    theta=np.exp(2j*np.pi*np.arange(70)/70)
    z=np.stack(np.broadcast_arrays(np.sqrt((1+a[:,None,None])/2)*theta[None,:,None],
      np.sqrt((1-a[:,None,None])/2)*theta[None,None,:]),axis=-1).reshape(-1,2)
    w=np.repeat(.5*b,70**2)/70**2
    sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
    hop=np.einsum('ni,kij,nj->nk',z.conj(),sig,z)
    for t,s in [([.6,0],[0,.6]),([.38+.15j,.28j],[.2,-.3j]),([.55,.25],[.55,.25])]:
        s,t=np.array(s),np.array(t)
        c=s.conj()@t
        W=(1-c)**2/((1-z@s.conj())*(1-z.conj()@t))**2
        f=[(z[:,0]+.2j*z[:,1])**j for j in range(6)]
        verify('complex endpoint moments through degree 5',np.asarray(f)@(w*W),(t[0]+.2j*t[1])**np.arange(6))
        verify('reverse endpoint moments through degree 5',np.asarray(f)@(w*W.conj()),(s[0]+.2j*s[1])**np.arange(6))
        B=sum(4*c**(j-1)/(j*(j+1)*(j+2)) for j in range(1,80))
        v=B*np.einsum('i,kij,j->k',s.conj(),sig,t)
        verify('mixed Hopf tensor',hop.T@(w*W),v)
        if abs(c)<1e-14:print('  orthogonal endpoints',v)
    # d=2 and d=4 concrete spectral response by radial integration at the pole
    for l in [0,2,4,6,8]:
        # zonal harmonic at unit argument normalized to 1
        q=quad(lambda x:np.cos(2*x)*np.sin((l+1)*x)/(l+1),0,np.pi/2)[0]
        verify('integrated extra density, degree '+str(l),3*q,3/(l*(l+2)-3))

def test_graph():
    print('\nFIXED ENDS AT THE FIVE-BODY SIMPLEX')
    Q=np.linalg.qr(np.eye(5)[:,:4]-np.eye(5)[:,[-1]])[0]*np.sqrt(5/4)
    basis=np.array([np.linalg.svd(q[None],full_matrices=True)[2][1:] for q in Q])
    E=list(it.combinations(range(5),2))
    I=np.arange(5)
    perms=[np.array(p) for p in it.permutations(I) if np.all(I!=p)]
    assert len(perms)==44
    def read(v):
        y=Q+np.einsum('ij,ijk->ik',v.reshape(5,3),basis)
        y/=np.linalg.norm(y,axis=1)[:,None]
        p=y@y.T
        a=np.array([-np.log(2-2*p[I,b]).sum()/2 for b in perms])
        return a-a.mean(),y.sum(0),np.array([p[i,j] for i,j in E])
    h=1e-5
    L=[]
    for v in np.eye(15):
        L.append([(a-b)/(2*h) for a,b in zip(read(v*h),read(-v*h))])
    graph,bal,D=[np.stack(a,axis=1) for a in zip(*L)]
    F=graph.T@graph/44
    G=bal.T@bal
    verify('five graph modes by finite differences',np.linalg.eigvalsh(F),[0]*10+[3/11]*5)
    verify('four balance modes by finite differences',np.linalg.eigvalsh(G),[0]*11+[15/4]*4)
    verify('orthogonality',F@G,np.zeros((15,15)))
    P4=G*4/15
    P5=F*11/3
    A=1024*np.sqrt(15)/1125
    B=-46*np.sqrt(15)/225
    verify('entire instability matrix from the two readings',A*D.T@D+B*G,
           59*np.sqrt(15)/90*P4+512*np.sqrt(15)/225*P5,3e-9)
    # Independent graph test in the four one-end ensemble and three exact case.
    for n in [3,4,5]:
        I=np.arange(n)
        Dn=lambda n:sum(all(i!=a for i,a in enumerate(s)) for s in it.permutations(range(n)))
        mat=np.full((n,n),1/(n-1))
        np.fill_diagonal(mat,Dn(n-1)/Dn(n))
        def probe(x,y):
            A=np.ones((n+1,n+1));np.fill_diagonal(A,0)
            A[-1,:-1]=y;A[:-1,-1]=x
            return sum(np.prod(A[np.arange(n+1),p]) for p in it.permutations(range(n+1)))/Dn(n)
        vec=np.arange(n)+1.
        verify('probe ratio by explicit matching n='+str(n),probe(vec,vec),vec@mat@vec)
        print('  n, diagonal coefficient, transverse eigenvalue',n,mat[0,0],mat[0,0]-mat[0,1])

def audit():
    print('\nR1514')
    import scipy.linalg as la
    S=[]
    for i,j in it.combinations(range(4),2):
        a=np.zeros((4,4));a[i,j]=a[j,i]=1/np.sqrt(2);S.append(a)
    for i in [1,2,3]:
        S.append(np.diag([1]*i+[-i]+[0]*(3-i))/np.sqrt(i*(i+1)))
    def norm(x):return x/np.linalg.norm(x)
    def p(t,M):
        A=la.expm(t*M)
        return norm(A@u)@norm(A@v)
    for s in [0.,-.1,.5,.84]:
        u=np.array([1.,0,0,0]);v=np.array([s,np.sqrt(1-s*s),0.,0])
        f=lambda z:(2*z*z-1)/np.sqrt(1-z*z)
        h=2.e-3
        h2=lambda h:sum((f(p(h,M))+f(p(-h,M))-2*f(s))/h**2 for M in S)
        verify('nine shape derivatives, p='+str(s),(4*h2(h/2)-h2(h))/3,2*(3-3*s*s+2*s**4)/np.sqrt(1-s*s),2.e-7)
    print('  Zero of cumulative correction in degrees',np.degrees(np.arccos((np.sqrt(3)-1)/2)))
    for ell in [10.,20.,100.]:
        lo,hi=np.sort(np.roots([1/ell**2,0,-1.,2.]))[1:]
        def sys(t,y):
            a,d,N,m=y
            return d,1/a**2-a/ell**2,m,3*(1-N)/ell**2-2*d*m/a
        stop=lambda t,y:y[1]
        stop.terminal=True;stop.direction=1
        sol=solve_ivp(sys,[0,10*ell],[hi,0,(hi-2)/(hi-3),0],method='DOP853',events=[lambda t,y:y[2],stop],rtol=2.e-12,atol=2.e-14)
        root=sol.y_events[0][0,0]
        assert 2<lo<root<hi
        print("  ell, inner turn, zero of lapse",ell,lo,root)
        verify('signed lapse at inner turn',sol.y[2,-1],(lo-2)/(lo-3),3e-9)
    # Normalized EH variation and fibre rule in a smooth angular family.
    p,w=roots_legendre(80)
    # p = cos(chi), normalized volume weight on S³
    p,w=roots_jacobi(96,.5,.5)
    w/=sum(w)
    def calc(u):
        L=np.exp(u)
        f=4*p**2-1
        z=.01*np.sin(u)*f-.014*u
        N=1+.01*np.cos(u)*f-.014
        R=np.exp(-2*z)*(6+32*.01*np.sin(u)*f-2*(.01*np.sin(u))**2*64*p**2*(1-p**2))
        m=np.exp(3*z)*L*(R-6)/(16*np.pi)
        C=.25*w@(np.exp(3*z)*(R-2))
        b=w@np.exp(3*z)+4*np.pi/L*(w@m)
        return C,b,4*np.pi/L*w@((N-1)*m)
    for u in [.3,.9,2.]:
        a,b,d=calc(u)
        verify('EH and volume',a,b)
        verify('EH derivative',(calc(u+1.e-4)[0]-calc(u-1.e-4)[0])/2e-4,d,3e-10)


def electroweak():
    print('\nONE FAMILY WITH ITS CONJUGATES')
    a=np.zeros((5,32,32))
    for i,j in it.product(range(5),range(32)):
        if j>>i&1:
            a[i,j^(1<<i),j]=(-1)**((j&((1<<i)-1)).bit_count())
    r,c=a[:2]
    I=np.eye(32)
    n=a.transpose(0,2,1)@a
    nr,nc=n[:2]
    k=sum(n[2:])
    Q=k/3-nc
    BL=2*k/3-I
    N=nr+nc
    Lp=r.T@c
    Rp=c@r
    L3=(nr-nc)/2
    R3=(I-N)/2
    J=r+r.T
    H=J@(c+c.T)
    alt=k/3-nr
    o=Q-BL
    Y=k/3-N/2
    comm=lambda x,y:x@y-y@x
    verify('left and right Lie brackets',[comm(Lp,Lp.T),comm(Rp,Rp.T)],[2*L3,2*R3])
    verify('left-right independence',np.array([comm(x,y) for x in (Lp,Lp.T,L3) for y in (Rp,Rp.T,R3)]),0)
    verify('weak and electric weights', [Q, Y, Q-alt], [L3+R3+BL/2,R3+BL/2,2*L3])
    verify('left and right raise charge',[comm(Q,Lp),comm(Q,Rp)],[Lp,Rp])
    verify('degree selection',[comm(N,Lp),comm(N,Rp)],[0*N,-2*Rp])
    verify('mass step preserves both charges',[J@Q@J,J@o@J,J@L3@J,J@Lp@J],[Q,o,R3,Rp])
    verify('two-bit complement',H@Q@H.T,-o)
    verify('signed and unsigned unit complement',[(o+Q)@(o+Q),abs(Q)+abs(o)],[I,I])
    left=N@(2*I-N)
    verify('exchange and extension agree on doublets',left@(alt+o),0)
    verify('extension from chirality link',-left@alt-J@left@alt@J,o)
    verify('antiparticle signs',[Q[::-1,::-1],o[::-1,::-1],BL[::-1,::-1]],[-Q,-o,-BL])
    pp=np.isin(np.diag(k),[0,2])
    lp=np.diag(k)==0
    R0=np.zeros(32);R0[0]=1
    Z=L3-.231*Q
    verify('sterile state in joint kernel',[M@R0 for M in (Q,Z,Lp,Lp.T)],0)
    verify('kernel and 4 neutral/charged directions',
           [np.linalg.matrix_rank(np.vstack((Q,Z,Lp,Lp.T))),
            np.linalg.matrix_rank(np.stack([M.ravel() for M in (Q,Z,Lp,Lp.T)]))],[30,4])
    verify('single lepton family and full trace ratios',
           [np.diag(L3**2)[p].sum()/np.diag(Q**2)[p].sum() for p in (lp,pp)],[1/4,3/8])
    inner=lambda A,B:np.sum(np.diag(A@B)[pp])
    verify('complete family Gram matrix',[[inner(x,y) for x in (Q,o)] for y in (Q,o)],
           np.array([[2,1],[1,2]])*8/3)
    verify('complement bisector and two different angle ratios',
           [inner(BL/2,BL/2)/inner(Q,Q),inner(L3,L3)/inner(Q,Q)],[.25,.375])
    sgn=2*left.diagonal()-1
    y=Y.diagonal()
    b=BL.diagonal()
    def anomaly(v,sel=pp):return np.dot(sgn[sel],v[sel])
    verify('Abelian and gravitational anomaly coefficients',
           [anomaly(v) for v in (y,y**3,b,b**3,b*y*y,y*b*b)],0)
    sel=pp.copy();sel[0]=False
    verify('removing sterile state',[anomaly(v,sel) for v in (b,b**3)],[-1,-1])
    verify('same shift would lock masses',[(J@J),comm(J,Q)],[I,I*0])
    gen=np.random.default_rng(1514)
    for d in (1,2,8):
        z=gen.normal(size=(d,2))+1j*gen.normal(size=(d,2))
        z=z/np.linalg.norm(z,axis=1)[:,None]
        p=gen.random(d);p/=sum(p)
        rho=(z.T*p)@z.conj()
        pair=np.outer(z[:,0],z[:,1]);pair-=pair.T.copy()
        verify('two-record area, sample size '+str(d),p@abs(pair)**2@p,
               1-np.trace(rho@rho))



def anomaly_and_three():
    print('\nANOMALY AND THE THREE-RECORD TEST')
    from math import factorial
    rng=np.random.default_rng(482)
    for n in (3,5):
        occ=np.asarray(list(it.product([0,1],repeat=n)))
        odd=occ.sum(1)%2==1
        m=2*odd.astype(int)-1
        for _ in range(3):
            # Arbitrary (commuting eigenvalue) direction of a Hermitian matrix.
            x=rng.normal(size=n)
            centered=(occ-.5)@x
            raw=occ@x
            verify('all lower moments and leading determinant, dimension '+str(n),
                [m@centered**j for j in range(n+1)], [0]*n+[factorial(n)*np.prod(x)])
            verify('ordinary exterior mixed trace',raw[odd].sum(),2**(n-2)*sum(x))
            verify('odd half of centered trace',centered[odd]**3 @ np.ones(sum(odd)),
                   (3*np.prod(x) if n==3 else 0))
    # Test the cubic anomaly in noncommuting directions on the actual 16 states.
    a=np.zeros((5,32,32))
    for i,j in it.product(range(5),range(32)):
        if j>>i&1:a[i,j^(1<<i),j]=(-1)**((j&((1<<i)-1)).bit_count())
    def hat(x):
        y=np.einsum('ij,imk,jml->kl',x,a,a)-.5*np.trace(x)*np.eye(32)
        return y[odd][:,odd]
    def random_gen():
        v=rng.normal(size=(5,5))+1j*rng.normal(size=(5,5))
        return hat((v+v.conj().T)/2)
    for _ in range(6):
        x,y,z=[random_gen() for _ in range(3)]
        verify('mixed anomaly arbitrary Hermitian directions',
               [np.trace(x),np.trace(x@(y@z+z@y))],0)
    for k,n in [(2,3),(3,1),(1,5),(2,4)]:
        b=k/3-.5
        verify('cubic and mixed relation',
              .75+n*(2*b**3-(b+.5)**3-(b-.5)**3),
              -1.5*(-.5+n*b))
    def test(V,wt,metric):
        G=V.conj().T@metric@V
        A,B=(V@np.diag(v)@V.conj().T@metric for v in wt)
        a,b=wt
        P=np.prod([a[i]*b[j]-b[i]*a[j] for i,j in [(0,1),(1,2),(2,0)]])
        area=np.imag(G[0,1]*G[1,2]*G[2,0])
        u=A@B-B@A
        d=np.linalg.det(u)/(2j)
        verify('triple factorization and cube', [d,np.trace(u@u@u)/(6j)],
               P*np.linalg.det(G)*area)
        return d.real,P,area,A,B
    J=np.diag([1.,1.,-1.])
    for _ in range(4):
        v=rng.normal(size=(2,3))+1j*rng.normal(size=(2,3))
        v/=np.linalg.norm(v,axis=0)
        V=np.vstack((v,np.ones(3)))
        wt=rng.random((2,3))
        for h in (J,np.eye(3)):
            test(V,wt,h)
    for t in [0,.2,.5,-.5,1/np.sqrt(5),.99,1.]:
        z=np.array([[1,-.5+1j*t*np.sqrt(3)/2,-.5-1j*t*np.sqrt(3)/2],
             [0,np.sqrt(3*(1-t*t))/2,-np.sqrt(3*(1-t*t))/2]])
        V=np.vstack((z,np.ones(3)))
        wt=np.array([[1.,2,3],[3.,2,1]])/4
        d,P,i,A,B=test(V,wt,np.eye(3))
        raw,P,j,_,_=test(V,wt,J)
        f=3*np.sqrt(3)*t/8
        m=27/4*(1-t*t)
        verify('balanced record identity', [np.linalg.norm(z.sum(1)),abs(np.linalg.det(V))**2,i,j,d,raw],
                [0,m,f*(1-t*t),f*(9-t*t),P*m*f*(1-t*t),-P*m*f*(9-t*t)])
        if t==.5:
            U,S=np.linalg.eigh(A);W,T=np.linalg.eigh(B)
            K=S.conj().T@T
            prod=lambda a:(a[0]-a[1])*(a[1]-a[2])*(a[2]-a[0])
            jphys=np.imag(K[0,0]*K[1,1]*K[0,1].conj()*K[1,0].conj())
            verify('normalized CP determinant and mixing quartet',abs(d/prod(U)/prod(W)),abs(jphys))
            print('  illustrative spectra',U,W,'|J|',abs(jphys),'raw and positive det/(2i)',raw,d)



def short_range():
    print('\nSHORT-DISTANCE AND RELATIONAL TESTS')
    from scipy.special import kv,hyp2f1
    for B in (5,6,9,15):
        # Average of P squared as a hypergeometric series, integrated over x.
        val=quad(lambda x:(B-1)*(B-2)*x*(1-x)**(B+1)*hyp2f1(4,4,2,x),
                 0,1,epsabs=1e-10)[0]
        verify('unprojected coincidence B='+str(B),val,B*(B+1)/((B-3)*(B-4)))
    asym=315*np.pi**2/2048
    val=quad(lambda t:(t*t*kv(2,t)/2)**2,0,np.inf)[0]
    verify('two-dimensional limiting self-energy coefficient',val,asym)
    for x in (.1,.5,.95,.999):
        d=1-x
        p=lambda u:2*u*(1+x*(1-d*u*u))/(1+x*u*u)**3
        verify('transverse distribution x='+str(x),quad(p,0,1/np.sqrt(d))[0],1.)
    # Monte Carlo observations only, no precision claim. Use independent lifts
    # obtained from uniform sphere points by ball automorphisms.
    rng=np.random.default_rng(609)
    w=rng.normal(size=(2,240000,4))
    w=w/np.linalg.norm(w,axis=2)[:,:,None]
    w=w[:,:,:2]+1j*w[:,:,2:]
    for d in (.1,.01,.001,.0001,1e-6):
        r=np.sqrt(1-d)
        u=(w[:,:,0]+r)/(1+r*w[:,:,0])
        v=np.sqrt(d)*w[:,:,1]/(1+r*w[:,:,0])
        x=np.real(u[0]*u[1].conj()+v[0]*v[1].conj())
        emp=np.sqrt(d)*(2*x*x-1)/np.sqrt(1-x*x)
        print('  delta, scaled F3, MC standard error, limit',d,emp.mean(),emp.std()/np.sqrt(emp.size),asym)
    for s in (0,.2,.6,.95,1.):
        # The two pure marker states with inner product s and the equal-prior optimal readout.
        D=np.sqrt(1-s*s)
        prob=np.array([[1+D,1-D],[1-D,1+D]])/4
        g=np.array([-7.,3.]);hat=2*prob.T@g
        residual=np.sum(prob*(g[:,None]-hat)**2)
        verify('conditional source variance at marker overlap '+str(s),residual,25*s*s)



def shell():
    print('\nRELATIONAL SHELL')
    from math import comb
    def model(n,m,d):
        N=n+m
        u=np.zeros((n+1,m+1),complex)
        for j,k in it.product(range(n+1),range(m+1)):
            u[j,k]=np.sqrt(comb(n,j)*comb(m,k)/2**N)*np.exp(1j*j*d)
        ix=np.arange(n+1)[:,None]+np.arange(m+1)[None,:]
        # Exact finite phase average since K is at most N.
        v=np.array([(u*np.exp(2j*np.pi*j*ix/(N+1))).ravel() for j in range(N+1)])
        return v.T@v.conj()/(N+1)
    for n,m in [(1,0),(1,1),(2,1),(3,3),(5,2),(6,4),(4,8)]:
        M=model(n,m,.42)
        p,v=np.linalg.eigh(M)
        h=1.e-5
        d=v.conj().T@((model(n,m,.42+h)-model(n,m,.42-h))/(2*h))@v
        s=p[:,None]+p[None,:]
        ok=s>1.e-12
        fisher=(2*abs(d[ok])**2/s[ok]).sum()
        verify('shell Fisher from twirled density matrix '+str((n,m)),fisher,n*m/(n+m),2e-8)
    for d in (.1,1.,2.3,np.pi):
        verify('two-marker trace distance at '+str(d),
               np.sum(abs(np.linalg.eigvalsh(model(1,1,d)-model(1,1,0))))/2,abs(np.sin(d/2))/2)


if __name__=='__main__':
    test_refs()
    test_paths()
    test_graph()
    audit()
    electroweak()
    anomaly_and_three()
    short_range()
    shell()
    print('\nPassed',checked,'numerical comparisons. These verify identities, not physical postulates.')

