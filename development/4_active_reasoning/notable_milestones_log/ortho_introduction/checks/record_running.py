"""Scale diagnostics for the conditional two-slot model. Python + NumPy + SciPy.
Historical MSbar benchmark, based on Buttazzo et al. arXiv:1307.3536, section 3
and Appendix B. No thresholds or higher-dimensional terms. A top-only Yukawa
approximation. Use d/d log(mu), not d/d log(mu^2), and gY, not sqrt(5/3) gY.
All scales are GeV. This is a test of boundary conditions, not a precision fit.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar
START=173.34
REFERENCE=np.array([.35830,.64779,1.1666,.93690,.12604])
MAX=2.e4
Q=1/(16*np.pi**2)
def beta(log_scale,pars,loops=2):
    gy,gw,gs,y,lam=pars
    Y,W,S,T=gy**2,gw**2,gs**2,y**2
    b1=np.array([(41/6)*gy*Y,(-19/6)*gw*W,-7*gs*S,
              y*(9/2*T-17/12*Y-9/4*W-8*S),
              24*lam**2+(12*T-9*W-3*Y)*lam-6*T**2+3/8*(2*W**2+(Y+W)**2)])
    if loops==1:return Q*b1
    assert loops==2
    # Eqns of Appendix B. Use X=g1^2 (GUT normalization) within B.2, B.4.
    X=5*Y/3
    b2=np.array([gy**3*(199/18*Y+9/2*W+44/3*S-17/6*T),
                 gw**3*(3/2*Y+35/6*W+12*S-3/2*T),
                 gs**3*(11/6*Y+9/2*W-26*S-2*T),
                 y*(T*(-12*T-12*lam+36*S+225/16*W+393/80*X)
                    +6*lam**2-108*S**2-23/4*W**2+1187/600*X**2
                    +9*S*W+19/15*S*X-9/20*W*X),
                 2*(lam**2*(-156*lam-72*T+54*W+54/5*X)
                    +lam*T*(-3/2*T+40*S+45/4*W+17/4*X)
                    +lam*(-73/16*W**2+1887/400*X**2+117/40*W*X)
                    +T**2*(15*T-16*S-4/5*X)
                    +T*(-9/8*W**2-171/200*X**2+63/20*W*X)
                    +305/32*W**3-3411/4000*X**3-289/160*W**2*X-1677/800*W*X**2)])
    return Q*(b1+Q*b2)
def runner(loops=2,y0=REFERENCE):
    sol=solve_ivp(beta,[0,np.log(MAX/START)],y0,args=(loops,),method="DOP853",
                  dense_output=True,rtol=3e-13,atol=1e-14)
    assert sol.success
    def at(mu):
        assert START*.999999<=mu<=1.000001*MAX
        return sol.sol(np.log(mu/START))
    return at
def weak(y):
    return y[0]**2/(y[0]**2+y[1]**2)
def quarter(at):
    return brentq(lambda mu:weak(at(mu))-.25,START,MAX)
def boundary(y,d=1,angle=True):
    s=weak(y)
    k=12*(4*s-1)/(d*(1-2*s))
    if k<0 and k>-1.e-10:k=0.
    assert k>=0
    l=k/(2+k)
    p=(1+np.sqrt(1-s))/2 if angle else 1.
    lam0=(y[0]**2+y[1]**2)*p/8
    return k,l,lam0
def match(at,d=1,angle=True,ratio=1.):
    def fn(mu):
        y=at(mu)
        k,_,lam0=boundary(y,d,angle)
        return y[-1]-(1+ratio*k/(2+ratio*k))*lam0
    mu=brentq(fn,quarter(at),MAX)
    y=at(mu)
    k,_,lam0=boundary(y,d,angle)
    np.testing.assert_allclose(fn(mu),0,atol=2.e-12)
    np.testing.assert_allclose((12+d*k)/(48+2*d*k),weak(y))
    return mu,k,ratio*k/(2+ratio*k),weak(y),y[-1]
def table():
    for loops in (1,2):
        at=runner(loops)
        m=quarter(at)
        y=at(m)
        _,_,lam0=boundary(y)
        print(loops,'loop gauge quarter (GeV)',m,'couplings',y)
        print('curvature targets free,locked',lam0,2*lam0,'required L',y[-1]/lam0-1)
        print('potential coefficient free,locked',lam0*2/(1+np.sqrt(.75)),4*lam0/(1+np.sqrt(.75)))
        print("Required L for coefficient",y[-1]/((y[0]**2+y[1]**2)/8)-1)
        print("Equal trace quartic, required neutral weight for coefficient",y[1]**2/4,y[1]**2/y[-1]-3)
        assert lam0<y[-1]<y[1]**2/4<2*lam0
        if loops==1:
            l0=1/REFERENCE[0]**2-3/REFERENCE[1]**2
            np.testing.assert_allclose(START*np.exp(8*np.pi**2*l0/(41/6+3*19/6)),m,rtol=1.e-10)
        for d in (1,6):
            for angle in (True,False):
                print('  d',d,'angle',angle,match(at,d,angle))
        for ratio in (.5,1.,2.):
            print('  scalar weight factor',ratio,match(at,ratio=ratio))
    print("One-parameter family at a common tree scale")
    for d in [1,6]:
        def ratio2(x):
            s=(12+d*x)/(48+2*d*x)
            return (1+x/(2+x))*(1+np.sqrt(1-s))/2
        peak=minimize_scalar(lambda l:-ratio2(np.exp(l)),bounds=(-15.,20.),method='bounded')
        print(d,'maximum squared ratio',-peak.fun,'at',np.exp(peak.x),'mass',91.1876*np.sqrt(-peak.fun))
    print("Perturb starting data without refitting")
    for dy,dl in [(0,.001),(0,-.001),(.005,0),(-.005,0)]:
        at=runner(2,REFERENCE+np.array([0,0,0,dy,dl]))
        print('Delta yt',dy,'Delta lambda',dl,match(at))
if __name__=='__main__':
    table()

