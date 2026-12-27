"""Deterministic calculations for Ajax Benander's tournament. No third-party packages."""
import tournament as t
from math import erfc, sqrt, comb, isclose, fsum
from functools import lru_cache
t.halves=(lambda base: lru_cache(None)(lambda n,joe_fixed=False:tuple(base(n,joe_fixed))))(t.halves)
def law(kind='scale',k=1):
    score=list(t.LEVEL)
    if kind=='weaker': score[0]=-k
    if kind=='giants':score[3]=2.9+k
    if kind!='scale':k=1.
    def win(i,j):
        if kind=='ordinary_only' and (i==0 or j==0):
            return float(j==1) if i==0 else float(i!=1)
        return erfc((score[j]-score[i])*k/sqrt(2))/2
    t.win=win
    t.last.cache_clear()
    # Track extra events without resolving the full bracket into single paths.
    names=['total','opposite','all14','upset','both','tough','giant','ordinary']
    z={n:[0.,0.,0.] for n in names}
    for h,r,p in t.halves(t.FULL,True):
        home=t.last(h)[0][0]
        away,up=t.last(r)
        beat=fsum(away[i]*win(0,i) for i in t.K)
        e={'total':(1.,beat),'upset':(up,up*win(0,2))}
        if r[3]==4:
            e['opposite']=e['total']
            e['both']=e['upset']
            if r[2]==10:e['all14']=e['total']
        for i,n in ((1,'ordinary'),(2,'tough'),(3,'giant')):
            e[n]=(away[i],away[i]*win(0,i))
        for n,(a,b) in e.items():
            z[n][0]+=p*a
            z[n][1]+=p*home*a
            z[n][2]+=p*home*b
    assert isclose(z['total'][2],t.last(t.FULL)[0][0],rel_tol=1e-12)
    assert isclose(z['all14'][0],comb(16,14)/comb(31,14))
    for j,total in enumerate(z['total']):
        assert isclose(fsum(z[m][j] for m in ('ordinary','tough','giant')),total,rel_tol=1e-12)
    return {'mass':z['total'],**{name:[min(1.,v[i]/z['total'][i]) for i in range(3)] for name,v in z.items() if name!='total'}}
if __name__=='__main__':
    print('scale, P(win), P(all14 | F,W), P(tough | F,W), P(4opp | W), P(upset | W)')
    for k in (0,1,2,3,4,5,6,8,10,12):
        q=law('scale',k)
        print(k, *[format(v,'.9g') for v in [q['mass'][2],*q['all14'][1:],*q['tough'][1:],q['opposite'][2],q['upset'][2]]])
    print('Joe weaker: level, P(four opposite | W), P(final opponent ordinary | W)')
    for k in (0,2,5,8,10,14):
        q=law('weaker',k)
        print(-k,q['opposite'][2],q['ordinary'][2])
    print('Ordinary opponents only:',law('ordinary_only')['opposite'][2])
