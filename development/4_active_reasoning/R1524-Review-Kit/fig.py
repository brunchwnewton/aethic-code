"""Draw the R1524 even test at r=1/2. Densities relative to uniform area."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm,LinearSegmentedColormap
import numpy as np
from matplotlib.patches import Circle
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'pdf.fonttype':42})
navy='#102E46'; gray='#416076'
fig=plt.figure(figsize=(12,5.65))
fig.text(.036,.918,'What a second reference can see',fontsize=21,fontweight='bold',color=navy)
fig.text(.036,.853,'Two photon preparations give the same first report. The second report still pairs opposite points.',fontsize=12,color=gray)
x=np.linspace(-1,1,701)
z=x[None,:]+1j*x[:,None]
def pair(r):
    return 0.5*(1-r*r)**2*(abs(1-r*z)**-4+abs(1+r*z)**-4)
A=pair(.5)
B=np.ones_like(A)
C=.5*(1+pair(.8))
pal=LinearSegmentedColormap.from_list('custom',[(0.,'#183557'),(.333333,'#f6edd1'),(.65,'#e07c42'),(1.,'#71213e')])
norm=LogNorm(vmin=.2,vmax=25)
for i,(P,s,d,m) in enumerate([(A,'First reference','Either preparation','0.5891'),(B,'Second reference','Full coherence','0.5000'),(C,'Second reference','Even and odd levels marked','0.6304')]):
    w=.305
    a=fig.add_axes([.022+i*.311,.235,w,.49])
    a.set_axis_off()
    im=a.imshow(np.ma.array(P,mask=abs(z)>1),extent=(-1,1,-1,1),origin='lower',cmap=pal,norm=norm)
    a.add_patch(Circle((0,0),1,fill=False,lw=1,color='#456879'))
    a.text(.5,1.125,s,fontsize=13.5,fontweight='bold',color=navy,ha='center',transform=a.transAxes)
    a.text(.5,1.04,d,fontsize=10.5,color=gray,ha='center',transform=a.transAxes)
    a.text(.5,-.113,'Mean squared radius   '+m,fontsize=11,color=navy,ha='center',transform=a.transAxes)
ax=fig.add_axes([.943,.251,.011,.44])
cb=fig.colorbar(im,cax=ax,ticks=[.2,1,5,25],format='%g')
cb.outline.set_visible(False)
cb.ax.minorticks_off()
cb.ax.tick_params(colors=gray, labelsize=10)
fig.text(.036,.088,'The disk shows one complex coordinate on the sphere of lifts. Color gives the probability density relative to a uniform report.',fontsize=10.4,color=gray)
fig.text(.036,.039,'The displacement is r = 0.5. Each preparation is moved to the second reference before the two antipodal densities are averaged.',fontsize=10.4,color=gray)
for tp in ['pdf','png']: fig.savefig('two-references.'+tp,dpi=160)

