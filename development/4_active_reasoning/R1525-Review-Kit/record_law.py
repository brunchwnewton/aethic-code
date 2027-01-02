"""Independent audit of a possible extension to R1525, without the archive code.
Use python record_law.py [--plot]. numpy required, matplotlib only for --plot.
Units: radius=1. Coordinate convention rho_EO=(x-iy)/2.
"""
from math import sqrt, tanh, cosh, sinh, atanh, asinh, log, pi
import numpy as np, sys
rng=np.random.default_rng(152501)
err={}; count={}
def ck(name,a,b,tol=5.e-10):
    delta=float(np.max(np.abs(np.array(a)-np.array(b))))
    err[name]=max(err.get(name,0.),delta)
    count[name]=count.get(name,0)+1
    assert delta<tol, (name,delta,a,b)
def hyper(u): return 2*u/(1-abs(u)**2)
def inv(v): return v/(1+np.sqrt(1+abs(v)**2))
def vxyz(D): return np.array([2*D[0,1].real,-2*D[0,1].imag,(D[0,0]-D[1,1]).real])
def state(v):
    x,y,z=v
    return .5*np.array([[1+z,x-1j*y],[x+1j*y,1-z]])
def R(v):
    return S*(v[0]+1j*v[1]/C**4)/a
def cost(t,c):
    return (1+c)*np.log(np.cosh(t-rho))+(1-c)*np.log(np.cosh(t+rho))
def eng(t,c):return .5+1.5*(C*np.cosh(2*t)-c*S*np.sinh(2*t))
def combine(t,c,l):
    return 2*(np.sinh(2*t)-c*S)/(np.cosh(2*t)+C)+3*l*(C*np.sinh(2*t)-c*S*np.cosh(2*t))
# Direct, uniform disk quadrature. Generate chance and energy operator matrices
# on the even/odd orthonormal basis by combining coherent pair kernels.
nodes,w=np.polynomial.legendre.leggauss(56)
z=np.sqrt((nodes[:,None]+1)/2)*np.exp(2j*np.pi*np.arange(192)/192)
w=w[:,None]/384
def direct(p):
    vals=np.array([[(p-1)*(1-r*r)**3/((1-bra*z)**p*(1-bra*ket)**(3-p)*(1-ket*z.conj())**p)
               for ket in (r,-r)] for bra in (r,-r)])
    B=np.array([[1,1],[1,-1]])/np.sqrt(2*np.array([1+q,1-q]))
    return np.einsum('ai,abnm,bj->ijnm',B,vals,B)
def density(M,D):return np.einsum('ijnm,ji->nm',M,D).real
def Dtrial(u):return abs(1-u.conjugate()*z)**2/(1-abs(u)**2)
def disk(M,D):
    P=density(M,D)
    ck("quadrature normalization",np.sum(w*P),1)
    assert P.min()>-1.e-12
    u=inv(R(vxyz(D)))
    Gd=density(G,D)
    ck("selected coordinate equals energy dipole", (2/3)*np.sum(w*Gd*z),hyper(u))
    ck("whole supported family H minus B",np.sum(w*Gd*(1-abs(z)**2)),1)
    ck("even moment on full support", np.sum(w*P*z**4),r**4)
    ck("odd moment on full support",np.sum(w*P*z**3),r**3*(vxyz(D)[0]+1j*q*vxyz(D)[1])/a)
    ck("stationary lift balance from quadrature",np.sum(w*P*(z-u)/(1-u.conjugate()*z)),0)
    return u
def check_decomp(probs,vecs,target,expected=None):
    ck("normalized ensemble",sum(probs),1)
    ck("ensemble recovers density",np.average(vecs,axis=0,weights=probs),target)
    xs=np.array([R(v) for v in vecs])
    ck("affine reference coordinate",np.average(xs,weights=probs),R(target))
    var=np.average(abs(xs-R(target))**2,weights=probs)
    assert -1.e-10<=var<=S*S*(1-abs(c)**2)+1.e-10
    if expected is not None:ck("sharp variance endpoints",var,expected)
    return var
