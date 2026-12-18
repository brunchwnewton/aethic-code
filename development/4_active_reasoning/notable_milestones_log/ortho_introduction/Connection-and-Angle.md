# What selects the connection and the weak angle?

*Projective Gravity P1 · 18 December 2026 · Field equations, conditioning and the two-sine potential*

**There are two different questions about the same diagonal matrix.** Why do the electromagnetic slots contain those functions? And what angle separates the two slots once their gauge fields have canonically normalized kinetic energy? The stationary equations answer much of the first question while leaving the second free.

**Reading routes.** For the numerator, start with [the two clock forms](#forms) and [the mixed variation](#product). For the weak angle, try [the interactive comparison](#angle-lab), then read [the scalar test](#higgs). The [curvature calculation](#field) gives a second derivation that starts without guessing a potential. The [last section](#status) separates established results within P1 from hypotheses.

For a candidate derivation of the overlap, see [the single-line rule](Line-Records.html#phase) and [the change of localization](Line-Records.html#overlap). The [common-scale test](Scale-Test.html#running) quantifies the mismatch of the locked Higgs formula. The low-energy masses in this chapter illustrate a tree-level comparison.

## 1. Three choices hiding in one matrix

Set $\ell=1$. Use $x=\sigma$, $p=\alpha$, $r=\sin x$, $b=\sin p$, $s=r^2$, $t=b^2$, $h=\sinh^2y$, $j=\sinh^2\eta$, $S=s+h$, $T=t+j$, $U=j-h$. Here $r$ is a dimensionless sine scale. The Higgs angle later in the chapter is called $\beta$ to keep it distinct from $b$.

The [paired connection](Bi-EM-Action.html#result) in the constant-column gauge and one choice of orientation is

$$
\mathcal A_\star=
\begin{pmatrix}
d\,\tilde k/T&0\\
0&a\,k/S
\end{pmatrix},
\qquad
a=rb\cos x,\quad d=rb\cos p .
$$

Here $a,d$ name the two scalar numerators. In $d\tau$ the symbol $d$ is the exterior derivative. To read this display, follow a short path. Each diagonal entry consumes its own part of the displacement and returns a phase increment after multiplication by the coupling. An ordinary path sees only the lower entry. The matrix is a connection in a chosen frame, so it can look different in another gauge.

| Question | Where the answer comes from |
|---|---|
| Which one-form multiplies a numerator? | The metric gives two preferred null directions in the chosen stationary chart. Alignment with them is a physical restriction. |
| Which slot is occupied? | The orthogonal selector vacuum, scalar equations and matrix gauge equations. |
| Why $r\cos x$ rather than an arbitrary profile? | The intrinsic Maxwell equations on the rotating geometry. |
| Why is its coefficient $b$? | The mixed variation across the two rows, a neutral boundary condition and one normalization. |
| What fixes the relative gauge kinetic coefficients? | This solution leaves them free. Section 5 constructs a way to ask the records for them. |

### Why the one-forms are tangent to the geometry

The [first metric block](Doubled-Leaf-Metric.html#line) has a term $2k\,dx$ and no other $dx$ terms. Thus, for $L=\partial_x$ and any tangent vector $V$,

$$
g(L,V)=k(V)=V^\tau+hV^\varphi,\quad
k=d\tau+h\,d\varphi,\qquad g(L,L)=0 .
$$

Likewise $\tilde g(\partial_p,\,\cdot\,)=\tilde k=d\tilde\tau+j\,d\tilde\varphi$. This is the exact relation between the tangent vectors and their covectors. The angular term is already present in the metric. Neither null direction requires knowing the massive profile $D$. The metric components $g_{x\mu}$ are independent of $x$, so $\Gamma^\mu_{xx}=0$. These coordinate rays are affinely parametrized null geodesics. The statement uses the indicated congruence, not a claim that the split metric has only two null directions.

Another geometric clue is the row volume density $S$. The divergence of the radial congruence is $\partial_x\log S$. In the solution the lower slot is exactly

$$
\frac{a}{S}k=\frac{q_1}{2}\,(\nabla_\mu L^\mu)\,k,\qquad
q_1=b .
$$

This explains why $r\cos x=\tfrac12\partial_x S$ looks so natural. It is an identity after solving the Maxwell problem in this normalization of $L$. Rescaling the rays arbitrarily would change it. At the equator the expansion and this potential coefficient vanish, although the field generally does not.

### What varying the action fixes

The [full proposed action](Bi-EM-Action.html#action) includes two intrinsic gauge terms, two scalar kinetic terms, an orthogonalizing potential and a mixed comparison. Vary all components first. Inserting only a null potential into the action beforehand would erase some equations.

To fix conventions, the gauge curvature is $\mathcal F=d\mathcal A-ie\mathcal A\wedge\mathcal A$ and the scalar derivative is $D\Phi_i=d\Phi_i-ie\mathcal A\Phi_i$. The original action on a fixed background is

$$
I=\int d^8z\,ST\left[-\tfrac14\sum_i\mathrm{tr}(\mathcal F_{ii}^2)+\tfrac\zeta2\mathcal C^2-\sum_i\epsilon_i|D_i\Phi_i|^2-\mathcal V\right].
$$

The $ii$ components have both legs in row $i$. The signs $\epsilon_1=\mathrm{sgn}(U)$ and $\epsilon_2=-\epsilon_1$ compensate the row conventions. The potential $\mathcal V$ favors equal orthogonal columns. The mixed scalar $\mathcal C$ is defined in §2. The first variations give a gauge divergence with a scalar current and a central mixed current, together with a covariant scalar equation. The scalar current drops out of the clock equation on the branch considered here.

In the constant orthogonal vacuum, take stationary fields $Hk/S+L_2\tilde k/T$ with Hermitian matrices $H,L_2$ still unrestricted. Since $k^\sharp=\partial_x$ and $k^2=0$, the scalar equation on the first column $n_1$ gives $H_x n_1=0$. The polar equation gives $\partial_x(H_y/S)=0$. Acting on $n_1$ and varying $x$ then gives $H_y n_1=0$. The azimuthal equation eliminates the remaining constant on that column. Hermiticity kills the corresponding row too. Thus $H=aP_2$ and by exchange $L_2=dP_1$, with $P_i=n_i n_i^\dagger$.

The clock equation now reads $X P_2+J I=0$. The empty slot gives $J=0$, then the occupied one gives $X=0$. This separates the mixed comparison from vacuum Maxwell. The remaining [angular elimination](Bi-EM-Action.html#variation) gives $a_y=0$ and

$$
s_x a_x-s_{xx}a=0
\quad\Longrightarrow\quad
\partial_x(a/s_x)=0
\quad\Longrightarrow\quad
a=q_1(p,\eta)\,r\cos x.
$$

The second row similarly has $d=q_2(x,y)\,b\cos p$. The derivative argument uses intervals with $s_x\ne0$ and smooth continuation across a simple zero. The opposite-row factors are still free.

### Does the argument survive unequal weak couplings?

Yes, within this same stationary aligned class. In the unscaled connection convention the [two gauge kinetic terms](Paired-Electroweak.html#electroweak) act on each matrix divergence by

$$
\mathcal L(X)=Z_W(X-\tfrac12\mathrm{tr}(X)I)+Z_B\tfrac12\mathrm{tr}(X)I .
$$

We absorb common factors in the normalization. The positive coefficients must be constant on the patch for this proof. The map is invertible and commutes with the adjoint derivative. The polar and azimuthal equations have no scalar or mixed source there, so the old elimination holds. Once the inactive slot is gone the clock equation has $\mathcal L(P_2)$ and $I$ as its two matrices. The difference of diagonal entries of $\mathcal L(P_2)$ has magnitude $Z_W$. The matrices are independent. The radial current and commutator vanish as before. **The profile selection survives the split kinetic coefficients.** The same reasoning shows why measuring this stationary solution alone cannot fix their ratio.

## 2. How the mixed term becomes a generating function

Write $u=\log\tan(x/2)$ and $v=\log\tan(p/2)$. In this chapter $v$ is a coordinate only in §§2–4. What privileges a tangent of a half-angle?

On the round reference $dx^2+\sin^2x\,d\Omega^2$, a radial flow $w(x)\partial_x$ changes radial lengths at fractional rate $w'$ and transverse lengths at rate $w\cot x$. Equal rates demand $w'=w\cot x$. Up to scale the only such radial flow is

$$
R_x=r\partial_x=\partial_u,\qquad du=dx/\sin x .
$$

This translates $u$ and dilates the stereographic radius $\tan(x/2)$. The gnomonic radius $\tan x$ has a different dilation generator $\sin x\cos x\,\partial_x$, which vanishes at the equator. Carrying the round conformal generator into the interacting problem is a choice. We do not assume the massive rotating metric has that conformal symmetry.

The mixed term in the action is $\zeta\int ST\,\mathcal C^2\,d^8z/2$, where

$$
\mathcal C=bS\,\mathrm{tr}\mathcal F_{p\tau}
-rT\,\mathrm{tr}\mathcal F_{x\tilde\tau}.
$$

On our stationary aligned branch the trace removes the commutator. Since $S$ is independent of $p$ and $T$ independent of $x$,

$$
\boxed{\mathcal C=\partial_v a-\partial_u d .}
$$

Varying the two clocks and using matrix independence gives $\partial_p(ST\,bS\,\mathcal C)=\partial_x(ST\,rT\,\mathcal C)=0$. Hence $rbST\,\mathcal C=K(y,\eta)$. The expressions for $a,d$ imply $\partial_y\partial_\eta\mathcal C=0$. Applying this derivative to $K/(rbST)$ and clearing denominators gives a polynomial in the independently variable $S,T$ with constant term $S_yT_\eta K$. Thus $K=0$ by continuity on a regular product patch. This is the [integration-function test](Bi-EM-Action.html#product). Stationarity of a squared term alone would not have proved it.

### The short answer to the numerator question

The equation just obtained says the one-form $a\,du+d\,dv$ on the two radial variables is closed, holding the polar coordinates fixed. Locally there is a primitive $\Psi$ with precisely these numerator derivatives. Explicitly,

$$
\boxed{d_{\mathrm{rad}}\Psi=a\,du+d\,dv
=q_1\,dr+q_2\,db.}
$$

Both descriptions are the same differential. For instance $a\,du=q_1r\cos x\,dx/r=q_1\,dr$. This equality explains the appearance of the numerators *before* we know the product. The primitive on each radial patch is defined up to a function of the held variables.

Now $q_{1,b}=q_{2,r}$. Since opposite-row variables vary independently, each slope is a common constant. Neutral continuation for every opposite polar coordinate removes both offsets. The common scale and orientation fix the slope to one. Taking the primitive zero at a neutral boundary gives

$$
\Psi=\sin x\sin p,\quad
\partial_u\Psi=rb\cos x,\qquad
\partial_v\Psi=rb\cos p .
$$

The potential multiplies these slopes by $k/S$ and $\tilde k/T$. Using $d\Psi$ itself for the connection would erase the curvature. The radial differential and the clock one-forms do different jobs.

There is a useful converse. If the common flow were $w(x)\partial_x$, then $a\,dx/w(x)=q_1[r/w(x)]\,dr$. Requiring the **flux charge itself** to be conjugate to the sine radius recovers $w(x)=r$ up to common calibration. This is an alternative motivation for the chosen weight. It assumes exactly what the conjugate pair should be.

## 3. Can we obtain the field without guessing the potential?

Here is a second route. Its input is a property of the observable curvature, with a price made explicit. Work first in the ordinary chamber on one source-free electromagnetic row with parallel selector, stationary cyclic potentials in the constant-column gauge, and local coordinates away from singular surfaces. Impose

1. $T^{\mathrm{EM}}(L,L)=0$ along the chosen radial null direction.
2. $S F^{xy}=0$, the absence of a constant radial–polar flux component. The two corresponding source-free equations make this quantity constant on a row. Smooth reflection symmetry through $y=0$ suffices to set it to zero on a connected patch meeting that plane.
3. The electric branch, for example by reflection symmetry of $F$ through $y=0$.

The second row uses the exchanged conditions. In a chart not meeting its reflection plane they are branch data. These conditions concern the electromagnetic part of the stress. Empty space and stationarity alone do not force them. Alignment of electromagnetic fields with rotating geometries has [standard precedents](https://arxiv.org/abs/0707.0002). The following calculation is specific to the P1 blocks.

### From null stress to two components

Let $E=F_{x\tau}$. In the ordinary chamber the inverse metric gives

$$
4\pi T^{\mathrm{EM}}_{xx}
=\frac{(F_{x\varphi}-h E)^2}{SU}+\frac{U}{S} F_{xy}^2 .
$$

Use Gaussian units here. This is a sum of squares for $U>0$. Its vanishing forces the radial contraction of $F$ to be $E k$. The cyclic potentials give $F_{\tau\varphi}=0$. Write $B=F_{y\tau}$. The second condition above gives $F_{y\varphi}=-s B$. Thus

$$
F=E\,dx\wedge k+B\,dy\wedge(d\tau-s\,d\varphi).
$$

Here $B$ is a coordinate coefficient, not the hypercharge potential in §5. The zero condition works with the opposite overall row sign as well.

### Maxwell becomes one complex equation

Closure $dF=0$ gives $B_x=E_y$ and $S B_x=-s_xB-h_yE$. Raising indices gives $S(F^{x\tau},F^{x\varphi},F^{y\tau},F^{y\varphi})=(-sE,-E,hB,-B)$. Thus the two Maxwell divergences give $E_x=-B_y$ and $S E_x=-s_xE+h_y B$. All dependence on the mass profile has cancelled.

For $z=x+iy$ and $\mathscr E=E-iB$ the first equations are the Cauchy–Riemann conditions. The others say

$$
\partial_x\mathscr E=-\frac{s_x-i h_y}{S}\mathscr E
=-2\cot z\,\mathscr E,\qquad
\boxed{\mathscr E=\frac{C_1}{\sin^2 z}} .
$$

The constant on the row can depend on the other row. Reflection gives a real $C_1=q_1$. Choosing a complex constant more generally allows the duality-rotated branch. Near $z=0$ the leading behavior is $q_1/z^2$, the complex inverse square, with finite-curvature corrections beginning at $q_1/3$.

Integrate the electric branch and check the angular entry by differentiation. One representative of the **physical** ordinary potential is

$$
A_1=-q_1\operatorname{Re}\cot(x+iy)\,k
=-q_1\frac{r\cos x}{S}\,k .
$$

The factor in the denominator is $|\sin z|^2$. The numerator is the real part of $\cos z\,\overline{\sin z}$. The matrix slot is $-A_1$. Exchange $(x,y)\leftrightarrow(p,\eta)$ to get $A_2$. This derivation constrains intrinsic curvature without assuming a potential proportional to $k$. It replaces the original potential assumption with explicit stress and boundary data and assumes the pure selector sector.

### The full two-form

For this representative set $f_1=r\cos x/S$, $f_2=b\cos p/T$. The solution is diagonal, so its matrix commutator vanishes. Writing $d_1,d_2$ for derivatives along the respective rows, the full curvature is

$$
\mathcal F_\star=
\begin{pmatrix}
r\,d_2(f_2\tilde k)+dr\wedge f_2\tilde k &0\\
0& b\,d_1(f_1 k)+db\wedge f_1 k
\end{pmatrix}.
$$

The second term in **each** entry is a genuine mixed field. For example $S\,\mathrm{tr}\mathcal F_{p\tau}=r\cos x\cos p$ and $T\,\mathrm{tr}\mathcal F_{x\tilde\tau}=b\cos p\cos x$. The weighted difference vanishes while each can be nonzero. Freezing the complementary row removes all its legs. The remaining component is exactly intrinsic Maxwell.

## 4. What is unique, and where a square of two sines appears

### Can a hidden choice of clock zero change reciprocity?

Knowing the intrinsic fields leaves possible clock offsets. Consider the stronger check in the cyclic pure sector, still allowing a general stationary diagonal potential with the scalar pair parallel along its own rows. In the constant-column gauge the nonzero matrix clock components can be written

$$
a/S+u_0(p,\eta),\qquad d/T+v_0(x,y).
$$

An offset depending on the other row need not be a gauge choice on the whole pair. The extra mixed scalar is $bS\partial_p u_0-rT\partial_x v_0$. The same two mixed Euler equations hold. Now $\partial_h^2\partial_j^2\mathcal C=0$ on patches using $h,j$ as independent polar coordinates, since each term is at most linear in one of them. Apply it to $K/(rbST)$ and multiply by $rbS^3T^3$. The polynomial's constant coefficient is $4K$, hence $\mathcal C=0$ again. Smoothness extends the result across polar turning points.

Divide by $rb$. With $L=(\cos x,S/r)^T$ and $R=(\cos p,T/b)^T$ one obtains

$$
L^T\partial_p(q_1,u_0)^T=\partial_x(q_2,v_0)\,R ,
$$

where the pair on the right is a row. Each of $L,R$ spans a two-dimensional space when its own arguments vary. Evaluating at two independent values of $L$ first, then varying $R$, yields a constant matrix $M$ with

$$
\partial_p\binom{q_1}{u_0}=M R,\qquad
\partial_x\binom{q_2}{v_0}=M^T L .
$$

The off-diagonal entries in the charge derivatives would generate integrals of $T/b=b+j/b$ or $S/r=r+h/r$. Their primitives contain $j\log\tan(p/2)$ or $h\log\tan(x/2)$. Requiring finite neutral continuation for an open set of opposite polar coordinates rules out both logarithms. The one remaining common charge slope and the same boundary data give $q_1=b,\ q_2=r$ again. This conclusion requires that continuation of the family, which is stronger than a local condition away from zero.

The charge result therefore survives a larger class of potentials in the parallel sector. The **entire** eight-dimensional connection is still underdetermined. For example adding $\gamma p\,dx\,P_2$ preserves the row fields and $\mathcal C$ but changes the mixed curvature by $\gamma\,dp\wedge dx\,P_2$. A [mixed loop](Bi-EM-Action.html#controls) distinguishes the two. A full dynamical theory has to address this freedom.

### A direct meeting with Entry 177

Let both charge laws in a trial family have the same shape $q(z)$. The normalized mixed mismatch on the original aligned representative is

$$
\frac{\mathcal C}{rb\cos x\cos p}=q'(b)-q'(r).
$$

For the first quadratic departure $q(z)=z+\varepsilon z^2$ we obtain

$$
\boxed{\mathcal C^2=4\varepsilon^2 r^2b^2\cos^2x\cos^2p\,(\sin p-\sin x)^2.}
$$

The undivided identity also holds at the turning points. A quadratic charge function gives an exact unweighted difference of sines after removing the prefactor. Conversely a slope difference proportional to $b-r$ on every pair forces $q$ to be quadratic up to lower terms. For smooth general departures the mean slope of $q'$ supplies a variable coefficient.

This is an off-shell perturbation. The background $q(z)=z$ has zero mismatch. The two sine arguments here are spatial scales, while the Higgs proposal compares an internal field to a selected reference. The measure, prefactor, sign and dynamics of any passage between them are still missing. The equality supplies a specific comparison to investigate without identifying the two potentials.


## 5. What the Weinberg angle measures in a paired reading

Start with the two diagonal slots. In one putative four-dimensional comparison frame, let $F_+,F_-$ be test curvature amplitudes in the two charge directions. These are probes of a quadratic form. The original two row forms live on different tangent spaces and cannot be added before specifying a transport. We also need a fixed sign convention for the two photon generators.

The sum of the two slot directions is central and the difference is traceless. In **unscaled** connection variables the neutral kinetic norm for one polarization is proportional to

$$
Z_B(F_++F_-)^2+Z_W(F_+-F_-)^2,
\qquad Z_B=\frac1{g'^2},\quad Z_W=\frac1{g^2}.
$$

Use positive kinetic coefficients, or an equivalent Euclidean norm, when discussing angles. In canonical field coordinates ordered $(B,W^3)$, the unit photon directions are

$$
a_\pm=(\cos\theta_W,\ \pm\sin\theta_W),\qquad
\tan\theta_W=g'/g .
$$

Thus the same normalized overlap can be read two ways,

$$
\boxed{\omega=a_+\cdot a_-=
\frac{Z_B-Z_W}{Z_B+Z_W}=\cos 2\theta_W .}
$$

With these orientations **the opening between the two candidate photons is twice the weak angle**. Their normalized sum is the shared hypercharge direction $e_B$ and their difference picks out $W^3$. If the two slots have an isotropic matrix norm, $\omega=0$ and $\theta_W=45^\circ$. The observed pattern needs a split. This is an angle in a comparison of field responses, distinct from a spacetime rotation and from the angle between weak isospin axes.

### An explicit local conditioning hypothesis

Give each slot a response weight $K_0>0$. Suppose a collection of records additionally responds to the *sum* with weight $H\ge0$. Its quadratic cost for a single real test component is

$$
K_0(F_+^2+F_-^2)+H(F_++F_-)^2 .
$$

This is a Gram matrix. For example two readout vectors $(\sqrt{K_0},0,\sqrt H)$ and $(0,\sqrt{K_0},\sqrt H)$ realize it. Comparing coefficients gives

$$
Z_W=K_0/2,\quad Z_B=K_0/2+H,\quad
\omega=\frac{H}{K_0+H},\qquad
\boxed{\sin^2\theta_W=\frac1{2(1+H/K_0)}} .
$$

Increasing the common response brings the photon directions closer. At the earlier illustrative input $\sin^2\theta_W=0.23129$, the required $H/K_0$ is 1.16179. This inverts an input. An independent calculation of $H/K_0$ from admissible records would turn the formula into a prediction.

The trace in $\mathcal C$ makes the central direction a plausible place to investigate. There is a hard limitation. The mixed term squares **one** linear functional of mixed curvature. Even if a proposed reduction linearly maps this to a four-dimensional central field, one squared functional has rank at most one. An isotropic Euclidean Maxwell correction on all two-forms has rank six. A sum of such independent squared functionals would require at least six spanning responses with the correct normalization. Spatial rotations of purely electric probes alone span at most three. This is a necessary rank test for that mechanism, not a general count of particles or records in the theory. The sign, the Lorentzian continuation and the map to the intrinsic field also need derivation.

Averaging the two Higgs columns into a joint mass matrix would instead risk [losing the photon](Paired-Electroweak.html#photon). The matrix of gauge kinetic coefficients here can be positive definite while the gauge mass matrix has a kernel. They have different jobs.

### Carrying the reference through a hop

At a selected endpoint, compare a common direction $e_B$ to the chosen photon $a_+$. The [spotlight retention rule](Spotlight-Holonomy.html#reach) on an oriented plane minimizes a weighted sum of squared chord distances. With relative photon weight $0\le w\le1$ the minimizing unit direction is the normalized vector $(1-w)e_B+w a_+$. Its angle is

$$
\beta=\arg(1-w+w e^{i\theta_W}).
$$

For equal weights,

$$
\boxed{\beta=\theta_W/2,\qquad
\sin\beta=\tfrac12\|a_+-e_B\|.}
$$

Thus a half-angle can come from **two successive comparisons**. First recover the common direction of the two photons. Then compare that direction with one selected photon. Comparing the two photons equally only once gives $e_B$, not the nonzero half-angle. The second comparison is the ordinary privilege in this model. Choosing the other photon reflects the diagram and preserves the magnitude. No record principle yet fixes $w$ or maps this field-space comparison to a Higgs colatitude.

For equal weights the same bisector is the leading eigenvector of $(e_Be_B^T+a_+a_+^T)/2$. Its two eigenvalues are $(1\pm\cos\theta_W)/2$. The smaller one equals $\sin^2\beta$ and the larger equals $\cos^2\beta$. An unoriented projector average and an oriented vector average can give different answers for unequal weights. The explorer uses the oriented version.

<!--ANGLE_DEMO-->

## 6. The Higgs square and a mass test with two scalar columns

The archive's Entries 175, 177 and 184 and field guide §§XXIV.1–5 and XXVI.12 suggest a mismatch energy. In the colatitude convention, take a scalar angle $\vartheta$, canonical fluctuation $h_H=f_H(\vartheta-\beta)$ and $v_H=f_H\sin\beta$ on the first branch. Write

$$
V_{\mathrm{lit}}=f_H^2\mu^2(\sin\vartheta-\sin\beta)^2,\qquad
m_h^2=2\mu^2\cos^2\beta,\qquad
m_Z^2=\tfrac14g_Z^2v_H^2,\quad g_Z^2=g^2+g'^2 .
$$

The Higgs mass is the curvature in the canonical scalar direction. The Z mass comes from the gauge kinetic cost of moving the selector, $|D\Phi|^2$. Those are independent in the basic theory. In the half-angle model, the scalar target is half the chord from the common direction to the selected photon. The potential compares the field's sine to that chord length.

### Can the paired action supply the second factor?

Here is a new, conditional construction. It asks how much of the inactive scalar the chosen realization retains. Keep the orthogonality constraint of the paired potential. Use **one** canonically normalized angular mode on a round scalar space and **one** active weak doublet in the four-dimensional gauge kinetic response. The other scalar magnitude can respond algebraically. Write

$$
s_i=\Phi_i^\dagger\Phi_i,\quad s_0=v_H^2/2,\quad
s_1=f_H^2\sin^2\vartheta/2,\quad X_i=s_i-s_0 .
$$

For a unit doublet direction $n$, use the four coupling-weighted generators $G_A=(g\sigma_1/2,g\sigma_2/2,g\sigma_3/2,-g'I/2)$. The real vector $n^\dagger\boldsymbol\sigma n$ has length one. Hence

$$
\sum_A (n^\dagger G_A n)^2=\frac{g_Z^2}{4}.
$$

**Trial rule.** Assign each column its own squared change in gauge-generator expectation along its magnitude, with the usual quadratic factor $1/2$. This is gauge invariant after summation and yields
$\frac12\sum_A(X_i n_i^\dagger G_A n_i)^2=\lambda X_i^2$, with $\lambda=g_Z^2/8$. It fixes the quartic coefficient *by an extra prescription*. Gauge invariance by itself allows any positive $\lambda$. After simplification the expression extends to zero column norm. The potential contains two separate squares. Summing the two moment vectors before squaring would introduce interference and change the prediction.

Add a positive cost for disagreement of the magnitudes,

$$
V=\lambda(X_1^2+X_2^2)+\kappa(X_1-X_2)^2,\qquad \kappa\ge0 .
$$

The initial pair of squares has the form already present in the bi-EM action. The matching to $g_Z$, the common angular geometry and the last cost are new hypotheses. This is a test of the selected scalar sector, not a derivation by integrating the full split-signature theory.

Vary $X_2$ at fixed $X_1$. The answer and the induced potential are

$$
L=\frac{\kappa}{\lambda+\kappa},\qquad X_2=L X_1,\qquad
V_{\mathrm{eff}}=\lambda(1+L)X_1^2 .
$$

The kinetic normalization is crucial. With the one canonical angle specified above,

$$
\boxed{\frac{m_h^2}{m_Z^2}
=\frac{8\lambda}{g_Z^2}(1+L)\cos^2\beta
=(1+L)\cos^2\beta\quad\text{under the trial rule}.}
$$

The second scalar can be absent as a propagating weak doublet and still contribute to the curvature of the potential. If two equal kinetic coefficients followed the same radial motion, the canonical normalization would also change. If both independent columns entered the gauge mass operator with nonzero weights the one-photon assumption would have to be rechecked.

### The fully shared magnitude

For $X_2=X_1$ as a hard condition, or $L\to1$, we obtain the archived **smooth** square,

$$
V_{\mathrm{lock}}=\frac{g_Z^2 f_H^4}{16}
(\sin^2\vartheta-\sin^2\beta)^2
=\frac{[m_Z^2(\vartheta)-m_Z^2(\beta)]^2}{g_Z^2},
\qquad m_Z^2(\vartheta)=\frac{g_Z^2 f_H^2}4\sin^2\vartheta.
$$

This is an explicit cost for moving away from the selected neutral mass squared. Near $\beta$ it has the same curvature as the literal square with $\mu=m_Z$. For equal directional weights it gives

$$
\boxed{\frac{m_h^2}{m_Z^2}=2\cos^2\beta=1+\cos\theta_W .}
$$

In this trial the smaller eigenvalue above sets $v_H^2/f_H^2$ and twice the larger gives the mass-squared ratio. This offers a mechanism for the normalization in place of setting $\mu$ directly. It still requires equal directional weights, a map to the scalar angle, one active kinetic normalization, the generator-norm coefficient with no extra potential terms, and two equally counted, locked magnitude costs. The mass measurement alone cannot separate this mechanism from a change in the quartic. For example $L=0$ and $\lambda=g_Z^2/4$ give the same curvature as the hard limit at $\lambda=g_Z^2/8$. The original independent scalar squares alone let the second scalar relax. They give $L=0$ under this reduction.

### Test the tempting shortcut

Take $\sin^2\theta_W=0.23129$, $m_Z=91.1876$ GeV as illustrative inputs and $w=1/2$. The masses below use a fixed Z scale to display ratios.

| Magnitude response | $m_h^2/m_Z^2$ | Illustrative $m_h$ |
|---|---:|---:|
| Independent, $L=0$ | 0.93838 | 88.33 GeV |
| Use the same normalized overlap for everything, $L=\omega$ | 1.44269 | 109.53 GeV |
| Hard common magnitude, $L=1$ | 1.87676 | 124.92 GeV |

The direct one-number interpretation fails this benchmark. Recovering the old relation requires the magnitudes to agree much more strongly than the photon directions do, or another change to the assumptions. At fixed couplings and equal directional weights even the hard limit is slightly below a 125.1 GeV reference. These are tree-level comparisons. The weak mixing angle depends on scale and convention. Pole masses and running couplings need radiative matching before this can be a precision test. A varying $H/K_0$ in the explorer compares dimensionless scenarios and does not hold every measured electroweak input fixed.

### Same curvature, different Higgs interaction

At equal mass the ratio of the locked potential to the literal one with $\mu=m_Z$ is

$$
\frac{V_{\mathrm{lock}}}{V_{\mathrm{lit}}}
=\left(\frac{\sin\vartheta+\sin\beta}{2\sin\beta}\right)^2 .
$$

Its limit at the first minimum is one. Its slope there is nonzero. With standard normalization $\kappa_\lambda=v_H V'''(h_H=0)/(3m_h^2)$ this gives

| Shape | $\kappa_\lambda$ at the first minimum | Example |
|---|---|---:|
| Literal two-sine square | $-\sin^2\beta/\cos\beta$ | $-0.064$ |
| Smooth locked square | $\cos(2\beta)/\cos\beta$ | $+0.905$ |

Both give the same single-vector coupling modifier $\cos\beta\simeq0.969$ in the round scalar geometry. The smooth potential is regular at vanishing doublet magnitude. The literal modulus potential has a cusp there when continued as a function of the Cartesian scalar components. Both colatitude models require addressing the second minimum on a full sphere. The archive's latitude convention would instead give the much smaller vector coupling $\sin(\theta_W/2)$. The earlier caution in §XXIV.4 about joint experimental fits applies.

## 7. How local can the angle be?

There are two senses of “local”. Different centrades can supply different effective comparisons. A single solution with couplings that change from event to event obeys more demanding equations.

### A restriction from the actual rotating solution

Let $Z_B(z),Z_W(z)$ be smooth coefficients of the two unscaled curvature terms, common to both rows. Keep the same diagonal connection, parallel selectors, source-free intrinsic fields and $\mathcal C=0$. In this test the coefficients are prescribed scalar functions, with no other currents or new derivative couplings. Project each equation into its trace and traceless parts. Both parts of the occupied projector are nonzero. The unweighted divergence already vanishes, leaving, for $A=B,W$,

$$
F_i^{\mu\nu}\partial_{i\mu}Z_A=0 .
$$

For the field of §3 the determinant of the covariant matrix is $(S E B)^2$ on the first row, with the corresponding exchanged formula on the second. Here $B$ is again the polar field coefficient. It is generically nonzero away from symmetry loci in the rotating charged family. Each nondegenerate row forces both coefficients to be constant along its four coordinates. When both are nondegenerate on a dense open set, continuity forces **constant coefficients on a connected paired patch**. Degenerate spherical or uncharged sectors require their own test. A generic inhomogeneous angle in this minimal theory requires altered fields, additional sources or a different reduction.

This is a statement about preserving the given background. It does not forbid different effective coefficients after changing realization, ordinary quantum running, or new dynamics in which the background responds. It explains why simply writing $\theta_W(x)$ in the old formulas misses terms.

### A test after a hop

Assume a supplied transport identifies the canonical hypercharge axes and compares the two weak axes $m_s,m_t$ with relative angle $\delta$. In that frame a carried photon and a local Z have directions $a_s=(\cos\theta_s,\sin\theta_s m_s)$ and $z_t=(-\sin\theta_t,\cos\theta_t m_t)$. Their overlap is

$$
z_t\cdot a_s=\sin(\theta_s-\theta_t)-
2\cos\theta_t\sin\theta_s\sin^2(\delta/2).
$$

Changing the weak angle enters at first order in amplitude. Changing only the axis starts at second order about coincident axes. Exchanging the axes at equal couplings recovers $-\sin 2\theta_W$. Transporting every observable together by a gauge change has no measurable effect. An independent reference that survives the hop is essential. The formula is a projection in a shared comparison frame, not a transition probability or a dynamical conversion rate.

The earlier [Z propagation test](Paired-Electroweak.html#gravity) changes a massive kinetic coefficient after selecting a vacuum. A visibility filter changes residues. The calculation here concerns the direction and normalization of the neutral gauge fields before that step. None of these three operations implies either of the others.

## 8. What to keep and what to test next

| Standing | Result |
|---|---|
| Keep within P1 | Paired complex lines, the two intrinsic Maxwell fields, their exact common stationary solution and the distinction between a selected field and its projection into a detector. |
| Stronger than a numerical fit | The field derivation from null stress and the electric branch, the constant kinetic split proof and the independent clock-offset check all explain which assumptions actually matter. |
| Useful constraint on conditioning | A single squared mixed comparison cannot by itself supply a full isotropic central kinetic correction under a linear reduction. The exact rotating solution also constrains local coupling gradients. |
| Promising trial | A common record response, a second directional comparison and a shared scalar magnitude give separate, testable roles to the weak angle, its half-angle and the Higgs curvature. |
| Set aside as deductions | Neither the stationary Maxwell solution nor a rotation among centrades fixes the observed coupling ratio. The same overlap used for the scalar response misses the mass benchmark. One successful mass ratio cannot settle the cubic interaction. |

**Next concrete calculation.** For each independently defined localization, transport a basis of six test two-forms through the proposed closing. Vary both diagonal slots and measure the resulting quadratic cost after eliminating the allowed complementary perturbations. Extract the even and odd eigenvalues and check isotropy, positivity and one photon. Separately perturb the active scalar norm and compute the other norm's minimizing response. This measures $L$ without using a Higgs mass. A rule that cannot supply both responses has not yet derived the proposed electroweak sector. The charged weak currents, chiral representations, mixed modes and quantum corrections remain independent tests.

### Sources and verification

* Research brief, especially Entries 162, 175, 177, 184, 354, 674–675, 728 and 767–768. Field guide v45.6 §§XXIV.1–5, .24–26, XXVI.12 and XLII.133, .153–154. The smooth square and the contrast of cubic couplings are already in §XXIV.4. The proposed two-column normalization, kinetic comparison and height of the mixed perturbation are tests developed here.
* Standard comparisons use the PDG [electroweak review](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf), including Eq. 10.28 and the scale dependence of the angle, and the [Higgs review](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-higgs-boson.pdf), including the individual mass measurements and discussion of composite models. No likelihood fit is performed.
* The collection includes [connection_angle.py](checks/connection_angle.py) for the radial stress, Maxwell equations, curvature rank, kinetic split, clock-offset calculation, scalar reduction, cubic derivatives and numerical controls. The original [paired checks](checks/bi_em_action.py) cover the matrix variation. Run both with Python, SymPy and NumPy.

