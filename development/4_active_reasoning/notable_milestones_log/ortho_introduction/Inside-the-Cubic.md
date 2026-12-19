# What the cubic remembers

**Cubic foundation v0.9.** An optional [bounded mode test](Common-Geometry.html#cubic) links the nonlinear difference of cubic readings to the surviving length of a phase circle.

**Entry 841.** Follow the [phase of a block](Cubic-Transport.html#lift) to see the distinction between the twofold sign and the threefold center.

*Projective Gravity · Continuation of Entries 785 and 787 · 18 December 2026*

**Canonical local object.** For each P1 spotlight take the symmetric cubic $C_\lambda$ with $C_\lambda(v,v,v)=\det L_\lambda(v)$. Its matrix coframe $L_\lambda$ is the working representation. The normalized cubic recovers the metric, and its extra orientation data allow comparisons beyond the interval. Law I and the conditional gravity action remain unchanged. The frame chosen by the centrades, global transport and the physical interpretation of the comparison channels are open.

[Matter, Law I and the gravity extraction](Matter-and-Gravity.html) · [Where the two modes live inside L](#weight) · [Test the source reflection](#does-the-source-reflection-preserve-the-cubic)

One infinitesimal displacement becomes a matrix $L(v)$. Squaring it measures an interval. Cubing it also compares the directions carried by two different groups of components. [Try holding the interval fixed while turning one of them](#matrix-lab).

Suppose I give you the cubic on each tangent space and delete the metric from the file. Can you get the metric back? **Yes, including the scale in the stated normalization.** Suppose I give you the metric and delete the cubic. Now there are twenty continuous choices left at each point within this family.

The [three-line construction](#loop) gives a second way to see this extra information. Keep all three pair readings equal. The cubic still detects a loop angle. Two trial combinations give the old mass formula with that angle divided by three, and only one matches the sign of the earlier electron channel. The [fourth and fifth reference tests](#four) constrain how broadly such a loop can be shared.

The difference becomes concrete on the cubic's most singular directions. They form a three-sphere of rays. Two ways of normalizing those very same rays give the round sphere and the complementary hyperboloid. The relation between their radii is a tangent.

[Turn one direction inside L](#matrix-lab) · [Try the loop phase](#loop-lab) · [Turn the spindle triad](#spin-lab) · [Recover the interval](#recovery) · [Try the two charts](#chart-lab) · [Compare antipodes](#antipodes) · [Test the lepton phase](#mass)

**Collective extension** · [The signed plane trace](Ernst-Bridge.html#trace) reads an Ernst point from the product. [Mass in the radial entry](Projective-Sources.html#mass) gives a many-source comparison in the ordinary row.

## 1. Inside the matrix L

Use $v$ for a real tangent vector in the eight-dimensional P1 spotlight. The [matrix frame](Cubic-785-787.html#frame) is a real-linear isomorphism $v\mapsto X=L(v)$ onto traceless three-by-three matrices satisfying $X^\dagger J=JX$. The Hermitian form $J$ has two positive directions and one negative direction. In these formulas $Q$ denotes an interval, independent of how electric charge is denoted elsewhere.

$$
\boxed{\frac13\operatorname{tr}(uI+X)^3
=u^3+2uQ(v)+D(v)}
$$

$$
Q(v)=\tfrac12\operatorname{tr}X^2=v^TGv,\qquad
D(v)=\tfrac13\operatorname{tr}X^3=\det X,\qquad G=\mathbb G_\lambda .
$$

The matrix argument $uI$ keeps track of the trace. The cubic we will keep is only $D$, evaluated at $u=0$. This rules out the easy shortcut of differentiating the displayed parent in $u$. The base point is held fixed throughout the algebra.

The compact relative of this construction is the eight-variable [Cartan cubic](https://mathworld.wolfram.com/CartanCubic.html) on traceless Hermitian matrices. Here self-adjointness uses an indefinite form, which gives the actual $(4,4)$ signature. The relation between trace-free cubics, quadratic forms and Jordan algebras has a substantial mathematical literature, including [Tkachev, §§3–4](https://arxiv.org/abs/1211.7223). The application to P1 starts with a chosen calibration. No priority claim about these algebraic identities is needed.

### What is the matrix doing?

Pick a point $x$ and draw one infinitesimal arrow $v$ there. The object $L_x$ is a **matrix-valued coframe**. In coordinates it has eight matrix coefficients,

$$
L=\sum_{\mu=1}^8 L_\mu(x)\,dx^\mu,\qquad L_x(v)=\sum_{\mu=1}^8v^\mu L_\mu(x).
$$

The $L_\mu$ form a real basis of the allowed matrices. One arrow produces one matrix. Two arrows can be added before or after this conversion. To see the two different spaces at work, let the resulting matrix act on a column $Z$ with three complex components. The column belongs to an auxiliary comparison space. The arrow belongs to the eight-real-dimensional tangent space. Neither the column nor the matrix is a list of three spacetime coordinates.

The comparison space has the Hermitian pairing $Z^\dagger J W$. Self-adjointness means that moving $X$ from one side of this pairing to the other gives the same answer. Because the pairing has a negative direction, a self-adjoint matrix here can have nonreal eigenvalues. The trace constraint removes the overall identity part, leaving the relative changes among channels. It is the reason the parent polynomial has no $u^2$ term.

### How to assemble one from the actual metric

Here is the complete entry rule. Start in the chart with $U>0$. Use $J$ with ones on its anti-diagonal and zeros elsewhere. Write

$$
X=\begin{pmatrix}
 a+ib&z&d\\ w&-2a&\bar z\\ f&\bar w&a-ib
\end{pmatrix},
\qquad
\begin{aligned}
 a&=p/\sqrt3,&b&=q,\\
 d&=m+n,& f&=m-n,\\
 w&=\kappa+i\tilde\kappa,& z&=\rho-i\tilde\rho.
\end{aligned}
$$

These are four real entries and two complex ones, with repetitions required by $J$. Here $a$ is a matrix coefficient distinct from Kerr spin. Every entry on the right is a real one-form evaluated on the same arrow. The two clock and radial pairs are $(\kappa,\rho)$ and $(\tilde\kappa,\tilde\rho)$. The transverse pairs are $(p,m)$ and $(q,n)$.

For reproducibility, in the dimensionless advanced chart let $s=\sin^2\sigma$, $t=\sin^2\alpha$, $h=\sinh^2 y$, $j=\sinh^2\eta$, $S=s+h$, $T=t+j$, $U=j-h$. Use $S,T>0$. Put

$$
\begin{aligned}
 k&=d\tau+h\,d\varphi,&\tilde k&=d\tilde\tau+j\,d\tilde\varphi,\\
 B_\lambda&=s+t-2st-(2\lambda-1)\sin(2\alpha)P(\sigma),\\
 \kappa&=k/\sqrt S,&\tilde\kappa&=\tilde k/\sqrt T,\\
 \rho&=\sqrt S\,d\sigma-(B_\lambda+j)\kappa/2,&
 \tilde\rho&=\sqrt T\,d\alpha-(B_\lambda+h)\tilde\kappa/2,\\
 p&=\sqrt{S/U}\,dy,&m&=\sqrt{SU}(d\varphi-k/S),\\
 q&=\sqrt{T/U}\,d\eta,&n&=\sqrt{TU}(d\tilde\varphi-\tilde k/T).
\end{aligned}
$$

The analytic P1 choice is $P(\sigma)=\sin\sigma\cos2\sigma$. In the opposite chamber use the [row exchange](Doubled-Leaf-Metric.html#line). Multiplying by the common length $\ell$ restores the physical coframe. Notice how the localization weight changes the two radial readings before the matrix is squared. That is where the interacting metric enters.

Each diagonal element of $X^2$ sums two-step paths that return to their starting index. The trace sums over starting indices. A pair of distinct indices occurs twice, so dividing by two counts it once. Directly,

$$
\begin{aligned}
\tfrac12\operatorname{tr} X^2
&=3a^2-b^2+df+2\operatorname{Re}(zw)\\
&=p^2+m^2-q^2-n^2+2\kappa\rho+2\tilde\kappa\tilde\rho.
\end{aligned}
$$

This is the factored P1 line element. To recover every cross term between two vectors, evaluate it on their sum and subtract their separate values. This gives $G_{\mu\nu}=\tfrac12\operatorname{tr}(L_\mu L_\nu)$. The equality with P1 comes from the calibration. The matrix identity alone cannot predict the radial profile.

### Where the three dimensions really enter

The trace of $X^3$ counts closed three-step products, including repeated indices. The determinant is the multiplier on the top exterior power of the auxiliary space,

$$
(XZ_1)\wedge(XZ_2)\wedge(XZ_3)=(\det X)\, Z_1\wedge Z_2\wedge Z_3 .
$$

So the dimensional intuition is precise. Three slots fill the **complex comparison space**. The real volume factor on that underlying six-real-dimensional space would be $|\det X|^2$. The spacetime volume involves the eight-dimensional metric instead.

For three eigenvalues $r_1,r_2,r_3$, the difference between the sum of their cubes and three times their product factors as

$$
(r_1+r_2+r_3)(r_1^2+r_2^2+r_3^2-r_1r_2-r_2r_3-r_3r_1).
$$

The first factor vanishes. This proof counts roots with multiplicity and works even when eigenvectors fail to span. In two channels the analogous traceless determinant is $-\tfrac12\operatorname{tr} X^2$. In four channels trace zero alone leaves an extra term, $\det X=(\operatorname{tr} X^2)^2/8-\operatorname{tr} X^4/4$. Three is special here. The exact two polynomials for our three channels are

$$
\boxed{\det(uI+X)=u^3-uQ+D,\qquad \tfrac13\operatorname{tr}(uI+X)^3=u^3+2uQ+D.}
$$

They agree at $u=0$. The first locates a lost channel when the determinant vanishes. Differentiating the second with respect to the whole matrix gives the square under the trace pairing. The quadratic and cubic coefficients also give $X^3=QX+DI$. This fixes the recurrence for higher powers. Even knowing both coefficients for a **single** arrow need not determine its matrix.

### What extra information does the cubic see?

Choose the positive axes $(e_1+e_3)/\sqrt2,e_2$ and negative axis $(e_1-e_3)/\sqrt2$. This diagonalizes $J$ and leaves the trace and determinant unchanged. In the new basis the very same matrix is

$$
X=\begin{pmatrix}
\tau_0 I_2+\mathbf r\cdot\boldsymbol\sigma & c\\
-c^\dagger&-2\tau_0
\end{pmatrix},
\qquad
\mathbf r\cdot\boldsymbol\sigma=
\begin{pmatrix}r_3&r_1-ir_2\\r_1+ir_2&-r_3\end{pmatrix}.
$$

Here $\tau_0=(m-a)/2$, $r_3=(3a+m)/2$, $r_1-ir_2=(z+\bar w)/\sqrt2$ and $c=(ib-n,(w-\bar z)/\sqrt2)^T$. The four positive components are a scalar and a real three-vector. The four negative components are a complex pair. The labels refer to the trace metric in this basis. The transformation mixes the earlier P1 readings.

Set $R^2=c^\dagger c$ and $\mathbf b=c^\dagger\boldsymbol\sigma c$. In components $\mathbf b=(2\operatorname{Re}\bar c_1c_2,2\operatorname{Im}\bar c_1c_2,|c_1|^2-|c_2|^2)$, with $|\mathbf b|=R^2$. Expanding the two invariants gives

$$
\begin{aligned}
Q&=3\tau_0^2+|\mathbf r|^2-R^2,\\
D&=-2\tau_0^3+2\tau_0|\mathbf r|^2+\tau_0R^2-\mathbf r\cdot\mathbf b .
\end{aligned}
$$

The last term is the key. One side carries a vector directly. The other supplies a vector by squaring a spinor. The cubic can compare their orientations. In particular for $\tau_0=0$, $\mathbf r=(0,0,1)$ and $c=R(\cos(\vartheta/2),\sin(\vartheta/2))^T$ one has $Q=1-R^2$ and $D=-R^2\cos\vartheta$.

<!--MATRIX_LAB-->

The singular sphere in §4 will give a special case with $\tau_0=1/2$, $R=1$ and $\mathbf r=\mathbf b/2$. The two directions then agree exactly. Elsewhere they can differ. A change of the common phase of $c$ leaves both invariants of this one matrix fixed. To read that phase requires a comparison to another direction or a reference.

### What would it mean to make this fundamental?

Two arrows now admit a symmetric multiplication. Use the matrix product in both orders and retain its traceless part,

$$
L(v\star w)=\tfrac12(XY+YX)-\tfrac23G(v,w)I,\qquad X=L(v),\quad Y=L(w).
$$

Let $C$ be the symmetric polarization with $C(v,v,v)=D(v)$. Taking a trace against $L(z)$ gives

$$
\boxed{G(v\star w,z)=\tfrac32 C(v,w,z).}
$$

Consequently, once the metric is recovered in §2, the cubic itself specifies this product. Adding the scalar slot back gives the full symmetrized matrix product, also called a Jordan product. One can formulate a local comparison law without making the names of the three matrix axes physical. A simultaneous change $X\mapsto UXU^{-1}$ with $U^\dagger JU=J$ preserves all these products. By contrast, changing the calibration while preserving only the trace metric can change the cubic.

In the present construction one starts with the P1 metric and chooses an extra calibration. The stronger hypothesis would start with this algebra of local comparisons and recover distances from it. Step 2 could supply such local comparisons. Step 3 would need a rule for comparing them across centrades and for selecting the weight. The coframe alone specifies neither a connection nor an action determining its evolution. The block comparison is a candidate for what to measure. It gives no physical identification of the auxiliary three channels with lepton species by itself.

## 2. Recovering the full interval from the cubic alone

Take the matrix of second derivatives **in the tangent variables**,

$$
H_D(v)_{ij}=\frac{\partial^2D(v)}{\partial v^i\partial v^j}.
$$

These derivatives compare directions at one event. They involve no derivatives along spacetime and measure no spacetime curvature. Each entry is linear in $v$. The determinant is a polynomial of degree eight. In this family its entire factorization is

$$
\boxed{\det H_D(v)=-\frac{1024}{3}\det(G)\,Q(v)\,D(v)^2.}
$$

The degrees account for every factor, $8=2+3+3$. One can read the null cone from the remaining quadratic factor. One can also get the normalization.

1. Divide the polynomial $-3\det H_D/1024$ by $D^2$. Call the quotient $v^TPv$.
2. Form the symmetric coefficient matrix $P$ by taking half the Hessian of the quotient.
3. Since $P=(\det G)G$ in eight dimensions, $\det P=(\det G)^9$. Thus

$$
\boxed{G=\frac{P}{\sqrt[9]{\det P}}.}
$$

Use the real ninth root. Polynomial division works on the coefficients even where $D(v)=0$. Substituting a vector where both numerator and denominator vanish would lose the information. The intermediate determinant is a density, and its extra coordinate factor cancels in the final ratio. For arbitrary cubics there need not be an exact division or a nondegenerate quotient. This is a test for the proposed class, not a classification of all cubics.

### Why the factorization works

Polarize $Q$ as $g(Y,Z)=\tfrac12\operatorname{tr}(YZ)$. Write $[M]_0=M-\operatorname{tr}(M)I/3$. Raising one Hessian index with $g$ gives the operator

$$
A_X(Y)=2[XY+YX]_0 .
$$

Indeed $g(A_XY,Z)=\operatorname{tr}(X(YZ+ZY))$. To evaluate its determinant, complexify and diagonalize a generic $X$ with eigenvalues $x_1+x_2+x_3=0$. The two off-diagonal entries connecting slots $i,j$ each acquire $2(x_i+x_j)=-2x_k$. The six directions contribute $64 D^2$.

On the diagonal trace-free plane use $Y=\operatorname{diag}(p,q,-p-q)$. The matrix is

$$
\frac43\begin{pmatrix}
2x_1+x_3&x_3-x_2\\
x_3-x_1&2x_2+x_3
\end{pmatrix},
\qquad \det=-\frac{16}3 Q .
$$

Multiplying gives $\det A_X=-1024QD^2/3$. Lower the first index to obtain the boxed formula. Both sides are polynomial, so the identity reaches the repeated-root and nondiagonalizable cases too. Complexification is only a proof device. The check in the collection also works directly in the eight real variables.

### What a conformal change looks like upstairs

Multiplying the cubic by a real nonzero factor $c$ multiplies $P$ by $c^6$ and $G$ by $|c|^{2/3}$. Consequently

$$
D\mapsto\Omega^3D\quad\Longrightarrow\quad G\mapsto\Omega^2G,\qquad \Omega>0.
$$

If the absolute normalization of the cubic is absent, the metric scale also remains free. A physical frame of length $\ell$ would give the pair $\ell^3D,\ell^2G$. The sign of $D$ is invisible to the metric. A nonconstant rescaling is a pointwise algebraic result only. Derivative terms reappear in a curvature equation.

## 3. How much orientation does a metric forget?

An arbitrary eight-dimensional frame has 64 real parameters. To count the ones that actually move $D$, vary the frame by $I+sA$ and record the coefficients of

$$
\delta_A D(v)=dD_v(Av).
$$

This is a linear problem with 64 inputs and 120 cubic coefficients. Carrying it out over the rationals in the P1 matrix frame gives rank **56**. The eight-dimensional kernel includes the infinitesimal conjugations by $SU(2,1)$ and these fill it. Restricting to $A^TG+GA=0$ gives 28 inputs, of which **20** move the cubic. This agrees with the independent count

$$
\boxed{56=36+20.}
$$

| Quantity at a point | Continuous parameters |
|---|---:|
| Symmetric metric of fixed split signature | 36 |
| Additional cubic choices with that metric held fixed | 20 |
| Cubics in this change-of-frame family | 56 |
| Arbitrary symmetric cubic in eight variables | 120 |

This is a possible precise meaning for *orientation capacity*. It counts a local family of compatible tensors. No count of propagating particles or spacetime dimensions follows. Some choices would be operationally indistinguishable if every measuring standard were carried along.

**A variational consequence.** Any action whose entire dependence on the cubic factors through $G(D)$ is constant under smooth changes of cubic orientation that leave $G$ pointwise fixed. This remains true for derivatives of the unchanged metric. A field measuring a relative orientation, a transport law or a constraint connecting neighboring frames would have to distinguish those choices. The earlier [curvature test](Cubic-785-787.html#transport) independently rules out making a nonzero cubic Levi-Civita parallel throughout the tested P1 neighborhood.

This gives a clean separation for the two steps. Step 2 may offer many calibrations of the same metric. In Step 3 even a perfect fit to all purely metric observations could still leave those calibrations tied. The [joint stationary cost](Modes-and-Centrades.html#one-stationary-comparison-for-the-dual-modes) can discriminate them only if the records used in it depend on them.

## 4. The cubic singles out a three-sphere of directions

Ask for a nonzero direction in which **every first-order change of the cubic vanishes**. The answer is much smaller than the surface $D=0$.

$$
dD_X[Y]=\operatorname{tr}(X^2Y),\qquad
dD_X=0\Longleftrightarrow X^2=\tfrac13\operatorname{tr}(X^2)I.
$$

If this scalar were nonzero, $X$ would be diagonalizable over the complex numbers with eigenvalues drawn from a pair $\pm c$. Three such numbers cannot sum to zero. Thus $X^2=0$. Its image lies in its kernel, so a nonzero solution has rank one. The converse follows immediately.

Take $J=\operatorname{diag}(1,1,-1)$ by a constant basis change. Every rank-one self-adjoint solution has the form

$$
X=sZZ^\dagger J,\qquad s\in\mathbb R\setminus\{0\},\qquad Z^\dagger J Z=0 .
$$

One can also see the alignment directly in the block variables of §1. The lower diagonal entry of $X^2=0$ gives $R^2=4\tau_0^2$. Its upper block requires $(\tau_0 I+\mathbf r\cdot\boldsymbol\sigma)^2=cc^\dagger$. Equating the traceless parts gives $4\tau_0\mathbf r=\mathbf b$. For $\tau_0=0$ the only solution is zero. Otherwise rescale to $\tau_0=1/2$. The norm of $c$ is then one and the vector $\mathbf r$ must be precisely $\mathbf b/2$. The remaining block equation follows because $(\mathbf b\cdot\boldsymbol\sigma)c=c$ for a unit spinor. The singularity condition locks the two directions together.

In the rank-one formula the null condition gives both zero trace and square zero. Multiplying $Z$ by any nonzero complex number only rescales $X$ by a positive factor. After quotienting by all nonzero real multiples of $X$, the directions are the complex null lines of $\mathbb C^{2,1}$. With only positive rescalings there would be two copies distinguished by the sign of $s$.

The third coordinate of a nonzero null vector cannot vanish, so choose $Z=(\xi_1,\xi_2,1)^T$. Then

$$
\boxed{|\xi_1|^2+|\xi_2|^2=1.}
$$

That is a three-sphere inside the six-dimensional space of projective metric-null directions. This identification with the boundary of complex hyperbolic two-space is standard [complex hyperbolic geometry](https://www.icts.res.in/sites/default/files/NCHG.pdf). What matters here is the way it appears from the singular directions of the P1 cubic.

**Where it lives.** There is a sphere of directions at each base point. Calling this sphere the physical representation leaf would require a rule relating different points and choosing a reference. We can already recover both frozen section formulas on this sphere.

### An independent check from the cubic gradient

For the reconstructed bilinear form,

$$
\nabla_gD=2[X^2]_0,\qquad
g(\nabla_gD,\nabla_gD)=\tfrac43 Q^2,\qquad
\operatorname{tr}(G^{-1}H_D)=0.
$$

Use $\operatorname{tr}X^4=2Q^2$ for the middle identity. A metric-null direction therefore has a null or zero cubic gradient. Only the zero-gradient case gives the sphere above. For example $X=\operatorname{diag}(1,-1,0)$ has zero determinant and nonzero gradient. In the null-pair frame a strictly upper triangular matrix with both nearest off-diagonal entries equal to one has $Q=D=0$ and $X^2\ne0$. The distinctions survive even on the metric null cone.

## 5. Two frozen backgrounds from the same null line

On the overlap $\xi_1\ne0$, set the **first** homogeneous coordinate to one instead. The same ray is now

$$
(1,w,v_0),\qquad w=\xi_2/\xi_1,\qquad v_0=1/\xi_1,\qquad
\boxed{|v_0|^2-|w|^2=1.}
$$

The patch misses the circle $\xi_1=0$. It is the three-dimensional anti-de Sitter hyperboloid before any unwrapping of its time circle. The choice of a negative reference line gave the sphere chart. Choosing a positive reference line gives the hyperboloid chart. One group element preserving $J$ cannot interchange lines of opposite sign. These are two normalization rules.

Write

$$
\xi_1=\cos\chi\,e^{i\alpha},\qquad
\xi_2=\sin\chi\,e^{i\beta},\qquad
w=\sinh\rho\,e^{i\Phi},\qquad
v_0=\cosh\rho\,e^{i\gamma}.
$$

Here the angles are chart variables on the singular sphere, independent of the physical source angles in the P1 metric. Then

$$
\boxed{\sinh\rho=\tan\chi,\qquad
\cosh\rho=\sec\chi,\qquad
\gamma=-\alpha,\quad\Phi=\beta-\alpha.}
$$

The tangent measures how one complex component grows relative to the other as the denominator shrinks. It is a projective radius about a reference *circle*. It has the same tangent law as the [gnomonic lane displacement](Celestial-767.html#lanes). Identifying the two angles would need a map from this sphere to the chosen lane experiment.

<!--CHART_BRIDGE-->

### Where the metrics come from

On the two normalized representatives, restrict the ambient Hermitian form to their differentials. This gives

$$
\begin{aligned}
g_S&=|d\xi_1|^2+|d\xi_2|^2
=d\chi^2+\cos^2\chi\,d\alpha^2+\sin^2\chi\,d\beta^2,\\
g_A&=|dw|^2-|dv_0|^2
=d\rho^2+\sinh^2\rho\,d\Phi^2-\cosh^2\rho\,d\gamma^2.
\end{aligned}
$$

The same underlying ray has supplied precisely the two section geometries used by the [earlier selection](Walkthrough.html#ortho). The normalization is crucial. Restricting the eight-dimensional metric itself to $X(\xi)=ZZ^\dagger J$ gives a **degenerate** form,

$$
\tfrac12\operatorname{tr}(dX)^2=-\eta^2,\qquad
\eta=\operatorname{Im}(\xi^\dagger d\xi)
=\cos^2\chi\,d\alpha+\sin^2\chi\,d\beta.
$$

Indeed $Z^\dagger JdZ$ is purely imaginary and $Z^\dagger JZ=0$. The rank-one form detects the common phase. The complementary normalization gives $\operatorname{Im}(\bar w\,dw-\bar v_0\,dv_0)=\sec^2\chi\,\eta$. They agree on the same two-plane distribution $\ker\eta$. It is a contact plane field, with $\eta\wedge d\eta$ nonzero in regular coordinates. The full round and Lorentzian metrics use the chosen lifts.

Direct substitution also gives the useful three-dimensional comparison

$$
g_A=\sec^2\chi\,(g_S-2\,d\alpha\,\eta)
$$

with symmetric products. A scalar factor alone cannot change the three-dimensional signature.

## 6. A local quarter-turn between the four-dimensional backgrounds

Restore the independent fourth parameter of the frozen construction. In unit-radius conventions the two products are

$$
g_{\mathrm{ord}}=-dT^2+g_S,\qquad
g_{\mathrm{ortho}}=dU^2+g_A .
$$

The ordinary time $T$ and the extra ortho space coordinate $U$ are additional background readings. In particular $T$ is not the trace variable $u$ in §1. Using $d\rho=\sec\chi\,d\chi$,

$$
g_{\mathrm{ortho}}=\sec^2\chi\left[
-d\gamma^2+d\chi^2+\cos^2\chi\,dU^2+\sin^2\chi\,d\Phi^2
\right].
$$

This shows precisely where a conformal comparison becomes available. After the radial change, the metric inside the brackets has the ordinary functional form, evaluated on the variables $(\gamma,U,\Phi)$.

**Keep the same ray** and choose the simple additional identification $U=T$. In the order “time, first spatial angle, second spatial angle” the change of readings is

$$
\boxed{\mathcal R:(T,\alpha,\beta)\longmapsto(-\alpha,T,\beta-\alpha).}
$$

The last entry is required by the complex ratio. The second entry is a choice about the extra parameter. On local unwrapped coordinates, put $\psi=\beta-(T+\alpha)/2$. The transformation becomes

$$
(T,\alpha,\psi)\longmapsto(-\alpha,T,\psi).
$$

It is exactly a quarter-turn in these coordinate labels. Its square reverses $T,\alpha$ at fixed $\psi$, and its fourth power is the identity. One can check the four successive readings in the chart experiment. A change of scale in $U$ without a compensating convention need not have order four.

The precise metric statement, with $F$ the same-ray map including $U=T$ and $\rho=\operatorname{arsinh}(\tan\chi)$, is

$$
F^*g_{\mathrm{ortho}}=\sec^2\chi\,\mathcal R^*g_{\mathrm{ord}}.
$$

There are two operations. Redesignating the clock and angular labels supplies the pullback by $\mathcal R$. The remaining factor is conformal. In particular $F$ alone is generally **not** a conformal map of the fixed ordinary coordinates. An ordinary pure clock displacement becomes spacelike under $F$. These identities concern the frozen products. They establish no isometry of the interacting eight-dimensional metric and no four-step physical time evolution. The time line and a periodic angle also have different global identifications. The quarter-turn statement uses the common local coordinate cover.

### Is there a candidate for the fourth parameter on the cone itself?

Before taking projective directions, keep one sign of the real scale of a rank-one matrix. A positive scale $r$ gives a candidate $s=\log r$. For a chart with fixed coordinate of sign $\epsilon=\pm1$, write $W$ for the other two complex components and $K$ for the complementary Hermitian form. Then $W^\dagger K W=-\epsilon$. The differential of the scaled coordinates gives

$$
r^{-2}\,d(rW)^\dagger K\,d(rW)=dW^\dagger K\,dW-\epsilon\,ds^2 .
$$

The desired fourth direction has sign $+\epsilon$. The radial sign would have to reverse. Moreover if $X=rZZ^\dagger J$ in the sphere chart, setting the first coordinate to one changes this scale to $r'=r\cos^2\chi$. Hence $s'=s+2\log\cos\chi$, not $s'=s$. The raw scale has the right dimension but fails both simple tests. This is why the explicit quarter-turn above uses a separate clock convention.

## 7. Which identification gives the antipode?

Three quotients in this construction discard very different amounts of information.

| Operation | What remains |
|---|---|
| Identify nonzero real multiples of a singular matrix | The entire three-sphere of complex null lines |
| On that sphere identify $\xi$ with $-\xi$ | The projective three-space of the ordinary Law I background |
| Discard every common phase of $\xi$ | The two-sphere of complex rank-one projectors |

In particular the sign of the homogeneous vector $Z$ has already disappeared in $ZZ^\dagger J$. The sphere antipode is still available. It reverses the first two entries **relative to the third**.

For a fixed reference line $o$ of nonzero norm define $P_o=o(o^\dagger J)/(o^\dagger Jo)$. The linear involution $2P_o-I$ preserves $J$. It fixes the chosen coordinate and reverses its complement. For the two orthogonal reference axes used above the involutions are

$$
A_3=\operatorname{diag}(-1,-1,1),\qquad
A_1=\operatorname{diag}(1,-1,-1).
$$

The former sends $\xi\to-\xi$. In the hyperboloid chart it sends $(w,v_0)\to(w,-v_0)$. The latter is the hyperboloid antipode, sending $(w,v_0)\to(-w,-v_0)$, and acts by $(\xi_1,\xi_2)\to(-\xi_1,\xi_2)$ on the ordinary sphere. They commute and generate four elements with product $A_2=\operatorname{diag}(-1,1,-1)$. On the sphere $A_1$ has a fixed circle, which the hyperboloid chart excludes. Only $A_3$ acts freely everywhere on the ordinary sphere among the three nonidentity elements.

**The reference now constructs the involution.** Requiring gravity to identify its partners is still Law I. Pointwise projectivization alone did not impose that quotient. Nor is $A_3$ the square of the coordinate quarter-turn in §6.

### A circle of comparisons at one projector

Let $\xi_1$ and $\xi_2$ vary by a common phase. This Hopf circle stays at one projector $P=\xi\xi^\dagger$. Its tangent is $i\xi$, the quarter-turn of the real four-vector within its two oriented coordinate planes. With the matching choices of plane orientation it gives the $Jn$ used by the older [complex-sphere selection](Walkthrough.html#sphere). The half-turn on that circle gives the ordinary antipode. Retaining only $P$ would erase a whole circle, much more than Law I asks for.

## 8. A geometric source of the three-to-one ratio

In the negative-reference chart expand the normalized rank-one matrix,

$$
X(\xi)=
\underbrace{\begin{pmatrix} I_2/2&0\\0&-1\end{pmatrix}}_{Y_0}
+\underbrace{\begin{pmatrix} P-I_2/2&0\\0&0\end{pmatrix}}_{T_\xi}
+\underbrace{\begin{pmatrix} 0&-\xi\\ \xi^\dagger&0\end{pmatrix}}_{O_\xi}.
$$

The three terms are mutually orthogonal for the trace metric. Since $P^2=P$ and $\operatorname{tr}P=1$, at **every** $\xi$,

$$
\boxed{Q(Y_0)=\frac34,\qquad Q(T_\xi)=\frac14,\qquad Q(O_\xi)=-1.}
$$

The total vanishes as required. Law I's ordinary antipode fixes the first two terms and reverses the third. In this reading the unit-length positive part is paired with a unit-length negative part. The former keeps a fixed singlet component and a varying traceless component on the two-sphere, while the latter keeps the full spinor. This is a constrained subset of [the paired null directions](Celestial-767.html#lanes). The two matrix blocks here need not coincide with the earlier observer's two chosen four-frames.

The negative of $Y_0$ is exactly the hypercharge generator used by the [three-channel trace proposal](Cubic-785-787.html#coherence), and $T_\xi$ is a rotated weak generator. Under a shared compact trace normalization this gives $g'^{-2}:g^{-2}=3:1$ and $\sin^2\theta_W=1/4$ at that boundary. The number is now visible in the decomposition of each singular direction. This is a geometric restatement of the same normalization. It supplies no independent measurement or renormalization argument.

There is a useful representation test. Under $\operatorname{diag}(U,(\det U)^{-1})$ in the stabilizer of the negative line, the normalized spinor transforms as $\xi\mapsto(\det U)U\xi$. The extra factor disappears in $P\mapsto UPU^\dagger$. Consequently the **projector** has the appropriate covariance for the [line-record calculation](Line-Records.html#phase). The spinor itself carries the extra determinant phase, so a direct identification with the Higgs doublet would still have the wrong hypercharge.

## 9. Can the cubic pick the lepton phase by itself?

On the [ordinary screen](Cubic-785-787.html#spectrum), use the previously chosen mass normalization $Q=3/2$ and $Y=I+X$. Its three eigenvalues are

$$
x_j=1+\sqrt2\cos(\delta+2\pi j/3),\qquad
D=\frac{\cos3\delta}{\sqrt2},\qquad
\det Y=D-\frac12 .
$$

For $0<\delta<\pi/12$ the $x_j$ are positive and distinct. The leading parent is $1+2Q+D$, so its derivative in $\delta$ has a fixed sign there. Could the finite-gap correction change that conclusion while keeping the same gradient interpretation?

### Test the exact corrected gradient

Use the exact dimensionless light-mass function from [the two different binary factors](Records-and-Masses.html#test),

$$
f_\varepsilon(x)=\frac{x^2}{h_\varepsilon(x)},\qquad
h_\varepsilon(x)=\tfrac12\left[\sqrt{1+\varepsilon(1+x)^2}
+\sqrt{1+\varepsilon(1+2x-x^2)}\right].
$$

Here $\varepsilon$ is the squared coupling-to-gap ratio. Choose a primitive $p_\varepsilon'=f_\varepsilon$. The trace potential $\mathcal P_\varepsilon=\sum_j p_\varepsilon(x_j)$ now has the corrected masses as its eigenvalue gradient, up to an overall scale. It reduces to the original trace cubic at zero correction. This is one specified question about an extremum of this potential. A mass response need not be the energy minimized by nature.

Each eigenvalue solves $(x_j-1)^3-Q(x_j-1)-D=0$. At fixed $Q$,

$$
\frac{\partial\mathcal P_\varepsilon}{\partial D}
=\sum_j\frac{f_\varepsilon(x_j)}{\prod_{k\ne j}(x_j-x_k)}
=f_\varepsilon[x_0,x_1,x_2] .
$$

The right side is the quadratic coefficient of the interpolating parabola through the three sampled function values. It is positive for a strictly convex function. In fact it equals half the second derivative somewhere in the interval spanned by the three points, by applying Rolle's theorem twice to the interpolation error.

For $0\le\varepsilon\le0.01$ and $0\le x\le1+\sqrt2$, both radicals in $h$ are at least one. Direct differentiation gives $1\le h\le1.06$, $|h'|\le0.035$ and $h''\le0.01$. Consequently

$$
f_\varepsilon''=\frac2h-\frac{4xh'}{h^2}
-\frac{x^2h''}{h^2}+\frac{2x^2(h')^2}{h^3}>1.48 .
$$

Thus the derivative with respect to $D$ is strictly positive over a range that includes the earlier fitted $\varepsilon\simeq1.82\times10^{-5}$. Since $D$ decreases strictly with $\delta$ in the interior, **there is no stationary phase at $2/9$ in this model**, even with the full finite-gap response. This test extends to every strictly convex spectral mass function in the same trace-gradient construction.

The question that remains is sharper. If one wants $\delta=2/9$ at a stationary point, what comparison of surrounding records provides an opposing slope? For an additional differentiable cost $W$ at fixed $Q$, a necessary condition in the same normalization is

$$
\partial_\delta W\big|_{2/9}
=\frac{3}{\sqrt2}\sin(2/3)\, f_\varepsilon[x_0,x_1,x_2]\big|_{2/9}.
$$

At zero gap correction the divided difference is exactly one. Stability would also require a positive total second variation. This supplies a target for Step 3 and leaves the origin of its coefficient open.

## 10. The sign quotient and the spindle frame

The cubic contains the metric within this family and can carry additional orientation. It offers a sphere of singular directions at each point. A chosen reference makes one or the other background section accessible. The same reference also supplies an antipodal operation and a projector.

**The missing link is transport.** Consider two neighboring spotlights. Compare their selected negative lines, the associated projectors and the phase along each Hopf circle. If their record map identifies the projectors alone, it still leaves the phase that distinguishes different points of the projective leaf. To recover precisely Law I, the observer needs enough comparison to recover that phase modulo $\pi$. A concrete test is whether the transport retains the square of the spinor.

For $\xi^\dagger\xi=1$, set $S_\xi=\xi\xi^T$. It obeys $S_\xi S_\xi^\dagger=P$. If two such matrices agree, their projectors agree and the spinors differ by $e^{i\theta}$. Equality then requires $e^{2i\theta}=1$. Conversely both signs give the same matrix. Thus

$$
\boxed{\xi\ \longmapsto\ \xi\xi^T\quad\text{retains exactly }S^3/\{\pm1\}.}
$$

Unlike $P$, this symmetric square carries the doubled phase. It has three complex entries with constraints. Under the stabilizer it transforms as $(\det U)^2 U S_\xi U^T$. This gives a concrete comparison between the projective leaf and the earlier spin-one carrier. It does not identify three independent particle flavors. Without a shared phase reference one cannot simply count all those entries as observables.

### The spindle frame hiding in the symmetric square

Write the three independent complex entries of $S_\xi$ in the following basis, a form of the classical [Cartan spinor map](https://dergipark.org.tr/en/download/article-file/2240107),

$$
N(\xi)=
\begin{pmatrix}
\xi_1^2-\xi_2^2\\ i(\xi_1^2+\xi_2^2)\\-2\xi_1\xi_2
\end{pmatrix}=A+iB .
$$

Expand the two norms. One gets $N^TN=0$ and $N^\dagger N=2$. Therefore $A,B$ are perpendicular **real unit vectors**. Their oriented normal is

$$
C=A\times B=
(2\operatorname{Re}(\bar\xi_1\xi_2),\,2\operatorname{Im}(\bar\xi_1\xi_2),\,|\xi_1|^2-|\xi_2|^2).
$$

This is exactly the Bloch vector of $P$. The projector carries the normal. The symmetric square carries the entire oriented frame. Conversely any oriented frame gives a normalized complex null vector $A+iB$. Inverting the displayed linear change of entries gives a rank-one symmetric matrix, since its determinant is proportional to $N^TN$. Its factor $\xi$ is unique up to sign. This is the concrete $S^3/\{\pm1\}\simeq SO(3)$ correspondence.

Define the comparison lines and a real orthonormal triad with $\omega=e^{2\pi i/3}$,

$$
F_0=C,\quad F_1=N/\sqrt2,\quad F_2=\bar N/\sqrt2,
\qquad E_j=\frac{F_0+\omega^jF_1+\omega^{-j}F_2}{\sqrt3}.
$$

The $F_k$ are Hermitian orthonormal, the $E_j$ are real and the Fourier transform is unitary. Hence

$$
|\langle E_j,F_k\rangle|^2=1/3
$$

in every slot. This constructs the earlier [spindle pattern](Spindles-782.html#directions) from a projective point after a reference has been chosen. The choice to use the Fourier triad implements the earlier equal-overlap requirement. An identification with the actual spatial rods of a particular body is additional data.

### A sixty-degree phase shift and what actually cycles

Send $\xi\mapsto e^{i\theta}\xi$. Then $C$ is fixed, $F_1\mapsto e^{2i\theta}F_1$ and $F_2\mapsto e^{-2i\theta}F_2$. At $\theta=\pi/3$ one obtains $E_j\mapsto E_{j+1}$. Three steps reach $-\xi$, exactly the Law I partner.

* The **ordered real triad** cycles in three steps on the sign quotient.
* The **three complex lines** each return to themselves at every angle, with phases.
* Cycling the complex lines would require a different operation, such as the [change of comparison in the spindle experiment](Spindles-782.html#return). The real line has nonzero bilinear square, whereas the other two are null.

This distinction explains why the mathematical appearance of three directions need not imply a physical flavor conversion.

<!--SPIN_FRAME-->

### The mass amplitudes as a comparison of two retained frames

Hold the original $E_j$ fixed. A second reading with spinor phase $-\delta/2$ gives $A'=A\cos\delta+B\sin\delta$. Resolve the vector $C+\nu A'$ along the retained triad. The result is

$$
\boxed{x_j=\sqrt3\,E_j\cdot(C+\nu A')=
1+\sqrt2\,\nu\cos(\delta+2\pi j/3).}
$$

Consequently $\sum x_j=3$ and $\sum x_j^2=3(1+\nu^2)$. With positive amplitudes and leading masses proportional to $x_j^2$, the Koide ratio is $(1+\nu^2)/3$. Equal longitudinal and transverse lengths $\nu=1$ recover $2/3$. This geometric reading of the earlier normalization makes its extra assumption visible. Orthogonality alone allows every $\nu$.

Here the candidate $2/9$ phase would be a **relative** spinor phase of magnitude $1/9$ radian. If both the original triad and the comparison vector undergo the same frame rotation, dot products are unchanged. The phase therefore needs a retained comparison between localizations. Absolute motion around a Hopf circle cannot set a mass. Identifying the three projections with the three eigenvalues of §9 matches their formulas. The link between the two physical carriers remains a hypothesis.

### Which information would the blizzard actually leave?

For a conditional distribution of common phases let $c_m=\langle e^{im\theta}\rangle$. The projector is unaffected. The averaged symmetric square is $c_2 S_\xi$. The three real transverse directions, considered as an unordered triangle, are insensitive to $\theta\mapsto\theta+\pi/3$. Their first nonconstant angular harmonic is $c_6$.

Choose equal probabilities at $\theta=0,\pi/3,2\pi/3$. Then $c_2=0$ and $c_6=1$. No ordered transverse pair survives in the first moment. The triangle survives perfectly as an unordered set. Uniform continuous phase noise gives $c_2=c_6=0$. These two models make the same prediction for the mean symmetric square and different predictions for a higher comparison. This is a specific test of [Entry 787's spires and blizzard proposal](Cubic-785-787.html#spires). To interpret it physically, the angles must be measured against a retained reference, not a gauge choice.

## 11. How one arrow generates a plane

The first experiment of §1 compares orientations within a matrix. Now let the algebra generate directions of its own. For clarity, identify arrows with their matrices and write $[Y]_0=Y-\operatorname{tr}(Y)I/3$. Define

$$
F(X)=\sqrt3[X^2]_0.
$$

This is the product of §1 applied to one arrow twice with a convenient normalization. Cayley–Hamilton reduces all powers to combinations of $I,X,X^2$. In particular

$$
\begin{aligned}
Q(F(X))&=Q(X)^2,\\
F(F(X))&=3\sqrt3 D(X)X-Q(X)F(X),\\
D(F(X))&=3\sqrt3 D(X)^2-\frac{2\sqrt3}{9}Q(X)^3 .
\end{aligned}
$$

For example $X^4=QX^2+DX$. In squaring $[X^2]_0$ again the coefficient of $X^2$ becomes $Q-4Q/3=-Q/3$. This gives the second formula. All three are polynomial and hold even at singular directions.

### The circle does not have to be supplied in advance

Normalize to $Q(X)=1$, and write $b=(3\sqrt3/2)D(X)$. The pair $X,F(X)$ has Gram matrix

$$
\begin{pmatrix}1&b\\b&1\end{pmatrix}.
$$

Indeed $G(X,F(X))=(\sqrt3/2)\operatorname{tr}X^3=b$. The characteristic polynomial has discriminant $4-27D^2=4(1-b^2)$. Thus a **positive two-plane** is generated precisely in the region $|b|<1$, where all three eigenvalues are real and distinct. Outside this region the plane is indefinite. At equality the span can collapse to a line or have a null direction. If $Q=0$, the normalization is unavailable, and on the singular sphere $F(X)=0$.

In the positive region the three eigenlines are mutually $J$-orthogonal and non-null. In an eigenbasis the generated plane is the entire real traceless diagonal plane. Every unit vector there can be written, up to ordering, as

$$
X(\theta)_{jj}=\frac{2}{\sqrt3}\cos(\theta+2\pi j/3).
$$

Apply the product to two different angles. The identity for the product of two cosines makes the difference term independent of $j$, so trace subtraction removes that term. The sum term remains,

$$
\boxed{\sqrt3\,X(\theta)\star X(\phi)=X(-\theta-\phi).}
$$

Hence $F$ takes $\theta$ to $-2\theta$, and its scalar effect is $b\mapsto 2b^2-1$. A fixed direction acting on another by this normalized product gives a reflection. Two such reflections give a rotation by their angular difference. This realizes an actual reflection and rotation calculus inside the proposed cubic.

**The fixed points** obey $3\theta=0\bmod 2\pi$. There are three unit fixed directions, at mutual angle $120^\circ$. Explicitly they are $\sqrt3(\Pi_j-I/3)$ for the three eigenprojectors $\Pi_j$. Repeated squaring has generic orbits longer than three. The triangle consists of the fixed axes of this nonlinear operation. The earlier P1 transverse screen is one example of the plane, now recoverable from a single regular vector within it.

A simultaneous $J$-unitary transport cannot cycle the three projectors because precisely one has negative image line. The order-three rotation of the plane is perfectly meaningful as a transformation of its vectors. Extending it to a physical exchange of all three underlying lines would require a new comparison of the reference structures.

## 12. Three null lines measure a loop

Here is a different route to the triangle. Use three distinct singular directions from §4. They might come from different localized comparisons. We first assume that their matrices have been transported to **one** comparison space with the same $J$. This is an explicit restriction on the model.

Choose positive representatives $N_i=Z_i Z_i^\dagger J$ with $Z_i^\dagger JZ_i=0$. Define $h_{ij}=Z_i^\dagger J Z_j$. Direct matrix multiplication gives

$$
N_i^2=0,\qquad
2G(N_i,N_j)=\operatorname{tr}(N_iN_j)=|h_{ij}|^2,\qquad
\operatorname{tr}(N_1N_2N_3)=h_{12}h_{23}h_{31}.
$$

Every matrix on one ray alone has zero quadratic and cubic readings. A pair supplies an interval. The determinant of any combination of two still vanishes because its rank is at most two. For three rays, the closed product retains a phase. The phase of each individual $Z_i$ cancels from that loop. The comparison can be made without choosing an absolute phase.

Use the [Cartan angular invariant](https://academic.oup.com/book/54451/chapter-abstract/422571941) in the convention

$$
\mathcal A=\arg(-h_{12}h_{23}h_{31}),\qquad
-\pi/2\le\mathcal A\le\pi/2 .
$$

The range follows from $\det(h_{ij})=2\operatorname{Re}(h_{12}h_{23}h_{31})=-|\det(Z_1,Z_2,Z_3)|^2$. For distinct null lines none of the overlaps vanish, since the maximum complex dimension of a totally null space is one. In another convention the phase has the opposite sign.

For any real weights $w_i$ set $X=\sum_i w_i N_i$. Then

$$
\boxed{\begin{aligned}
 Q(X)&=\sum_{i<j}w_iw_j |h_{ij}|^2,\\
 D(X)&=-2w_1w_2w_3|h_{12}h_{23}h_{31}|\cos\mathcal A .
\end{aligned}}
$$

For the cubic, only permutations of three distinct indices contribute. The two loop orientations give complex conjugates and the three choices of starting point cancel the factor $1/3$. Reversing the loop leaves the real cubic unchanged. A signed phase requires the imaginary part, for example $\operatorname{tr}(N_1[N_2,N_3])/(2i)$. This depends on an ordering and a choice of complex structure. Complex conjugation preserves the real quadratic and cubic tensors and reverses that imaginary part.

### An explicit family with identical pair readings

For three lines there is a unique positive scaling of the three matrices that sets all three $|h_{ij}|=1$. In the following example, $s$ ranges between $-1$ and $1$. Write $N_i=r_i Z_iZ_i^\dagger J$, equivalently using lifts $\sqrt{r_i}Z_i$ in all overlaps.

$$
\begin{aligned}
 Z_1&=(1,0,1)^T,&r_1&=1/2,\\
 Z_2&=(-1,0,1)^T,&r_2&=1/2,\\
 Z_3&=(is,\sqrt{1-s^2},1)^T,&r_3&=2/(1+s^2).
\end{aligned}
$$

All three pairwise values of $G$ are $1/2$ at every $s$, while the negative triple product is $(1+is)^2/(1+s^2)$. Thus

$$
\boxed{\mathcal A=2\arctan s,\qquad D(N_1+N_2+N_3)=-2\cos\mathcal A.}
$$

This gives an operational meaning to the extra comparison capacity. Fix every inner product among the three arrows and vary a quantity seen by the cubic. The first two representatives in the displayed example are ordinary antipodal partners. If gravity identifies them, this triangle uses information from the representation layer. One can change the common frame to avoid choosing an antipodal pair relative to a fixed reference, but the dependence on representatives deserves a separate check.

### Does it descend through Law I?

The freedom $Z_i\mapsto e^{i\phi_i} Z_i$ is already removed. In sphere coordinates $Z_i=(\xi_i,1)$, the ordinary antipode is $\xi_i\mapsto-\xi_i$. Acting on just one vertex changes the overlaps $\xi_i^\dagger \xi_j-1$. The raw loop therefore does not descend to three independently sign-identified points. A simultaneous antipodal change preserves it.

One informative test averages independently over both signs of each unit spinor at **fixed sphere normalization**. The averaged matrix is $\bar N_i=\operatorname{diag}(P_i,-1)$ with $P_i=\xi_i\xi_i^\dagger$. Independence and multilinearity give

$$
\operatorname{Re}\operatorname{tr}(\bar N_1\bar N_2\bar N_3)
=\frac{1+\mathbf n_1\cdot\mathbf n_2+\mathbf n_2\cdot\mathbf n_3+\mathbf n_3\cdot\mathbf n_1}{4}-1,
$$

where $\mathbf n_i$ are unit Bloch vectors. This follows by expanding $P_i=(I+\mathbf n_i\cdot\boldsymbol\sigma)/2$. In this average the real three-way comparison is fully determined by the averaged pair data. Thus a joint record of relative orientations matters. A law preserving sign-sensitive links, or a different construction on the symmetric squares of §10, would need its own derivation. A loop is also only a candidate for a physical holonomy until a transport law is specified.

## 13. Two combinations with the same three amplitudes

Use the three pair-normalized matrices of §12. Choose a pair of equal weights and a third, with a common scale,

$$
X=\frac{aN_1+aN_2+bN_3}{\sqrt2}.
$$

Require the earlier normalization $Q=3/2$ and ask that the whole determinant profile be $D=\cos\mathcal A/\sqrt2$. This second condition is a matching hypothesis. It is exactly what allows the phase of the loop to enter the mass spectrum without distortion. Matching both coefficients for **all** phases gives

$$
a^2+2ab=3,\qquad a^2b=-1,\qquad
a^3-3a-2=(a-2)(a+1)^2=0 .
$$

There are precisely two real possibilities under these assumptions,

$$
\boxed{X_{\mathrm{equal}}=-\frac{N_1+N_2+N_3}{\sqrt2},\qquad
 X_{\mathrm{signed}}=\frac{2N_1+2N_2-N_3/4}{\sqrt2}.}
$$

Both have the same characteristic polynomial. Substituting $t=\sqrt2\cos\theta$ into $t^3-3t/2-D=0$ leaves $\cos3\theta=\cos\mathcal A$. Therefore the eigenvalues of $I+X$ are

$$
\boxed{x_j=1+\sqrt2\cos\left(\frac{\mathcal A}{3}+\frac{2\pi j}{3}\right).}
$$

The division by three comes from solving the cubic. If a later theory supplies a loop phase of $2/3$ radian, the spectrum has phase $2/9$. The construction realizes any phase in this interval. A variance of $2/3$ is a dimensionless number, and treating it as a loop phase in radians still requires a conversion law. There is a second occurrence of $2/3$ in the leading mass ratio, from $Q=3/2$ on the positive branch. The two occurrences are logically independent.

<!--LOOP_LAB-->

### One sign that the characteristic polynomial forgets

For $0<\mathcal A<\pi/2$ the roots are distinct. For the equal combination $JX_{\mathrm{equal}}$ is negative definite because the three lifts span the comparison space. On an eigenline of eigenvalue $t$ this says $t\,Z^\dagger JZ<0$. The unique positive root has the negative line. In the principal lepton ordering that is the **tau** slot.

For the signed combination start with $a=2$ and decrease $b$ from zero to $-1/4$. With $u=-b$ in this paragraph the quadratic coefficient is $Q=2-2u$ and $D=2\sqrt2\,u\cos\mathcal A$. The discriminant is

$$
4Q^3-27D^2=32(1-u)^3-216u^2\cos^2\mathcal A.
$$

It decreases to $(27/2)\sin^2\mathcal A>0$. No pair of eigenvalues can collide during this deformation. Initially the sum of the first two positive null matrices has one positive and one negative eigenvalue on their span, and its negative eigenvalue has negative line. The third line is positive with zero eigenvalue. A simple real eigenline cannot change its sign without degeneracy here. The most negative root therefore retains the negative line. It is the **electron** slot of the earlier screen.

Thus the signed combination reproduces the earlier assignment as well as its spectrum. Indeed matching the three eigenvalues and the signs of their eigenlines gives a $J$-unitary change to the original screen by mapping orthonormal eigenbases. The equal combination cannot be so transformed. At zero phase the two smaller roots coincide and this argument no longer applies. These are trial weights on **three singular directions**. The two signs of the earlier gravitational metric are separate data. Neither the relative weights $8:8:-1$ nor the physical existence of this mass operator follows from the gravitational law.

## 14. How many references can share one phase?

Suppose every triple of distinct reference lines in the same comparison space has the same nonzero absolute Cartan angle $A$, with $0<A<\pi/2$. This is a stringent version of a universal phase. We can determine its maximum size.

### Four can share the phase, with a price in pair readings

Order the first four vertices so that every increasing triple has phase $+A$. The next argument proves such an ordering exists. Rephase the lifts to make $h_{1j}$ negative real. For $1<i<j$ the overlaps are then $h_{ij}=-|h_{ij}|e^{iA}$. Set

$$
x=|h_{12}h_{34}|,\qquad y=|h_{13}h_{24}|,\qquad z=|h_{14}h_{23}|.
$$

The four-by-four Hermitian Gram matrix has rank at most three. Expanding its zero determinant gives

$$
0=x^2+y^2+z^2-2xy-2yz-2xz\cos2A,\qquad
\boxed{y=x+z\ \pm 2\sqrt{xz}\cos A.}
$$

Every lift rescaling multiplies all three lengths by the same factor. Their ratios are intrinsic. Conversely set all overlap magnitudes to one except $|h_{13}|=2\pm2\cos A$. The determinant vanishes and the first three vertices already have signature $(2,1)$ on their span. Hence the Gram matrix factors through $J$ with four null columns. This constructs the desired quadruple.

Equal opposite-edge products would force $A=\pi/3$, giving $\delta=\pi/9$ outside the positive amplitude interval $\delta\le\pi/12$. At the proposed $A=2/3$ and $x=z$, one needs $y/x\simeq0.428225$ or $3.571775$. Pair normalization on each triangle is possible separately. A single simultaneous normalization of every edge of these four triangles is impossible at that phase.

### Five cannot share it in this space

Fix vertex 1. Order the others by putting $i$ before $j$ when the angle of $(1,i,j)$ is $+A$. A directed three-cycle among them would have loop phase $3A$ modulo $2\pi$, since the three phases based at vertex 1 add around the cycle. This cannot be $\pm A$ modulo $2\pi$ in the open interval specified above. Thus this pairwise order is transitive. For increasing triples avoiding vertex 1 the phases add as $A+A-A=A$. This proves the ordering claim.

Choose lifts $Z_1,Z_2$ with $\langle Z_1,Z_2\rangle=-1$ and a positive unit vector $e$ orthogonal to both. For $i\ge3$ normalize $\langle Z_1,Z_i\rangle=-1$. Nullity and the common phase give the explicit form

$$
Z_i=Z_2+s_i^2 e^{iA} Z_1+\sqrt{2\cos A}\,s_i e^{i\theta_i}e,\qquad s_i>0.
$$

For $3\le i<j$, the quantity $e^{-iA}\langle Z_i,Z_j\rangle$ is negative real. Setting its imaginary part to zero yields

$$
\sin(A-\theta_j+\theta_i)=\sin A\,\frac{s_i}{s_j}.
$$

If there were five vertices, put $p=\theta_4-\theta_3$, $q=\theta_5-\theta_4$. Multiplying the ratios for 34 and 45 must give the ratio for 35, so

$$
\sin(A-p)\sin(A-q)-\sin A\sin(A-p-q)=\sin p\sin q=0 .
$$

One adjacent phase difference is a multiple of $\pi$. An odd multiple makes the required ratio negative. An even multiple forces equal scales, giving identical normalized lifts. Both contradict the assumptions. Therefore **four is the exact maximum**. At zero angle or the endpoint $\pi/2$ this proof does not apply.

This is a constraint on one proposed universal implementation. Five or more centrades can exist. If a common nonzero interior phase governs them, it cannot be imposed on every triple of distinct null lines in a single three-channel space. It could belong to selected loops, to different local comparisons or to an effective average. These alternatives now have different mathematical tests. For example, a retained fourth reference can check the opposite-edge equation before any mass fit.

## 15. Where the two modes live inside L

**Canonical convention for the P1 spotlight.** Take the real symmetric cubic $C_\lambda$ as the local comparison object. Write $D_{3,\lambda}(v)=C_\lambda(v,v,v)=\det L_\lambda(v)$. Use the coframe $L_\lambda$ for calculations. The spinor $c$ of §1 is one block in a chosen basis. The cubic retains its meaning under simultaneous $J$-unitary conjugation of the matrices. It also survives complex conjugation, so a signed imaginary loop phase needs additional orientation data. The calibration of §1 is the baseline for comparisons. The choice of a physical calibration by the surrounding centrades remains open.

Within this calibrated family the normalized cubic recovers the metric by §2. The reverse direction leaves twenty local orientation parameters by §3. This is why the cubic is a useful starting point for the program. Law I continues to constrain the gravity base. The local cubic need not descend through independent changes of representatives. Its transport and any additional action remain open.

### Read the weight in one entry

Keep a single event, arrow, common matrix basis and all source settings fixed. In the anti-diagonal basis of §1 let $C_P=\sin(2\alpha)P(\sigma)$ and $w=\kappa+i\tilde\kappa$. The same signed mass shift enters both radial coefficients. It adds $(\lambda-1/2)C_P\kappa$ to the ordinary radial reading and $(\lambda-1/2)C_P\tilde\kappa$ to its partner. Since $z=\rho-i\tilde\rho$,

$$
z_\lambda=z_{1/2}+(\lambda-1/2)C_P\bar w .
$$

The shared part includes the spin, charge and mass-independent radial terms. Write $L_+=L_1$, $L_-=L_0$ and $A=L_+-L_-$. In dimensionless units,

$$
\boxed{
L_\lambda=L_{1/2}+(\lambda-1/2)A
=\lambda L_++(1-\lambda)L_-,
\quad
A=C_P\begin{pmatrix}
0&\bar w&0\\0&0&w\\0&0&0
\end{pmatrix}.}
$$

This is a shear in the coframe. In coordinates $(z,w)$, a shift of the weight by $s$ adds $sC_P\bar w$ to $z$ and leaves $w$ fixed. Successive shifts add. The two reference signs are opposite displacements about the midpoint. Step 2 supplies these modes in one opening. Step 3 is proposed to select the displacement through joint stationary inward conditioning. Nothing in the trace identities fixes that displacement. Using separate matrix bases for the two endpoints would require aligning them before taking this combination.

For signed shifts write $\varpi=2\lambda-1$ and use the mass form

$$
z=z_{\mathrm{mid}}+\varpi z_{\mathrm{odd}}
=z_{\mathrm{mid}}+(M/\ell)P(\sigma)\bar w,\qquad
z_{\mathrm{odd}}=\tfrac12\sin(2\alpha)P(\sigma)\bar w .
$$

The endpoints have $\varpi=\pm1$. The primary branch allows $\varpi>1$. The weight $\lambda$ remains useful for endpoint combinations. [Two pairs with the same ordinary projection](Matter-and-Gravity.html#joint) can isolate an infinitesimal contrast shift under the specified common-strain experiment.

### What the square and cube do with the shear

Let $E_{13}$ have a single one in row 1, column 3. Direct multiplication gives

$$
\boxed{ A^2=C_P^2 |w|^2 E_{13},\qquad A^3=0. }
$$

The trace of $A^2$ is zero. Consequently the quadratic response has no squared-weight term. With $Q_\lambda(v)=\mathbb G_\lambda(v,v)$,

$$
Q_\lambda=Q_{1/2}+(2\lambda-1)C_P|w|^2
=\lambda Q_++(1-\lambda)Q_- .
$$

The cubic can see the two-step path through the additional factor $L_{1/2}$. Closing that path requires its $(3,1)$ entry, $f=m-n$ in the baseline. The exact result is

$$
\boxed{
D_{3,\lambda}=\lambda D_{3,+}+(1-\lambda)D_{3,-}
-\lambda(1-\lambda)C_P^2|w|^2 f.}
$$

For example, take $w=1$, $C_P=1/2$, $f=1$, $z_{1/2}=0$ and $a=b=d=0$. Then $Q_\lambda=\lambda-1/2$ and $D_{3,\lambda}=(\lambda-1/2)^2/4$. The two endpoint cubic readings are both $1/16$. The midpoint cubic is zero. Combining the coframes and then taking the determinant is algebraically different from averaging the two determinants. No observational claim is required.

### One distinguished singular direction

The matrix $E_{13}=e_1 e_1^\dagger J$ is rank one and squares to zero. Its image is a complex null line of §4. For every arrow with $C_P w\ne0$ the square of the contrast matrix selects **the same projective direction** at this point. The shift $z$ leaves the coframe preimage of $E_{13}$ unchanged because that preimage has $w=0$. This gives a candidate reference for comparing different localizations. Its selection uses the paired family and its common calibration. An isolated abstract cubic has a whole sphere of possibilities.

One can extract the same information from two scalar responses. At fixed vector and source data,

$$
\partial_\lambda^2 D_{3,\lambda}
=C_P f\,\partial_\lambda Q_\lambda,\qquad
f=\operatorname{tr}(L_\lambda E_{13}).
$$

The quotient of the two derivatives recovers a linear reading $C_P f$ wherever $\partial_\lambda Q_\lambda\ne0$. On the ordinary mass screen $w=0$ throughout. The leading spectrum there is insensitive to this weight at a fixed frame. At the analytic quarter turn $\sigma=\pi/4$, $C_P=0$ for every arrow. The pointwise coframes agree even though their spatial derivatives can differ.

### Does the source reflection preserve the cubic?

The reference exchange $\lambda\mapsto1-\lambda$ at fixed source reverses the displacement. A different test accompanies the exchange with the extended source map

$$
\mathscr R:(\tilde\tau,\alpha,\eta,\tilde\varphi)
\mapsto(-\tilde\tau,\pi-\alpha,\eta,-\tilde\varphi).
$$

In the ordinary chamber the combined operation conjugates $z,w$, fixes $p,m,q$, and reverses $n$. It preserves the metric. For the baseline cubic its residual is

$$
\mathscr R^*D_{3,1-\lambda}-D_{3,\lambda}
=4q\operatorname{Im}(zw)+2n(|z|^2-|w|^2).
$$

A particularly small change restores the symmetry. In the coframe recipe only, replace $(q,n)$ by $(n,-q)$. Then $b=n$, $d=m-q$, $f=m+q$. Under the combined operation $b$ reverses while $d,f$ are fixed, so

$$
\mathscr R^*L_{1-\lambda}^{\mathrm{rot}}=\overline{L_\lambda^{\mathrm{rot}}},
\qquad
\mathscr R^*D_{3,1-\lambda}^{\mathrm{rot}}=D_{3,\lambda}^{\mathrm{rot}} .
$$

This quarter-turn preserves the metric, the shear and the entire ordinary mass screen. Among constant rotations of $(q,n)$ it is forced up to a half-turn if the combined operation must act by entrywise conjugation. Indeed $b=q\cos\theta+n\sin\theta$ must be odd, forcing $\cos\theta=0$. This gives a conditional selection rule for one orientation. The baseline remains available because requiring that stronger symmetry is an additional hypothesis. The extended source reflection differs from row exchange and from the gravitational antipode. A signed imaginary loop reading can still reverse under conjugation.

The collection includes [exact symbolic checks](checks/cubic_modes.py) of the interpolation, the selected direction and both rotation choices.

### Checks and provenance

The [reproduction script](checks/cubic_recovery.py) in the collection checks the change of matrix basis and the orientation formula, verifies the Hessian as a polynomial identity, calculates the ranks of the two linearized frame actions, tests singular directions in 200 independently sampled charts and checks the lepton derivative against direct angular differentiation. It also tests the sign quotient, the new triad and the projection formula on 128 sampled frames. The loop checks include 103 different angles, both sign assignments, 206 four-line reconstructions and the exact last trigonometric identity. The angle and the Hermitian triple product have a standard geometric definition. The choices to associate them with localized comparisons and a lepton spectrum are proposals here. The argument for strict convexity is analytic. The [earlier chapter](Cubic-785-787.html) defines the P1 frame, its derivative along the physical coordinates and the limitations on an invariant cubic. The [walkthrough](Walkthrough.html) distinguishes the two Step 2 modes from the joint Step 3 selection.
