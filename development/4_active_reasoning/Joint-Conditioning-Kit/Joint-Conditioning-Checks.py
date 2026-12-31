"""Checks accompanying Joint-Conditioning.md. Python 3, NumPy and mpmath.
All external inputs are listed here. No web or archive access at run time."""
import itertools
import numpy as np
import mpmath as m
m.mp.dps=60
def eq(a,b):
    np.testing.assert_allclose(a,b,atol=1e-12,rtol=1e-12)
def show(label,*vals):
    print(label,*(m.nstr(x,13) for x in vals))
# Bits in order r,c,1,2,3. Work in a 32-dimensional exterior algebra.
I=np.eye(32)
def create(k):
    a=np.zeros_like(I)
    for j in range(32):
        if (j>>k)&1==0:
            a[j|(1<<k),j]=(-1)**((j&((1<<k)-1)).bit_count())
    return a
r,c,*names=[create(i) for i in range(5)]
nr,nc=r@r.T,c@c.T
N=nr+nc
j=sum(a@a.T for a in names)
Q=j/3-nc
BL=2*j/3-I
Qo=Q-BL
Y=j/3-N/2
Yo=Y-BL
T3=Q-Y
K=(r-r.T)@(c-c.T)
C=r+r.T
Tplus=r@c.T
J=np.outer(I[31],I[0])
V=lambda x:np.cos(x)*I+np.sin(x)*K
turn=lambda x,T:V(x)@T@V(x).T
norm2=lambda X:np.linalg.norm(X,'fro')**2
comm=lambda X,Z:X@Z-Z@X
Ps=N@(2*I-N)
Pe=I-Ps
eq(K.T,-K)
eq(K@K,-I)
eq(comm(C,K),0)
eq(K@Q@K.T,-Qo)
eq(K@Y@K.T,-Yo)
eq(K@T3@K.T,-T3)
eq(K@Tplus@K.T,-Tplus.T)
eq(K@J@K.T,-np.outer(I[28],I[3]))
eq(C@J@C@I[1],I[30])
eq(C@J@C@I[2],0)
eq(C@turn(np.pi/2,J)@C@I[1],0)
eq(C@turn(np.pi/2,J)@C@I[2],-I[29])
angles=np.arange(10)*np.pi/9
for a,b,g in itertools.product(angles,repeat=3):
    W=turn(a,Q)@Pe+turn(b,Q)@Ps
    eq(norm2(comm(W,N)),16*np.sin(2*a)**2)
    eq(norm2(comm(W,C)),32*np.sin(a-b)**2)
    p=np.sin(a-g)**2
    eq(norm2(comm(W,turn(g,J))),2*p*(1+p))
    eq(np.linalg.eigvalsh(W),np.linalg.eigvalsh(Q))
print("32-state common rotation verified. 1000 independent triples of trial angles checked.")
for k in [1,2,5,38]:
    Z=m.quad(lambda p:p**k+(1-p)**k,[0,1])
    eq(float(Z),2/(k+1))
    s=m.quad(lambda p:(2*p-1)*p**k,[0,1])*(k+1)
    eq(float(s),k/(k+2))
# PDG 2026 pole/rest mass inputs and one-sigma errors in MeV
E,U,T=map(m.mpf,['0.51099895069','105.6583755','1776.93'])
dE,dU,dT=map(m.mpf,['0.00000000016','0.0000023','0.09'])
delta=m.mpf(2)/9
t=[delta+2*m.pi*i/3 for i in (1,2,0)]
root=m.sqrt
q=[1+root(2)*m.cos(x) for x in t]
A=[1+m.cos(x+m.pi/4) for x in t]
B=[1+m.cos(x-m.pi/4) for x in t]
P=[a*b for a,b in zip(A,B)]
S=[a*a+b*b for a,b in zip(A,B)]
for i in range(3):
    assert m.almosteq(2*P[i],q[i]**2) and m.almosteq(S[i],1+2*q[i])
def inv(e,u,tau):
    e,u,tau=map(m.mpf,(e,u,tau))
    a,b,c=map(root,(e,u,tau))
    return (e+u+tau)/(a+b+c)**2,m.atan2(root(3)*(b-a),2*c-a-b)
K0=m.mpf(2)/3
show('Observed Koide and angle',*inv(E,U,T))
show('Observed residuals',inv(E,U,T)[0]-K0,inv(E,U,T)[1]-delta)
show('Tau needed separately for exact K, exact phase /MeV',*(m.findroot(lambda y:inv(E,U,y)[i]-target,T) for i,target in enumerate([K0,delta])))
lead=[E*q0**2/q[0]**2 for q0 in q]
show('Pure e-calibrated square /MeV',*lead)
show('Required mu/e suppression in ppm and measurement-only discrepancy in sigma',
     (1-U/lead[1])*1e6,(lead[1]-U)/root(dU**2+(lead[1]*dE/E)**2))
