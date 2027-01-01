"""Independent arithmetic for the R1520 event supplement. Requires mpmath."""
import math
from mpmath import iv
iv.dps = 28

# A balanced sample with the same covariance as its symmetrization.
def loglik(x,s):
    def p(a):
        return (1-x*x)**2/(1-a*x)**4
    return sum((s*iv.ln(p(a))+(1-s)*iv.ln((p(a)+p(-a))/2))/3
               for a in (iv.mpf(1),iv.mpf('-0.5'),iv.mpf('-0.5')))
delta=loglik(iv.mpf('.04'),iv.mpf('.7505'))
print('Trine advantage over the central reference',delta)
assert delta > iv.mpf('.0000074190') and delta < iv.mpf('.0000074191')

# Composing the three allowed next steps on a tangent half-angle.
r=iv.exp(-4)
def transfer(k,x,b):
    if not k:
        return iv.mpf(1)
    return sum((w*r*(1+x*x)/(d*d+r*r*n*n))**b*transfer(k-1,r*n/d,b)
               for d,n,w in ((1,x,1),(1-x,1+x,2),(1+x,x-1,2)))
m=160
err=10*(iv.mpf('.02')/m)**2/8
print('Linear interpolation error at most',err)
for num,sign in (('.31198258',1),('.31198261',-1)):
    b=iv.mpf(num)
    values=[]
    for i in range(m+1):
        x=iv.mpf(i)/(50*m)
        D=iv.ln(transfer(3,x,b)/transfer(2,x,b))
        assert sign*D > err
        values.append(float(D.mid))
    print(num,'grid bounds (rounded)',min(values),max(values))
print('All interval inequalities passed.')
