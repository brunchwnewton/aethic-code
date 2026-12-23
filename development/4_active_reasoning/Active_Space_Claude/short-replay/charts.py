from r520_sparc_leaf_fits import *
import pandas as pd
os.makedirs('tmp',exist_ok=True)
from scipy.special import gammainc
cat=pd.read_csv('catalog.csv').set_index('name')
raw=pd.read_csv('rotation.csv')
def rec(n,df):
 c=cat.loc[n]
 return dict(L36=c.L, MHI=c.HI,Rd=c.h,Reff=c.Re,Vf=c.V,Inc=c.i,Q=c.Q)
import r520_sparc_leaf_fits as lib
lib.read_table1=lambda p:{n:rec(n,g) for n,g in raw.groupby('name')}
lib.read_massmodels=lambda p,t:{n:dict(zip(['R','V','eV','Vgas','Vdisk','Vbul','SBd','SBb'],g[['R','V','e','gas','disk','bul','sd','sb']].to_numpy().T)) for n,g in raw.groupby('name')}
gals=load('.')
sh=shared_centre_forecasts(gals)
print({k:pooled(v) for k,v in sh.items()})
KI=KernelImg(stage_kernel_img('tmp',print))
READOUTS['F0_j3']=('F0',3)
fc=[g for g in gals if g['ntrain']]
Dall={g['name']:decompose_baryons(KI,g,baryon_basis(g)) for g in fc}
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#bac6cc','axes.titlelocation':'left','axes.titleweight':'bold','axes.titlecolor':'#153246','pdf.fonttype':42})
blue,red,gold,ink='#007873','#b24326','#8055a7','#163246'
f,ax=plt.subplots(3,2,figsize=(7.3,6))
K={k:KernelReadout(stage_kernel_readout('tmp',k,print)) for k in ['F0_j0','F3_j3']}
tab=pd.read_csv('replay.csv')
for a,n in zip(ax.flat,'DDO161 NGC1003 NGC2403 NGC6946 UGC09133 UGC11914'.split()):
 g=next(q for q in fc if q['name']==n);r,v,t=g['R'],g['V'],g['ntrain']
 a.axvspan((r[t]+r[t-1])/2,r[-1]*1.03,color='#e9eff4')
 a.errorbar(r,v,yerr=g['eV'],color=ink,fmt='.',ms=3,lw=.55)
 for k,j,c,ls in [('F3_j3',3,red,'--'),('F0_j0',0,blue,'-')]:
    row=tab[(tab.n==n)&(tab.k==k+'False')].iloc[0]
    m,s,_=readout_curves(K[k],j,g,Dall[n],baryon_basis(g),row.ell,not j)
    u=np.sqrt(np.maximum(m+s,0))[t:]
    assert np.isclose(((u-v[t:])**2).sum(),row.sse)
    a.plot(r[t:],u,color=c,ls=ls,lw=1.65)
 a.plot(r[t:],v[t:]+sh['sc_emp'][n],color=gold,ls=':',lw=2)
 a.set_title(n,fontsize=10);a.set_xlim(0,r[-1]*1.03);a.grid(axis='y',lw=.45,alpha=.45)
f.subplots_adjust(top=.884,hspace=.52,wspace=.23,bottom=.105,left=.115,right=.98)
f.supxlabel('Image radius (kpc)',fontsize=10);f.supylabel('Circular speed (km/s)',fontsize=10)
f.legend(handles=[Line2D([0],[0],ls=l,color=c,label=n) for l,c,n in [('--',red,'Ring mass, F₃'),('-',blue,'Density, F₀'),(':',gold,'Empirical relation')]],ncol=3,loc='upper center',frameon=False)
f.savefig('../forecast.pdf',bbox_inches='tight')
f,(a,b)=plt.subplots(1,2,figsize=(7.3,2.65),layout='constrained')
t=np.geomspace(.25,24,500)
for u,l,c in [(1/t,'Kepler',ink),((1+3*t*t)/t/np.sqrt(1+t*t),'F₃',red),(2/np.pi+(1-2/np.pi*np.arctan(t))*(1+t*t)/t,'F₀',blue)]:a.plot(t,u,label=l,c=c)
a.set(xscale='log',xlabel='Image radius R / ℓ',ylabel='Squared speed in GM / ℓ',title='A   Point-source response')
a.legend(ncol=3,fontsize=8,frameon=False)
q=pd.read_csv('gas.csv')
b.hist(q.half_ratio,bins=np.linspace(0,1,17),color=blue);b.axvline(q.half_ratio.median(),color=ink,ls='--')
b.set(xlabel='Half-mass radius ratio',ylabel='Galaxies',title='B   Gas inferred on the leaf')
b.text(.64,.85,'Median 0.532',transform=b.transAxes,fontsize=8)
f.savefig('../response.pdf',bbox_inches='tight')
