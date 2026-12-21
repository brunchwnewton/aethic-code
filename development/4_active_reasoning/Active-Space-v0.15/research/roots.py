"""Direct Law I integration. No empirical acceleration interpolator is used here."""
from sky import *
from scipy.special import roots_legendre
from scipy.interpolate import interp1d
from itertools import combinations
from scipy.optimize import least_squares
U=[[RBS(lK,lX,z) for z in t] for t in S['t']]
def search(g,idx,f,key,kmin=.45):
    # Full search on a two-dimensional grid, then smooth refinement.
    r,v,e=g['r'],g['v'],g['e'];m=g['M'].sum()
    lo=max(r[-1]/150,.25*g['h'][1]);hi=min(500*g['h'][1],4500*r[0])
    tx=np.linspace(log(lo),log(hi),47);ty=np.linspace(log(kmin),log(60),34)
    mod=U[int('image' in key)][f]
    def calc(x,y):
        a=sqrt(pos(mod.ev(y[...,None],log(r)-x[...,None])*G*m/exp(x[...,None])))
        b=amplitude(g,a,idx) if key not in ('mass','massimage') else np.ones_like(x)
        return a*b[...,None],b**2
    u,t=np.meshgrid(tx,ty);j=np.unravel_index(np.argmin(chi(g,calc(u,t)[0],idx)),u.shape)
    p0=np.array([u[j],t[j]])
    res=least_squares(lambda p:((calc(*p)[0]-v)/e)[idx],p0,bounds=([tx[0],ty[0]],[tx[-1],ty[-1]]),max_nfev=150)
    x,y=res.x;speed,ratio=calc(x,y)
    return speed,exp(x),exp(y),exp(y),1.,ratio
def pairsearch(g,idx,f,key,kmin=.45):
    # deterministic seed by coarse grid. Include the single-component optimum.
    fixed='fixed' in key;img='image' in key
    r=g['r'];v=g['v'];err=g['e'];m=g['M'].sum()
    mod=U[int(img)][f]
    lo=max(r[-1]/150,.25*g['h'][1]);hi=min(500*g['h'][1],4500*r[0])
    k=log(np.geomspace(kmin,60,10)); tx=np.linspace(log(lo),log(hi),26)
    base=mod.ev(k[None,:,None],log(r)[None,None,:]-tx[:,None,None])*G*m/exp(tx[:,None,None])
    ii,jj=np.triu_indices(len(k),1)
    W=np.array([.1,.35,.65,.9])
    Z=sqrt(pos(base[:,ii,None,:]*W[None,None,:,None]+base[:,jj,None,:]*(1-W[None,None,:,None])))
    if not fixed:Z=Z*amplitude(g,Z,idx)[...,None]
    score=chi(g,Z,idx)
    i,j,w=np.unravel_index(np.argmin(score),score.shape)
    single=search(g,idx,f,('massimage' if fixed else 'image') if img else ('mass' if fixed else 'free'),kmin)
    u,b=log([single[1],single[2]])
    starts=[[tx[i],k[ii[j]],k[jj[j]],W[w]],[u,b,k[-1] if b<(k[0]+k[-1])/2 else k[0],.98]]
    def calc(p):
        l,a,b,w=p
        z=mod.ev(np.array([a,b])[:,None],log(r)-l)
        s=sqrt(pos(G*m/exp(l)*(w*z[0]+(1-w)*z[1])))
        A=1. if fixed else amplitude(g,s,idx)
        return s*A,A*A
    best=single;val=chi(g,single[0],idx)
    for start in starts:
        bounds=([tx[0],k[0],k[0],0],[tx[-1],k[-1],k[-1],1])
        opt=least_squares(lambda p:((calc(p)[0]-v)/err)[idx],np.clip(start,*bounds),bounds=bounds,max_nfev=120,ftol=1e-8)
        s,q=calc(opt.x);l,a,b,w=opt.x
        if chi(g,s,idx)<val:
            best=(s,exp(l),exp(a),exp(b),w,q) if a<b else (s,exp(l),exp(b),exp(a),1-w,q)
            val=chi(g,s,idx)
    return best


def phot(g,f,L,a,b,w):
    r=g['r'];t=arctan(r/L);mask=(g['sd']>=.1)&(r<=4*g['h'][1])
    if mask.sum()<5:return np.nan
    q=sin(t) if f==0 else np.tan(t)
    mass=lambda k:Nm[f](log(k))
    proj=(w*exp(-a*q)/mass(a)+(1-w)*exp(-b*q)/mass(b))*cos(t)**3
    delta=log(np.maximum(proj[mask],1e-100)/g['sd'][mask])
    return np.std(delta)
