"""Symbolic and numerical controls for Connection-and-Angle. Python, NumPy, SymPy."""
import sympy as sp
import numpy as np
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
def zero(*forms):
    for F in forms:
        for e in list(F) if isinstance(F,sp.MatrixBase) else [F]:
            assert sp.cancel(e)==0,e
s,h,j,v,E,B,P,J=sp.symbols('s h j v E B P J')
S=s+h
U=j-h
t,x,y,o=[sp.eye(4)[:,i] for i in range(4)]
k=t+h*o
l=t-s*o
g=k*x.T+x*k.T-v*k*k.T/S+S*y*y.T/U+S*U*(o-k/S)*(o-k/S).T
inv=((s*t+o)*x.T+x*(s*t+o).T+v*x*x.T+U*y*y.T+(o-h*t)*(o-h*t).T/U)/S
def wedge(u,w):
    return u*w.T-w*u.T
zero(g*inv-sp.eye(4),g*x-k,g.det()+S**2)
# Screen norm of interior product with the chosen radial null vector
X=E*t+P*o+J*y
zero((X.T*inv*X)[0]-(P-h*E)**2/(S*U)-U*J**2/S)
F=E*wedge(x,k)+wedge(y,B*t+P*o)
zero((S*inv*F*inv)[1,2]+(s*B+P)*U/S)
F=F.subs(P,-s*B)
raised=S*inv*F*inv
zero(raised[1,0]+s*E,raised[1,3]+E,raised[2,0]-h*B,raised[2,3]+B,F.det()-(E*B*S)**2)
a,b=sp.symbols('s_x h_y')
# Closure and divergence using E_x, B_x, E_y, B_y from complex equation
ex=(-a*E+b*B)/S
bx=(-a*B-b*E)/S
ey=bx
by=-ex
zero(bx-ey,-s*bx-a*B-h*ey-b*E,ex+by,-s*ex-a*E+h*by+b*B,
     ex-sp.I*bx+(a-sp.I*b)*(E-sp.I*B)/S)
# Kinetic operator on identity/rank-one pair
A,D=sp.symbols('A D')
I=sp.eye(2)
for p in [sp.diag(0,1),sp.diag(1,0)]:
    M=A*(p-I/2)+D*I/2
    zero(sp.Matrix.hstack(M.diagonal().T,I.diagonal().T).det()-(2*p[0,0]-1)*A)
print("Null direction, radial screen norm, Maxwell system, determinant and kinetic split passed.")
# Second derivative test to exclude arbitrary clock offsets on the regular patch
t2=sp.symbols('t')
T=t2+j
K=sp.Function('K')(h,j)
Z=sp.cancel(S**3*T**3*sp.diff(K/(S*T),h,2,j,2))
zero(Z.subs({s:-h,t2:-j})-4*K)
p,r,cp,cr,aa,bb,cc,dd=sp.symbols('p r cp cr aa bb cc dd')
C=cr*(aa*cp+bb*T/p)+S/r*(cc*cp+dd*T/p)-cp*(aa*cr+cc*S/r)-T/p*(bb*cr+dd*S/r)
zero(C)
eps=sp.symbols('eps')
zero(((1+2*eps*p)-(1+2*eps*r))**2-4*eps**2*(p-r)**2)
print('Offset separation, clock matrix and two-sine perturbation passed.')
# Potential, auxiliary minimization and physical derivatives
f,lam,K0,w,gz,mu,theta,beta,s1,s2=sp.symbols('f lambda K w gz mu theta beta s1 s2',positive=True)
V=lam*(s1**2+s2**2)+K0*(s1-s2)**2
Vmin=V.subs(s2,sp.solve(V.diff(s2),s2)[0])
zero(Vmin-lam*(1+K0/(lam+K0))*s1**2)
sn,co=sp.sin,sp.cos
for potential,kl in [(f**2*mu**2*(sn(theta)-sn(beta))**2,-sn(beta)**2/co(beta)),
                    (f**2*mu**2*(sn(theta)**2-sn(beta)**2)**2/(4*sn(beta)**2),co(2*beta)/co(beta))]:
    m2=sp.diff(potential,theta,2).subs(theta,beta)/f**2
    trilinear=sp.diff(potential,theta,3).subs(theta,beta)/f**3
    assert sp.trigsimp(m2-2*mu**2*co(beta)**2)==0
    assert sp.trigsimp(trilinear*f*sn(beta)/(3*m2)-kl)==0
print('Relaxed magnitude, curvature and two distinct cubic couplings passed.')
def near(u,v):
    np.testing.assert_allclose(u,v,rtol=1.e-10,atol=2.e-11)
rng=np.random.default_rng(177184)
for _ in range(300):
    xx,yy=rng.uniform(.12,2.8),rng.uniform(.04,1.25)
    z=xx+1j*yy
    ss,hh=np.sin(xx)**2,np.sinh(yy)**2
    sx,hy=np.sin(2*xx),np.sinh(2*yy)
    W=ss+hh
    near((sx-1j*hy)/W,2/np.tan(z))
    near(1/np.sin(z)**2,(-np.cos(2*xx)*W+sx**2/2-1j*hy*sx/2)/W**2)
    u=np.log(np.tan(xx/2))
    near([np.sin(xx),np.cos(xx)],[1/np.cosh(u),-np.tanh(u)])
    yy2=rng.uniform(.05,1.)
    p=rng.uniform(.1,2.8)
    # Derivatives of the two amplitudes in log-stereographic coordinates.
    P0=np.sin(xx)*np.sin(p)
    near(P0*np.cos(xx)/W,np.sin(p)*(1/np.tan(z)).real)
    near(P0*np.cos(p)/(np.sin(p)**2+np.sinh(yy2)**2),np.sin(xx)*(1/np.tan(p+1j*yy2)).real)
    # Canonical neutral plane in (B,W) order
    g,gp=rng.uniform(.1,1.,2)
    theta=np.arctan2(gp,g)
    c,s=np.cos(theta),np.sin(theta)
    zB,zW=gp**-2,g**-2
    rho=(zB-zW)/(zB+zW)
    near(rho,np.cos(2*theta))
    Q=np.array([[1.,1.],[1.,-1.]])
    H=Q.T@np.diag([zB,zW])@Q
    near(H/(zB+zW),[[1,rho],[rho,1]])
    ap,am=np.array([c,s]),np.array([c,-s])
    eb=np.array([1.,0.])
    near(ap@am,rho)
    R=(np.outer(eb,eb)+np.outer(ap,ap))/2
    eig,vec=np.linalg.eigh(R)
    near(eig,[(1-c)/2,(1+c)/2])
    near(vec[1,1]**2,eig[0])
    near((np.linalg.norm(ap-eb)/2)**2,eig[0])
    beta=theta/2
    f0=rng.uniform(.1,2)
    mZ2=(g*g+gp*gp)*f0**2*np.sin(beta)**2/4
    # Two independent gauge-generator norms, a common magnitude, one active channel
    n=rng.normal(size=2)+1j*rng.normal(size=2)
    n/=np.linalg.norm(n)
    sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]],np.eye(2)])
    gen=sig*(np.array([g,g,g,-gp])/2)[:,None,None]
    G=(n.conj()@gen@n).real
    near((G@G)/2,(g*g+gp*gp)/8)
    near((4*(g*g+gp*gp)/8*f0**2*(np.sin(beta)*np.cos(beta))**2)/mZ2,1+c)
print("300 complex field, stereographic, neutral kinetic, bisector and gauge norm tests passed.")

