"""Independent tests of K3 spatial moments, the thermal identity and the bend cost."""
import numpy as np
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(152390)
err={}
def check(name,x,tol=2.e-10):
    e=float(np.max(np.abs(x)))
    if not e<tol: raise AssertionError((name,e,tol))
    err[name]=max(e,err.get(name,0))
# Haar on S3 induces d^2z/pi on the complex unit disk.
x,w=leggauss(120)
z=np.sqrt((1+x[:,None])/2)*np.exp(2j*np.pi*np.arange(512)/512)
mean=lambda f: (w/2)@np.mean(f,axis=1)
for r in [.08,.4,.6,.85]:
    energy=(2+r*r)/(1-r*r)
    d=np.arange(500,dtype=float)
    P=(1-r*r)**3*(d+1)*(d+2)*r**(2*d)/2
    check("K3 level weights", P.sum()-1)
    check("K3 mean energy", P@(d+2)-energy)
    rho=2*(1-r*r)**3/abs(1-r*z)**6
    for h in [0,1,2,3,4]:
        check("coherent integrated moment",mean(rho*z**h)-r**h*(energy+h))
        check("even chart moments",mean((rho+2*(1-r*r)**3/abs(1+r*z)**6)/2*z**h)-r**h*(energy+h)*(h%2==0))
        check("series coefficient", P@(d+h+2)*r**h-r**h*(energy+h))
    # two unresolved markers: even vs odd shell. Real inner product c.
    for c in [0.,.25,.72,1.]:
        R=(1+c)/2*rho+(1-c)/2*2*(1-r*r)**3/abs(1+r*z)**6
        check("marker dipole",mean(R*z)-c*r*(energy+1))
        check("marker even moment",mean(R*z**2)-r*r*(energy+2))
        check("marker length link",abs(mean(R*z)/(r*(energy+1)))**2+(np.sqrt(1-c*c))**2-1)
for q in [.07,.32,.72]:
    d=np.arange(600,dtype=float)
    # random unit markers with overlaps between neighbors
    u=rng.normal(size=(601,9))+1j*rng.normal(size=(601,9))
    u/=np.linalg.norm(u,axis=1)[:,None]
    b=abs(np.sum(u[:-1].conj()*u[1:],axis=1))**2
    defects=(d+2)*(4-(d+4)*b+d*np.r_[0,b[:-1]])
    trace=np.sum(q**(d+2)*(d+1)*(d+3)*defects)
    weighted=(1-q)*np.sum(q**(d+2)*(d+1)*(d+2)*(d+3)*(d+4)*(1-b))
    check("thermal constraint",trace-weighted)
# Unit round leaf in polar plane, time coordinate t. A at pole.
# chi=0.4t+0.12t(1-t), phi=0.6t. Integrate the two costs separately.
def rates(t):
    chi=.4*t+.12*t*(1-t)
    chidot=.52-.24*t
    dtau=np.sqrt(1-chidot**2-.36*np.sin(chi)**2)
    tau_radial=np.sqrt(t*t-chi**2)
    cosh=(t-chi*chidot)/(tau_radial*dtau)
    return dtau, (cosh-1)*dtau
proper=quad(lambda t:rates(t)[0],0,1)[0]
cost=quad(lambda t:rates(t)[1],0,1)[0]
check("curved bend identity",np.sqrt(1-.4**2)-proper-cost)
print("curved direct, route, excess",np.sqrt(1-.4**2),proper,cost)
for k,v in err.items(): print(k, f"{v:.3g}")
print("PASS",len(err),"groups")

