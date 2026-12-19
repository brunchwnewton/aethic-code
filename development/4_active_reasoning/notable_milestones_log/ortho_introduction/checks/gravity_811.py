"""Exact checks of Ernst-Bridge and Projective-Sources. Needs only SymPy.
Run from the collection root with python checks/gravity_811.py.
The metric test computes four-dimensional curvature directly in an
orthonormal reference chart at its origin. All H two-jets are arbitrary.
"""
from itertools import product
import sympy as s
def zero(a):
    for item in (list(a) if isinstance(a,s.MatrixBase) else [a]):
        v=s.factor(item)
        assert v==0,v
R=s.Rational
I=s.I
def real(names):return s.symbols(names, real=True)
J=s.eye(3)[:,::-1]
def projector(v):
    return v*v.H*J/(v.H*J*v)[0]
def inner(X,Y):return s.trace(X*Y)/2
def diff(m,pairs):return sum((m.diff(a)*b for a,b in pairs),s.zeros(*m.shape))
a,b,c,d,da,db,dc,dd=real('a b c d da db dc dd')
phi,E=a+I*b,c+I*d
F=c+a*a+b*b
p=projector(s.Matrix([1,phi,E/2]))
zero(p[0,2]-1/F)
dp=diff(p,[(a,da),(b,db),(c,dc),(d,dd)])
B0=s.Matrix([dc+I*dd+2*s.conjugate(phi)*(da+I*db)])
zero(inner(dp,dp)-(da**2+db**2)/F+(B0.H*B0)[0]/(4*F**2))
z=a+I*b;dz=da+I*db
p=projector(s.Matrix([z,1,0]))
dp=diff(p,[(a,da),(b,db)])
Y=s.Matrix([[0,dz,0],[0,0,-s.conjugate(dz)],[0,0,0]])
zero(inner(dp,dp))
zero((s.eye(3)-2*p)*(-2*dp)+2*Y-2*(z*s.conjugate(dz)-s.conjugate(z)*dz)*s.eye(3)[:,0]*s.eye(3)[2,:])
p=projector(s.Matrix([a,1,b]))
dp=diff(p,[(a,da),(b,db)])
n=1+2*a*b
zero(inner(dp,dp)-2*da*db/n+(a*db+b*da)**2/n**2)
kin=2*inner(dp,dp)
zero(kin.subs({b:0,db:0}))
zero(kin.diff(db).subs({b:0,db:0})-4*da)
zero(kin.diff(b).subs({b:0,db:0}))
print('Ernst target, null current and off-null variation passed.')
coords=real('x1 x2 x3')
x,y,z=coords
r1=s.sqrt(x*x+y*y+z*z);r2=s.sqrt((x-1)**2+y*y+z*z)
mean=(1/r2)/(1/r1+1/r2)
point={x:2,y:0,z:0}
zero(sum(mean.diff(q,2) for q in coords).subs(point)+R(5,27))
print('Normalized 3D compromise has Laplacian -5/27 at the test point.')
# Static metric at the origin in h_ij=(1+k |x|^2/4)^(-2) delta_ij.
# All coordinate derivative indices 0..3. h_ij,ab=-k delta_ab delta_ij for spatial indices.
H,k,L=real('H k Lambda')
g1=[0,*real('p1 p2 p3')]
g2=s.zeros(4)
for i in range(1,4):
    for j in range(i,4):
        g2[i,j]=g2[j,i]=s.Symbol('q%d%d'%(i,j))
u=s.Matrix([H,0,0,0])
rng=range(4)
G=s.diag(-1/H**2,H**2,H**2,H**2)
Gi=G.inv()
spatial=s.diag(0,1,1,1)
dg=[G.diff(H)*g1[i] for i in rng]
dgi=[-Gi*dg[i]*Gi for i in rng]
ddg={(i,j):G.diff(H,2)*g1[i]*g1[j]+G.diff(H)*g2[i,j]-k*H**2*spatial[i,j]*spatial for i,j in product(rng,repeat=2)}
def low(m,i,j):return (dg[i][m,j]+dg[j][m,i]-dg[m][i,j])/2
def dlow(l,m,i,j):return (ddg[l,i][m,j]+ddg[l,j][m,i]-ddg[l,m][i,j])/2
gam={(a,i,j):sum(Gi[a,m]*low(m,i,j) for m in rng) for a,i,j in product(rng,repeat=3)}
def dgam(l,a,i,j):
    return sum(dgi[l][a,m]*low(m,i,j)+Gi[a,m]*dlow(l,m,i,j) for m in rng)
def ric(i,j):
    return s.factor(sum(dgam(a,a,i,j)-dgam(j,a,i,a)+sum(gam[a,a,m]*gam[m,i,j]-gam[a,j,m]*gam[m,i,a] for m in rng) for a in rng))
Ric=s.Matrix(4,4,ric)
Ein=Ric-G*s.trace(Gi*Ric)/2
F=s.zeros(4)
for i in rng:F[i,0],F[0,i]=g1[i]/H**2,-g1[i]/H**2
dF=[s.zeros(4) for l in rng]
for l,i in product(rng,repeat=2):
    dF[l][i,0]=g2[l,i]/H**2-2*g1[i]*g1[l]/H**3
    dF[l][0,i]=-dF[l][i,0]
