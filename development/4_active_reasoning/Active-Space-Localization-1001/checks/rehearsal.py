"""Internal replay only. No independent sample. Run from the distribution."""
import os, sys
from pathlib import Path
here=Path(__file__).resolve().parent
os.chdir(here.parent/'short-replay')
sys.path.insert(0,os.getcwd())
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
KI=KernelImg(stage_kernel_img('tmp', print))
READOUTS['F0_jm1']=('F0',-1)
READOUTS['F3_jm1']=('F3',-1)
models={(key,j):KernelReadout(stage_kernel_readout('tmp',key,print)) for j,key in [(0,'F0_j0'),(-1,'F0_jm1'),(-1,'F3_jm1')]}
fc=[g for g in gals if g['ntrain']]
A=1.2693*A0_UNIT/KPC_TO_MS2
rows=[]
for g in fc:
    name=g['name']
    t=g['ntrain']
    B=baryon_basis(g)
    D=decompose_baryons(KI,g,B)
    m=G*g['Mb']
    R=g['R']
    L=4/np.pi*np.sqrt(m/A)
    S=np.hypot(R,g['Rd'])
    b=g['Vcat2']
    C=4/np.pi
    vel=lambda f:np.sqrt(np.maximum(0,b+m/L*(R/S)**2*f))
    out={'R1':vel(D_reg(S/L,0)), 'arctan':vel(C*2/np.pi*np.arctan(np.pi*S/L/(2*C))),
         'emp':np.sqrt(np.maximum(b,0)/(-np.expm1(-np.sqrt(np.maximum(b,1e-25)/R/(A0_UNIT/KPC_TO_MS2)))))}
    ells={'ell_R1':L}
    for hard in [False,True]:
        if hard:
            for comp in D.values():comp['M']=comp['Mcat']
        for (key,j),kr in models.items():
            k=('F3V' if key.startswith('F3') else 'S' if j==0 else 'V')+('_cat' if hard else '_recon')
            r=fit_readout_leaf(kr,j,g,D,B,np.arange(t),True)
            out[k]=r['v']
            ells['ell_'+k]=r['ell']
    for idx in range(t,len(R)):
        rows.append(dict(name=name,R=R[idx],y=g['V'][idx],**{k:v[idx] for k,v in out.items()},**ells))
f=pd.DataFrame(rows)
assert len(f)==1079 and f.name.nunique()==132 and np.isfinite(f.iloc[:,1:]).all().all()
for k in out:
    f['resid_'+k]=f[k]-f.y
f.to_csv(here/'internal_forecasts.csv',index=False)
sse=f[list(out)].sub(f.y,axis=0).pow(2).groupby(f.name).sum()
print('N =',len(f), 'galaxies =',len(sse))
print('pooled km/s'); print(np.sqrt(sse.sum()/len(f)))
ix=np.random.default_rng(20261221).integers(0,len(sse),(10000,len(sse)))
for a,b in [('R1','emp'),('R1','arctan'),('V_cat','S_cat')]:
    a1,b1=sse[a].values,sse[b].values
    q=np.sqrt(a1[ix].sum(1)/b1[ix].sum(1))
    print(a,b,np.sqrt(a1.sum()/b1.sum()),np.quantile(q,[.025,.975]),'wins',int((a1<b1).sum()))
print('sensitivity to calibration',np.max(abs(f.S_cat-f.S_recon)),np.max(abs(f.V_cat-f.V_recon)))

