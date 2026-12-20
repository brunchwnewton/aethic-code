"""PG v0.11. Standalone checks of Part H. Python 3, NumPy and SciPy.
Run without -O. Local inputs: the supplied derived diagnostics.csv, no network.
"""
from pathlib import Path
import csv, math
import numpy as np
from scipy.optimize import brentq, root
from scipy.integrate import quad
from scipy.stats import spearmanr
if not __debug__:raise RuntimeError("Enable assertions")
rng=np.random.default_rng(20261220)
dot=np.dot; norm=np.linalg.norm
def unit(a):return a/norm(a)
def chk(x,y,t=1e-10):assert np.max(abs(np.asarray(x)-y))<t, (x,y)
def complex2(x):return x[::2]+1j*x[1::2]
def real4(z):return np.array([z[0].real,z[0].imag,z[1].real,z[1].imag])
xx=np.vstack((np.eye(4),-np.eye(4)))
rays=np.array([complex2(x) for x in xx])
def weights(p,y):
    a=np.tile(np.array([p,p,1-p,1-p])/4.,2)*np.exp(xx@y)
    return a/a.sum()
def moved(u):
    # u real4 is the ball coordinate of the chosen line. Inverse transvection to the origin.
    b=complex2(u); r2=np.vdot(b,b).real; g=1/np.sqrt(1-r2)
    j=rays@b.conj()
    return (rays+np.outer(j*g*g/(g+1)-g,b))/(g*(1-j[:,None]))
def mean(u,w):return real4(w@moved(u))
def sel(p,y):
    w=weights(p,y)
    sol=root(lambda u:mean(u,w),np.zeros(4),tol=1e-11)
    assert norm(mean(sol.x,w))<2e-10
    z=moved(sol.x)
    chk(norm(z,axis=1),np.ones(8))
    C=z.T@(w[:,None]*z.conj())
    N=np.array([2*C[1,0].real,2*C[1,0].imag,(C[0,0]-C[1,1]).real])
    return sol.x,N
p=.6
e=np.eye(4)
def rapid(t,p=p):
    def f(r):return p/2*np.tanh(2*r)+(1-p)*np.tanh(r)-p/2*np.sinh(t)
    return brentq(f,-18,18)
def crit(p):return np.arcsinh(2/p-1)
def tt(r,p=p):return np.arcsinh(np.tanh(2*r)+2*(1-p)/p*np.tanh(r))
print('Stationarity / eight shared records. p=',p,'critical t=',crit(p))
for t in [0.,.1,.8,1.4,crit(p)-1e-3,crit(p)-1e-6]:
    r=rapid(t)
    chk(tt(r),t)
    b=e[0]*np.tanh(r)
    w=weights(p,t*e[0]); chk(mean(b,w),np.zeros(4),1e-8)
    Z=1+p/2*(np.cosh(t)-1)
    C=moved(b).T@(w[:,None]*moved(b).conj())
    chk(C[1,1],(1-p)/np.cosh(r)**2/Z)
    print(' t %10.7f   max w %.8f   rho %.6f   g %.6f   D0/L %.6f   normal gap %.7f'%(t,max(w),r,np.exp(r),np.sinh(r),1-2*C[1,1].real))
chk(weights(p,crit(p)*e[0]).max(),.5)
chk(np.exp(-2*r)/(crit(p)-t), p*np.cosh(crit(p))/(4*(1-p)),2e-6)
h=1e-5
resp=np.column_stack([(sel(p,h*x)[0]-sel(p,-h*x)[0])/(2*h) for x in e])
chk(resp,np.diag([p,p,1-p,1-p])/2,1e-9)
print('response at tie',resp.diagonal())
for y in [.02*unit(e[0]+e[2]),.02*unit(e[0]-e[2])]:
    b,n=sel(.50005,y)
    print('near degeneracy. ball displacement %.8f   gap %.8f   normal'%(norm(b),norm(n)),np.round(unit(n),6))
