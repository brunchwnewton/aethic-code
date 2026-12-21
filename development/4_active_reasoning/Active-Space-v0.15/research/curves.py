"""SPARC experiment, Part I. Units kpc, km/s, 10^9 solar masses."""
from pathlib import Path
import numpy as np,pandas as pd
from numpy import sqrt,log,exp,pi
from scipy.optimize import minimize_scalar,least_squares,nnls
from scipy.special import ive,kve
from scipy.interpolate import RectBivariateSpline as RBS,CubicSpline
from scipy.stats import spearmanr
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1)
data=pd.read_csv('rotation.csv')
cat=pd.read_csv('catalog.csv').set_index('name')
assert (len(data),len(cat),data.name.nunique())==(3391,175,175) and all(data.D==data.name.map(cat.D))
assert (data.e>0).all() and (data.R>0).all()
pilot='DDO154 IC2574 NGC6503 NGC2403 NGC3198 NGC7814 NGC2841 UGC02885'.split()
S=np.load('grid.npz'); lK,lX=map(log,(S['K'],S['X']))
F=[RBS(lK,lX,u-v) for u,v in zip(*S['t'])]
C=[CubicSpline(lK,z) for z in S['C']]
G=4300.917270; a0=1.2e-10*3.0856775814913673e13
def hscale(h):return 299792.458*h/1000
def pos(a):return np.maximum(a,0.)
def point_rem(t):
    return (5+9*t*t)*t/(sqrt(1+t*t)*(1+3*t*t+sqrt(1+t*t)))
def gasfit(r,v,m):
    def score(z):
        h=exp(z);y=r/(2*h)
        return ((2*G*m/h*y*y*(ive(0,y)*kve(0,y)-ive(1,y)*kve(1,y))-v)**2).sum()
    return exp(scan(score,log(.05*r[-1]),log(5*r[-1]),41))
def scan(f,lo,hi,n=61):
    z=np.linspace(lo,hi,n);v=np.array([f(t) for t in z]);j=v.argmin()
    opt=minimize_scalar(f,bounds=[z[max(0,j-1)],z[min(n-1,j+1)]],method='bounded',options=dict(xatol=1.e-8))
    return opt.x if v[j]>opt.fun else z[j]
def inputs(n,g):
    m=cat.loc[n];r,V,e,g,d,b,sd,sb=g[['R','V','e','gas','disk','bul','sd','sb']].to_numpy().T
    assert (np.diff(r)>0).all()
    lb=max(r*b**2)/G
    M=np.array([1.33*m.HI,.5*(m.L-lb),.7*lb])
    B=np.array([g*abs(g),.5*d*abs(d),.7*b*abs(b)])
    h=np.array([gasfit(r,B[0],M[0]),m.h])
    return dict(n=n,cat=m,r=r,v=V,e=e,sd=sd,sb=sb,b=B.sum(0),B=B,M=M,h=h,ell=3*sqrt(G*M.sum()/a0),keep=m.Q<=2 and m.i>=30)
def galaxies():return [inputs(n,g) for n,g in data.groupby('name',sort=False)]
def rem(g,L,family=0,scales=None):
    r=g['r'];L=np.asarray(L);x=r/L[...,None];lk=log(L[...,None]/g['h'])
    # caller stays within the interpolation range
    assert log(x).min()>lX[0] and log(x).max()<lX[-1] and lk.min()>lK[0] and lk.max()<lK[-1],(g['n'],x.min(),x.max(),lk.min(),lk.max())
    z=F[family].ev(lk[...,None],log(x)[...,None,:])
    z=np.concatenate([z,point_rem(x)[...,None,:]],axis=-2)
    c=np.concatenate([C[family](lk),np.full(L.shape+(1,),3.)],axis=-1)
    return z*G/L[...,None,None]*g['M'][:,None],c*g['M']
def u0(g,f=1.,family=0):
    z,c=rem(g,f*g['ell'],family);amp=3*np.asarray(f)*g['M'].sum()/c.sum(-1)
    return sqrt(pos((g['b']+z.sum(-2))*amp[...,None]))
