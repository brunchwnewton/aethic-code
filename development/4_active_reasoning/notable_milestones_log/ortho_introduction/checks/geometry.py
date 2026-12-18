# Metric convention when applicable: contrast = 2*weight - 1 (Entry 782).
"""Differentiate the displayed metric before restricting it, using exact Taylor jets.
Also check Ricci, Maxwell and the full vs frozen equations directly at rational data.
Run with invariants.py in the same directory and assertions enabled.
"""
from sympy import Matrix, Rational as Q, eye, zeros, sqrt, trace, simplify
from invariants import Jet, jet, angle

def block(s,h,U,N):
    S=s+h
    k=[1,0,0,h]
    w=[0,1,0,-U]
    return [[jet(k[i]*w[j]+w[i]*k[j]-N*k[i]*k[j]/S+
                 (S/U if i==j==2 else S*U if i==j==3 else 0)) for j in range(4)] for i in range(4)]
def jetmat(A,coords):
    n=len(A)
    def mat(*der):
        def entry(i,j):
            c=jet(A[i][j])
            for r in der:
                if r is None:return 0
                c=c.der(r)
            return c.val()
        return Matrix(n,n,entry)
    return mat(),[mat(i) for i in coords],[[mat(i,j) for j in coords] for i in coords]
def curvature(g,d,dd):
    n=g.rows
    I=range(n)
    G=g.inv()
    raw=Matrix(n,n*n,lambda k,z:(d[z//n][z%n,k]+d[z%n][z//n,k]-d[k][z//n,z%n])/2)
    Gamma=G*raw
    div=zeros(n)
    for k in I:
        D=dd[k]
        row=G[k,:]*(Matrix(n,n*n,lambda a,z:(D[z//n][z%n,a]+D[z%n][z//n,a]-D[a][z//n,z%n])/2)-d[k]*Gamma)
        div+=row.reshape(n,n)
    loggrad=[trace(G*d[k])/2 for k in I]
    Hess=Matrix(n,n,lambda i,j:trace(G*dd[i][j]-G*d[i]*G*d[j])/2)
    Gam=[Gamma[:,i*n:(i+1)*n] for i in I]
    cross=Matrix(n,n,lambda i,j:trace(Gam[i]*Gam[j]))
    R=div-Hess+(Matrix(1,n,loggrad)*Gamma).reshape(n,n)-cross
    assert R==R.T
    return R,G
def em(g,d,A,coords):
    n=g.rows
    I=range(n)
    Gi=g.inv()
    def diff(f,i):return Jet(0) if coords[i] is None else jet(f).der(coords[i])
    F=[[diff(A[j],i)-diff(A[i],j) for j in I] for i in I]
    H=Matrix(n,n,lambda i,j:F[i][j].val())
    Hup=Gi*H*Gi
    J=zeros(1,n)
    for k in I:
        dH=Matrix(n,n,lambda i,j:diff(F[i][j],k).val())
        J+=(Gi*dH*Gi-Gi*d[k]*Hup-Hup*d[k]*Gi+trace(Gi*d[k])*Hup/2)[k,:]
    return J,2*(H*Gi*H.T-g*trace(H*Hup.T)/4)
def test(point,contrast,show=True):
    (s,sx),(h,hy),(t,tp),(j,jv)=[angle(i,u,i%2) for i,u in enumerate(point)]
    S,T,U=s+h,t+j,j-h
    D=s+t-2*s*t-sx*tp*Q(contrast,2)
    N,V=D+h,D+j
    O=block(s,h,U,N)
    P=block(t,j,-U,V)
    G=[row+[0]*4 for row in O]+[[0]*4+row for row in P]
    coords=[None,0,1,None,None,2,3,None]
    def st(i): # sin(x) or sin(p) up to total degree two
        u=point[i]
        c=1/sqrt(1+u*u)
        return Jet({():u*c,(i,):c,(i,i):-u*c/2})
    A=[-st(2)*sx*f/(2*S) for f in (1,0,0,h)]+[-st(0)*tp*f/(2*T) for f in (1,0,0,j)]
    for B,cc,pot,W in [(O,coords[:4],A[:4],N/S),(P,coords[4:],A[4:],V/T)]:
        g,d,dd=jetmat(B,cc)
        Ric,inv=curvature(g,d,dd)
        J,E=em(g,d,pot,cc)
        assert J==zeros(1,4)
        assert Ric-E==2*(g[:,0]*g[0,:]+W.val()*g)
        assert trace(inv*Ric)==6*W.val()
    g,d,dd=jetmat(G,coords)
    Ric,inv=curvature(g,d,dd)
    J,E=em(g,d,A,coords)
    R=trace(inv*Ric)
    assert Ric.extract([1,5],[1,5])==2*eye(2)
    assert E.extract([1,5],[1,5])==zeros(2)
    assert E[2,6]==0
    # The angular-radial cross terms force every two-dyad completion to
    # annihilate the angular plane, while its off-diagonal entry is nonzero.
    for tensor in (Ric,E,g):
        assert tensor.extract([1,5],[2,6])==zeros(2)
    assert g[2,6]==0 and Ric[2,6]!=0
    assert (Ric-E).extract([1,5,2],[1,5,6]).det()==4*Ric[2,6]
    assert Ric[2,6]==(hy*jv/(2*U*U)).val()
    assert R==(6*(N/S+V/T)+(jv*jv/T-hy*hy/S)/(2*U)).val()
    assert g.det()==S.val()**2*T.val()**2
    assert trace(inv[:4,:4]*d[5][:4,:4])==0 and trace(inv[:4,:4]*d[6][:4,:4])==0
    # Independently computed eight-dimensional Maxwell divergence, azimuths
    assert simplify(S.val()*T.val()*J[3]-(1-2*t.val())/sqrt(1+point[0]**2))==0
    assert simplify(S.val()*T.val()*J[7]-(1-2*s.val())/sqrt(1+point[2]**2))==0
    if show:
        print('input',point,'contrast',contrast,'R8',R,'Ric_yv',Ric[2,6],'ST J^phi',simplify(S.val()*T.val()*J[3]))
    return (R,trace(inv*Ric*inv*Ric),U.val(),Ric,inv)
if __name__=='__main__':
    for pt,contrast in [((Q(2,3),Q(1,5),Q(3,5),Q(1,3)),1),
                   ((Q(1,2),Q(1,4),Q(3,4),Q(1,2)),Q(11,8)),
                   ((Q(3,5),Q(-1,5),Q(3,5),Q(2,5)),Q(7,4)),
                   ((Q(2,3),Q(2,5),Q(3,5),Q(1,5)),Q(2,3))]:
        test(pt,contrast)
    print('Both frozen Einstein-Maxwell-fluid systems and full-space diagnostics passed.')
