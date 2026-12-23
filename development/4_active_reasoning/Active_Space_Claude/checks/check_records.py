"""Finite audits of the records edition. These checks do not replace proofs."""
import numpy as np
from pathlib import Path
import pandas as pd
from score import table,ratio
rng=np.random.default_rng(20261221)
def eq(a,b,eps=2e-10):
    np.testing.assert_allclose(a,b,atol=eps,rtol=eps)
def boost(z,t):
    a=np.tanh(t)
    return np.array([z[0]-a,z[1]/np.cosh(t)])/(1-a*z[0])
e1,e2=np.eye(2)
t=np.arctanh(1/np.sqrt(2))
eq(boost(e1,t),e1); eq(boost(-e1,t),-e1)
eq(boost(e2,t)@boost(-e2,t),0)
for i in range(256):
    z=rng.normal(size=2)+1j*rng.normal(size=2);z/=np.linalg.norm(z)
    a,b=rng.uniform(-1.2,1.2,2)
    eq(boost(boost(z,a),b),boost(z,a+b))
    eq(-boost(-z,a),boost(z,-a))
    eq(np.linalg.norm(boost(z,t)),1)
    eq(-boost(-boost(z,t),-t),boost(z,2*t))
    assert np.linalg.norm(boost(z,t)+boost(-z,t))>1e-9
    assert np.linalg.norm(boost(z,32)+e1)<1e-9
    u,v=z
    def F(x,y):
        if x==y==0:return 0
        return (x+y)*(1+abs(x*y)/(abs(x)**2+abs(y)**2))
    eq(F(.7*u,.7*v),.7*F(u,v))
    eq(F(u,-u),0);eq(F(u,0),u)
    assert abs(F(1,1)-2)>.9
    # derivative-compatible quadratic device with defect a(1-a)|u|^2
    eq(abs((.7*u+.7*v+.49*u*u)-.7*(u+v+u*u)),.7*.3*abs(u)**2)
P=np.diag([1.,0.])
W=np.array([[.5,0],[.5,0],[1/np.sqrt(2),0],[0,1]])
eq(W.T@W,np.eye(2));eq(W.T@np.diag([1,1,1,0])@W,P)
assert not np.allclose(P,P[::-1,::-1])
print('I: boost product, calibration, counterexample, terminal weights passed')
for i in range(256):
    Q,_=np.linalg.qr(rng.normal(size=(3,3)))
    B=.36*Q@Q.T;C=3.
    H=C*np.eye(3)-B
    G=1/(4*np.pi*(C-.36))
    l=rng.uniform(.1,10)
    K=H/l**2
    rho=np.trace(K)/2
    T=K-rho*np.eye(3)
    eq(8*np.pi*G*rho,3/l**2);eq(8*np.pi*G*T,-np.eye(3)/l**2)
    A=rng.normal(size=(4,3))
    K=A@A.T
    g=np.diag([-1.,1.,1.,1.])
    h=rng.normal(size=(4,4));h=(h+h.T)/2
    def lag(invg):return -.5*np.trace(invg@K)/np.sqrt(-np.linalg.det(invg))
    dt=1e-5
    eq((lag(g+dt*h)-lag(g-dt*h))/(2*dt),-.5*np.sum(h*(K-.5*g*np.trace(g@K))),1e-7)
    V=rng.uniform(.5,2.)
    eq(np.sqrt(V**(-2)*(l*V)**6)/(l*V)**2,l)
    # F(Y)=Y + (Y-Y0)^2 has the desired tangent at Y0 but fails on a nonconstant V.
    y0=3/(2*l*l)
    assert np.ptp(1+2*(y0/np.array([1,1.1])**2-y0))>0
print('II: balanced stress, metric finite difference, static map and nonlinear obstruction passed')
J=np.array([[0,0,0,-1],[0,0,-1,0],[0,1,0,0],[1,0,0,0.]])
for i in range(256):
    x,y=rng.uniform(-3,3,2);v=np.array([1.,x,y,0.]); c=1/np.linalg.norm(v)
    z=c*v; D=c*(np.eye(4)-np.outer(z,z))[:,1:3]
    s=rng.uniform(-1,1)
    for r in (s,0,1):
        H=np.eye(4)-r*r*np.outer(J@z,J@z)
        eq(np.sqrt(np.linalg.det(D.T@H@D)),c**3*np.sqrt(1-r*r*(1-c*c)))
    # tilted phase direction, direct harmonic projection
    a=rng.uniform(-.95,.95);r=np.sqrt(1-c*c);phi=np.arange(64)*np.pi/32
    R=np.eye(4);b=np.sqrt(1-a*a);R[np.ix_([1,3],[1,3])]=[[a,-b],[b,a]]
    Jt=R@J@R.T
    Z=np.array([c*np.ones_like(phi),r*np.cos(phi),r*np.sin(phi),np.zeros_like(phi)])
    val=1-s*s+s*s*(Jt@Z)[3]**2
    f=np.fft.rfft(val)/32
    assert np.max(abs(f[3:]))<1e-12
    eq(abs(f[1])*r/c,abs(f[2])*4*abs(a)/b)
    u=rng.normal(size=40)
    for d in [1,2]:
        assert 0<=1-np.mean((1+(c*u)**2)**(-d))<=d*c*c*np.mean(u**2)
    w=rng.uniform(.01,1,7);K=rng.normal(size=7);mu=rng.uniform(.1,1,7);M=mu.sum()
    z=w@mu;B=M*((K*w)@mu)/z;ep=.03
    q=mu.copy();q[0]-=ep;q[1]+=ep
    eq(M*((K*w)@q)/(w@q)-B,ep*M*(w[1]*(K[1]-B/M)-w[0]*(K[0]-B/M))/(z+ep*(w[1]-w[0])))
    L=np.array([-3.,5.,-2.])/5
    eq(L@np.array([1.,3.,6.]),0);eq(sum(L),0)
    u,v=rng.normal(size=(2,9));d=u-v
    for y,expect in [(u,.5),(v,-.5)]:
        eq(d@(y-(u+v)/2)/(d@d),expect)
eq([.5**j/(1+.5**j) for j in (0,3,4)],[.5,1/9,1/17])
print('III: area determinants, harmonics, thickness bound, exact ring changes, localized contrast passed')
here=Path(__file__).resolve().parent
r=pd.read_csv(here/'internal_forecasts.csv')
cols=['S_cat','V_cat','R1','emp','arctan','S_recon','V_recon','F3V_recon','F3V_cat']
g=table(r,r,cols)
eq(np.round(np.sqrt(g.sum()/len(r)),2),[20.86,19.08,21.62,20.98,21.11,20.91,19.07,19.47,19.42])
d=g.S_cat-g.V_cat
assert len(g)==132 and len(r)==1079 and (d>0).sum()==63 and d.idxmax()=='F568-V1' and d.idxmin()=='UGC05253'
assert round(d.nlargest(3).sum()/d.sum()*100,1)==70.4
eq(np.round(ratio(g,'V_cat','S_cat'),3),[.915,.800,1.015])
gas=pd.read_csv(here.parent/'short-replay/gas.csv').new_fraction_in_old_half
assert (gas>.75).sum()==106 and round(gas.median(),3)==.865
for bad in [r.iloc[1:],pd.concat([r,r.iloc[:1]]),r.assign(S_cat=np.nan)]:
    try: table(bad,r,cols)
    except ValueError:continue
    raise AssertionError('invalid roster or prediction accepted')
print('III: paired results, gas fraction, roster integrity and missing-prediction tests passed')
