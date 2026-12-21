"""Independent weight-zero calculation with finite disk centre and direct catalogue join."""
import numpy as np,pandas as pd
from scipy.optimize import minimize_scalar
from scipy.stats import spearmanr
from sky import bootstrap
G=4300.917270
a0=3702.813097789641
t=pd.read_csv('TF.csv').set_index('name')
cat=pd.read_csv('catalog.csv').set_index('name')
tab=pd.read_csv('rotation.csv')
results=pd.read_csv('trials_predictions.csv')
d=pd.read_csv('trials.csv')
A=1.2e-10*3.0856775814913673e13
assert len(t)==123
groups=[]
for name,g in tab.groupby('name'):
    if len(g)<9:continue
    c=cat.loc[name];m=G*(1.33*c.HI+.5*c.L)+.2*(g.R*g.bul**2).max()
    b=(g.gas*g.gas.abs()+.5*g.disk*g.disk.abs()+.7*g.bul*g.bul.abs()).values
    groups.append((name,m,b,c.h,g.R.values,g.V.values,g.e.values))
assert len(groups)==132
def one(group,train,mode='TF',check=False):
    n,m,b,h,r,v,e=group;j=len(v)*2//3
    A={'TF':a0*10**train.mean(),'a0':a0,'H':299792.458*.07/(2*np.pi)}[mode]
    ell=(4/np.pi)*np.sqrt(m/A)
    z=np.sqrt(r*r+h*h)/ell
    x=np.arctan(z)
    D=2/np.pi+(1-2*x/np.pi)/(np.sin(x)*np.cos(x))-1/z
    U=np.sqrt(np.maximum(b+(m/ell)*D*(r/(ell*z))**2,0))
    sd=np.log(10)*train.std()/4
    w=np.sum((U[:j]/e[:j])**2)
    ctr=(np.sum(U[:j]*v[:j]/e[:j]**2)+sd**-2)/(w+sd**-2)
    if check:
        opt=minimize_scalar(lambda s:np.sum(((s*U[:j]-v[:j])/e[:j])**2)+((s-1)/sd)**2)
        np.testing.assert_allclose(opt.x,ctr,atol=1.e-6)
        for k,s in [('smoothhd',1),('smoothhd+s',ctr)]:
            sub=results[(results.name==n)&(results.tag==k)]
            np.testing.assert_allclose(sub[['R','V','forecast']].values,np.stack([r[j:],v[j:],s*U[j:]],axis=1),atol=1e-6)
    return np.array([np.sum((s*U[j:]-v[j:])**2) for s in (1,ctr)])
for mode in ('TF','a0','H'):
    u=np.array([one(q,t.drop(index=q[0],errors='ignore').offset,mode,mode=='TF') for q in groups])
    print(mode,np.sqrt(u.sum(0)/1079))
rng=np.random.default_rng(1729)
scores=[]
for k in range(32):
    sets=np.array_split(rng.permutation(np.union1d([q[0] for q in groups],t.index)),5)
    train={}
    for f in sets:
        w=t.drop(index=f,errors='ignore').offset
        for n in f:train[n]=w
    scores.append(np.sqrt(sum(one(q,train[q[0]]) for q in groups)/1079))
print('fivefold range',np.min(scores,0),np.median(scores,0),np.max(scores,0))
for tag in ('smoothhd','smoothhd+s','empirical','empirical+s'):
    q=d[d.tag==tag]
    print(tag,'gas < half, >= half',*[np.sqrt(y.testsse.sum()/y.nt.sum()) for y in [q[q.gas<.5],q[q.gas>=.5]]],'scale 5/50/95',np.percentile(q.scale,[5,50,95]))
bootstrap(d,'testsse','smoothhd+s','core0+s')
print('All matched forecasts and fitted scales passed.')