Fu=Gi*F*Gi
dFu=[dgi[l]*F*Gi+Gi*dF[l]*Gi+Gi*F*dgi[l] for l in rng]
div=s.Matrix([sum(dFu[a][a,i]+sum(gam[a,a,m]*Fu[m,i]+gam[i,a,m]*Fu[a,m] for m in rng) for a in rng) for i in rng])
lap=s.trace(g2)
zero(div+lap/H**3*u)
EM8=2*(F*Gi*F.T-G*s.trace(F.T*Fu)/4)
p8=L-k/H**2
rho8=3*k/H**2-L-2*lap/H**3
zero(Ein+L*G-EM8-(rho8+p8)*(G*u)*(G*u).T-p8*G)
print('Full 4D Einstein and Maxwell equations passed symbolically for arbitrary static H, gradient, Hessian, k and Lambda.')
X,Z,B,C,rate=real('X Z beta C rate')
nu=B*k/(4*s.pi)*(1/X-1/X**R(3,2))
P=(L-k/X)/(8*s.pi)+nu*(Z-1)+C*(Z-1)**2/2
rho=(2*X*P.diff(X)+Z*P.diff(Z)-P).subs(Z,1)
zero(8*s.pi*(rho-nu)-3*k/X+L)
zero((P.diff(Z).subs(Z,1)-nu))
zero(rho.diff(X).subs(X,1)-k*(B-3)/(8*s.pi))
zero(P.subs({X:rate**2,Z:1}).diff(rate,2)+6*k/(8*s.pi*rate**4))
A=s.Symbol('amplitude',positive=True)
N=1+2*A*b
red=((16*s.pi*P-2*L)*X).subs({Z:1/s.sqrt(N),X:A**2/N})
zero(red.subs(b,0)+2*k)
zero(red.diff(b).subs(b,0)+16*s.pi*A**3*nu.subs(X,A**2))
zero((4*s.pi*A**3*nu.subs(X,A**2))-B*k*(A-1))
print('Aligned action, branch derivative, coefficient 3 and adverse homogeneous clock sign passed.')
chi,m,r2,M2=real('chi mu x2 mu2')
xx=s.sin(chi)
K=1/xx-2*xx
zero(s.trigsimp(K.diff(chi,2)+2*s.cot(chi)*K.diff(chi)+3*K))
zero(s.limit(chi*K,chi,0)-1)
zero(s.integrate(xx-2*xx**3,(chi,0,s.pi/2))+R(1,3))
flux=-xx**2*K.diff(chi)
zero(flux-s.cos(chi)*(1+2*xx**2))
zero(s.trigsimp(flux.diff(chi)-3*K*xx**2))
x=s.Symbol('x',positive=True)
HH=1+m*(1/x-2*x)+M2*r2
S=x*x*(1-HH**-2)/2
zero(S.diff(m).subs({m:0,M2:0})-x*(1-2*x*x))
zero(S.diff(m,M2)+3*x**2*(1/x-2*x)*r2/HH**4)
zero((-HH**-2).diff(m,M2).subs({m:0,M2:0})+6*(1/x-2*x)*r2)
dt,dr=real('dt dr')
kap=(dt+H**2*dr)/x
zero(2*kap*(x*dr-x**2*kap/(2*H**2))+dt**2/H**2-H**2*dr**2)
h=HH.subs(M2,0)
v=-x*h.diff(x)/(h+x*h.diff(x))
zero(v-m*(1/x+2*x)/(1-4*m*x))
zero(v.subs(x,1)-3*m/(1+2*m)-18*m**2/((1+2*m)*(1-4*m)))
print('Projective kernel, integral, flux, coframe, mixed coefficients and circular speed passed.')

# Independent static unbalanced comparison via the Weyl equations
u0,z0,d0,m0,m1=real('rho height separation massA massB')
r0=s.sqrt(u0**2+z0**2)
r1=s.sqrt(u0**2+(z0-d0)**2)
f=-m0/r0
g=-m1/r1
mix=2*m0*m1/d0**2*((u0**2+z0*(z0-d0))/(r0*r1)-1)
zero(mix.diff(u0)-2*u0*(f.diff(u0)*g.diff(u0)-f.diff(z0)*g.diff(z0)))
zero(mix.diff(z0)-2*u0*(f.diff(u0)*g.diff(z0)+g.diff(u0)*f.diff(z0)))
zero(mix.subs({u0:0,z0:d0/2})+4*m0*m1/d0**2)
print('Both Weyl cross derivatives and inner-axis value passed.')
zero(K.diff(chi,2).subs(chi,s.pi/2)-3)
zero(flux.subs(chi,s.pi/4)-s.sqrt(2))
zero(K.diff(chi).subs(chi,s.pi/4)+2*s.sqrt(2))
zero(s.series((1+1/s.sqrt(1-m**2))/2,m,0,4).removeO()-1-m*m/4)
print('Pair-energy second derivative, quarter-turn flux and contrast expansion passed.')
