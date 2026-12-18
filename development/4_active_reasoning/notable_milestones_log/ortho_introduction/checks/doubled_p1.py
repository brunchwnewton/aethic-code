# Metric convention when applicable: contrast = 2*weight - 1 (Entry 782).
"""P1 paired metric checks. Run with assertions enabled, SymPy 1.14.
Use exact Taylor coefficients in the four noncyclic coordinates.
The curvature routine contracts Christoffel derivatives of the full 8x8
matrix. No four-dimensional field equation enters the computation.
"""
from sympy import Matrix, Rational as Q, eye, trace, zeros, symbols, sin, cos, pi, simplify
from engine import jetmat, curvature
from invariants import Jet

if not __debug__:
    raise RuntimeError("Enable assertions")
order=[None,0,1,None,None,2,3,None]
perm=[4,5,6,7,0,1,2,3]

def pair(i,s,c,hyp=False):
    sign=1 if hyp else -1
    assert c*c-sign*s*s==1
    return (Jet({():s,(i,):c,(i,i):sign*s/2}),
            Jet({():c,(i,):sign*s,(i,i):sign*c/2}))

def prof(s,co,mode):
    if mode=='local':return s*co
    even=s*(1-2*s*s)
    if mode=='analytic':return even
    # Two caps with x0=2/5 and x1=4/5. Use either cap, the belt or
    # the midpoint, where H=1/2, dH/dt=2 and d2H/dt2=0 exactly.
    if s.val()<Q(2,5):return s*co*(1 if co.val()>0 else -1)
    if s.val()>Q(4,5):return even
    assert s.val()==Q(3,5)
    H=Q(1,2)+5*(s-Q(3,5))
    return (1-H)*s*co*(1 if co.val()>0 else -1)+H*even

def metric(pt,mode):
    (x,cx),(y,cy),(p,cp),(v,cv)=[pair(i,*coords,i%2) for i,coords in enumerate(pt)]
    s,t,h,j=x*x,p*p,y*y,v*v
    S,T,U=s+h,t+j,j-h
    weight=Q(9,8)
    contrast=2*weight-1
    if U.val()>0:
        D=s+t-2*s*t-2*contrast*p*cp*prof(x,cx,mode)
    else:
        D=t+s-2*s*t-2*contrast*x*cx*prof(p,cp,mode)
    N,V=D+h,D+j
    k=[1,0,0,h,0,0,0,0]; l=[0,0,0,0,1,0,0,j]
    e=eye(8).tolist()
    def sym(i,r,a,b):return a[i]*b[r]+a[r]*b[i]
    def entry(i,r):
        return (sym(i,r,k,e[1])+sym(i,r,l,e[5])
                - V/S*k[i]*k[r]-N/T*l[i]*l[r]
                + S/U*e[2][i]*e[2][r]-T/U*e[6][i]*e[6][r]
                + S*U*(e[3][i]-k[i]/S)*(e[3][r]-k[r]/S)
                - T*U*(e[7][i]-l[i]/T)*(e[7][r]-l[r]/T))
    mat=[[entry(i,r) for r in range(8)] for i in range(8)]
    derivs=jetmat(mat,order)
    G=derivs[0]
    R,inv=curvature(*derivs)
    sc=trace(inv*R)
    def dd(A,i):return A.der(i).der(i).val()
    s0,t0,u=S.val(),T.val(),U.val()
    hy,jv=h.der(1).val(),j.der(3).val()
    Jx=dd(D,0)+4*D.val()-2
    Jp=dd(D,2)+4*D.val()-2
    assert (Jp if u>0 else Jx)==0
    if mode=='local':assert Jx==Jp==0
    assert sc==(6*N.val()-Jx)/s0+(6*V.val()-Jp)/t0+(jv*jv/t0-hy*hy/s0)/(2*u)
    assert R[2,6]==hy*jv/(2*u*u)
    assert R.extract([1,5],[1,5])==2*eye(2)
    assert G.extract([1,5],[1,5])==zeros(2)
    assert G.det()==s0**2*t0**2
    assert inv[1,1]==V.val()/s0 and inv[5,5]==N.val()/t0
    assert G[0,0]==-N.val()/s0 and G[4,4]==-V.val()/t0
    forms=Matrix.hstack(G[:,1],G[:,5])
    return G,R,sc,D,s0,t0,forms

def run(pt,mode):
    g,r,sc,D,S,T,forms=metric(pt,mode)
    old,_,sc0,D0,*_=metric(pt,'local')
    d=D-D0
    assert g-old==-d.val()*forms*Matrix.diag(1/S,1/T)*forms.T
    assert sc-sc0==sum((2*d.val()-d.der(i).der(i).val())/scale for i,scale in [(0,S),(2,T)])
    ge,re,sce,*_=metric(pt[2:]+pt[:2],mode)
    assert ge==g.extract(perm,perm) and re==r.extract(perm,perm) and sce==sc
    return sc-sc0

pt=[(Q(3,5),Q(4,5)),(Q(7,24),Q(25,24)),(Q(5,13),Q(12,13)),(Q(3,4),Q(5,4))]
for label,x in [('north',(Q(7,25),Q(24,25))),('transition',pt[0]),
                ('turn',(Q(1),Q(0))),('south',(Q(7,25),-Q(24,25)))]:
    case=[x]+pt[1:]
    for mode in ['analytic','caps']:
        change=run(case,mode)
        if label=='north' and mode=='caps':assert change==0
        if label=='turn':assert change!=0
        print(label,mode,'and exchanged chamber passed. Scalar difference =',change)
a,b,L=symbols('a b L',real=True)
D=lambda x,p:sin(x)**2+sin(p)**2*cos(2*x)-L*sin(2*p)*sin(x)*cos(2*x)
assert simplify(D(pi-a,b)-D(a,b))==0
assert simplify(D(a,b).diff(b,2)+4*D(a,b)-2)==0
assert simplify(D(pi/4,pi/6)-D(pi/6,pi/4)-L/4)==0
print('Analytic profile parity, inactive radial identity and boundary mismatch passed.')
