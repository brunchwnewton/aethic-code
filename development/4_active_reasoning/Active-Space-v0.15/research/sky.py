"""Supernova distance test, separate from the disk dynamics."""
from curves import *
from scipy.integrate import cumulative_trapezoid
def snload():
    s=pd.read_csv('supernova.csv')
    assert len(s)==1701 and s.zHD.is_monotonic_increasing
    return s.loc[(s.zHD>.01)&(s.IS_CALIBRATOR==0)].copy()
def rad(rho,rule='angle',alpha=.5):
    if rule=='angle':return np.arctan(np.sinh(rho))+alpha*(1-1/np.cosh(rho))
    if rule=='boost':return np.sinh(rho)
    if rule=='clock2':return np.expm1(rho)
    if rule=='flat':
        z=np.expm1(rho);t=np.linspace(0.,max(z)*1.001,20001)
        return np.interp(z,t,cumulative_trapezoid((.334*(1+t)**3+.666)**(-.5),t,initial=0))
    raise ValueError(rule)
def snfit(s,rule='angle',alpha=.5,sub=None):
    rho=np.log1p(s.zHD.to_numpy()); obs=s.m_b_corr.to_numpy(); e=s.m_b_corr_err_DIAG.to_numpy()
    m=obs-5*np.log10((1+s.zHEL.to_numpy())*rad(rho,rule,alpha))
    mask=np.ones(len(e),bool) if sub is None else sub
    z=np.average(m[mask],weights=e[mask]**-2)
    return z,np.sum(((m[mask]-z)/e[mask])**2),m-z
def snrun():
    s=snload()
    low=s.zHD.to_numpy()<=.3
    print('SNe',len(s),s.CID.nunique(),low.sum(),s.zHD.max())
    optimum=minimize_scalar(lambda a:snfit(s,'angle',a)[1],bounds=(-.95,2),method='bounded').x
    a_train=minimize_scalar(lambda a:snfit(s,'angle',a,low)[1],bounds=(-.95,2),method='bounded').x
    print('alpha SN full,low',optimum,a_train)
    for tag,key,a in [('boost','boost',0),('clock2','clock2',0),('angle0','angle',0),('half','angle',.5),('flat','flat',0),('fitted','angle',optimum),('low','angle',a_train)]:
        z,score,res=snfit(s,key,a)
        _,_,test=snfit(s,key,a,low)
        s[tag]=res
        print(tag,'intercept %.5f chi %.3f rms %.5f high chi %.2f high mean %.4f'%(z,score,np.mean(res**2)**.5,np.sum((test[~low]/s.m_b_corr_err_DIAG.to_numpy()[~low])**2),test[~low].mean()))
    s.to_csv('sn_predictions.csv',index=False)
    for frame in (s.drop_duplicates(['CID','zHD']),s.sort_values('m_b_corr_err_DIAG').drop_duplicates(['CID','zHD'])):
        print('unique',[(k,round(snfit(frame,k)[1],1)) for k in ['boost','angle','flat']])
    return optimum
def bootstrap(table,metric,key,other,seed=9825):
    a=table.pivot(index='name',columns='tag',values=metric).dropna(subset=[key,other])
    x=(a[key]-a[other]).to_numpy();n=len(a)
    rng=np.random.default_rng(seed);ind=rng.integers(n,size=(10000,n))
    frac=100*(np.sum(a[key])/np.sum(a[other])-1)
    q=np.percentile(100*(a[key].to_numpy()[ind].sum(1)/a[other].to_numpy()[ind].sum(1)-1),[2.5,97.5])
    print(metric,key,'vs',other,'wins',sum(x<0),'/',n,'delta %',np.round([frac,*q],1),'median difference %.2f'%np.median(x))
if __name__=='__main__':snrun()
