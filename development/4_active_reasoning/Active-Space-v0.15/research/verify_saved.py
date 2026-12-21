"""Added at recovery. Recalculate pooled RMS from raw observations and held-out predictions."""
import pandas as pd
import numpy as np
read=lambda n: pd.read_csv(n+'.csv').set_index(['name','R'],verify_integrity=True)
raw=read('rotation')
n=raw.groupby(level=0).V.transform('size')
test=(n>=9)&(raw.groupby(level=0).cumcount()>=2*n//3)
v=raw.loc[test,'V']
assert len(raw)==3391 and len(v)==1079 and v.index.get_level_values(0).nunique()==132
print(len(v),'held-out speeds in',v.index.get_level_values(0).nunique(),'galaxies')
for f,key,expected in [('predictions','cv_Newton',78.40),('predictions','cv_U0',27.88),('root_predictions','cv_massSin',20.61),('root_predictions','cv_twofixedTan',13.99),('soft_predictions','repeat',13.99),('soft_predictions','soft',12.55),('soft_predictions','softH',12.47)]:
    diff=read(f).loc[v.index,key]-v
    assert np.isfinite(diff).all()
    rms=np.sqrt(np.mean(diff**2))
    print(key,round(rms,6),'km/s')
    assert abs(rms-expected)<.005
    if key=='repeat':base=diff**2
    if key=='soft':print('paired wins',int(((diff**2-base).groupby(level=0).sum()<0).sum()),'pooled SSE reduction',round(100*(1-(diff**2).sum()/base.sum()),2),'%')
