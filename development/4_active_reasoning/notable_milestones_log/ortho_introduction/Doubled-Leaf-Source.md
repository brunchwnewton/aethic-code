# What sustains the doubled leaf?

**Notation in this reading edition · Entry 782.** $\mathbb G_\lambda=\lambda\mathbb G_1+(1-\lambda)\mathbb G_0$. The derived contrast $\varpi=2\lambda-1$ is used in earlier radial formulas, comparisons, thresholds and differentiation tests. A zero contrast means $\mathbb G_{1/2}$. All metric labels follow the new convention. This is a notation edit of an earlier model, including any quoted equations. [Index key](Spindles-782.html#weights).


> **P1.0 scope.** This earlier calculation uses the original local model. The conditional quotient now supplies the representation space. [Foundations §3](Foundations-P1.html#law) states the adopted Law I(a–c). See the [current eight-dimensional metric](Doubled-Leaf-Metric.md) and [mass descent](Mass-Descent.md) for the revised formulas and exterior profiles.

**Projective Gravity · A follow-up to r495 · 16 December 2026**

Claude’s transverse-plane conjecture identifies a real part of the interaction. The entire mixed angular stress belongs to a single squared gradient. Two further couplings link the principal light-ray planes. They persist when the angular term is removed. This gives a sharp test for any proposed eight-dimensional matter action.

**Main result.** For the direct-sum metric, the mixed ordinary–ortho stress has rank three generically. One direction comes from the transverse planes and two come from the principal planes. Even granting arbitrary stress supported on the transverse planes, two perfect fluids and the proposed electromagnetic field still fail the principal-plane equations.

The distinction between two theories matters here. If the full space obeys an eight-dimensional Einstein equation, the following tensor is the source it requires. If the Einstein–Hilbert term lives only on the selected four-dimensional base, the eight-dimensional source need not exist. The same geometry then describes relations among possible four-dimensional worlds.

This calculation uses the displayed metric and potential in the supplied notes and the pasted r495 report. It is independent of Claude’s r495 program, which was unavailable. The accompanying scripts evaluate the tensor at arbitrary regular input and compare it to direct differentiation at seven rational inputs.

## 1. The full Einstein tensor

Use unit leaf radius, $x=\sigma$, $p=\alpha$, $v=\eta$ and order the coordinates as $(\tau,x,y,\varphi,\tilde\tau,p,v,\tilde\varphi)$. Define

$$
\begin{aligned}
s&=\sin^2x,\quad t=\sin^2p,\quad h=\sinh^2y,\quad j=\sinh^2v,\\
S&=s+h,\quad T=t+j,\quad U=j-h,\\
D&=s+t-2st-\tfrac12\varpi\sin2x\sin2p,\quad N=D+h,\quad V=D+j.
\end{aligned}
$$

Work at $S,T>0$, $U\ne0$. A prime on $h$ or $j$ means differentiation in its own angle. Products of one-forms below are symmetric, so $2ab=a\otimes b+b\otimes a$. Introduce the ordinary coframe

$$
k=d\tau+h\,d\varphi,\quad n=dx-\frac{V}{2S}k,\quad
w=d\varphi-\frac{k}{S},\quad dy .
$$

A tilde exchanges $(x,y,s,h,S,V,\tau,\varphi)$ with $(p,v,t,j,T,N,\tilde\tau,\tilde\varphi)$ and sends $U\mapsto-U$. Write $l=\tilde k$. The metric is

$$
g_\parallel=2kn,\qquad g_{\mathrm{T}}=S(dy^2/U+Uw^2),\qquad
g=g_\parallel+g_{\mathrm{T}},\qquad \mathbb G=g+\tilde g .
$$

The frame dual to $(n,k,dy,w)$ consists of $K=\partial_x$,
$L=(s\partial_\tau+\partial_\varphi+V K/2)/S$,
$Y=\partial_y$ and $W=\partial_\varphi-h\partial_\tau$. The principal plane is spanned by $K,L$ and its transverse plane by $Y,W$. These definitions also specify the frame in the code.

### Four pieces give all 36 independent components

**Frozen curvature.** Write $\xi^\flat=g(\partial_\tau,\cdot)=n-Vk/(2S)-Uw$. The frozen Ricci tensor is

$$
R_g=2(\xi^\flat)^2+\frac{2N}{S}g+
\frac{t}{S^2}(g_{\mathrm{T}}-g_\parallel).
$$

The last term is the intrinsic Maxwell contribution. Add the exchanged expression $R_{\tilde g}$.

**Corrections in each block.** Put

$$
a_0=\frac{D_p^2+N D_{pp}-(j')^2-Uj''}{2ST},
\qquad
C_g=a_0 k^2+\frac{S j''}{2T}\left(Uw^2-\frac{dy^2}{U}\right).
$$

Add $C_{\tilde g}$ by exchange. These terms give the response of each block to changes in the opposite coordinates, with the angular gradient term reserved below.

**Coupling in the principal planes.** Define

$$
C_{\parallel}=-D_{xp}\left(\frac{k\,dp}{S}+\frac{dx\,l}{T}\right)
-\frac{D_xD_p}{ST}k\,l,
\qquad
D_{xp}=-2(\sin2x\sin2p+\varpi\cos2x\cos2p).
$$

**Coupling in the angular directions.** Put $u=\log|U|$. Then

$$
C_u=-\tfrac12du^2=-\frac{(j'\,dv-h'\,dy)^2}{2U^2}.
$$

The complete answer, including every cross term, is

$$
\begin{aligned}
\mathcal R_{ab}&=(R_g+R_{\tilde g}+C_g+C_{\tilde g}+C_\parallel+C_u)_{ab},\\
\mathcal R&=6(N/S+V/T)-\tfrac12\mathbb G^{-1}(du,du),\\
\mathcal E_{ab}&=\mathcal R_{ab}-\tfrac12\mathcal R\,\mathbb G_{ab}.
\end{aligned}
$$

Here $\mathcal E$ denotes the Einstein tensor. The required total stress for the Einstein choice is $(\mathcal E+\Lambda_8\mathbb G)/\kappa_8$ in these units. For a constant rescaling to $\ell^2\mathbb G$, covariant Ricci and Einstein components in this dimensionless chart are unchanged. Scalar curvature scales by $\ell^{-2}$ and the cosmological term uses the rescaled metric.

### Derivation

For opposite derivatives write $M_A=g^{-1}\partial_A g$ and $L_i=\tilde g^{-1}\partial_i\tilde g$. Both are traceless since the block determinants are $-S^2$ and $-T^2$. The cross Christoffel symbols are $\Gamma^i{}_{jA}=(M_A)^i{}_j/2$ and $\Gamma^A{}_{ij}=-\tilde g^{AB}\partial_Bg_{ij}/2$, together with their exchanges. Substituting gives the ordinary block correction

$$
-\frac{\partial_p(Ng_p)-\partial_v(Ug_v)}{2T}
+\frac{N g_p g^{-1}g_p-U g_v g^{-1}g_v}{2T}
-\frac{(h')^2}{2U^2}dy^2.
$$

Differentiate in the coordinate basis before changing frame. The identities $g_p=-D_p k^2/S$ and $g_j=-k^2/S+S w^2-S\,dy^2/U^2$ give $C_g$ plus the last angular term. The $p$ square vanishes by nullity. The two transverse eigenvalues of $M_v$ are $\pm j'/U$, giving the final trace correction after exchange.

For the mixed block,

$$
2\mathcal R_{iA}=\nabla_r^g(M_A)^r{}_i+
\nabla_C^{\tilde g}(L_i)^C{}_A-(M_C)^r{}_i(L_r)^C{}_A .
$$

The first divergence is $-D_{xp} k_i(dp)_A/S$ and the second is its exchange. In the first, the radial derivative acts on $S M_p=-D_p K\otimes k$. In the angular divergence the derivative of the volume factor cancels the connection trace. The product before its minus sign is
$D_xD_p k_i l_A/(ST)-h'j'(dy)_i(dv)_A/U^2$.
The last term completes the square in $du$. Taking the trace leaves only the two intrinsic scalars and the gradient contribution.

## 2. A sharp test of the transverse hypothesis

The ordinary–ortho block of $\mathcal E$ equals that of Ricci because the metric has no mixed entries. Use the ordinary covectors $(dx,k,dy,w)$ and complementary covectors $(dp,l,dv,\tilde w)$. Its coefficient matrix is

$$
\frac12\begin{pmatrix}
0&-D_{xp}/T&0&0\\
-D_{xp}/S&-D_xD_p/(ST)&0&0\\
0&0&h'j'/U^2&0\\
0&0&0&0
\end{pmatrix}.
$$

Its leading three-by-three minor is $-D_{xp}^2h'j'/(8STU^2)$. Thus the mixed rank is exactly three wherever this is nonzero. The angular mixing disappears at $y=0$ while both principal couplings generally survive. Conversely $D_{xp}=0$ can suppress principal mixing without removing the angular term. The two effects can be distinguished.

There is also a useful correction to the idea that the two obstructions point in the same direction. In the earlier pairing calculation the ordinary Nijenhuis obstruction is proportional to **$W$**. The mixed angular stress pairs **$Y$ with $\tilde Y$**. Since $g(Y,W)=0$, the two tests select perpendicular directions within the same transverse plane. A model identifying them would need a rule that rotates or transports one into the other.

### How far does one scalar go?

With $\psi=u/\sqrt2$, the entire contribution of $C_u$ to the Einstein tensor is

$$
\mathcal E^{(u)}=-d\psi^2+\tfrac12\mathbb G\,\mathbb G^{-1}(d\psi,d\psi).
$$

This has the opposite kinetic sign to a conventional minimally coupled scalar with positive gravitational coupling. Even setting the sign issue aside,

$$
\Box_{\mathbb G}\psi=-\frac1{\sqrt2}\left(\frac{h''}{S}+\frac{j''}{T}\right).
$$

Indeed $\sqrt{|\det\mathbb G|}=ST$, $\mathbb G^{yy}=U/S$ and $\mathbb G^{vv}=-U/T$. Vary $x$ or $p$ at fixed $y,v$. The right side changes although $\psi$ stays fixed. No potential depending only on $\psi$ can provide this equation on an open patch. The divergence of this stress is $-(\Box\psi)d\psi$, so the rest of the tensor must exchange stress with it. This is a concrete coupling requirement.

A separate, pointwise test follows from the unit transverse directions $\hat Y=\sqrt{U/S}Y$ and $\hat V=\sqrt{U/T}\tilde Y$ on $U>0$. The vectors $\hat Y\pm\hat V$ are null in the full metric. On either one the gradient piece reads

$$
-\frac1{2U}\left(\frac{h'}{\sqrt S}\mp\frac{j'}{\sqrt T}\right)^2.
$$

At least one sign diverges negatively as $j\to h>0$ with regular $S,T$. The other curvature pieces stay bounded on these vectors. This rules out a source built entirely from positive multiples of real one-form squares plus a metric term near that boundary. The test is algebraic in split signature. It makes no assertion about the stability of a final microscopic theory.

## 3. What is the smallest source?

There is no field-independent count of how many species the metric requires. One anisotropic material can have a complicated stress tensor. A well-defined question is the minimum number of signed rank-one terms after allowing arbitrary isotropic pressure at each point.

Let $E_F=2(\mathbb F_{ac}\mathbb F_b{}^c-\mathbb G_{ab}\mathbb F^2/4)$ for the joint field in §4 and $A=\operatorname{Ric}-c E_F$, with $c=0$ or $1$. The choice $c=1$ uses the normalization of the earlier review. The cosmological constant and Einstein trace can both be included in a real coefficient $z$. We ask for

$$
A=z\mathbb G+\sum_{i=1}^r \epsilon_i\,u_i\otimes u_i,\qquad \epsilon_i\in\{+1,-1\}.
$$

Here the $u_i$ are arbitrary real one-forms. Allowing either sign and arbitrary direction is more permissive than insisting on actual fluid velocities, gradient fields or equations of motion. For given $z$, real symmetric diagonalization shows the exact minimum is $\operatorname{rank}(A-z\mathbb G)$.

### A lower bound for every fixed finite coupling

Define $P(z)=\det(zI-\mathbb G^{-1}A)$. When its roots are all simple, any real $z$ reduces the rank by at most one. If there are no real roots, the rank stays eight. A split metric permits nonreal eigenvalues of a self-adjoint operator.

The following tests hold on a generic open dense set for each fixed finite $\varpi$.

| Tensor tested | Minimum signed rank-one terms, allowing pressure |
|---|---|
| Ricci | At least 7 |
| Ricci after subtracting $E_F$ | At least 7 |
| Restriction of either tensor to both principal planes together | At least 3, even allowing arbitrary additional transverse stress |

**Exact certificate.** Compute the discriminant of $P(z)$ with respect to $z$ at the two coordinate points
$(\tan x,\tanh y,\tan p,\tanh v)=(3/4,1/5,5/12,1/3)$ and $(5/12,1/4,8/15,1/2)$, leaving $\varpi$ symbolic. The principal-frame metric is independent of $\varpi$ and the tensor entries are polynomial in $\varpi$. Both discriminants have degree 52 for the full tensor and degree 12 for the four-dimensional restriction. For each of the four tests the two discriminants have polynomial gcd one. This is exact rational arithmetic in the accompanying spectrum script.

Hence for each coupling at least one discriminant is nonzero. These analytic expressions, after clearing nonzero denominators, cannot vanish throughout an open coordinate patch. This proves the generic claim. The restriction test takes the bilinear form on $\operatorname{span}(K,L,\tilde K,\tilde L)$ and raises an index with the restricted metric. Any stress supported only on the transverse planes vanishes on this restriction. The result rules out repairing the two-fluid ansatz even by adding such a stress. The test here assumes a common eight-dimensional pressure term, as in the perfect-fluid ansatz. More general stresses on the principal planes need their own analysis.

**A single arbitrary Maxwell two-form also fails.** For any two-form $F$, the endomorphism $B=\mathbb G^{-1}F$ is skew-adjoint. Thus $B$ is similar to $-B^t$ and its characteristic polynomial in even dimension is even. The stress operator has the form $aB^2+bI$. Its characteristic polynomial is a square because the eigenvalues of $B$ occur in opposite pairs with equal algebraic multiplicity. This contradicts simple spectrum. The same argument rules out one more Maxwell two-form added independently to the specified $c=1$ field. It does not classify arbitrary interacting sets of tensor fields.

### Examples where eight terms are necessary and sufficient algebraically

The following two examples are in the outer ergoregion of a subextremal ordinary frozen black hole. The examples are separate because the two source tests differ.

| $c$ | $(\tan x,\tanh y,\tan p,\tanh v)$ | $\varpi$ | $m^2-m_*^2$ | $N$ | $V$ |
|---:|---|---:|---:|---:|---:|
| 0 | $(4/3,7/10,288/175,71/100)$ | $339/100$ | 0.016470 | −0.047959 | 0.007793 |
| 1 | $(77/36,21/50,221/60,23/50)$ | $63/25$ | 0.001657 | −0.051364 | 0.002846 |

Here $m=\varpi\sin p\cos p$, $m_*^2=(t+j)(1+j-t)$. The conditions $m^2>m_*^2$, $(1+j-t)\tan x>m$ and $V>0$ place the point outside the outer root. Also $N<0$. At each point the script counts **zero real roots** of both the full and principal restricted polynomials, using exact rational coefficients. The counts persist in a neighborhood because all roots are simple.

At either example the real symmetric form $A-z\mathbb G$ stays nonsingular as $z$ runs over the real line. Its inertia must equal its large-$z$ inertia, namely four positive and four negative directions. Thus four positive and four negative squares are required, or two of each sign on the principal restriction. This settles the local algebraic minimum in this class. It does not construct eight independently conserved fields. A different Maxwell coupling would be a new test.

## 4. Checks left open in r495

### Joint electromagnetic current

Write $a=\cos p\,\sin2x/(2S)$ and $b=\cos x\,\sin2p/(2T)$ in this paragraph. The joint potential is
$\mathbb A=-\sin p\,(\sin2x/2S)k-\sin x\,(\sin2p/2T)l$.
Its mixed field is $-a\,dp\wedge k-b\,dx\wedge l$. Put

$$
W_0=TbV-SaN,\qquad X_0=\cos x\cos2p,\qquad Y_0=\cos p\cos2x.
$$

For $\mathbb J^B=\nabla_A\mathbb F^{AB}$ the eight entries in coordinate order are

$$
ST\,\mathbb J=(sX_0,\partial_p W_0,0,X_0,\ tY_0,-\partial_x W_0,0,Y_0).
$$

Indeed $ST\,\mathbb F^{px}=W_0$, $ST\,\mathbb F^{p\varphi}=Tb$ and $ST\,\mathbb F^{x\tilde\varphi}=Sa$. The two radial entries form a curl. All intrinsic divergences vanish separately. The script differentiates the full potential and metric first and compares all eight entries. The proposed Maxwell field carries a current in the full space and would need a source with the appropriate exchange of momentum.

### Quotients

The Schur complement for eliminating a nondegenerate orbit metric $H$ from a block matrix with cross block $C$ is $G_{\mathrm{base}}-CH^{-1}C^t$. In this chart it gives

| Held fixed | Translations removed | Horizontal metric |
|---|---|---|
| $p,v$ | Complementary | $g$ |
| $v$ | Complementary | $g+(T/N)dp^2$ |
| None | Complementary | $g+(T/N)dp^2-(T/U)dv^2$ |
| None | All four | $(S/V)dx^2+(S/U)dy^2+(T/N)dp^2-(T/U)dv^2$ |

The displayed divisions require nonzero denominators. At $N=0$ the complementary orbit metric degenerates. The selected product projection still gives the ordinary block wherever that block is regular. These local calculations reproduce the earlier table. They do not specify global identifications.

### An integrated Komar result on the frozen leaf

Restore $\ell$, use the azimuthal orientation of the reduction guide and let $a$ again mean the spin parameter. Put $\beta=a/\ell$, $C=\sqrt{1+\beta^2}$, $r=\ell\sigma$, $s_r=\ell\sin\sigma$, $W_r=s_r\cos\sigma$ and $\mu=\cos\theta$. Define

$$
I_n=\int_{-1}^{1}\frac{1-\mu^2}{(1+\beta^2\mu^2)^{n/2}}\,d\mu,\qquad
J_{\mathrm{tot}}=\frac1{16\pi}\int\star d\xi_\phi^\flat+
\frac1{4\pi}\int A_\phi\star F .
$$

The integrals in $J_{\mathrm{tot}}$ use a regular sphere with $2\pi$ azimuth and the axial gauge with zero potential on the axis. The first term is gravitational Komar angular momentum. The second accounts for the electromagnetic field. Direct differentiation of the two surface densities gives a polar boundary term, vanishing by regularity, and

$$
\frac{dJ_{\mathrm{tot}}}{dr}=
-\frac{a I_1}{2 C^2\ell^2}\left[2M W_r-Q^2\cos2\sigma\right].
$$

Because $(s_r^2)'=2W_r$ and $W_r'=\cos2\sigma$, any two regular sections on the same branch obey

$$
\boxed{J_{\mathrm{tot}}(r_2)-J_{\mathrm{tot}}(r_1)
=-\frac{a I_1}{2C^2\ell^2}
\left[M(s_{r_2}^2-s_{r_1}^2)-Q^2(W_{r_2}-W_{r_1})\right].}
$$

For an absolute reference one can take the regular limit at the quarter-turn, where $J_{\mathrm{tot}}(\pi\ell/2)=aM I_3/4$. The integrals are

$$
I_1=\frac{(1+2\beta^2)\operatorname{arsinh}\beta-\beta C}{\beta^3},
\qquad I_3=\frac{2(\beta C-\operatorname{arsinh}\beta)}{\beta^3}.
$$

Both limits at $\beta=0$ are $4/3$. For fixed $r,M,a,Q$ and $\ell\to\infty$, combining the reference value with the drift gives $aM/3+2aM/3=Ma$. This also explains why taking the quarter-turn limit first gives a different answer.

## 5. Implications for Projective Gravity

A constructive next target is an interaction that supplies the mixed principal entries proportional to $D_{xp}$ as well as the required angular exchange $\Box\psi$. Testing the angular component alone would miss two of the three independent mixed directions. The calculation favors keeping the four-dimensional Law I proposal as a control while testing any stronger claim that the full space must obey Einstein’s equation.

Two wording points matter for publication. First, the overlap $V>0>N$ concerns timelike **circular** directions at fixed noncyclic coordinates. Each Lorentzian block has timelike vectors throughout its regular domain. The Pauli weights are squared half-widths in the normalized angular rates. Second, a vanishing mean electric flux implies neutrality only for detectors coupled solely to that mean field. A detector coupling to another linear combination could distinguish opposite channels. Unequal electric flux and gravitational field strength would test the extra coupling assumptions. Neither universal neutrality nor a particle identification follows from the charge variance identity alone.
