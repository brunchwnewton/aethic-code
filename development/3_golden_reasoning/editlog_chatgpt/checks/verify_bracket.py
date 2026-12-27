"""Independent audit by counting ordered leaf assignments from the bottom up.

The primary calculation splits type counts using hypergeometric weights.
Here each equal-weight leaf assignment is counted once, with Joe fixed
at the leftmost leaf. All other leaves are summed over three possible
types. Truncation at (17,10,4) simply discards impossible partial counts.
The probability kernel is recomputed in Decimal arithmetic.
"""
from decimal import Decimal as D, getcontext
from collections import defaultdict
from math import factorial
from tournament import compute

getcontext().prec=48
pi=D('3.1415926535897932384626433832795028841971693993751')
x=list(map(D,('0','0.2','1.45','2.9')))
def cdf(z):
    # Integral of exp(-x^2/2) from zero, via its power series.
    a=z
    s=z
    for j in range(1,100):
        a*=-z*z/(2*j)
        s+=a/(2*j+1)
    return D('.5')+s/(2*pi).sqrt()
p={(a,b):cdf(x[a]-x[b]) for a in range(4) for b in range(4)}
pool=(17,10,4)
def add(l,r):
    v=tuple(i+j for i,j in zip(l,r))
    return v if all(a<=b for a,b in zip(v,pool)) else None

def merge(left,right):
    acc=defaultdict(D)
    for (l,a,_),v in left.items():
        for (r,b,__ ),w in right.items():
            z=add(l,r)
            if z is None:continue
            acc[z,a,a==2 and b==3]+=v*w*p[a,b]
            acc[z,b,b==2 and a==3]+=v*w*p[b,a]
    return acc

def independent():
    home={((0,0,0),0,False):D(1)}
    away={((1,0,0),1,False):D(1),((0,1,0),2,False):D(1),((0,0,1),3,False):D(1)}
    for _ in range(4):
        home,away=merge(home,away),merge(away,away)
    sums=defaultdict(lambda:[D(0)]*3)
    for (l,a,_),v in home.items():
        for (r,b,upset),w in away.items():
            if add(l,r)!=pool:continue
            flags={'total':True,'opposite':r[2]==4,'upset':upset,'both':upset and r[2]==4,'giant_finalist':b==3}
            for key,keep in flags.items():
                if not keep:continue
                sums[key][0]+=v*w
                if a==0:
                    sums[key][1]+=v*w
                    sums[key][2]+=v*w*p[0,b]
    total=factorial(31)//(factorial(17)*factorial(10)*factorial(4))
    assert abs(sums['total'][0]/total-1)<D('1e-40')
    return total,{name:[r/total for r in row] for name,row in sums.items()}

if __name__=='__main__':
    total,z=independent()
    ref=compute()
    print('Equally likely class assignments with Joe fixed:',total)
    assert set(ref)==set(z)
    error=max(abs(D(str(ref[key][i]))/d-1) for key,row in z.items() for i,d in enumerate(row))
    assert error < D('1e-12')
    print('Largest relative discrepancy across 15 probabilities:', format(error,'.4e'))
    for k in ('opposite','upset','both'):
        a,b,c=[s/t for s,t in zip(z[k],z['total'])]
        print(k, '% of draws, finals, wins:',*[format(100*x,'.8f') for x in (a,b,c)],'ratio',format(c/b,'.8f'))
