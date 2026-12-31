"""Run with Python 3 and NumPy. Fixed seed. No external data."""
import math, itertools
import numpy as np
from numpy.linalg import norm
rng=np.random.default_rng(1128)
count=0
def test(v):
    global count
    if not v:
        raise AssertionError(count+1)
    count+=1
def close(a,b,tol=3e-10):
    test(norm(np.asarray(a)-np.asarray(b))<tol*(1+norm(np.asarray(b))))
def rand(*shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)
def unit(u):
    return u/norm(u)
def adj(X):
    return X.conj().T
def creation(n,i):
    C=np.zeros((2**n,2**n))
    for a in range(2**n):
        if not (a>>i)&1:
            C[a+2**i,a]=(-1)**bin(a%(2**i)).count("1")
    return C
n=5
creators=[creation(n,i) for i in range(n)]
def wedge(z):
    return sum(a*b for a,b in zip(z,creators))
def cliff(z):
    Z=wedge(z)
    return Z+adj(Z)
vac=np.eye(2**n)[:,0]
def ew(W):
    return np.stack([vac,wedge(W[:,0])@wedge(W[:,1])@vac],axis=1)
def target(h):
    return np.stack([h,[-np.conj(h[1]),np.conj(h[0])]],axis=1)
def jet(b,d):
    out=[]
    der=[]
    for u in np.eye(len(b)):
        a=np.vdot(b,u)
        da=np.vdot(d,u)
        out.append(np.r_[a,np.kron(u,b)+np.kron(b,u)-a*np.kron(b,b)])
        der.append(np.r_[da,np.kron(u,d)+np.kron(d,u)-da*np.kron(b,b)
                             -a*(np.kron(d,b)+np.kron(b,d))])
    return np.stack(out,axis=1)/np.sqrt(2),np.stack(der,axis=1)/np.sqrt(2)
for i in range(8):
    W=np.linalg.qr(rand(n,2))[0]
    b=unit(rand(n))
    Z=rand(n,n)
    dW=(Z-adj(Z))@W
    d=rand(n)
    d=d-b*np.vdot(b,d)
    C=ew(W)
    dC=np.stack([0*vac,(wedge(dW[:,0])@wedge(W[:,1])+wedge(W[:,0])@wedge(dW[:,1]))@vac],axis=1)
    VL=np.stack([wedge(w)@vac for w in W.T],axis=1)
    dL=np.stack([wedge(w)@vac for w in dW.T],axis=1)
    VR=cliff(b)@C
    dR=cliff(b)@dC+cliff(d)@C
    h=adj(W)@b
    u=adj(W)@d
    close(adj(VR)@VR,np.eye(2))
    X=adj(VL)@VR
    close(X,target(h))
    close(adj(X)@X,norm(h)**2*np.eye(2))
    AL=adj(VL)@dL
    AR=adj(VR)@dR
    angle=np.linalg.det(np.stack([h,u],axis=1))
    close(AR,[[0,-angle.conjugate()],[angle,np.trace(AL)+np.vdot(u,h)-np.vdot(h,u)]])
    DX=adj(dL)@VR+adj(VL)@dR+AL@X-X@AR
    BL=dL-VL@AL
    BR=dR-VR@AR
    close(DX,adj(BL)@VR+adj(VL)@BR)
    close(adj(VL)@(np.eye(2**n)-VR@adj(VR))@VL,np.eye(2)-X@adj(X))
    U,dU=jet(b,d)
    close(adj(U)@U,np.eye(n))
    close(adj(U)@dU,np.zeros((n,n)))
    close(adj(U@W)@(dU@W+U@dW),AL)
    close(adj(U@W)[:,0],h/np.sqrt(2))
print("Exterior compression, lost-component identities and moving-marker tests passed")
def link(r,k=1):return np.sqrt(k)*r*(1-r*r)**k
def coeff(r,k=1):
    return np.sqrt(k)*(1-r*r)**k*(1-(2*k+1)*r*r)
def coherent(r,k,N):
    return np.array([math.sqrt(math.comb(j+k-1,j))*r**j*(1-r*r)**(k/2) for j in range(N)])
