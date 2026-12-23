"""Build ports.pdf with exact circle radii. Run from the directory containing build.sh."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import math
plt.rcParams.update({'pdf.fonttype':42, 'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans'})
fig, ax = plt.subplots(figsize=(9,2.62))
ax.set_aspect('equal')
ax.set_axis_off()
ax.set_xlim(0,9)
ax.set_ylim(0,2.62)
ink='#153246'
cols=['#007873','#C05A35']
for j, (angle,heading,shares) in enumerate([(0,r'$0$',('1','0')),(math.pi/3,r'$\pi/3$',('3/4','1/4')),(math.pi,r'$\pi$',('0','1'))]):
    cx=1.5+3*j
    ax.text(cx,2.33,r'$\delta$ = '+heading, color=ink,ha='center',va='center',size=14)
    if j:ax.plot([3*j,3*j],[.13,2.5],color='#ccd9e0',lw=.85)
    for k, a in enumerate([math.cos(angle/2),math.sin(angle/2)]):
        x=cx+(k-.5)*1.38
        ax.add_patch(Circle((x,1.35),.56,fill=False,ls=(0,(2,2)),lw=1.1,color='#79909C'))
        if abs(a)>1e-8: ax.add_patch(Circle((x,1.35),abs(a)*.56,ec=cols[k],lw=1,fc=cols[k]+'d9'))
        else: ax.plot(x,1.35,'o',color=cols[k],ms=3.3)
        ax.text(x,.40,('$D_+ = $' if not k else '$D_- = $')+shares[k],ha='center',va='center',fontsize=12,color=cols[k],fontweight='bold')
fig.subplots_adjust(left=0,right=1,bottom=0,top=1)
fig.savefig('ports.pdf',bbox_inches='tight',pad_inches=.01,metadata={'Title':'Admitted response areas for complementary ports'})

