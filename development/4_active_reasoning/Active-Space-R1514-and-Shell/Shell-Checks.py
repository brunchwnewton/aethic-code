"""Algebraic checks for Shell-and-the-Outside.md. Python 3 and SymPy."""
import sympy as s
a,t,R,r,L,c,G,J,Is,Iv,K=s.symbols('alpha t R r L c G J Is Iv K',positive=True)
w,b,ws,wb=s.symbols('w b ws wb',real=True)
def check(label,diff):
    assert s.simplify(diff)==0, (label,s.simplify(diff))
    print('Verified',label)
scale=c**2*R**3/(2*G)
sigma=c**4*(1-a)/(4*s.pi*G*R)
p=sigma*(1-a)/(4*a)
I=8*s.pi*R**4*(sigma+p)/(3*c**2*a)
f=1-3*a*a/(1+2*a)
check('pressure and redshift',I/(I+scale)-f)
check('isotropic to areal radius',f.subs(a,(1-t)/(1+t))-4*t*(2-t)/((3-t)*(1+t)))
check('weak slope',s.limit(f.subs(a,s.sqrt(1-2*t))/t,t,0)-s.Rational(4,3))
check('pressure threshold',(p/sigma).subs(a,s.Rational(1,5))-1)
check('DEC dragging bound',f.subs(a,s.Rational(1,5))-s.Rational(32,35))
check('monotonicity',s.diff(f,a)+6*a*(1+a)/(1+2*a)**2)
W=wb+2*G*J/(c**2*r**3)
check('vacuum differential equation',s.diff(r**4*s.diff(W,r),r))
cost=s.integrate(c**2*r**4*s.diff(W,r)**2/(12*G),(r,R,L))
iv=c**2/(2*G*(R**-3-L**-3))
check('finite boundary cost',cost-iv*(W.subs(r,R)-W.subs(r,L))**2/2)
check('asymptotic response',s.limit(iv,L,s.oo)-scale)
E=Is*(ws-w)**2/2+Iv*(w-b)**2/2+K*(b-wb)**2/2
sol=s.solve([s.diff(E,v) for v in [w,b]],[w,b],dict=True)[0]
O=Iv*K/(Iv+K)
check('fraction',(sol[w]-wb)/(ws-wb)-Is/(Is+O))
check('relative response',2*E.subs(sol)/(ws-wb)**2-Is*O/(Is+O))
check('free anchor',sol[w].subs(K,0)-ws)
check('loss of comparison',E.subs(sol).subs(K,0))

