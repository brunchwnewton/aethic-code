"""A small synthetic chart on the sky for PG v0.11. Run after check.py.
No real positions or observed galaxies are used. The marker colors are not spectra.
"""
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.optimize import root
from scipy.stats import spearmanr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as pl
from matplotlib.colors import LinearSegmentedColormap
from pathlib import Path
# Use the exact same stationary function checked in check.py.
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from check import sel,mean,weights
rootdir=Path(__file__).resolve().parent
rng=np.random.default_rng(340519)
ny,nx=24,40
kern=np.zeros((ny,nx));kern[0,0]=1
def field(scale):
    # Periodic boundary, fixed variance at every cell under repeated drawings.
    g=lambda s:gaussian_filter(s,scale,mode='wrap')
    return g(rng.normal(size=(ny,nx)))/np.linalg.norm(g(kern))
A=sum(field(1.7)**2 for _ in range(4))/2
B=np.array([field(3.0) for _ in range(8)]).reshape((4,2,ny,nx))
N=rng.poisson(2*A)
p=.50005
rows=[]
for (l,k),n in np.ndenumerate(N):
    for j in rng.poisson(A[l,k],size=n):
        a=rng.uniform(0,2*np.pi); K=np.exp(-.055*(j+1))
        m=np.sqrt(1-K*K)*np.array([np.cos(a),np.sin(a)])
        Y=.03*B[:,:,l,k]@m
        b,axis=sel(p,Y)
        assert np.linalg.norm(mean(b,weights(p,Y)))<1e-8
        rho=np.arctanh(np.linalg.norm(b))
        gap=np.linalg.norm(axis)
        tilt=np.degrees(np.arccos(np.clip(abs(axis[2])/gap,0,1)))
        spin=np.exp(-2*(.035+.065*A[l,k]))
        rows.append([k+rng.uniform(),l+rng.uniform(),A[l,k],n-1,j,K,K*K,K**4,rho,np.expm1(rho),gap,tilt,spin,spin**3])
R=np.array(rows);X,Y,a,n,j,K,S,M,rho,z,gap,tilt,spin,quad=R.T
np.savetxt(rootdir/'simulated_sky.csv',R,delimiter=',',fmt='%.10g',comments='',
    header='x,y,context,neighbors,j,K,size_gain,area_gain,rho,z_trial,axis_gap,tilt_deg,vector,quadrupole')
print('Synthetic fields only. Cells, candidates, nonempty, mean A:',ny*nx,len(X),(N>0).sum(),round(A.mean(),4))
for name,v in [('rho',rho),('z trial',z),('tilt deg',tilt),('K',K),('retained vector',spin)]:
    print(name,'5%, median, 95%',np.round(np.percentile(v,[5,50,95]),6))
for count in (1,2):
    ix=j==count
    print('j=',count,'n=',ix.sum(),'Spearman(n,R1)=',round(spearmanr(n[ix],spin[ix]).statistic,4))
print('max QTF identity error:',np.max(abs(K**4-M)))
ink='#152e41'; grey='#425d70';bg='#f7f6f1'
pl.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'text.color':ink,'axes.labelcolor':ink,'axes.titleweight':'bold','axes.titlecolor':ink,'xtick.color':grey,'ytick.color':grey})
fig,axs=pl.subplots(2,2,figsize=(14.4,10.5))
fig.patch.set_facecolor(bg)
fig.subplots_adjust(left=.05,right=.956,bottom=.114,top=.814,hspace=.41,wspace=.13)
fig.text(.05,.958,'PROJECTIVE GRAVITY    /    v0.11                                          SIMULATION     •     NO OBSERVED SKY POSITIONS',color='#256e72',fontweight='bold',fontsize=11)
fig.text(.05,.909,'One set of records, four views of the same sky patch',fontsize=23,weight='bold')
fig.text(.05,.871,'The same candidate appears at the same position in B, C and D. Each position represents a comparison with the common parent.',fontsize=12)
for ax in axs.flat:
    ax.set(xlim=(0,nx),ylim=(0,ny));ax.set_facecolor('#112639');ax.set_xticks([]);ax.set_yticks([])
    for sp in ax.spines.values():sp.set_visible(False)
def palette(x,y,z):return LinearSegmentedColormap.from_list('shades',[x,y,z])
targs=[('A   Shared comparison structure','Context strength  A',0,np.ceil(A.max()),palette('#132a40','#258382','#f9d273')),
       ('B   Stationary reference shift','Reference distance  ρ',0,.016,palette('#427598','#72ddd6','#ffdf81')),
       ('C   Orientation of the selected disk','Axis tilt from home (degrees)',0,90,palette('#398baa','#e1d9a1','#f17b50')),
       ('D   Agreement of the orbital axes','Retained vector fraction',.12,.94,palette('#ef815d','#e9c973','#58d5db'))]
for i,(ax,(title,cap,lo,hi,col)) in enumerate(zip(axs.flat,targs)):
    ax.set_title(title,loc='left',pad=9,fontsize=14)
    cfg={'vmin':lo,'vmax':hi,'cmap':col}
    if i==0:o=ax.imshow(A,extent=(0,nx,0,ny),origin='lower',interpolation='nearest',aspect='auto',**cfg)
    else:o=ax.scatter(X,Y,c=[rho,tilt,spin][i-1],s=6.5,linewidth=0,**cfg)
    cax=ax.inset_axes([.49,-.094,.51,.036]); cb=fig.colorbar(o,cax=cax,orientation='horizontal',extend=('neither','max','neither','min')[i],ticks=[lo,(lo+hi)/2,hi])
    cb.outline.set_visible(False);cb.ax.tick_params(labelsize=9,length=1)
    ax.text(0,-.095,cap,transform=ax.transAxes,fontsize=10,color=grey)
fig.text(.05,.021,'All '+format(len(X),',')+' candidates use eight fixed records. Stronger context increases the expected count and the dispersion of internal axes by assumption.',fontsize=10.7,color=grey)
fig.savefig(rootdir/'one-galaxy-sky.png',dpi=145);pl.close(fig)

