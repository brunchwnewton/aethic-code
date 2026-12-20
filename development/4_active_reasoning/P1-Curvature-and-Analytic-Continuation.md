# How far does analytic continuation go in the doubled leaf?

**Technical note for the Active Space project · 20 December 2026**

This note concerns the specific line elements in *Doubled-Leaf-Metric* and *Mass-Descent*. The rank argument below is a separate computer-assisted calculation for those line elements. It can be checked with the self-contained script at the end. It should be reviewed independently before publication.

## Summary

There are three different mathematical questions behind the phrase “analytic continuation.”

1. Can ordinary and complementary **backgrounds** be realized through different real sections of a common complex geometry? Yes, in the frozen construction. For example the two quadric equations with signs \((+,+,+,+)\) and \((+,-,-,+)\) are related by continuing two transverse coordinates. This observation applies to those sections and their chosen real metrics.
2. Can a **conditional four-dimensional metric** be recovered from the coupled eight-real-dimensional one? Yes, on a regular patch by fixing complementary source parameters and removing the two redundant complementary translations. The projective sign identification is a further operation. A local analytic continuation of a particular profile or coordinate formula is also possible where its analytic branch exists.
3. Is the **whole interacting eight-dimensional metric** locally the real part of a holomorphic metric on a complex four-manifold, in some coordinates? For the two profiles tested here the answer is **no**. Even arbitrary local changes of coordinates cannot repair the mismatch in curvature rank.

There is a positive result. At generic points the Riemann tensor recovers a unique two-plane spanned by the radial and charge-angle coordinate vectors. Its induced metric is zero, while its restricted Ricci form is positive definite in the convention below. Its coordinate sheets are totally geodesic and have flat ambient transport along them. This explains one very specific sense in which the paired directions survive coupling. It does not select a global complex structure or derive electric charge.

## 1. The metric being tested

Suppress an overall constant \(\ell^2>0\). Use the order

\[
(\tau,\sigma,y,\varphi,\widetilde\tau,\alpha,\eta,\widetilde\varphi)
\]

and put

\[
s=\sin^2\sigma,\quad t=\sin^2\alpha,\quad h=\sinh^2y,\quad j=\sinh^2\eta,\qquad
S=s+h,\quad T=t+j,\quad U=j-h.
\]

The signed contrast is \(\varpi=2\lambda-1\) in the weight convention. It is constant in differentiation. Define

\[
D=s+t-2st-\varpi\sin(2\alpha)P(\sigma),\qquad
k=d\tau+h\,d\varphi,\quad l=d\widetilde\tau+j\,d\widetilde\varphi .
\]

The profiles are \(P(\sigma)=\sin\sigma\cos 2\sigma\) for analytic P1 and \(P(\sigma)=\sin\sigma\cos\sigma\) for the earlier local metric. In the regular chamber \(S,T,U>0\), the line element in ingoing coordinates is

\[
\begin{aligned}
G={}&2k(d\sigma-Ud\varphi)-\frac{D+h}{S}k^2
       +S\left(\frac{dy^2}{U}+U\,d\varphi^2\right)\\
 &+2l(d\alpha+U d\widetilde\varphi)-\frac{D+j}{T}l^2
       -T\left(\frac{d\eta^2}{U}+U\,d\widetilde\varphi^2\right).
\end{aligned}
\]

Products in a line element are symmetric. For instance \(G_{\tau\sigma}=1\). The signature is \((4,4)\) and \(\det G=S^2T^2\). Each row has coefficients that depend on variables of the other. Algebraic block form alone gives no product theorem for the connection.

Work on the connected analytic patch \(0<\sigma,\alpha<\pi/2,\ \eta>|y|\), or its connected regular analytic extension in the same formulas. The calculation does not treat arbitrary smooth interpolations, a spacetime-dependent weight, different cross terms or singular boundary substitutions.

## 2. A curvature statement

