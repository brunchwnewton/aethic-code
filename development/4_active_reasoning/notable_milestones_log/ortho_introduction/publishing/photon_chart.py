"""Create the inline diagram showing the candidate angle and the neutral response."""
from pathlib import Path
from math import sin,cos,radians,exp
from html import escape
here=Path(__file__).resolve().parent
P='#08605d'; K='#17393d'; C='#a74c23'; L='#ceded7'; T='#455f60'; B='#fffdf7'
A=['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 625" width="920" height="625" style="max-width:100%;height:auto;display:block;margin:auto" font-family="DejaVu Sans,sans-serif" font-size="18" fill="#193b3e" role="img" aria-labelledby="phc-name phc-description">
<title id="phc-name">How one line sees the photon and the Z</title>
<desc id="phc-description">The two candidate photon profiles enclose sixty degrees. The central direction bisects them. The illustrated photon and Z have vanishing mixed quadratic response. Changing line weights suppresses the opposite contribution on the right side of the graph.</desc>
<rect width="920" height="625" fill="#faf9f1"/>
<rect x="22" y="114" width="382" height="404" rx="8" fill="#fffefa" stroke="#ccdad3"/>
<rect x="418" y="114" width="479" height="404" rx="8" fill="#fffefa" stroke="#ccdad3"/>
''']
def text(x,y,msg,sz=17,col=K,bold=False,align='start',font='DejaVu Sans,sans-serif'):
 A.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{sz}" fill="{col}" font-weight="{"bold" if bold else "normal"}" text-anchor="{align}" font-family="{font}">{escape(msg)}</text>')
def path(pts,col=K,w=2,fill='none',style=''):
 d='M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)
 A.append(f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {style}/>')
def dot(p,c,r=5):
 A.append(f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r="{r}" fill="{c}"/>')
text(32,32,'PROJECTIVE GRAVITY     /     P1      •      PROPOSED LINE RESPONSE',14,P,True)
text(31,81,'How a single line sees the photon and the Z',34,K,font='DejaVu Serif,serif')
text(43,150,'01   The weak angle',20,P,True)
text(43,178,'Uniform weight on the internal lines',15,T)
origin=(83,447)
def V(deg,r):return (origin[0]+cos(radians(deg))*r,origin[1]-sin(radians(deg))*r)
path([V(j,199) for j in range(91)],L,1.8)
for deg,co,r in [(0,P,199),(30,C,199),(60,P,199),(90,K,199)]:
 path([origin,V(deg,r)],co,3)
 dot(V(deg,r),co)
path([V(i,80) for i in range(31)],C,2)
path([V(i,80) for i in range(30,61)],C,2)
path([(83,429),(101,429),(101,447)],K,1.8)
text(193,425,'30°',17,C,True)
text(153,373,'30°',17,C,True)
text(65,231,'Z',18,K,True)
text(192,268,'Other photon',16,P,True)
text(266,344,'Shared',16,C,True);text(266,363,'direction',16,C,True)
text(204,475,'Selected photon',16,P,True)
text(440,150,'02   Where cancellation fails',20,P,True)
text(440,178,'Contribution to the mixed response, before normalization',14,T)
X=lambda t:491+370*t
Y=lambda f:298-137*f
for v in [1/3,0,-.5,-1.]:
 path([(X(0),Y(v)),(X(1),Y(v))],L,1)
 text(X(0)-10,Y(v)+5,{1/3:'⅓',0:'0',-.5:'−½',-1:'−1'}[v],15,T,align='end')
for v in [0,1/3,2/3,1.]:
 path([(X(v),223),(X(v),Y(-1))],L,1)
 text(X(v),Y(-1)+23,{0:'0',1/3:'⅓',2/3:'⅔',1:'1'}[v],16,T,align='middle')
text((X(0)+X(1))/2,491,'Charged-slot weight  t',16,T,align='middle')
def profile(t):return t*(2-3*t)
for start,end,color in [(0,120,'#c9e7dc'),(120,180,'#f5d9c7')]:
 path([(X(start/180),Y(0))]+[(X(j/180),Y(profile(j/180))) for j in range(start,end+1)]+[(X(end/180),Y(0))],color,0,color)
path([(X(0),Y(0)),(X(1),Y(0))],T,1.3)
path([(X(j/180),Y(profile(j/180))) for j in range(181)],P,3.1)
path([(X(j/180),Y(profile(j/180)*exp(-4*(j/180)**2))) for j in range(181)],C,3.2,style='stroke-dasharray="7 5"')
path([(447,208),(478,208)],P,3.1)
text(487,213,'Fixed weights',15,P,True)
path([(645,208),(676,208)],C,3,style='stroke-dasharray="7 5"')
text(684,213,'Readjusted, x = 2',15,C,True)
A.append('<rect x="494" y="324" width="196" height="107" rx="4" fill="#fffefa"/>')
text(498,345,'Fixed areas',15,K,True)
text(498,370,'+4/27 and −4/27',17,T)
text(498,405,'Readjusted areas',15,C,True)
text(498,429,'+0.0937 and −0.0068',16,T)
text(32,556,'Photon overlap is ½. The selected photon and the Z are perpendicular.',18,P,True)
text(32,586,'The green curve integrates to zero. Weighting each line by exp(−4t²) reduces the negative',17,T)
text(32,609,'contribution more strongly. A neutral response remains in this model.',17,T)
A.append('</svg>')
(here/'photon_plot.inc').write_text('\n'.join(A))

