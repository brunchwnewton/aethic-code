# Metric convention when applicable: contrast = 2*weight - 1 (Entry 782).
"""A five-invariant local test of whether changing the contrast is a smooth gauge motion.
The fifth jet increment is a parameter derivative, not another spacetime direction.
"""
from invariants import angle, Jet, Q
from sympy import symbols, Poly, interpolate, Matrix, gcd

def det(point,coupling):
    contrast=Jet({():Q(coupling),(4,):Q(1)})
    (s,sx),(h,hy),(t,tp),(j,jv)=[angle(i,u,i%2) for i,u in enumerate(point)]
    S,T,U=s+h,t+j,j-h
    D=s+t-2*s*t-sx*tp*contrast/2
    N,V=D+h,D+j
    R=6*(N/S+V/T)+(jv*jv/T-hy*hy/S)/(2*U)
    inv=(V/S,U/S,N/T,-U/T)
    def contract(A,B):
        return sum(A.der(i)*B.der(i)*w for i,w in enumerate(inv))
    f=contract(R,R)
    boxR=sum((S*T*w*R.der(i)).der(i) for i,w in enumerate(inv))/(S*T)
    invariants=[R,f,contract(R,f),contract(f,f),boxR]
    return Matrix([[obj.der(i).val() for i in range(5)] for obj in invariants]).det(method='domain-ge')
def run():
    z=symbols('contrast')
    points=[(Q(2,3),Q(1,5),Q(3,5),Q(1,3)),(Q(1,2),Q(1,4),Q(3,4),Q(1,2))]
    polys=[]
    for pt in points:
        values=[det(pt,i) for i in range(18)]
        p=Poly(interpolate(list(enumerate(values)),z),z,domain='QQ')
        assert p.eval(-2)==det(pt,-2)
        assert p.eval(Q(3,2))==det(pt,Q(3,2))
        pp=p.clear_denoms(convert=True)[1].primitive()[1]
        polys.append(pp)
        print('point',pt,'degree',pp.degree(),'D(0)',values[0],'D(1)',values[1])
    print('gcd',gcd(*polys).as_expr())
    assert gcd(*polys).degree()==0
if __name__=='__main__':run()
