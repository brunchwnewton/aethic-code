"""Matched plateau controls for R1425. No per-profile tuning."""
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from pathlib import Path
G=4.30091e-6
C=4/np.pi
# All dimensionless D have slope 1 at the origin and tend to C.
def shapes(t):
 x=t/C
 return {'leaf':2/np.pi*(1-np.arctan(t)/t)+t*(1-2/np.pi*np.arctan(t)),
 'rational':(t+C*t*t)/(1+2*t/C+t*t),
 'hyperbola':C*x/(1+x),'exp':-C*np.expm1(-x),'hill':C*x/np.hypot(1,x),
 'arctan':C*2/np.pi*np.arctan(np.pi*x/2),'tanh':C*np.tanh(x)}
cat=pd.read_csv('catalog.csv').set_index('name')
raw=pd.read_csv('rotation.csv')
mass=G*1e9*(1.33*cat.HI+.5*cat.L)+.2*(raw.R*raw.bul**2).groupby(raw.name).max()
labels=np.log10(cat.V[(cat.V>0)&(cat.i>=30)&(cat.Q<=2)]**4/mass).dropna()
assert len(labels)==123
out=[]
for n,g in raw.groupby('name'):
 if len(g)<9:continue
 r,v,e,gas,d,bul=g[['R','V','e','gas','disk','bul']].values.T
 j=len(r)*2//3; m=mass[n]; train=labels.drop(index=n,errors='ignore')
 L=C*np.sqrt(m/10**train.mean()); sig=np.log(10)*train.std()/4
 b=gas*abs(gas)+.5*d*abs(d)+.7*bul*abs(bul)
 for k,H in [('plain',0.),('core',cat.loc[n,'h'])]:
  S=np.hypot(r,H);t=S/L
  for key,y in shapes(t).items():
   u=np.sqrt(np.maximum(b+m/L*(r/S)**2*y,0))
   w=e[:j]**-2
   s=((w*v[:j])@u[:j]+sig**-2)/((w*u[:j])@u[:j]+sig**-2)
   for fit,z in [('fixed',1.),('scaled',s)]:
    err=(z*u-v)[j:];out.append([n,k,fit,key,len(err),err@err,z])
p=pd.DataFrame(out,columns='galaxy centre norm shape N SSE factor'.split())
p.to_csv('plateau_galaxies.csv',index=False)
res=[]
for (k,fit),a in p.groupby(['centre','norm']):
 q=a.pivot(index='galaxy',columns='shape',values='SSE')
 assert len(q)==132 and a.groupby('shape').N.sum().eq(1079).all()
 ix=np.random.default_rng(1427).integers(0,132,(10000,132))
 for key in q.columns:
  x,y=q[key].values,q.leaf.values
  ci=np.percentile(100*(x[ix].sum(1)/y[ix].sum(1)-1),[2.5,97.5])
  res.append([k,fit,key,(x.sum()/1079)**.5,100*(x.sum()/y.sum()-1),*ci,sum(x<y)])
s=pd.DataFrame(res,columns='centre norm shape RMS deltaSSE_percent low high wins_vs_leaf'.split())
s.to_csv('plateau_summary.csv',index=False)
print(s.pivot(index='shape',columns=['centre','norm'],values='RMS').round(3))
print(s[(s['shape']=='rational')|((s['norm']=='fixed')&(s.centre=='plain'))].round(3).to_string(index=False))
assert np.isclose(s.query('centre=="core" and norm=="scaled" and shape=="leaf"').RMS.iloc[0],13.41017,atol=.001)

