"""Entry 1001. Finite checks of frame changes and the two quotient tests."""
import numpy as np
from numpy.testing import assert_allclose as check
def B(z,t):
    a=np.tanh(t)
    return np.array([z[0]-a,z[1]/np.cosh(t)])/(1-a*z[0])
def dB(z,w,t):
    a=np.tanh(t)
    return (np.array([w[0],w[1]/np.cosh(t)])+a*w[0]*B(z,t))/(1-a*z[0])
def real(z):
    return np.r_[z.real,z.imag]
def event(z):
    v=real(z)
    return np.outer(v,v)
def ray(z):
    return np.outer(z,z.conj())
def close(x,y): check(x,y,atol=2e-12,rtol=2e-12)
z=np.array([0,1],dtype=complex)
w=1j*z
e1=np.array([1,0],dtype=complex)
close(event(z),event(-z)); close(ray(z),ray(w))
assert not np.allclose(event(z),event(w))
for t in [.21,.5,np.arcsinh(1),1.3]:
    assert not np.allclose(event(B(z,t)),event(B(-z,t)))
    close(event(B(e1,t)),event(B(-e1,t)))
    # A third reference boost along e2 is a conjugate by the coordinate swap.
    assert not np.allclose(event(B(e1[::-1],t)),event(B(-e1[::-1],t)))
    for k in range(-4,5):
        p=B(z,2*k*t)
        v=dB(z,w,2*k*t)
        close(v,w/np.cosh(2*k*t))
        close(dB(p,v,t),w/np.cosh((2*k+1)*t))
        close(B(p,t),B(z,(2*k+1)*t))
    # A response to an even tensor test on the lift of each receiver.
    # Compute by pushing the support and tangent separately.
    def moment(n,side,frame):
        p=side*B(z,2*n*t)
        v=side*dB(z,w,2*n*t)
        u=real(B(p,frame)); a=real(dB(p,v,frame))
        return np.einsum('i,j,k,l->ijkl',u,u,a,a)
    for frame in [0,t]:
        A=sum(moment(n,1,frame) for n in range(-48,49))
        D=sum(moment(n,-1,frame) for n in range(-48,49))
        assert np.linalg.norm(A)>.01
        close(A,D)
    # For the second quotient, pairing n in the positive orbit with n+1
    # in the reflected orbit gives opposite points and opposite tangents.
    for n in range(-4,5):
        p=B(z,2*n*t); v=dB(z,w,2*n*t)
        q=-B(z,2*(n+1)*t); u=-dB(z,w,2*(n+1)*t)
        close(B(p,t),-B(q,t)); close(dB(p,v,t),-dB(q,u,t))
    print('t = %.6g, maximum residual in tensor moments %.2g' % (t,np.max(abs(A-D))))
# One accessible direction of the metric. Invisible stresses may differ.
J=np.array([[1.,2.],[0.,0.]])
a,b=np.array([3.,4.]),np.array([3.,-5.])
close(J.T@a,J.T@b)
close(J@np.array([-2.,1.]),[0.,0.])
print('Checks passed. No physical stress or conservation law was assumed.')