# g^2 system. The smaller positive solution of a quadratic can be spurious.
def fit(e,u,a=A,b=B,verbose=False):
    p=[x*y for x,y in zip(a,b)]
    s=[x*x+y*y for x,y in zip(a,b)]
    aa=(p[0]/e)**2-(p[1]/u)**2
    bb=s[1]-s[0]
    cc=e*e-u*u
    results=[]
    for sign in (-1,1):
        g2=(-bb+sign*root(bb**2-4*aa*cc))/(2*aa)
        M2=(g2*p[0]/e)**2-g2*s[0]+e**2
        if verbose:show('Trial g^2 and M^2 in MeV^2',g2,M2)
        if g2<=0 or M2<=0:continue
        heavy=[root((M2+g2*z+root((M2+g2*z)**2-4*(g2*y)**2))/2) for y,z in zip(p,s)]
        light=[g2*y/H for y,H in zip(p,heavy)]
        if abs(light[0]-e)+abs(light[1]-u)<m.mpf('1e-30'):
            results.append((root(g2),root(M2),light,heavy))
    assert len(results)==1
    return results[0]
g,M,L,H=fit(E,U,verbose=True)
show('g [GeV], M [TeV], M_0 [MeV], epsilon',g/1e3,M/1e6,g*g/(2*M),g*g/(2*M*M))
show('Split light [MeV]',*L)
show('Heavy [TeV]',*(h/1e6 for h in H))
show('Split K, delta, K−2/3, delta−2/9',*inv(*L),inv(*L)[0]-K0,inv(*L)[1]-delta)
show('Tau pull vs measured', (L[2]-T)/dT)
show('Unsplit symmetric model [MeV]',fit(E,U,q,q)[2][2])
show('Absolute corrections from common leading scale [MeV]',*(l-g**2*p/M for l,p in zip(L,P)))
show('Fractional suppressions ppm',*((1-M/h)*1e6 for h in H))
def deriv(i,var):
    def get(e,u):
        g,M,L,H=fit(e,u)
        return (g/1e3,M/1e6,L[2])[i]
    return m.diff(lambda x:get(x,U),E)*dE if var==0 else m.diff(lambda x:get(E,x),U)*dU
show('Linear errors [GeV, TeV, MeV] from e and mu, independent',*(root(deriv(i,0)**2+deriv(i,1)**2) for i in range(3)))
probs=[]
for a,b,l,h in zip(A,B,L,H):
    X=m.matrix([[0,g*a],[g*b,M]])
    pl=(g*g*a*a-l*l)/(h*h-l*l)
    pr=(g*g*b*b-l*l)/(h*h-l*l)
    probs.extend((pl,pr))
    assert m.almosteq(l*h,g*g*a*b)
    assert m.almosteq(M/h,root((1-pl)*(1-pr))*(1-(l/h)**2))
    assert m.almosteq(m.svd(X,compute_uv=False)[0],h)
    show('Left, right admixtures',pl,pr)
# Angle diagnostic. x is MSbar at MZ. No scale matching assumed.
x=m.mpf('.23122')
s=root(3*x/(1-x))
show('Weak theta degrees, s, 1−s², maximum one-block dephasing',
     m.asin(root(x))*180/m.pi,s,1-s*s,max(4*p*(1-p) for p in probs))
show('n inverted from first moment, x for n=38',2*s/(1-s),m.mpf(38)**2/(3*40**2+38**2))
# Common SO(3) misalignment versus independent frames
def factors(lam):
    return [(1+lam*(a-1))*(1+lam*(b-1)) for a,b in zip(A,B)]
def ratio(lam):
    b=factors(lam)
    return b[1]/b[0]
def bnd():
    eta=m.findroot(lambda z:ratio(z)-U/E,(m.mpf('.9999999'),1))
    return 1-eta,(1-eta)/(1-s*s)
show('Mu/e ratio for common, one end random, independent ends',ratio(1),ratio(s),ratio(s*s))
show('Maximum loss of relative correlation, maximal independent fraction',*bnd())
co=[A[i]+B[i]-2 for i in range(2)]
qu=[(A[i]-1)*(B[i]-1) for i in range(2)]
pa=co[1]-co[0];pb=2*(qu[1]-qu[0]);pc=co[0]*qu[1]-co[1]*qu[0]
assert pc>0 and pb*pb<4*pa*pc
show('Positive derivative numerator coefficients',pa,pb,pc)
for a in (T,T-dT):
    Kest=inv(E,U,a)[0]
    show('Averaging masses after square, minimum harmonic visibility at tau',a,root(1-2*root(6*a/(a+E+U))*(root(6/Kest)-3)/3))