b1,n1=sel(.50005,np.zeros(4))
print('unoriented tilt from the original axis in degrees',np.degrees(np.arccos(abs(dot(unit(n1),unit(n))))))
# Local rank of (n,m) -> (m,b.(n x m)), n=e3,m=(r,0,0), b=e3.
# tangent variables dnx,dny,dmx,dmy, with dmz=-r dnx.
r=.3
J=np.array([[0,0,1,0],[0,0,0,1],[-r,0,0,0],[0,-r,0,0]])
chk(abs(np.linalg.det(J)),r*r)
# Ray tangent compression, transfer of the normal and first and second moments.
def cross(u):return np.cross(u,np.eye(3)).T
def proj(a):return np.eye(3)-np.outer(a,a)
for _ in range(300):
    a,b=unit(rng.normal(size=3)),unit(rng.normal(size=3))
    k=norm(a+b)/2; X=proj(b)@proj(a)
    C=(X-cross(b)@X@cross(a))/2
    chk(C.T@C,k**4*proj(a));chk(C@cross(a),cross(b)@C)
    proj_a=np.array([[1+a[2],a[0]-1j*a[1]],[a[0]+1j*a[1],1-a[2]]])/2
    proj_b=np.array([[1+b[2],b[0]-1j*b[1]],[b[0]+1j*b[1],1-b[2]]])/2
    chk(np.trace(proj_a@proj_b),k*k)
    los=unit(a+b); u=unit(a-b); v=rng.normal(size=3)
    samp=np.array([dot(v,a),dot(v,b)])
    chk(samp.mean(),k*dot(v,los)); chk(samp.var(),(1-k*k)*dot(v,u)**2)
    # CH radial, gnomonic shift and lane leakage
    R=rng.uniform(.01,2.1); c=np.cosh(R); s=np.sinh(R)
    t=np.arcsin(np.tanh(R))
    chk(1/np.cos(t),c);chk(np.tan(t),s)
    A=np.diag([1,1,np.cos(t)]); shift=np.array([0.,0.,np.sin(t)])
    D=A/np.cos(t)+np.outer(shift,shift)/np.cos(t)**2
    chk(D,np.diag([c,c,c*c]))
    F=norm(np.linalg.inv(D).T@a)
    chk(np.linalg.det(D)*F,c*c*np.sqrt(1+(c*c-1)*(1-a[2]**2)))
    # Affine lift z -> ((z1-r)/(1-r*z1), sqrt(1-r^2) z2/(1-r*z1)).
    # Contact factor squared for Jacobian at the pole.
    x=np.tanh(R); chk((1-x*x)/(1-x)**2,c*c+2*c*s+s*s)
    A0=np.array([0.,0.,1.]); B=np.array([s,0,c]); v0=np.array([1.,0,0.])
    inner=lambda a,b:np.dot(a*np.array([1.,1.,-1.]),b)
    chk(inner(B,B),-1);chk(abs(inner(B,A0+v0)),np.exp(-R))
    chk(abs(inner(A0,A0-v0)/inner(B,A0-v0)),np.exp(-R))
    # representative normal widths and central gate
    th=rng.uniform(.01,1.55); eps=.0375; Rg=np.tan(th)
    Hl=eps*(1+Rg**2)/2; Hc=eps*Rg/(2*th)
    chk(Hl/Rg,eps/np.sin(2*th));chk(Hl/Hc,2*th/np.sin(2*th))
    mu=.001; y=np.sin(th)
    V=mu*(1/y+2*y)/(1-2*mu*(1/y-2*y))
    chk(V/(1/y+2*y+2*V*(1/y-2*y)),mu)
print('300 geometry and spectrum trials passed')
for z in [.1,.5,1.,1.5,2.]:
    I=(1+z)*quad(lambda y:1/np.sqrt(.334*(1+y)**3+.666),0,z,epsabs=1e-12)[0]
    ans=[]
    for w in [1,2]:
        r=np.log1p(z)/w
        D=w*(1+z)**2*np.exp(-r)*np.sinh(r)
        chk(D,z*(1+z*w/2))
        ans+=[D,5*np.log10(D/I)]
    print('z %.1f  LCDM %.5f   w1 %.5f %+6.3f mag   w2 %.5f %+6.3f mag'%(z,I,*ans))
print('Single-channel ties at z=.1. p=.60, t=2 sin d')
for power in [1,2]:
    t=tt(np.log1p(.1)/power)
    print(' w',power,'t %.6f  V/V* %.6f  M/M* %.6f'%(t,np.sqrt(1-(t/2)**2),(1-(t/2)**2)**2))
