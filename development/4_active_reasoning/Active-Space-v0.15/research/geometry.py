"""Independent exact checks. Python 3 + SymPy, NumPy. No custom GR packages."""
import sympy as s,numpy as np
from itertools import product
from sympy import Matrix as M,eye,diag,symbols,diff as d,Rational as Q,simplify as simp
n=range(4); ij=list(product(n,repeat=2)); abc=list(product(n,repeat=3))
def ok(x):
    for y in (list(x) if isinstance(x,s.MatrixBase) else [x]):
        assert s.factor(y)==0,s.factor(y)
def metric(g,x):
    h=g.inv()
    C={(i,j,k):s.factor(sum(h[i,l]*(d(g[l,j],x[k])+d(g[l,k],x[j])-d(g[j,k],x[l])) for l in n)/2) for i,j,k in abc}
    def R(i,j,k,l):
        return d(C[i,l,j],x[k])-d(C[i,k,j],x[l])+sum(C[i,k,m]*C[m,l,j]-C[i,l,m]*C[m,k,j] for m in n)
    ric=M(4,4,lambda j,l:s.factor(sum(R(i,j,i,l) for i in n)))
    sc=s.factor((h*ric).trace())
    return h,C,R,ric,sc
def em(g,x,A,vol):
    h=g.inv();F=M(4,4,lambda i,j:d(A[j],x[i])-d(A[i],x[j]))
    FF=F*h*F.T
    j=M([sum(d(vol*(h*F*h)[i,k],x[k]) for k in n)/vol for i in n])
    return 2*FF-g*(h*FF).trace()/2,j
def torsion(T,g):
    # coordinate basis. T[(i,j,k)]=T^i_jk
    h=g.inv();v=M([sum(T[i,i,j] for i in n) for j in n])
    assert h.is_diagonal()
    st=sum(g[i,i]*h[j,j]*h[k,k]*T[i,j,k]**2/4+h[j,j]*T[i,j,k]*T[k,j,i]/2 for i,j,k in abc)-(v.T*h*v)[0]
    return v,s.factor(st)
def mp():
    t,x,y,z=symbols('t x y z',real=True);p=[x,y,z];co=[t,*p];V=s.Function('V')(*p)
    b=M([V.diff(i) for i in p]);H=s.hessian(V,p);q=b.dot(b);L=H.trace()
    g=diag(-1/V**2,V**2,V**2,V**2)
    h,C,R,r,S=metric(g,co);T,j=em(g,co,M([1/V,0,0,0]),V**2)
    ok(S+2*L/V**3);ok(r-S*g/2-T-diag(-2*L/V**5,0,0,0));ok(j-M([-L/V**2,0,0,0]))
    # electric Weyl tensor C_0i0j. Mixed magnetic part vanishes.
    WE=M(3,3,lambda i,j:g[0,0]*R(0,i+1,0,j+1)-(g[0,0]*r[i+1,j+1]+g[i+1,j+1]*r[0,0])/2+S*g[0,0]*g[i+1,j+1]/6)
    W=-(H-L*eye(3)/3)/V**3+(3*b*b.T-q*eye(3))/V**4
    ok(WE-W)
    for i,j,k in product(range(1,4),repeat=3):ok(R(0,i,j,k))
    ok((h*r*h*r).trace()-4*q**2/V**8-4*L**2/V**6+4*q*L/V**7)
    # integrated Euler density in the harmonic sector, check before setting Delta V=0
    J=H*b/V**4-q*b/V**5;div=sum(J[i].diff(p[i]) for i in range(3))
    ok(div-(H*H).trace()/V**4+6*b.dot(H*b)/V**5-5*q*q/V**6-
       M([L.diff(t) for t in p]).dot(b)/V**4+q*L/V**5)
    e=diag(1/V,V,V,V)
    T={(i,j,k):(d(e[i,k],co[j])-d(e[i,j],co[k]))/e[i,i] for i,j,k in abc}
    v,ts=torsion(T,g);ok(ts-2*q/V**4)
    ok(v+M([V.diff(i)/V for i in co]))
    print('arbitrary positive V: Maxwell, Einstein, Ricci scalar, electric and magnetic Weyl, Euler primitive, diagonal torsion passed')
    # normalized stereographic lanes. R = SO(3) action by angle +/- 2 atan(r/a).
    a=s.symbols('a',positive=True); X=M(p);r2=X.dot(X);om=2*a/(a*a+r2);sk=M([[0,-z,y],[z,0,-x],[-y,x,0]])
    for eps in [1,-1]:
        O=((a*a-r2)*eye(3)+2*X*X.T+eps*2*a*sk)/(a*a+r2)
        ok(O.T*O-eye(3))
        for k in range(3):ok(sum(O[i,j]*O[i,k].diff(p[j]) for i,j in product(range(3),repeat=2))-2*d(om,p[k])/om)
        E=diag(1/V,V*O);I=diag(V,O.T/V)
        for xx in [(1,2,3,4),(2,-3,1,2),(1,0,0,1)]:
            rep={V:Q(7,3),**dict(zip([V.diff(i) for i in p],[1,-3,2])),**dict(zip([*p,a],xx))}
            Ts={(i,j,k):sum(I[i,l].xreplace(rep)*(E[l,k].diff(co[j])-E[l,j].diff(co[k])).xreplace(rep) for l in n) for i,j,k in abc}
            vs,ss=torsion(Ts,g.xreplace(rep))
            ok(ss-(2*q/V**4-8*(3*a*a+r2)/((a*a+r2)**2*V**2)).xreplace(rep))
    print('both calibrated lanes: exact spatial traces, full torsion contractions at three rational jets passed')
