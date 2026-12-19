# Can a change of localization select the weak angle?

*Projective Gravity P1 · 18 December 2026 · Six curvature tests, two internal slots and the imprint of a return*

**A conditional answer is yes.** If each realization retains the phase of one internal complex line around a small loop, and if the resulting quadratic response is isotropic in spacetime and weak isospin, the relative gauge normalization is fixed. It gives $\sin^2\theta_W=1/4$ at a candidate matching scale. Directly tying the internal direction to one celestial lane fails the isotropy test. Changing the comparison between centrades can repair it. [One overlap](#overlap) suffices in a specific model. Requiring two witnesses to accept the very same comparison can undo the repair.

The decisive choice is **when to require different realizations to agree**. Give every record its own least-cost completion, and the relative normalization follows from what one line can see. Require one common completion down to every unobserved component, and the same records can recover the original gauge metric instead.

For the variational calculation, start with [the two ways of conditioning](#let-the-inward-conditioning-vary-too). The [photon and Z test](#nonlinear) follows the first nonlinear term back to Gauss’s law. Try [the hop experiment](#hop-response), then [the connection to the lepton states](#matter). The companion [scale calculation](Scale-Test.html) tests the Higgs relation at the same scale as the angle. The quarter is a boundary condition of a proposed reduction. The value of the weak angle measured near the Z is different.

[A common measure of interference](Cubic-785-787.html#coherence) compares the two-state kinetic ratio with the sum of three variances.

**Related derivation** · [Comparing the projector with the phase-sensitive square](Inside-the-Cubic.html#spindle).

**Localization test** · [Term-by-term tests for changing the localization](Selecting-Pi.html#translation)

**Collective extension** · [Event lines and Ernst lines](Projective-Sources.html#poles) distinguish identifying a point from assigning a field to that point.

## 1. A test the original action cannot decide

The previous [paired solution](Bi-EM-Action.html#result) has the two measured charges $\partial_r\Psi=b$ and $\partial_b\Psi=r$ with $\Psi=rb$. Those are strengths of particular sources. Here the target is the relative cost of perturbing the gauge connection in its central and traceless directions. Rescaling those costs by independent positive constants preserves the [stationary solution and profile argument](Connection-and-Angle.html#forms).

Could the existing mixed comparison by itself select them? At a regular point fix arbitrary variations of the six intrinsic curvature components on a row. A connection variation vanishing at the point and linear in the row coordinates can prescribe any such antisymmetric first derivative there. It can have zero opposite-coordinate derivatives. The commutator variation vanishes at that point and $\delta\mathcal C=0$. Thus the bare comparison has a zero-cost extension for each of these local tests. The stationary background has $\mathcal C=0$ as well. The mixed term contains no scalar magnitude. With orthogonal columns, the original two independent magnitude squares allow the unused magnitude to relax to its own minimum.

That is a local statement about field values and first derivatives. A finite boundary problem or a prescribed transport may constrain these choices. The original split-signature action supplies no positive probability measure over such extensions. Its stationary equations alone do not predict either response.

### Where the new assumption sits

| Stage | Retained data | Extra input |
|---|---|---|
| Step 1 · Opening | Admissible lines, records, complex centrades and paths | Which changes of reference are allowed |
| Step 2 · Realization | A selected spacetime, a comparison frame and one active scalar column | A calibration identifying test planes and internal axes |
| Step 3 · Inward conditioning | The phase that returns to a retained line | A cost for the least expensive completion of each record and a rule for combining those costs |

The internal line here lies in the complex doublet of the lepton connection. A Law I(a) gravitational line lies in the complex geometric carrier. Their dimensions, transformations and uses differ. A map between the two is extra structure. This chapter changes neither Law I nor the conditional gravitational action.

## 2. The phase of one line fixes a ratio

Work locally in a selected four-dimensional description. Use a Euclidean orthonormal test frame for measuring stiffness. The six plane components of a two-form are indexed by $i=1,\ldots,6$. In the convention $Y=-1/2$ on the doublet write the Hermitian curvature component with couplings absorbed into the connection as

$$
X_i=\tfrac12(-B_i I+\mathbf W_i\cdot\boldsymbol\sigma).
$$

Here $B_i$ is a hypercharge curvature coefficient and each $\mathbf W_i$ has three weak components. The space being tested has $6(1+3)=24$ real components at a point. These count components of the local curvature, independently of how many particle polarizations propagate.

Take a unit two-plane $u$ and its curvature $X(u)=\sum_i u_i X_i$. Retain the internal ray of a unit vector $n$, with projector $P=nn^\dagger=(I+\mathbf m\cdot\boldsymbol\sigma)/2$. In an infinitesimal square with signed area $A$, choose orientation so that parallel transport begins as $U_\square=I+i A X(u)+o(A)$. The returned phase per unit area is

$$
y=\lim_{A\to0}\frac{\arg(n^\dagger U_\square n)}{A}
=\operatorname{tr}(PX(u))
=\tfrac12[-B(u)+\mathbf m\cdot\mathbf W(u)].
$$

The projector and the loop transform together at their common basepoint. The expression is invariant. The sign of a representative of the line has disappeared. A phase read this way refers to the completed loop. There is no extra choice of a Berry connection along a moving line.

**The physical hypothesis is that this one real number is what survives for this test.** A matrix of transition amplitudes, a coherence measurement and the full returning vector contain more data.

### Why a square enters

Among Hermitian test fields $Y_i$ giving this same phase, minimize $\sum_i\operatorname{tr}Y_i^2$. The one constraint is $\sum_i u_i\operatorname{tr}(PY_i)=y$. The vector of matrices $(u_iP)_i$ has unit norm because $\sum_i u_i^2=\operatorname{tr}P^2=1$. Orthogonal projection gives

$$
Y_i^*=y u_i P,\qquad \min\sum_i\operatorname{tr}Y_i^2=y^2 .
$$

Integrating a centered isotropic Gaussian over the invisible linear directions gives the same quadratic cost up to a constant. Even a positive bare metric with different constant weights for the central and traceless parts changes this single-constraint minimum only by a common factor. All unit pure lines have equal central and traceless squared lengths. This robustness requires the same bare metric at every record.

This is a pointwise minimization over auxiliary responses. It does not prove that all $Y_i^*$ integrate to global connections. The effective action below uses the actual curvature of a single retained connection for $X$. Existence of one eight-dimensional parent realizing the minimization is a separate problem.

### Why the ratio is forced even with correlated samples

Sum $y^2$ with positive weights. Omit the common factor $1/4$. Let $G_{00}$ and $G_{ab}$ denote the six-by-six blocks of this quadratic form on the singlet and three triplet directions. Each record adds $u u^T$ to $G_{00}$ and $m_a m_b\,u u^T$ to $G_{ab}$. Since $|\mathbf m|=1$,

$$
\boxed{\sum_{a=1}^3 G_{aa}=G_{00}.}
$$

This holds before averaging, for uneven weights and for arbitrary correlations between the plane and the internal ray. To obtain an ordinary isotropic kinetic term with no preferred weak axis, require $G_{00}=Z_B I_6$, $G_{ab}=Z_W\delta_{ab}I_6$ and $G_{0a}=0$. Overall scale is immaterial. We have excluded an independent parity-odd topological term in this comparison. Therefore

$$
3 Z_W=Z_B,\qquad Z_B\propto g'^{-2},\quad Z_W\propto g^{-2},
$$

$$
\boxed{\tan^2\theta_W=\frac13,\quad
\sin^2\theta_W=\frac14,\quad
\theta_W=30^\circ,\quad \omega=\cos 2\theta_W=\tfrac12.}
$$

In the [previous shared-response notation](Connection-and-Angle.html#angle) this gives $H/K_0=1$. The factor three counts the axes of internal polarization. No observed mixing angle, mass or loop length was inserted. This fixes only a ratio and only if the full target form exists. With the above choice of hypercharge convention the electron charge coupling at this boundary is $e=g/2$.

### What this means for the original diagonal connection

In a common test plane let the two diagonal curvatures be $F_+,F_-$. The projected reading is $tF_++(1-t)F_-$ with $t=|n_1|^2$. For a uniformly sampled pure line in two complex dimensions, $t$ is uniform on $[0,1]$. Thus

$$
\int_0^1[t F_++(1-t)F_-]^2dt
=\frac{F_+^2+F_-^2+(F_++F_-)^2}{6}.
$$

This is precisely one equal cost for each slot and one for their sum. The common term comes from squaring the response **after** the two amplitudes enter one record. Counting two separate squares would omit the interference. Squaring the ensemble mean would keep only the sum. The comparison is between tests in a transported four-dimensional frame. The original two radial fields live on different rows of the eight-dimensional spotlight.

### What can change the result?

If the record is a mixed state of Bloch length $p$, the block trace on the left acquires $p^2$. Under isotropy the ratio becomes $\sin^2\theta_W=\langle p^2\rangle/(3+\langle p^2\rangle)$ with normalized weights. A mixed detector average can thus lower the result. Counting the full outgoing vector instead gives $\langle n^\dagger X^2 n\rangle=\operatorname{tr}(X^2)/2$ for an isotropic line ensemble, hence equal gauge weights. Adding an independent central kinetic term is another freedom. Purity and the choice of retained observable matter.

The older [one-photon criterion](Paired-Electroweak.html#photon) concerns the rank of the scalar **mass** term. The sum here defines a gauge **kinetic** form. Averaging distinct weak vacua as if both scalar columns were active in the same spacetime can destroy the photon.

## 3. All six planes and a failure of the direct lane identification

We can test existence explicitly. Take the six coordinate two-planes and four internal unit axes pointing to the vertices of a regular tetrahedron. For each plane measure each of the four phase responses once. Their first moment is zero and their second moment is $I_3/3$. The resulting 24 measurements have full rank and exactly the desired quadratic form. Each scalar record contributes at most one rank, so 24 is minimal within this construction.

If both complementary projectors must occur with equal weights for every sampled plane and axis, one pair provides only one triplet measurement. The triplet sector has dimension 18, so at least 18 pairs are needed. The six planes times the three signed coordinate-axis pairs reach this bound with 36 records. These finite examples use the standard second-moment property of [complex projective designs](https://arxiv.org/abs/quant-ph/0703025).

### Can the celestial geometry itself supply the tests?

The [two celestial lanes](Celestial-767.html#lanes) are unit vectors $a,b$ on two spheres. In an oriented Euclidean comparison frame, the unit area bivector has self-dual and anti-self-dual coordinates

$$
u=\frac{1}{\sqrt2}(a,b).
$$

The equal lengths make $u$ simple, so it really represents one plane. Every ordered lane pair has a full-space null lift under the earlier frame identification. A common calibration to four-dimensional **test** two-forms is required. A Lorentzian Hodge star on two-forms has square $-1$. The real splitting used here belongs to the Euclidean comparison frame. Only after the result is an isotropic local gauge invariant do we use the conventional Lorentzian kinetic term. We do not continue the entire split-signature path integral.

Try independent uniform $a,b$ and the most economical internal assignment $\mathbf m=a$ using a supplied identification of the two triads. Write the triplet field as two real three-by-three matrices $X_+,X_-$. The triplet measurement is proportional to

$$
a^T X_+ a+b^T X_- a.
$$

Every antisymmetric $X_+$ disappears because $a^T X_+ a=0$. The other components are all seen. For instance, varying $b$ over the sphere separately isolates $X_-$ and the singlet in the second triple. Separating the odd and even parts in $a$ isolates the first singlet and the symmetric $X_+$. The dimensions are

$$
6\ \text{singlet}+6\ \text{symmetric}+9\ \text{other triplet}=21.
$$

**Three modes are invisible even with infinitely many directions.** A fixed calibration rotation only changes the basis of the missing subspace. No additional choice of positive weights for that same calibration restores it.

## 4. One overlap can preserve a direction and erase its effect on the kinetic action

The previous failure suggests a simpler experiment than prescribing the angle of every hop. Keep the calibrated direction $a$ as the preparation. Give the next internal line $\mathbf m$ a uniform prior and retain the comparison with probability

$$
p(\mathbf m\mid a)=\operatorname{tr}(P_{\mathbf m} P_a)
=|\langle n_{\mathbf m},n_a\rangle|^2
=\tfrac12(1+a\cdot\mathbf m).
$$

This is a postulated two-state transition test. A uniform prior over the transported line can come from uniform relative rotations. Access to rotations alone says nothing about their measure. The density among retained lines, relative to unit-normalized spherical area, is $K=2p=1+a\cdot\mathbf m$.

### How specific is that probability rule?

Require a normalized distribution of outcomes which is affine under probabilistic mixtures of the prepared density matrix, and covariant under joint rotations. For each outcome direction it must have the form $A+\mathbf b(\mathbf m)\cdot a$. Rotations fixing $\mathbf m$ force $\mathbf b$ to point along $\mathbf m$. Transitivity, normalization and positivity give

$$
K_\xi(\mathbf m\mid a)=1+\xi\, a\cdot\mathbf m,\qquad -1\le\xi\le1 .
$$

If the continuous density must vanish on the orthogonal line, $\xi=1$. The kinetic result will hold for **every** $\xi$. Affinity is a substantive constraint on retained probabilities. Normalization after a selection whose total success probability depends on the input can violate it.

### The cancellation

Integrating with this density gives

$$
\mathbb E[\mathbf m\mid a]=\frac{\xi}{3}a,\qquad
\mathbb E[\mathbf m\mathbf m^T\mid a]=I/3.
$$

The linear memory is real. For $\xi=1$ the average alignment is one third. Nevertheless, reverse the oriented test plane, $(a,b)\mapsto(-a,-b)$, holding the candidate $\mathbf m$ fixed. The returned phase changes sign. Its square is unchanged and the two weights add to two. For **any** test $T$ even under reversal of the loop at fixed candidate line, with an equally weighted pair of orientations before selection,

$$
\boxed{\langle T(u,\mathbf m)\rangle_{K_\xi}
=\langle T(u,\mathbf m)\rangle_{\mathrm{independent}}.}
$$

This requires a probability average over available orientations. It makes no assertion that the opposite direction was observed at the same time. It works for any preparation vector that reverses with $u$. The remaining plane distribution must still have $\langle uu^T\rangle=I_6/6$ for the isotropic gauge action. With both conditions the missing modes return, no special rotation angle is required, and the quarter result follows. If the plane is supplied only as an unoriented object, the odd memory itself is unavailable without an oriented record.

There is an observable that separates the two histories in this model. A signed comparison carrying both references can measure the correlation $\langle a\cdot\mathbf m\rangle$. A reversal-even phase cost cannot. One must keep the comparison frame for that signed test. This is a precise division between which memories survive in an accessible action and which survive elsewhere in a history.

### Hopscotch and simultaneous constraints give different answers

**Hand the preparation onward.** Draw an intermediate line and let it be the next preparation. Spherical integration gives

$$
\int K_\xi(\mathbf m\mid c) K_\zeta(c\mid a)\,d\mu(c)
=1+\frac{\xi\zeta}{3}a\cdot\mathbf m.
$$

After $N$ perfect transmissions of this kind the mean alignment is $3^{-N}$ and the quadratic form remains isotropic at every step. This calculation compares the endpoint with the initial test plane. A change of the test planes themselves also requires transport.

**Ask several witnesses to accept the same comparison.** For $r$ conditionally independent successes with the same $a,\mathbf m$, the likelihoods multiply. Write $t=a\cdot\mathbf m$. The normalized density, alignment and quadrupole are

$$
K_r=(r+1)\left(\frac{1+t}{2}\right)^r,\qquad
\mathbb E[t]=\frac{r}{r+2},\qquad
d=\mathbb E\!\left[\frac{3t^2-1}{2}\right]=\frac{r(r-1)}{(r+2)(r+3)} .
$$

To check, $(1+t)/2$ has density $(r+1)x^r$ on $[0,1]$. One witness gives $d=0$. Two give $d=1/10$. Infinitely many approach the direct identification of §3. **Adding a second agreeing record can spoil the symmetry the first record preserved.** The [experiment below](#hop-response) compares the responses.

Two different preparations $a,c$ have joint likelihood proportional to $(1+a\cdot\mathbf m)(1+c\cdot\mathbf m)$. For fixed $a,c$ the traceless second moment is

$$
\mathbb E[\mathbf m\mathbf m^T]-I/3=
\frac{ac^T+ca^T-\tfrac23(a\cdot c)I}{15(1+a\cdot c/3)} .
$$

Averaging over additional comparisons can cancel this tensor or correlate it with the planes. It is the **joint** tensor with $uu^T$ that enters the action. This supplies a test of several centrades without assuming that putting two of them in the opening space means superposing two copies of the idealized metric.


### Let the inward conditioning vary too

So far the comparisons have fixed weights. What if the field itself changes which comparisons survive? Here is a variational experiment where the answer can be calculated to all orders in a single plane.

Hold one **unoriented** plane fixed. It has two orientation labels $\epsilon=\pm1$. Choose one orientation for writing $B=B(u)$, $\mathbf W=\mathbf W(u)$ and the calibrated preparation $a$. Reversing all three changes the sign of the returned phase for fixed $\mathbf m$. Use the normalized prior

$$
q_0(\epsilon,\mathbf m)=\tfrac12(1+\epsilon\,\xi a\cdot\mathbf m),
\qquad R(\mathbf m)=y^2=\tfrac14(B-\mathbf m\cdot\mathbf W)^2 .
$$

We integrate the line against normalized spherical area and sum the two signs. For a posterior distribution $q$, minimize the mean phase cost plus the relative entropy cost of changing the records,

$$
\mathcal F[q]=\langle R\rangle_q+
\Lambda^4\sum_\epsilon\int q\log(q/q_0)\,d\mu(\mathbf m).
$$

The positive scale $\Lambda^4$ has the units of a Euclidean curvature squared. It is a new parameter. This entropy prescription is a proposed local response. No temperature of the eight-dimensional geometry has been inferred. Vary with a multiplier for $\sum\int q=1$. The derivative is $R+\Lambda^4(1+\log(q/q_0))$ plus a constant. Thus $q_*=q_0 e^{-R/\Lambda^4}/Z$ on the prior support. Substitution gives the unique minimum $-\Lambda^4\log Z$.

**Protocol A. The orientation can change as part of the minimization.** Let $Z_\pm$ be the conditional integrals of $e^{-R/\Lambda^4}$ with densities $1\pm\xi a\cdot\mathbf m$. Summing the two signs removes the preparation exactly. Write $w=|\mathbf W|$. Then

$$
\mathcal F_A=-\Lambda^4\log\frac{Z_++Z_-}{2}
=-\Lambda^4\log\left[\frac12\int_{-1}^{1}
e^{-(B-wt)^2/(4\Lambda^4)}\,dt\right].
$$

This supplies a local, gauge-invariant completion in the test plane at all field strengths. The weak-field expansion comes from the mean and variance of $R$ under uniform lines. Using $\langle t^2\rangle=1/3$ and $\langle t^4\rangle=1/5$,

$$
\mathcal F_A=
\frac{B^2+w^2/3}{4}
-\frac{1}{\Lambda^4}
\left(\frac{B^2w^2}{24}+\frac{w^4}{360}\right)
+O\!\left(\frac{(|B|+w)^6}{\Lambda^8}\right).
$$

The leading term gives exactly the same gauge ratio. A purely central field is unchanged because every line returns the same response. At higher orders the formula fixes a shape within this model. The full positive integral, including the logarithm, must be used outside the small-field regime.

**Protocol B. Each orientation keeps its share of the population.** Minimize within each fixed sign, then average. This adds the constraint $q(\epsilon)=1/2$. The cost is $\mathcal F_B=-\Lambda^4\log\sqrt{Z_+ Z_-}$. Consequently

$$
\boxed{\mathcal F_B-\mathcal F_A
=\Lambda^4\log\frac{Z_++Z_-}{2\sqrt{Z_+Z_-}}\ge0 .}
$$

The two conditional means of $R$ are $(B^2+w^2/3)/4\mp\xi B(a\cdot\mathbf W)/6$. Their variance supplies the first difference,

$$
\mathcal F_B-\mathcal F_A=
\frac{\xi^2 B^2(a\cdot\mathbf W)^2}{72\Lambda^4}
+O\!\left(\frac{(|B|+w)^6}{\Lambda^8}\right).
$$

This records **the constraint on the populations** through the comparison axis. It vanishes exactly for $B=0$, $a\cdot\mathbf W=0$ or $\xi=0$. It first matters in a mixed test.

### A symmetry test that the weak angle cannot perform

Try independent uniform lanes, $B(u)=B_0 b_1$ and $\mathbf W(u)=w_0 D a$. Rotate the weak triplet by a fixed $D$ while holding the comparison apparatus fixed. The extra quartic is proportional to $\langle b_1^2\rangle\langle(a^T D a)^2\rangle$. The second factor is one for $D=I$. For a half-turn about the first axis it is

$$
\left\langle(2a_1^2-1)^2\right\rangle
=4/5-4/3+1=7/15 .
$$

The mismatch survives averaging over test planes. An autonomous gauge action with no residual comparison field must be invariant under this rotation. Protocol A passes. Protocol B requires the calibration as a transforming physical reference, a further average over it, or another cancellation. Rotating both field and apparatus always preserves the scalar comparison.

This gives a concrete meaning to forgetting a localization label. **Allowing the label to vary inside a constrained problem can remove an interaction that survives averaging over already fixed realizations.** The gauge coupling alone cannot detect the difference. This test concerns a Euclidean local response. Causal propagation and the Lorentzian completion of the nonlinear terms are open.


## 5. How hopping restores a complete response

Let $D$ be a relative rotation left behind by a change of centrade. Hold the reference lane fixed for comparison and read $\mathbf m=D a$. A real physical record must distinguish the carried comparison from a common gauge rotation. We test a specific ensemble in which the rotation axes are sampled isotropically, independently of $a,b$. This implements a candidate distribution over returns allowed by the [spotlight transport construction](Spotlight-Holonomy.html#reach). Reachability of a rotation does not give its probability.

### Which part of the hop matters?

A symmetric traceless matrix encodes the directional part of $aa^T$. Under a rotation by $\Delta$ about a fixed axis, its five components split into one fixed component, a pair turning through $\Delta$ and a pair turning through $2\Delta$. Averaging over axes gives a scalar on this five-dimensional space. Its value is the trace divided by five,

$$
d_2(\Delta)=\frac{1+2\cos\Delta+2\cos2\Delta}{5}.
$$

For $N$ independent steps of the same angle put $d=d_2^N$, with $d=1$ at $N=0$. For unequal steps use the product, and for independent angle draws use the corresponding means. Conditional on $a$ we obtain

$$
\mathbb E[(Da)(Da)^T\mid a]=I/3+d(aa^T-I/3).
$$

Normalize the quadratic response so that the desired isotropic value is one in every component, with the triplet factor three already accounted for. This rescaling makes the comparison dimensionless.

| Part of the response | Multiplicity | Eigenvalue |
|---|---:|---:|
| Trace of $X_+$ | 1 | $1+2d$ |
| Symmetric traceless part of $X_+$ | 5 | $1+d/5$ |
| Antisymmetric part of $X_+$ | 3 | $1-d$ |
| Singlet and the other triplet | 15 | $1$ |

To verify it, use $\mathbb E[a_i a_j a_k a_l]=(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/15$. The normalized block acts by $X\mapsto(1-d)X+(3d/5)(X+X^T+\operatorname{tr}X\,I)$. The other blocks follow from independence and odd moments. Positive rank alone is insufficient. At $d\ne0$ the model still ties a weak axis to spacetime and fails the target symmetry test without extra fields.

### Two exact angles and a role for the old third-turn

A single isotropic ensemble of axes gives exact quadratic agreement for $\Delta=72^\circ$ or $144^\circ$, the zeros of $d_2$ between zero and a half-turn. The old hyperbolic switch has $\Delta=4\arctan(\tanh^2(l/2))$, so the corresponding unit-curvature leg lengths are 1.29510 and 2.52955. These are possible paths. No dynamics here singles them out. The angle of a hop is distinct from the weak mixing angle.

The **first** moment of the rotation instead has coefficient $d_1=(1+2\cos\Delta)/3$, which vanishes at $120^\circ$. At that angle $d_2=-1/5$. A first moment can disappear while a second moment survives. Three independent such steps leave $d=-0.008$, a largest normalized discrepancy of 1.6%. Three repetitions of one identical $120^\circ$ rotation return to the identity and restore the original three missing components. A single deterministic $72^\circ$ rotation also has rank 21. The ensemble over axes is essential.

<!--HOPS_DEMO-->

### A fourth-order test of how much was erased

Even a hop giving the exact kinetic term may leave extra information. Take $X_+=I$ with the other components zero. Up to fixed constants the phase is $t=a\cdot\mathbf m$. Independent uniform internal directions give $\langle t^4\rangle=1/5$. So does the single overlap in §4. With isotropic axes and a fixed rotation angle, write $c=\cos\Delta$. Then $t=c+(1-c)x^2$ where $x$ is uniform on $[-1,1]$. At **either** of the two angles with $d_2=0$,

$$
\int_0^1 [c+(1-c)x^2]^4\,dx=\frac{11}{63}\ne\frac15 .
$$

A fourth-moment measurement in the proposed ensemble could distinguish these mechanisms even with identical quadratic gauge actions. An actual four-field interaction of this size would require a separate coefficient and scale.

### Boltzmannian conditioning gives a convergence test

The earlier [rotation fit](Records-and-Masses.html#frame) allows a simple central distribution with density proportional to $\exp(\tau\operatorname{tr}D)$ relative to normalized Haar measure. This $\tau\ge0$ measures preference for keeping the present comparison. The class measure has angle weight $\sin^2(\Delta/2)$ on $[0,\pi]$. Integrating $d_2$ gives

$$
\overline d_2(\tau)=
\frac{I_2(2\tau)-I_3(2\tau)}
{5[I_0(2\tau)-I_1(2\tau)]}.
$$

Here $I_n$ are modified Bessel functions. The numerator follows by multiplying the character by the class weight, leaving $(\cos2\Delta-\cos3\Delta)/2$. At $\tau=0$ one fully randomized comparison suffices. At $\tau=2$ the factor is exactly $0.4$, giving a maximum error $2(0.4)^6=0.008192$ after six independent steps. At $\tau=10$ it takes 34 steps to reach 1% in this diagnostic. Strong retention of a single comparison can impede the recovery of isotropy. These step counts have no assigned physical timescale.

### A limitation of the reconstruction

All of this assumes access to the full pair of celestial lanes. Restrict to agreeing lanes $a=b$, as happens for a fixed reference node in a suitable frame. The available area bivectors then span at most three dimensions. Even arbitrary independent internal directions can give rank at most 12. The angular transport alone cannot rebuild a missing spacetime plane. A proposed reduction must also explain which varied reference nodes make the entire sky of planes available.


## 6. The same quadratic form on the lepton states

There is an exact identity connecting phase measurements and a candidate matter representation. Take the two-component space $V$ on which the bi-electromagnetic matrix acts. Form its exterior algebra

$$
\mathscr H=\Lambda^0 V\oplus\Lambda^1 V\oplus\Lambda^2 V
=\mathbb C\oplus V\oplus\det V .
$$

An infinitesimal Hermitian generator $X$ acts on these three pieces by

$$
d\Gamma(X)=0\oplus X\oplus\operatorname{tr}X .
$$

The last entry follows because acting on both factors of a wedge adds their diagonal entries. For any Hermitian $X,Y$ on $V$,

$$
\boxed{
6\left\langle\operatorname{tr}(PX)\operatorname{tr}(PY)\right\rangle_P
=\operatorname{tr}(XY)+\operatorname{tr}X\operatorname{tr}Y
=\operatorname{Tr}_{\mathscr H}[d\Gamma(X)d\Gamma(Y)] .}
$$

Use an isotropic pure-line second moment, or the four tetrahedral projectors, independently of the tested matrices. For a proof, write $X=x_0I+\mathbf x\cdot\boldsymbol\sigma$. The left side is $6x_0y_0+2\mathbf x\cdot\mathbf y$. Expanding the right side gives the same expression. This identity includes noncommuting charged generators. Its two evaluations are mathematically equivalent once these inputs are chosen, so they do not count as two independent experimental successes.

For the usual weak generators $\sigma_a/2$ the ordinary positive trace over the exterior states is $1/2$ per generator. For $Y=-I/2$ it is $3/2$. The trace ratio is exactly the one from phase records. The extra term supplying the central response is the action on the **determinant line**.

### Charge, chirality and the exchange

Use the convention $Q=T_3+Y$. Read odd degree as a left-handed doublet and even degrees as right-handed singlets. The following assignment is then available.

| Carrier | Field | $Y$ | Ordinary $Q$ | Other $Q$ on the same named slots |
|---|---|---:|---:|---:|
| $\Lambda^0 V$ | $N_R$ | 0 | 0 | 0 |
| $\Lambda^1 V$ | $(\nu_L,e_L)$ | $-1/2$ | $(0,-1)$ | $(-1,0)$ |
| $\Lambda^2 V$ | $e_R$ | $-1$ | $-1$ | $-1$ |

One can omit the neutral singlet from the gauge trace without changing the angle. The presence and nature of a physical right-handed neutrino are separate questions. The two off-diagonal generators exchange the left slots and act trivially on both singlets. Assigning spacetime chirality to this grading is an input. Reversing the assignment has the same quadratic trace.

For a conjugate Higgs doublet $\Phi=(z_1,z_2)^T$ of $Y=-1/2$, exterior multiplication by $\Phi$ plus its adjoint maps the even sector to the odd one by

$$
M(\Phi)=
\begin{pmatrix}
z_1&-\bar z_2\\ z_2&\bar z_1
\end{pmatrix},\qquad
M^\dagger M=(\Phi^\dagger\Phi)I .
$$

A fixed sign convention for the top exterior basis was chosen. Under $U\in U(2)$ the map transforms as $M(U\Phi)=U M(\Phi)\operatorname{diag}(1,\det U)^{-1}$. This supplies automatic orthogonality and equal lengths. The second column carries the opposite hypercharge to the first and maps from the determinant line. The two original P1 selector vectors both had hypercharge $-1/2$. Their **projectors** can be related by this construction. Their phase-sensitive fields cannot simply be identified. A lift back to two equally charged vectors needs determinant-line data.

The vacuum charge operator on the doublet is $Q=P_\Phi-I$ where $P_\Phi=\Phi\Phi^\dagger/(\Phi^\dagger\Phi)$. It annihilates the first column and has eigenvalue $-1$ on the second. The charged-current ladder therefore connects the two slots. A neutral mass eigenstate following the first column remains neutral when the selector changes. A fixed original slot can change its charge **only relative to an independently retained reference**. Conjugating the entire apparatus is a gauge relabeling. The neutral singlet can carry a Majorana mass without carrying it onto a charged state.

Using $M$ as an unweighted Yukawa map would give equal singular values. Distinct Yukawa weights or further dynamics are needed for observed particle masses. Geometric agreement of the column lengths is compatible with unequal physical masses once the couplings differ.

### One dynamical scalar and one photon

With the kinetic normalization already extracted, take the unscaled four-dimensional gauge curvature components $B_{\mu\nu}, W_{\mu\nu}^a$ and the usual covariant derivative on $V$. A possible Lorentzian effective action density, in mostly-plus signature, is

$$
\mathcal L_4=-\frac{B_{\mu\nu}B^{\mu\nu}}{4g'^2}
-\frac{W^a_{\mu\nu}W^{a\mu\nu}}{4g^2}
-|D\Phi|^2-V(\Phi)+\mathcal L_{\mathrm{matter}} .
$$

The non-Abelian curvature uses the full commutator. At quadratic order in the canonical fields about a scalar magnitude $v_H/\sqrt2$, the eigenvalues are

$$
0,\qquad g^2 v_H^2/4,\quad g^2 v_H^2/4,\quad (g^2+g'^2)v_H^2/4 .
$$

Thus this sector has one photon, two charged directions and a massive Z. At the quarter boundary $m_W^2/m_Z^2=3/4$ at tree level. The ordinary neutral-current generator is $g_Z(T_3-\sin^2\theta_W Q)$ with $g_Z^2=g^2+g'^2$, and the charged-current coefficient for the left doublet is $g/\sqrt2$. The gauge algebra, use of a positive four-dimensional kinetic metric, scalar kinetic term and chiral representations have been supplied. The calculation does not count the poles of the full eight-dimensional theory.

The two columns of $M$ are functions of **one** doublet with the appropriate charges. The normalized kinetic expression $\tfrac12\operatorname{tr}[(D M)^\dagger D M]$ equals $|D\Phi|^2$ when the derivative includes the action on the even singlets. This is why the equal-length construction need not break the photon symmetry. Differentiating two independent, equally charged, orthogonal vectors with the same left connection would break it.

### The quark test changes the answer

A lepton family alone is anomalous. Supply a color triplet and shift every exterior hypercharge in that sector by $x$. The mixed $SU(2)^2U(1)$ condition reads $3(x-1/2)-1/2=0$, hence $x=2/3$. The quark charges then have their usual assignments. The cubic, mixed-color and gravitational hypercharge sums vanish, and the four weak doublets per generation give even parity. This is a local Lie-algebra check. The global gauge group, color carrier and handedness require independent justification.

An equal-weight kinetic trace over all Weyl fields of a full generation gives

$$
\sum Y^2=\tfrac{10}3,\qquad
\sum\operatorname{tr}T_3^2=2,\qquad
\sin^2\theta_W=\tfrac38 .
$$

That is a serious alternative to the one-quarter mechanism. The proposed line cost measures the elementary two-slot comparison **before** taking copies or adding twists for matter. All charged particles still enter ordinary quantum running where applicable. If the fundamental cost instead counts all those copies uniformly, the quarter result fails. The archive's three-direction exterior construction for color and leptons in §XLII.155 and the two-slot construction here describe different representation spaces.

## 7. Does the photon stay alone once the records can readjust?

An unbroken gauge symmetry protects a massless mode. Does it also make **every electromagnetic field with zero Z** a solution of the full neutral equations? The entropy experiment in §4 lets us answer this sharper question. We keep the scalar at its vacuum value, set the charged W fields to zero and examine neutral curvature perturbations in the selected four-dimensional model.

### An exact test in one plane

Let $f$ and $z$ be canonical photon and Z curvature components in one test plane. At $\theta_W=30^\circ$ the unscaled coefficients are $B=e(f-z/\sqrt3)$ and $W^3=e(f+\sqrt3 z)$. Write $t$ for the weight of the electrically charged slot. A uniformly sampled internal line gives $t$ uniform on $[0,1]$. The entire phase reading is

$$
y=e\left[-ft+\frac{2-3t}{\sqrt3}z\right].
$$

For the fixed quadratic cost the cross term vanishes because $\int_0^1 t(2-3t)\,dt=0$. This is how photon–Z orthogonality looks **inside** the line measurement.

We can even draw the angle without the neutral mass matrix. Orient both slot profiles positively and normalize functions on $0\le t\le1$ with the ordinary integral pairing. The two unit profiles are $p(t)=\sqrt3 t$ and $q(t)=\sqrt3(1-t)$. Direct integration gives $\langle p,q\rangle=1/2$. The unit profile $z_0(t)=2-3t$ is perpendicular to $p$ and

$$
q=\tfrac12 p+\tfrac{\sqrt3}{2}z_0,\qquad
\frac{p+q}{\|p+q\|}=1 .
$$

The shared direction is literally the constant function on the set of lines. It makes a $30^\circ$ angle with either slot. The sign in front of the physical $f$ above is the electron charge convention. The diagram uses the positive slot orientations.

<!--PHOTON_PLOT-->

Now minimize over the available orientations and lines as in Protocol A. On $z=0$ the equilibrium records are weighted by $w(t)=\exp(-x^2t^2)$ with $x=|ef|/\Lambda^2$. Varying the minimized cost with respect to $z$ gives

$$
\left.\partial_z\mathcal F_A\right|_0
=-\frac{2e^2 f}{\sqrt3}
\frac{\int_0^1 t(2-3t)w(t)\,dt}{\int_0^1w(t)\,dt}.
$$

The numerator has a fixed sign. Use $t(2-3t)=(t^2-t^3)'$ and integrate by parts,

$$
\boxed{\int_0^1 t(2-3t)e^{-x^2t^2}\,dt
=2x^2\int_0^1t^3(1-t)e^{-x^2t^2}\,dt>0\quad(x>0).}
$$

The cancellation at zero field is exact. At every nonzero field the readjustment favors records with less weight on the charged slot. The two parts of the original cancellation no longer balance. This is a statement about the local constitutive response of this ansatz. The differential field equation tests its divergence, which can still vanish for a constant field.

### A restriction stronger than a perturbative test

Replace the exponential by any positive differentiable weight $W(x^2 t^2)$, with an overall normalization allowed. Suppose the same integral vanishes for every $x$ in a range starting at zero. Set $r=xt$. Then

$$
2x\int_0^x rW(r^2)\,dr=3\int_0^x r^2W(r^2)\,dr .
$$

Differentiate once to obtain $2\int_0^x rW(r^2)\,dr=x^2W(x^2)$. Differentiate again and $2x^3W'(x^2)=0$. **Only a constant weight preserves this local decoupling at all strengths** within the stated single-variable class. This includes any response whose variation multiplies the original phase variation by such a weight. It does not exclude compensating terms, more detailed records or a divergence-free response on particular solutions.

### The first correction to Gauss's law

Use uniform oriented planes $u=(a,b)/\sqrt2$ in a Euclidean frame. For the canonical photon two-form $F$, let $S=F_{\mu\nu}F^{\mu\nu}/2$ and $P=F_{\mu\nu}({\star F})^{\mu\nu}/2$. Write $f=F(u)$. Spherical integration in the two Hodge triples gives

$$
\langle f^2\rangle=S/6,\qquad
\langle f^4\rangle=(4S^2-P^2)/60 .
$$

For example, if the triples have squared norms $p,q$, then $S=p+q$, $P=p-q$. The fourth moment is $(p^2/5+q^2/5+2pq/3)/4$. At $z=0$ the per-plane minimum starts as $e^2 f^2/3-2e^4 f^4/(45\Lambda^4)$. Multiply the plane average by $9/e^2$ to normalize the quadratic term to $S/2$.

For this **polynomial through fourth order** take the usual local continuation $S_E\to S$, $P_E^2\to-P^2$ and reverse the Lagrangian sign. Use $\Lambda_\gamma^4=\Lambda^4/e^2$. The resulting Lorentzian photon sector, evaluated with the Z field set to zero, is

$$
\mathcal L_\gamma=-S/2+\frac{4S^2+P^2}{150\Lambda_\gamma^4}+\cdots .
$$

In the per-plane quartic term, the derivative along $z$ at zero is $3\sqrt3/8$ times the derivative along $f$. This follows by differentiating the two terms $-B^2w^2/24-w^4/360$ in §4. The constant ratio survives the plane average and the stated continuation. Independent variation of the photon and Z connections with $H_i^{\mu\nu}=-2\,\partial\mathcal L/\partial F^i_{\mu\nu}$ therefore gives, through cubic order in the curvatures at zero Z,

$$
\begin{aligned}
T^{\mu\nu}&=\frac{8S F^{\mu\nu}+2P({\star F})^{\mu\nu}}{75\Lambda_\gamma^4},\\
H_\gamma&=F-T,\qquad H_Z=-\frac{3\sqrt3}{8}\,T .
\end{aligned}
$$

The equations with source convention $-J^\mu A_\mu$ are $\nabla_\mu H_\gamma^{\mu\nu}=J_\gamma^\nu$ and $\nabla_\mu H_Z^{\mu\nu}-m_Z^2 Z^\nu=J_Z^\nu$ in mostly-plus signature. The Bianchi identity $dF=0$ is unchanged.

In an electrostatic frame with no magnetic field, the electric displacement at zero Z is

$$
\mathbf D=\mathbf E\left(1+\frac{8|\mathbf E|^2}{75\Lambda_\gamma^4}\right)+\cdots ,
\qquad \boldsymbol\nabla\cdot\mathbf D=\rho_{\mathrm{el}} .
$$

For a spherical source in a flat patch, $D_r=Q/(4\pi r^2)$ outside the source in rationalized units. At first correction $E_r=D_r-8D_r^3/(75\Lambda_\gamma^4)$, an $r^{-6}$ change in the electric field. Here $r$ is physical radius in that patch. This statement assumes no independent Z source or incoming Z wave. The induced Z enters the photon equation only at higher order in this expansion.

### A concrete obstruction for a moving ensemble

For the leading Coulomb field, $\nabla\cdot(|\mathbf E|^2\mathbf E)$ is proportional to $-4/r^7$ away from the source. Consequently $Z=0$ fails the Z equation there at the first nonlinear order. A nonzero response is needed even with no applied neutral current. Null electromagnetic fields with $S=P=0$ instead give $T=0$ at this order. The massless photon pole around the vacuum survives both tests.

This calculation decides which versions can be carried forward unchanged. Prescribing a field-independent ensemble preserves the quadratic Maxwell sector. Allowing the phase itself to bias the ensemble as above produces a new interaction and requires solving the coupled equations again. The coefficient $\Lambda$ is unknown. The calculation is a test of the added conditioning rule in a selected spacetime. It does not alter the established paired stationary solution in its original action or demonstrate a measured correction to electromagnetism.


### What survives when the field is spread out?

There is a useful link to the [earlier Z response question](Paired-Electroweak.html#current). Retain the leading cubic correction about a prescribed electromagnetic solution $F_0$ in a flat patch, with no applied neutral current. The same distributed source drives both corrections,

$$
j^\nu_{\mathrm{ind}}=\partial_\mu T^{\mu\nu}[F_0],\qquad
\partial_\nu j^\nu_{\mathrm{ind}}=0 .
$$

Antisymmetry gives conservation identically. In Lorenz gauge for the photon correction and with the massive vector divergence constraint, the linearized equations are

$$
\Box\,\delta A^\nu=j^\nu_{\mathrm{ind}},\qquad
(\Box-m_Z^2) Z^\nu=\frac{3\sqrt3}{8}j^\nu_{\mathrm{ind}} .
$$

For the static particular solutions with the same decaying boundary condition, take spatial Fourier components at nonzero wave number $K$. Eliminating the induced current gives

$$
\boxed{Z^\nu(\mathbf K)=\frac{3\sqrt3}{8}\,
\frac{K^2}{K^2+m_Z^2}\,\delta A^\nu(\mathbf K).}
$$

This compares the induced Z with the **correction** to the photon potential. It is independent of the unknown common amplitude to this order. The same relation holds between the associated linearized field strengths. $K$ labels a component of the induced source, which is cubic in the original fields and can contain new wave numbers.

| $K/m_Z$ | Induced Z relative to the photon correction |
|---:|---:|
| 0.1 | 0.00643 |
| 1 | 0.32476 |
| 10 | 0.64309 |

A spatially broad induced source has very little neutral response relative to its massless correction. Shorter scales raise the ratio, provided the effective description remains valid there. The suppression arises from ordinary massive propagation once the source exists. It leaves the pole mass intact. A localization-dependent loss of the Z state itself would require independent evidence in the spectrum or the observable residues. A homogeneous free solution or a direct neutral current would also change this comparison.


## 8. Does exchange force both scalar magnitudes to agree?

There is a condition under which it does. Consider a nonzero positive rank-one matrix $R=\Phi\Phi^\dagger$ and its norm variable $s=\operatorname{tr}R$. Require a continuous local map on these matrices and the origin, covariant under changes of $U(2)$ frame, which takes the ray to its orthogonal complement. On the magnitude let the same rule work in either direction without any additional hidden label.

Unitary covariance and transitivity on unit vectors give

$$
\mathcal E(R)=f(s)(I-R/s),\quad
f(f(s))=s,\qquad f(0)=0 .
$$

The second equation is exchange twice. On a connected magnitude interval containing zero the continuous involution is injective and hence strictly monotone. It cannot decrease from zero into the nonnegative values. If $f(s)>s$, applying the increasing map gives $s>f(s)$, a contradiction. The other inequality fails too. Thus

$$
\boxed{\mathcal E(R)=(\operatorname{tr}R) I-R,\qquad L=f'(s)=1 .}
$$

The second column of $M$ realizes exactly this projector. Equality follows from the stated **reversible local** interpretation of the swap. It does not follow just from a symmetry of a potential with two arguments. With a hidden label, two different calibrations, a disconnected domain or a comparison across a change of spotlight, the proof need not apply.

### Reversible exchange and relaxation are different experiments

Let $X_i=s_i-s_0$ be changes in the two squared magnitudes. The symmetric energy $\lambda(X_1^2+X_2^2)+\kappa(X_1-X_2)^2$ gives the stationary response $X_2=L X_1$ with $L=\kappa/(\lambda+\kappa)$. Apply minimization in the opposite direction and the answer is $L^2 X_1$. One loses information unless $L=1$. The underlying two-variable action can respect exchange exactly even with a lossy conditional response.

This distinction is important for the [Higgs proposal](Connection-and-Angle.html#higgs). A shared magnitude by itself fixes neither the cost coefficient nor how many contributions survive reduction. With one canonical angular mode and two equal potential contributions the earlier tree result follows under its other assumptions. Averaging the two costs instead of adding them would halve the curvature. Normalizing a kinetic term and a potential in different ways requires an explicit reason.

## 9. Partial agreement can be solved before picking a scale

Here is a finite experiment with the same idea as the [shared-reference elimination](Many-Centrades.html#shell). For record $s$ let $P_s$ now denote the **real orthogonal projector on the measured curvature components**, a matrix on 24 real entries. For a single measured phase its unit row is $v_s=u_s\otimes(-1,\mathbf m_s)/\sqrt2$ and $P_s=v_s v_s^T$. Denote $A=\langle P_s\rangle$ with normalized record weights. Let $X$ be the retained test field. Permit distinct auxiliary completions $Y_s$ of the same observed components, $P_sY_s=P_sX$. Minimize

$$
C=\langle\|Y_s\|^2\rangle+
k\langle\|Y_s-\bar Y\|^2\rangle,\qquad \bar Y=\langle Y_s\rangle,\quad k\ge0 .
$$

At $k=0$ each realization completes its own record. Large $k$ favors a common field even for the invisible components. Variation perpendicular to the measured directions gives

$$
Y_s=P_s X+\frac{k}{1+k}(I-P_s)\bar Y,\qquad
\boxed{\bar Y=(1+k)A(I+kA)^{-1}X.}
$$

For the minimized value, stationarity allows $Y_s$ in the first slot of the quadratic pairing to be replaced by the common feasible field $X$. The variance of a common field is zero. Hence $C_{\min}=X^T\bar Y$. Each eigenvalue $a$ of the measurement matrix becomes $(1+k)a/(1+ka)$. An exact missing direction stays missing at all strengths. With a full-rank ensemble the hard limit gives the original unit norm.

For the isotropic complete phase construction $A$ has eigenvalues $1/12$ and $1/36$, with multiplicities 6 and 18. If one record instead retains all six components along a single internal line, these become $1/2$ and $1/6$. Write $d=1$ or $6$ for those choices. The observable ratio becomes

$$
\boxed{\sin^2\theta_W(k)=\frac{12+dk}{48+2dk},\qquad
\omega(k)=\frac{12}{24+dk}.}
$$

This specific rule gives $1/4\le\sin^2\theta_W\le1/2$ including the limit. Increasing agreement among hidden **completions** moves toward the bare metric. Increasing a common **trace penalty** in the earlier model moved the angle the other way. The two operations can now be distinguished.

Apply the same dimensionless variance penalty to two equally weighted scalar magnitudes. Multiplying their mean energy by two gives $X_1^2+X_2^2+(k/2)(X_1-X_2)^2$. Fix the active one and minimize over the other,

$$
\boxed{L(k)=\frac{k}{2+k}.}
$$

The normalized variance convention and reusing one $k$ across the two sectors are hypotheses. The two equations are a joint restriction under those hypotheses. They show why setting $L=\omega$ was unjustified. Agreement at the level of a lossless swap should instead be tested as a separate $L=1$ branch. See the [scale and scalar tests](Scale-Test.html) for both outcomes.

## 10. Where the derivation stands

| Test | Verdict |
|---|---|
| Can a single mixed term predict the gauge metric on its own? | The original local variation admits extensions with zero mixed cost. A new rule about records is needed. |
| Can pure phase readings fix a gauge ratio? | Yes, conditional on the quadratic cost and target symmetry. The block trace implies a quarter. |
| Does an arbitrary collection of celestial planes work? | No. One directly identified lane gives rank 21. Calibration changes can restore isotropy only if their relative information survives. |
| Can one keep an unbroken photon and a common scalar magnitude? | Yes. A doublet and its determinant-adjusted conjugate give a concrete example. Two independent equally charged active columns fail. |
| Does the massless photon guarantee a pure electromagnetic solution? | The fixed quadratic model passes. In the proposed readjusting ensemble, an electric Coulomb profile also sources a Z response at cubic order in field strength. |
| Is the Higgs normalization fixed too? | No. The projected angle, scalar response, angular geometry, quartic and matching prescription need separate tests. |
| Does the matching exercise define a new energy threshold? | No. The companion estimates how large an additional correction would be needed. |

**A conditional response would give an independent test.** Given a specified microscopic ensemble, build $A$ from its returning phases, calculate its entire spectrum, and measure how a small change in one active magnitude propagates into the complementary one. Computing the size and sign of a scalar threshold from that same ensemble would be a new test. Replacing the missing response by the value needed to match the Higgs would be circular.

### Provenance and checks

* Supplied brief, especially Entries 162, 175, 177, 184, 487, 620, 674–678, 706–709, 728 and 767–768. Field guide §§XXII.9, XXIII.8–10, XXIV.4–5, XXVI.11–12, XLII.133, .154–156. The earlier quarter in §XLII.154 assumes an orthogonal pair in a larger parent with matching left and right couplings. The present photons have overlap $1/2$ in the minimal comparison frame. These are distinct models.
* [Roy and Scott](https://arxiv.org/abs/quant-ph/0703025) give the design mathematics. [Baez and Huerta](https://arxiv.org/abs/0904.1556) discuss exterior-algebra organizations of particle representations. The quarter value also appears in [Dimopoulos and Kaplan](https://arxiv.org/abs/hep-ph/0201148) and [Aydemir, Minic, Sun and Takeuchi](https://arxiv.org/abs/1304.6092) by different arguments. No claim of priority for the fraction or the exterior-algebra machinery is intended.
* Run [line_records.py](checks/line_records.py) with Python, NumPy and SciPy. It constructs actual matrices from the planes and axes, checks all 24 eigenvalues, verifies the finite record counts, the matter maps, the photon count, the variational solutions, the fourth-order orientation term, and the neutral variations. [record_running.py](checks/record_running.py) contains the separate running test.

