"""Start from the real overlap of two normalized lifts. No speed is used for the contrast."""
from roots import *
from concurrent.futures import ProcessPoolExecutor
import os
d=pd.read_csv('sources.csv').set_index('name')
Mstar=d.M.max()
D0=pd.read_csv('roots.csv').query("tag=='twofixedTan'").set_index('name')
def solve(g,idx,start,gamma):
    # tan root densities normalized as unit-mass profiles, tapers for the two channels
    r=g['r'];m=sum(g['M']);v=g['v'];e=g['e']
    lo=max(r[-1]/150,.25*g['h'][1]);hi=min(500*g['h'][1],4500*r[0])
    def get(p):
        L,a,b=exp(p[0]),p[1],p[2]
        t=p[3];w=np.cos(t)**2;km=np.logaddexp(a,b)-log(2)
        eta=Nm[1](km)/sqrt(Nm[1](a)*Nm[1](b))
        q=gamma*np.sin(2*t)*eta
        F=np.array([w,1-w,q])/(1+q)
        arg=np.array([a,b,km]);z=U[0][1].ev(arg[:,None],log(r/L))
        return sqrt(pos(G*m/L*(F@z))),float(F@C[1](arg)),w,q,L,exp(a),exp(b)
    L,a,b,w=start
    # gamma bounded below by -.99999 to avoid the zero norm at coincidence
    bounds=([log(lo),log(.45),log(.45),0],[log(hi),log(60),log(60),pi/2])
    starts=[[log(L),log(a),log(b),np.arccos(sqrt(np.clip(w,0.,1.)))],
            [log(L),log(.9),log(8.),.45]]
    def residual(p):return ((get(p)[0]-v)/e)[idx]
    best=None
    for s in starts:
        opt=least_squares(residual,np.clip(s,*bounds),bounds=bounds,max_nfev=85,ftol=1e-8)
        if best is None or opt.cost<best.cost:best=opt
    return get(best.x)
def contrast(g):
    # Simple angular distance d on the nearby branch as a fixed-scale proxy only.
    n=g['n'];k=(d.loc[n].M/Mstar)**.25;u=70*g['cat'].D/299792.458
    from scipy.optimize import brentq
    rho=brentq(lambda t:float(rad(np.array([t]),'angle',.5)[0])*exp(-t)-u,0,.5)
    t2=np.tanh(rho)**2
    return {'minus':-min(k,.99999),'plus':k,'moved':max(-.99999,t2-(1-t2)*k),'uniform':-.30},rho
def one(g):
    n=g['n'];r=g['r'];N=len(r);t=2*N//3;Y=D0.loc[n]
    res=[];pred=pd.DataFrame({'name':n,'R':r})
    gam,rho=contrast(g)
    for tag,j in gam.items():
        v,c,w,q,L,a,b=solve(g,slice(None),(Y.ell,Y.k1,Y.k2,Y.weight),j)
        pred[tag]=v
        val=err=change=np.nan
        if N>=9:
            start=(Y.L_train,Y.k1_train,Y.k2_train,Y.weight_train)
            vt=solve(g,slice(t),start,j)[0]
            pred['cv_'+tag]=np.where(np.arange(N)>=t,vt,np.nan)
            val=chi(g,vt,slice(t,None));err=np.sum((vt[t:]-g['v'][t:])**2)
        # Square-root amplitudes. Detect possible outward effective forces in gaps.
        X0=np.geomspace(1.e-3,150,240)
        z=U[0][1].ev(log(np.array([a,b,(a+b)/2]))[:,None],log(X0))
        law=np.array([w,1-w,q])@z/(1+q)
        nr=law/(1+X0**-2)
        pred['z_'+tag]=np.mean((v-g['v'])/g['e'])
        s=arctan(r/L)
        proj=((w*exp(-a*r/L)/Nm[1](log(a))+(1-w)*exp(-b*r/L)/Nm[1](log(b))+q*exp(-(a+b)/2*r/L)/Nm[1](log((a+b)/2)))*cos(s)**3)
        mask=(g['sd']>=.1)&(r<=4*g['h'][1])
        phot=np.std(log(np.maximum(1.e-100,proj[mask])/g['sd'][mask])) if mask.sum()>=5 else np.nan
        res.append([n,tag,j,rho,N,chi(g,v),np.sum((v-g['v'])**2),N-t if N>=9 else 0,val,err,c,L,a,b,w,q,phot,float(law.min()),int((np.diff(nr)<-1.e-5).sum())])
    return res,pred
def run():
    with ProcessPoolExecutor(max_workers=int(os.getenv('WORKERS','2'))) as ex: results=list(ex.map(one,galaxies()))
    df=pd.DataFrame([line for rows,_ in results for line in rows],columns='name tag gamma rho N chi sse nt test testsse C ell k1 k2 weight q phot min_force unstable'.split())
    df.to_csv('active.csv',index=False);pd.concat([p for _,p in results]).to_csv('active_predictions.csv',index=False)
    a=pd.concat([df,D0.reset_index()],ignore_index=True)
    print('parent',Mstar,'max rho',df.rho.max())
    print(a.assign(rms=sqrt(a.sse/a.N),trms=sqrt(a.testsse/a.nt.replace(0,np.nan))).groupby('tag').agg({'chi':'sum','sse':'sum','test':'sum','testsse':'sum','phot':'median','rms':'median','trms':'median'}).round(5).to_string())
    for k,f in df.groupby('tag'):
        print(k,'outward',sum(f.min_force<-1.e-5),'unstable',sum(f.unstable>0))
    for x,y in [('minus','twofixedTan'),('plus','twofixedTan'),('moved','minus'),('minus','uniform'),('uniform','twofixedTan')]:
        for t in ('chi','test','testsse'):bootstrap(a,t,x,y)
if __name__=='__main__':run()
