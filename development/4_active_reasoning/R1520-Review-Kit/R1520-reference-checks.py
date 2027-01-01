"""Review of R1519 + R1520, independent of the authors' programs.
Python 3 with NumPy, SciPy and Matplotlib. Run from a writable directory.
Outputs a graphic and numerical diagnostics. No uploads or downloads.
"""
import math
from pathlib import Path
import numpy as np
from numpy import log, log1p, sqrt, tanh, cosh, exp
from scipy.integrate import quad
from scipy.special import gammaln, poch, hyp2f1
from scipy.optimize import brentq, minimize_scalar
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def verify(a,b,tol=2e-9):
    np.testing.assert_allclose(a,b,atol=tol,rtol=tol)

def integ(f):
    return quad(f,0,1,epsabs=2e-13,epsrel=5e-13,limit=200)[0]

# Background coefficient h(v): integral of g(tv) over t in [0,1].
def g(y):return log1p((y+sqrt(1+6*y+y*y)-1)/2)
def gp(y):
    s=sqrt(1+6*y+y*y)
    return (1+(3+y)/s)/(1+y+s)
def h(v):return integ(lambda t:g(t*v))
def dh(v):return integ(lambda t:t*gp(t*v))
def C(r,s):
    return 2*log(cosh(r))-(1-s)*h(tanh(r)**2)
def obj(r,w,s,a):
    return (1-w)*C(r,s)-w*(2*a*r+(1-a)*log(cosh(4*r))/2)
def opt(w,s,a):
    # a is the sign-resolving fraction for the distinguished source.
    assert 0<=w<.5 and 0<=s<=1 and 0<=a<=1
    if w==0 or (a==0 and 4*w<=s*(1-w)):return 0.
    def eq(t):
        v=t*t
        return (1-w)*(1-(1-s)*(1-v)*dh(v))-w*(a/t+(1-a)*4*(1+v)/(1+6*v+v*v))
    return np.arctanh(brentq(eq,1e-14,1,xtol=5e-16))
def loss(w):
    return (1-2*w)*log1p(-2*w)-2*(1-w)*log1p(-w)
def node(w,R):
    return (R-np.arcsinh((1-2*w)*np.sinh(R)))/2

# Test the averaged logarithm by integrating the two actual densities.
nodes,weights=np.polynomial.legendre.leggauss(80)
z=sqrt((1+nodes[:,None])/2)*np.exp(1j*np.arange(400)*2*np.pi/400)
for r in (.06,.3,.7,1.22):
    t=tanh(r)
    p=(1-t*t)**2/abs(1-t*z)**4
    q=(1-t*t)**2/abs(1+t*z)**4
    for s in (0,.3,1):
        raw=-.25*weights@(s*log(p)+(1-s)*log((p+q)/2)).mean(axis=1)
        verify(raw,C(r,s))
print("Integrated lift and pooled likelihoods agree with radial formulas.")
for w in (.002,.05,.15,.24,.41,.48):
    for s in (0,.25,.8,1):
        for a in (0,.5,1):
            x=opt(w,s,a)
            b=minimize_scalar(lambda r:obj(r,w,s,a),bounds=(0,6),method='bounded',options={'xatol':1e-11})
            verify(obj(x,w,s,a),b.fun,1e-11)
    verify(opt(w,1,1),-log1p(-2*w)/2)
    verify(-obj(opt(w,1,1),w,1,1),loss(w))
print("Independent bounded minimizations and R1520 specialization verified.")
print("w      sign fractions (background, probe)   rho*      cost reduction")
for w in (.001,.01,.1,.3):
    for s,a in ((1,1),(0,1),(0,0),(1,0)):
        r=opt(w,s,a)
        print(f"{w:.3f}             ({s},{a})                {r:.9f}   {-obj(r,w,s,a):.10g}")
w=1.e-7
verify(opt(w,0,1)/(3*w/11)**(1/3),1,.0001)
verify(opt(w,0,0)/sqrt(12*w/11),1,.0001)
verify(opt(.2,1,0),0)
assert opt(.201,1,0)>0
print("Small-share powers verified. With a fully signed background and unsigned probe the split is at w=.2.")
for R in (.2,1,4,9):
    for w in (.04,.2,.47,.5,.65,.97):
        x=node(w,R)
        v,u=tanh(R-x),tanh(x)
        verify((1-w)*u,w*v)
        verify((1-u*v)/(1+u*v),sqrt(1-4*w*(1-w)*tanh(R)**2))
print("Finite-node positions and Hessian ratio verified.")

# Independent integration in q=|z1|², angular average by Euler-transformed series.
# E z1^m |z1|^(2j), unnormalized. k positive integer in the test.
def raw(B,k,m=0,j=0):
    P=B+k
    return (np.pi**2/(P-2)*poch(k,m)/math.factorial(m)
        *integ(lambda q:(1-q)**(B-k-1)*q**(m+j)*hyp2f1(1+m-k,1-k,1+m,q)))
def lZ(B,k):return 2*log(np.pi)+gammaln(B+k-2)+gammaln(B-k)-2*gammaln(B)
for B,k in ((3,1),(3,2),(7,4),(15,3),(20,10)):
    norm=raw(B,k)
    verify(log(norm),lZ(B,k))
    for m in range(6):verify(raw(B,k,m)/norm,poch(k,m)/poch(B,m))
    mu=raw(B,k,1)/norm
    rad=raw(B,k,0,1)/norm
    z2=raw(B,k,2)/norm
    varx=(rad+z2)/2-mu**2
    vary=(rad-z2)/2
    verify((1-rad)/(B+k-1),(B-k)/B**2)
    verify(varx+vary,(B-k)/B**2)
    verify(vary/varx,(B+1-k)/(B+1+k))
    print(f"B={B}, k={k}, mean={mu:.7f}, Var(phase)/Var(radial)={vary/varx:.7f}")