from numpy import sin,cos,arctan
u,wg=roots_legendre(300);u=(u+1)*pi/4
Nm=[CubicSpline(lK,exp(-exp(lK[:,None])*t)@(wg*sin(u))) for t in [sin(u),np.tan(u)]]
def controls():
    d=pd.read_csv('sources.csv').set_index('name')
    m=d.M; vf=cat.V;mask=(vf>0)&d.keep; m=m[mask];v=vf[mask];h=cat.h[mask]
    def summarize(m,v,h):
        z=np.log10(v**4/(G*m*a0))
        print('N',len(m),'mean offset,sd,scatter h/V², M/h²; geometric a/a0',np.round([z.mean(),z.std(),np.log10(h/v**2).std(),np.log10(m/h**2).std(),10**z.mean()],5))
    summarize(m,v,h)
    rng=np.random.default_rng(924);x=np.log10(v.to_numpy());y=np.log10(1e9*m.to_numpy())
    idx=rng.integers(len(m),size=(10000,len(m)))
    def slope(x,y):
        x=x-x.mean(axis=-1,keepdims=True);return (x*y).sum(-1)/(x*x).sum(-1)
    print('OLS vertical slope',slope(x,y),'bootstrap',np.percentile(slope(x[idx],y[idx]),[2.5,97.5]))
    q=cat.method[mask]!=1;summarize(m[q],v[q],h[q])
    for pred in [a0,hscale(70)/(2*pi),9*hscale(70)]:print('TF zero offset, dex',np.log10(v**4/(G*m*pred)).mean())
    # Imperfect homology and a paired check, independent of fitted speeds
    top=[]
    for n,l in combinations(m.index[cat.Q[mask]==1],2):
        if abs(np.log10(m[n]/m[l]))<.06 and abs(np.log10(v[n]/v[l]))<.025:top.append((max(h[n]/h[l],h[l]/h[n]),n,l))
    k,n,l=max(top);print('matched pair',n,l,k)
    pd.DataFrame({'M':m,'V':v,'h':h,'offset':np.log10(v**4/(G*m*a0))}).to_csv('TF.csv')
def run():
    controls();rows=[];dataframes=[]
    for g in galaxies():
        n=g['n'];r=g['r'];N=len(r);ok=N>=9;t=2*N//3
        z=pd.DataFrame({'name':n,'R':r})
        for f,label in enumerate(['Sin','Tan']):
            for kind in ['mass','free','image','massimage','two','twofixed','twoimage','twoimagefixed']:
                def choose(idx):
                    if kind.startswith('two'):return pairsearch(g,idx,f,kind)
                    return search(g,idx,f,kind)
                v,L,a,b,w,ratio=choose(slice(None));k=kind+label
                c=w*C[f](log(a))+(1-w)*C[f](log(b))
                speed=sqrt(G*g['M'].sum()*ratio/L*c) if 'image' not in kind else 0
                z[k]=v
                if ok:
                    p,lt,at,bt,wt,qt=choose(slice(t))
                    z['cv_'+k]=np.where(np.arange(N)>=t,p,np.nan)
                    test=chi(g,p,slice(t,None));err=np.sum((p[t:]-g['v'][t:])**2)
                else:test=err=np.nan;lt=at=bt=wt=qt=np.nan
                rows.append([n,k,N,chi(g,v),np.sum((v-g['v'])**2),np.mean(abs(v-g['v'])),L,a,b,w,ratio,speed,phot(g,f,L,a,b,w),N-t if ok else 0,test,err,lt,at,bt,wt,qt])
                if kind=='free':
                    z['same'+label]=sqrt(pos(G*g['M'].sum()*ratio/L*U[1][f].ev(log(a),log(r/L))))
        dataframes.append(z)
    df=pd.DataFrame(rows,columns='name tag N chi sse mae ell k1 k2 weight massratio vinf phot nt test testsse L_train k1_train k2_train weight_train ratio_train'.split())
    df.to_csv('roots.csv',index=False);pd.concat(dataframes).to_csv('root_predictions.csv',index=False)
    print('Shape grid scores for angular and gnomonic laws')
    other=pd.read_csv('fits.csv')
    combined=pd.concat([df,other],ignore_index=True)
    def report(d):
        g=d.groupby('tag')
        print(d.assign(rate=d.chi/d.N,trate=d.test/d.nt.replace(0,np.nan)).groupby('tag').agg({'chi':'sum','sse':'sum','rate':'median','mae':'median','test':'sum','testsse':'sum','trate':'median','massratio':'median','phot':'median'}).round(3).to_string())
    report(combined)
    for key,alt in [('freeSin','imageSin'),('freeTan','imageTan'),('freeSin','freeTan'),('massTan','massSin'),('massSin','massimageSin'),('twoSin','freeSin'),('twoTan','freeTan'),('twoSin','twoimageSin'),('twoTan','twoimageTan'),('twofixedSin','massSin'),('twofixedTan','massTan'),('twofixedTan','U0'),('twofixedSin','U0'),('twofixedTan','twoimagefixedTan'),('twofixedTan','NFW'),('twofixedTan','ISO')]:
        for metric in ['chi','testsse','test']:bootstrap(combined,metric,key,alt)
    print('test size',sum(df[df.tag=='massSin'].nt))
    print('free mass ratio (16,50,84 percentiles)')
    for label in ['freeSin','freeTan','imageSin','imageTan']:
        r=df[df.tag==label];print(label,np.percentile(r.massratio,[16,50,84]),'within factor two',sum(r.massratio.between(.5,2)))
    print('mass bins, median RMS speed')
    m=pd.read_csv('sources.csv').set_index('name').M
    print(combined.assign(bin=pd.cut(combined.name.map(m),[0,1,10,100,1000]),rms=sqrt(combined.sse/combined.N)).pivot_table(index='tag',columns='bin',values='rms',aggfunc='median',observed=True).round(2))
if __name__=='__main__':run()
