"""Validation and diagnostic plot. Run after trials.py"""
from figures import *
from sky import bootstrap
d=pd.read_csv('trials.csv')
pred=pd.read_csv('trials_predictions.csv')
tf=pd.read_csv('TF.csv').set_index('name')
a=pred.pivot(index=['name','R'],columns='tag',values='forecast')
np.testing.assert_allclose(a['proxy0.5'],a.local,atol=1.e-7)
for tag in ('core0','empirical','central','core0+s','empirical+s'):
    q=d[d.tag==tag]
    print(tag,'RMS gas < 1/2, >= 1/2, galaxy balanced, max single galaxy share')
    print(*[sqrt(y.testsse.sum()/y.nt.sum()) for y in [q[q.gas<.5],q[q.gas>=.5]]],sqrt((q.testsse/q.nt).mean()),q.testsse.max()/q.testsse.sum())
bootstrap(d,'testsse','core0.25+s','empirical+s')
names=np.unique(d.name)
gs=[g for g in galaxies() if g['n'] in names]
rng=np.random.default_rng(1729)
res=[]
for iteration in range(32):
    groups=np.array_split(rng.permutation(np.union1d(names,tf.index)),5)
    A={n:a0*10**tf.drop(index=group,errors='ignore').offset.mean() for group in groups for n in group}
    def calc(g,x):
        m=G*g['M'].sum();L=4/pi*sqrt(m/x);t=g['r']/L
        y=2/pi*(1-np.arctan(t)/t)+(1-2/pi*np.arctan(t))*t
        u=sqrt(pos(g['b']+m/L*y))
        return np.sum(((u-g['v'])[2*len(u)//3:])**2)
    res.append(sqrt(sum(calc(g,A[g['n']]) for g in gs)/1079))
print('5fold range',min(res),np.median(res),max(res))
for v in [a0,hscale(70)/(2*pi)]:
    print('fixed A',v,sqrt(sum(calc(g,v) for g in gs)/1079))
f,(ax,b)=plt.subplots(1,2,figsize=(8.15,3.22),layout='constrained')
ax.set_title('A   Outer speeds, 1,079 radii')
p=d.pivot(index='name',columns='tag',values='testsse')
rms=sqrt(p.sum()/1079)
for i,(tag,name) in enumerate([('central','Weight one'),('core0','Weight zero'),('empirical','Empirical')]):
    for k,cc in [('',blue),('+s',red)]:
        v=rms[tag+k];y=i+(.145 if not k else -.145)
        ax.barh(y,v,height=.26,color=cc,label=None if i else ('Fixed' if not k else 'Inner scale'))
        ax.text(v+.35,y,'%.2f'%v,va='center',fontsize=8)
ax.set(yticks=[0,1,2],yticklabels=['Weight one','Weight zero','Empirical'],xlim=(0,30),ylim=(-1.1,2.5),xlabel='Pooled RMS error (km/s)')
ax.legend(loc='lower left',ncol=2)
b.set_title('B   Each galaxy counts once')
x=sqrt(p.empirical/d[d.tag=='core0'].set_index('name').nt);y=x*0+sqrt(p.core0/d[d.tag=='core0'].set_index('name').nt)
b.plot([.5,120],[.5,120],ls='--',color=gray,lw=1)
for q,col,lab in [(y<x,blue,'Weight zero closer'),(y>=x,red,'Empirical closer')]:
    b.scatter(x[q],y[q],s=15,color=col,alpha=.78,label=lab+' (%d)'%sum(q))
b.set(xscale='log',yscale='log',xlabel='Empirical RMS (km/s)',ylabel='Weight zero RMS (km/s)')
b.legend(loc='upper left')
save(f,'trials')

