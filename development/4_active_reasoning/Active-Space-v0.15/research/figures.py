"""Rebuild companion and atlas figures with numerical data from the research directory."""
import os
os.environ.setdefault('MPLCONFIGDIR',os.path.abspath('.mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.ticker import MaxNLocator
from pathlib import Path
from roots import *
dst=Path('figures');dst.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.titlesize':10,'axes.titleweight':600,'axes.titlelocation':'left','axes.titlepad':8,'axes.spines.right':False,'axes.spines.top':False,'axes.labelsize':9,'axes.edgecolor':'#a7b4be','ytick.color':'#304558','xtick.color':'#304558','axes.labelcolor':'#243f53','text.color':'#17364b','pdf.fonttype':42,'legend.frameon':False,'legend.fontsize':8,'axes.axisbelow':True,'axes.grid':True,'grid.color':'#e2eaef','grid.linewidth':.6})
ink='#172f45'; blue='#147c87';red='#c34e2d';gold='#bc7d13';purple='#7862a0';gray='#687989'
def save(fig,n):
    fig.savefig(dst/(n+'.pdf'),bbox_inches='tight',pad_inches=.065)
    fig.savefig(dst/(n+'.png'),bbox_inches='tight',dpi=136);plt.close(fig)
def power(g):return (g.V**4/(G*g.M*a0))
def geom():
    f,ax=plt.subplots(1,2,figsize=(8,3.15),gridspec_kw={'width_ratios':[.8,1.35]},layout='constrained')
    a=ax[0];a.set_axis_off();a.set_aspect('equal')
    t=np.linspace(0,pi/2,180);c=.91;R=np.tan(c)
    a.plot(sin(t),cos(t),color=blue,lw=2.5);a.plot([0,0,1.57],[0,1,1],c=ink,lw=1.1)
    a.plot([0,R],[0,1],c=red,lw=1.5)
    a.plot(.22*sin(t[t<c]),.22*cos(t[t<c]),c=red)
    a.scatter([0,0,sin(c),R],[0,1,cos(c),1],s=[19,19,30,30],color=[ink,ink,blue,red],zorder=4)
    a.plot([0,sin(c)],[cos(c)]*2,'--',c=gray,lw=.85)
    a.annotate('',(R,1.15),(0,1.15),arrowprops={'arrowstyle':'<->','color':ink})
    a.text(R/2,1.215,r'$R=\ell\tan\chi$',ha='center');a.text(-.08,.46,r'$\ell$');a.text(.35,.65,r'$\ell\sin\chi$',ha='center',fontsize=8)
    a.text(.12,.25,r'$\chi$',c=red);a.text(.84,.57,'orbit',c=blue);a.text(R+.03,.89,'image',c=red)
    a.text(-.04,-.13,'centre of the sphere',fontsize=8)
    a.set(xlim=(-.14,1.69),ylim=(-.21,1.37));a.set_title('A   One orbit, two radii')
    a=ax[1];x=np.geomspace(.015,24,300);k=12
    a.plot(x,sqrt((1+3*x*x)/(x*sqrt(1+x*x))),c=gray,lw=1.15,ls=':',label='Point source')
    a.plot(x,sqrt(1/x),ls='--',c=gold,lw=1.4,label='Kepler limit')
    for j,l,col in [(1,'Newton on the image',red),(0,'Leaf exponential',blue)]:a.plot(x,sqrt(pos(U[j][0].ev(log(k),log(x)))),color=col,lw=2,label=l)
    a.axvline(1,c=ink,alpha=.35,lw=.95);a.text(1.09,2.25,r'$\chi=\pi/4$',fontsize=8)
    a.set(xscale='log',xlabel=r'Gnomonic radius $R/\ell$',ylabel=r'Speed in units of $\sqrt{GM/\ell}$',ylim=(0,3.05),xlim=(.015,24))
    a.legend(ncol=2,loc='upper right',columnspacing=.8,handlelength=1.6)
    a.set_title('B   Same mass and surface profile')
    save(f,'geometry')
    mw=pd.read_csv('milky_fit.csv')
    f,ax=plt.subplots(1,2,figsize=(8,2.9),layout='constrained',gridspec_kw={'width_ratios':[1.3,1]})
    a=ax[0];a.errorbar(mw.R,mw.V,yerr=[mw.e1,mw.e2],fmt='.',ms=4,c=ink,elinewidth=.8,label='Eilers et al.')
    a.plot(mw.R,mw.leaf,c=blue,label='Leaf fit',lw=2);a.plot(mw.R,mw.Newton,c=red,ls='--',lw=1.7,label='Newton fit')
    a.set(xlabel='Radius (kpc)',ylabel='Circular speed (km/s)',ylim=(80,255));a.legend(loc='lower left')
    a.set_title('A   Milky Way, 38 radial bins')
    a=ax[1];a.axhline(0,c=ink,lw=.8)
    a.errorbar(mw.R,mw.V-mw.leaf,yerr=[mw.e1,mw.e2],fmt='o',ms=3.5,color=ink,ecolor=blue,elinewidth=1)
    a.set(xlabel='Radius (kpc)',ylabel='Data minus leaf (km/s)');a.set_title('B   The outer decline remains')
    save(f,'milky')
D=pd.read_csv('predictions.csv')
for name in ['root','checks','active']:
    df=pd.read_csv(name+'_predictions.csv')
    assert (df.name==D.name).all() and np.allclose(D.R,df.R)
    D=pd.concat([D,df.drop(columns=['name','R'])],axis=1)
def plotgal(a,n,cv=True):
    t=D[D.name==n];r=t.R
    a.set_title(n.replace('NGC','NGC ').replace('UGC0','UGC ').replace('DDO','DDO ').replace('IC','IC '),fontsize=9,pad=4)
    if cv and t.test.any():
        a.axvspan((min(r[t.test])+max(r[~t.test]))/2,1.03*r.max(),color='#ebf3f6')
    a.plot(r,t.Newton,color=red,ls='--',lw=1.25)
    a.plot(r,t.matchedNewton,color=gold,ls=':',lw=1.35)
    a.plot(r,t.twofixedTan,color=blue,lw=1.8)
    if cv:a.plot(r,t.cv_twofixedTan,c=purple,lw=1.65,ls='-.')
    a.errorbar(r,t.V,t.e,fmt='.',ms=3.3,color=ink,elinewidth=.6,alpha=.88)
    a.set_ylim(bottom=0);a.set_xlim(0,r.max()*1.04);a.yaxis.set_major_locator(MaxNLocator(nbins=5,min_n_ticks=3));a.xaxis.set_major_locator(MaxNLocator(nbins=5))
    a.tick_params(labelsize=8)
def leg(f,y):
    handles=[Line2D([0],[0],color=c,ls=ls,lw=1.65,label=l) for c,ls,l in [(blue,'-','Leaf fit'),(purple,'-.','Outer forecast'),(gold,':','Newton, same image'),(red,'--','Newton, catalog')]]
    f.legend(handles=handles,ncol=4,loc='upper center',bbox_to_anchor=(.5,y),handlelength=2.2,columnspacing=1.3)
def curves():
    f,A=plt.subplots(4,2,figsize=(7.8,8.55))
    f.subplots_adjust(top=.94,left=.11,bottom=.064,right=.984,hspace=.52,wspace=.21)
    for a,n in zip(A.flat,pilot):plotgal(a,n)
    leg(f,1.0);f.supxlabel('Gnomonic radius (kpc)',fontsize=10,y=.005);f.supylabel('Circular speed (km/s)',fontsize=10,x=.013);save(f,'pilot')
    names=D.name.unique()
    with PdfPages(dst/'Rotation-Atlas.pdf') as pdf:
        for i in range(0,len(names),12):
            f,A=plt.subplots(4,3,figsize=(10.4,11.7));f.subplots_adjust(left=.085,right=.975,top=.891,bottom=.093,wspace=.28,hspace=.47)
            f.text(.065,.963,'SPARC   /   Projected rotation curves',fontsize=16,fontweight='bold')
            f.text(.972,.963,'%02d    /    15'%(i//12+1),ha='right',fontsize=11)
            for j,a in enumerate(A.flat):
                if i+j>=len(names):a.set_axis_off()
                else:plotgal(a,names[i+j])
            leg(f,.947)
            f.supxlabel('Gnomonic radius (kpc)',fontsize=10,y=.05);f.supylabel('Circular speed (km/s)',fontsize=10,x=.01)
            f.text(.055,.018,'Points and errors from SPARC (Lelli et al. 2016). Two nonnegative exponentials in tan χ, fixed catalog mass. Shading marks the test radii for N ≥ 9.',fontsize=8)
            pdf.savefig(f);plt.close(f)
def sky():
    s=pd.read_csv('sn_predictions.csv');f,ax=plt.subplots(1,2,figsize=(8,3.15),layout='constrained')
    tf=pd.read_csv('TF.csv');a=ax[0]
    sc=a.scatter(tf.V,tf.M*1e9,c=np.log10(tf.h),cmap='viridis',s=17,alpha=.94,edgecolor='white',lw=.3)
    v=np.geomspace(16,389,100);a.plot(v,v**4/(a0*G)*1e9/10**tf.offset.mean(),color=red,lw=1.6,label='Slope four')
    a.set(xscale='log',yscale='log',ylabel=r'Inferred baryonic mass ($M_\odot$)',xlabel='Catalog flat speed (km/s)')
    a.legend(loc='upper left');a.set_title('A   Projected labels, 123 galaxies')
    a.text(.97,.025,'Color tracks disk scale length',transform=a.transAxes,ha='right',fontsize=7.5)
    a=ax[1];z=np.geomspace(.01001,2.27,300);r=np.log1p(z)
    for tag,key,x,col,ls,l in [('boost','boost',.0,red,'--','Boost ruler'),('half','angle',.5,blue,'-','Angular ruler')]:
        a.plot(z,5*np.log10(rad(r,key,x)/rad(r,'flat'))+snfit(s,key,x)[0]-snfit(s,'flat')[0],c=col,ls=ls,lw=1.8,label=l)
    a.axhline(0,c=ink,lw=1)
    for l,h in zip(np.geomspace(.01,2.28,16)[:-1],np.geomspace(.01,2.28,16)[1:]):
        t=s[s.zHD.between(l,h)];w=t.m_b_corr_err_DIAG**-2
        if len(t):a.errorbar(np.average(t.zHD,weights=w),np.average(t.flat,weights=w),yerr=1/sqrt(w.sum()),fmt='o',c=ink,ms=3.6,elinewidth=.9)
    a.set(xscale='log',ylabel='Magnitude relative to flat reference',xlabel='Redshift',ylim=(-.18,.36))
    a.legend(loc='upper left');a.set_title('B   Pantheon+ distance shape')
    save(f,'sky')
def score():
    f,ax=plt.subplots(1,2,figsize=(8,3.55),layout='constrained',gridspec_kw={'width_ratios':[1.22,1]})
    a=ax[0];x=pd.concat([pd.read_csv(i+'.csv') for i in ['fits','roots','sensitivity','active','soft']])
    p=x.groupby('tag')[['testsse','nt']].sum()
    k=['massSin','massTan','twofixedSin','twofixedTan','narrow','minus','projected','Hlabel','soft','softH'];l=['Single sine','Single tangent','Two sine','Two tangent','Two, scales ≤ ℓ','Lift overlap','Exact TF label','Exact H label','TF with scatter','H with scatter']
    v=np.sqrt((p.testsse/p.nt).loc[k]);y=np.arange(len(k))
    a.barh(y,v,color=[blue]*5+[purple]*3+[gold]*2,height=.62);a.set_yticks(y,l,fontsize=8);a.invert_yaxis();a.set_xlim(0,33)
    a.set_xlabel('Outer RMS error (km/s)')
    for j,w in enumerate(v):a.text(w+.4,j,'%.1f'%w,fontsize=8,va='center')
    a.set_title('A   Predicting 1,079 outer speeds')
    a=ax[1];u=x[x.tag=='twofixedTan'].dropna(subset=['test']).set_index('name');t=x[x.tag=='massTan'].set_index('name').loc[u.index]
    y=sqrt(u.testsse/u.nt);x1=sqrt(t.testsse/t.nt);a.scatter(x1,y,c=np.where(y<x1,blue,red),s=14,alpha=.75)
    a.plot([.13,180],[.13,180],c=ink,ls='--',lw=1)
    a.set(xscale='log',yscale='log',xlabel='One scale (km/s)',ylabel='Two scales (km/s)',xlim=(.15,160),ylim=(.15,160));a.set_title('B   Each galaxy counts once')
    save(f,'testing')
if __name__=='__main__':geom();curves();sky();score()
