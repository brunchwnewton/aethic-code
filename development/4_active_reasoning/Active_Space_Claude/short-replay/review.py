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
rows=[]
for key in ['F0_j0','F0_j3','F3_j3','F3_j0']:
 kr=KernelReadout(stage_kernel_readout('tmp',key,print));j=READOUTS[key][1]
 for exact in [False,True] if not j else [False]:
    for g in fc:
        n=g['name'];B=baryon_basis(g);D={k:v.copy() for k,v in Dall[n].items()}
        if exact:
            for v in D.values():v['M']=v['Mcat']
        t=g['ntrain']
        r=fit_readout_leaf(kr,j,g,D,B,np.arange(t),not j)
        ell=r['ell'];res=r['v'][t:]-g['V'][t:];F=np.array([kr.sphere_fraction(fam,ell/h,j) for fam,h in B])
        rows.append(dict(n=n,k=key+str(exact),ell=ell,nt=len(res),sse=res@res,mass=r['Msphere']/g['Mb']))
    z=pd.DataFrame(rows[-len(fc):]);print(key,exact,len(z),np.sqrt(z.sse.sum()/z.nt.sum()),z.mass.median(),z.mass.min(),z.mass.max())
    pd.DataFrame(rows).to_csv('replay.csv',index=False)

from scipy.integrate import quad
print('asymptotic comoving',quad(lambda z:(.334*(1+z)**3+.666)**(-.5),0,np.inf))
kr=KernelReadout(stage_kernel_readout('tmp','F0_j0',print))
calib=[g for g in gals if g['calib']]
stats=[];sse=0;nt=0
for g in fc:
 n=g['name']; B=baryon_basis(g); D=Dall[n]
 if 'gas' not in D:continue
 t=g['ntrain'];ell=float(pd.read_csv('replay.csv').query("k=='F0_j0False' and n==@n").ell.iloc[0])
 A=10**np.mean([np.log10(c['Vf']**4/(G*c['Mb'])) for c in calib if c['name']!=n])
 gas,star,_=readout_curves(kr,0,g,D,B,4/np.pi*np.sqrt(G*g['Mb']/A),True)
 d=(np.sqrt(np.maximum(gas+star,0))-g['V'])[t:];sse+=d@d;nt+=len(d)
 w=D['gas']['w'];r=np.geomspace(g['Rd']*1e-6,g['Rd']*450,2000);radial=sum(wei*(r/h)**(2+dict(IMG_FAMILIES)[fam])*np.exp(-r/h)/math.factorial(1+dict(IMG_FAMILIES)[fam]) for wei,(fam,h) in zip(w,B) if wei)
 p=np.cumsum(radial);q=np.cumsum(radial*(1+(r/ell)**2)**(-1.5))
 a,b=[np.interp(.5,u/u[-1],r) for u in [p,q]]
 stats.append([n,b/a,np.interp(a,r,q/q[-1]),q[-1]/p[-1]])
stat=pd.DataFrame(stats,columns=['name','half_ratio','new_fraction_in_old_half','retained_fraction']);stat.to_csv('gas.csv',index=False);print(len(stat),stat.describe(),np.sqrt(sse/nt),nt)
q=pd.DataFrame(rows);assert q.groupby('k').nt.sum().eq(1079).all()
summary=q.groupby('k').agg(total=('sse','sum'),N=('nt','sum'),median_mass_ratio=('mass','median'))
summary['RMS']=np.sqrt(summary.total/summary.N)
summary.to_csv('projection.csv')
print(summary)
assert abs(pooled(sh['sc0_hd_s'])-13.41)<.005
assert abs(summary.loc['F0_j0False','RMS']-20.91)<.005
assert abs(summary.loc['F3_j3False','RMS']-46.21)<.005
assert abs(np.sqrt(sse/nt)-49.56)<.005
