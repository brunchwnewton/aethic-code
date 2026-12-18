"""Reproduce the projector, signed shear, material response and 30-record test.
Run with Python and SymPy. By default this verifies the shipped exact certificate.
Use --export to regenerate the CSV and the small data set for the chapter.
"""
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import csv, io, json, sys
import sympy as s
if not __debug__: raise RuntimeError("Run with assertions enabled")
base=Path(__file__).resolve().parents[1]
a,b,d,f,x,y,r,t=coords=s.symbols('a b d f x y r t',real=True)
v=s.Matrix(coords)
w=x+s.I*y
z=r-s.I*t
X=s.Matrix([[a+s.I*b,z,d],[w,-2*a,z.conjugate()],[f,w.conjugate(),a-s.I*b]])
J=s.eye(3)[:,::-1]
def zero(u): assert s.expand(u)==0
def mz(M): assert all(s.simplify(e)==0 for e in M)
D=s.expand(X.det())
Q=s.expand((X**2).trace()/2)
G=s.hessian(Q,coords)/2
grad=G.inv()*s.Matrix([D.diff(u) for u in v])
mat=lambda col: X.xreplace(dict(zip(coords,col)))
# Matrix representative of the ordinary rows in coordinates (a,m,x,r)
E=s.eye(8)
B=s.Matrix.hstack(E[:,0],E[:,2]+E[:,3],E[:,4],E[:,6])
h=B.T*G*B
R=h.inv()*B.T*G
P=B*R
mz(P*P-P);mz(P.T*G-G*P)
N=s.zeros(3);N[0,2]=1;N[2,0]=-1
Real=(X+X.conjugate())/2
mz(mat(P*v)-Real-(N*Real).trace()*N/2)
zero((v.T*G*P*v)[0]-(3*a*a+(d+f)**2/4+2*x*r))
assert P.rank()==4 and (G*P).rank()==4
Y=s.Matrix([[0,1,0],[1,0,1],[0,1,0]])
Z=s.eye(3)[:,0]
K=s.Matrix.hstack(Z,Y*Z,Y**2*Z)
assert K.det()!=0 and K.conjugate()==K
mz(Y**2/2-(s.eye(3)+J)/2)
W=J*Z
mz(Z*Z.T*J-W*W.T*J-N)
# Physical line element
S,U,V,k,ds,dy,dp=s.symbols('S U V k ds dy dp',positive=True)
kap=k/s.sqrt(S);rho=s.sqrt(S)*ds-V*kap/2
co=s.Matrix([s.sqrt(S/U)*dy/s.sqrt(3), s.sqrt(S*U)*(dp-k/S),kap,rho])
assert s.simplify((co.T*h*co)[0]-(2*k*ds-V*k**2/S+S*dy**2/U+S*U*(dp-k/S)**2))==0
print('Projector, witness, selected signature and full P1 interval passed.')
lam,c,prof,mu=s.symbols('lam c prof mu',real=True)
signed=2*lam-1
shift=mu*prof
M=s.zeros(8);M[6,4]=M[7,5]=1
mz(M**2);mz(M.T*G-G*M)
delta=mat(M*v);X1=X+shift*delta
zero((X1**2).trace()/2-Q-2*shift*(x*x+y*y))
zero(X1.det()-D-2*shift*(f*(x*r+y*t)-a*(x*x+y*y))-shift**2*f*(x*x+y*y))
zero((X1.det().subs(mu,signed*c/2)-(X+(lam-s.Rational(1,2))*c*prof*delta).det()))
zero((X1.det().subs(mu,mu)+X1.det().subs(mu,-mu))/2-D-shift**2*f*(x*x+y*y))
print('Signed contrast, mass normalization, shear and even response passed.')
# Derivative coordinates for the probes. All operations below are exact.
mz(mat(grad)-2*(X**2-s.Rational(2,3)*Q*s.eye(3)))
vals=[]
for row in product((0,1,-1,2,-2),repeat=8):
    if not any(row) or next(i for i in row if i)<0:continue
    A,B0,D0,F0,X0,Y0,R0,T0=row
    if 3*A*A-B0*B0+D0*F0+2*X0*R0+2*Y0*T0:continue
    if D.xreplace(dict(zip(coords,row)))!=0:continue
    vals.append(row)
