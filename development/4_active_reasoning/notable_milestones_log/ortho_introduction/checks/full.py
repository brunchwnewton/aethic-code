# Metric convention when applicable: contrast = 2*weight - 1 (Entry 782).
"""Exact full-space tensors in the principal frame, in unit radius.
Input (tan x, tanh y, tan p, tanh v), with x,p in (-pi/2,pi/2).
SymPy rationals or symbols. The parameter contrast may itself be symbolic.
"""
import sympy as sp
Q=sp.Rational

P1=(Q(3,4),Q(1,5),Q(5,12),Q(1,3))
P2=(Q(5,12),Q(1,4),Q(8,15),Q(1,2))

def square(a):
    return a*a.T

def wedge(a,b):
    return a*b.T-b*a.T

def tensors(point,contrast):
    X,Y,P,H=map(sp.sympify,point)
    contrast=sp.sympify(contrast)
    sinx,cosx=X/sp.sqrt(1+X*X),1/sp.sqrt(1+X*X)
    sinp,cosp=P/sp.sqrt(1+P*P),1/sp.sqrt(1+P*P)
    s,t=sinx**2,sinp**2
    h,j=Y**2/(1-Y**2),H**2/(1-H**2)
    sx,tp=2*sinx*cosx,2*sinp*cosp
    hy,jv=2*Y/(1-Y**2),2*H/(1-H**2)
    hyy,jvv=2+4*h,2+4*j
    c,e=1-2*s,1-2*t
    S,T,U=s+h,t+j,j-h
    D=s+t-2*s*t-contrast*sx*tp/2
    Dx,Dp=sx*e-contrast*c*tp,tp*c-contrast*e*sx
    Dxx=Dpp=2*(c*e+contrast*sx*tp)
    Dxp=-2*(sx*tp+contrast*c*e)
    N,V=D+h,D+j
    def basis(s,h,V):
        return sp.Matrix.hstack(sp.eye(4)[:,1],sp.Matrix([s,V/2,0,1])/(s+h),
                                sp.eye(4)[:,2],sp.Matrix([-h,0,0,1]))
    frame=sp.diag(basis(s,h,V),basis(t,j,N))
    def sector(S,U,V,N,t,jv,jvv,Dp,Dpp,other):
        gp=sp.zeros(4)
        gp[0,1]=gp[1,0]=1
        gt=sp.diag(0,0,S/U,S*U)
        xi=sp.Matrix([1,-V/(2*S),0,-U])
        intrinsic=2*square(xi)+2*N/S*(gp+gt)+t/S**2*(gt-gp)
        a=(Dp**2+N*Dpp-jv**2-U*jvv)/(2*S*other)
        correction=sp.diag(0,a,-S*jvv/(2*other*U),S*U*jvv/(2*other))
        return gp+gt,intrinsic,correction
    g,rg,cg=sector(S,U,V,N,t,jv,jvv,Dp,Dpp,T)
    b,rb,cb=sector(T,-U,N,V,s,hy,hyy,Dx,Dxx,S)
    metric=sp.diag(g,b)
    intrinsic=sp.diag(rg,rb)
    n,k,dy,w,nt,l,dv,wt=[sp.eye(8)[:,i] for i in range(8)]
    dx,dp=n+V*k/(2*S),nt+N*l/(2*T)
    dlog=(jv*dv-hy*dy)/U
    mix=-(Dxp*(k*dp.T/S+dx*l.T/T)+Dx*Dp*k*l.T/(S*T))/2
    residual=sp.diag(cg,cb)+mix+mix.T
    ric=intrinsic+residual-square(dlog)/2
    scalar=6*(N/S+V/T)+(jv**2/T-hy**2/S)/(2*U)
    ein=ric-scalar*metric/2
    ff=sinp*((s-h*c)*wedge(n,k)/S**2-sx*hy*wedge(dy,w)/(2*S))
    ff+=sinx*((t-j*e)*wedge(nt,l)/T**2-tp*jv*wedge(dv,wt)/(2*T))
    ff-=cosp*sx*wedge(dp,k)/(2*S)+cosx*tp*wedge(dx,l)/(2*T)
    m=metric.inv()
    maxwell=2*(ff*m*ff.T-metric*sp.trace(ff*m*ff.T*m)/4)
    return dict(frame=frame,G=metric,Ric=ric,scalar=scalar,Einstein=ein,F=ff,
                Maxwell=maxwell,intrinsic=intrinsic,residual=residual,dlog=dlog,
                S=S,T=T,N=N,V=V,U=U,Dxp=Dxp)
