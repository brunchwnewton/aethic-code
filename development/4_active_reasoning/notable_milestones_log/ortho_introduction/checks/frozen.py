"""Polynomial identity test on the whole regular four-dimensional chart.
All equalities use s=sin^2 x, h=sinh^2 y, d=s_x, e=h_y. Here ell=1.
"""
import sympy as sy
s,h,d,e,m,q,j=sy.symbols('s h d e m q j')
S=s+h
U=j-h
V=s+j-m*d+q**2*(1-2*s)
N=V-U
I=sy.eye(4)
t,x,y,p=[I[:,i] for i in range(4)]
k=t+h*p
g=k*x.T+x*k.T-U*(k*p.T+p*k.T)-N/S*k*k.T+S*(y*y.T/U+U*p*p.T)
inv=(x*((s*t+p).T)+(s*t+p)*x.T+V*x*x.T+U*y*y.T+(p-h*t)*(p-h*t).T/U)/S
def diff(f,i):
    if i==1:return d*f.diff(s)+2*(1-2*s)*f.diff(d)
    if i==2:return e*f.diff(h)+2*(1+2*h)*f.diff(e)
    return 0*f
def simp(f):
    return sy.cancel(f)
def reduce(f):
    t=sy.cancel(f).as_numer_denom()[0]
    t=sy.rem(t,d**2-4*s*(1-s),d)
    return sy.rem(t,e**2-4*h*(1+h),e).expand()
idx=range(4)
assert (g*inv-I).applyfunc(simp)==sy.zeros(4)
A=-q*d*k/(2*S)
F=sy.Matrix(4,4,lambda i,j:diff(A[j],i)-diff(A[i],j))
Fup=(inv*F*inv).applyfunc(simp)
assert all(reduce(sum(diff(S*Fup[i,j],i) for i in idx))==0 for j in idx)
E=2*(F*inv*F.T-g*sy.trace(F*Fup.T)/4)
rhs=E+2*(g[:,0]*g[0,:]+N/S*g)
dg=[diff(g,i) for i in idx]
lower=[sy.Matrix(4,4,lambda a,b:(dg[a][b,l]+dg[b][a,l]-dg[l][a,b])/2) for l in idx]
gamma=[sum((inv[i,l]*lower[l] for l in idx),sy.zeros(4)).applyfunc(simp) for i in idx]
grad=[0,d/S,e/S,0]
for i in idx:
    for b in range(i,4):
        R=sum(diff(gamma[z][i,b],z)+grad[z]*gamma[z][i,b] for z in idx)-diff(sy.sympify(grad[b]),i)
        R-=sum(gamma[z][i,f]*gamma[f][b,z] for z in idx for f in idx)
        residual=reduce(R-rhs[i,b])
        assert residual==0,(i,b,residual)
        print('Einstein residual',i,b,residual)
assert reduce(sy.trace(inv*rhs)-6*N/S)==0
print('Inverse, four Maxwell divergences, ten Einstein components and trace passed symbolically.')
