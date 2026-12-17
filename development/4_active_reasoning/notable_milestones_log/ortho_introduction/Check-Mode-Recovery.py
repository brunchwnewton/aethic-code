"""Checks for Horizons and Mode Recovery. Run with Python 3 and SymPy.
The bracket test closes the algebra directly, without assuming interpolation.
The mode calculations test a finite proposed model, not an observation.
"""
import sympy as sp

def zero(x):
    assert sp.simplify(x) == 0, x

def circular():
    s,h,t,j,V = sp.symbols("s h t j V",real=True)
    S,T,U,N=s+h,t+j,j-h,V-j+h
    xi=sp.Matrix([1,0])
    for r,b,L,H in [(s,h,S,V),(t,j,T,-N)]:
        # Same time convention for each sector
        k=sp.Matrix([1,b])
        f=sp.Matrix([0,1])-k/L
        G=-H/L*k*k.T+L*U*f*f.T
        center=sp.Matrix([r,1])
        dot=lambda x,y:(x.T*G*y)[0]
        zero(dot(center,center)+H*L)
        E2=dot(xi,center)**2/(H*L)
        zero(E2-H/L)
        zero(E2/(E2+dot(xi,xi))-H/U)
    print("Both circular norms and squared privileges verified")

def roots():
    z,A,B,m=sp.symbols("z A B m",positive=True)
    V=(A*z**2-2*m*z+B)/(1+z*z)
    # z = tan x, hence d/dx = (1+z^2) d/dz
    g=sp.sqrt(m*m-A*B)
    for sign in [-1,1]:
        root=(m+sign*g)/A
        zero(V.subs(z,root))
        zero(((1+z*z)*V.diff(z)).subs(z,root)-sign*2*g)
    zero(V.subs(m,sp.sqrt(A*B))-(sp.sqrt(A)*z-sp.sqrt(B))**2/(1+z**2))
    S,U,ell=sp.symbols("S U ell",positive=True)
    beta=sp.acos(sp.sqrt(V/U))
    zero((beta.diff(z)*(1+z*z))**2*V/(ell**2*S)-
         ((1+z*z)*V.diff(z))**2/(4*ell**2*S*(U-V)))
    print("Two roots, double root and proper-distance slope verified")

def lane():
    e=sp.eye(3)
    J=sp.Matrix([sp.Rational(3,5),0,0])
    K=sp.Matrix([0,0,sp.Rational(4,5)])
    R=sp.Matrix([[0,-1,0],[1,0,0],[0,0,1]])
    C=sp.Matrix([[1,0,0],[0,0,-1],[0,1,0]])
    read=lambda r,k: ((e+r)*J+(e-r)*k)/2
    assert read(R,K)==read(R,-K) and read(C,K)!=read(C,-K)
    H=(e-R).col_join(e-C)/2
    y=(read(R,K)-(e+R)*J/2).col_join(read(C,K)-(e+C)*J/2)
    assert (H.T*H).inv()*H.T*y==K
    print("Two-reference ambiguity and third-reference resolution verified")

def triple(u,v):
    return sp.Matrix.vstack(*(u[i:i+3,:].cross(v[i:i+3,:]) for i in range(0,u.rows,3)))

def rank(cs):
    a=sp.Matrix([1,0,0]*len(cs))
    b=sp.Matrix.vstack(*(sp.Matrix([c,sp.sqrt(1-c**2),0]) for c in cs))
    basis=[a,b]
    # Repeated application of ad_a and ad_b spans all Lie words by Jacobi.
    for v in basis:
        for x in (a,b):
            w=triple(x,v)
            if sp.Matrix.hstack(*basis,w).rank()>len(basis):
                basis.append(w)
    return len(basis)

def modes():
    q=sp.Rational(3,5)
    for cs in [[0],[0,q],[0,q,-q],[0,q,q],[q,q,q],[0,q,-q,sp.Rational(5,13)]]:
        d=rank(cs)
        assert d==3*len(set(cs))
        print("Axis dot products",cs,"dimension",d)
    A=sp.Matrix([1,0,0])
    B=[sp.Matrix([0,1,0]),sp.Matrix([1,sp.sqrt(3),0])/2]
    turn=lambda v:2*v*v.T-sp.eye(3)
    U,V=[turn(b)*turn(A) for b in B]
    assert U**2==V**3==sp.eye(3) and U**3!=sp.eye(3) and V**2!=sp.eye(3)
    vals=[]
    for k in range(4):
        y=(U**k+V**k)*A/2
        vals.append(sp.expand(y[0]+sp.I*y[1]))
    H=sp.Matrix([[vals[0],vals[1]],[vals[1],vals[2]]])
    f,g=map(sp.simplify,-H.inv()*sp.Matrix(vals[2:]))
    for z in [-1,(-1+sp.I*sp.sqrt(3))/2]:
        zero(z**2+g*z+f)
    print("Pulse readings",vals,"and recovered polynomial verified")

def entropy():
    w,e,C,T=sp.symbols("w e C T",positive=True)
    F=4*C*w*(1-w)+T*(w*sp.log(w)+(1-w)*sp.log(1-w))
    # Parametrize the open interval by positive odds to fix the log branch.
    r=sp.symbols("r",positive=True)
    zero((F.diff(w)-4*C*(1-2*w)-T*sp.log(w/(1-w))).subs(w,r/(1+r)))
    zero(sp.limit((F.subs(w,1-e)-T*e*sp.log(e))/e,e,0,dir="+")-(4*C-T))
    print("Leading entropy correction and holding bias verified")

if __name__=='__main__':
    circular()
    roots()
    lane()
    modes()
    entropy()
