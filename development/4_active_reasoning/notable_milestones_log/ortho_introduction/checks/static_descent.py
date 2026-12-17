"""Symbolic and independent numerical checks. Units G=c=ell=1.
Run python checks/static_descent.py (requires sympy, mpmath)."""
import sympy as sp
import mpmath as mp
if not __debug__:
    raise RuntimeError("Enable Python assertions")
x,m,q,N,X=sp.symbols('x m q N X', positive=True)
def check(value):
    assert sp.factor(sp.cancel(value))==0, value
def d(v):
    return sp.diff(v,x)
# Rigid spherical solution. All pressures and densities in 8 pi units.
P=2*(sp.sqrt(X)-1)
check(2*X*P.diff(X)-P-2)
check(P.subs(X,1/N**2)-2*(1/N-1))
D=1-2*m/x+q**2/x**2-x**2
N1=(d(D)*N/2+x)/D
N2=(d(D).diff(x)*N/2+1-d(D)*N1/2)/D
Gt=(D-1)/x**2+d(D)/x
Gr=(D-1)/x**2+2*D*N1/(N*x)
Ga=D*N2/N+(d(D)/2+D/x)*N1/N+d(D)/(2*x)
check(Gt+1+2+q**2/x**4)
check(Gr+1-2*(1/N-1)+q**2/x**4)
check(Ga+1-2*(1/N-1)-q**2/x**4)
vturn=sp.factor(x*d(d(D))/d(D)-1)
check(vturn-(3*m*x-4*q**2)/(x**4-m*x+q**2))
check((vturn.subs(q,0)-3*m/(x-3*m)).subs(m,x*(1-x**2)/2))
weak=1-m*(1/x-2*x)
check((D*d(weak)-d(D)*weak/2-x).subs(q,0).expand().coeff(m,1))
print('Rigid clock action and all three static field equations passed.')
# Projective profile with reciprocal static components.
f=1-2*m*(1/x-2*x)
rp=(1-x*x)*d(f)/x+((1-x*x)*f-1)/x**2+1
tp=((1-x*x)*d(d(f))-x*d(f))/2+(1-x*x)*d(f)/x-f+1
rho=2*f-rp
check(rp-8*m*(1/x-x))
check(tp-m*(5/x-10*x))
check(rho-(2+16*m*x-12*m/x))
check(d(rp)+(rho+rp)*d(f)/(2*f)+2*(rp-tp)/x)
check((rho+tp).subs(m,x/(2*(1-2*x**2)))+(3+2*x**2)/(2*(1-2*x**2)))
check(x*d(f)/(2*f)-m*(1/x+2*x)/f)
check((x*d(f)/(2*f)).subs(x,1)-3*m/(1+2*m))
print("Analytic static source, conservation, near-horizon NEC failure and speed passed.")
# Moment and equatorial Cauchy data, using chi as independent variable.
a=sp.symbols('chi',real=True)
w=-2*m*sp.sin(a)*sp.cos(2*a)
L=sp.diff(w,a,2)+4*w
for kernel,target in [(sp.cos(2*a),2*m),(sp.sin(2*a),4*m)]:
    assert sp.simplify(sp.integrate(sp.expand_trig(L*kernel),(a,0,sp.pi/2))-target)==0
assert sp.simplify(sp.diff(w,a).subs(a,0)+2*m)==0
print("Both source moments of the analytic mass profile passed.")
# Compare rigid turn speed to the actual slope of the positive-lapse branch
# using a regularized quadrature. For y=e-t^2 subtract the 1/t^2 singularity.
mp.mp.dps=55
mu=mp.mpf('0.02')
e=mp.findroot(lambda y:1-2*mu/y-y*y,1)
k=2*e-2*mu/e**2
d0=2*e/k**mp.mpf('1.5')
d1=d0*(-1/e+mp.mpf('1.5')*(1+2*mu/e**3)/k)
def reg(t):
    if abs(t)<mp.mpf('1.e-22'):return d1
    y=e-t*t
    Dbar=e+y-2*mu/(e*y)
    return (2*y/Dbar**mp.mpf('1.5')-d0)/t**2
def lapse(y):
    t=mp.sqrt(e-y)
    return mp.sqrt(e+y-2*mu/(e*y))*(d0-t*mp.quad(reg,[0,t]))
step=mp.mpf('1e-14')
eq=e*(lapse(e)-lapse(e-step))/(step*lapse(e))
assert abs(eq-3*mu/(e-3*mu))<mp.mpf('1e-13')
print("Rigid m=0.02, outer turn =",mp.nstr(e,13),"v^2 =",mp.nstr(eq,13))
# Smooth cap splice: verify moments by numerical quadrature of the analytic jet.
mp.mp.dps=32
lo,hi=mp.mpf('0.12'),mp.mpf('0.32')
def forcing(a):
    s,c=mp.sin(a),mp.cos(a)
    if s<=lo:return 0
    if s>=hi:return -2*mu*s*(10*s*s-9)
    t=(s-lo)/(hi-lo)
    L=1/(1-t)-1/t
    H=1/(1+mp.exp(-L))
    Lt=1/(1-t)**2+1/t**2
    Ltt=2/(1-t)**3-2/t**3
    Ha=H*(1-H)*Lt*c/(hi-lo)
    Haa=H*(1-H)*(((1-2*H)*Lt**2+Ltt)*(c/(hi-lo))**2-Lt*s/(hi-lo))
    bw=-2*mu*s*(1-2*s*s-c)
    bw1=-2*mu*((1-6*s*s)*c-(1-2*s*s))
    return H*(-2*mu*s*(10*s*s-9))+2*Ha*bw1+Haa*bw
segments=[0,mp.asin(lo),mp.asin((hi+lo)/2),mp.asin(hi),mp.pi/2]
for label,k,target in [("cosine",mp.cos,2*mu),("sine",mp.sin,4*mu)]:
    value=mp.quad(lambda a:forcing(a)*k(2*a),segments)
    assert abs(value-target)<mp.mpf('1e-22')
    print("Spliced profile",label,"moment =",mp.nstr(value,14))
print("All checks passed.")
