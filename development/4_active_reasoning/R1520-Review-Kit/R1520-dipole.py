"""Check the static filled-shell lift dipole by angular quadrature and symbolic summation."""
import numpy as np
from scipy.special import roots_chebyu, eval_chebyu, eval_gegenbauer
import sympy as sp
d,L=sp.symbols('d L', nonnegative=True, integer=True)
n=(L+1)*(L+2)*(L+3)/3
t=(d+1)*(d+3)/2
var=sp.factor((n-2*sp.summation(t,(d,0,L-1)))/4)
assert sp.simplify(var-(L+1)*(L+4)/8)==0
rat=sp.factor(4*var/n**2*(3*n*(L+2)/4)/2)
print('Single-coordinate variance',var,'ratio to kernel mean square',rat)
assert sp.limit(rat,L,sp.oo)==sp.Rational(9,16)
x,w=roots_chebyu(105)
w*=2/np.pi
def mode(d):
    return ((d+2)*eval_chebyu(d,x),
            -2*np.sqrt(1-x*x)*eval_gegenbauer(d-1,2,x) if d else np.zeros_like(x))
A=B=0.
for D in range(51):
    a,b=mode(D)
    c,e=mode(D+1)
    T=w@(x*(a*c+b*e))/2
    assert np.isclose(T,(D+1)*(D+3)/2,rtol=1e-9)
    A=A+a
    B=B+b
    num=(D+1)*(D+2)*(D+3)/3
    # One term per particle, minus the actual exchange contraction, summed over four axes.
    sum_variance=num-w@(x*(A*A+B*B))/2
    assert np.isclose(sum_variance,(D+1)*(D+4)/2,rtol=1e-9)
    if D in (0,1,2,10,50):
        print('D',D,'sum of four variances',sum_variance,'mean-square dipole per particle',sum_variance/num**2)
print('Dipole checks passed for D=0 through 50.')

