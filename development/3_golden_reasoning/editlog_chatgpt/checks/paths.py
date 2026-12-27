"""Independent exact low-noise check via dynamic programming on the tournament tree.

A state carries the least sum of squared score gaps across upsets and its
leading coefficient. Units are hundredths of the level, squared. A loss at gap
g/100 contributes exp(-lambda^2*g^2/20000)*100/(sqrt(2*pi)*lambda*g).
For equal exponential cost, fewer upsets prevail. Ties receive weight 1/2.
"""
from fractions import Fraction as Q
from math import comb
from collections import defaultdict
gaps=(0,20,145,290)
cap=(17,10,4)
def save(table,key,path):
    prev=table.get(key)
    if prev is None or path[:2]<prev[:2]:
        table[key]=path
    elif path[:2]==prev[:2]:
        table[key]=(*prev[:2],prev[2]+path[2])
def join(a,b):
    return a[0]+b[0],a[1]+b[1],a[2]*b[2]
def match(w,l):
    g=gaps[l]-gaps[w]
    return (g*g,1,Q(1,g)) if g>0 else (0,0,Q(1,2) if not g else Q(1))
def merge(home,away):
    out={}
    for (l,a,_),ha in home.items():
        for (r,b,_),hb in away.items():
            z=tuple(x+y for x,y in zip(l,r))
            if any(v>u for v,u in zip(z,cap)):continue
            for w,other in ((a,b),(b,a)):
                save(out,(z,w,w==2 and other==3),join(join(ha,hb),match(w,other)))
    return out
def counts():
    h={((0,0,0),0,False):(0,0,Q(1))}
    r={((1,0,0),1,False):(0,0,Q(1)),((0,1,0),2,False):(0,0,Q(1)),((0,0,1),3,False):(0,0,Q(1))}
    for _ in range(4):h,r=merge(h,r),merge(r,r)
    z={}
    for (l,a,_),ha in h.items():
        if a!=0:continue
        for (v,b,upset),hb in r.items():
            if tuple(i+j for i,j in zip(l,v))!=cap:continue
            finalists=join(ha,hb)
            for group,res in [('F',finalists),('W',join(finalists,match(0,b)))]:
                for ev,flag in {'all':True,'all14':v[1:]==(10,4),'opposite':v[2]==4,'upset':upset,'tough':b==2}.items():
                    save(z,(group,ev,flag),res)
    return z
def limit(z,g,e):
    w=z[g,'all',True]
    p=z[g,e,True]
    return p[2]/w[2] if p[:2]==w[:2] else Q(0)
if __name__=='__main__':
    z=counts()
    for g in ('F','W'):
        print(g,'minimum cost',z[g,'all',True][0]/10000,'upsets',z[g,'all',True][1])
        for e in ('all14','opposite','tough','upset'):
            print(e,limit(z,g,e),'costs true/false',*(z[g,e,k][0]/10000 for k in [True,False]))
    assert z['W','all',True][:2]==(43650,6)
    assert limit(z,'W','upset')==Q(2*comb(8,4),2*comb(8,4)+4)==Q(35,36)
    assert limit(z,'W','all14')==limit(z,'F','all14')==1
    assert limit(z,'W','tough')==1 and limit(z,'F','tough')==0