Take \(R_{ij}=[\nabla_i,\nabla_j]\) in a coordinate basis, \(R_{abij}=G_{ac}(R_{ij})^c{}_b\) and \(\mathrm{Ric}_{bj}=G^{ai}R_{abij}\). Let \(\mathcal R\) be the symmetric bilinear form on bivectors with matrix \(R_{abij}\), \(a<b,\ i<j\). The bivector pairing is indefinite, so the argument uses the ordinary matrix kernel and rank, never the number of nonzero eigenvalues of an indefinite curvature operator.

**Claim.** For each of the two profiles and for every fixed real contrast, on an open dense subset,

\[
\operatorname{rank}\mathcal R=27,\qquad
\ker\mathcal R=\mathbb R(K\wedge L),\qquad
K=\partial_\sigma,\quad L=\partial_\alpha .
\]

On the entire patch, for \(\mathcal P=\operatorname{span}(K,L)\),

\[
G|_{\mathcal P}=0,\qquad
[\mathrm{Ric}|_{\mathcal P}]_{K,L}=
\begin{pmatrix}2&0\\0&2\end{pmatrix}.
\]

Here \(L\) denotes a vector, unrelated to the cubic matrix of the main paper. A constant rescaling of \(G\) changes neither its connection nor the covariant Ricci tensor.

### The missing curvature component

In these coordinates \(K^\flat=k,\ L^\flat=l\). Both one-forms are independent of \(\sigma,\alpha\). The four derivatives \(\nabla_KK,\nabla_KL,\nabla_LK,\nabla_LL\) vanish by the Christoffel formula. Thus the two-parameter sheets with all six other coordinates fixed have an affine coordinate frame.

In fact \(R_{\sigma\alpha}\) vanishes on **every** vector. To see this, write \(\Gamma_i{}^a{}_b=\Gamma^a{}_{ib}\). Relative to the auxiliary metric obtained by setting \(D=0\), the inverse metric changes by

\[
\frac D S K\otimes K+\frac D T L\otimes L .
\]

For \(i=\sigma\) the first-kind connection entries are given by
\(2\Gamma_{a\sigma b}=\partial_\sigma G_{ab}+\partial_b k_a-\partial_a k_b\), and likewise for \(i=\alpha\) with \(l\). Both matrices have rows and columns \(\sigma,\alpha\) zero. Consequently

\[
\Gamma_i=\Gamma_i^0
-\frac12\partial_i(D/S)\,K\otimes k
-\frac12\partial_i(D/T)\,L\otimes l,\qquad i=\sigma,\alpha.
\]

The zero-profile matrices \(\Gamma_\sigma^0,\Gamma_\alpha^0\) act on disjoint blocks and are independent of \(\alpha,\sigma\), respectively. Each annihilates both \(K,L\) and has image annihilated by both \(k,l\). The two rank-one terms have mutually zero products. Thus the commutator vanishes, and the remaining cross derivatives cancel by equality of mixed partials. This proves the zero column of \(\mathcal R\), even for more general smooth scalar \(D\) in this same ansatz. It also proves flatness of the pullback of the ambient connection to each of these sheets.

### What measures angles in a totally null plane?

The traces needed in the Ricci contraction are

\[
\mathrm{tr}\,\Gamma_\sigma=S_\sigma/S,\qquad
\mathrm{tr}\,(\Gamma_\sigma^2)=(S_\sigma^2-h_y^2)/(2S^2),\qquad
\mathrm{tr}\,(\Gamma_\sigma\Gamma_\alpha)=0.
\]

The first follows from the volume density \(ST\). For the second, quotient the first block's \(k=0\) hyperplane by \(K\). Representatives \(\partial_y,\partial_\varphi-h\partial_\tau\) have metric \(\mathrm{diag}(S/U,SU)\). In the first-kind formula the symmetric term is \(S_\sigma/S\) times this metric, and the skew term has off-diagonal magnitude \(h_y\). Raising the first index and including the factor \(1/2\) gives the displayed trace of the square. The null terms do not contribute. The complementary block has the same squared trace with \(S,h,y,\sigma\) replaced by \(T,j,\eta,\alpha\).