vals.sort(key=lambda u:sum(map(abs,u)))
assert len(vals)==632
orient=list(combinations(range(8),2))
axes=list(combinations_with_replacement(range(4),2))
def readings(row):
    p=s.Matrix(row)
    g=grad.xreplace(dict(zip(coords,row)))
    gh,u=R*g,R*p
    o=[g[i]*p[j]-g[j]*p[i] for i,j in orient]
    b=[(gh[i]*u[j]+gh[j]*u[i])/(4 if i==j else 2) for i,j in axes]
    return o+b+[i*j for i in g for j in p]
M0=s.Matrix([readings(row) for row in vals])
U0=M0[:,:28];V0=M0[:,28:38]
# Choose ten arrows which work as both independent orientation probes and
# base metric probes once their partners have been added. Then extend to 20.
core=[0,142,143,154,155,156,157,158,162,163,164,165,166,167,168,169,170,171,172,173]
pairs=[]
for i in core[:10]:
    u=s.Matrix(vals[i])
    V=mat(u)
    n=grad.xreplace(dict(zip(coords,u)))/2
    mz(mat(n)-V**2)
    up=tuple(u+n)
    pairs.append(up)
    assert mat(s.Matrix(up))**2==V**2
    row=s.Matrix([readings(up)])-M0[i,:]
    pr=R*n
    assert row[:,:28]==s.zeros(1,28)
    assert row[:,28:38]==s.Matrix([[pr[b]*pr[d]*(1 if b==d else 2) for b,d in axes]])
    assert (pr.T*h*pr)[0]>=0
    assert row[:,38:]==s.Matrix([[2*q*k for q in n for k in n]])
vals+=pairs
rows=core+list(range(len(vals)-10,len(vals)))
M0=M0.col_join(s.Matrix([readings(u) for u in pairs]))
U0=M0[:,:28];V0=M0[:,28:38]
ii=list(U0[rows,:].rref()[1]);assert len(ii)==20
A=U0[rows,ii];B0=V0[rows,:]
J0=A.row_join(B0)
assert A[:20,:].det()!=0 and J0.det()!=0
W0=B0[20:,:]-B0[:10,:]
print("Ten paired responses determinant",W0.det())
assert W0.det()!=0 and A[20:,:]==A[:10,:]
assert U0.rank()==20
print('First 20 isolate orientations. Full 30 by 30 minor determinant',J0.det())
assert M0[:,38:].rank()==47
print('Full unrestricted double-zero derivative rank 47.')
C0=s.eye(30)-A*(A.T*A).inv()*A.T
assert C0.rank()==10 and (B0.T*C0*B0).det()!=0 and C0*A==s.zeros(30,20)
# Gravity supply c reproducing the trace pairing with the inverse metric
tau=s.Matrix([h.inv()[i,j]*(1 if i==j else 2) for i,j in axes])
c=J0.T.inv()*s.zeros(20,1).col_join(tau)
assert U0[rows,:].T*c==s.zeros(28,1) and B0.T*c==tau
c2=c.dot(c)
ep=-4/c2
zero(ep**2*c2/2+2*ep)
print("Trace coefficients",list(c[-10:,:]))
print('Ten projected source responses. Trace residual squared norm',c2)
# Probe responses and nilpotent flag
csvfile=io.StringIO()
writer=csv.writer(csvfile,lineterminator='\n')
writer.writerow(['record']+list(map(str,coords))+['trace_residual']+['angle_'+str(i)+str(j) for i,j in [orient[k] for k in ii]]+['h_'+str(i)+str(j) for i,j in axes])
for k,i in enumerate(rows):
    n=mat(s.Matrix(vals[i]))
    assert (n**3).expand()==s.zeros(3) and (n**2).rank()==1
    writer.writerow([k+1]+list(vals[i])+[c[k]]+list(J0[k,:]))
def data(p,s0):
    if '--export' in sys.argv:p.write_text(s0)
    else:assert p.read_text()==s0,p.name
