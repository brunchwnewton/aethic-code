# Celestial lanes from the full space

**Cubic foundation v0.9.** For a transverse frame above a chosen direction and its two geometric phases see [polarization and momentum](Spin-at-a-Node.html#light).

**Entry 841.** The [relative phase bundle](Lane-Descent.html#sky) supplies a separate twistor reading of the lanes. The starting objects and the forgotten data differ.

*Entry 767 · 17 December 2026 · A construction on P1 and a test of localization*

**A ray can have two different kinds of depth.** One measures how far a round ray misses a reference node. The other concerns how much an event can move in the complementary row. The two are related on a useful family of null directions. Identifying them everywhere would erase celestial distances that we want to keep.

The calculation below starts from the eight-dimensional metric. It gives a local map onto the familiar lane pairs, an exact optical calculation on a family of P1 rays and a way of holding the source while keeping its reaction. The first needs a frame choice. The second follows from the metric. The third is a proposed dynamics for testing the sliding localization idea. Law I is unchanged.

| Question | Result |
|---|---|
| Can the full null cone supply the old total celestial space? | Yes, locally and surjectively after a choice of frames. Two more continuous parameters survive above a generic pair. |
| What replaces a scalar gnomonic radius under uneven focusing? | A matrix of Jacobi responses. For a principal P1 ray the entire ordinary block is still exactly the tangent law. |
| Can a change of coordinates keep all rays on a fixed-source slice? | No. There is a null counterexample even at the double quarter turn. |
| Can a family of dynamics do it? | A relative scaling has an exact constrained endpoint. It retains hidden momenta. |
| Can the residue depend on the localization? | Yes in a finite model. Which pole a detector loses depends on what it reads. Exact charge neutrality requires a protected channel. |

The [complex modes chapter](Modes-and-Centrades.html) constructs candidate real backgrounds and tests what hopping can recover. [Several centrades](Many-Centrades.html#boundary) connects each anchor graph to this chapter’s two lanes.

The [spotlight calculation](Spotlight-Holonomy.html#calibration) compares the ordinary–ortho identifications carried between localizations. The graph of ordinary background choices is only part of the specification of a paired eight-dimensional spotlight.

A [test with both lanes](Line-Records.html#planes) uses them as oriented curvature probes. Calibrating one lane directly as a weak axis loses three components. The [overlap calculation](Line-Records.html#overlap) shows a way to restore them.

The [metric weight](Doubled-Leaf-Metric.html#references) is $\lambda=\cosh^2(\xi/2)$ on the primary branch. Its mass coefficient is $2\lambda-1$.

[Entry 787](Cubic-785-787.html#spires) separates local angular precision from the ability to carry a label along a spire.

## 1. Two lanes in one eight-dimensional null direction

Work in the ordinary chamber $U>0$ of the [P1 metric](Doubled-Leaf-Metric.html#line), with the ordinary row $g$ and complementary row $b$. Throughout, lengths in the equations are in units of $\ell$ unless displayed otherwise. On exchange of chambers exchange the roles of the two rows.

Choose an ordinary clock and spatial triad, a complementary axis and triad, and a relative alignment of the triads. In the resulting orthonormal frames write a tangent vector as $(t,\mathbf x;w,\mathbf z)$. Here $t,w$ are frame components. The null equation is

$$
-t^2+|\mathbf x|^2+w^2-|\mathbf z|^2=0.
$$

One explicit frame uses $e^+=k$, $e^-=d\sigma-Vk/(2S)$, $f^+=\tilde k$, $f^-=d\alpha-N\tilde k/(2T)$. Take $t=(e^--e^+)/\sqrt2$, $x_1=(e^-+e^+)/\sqrt2$, $w=(f^-+f^+)/\sqrt2$, $z_1=(f^--f^+)/\sqrt2$ evaluated on the vector. The other components are the square-root-scaled angular forms in the two metric blocks. These are local axes. The metric does not specify a unique observer or a unique alignment.

### From a split null cone to a round ray

Group the components as $p=(t,\mathbf z)$ and $q=(w,\mathbf x)$. Their Euclidean lengths are equal. Divide by that common length. Positive null rays at a point thus form $S^3\times S^3$. Unoriented lines also identify $(p,q)$ with $(-p,-q)$. No universal future is assumed in signature $(4,4)$.

For $q\ne\pm p$, form the oriented plane $P=\operatorname{span}^{+}(p,q)$ in the identified four-space. Its intersection with the unit sphere is an oriented great circle. With $L=\sqrt{1-(p\cdot q)^2}$, define

$$
\boxed{
\mathbf J=\frac{t\mathbf x-w\mathbf z}{L},\qquad
\mathbf K=\frac{\mathbf z\times\mathbf x}{L},\qquad
a=\mathbf J+\mathbf K,\quad b_{\mathrm{lane}}=\mathbf J-\mathbf K .}
$$

Here the components are normalized with $p,q$. In what follows $b_{\mathrm{lane}}$ denotes a lane label and $b$ continues to mean the metric block. The two terms are the components of the normalized area bivector. Its simplicity gives

$$
\mathbf J\cdot\mathbf K=0,\qquad
|\mathbf J|^2+|\mathbf K|^2=1.
$$

So both lanes are unit vectors. In quaternion language the axes are the imaginary parts of $q\bar p$ and $\bar p q$ divided by $L$. Orthogonalizing the pair gives exactly the field guide's two Hopf axes. Conversely every oriented plane has a positive orthonormal basis $(p,q)$ and therefore an eight-dimensional null lift. Both lanes survive simultaneous sign reversal.

**How much does the frame matter?** Before normalization take $t=1$, $w=0$, $|\mathbf z|=1$ and $|\mathbf x|=\sqrt2$. Align the triads so that $\mathbf z$ and $\mathbf x$ are parallel. The lanes agree. Turn just the comparison of the triads so that these vectors are perpendicular. The same split norms now give $d=45^\circ$. A simultaneous rotation of both triads preserves $d$. The pre-resolve proposal needs a way to select the relative alignment, possibly using a shared set of recorded axes. The P1 null condition alone leaves it free.

The map is undefined on the two parallel loci $p=\pm q$. Different approaches to either locus can give different limiting planes. Choosing an extension there would add information.

### The two parameters that total celestial space forgets

Every positive basis of unit vectors in a fixed plane is specified by the starting angle of $p$ and the oriented separation $\delta\in(0,\pi)$ from $p$ to $q$. For positive rays the generic fiber is $S^1\times(0,\pi)$. The simultaneous sign quotient halves the period of the first angle. An explicit split boost

$$
(p',q')=(p\cosh v+q\sinh v,\ p\sinh v+q\cosh v)
$$

preserves the split norm and the wedge. Setting $\tanh 2v=-p\cdot q$ makes the pair orthogonal before the common renormalization. Rotating an orthonormal basis within the plane then changes the starting angle. The boost is a linear operation on the paired frame. The in-plane rotation here is a basis choice on orthogonal representatives.

| Data at a fixed event and chosen frame | Generic dimension | What is lost on the next step |
|---|---:|---|
| Full null direction | 6 | Starting angle and separation of the two four-vectors |
| Total celestial space $S^2_L\times S^2_R$ | 4 | Twist of $\mathbf K$ about $\mathbf J$ |
| Celestial space proper, the $\mathbf J$ ball | 3 | Depth if only the direction is recorded |
| Sky of directions | 2 | — |

The guide's which-path rule keeps $\mathbf J$. Over its interior away from zero the forgotten twist is a circle. At $|\mathbf J|=1$ the pair agrees and at $\mathbf J=0$ an entire sphere of antialigned pairs remains. This is a stratified quotient. With the guide's supplied two-forms $\Omega_\pm=(\omega_a\pm\omega_{b_{\mathrm{lane}}})/2$, the symmetric form gives the moment map $\mathbf J$ and its depth spheres. The antisymmetric form retains phase information. The split metric alone has not supplied either measurement statistics or a phase normalization.

### Why a lane pair cannot yet predict the entire flight

Compare the [exact affine rays](Leaf-Dynamics.html#paired) with velocity $\partial_\sigma+c\partial_\alpha$, $|c|<1$. In the frame above $p\propto(1,c\mathbf e_1)$, $q\propto(c,\mathbf e_1)$. The **same two agreeing lanes** result for every $c$. Nevertheless $\alpha$ changes at rate $c$ and, at fixed $\dot\sigma=1$, the Ricci contraction is $2(1+c^2)$. The lift carries information needed for propagation. The null directions are local data, distinct from a space of unparametrized geodesics or the Law I gravity base.

## 2. Gnomonic lines, reference nodes and uneven matter

Take the round reference node to be the real quaternion $1$. Let $\cos d=|\mathbf J|$, $\sin d=|\mathbf K|$, $0\le d\le\pi/2$. Away from $\mathbf J=0$, set $n=\mathbf J/|\mathbf J|$. In the old gnomonic coordinates $\mathbf X=\ell\,\mathbf v/v_0$ on $[v_0:\mathbf v]$, the plane gives the straight line

$$
\boxed{
\mathbf X=\mathbf X_\perp+\lambda_{\mathrm{line}} n,\qquad
\mathbf X_\perp=\ell\,\frac{\mathbf J\times\mathbf K}{|\mathbf J|^2},
\qquad |\mathbf X_\perp|=\ell\tan d .}
$$

Indeed the plane has orthonormal generators proportional to $(1,\mathbf X_\perp/\ell)$ and $(0,n)$. The nearest spherical point is at angle $d$. In the directed line, $\mathbf K$ keeps the side on which the ray passes the observer. Celestial space proper keeps the impact magnitude and the direction. An impact magnitude is **not a source's distance along the ray**. A source or travel parameter is needed for that. At $\mathbf J=0$ the line lies in the projective plane at infinity.

This also recovers the guide's complex direction $(n-i\,n\times\mathbf K)/|\mathbf J|$. Its complex bilinear square is one. The invisible twist rotates the imaginary part, whose magnitude is $\tan d$. It need not be the same variable as the complementary coordinate $\eta$ of a source.

### The local sky can close without collapsing the distant sky

If a null ray is confined to the ordinary row, $w=\mathbf z=0$. At the reference node the two axes agree. At another unit quaternion $A$ insert the local plane by left multiplication, $P\mapsto A P$. A local agreeing pair $(n,n)$ becomes

$$
(a,b_{\mathrm{lane}})=(A n\bar A,n).
$$

The incidence condition $a A=A b_{\mathrm{lane}}$ is unchanged under $A\mapsto-A$. The union of these node skies recovers all lane pairs on the round background. For example take $A=\cos\chi+m\sin\chi$ for a unit imaginary quaternion $m$ perpendicular to $n$. For $0\le\chi<\pi/2$ the same ray has zero local split and impact $\ell\tan\chi$ relative to the original observer. At $30^\circ$ this is $\ell/\sqrt3$.

**This is the key to a local flattening.** Closing the ortho freedom at the emitting node can coexist with nonzero depth at the receiving reference. Collapsing all rays around a single privileged origin would destroy that distinction. On a curved P1 region one still needs a transport prescription for comparing the frames. The background calculation is exact.

A chosen lift supplies the old left and right paths $\exp(sa)A$ and $A\exp(s b_{\mathrm{lane}})$ at unit radius. Their chord separation is $2\sin d_A|\sin s|$ in units of $\ell$, where $2d_A$ is their angle at $A$. For a moving pair one can integrate $L'=a(s)L$, $R'=R b_{\mathrm{lane}}(s)$ after choosing the carried frames. Coincidence at another node is then a boundary condition. There is no new dark-normal or galaxy-flux prediction here.

### Transporting the guide's matter-adapted chart

For the second moment $M=\int XX^T\,d\rho/\int d\rho$ of the normalized embedded matter, the field guide retains a shape adjustment in the supported directions. If its chosen chart uses an invertible matrix $A_M$, apply it directly to the lift. Replace $p,q$ by $A_Mp,A_Mq$, or the bivector by $(\Lambda^2 A_M)(p\wedge q)$ and renormalize its area. Use the plane formula again. A common rescaling of $A_M$ has no effect. The result is independent of the choice of basis for the plane.

The signature alone supplies no positive matter distribution. The observer, the matter weighting and the supported shape adjustment are inputs. Two point masses supply rank at most two in the four-dimensional embedding. They cannot determine the full chart. The guide's unsuccessful absolute scale prescription stays retired. This handles anisotropic **representation**. Resolving unequal dynamical focusing is a separate calculation.

### Building the shape tensor from full-space data

Let $d\nu$ be a positive normalized distribution of full events and nondegenerate null lifts, carried into one calibrated reference frame. The measure must weight the intended matter or source ensemble. Flux-weighted rays can give a different answer. With $W=[p\ q]$ the projector onto the ray plane is

$$
\Pi_P=W(W^T W)^{-1}W^T.
$$

If a source is completely unresolved along its great circle, average its unit position $X$ uniformly on that circle. Two elementary angular integrals give $\langle XX^T\rangle_P=\Pi_P/2$. The simplest basis-independent shape tensor is therefore

$$
M_{\mathrm{circle}}=\frac12\int \Pi_P\,d\nu .
$$

It is insensitive to the two lift parameters. It has trace one, and **no eigenvalue can exceed one half**. Consequently this prescription can never reproduce the second moment of a highly localized source approaching $AA^T$, whose top eigenvalue approaches one. A pair of complementary planes of equal weight would even give $I/4$.

What restores the missing information is a conditional location distribution $d\pi_{\mathcal L}(X\mid P)$ on each circle. Use $M_{\mathcal L}=\int\!\int XX^T d\pi_{\mathcal L}\,d\nu$ after calibrating the planes. Concentration at the source node or its antipode recovers the original matter moment, provided the same source weights are used. The sign is immaterial. This is one concrete place where losing the location of a determinate node changes the gnomonic reading even when every celestial lane pair is left untouched. Transfer to a curved region still requires the frame transport and the distribution of incidence locations.

## 3. The gnomonic law for a bundle of nearby rays

A ray has a transverse space $k_0^\perp/\langle k_0\rangle$ for null tangent $k_0$. In signature $(4,4)$ the induced nondegenerate space has signature $(3,3)$. A parallel basis gives six transverse coordinates for a deviation. Write the Jacobi equation with the curvature sign fixed by unit round focusing,

$$
Y''+\mathcal R(u)Y=0,\qquad \mathcal R Y=R(Y,k_0)k_0 .
$$

Let $C$ have initial value $I$ and derivative zero, and $B$ have value zero and derivative $I$. They carry initial offset $y_0$ and initial slope $v_0$ into $Y(u)=C y_0+B v_0$. On a patch with invertible $C$ define

$$
\boxed{\mathcal G(u)=\ell\, C(u)^{-1}B(u).}
$$

This order has operational meaning. An initial offset $y_0=-\mathcal G v_0/\ell$ exactly cancels the effect of the initial slope at the target. The matrix acts in the initial screen, and the final basis cancels. In an isotropic unit-curvature plane it is $\ell\tan u$ times the identity. It generalizes the scalar ratio of reduced length to geodesic scale in [Karney, §8, equation 65](https://arxiv.org/pdf/1109.4448). For the underlying bundle formalism compare [Uzun, §§3–4](https://arxiv.org/abs/1811.10917).

Near the source,

$$
\mathcal G/\ell=u I+\tfrac13 u^3\mathcal R(0)+O(u^4).
$$

Different focusing in different directions already enters at cubic order. In general this is a local response along a specified ray with a specified affine normalization. It need not integrate to a common coordinate map for every ray. Zeros of $\det C$ are failures of this chart. Zeros of $\det B$ test point-source refocusing. They answer different questions.

### An exact result for the interacting P1 metric

Choose the affine principal ray $k_0=\partial_\sigma$ with $\sigma=\sigma_0+u$ and all other coordinates fixed. The [metric notation](Doubled-Leaf-Metric.html#line) gives $S=\sin^2\sigma+h$, $T=\sin^2\alpha+j$, $h=\sinh^2y$, $j=\sinh^2\eta$, $U=j-h$. The screen is an ordinary angular pair and the full complementary block. In a parallel screen frame,

$$
\boxed{
\mathcal R=I_2\oplus F(u)\,\mathcal N,\qquad
F(u)=\frac{D_{\sigma\sigma}(\sigma_0+u,\alpha)}{2T},
\quad\mathcal N=\partial_\alpha\otimes\tilde k,
\quad\mathcal N^2=0 .}
$$

This identity holds for either smooth P1 profile on the regular chamber. $\mathcal N$ is nonzero, of rank one. The tensor $\mathcal N$ here differs from the scalar $N=D+h$ in the metric. A unit of complementary clock displacement can feed the complementary radial direction. Applying this particular shear twice gives zero.

**Derivation.** The radial column $k=d\tau+h\,d\varphi$ has no radial or complementary dependence. The curvature components with two radial slots are

$$
R_{i\sigma j\sigma}=-\tfrac12\partial_\sigma^2\mathbb G_{ij}
+\Gamma_{a i\sigma}\mathbb G^{ab}\Gamma_{b j\sigma}.
$$

The mixed screen blocks vanish. In the basis $\partial_y,\partial_\varphi-h\partial_\tau$ the ordinary screen metric is $S\,\operatorname{diag}(1/U,U)$. Its scalar focusing coefficient, including the twist $dk$, is

$$
-\frac{S_{\sigma\sigma}}{2S}
+\frac{S_\sigma^2+h_y^2}{4S^2}
=-\frac{1-2s}{S}+\frac{s(1-s)+h(1+h)}{S^2}=1,
\quad s=\sin^2\sigma .
$$

On the complementary block $\partial_\sigma b=-(D_\sigma/T)\tilde k^2$. The quadratic term vanishes because $\tilde k$ is null, and raising the remaining index gives $\tilde k^\sharp=\partial_\alpha$. This vector and its metric dual are parallel along the ray, since $\Gamma^a_{\sigma\alpha}=0$. The ordinary and complementary screen subspaces are separately preserved. This proves the expression including its parallel-frame interpretation.

### The matrix tangent law

The ordinary solutions are $\cos u$ and $\sin u$. On the four-dimensional block use $\mathcal N^2=0$ in the integral equation. This gives $C_b=I-\mathcal N\int_0^u(u-v)F(v)\,dv$ and $B_b=uI-\mathcal N\int_0^u(u-v)vF(v)\,dv$. Consequently

$$
\boxed{
\mathcal G/\ell=(\tan u)I_2\ \oplus\
\big[u I_4+\gamma(u)\mathcal N\big],\qquad
\gamma(u)=\int_0^u(u-v)^2 F(v)\,dv .}
$$

The elementary check is $2T\gamma=2\int_0^u D(\sigma_0+v,\alpha)\,dv-2uD_0-u^2 D'_0$. Both determinants ignore the shear,

$$
\det C=\cos^2u,\qquad \det B=u^4\sin^2u .
$$

**The ordinary tangent law is exact on this family.** The profile survives in a part of the full response that a determinant misses. At $u=\pi/2$ only the ordinary gnomonic chart diverges. At $u=\pi$ the two ordinary point-source modes refocus while the complementary block is invertible. This last statement presumes a regular continuation that far. The partial refocusing alone does not prove an eight-dimensional antipodal quotient.

For the analytic profile, launch at $\sigma_0=\pi/4$ with $\alpha=\pi/6$, $\sinh\eta=3/4$, $\lambda=9/8$. At $u=\pi/4$ the ordinary response is exactly $\ell$, and the coefficient of the complementary shear is $0.010978662\,\ell$. At $u=1.42$ the ordinary coefficient is $6.5811195\,\ell$ and the shear coefficient is $-0.986477482\,\ell$. The affine increment $u$, the impact angle $d$ of §2 and the event coordinate $\sigma$ must be kept separate.

## 4. A transformation that keeps the ordinary paths

A fixed source is a geometric condition. Start by asking whether the unmodified dynamics preserves it. Use ordinary indices $i,j$ and complementary indices $A,B$. The block structure gives

$$
\Gamma^A_{ij}=-\tfrac12 b^{AB}\partial_B g_{ij},\qquad
g^{ij}\Gamma^A_{ij}=0.
$$

The trace vanishes since $\det g=-S^2$ has no complementary dependence. The slices have zero mean curvature, but the full second fundamental form is generically nonzero. An ambient conformal change adds only a pure-trace term to the normal connection, so it cannot remove the trace-free bending. On a null tangent the added normal term vanishes outright. A projective change preserving the unparametrized paths adds a tangential acceleration and cannot cure this either. Coordinate transformations carrying the same slice along preserve its geometric failure to confine rays.

### An explicit null counterexample

At $\sigma=\alpha=\pi/4$, $y=0$, $\sinh\eta=3/4$ choose ordinary momenta $(p_\tau,p_\sigma,p_y,p_\varphi)=(-17/16,1,0,0)$ and set the four complementary momenta to zero. This is null, with the source initially at rest. The [paired Hamiltonian](Leaf-Dynamics.html#paired) gives

$$
\dot p_\eta=-15/8,\qquad
\ddot\eta=135/136.
$$

The source immediately starts moving. Relabeling this ray cannot make its original fixed-source slice contain it. This example uses the analytic profile. The acceleration at launch is independent of $\lambda$ there.

### A minimal change to the dynamics

Keep the splitting that already enters Law I. Demand scalar rescalings within each block and a continuous multiplicative parameter. After removing a common constant factor the only freedom is the relative weight. Write $\varepsilon=e^{-s_{\mathrm{hold}}}$ and $\mu=\varepsilon^2$. A one-parameter family of Hamiltonians on the same cotangent space is

$$
\boxed{
H_\mu=H_g+\mu H_b,\quad
H_g=\tfrac12g^{ij}p_i p_j,\quad
H_b=\tfrac12b^{AB}p_Ap_B .}
$$

Positive parameters correspond to $g+\mu^{-1}b$. Relative rescalings compose by multiplication. Exchange of the active block amounts to inverting the weight up to a common normalization. These are transformations of the kinetic law. They need not act as isometries or canonical transformations of the original geodesic flow.

At $\mu=1$ this is precisely the full P1 dynamics. At $\mu=0$ the Hamiltonian is still regular as a function on phase space, although the co-metric is degenerate. Writing $z^A$ for the complementary coordinates,

$$
\dot z^A=\mu b^{AB}p_B,\qquad
\left.\dot p_A\right|_{\mu=0}=-\partial_A H_g .
$$

Thus the source stays fixed and its conjugate momentum records the reaction. Fix $z=z_*$ and forget the complementary momenta. The pullback of the canonical symplectic form has exactly those momentum variations as its kernel. The resulting dynamics is the ordinary cotangent flow of $g(\,\cdot\,;z_*)$. This realizes the conditioning step of the gravity-base construction. Law I(a)'s identification of normalized representatives remains a separate step.

For bounded momenta and fixed finite flight times within a regular patch the drift is $O(\mu)$. This estimate need not be uniform over unbounded momenta, long flights or chart boundaries. A position-dependent weight would also introduce $-H_b\,d\mu$ into the momentum equation. Here each regime has a constant weight.

| $\mu$ | Spin-coordinate drift $\Delta\eta$ | Final $p_\eta$ | Shift in $\sigma$ from the held trajectory |
|---:|---:|---:|---:|
| 1 | 0.029329944 | −0.415160374 | 0.007733685 |
| 1/4 | 0.007201304 | −0.413347425 | 0.001887610 |
| 1/16 | 0.001792296 | −0.412957944 | 0.000469120 |
| 0 | 0 | −0.412833668 | 0 |

The table integrates the full canonical equations for the preceding launch to affine time $0.25$, with $\lambda=1$. At $\mu=0$ the hidden momentum is finite and can matter if the system is subsequently released. If we quotient it away we cannot reconstruct it from the ordinary trajectory alone.

## 5. The same parameter in the lane picture

There is a simple operation inside the original gnomonic geometry. At the chosen node act on homogeneous coordinates by

$$
D_\varepsilon=\operatorname{diag}(1,\varepsilon,\varepsilon,\varepsilon).
$$

It multiplies the affine gnomonic coordinates by $\varepsilon$. The components of a plane bivector with one real leg scale by $\varepsilon$ and the purely spatial components by $\varepsilon^2$. After normalizing,

$$
(\mathbf J,\mathbf K)\longmapsto
\frac{(\mathbf J,\varepsilon\mathbf K)}
{\sqrt{|\mathbf J|^2+\varepsilon^2|\mathbf K|^2}},\qquad
\boxed{\tan d_\varepsilon=\varepsilon\tan d .}
$$

This is the projective dilation fixed by a center, its plane at infinity and rotational isotropy. It preserves line incidence. Its inverse blows up a patch centered on that node. It need not preserve the round metric or either lane symplectic form. A positive dilation cannot delete information. Only the singular limit collapses regular impact vectors. At the antidiagonal every positive dilation leaves the plane at infinity unchanged.

### Where the projective and Hamiltonian descriptions agree

Read the co-metric in an orthonormal frame of §1, using metric-dual components with the signs absorbed into the frame. Hold the ordinary energy $E_0>0$, the ordinary direction $n$ and the complementary triad momentum $\mathbf W$ fixed. Set the complementary clock momentum to zero. A family of null directions of $H_\mu$ in the rescaled frame is

$$
p_\varepsilon=(E_0,\varepsilon\mathbf W),\qquad
q_\varepsilon=(0,\sqrt{E_0^2+\varepsilon^2|\mathbf W|^2}\ n).
$$

The ratio of their cross and real bivector components is exactly $\varepsilon|\mathbf W\times n|/E_0$. On this family changing the kinetic law induces precisely $D_\varepsilon$ on the lane pair. Ortho displacement in the original coordinates is weighted by $\varepsilon^2$, and the angular impact by $\varepsilon$. This supplies a concrete connection between the two proposals.

If the complementary clock momentum is $W_0\ne0$, the real bivector instead contains $E_0\mathbf x-\varepsilon^2 W_0\mathbf W$. Even its direction can change. There is no proof of a common projective transformation of all histories. The construction compares null data at a node and leaves inter-node propagation to the equations of motion.

### Try the three readings

<!--CELESTIAL_DEMO-->

The display compares the lift of §5, a separate emitting node of §2, and the response model of §7. Its examples share a control parameter by hypothesis. The numerical flight in §4 and the ray bundle of §3 use different initial data.

## 6. Conditioning, the blizzard and the choice of a node

Entry 642 puts the causal order unusually clearly. The deeper localization of a node would **enable** an ortho tilt about that node. The presence of a tilt would not define localization. That suggests labeling a regime by its constraints and retained records before calculating how much tilt or hidden motion survives.

### What invisibility can mean

At fixed $\mathbf J$ let the invisible twist turn $\mathbf K$ uniformly in the plane perpendicular to $n$. A high-entropy reading then gives

$$
\langle\mathbf K\rangle=0,\qquad
\langle\mathbf K\mathbf K^T\rangle=
\frac{\sin^2d}{2}(I-nn^T).
$$

This implements the blizzard idea of Entries 420 and 479. No direction can be reconstructed from the first moment. The second moment still measures the lane depth. A continuous model is heat flow in the twist angle $\psi$, which multiplies harmonic $m$ by $\exp(-m^2 t_{\mathrm{mix}})$. In the limit the twist is averaged out and every function of the depth survives. The twist angle, source motion, and electromagnetic generator are three different objects. Uniformity of one cannot enforce all three constraints.

There is an especially useful distinction here. A room can be highly disordered **within** its unrecorded possibilities and at the same time resist a change of the structures that make its records mutually consistent. The first property hides a direction. The second can make a response small.

### A finite test for rotrade selection

Adapt the field guide's record model (§XLII.5). Label a localization regime by $\mathcal L$, with record axes $m_i$ and nonnegative weights $w_{i,\mathcal L}$ on the chosen reference patch. For a three-component small fluctuation $\theta$, use a positive compatibility cost, separate from the indefinite metric,

$$
K_{\mathcal L}=I+\sum_i w_{i,\mathcal L}(I-m_i m_i^T),\qquad
C_{\mathcal L}(\theta)=\tfrac12\theta^T K_{\mathcal L}\theta-f^T\theta.
$$

The unit term is a choice of bare stiffness. For a specified unit tilt $e$ the relaxed susceptibility to a force in that direction is $e^T K_{\mathcal L}^{-1} e$. Test the following matching of this susceptibility to §4,

$$
\boxed{\mu_{\mathcal L}=e^T K_{\mathcal L}^{-1}e,\qquad
s_{\mathrm{hold}}=-\tfrac12\log\mu_{\mathcal L}.}
$$

This is the model's additional assumption. A response in one chosen tilt is used to set a scalar weight on the whole complementary kinetic block. A general anisotropic response would need more data. Neither the number of particles alone nor a single universal entropy variable fixes $\mu$.

- A hundred records all parallel to $e$ leave $\mu=1$ for that tilt.
- Four equally weighted copies of an orthogonal triad give $K=9I$, $\mu=1/9$ and $\varepsilon=1/3$.
- Conditioning on a particular determinate node could change the set of constraints and reopen a direction. A localized regime need not release every direction.

This gives the sharing proposal of Entries 703, 707 and 708 a test. If all the relevant efforts to tilt the background can coexist, multiplying their number does not enforce the ordinary regime. They have to constrain one another. An arbitrary tilt about any chosen node is not itself a new solution of the Einstein equations.

### How layer 3 could constrain layers 2 and 1

| Layer in Entry 709 | Variables in a finite trial | What can be tested |
|---|---|---|
| Pre-resolve possibilities | A set of candidate configurations $\xi$ and admissible associations | Can distinct local readings be restrictions of a common configuration? |
| A realization | A selected node, frame alignment, metric and chart, collectively $r$ | Does it give the same incidence and satisfy the required gravitational and gauge constraints? |
| Boltzmannian compatibility | Record costs, hidden fluctuations and a localization label $\mathcal L$ | Which responses are stiff, which relax, and which comparisons are actually recorded? |

For a concrete feedback rule allow $K,f$ to depend on $(\xi,r,\mathcal L)$. Integrating the real Gaussian $\exp(-C_{\mathcal L})$ with a fixed measure gives, up to a constant,

$$
F_{\mathcal L}(\xi,r)=F_0(\xi,r)
+\tfrac12\log\det K_{\mathcal L}
-\tfrac12 f^TK_{\mathcal L}^{-1}f .
$$

One can compare admissible pairs using this cost or enforce stationarity in $r$ and compare the remaining $\xi$. If the determinant or relaxed response depends on $r$, layer 3 can change which realization survives. A rigid change of basis carrying all records and $f$ along changes neither term. The model needs genuine relational mismatch to prefer a frame. The opening ensemble, its measure, and the assignments of records are unsolved parts of the proposal.

The ordinary gravity endpoint is a test of consistency with the selected P1 metric. Deriving its stress tensor, the inertial radius $\ell$, the metric weight $\lambda$ or an extremal localized limit by varying this compatibility cost would require additional equations. In particular no relation $\lambda=\lambda(\mu)$ has been assumed. Losing an angle or a momentum in a quotient also leaves no reason for a single time coordinate to reconstruct all discarded data. A family of reference nodes may jointly distinguish more states than one node, as contemplated in Entry 728.

## 7. What a neutrino can mean in different regimes

### Charge is a question about allowed comparisons

Entry 676 asks for categorical ordinary neutrality even if the parent has an ortho charge. On the [paired electromagnetic branch](Bi-EM-Action.html#loops), in the order $(\nu,e)$,

$$
\mathcal A=-P_e A_1-P_\nu A_2,\qquad
P_\nu P_e=0 .
$$

The pullback of $A_2$ to an ordinary fixed-source representative vanishes. The ordinary connection annihilates the selected neutrino vector. Thus for any closed ordinary comparison in a regular patch,

$$
\mathcal U(C)e_\nu=e_\nu .
$$

The same applies to spatial loops. The protection comes from the restriction of the paths **and** the selected charged direction. Entry 767 proposes that the first restriction is enforced by inward conditioning. Section 4 gives it an exact limiting mechanism. The second ingredient is supplied here by the paired action's orthogonal vacuum. The action and this kinetic deformation have yet to be obtained from one common variational principle.

The distinction is experimentally important even inside the model. For the neutral branch a complementary coupling can be carried by the complementary momentum in $H_b$. The weight $\mu$ changes its effect on a path. It does not multiply the eigenvalue of the ordinary charge generator. A finite regime may allow a phase on a mixed loop without creating an ordinary Coulomb charge. Conversely a nonzero tilt of the state toward the ordinary charged axis by angle $\beta$ gives $\langle Q_{\mathrm{ord}}\rangle=-\sin^2\beta$ in elementary charge units. A distribution symmetric under $\beta\mapsto-\beta$ still has a nonzero average unless its support stays in the neutral direction. A charge eigenstate is a stronger requirement than a vanishing mean. Additional projective sign and bundle data are needed for global loops.

### The residue can be an operator on the allowed possibilities

For a fixed parent inverse response $D(z)$ and a regime-dependent map $A_{\mathcal L}$ inserting the allowed source or detector into it, define

$$
G_{\mathcal L}(z)=A_{\mathcal L}^\dagger D(z)^{-1} A_{\mathcal L}.
$$

At an isolated simple pole with normalized projector $P$, the visible spectral weight in a unit-normalized resolvent is $A_{\mathcal L}^\dagger P A_{\mathcal L}$. A state absent from this reading can be present in another. This is a concrete meaning for a residue on the constraint Aethus. It distinguishes what changes under selection.

| Operation | Can the visible weight change? | Can it move an underlying pole? |
|---|---|---|
| Passive basis change of parent and detector together | No | No |
| Change of detector subspace at fixed dynamics | Yes, even to zero | No, though a pole can disappear from that response |
| Change of the conditioned inverse response itself | Yes | Yes, subject to the dynamics and symmetries |

### A two-channel example with a disappearing signal

Take two internally **ordinary-neutral** modes. These are not the electron and neutrino. Set $\kappa=\mu^{-1}-1$ for this trial and use dimensionless mass-squared matrix

$$
M^2_\kappa=
\begin{pmatrix}1&1\\1&4+\kappa\end{pmatrix},\qquad
D(z)=zI-M^2_\kappa .
$$

If a detector on the second channel reads the lighter pole of $D^{-1}$, its weight satisfies

$$
m_-^2=\frac{5+\kappa-\sqrt{(3+\kappa)^2+4}}{2},\quad
R_-=\frac12\left(1-\frac{3+\kappa}{\sqrt{(3+\kappa)^2+4}}\right)
=\frac{d m_-^2}{d\kappa}.
$$

The last equality follows by differentiating the eigenvalue, since the change of the operator is exactly the second-channel projector. It is a finite version of field guide §XLII.152. In particular $1-m_-^2=\int_\kappa^\infty R_-(t)\,dt$.

| Regime | Light $m_-^2$ | Weight seen by channel two | Weight seen by channel one |
|---|---:|---:|---:|
| $\mu=1$ | 0.697224 | 0.083975 | 0.916025 |
| $\mu=1/4$ | 0.837722 | 0.025658 | 0.974342 |
| $\mu=1/9$ | 0.909830 | 0.008065 | 0.991935 |
| $\mu\to0$ | 1 | 0 | 1 |

The light pole can retain finite mass while becoming absent in one detector. Another detector can see it perfectly. The example therefore supports **regime-dependent access** and, with an actual change in the operator, a mass shift. It cannot decide that a neutrino ceases to exist. To make that stronger claim one would need to characterize all allowed observables in the delocalized sector and show that none can resolve the state.

Nor does a many-particle limit by itself prove the emergence of a classical wave. For $N$ independent counts the relative error of an empirical frequency can fall as $N^{-1/2}$ at fixed nonzero probability. A coherent field amplitude, propagation law, stress tensor and coupling to the selected geometry are additional requirements. Field guide §XLII.30(f) already supplies a random-phase example whose relative intensity fluctuations remain of order one.

## 8. Can other localizations recover what one observer loses?

There is a precise round-background answer to the recovery question in Entry 728. Compare the same total lane pair against several known nodes. Carry both axes into a common left frame. At node $A$ the measured mean vector is

$$
2\mathbf J_A=a+R_A b_{\mathrm{lane}},\qquad
R_A v=A v\bar A.
$$

A single measurement leaves a circle of lifts at generic depth. Subtract the measurement at the reference $1$,

$$
2(\mathbf J_A-\mathbf J_1)=(R_A-I)b_{\mathrm{lane}}.
$$

For a nontrivial rotation the kernel is its axis. Add a third node $B$ whose rotation axis is not parallel to the first. The two kernels intersect only at zero. The stacked equations recover $b_{\mathrm{lane}}$ uniquely and then $a=2\mathbf J_1-b_{\mathrm{lane}}$. A consistency test is that the recovered axes both have unit length and predict the measurement at a fourth node.

**One rendering can lose the twist while three compatible renderings recover it.** Near-coincident axes make the inversion poorly conditioned. With two coaxial references, opposite changes of the lane components along the common axis can remain invisible. Nor can these readings recover the full lift's starting angle and separation. This is a precise limit on the idea of reconstructing the opening space from several of its realizations.

The experiment requires the same lane pair, calibrated relative frames and access to the magnitudes as well as the directions of the mean vectors. In curved geometry the comparison needs a path and a transport law. If the references represent mutually exclusive localizations, one cannot assume their joint observations exist. Failure of the reconstruction test could signal a changed underlying history or a failed frame comparison. It would not by itself establish contextual quantum dynamics.

[Entry 768](Flavor-768.html#scale) tests the same projective scaling parameter on two internal comparison spinors. Their common and relative biases affect different parts of a candidate flavor spectrum.

### What the earlier entries contribute

The references below trace the proposals to the supplied research brief and to the v45.6 field guide. The P1 optical calculation, full-cone construction, relative kinetic scaling and three-reference inversion above are developments for Entry 767.

| Earlier entries | Question carried into this calculation |
|---|---|
| 95, 206, 351, 364, 552, 575 | What is fixed at a determinate node, and what may still vary between nodes? The lane label, full lift and representation of the gravitational line play separate roles in §§1–2. |
| 420, 479, 493, 551, 554 | Can a high-entropy part of the scaffolding disappear from experience? The first and second twist moments in §6 test precisely what survives. |
| 498–501, 528–529, 539–540, 549, 568–569, 605, 653 | A shape-sensitive gnomonic chart, conformal adjustments and the difference between a chart and a reception law. See §§2–3 and field guide XXXVIII.41(h), .47 and XLII.51. |
| 437, 439, 441, 557–562, 582–584, 614, 661–663, 666, 668 | Two histories, lane twist, source incidence, and which-path blindness. See §§1–2, 8 and guide XL.5–7, XLI.10, .33 and XLII.56–62, .67, .71. |
| 557, 576, 621, 623, 625 | The picture as a constraint, centrades as the background of associations, rotrades as their selection and partrades as possible organizations. Sections 6–7 model selection and response. They supply no diagram rules. |
| 635, 637, 640, 642–644 | Surround versus focus, a classical intensity limit, and spin as possible information in changing rendering. The held momenta illustrate retained information. No spin representation or diagram expansion follows. |
| 646–648, 661, 668, 673 | The conformal adjustment, local pockets, patching and interference. Section 4 rules out one proposed cure for escape. The guide's two conditioning limits and compatibility costs motivate §6. See XLII.5, .11, .30, .38–41, .71, .132. |
| 676, 678, 680, 682, 686 | Neutrality from allowed endpoints, neighboring readings, creation and annihilation and a possible localization-dependent residue. Section 7 tests the one-particle resolvent only. See XLII.144, .152–154, .166–167, .176. |
| 691–695, 696, 700 | The twisted closing, the body as a contribution to the background, and the gravitational quotient. Section 3 isolates the ordinary focusing and complementary shear. The latter depends on the full $D$ and cannot simply be identified with mass. |
| 703, 705, 707–709, 719, 728 | Shared localization, pre-resolve space, time as possible retained data, extremality and feedback from layer 3. Sections 4–8 test the hierarchy. A microscopic account of extremality, the ergoregion and flavor remains open. |

### Checks and next test

Run [celestial_767.py](checks/celestial_767.py) with Python, NumPy, SciPy and SymPy. It differentiates the full metric at exact data, integrates the Jacobi matrices and the full nonprincipal null launch, and tests the lane map, the constraint model, the spectral weights, the inversion and the circle-moment bound. Tests at finite samples complement the algebraic derivations.

The next discriminating question is whether two lifts of the same lane pair predict the same **measured** sky after propagation, subject to the same source and detector records. The example in §1 already shows different source histories. A transport law and an explicit measurement kernel are needed to decide whether the difference remains visible. A model that merely throws away the lift in advance cannot answer the question.