Since the two coordinate vectors have zero mutual covariant derivatives,

\[
\mathrm{Ric}_{\sigma\sigma}=-\frac{S_{\sigma\sigma}}S+
 \frac{S_\sigma^2+h_y^2}{2S^2}=2,\qquad
\mathrm{Ric}_{\alpha\alpha}=2,\qquad \mathrm{Ric}_{\sigma\alpha}=0 .
\]

The first simplification uses \(S_\sigma^2=4s(1-s)\), \(h_y^2=4h(1+h)\). With opposite curvature conventions the Ricci signs reverse together.

Once the simple kernel line is established, its plane is intrinsic because \(\mathcal P=\{v:v\wedge(K\wedge L)=0\}\). The restricted Ricci tensor supplies angles there. With the orientation of \((K,L)\), the positive quarter turn sends \(K\) to \(L\) and \(L\) to \(-K\). A two-dimensional metric and orientation provide that rotation without labeling the two axes individually. In particular, changing \(\alpha\) at fixed contrast generally changes the source mass as well as the charge coordinate. The quarter turn is not a proven symmetry of the whole solution.

### The other 27 components

Delete the row and column \((\sigma,\alpha)\) of \(\mathcal R\). At the following two angular points the determinant of the remaining \(27\times27\) minor is a polynomial in \(\varpi\) over the rationals.

| Point | \(\sin\sigma\) | \(\sinh y\) | \(\sin\alpha\) | \(\sinh\eta\) |
|---|---:|---:|---:|---:|
| A | \(3/5\) | 0 | \(3/5\) | \(3/4\) |
| B | \(5/13\) | 0 | \(3/5\) | \(3/4\) |

Positive cosines are understood. All trigonometric and hyperbolic derivatives at these points are rational. The inverse metric introduces no contrast denominators. Differentiate before setting \(y=0\). Specializing the metric itself first would lose curvature information.

The exact arithmetic check below gives the following results. The decimals in the last two columns are only fingerprints for a test value outside the convex weight interval.

| Profile | Degrees at A, B | Monic gcd | Minor A at \(\varpi=5/4\) | Minor B at \(\varpi=5/4\) |
|---|---|---:|---:|---:|
| Analytic P1 | 25, 25 | 1 | \(-0.00508786114\) | \(+0.000005187018\) |
| Earlier local | 25, 25 | 1 | \(-0.000001168317\) | \(-0.014615733\) |

For **every** fixed contrast at least one of the two minors is nonzero since the polynomials have no common root. At that contrast the minor is a real analytic function on the connected chart. Its zero set has empty interior. This proves the open dense rank assertion together with the zero column. It does not show that rank is constant everywhere.

## 3. Consequences for complex geometry and transport

### An obstruction invariant under changes of coordinates

Suppose \(G=\Re H\) locally for a nondegenerate holomorphic symmetric metric in four complex dimensions. Complexifying the real tangent bundle gives \(T^{1,0}\oplus T^{0,1}\). In adapted coordinates the metric is \(H/2\oplus\overline H/2\), with each block depending only on its own coordinates. All mixed curvature operators vanish. The sixteen mixed bivectors therefore lie in the complexified curvature kernel. This forces

\[
\operatorname{rank}_{\mathbb R}\mathcal R
=\operatorname{rank}_{\mathbb C}\mathcal R_{\mathbb C}
\le 28-16=12.
\]

Every open subset of our patch meets the rank-27 locus. Hence no such representation exists on any open subset. The same argument covers an imaginary part or constant complex phase absorbed into \(H\).

