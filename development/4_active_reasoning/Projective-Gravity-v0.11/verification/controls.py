"""Cross-check plot for the chapter. Each panel has a separate evidentiary status."""
import matplotlib
matplotlib.use('Agg')
import numpy as np
import matplotlib.pyplot as plt
import csv
from pathlib import Path
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import brentq
base=Path(__file__).parent
rows=list(csv.DictReader((base/'diagnostics.csv').open()))
def col(k):return np.array([float(q[k]) for q in rows])
v,h,m=map(col,('log_V','log_h','log_M'))
ink='#172e42';paper='#faf8f3';green='#086b6a';gold='#b1462b'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','axes.edgecolor':'#b1bbb6','axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'text.color':ink,'axes.titlecolor':ink})
fig,axes=plt.subplots(2,2,figsize=(14,10.8),facecolor=paper)
fig.subplots_adjust(left=.095,right=.965,bottom=.12,top=.83,hspace=.57,wspace=.26)
fig.text(.05,.954,'PROJECTIVE GRAVITY    /    v0.11                                     NUMERICAL CONTROLS     •     §§30–35',color=green,fontweight='bold')
fig.text(.05,.908,'What one scale can and cannot explain',fontsize=24,weight='bold')
fig.text(.05,.87,'Panels A and B give model calculations. Panel C uses the selected SPARC data. Panel D compares analytic distance laws.',fontsize=12)
for ax in axes.flat:
    ax.set_facecolor(paper);ax.grid(axis='y',color='#dddcd7',linewidth=.8);ax.set_axisbelow(True);ax.margins(x=.015)
a,b,c,d=axes.flat
x=np.linspace(0,4,300)
a.plot(np.arcsinh(np.tanh(2*x)+4/3*np.tanh(x)),x,color=green,lw=2.8)
a.axvline(np.arcsinh(7/3),color=gold,lw=1,ls='--');a.set(xlim=(0,1.68),ylim=(0,4.1),xlabel='Lane input  t',ylabel='Reference distance  ρ')
a.annotate('Interior minimum ends\nat  t ≈ 1.5835',xy=(1.58,3.1),xytext=(.64,2.72),arrowprops=dict(arrowstyle='->',color=gold),color=gold)
a.set_title('A   A finite input can reach the boundary',loc='left',pad=13)
nn=np.arange(18);b.plot(nn,np.exp(-.07)*(4/4.13)**(4+nn),color=green,lw=2.7,label='Vector, degree 1');b.plot(nn,np.exp(-.21)*(4/4.39)**(4+nn),color=gold,lw=2.7,label='Quadrupole, degree 2')
b.set(xlabel='Neighboring appearances at fixed J = 1',ylabel='Mean retained fraction',ylim=(0,1));b.legend(frameon=False,fontsize=10)
b.set_title('B   Context changes internal order',loc='left',pad=13)
c.scatter(v,h,s=25,color=green,alpha=.78,edgecolors='none')
x=np.linspace(v.min(),v.max(),100);c.plot(x,2*x+np.median(h-2*v),color=gold,ls='--',label='Uniform comparison, h ∝ V²',lw=2)
c.set(xlabel='Flat speed  (km/s, logarithmic axis)',ylabel='Stellar length  (kpc, log axis)',xlim=(1.46,2.59),ylim=(-.82,1.36))
c.set_xticks(np.log10([35,60,100,160,250,330]),[35,60,100,160,250,330]);c.set_yticks(np.log10([.2,.5,1,2,5,10,20]),[.2,.5,1,2,5,10,20])
c.legend(frameon=False,loc='upper left',fontsize=10)
c.set_title('C   One rescaled disk misses the spread',loc='left',pad=13)
for name,shift in [('UGC01281',(-13,10)),('UGC08550',(13,-15))]:
    i=next(j for j,r in enumerate(rows) if r['galaxy']==name)
    c.plot(v[i],h[i],'o',mfc=gold,ms=6);c.annotate(name,(v[i],h[i]),textcoords='offset points',xytext=shift,color=gold,fontsize=9)
x=np.linspace(0,2,1001);D=(1+x)*cumulative_trapezoid(1/np.sqrt(.334*(1+x)**3+.666),x,initial=0)
d.axhline(0,color=ink,lw=1)
for p,color in [(1,green),(2,gold)]:
    d.plot(x[1:],5*np.log10(x[1:]*(1+p*x[1:]/2)/D[1:]),color=color,lw=2.6,label='Clock weight '+str(p))
d.set(xlabel='Redshift  z',ylabel='Difference from benchmark  (mag)',ylim=(-.2,1.25));d.legend(loc='upper left',frameon=False,fontsize=10)
d.set_title('D   Both clocks give the local Hubble slope',loc='left',pad=13)
fig.text(.05,.033,'C uses 123 SPARC galaxies with a catalog flat speed after cuts. D uses flat ΛCDM with Ωₘ = 0.334 at the same Hubble slope. Neither panel is a fit.',fontsize=10.6,color=ink)
fig.savefig(base/'galaxy-controls.png',dpi=140);plt.close(fig)

