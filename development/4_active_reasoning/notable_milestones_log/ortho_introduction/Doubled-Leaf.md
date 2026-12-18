# What the doubled leaf determines

**Notation in this reading edition · Entry 782.** $\mathbb G_\lambda=\lambda\mathbb G_1+(1-\lambda)\mathbb G_0$. The derived contrast $\varpi=2\lambda-1$ is used in earlier radial formulas, comparisons, thresholds and differentiation tests. A zero contrast means $\mathbb G_{1/2}$. All metric labels follow the new convention. This is a notation edit of an earlier model, including any quoted equations. [Index key](Spindles-782.html#weights).


> **P1.0 scope.** This earlier calculation uses the original local model. The conditional quotient now supplies the representation space. [Foundations §3](Foundations-P1.html#law) states the adopted Law I(a–c). See the [current eight-dimensional metric](Doubled-Leaf-Metric.md) and [mass descent](Mass-Descent.md) for the revised formulas and exterior profiles.

**An independent mathematical follow-up to Entries 705, 709, 713 and 716 and rounds r492–r493**  
Projective Gravity · 16 December 2026 · Local calculation with the leaf radius set to one

I use Ajax Benander’s revised placement of the doubled metric at **Step 2, post-resolution with the ortho directions retained**. A physical observer, an action selecting one of the slices, and a map to detector outcomes would be additional inputs. Throughout, “ordinary” and “ortho” name the two stipulated blocks. Neither label constitutes an experimental identification.

## What changed

1. The two radial directions form a flat, totally null surface whose **ambient Ricci tensor is positive definite on its tangent plane**. This gives an inner product for the two directions and a necessary rank-two condition on any proposed stress tensor.
2. The eight-dimensional scalar curvature has an exact closed form. Its dependence on the common profile is linear. An additional term, independent of that profile, generally diverges where the two imaginary magnitudes agree.
3. Every frozen four-dimensional slice is stationary for its volume action. Generic free motion in eight dimensions leaves it. A scalar volume principle alone cannot select which body parameters are fixed.
4. The balanced two-history phase determines the Pauli weights exactly. A smooth field of such weights faces a separate integrability test if it is meant to describe an actual four-dimensional slice.
5. The simplest simultaneous electromagnetic potential detects a loop spanning the two sectors. The cost is a nonzero eight-dimensional Maxwell current. The same ansatz fails a precise test for supporting the enlarged metric on its own.

Sections 1–7 contain algebraic derivations. Section 8 reviews the provenance text. Section 9 introduces the new feedback hypothesis and §10 documents the checks. Results depend on the specified direct sum metric. A different lift with cross terms could agree with every frozen metric and differ here.

## 1. Conventions and the coordinate map

Write $X=x+iy=\zeta$, $Y=p+iv=Z$, with $x=\sigma$, $p=\alpha$, $v=\eta$. Coordinates are $(\tau,x,y,\varphi)$ and $(\tilde\tau,p,v,\tilde\varphi)$. Define

$$
\begin{gathered}
h=\sinh^2 y,\quad j=\sinh^2 v,\quad U=j-h,\qquad
S=\sin^2 x+h,\quad T=\sin^2 p+j,\\
B=\tfrac12\sin 2x\sin 2p,\qquad
D=\sin^2 x+\sin^2 p\cos 2x-\varpi B,\\
V=D+j,\qquad N=D+h,\qquad V-N=U,\\
k=d\tau+h\,d\varphi,\qquad l=d\tilde\tau+j\,d\tilde\varphi .
\end{gathered}
$$

The two symmetric quadratic forms are

$$
\begin{aligned}
g&=2k(dx-Ud\varphi)-\frac NS k^2+
S\left(\frac{dy^2}{U}+U d\varphi^2\right),\\
b&=2l(dp+Ud\tilde\varphi)-\frac VT l^2-
T\left(\frac{dv^2}{U}+U d\tilde\varphi^2\right),\qquad G=g\oplus b .
\end{aligned}
$$

Assume $S,T>0$ and $U\ne0$. For the ordinary patch take $U>0$, so $g$ has signature $(-+++)$ and $b$ has $(+---)$. The metric determinants are $-S^2,-T^2$ and $S^2 T^2$. For physical metric $\ell^2G$, multiply scalar curvature by $\ell^{-2}$. The letter $l$ above is a one-form, distinct from the radius $\ell$.

### Direct proof of the four-dimensional match

Freeze the second block. With $b_0=\sinh v$, $c_0=\cosh v$, $L=b_0/c_0$, $\mu=\cos\theta$, $P=1-\mu^2$, $D_0=1-L^2P$, set

$$
 y=-\operatorname{arsinh}(b_0\mu),\quad
 \tau=t+x+L\phi,\quad
 \varphi=-\phi/(b_0c_0).
$$

For $b_0\ne0$, $U=b_0^2P$, $1+h=c_0^2 D_0$. Direct substitution gives

$$
 dx-Ud\varphi=\beta=dx+LP\,d\phi,\qquad k=dt+\beta,
\qquad S\Big(\frac{dy^2}{U}+Ud\varphi^2\Big)
 =\frac S{c_0^2}\Big(\frac{d\mu^2}{P D_0}+P\,d\phi^2\Big).
$$

The first two terms in $g$ are exactly $-dt^2+\beta^2+(1-N/S)k^2$. With $q=\sin p$, $m=\varpi\sin 2p/2$, we get $1-N/S=(m\sin2x-q^2\cos2x)/S$. This proves local equality of tensors with the earlier leaf chart, stronger than matching two scalar invariants. This coordinate change uses **fixed** $v$. Promoting $v$ to a coordinate before transforming introduces additional differentials.

For [Mars’s Wahlquist–Newman family, Eqs. (13), (14), (18)](https://arxiv.org/pdf/gr-qc/0101021), take $\beta_{\rm Mars}=1$, $Q_0=b_0^2$, $a_2=-2m$, $\alpha_r^2=q^2/2$, $\nu_0=1-q^2$ and $a_1=\mu_0=\gamma=\alpha_i=0$. Its radial variable is $x$, angular variable $\pm y$. The functions in (18) become $V,U,S,(V-U)/S$ respectively for $V_1,U_1,Q,\varpi_{\rm Mars}$. The last symbol differs from our coupling. This is a local specialization. Mars also discusses the failure of the stationary fluid interpretation at the ergosurface. The field check in the companion package uses the PG normalizations directly.

## 2. A metric on the null plane from curvature

Let $K=\partial_x$, $P_0=\partial_p$. Then $G(K,\cdot)=k$, $G(P_0,\cdot)=l$. All four pairings of these vectors vanish. All connection coefficients with both lower slots drawn from $x,p$ vanish since those two metric columns are independent of both radial coordinates. Hence they span affinely flat, totally geodesic null sheets.

A second tensor sees them quite differently:

$$
\boxed{\quad G|_{\mathcal L}=0,\qquad
 \operatorname{Ric}_G|_{\mathcal L}=2(dx^2+dp^2)|_{\mathcal L},
\qquad \mathcal L=\operatorname{span}(K,P_0).\quad}
$$

**Proof.** Use $\Gamma_x{}^A{}_B=\Gamma^A{}_{xB}$. It is block diagonal. On the opposite block it is $\tfrac12 b^{-1}\partial_x b$, a multiple of $P_0\otimes l$ with square zero. In its own block the trace and trace of the square are $S_x/S$ and $(S_x^2-h_y^2)/(2S^2)$. One way to compute these is to project onto the two screen directions $\partial_y,\partial_\varphi-h\partial_\tau$. Their metric is $\mathrm{diag}(S/U,SU)$, the expansion is $S_x/(2S)$ and the antisymmetric part comes from $dk/2$. The null direction and its dual give zero diagonal contributions. Thus

$$
R_{xx}=-\partial_x^2\log S-\frac{S_x^2-h_y^2}{2S^2}
=-\frac{S_{xx}}{S}+\frac{S_x^2+h_y^2}{2S^2}=2.
$$

Exchange gives $R_{pp}=2$. The mixed trace $\mathrm{tr}(\Gamma_x\Gamma_p)$ vanishes because each intrinsic connection annihilates its own radial vector, and $\partial_x\partial_p\log(ST)=0$. Hence $R_{xp}=0$.

**The normalization matters.** Half the Ricci tensor gives the Euclidean inner product in the *unscaled* affine basis $K,P_0$. In the normalized gravitational basis $K/\sqrt S,P_0/\sqrt T$ its matrix is $\mathrm{diag}(1/S,1/T)$. Thus curvature supplies a positive bilinear form once this plane has been picked. It does not automatically give identical normalization to every proposed doublet.

### A field-equation constraint that survives any cosmological term

For $R_{AB}-\tfrac12 RG_{AB}+\Lambda_8G_{AB}=\gamma_8 T_{AB}$ we must have

$$
\gamma_8 T|_{\mathcal L}=2 I_2
$$

in the affine basis. This immediately rules out vacuum and any single perfect fluid with or without a cosmological term. A single perfect fluid restricts to one outer product and has rank at most one here. Two independent velocity covectors can pass this rank test. The covectors dual to $\partial_\tau,\partial_{\tilde\tau}$ give the two required entries with coefficient 2, but passing this test does not solve the remaining equations or make both velocities physically timelike.

The two-dimensional positive form has a continuous rotation symmetry. It alone cannot pick the two axes. In contrast, the metric already provides a second structure once the two foliations are specified. This is a natural place to distinguish the proposed conditioning from the geometry it acts on.

## 3. The eight-dimensional scalar and the angular obstruction

Primes on $h,j$ denote their own derivatives. The answer is

$$
\boxed{
 R(G)=6\left(\frac NS+\frac VT\right)
 +\frac{1}{2U}\left(\frac{j'^2}{T}-\frac{h'^2}{S}\right).
}
$$

The first two terms are exactly the intrinsic scalars of the two frozen slices. The last term measures the effect of letting their angular geometries vary across one another.

### Proof using only first derivatives across the blocks

Use $i,j_1$ for first-block indices, $A,C$ for second-block indices. Define the endomorphisms

$$
M_A=g^{-1}\partial_Ag,\qquad L_i=b^{-1}\partial_i b .
$$

They are trace-free because $\det g$ is independent of the second block and $\det b$ independent of the first. The mixed Christoffel symbols are $\Gamma^i{}_{j_1A}=(M_A)^i{}_{j_1}/2$ and $\Gamma^A{}_{ij_1}=-b^{AC}\partial_Cg_{ij_1}/2$, together with their exchanges. Substituting gives the first diagonal block of Ricci:

$$
R^{(8)}_{ij_1}=R^{(g)}_{ij_1}
-\tfrac12(\Delta_b g)_{ij_1}
+\tfrac12 b^{AC}(\partial_Ag\,g^{-1}\partial_C g)_{ij_1}
-\tfrac14\operatorname{tr}(L_iL_{j_1}).
$$

Here $\Delta_b$ is the scalar divergence operator of the second metric applied separately to the coefficients of $g$. On taking the trace, the two middle terms cancel by differentiation of $\operatorname{tr}M_A=0$. Adding the exchanged formula yields

$$
R(G)=R(g)+R(b)
-\tfrac14 b^{AC}\operatorname{tr}(M_A M_C)
-\tfrac14 g^{ij_1}\operatorname{tr}(L_iL_{j_1}).
$$

Now $M_p=-(D_p/S)K\otimes k$ has square zero. Also $M_v K=0$, and its two screen eigenvalues are $-j'/U,+j'/U$. Thus the only nonzero trace in the first contraction is $\operatorname{tr}(M_v^2)=2j'^2/U^2$. The other gives $2h'^2/U^2$. Using $b^{vv}=-U/T$ and $g^{yy}=U/S$, together with the frozen identities $R(g)=6N/S$ and $R(b)=6V/T$, proves the formula. Those identities follow from the four-dimensional field check, continued rationally across either sign of $U$ where the formula is regular.

The same calculation with both gravitational profiles removed gives
$R(\bar G)=12+(j'^2/T-h'^2/S)/(2U)$. Therefore

$$
R(G)-R(\bar G)=-6(2H+2\widetilde H).
$$

This proves the r493 conjecture for this lift. The profile-free background $\bar G$ differs from $G_1$.

### The obstruction at $U=0$

Take $j\to h=h_0>0$, holding $x,p,y$ fixed. Then

$$
\lim_{U\to0} U R(G)=
2 h_0(1+h_0)\,
\frac{\sin^2 x-\sin^2 p}
{(\sin^2x+h_0)(\sin^2p+h_0)} .
$$

This is generically nonzero. No finite constant $\varpi$ changes the residue. At the sample $\tan x=2/3,\tan p=3/5,\tanh y=1/5,\varpi=1$, the independently contracted curvature behaves as follows.

| $U$ | $R(G)$ | $U R(G)$ |
|---:|---:|---:|
| 0.004468 | 15.58 | 0.06961 |
| 0.0004353 | 87.85 | 0.03824 |
| 0.00004342 | 810.76 | 0.03520 |
| 0.000004340 | 8039.82 | 0.03490 |

A coordinate repair of a single frozen axis cannot remove this generic scalar pole in eight dimensions. The exceptional paths $h_0=0$ or $\sin^2x=\sin^2p$ need separate analysis. A vanishing residue along one path does not establish a smooth neighborhood. The discrete exchange remains an isometry between the two open chambers. A continuous passage between them requires a treatment of the boundary.

**A useful selection test.** The coefficient of $\varpi$ in $\sqrt{|\det G|}\,R$ is $-6B(S+T)$. A fixed-domain bulk integral over the positive angle patch, away from the pole, is affine in $\varpi$. Its volume term is constant. That simple restricted bulk functional cannot have a strict interior minimum in $\varpi$. Boundary terms, domain selection and matter can change this conclusion. Varying a reduced parameter is not a substitute for varying the full metric.

### The nonlinear part of the mixed Ricci operator

For completeness, let $R^\sharp=G^{-1}\operatorname{Ric}$ and let $Q_2$ denote the coefficient of $\varpi^2$ at fixed coordinates. With $E=(K,P_0)$ as columns and $F=(k,l)^t$ as rows, the answer is

$$
\boxed{
Q_2=\frac{1}{2ST}E
\begin{pmatrix}
B_p^2-4B^2&-2B_pB_x\\
-2B_pB_x&B_x^2-4B^2
\end{pmatrix} F .
}
$$

Consequently $Q_2^2=0$ since $FE=0$. This explains how a nonlinear term can be invisible to the scalar. This property belongs to the quadratic coefficient, not to the full Ricci operator.

Here are details for reproducing the coefficient. The intrinsic mixed Ricci is affine by the aligned four-dimensional field identity. In the diagonal block above the only quadratic contribution is from $-\partial_p(N\partial_p g)/(2T)$, giving $(B_p^2+B B_{pp})K\otimes k/(2ST)$ after raising. The screen terms have zero radial column and the radial square vanishes. For the off-diagonal calculation the same Christoffel symbols give

$$
2R_{iA}=\nabla^{g}_{r}(M_A)^r{}_i+
\nabla^{b}_{C}(L_i)^C{}_A-
(M_C)^r{}_i(L_r)^C{}_A .
$$

The product contributes $-B_pB_x k_i l_A/(2ST)$ to the covariant quadratic term. The divergences have no quadratic term because the radial pieces are multiples of the affinely geodesic radial dyads and the screen pieces annihilate their radial vector. The coefficient of $\varpi$ in $R_{xA}$ is $B_{xp}l_A/(2T)$. Raising the first index adds $-B B_{xp}K\otimes l/(2ST)$. Use $B B_{xp}=B_pB_x$ and $B_{pp}=-4B$, then exchange. There is no cubic term because raising the quadratic dyad correction contracts a null pair. The companion code independently computes the matrix by exact differences in $\varpi$ at three distinct sets of coordinates.

## 4. What is a horizon after both arguments can move?

The inverse has radial entries $G^{xx}=V/S$, $G^{pp}=N/T$, and the stationary norms are $G_{\tau\tau}=-N/S$, $G_{\tilde\tau\tilde\tau}=-V/T$. Thus the *equations* of a frozen Killing horizon and the opposite stationary limit coincide. But evaluating a normal in eight dimensions gives

$$
\begin{aligned}
 G^{-1}(dV,dV)|_{V=0}
 &=-\frac{U}{T}\left(D_p^2+j'^2\right),\\
 G^{-1}(dN,dN)|_{N=0}
 &= \frac{U}{S}\left(D_x^2+h'^2\right).
\end{aligned}
$$

For example $dV=D_xdx+D_pdp+j'dv$. The term with $dx$ vanishes in the squared norm at $V=0$ and the other two terms remain. This also works at a frozen double root, where the eight-dimensional differential can remain nonzero.

**The distinction is physical.** In the frozen metric one can use $x-x_+$ as a defining function of a regular radial Killing horizon. In the whole family the root changes as the source changes. The same set of equations does not define a pair of eight-dimensional null horizons. Nothing local here proves a global event horizon. A pointwise exchange of the functions also differs from transporting both point and block by the isometry.

## 5. Stationary slices and the cost of keeping a ray on one

Both coordinate foliations have identically zero mean-curvature vector. For example

$$
g^{ij_1}\Gamma^A{}_{ij_1}
=-\tfrac12 b^{AC}\partial_C\log|\det g|=0.
$$

Every regular fixed-source slice is therefore stationary for its induced volume under compactly supported normal deformations. The condition has no preference among them. In split signature it supplies no general stability result.

For a tangent $w$ to the first slice, staying on it as an ambient geodesic requires both $(\partial_p g)(w,w)=0$ and $(\partial_v g)(w,w)=0$. The first is especially restrictive:

$$
(\partial_p g)(w,w)=-\frac{D_p}{S}\,k(w)^2.
$$

Where $D_p\ne0$, a null tangent with zero normal acceleration must therefore obey $k(w)=0$. In a Lorentzian block the only such null direction is $K$. This direction really does remain in the slice. Timelike tangents cannot obey that condition. A physical observer confined to the slice thus needs an intrinsic dynamics, a constraint or an additional interaction. **The ansatz singles out one light-ray direction more strongly than it singles out one slice.**

For a graph of small transverse displacements $Y=Y_0+\epsilon f(X)$ the quadratic volume correction is

$$
\frac{\epsilon^2}{2}\int S\,g^{ij_1} b_{AC}\,\partial_i f^A\partial_{j_1} f^C\,d^4X .
$$

There is no nonderivative restoring term because $|\det g|=S^2$ is exactly independent of $Y$. Constant displacements are flat directions. A simple volume model cannot give the stable selection sought in Step 3.

## 6. A two-channel phase that can be read in both constructions

In $0<V<U$ choose the rescaled stationary vectors $\sqrt S\,\partial_\tau$ and $\sqrt T\,\partial_{\tilde\tau}$. Their negative Gram matrix is $\mathrm{diag}(N,V)$. Its Euclidean-normalized real null directions in this basis have coefficients

$$
(a,b)=\left(\sqrt{V/U},\ \pm\sqrt{1-V/U}\right).
$$

In the earlier principal frame the ordinary stationary vector has Hermitian representative $(\sqrt V I-\sqrt U\,\sigma_x)/\sqrt S$. The balanced spinor $(1,e^{i\delta})/\sqrt2$ makes its expectation vanish exactly when $\cos\delta=\sqrt{V/U}$. Thus

$$
\boxed{(a,b)=(\cos\delta,\sin\delta),\qquad
a^2-b^2=\cos 2\delta=(V+N)/U.}
$$

The balanced history phase is the mixing angle of the real stationary doublet in this convention. The factor of two enters when one compares squared weights. The actual branch sign requires a phase or orientation convention. For an arbitrary pure Bloch direction the zero set is a circle $n_x=\sqrt{V/U}$ with $n_y^2+n_z^2=-N/U$. Only the balanced pair has $n_z=0$. The ordinary metric fixes the radius, leaving the angular information around that circle undetermined. These are signed comparisons. No Born probability, detector response or motion across an event horizon has been inferred.

### Can a varying Pauli tilt literally be a slice?

Suppose a four-dimensional graph over the ordinary coordinates implements $\tilde\kappa=r\kappa$ by pullback, with $\kappa=k/\sqrt S$ and $\tilde\kappa=l/\sqrt T$. Then $l=F k$, $F=r\sqrt{T/S}$. The two-form $dl=j'\,dv\wedge d\tilde\varphi$ has square zero. On the graph this implies

$$
0=d(Fk)\wedge d(Fk)=2F\,dF\wedge k\wedge dk.
$$

Where $Fh'\ne0$, this forces $\partial_x F=0$ along the graph. For the null mixing ratio $r^2=-N/V$, the combination $-NT/(VS)$ must stay constant on each such radial segment. A smooth regular graph with finite positive $S,T$ cannot implement the whole proposed tilt from zero to infinity on that segment. A changing **direction** in a stationary plane need not integrate to an entire four-dimensional **rendering**. A moving projector, additional transport, changes of chart, or a different constraint might do so. This test concerns that specific graph ansatz.

## 7. Electromagnetism and a loop spanning the sectors

The simplest joint potential consistent with both frozen potentials is

$$
\mathbb A=-\sin p\frac{\sin2x}{2S}k
-\sin x\frac{\sin2p}{2T}l.
$$

Its field contains two terms that vanish on either frozen slice. Put $A=\cos p\sin2x/(2S)$ and $C=\cos x\sin2p/(2T)$. Then

$$
\mathbb F_{\rm mix}=-A\,dp\wedge k-C\,dx\wedge l .
$$

For a rectangle traversed first from $p_1$ to $p_2$, then through $\Delta\varphi$, at fixed remaining coordinates,

$$
\oint\mathbb A=-h\,\frac{\sin2x}{2S}\,
(\sin p_2-\sin p_1)\Delta\varphi.
$$

The loop reads a **difference between the sines of two charge angles**. Restricting the allowed paths so $p$ cannot vary removes this mixed loop. Ordinary electromagnetic flux on a frozen slice survives. This is a flux calculation with a nonzero field on the spanning surface. A field-free Aharonov–Bohm experiment, neutrino neutrality and charge quantization require further assumptions. In particular the $p$ direction of this rectangle is null, so it should not be labeled a spacelike detector baseline.

### The price of joining the two fields

With $\mathbb J^B=\nabla_A\mathbb F^{AB}$, define $W=TCV-SAN$. The mixed terms give the entire divergence since both frozen Maxwell divergences vanish and $\sqrt{|\det G|}=ST$. In our coordinate order,

$$
ST\,\mathbb J =
(\sin^2x\,X,\ \partial_p W,\ 0,\ X,\
 \sin^2p\,Y,\ -\partial_x W,\ 0,\ Y),
\quad
X=\cos x\cos2p,\quad Y=\cos p\cos2x.
$$

For instance $ST\,\mathbb F^{p\varphi}=TC$, hence $\partial_p(TC)=X$. The radial components form a two-dimensional curl, so the current is conserved. This gives a precise source target or a reason to change the lift. The most direct sum of two source-free slice potentials is generically sourced upstairs.

There is also a stronger constraint. Contracting $\mathbb F$ with either radial generator gives a linear combination of $k,l$, two mutually orthogonal null covectors. Consequently the Maxwell stress vanishes when restricted to $\mathcal L$. This Maxwell field plus one perfect fluid plus any cosmological term still fails the rank-two test of §2. A change to mixed fields or a richer matter sector is required if the gravitational equation is the ordinary eight-dimensional Einstein equation. The argument does not rule out other parent equations.

## 8. How to revise the provenance note

- Call this a **candidate post-resolve metric with the ortho extrusion retained**. The earlier proposal that this was the pre-resolve space has been superseded by the author.
- Replace the inference from matching invariants with the coordinate substitution in §1.
- Distinguish the zero-set correspondence from an eight-dimensional horizon in §4. The complementary block is an analytic continuation with opposite signature on this patch. A global second black-hole exterior has not been demonstrated.
- Say “only the ratio enters the normalized comparison.” For example, at $\varpi=1$ with real arguments $\tan X=2,\tan Y=1$ and $\tan X'=4,\tan Y'=2$, both ratios equal 2, but $D_1=1/10$ and $D'_1=4/85$. The normalization, the choice of real projection and the coframe carry additional data.
- The spinor ray direction depends on both real and imaginary parts. The vector $(\sin2x,\sinh2y,\cos2x)/\cosh2y$ makes this explicit. The deformed pairing at $\varpi\ne1$ need not be positive, and these rays are null for the ordinary Minkowski form.
- The charged parametrization uses $0<\alpha<\pi/2$. Charge reversal is a separate choice of electromagnetic orientation. Keeping $m>0$ at $q=0$ requires another chart or a singular limiting prescription. The nonrotating limit likewise needs a different angular chart.
- The candidate body-dependent feedback model is developed in the companion section below. It should be credited as a new hypothesis responding to Benander’s question about the Boltzmannian origin of $\varpi$.

## 9. Can the surroundings select the excess in $\varpi$?

[Entry 782](Spindles-782.html#matrix) reads the two diagonal terms of the balanced matrix as signed metric weights and follows the remaining phase into flavor transport.

This section is a **proposed model**, separate from the identities of the given metric. It implements Benander’s suggestion that accommodation of surrounding bodies feeds back into the local extremality parameter. It also gives a counterexample to any claim that averaging by itself explains sub-extremality.

### First subtract the cost of spin

For $W(Z)=\log\tan Z=u_Z+i v_Z$ on the positive charged branch,

$$
m_*=\tfrac12|\sin 2Z|,\quad
\varpi_*=\frac{1}{\cos v_Z}
=\sqrt{1+\frac{\sinh^2 2\eta}{\sin^2 2\alpha}},\qquad
\boxed{\frac{\varpi}{\varpi_*}=\frac m{m_*}=\cosh\chi.}
$$

The outer and inner gnomonic radii are $r_\pm=e^{u_Z\pm\chi}$. Thus $\chi$ is half their log-ratio. A rotating extremal body already needs $\varpi>1$. At fixed $Z$, $\varpi/\varpi_*$ is the appropriate feedback multiplier. Across different $Z$ the raw $\varpi$ alone cannot serve this purpose.

### A sharp least-compatible comparison

Let candidate background constraints give cylinder readings $u_i+i v_i$ with nonnegative weights $w_i$ summing to one. They are *relative demands after transport to one reference*. They must not simply be equated with the sizes or charges of neighboring objects. Define

$$
L_\pm=\sum_i w_i e^{\pm u_i},\qquad
A_0=\sqrt{L_+L_-},\quad u_0=\tfrac12\log(L_+/L_-),
\quad R_0 e^{iv_0}=\sum_i w_i e^{iv_i}.
$$

Average the existing comparison against a trial radial reading $u$ on the ordinary meridian:

$$
\sum_i w_i[\cosh(u-u_i)-\varpi\cos v_i]
=A_0\cosh(u-u_0)-\varpi R_0\cos v_0 .
$$

The least positive $\varpi$ admitting a zero is therefore $A_0/(R_0\cos v_0)$ if $R_0\cos v_0>0$. For a given source, center the transported demands so $u_0=u_Z$ and $v_0=v_Z$. This centering is a condition on the model, not a consequence of the geometry.

**Proposed feedback rule.** Take this least compatible coefficient as the input to the resolved single-body metric. Then

$$
\boxed{\varpi_{\rm chosen}=\varpi_*\frac{A_0}{R_0},\qquad
\cosh\chi=\frac{A_0}{R_0}.}
$$

There are two separate ingredients. The threshold follows from the comparison. Choosing that threshold and transmitting its *bare value* to the resolved metric are hypotheses. At that same threshold the averaged comparison itself has a double root. If we instead normalize by $A_0$ and transmit the effective coefficient $\varpi R_0/A_0$, the result remains extremal. This distinction is the most important experimental and modeling choice in this proposal. Applying both prescriptions would double count.

### The exact pairwise identity

$$
\boxed{
\frac{m^2-m_*^2}{m_*^2}
=\sinh^2\chi
=\frac{2}{R_0^2}\sum_{i<j}w_iw_j
\big[\cosh(u_i-u_j)-\cos(v_i-v_j)\big].
}
$$

To prove it, expand $A_0^2-R_0^2=L_+L_- -|\sum w_i e^{iv_i}|^2$. The diagonal terms cancel. What remains is exactly the symmetric comparison at $\varpi=1$. In the small-spread limit the right side is $\mathrm{Var}(u)+\mathrm{Var}(v)$ to second order on a common phase branch. The proposed extremality gap therefore reads a variance, with no linear response to a common shift.

**The many-body control.** Any number of aligned demands gives $A_0=R_0=1$. A model of transport must make the aligned extremal charged multi-centre benchmark have this property even for different individual masses. A rule that feeds the individual mass scales straight into $u_i$ fails this test. At $R_0=0$ the minimal threshold diverges, indicating failure of this closing rule. It is not a prediction of infinite physical mass.

### The same number is a two-component determinant

Form a positive matrix from the rank-one columns $z_i=(e^{-u_i/2},e^{u_i/2+iv_i})^t$:

$$
C=\sum_i w_i z_i z_i^\dagger
=\begin{pmatrix}L_-&R_0e^{-iv_0}\\R_0e^{iv_0}&L_+\end{pmatrix}.
$$

Its determinant is exactly the numerator of the pairwise identity. Shift every $u_i$ by $-u_0$ to balance the diagonal entries. They both become $A_0$. Divide by $2A_0$ to obtain a trace-one matrix $\rho$. Its eigenvalues are $(1\pm R_0/A_0)/2$, hence

$$
\boxed{
|\mathbf b_\rho|=\operatorname{sech}\chi,\quad
2\operatorname{tr}\rho^2-1=\operatorname{sech}^2\chi,\quad
\tanh^2(\chi/2)=\frac{\rho_{\min}}{\rho_{\max}}.
}
$$

This gives a precise meaning to “one perfectly aligned organization versus a mixed one” in the proposed model. The matrix need not describe a physical quantum state. Its normalization and balance are specified here explicitly.

### Two histories and a Boltzmannian stationary model

For two equal weights at $u_Z\pm d$, $v_Z\pm\omega$, $|\omega|<\pi/2$,

$$
\cosh\chi=\cosh d/\cos\omega .
$$

For $\omega=0$, exactly $\chi=|d|$. The two input radial readings become the two output horizon readings. For $d=0$, phase disagreement alone opens a radial separation. For instance $\omega=60^\circ$ gives $\cosh\chi=2$ and $r_\pm/e^{u_Z}=2\pm\sqrt3$.

To make the weights respond to the cost of accommodation, take relative offsets $\pm d,\pm\omega$, recentered at each choice of weights, and let $w$ and $1-w$ be the two shares. Put $C_0=\sinh^2 d+\sin^2\omega$. Then $\det C=4w(1-w)C_0$. A minimal trial free energy in units $k_B=1$ is

$$
F(w)=\Delta E\,w+E_b\det C+
\Theta[w\log w+(1-w)\log(1-w)],\qquad E_b>0 .
$$

Here $\Theta$ is a conditioning temperature in energy units. The restoring cost $E_b$ and bias $\Delta E$ are supplied. With $z=2w-1$ the stationary equation is

$$
z=\tanh\left(\frac{2E_b C_0 z-\Delta E/2}{\Theta}\right).
$$

At zero bias the equal-share minimum is stable above $\Theta_c=2E_b C_0$. Below it there are two symmetry-related minima favoring one channel. At the threshold the quadratic stiffness vanishes and the quartic term is positive. At low temperature the dominant weight tends to one and the feedback vanishes. At high temperature the two shares agree and the sub-extremality excess is largest for the given offsets. This realizes the proposed back-reaction between the choice of an organization and the cost of sustaining it. It is a two-state mean-field variational model, not a thermal calculation of black-hole entropy or Hawking temperature.

### What would promote this beyond a model?

Derive $u_i,v_i,w_i$ from external data and a common transport rule before using the observed horizon split. Specify what is held fixed. Varying $m$ at fixed $a$ changes angular momentum in the usual Kerr interpretation. Conservation of energy, charge and angular momentum, binding and orbital contributions need separate equations. The static multi-centre case must give zero disagreement. The decisive test is whether a genuine joint action transmits the bare or the effective coefficient. Fitting these offsets from $\chi$ and then recovering $\chi$ would be circular.

## 10. Reproduction and status

The attached provenance note was read directly. Claude’s separate r492 and r493 source scripts were not in that attachment. The independent package contains two Python 3/SymPy scripts and their captured output.

- **entry_709_field_identity.py** checks the earlier four-dimensional metric over a rational function field, including all independent Einstein components, Maxwell divergence, repeated Weyl directions when the Weyl tensor is nonzero and the radial polynomial. The coordinate substitution in §1 relates this to the supplied chart.
- **leaf_checks.py** differentiates the actual eight-dimensional metric before substituting rational coordinates. It contracts the Riemann tensor directly and checks the scalar, null-plane restriction, mean curvature, mixed quadratic coefficient and other formulas. It tests three sets of coordinates at four couplings, three special surfaces, an axis sequence and the joint current. The radial coordinates in the printed tuples are $(\tan x,\tanh y,\tan p,\tanh v)$.
- **feedback_checks.py** verifies the weighted identity, the balanced spectrum, the two-history limit and the stability switch independently of the spacetime calculation.

Run each script with Python and SymPy installed, without optimization flags. Algebraic proofs and fixed-point checks are distinguished above. The attached illustration is a dimensionless model of §9. No astrophysical data were fitted.