r=.2
q=(np.sqrt(97)-1)/10
s=(1-r*r)*(1-q*q)/(1-r*q)**2
for k in (1,2,4,7):
    f=coherent(r,k,800)
    g=coherent(q,k,800)
    close((f@g)**2,s**k)
    for z,v in [(r,f),(q,g)]:
        close(v[0]*v[1],link(z,k))
        rho=np.arctanh(z)
        eps=1.e-5
        close((link(np.tanh(rho+eps),k)-link(np.tanh(rho-eps),k))/(2*eps),coeff(z,k),1e-8)
    close(coeff(1/np.sqrt(2*k+1),k),0)
close(link(q),link(r))
close(.8*link(.2)-.2*link(.8),.096)
print("Two radii",r,q,"same mass ratio",link(r))
print("Signed derivatives",coeff(r),coeff(q))
print("Marker overlap, powers 2 and 4",s,s**2,s**4)
W=np.eye(n)[:,:2]
a=link(r)
C=ew(W)
for x in [.1,.3,.9]:
    def right(x):
        b=np.array([a,0,np.sqrt(1-a*a)*np.cos(x),np.sqrt(1-a*a)*np.sin(x),0])
        return cliff(b)@C
    t=a*a+(1-a*a)*np.cos(x)
    close(adj(right(0))@right(x),t*np.eye(2))
    eps=1e-5
    close(adj(right(x))@(right(x+eps)-right(x-eps))/(2*eps),np.zeros((2,2)),1e-9)
    angles=np.array([0,x,.2,1.3])
    G=a*a+(1-a*a)*np.cos(angles[:,None]-angles)
    test(np.linalg.matrix_rank(G-a*a)==2)
    N=100000
    close((a*a+(1-a*a)*np.cos(x/np.sqrt(N)))**N,np.exp(-(1-a*a)*x*x/2),1e-5)
    # Slater determinant with two affected and three spectator orbitals.
    close(np.linalg.det(np.diag([t,t,1.,1.,1.])),t**2)
    close(.5*(1+t**2)-t,.5*(1-t)**2)
g=np.array([coeff(r),coeff(q)])
C=np.outer(g,g)/2
close(C[0,1]**2,C[0,0]*C[1,1])
for J in [-1,.4,1.2]:
    x=np.linspace(-10,10,100001)
    close(np.log(np.sum(np.exp(-x*x-J*x))/np.sum(np.exp(-x*x))),J**2/4)
print("One common response mode, coupling matrix")
print(C)


# Moving-marker alternative. Include a variation of W and h together.
for _ in range(3):
    j=np.linalg.qr(rand(3,2))[0]
    z=rand(3,3)
    dj=(z-adj(z))@j
    h=.32*unit(rand(2))
    dh=rand(2)
    y=j@h
    dy=dj@h+j@dh
    f=np.sqrt(1-4*norm(h)**2)
    df=-4*np.vdot(h,dh).real/f
    v=np.r_[np.sqrt(2)*y,np.sqrt(2)*y.conj(),f]
    dv=np.r_[np.sqrt(2)*dy,np.sqrt(2)*dy.conj(),df]
    W0=np.vstack([j,np.zeros((4,2))])
    dW0=np.vstack([dj,np.zeros((4,2))])
    Z,dZ=jet(v,dv)
    close(np.vdot(v,dv),0)
    W1=Z@W0
    dW1=Z@dW0+dZ@W0
    close(adj(W1)@W1,np.eye(2))
    close(adj(W1)@dW1,adj(j)@dj)
    close(adj(W1)[:,0],h)
    # Generalized mass derivative for a moving complex plane.
    close(adj(dW1)[:,0],dh)
    Y=rand(3,3)
    Y/=1.1*norm(Y)
    eig,V=np.linalg.eigh(np.eye(3)-adj(Y)@Y)
    T=np.vstack([Y,(V*np.sqrt(eig))@adj(V)])
    close(adj(T)@T,np.eye(3))
    close(T[:3,:],Y)
print("Moving-marker completion, derivatives and family isometries passed")
print("All",count,"checks passed")