def wave():
    u,v,x,y=symbols('u v x y');a,b,c,d0=[s.Function(i)(u) for i in 'abcd']
    H=-(a*a+b*b)*(x*x+y*y)+c*(x*x-y*y)+2*d0*x*y
    g=M([[H,-1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]])
    X=[u,v,x,y]
    h,C,R,r,S=metric(g,X);T,j=em(g,X,M([-a*x-b*y,0,0,0]),1)
    ok(S);ok(r-T);ok(j);ok(r-diag(2*(a*a+b*b),0,0,0))
    ok((h*r*h*r).trace());ok(-R(1,2,0,2)+d(H,x,x)/2)
    print('arbitrary EM and gravitational wave profiles: tensor equations passed')
def cubic():
    e=lambda i,j:eye(3)[:,i-1]*eye(3)[j-1,:]
    J=e(1,3)+e(2,2)+e(3,1);V,x,y=symbols('V x y',real=True)
    U=e(1,2)+e(2,3);N=U**2;Y=e(1,2)-e(2,3)
    P=lambda z:M([z,1,0])*M([z,1,0]).H*J
    p=P(V);X=p-eye(3)/3
    ok(p-e(2,2)-V*U-V**2*N);ok(p*p-p);ok(X.det()-Q(2,27));ok(X.diff(V)**2-N)
    ok(p*P(x)*p-p);ok((eye(3)-2*p)*(-2*p.diff(V))+2*Y)
    z=x+s.I*y;p=P(z);A=lambda t:p*p.diff(t)-p.diff(t)*p
    ok(A(y).diff(x)-A(x).diff(y)+A(x)*A(y)-A(y)*A(x)+2*s.I*N)
    ok(p.diff(x)*p.diff(y)-p.diff(y)*p.diff(x)+2*s.I*N)
    print('positive line, nilpotent current and complementary curvature passed')
def lepton():
    m=np.array([.51099895069,105.6583755,1776.93])
    x=1+np.sqrt(2)*np.cos(2/9+np.arange(3)*2*np.pi/3);y=np.sort(x*x)
    r=m[1]/m[0];g=(y[1]-r*y[0])/(y[1]*y[0]*(r-1));B=m[0]*(1+g*y[0])/y[0];z=B*y/(1+g*y)
    print('leptons y',y,'base fixed on electron',m[0]*y/y[0],'gamma',g,'scale',B,'result',z,'tau pull',(z[-1]-m[-1])/.09)
    print('kinetic ratios',3*np.array([.22342,.23154,.23122])/(1-np.array([.22342,.23154,.23122])))
    assert np.max(abs(z[:2]-m[:2]))<1.e-8
if __name__=='__main__': cubic();wave();mp();lepton()
