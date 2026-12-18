# Metric convention when applicable: contrast = 2*weight - 1 (Entry 782).
"""Third-order Taylor arithmetic reused from the previous curvature check."""
from sympy import Rational as Q, factorial

# Taylor polynomials in four increments to total degree 3.
class Jet:
    def __init__(self,d):
        self.d=d if isinstance(d,dict) else {():d}
    def __add__(self,r):
        z=self.d.copy()
        for i,v in jet(r).d.items():
            z[i]=z.get(i,0)+v
        return Jet(z)
    __radd__=__add__
    def __neg__(self):
        return Jet({i:-v for i,v in self.d.items()})
    def __sub__(self,r):return self+(-r)
    def __rsub__(self,r):return (-self)+r
    def __mul__(self,r):
        z={}
        other=jet(r).d
        for i,v in self.d.items():
            for j,w in other.items():
                if len(i)+len(j)<=3:
                    key=tuple(sorted(i+j))
                    z[key]=z.get(key,0)+v*w
        return Jet(z)
    __rmul__=__mul__
    def __rtruediv__(self,r):
        val=self.val()
        t=(self-val)*(Q(-1)/val)
        t.d.pop((),None)
        return (1+t*(1+t*(1+t)))*(Q(1)/val)*r
    def __truediv__(self,r):return self*(1/jet(r))
    def der(self,i):
        return Jet({k[:k.index(i)]+k[k.index(i)+1:]:k.count(i)*v for k,v in self.d.items() if i in k})
    def val(self):return self.d.get((),0)
    def grad(self):return [self.d.get((i,),0) for i in range(4)]
def jet(v):
    return v if isinstance(v,Jet) else Jet(v)
def angle(i,u,hyperbolic):
    sign=1 if hyperbolic else -1
    s=u*u/(1-sign*u*u)
    ds=2*u/(1-sign*u*u)
    d2s=2+4*sign*s
    a=[s,ds,d2s,4*sign*ds,4*sign*d2s]
    return tuple(Jet({(i,)*n:a[n+k]/factorial(n) for n in range(4)}) for k in (0,1))

