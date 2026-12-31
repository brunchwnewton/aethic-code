"""Rebuild the illustrative figure using Matplotlib and NumPy.
Run with the accompanying Joint-Conditioning-Results.txt in the current directory."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
from pathlib import Path
res=Path("Joint-Conditioning-Results.txt").read_text().splitlines()
def vals(key,n):
    return [float(i) for i in next(line for line in res if line.startswith(key)).split()[-n:]]
tau=vals("Split light",3)[2]
lo,hi=vals('Tau endpoints',2)
p,s,f,_=vals('Illustrative Z3',4)
ink='#162F40'; teal='#007C70'; violet='#70549C'; yellow='#B95C17'
fig=plt.figure(figsize=(11.4,7.4),facecolor='#FBFAF6')
def ft(x,y,t,k=11,c=ink,b='normal'):
    fig.text(x,y,t,color=c,fontsize=k,weight=b)
ft(.045,.933,'One angular distribution, two different comparisons',21,b='bold')
ft(.045,.887,'A conditional model for the weak angle and the charged-lepton masses',13)
ft(.045,.818,'A   The weak readout sees three directions',12,b='bold')
ft(.535,.818,'B   A three-step comparison sees one',12,b='bold')
u=np.linspace(0,2*np.pi,361)
for i in range(2):
    ax=fig.add_axes([.057+.49*i,.465,.195,.324])
    ax.set_aspect('equal')
    ax.set(xlim=(-1.15,1.15),ylim=(-1.15,1.15))
    ax.axis('off')
    ax.plot(np.cos(u),np.sin(u),color='#C4D4D1',lw=1.7)
    for j in ([1,-1,0] if not i else [0]):
        a=2*np.pi*j/3
        col=yellow if j else (teal if not i else violet)
        ax.annotate('',xy=(np.cos(a),np.sin(a)),xytext=(0,0),arrowprops=dict(arrowstyle='-|>',lw=2.4,color=col,mutation_scale=16))
        ax.scatter([np.cos(a)],[np.sin(a)],s=48,color=col,zorder=3)
    ax.scatter([0],[0],s=16,c=ink,zorder=5)
ft(.261,.714,r'$\xi=0^\circ,\ \pm120^\circ$',14,teal,'bold')
ft(.261,.655,'Fitted weights',10)
ft(.261,.618,f'{100*(1-p):.2f}% and 2 × {100*p/2:.2f}%',11,ink,'bold')
ft(.261,.548,r'$|\langle e^{i\xi}\rangle|$'+f'  ≈  {s:.5f}',13,teal)
ft(.751,.714,r'$3\xi=0^\circ,\ \pm360^\circ$',14,violet,'bold')
ft(.751,.655,'The three centers coincide.',10)
ft(.751,.612,'Only their small spread remains.',10)
ft(.751,.548,r'$|\langle e^{3i\xi}\rangle|$'+f'  ≈  {f:.9f}',12,violet)
ft(.045,.443,'Branch centers are shown without their tiny angular widths. The harmonic assignments are assumptions.',10,'#476073')
ft(.045,.365,'C   Two ways of correcting the squared mass law',13,b='bold')
ax=fig.add_axes([.291,.146,.652,.178],facecolor='#FBFAF6')
ax.axvspan(1776.84,1777.02,color='#DDEAE7')
ax.axvline(1776.93,ls='--',lw=1.6,c='#466979')
ax.set_ylim(-.6,1.6)
ax.scatter([tau],[1],s=78,c=teal,zorder=3)
ax.plot([lo,hi],[0,0],lw=9,solid_capstyle='butt',c=violet)
ax.text(tau-.004,1,f'{tau:.4f}',va='center',ha='right',color=teal,fontsize=11,weight='bold')
ax.text((lo+hi)/2,-.4,f'{lo:.4f} – {hi:.4f}',ha='center',fontsize=10.4,color=violet,weight='bold')
ax.set_xlim(1776.81,1777.05)
ax.set_xticks(np.arange(1776.81,1777.051,.03))
ax.xaxis.set_major_formatter(FormatStrFormatter('%.2f'))
ax.set_yticks([1,0],['Finite partner mass','Average after squaring'])
ax.tick_params(axis='both',colors=ink,labelsize=10)
ax.tick_params(axis='y',length=0,pad=17)
for side in ['left','right','top']:ax.spines[side].set_visible(False)
ax.spines['bottom'].set_color('#466979')
ft(.045,.052,'Tau mass in MeV. Shading shows the PDG 2026 interval of 1776.93 ± 0.09 MeV. Both models use electron and muon inputs.',10)
fig.savefig('Joint-Conditioning-Figure.png',dpi=155)

