"""Additional figures for the merged edition. Run beside figures.py."""
from figures import *
def pair(title1,title2):
    f,(a,b)=plt.subplots(1,2,figsize=(8.15,3.1),layout='constrained')
    a.set_title('A   '+title1);b.set_title('B   '+title2)
    return f,a,b
f,a,b=pair('Same pole, different compensation','Outer limits of the response')
x=np.geomspace(.08,np.pi/2-.00001,500)
for r,c,l in [((1-2*x/pi)/np.tan(x),blue,'Uniform'),(np.cos(2*x)/sin(x),red,'Potential'),(1/x,gray,'Inverse angle')]:
    a.plot(x,r,color=c,label=l,ls='--' if c==gray else '-')
a.set(xlabel='Angle χ (rad)',ylabel='Potential kernel',ylim=(-1.3,6.3));a.legend()
t=np.geomspace(.12,50,400);x=np.arctan(t)
for y,c,l in [(2/pi+(1-2*x/pi)/sin(x)/cos(x),blue,'Uniform'),((1+3*t*t)/t/np.sqrt(1+t*t),red,'Potential'),(1/t,gray,'Flat')]:
    b.plot(t,y,c=c,label=l,ls='--' if c==gray else '-')
b.set(xscale='log',xlabel='Image radius R / ℓ',ylabel='Dimensionless squared speed',ylim=(0,7))
for y,c,v in [(3,red,'3'),(4/pi,blue,'4/π')]:b.text(24,y+.25,v,color=c)
b.legend();save(f,'compensation')
f,a,b=pair('Predicting outer speeds','The mass label')
q=pd.read_csv('soft.csv');q['rms']=sqrt(q.testsse/q.nt)
p=q.pivot(index='name',columns='tag',values='rms')
x=p['repeat'];y=p.soft
assert (y<x).sum()==81
a.plot([.18,135],[.18,135],'--',c=gray,lw=1)
for m,col,l in [(y<x,blue,'Lower error (81)'),(y>=x,red,'Other (51)')]:
    a.scatter(x[m],y[m],s=14,alpha=.8,c=col,label=l)
a.set(xscale='log',yscale='log',xlabel='No prior (km/s)',ylabel='Fourth-power prior (km/s)');a.legend()
q=pd.read_csv('TF.csv');t=np.geomspace(.1,400)
b.scatter(q.M,q.V,s=12,c=blue,alpha=.7)
A=a0*10**q.offset.mean()
for ap,c,ls,l in [(A,red,'-','Catalogue centre'),(hscale(70)/(2*pi),purple,'--','Hubble trial')]:
 b.plot(t,(G*t*ap)**.25,ls=ls,color=c,lw=1.6,label=l)
b.set(xscale='log',yscale='log',xlabel=r'Baryonic mass ($10^9 M_\odot$)',ylabel='Flat speed (km/s)');b.legend()
save(f,'population')
f,a,b=pair('A point law tested on disks','Two transition shapes')
r=[];N=0
for g in galaxies():
 mask=(g['b']>0)&(g['e']<.1*g['v'])
 if g['keep'] and mask.any():
    r.append(np.stack((g['b']/g['r'],g['v']**2/g['r']))[:,mask]);N+=1
x,y=np.hstack(r);assert len(x)==2696 and N==147
def nu(z):return (1+1/(3*z))/np.sqrt(1+1/(9*z))
def emp(z):return -1/np.expm1(-np.sqrt(z))
print('N, radii, RMS log errors',N,len(x),[np.mean(np.log10(y/(x*v))**2)**.5 for v in [nu(x/A),emp(x/a0),1]])
a.scatter(x/a0,y/a0,s=3,alpha=.18,c=blue,rasterized=True)
t=np.geomspace(.0003,150,400)
for v,c,ls,l in [(t*nu(t*a0/A),red,'-','Leaf point law'),(t*emp(t),purple,'--','Empirical'),(t,ink,':','Newton')]:
 a.plot(t,v,c=c,ls=ls,label=l)
a.set(xscale='log',yscale='log',xlabel=r'Baryonic $g_N/a_0$',ylabel=r'Observed $g/a_0$',ylim=(.005,200));a.legend(loc='lower right')
z=np.geomspace(.001,100,300)
b.plot(z,nu(z),color=red,label='Point response')
b.plot(z,emp(z),'--',color=purple,label='Empirical')
b.set(xscale='log',yscale='log',xlabel='Acceleration / own scale',ylabel='Enhancement factor')
b.legend()
save(f,'rar')
f,a,b=pair('Moving the reference','What a ray retains')
r=np.arctanh(1/sqrt(2));u=np.linspace(0,2*pi,400)
a.plot(cos(u),sin(u),color=gray,lw=1);a.set_aspect('equal')
for t,col in [(0,blue),(r,red)]:
 for s in [-1,1]:
    p=-np.tanh(t);q=s/np.cosh(t)
    a.plot([0,p],[0,q],color=col,lw=2)
    a.scatter([p],[q],color=col,s=26,zorder=4)
a.set(xlim=(-1.25,1.25),ylim=(-1.22,1.22),xticks=[],yticks=[])
a.set_axis_off()
a.text(.1,.86,'Before',color=blue);a.text(-1.24,0,'After',color=red)
t=np.linspace(0,2.5,400);s=2*np.tanh(t)**2-1
b.plot(t,s,color=blue,label='Signed overlap')
b.plot(t,s*s,color=red,label='Ray fidelity')
b.axvline(r,color=gray,ls=':',lw=1);b.scatter([r],[0],c=ink,zorder=5,s=25)
b.set(xlabel='Reference rapidity ρ',ylim=(-1.08,1.1),xlim=(0,2.5))
b.legend(loc='lower right')
save(f,'reference')


f,a,b=pair('Changing the concentration','The plateau depends on the profile')
t=np.geomspace(.05,70,450)
for k,col in zip([.45,2,6,24],[purple,blue,red,gold]):
 a.plot(t,U[0][1].ev(log(k),log(t)),color=col,label='κ = %g'%k)
a.plot(t,U[1][1].ev(log(6),log(t)),color=ink,ls='--',label='Flat, κ = 6')
a.set(xscale='log',ylim=(0,11),xlabel='Image radius R / ℓ',ylabel='Response U')
a.legend(ncol=2)
k=np.geomspace(.4,70,400)
for j,l,col in [(0,'Sine',purple),(1,'Tangent',blue)]:
 q=C[j](log(k))
 b.plot(k,q,color=col,label=l)
 print(l,q.min(),q.max())
b.axhline(3,c=ink,ls=':',lw=1)
b.set(xscale='log',xlabel='Concentration ℓ / h',ylabel='Outer coefficient C')
b.legend()
save(f,'transfer')

