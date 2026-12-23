"""Independent finite checks for the interference edition. Python 3 + NumPy.
Examples support identities, not physical calibration or a proof of uniqueness."""
import math
from fractions import Fraction
import numpy as np
from numpy.testing import assert_allclose

rng = np.random.default_rng(20261221)
I = np.eye(2)
J = np.array([[0., -1.], [1., 0.]])
def rot(a):
    return I*math.cos(a)+J*math.sin(a)

def close(a,b):
    assert_allclose(a,b,atol=2e-12,rtol=1e-12)

err = 0
for i in range(1,401):
    n = int(rng.integers(1,35))
    a = rng.random(n)
    angles = rng.normal(size=n)*6
    M = sum(u*rot(th) for u,th in zip(a,angles))
    D = np.linalg.det(M)
    K = np.cos(angles[:,None]-angles[None,:])
    close(M.T @ M,I*D)
    close(a @ K @ a,D)
    close(abs(a @ np.exp(1j*angles))**2,D)
    err=max(err,abs(a @ K @ a-D))
    close(np.linalg.det(rot(-.47) @ M),D)
    # Compute terminal responses via a 4x4 real linear network.
    B = np.kron(np.array([[1.,1.],[1.,-1.]])/np.sqrt(2),I)
    turns = np.eye(4); delta = rng.normal()*10
    turns[2:,2:] = rot(delta)
    channel = B @ turns @ B
    close(channel.T @ channel,np.eye(4))
    inputs = np.vstack([M,np.zeros_like(I)])
    P,Q = np.split(channel @ inputs,2)
    close(np.linalg.det(P),D*math.cos(delta/2)**2)
    close(np.linalg.det(P)+np.linalg.det(Q),D)
    # Neutral refinement preserves the earlier output label.
    split = rng.random(2)
    split = split / split.sum()
    child = np.sqrt(split[0])*P,np.sqrt(split[1])*P
    close(sum(map(np.linalg.det, child)),np.linalg.det(P))
print(f'400 finite families, maximum pair-sum error {err:.3g}. All squared norms and refinements passed.')

# A common disk cannot undo a relative phase. Independent disks can undo it.
close(I+rot(math.pi),np.zeros_like(I))
v=np.array([.7,.1])
close(I @ v+rot(math.pi) @ (rot(-math.pi) @ v),2*v)
close(sum(rot(x) for x in (0,2*math.pi/3,4*math.pi/3)), np.zeros_like(I))
# For equal off-diagonal cosines -1, the constant vector is negative.
v3=np.ones(3)
close(v3@(2*np.eye(3)-np.ones((3,3)))@v3,-3)
print('Dark pair, independent adjustments, collective cancellation and inconsistent cosine table passed.')

quarter=Fraction(1,4)
def fourth(t):
    return t*t/(t*t+(1-t)*(1-t))
assert fourth(quarter)==Fraction(1,10)
assert fourth(Fraction(1,2))**2==quarter
for n in range(1,40):
    for a in range(n+1):
        for b in range(n+1-a):
            x,y=Fraction(a,n),Fraction(b,n)
            s=x+y
            if s: assert s*(x/s+y/s)==s
print('Nested refinement: fourth-power rival gives 1/10 directly and 1/4 in two steps.')

# For a nonuniform room distribution integrate the proposed polynomial,
# then independently compare with the angular third harmonic.
delta=np.linspace(-math.pi,math.pi,1001)
d=(1+np.cos(delta))/2
for eps in (-1,-.25,0,1,2):
    f=np.poly1d([6*eps,-6*eps,1+eps])
    assert np.min(f(d))>=-1e-13
    F=f.integ()
    close(2*F(d)-1,(1-eps/8)*np.cos(delta)+eps/8*np.cos(3*delta))
    close(F(d)+F(1-d),1.)
assert .1 < math.cos(math.pi/3)**2 < .6
print('Two-demand threshold, complementary areas and optional third harmonic passed.')

# Check the repeated-frame phase swap of Appendix A and II's matrix example.
h=np.diag(np.exp(-1j*np.array([math.pi/4,math.pi/8])))
close(np.linalg.matrix_power(h,4),np.diag([-1.,-1j]))
close(np.linalg.matrix_power(h,8),np.diag([1.,-1.]))
A=np.array([[1,1],[1,-1]])/np.sqrt(2)
close(A @ np.linalg.matrix_power(h,8) @ A,np.array([[0.,1.],[1.,0.]]))
O=np.array([[2.,1.+2j],[1.-2j,-3.]])
for angle in np.linspace(0,math.tau,101):
    v=np.array([1.,np.exp(1j*angle)])/np.sqrt(2)
    close(v.conj() @ v,1.)
    close(v.conj() @ O @ v,np.trace(O)/2+(np.exp(1j*angle)*O[0,1]).real)
print('Frame phases, output swap and normalized two-component observable passed.')
print('All finite checks passed.')