This test concerns a holomorphic metric in **four complex dimensions**. It does not forbid holomorphic continuation of a real analytic metric in eight complex variables, different sections of a complex background, analytic extension of individual functions, or pointwise representation by complex matrices. The familiar framework for real parts of holomorphic metrics is discussed in [Borowiec, Francaviglia and Volovich, Theorem 2.2](https://arxiv.org/abs/math-ph/9906012). The rank test for the project metric is the calculation here.

### Why one vanishing curvature operator gives no global splitting

At a generic point, lowering one index identifies the span of curvature endomorphisms with the 27-dimensional hyperplane of two-forms \(\omega\) satisfying \(\omega(K,L)=0\). This follows from the pair symmetry and the simple kernel just proved. The holonomy Lie algebra contains the curvature endomorphisms at that point by [Ambrose–Singer, as stated in Clarke and Santoro, §3.4](https://arxiv.org/abs/1206.3170).

Write \(\widehat\omega=G^{-1}\omega\). The two forms \(d\sigma\wedge dy\) and \(dy\wedge d\alpha\) belong to the hyperplane, and

\[
[\widehat{d\sigma\wedge dy},\widehat{dy\wedge d\alpha}]
=\frac U S\,\widehat{d\sigma\wedge d\alpha}.
\]

The right side supplies the missing direction since \(U/S\ne0\). Thus the restricted Levi-Civita holonomy algebra is the full \(\mathfrak{so}(4,4)\). This proof is local and applies on any connected open subpatch by transport from a generic point.

It follows that Levi-Civita transport does not preserve a complex structure, a proper four-plane splitting, or a nonzero symmetric cubic. For the last assertion, the identity component contains \(-I\), obtained by rotations in two positive and two negative definite coordinate planes, which reverses every odd covariant tensor. A cubic field can still be assigned and can have its own comparison law. The connection used here is the Levi-Civita connection of the eight-dimensional metric. The lane frames, spin connection and teleparallel construction on a conditioned four-dimensional space have their own hypotheses.

**Physical scope.** A radial–charge plane can be read from the curvature at each generic point even though comparisons in other directions need not preserve it. This distinction gives a precise question for a later treatment of localization. What additional rule would transport or reset the plane and the cubic when the selected reference changes? This calculation supplies no such rule and proves no particle or galaxy phenomenology.

## 4. Reproduction

The following program requires only Python and SymPy. Tested with Python 3.12.16 and SymPy 1.14.0. Save the block as a Python script and run with assertions enabled. It compares two formulas for every curvature entry, checks pair symmetry, the first Bianchi identity, the relevant Ricci components and the bracket, and takes determinants and polynomial gcds in exact arithmetic. The proof away from the sample points uses the analytic argument above.

```python
"""Exact algebra check for two doubled profiles in the U>0 chamber.
Python 3, SymPy. Run with assertions enabled. No external data files.
w is the real signed contrast, held constant under differentiation.
The row coordinates are (tau, sigma, y, phi) and (tau2, alpha, eta, phi2).
"""
from itertools import combinations
import sympy as s
from sympy import Rational as Q

X,Y,A,B,w=s.symbols('X Y A B w', real=True)
idx=range(8)
pairs=list(combinations(idx,2))

def geometry(profile):
    # Components in the original angles, with X=sin sigma, Y=sinh y,
    # A=sin alpha, B=sinh eta. Use positive cosines in the test patch.
    x,t,h,j=X**2,A**2,Y**2,B**2
    S,T,U=x+h,t+j,j-h
    profile_value = X*(1-2*x) if profile=="P1" else X*s.sqrt(1-x)
    D=x+t-2*x*t-2*w*A*s.sqrt(1-t)*profile_value
    def row(S,U,N,h):
        # k=d tau + h d phi. Metric 2 k (d sigma - U d phi)
        # - (N/S) k^2 + S*(dy^2/U + U d phi^2).
        return s.Matrix([[-N/S,1,0,-U-h*N/S],
                         [1,0,0,h],[0,0,S/U,0],
                         [-U-h*N/S,h,0,S*U-2*h*U-h**2*N/S]])
    return s.diag(row(S,U,D+h,h),row(T,-U,D+j,j))

def d(g,i):
    direction={1:(X,1-X**2),2:(Y,1+Y**2),5:(A,1-A**2),6:(B,1+B**2)}
    if i not in direction: return s.zeros(8)
    a,b=direction[i]
    return g.diff(a)*s.sqrt(b)

def derivatives(profile):
    g=geometry(profile)
    dg=[d(g,i) for i in idx]
    ddg=[[d(m,j) for j in idx] for m in dg]
    return g,dg,ddg

def curvature(data, at):
    g,dg,ddg=data
    def evaluate(M): return M.xreplace(at).applyfunc(s.expand)
    g=evaluate(g)
    dg=[evaluate(m) for m in dg]
    ddg=[[evaluate(m) for m in r] for r in ddg]
    inv=g.inv(method='DM')
    assert (g*inv).applyfunc(s.expand)==s.eye(8)
    S,T,U=[a.xreplace(at) for a in (X**2+Y**2,A**2+B**2,B**2-Y**2)]
    assert s.expand(g.det(method="domain-ge")-S**2*T**2)==0
    assert U > 0
    # Compute second-kind Christoffels, then derivative via d(g^-1).
    def first(D):
        return s.Matrix(8,64,lambda a,z:(D[z//8][a,z%8]+D[z%8][a,z//8]-D[a][z//8,z%8])/2)
    gamma=(inv*first(dg)).applyfunc(s.expand)
    def connection(k):return gamma[:,k*8:k*8+8]
    # g * (partial_i Gamma_j + Gamma_i Gamma_j).
    L=[(first(ddg[i])+(g*connection(i)-dg[i])*gamma).applyfunc(s.expand) for i in idx]
    def R(a,b,i,j):
        return (L[i][a,8*j+b]-L[j][a,8*i+b]).expand()
    mat=s.Matrix([[R(a,b,i,j) for i,j in pairs] for a,b in pairs])
    assert mat==mat.T
    assert all(s.expand(R(i,j,k,l)+R(i,k,l,j)+R(i,l,j,k))==0
               for i,j,k,l in combinations(idx,4))
    assert all(m==0 for m in mat[:,pairs.index((1,5))])
    # Same Riemann tensor from second derivatives and first-kind symbols.
    H=(gamma.T*g*gamma).applyfunc(s.expand)
    def alt(a,b,i,j):
        dd=ddg[i][b][a,j]+ddg[j][a][b,i]-ddg[i][a][b,j]-ddg[j][b][a,i]
        return s.expand(dd/2+H[8*a+j,8*b+i]-H[8*a+i,8*b+j])
    assert all(R(a,b,i,j)==alt(a,b,i,j) for a,b in pairs for i,j in pairs)
    # Cross-check two null components of the full P1 Ricci tensor.
    def Ric(b,j):
        return s.expand(sum(inv[a,i]*R(a,b,i,j) for a in idx for i in idx))
    assert (Ric(1,1),Ric(5,5),Ric(1,5))==(2,2,0)
    # Raise the first index of each simple curvature two-form.
    def form(i,j):
        m=s.zeros(8)
        m[i,j],m[j,i]=1,-1
        return inv*m
    H1,H2=form(1,2),form(2,5)
    assert (H1*H2-H2*H1-(U/S)*form(1,5)).applyfunc(s.expand)==s.zeros(8)
    return mat

def subdet(C):
    which=[i for i,p in enumerate(pairs) if p!=(1,5)]
    D=C.extract(which,which)
    return s.Poly(D.det(method='domain-ge'),w,domain=s.QQ)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for profile in ("P1","earlier"):
        print(profile)
        data=derivatives(profile)
        polys=[]
        for X0 in (Q(3,5),Q(5,13)):
            point={X:X0,Y:s.Integer(0),A:Q(3,5),B:Q(3,4)}
            C=curvature(data,point)
            p=subdet(C)
            assert p.degree()==25
            assert p(Q(5,4))!=0
            print("sin(sigma)",X0,"degree",p.degree(),"minor at w=5/4",float(p(Q(5,4))))
            polys.append(p)
        gcd=s.gcd(*polys)
        assert gcd.as_expr()==1
        print("Monic gcd over QQ[w] =",gcd.as_expr())
```
