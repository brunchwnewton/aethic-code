from sky import *
from numpy import sin,cos
def profile(g,tag,old,sub=slice(None)):
    m=g['cat'];r=g['r'];b=g['B'];M=g['M']
    bul=bool(M[2]>0);h=g['h'];N=3+int(bul);central=np.zeros(N)
    halo=tag in ('ISO','NFW')
    # log(disk/base)/.1 dex, dD and di in sigma units, optional bulge
    lo=[-5,max(-6,-.94*m.D/m.dD),max(-6,(5-m.i)/m.di)]+[-5]*bul
    hi=[5,6,min(6,(90-m.i)/m.di)]+[5]*bul
    starts=[central]
    if halo:
        lo+=[log(r[0]/100),log(.01)];hi+=[log(r[-1]*1000),log(1.e6)]
        starts=[np.r_[central,log([old.length,max(.02,old.amp)])],np.r_[central,log([r[-1]/3,g['v'].max()**2/2])]]
    if tag=='U0':
        # vectorized grids for this galaxy just over the prior support
        lp=np.linspace(log(3*sqrt(G*(M@[1,.316,.316])/a0))-.002,log(3*sqrt(G*(M@[1,3.163,3.163])/a0))+.002,51)
        z,c=rem(g,exp(lp));Z=CubicSpline(lp,z);CC=CubicSpline(lp,c)
    def result(x,details=False):
        s=np.array([1.,10**(.1*x[0]),10**(.1*x[3]) if bul else 1])
        y=s@b;d=1+x[1]*m.dD/m.D; inc=m.i+x[2]*m.di; f=np.sin(np.deg2rad(inc))/np.sin(np.deg2rad(m.i))
        if tag=='Newton':v=sqrt(pos(y))
        elif tag=='U0':
            l=log(3*sqrt(G*(s@M)/a0));v=sqrt(pos((y+s@Z(l))*3*(s@M)/(s@CC(l))))
        elif halo:
            a=r/exp(x[-2]);u=(np.log1p(a)-a/(1+a))/a if tag=='NFW' else 1-np.arctan(a)/a
            v=sqrt(pos(y+exp(x[-1])*u/u[-1]))
        pred=v*sqrt(d)*f
        if details:return pred,s[1]*.5,s[2]*.7,d,inc
        return np.r_[((pred-g['v'])/g['e'])[sub],x[:N]]
    fit=min((least_squares(result,np.clip(x,lo,hi),bounds=(lo,hi),max_nfev=300,ftol=1.e-9) for x in starts),key=lambda u:u.cost)
    pred,yd,yb,d,inc=result(fit.x,True)
    return (pred,float(2*fit.cost),yd,yb,d,inc,int(fit.success),*([exp(fit.x[-2]),exp(fit.x[-1])] if halo else [0,0]))
def light(g):
    r=g['r'];h=g['h'][1];s=g['sd'];L=g['ell'];z=np.arctan(r/L)
    # sensitivity cut, restrict to interior samples above 0.1 Lsun/pc2
    mask=(s>=.1)&(r<=4*h)
    if mask.sum()<5:return []
    out=[]
    for key,x,c in [('exp',r,1.),('sin',L*sin(z),cos(z)**3),('tan',r,cos(z)**3),('arc',L*z,cos(z)**3)]:
        mask2=mask.copy();mask2[np.where(mask)[0][1::3]]=False
        def trial(train,sh):
            X=np.array([np.ones(len(r)),-x]).T
            y=log(np.maximum(.001,s)/c)
            if sh=='one':
                W=np.linalg.lstsq(X[train],y[train],rcond=None)[0];W[1]=max(0,W[1]);W[0]=np.mean(y[train]+x[train]*W[1])
                return X@W-y
            Z=exp(-x[:,None]/(h*np.geomspace(.05,20,20)))*np.broadcast_to(c,s.shape)[:,None]/np.maximum(.1,s[:,None])
            w=nnls(Z[train],np.ones(train.sum()),maxiter=300)[0]
            return log(np.maximum(1.e-12,Z@w))
        for sh in ['one','mix']:
            e=trial(mask,sh)[mask];test=trial(mask2,sh)[mask&~mask2]
            out.append([g['n'],key,sh,len(e),sqrt(np.mean(e**2)),sqrt(np.mean(test**2))])
    return out
def milky():
    x=pd.read_csv('milky.csv');r,v,e,ee=x.to_numpy().T;e=(e+ee)/2
    U=RBS(lK,lX,S['t'][0,0])
    def speeds(par,tag):
        L,h,B=exp(par);y=r/(2*h)
        b=2*G*60/h*y*y*(ive(0,y)*kve(0,y)-ive(1,y)*kve(1,y))
        if tag=='leaf':return sqrt(pos(G*60/L*U.ev(log(L/h),log(r/L))*B))
        return sqrt(pos(b))
    for tag in ['leaf','Newton']:
        def model(p):return speeds(p if tag=='leaf' else [0,p[0],0],tag)
        opt=least_squares(lambda p:(model(p)-v)/e,log([24,2.6,1.3] if tag=='leaf' else [2.6]),bounds=(log([1,.3,.01] if tag=='leaf' else [.3]),log([200,20,20] if tag=='leaf' else [20])))
        x[tag]=model(opt.x)
        x['fixed_'+tag]=speeds(log([3*sqrt(G*60/a0),2.6,1]),tag)
        print('MW',tag,exp(opt.x),2*opt.cost,np.mean((x[tag]-v)**2)**.5,'fixed',np.sum(((x['fixed_'+tag]-v)/e)**2))
    x.to_csv('milky_fit.csv',index=False)
def run():
    milky()
    df=pd.read_csv('fits.csv').set_index(['name','tag'])
    gals=galaxies(); phot=[]
    for g in gals:phot+=light(g)
    t=pd.DataFrame(phot,columns='name family size n rms test'.split());print(t.groupby(['family','size'])[['rms','test']].median(),t.name.nunique());t.to_csv('light.csv',index=False)
    rows=[];pred=[]
    for g in gals:
        n=g['n'];t=pd.DataFrame({'name':n,'R':g['r']});N=len(t);split=2*N//3
        for key in ['Newton','U0','NFW','ISO']:
            old=df.loc[(n,key)] if key in ['NFW','ISO'] else None
            y,score,yd,yb,d,i,ok,rh,ah=profile(g,key,old)
            t[key]=y
            rows.append([n,key,N,score,chi(g,y),np.sum((g['v']-y)**2),yd,yb,d,i,ok,rh,ah])
        pred.append(t)
    d=pd.DataFrame(rows,columns='name tag N score chi sse yd yb distance inc success rs amp'.split())
    d.to_csv('profiled.csv',index=False);pd.concat(pred).to_csv('profile_predictions.csv',index=False)
    print(d.assign(rate=d.score/d.N).groupby('tag').agg({'score':'sum','chi':'sum','sse':'sum','yd':'median','distance':'median','success':'sum','rate':'median'}).round(3).to_string())
    for k in ('Newton','NFW','ISO'):bootstrap(d,'score','U0',k)
if __name__=='__main__':
    from numpy import sin,cos
    run()
