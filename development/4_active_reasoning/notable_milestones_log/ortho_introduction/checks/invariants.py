"""Prove local cohomogeneity four for every constant coupling by two exact tests.
Coordinates for derivatives are x,y,p,v, not the rational tangent data.
Only SymPy is needed. Run normally so that assertions are active.
"""
from sympy import Rational as Q, Matrix, symbols, interpolate, Poly, gcd, factorial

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

def determinant(point,lam):
    (s,sx),(h,hy),(t,tp),(j,jv)=[angle(i,u,i%2) for i,u in enumerate(point)]
    S,T,U=s+h,t+j,j-h
    D=s+t-2*s*t-sx*tp*Q(lam,2)
    N,V=D+h,D+j
    ric=6*(N/S+V/T)+(jv*jv/T-hy*hy/S)/(2*U)
    inv=(V/S,U/S,N/T,-U/T)
    def contract(A,B):
        return sum(A.der(i)*B.der(i)*w for i,w in enumerate(inv))
    f=contract(ric,ric)
    L=[ric,f,contract(ric,f),contract(f,f)]
    return Matrix([expr.grad() for expr in L]).det(method='domain-ge')

def run():
    z=symbols('lambda')
    points=[(Q(2,3),Q(1,5),Q(3,5),Q(1,3)),(Q(1,2),Q(1,4),Q(3,4),Q(1,2))]
    polys=[]
    for pt in points:
        # Polynomials of degree <= 1,3,5,7 in the rows; determinant degree <=16.
        vals=[determinant(pt,i) for i in range(17)]
        p=Poly(interpolate(list(enumerate(vals)),z),z,domain='QQ')
        assert p.eval(-2)==determinant(pt,-2)
        p=p.clear_denoms(convert=True)[1].primitive()[1]
        polys.append(p)
        print('point',pt,'degree',p.degree(),'primitive coefficients mod 11, high to low', [int(c%11) for c in p.all_coeffs()])
        print('det at lambda=1',vals[1])
    g=gcd(*polys)
    print('primitive gcd',g.as_expr())
    assert g.degree()==0
    mod=[p.set_modulus(11) for p in polys]
    assert all(p.degree()==16 for p in mod) and gcd(*mod).degree()==0
    print("Both degrees preserved and gcd is constant also modulo 11.")

if __name__=='__main__':run()
