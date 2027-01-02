"""Checks for the R1525 local square and uniqueness arguments.
Independent of the package. Requires NumPy, SciPy and SymPy.
"""
import numpy as np
import sympy as sp
from scipy.linalg import expm

rng = np.random.default_rng(152523)
def vec(n=2):
    return rng.standard_normal(n) + 1j*rng.standard_normal(n)
def mat():
    return 0.25*vec(4).reshape(2, 2)
def herm():
    B = mat()
    return B+B.conj().T
eye = np.eye(2)
zero = 0*eye
dag = lambda A: A.conj().T
det = np.linalg.det
norm = np.linalg.norm
inv = np.linalg.inv
form = 1j*np.block([[zero,eye],[-eye,zero]])
for omega, doppler in ((1,1.5),(2,1),(.3,.3),(1.7,2.5)):
    A = np.sqrt(omega)*np.diag([np.sqrt(doppler),1/np.sqrt(doppler)])
    g = np.block([[A,zero],[zero,inv(dag(A))]])
    assert np.allclose(dag(g)@form@g,form) and np.isclose(det(g),1)
    assert np.isclose(abs(det(A)),omega)
    assert np.isclose(norm(A[:,0])**2/omega,doppler)
print("PASS  All-view SU(2,2) chart realizes independent scale and boost at the origin.")

def size(h,A,c,X):
    M = X-A
    return norm(M@c)**h/abs(det(M))**(h+1)
A0 = -1j*eye
err = 0.
factors = []
for h in (1,2,3,4):
    for _ in range(12):
        a = mat()
        g = expm(np.block([[a,herm()],[herm(),-dag(a)]]))
        P = lambda Y: g[2:,:2]@Y+g[2:,2:]
        G = lambda Y:(g[:2,:2]@Y+g[:2,2:])@inv(P(Y))
        c,X = vec(),herm()
        kappa = (X-A0)@c
        Omega = 1/abs(det(P(X)))
        D = norm(inv(dag(P(X)))@kappa)**2/norm(kappa)**2/Omega
        ratio = size(h,G(A0),P(A0)@c,G(X))/size(h,A0,c,X)
        factor = abs(det(P(A0)))**(h+1)
        factors.append(factor)
        err = max(err,abs(ratio*Omega**(h/2+1)/D**(h/2)/factor-1))
assert err<1e-10 and max(factors)>1.2
print(f"PASS  B3 raw packet factor from {min(factors):.3g} to {max(factors):.3g}, corrected error {err:.1e}.")

a,k,t=sp.symbols("a k t",positive=True)
series = sum(sp.binomial(a,j).expand(func=True)**2*(k*t**2)**j/(j+1) for j in range(3))/(1+t**2)**a
series = sp.series(series,t,0,6).removeO().expand()
assert sp.simplify(series.coeff(t,2).subs(k,2/a)) == 0
assert sp.simplify(series.coeff(t,4).subs(k,2/a)+(a-1)*(a+2)/6) == 0
assert sp.simplify(series.coeff(t,2).subs(a,3/k)-2/(k+1)-(3-k)/(2*k*(k+1))) == 0
print("PASS  Fixed-view scalar powers for normalized two-level waves force k=2 for chance and k=3 for energy.")

J = np.diag([1,1,-1])
ip = lambda x,y: np.vdot(x,J@y)
def ref():
    v = vec()
    x = v/norm(v)*rng.uniform(0.2,0.65)
    return np.r_[x,1]/np.sqrt(1-norm(x)**2)
T = np.array([0,0,1])
U = np.array([.5,0,1])/np.sqrt(.75)
def angle(t,z,u):
    return np.angle(ip(t,z)*ip(z,u)/ip(t,u))
z = np.array([1j,0,1])
assert np.isclose(ip(z,z),0)
assert np.isclose(angle(T,z,U), angle((1+1j)*T, -2j*z,3*U))
assert abs(np.sin(angle(T,z,U)-angle(T,np.array([1,0,1]),U))) > .4
print("PASS  A nonconstant invariant phase survives for a null middle line.")

Ts=[ref() for _ in range(9)]
Gram = np.array([[-ip(t,u) for u in Ts] for t in Ts])
p = 2
V = np.array([(-ip(t,z))**(-p) for t in Ts])
for k in (1,2,3):
    tau = 1
    middle = Gram**(p-k)*abs(Gram)**(-2*tau)
    assert np.allclose(middle,Gram**(-(k-p+tau))*np.conj(Gram**(-tau)))
    M = np.outer(V,V.conj())*middle
    assert np.min(np.linalg.eigvalsh(M)) > -1e-10
    assert np.allclose(np.diag(M),abs(V)**2)
    assert np.max(abs(M-np.outer(V,V.conj())*Gram**(p-k))) > 1.e-3
    # For p=2 the integral of the analytic candidate is the original Gram kernel.
    integrated = Gram**(-k)*abs(Gram)**(-2*tau)
    assert abs(integrated[1,0]-Gram[1,0]**(-k))>1.e-4
