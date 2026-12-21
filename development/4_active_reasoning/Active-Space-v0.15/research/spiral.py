"""Crossing orbits and an ordered-record screen. Dimensionless units of v46.2 XXXIX.7."""
import os
os.environ.setdefault('MPLCONFIGDIR',os.path.abspath('.mpl'))
import numpy as np
from numpy import sin,cos,pi,arcsin,sqrt
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from functools import lru_cache
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
from itertools import permutations
P=Path('figures');P.mkdir(exist_ok=True)
@lru_cache(None)
def orbit(j,eps):
    l=sqrt(j)
    def H(s):return .5*j/s**2-1/s+2*s
    s0=brentq(lambda s: s+2*s**3-j,1e-5,1.)
    chi=arcsin(brentq(lambda s:H(s)-(.5*j+1+eps),1e-5,s0))
    def eq(t,y):return y[0]-pi/2
    eq.terminal=True
    def rhs(t,p):
        x,y,a=p;r=sin(x)
        return y,cos(x)*(j/r**3-1/r**2-2),l/r**2
    sol=solve_ivp(rhs,(0,100),[chi,0.,0.],rtol=2e-12,atol=2e-14,method='DOP853',events=eq,dense_output=True)
    assert sol.status==1
    t=np.linspace(0,sol.t[-1],4000)
    x,v,a=sol.sol(t)
    assert max(abs(.5*v*v+H(sin(x))-(.5*j+1+eps)))<1e-9
    return x,v,a,t
def sweep(e,j=2):return 2*orbit(j,e)[2][-1]
for j in [1.,2.,2.8]:
    root=lambda y:brentq(lambda e:sweep(e,j)-2*pi-np.deg2rad(y),.03,.5)
    b=root(0)
    print('L2, resonance, ±10deg window, gap for two adjacent passages (kpc independent)',j,b,root(10),root(-10),np.rad2deg(sweep(b,j)+pi)%360)
    if j==2:res=b
assert abs(res-.1557)<5e-5
print('L2=2, .05, rotation to equator degrees',np.rad2deg(sweep(.05)/2))
# Current sign and Bloch trace independence of the arbitrary lift signs.
pa=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def pr(r):return (np.eye(2)+np.einsum('a,aij->ij',r,pa))*.5
r=np.random.default_rng(552)
for _ in range(400):
    v=r.normal(size=(3,3));v/=np.linalg.norm(v,axis=1)[:,None]
    a,b,c=v;A,B,C=map(pr,v)
    assert np.allclose((A@B-B@A)/1j,pr(np.cross(a,b))-.5*np.eye(2))
    assert np.allclose(4*np.trace(C@A@B).imag,c@np.cross(a,b))
    area=np.cross(a,b)+np.cross(b,c)+np.cross(c,a)
    assert np.allclose(area,np.cross(b-a,c-a))
    assert abs(np.dot(area,b-a))<1e-12
print('400 ordered triangle and parity checks passed')
plt.rcParams.update({'font.size':9,'axes.titlesize':10,'axes.titleweight':'bold','text.color':'#17364b','pdf.fonttype':42})
f,ax=plt.subplots(1,3,figsize=(8.7,3.4))
f.subplots_adjust(top=.85,bottom=.22,wspace=.1,left=.025,right=.98)
blue='#0a7f87';red='#bc4b32'
for a,e,title,branches,asym in zip(ax,[.05,res,res],['A   One crossing','B   Resonance','C   Selective visibility'],[1,2,2],[0.,0.,.88]):
    x,v,phi,t=orbit(2,e); R=np.tan(x); ok=R<9
    for rr in [3,6,9]:a.add_patch(plt.Circle((0,0),rr,fill=False,color='#dae1e4',lw=.6))
    for cycle in range(branches):
        for s,th,col in [(-1,2*phi[-1]-phi+pi,red),(1,phi,blue)]:
            z=(R*np.exp(1j*(th+cycle*(2*phi[-1]+pi))))[ok]
            a.plot(z.real,z.imag,lw=1.85,c=col,alpha=1 if s==1 else 1-asym)
            k=int(.55*len(z));p,d=z[k],z[k+s*50]
            a.annotate('',(d.real,d.imag),(p.real,p.imag),arrowprops=dict(arrowstyle='->',color=col,lw=1.5,alpha=1 if s==1 else 1-asym))
    a.plot(0,0,'o',ms=3,c='#1b2d40');a.set(xlim=(-9.4,9.4),ylim=(-9.4,9.4),aspect='equal')
    a.set_title(title,loc='center');a.axis('off')
    a.text(.5,-.06,['One pass of each hand','Two passes of each hand','Same dynamics as B'][list(ax).index(a)],transform=a.transAxes,ha='center',fontsize=8.5)
f.text(.2,.042,'Outward',color=blue,fontweight='bold');f.text(.37,.042,'Returning',color=red,fontweight='bold')
f.text(.56,.042,'Rings at 3, 6 and 9 leaf radii',fontsize=8.5)
f.savefig(P/'spiral.pdf',bbox_inches='tight');f.savefig(P/'spiral.png',dpi=150,bbox_inches='tight')