print('Power returned by phase thresholds. eps=.0375, beta near pi/2')
print('normal uncompensated s_max',1/np.cos(.0375/2),'matched center max chi',np.arccos(1-.0375/np.pi))
print('Numerical controls on derived SPARC quantities')
data=list(csv.DictReader((Path(__file__).resolve().parent/'diagnostics.csv').open()))
def vec(k):return np.array([float(r[k] or 'nan') for r in data])
v,m,h=map(vec,['log_V','log_M','log_h'])
assert len(data)==123
chk(vec('log_M_over_h2'),m-2*h)
g=4.30091e-6
chk(vec('log_V4_over_GM_a0'),4*v-m-np.log10(g*1.2e-10*3.085677581491367e13))
chk(vec('log_h_over_V2'),h-2*v)
for use in [v>0,vec('quality')==1,vec('sini')>np.sin(np.pi/3),vec('distance_class')!=1]:
    print('n',use.sum(),'sample deviations dex (M/V^4,h/V^2,M/h^2,L/h^2)',np.round([np.std(a[use],ddof=1) for a in [m-4*v,h-2*v,m-2*h,vec('log_L_over_h2')]],4))
    print('unweighted descriptive slopes M,V and h,V',np.round([np.polyfit(v[use],a[use],1)[0] for a in (m,h)],4))
for name in ['log_V4_over_GM_a0','log_h_over_V2','log_M_over_h2','log_L_over_h2','theta_HI_arcmin','d_min_deg','split_min_kms']:
    x=vec(name); qs=np.nanquantile(x,[.05,.5,.95])
    print(name,len(x[np.isfinite(x)]),np.round(qs,5),'max %.5f'%np.nanmax(x),'factor 90%% %.5f'%(10**(qs[2]-qs[0]) if name.startswith('log') else 0))
print('rank correlations raw offset vs sin i, log D (no nuisance regression)',[round(float(spearmanr(4*v-m,vec(k)).statistic),4) for k in ['sini','log_D']])
print('brightest speed',data[v.argmax()]['galaxy'],10**v.max())
mask=(abs(np.subtract.outer(m,m))<.06)&(abs(np.subtract.outer(v,v))<.025)&np.outer(vec('quality')==1,vec('quality')==1)
j,k=np.unravel_index(np.argmax(np.subtract.outer(h,h)*mask),mask.shape)
for u in (j,k):print(data[u]['galaxy'],np.round(10**np.array([m[u]-9,v[u],h[u]]),5))
print('h ratio %.5f, M/h^2 ratio %.5f'%(10**(h[j]-h[k]),10**((m[k]-2*h[k])-(m[j]-2*h[j]))))
print('Checks finished.')


# Small physical comparisons can retain a large cumulative effect.
d=.1; steps=200; K=np.cos(d)**steps; t=2*np.sin(d)
print('200 paired turns, k, area:',K,K**4,'signed endpoint rapidity',100*(rapid(t)+rapid(-t)))
# Sky patch stationary-response example: eight fixed records; a fixed intensity estimator
# maps each channel's normalized contribution to one of two predefined radii.
for t in [0.,.8,1.4]:
    w=weights(p,t*e[0])
    h=np.array([1,1,4,4]*2)
    print('t, effective radial moment / 2, parent flux',t,w@h,w.sum())
# Local inverse near the quarter turn
eps=.0375;th=np.pi/4
chk(eps/np.sin(2*th),eps);chk(2*th/np.sin(2*th),np.pi/2)
print('All completed.')


# Context example. Gamma prior by rate, indexed families sampled at a typical point.
from scipy.special import gammaincc
A0,B0,c,g,j=2.,1.,2.,1.,1
t0,t1=.035,.065
print('typical-point example: count n, mean A, mean spin one, mean spin two, P(R1<.5) at j=1')
for n in (0,3,8,16):
    a=A0+1+n+j; b=B0+c+g
    v=[np.exp(-l*(l+1)*t0)*(b/(b+l*(l+1)*t1))**a for l in (1,2)]
    prob=gammaincc(a,b*(np.log(2)/2-t0)/t1)
    print(n, round(a/b,4), np.round(v,5), round(prob,5))
    dist=rng.gamma(a,1/b,200000)
    r1=np.exp(-2*(t0+t1*dist));r2=r1**3
    chk(np.array([r1.mean(),r2.mean(),(r1<.5).mean()]), np.array(v+[prob]),.004)
# Two endpoints of different activations at fixed underlying source labels.
for i in range(150):
    B=rng.normal(size=(3,4)); W=rng.random(4); W/=W.sum()
    sig=B@np.diag(W)@B.T
    assert np.linalg.eigvalsh(sig).min()>-1e-11
    assert abs(np.trace(sig)-np.sum(W*np.sum(B**2,axis=0)))<1e-10
print('Context checks finished.')

