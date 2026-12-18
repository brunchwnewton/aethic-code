"""Regenerate scale_plot.inc from the historical benchmark via python publishing/record_chart.py."""
import sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'checks'))
from record_running import runner,quarter,weak
import numpy as np
a=runner(2)
mu=quarter(a)
x=np.geomspace(200,16000,260)
def xx(m):return 71+473*np.log(m/200)/np.log(80)
def yy(q):return 190-(q-.233)*132/.027
def zz(q):return 451-(q-.04)*155/.10
def shapes(x,y):
    return ' '.join(('M' if i==0 else 'L')+'%.2f %.2f'%(xx(m),w) for i,(m,w) in enumerate(zip(x,y)))
p='#09615f'; c='#984720'; u='#2e4550'; l='#d7e3db'
A=['''<figure aria-label="Two-loop running of the gauge ratio and quartic" style="margin:1.6em 0;padding:12px 6px;border:1px solid #b7ceca;background:#fffefa;break-inside:avoid">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 590 542" role="img" aria-labelledby="scale-figure scale-sub" font-size="15" font-family="DejaVu Sans,sans-serif" fill="#243e41" style="display:block;margin:0 auto;width:100%;height:auto;max-width:670px">
<title id="scale-figure">At the gauge crossing the two scalar estimates differ</title>
<desc id="scale-sub">At 3.96 TeV the two-loop Standard Model gauge ratio reaches 0.25. The running quartic is 0.0778 while the locked potential gives an effective curvature of 0.1242.</desc>
<rect width="590" height="542" fill="#fffefa"/>''']
def txt(x,y,t,anchor='start',color=u,size=15,w='normal'):
 A.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{color}" font-size="{size}" font-weight="{w}" text-anchor="{anchor}">{t}</text>')
def line(x1,y1,x2,y2,col=l,width=1,dash=''):
 A.append(f'<path d="M{x1:.2f} {y1:.2f}L{x2:.2f} {y2:.2f}" fill="none" stroke="{col}" stroke-width="{width}" {dash}/>')
def curve(q,col):
 A.append(f'<path d="{shapes(x,q)}" fill="none" stroke="{col}" stroke-width="3.4" stroke-linecap="round"/>')
def dot(x,y,col):
 A.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5.5" stroke="#fffefa" stroke-width="1.5" fill="{col}"/>')
txt(18,30,'01    Weak mixing fraction',color=p,size=19,w='bold')
txt(18,256,'02    Scalar response',color=p,size=19,w='bold')
for y in [.235,.24,.245,.25,.255,.26]:
 txt(59,yy(y)+5,f'{y:.3f}','end',color=c if y==.25 else u)
 line(71,yy(y),544,yy(y),col=c if y==.25 else l)
for y in [.04,.06,.08,.10,.12,.14]:
 txt(59,zz(y)+5,f'{y:.2f}','end')
 line(71,zz(y),544,zz(y))
for m in [200,500,1000,2000,4000,8000,16000]:
 for top,btm in [(58,190),(296,451)]:
  if m!=4000:line(xx(m),top,xx(m),btm)
 txt(xx(m),473,f'{m/1000:g}','middle')
 txt(xx(m),212,f'{m/1000:g}','middle')
xc=xx(mu)
for top,btm in [(45,190),(291,451)]:
 line(xc,top,xc,btm,u,1.5,'stroke-dasharray="4 4"')
g=np.array([a(m) for m in x]).T;f=weak(g);h=(g[0]**2+g[1]**2)*(1+np.sqrt(1-f))/8
curve(yy(f),p);dot(xc,yy(.25),p)
txt(xc-11,78,'3.96 TeV','end',u,17,'bold')
txt(xc+10,yy(.25)+23,'¼ boundary',color=c,size=16)
curve(zz(g[4]),p);curve(zz(h),c)
v=a(mu)
w=(v[0]**2+v[1]**2)*(1+np.sqrt(.75))/8
for q,col in [(v[-1],p),(w,c)]:dot(xc,zz(q),col)
txt(82,zz(w)-11,'Locked curvature',color=c,w='bold')
txt(xc+12,zz(w)+20,f'{w:.4f}',color=c,w='bold')
txt(86,zz(.073),'Running quartic',color=p,w='bold')
txt(xc+12,zz(v[-1])-11,f'{v[-1]:.4f}',color=p,w='bold')
txt(306,508,'Scale in TeV   ·   logarithmic axis','middle',u,16)
A.append('''</svg><figcaption style="margin:0 12px 12px;color:#3a534f;font:14px/1.5 system-ui">Two-loop benchmark. The vertical guide uses the gauge crossing alone. The copper curve evaluates the locked formula with the running gauge couplings at each scale. Only the marked point imposes the quarter boundary.</figcaption></figure>''')
(here/'scale_plot.inc').write_text('\n'.join(A))