print("PASS  Modified covariant algebraic forms have the same coherent diagonal, different totals on superpositions, and can even be positive for k<p.")

# Free Dirac current, treated as a real equation for commuting c-number spinors.
sigma = [sp.Matrix([[0,1],[1,0]]), sp.Matrix([[0,-sp.I],[sp.I,0]]), sp.diag(1,-1)]
id2 = sp.eye(2)
z2 = sp.zeros(2)
def as_real(M):
    B, C = M.as_real_imag()
    return sp.Matrix.vstack(B.row_join(-C),C.row_join(B))
alpha = [as_real(sp.diag(-s,s)) for s in sigma]
ibeta = as_real(sp.I*sp.Matrix.vstack(z2.row_join(id2),id2.row_join(z2)))
iphase = as_real(sp.I*sp.eye(4))
j = alpha[0]*alpha[1]*alpha[2]
assert j.T == -j and j*j == -sp.eye(8)
assert all(m.T==m for m in alpha)
h = sp.symbols('h0:36')
H = sp.zeros(8)
for m,(i,j) in enumerate((i,j) for i in range(8) for j in range(i,8)):
    H[i,j] = H[j,i] = h[m]
def comm_dim(extra):
    eq = [v for a in alpha+extra for v in H*a-a*H if v!=0]
    return len(h)-sp.linear_eq_to_matrix(eq,h)[0].rank()
dims = [comm_dim(ms) for ms in ([], [ibeta], [iphase], [ibeta,iphase])]
assert dims==[4,3,2,1]
eps = sp.I*sigma[1]
conj = sp.diag(sp.eye(4),-sp.eye(4))
C = as_real(sp.Matrix.vstack(z2.row_join(eps),(-eps).row_join(z2)))*conj
assert C*C==sp.eye(8) and C==C.T
assert all(C*a==a*C for a in alpha+[ibeta])
assert C*iphase == -iphase*C
print("PASS  Real symmetric Dirac Hessians, dimensions [bare, mass, phase, both] =", dims)

# Maxwell transverse-gradient identities. At E=(2,0,0), B=(1,3,0),
# derivatives of the isotropic h and rho must lie in their common plane.
E = sp.Matrix([2,0,0])
B = sp.Matrix([1,3,0])
N = E.cross(B)
z = sp.symbols('x0:11')
he,hb,re,rb = [sp.Matrix([z[i], z[i+1],0]) for i in range(0,8,2)]
a,b,c = z[8:]
system = []
for v in sp.eye(3).columnspace():
    system.extend(c*v.cross(B)+he.dot(v)*N-v.cross(rb)-a*v)
    system.extend(c*E.cross(v)+hb.dot(v)*N-re.cross(v)-b*v)
ker = sp.linear_eq_to_matrix(system,z)[0].nullspace()
assert len(ker)==1 and ker[0]/ker[0][-1]==sp.Matrix([0,0,0,0,2,0,1,3,0,0,1])
print("PASS  Local Maxwell transverse-gradient identities fix ten of eleven scalar entries at a non-null example.")

# R1525 G4 fields. Unscaled component values and ordinary frame derivatives
# at the identity on the unit leaf. The frame contributes 2F in curl.
directions = [sp.Matrix(x) for x in ([1,0],[0,1],[1,1],[1,-1])]
jets = []
for degree in (0,1):
    for u in directions[:3+degree]:
        V = sp.Matrix([(u.T*eps*s*u)[0] for s in sigma])
        for a in directions[:1+degree]:
            if degree==0:
                field,gradient = V,sp.zeros(3)
            else:
                field = (a.T*eps*u)[0]*V
                gradient = sp.Matrix([((-sp.I*s*a).T*eps*u)[0] for s in sigma])*V.T
            rotation = sp.Matrix([gradient[(i+1)%3,(i+2)%3]-gradient[(i+2)%3,(i+1)%3] for i in range(3)])
            assert gradient.trace()==0 and rotation == degree*field
            jets.append(field.col_join(gradient.reshape(9,1)))
M = sp.Matrix.hstack(*jets)
assert M.shape==(12,11) and M.rank()==11
assert M[:11,:].det() == -4096*sp.I
print("PASS  Two levels of one hand realize all local transverse Maxwell data, exact complex rank", M.rank())
basis = []
for v in directions[:3]:
    u = v/sp.sqrt(v.dot(v))
    a = eps*u.conjugate()
    assert (a.T*eps*u)[0]==1 and (u.T*eps*u)[0]==0
    V = sp.Matrix([(u.T*eps*s*u)[0] for s in sigma])
    assert (V.H*V)[0]==2
    basis.append(V)
assert sp.Matrix.hstack(*basis).det()==-2*sp.I
