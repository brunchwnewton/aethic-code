# Metric convention when applicable: contrast = 2*weight - 1 (Entry 782).
"""Real root certificates in the ordinary frozen outer ergoregion."""
from full import *
A0=(Q(4,3),Q(7,10),Q(288,175),Q(71,100))
A1=(Q(77,36),Q(21,50),Q(221,60),Q(23,50))
cases=[(A0,Q(339,100),0),(A1,Q(63,25),1)]
def run():
    for point,contrast,coupling in cases:
        f=tensors(point,contrast)
        X,Y,P,H=point
        j=H**2/(1-H**2)
        t=P**2/(1+P**2)
        m=contrast*P/(1+P**2)
        disc=m*m-(1+j-t)*(j+t)
        assert disc>0 and X*(1+j-t)>m and f['V']>0 and f['N']<0
        A=f['Ric']-coupling*f['Maxwell']
        G=f['G']
        print('point',point,'contrast',contrast,'Maxwell multiplier',coupling)
        print('m^2 - m_*^2, N, V',disc,f['N'],f['V'])
        print('decimal',*[float(r) for r in [disc,f['N'],f['V']]])
        for inds in (list(range(8)),[0,1,4,5]):
            c=(G.extract(inds,inds).inv()*A.extract(inds,inds)).charpoly().as_poly()
            assert c.domain==sp.QQ
            assert c.gcd(c.diff()).degree()==0
            cnt=c.count_roots(-sp.oo,sp.oo)
            print('dimension',len(inds),'real roots',cnt)
            assert cnt==0
            print('eigenvalues, for illustration only',c.nroots(n=8))
        print('mixed rank',A[:4,4:].rank(),'L L entry',float(A[1,1]),'Ltilde Ltilde',float(A[5,5]))
if __name__=='__main__':run()
