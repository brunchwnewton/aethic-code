"""Exact feedback and averaging checks, plus a reproduction of the mean-field numbers."""
from math import tanh, cosh, sinh, sin, cos
from sympy import Rational as Q, symbols, Matrix, I, sqrt, simplify, trace, factor, diff, log

def zero(expr):
    assert simplify(expr)==0, factor(expr)

# Input spinors with e^u=1,4,9 and unit phase factors. Verify the probabilities after balancing.
w=[Q(1,2),Q(1,3),Q(1,6)]
r=[1,4,9]
phase=[1,(3+4*I)/5,(5-12*I)/13]
r=[Q(i) for i in r]
z=[Matrix([1/sqrt(a),sqrt(a)*b]) for a,b in zip(r,phase)]
C=sum((p*x*x.H for p,x in zip(w,z)),Matrix.zeros(2))
Lminus,Lplus=C[0,0],C[1,1]
A=sqrt(Lminus*Lplus)
R2=simplify(C[0,1]*C[1,0])
zero(C.det()-A**2+R2)
pair=sum(w[i]*w[j]*(r[i]/r[j]+r[j]/r[i]-2*(phase[i]*phase[j].conjugate()).as_real_imag()[0])
         for i in range(3) for j in range(i))
zero(C.det()-pair)
D=Matrix.diag(sqrt(A/Lminus),sqrt(A/Lplus))
rho=D*C*D/(2*A)
zero(trace(rho)-1)
zero(2*trace(rho*rho)-1-R2/A**2)
weights=[simplify(p*(v.H*D*D*v)[0]/(2*A)) for p,v in zip(w,z)]
zero(sum(weights)-1)
assert weights!=w
print('input weights',w,'balanced weights',weights,'det C',C.det())
# Threshold energies and equality of the horizon polynomials for a mean metric.
j,t,u,v,M,N,zeta=symbols('j t u v M N zeta')
def threshold(x):return (j+x)*(1+j-x)
x=t*u+(1-t)*v
m=t*M+(1-t)*N
zero(threshold(x)-m**2-(t*(threshold(u)-M**2)+(1-t)*(threshold(v)-N**2))
     - t*(1-t)*((M-N)**2+(u-v)**2))
def horizon(m,x):return (1+j-x)*zeta**2-2*m*zeta+j+x
zero(horizon(m,x)-t*horizon(M,u)-(1-t)*horizon(N,v))
jval=Q(1,4)
aval=Q(1,4)
bval=Q(3,4)
m2a=threshold(aval).subs(j,jval)
m2b=threshold(bval).subs(j,jval)
new=threshold((aval+bval)/2).subs(j,jval)
zero(m2a-m2b)
zero(new-m2a-Q(1,16))
print('counterexample: input m^2',m2a,'mean threshold squared',new,'mass increment',sqrt(new)-sqrt(m2a))
# Trial fluid and entropy functional
n,d0,eb,temperature,c=symbols('n d0 eb temperature c',positive=True)
density=(3*n**Q(2,3)-1)*d0
pressure=n*diff(density,n)-density
zero(pressure-(1-n**Q(2,3))*d0)
zero(diff(pressure,n)/diff(density,n)+Q(1,3))
F=4*eb*c*t*(1-t)+temperature*(t*log(t)+(1-t)*log(1-t))
zero(diff(F,t,2).subs(t,Q(1,2))-4*(temperature-2*eb*c))
zero(diff(F,t,4).subs(t,Q(1,2))-32*temperature)
def order(theta):
    if theta>=1:return 0
    lo,hi=0.,1.
    for step in range(90):
        mid=(lo+hi)/2
        if tanh(mid/theta)>mid:lo=mid
        else:hi=mid
    return (lo+hi)/2
print('Theta/Theta_c     positive minimum        m^2/m_*^2 - 1')
for theta in [0.3,0.6,0.9,0.99,1.,1.5]:
    z=order(theta)
    gap=(1-z*z)*(sinh(.6)**2+sin(.4)**2)/(1-(1-z*z)*sin(.4)**2)
    print(f'{theta:>9.3f}        {z:>12.8f}         {gap:>12.8f}')
print('All exact identities passed. Temperature rows use floating point.')
