"""Recompute Joe's tournament by averaging half-bracket compositions.
Uses only the Python standard library. Every draw is equally likely.
Order of classes: Joe, ordinary, tough, giant.
"""
from functools import lru_cache
from itertools import product
from math import comb, erf, sqrt, isclose, fsum

LEVEL = (0., .2, 1.45, 2.9)
FULL = (1,17,10,4)
K = range(4)
def win(a,b):
    return (1+erf((LEVEL[a]-LEVEL[b])/sqrt(2)))/2

def halves(n, joe_fixed=False):
    m = sum(n)//2
    den = comb(sum(n)-joe_fixed, m-joe_fixed)
    for left in product(*(range(k+1) for k in n)):
        if sum(left)!=m or (joe_fixed and left[0]!=1):
            continue
        right = tuple(a-b for a,b in zip(n,left))
        prob = 1/den
        for i,k in enumerate(n):
            prob *= comb(k,left[i])
        yield left,right,prob

@lru_cache(None)
def last(n):
    """Distribution of winner by class, plus the probability of a tough-over-giant last match."""
    if sum(n)==1:
        return n,0.
    out=[0.]*4
    upset=0.
    for l,r,p in halves(n):
        L,R=last(l)[0],last(r)[0]
        for a,b in product(K,K):
            z=p*L[a]*R[b]*win(a,b)
            w=p*L[a]*R[b]*win(b,a)
            out[a]+=z
            out[b]+=w
            if (a,b)==(2,3): upset+=z
            if (b,a)==(2,3): upset+=w
    assert isclose(fsum(out),1,abs_tol=2e-13,rel_tol=0)
    return out,upset

def compute():
    # Each row contains P(event), P(event AND finalist), P(event AND winner).
    rows={k:[0.,0.,0.] for k in ('total','opposite','upset','both','giant_finalist')}
    for l,r,p in halves(FULL,True):
        reach=last(l)[0][0]
        R,U=last(r)
        beat=fsum(R[a]*win(0,a) for a in K)
        events={'total':(1,beat),'upset':(U,U*win(0,2)),'giant_finalist':(R[3],R[3]*win(0,3))}
        if r[3]==4:
            events['opposite']=events['total']
            events['both']=events['upset']
        for k,(q,w) in events.items():
            rows[k][0]+=p*q
            rows[k][1]+=p*q*reach
            rows[k][2]+=p*w*reach
    assert isclose(rows['opposite'][0],comb(16,4)/comb(31,4))
    assert isclose(rows['total'][2],last(FULL)[0][0])
    assert isclose(rows['upset'][2]/rows['upset'][1],win(0,2))
    return rows
if __name__=='__main__':
    rows=compute()
    print('P(draw), P(final), P(win) =',rows['total'])
    print('P(win | final) =',rows['total'][2]/rows['total'][1])
    print('event, frequencies in % (all, finalists, winners), BF winner vs finalist, P(win|final,event)')
    for name,v in rows.items():
        q=[x/y for x,y in zip(v,rows['total'])]
        print(name, *[round(100*x,8) for x in q],q[2]/q[1],v[2]/v[1])