for r in (.16,.5,.67):
    rho=atanh(r); S=sinh(2*rho); C=cosh(2*rho); q=C**-3; a=sqrt(1-q*q)
    P,G=direct(2),direct(3)
    Dp=np.diag([1,0]); Dm=np.diag([0,1])
    for sign,D in [(1,Dp),(-1,Dm)]:
        disk(P,D)
        ck("conditional parity energy",np.sum(w*density(G,D)*Dtrial(r)),2+1.5*S*S/(1+sign*q))
    for c in (0.,.5,1.,1j,-.35,.4-.6j,.11j,-1.,.6+.8j):
        target=np.array([a*c.real,a*c.imag,q]); D=state(target)
        ck("entanglement identity",4*np.linalg.det(D),(1-q*q)*(1-abs(c)**2))
        u=disk(P,D); g=c.real+1j*c.imag/C**4
        ck("unread chance selector",hyper(u),S*g)
        f=density(P,D); f0=density(P,state([a,0,q]))
        ck("antipodal histogram",f+np.roll(f,96,axis=1),f0+np.roll(f0,96,axis=1))
        U=density(G,D)
        v=(S/C)*g; uE=v/(1+sqrt(1-abs(v)**2))
        ck("energy minimum",np.sum(w*Dtrial(uE)*U),.5+1.5*sqrt(1+(1-abs(g)**2)*S*S))
        ck("energy at old target",np.sum(w*Dtrial(r)*U),2+1.5*S*S*(1-c.real))
        ck("energy stationarity by quadrature",np.sum(w*U*(z-uE)*(1-uE*z.conjugate())),0)
        # All ensembles of this matrix lie in the same support.  Generate
        # explicit optimal pairs and also random 2,3,4,5-outcome POVMs.
        for axis in (0,2):
            B=sqrt(max(0.,1-sum(target[j]**2 for j in range(3) if j!=axis)))
            one,two=target.copy(),target.copy()
            one[axis],two[axis]=B,-B
            p=(1+target[axis]/B)/2 if B>1.e-7 else .5
            if B<1.e-7:one,two=target.copy(),target.copy()
            check_decomp([p,1-p],[one,two],target,S*S*(1-abs(c)**2) if axis==0 else 0)
            for o in [one,two]:disk(P,state(o))
        # Use the actual 2-by-2 preparation matrix and rotate only the recorder.
        A=np.array([[sqrt((1+q)/2),0],[c*sqrt((1-q)/2),sqrt((1-abs(c)**2)*(1-q)/2)]])
        ck("partial trace",A@A.conjugate().T,D)
        for j in range(40):
            n=2+j%4
            U=np.linalg.qr(rng.normal(size=(n,2))+1j*rng.normal(size=(n,2)))[0]
            bs=(A@U.conjugate().T).T
            ps=np.sum(abs(bs)**2,axis=1)
            vs=np.array([vxyz(np.outer(b,b.conj())/p) for b,p in zip(bs,ps)])
            check_decomp(ps,vs,target)
            if j==0:
                for v in vs:disk(P,state(v))
        if c==.5 and r==.5:
            print('r=c=1/2: uP, uE, xP, xE, var max, Umin')
            print(u,uE,atanh(float(u.real)),atanh(float(uE.real)),S*S*(1-abs(c)**2),.5+1.5*sqrt(1+(1-abs(g)**2)*S*S))
    for c in (.2,.5,.95):
        tP=.5*asinh(c*S); tE=.5*atanh(c*S/C)
        assert 0<tE<tP<rho
        ck("recovered C",sinh(2*tP)/tanh(2*tE),C)
        for gamma in (0,.01,.1,1.,10.):
            lo,hi=tE,tP
            for _ in range(65):
                t=(lo+hi)/2
                if combine(t,c,gamma)<0:lo=t
                else:hi=t
            ck("joint stationarity",combine(t,c,gamma),0)
            ck("joint variation finite difference",((cost(t+1.e-5,c)-cost(t-1.e-5,c))+gamma*(eng(t+1.e-5,c)-eng(t-1.e-5,c)))/2.e-5,0,5.e-8)
            if c==.5 and r==.5:print("gamma, t, u",gamma,t,tanh(t))
    print("r",r,"parity probabilities", (1+q)/2,(1-q)/2,"energies", 2+1.5*S*S/(1+q),2+1.5*S*S/(1-q))
