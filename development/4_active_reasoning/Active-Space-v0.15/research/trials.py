"""Outer forecasting, v0.15. Run in research/. All speeds km/s."""
from curves import *
from sky import bootstrap
tf=pd.read_csv('TF.csv').set_index('name')
out=[];pred=[]
for g in galaxies():
    n,r,v,e,b,h,M=[g[k] for k in ['n','r','v','e','b','h','M']]
    if len(v)<9:continue
    j=len(v)*2//3
    train=slice(0,j)
    z=tf.drop(index=n,errors='ignore').offset
    A=a0*10**z.mean();s=log(10)*z.std()/4
    def trial(tag,u,fit=False):
        scale=1.
        if fit:
            w=e[:j]**-2
            scale=((w*v[:j])@u[:j]+s**-2)/((w*u[:j])@u[:j]+s**-2)
        d=(u*scale-v)[j:]
        out.append([n,tag,len(d),d@d,d.mean(),scale,M[0]/M.sum(),np.mean(abs(d)),np.sum(d)])
        pred.extend(zip([n]*len(d),[tag]*len(d),r[j:],v[j:],(u*scale)[j:]))
    def both(tag,u):
        trial(tag,u);trial(tag+'+s',u,True)
    m=G*M.sum();L=3*sqrt(m/A);t=r/L
    def point(a):
        return sqrt(pos(b)*(pos(b)+a*r/3)/sqrt(np.maximum(1.e-30,pos(b)*(pos(b)+a*r/9))))
    both('empirical',sqrt(pos(b)/(-np.expm1(-sqrt(np.maximum(b,1.e-25)/r/a0)))))
    both('local',point(A))
    both('local-global',point(1.26926*a0))
    both('gain',sqrt(pos(b)*(1+3*t*t)/sqrt(1+t*t)))
    both('central',sqrt(pos(b+m/L*point_rem(t))))
    for q in [0,.25,.5,.75]:
        Cq=(1-q)*4/pi+3*q
        Lq=L*Cq/3
        def correction(t):
            return (1-q)*(2/pi*(1-np.arctan(t)/t)+(1-2/pi*np.arctan(t))*t)+q*point_rem(t)
        both('core'+str(q),sqrt(pos(b+m/Lq*correction(r/Lq))))
        if q==0:
            for H,k in [(h[1],'hd'),(g['cat'].Re,'Re')]:
                assert H>0
                R=np.hypot(r,H)
                both('smooth'+k,sqrt(pos(b+m/Lq*(r/R)**2*correction(R/Lq))))
        p=pos(b)*r/m
        both('loc'+str(q),sqrt(pos(b+m/Lq*sqrt(p)*correction(r/Lq/sqrt(np.maximum(p,1e-20))))))
    f=(M[:2]@(1-(1+r/h[:,None])*exp(-r/h[:,None]))+M[2])/M.sum()
    for a in [0.25,0.5]:
        both('push'+str(a),sqrt(pos(b+m/L*f**(1-a)*point_rem(t/f**a))))
    for a in [.25,.5]:
        p=pos(b)*r/m;pp=np.maximum(p,1.e-20)
        both('proxy'+str(a),sqrt(pos(b+m/L*p**(1-a)*point_rem(t/pp**a))))
    for k,lab in enumerate(['sin','tan']):
        grid=np.geomspace(max(r[-1]/150,.0021*max(h)),min(900*min(h),4500*r[0]),801)
        y,c=rem(g,grid,k)
        u=sqrt(pos(b+y.sum(1)))
        cost=chi(g,u,train)
        penalty=(np.log10((c.sum(1)/M.sum())**2*m/grid**2/A)/z.std())**2
        for p,extra in [(0,''),(1,'+TF')]:
            trial(lab+extra,u[(cost+p*penalty).argmin()])
d=pd.DataFrame(out,columns='name tag nt testsse bias scale gas mae sumerr'.split())
assert d.groupby('tag').nt.sum().eq(1079).all() and np.isfinite(d.testsse).all()
d.to_csv('trials.csv',index=False)
pd.DataFrame(pred,columns='name tag R V forecast'.split()).to_csv('trials_predictions.csv',index=False)
for tag,a in d.groupby('tag'):
    print('%-18s %5.2f bias %6.2f median galaxy RMS %5.2f'%(tag,sqrt(a.testsse.sum()/1079),a.sumerr.sum()/1079,np.median(sqrt(a.testsse/a.nt))))
for x,y in [('local','empirical'),('local+s','empirical+s'),('push0.5+s','empirical+s'),('tan+TF','sin+TF'),('local+s','local'),('core0+s','empirical+s'),('central+s','empirical+s'),('core0','empirical'),('loc0','empirical'),('smoothhd','empirical'),('smoothhd+s','empirical+s')]:
    bootstrap(d,'testsse',x,y)

