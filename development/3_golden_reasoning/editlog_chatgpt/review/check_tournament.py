"""Balanced random knockout draw. Integrate over all draws and match outcomes.
Types in each count vector: Joe, ordinary, tough, godlike. All matches independent.
'Upset' means a tough player defeats a godlike player in the opposite semifinal.
"""
from functools import lru_cache
from itertools import product
from math import comb, prod, erf, sqrt
levels=[0,.20,1.45,2.90]
def win(i,j):
    return (1+erf((levels[i]-levels[j])/sqrt(2)))/2
@lru_cache(None)
def halves(c):
    n=sum(c)//2
    return [(a,tuple(x-y for x,y in zip(c,a)),prod(comb(x,y) for x,y in zip(c,a))/comb(2*n,n))
        for a in product(*(range(x+1) for x in c)) if sum(a)==n]
@lru_cache(None)
def final(c):
    p=[[0.0]*4 for i in range(4)]
    for a,b,w in halves(c):
        for i,x in enumerate(champ(a)):
            for j,y in enumerate(champ(b)):
                p[i][j]+=2*w*x*y*win(i,j)
    return p
@lru_cache(None)
def champ(c):
    if sum(c)==1: return c
    return tuple(map(sum,final(c)))
c=(1,17,10,4)
p=champ(c)[0]
print('Joe',p,'1 in',1/p)
h=u=k=l=m=v=g=0
for a,b,w in halves(c):
    if not a[0]: continue
    w*=2
    j=champ(a)[0]
    t=final(b)[2][3]
    u+=w*t
    b1=w*t*j*win(0,2)
    h+=b1
    k+=w*j*sum(q*win(0,i) for i,q in enumerate(champ(b)))*(b[3]==4)
    l+=b1*(b[3]==4)
    m+=w*t*(b[3]==4)
    v+=w*j*win(0,2)*champ(b)[2]
    g+=w*champ(b)[2]
print('Upset, before and after conditioning',u,h/p)
print('All 4 opposite, before and after conditioning',comb(16,4)/comb(31,4),k/p)
print('Joint of both, before and after conditioning',m,l/p)
print('Tough finalist, before and after',g,v/p)

assert abs(sum(champ(c))-1)<1e-12
assert round(1/p)==3224607
assert round(100*u,1)==3.6 and round(100*h/p,1)==35.5
assert round(100*k/p,1)==49.2 and round(100*l/p,1)==16.0