def chi(g,v,idx=slice(None)):
    return (((v-g['v'])/g['e'])[...,idx]**2).sum(-1)
def amplitude(g,v,idx):
    w=g['e'][idx]**-2
    return np.sum((w*g['v'][idx])*v[...,idx],axis=-1)/np.maximum((w*v[...,idx]**2).sum(-1),1.e-20)
def free(g,idx,kind='sin'):
    r,h=g['r'],g['h'];lo=max(r[-1]/150,2.7*h[1]);hi=min(900*min(h),4500*r[0])
    if kind=='free':lo=max(r[-1]/150,.0021*max(h))
    def model(x):
        a=exp(x)
        z,c=rem(g,a,int(kind=='tan'))
        v=sqrt(pos(g['b']+z.sum(0)))
        s=amplitude(g,v,idx)
        return v*s,s**2
    t=scan(lambda x:chi(g,model(x)[0],idx),log(lo),log(hi))
    v,B=model(t)
    return v,exp(t),B
def halo(g,idx,model):
    r=g['r']
    def result(x):
        y=r/exp(x)
        f=(np.log1p(y)-y/(1+y))/y if model=='NFW' else 1-np.arctan(y)/y
        f/=f[-1]
        lo=0.;hi=1e6
        # convex in squared circular amplitude wherever all radicands are positive
        def m(t):return sqrt(pos(g['b']+f*t))
        p=minimize_scalar(lambda t:chi(g,m(t),idx),bounds=[lo,hi],method='bounded')
        best=p.x if p.fun<chi(g,m(0),idx) else 0
        return m(best),best
    z=scan(lambda x:chi(g,result(x)[0],idx),log(r[0]/100),log(r[-1]*1e3),39)
    v,a=result(z)
    return v,exp(z),a
def fixed(g):
    return {'Newton':sqrt(pos(g['b'])),'U0':u0(g)}
def fit(g,key,idx):
    if key=='Scale':
        v=sqrt(pos(g['b']));s=amplitude(g,v,idx);return v*s,0,s*s
    if key in ['NFW','ISO']:return halo(g,idx,key)
    return free(g,idx,key)
def run():
    result=[];rs=[];src=[]
    for i,g in enumerate(galaxies()):
        m=g['cat'];n=g['n'];M=g['M'];r,v=g['r'],g['v'];N=len(r)
        ok=N>=9
        src.append([n,*M,M.sum(),*g['h'],g['ell'],g['keep'],m.Q,m.i,m.D,m.method,N])
        full=slice(None);t=(2*N)//3
        z=data[data.name==n].copy();z['test']=ok&(np.arange(N)>=t)
        for tag,v0 in list(fixed(g).items())+[(k,None) for k in ['Scale','sin','tan','free','NFW','ISO']]:
            w,a,b=(v0,0.,0.) if v0 is not None else fit(g,tag,full)
            y=(v0 if v0 is not None else fit(g,tag,slice(t))[0]) if ok else np.zeros_like(w)
            z[tag]=w;z['cv_'+tag]=np.where(z['test'],y,np.nan)
            result.append([n,tag,N,chi(g,w),np.sum((v-w)**2),np.mean(abs(v-w)),a,b,N-t if ok else 0,chi(g,y,slice(t,None)) if ok else np.nan,np.sum((v[t:]-y[t:])**2) if ok else np.nan])
        rs.append(z)
    pd.DataFrame(src,columns='name gas star bulge M hg hd ell keep Q inc dist method N'.split()).to_csv('sources.csv',index=False)
    pd.concat(rs).to_csv('predictions.csv',index=False,float_format='%.10g')
    res=pd.DataFrame(result,columns='name tag N chi sse mae length amp nt test testsse'.split());res.to_csv('fits.csv',index=False)
    for a in [res[res.name.isin(pilot)],res]:
        print(a.groupby('tag')[['chi','sse','test','testsse']].sum().round(1))
    print(res[(res.name.isin(pilot))&(res.tag=='sin')].assign(red=lambda s:s.chi/(s.N-2))[['name','length','amp','red']])
if __name__=='__main__':run()

