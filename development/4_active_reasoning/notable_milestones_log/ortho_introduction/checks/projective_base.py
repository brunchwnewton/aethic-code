# Metric convention when applicable: contrast = 2*weight - 1 (Entry 782).
"""Run with python checks/projective_base.py. Symbolic checks for observations 004–005."""
import sympy as sp
x, mu = sp.symbols("x mu", positive=True)
s, c = sp.sin(x), sp.cos(x)
def reduce_expr(expr):
    return sp.factor(sp.cancel(sp.expand_trig(expr).subs(c**2, 1-s**2)))
def zero(expr):
    assert sp.trigsimp(expr.expand()) == 0 or reduce_expr(expr)==0, expr
def radial(F):
    return F.diff(x,2)+2*c/s*F.diff(x)
F=1/s-2*s
zero(F.subs(x,sp.pi-x)-F)
zero(radial(F)+3*F)
zero(radial(c)+3*c)
speed=-mu*F.diff(x)*s/c
zero(speed-mu*(1/s+2*s))
assert sp.limit(speed,x,sp.pi/2)==3*mu
assert sp.limit(x*speed,x,0)==mu
# Another even seed with the same pole strength but a different field equation.
alt=2/sp.pi*(sp.pi/2-x)*c/s
zero(alt.subs(x,sp.pi-x)-alt)
zero(radial(alt)-4/sp.pi)
assert sp.limit(x*alt,x,0)==1
assert sp.limit(-mu*alt.diff(x)*s/c,x,sp.pi/2)==4*mu/sp.pi
f=1-2*mu*c/s
zero(f.subs(x,sp.pi-x)-f-4*mu*c/s)
zero(f.diff(x)*s/(2*f*c)-mu/(s*c*f))
print("Even Law I kernel, speed limits 3 and 4/pi, and odd mass term passed.")
# Direct exchange of the two four-coordinate blocks in the dimensionless interval.
p, h, j, contrast=sp.symbols("p h j contrast")
dx, dp, dy, dv, dt, dw, da, db=sp.symbols("dx dp dy dv dt dw da db")
S,T=s**2+h,sp.sin(p)**2+j
D=s**2+sp.sin(p)**2*sp.cos(2*x)-contrast*sp.sin(2*x)*sp.sin(2*p)/2
U=j-h
k,l=dt+h*da,dw+j*db
g=2*k*(dx-U*da)-(D+h)*k**2/S+S*(dy**2/U+U*da**2)
b=2*l*(dp+U*db)-(D+j)*l**2/T-T*(dv**2/U+U*db**2)
exchange={x:p,p:x,h:j,j:h,dx:dp,dp:dx,dy:dv,dv:dy,dt:dw,dw:dt,da:db,db:da}
assert sp.simplify(sp.expand_trig(g.xreplace(exchange)-b))==0
assert sp.simplify(sp.expand_trig(b.xreplace(exchange)-g))==0
print("Block exchange passed. This tests metric symmetry only.")
