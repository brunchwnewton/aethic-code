# Metric convention when applicable: contrast = 2*weight - 1 (Entry 782).
"""Certificates of generic simple spectrum. Use exact polynomial arithmetic."""
from full import *
z,L=sp.symbols('z contrast')
def polynomial(A,G):
    from sympy.polys.matrices import DomainMatrix
    op=(G.inv()*A).applyfunc(sp.expand)
    dm=DomainMatrix.from_Matrix(op)
    coeff=[dm.domain.to_sympy(c) for c in dm.charpoly()]
    return sp.Poly.from_list(coeff,z,domain=sp.QQ.poly_ring(L))
def discriminant(A,G):
    p=polynomial(A,G)
    return sp.Poly(p.discriminant(),L,domain='QQ').clear_denoms(convert=True)[1].primitive()[1]
def run():
    ix=[0,1,4,5]
    for weight in [0,1]:
        for sub in [False,True]:
            print('Proposed Maxwell multiplier',weight,'principal restriction',sub,flush=True)
            u=[]
            for pt in (P1,P2):
                f=tensors(pt,L)
                A=f['Ric']-weight*f['Maxwell']
                G=f['G']
                if sub:
                    A=A.extract(ix,ix)
                    G=G.extract(ix,ix)
                w=discriminant(A,G)
                print('Degree',w.degree(),flush=True)
                u.append(w)
            g=sp.gcd(*u)
            print('GCD',g.as_expr(),flush=True)
            assert g.degree()==0
if __name__=='__main__':
    run()
