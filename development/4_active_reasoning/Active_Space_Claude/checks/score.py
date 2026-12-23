"""Paired galaxy scoring for Paper III. Does not fit models or register a study.
No arguments replays available SPARC contrasts, descriptive only.
For other data provide two CSVs: forecasts and the locked outer-point roster.
The roster contains name,R and all rows to score. See protocol.json for model keys.
"""
from pathlib import Path
import sys,json
import pandas as pd
import numpy as np
here=Path(__file__).resolve().parent
cfg=json.loads((here/'protocol.json').read_text())
def require(c,msg):
    if not c: raise ValueError(msg)
def table(f,roster,cols):
    keys=['name','R']
    for df in (roster,f):
        require(set(keys)<=set(df.columns),'need name,R')
        require(not df[keys].isna().any().any() and not df.duplicated(keys).any(),'invalid/duplicate point key')
        require(np.isfinite(df.R).all() and (df.R>0).all(),'invalid radius')
    require(set(map(tuple,f[keys].values))==set(map(tuple,roster[keys].values)),'forecast and roster differ')
    require(set(['y']+cols)<=set(f),'missing forecast column')
    require(np.isfinite(f[['y']+cols].to_numpy()).all(),'missing or nonfinite data')
    return f[cols].sub(f.y,axis=0).pow(2).groupby(f.name,sort=True).sum()
def ratio(sse,n,d,alpha=.05):
    par=cfg['inference']
    rng=np.random.Generator(np.random.PCG64(par['seed']))
    a,b=sse[n].values,sse[d].values
    require(len(a)>1 and b.sum()>0,'degenerate reference')
    q=[]
    for start in range(0,par['resamples'],100):
        ix=rng.integers(0,len(a),(min(100,par['resamples']-start),len(a)))
        denom=b[ix].sum(1)
        require((denom>0).all(),'undefined bootstrap ratio')
        q.extend(np.sqrt(a[ix].sum(1)/denom))
    return np.sqrt(a.sum()/b.sum()),*np.quantile(q,[alpha/2,1-alpha/2],method='linear')
if __name__=='__main__':
    internal=len(sys.argv)==1
    if internal:
        f=pd.read_csv(here/'internal_forecasts.csv')
        raw=pd.read_csv(here.parent/'short-replay'/'rotation.csv')
        roster=pd.concat([g.sort_values('R').iloc[2*len(g)//3:] for _,g in raw.groupby('name') if len(g)>=9])
        cols=['R1','emp','arctan','S_cat','V_cat']
        tests=[cfg['primary'],['R1','arctan'],['V_cat','S_cat']]
        print("SPARC descriptive replay. All intervals below are unadjusted. No decision.")
    else:
        require(len(sys.argv)==3,'usage: python score.py [forecasts.csv roster.csv]')
        f,roster=(pd.read_csv(v,dtype={'name':str}) for v in sys.argv[1:])
        cols=list(cfg['model_keys'])
        tests=[cfg['primary']]+cfg['secondary']
        print("Draft calculations only. Registration, input eligibility and fitting require external verification.")
    s=table(f,roster,cols)
    print(len(s),'galaxies,',len(f),'withheld points')
    print('pooled RMSE');print(np.sqrt(s.sum()/len(f)))
    for i,(n,d) in enumerate(tests):
        alpha=cfg['inference']['alpha']/(1 if internal or i==0 else cfg['inference']['multiplicity_secondary'])
        print(n,d,'ratio, lower, upper at',1-alpha,':',*ratio(s,n,d,alpha))
