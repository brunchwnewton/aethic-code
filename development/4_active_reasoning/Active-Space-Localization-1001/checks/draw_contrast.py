"""Rebuild the paired-forecast figure in Paper III from the internal rehearsal."""
from pathlib import Path
import os
p=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(p/'.mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
r=pd.read_csv(p/'internal_forecasts.csv')
raw=pd.read_csv(p.parent/'short-replay'/'rotation.csv')
r=r.merge(raw[['name','R','e','V']],on=['name','R'],how='left',validate='one_to_one')
np.testing.assert_allclose(r.y,r.V)
d=((r.S_cat-r.y)**2-(r.V_cat-r.y)**2).groupby(r.name).sum().sort_values()
assert len(d)==132
print('largest gains in SSE for V',d.nlargest(3))
print('largest gains in SSE for S', d.nsmallest(3))
print('net', d.sum(),'largest 3 positives / net',d.nlargest(3).sum()/d.sum())
plt.rcParams.update({'font.size':9,'axes.labelsize':9,'pdf.fonttype':42})
navy='#18354b'; teal='#007364'; rust='#BB4B23'
fig,axs=plt.subplots(1,3,figsize=(9.,3.12),gridspec_kw={'width_ratios':[1.16,1,1]})
for a in axs:
    a.grid(axis='y',color='#DEE5E7',linewidth=.65)
    a.set_axisbelow(True)
    a.tick_params(length=0,pad=4,colors=navy)
    for k in a.spines:a.spines[k].set_visible(False)
a=axs[0]
a.axhline(0,c=navy,lw=.8)
a.scatter(np.arange(1,133),d.values/1000,s=8,c=np.where(d>0,teal,rust),edgecolor='none')
a.set_title('All 132 galaxies',loc='left',fontweight='bold',fontsize=10,color=navy)
a.set_xlabel('Rank by error difference')
a.set_ylabel(r'$(\mathrm{SSE}_S-\mathrm{SSE}_V)/1000$')
a.set(xticks=[1,44,88,132],ylim=(-15,21))
a.text(5,16,'Volume closer',fontsize=8.4,color=teal)
a.text(128,-13,'Surface closer',fontsize=8.4,ha='right',color=rust)
for a,name in zip(axs[1:],[d.idxmax(),d.idxmin()]):
    z=r[r.name==name].sort_values('R')
    a.set_title(name,loc='left',color=navy,fontweight='bold',fontsize=10)
    a.errorbar(z.R,z.y,yerr=z.e,fmt='o',ms=3,color=navy,ecolor='#70818E',elinewidth=.8,label='Observed')
    a.plot(z.R,z.S_cat,lw=1.8,color=rust,ls='--',label='Surface')
    a.plot(z.R,z.V_cat,lw=1.8,color=teal,label='Volume')
    a.set_xlabel('Image radius (kpc)')
    a.margins(x=.07,y=.10)
axs[1].set_ylabel('Outer speed (km/s)')
handles,labels=axs[2].get_legend_handles_labels()
fig.legend(handles,labels,loc='lower center',frameon=False,ncol=3,fontsize=9,bbox_to_anchor=(.65,0.0))
fig.subplots_adjust(left=.08,right=.985,bottom=.26,top=.89,wspace=.4)
fig.savefig(p.parent/'figures'/'paired_records.pdf',bbox_inches='tight',pad_inches=.04,metadata={'CreationDate':None})
