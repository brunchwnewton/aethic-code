"""Display the same eight illustrations as the recovered pilot figure."""
from figures import *
p=pd.read_csv('trials_predictions.csv')
raw=pd.read_csv('rotation.csv')
f,ax=plt.subplots(2,4,figsize=(9,4.65))
f.subplots_adjust(left=.073,bottom=.13,right=.99,top=.84,wspace=.30,hspace=.50)
for a,n in zip(ax.flat,pilot):
 q=raw[raw.name==n]
 j=len(q)*2//3
 a.set_title(n,fontsize=10)
 a.axvspan(.5*(q.R.iloc[j-1]+q.R.iloc[j]),q.R.max()*1.04,color='#eef4f8')
 a.errorbar(q.R,q.V,yerr=q.e,fmt='.',ms=3,color=ink,lw=.6,alpha=.8)
 for tag,col,ls in [('smoothhd',gold,':'),('smoothhd+s',blue,'-'),('empirical+s',red,'--')]:
    b=p[(p.name==n)&(p.tag==tag)]
    a.plot(b.R,b.forecast,color=col,ls=ls,lw=1.6)
 a.set_xlim(0,max(q.R)*1.04);a.tick_params(labelsize=8)
f.legend(handles=[Line2D([0],[0],color=c,ls=l,label=k) for c,l,k in [(gold,':','Finite centre, fixed'),(blue,'-','Finite centre, inner scale'),(red,'--','Empirical, inner scale')]],ncol=3,loc='upper center',fontsize=9)
f.supxlabel('Image radius (kpc)',fontsize=10)
f.supylabel('Speed (km/s)',fontsize=10)
save(f,'core')