# Trine POVM moment and common rotation of the comparison rays.
def ray(u): return np.array([1,np.exp(1j*u)])/np.sqrt(2)
F=[(2/3)*np.outer(ray(float(u)),ray(float(u)).conj()) for u in t]
eq(sum(F),np.eye(2))
for f in F:eq(np.trace(f@f)/2,2/9)
rng=np.random.default_rng(17)
for _ in range(24):
    R=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    for u,a,b in zip(t,A,B):
        for z,w in [(-np.pi/4,a),(np.pi/4,b)]:
            eq(2*abs(np.vdot(R@ray(z),R@ray(float(u))))**2,float(w))
# Same-scale and common mass tests
D=[v*10**6 for v in L] # eV
B0=M*10**6
neutral=[2*d*d/(B0+root(B0*B0+4*d*d)) for d in D]
show('Aligned hidden scale = M, neutral masses [eV]',*neutral)
show('Splitting ratio in aligned model, NuFIT 6.0 example',
     (neutral[1]**2-neutral[0]**2)/(neutral[2]**2-neutral[0]**2),m.mpf('74.9')/2534)
prod=m.fprod(D)**(m.mpf(2)/3)
show('Geometric mean of light masses [eV] if heavy geometric mean M',prod/B0)
show('Heavy geometric mean [GeV] if light geometric mean below 0.46 eV',prod/m.mpf('.46')/10**9)
# Variant. One extra Majorana mass on a bare singlet before eliminating the charged-style gap.
for a,b,l,h in zip(A,B,L,H):
    u,v=g*a,g*b
    B0=M # MeV
    M4=m.matrix([[0,u,0,0],[u,0,M,0],[0,M,0,v],[0,0,v,B0]])
    spectrum=sorted(abs(f) for f in m.eigsy(M4,eigvals_only=True))
    assert m.almosteq(m.det(M4),(l*h)**2)
    assert abs(m.fprod(spectrum)/(l*h)**2-1)<m.mpf("1e-36")
    show('Full 4x4 common gap, lightest eV',spectrum[0]*10**6)

# Competing hypothesis. The actual mass coefficient is the mean of squares.
w=m.exp(2j*m.pi/3)
Az=2*root(2)*m.exp(1j*delta)
Bz=m.exp(-2j*delta)
def minimize(tau,e=E,u=U):
    Z=4*(tau+w**2*e+w*u)/(e+u+tau)
    c1=-2*(Z.conjugate()*Az).real
    c2=10-2*(Z.conjugate()*Bz).real
    c3=2*(Az.conjugate()*Bz).real
    r0=(-c2+root(c2**2-3*c3*c1))/(3*c3)
    assert c2>0 and c3>0
    y=min(1,max(0,r0))
    return abs(Z-Az*y-Bz*y*y)**2-(1-y*y)**2,y
def endpoints(e,u):
    def D(y):return minimize(y,e,u)[0]
    ret=[]
    for lo,hi in [('1776.95','1776.965'),('1776.965','1776.98')]:
        lo=m.mpf(lo);hi=m.mpf(hi)
        assert D(lo)*D(hi)<0
        for _ in range(125):
            mid=(lo+hi)/2
            if D(mid)*D(lo)>0:lo=mid
            else:hi=mid
        ret.append((lo+hi)/2)
    return ret
bounds=endpoints(E,U)
assert minimize(T)[0]>0 and minimize(L[2])[0]>0
show("Tau endpoints [MeV] for any post-square phase law at fixed circular mean",*bounds)
for a in bounds:show("At endpoint, visibility",minimize(a)[1])
# Numerical local error propagation. The boundary sensitivity is evaluated with central differences.
ep,em=endpoints(E+dE,U),endpoints(E-dE,U)
up,um=endpoints(E,U+dU),endpoints(E,U-dU)
show("Endpoint errors /MeV, independent e,mu",*(root((ep[i]-em[i])**2+(up[i]-um[i])**2)/2 for i in (0,1)))
def two(amp):
    return [2+2*root(2)*amp*m.cos(phi)+(2*amp**2-1)*m.cos(2*phi) for phi in t]
amp=m.findroot(lambda y:two(y)[1]*E-two(y)[0]*U,(m.mpf('.999999'),1))
alpha=m.acos(amp)
pred=E*two(amp)[2]/two(amp)[0]
assert bounds[0]<pred<bounds[1]
show("Symmetric example, width radians and tau [MeV]",alpha,pred)
jump=2*(1-s/m.cos(alpha/3))/3
def harmonic(n):
    return sum(v*m.exp(1j*n*(2*j*m.pi/3+i*alpha/3))/2 for j,v in [(0,1-jump),(1,jump/2),(-1,jump/2)] for i in (1,-1))
assert m.almosteq(harmonic(1),s) and m.almosteq(harmonic(3),amp) and m.almosteq(harmonic(6),m.cos(2*alpha))
show("Illustrative Z3 branch weight, fundamental, third and sixth harmonic",jump,harmonic(1).real,harmonic(3).real,harmonic(6).real)
print("All assertions passed.")