for k in err: print(k, count[k], 'checks; max absolute residual %.3g'%err[k])
print('OK',len(err),'check groups.', 'Random POVMs:',3*9*40)


if '--plot' in sys.argv:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from pathlib import Path
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,
           'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
           'axes.spines.bottom':False,'xtick.major.size':0,'ytick.major.size':0})
    navy='#152F45'; blue='#115BA6'; teal='#087266'; gray='#456073'
    fig,axes=plt.subplots(1,2,figsize=(12.2,5.75))
    fig.subplots_adjust(left=.070,right=.962,top=.73,bottom=.22,wspace=.265)
    fig.text(.033,.914,"One event histogram, different reference predictions",weight='bold',size=20,color=navy)
    fig.text(.035,.855,"Lowest photon at r = ½   ·   Real overlap between the even and odd markers   ·   Original view held fixed",size=11.8,color=gray)
    s=np.linspace(0,1,501)
    S=4/3; C=5/3
    P=np.tanh(.5*np.arcsinh(s*S)); E=np.tanh(.5*np.arctanh(s*S/C))
    V=S*S*(1-s*s)
    def axes_style(ax,label,ymax,ticks):
        ax.set_xlim(-.01,1.012);ax.set_ylim(0,ymax);ax.set_yticks(ticks)
        ax.set_xticks([0,.25,.5,.75,1],['0','¼','½','¾','1'])
        ax.grid(axis='y',color='#dfe8ed');ax.set_axisbelow(True)
        ax.set_title(label,loc='left',pad=12,color=navy,weight='bold',fontsize=13)
        ax.tick_params(colors=gray,pad=6)
        ax.set_xlabel('Marker overlap',color=navy,labelpad=8)
        ax.axvline(.5,color='#A3B9C7',linestyle='--',linewidth=1.1)
    ax=axes[0];axes_style(ax,'A    Selected reference, ball coordinate',.525,[0,.1,.2,.3,.4,.5])
    ax.fill_between(s,P,E,color='#eaf0fa')
    ax.plot(s,P,color=blue,lw=2.6);ax.plot(s,E,color=teal,lw=2.6,ls=(0,(5,2)))
    ax.text(.06,.402,'Lift likelihood',color=blue,weight='bold')
    ax.text(.63,.113,'Least energy',color=teal,weight='bold')
    for Y,col,dx,dy in [(P,blue,-.119,.028),(E,teal,.023,-.04)]:
        ax.scatter(.5,Y[250],s=48,ec='white',facecolor=col,zorder=6)
        ax.text(.5+dx,Y[250]+dy,'%.3f'%Y[250],color=col,weight='bold')
    ax=axes[1];axes_style(ax,'B    Variance across recorder outcomes',1.87,[0,.4,.8,1.2,1.6])
    ax.fill_between(s,0,V,color='#e0eeeb')
    ax.plot(s,V,lw=2.6,color=teal)
    ax.scatter(.5,V[250],s=48,ec='white',facecolor=teal,zorder=6)
    ax.text(.52,1.386,'4/3',weight='bold',color=teal)
    ax.text(.07,1.345,'Maximum',weight='bold',color=teal)
    ax.text(.08,.69,'Attainable range',weight='bold',color=navy)
    ax.text(.08,.53,r'for $R=2u_P/(1-|u_P|^2)$',color=navy)
    ax.plot([0,1],[0,0],color=navy,lw=2.5)
    fig.text(.036,.046,'The same unread state permits different conditional spreads. The mean of R is fixed for every way of reading the marker.',color=gray,size=11.1)
    fig.savefig(Path(__file__).with_name('R1525-Reference-Selection.png'),dpi=165,facecolor='white')

