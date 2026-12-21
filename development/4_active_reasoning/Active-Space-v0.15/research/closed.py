"""Closed-leaf checks in stereographic coordinates, arbitrary lapse jet."""
from geometry import *
def check():
    x,y,z,k,ell,chi=s.symbols('x y z k ell chi',positive=True);X=[x,y,z];q=[s.Symbol('t'),*X]
    om=1/(1+k*(x*x+y*y+z*z)/4)
    a,b,c,V=s.symbols('a b c V',real=True);h=s.symbols('h:6')
    H=M([[h[0],h[3],h[4]],[h[3],h[1],h[5]],[h[4],h[5],h[2]]]);L=H.trace()
    # Can place any event at the origin of a stereographic chart.
    v=V+a*x+b*y+c*z+(M(X).T*H*M(X))[0]/2
    g=diag(-1/v**2,*([v*v*om**2]*3));p={x:0,y:0,z:0}
    inv=diag(-v**2,*([1/(v*om)**2]*3))
    def at(A):return A.subs(p,simultaneous=True)
    C={(i,j,l):inv[i,i]*(d(g[i,j],q[l])+d(g[l,i],q[j])-d(g[j,l],q[i]))/2 for i,j,l in abc}
    Z={key:at(val) for key,val in C.items()}
    r=M(4,4,lambda j,l:sum(at(d(C[i,l,j],q[i])-d(C[i,i,j],q[l]))+sum(Z[i,i,m]*Z[m,l,j]-Z[i,l,m]*Z[m,i,j] for m in n) for i in n))
    R=(at(inv)*r).trace();ok(R-6*k/V**2+2*L/V**3)
    F=M(4,4,lambda i,j:at(d(1/v,q[i]))*int(j==0)-at(d(1/v,q[j]))*int(i==0))
    A=F*at(inv)*F.T
    material=r-R*at(g)/2-2*A+at(g)*(at(inv)*A).trace()/2
    ok(material-diag(3*k/V**4-2*L/V**5,-k,-k,-k))
    cur=at(sum(d(-om*d(v,t),t) for t in X)/(v*v*om**3));ok(cur+L/V**2)
    print('round background Einstein and Maxwell equations at a general second jet passed')
    lap=lambda f:s.trigsimp(d(f,chi,2)+2*s.cot(chi)*d(f,chi))
    static=s.cos(2*chi)/s.sin(chi)
    comp=(1-2*chi/s.pi)*s.cot(chi)
    ok(s.trigsimp(lap(static)+3*static));ok(lap(comp)-4/s.pi)
    for u,w in [(static,3),(comp,4/s.pi)]:
        ok(s.limit(-s.tan(chi)*d(u,chi),chi,s.pi/2)-w)
        ok(s.limit(u*chi,chi,0)-1)
    D,A0,Q0,mu=s.symbols('D A0 Q0 mu',positive=True)
    # units with pressure, charge density, number density multiplied by 4pi
    A0=Q0*k/D
    pr=-k*A0**2/(2*(mu+Q0)**2)
    sub={mu:A0*V-Q0};number=d(pr,mu)
    ok(-Q0*number.subs(sub)+D/V**3)
    ok((mu*number-pr).subs(sub)-(3*k*V-2*D)/(2*V**3))
    ok(number/(mu*d(number,mu))+(mu+Q0)/(3*mu))
    print('two radial laws, equilibrium pressure, charge, energy, compressibility passed')
    # Check a globally neutral smooth deformation and energy bound.
    P=s.cos(chi)**2-s.Rational(1,4)
    ok(s.trigsimp(lap(P)+8*P))
    print('even degree-two smooth redistribution passed')
if __name__=='__main__':check()
