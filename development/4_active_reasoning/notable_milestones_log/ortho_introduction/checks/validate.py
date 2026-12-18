# Metric convention when applicable: contrast = 2*weight - 1 (Entry 782).
"""Independent coordinate comparison, current, horizontal metric, real rank tests."""
from full import *
from engine import test
from witness import cases
from pathlib import Path
import csv

def export(name,mat):
    path=Path(__file__).parent/'matrices'
    path.mkdir(exist_ok=True)
    with open(path/(name+'.csv'),'w',newline='') as handle:
        w=csv.writer(handle)
        w.writerows(mat.tolist())

def check(point,contrast,index):
    f=tensors(point,contrast)
    g,r,m,J,E=test(point,contrast)
    W=f['frame']
    for name,mat in [('G',g),('Ric',r),('Maxwell',E),('Einstein',r-g*sp.trace(m*r)/2)]:
        assert (W.T*mat*W-f[name]).applyfunc(sp.simplify)==sp.zeros(8),name
    assert f['scalar']==sp.trace(m*r)
    X,Y,P,H=point
    cx,cp=1/sp.sqrt(1+X**2),1/sp.sqrt(1+P**2)
    s,t=1-cx**2,1-cp**2
    h,j=Y**2/(1-Y**2),H**2/(1-H**2)
    S,T,N,V,U=[f[k] for k in ('S','T','N','V','U')]
    sx,tp=2*X*cx**2,2*P*cp**2
    Dx=sx*(1-2*t)-contrast*(1-2*s)*tp
    Dp=tp*(1-2*s)-contrast*(1-2*t)*sx
    A,B=cp*sx/2,cx*tp/2
    c,d=cx*(1-2*t),cp*(1-2*s)
    wx=-X*cx*tp*V/2+(B-A)*Dx-cp*(1-2*s)*N
    wp=cx*(1-2*t)*V+(B-A)*Dp+P*cp*sx*N/2
    expected=sp.Matrix([[s*c,wp,0,c,t*d,-wx,0,d]])
    assert (S*T*J-expected).applyfunc(sp.simplify)==sp.zeros(1,8)
    assert m.extract([1,2,5,6],[1,2,5,6])==sp.diag(V/S,U/S,N/T,-U/T)
    assert m[1,5]==m[2,5]==m[5,6]==0
    for keep,vertical,expect in [
        ([0,1,2,3],[4,7],g[:4,:4]),
        ([0,1,2,3,5],[4,7],sp.diag(g[:4,:4],T/N)),
        ([0,1,2,3,5,6],[4,7],sp.diag(g[:4,:4],T/N,-T/U)),
        ([1,2,5,6],[0,3,4,7],sp.diag(S/V,S/U,T/N,-T/U))]:
        cross=g.extract(keep,vertical)
        assert g.extract(keep,keep)-cross*g.extract(vertical,vertical).inv()*cross.T==expect
    mixed=r[:4,4:]
    assert mixed.rank()==3
    assert f['residual'].rank()==8
    assert (r-E)[:4,4:].rank()==3
    if index<2:
        for name,mat in [('metric',g),('Ricci',r),('Einstein',r-g*sp.trace(m*r)/2),
                          ('Maxwell',E),('current',J),('frame',W)]:
            export(f'point{index}_{name}',mat)
    print('PASS',point,contrast,'N,V',float(N),float(V),'mixed rank',mixed.rank())

if __name__=='__main__':
    points=[(a,b) for a,b,_ in cases]+[(P1,Q(3,2)),(P2,Q(1)),((Q(2,3),Q(2,5),Q(3,5),Q(1,5)),Q(2,3)),
          ((Q(3,5),Q(-1,5),Q(3,5),Q(2,5)),Q(7,4)),((Q(1,2),Q(1,3),Q(3,4),Q(-1,2)),Q(0))]
    for i,(pt,l) in enumerate(points):check(pt,l,i)
    print('Metric, full Ricci and Einstein, Maxwell stress, all 8 current components, scalar, quotient metrics and ranks checked.')
