"""Independent checks for Active-Space-Room-Closure.md. Python 3, NumPy.
Run python check_room_closure.py. Only synthetic geometry is used.
"""
import numpy as np
from math import pi, sqrt
rng = np.random.default_rng(20261221)


def close(a, b, tol=1e-11):
    err = np.max(np.abs(np.asarray(a) - np.asarray(b)))
    if not np.isfinite(err) or err > tol:
        raise AssertionError((err, tol))


def cayley(points, v):
    return (points - v) / (1 - v.conj() * points)


def edge(a, b, steps):
    """Geodesic segment in the disk, excluding the last vertex."""
    w = cayley(b, a) * np.arange(steps) / steps
    return (a + w) / (1 + a.conj() * w)


def check_loop(name, n, v, expected):
    # Find stationary record weights directly from angular gaps.
    a = np.exp(2j*pi*np.arange(n)/n)
    u = cayley(a[None, :], v[:, None])
    gaps = np.angle(np.roll(u, -1, axis=1)*u.conj()) % (2*pi)
    assert np.max(gaps) < pi
    t = np.tan(gaps/2)
    w = t + np.roll(t, 1, axis=1)
    w /= w.sum(axis=1, keepdims=True)
    assert np.min(w) > 0 and np.max(w) < 0.5
    residual = np.max(np.abs((w*u).sum(axis=1)))
    close(residual, 0)
    # Independently integrate the relative connection using successive
    # indefinite inner products in C^(2,1). No area formula is used here.
    T = np.c_[v, np.zeros_like(v), np.ones_like(v)] / np.sqrt(1-abs(v[:,None])**2)
    J = np.array([1,1,-1])
    def pair(x, y):
        return np.sum(x.conj()*J*y, axis=1)
    def increments(x, signature):
        return np.angle(signature*pair(x, np.roll(x,-1,axis=0)))
    e1 = np.c_[np.ones_like(v), np.zeros_like(v), v.conj()] / np.sqrt(1-abs(v[:,None])**2)
    close(pair(T,e1), 0)
    Tturn = increments(T,-1).sum()
    frame = np.array([increments(e1,1).sum()-Tturn,-Tturn])
    close(frame, [expected, expected/2], 3e-7)
    incoming = np.array([1.,1.])/sqrt(2)
    analyzer = np.array([[1.,1.],[1.,-1.]])/sqrt(2)
    for trips in [1,2]:
        phases = np.exp(-1j*trips*frame)
        out = analyzer @ (phases*incoming)
        close(abs(out[0])**2,np.cos(trips*expected/4)**2,3e-7)
        close((analyzer*phases.conj()) @ (phases*incoming), [1.,0.])
    alphas = []
    for z in [*[np.array([ai,0,1]) for ai in a], np.array([0,1,1])]:
        lift = z/(-pair(T,z))[:,None]-T
        close(pair(lift,lift), 1)
        close(pair(T,lift), 0)
        alphas.append((increments(lift,1)-increments(T,-1)).sum())
    close(alphas, expected, 3e-7)
    print(f"{name}  phase magnitude / pi = {alphas[0]/pi:.9f}"
          f"  weights {w.min():.5f} .. {w.max():.5f}  max drift {residual:.2g}")


angles = np.arange(32768)*2*pi/32768
check_loop("Old circle", 3, np.exp(1j*angles)/sqrt(17), pi/4)
check_loop("New circle", 5, np.exp(1j*angles)/sqrt(5), pi)
verts = np.array([1,1j,-1,-1j])*sqrt(sqrt(2)-1)
square = np.concatenate([edge(a,b,8192) for a,b in zip(verts, np.roll(verts,-1))])
check_loop("New square", 4, square, pi)
vertices5 = np.exp(2j*pi*np.arange(5)/5)*sqrt((sqrt(5)-1)/2)
pentagon = np.concatenate([edge(a,b,16384) for a,b in zip(vertices5,np.roll(vertices5,-1))])
check_loop("Pentagon", 5, pentagon, 2*pi)
r = 1/sqrt(5)
for n in (4,5):
    half = pi/n
    gap = 4*np.arctan((1+r)/(1-r)*np.tan(half/2))
    print(f"Regular {n}-probe circle, worst gap {np.degrees(gap):.6f} degrees")
    assert (gap < pi) == (n == 5)

# Sample on S^3, with no distribution for the radial variable inserted.
Z = rng.normal(size=(300000,4))
Z /= np.linalg.norm(Z,axis=1,keepdims=True)
z = Z[:,0::2]+1j*Z[:,1::2]
D = np.sort(abs(z[:,0])**2)
err = np.max(np.abs(D - (np.arange(len(D))+0.5)/len(D)))+0.5/len(D)
assert err < 0.004
print(f"Disk radial CDF  maximum empirical error {err:.6f}")
# General two-route model with overlap and imbalance, computed by direct
# row norms / feasibility. Coherence is a common witness, not an arm tag.
counter = 0
for angle in np.linspace(0,pi/2,9):
    a,b = np.cos(angle),np.sin(angle)
    for s in np.linspace(0,1,9):
        for delta in np.linspace(-pi, pi, 49):
            v1 = np.array([a,0])
            v2 = b*np.exp(1j*delta)*np.array([s,sqrt(1-s*s)])
            R = np.linalg.norm([v1+v2, v1-v2],axis=1)/sqrt(2)
            C = 2*a*b*s*np.cos(delta)
            close(R**2,[(1+C)/2,(1-C)/2])
            close((R**2).sum(),1)
            count = np.sum(abs(z[:128]) < R,axis=1)
            assert np.all(count == 1)
            counter += 1
print(f"Binary complement  {counter} settings passed")
# Global cancellation need not arise from a single dark pair.
u = np.exp(2j*pi*np.arange(3)/3)
close(u.sum(),0)
close(abs(u+np.roll(u,1)),1)
# Independent test of the finite multi-output extension by minimum cost.
A = np.array([1, 2j, -3, 0])
z4 = rng.normal(size=(200000,4,2))
radii = np.linalg.norm(z4,axis=2)
cost = np.full_like(radii, np.inf)
np.divide(radii,abs(A),out=cost,where=abs(A)>0)
prob = np.bincount(cost.argmin(axis=1),minlength=4)/len(cost)
close(prob,abs(A)**2/14,0.004)
print("Four outcomes  ", prob)
# Two curves matched in position and endpoint velocities: the offset shape
# f(t)=t^2(1-t)^2 gives integral f'(t)^2 dt = 2/105.
t = np.linspace(0., 1., 10001)
fp = 2*t*(1-t)*(1-2*t)
factor = (np.trapezoid if hasattr(np,'trapezoid') else np.trapz)(fp**2,t)
close(factor,2/105)
def leak(h,eps):
    return np.sin(0.25*factor*((h+eps)**2-h*h))**2
for h, target in ((0.,16.),(1.,4.)):
    ratio = leak(h,1.e-4)/leak(h,5.e-5)
    close(ratio,target,0.0003)
    print(f"Leakage with offset {h:g}, ratio on halving  {ratio:.8f}")
print("All checks passed.")
