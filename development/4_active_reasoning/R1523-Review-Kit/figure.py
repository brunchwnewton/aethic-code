"""Draw the two conditional photon results from their analytic expressions."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
dark='#172E4A'
teal='#087F79'
rust='#B84A26'
grey='#535F72'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':dark,
    'axes.labelcolor':dark,'xtick.color':grey,'ytick.color':grey,'axes.edgecolor':'#BCC6CC',
    'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
fig,ax=plt.subplots(1,2,figsize=(11.1,5.3),layout=None)
fig.subplots_adjust(left=.078,right=.972,top=.74,bottom=.225,wspace=.31)
fig.text(.035,.915,'What can photon stress distinguish?',fontsize=19,weight='bold')
fig.text(.036,.855,'Conditional reconstruction on a round three-sphere    /    One helicity',color=grey,fontsize=11)
for a in ax:
    a.grid(axis="y",alpha=.48,color='#C5D0D8',lw=.7)
    a.set_axisbelow(True)
    a.tick_params(length=3)
    a.yaxis.set_major_locator(MaxNLocator(5))
x=np.linspace(-1,1,501)
a=ax[0]
a.set_title('A    Energy on one level',loc='left',weight='bold',pad=11)
for d,c in zip([0,1,3,6],[grey,dark,teal,rust]):
    a.plot(x,(d+1)*((1+x)/2)**d,c=c,lw=2.1,label=f'd = {d}')
a.set(xlim=(-1,1),ylim=(0,7.22),ylabel='Energy density / spatial mean',xlabel=r'Alignment $a \cdot v(q)$')
a.legend(frameon=False,loc='upper left',handlelength=2.2)
b=ax[1]
b.set_title('B    The same data on the quotient',loc='left',weight='bold',pad=11)
r=.42
t=np.linspace(0,np.pi,600)
def F(t):return 2*(1-r*r)**3/abs(1-r*np.exp(1j*t))**6
a0=F(t)
b0=F(t+np.pi)
for c,col,label,sty in [(1,teal,'Coherent','-'),(-1,rust,'Opposite lift','-'),(0,dark,'Antipodal average','--')]:
    b.plot(t,((1+c)*a0+(1-c)*b0)/2,color=col,lw=2.2,ls=sty,label=label)
b.set(xlim=(0,np.pi),ylim=(0,31),xlabel=r'Phase along a great circle, $z_1=e^{i\theta}$',ylabel=r'Local energy $\ell V T^{00}$')
b.set_xticks([0,np.pi/4,np.pi/2,3*np.pi/4,np.pi],["0",r"$\pi/4$",r"$\pi/2$",r"$3\pi/4$",r"$\pi$"])
b.legend(loc='upper center',frameon=False)
fig.text(.035,.085,'A  The first excited level ranges from zero to twice the mean.    B  The two solid profiles differ on the lifts.',fontsize=10)
fig.text(.035,.041,'Every antipodally even test gives the same answer on both profiles and on their dashed average.  The displacement is r = 0.42.',color=grey,fontsize=9.7)
for tp in ['pdf','png']:fig.savefig('photon-stress.'+tp,dpi=145)

