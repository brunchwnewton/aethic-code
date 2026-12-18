"""Step 2 dual modes, Step 3 trial joint cost. Requires NumPy and SciPy."""
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import expm
rng = np.random.default_rng(787)
def frame(x):
    a,b,c=x
    return expm(np.array([[a,b+1j*c],[b-1j*c,-a]]))
def coshd(X,Y):
    return np.trace(np.linalg.solve(X,Y)).real/2
def near(x,y):
    np.testing.assert_allclose(x,y,rtol=1.e-9,atol=1.e-9)
for _ in range(48):
    n=rng.integers(2,9)
    xs=[frame(rng.normal(size=3)*.45) for _ in range(n)]
    weights=rng.dirichlet(np.ones(n))
    b=weights@np.cos(rng.uniform(-1.2,1.2,n))
    S=sum(w*x for w,x in zip(weights,xs))
    a=np.sqrt(np.linalg.det(S).real)
    H=S/a
    near(np.linalg.det(H),1)
    near(a,sum(w*coshd(H,x) for w,x in zip(weights,xs)))
    near(a*a,1+sum(2*weights[i]*weights[j]*(coshd(xs[i],xs[j])-1)
                              for i in range(n) for j in range(i)))
    def cost(v):
        A=frame(v[:3])
        return np.exp(v[3]) * coshd(A,S)-b*v[3]
    result=minimize(cost,np.zeros(4),method="BFGS",tol=1.e-9)
    near(result.fun,b*(1+np.log(a/b)))
    np.testing.assert_allclose(frame(result.x[:3]),H,atol=2.e-6)
    np.testing.assert_allclose(np.exp(result.x[3]),b/a,atol=2.e-6)
for u in [0,.05,.7,np.arccosh(2),2]:
    X=frame([u,0.,0.])
    S=(X+np.linalg.inv(X))/2
    a=np.sqrt(np.linalg.det(S))
    near(S/a,np.eye(2))
    near((1+a)/2,np.cosh(u/2)**2)
print("48 joint fits, pairwise determinant identity and 5 balanced examples passed.")

