# What returns after a change of spotlight?

**Cubic foundation v0.9.** The [finite phase experiment](Collective-Interference.html#fit) reproduces the determinant of the collective comparison at small spread and exhibits the finite-angle correction.

*Projective Gravity · Cubic foundations v0.7 · Entries 820–841 · 19 December 2026*

**The main result.** The same involution that implements the block antipode by left multiplication occurs, up to sign, in the stationary Einstein–Maxwell current. Half that current gives a natural way to carry a frame as the spotlight changes. On a particular two-real-dimensional family the line and its phase return exactly, while the frame acquires an imaginary shear. In the normalization used in the earlier selector the shear is twice the signed area of the loop.

The algebra is exact. Using this particular transport to describe changes of localization is a proposal. The result gives a test of that proposal, including a failure on the old fixed fibers.

[One operation](#lift) · [From planes to lines](#trace) · [Connection](#connection) · [Area law](#area) · [Kerr–Newman](#kn) · [What gravity sees](#feedback)

## 1. One phase that contains both the twofold and threefold centers

Use $J$ for the Hermitian form interchanging axes 1 and 3 and fixing axis 2. Write $Y^\#=JY^\dagger J$ here for its adjoint, distinct from the Jordan adjugate. The real cubic space consists of $Y^\#=Y$, with norm $\det Y$. Work also with its full complexification. A spotlight is specified locally by a positive-line projector

$$
c=\frac{vv^\dagger J}{v^\dagger Jv},\qquad v^\dagger Jv>0.
$$

At the reference line $v=e_2$, this is $c_0=E_{22}$. Set $p=I-c$. The scalar, spinor and vector slots are respectively $cYc$, the pair $(pYc,cYp)$ and the two-by-two block $pYp$. For a vector $x=pxp$ a left multiplication by $-I$ changes the sign of $x$ but has determinant $-1$ in three channels. To keep the full determinant and rotate the vector by $e^{i\beta}$, the spare line must compensate. This gives the path

$$
\boxed{U_c(\beta)=e^{i\beta}p+e^{-2i\beta}c
=\exp[i\beta(I-3c)] .}
$$

The exponent is traceless, $U_c^\#=U_c^{-1}$, and $\det U_c=1$. Among scalar actions on each of these two subspaces the compensating eigenvalue is forced. The generator is $-3i(c-I/3)$, already the matrix of the Ernst point up to a scalar.

| Angle | Matrix | Left action on the block |
|---|---|---|
| $\pi/2$ | $ip-c$ | $x\mapsto ix$ |
| $\pi$ | $S_c=2c-I$ | $x\mapsto-x$ |
| $2\pi/3$ | $\omega I$, $\omega=e^{2\pi i/3}$ | $x\mapsto\omega x$ |
| $2\pi$ | $I$ | identity |

At $c_0$, $S_c=\operatorname{diag}(-1,1,-1)$ is precisely the image of the unit in the signed flavor calculation of §4 of the foundation. The step $U_c(\pi/3)$ has order six. Its square generates the cubic center and its cube gives the block antipode. The latter depends on $c$ and is **not central in the full three-channel group**. The cubic center is independent of the spotlight. It acts trivially by conjugation and does not permute three flavor eigenvalues.

### Which action are we applying?

A left action $Y\mapsto U_cY$ preserves the full determinant in the complexification. It gives the required rotation on the block. It need not keep the original nine-real-dimensional slice. The determinant of the block itself acquires $e^{2i\beta}$, so only the two signs remain on a fixed nonzero normalized block quadric.

The tied action $Y\mapsto U_cYU_c^{-1}$ preserves the real slice, fixes both diagonal slots and acts on the spinor column by $e^{3i\beta}$ and its row by $e^{-3i\beta}$. At $\pi$ it is the sign of the spinor slot with no sign change of the vector. In particular the projector onto the off-diagonal slot has the formula

$$
\boxed{\Pi_{\mathrm{spin}}Y=\tfrac12(Y-S_cYS_c)=pYc+cYp.}
$$

This sign grading is present before quantization. Identifying it with fermion parity requires statistics and a field representation. Likewise a left multiplication and a real simultaneous change of frame are different operations even at the same angle. This distinction is necessary for the PT interpretation of Entry 841.

## 2. The selected plane already supplies the generator

For $B(X,Y)=\operatorname{tr}(XY)/2$ on the traceless space and $X\star Y=(XY+YX)/2-2B(X,Y)I/3$, let $P$ be an admissible plane in the orbit studied in the [plane trace calculation](Ernst-Bridge.html#trace). With any basis $p_a$ and restricted Gram matrix $G_P$,

$$
W(P)=\sum_{ab}(G_P^{-1})^{ab}p_a\star p_b=c-I/3 .
$$

The unit and a marked product are understood. This formula is basis independent. For a plane outside that orbit one must first verify that $W+I/3$ is a positive rank-one projector. Write $X=W(P)$. Then

$$
\boxed{ S_c=2X-I/3=-\mathcal M,\qquad
\mathcal M=I/3-2X.}
$$

Here $\mathcal M$ is exactly the matrix in the stationary current of §10. Thus the earlier trace of a selected plane gives the generator of the phase path, the antipode lift, the spinor grading and the matrix representing the stationary field. This is a common construction, independent of the choice of field equations.

The original P1 four-plane, the block $pYp$ and the image of $c$ have different meanings. A line in the Ernst target labels field data. The event line of Law I(a) identifies representatives in the block. A curve of field values does not specify the spacetime along which they are read.

### Two different half turns

For two positive projectors $c,d$ put $t=\operatorname{tr}(cd)=|v^\dagger Jw|^2/[(v^\dagger Jv)(w^\dagger Jw)]$. The product $S_dS_c$ fixes their common orthogonal complement. Its determinant is one and its trace is $4t-1$, so its remaining eigenvalues obey

$$
\lambda+\lambda^{-1}=4t-2,\qquad
B(c-d,c-d)=1-t.
$$

For $0<t<1$ these form a unit-circle pair. For $t>1$ they are positive reciprocals, a boost. For $t=0$ they are both $-1$. At $t=1$ the product can have all eigenvalues one and still be nontrivial. Indeed if $c\ne d$ it cannot be the identity. This gives a precise distinction between spectral agreement and a returned frame. A product of half turns maps the first line to the second only in special cases. We next derive the step that always transports a moving line to first order.

## 3. Why half the current is a connection

Take a smooth projector field in one common flat comparison frame. From $c^2=c$ it follows that $c\,dc\,c=p\,dc\,p=0$. The derivative is entirely off diagonal. Set

$$
\boxed{\mathcal A=[c,dc]=\tfrac12 S_c\,dS_c
=\tfrac12\mathcal M\,d\mathcal M.}
$$

Use $D=d+\mathcal A$ on columns and $Dc=dc+[\mathcal A,c]$ on endomorphisms. Direct multiplication gives $Dc=0$. The connection is traceless and skew for $J$. Its transport $dU=-\mathcal A U$ satisfies $c(s)=U(s)c(0)U(s)^{-1}$.

**Why exactly one half?** For $D_\alpha=d+\alpha S_c\,dS_c$ one finds $D_\alpha c=(1-2\alpha)dc$. The coefficient is forced wherever the projector varies. More generally the off-diagonal answer is unique. One may add a connection commuting with $c$. Setting that additional internal rotation to zero is the minimal transport choice in a specified comparison frame. This is the projector transport familiar from [Kato transport, equation 2.10](https://arxiv.org/abs/2106.15749), here applied to a non-null subspace of an indefinite Hermitian form. The derivation uses the idempotent identity alone.

A useful discrete picture is $S_{c(s+ds/2)}S_{c(s)}=I-\mathcal A_s ds+O(ds^2)$. Using the endpoint in place of the midpoint would double the generator. Indeed consecutive full products telescope to $S_{\mathrm{end}}S_{\mathrm{start}}$ and give identity on every closed path. The distinction between the two prescriptions is observable even in small examples.

With the half current,

$$
\boxed{\mathcal F=d\mathcal A+\mathcal A\wedge\mathcal A=dc\wedge dc,\qquad
[\mathcal F,c]=0.}
$$

The full current is flat by the Maurer–Cartan identity. The half current generally has curvature. The stationary source-free equation in the fixed frame is $\nabla^i(2\mathcal A_i)=0$ on the three-dimensional orbit space, with $R_{ij}(h)=-2B(\partial_i X,\partial_j X)$. Conservation does not imply zero curvature. For the standard target and timelike reduction see [Chruściel, Costa and Heusler §6](https://arxiv.org/abs/1205.6112). No conservation equation follows from the projector identity alone.

If a pre-existing comparison connection $D_0$ is supplied, replace the construction by $D=D_0+[c,D_0c]$. Its curvature is $cF_0c+pF_0p+(D_0c)\wedge(D_0c)$, as follows by splitting $D_0$ into diagonal and off-diagonal blocks. This keeps the formula covariant under position-dependent frame changes. Choosing $D_0$ afresh after every hop could erase or invent a return. All examples below use one fixed flat $D_0$.

### Which changes can a closed loop produce?

At $c_0$ vary the line through $(u,1,v)^T$, with $u,v$ independently complex. Take the four coordinate derivatives $D_i$ of $c$. The six commutators $[D_i,D_j]$ have real span of dimension four. Each stabilizes $c_0$. This exhausts the Lie algebra of $S(U(1)\times U(1,1))$, including the relative phase $i(c_0-I/3)$ and imaginary corner $iE_{13}$. Infinitesimal loops in the unrestricted target can generate all these directions. A physical field may only visit a smaller subset.

This also puts a limit on this particular version of hopscotch. A closed projector loop preserves the line and the unit in this construction. A conveyor that changes the unit or moves a positive line into a negative one requires an additional operation. The larger Lie algebra generated by freely released boosts in §6 of the foundation addresses a different question.

## 4. A loop that leaves the line and its phase unchanged

Use the complex null family already present in the [many-center construction](Ernst-Bridge.html#null). Let $z=x+iy$ label the field value here, distinct from the coframe entry. Set

$$
v=(z,1,0)^T,\qquad
c=vv^\dagger J=
\begin{pmatrix}0&z&|z|^2\\0&1&\bar z\\0&0&0\end{pmatrix}.
$$

Every pair on this surface has $t=1$. All its tangent derivatives are strictly upper triangular, hence $B(dc,dc)=0$ even though $dc$ need not vanish. The normalized section has $v^\dagger J\,dv=0$. It acquires no line phase. Nevertheless

$$
\mathcal F=dz\wedge d\bar z\,E_{13}
=-2i\,dx\wedge dy\,E_{13}.
$$

To integrate this exactly let $Y=zE_{12}-\bar z E_{23}$ and $g=e^Y=I+Y+Y^2/2$. It carries $e_2$ to $v$. In the moving frame,

$$
g^{-1}\mathcal A g+g^{-1}dg
=\tfrac12(z\,d\bar z-\bar z\,dz)E_{13}.
$$

All these matrices commute, and $E_{13}^2=0$. For a closed curve with signed area $\mathcal S=\tfrac12\oint(x\,dy-y\,dx)$, counting windings,

$$
\boxed{U_{\mathrm{loop}}=I+2i\mathcal S E_{13}.}
$$

Since $g$ commutes with $E_{13}$ this holds in the starting ambient frame too. A real static $H$ traces only one axis and gives zero area. A complex field can have nonzero area, with reversed traversal giving the inverse. The area is expressed in the specified normalized chart. Under a constant frame change the holonomy transforms by conjugation.

### This is the previously free imaginary shear

The earlier [two-parameter family](Selecting-Pi.html#plane) used $g_{\theta,h}=(I+ihE_{13})\operatorname{diag}(1,e^{i\theta},1)$. The loop gives exactly $\theta=0$, $h=2\mathcal S$. In the frame adapted to the initial line take $V=E_{21}+E_{32}$. Then

$$
U_{\mathrm{loop}} V U_{\mathrm{loop}}^{-1}
=V+ih(E_{12}-E_{23}).
$$

The extra component is complementary to the original plane. The signed plane trace still returns to the same $X$. Thus a measurement of the Ernst line alone cannot detect this history. A calibrated comparison of the plane with the original material records can.

For a rectangle of width $0.4$ and height $0.25$, $h=0.2$. In the original illustrative thirty-record cost at fixed axis, $F(0,h)=344+16h+32h^2$, the two directions give $348.48$ and $342.08$. Their mean excess is $1.28$ and their difference is $6.4$. For the aligned balanced records at fixed axis the excess is instead $176h^2=7.04$ with either orientation. These are dimensionless test costs. The norm of a shear is not absolute without reference data.

<!--LOOP841-->

**A direct gravitational restriction.** The [old fixed-fiber test](Selecting-Pi.html#quotient) forces $h=0$ at the original P1 calibration. If that test must hold on return in the same frame, any admissible loop on this family must have zero signed area. For every sufficiently small contractible loop this is equivalent to $dx\wedge dy=0$ on the parameter patch. Equivalently the two real potential readings have differential rank at most one. That is a necessary return test. It does not guarantee admissible fibers at intermediate points, and a multiply connected patch requires checking periods. The more restrictive [vertical calculation](Ernst-Bridge.html#vertical) already freezes the line locally on the fixed P1 orbit with the old data.

This yields three explicit choices. Require a horizontal history with compatible returns, retain the shear as a material comparison while separately enforcing the gravitational quotient, or change the quotient and recheck descent. No gravitational stress follows just by taking the area.


### Changing the initial plane cannot solve this problem

In fact, assume a four-plane carries the P1 signature of three positive and one negative direction under $B(X,Y)=\operatorname{tr}(XY)/2$ on traceless $J$-self-adjoint matrices. **No such plane is invariant under a nonzero returned shear.** This claim does not require the old translation fibers.

To see this let $N(Y)=[iE_{13},Y]$. It is skew for $B$, with $N^3=0$. Invariance under $\exp(hN)$ for any $h\ne0$ implies invariance under $N$ by the finite logarithm. The key sign follows from $Y_{31}$ being real,

$$
N^2Y=2Y_{31}E_{13},\qquad
B(NY,NY)=-B(Y,N^2Y)=-Y_{31}^2.
$$

The whole image in an invariant plane would be nonpositive. In signature $(3,1)$ it has dimension at most one, since projection onto the negative coordinate must be injective on it. But a skew operator on a nondegenerate plane has even rank, the rank of its alternating form. It would therefore vanish. Finally

$$
\ker N=\left\{\begin{pmatrix}a&z&b\\0&-2a&\bar z\\0&0&a\end{pmatrix}
\ \middle|\ a,b\in\mathbb R,\ z\in\mathbb C\right\},
\qquad B(Y,Y)=3a^2
$$

has rank one in its induced metric. This is impossible for a Lorentzian four-plane.

The sign matters. The traceless lift of the block in the next chapter is invariant and has split signature under $B$. On the literal two-by-two block, its own determinant is Lorentzian and invariant under the induced conjugation. These are different quadratic readings. A stationary re-selection of the plane, a compensating connection or a different extraction can evade the result. Merely choosing a more convenient initial P1 plane cannot.

### A local field solution that actually traverses a loop

A curve drawn in a target is not yet a solution. On a locally flat three-base with Cartesian coordinates $(s,t,l)$ use the complex harmonic field $z=1+\alpha s+i\beta t$. The letters $s,t$ here both denote spatial coordinates. Stay in a patch avoiding $z=0$. For the twist convention $\operatorname{curl}\omega=2\operatorname{Im}(\bar z\nabla z)$ one can take

$$
\omega=[-2\beta s-\alpha\beta(s^2+t^2)]\,dl .
$$

Its curl is $(-2\alpha\beta t,2\beta(1+\alpha s),0)$. Thus the field passes the local null-family equations with $F=|z|^{-2}$ and $\Phi=1/z$. A spatial rectangle has returned shear $2\alpha\beta$ times its signed coordinate area. It also satisfies $\operatorname{curl}\operatorname{curl}\omega=4\nabla x\times\nabla y$ with the chosen sign. This links the area density to the **derivative** of a twist in this example. It does not identify all internal brackets with gravity. There is no assertion of asymptotic flatness, regular horizons or compatibility with the original P1 translations here.

## 5. A rotating check with Kerr–Newman

Use geometrized units and write $x=r-m$, $y=a\cos\theta$, $w=x+iy$. Here $m$ is the Kerr–Newman mass, $q$ the signed electric charge, and $y$ is **not** the original dimensionless leaf coordinate. Fix the conjugation convention by

$$
\mathcal E=\frac{w-m}{w+m},\qquad \Phi=\frac{q}{w+m},\qquad
v=(w+m,q,(w-m)/2)^T .
$$

Then $N=v^\dagger Jv=x^2+y^2+q^2-m^2$ and $F=N/|w+m|^2$. Restrict to $F>0$. These conventions can be tested directly. With $d^2=m^2-q^2-a^2$, the common-denominator-free axisymmetric differential operator and gradient pairing are

$$
\begin{aligned}
\mathcal D f&=\partial_x[(x^2-d^2)f_x]+\partial_y[(a^2-y^2)f_y],\\
(f,g)&=(x^2-d^2)f_x g_x+(a^2-y^2)f_y g_y .
\end{aligned}
$$

Indeed $(w,w)=N$ and $\mathcal D w=2\bar w$. Both rational potentials satisfy $F\mathcal D f=(\mathcal E,f)+2\bar\Phi(\Phi,f)$. The script verifies both equations without a numerical metric fit. See the [stationary reduction](https://arxiv.org/abs/1205.6112) for the physical setting.

### The line phase and the rest of the frame

For $e=v/\sqrt N$ the induced line connection is $e^\dagger J\,de$. Since $c\mathcal A c=0$ in the fixed comparison frame, its expression and curvature are

$$
\begin{aligned}
a_{\mathrm{line}}&=\frac{i(x\,dy-y\,dx)}{N},\\
\boxed{\operatorname{tr}(c\mathcal F)=da_{\mathrm{line}}
=\frac{2i(q^2-m^2)}{N^2}\,dx\wedge dy.}
\end{aligned}
$$

This is the phase of a transported target line, not electromagnetic flux. At fixed source settings $dx\wedge dy=-a\sin\theta\,dr\wedge d\theta$. A static radial family therefore has no such spatial area. For $a\ne0$ the pullback is generally nonzero on the equator. This is a different test from the transverse Nijenhuis component in the earlier P1 chart.

The vector $v$ lies in the complex plane spanned by $(1,0,1/2)$ and $(m,q,-m/2)$, with Gram matrix $\operatorname{diag}(1,q^2-m^2)$. When nondegenerate its fixed orthogonal complement is parallel, and the line and its partner inside the plane receive opposite phases. When $q^2=m^2$ the plane degenerates. The phase vanishes but the whole transport need not become trivial.

For example let $q=m>0$. The fixed $J$-unitary change $(v_1,v_2,v_3)\mapsto(v_1,v_2-v_1,v_3+v_2-v_1/2)$ gives $(w+m,-w,0)$. Normalization therefore yields the null chart $z=-(w+m)/w$. The shear density of §4 on this chart is

$$
2\,d\operatorname{Re}z\wedge d\operatorname{Im}z
=\frac{2m^2}{|w|^4}\,dx\wedge dy .
$$

This can be nonzero when the line curvature is identically zero. A rotating field with $q^2=m^2$ has $m^2<a^2+q^2$ and is **outside the black-hole range**. It is a local mathematical control, not an extremal rotating black hole. A genuinely extremal rotating black hole has $m^2=a^2+q^2$, which leaves a nonzero coefficient $-2ia^2/N^2$ in the line curvature.

### Independent numerical check

Integrate the ambient matrix equation $dU=[dc,c]U$ around the positively oriented rectangle $2\le x\le2.7$, $0.03\le y\le0.28$. One may choose $a=0.4$. Compare the action on the initial normalized line with the exponential of minus the integrated scalar curvature above.

| $m$ | $q$ | Returned line angle, radians | Matrix distance from identity |
|---|---|---:|---:|
| 1 | 0.55 | 0.011449544 | 0.0739744 |
| 0.8 | 1.1 | −0.005647951 | 0.0159611 |
| 1 | 1 | 0 | 0.0275081 |

The matrix distance is the Frobenius norm in this fixed basis. Only the first row models a black-hole exterior at that spin. The independent line predictions agree within $6\times10^{-13}$ in this run. The [script](checks/transport_841.py) also tests 16 full- and half-current paths, with [captured output](checks/transport_841.txt).

## 6. A collective action that can see the return

There is a specific problem for a proposed action. In the null example the curvature is proportional to $E_{13}$, so every quadratic trace $\operatorname{tr}(\mathcal F_{ij}\mathcal F_{kl})$ vanishes. The same holds for traces of positive powers of the logarithm of a returned shear. Even an actual nonzero shear can have zero cost under that kind of invariant.

Suppose two or more surroundings retain transported axis comparisons. In the [balanced trial](Selecting-Pi.html#joint) hold their axes aligned and allow a single common shift $b$. If path $j$ produces shear $h_j$ with normalized weight $w_j$, the cost above the perfectly aligned baseline is

$$
\Delta F(b)=176\sum_j w_j(b-h_j)^2.
$$

Eliminating $b$ gives an exact result in this model,

$$
\boxed{b_*=\sum_j w_j h_j,\qquad
\Delta F_* =176\sum_{i<j}w_iw_j(h_i-h_j)^2.}
$$

Two paths differ by a closed comparison loop. In the commuting chart of §4 their difference is twice its signed area. Thus for two paths the residual is $704w_1w_2\mathcal S_{12}^2$. A single path can be absorbed with zero cost. A common shift of every path has no effect on the minimized value. The coefficient 176 belongs to specific records, not a universal coupling. Allowing the axes or gravity fibers to adjust changes the problem.

### When do several centrades select one real direction?

Here is a version with no preferred central observer. The following extension assumes a single commutative shear coordinate, positive comparison weights and straight comparison paths in the normalized $z$ chart. It tests the effect of several centrades before imposing any reference plane.

Put a complex potential $z_i$ at each node. For an edge from $i$ to $j$ the moving-frame transport gives $a_{ij}=\int_i^j(x\,dy-y\,dx)=\operatorname{Im}(\bar z_i z_j)$. Let $b_i$ denote the shear of the local reference. Use the trial action

$$
F=\kappa\sum_{i<j} w_iw_j(b_j-b_i-a_{ij})^2,\qquad
\sum_i w_i=1,\quad w_i>0,\quad\kappa>0 .
$$

A simultaneous change of the edge data by $s_j-s_i$ and of the references by $s_i$ leaves the comparison unchanged. On a tree every edge can be matched recursively. On a graph with cycles, exact matching requires and suffices that all signed cycle sums vanish. The Euler equation is a weighted graph Laplacian. Only relative values of the $b_i$ are constrained on a connected graph.

**An exact collective reduction.** For the complete graph with these product weights let $\mu=\sum_iw_i z_i$, $u_i=z_i-\mu$ and $\bar b=\sum_iw_i b_i$. The stationary solution and its cost are

$$
\begin{aligned}
b_i-\bar b&=\operatorname{Im}(\bar\mu z_i),\\
F_{\min}/\kappa&=\sum_{i<j} w_iw_j\operatorname{Im}(\bar u_i u_j)^2
=\boxed{\det\Sigma},\\
\Sigma&=\sum_i w_i
\begin{pmatrix}\operatorname{Re}u_i\\\operatorname{Im}u_i\end{pmatrix}
\begin{pmatrix}\operatorname{Re}u_i&\operatorname{Im}u_i\end{pmatrix}.
\end{aligned}
$$

Indeed the remaining edge discrepancies are $-\operatorname{Im}(\bar u_i u_j)$, with zero weighted sum at every vertex. They are orthogonal to every change of reference. The Hessian on variations is twice $\kappa$ times their weighted variance, positive away from the common shift. Expanding the two-by-two determinant gives precisely the sum of squared minors. Equivalently, by expanding the determinant of the augmented moment matrix of $(1,x_i,y_i)$,

$$
\det\Sigma=4\sum_{i<j<k}w_iw_jw_k\,\mathcal S_{ijk}^2 ,
$$

where $\mathcal S_{ijk}$ is the signed area of a triangle. The first irreducible cost involves three positions. One or two freely adjusted nodes leave no such cost. Three equally weighted nodes at $1,2,1+i$ give $F_{\min}/\kappa=1/27$. Moving the last to $1+i t$ gives $t^2/27$.

**What this buys for inward conditioning.** If the positions can also vary, the optimum at fixed positive total spread $\operatorname{tr}\Sigma$ has rank one whenever collinearity is admissible. It puts every potential on a common affine real line in the complex chart. The isotropic cloud maximizes the cost at fixed spread. For a noncollapsed collinear solution write $z_i=x_i+i\epsilon y_i$ in adapted coordinates. The exact excess is

$$
\kappa\epsilon^2\operatorname{Var}_w(x)
\min_{\alpha,\beta}\sum_iw_i(y_i-\alpha-\beta x_i)^2 .
$$

A common translation and tilt are free. The other $n-2$ transverse combinations are stiff. The model explains why several comparisons can suppress independent ortho excursions and still leave the common orientation undetermined. Without a restriction on spread it also allows collapse. Fixed data only determine the cost, and stationarity alone need not imply minimality.

This produces collective flattening of **one complex potential**. It neither picks an absolute phase nor constructs a shared real structure on all the cubic variables. A curved one-dimensional potential path can pass the differential test and fail the straight-edge triangle test. The physical prescription for the paths matters. The date, scale and weight of the calibration are external to this argument. The common offset remains free, as required if one spotlight has no selection action of its own.

### From comparison loops to a field term

For finite patches this is a possible contribution to a selection functional. An infinitesimal version requires a density and a rule for how loop area is normalized. For example in a positive spatial orbit metric $h$ take $f=2dx\wedge dy$ with coordinates $x,y$ of the null chart. A trial extra cost is $\kappa\int\sqrt h\, f_{ij}f^{ij}/4$. The integrand before the volume factor is $2\kappa(|\nabla x|^2|\nabla y|^2-(\nabla x\cdot\nabla y)^2)$. Its zero set is rank at most one. Under compactly supported variations the extra scalar equations alone are $\nabla_i(f^{ij}\partial_j y)=0$ and $\nabla_i(f^{ij}\partial_j x)=0$. They hold for the affine field of §4, even though the metric derivative is generally nonzero. Varying the positive cost with respect to $h^{ij}$ gives

$$
\frac{2}{\sqrt h}\frac{\delta F_{\mathrm{extra}}}{\delta h^{ij}}
=\kappa\left(f_{ik} f_j{}^k-\tfrac14 h_{ij}f_{kl}f^{kl}\right).
$$

This is a three-dimensional response. It would change the original orbit-metric equation if included in the action. A normalized chart, the physical comparison frames and a coupling are extra inputs. A mere gauge reorientation cannot supply a physical observation. A genuine matter test requires a fixed or transported reference. In particular no new four-dimensional Maxwell source, inertial mass or value of $G$ has followed.

**Next test.** Transport the same calibrated material pairs around two paths with equal endpoints, first with adapting fibers and then with a fixed quotient. Compare the predicted residual with the metric variation after enforcing all descent constraints. Failure of one set of fibers is a real restriction on which versions of the proposal can be realized.

[Continue to spin, lanes and the ordinary quotient](Lane-Descent.html) · [The older selection experiment](Selecting-Pi.html)