data(base/'checks'/'thirty_records.csv',csvfile.getvalue())
# How much of a unit discrepancy survives orientation relaxation?
lab=[]
for n in range(20,31):
    j=A[:n,:];k=B0[:n,:];pr=s.eye(n)-j*(j.T*j).inv()*j.T
    assert all(pr[i,i]==(s.Rational(1,2) if i<n-20 or i>=20 else 0) for i in range(n))
    assert pr.rank()==n-20 and (pr*k).rank()==n-20
    assert sum(pr[i,i] for i in range(n))==n-20
    lab.append([[float(pr[i,i])]+[float(t) for t in (k.T*pr[:,i])] for i in range(n)])
data(base/'publishing'/'responses.json',json.dumps([[list(map(float,(R*grad.xreplace(dict(zip(coords,vals[i])))/2))),list(map(float,W0[j,:]))] for j,i in enumerate(core[:10])],separators=(',',':'))+'\n')
# Directional test for the density variation, including the volume factor.
testh=s.Matrix([[2,1,0,0],[1,-1,3,0],[0,3,-2,1],[0,0,1,4]])
Z0=B*h.inv()*testh*R/2
mz(Z0.T*G+G*Z0-R.T*testh*R)
dH=s.Matrix([testh[i,j] for i,j in axes])
for i,k in enumerate(rows):
    r0=s.Matrix(vals[k]);V0a=mat(r0)
    zero((V0a**2*mat(Z0*r0)).trace()-(B0[i,:]*dH)[0])
print('Material variations, 30 nilpotent arrows, adjoint and all 11 lab tables passed.')

# Two pairs separate the signed source shear from arbitrary horizontal strain.
p1=s.Matrix([0,2,0,0,1,0,2,0])
p2=s.Matrix([0,2,0,0,2,0,1,0])
assert p1==s.Matrix(vals[rows[7]])
s0=s.symbols('s0',real=True)
def compare(p):
    n=grad.xreplace(dict(zip(coords,p)))/2
    assert mat(n)==(mat(p)**2).expand() and (mat(p)**3).expand()==s.zeros(3)
    out=(mat((E+s0*M)*(p+n)).det()-mat((E+s0*M)*p).det()).expand()
    return n,out
n1,r1=compare(p1)
n2,r2=compare(p2)
assert R*n1==R*n2==s.Matrix([-2,s.Rational(5,2),0,0])
zero(r1-8*s0-5*s0**2);zero(r2-32*s0-80*s0**2)
zero((16*r1-r2)/96-s0)
more=s.Matrix([readings(tuple(k)) for k in [p2,p2+n2]])
table=M0[rows,:38].col_join(more[:,:38])
last=[]
for p0 in [s.Matrix(vals[i]) for i in rows]+[p2,p2+n2]:
    last.append((mat(p0)**2*mat(M*p0)).trace().expand())
assert table.row_join(s.Matrix(last)).rank()==31
assert last[-1]-last[-2]-last[27]+last[7]==24
# A fixed calibration, arbitrary base strain and a hidden signed mass change.
o1,o2,g0,d0,c0=s.symbols('o1 o2 g0 d0 c0',real=True)
zero((o2+g0+16*c0*d0-o2)-(o1+g0+4*c0*d0-o1)-12*c0*d0)
# Stationarity for the earlier conditioning and an affine discrepancy in signed weight.
q0,A0,b0,k0=s.symbols('q0 A0 b0 k0',positive=True)
goal=s.symbols('goal',real=True)
U=A0/q0+b0*s.log(q0)+k0*(q0-goal)**2/2
zero(s.diff(U,q0)*q0**2-(-A0+b0*q0+k0*q0**2*(q0-goal)))
assert s.simplify(s.diff(U,q0,2).subs({k0:0}).subs(q0,A0/b0)-b0**3/A0**2)==0
print("32 readings, rank 31, coefficient 12, finite pure-shear inverse and stationary cost passed.")
poly=b0*q0-A0+k0*q0**2*(q0-goal)
zero(poly.subs({q0:s.Rational(5,2),A0:2,b0:1,k0:s.Rational(4,25),goal:3}))
assert s.diff(poly,q0).subs({q0:1,A0:2,b0:1,k0:s.Rational(4,25),goal:3})==s.Rational(13,25)