for w in (.1,.3,.45):
    P=100000.
    val=lZ(P*(1-w),P*w)-lZ(P,0)-P*loss(w)
    verify(val,log((1-w)/sqrt(1-2*w)),1e-5)
print("Reference moments and large-weight determinant factor verified.")
# Distinct weights in the same shell, using the G-weighted angular moments.
for A0,A1,B1,n,target in [(2,6,-2,8,5/28),(3,15,-5,18,67/378)]:
    ratio=(A0**2+2*A0*A1/5+A1**2*11/35+B1**2*24/35)/(2*n**2)
    verify(ratio,target)
print("The equal-weight and energy-weighted exchange observables differ at D=1.")

# Check pooled vs resolved stationarity away from the probe axis.
rng=np.random.default_rng(1520)
for r in (.1,.6,1.3):
    zz=(rng.uniform(size=6000)**.5)*np.exp(2j*np.pi*rng.uniform(size=6000))
    p=abs(cosh(r)-np.sinh(r)*zz)**-4
    q=abs(cosh(r)+np.sinh(r)*zz)**-4
    assert np.max((p+q)/2)<=cosh(4*r) and np.max(p)<=exp(4*r)
print("Off-axis checks passed.")

def frame(ax):
    ax.spines[['top','right','left']].set_visible(False)
    ax.spines['bottom'].set_color('#9ba7ae')
    ax.tick_params(length=0,labelcolor='#314453',pad=7)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#dfe5e7')
def title(fig,main,subtitle):
    fig.text(.064,.919,main,fontsize=19,fontweight='bold',color='#132f44')
    fig.text(.064,.857,subtitle,fontsize=11,color='#42586a')
def finish(fig,file):
    fig.savefig(Path(file),dpi=170,facecolor='white')
    plt.close(fig)
colors=['#143e67','#b54726','#168274','#86529c']
fig,axs=plt.subplots(1,2,figsize=(12,6.1))
fig.subplots_adjust(left=.085,right=.967,bottom=.21,top=.73,wspace=.26)
title(fig,'How far does one record move the reference?',
    'A uniform background on the lift sphere. The two calculations vary different features of the observation.')
ax=axs[0];frame(ax)
for R,col in zip([np.inf,4,2,1],colors):
    ww=np.linspace(0,.4994 if np.isinf(R) else .82,360)
    rr=-log1p(-2*ww)/2 if np.isinf(R) else node(ww,R)
    ax.plot(ww,rr,color=col,lw=2.5,label='Sharp lift' if np.isinf(R) else f'Finite R = {R}')
ax.axvline(.5,color='#88949d',lw=1,ls='--')
ax.set(xlim=(0,.82),ylim=(0,4.2),xlabel='Node weight share w',ylabel='Distance of selected reference')
ax.set_title('A   Width of the node',loc='left',fontweight='bold',pad=14)
ax.legend(frameon=False,fontsize=9,loc='upper left')
ax=axs[1];frame(ax)
for (s,a),col in zip([(1,1),(0,1),(0,0),(1,0)],colors):
    ww=np.unique(np.r_[np.linspace(.000001,.4,311),.2])
    rr=[opt(w,s,a) for w in ww]
    ax.plot(ww,rr,color=col,lw=2.4,label=('Lift' if s else 'Place')+' / '+('lift' if a else 'place'))
ax.set(xlim=(0,.403),ylim=(-.01,1.22),xlabel='Node weight share w',ylabel='Distance of selected reference')
ax.set_title('B   Sign retained or forgotten',loc='left',fontweight='bold',pad=14)
ax.legend(title='Background / node',frameon=False,fontsize=9,title_fontsize=9,loc='upper left')
fig.text(.064,.043,'A uses finite reference overlaps. In B, “place” pools the two signs as probabilities at a fixed observer. Both axes are dimensionless.',fontsize=10,color='#42586a')
finish(fig,'R1520-response.png')
print("Plot written.")

# A physical-length diagnostic for the massless matched closure.
# The reference difference is measured by the least RMS chord over U(2).
for t in (.06,.3,.66,.8):
    zt=(z-t)/(1-t*z)
    # z2* z2' is independent of the phase of the second coordinate.
    corr1=weights@(z.conj()*zt).mean(axis=1)/2
    corr2=weights@((1-abs(z)**2)*sqrt(1-t*t)/(1-t*z)).mean(axis=1)/2
    verify(corr1,(1-t*t)/2)
    verify(corr2,sqrt(1-t*t)/2)
print('W, n, E[delta_chord^2] in Planck units, equal-weight x_n when specified')
for D in (0,1,2,3,20):
    n=(D+1)*(D+2)*(D+3)//3
    W=3*n*(D+2)//4
    v=1+2/W-(W-2)*(W-1)/((W-1.5)*(W-.5))
    if W<500:
        verify(v,integ(lambda x:(2-(1-x)-sqrt(1-x))*(W-1)*(W-2)*x*(1-x)**(W-3)))
    print(W,n,8*W*v/(3*np.pi), {2:.5,8:5/28,20:5381/57750}.get(n,'-'))
print('Limiting ratio to Planck length squared',8/np.pi)
verify(8*W*v/(3*np.pi),8/np.pi,.0001)
print("All checks passed.")
