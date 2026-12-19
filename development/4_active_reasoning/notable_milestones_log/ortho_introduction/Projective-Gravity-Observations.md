# Projective Gravity · Research observations

Canonical record of observations across the program. Current P1 status is recorded in 006–147. Earlier entries retain their dates and qualifications. Metric indices follow Entry 782 throughout. The signed mass coefficient is $2\lambda-1$.

## 001 · The polar angle as a projective ratio at zero spin

*17 December 2026 · Doubled leaf*

**Observation.** The Kerr–Newman polar angle is encoded by the direction of a pair of displacements. Their common scale can go to zero while their ratio stays fixed.

Write $X=\sigma+iy$ and $Y=\alpha+i\eta$. On the ordinary rotating leaf, define $u=\sinh y$ and $v=\sinh\eta$. The coordinate dictionary gives

$$
v=\frac{a}{\ell},\qquad u=-v\cos\theta.
$$

Thus for $a\ne0$ the exact projective relation is

$$
\boxed{[u:v]=[-\cos\theta:1].}
$$

The signed spin parameter sets the scale through $v$. Reversing $a$ at fixed $\theta$ reverses both displacements and leaves the projective point unchanged. The ratio alone therefore cannot recover the spin sign.

**What survives at zero spin.** At fixed $\ell$ and $\theta$, both imaginary parts tend to zero as $a\to0$. The equator approaches along $u=0$, while $\theta=\pi/3$ approaches along $u=-v/2$. Both paths reach the same coordinate pair $(0,0)$, yet their limiting ratios differ. The ratio is undefined at the origin itself. The simpler expression $-y/\eta$ recovers $\cos\theta$ only in the limit, in general.

On each fixed-source leaf, $d\eta=0$ and $U=v^2-u^2$. Away from the axis,

$$
\frac{dy^2}{U}=\frac{d\theta^2}{\cosh^2 y}
\longrightarrow d\theta^2.
$$

This explains how a finite polar line element survives the collapse of the $y$ coordinate.

**Full-space check.** In eight dimensions $y$ and $\eta$ vary independently. Compare paths at the same $\eta$, holding $\sigma,\alpha,\lambda$ fixed. For $\sin\sigma\sin\alpha\ne0$ and $0<\theta<\pi$, the dimensionless scalar curvature obeys

$$
\lim_{\eta\to0}
\left[\mathcal R_8(\theta)-\mathcal R_8(\pi/2)\right]
=2\cot^2\theta\,(\csc^2\alpha-\csc^2\sigma).
$$

Substituting $h=v^2\cos^2\theta$ and $j=v^2$ into the scalar formula in *Doubled-Leaf.md*, §3, gives this difference. The curvature generically distinguishes approaches with different $|\cos\theta|$, though it cannot distinguish the two hemispheres.

**Open interpretation.** A real projective blow-up would retain the limiting directions $[u:v]$ over the origin. The ordinary patch $U>0$ selects $|u/v|<1$. Whether the complete metric admits a smooth extension on a space that retains these directions remains open.

*Sources in the companion folder* · [Coordinate dictionary](Leaf-Reductions.md) · [Eight-dimensional scalar curvature, §3](Doubled-Leaf.md) · [Full-space interpretation, §1](What-the-Full-Space-Is.md)

## 002 · Which variables can gravity forget?

*17 December 2026 · Entry 746 · Conditional quotient*

**Construction.** At fixed $(\alpha,\eta)$ the ordinary metric is invariant under shifts of $(\tilde\tau,\tilde\varphi)$ and annihilates those vertical directions. It descends to the four-dimensional orbit space. Freezing both translation labels gives a representative with the same induced metric. Changing $\eta$ generally changes the ordinary polar coefficient $S/U$, so sources cannot all be identified this way.

**Status.** The earlier Hopf and meridian quotients and the new restriction followed by a quotient both yield four dimensions. A derivation of the former fiber measure and matter source from the latter remains open. See [Walkthrough §§2–3](Walkthrough.html#base) and [Law I](Law-I.md).

## 003 · The sign that selects the complementary background

*17 December 2026 · Entry 746 · Frozen real sections*

**Calculation.** For $j>h>0$, exchanging the frozen readings changes the sign of the transverse squared radius through the factor $j-h$. An imaginary transverse pair realizes the exchanged embedding on the same complex quadric. In a common $(-+++)$ convention the ordinary background has an extra timelike direction over $S^3$. The complementary background has an extra spacelike direction over a locally $\mathrm{AdS}_3$ section.

**Scope.** These are profile-free pullbacks at fixed opposite coordinates. For example, the ordinary clock obeys $d\Theta=\sinh(2\eta)\,d\eta\wedge d\varphi$ when the opposite spin varies. A global product decomposition or derivation of the full metric from the old quadric would require a separate argument. See [Walkthrough §§4–6](Walkthrough.html#sphere) and [the explicit embeddings](What-the-Full-Space-Is.md).

## 004 · A discrete test for Law I

*17 December 2026 · Proposed reduction of the meridian requirement*

On the round representation the central sign change sends $Z_{\mathrm{sel}}(u,n)$ to $Z_{\mathrm{sel}}(u,-n)$ at fixed $u$. The gnomonic vector is already invariant. Quotienting by this pair after source selection realizes the original twin condition without a continuous fiber.

With the earlier $(\Delta+3)$ response law, parity eliminates the radial $\cos\chi$ mode. The normalized point source gives $v^2\to3GM/\ell$. The same parity with a different equation can give $4GM/(\pi\ell)$. The present neutral static lapse has an odd mass term under the round antipode. A global massive replacement and a source prescription are still needed. See [Walkthrough §8](Walkthrough.html#twins).

## 005 · Exchanging a selected world

*17 December 2026 · Exact metric symmetry and proposed use*

Exchanging rows maps the ordinary quotient in $U>0$ to its complementary counterpart in $U<0$. Selecting the row with a round frozen section commutes with this exchange. This admits a trial prescription using one conditional gravity action. Treating the exchange as gauge requires the matter, boundary data and observations to transform consistently. Two independently varied metrics would define a different theory. The origin of any observer selection remains open. See [Walkthrough §9](Walkthrough.html#exchange) and [symbolic checks](checks/projective_base.py).

## 006 · Law I(a–c) adopted for P1

*17 December 2026 · Branch decision superseding the provisional status in 004–005*

The conditional four-dimensional space is now the representation. The gravitational base further identifies the partner pair. **(a)** Projective gravitational identity. **(b)** Metric descent and the complete variational stress on the base. **(c)** Covariance of the same prescription when both rows, the observer and all data are exchanged. The continuous meridian is optional. Use one conditional gravitational action. See [Foundations §3](Foundations-P1.html#law).

## 007 · What the static fluid can and cannot do

*17 December 2026 · Exact within a specified matter model*

A clock Lagrangian proportional to the square root of its timelike kinetic invariant minus one realizes rigid density with adjustable pressure. Reflection regularity fixes the neutral orbit limit to $3m/(e-3m)$, with $e$ the dimensionless outer areal turn. This recovers $3m$ at first order. Between two simple positive roots the static pressure develops a pole before reaching the inner root. A regular black-hole exterior requires different matter. See [derivation §1](Mass-Descent.html#rigid).

## 008 · Mass requires a weighted material response

*17 December 2026 · Exact in the stated rotating family*

Write the dimensionless radial deformation as $q^2\cos2\chi+w$. With the angular metric and aligned Maxwell field fixed, the old material stress alone permits only the odd sine mode for $w$. The even condition kills it. For a smooth paired profile with the old pole normalization, the additional stress must supply $\int_0^{\pi/2}(w''+4w)\cos2\chi\,d\chi=2m$. The orbital plateau also tests the sine moment and the value at the equator. See [derivation §3](Mass-Descent.html#moments).

## 009 · Two ways to repair the exterior

*17 December 2026 · Existence constructions, not constitutive laws*

The profile $-2m\sin\chi\cos2\chi$ yields the earlier first-order spherical speed and a local Kerr–Newman limit, but violates a null energy condition near the neutral horizon. A smooth second profile preserves the unmodified metric on two source caps and agrees with the analytic profile near the equator. It has transition stress and free radial scales. An inverse reference-field action verifies local variational consistency. Predicting the response from matter remains open. See [derivation §§4–5](Mass-Descent.html#profiles).

## 010 · What the new mass profile does to the doubled geometry

*17 December 2026 · Calculation for the P1 extension of observation 009*

The common radial coefficient changes by $\delta D$. The dimensionless tensor changes by $-\delta D(k^2/S+\tilde k^2/T)$, preserving its split signature and determinant. The polar coupling survives. In the ordinary chamber a fixed-setting profile $P(\sigma)$ gives the complementary row an effective signed coefficient $(2\lambda-1)P(\sigma)$, while the active row carries the new forcing. The scalar curvature of the full space includes $-(w''+4w)/S$ beyond the updated stationary terms. The directions of approach to zero spin still matter.

The two chamber prescriptions can disagree at $U=0$. Exchange covariance holds between the open chambers. The construction is a choice of extension, with one conditional gravity action. See the [metric and checks](Doubled-Leaf-Metric.html#curvature).

## 011 · Signed coupling references and Pauli channels

*17 December 2026*

At fixed angles and fixed profile settings both P1 profiles are affine in $\lambda$. Thus $\mathbb G_{1/2}=(\mathbb G_1+\mathbb G_0)/2$. The hyperbolic half-angle decomposition and the two Pauli projectors follow directly. The midpoint metric retains charge terms. The two-harmonic radial example introduces a richer stress response while retaining the same internal doublet. See [metric §7](Doubled-Leaf-Metric.html#references).

## 012 · Equal metric values, different curvature

*17 December 2026*

At $\sigma=\pi/4$ the analytic mass deformation vanishes in the ordinary chamber, while $w''+4w=4\sqrt2\,m$. The dimensionless scalar shift from the midpoint is $-4\sqrt2\,m/S$ in both the full and selected geometries there. The weak spherical point-source speed has its minimum at the same angle. This comparison is profile-specific. See [metric §8](Doubled-Leaf-Metric.html#quarter).

## 013 · Intrinsic gravity and ambient curvature

*17 December 2026*

The conditional representation has its own connection. The free isometric partner quotient preserves the local Einstein equations with the full prescribed source. The mixed scalar term belongs to the eight-dimensional geometry. P1 makes no independent ambient Einstein postulate. The existence of a local inverse action leaves the microscopic stress law open. See [metric §9](Doubled-Leaf-Metric.html#einstein).

## 014 · Stationary geodesics and source drift

*17 December 2026 · Analytic P1*

At 45° the ordinary clock norm is −1. On the charged branch its full gradient vanishes for $\tan\alpha=\sqrt2(2\lambda-1)$, giving a stationary geodesic. The source derivative of the shared radial coefficient vanishes there for all source angles, but other launches can accelerate in $\eta$. Fixed-source motion and unrestricted paired geodesic flow thus differ. In the neutral spherical comparison the exact speed minimum shifts to $\sin\sigma=4m+\sqrt{16m^2+1/2}$ for $0<m<1/16$. See [motion and tests](Leaf-Dynamics.html).

## 015 · The conditional and antipodal fibers

*17 December 2026 · Law I(a)*

A fixed-source translation orbit keeps the ordinary event unchanged. The full gravitational fiber over a regular point is the union of two such orbits. One may adjoin a commuting discrete involution on paired product patches. On the normalized complex sphere, a line meets the quadric in a sign pair whenever it has a normalized representative. Observation 016 records the adoption of that additional physical input. See [the two maps](Leaf-Dynamics.html#scope).

## 016 · Complex lines adopted as Law I(a)

*17 December 2026 · Canonical decision*

> **Law I(a).** Gravitational identity belongs to the underlying complex line. The representation leaf selects normalized representatives of that line.

The complex bilinear normalization gives $\mathbb C Z\cap\mathcal Q_\ell=\{Z,-Z\}$ for normalized $Z$. The conditional translation quotient still leaves the two readings distinct. The line principle identifies them. On the ordinary round selection the resulting base is $\mathbb R_t\times\mathbb{RP}^3$. A global realization from the interacting paired geometry remains open. Law I(b–c), the chosen metric and the source tests are unchanged.

[Canonical law](Foundations-P1.html#law) · [Geometric walkthrough](Walkthrough.html#sphere) · [Quotient fibers](Leaf-Dynamics.html#scope)

## 017 · Exchanged charge and transverse flux

*17 December 2026 · Calculation and auxiliary model*

The exchanged potential uses $\sin\sigma$ as amplitude. The simplest joint lift has nonzero current for either P1 profile. A smooth closed lift on a chain of linking spheres holds the magnetic period fixed, while leaf electric flux can change. A separate round product with line scale and phase gives smooth vacuum fields whose restrictions approach the Coulomb flux away from the poles. Growth in the scale direction is unresolved. [Calculation and limitations](Exchange-and-Charge.html#line).

## 018 · Categorical neutrality and the chamber label

*17 December 2026 · Proposed matching condition*

Using the sign of $U$ to choose the field guide's charge projectors also specifies the frame in which its supplied chiral gate is left or right. The geometric sign alone cannot select that gate. Matching the neutral projector to the Higgs direction would link charge to conditioning. The selector dynamics, branch continuation and particle interpretation remain open. [Matter test](Exchange-and-Charge.html#matter).

## 019 · An ordered pair and one photon per selection

*17 December 2026 · Background identities and a conditional construction*

The stationary amplitudes are the two derivatives of $\Psi=\sin\sigma\sin\alpha$ with respect to the sine scales. This product follows from a reciprocal response assumption, independent radial scales and normalization. Transport by one connection on the two orderings realizes the field guide's diagonal bi-electromagnetism. Its two charge projectors are independent in the parent. The guide's neutral mass benchmark leaves one massless photon for either single selection, two for neither and none for both fixed independent selections. [Construction and detector test](Bi-Electromagnetism.html#photon).

## 020 · A local obstruction to a vacuum Maxwell lift

*17 December 2026 · Analytic P1*

Near $\sigma=\alpha=\pi/4$, $y=0$, $\eta\ne0$, fixing both frozen Maxwell curvatures throughout a neighborhood is incompatible with a smooth source-free Abelian lift invariant under all four cyclic translations. Even a general closed mixed correction leaves a forced angular residual. This constraint is stronger than testing the direct sum in 017. It leaves the selected Maxwell equations intact. [Proof](Bi-Electromagnetism.html#proof) · [Checks](checks/bi_em.py).

## 021 · An action for reciprocal charge amplitudes

*17 December 2026 · Conditional derivation on fixed P1 data*

A single $U(2)$ connection with two intrinsic kinetic terms, two scalar doublets and a weighted mixed term admits the exact paired field. The new term compares $bS\,\operatorname{tr}\mathcal F_{\alpha\tau}$ with $rT\,\operatorname{tr}\mathcal F_{\sigma\tilde\tau}$, using $r=\sin\sigma$ and $b=\sin\alpha$. In the stationary aligned sector with orthogonal vacuum vectors, the full matter equations yield $\partial_b q_1=\partial_r q_2=c$. A neutral limit at zero opposite scale and one charge calibration give $q_1=b$, $q_2=r$ and $\Psi=rb$ up to an additive constant.

On the exchange-related diagonal sector the same equations follow from [one Abelian potential on ordered pairs](Bi-EM-Action.html#ordered) and a complex scalar. The mixed term samples the curvature in both orders. The weighting is an input motivated by radial conformal flow. Changing it changes the law. Only one mixed combination is constrained, and the vacuum obstruction in 020 still applies to the conventional kinetic term. [Action](Bi-EM-Action.html#action) · [Derivation](Bi-EM-Action.html#product) · [Checks](checks/bi_em_action.py).

## 022 · A fixed vector gives an exact neutral phase

*17 December 2026 · Transport on a selected row*

On this branch each scalar vector is parallel along its own row. A closed ordinary loop returns the first vector with phase exactly zero, even when the electron phase is nonzero. The charged and neutral directions exchange on the other row. Identifying the first vector with the physical neutrino requires the corresponding matter assignment. The result applies to loops in the chosen patch. A rectangle that traverses both rows can detect additional mixed curvature invisible to either row alone. [Neutral loops](Bi-EM-Action.html#loops) · [Explicit rectangle](Bi-EM-Action.html#controls).

## 023 · From a split null direction to a celestial lane pair

*17 December 2026 · Entry 767 · Reference-dependent construction*

In aligned frames a split null ray supplies two unit four-vectors. Their oriented plane projects onto the existing total celestial space, with a starting angle and separation above each generic pair. The gnomonic line has impact $\ell\tan d$. Agreement at one node can coexist with a nonzero impact at another. Three calibrated, mutually compatible references whose two relative rotation axes are nonparallel recover the hidden twist of a common round ray. The full lift still contains more information. A uniform average around each ray circle bounds every eigenvalue of the shape moment by one half, so a concentrated source needs separate incidence information. [Map](Celestial-767.html#lanes) · [Recovery](Celestial-767.html#recovery).

## 024 · The principal P1 ray has an exact ordinary tangent law

*17 December 2026 · Entry 767 · Full metric calculation*

Along $\partial_\sigma$ the Jacobi screen has signature $(3,3)$. Its curvature operator in a parallel frame is $I_2\oplus(D_{\sigma\sigma}/2T)\mathcal N$, with $\mathcal N=\partial_\alpha\otimes\tilde k$ and $\mathcal N^2=0$. The matrix gnomonic response is $\ell[(\tan u)I_2\oplus(uI_4+\gamma\mathcal N)]$. Determinants do not see the shear. Ordinary refocusing does not imply full refocusing. [Derivation](Celestial-767.html#optics) · [Checks](checks/celestial_767.py).

## 025 · Holding the source while retaining its reaction

*17 December 2026 · Entry 767 · Proposed dynamics*

The fixed-source slices have zero mean curvature but allow null escape. Conformal or projectively equivalent descriptions cannot cure it. In $H_\mu=H_g+\mu H_b$ the endpoint $\mu=0$ fixes the source while retaining $\dot p_A=-\partial_A H_g$. Quotienting these momenta gives the intrinsic geodesic flow. On a specified null family the corresponding projective dilation obeys $\tan d_\mu=\sqrt{\mu}\tan d$. Assigning the weight by a record susceptibility is an additional model choice. [Dynamics](Celestial-767.html#hold) · [Interactive example](Celestial-767.html#dilation).

## 026 · What disappears under a change of localization?

*17 December 2026 · Entry 767 · Model distinction*

Averaging the twist hides its direction and retains its second moment. Exact ordinary neutrality on the paired branch uses a restricted path class and a parallel vector. A two-mode operator with ordinary-neutral channels exhibits a light pole of finite mass whose weight tends to zero in one detector and to one in another. Access to a pole, the pole's mass and the existence of the parent state are distinct questions. [Compatibility cost](Celestial-767.html#records) · [Residue](Celestial-767.html#residue).

## 027 · A third turn from two differently paired quarter cycles

*17 December 2026 · Entry 768 · Permutation model*

The row exchange and the two representative reversals on four labels generate the eight-element stabilizer of one pairing. Let $J=(1423)$ and let $J'=(1432)$ be the same operation after changing which records belong together. Their squares differ and $JJ'=(124)$ cycles the three pairings. A change of grouping goes beyond the equivalences of one fixed gravity quotient. [Permutation test](Flavor-768.html#recouple) · [Antipodes](Flavor-768.html#sign).

## 028 · Three ways to resolve the same four factors

*17 December 2026 · Entry 768 · Representation structure*

In a split orthonormal frame the vector and two half-spin representations of $\mathrm{Spin}(4,4)$ restrict to the three pairings of four compact doublet factors. Each nonidentity central sign is invisible in one representation. The guide's tetrahedral record model gives a separate realization of three internal directions. A physical identification between them needs selected comparison maps. [Triality](Flavor-768.html#triality).

## 029 · The flavor phase as a difference of two loops

*17 December 2026 · Entry 768 · Conditional mass construction*

The three oriented operators $L_j=|u_j\rangle\langle v_j|$ give a positive Gram matrix. Its Fourier weights are $pq+(1-p)(1-q)$, $p(1-q)$ and $(1-p)q$. The loop phase is the difference of two three-state phases. With the square of the Gram matrix as the mass rule, the Koide condition is half overlap squared. The two exactly orthogonal electromagnetic selectors fail this model's mass relation for all label choices. [Construction](Flavor-768.html#comparison) · [Data](Flavor-768.html#tests).

## 030 · Relative bias survives a common flattening

*17 December 2026 · Entry 768 · Identification under test*

Scaling both internal spinor component ratios by the same factor leaves $m_e/m_\mu$ invariant in the given labeling. The agreement channel depends on the sum of the two half log odds. The average of the spectral response over the four central signs retains poles erased by averaging the Gram matrix first. The measured masses reconstruct two bias parameters and a scale, with no independent prediction of their values. [Derivation](Flavor-768.html#scale) · [Checks](checks/flavor_768.py).

## 031 · The continuous choice of ordinary background

*17 December 2026 · Three-step proposal*

For the complex quadric the positive real forms are parametrized by $\mathbb H^3\times\mathbb H^3$. Requiring a single normalized centrade to be real cuts out the graph $H=zKz^\dagger$. Its boundary gives the node's lane relation. Distinct graphs may have no common interior. The background and its involution can instead be selected by a weighted minimum of the imaginary residues. [Derivation](Modes-and-Centrades.html#spotlight) · [Boundary sky](Many-Centrades.html#boundary).

## 032 · Switching which side is retained

*17 December 2026 · Localization*

Holding one side throughout a cycle makes the relative maps telescope. Alternating sides leaves a group action on the original anchor graph. A finite set of anchors can have dense reach on that graph. A finite collection of hard graphs still leaves most pairs outside its union. [Switching rule and controls](Modes-and-Centrades.html#switch).

## 033 · A clock can retain a residue and lose its transverse part

*17 December 2026 · Conditional reconstruction*

At a fitted background the signed bivectors obey $\sum w_a x_a\wedge y_a=0$. A second moment selects a candidate quarter-turn. One example fits every imaginary displacement, another loses a quarter of its squared weight. Two calibrated ordinary readings of a common input have determinant magnitude $\cosh^2 a\,\sinh^2 b'$ in the worked family. Changing only the anchor gives rank six there. Changing its transverse associations can give eight. [Clock test](Modes-and-Centrades.html#clock) · [Reconstruction](Modes-and-Centrades.html#read).

## 034 · The picture constrains the opening

*17 December 2026 · Entries 540, 557 and 642*

For a carved opening, simultaneous demands require a common valid closing. Counting all witnesses instead of testing existence can change the weights. The one-body P1 construction is an idealized recovery target. In a trial angular quotient a shared rotation has zero relative cost and leaves identical path records. The same kernel controls both tests. [Aethus](Many-Centrades.html#conjunction) · [Rotating shell](Many-Centrades.html#shell).

## 035 · Two sources preserve the line law and change the plateau

*17 December 2026 · Static weak benchmark*

In a shared round closing the exterior angular average about the first source has effective coefficient $M_1+M_2\cos d$ for $0<d<\pi/2$. The directional force is generally nonspherical. On a common selected complex plane the absolute distances of the bilinear product from $\pm1$ determine both the cosine weight and the clock separation. A same-time field additionally requires source histories. [Complex pair](Many-Centrades.html#law) · [Response](Many-Centrades.html#response).

## 036 · A mixed term in the initial constraint

*17 December 2026 · Smooth sources*

With the homogeneous physical density fixed and two added rest masses per unit round volume, the first perturbations give the projective scalar equation. The mixed conformal response satisfies $-8(\Delta+3)w_{12}=120u_1u_2-A_1u_2-A_2u_1$ with $A_i=16\pi G\rho_i/\ell$. This is a time-symmetric initial constraint near the round solution. [Assumptions and calculation](Many-Centrades.html#einstein).

## 037 · Frame uncertainty and the flavor comparison

*17 December 2026 · Conditional association model*

Three associations can keep unequal finite weights as each frame becomes sharp when anisotropy scales as $w^{-1/2}$. Their first cyclic moment controls a pooled quaternion direction and can supply the Gram link of Entry 768. Marginal weights do not fix access across different bodies. The tempting exact $40^\circ$ deformation misses the electron-to-muon ratio. [Record model](Records-and-Masses.html#weights) · [Phase test](Records-and-Masses.html#phase).

## 038 · One correction to the leading square

*17 December 2026 · Entry 354 revisited*

A symmetric unitary completion and leading agreement of resolved and unresolved comparisons force $|h|^2=1/2$ in the nondegenerate model. The exact $2/9$ remains assumed. The archived finite-gap test updated with the 2026 lepton table gives $1776.90927$ MeV for the tau with opposite parity factors, using only the electron and muon as fitted inputs. Both correlated offsets move. The derivative of the logarithmic correction with respect to log gap equals the summed heavy admixtures. [Leading relation](Records-and-Masses.html#square) · [Mass test](Records-and-Masses.html#test) · [Admixtures](Records-and-Masses.html#mix).

## 039 · The full eight-dimensional pair is one spotlight

*17 December 2026 · Author’s clarification of the working interpretation*

The spotlight comprises the localized body, its blown-up inertial background and their idealized paired P1 description. A tilt explores the ordinary–ortho relation supplied by that localization. Hopping can change the relation itself. The three-dimensional anchor graph in 031 is a family of admissible ordinary background choices. The larger opening has no assumed global swap or prescribed dimension. [Scope and three steps](Spotlight-Holonomy.html#scope).

## 040 · A background direction can select the ortho section

*17 December 2026 · Conditional construction*

For distinct real projective records $n,b$, the plane $L=\operatorname{span}(n,b)$ selects a second real form $L\oplus iL^\perp$ of the complex sphere. The two signs of each source give the same plane. In the matched quaternion frame its axis is the common hyperbolic geodesic of the two hard constraints. Coalescing records can leave a projective direction if the blow-up retains it. [Two real forms](Spotlight-Holonomy.html#pair).

## 041 · Holonomy of the ordinary–ortho comparison

*17 December 2026 · Local frame model*

With the specified connection and triad matching, a loop transports $R$ to $U_L R U_R^{-1}$. Staying on the graph corresponding to $R$ gives agreement. Oppositely oriented hyperbolic triangles after a switch give a relative angle twice their individual area. A $120^\circ$ comparison is possible but is not selected by the geometry alone. [Transport](Spotlight-Holonomy.html#calibration) · [Interactive loop](Spotlight-Holonomy.html#hop-lab).

## 042 · Reach and retention are separate tests

*17 December 2026 · Conditional control result*

Reversible small loops on two compatible anchor graphs with distinct derivatives generate the full connected pair of spatial frame rotations under the stated assumptions. Holding the two hard constraints simultaneously throughout removes such loops in the axial case. Full reach over relative calibrations leaves reach over the entire opening unresolved. Physical memory also requires the closing to retain a carried comparison. [Generator proof and conditioning](Spotlight-Holonomy.html#reach).

## 043 · A neutral current on the paired solution

*17 December 2026 · Identity on the aligned solution and a sector hypothesis*

For constant orthogonal scalar columns with length $v/\sqrt2$, the full gauge-invariant probe $i\Phi_i^\dagger\overleftrightarrow D\Phi_i$ reads $-ev^2 A_{3-i}$ in the aligned gauge. It vanishes on its own row. With both slots occupied by a proposed parallel selector the pulled-back diagonal curvature must vanish on both slots. A nonzero electromagnetic background therefore requires a changing kernel or a departure from parallelism during such a tilt. In the four-dimensional model, enforcing $Dn=0$ omits the W and Z, and costing its deviation gives their masses. The connection to true delocalization is a hypothesis. [Current and integrability](Paired-Electroweak.html#current).

## 044 · Transport determines which neutral source has range

*17 December 2026 · Tree comparison and effective gravity*

With a specified common gauge frame, a fixed ordinary Z source has opposite photon weight $\sin^2(2\theta_W)$ upon exchanging the axis. At small relative angle $\delta$ the long-range weight starts at fourth order in $\delta$. A co-transported local Z source has zero photon weight throughout. Deriving the physical reference is open. At fixed dynamics a record filter can suppress a residue without moving a pole. In a separate toy model $G_\xi=(m_Z^2+\xi^2p^2)^{-1}$ loses its propagating pole at $\xi=0$ while retaining the contact strength $1/m_Z^2$. Eliminating a sourced heavy field preserves its stationary metric response through the induced interaction. [Source comparison](Paired-Electroweak.html#electroweak) · [Law I and matching](Paired-Electroweak.html#gravity).

## 045 · One photon tests how alternatives enter a kinetic term

*17 December 2026 · Conditional rank criterion*

For two equal orthogonal columns compared in one four-dimensional scalar kinetic term with a positive unit-trace weight $K$, the two neutral eigenvalues satisfy $m_+^2m_-^2=v^4 g^2 g'^2\det K/4$. One massless photon at nonzero $v,g,g'$ requires and suffices for rank one. Coherent combinations can satisfy the criterion. Two independent nonzero weights in the same term fail it. Averaging responses of separate realizations is a different operation. [Derivation](Paired-Electroweak.html#photon) · [Interactive checks](Paired-Electroweak.html#weak-lab).

## 046 · A common response for scalar magnitude and photon selection

*17 December 2026 · Proposed potential*

An auxiliary response to $\Phi(2K-I)$ gives $m_{\mathrm{eff}}^2=m_0^2-\chi(1-4\det K)$. If $\chi>m_0^2$ and pure selections are allowed, minimizing this trial potential over $K$ and the scalar columns selects a broken vacuum with one photon. It leaves the orientation free. Unconstrained mixing entropy on the same $K$ would destabilize exact purity at positive temperature. Weighting distinct admissible closings separately avoids that particular problem. [Hypotheses and scalar spectrum](Paired-Electroweak.html#higgs).

## 047 · The Higgs distinguishes the two origins of a leading lepton square

*17 December 2026 · Consequence of the charged singlet example*

With a fixed heavy gap and only the first mixing proportional to the observed Higgs, the normalized light coupling is $1-P_L$, equal to the squared relative charged-current coupling under the assumptions in the chapter. With both mixings linear it is $2-P_L-P_R$. The same fitted vacuum gives tau values 0.999957 and 1.999895. The latter is strongly disfavored by the quoted Higgs fits. Agreement of the first with the available precision does not establish the mass mechanism. [Higgs derivative and data](Paired-Electroweak.html#lepton).

## 048 · The numerators are the same slopes in log stereographic radii

*18 December 2026 · Aligned branch*

On the stationary aligned family $\mathcal C=\partial_v a-\partial_u d$ for $u=\log\tan(\sigma/2)$ and $v=\log\tan(\alpha/2)$. The mixed equations give $a\,du+d\,dv=q_1dr+q_2db=d_{\mathrm{rad}}\Psi$. Demanding that the flux charge be conjugate to the sine radius singles out the radial conformal weight up to scale. The result survives a constant positive split between trace and traceless gauge kinetic terms. [Numerators](Connection-and-Angle.html#product) · [Kinetic proof](Connection-and-Angle.html#forms).

## 049 · A field derivation of the complex inverse square

*18 December 2026 · Conditional Maxwell result*

In the pure stationary cyclic sector impose zero electromagnetic stress on the chosen radial null direction, zero radial–polar flux constant and the electric reflection branch. Closure and divergence then give $E-iB=q_1\csc^2(\sigma+iy)$. One physical representative is $-q_1\operatorname{Re}\cot(\sigma+iy)\,k$. This supplies an independent condition on the curvature leading to the original intrinsic potential. [Derivation and full mixed curvature](Connection-and-Angle.html#field).

## 050 · Robust charge and undetermined mixed field

*18 December 2026 · Extended stationary test*

Adding general opposite-coordinate clock zeros on the parallel branch gives a constant two-by-two separation matrix. Finite neutral continuation in an open polar family removes the logarithmic terms in both charge laws, leaving the same normalized product. Mixed holonomy remains free. In a separate off-shell test a quadratic departure from linear charge gives a squared sine difference times a position-dependent weight. [Offset proof and perturbation](Connection-and-Angle.html#unique).

## 051 · The photon opening and two angular comparisons

*18 December 2026 · Kinetic identity and conditioning hypothesis*

The normalized slot overlap in a common frame is $(Z_B-Z_W)/(Z_B+Z_W)=\cos 2\theta_W$. A shared response to the sum of the slots is one possible source of the difference. Equal oriented retention of the shared direction and the selected photon gives $\theta_W/2$. Applying this to the scalar is a hypothesis. A single rank-one comparison cannot give the full isotropic trace term via one linear pullback. [Explorer](Connection-and-Angle.html#angle-lab).

## 052 · The unchanged rotating solution constrains local kinetic coefficients

*18 December 2026 · Source-free test*

With the original connection and zero mismatch, a varying coefficient common to the two rows must satisfy $F_i^{\mu\nu}\partial_{i\mu}Z_A=0$ for each gauge component. The rotating two-form is generically invertible on each charged row. Smooth coefficients then stay constant across a connected paired patch under these assumptions. A change of realized background or an inhomogeneous solution with backreaction requires a separate calculation. [Local test and hop](Connection-and-Angle.html#hops).

## 053 · Shared magnitude as a test of the Higgs–Z normalization

*18 December 2026 · Proposed scalar model*

One active canonical angle, two squared magnitude costs with coefficient $g_Z^2/8$, and inactive response $L$ give $m_h^2/m_Z^2=(1+L)\cos^2\beta$. Hard agreement and equal directional retention recover the earlier ratio. The smooth and literal potentials differ sharply in their cubic couplings. Setting $L$ to the photon overlap misses the benchmark. Neither the hard agreement nor the coefficient has been derived from the eight-dimensional dynamics. [Model and controls](Connection-and-Angle.html#higgs).

## 054 · One phase fixes a conditional gauge ratio

*18 December 2026 · Proposed local reduction*

A retained infinitesimal phase on one internal line has minimum completion cost $\operatorname{tr}(P X)^2$, where the square is taken after the trace. For any weighted set of pure records, $\sum_a G_{aa}=G_{00}$ as matrices on two-forms. An isotropic response then forces $Z_B=3Z_W$ and $\sin^2\theta_W=1/4$. The original mixed term alone admits local tests with zero mixed cost. [Phase proof and diagonal version](Line-Records.html#phase).

## 055 · The direct lane assignment misses three curvatures

*18 December 2026 · Rank test*

With oriented comparison planes $(a,b)/\sqrt2$ and internal direction $a$, the three antisymmetric components of the first triplet block drop out. One fixed comparison rotation also has rank 21. A full set of 24 single phase readings can be built from six planes and a tetrahedron. A balanced pair requirement raises the minimum to 36. [Plane test](Line-Records.html#planes).

## 056 · Passing a comparison and repeating a test

*18 December 2026 · Conditional memory*

For a uniform prior and a single squared overlap the next internal direction has conditional mean $a/3$. Every reversal-even test has the same average as in the independent ensemble if the plane orientations occur equally before selection. The effect survives composition. Requiring two successes on one candidate instead gives a quadrupole $1/10$, enough for a 20% change in the leading response. [Derivation](Line-Records.html#overlap) · [Interactive experiment](Line-Records.html#hop-response).

## 057 · Isotropic quadratic response can conceal different fourth moments

*18 December 2026 · Return paths*

Isotropic axes at $72^\circ$ or $144^\circ$ give exactly equal normalized responses. The fourth moment of alignment is $11/63$ in place of $1/5$ for a single overlap. At $120^\circ$ the mean vanishes but the quadrupole equals $-1/5$. Three independent steps differ from repeating a single rotation. [Spectrum and higher moments](Line-Records.html#hops).

## 058 · The determinant supplies the extra central response

*18 December 2026 · Representation check*

Six times the isotropic second moment of two line readings equals the generator trace on $\Lambda^\bullet\mathbb C^2$. The determinant line supplies the extra hypercharge norm. A conjugate pair of scalar columns with the determinant action leaves one photon. Handedness is supplied. An equally weighted full generation instead gives $3/8$. [Leptons, quarks and mass matrix](Line-Records.html#matter).

## 059 · Lossless exchange and conditional agreement

*18 December 2026 · Variational model*

A continuous involution of the nonnegative magnitudes preserving zero is the identity. Orthogonal exchange without hidden labels thus preserves the magnitude. Positive variance cost for different completions instead gives $A\mapsto(1+k)A(I+kA)^{-1}$. Applying that normalization also to two magnitudes gives $L=k/(2+k)$. [Exchange](Line-Records.html#exchange) · [Minimization](Line-Records.html#finite).

## 060 · A neutral scalar ambiguity and a common-scale test

*18 December 2026 · Benchmark*

A neutral singlet weight $u$ in one trial trace changes the linear quartic to $g^2/(u+3)$ with the angle unchanged. A two-loop Standard Model benchmark reaches the quarter at 3.96 TeV. Its running quartic is 0.07782 versus 0.12417 for the locked angular curvature there. A shared variance rule allows intersections sensitive to the matching prescription. They use mass-dependent inputs. [Trace action](Scale-Test.html#graded) · [Scale comparison](Scale-Test.html#running) · [Fits](Scale-Test.html#fits).

## 061 · Conditioning before and after a fixed orientation

*18 December 2026 · Nonlinear local test*

A field-biased distribution minimizing expected phase cost plus relative entropy gives $-\Lambda^4\log Z$. Permitting orientation to vary versus fixing each orientation population gives an exact gap $\Lambda^4\log[(Z_++Z_-)/(2\sqrt{Z_+Z_-})]$. Its first term is $\xi^2B^2(a\cdot\mathbf W)^2/(72\Lambda^4)$. Only the variable-orientation version automatically removes the calibration from this local cost. [Variation, gap and rotation test](Line-Records.html#let-the-inward-conditioning-vary-too).

## 062 · Static induced Z relative to the photon correction

*18 December 2026 · Conditional constitutive response*

At the quarter boundary the canonical neutral phase is $e[-ft+(2-3t)z/\sqrt3]$. Its mixed quadratic variation vanishes. A nonconstant response weight depending only on the square of that phase cannot preserve local photon–Z decoupling at every amplitude. In the entropy model the first induced static Z potential is $3\sqrt3 K^2/[8(K^2+m_Z^2)]$ times the photon **correction** in a flat patch with no direct neutral current or incoming free solution. The massive propagator accounts for the suppression. [Field equations](Line-Records.html#nonlinear) · [Scale dependence](Line-Records.html#what-survives-when-the-field-is-spread-out).

## 063 · Weight and signed reference labels

*18 December 2026 · Entry 782*

Use $\mathbb G_\lambda=\lambda\mathbb G_++(1-\lambda)\mathbb G_-$ with $\mathbb G_+=\mathbb G_1$ and $\mathbb G_-=\mathbb G_0$. The midpoint $\mathbb G_{1/2}$ cancels the mass. The signed coefficient is $\varpi=2\lambda-1$. On the primary branch $\lambda=\cosh^2(\xi/2)\ge1$. The metric and inverse are affine at fixed profiles in the advanced chart. The relative deformation squares to zero as a mixed tensor raised by the midpoint. [Convention and conversion](Spindles-782.html#weights).

## 064 · A reflection of the family

*18 December 2026 · Entry 782*

Exchange sends $\lambda$ to $1-\lambda$. Reflecting the inactive angular source coordinate about $\pi/2$ and reversing its clock and azimuth gives $\mathscr R^*\mathbb G_{1-\lambda}=\mathbb G_\lambda$ on extended charts. The paired potential is preserved and the mixed comparison reverses sign inside its square. This need not preserve the chosen physical boundaries. Law I acts at fixed weight. [Chart calculation](Spindles-782.html#does-the-minus-sign-correspond-to-an-actual-reflection).

## 065 · The sum of the coefficients and Newton’s coupling

*18 December 2026 · Entry 782*

For a positive total $A=c_1+c_0$ the independent shape coordinate is $\lambda=c_1/A$. Then $\ell=\ell_\star\sqrt A$. In the selected four-dimensional action, keeping $\mathcal B=c^3\ell^2/(16\pi G_N)$ fixed gives $G_N(A)/G_N(1)=A$. Fixing the core mass and dimensionless source shape instead gives $\sqrt A$ under the static closure. Neither choice determines the absolute value. [Scale calculation](Spindles-782.html#scale).

## 066 · Equal metrics with opposite comparison phases

*18 December 2026 · Entry 782*

The signed contraction of the balanced record matrix gives $\varpi=a/b$ and leaves an oriented ratio $\gamma=d/b$ with $4\lambda(\lambda-1)-\gamma^2=\det C/b^2$. Two stable minima of a reflection-symmetric record model can have the same $A,\lambda$ and opposite $\gamma$. The contraction and its transmission to the metric are proposed rules. [Matrix](Spindles-782.html#matrix) and [stationary example](Spindles-782.html#equilibrium).

## 067 · A closed axis excursion can move every flavor line

*18 December 2026 · Entry 782*

In the trial law $d\psi=i\gamma\,dP\,\psi$ an excursion of length $\pi/(2\sqrt{1+g^2})$ with strengths $+g,-g$ on opposite legs gives a return phase $2\arctan g$. At $g=\sqrt3$ all Cartesian lines return and the Fourier lines cycle. The determinant bound then requires $\lambda\ge3/2$ for this single matched excursion. Transporting all comparison standards through both conjugations cancels the change. [Return and controls](Spindles-782.html#return).

## 068 · The available rotations depend on which sign can be held

*18 December 2026 · Entry 782*

For fixed finite nonzero strength the trial connection is gauge equivalent to a real rotation connection. Using both signs with an independently retained frame generates $\mathfrak{su}(3)$ under unrestricted axis loops. A fixed bilinear conformal transformation cannot cycle a non-null line to a null one. The cycle permutes the earlier mass eigenspaces and preserves the spectrum. [Reach calculation](Spindles-782.html#reach) and [mass operator](Spindles-782.html#leptons).

## 069 · Reference signs and extremality require separate tests

*18 December 2026 · Entry 782*

At the positive reference the analytic charged radial function stays strictly positive for $0<\alpha<\pi/2$. At $\sin^2\alpha=1/4$ and $\sinh^2\eta=0.05$ the first positive double-root weight is about $1.28926$. The source-centered cycle example instead requires approximately $2.04577$ for a repeated root. A radial double root alone cannot establish the global horizon structure. [Threshold and derivation](Spindles-782.html#threshold).

## 070 · An eight-real-dimensional matrix frame

*18 December 2026 · Entry 785*

In a chosen null and transverse frame, a traceless three-by-three matrix self-adjoint for signature $(2,1)$ has $\operatorname{tr}L^2/2=\mathbb G_\lambda(v,v)$. Its determinant supplies an extra cubic. The shift of the paired radial entry $z$ by $\zeta\bar w$ produces a cubic response quadratic in the metric contrast in this calibration. [Derivation](Cubic-785-787.html#frame).

## 071 · The two signs have different radial thresholds

*18 December 2026 · Entry 785*

The references are two full metrics with a shared charged midpoint and opposite mass deformations. At $t=1/2,j=1/4$ the analytic contrasts giving the first positive and negative double zeros are $9\sqrt6/8$ and $-3/4$. The negative onset is equatorial. The reflected source and the fixed source are different comparisons. Entries 707 and 719 require a separate normalization if the agreeing state is to reach a double root. [Derivation](Cubic-785-787.html#are-the-idealizations-both-extremal).

## 072 · The Levi-Civita obstruction

*18 December 2026 · Entry 785*

A curvature and commutator determinant is $800$ modulo $1009$ at the specified analytic P1 point with $\lambda=9/8$. These generators span $\mathfrak{so}(4,4)$, excluding a nonzero parallel symmetric cubic on a connected domain containing the point. A moving comparison remains possible. [Derivation](Cubic-785-787.html#transport).

## 073 · The ordinary screen has a threefold cubic

*18 December 2026 · Entry 785*

The selected transverse plane gives $Q=R^2$ and $\det L=2R^3\cos(3\delta)/(3\sqrt3)$. A trace-cubic gradient at $I+L$ yields $(I+L)^2$. At $R^2=3/2$ its eigenvalues give the earlier ideal spectrum. The norm and the mass interpretation are assumptions. [Derivation](Cubic-785-787.html#spectrum).

## 074 · A weight response along the aligned potential

*18 December 2026 · Entry 785*

The projected screen connection satisfies $\partial_\lambda\omega=\sinh(2y)C_P k/S^2$. Its direction matches the aligned ordinary potential where both are nonzero in the chosen gauges. Its Maxwell divergence on a frozen leaf is nonzero at the checked point. An independent weight-three orientation field would need its own dynamics. [Derivation](Cubic-785-787.html#field).

## 075 · Two slots, three slots and a missing phase normalization

*18 December 2026 · Entry 785*

The mean squared off-diagonal part of an isotropic pure two-state record equals $\tan^2\theta_W=1/3$ in the line model. An unbiased pure three-state record gives $2/3$ in total and variance $2/9$ in each slot. Interpreting that variance as an angle requires a separate conversion to radians. [Derivation](Cubic-785-787.html#coherence).

## 076 · The lightest possible electron fails to single out the first comparison

*18 December 2026 · Entry 785*

In the trial repeated-phase ensemble the admissible candidate at count $k=20$ gives about 43 times less lightest mass share than $k=1$. A linear cost per repeat greater than $1.39484\times10^{-5}$ in these units uniquely favors the first count. No cosmological measure was derived. [Derivation](Cubic-785-787.html#selection).

## 077 · A common suppression and a common matching scale both need revision

*18 December 2026 · Entry 785*

Shared visibility with weak input $0.23122$ would give $m_e/m_\mu\simeq0.01313$, far above the direct mass ratio. The two-loop benchmark gives $x\simeq0.26119$ at the fitted 34.46 TeV gap, whereas the unmodified quarter crossing is near 3.96 TeV. These tests assume the specified comparison and running rules. [Derivation](Cubic-785-787.html#matching).

## 078 · A precise local spectrum and a nearly unreadable direction

*18 December 2026 · Entry 787*

Entries 212, 379, 420 and 479 distinguish a spire, a selected network and an entropically hidden extension. With one copied label per edge, conditioning on visible agreement leaves retention $1/(N+1)$ for the other label. Twelve orientations and four links retain about $6.74\times10^{-9}$ nats. A local relative angle can remain sharp while an external probe loses the mean cubic signal. No dimension count follows from loss of one record. [Derivation](Cubic-785-787.html#spires).

## 079 · The hierarchy can affect ordinary records without selecting a unique phase

*18 December 2026 · Entry 787*

A factorized constraint leaves the odds for the angle unchanged. In a toy detector that succeeds only when the energy threshold admits the lightest flavor alone, the success weight grows as the phase approaches the zero-electron boundary. This exhibits a possible feedback and favors competing counts too. [Derivation](Cubic-785-787.html#a-first-test-of-a-spectrum-dependent-record).

## 080 · A joint sign comparison produces reciprocal contrast

*18 December 2026 · Follow-up on Entries 707, 719 and 782*

For a retained purification of the two-slot matrix, select the normalized joint state obtained by a relative sign change. Ordinary averaging gives contrast $r_Z$ while the selected phase slope gives $1/r_Z=2\lambda-1$. The zero-probe success fraction $(2\lambda-1)^{-2}$ saturates the overlap bound for an involution. This gives an explicit model of the signed weights with positive incoming probabilities. A physical postselection rule and the identification with a metric remain assumptions. [Derivation and finite-probe test](Cubic-785-787.html#a-coherent-way-to-obtain-the-signed-weights).

## 081 · Dual modes in Step 2 and a stationary reading in Step 3

*18 December 2026 · Interpretive clarification following Entry 787*

**Working interpretation.** The two complete reference tensors are modes of the same opening available together in the Step 2 spotlight. The lane analogy concerns that joint role. In Step 3 all participating centrades constrain the stationary background and rotrade associations from which the observed combination is read. A shift can change the pairing as well as the relative weighting. No independent spacetime or probability is assigned to either sign.

**Trial calculation.** For fixed positive phase agreement $b$, the cost $r(1+2F_{\mathcal L})-b\log r$ gives $2\lambda_*-1=(1+2F_*)/b$ on the positive branch. At $b=1$ equal opposite displacements can leave the selected central frame fixed and increase $\lambda_*$ by the minimized mismatch. The cost is one possible implementation. Observation 080 is an optional coherent realization. [Derivation](Modes-and-Centrades.html#one-stationary-comparison-for-the-dual-modes).

## 082 · A cubic from which the interval can be recovered

*18 December 2026 · Cubic comparison*

For the calibrated split matrix family, $\det H_D=-(1024/3)\det(G)Q D^2$. Polynomial division and a real ninth root recover the normalized metric. In a basis adapted to a negative line, the cubic contains the alignment term $-\mathbf r\cdot(c^\dagger\boldsymbol\sigma c)$. The symmetrized product of two arrows can also be recovered by polarization. [Derivation](Inside-the-Cubic.html#recovery).

## 083 · The orientation freedom at fixed metric

*18 December 2026 · Cubic comparison*

The frame orbit of the cubic has dimension 56. At a fixed split metric, 20 continuous choices remain. These count possible tensor orientations locally. A purely metric action cannot distinguish them. [Derivation](Inside-the-Cubic.html#capacity).

## 084 · A sphere from stationary directions of the cubic

*18 December 2026 · Cubic comparison*

Nonzero $dD=0$ directions correspond to rank-one matrices with square zero. Their real projectivization gives the complex null lines of signature $(2,1)$, a three-sphere. This sphere belongs to each tangent space. A global leaf identification needs a transport law. [Derivation](Inside-the-Cubic.html#sphere).

## 085 · Two normalizations of one null line

*18 December 2026 · Cubic comparison*

The negative reference yields the round sphere and the positive reference gives a patch described by the anti-de Sitter hyperboloid. Their radii satisfy $\sinh\rho=\tan\chi$. The section metrics use normalized representatives. The direct trace metric on these singular matrices is degenerate. [Derivation](Inside-the-Cubic.html#charts).

## 086 · The extra clock and the two antipodes

*18 December 2026 · Cubic comparison*

The local choice $U=T$ gives the fourth-order relabeling $(T,\alpha,\beta)\mapsto(-\alpha,T,\beta-\alpha)$ and the conformal factor $\sec^2\chi$. The two section antipodes come from two separate reference reflections. The corresponding gravitational identification still belongs to Law I. [Derivation](Inside-the-Cubic.html#turn).

## 087 · How a projective point carries a triad

*18 December 2026 · Cubic comparison*

$\xi\xi^T$ retains exactly the sign quotient. With a Fourier choice it yields mutually unbiased spatial and comparison bases. A $\pi/3$ phase cycles the real triad and preserves each complex line. Three equally weighted phase choices erase the ordered transverse mean while preserving the unordered triangle. [Derivation](Inside-the-Cubic.html#spindle).

## 088 · A pointwise three-to-one trace split

*18 December 2026 · Cubic comparison*

Each normalized singular matrix splits into orthogonal parts of quadratic sizes $3/4,1/4,-1$. A common compact trace normalization gives the earlier weak boundary ratio. Physical coupling matching remains open. [Derivation](Inside-the-Cubic.html#ratio).

## 089 · A relative lepton angle and a test of stationarity

*18 December 2026 · Cubic comparison*

Equal longitudinal and transverse lengths in the two-frame comparison give the leading $2/3$ ratio on the positive branch. A common rotation leaves all projections unchanged. At fixed amplitude normalization the trace primitive of the corrected convex mass response has no interior stationary phase near $2/9$. Additional conditioning would have to supply an opposing slope. [Derivation](Inside-the-Cubic.html#mass).

## 090 · The plane generated by an arrow

*18 December 2026 · Local comparisons*

For unit positive arrows with distinct real roots, the arrow and its normalized traceless square span a positive plane. The normalized product sends angles to minus their sum. Squaring has exactly three fixed directions there. Their physical permutation is a separate transport question. [Derivation](Inside-the-Cubic.html#plane).

## 091 · Three singular directions retain a loop angle

*18 December 2026 · Local comparisons*

The interval of a combination depends on pair magnitudes. The cubic also reads the cosine of the Cartan angle. An explicit family keeps all three pair readings fixed while the angle changes. Independent antipodal averaging at fixed sphere normalization leaves the real triple reading determined by the pair data. [Derivation](Inside-the-Cubic.html#loop).

## 092 · Two three-line combinations agree spectrally

*18 December 2026 · Local comparisons*

Under equal weighting of two legs, matching $Q=3/2$ and the determinant profile for every loop phase gives precisely the two relative patterns $(-1,-1,-1)$ and $(2,2,-1/4)$. Only the latter has the earlier negative electron line. A loop angle of $2/3$ radian gives $2/9$ in the amplitudes. Its physical selection is open. [Derivation](Inside-the-Cubic.html#signed).

## 093 · Four lines can share the phase and five cannot

*18 December 2026 · Local comparisons*

If every triple in one signature $(2,1)$ comparison space has the same absolute Cartan angle in $(0,\pi/2)$, four distinct null lines are possible and five are excluded. The Gram determinant imposes a fourth-reference test on the pair magnitudes. This limits one universal loop hypothesis, leaving selected loops and different localizations available. [Derivation](Inside-the-Cubic.html#four).

## 094 · Canonical local comparison

*18 December 2026 · P1 convention and tests*

**Canonical local object.** For each P1 spotlight take the symmetric cubic $C_\lambda$ with $C_\lambda(v,v,v)=\det L_\lambda(v)$. Its matrix coframe $L_\lambda$ is the working representation. The normalized cubic recovers the metric, and its extra orientation data allow comparisons beyond the interval. Law I and the conditional gravity action remain unchanged. The frame chosen by the centrades, global transport and the physical interpretation of the comparison channels are open. [The canonical cubic and the two modes](Inside-the-Cubic.html#weight).

## 095 · A common line in the dual mode contrast

*18 December 2026 · P1 convention and tests*

The contrast of the two coframes squares to $C_P^2|w|^2 E_{13}$ and cubes to zero. This singles out one singular direction for all sensitive arrows at the same point. The interval combines linearly. The cubic has a cross term proportional to $\lambda(1-\lambda)$. The stationary weight is still open. [The canonical cubic and the two modes](Inside-the-Cubic.html#weight).

## 096 · A symmetry test for the calibration

*18 December 2026 · P1 convention and tests*

The combined source and weight reflection preserves the metric and generally changes the baseline cubic. Rotating the complementary transverse pair to $(n,-q)$ lifts the reflection to matrix conjugation. This optional calibration preserves the ordinary mass screen. It concerns the extended source chart only. [The canonical cubic and the two modes](Inside-the-Cubic.html#weight).

## 097 · Law I in the wider opening

*18 December 2026 · Matter and gravity*

Canonical restatement. Event lines agree across compatible representations. One metric and the complete material response descend. Exchange transports the whole realization. A local $L_i$ is one spotlight. Joint conditioning of signed weights is a hypothesis. [Derivation](Matter-and-Gravity.html#law).

## 098 · A projector from two records

*18 December 2026 · Matter and gravity*

The marked complex null line leaves a phase ambiguity. A cyclic self-adjoint reading with simple real spectrum can supply a conjugation and a second line. Removing one negative matrix direction after the real projection gives the P1 ordinary block in the worked frame. A regular global quotient still requires descent. [Derivation](Matter-and-Gravity.html#plane).

## 099 · An effective stress from an upstream action

*18 December 2026 · Matter and gravity*

When all base metric variations can be lifted, stationarity along the kernel of extraction makes the total on-shell stress independent of the lift within that model. A common-strain model avoids coupling an unconstrained smooth bulk stress to curvature supported only on a single slice. [Derivation](Matter-and-Gravity.html#variation).

## 100 · The paired first variation

*18 December 2026 · Matter and gravity*

For $X=L_0(v)$ with $X^3=0$ and $L_0(n)=X^2\ne0$, two fixed material probes obey $\dot D(v+n)-\dot D(v)=\dot G(n,n)$. Orientation shifts cancel to first order. [Derivation](Matter-and-Gravity.html#pair).

## 101 · An explicit thirty-record inverse

*18 December 2026 · Matter and gravity*

Twenty fixed-metric directions and ten independent horizontal strains have rank 30 in the supplied material test. The ten paired differences have determinant $-36864$ in the displayed basis. This is a local response result under a fixed horizontal choice. [Derivation](Matter-and-Gravity.html#rank).

## 102 · Where a material mismatch survives

*18 December 2026 · Matter and gravity*

Twenty auxiliary orientations can fit twenty independent local readings. Adding ten matched partners leaves a rank-ten relaxed quadratic cost. A constant-label-gradient example solves the restricted stationary equations with a tuned cosmological term. [Derivation](Matter-and-Gravity.html#relax).

## 103 · Signed displacement and mass

*18 December 2026 · Matter and gravity*

Use $\lambda$ for weights, $\varpi=2\lambda-1$ for signed comparison and $M/\ell$ for the shift of $z$. The infinitesimal shift is metric self-adjoint. The signed endpoints do not bound the primary branch. [Derivation](Matter-and-Gravity.html#sign).

## 104 · Separating the shared strain and the signed weight

*18 December 2026 · Matter and gravity*

Two pairs with equal ordinary projection give $dR_2-dR_1=12C_P\,d\varpi$ when the remaining complementary parameters are held fixed. With the two further readings the linear test has rank 31. A trial common conditioning cost can alter the earlier stationary weight. [Derivation](Matter-and-Gravity.html#joint).

## 105 · What the normalized shear leaves free

*18 December 2026 · Entries 797–798*

In the connected family of $J$-unitary conjugations commuting with the normalized P1 shear, an axis angle $\theta$ and imaginary shift $h$ can change the reference plane at fixed cubic and metric. A null pair and its traceless products yield the four-plane, with projection $E(E^TGE)^{-1}E^TG$. This orbit uses the original relative calibration of the two squares. [Derivation](Selecting-Pi.html#plane)

## 106 · The paired response after all twenty adjustments

*18 December 2026 · Entries 797–798*

The existing local matter cost is independent of a free $\Pi$. The thirty matched records give zero minimized quadratic cost for a common translation, while their relative displacements give a positive rank-eight response. Choosing a pair by the sum of its two separately relaxed costs is an additional selection principle. In the raw calibration its minimum is near $94.202^\circ$ and $h=0.101271$. [Derivation](Selecting-Pi.html#action)

## 107 · Joint selection in a balanced example

*18 December 2026 · Entries 797–798*

For normalized positive weights the doubled-angle mean $\zeta=\sum_i w_i e^{2i\phi_i}$ controls the minimum $240-104|\zeta|$. The preferred shift vanishes. The axis is half the argument, with an angular degeneracy at zero. The construction averages separately relaxed costs and assumes a common transport. Allowing two symmetric record weights to vary with an added entropy cost gives a threshold $\beta_c=\cos\delta/(104\sin^2\delta)$ for a free plane. For a fixed bisecting P1 plane the weights stay equal. The choice of entropy cost, prior and scale remains open. [Derivation](Selecting-Pi.html#joint)

## 108 · The gravity quotient can overrule a local preference

*18 December 2026 · Entries 797–798*

The original P1 translation fibers force $\sin\theta=h=0$ in this family. Keeping that base costs $104(|\zeta|-\operatorname{Re}\zeta)$ above the local minimum in the balanced example. Re-indexing the geometry would require a new admissible source and quotient. [Derivation](Selecting-Pi.html#quotient)

## 109 · What three localizations can reconstruct

*18 December 2026 · Entries 797–798*

Two readouts retain the same $a$, limiting their rank to seven. With two nonparallel axes and three distinct imaginary shifts, angular inversion and quadratic interpolation recover all eight components of a common transported input. Varying only the angle at zero shift gives rank at most six. [Derivation](Selecting-Pi.html#scrub)

## 110 · Pure renderings and different senses of residue

*18 December 2026 · Entries 797–798*

The axis variance $\Delta=1-|\zeta|^2$ satisfies $\bar P-\bar P^2=\Delta I_2/4$ for the averaged line projector. Aligned records can disagree with a fixed gravity frame. Orthogonal records can cancel the preference entirely. Neither the resulting conditioning cost nor this variance is a detector pole residue by definition. [Derivation](Selecting-Pi.html#residue)

## 111 · Relative Higgs comparison and the Z test

*18 December 2026 · Entries 797–798*

A shared gauge frame and a relative scalar kinetic cost give the trial coefficient $\Delta$. At fixed original potential, W and Z masses scale together. The relative and mean neutral probes share one pole with different residues. A varying normalized comparison adds a gradient contribution. Canonical normalization fails at $\Delta=0$. No ortho detector identification or long-range Z is established. [Derivation](Selecting-Pi.html#higgs)

## 112 · Where the comparison and gauge labels must diverge

*18 December 2026 · Entries 797–798*

In the direct identification of material axes with equal-scale massive neutral directions the averaged determinant is $m^4\Delta/4$. Finite variance then removes the massless photon. A variable copy label with a common gauge kernel avoids the conflict. Entries 797–798 motivate separate [translation tests](Selecting-Pi.html#translation) for each part of the Standard Model, including its coupled consequences. [Derivation](Selecting-Pi.html#neutral)

## 113 · Two transported products can hold one plane

*18 December 2026 · Entries 799–811*

A rank-one leakage test with null determinant and negative norm characterizes an eight-parameter orbit locally. Two such orbits have a transverse intersection in an exact rational example. A norm built from both products makes the projector disagreement strictly minimal. The action is defined on a comparison. No intrinsic one-body law chooses P1. Earlier numerical results for a sum of unmixed costs address a different class. [Derivation](Shared-Plane.html#pair)

## 114 · Stiffness can survive zero selection stress

*18 December 2026 · Entries 799–811*

A compatible transverse pair stays at zero minimized cost for small changes of its two cubic inputs. A repeated family displaced by $\epsilon$ with weight $w$ leaves $w\epsilon^2/[2(1+w)]$ in the quadratic model. Variation with the volume, transport and constraints is needed to turn the cost into a Law I source. [Derivation](Shared-Plane.html#third)

## 115 · The common conjugation has a closed solution

*18 December 2026 · Entries 799–811*

Put the weighted spanning columns in $Z$ and $M=ZZ^\dagger$. The unique positive solution $C\bar M C=M$ satisfies $C\bar C=I$. Its real form minimizes the summed imaginary squared offsets. Twice the cost is the sum of singular values of $Z^TZ$ minus total weight. Rank-deficient records may approach a zero infimum with no common real placement. [Derivation](Common-Reality.html#fit)

## 116 · Flattening and fitting retain different information

*18 December 2026 · Entries 799–811*

After a common fit, a unit complex record is $\cosh r\,n+i\sinh r\,b$. Its ordinary endpoint is $n$. Retaining the tangent vector $rb$ makes this reversible. The full endpoint discards three real data per record before independent constraints. A tilt-dependent error can persist even when the ordinary record has none. An exact family varies the separation from coincidence to orthogonality at fixed minimizing frame and cost. [Derivation](Common-Reality.html#flatten)

## 117 · A local common plane still needs a real transition law

*18 December 2026 · Entries 799–811*

A positive pair norm supplies a timelike line in a selected Lorentzian plane. Multiplying that line by $i$ gives a positive real form. A supplied complex isometry compares it with the fitted event form. A symmetric trace penalty keeps the event fit soluble. A common parallel form exists on a connected comparison graph exactly when all return maps preserve one such form. [Derivation](Common-Reality.html#joint)

## 118 · An Ernst point is the signed trace of plane products

*18 December 2026 · Entries 799–811*

On the model orbit $\sum G^{ab}p_a\star p_b=P_X-I/3$ for a positive rank-one projector. The trace sees four of eight orbit variations. Its derivative on arbitrary planes has rank six. A compromise outside the orbit needs further tests. This is a field line in three complex channels, distinct from Law I(a)'s event line. [Derivation](Ernst-Bridge.html#trace)

## 119 · Fixed P1 fibers locally freeze that field

*18 December 2026 · Entries 799–811*

On the full orbit a seven-row minor is $6(r^2-1)^2$. For generic $r$ the remaining local curve of planes annihilating the old translation fibers fixes the field line. The earlier two-parameter experiment is also invisible to the line map. A varying Ernst field needs more than a changed projector in that fixed coframe. [Derivation](Ernst-Bridge.html#vertical)

## 120 · A lost equation on a null branch

*18 December 2026 · Entries 799–811*

The line $(H,1,0)$ has zero target kinetic term even for nonharmonic $H$. Variation first into $(H,1,b)$ yields $-4\Delta_hH$ at $b=0$. The complex extension has two real null directions. A smooth twist without strings forces all imaginary residues to vanish for the specified positive real-center pole class. [Derivation](Ernst-Bridge.html#variation)

## 121 · Local normalized weights fail a harmonic test

*18 December 2026 · Entries 799–811*

A positive average of constant scalar readings with harmonic weights satisfies a weighted divergence law. At a two-pole test point its ordinary Laplacian is $-5/27$. A comparison of neighbors can instead give the Poisson equation under a prescribed gradient cost. That cost remains additional input. [Derivation](Ernst-Bridge.html#weights)

## 122 · Many ends fit one projective scalar equation

*18 December 2026 · Entries 799–811*

On a round projective sphere $H=1+\sum \mu_i\cos(2\chi_i)/\sin\chi_i$ is the unique solution with the indicated singular parts. The missing odd first harmonics remove the resonance. The scalar energy is positive on fixed-mean variations with gap $5/\ell^2$, while its unconstrained constant mode is negative. A synchronized line formula maps events to the charged field. [Derivation](Projective-Sources.html#poles)

## 123 · Where the mass in z goes

*18 December 2026 · Entries 799–811*

The static charged trial has individual residues $M_i$ read by limiting area and flux. The local ordinary coefficient $S_i=\sin^2\chi_i(1-H^{-2})/2$ recovers the analytic self term at first order. Its mixed derivatives are nonzero. Distributed exterior charge cancels the end fluxes globally. The circular plateau agrees at first order and differs at second order from neutral P1. Imposing one shared original contrast on equal-sign balanced ends with the old calibration would force equal nonzero masses. [Derivation](Projective-Sources.html#mass)

## 124 · A supported branch with an adverse kinetic test

*18 December 2026 · Entries 799–811*

A covariant charged phase and clock action produces the round static branch. Constant first-order proper density fixes the linear coefficient three. Affinity of the densitized current extends it exactly. A wrong-sign homogeneous clock test precludes claiming a stable matter theory. The unrestricted four-dimensional equations on the ansatz were checked symbolically. [Scope and reproducibility](Entry-811.md). [Derivation](Projective-Sources.html#action)

## 125 · One sign, two readings

*19 December 2026 · Entries 820–841*

A determinant-preserving left phase on a spotlight block reaches the block antipode at half a turn. Its matrix is the negative of the Ernst representative. Its adjoint action instead preserves the block and flips the spinor. Neither operation alone identifies CPT. [Derivation](Cubic-Transport.html#lift)

## 126 · The half-current transports the projector

*19 December 2026 · Entries 820–841*

Half the stationary current is the unique off-diagonal connection preserving the line projector in the chosen ambient comparison. Its curvature spans the stabilizer on the unrestricted orbit. The full current is flat. [Derivation](Cubic-Transport.html#connection)

## 127 · A line can forget a loop that a frame remembers

*19 December 2026 · Entries 820–841*

In the normalized null chart the shear of a closed comparison equals twice its signed area. A rotating equal-charge-and-mass case supplies a local check with zero scalar phase outside the rotating black-hole range. [Derivation](Cubic-Transport.html#kn)

## 128 · The restriction goes beyond the original fibers

*19 December 2026 · Entries 820–841*

Under adjoint transport by a nontrivial returned shear no four-plane of the P1 signature is invariant. The image of the infinitesimal generator is nonpositive and the kernel has induced rank one. A transported plane requires compensation or re-selection. [Derivation](Cubic-Transport.html#area)

## 129 · Eliminating local references leaves squared triangle areas

*19 December 2026 · Entries 820–841*

With straight comparisons and complete product weighting the residual per coupling is the determinant of the two-dimensional covariance. It first sees three centrades. Free potentials at fixed spread minimize on one affine real line. This is conditional flattening of a single complex potential. [Derivation](Cubic-Transport.html#feedback)

## 130 · The two Lorentz readings require an identification

*19 December 2026 · Entries 820–841*

The old gravity plane meets the traceless block lift in two directions. The projected quadratic form loses rank. A pointwise isometry exists, yet the native phase fails to preserve that plane in general. [Derivation](Lane-Descent.html#block)

## 131 · The antipode admits two spin lifts

*19 December 2026 · Entries 820–841*

Preserving both calibrated frames recovers the normalized event pair on the round group. Spinors on the projective leaf have two possible descent signs. Opposite signs in opposite frames can describe one lift. [Derivation](Lane-Descent.html#spin)

## 132 · The missing phase has curvature

*19 December 2026 · Entries 820–841*

A pair of chiral directions fixes a null twistor ray up to a relative phase. The corresponding circle bundle has a global obstruction. Even equal axial labels leave a geometric dephasing test. [Derivation](Lane-Descent.html#sky)

## 133 · Law I(a) in two equivalent forms

*19 December 2026 · Cubic foundation v0.8*

**Foundational convention.** Gravitational identity belongs to the complex event line. On the connected determinant-normalized two-by-two group leaf we equivalently identify the points related by a symmetry preserving both calibrated lane coframes individually. This means fixed frames, with no compensating rotation of their labels. [Derivation](Spin-Paths.html#quotients)

## 134 · Selecting a spin doublet

*19 December 2026 · Cubic foundation v0.8*

The lowest odd scalar harmonic and a fixed unit phase character select two complex amplitudes. The resulting kernel gives exact propagation by integration or a tetrahedral sum. [Derivation](Spin-Paths.html#paths)

## 135 · A complete geometric phase

*19 December 2026 · Cubic foundation v0.8*

The endpoint overlap restores the full phase modulo $2\pi$ even for an antipodal return. Two different full rotations with the same endpoint can yield different geometric phases. [Derivation](Spin-Paths.html#berry)

## 136 · A common geometry hypothesis

*19 December 2026 · Cubic foundation v0.9*

> Spatial localization and quantum-state localization are two distinct constraint reductions of a common underlying geometry, with interference recording information retained through the reduction.

The shortest separation of two Hopf fibers in the round reference equals the pure-state angle in radius units. A triad of calibrated fidelity tests recovers projective spatial distance. [Derivation](Common-Geometry.html#recover)

## 137 · From a projective orbit to a Bloch sphere

*19 December 2026 · Cubic foundation v0.9*

The pure joint state keeps the projective sign identification across its entire interior. The Hopf direction shrinks continuously, becoming unobservable at a pure endpoint. The compact weight is distinct from the general signed P1 parameter. [Derivation](Common-Geometry.html#fiber)

## 138 · A geometric reading of the two-tag calculation

*19 December 2026 · Cubic foundation v0.9*

At equal priors and for pure markers, optimal distinguishability equals the surviving normalized fiber length. The signed imbalance has magnitude equal to unconditioned path visibility. Random exclusive marking can give a different contrast at the same visibility. [Derivation](Aethic-Spin.html#kernel)

## 139 · Record constraints come before weights

*19 December 2026 · Cubic foundation v0.9*

Aethic validity is evaluated on the declared route structure. A zero contribution can have a nonzero first variation. Orthogonal endpoint spans determine when restriction acts by a projector. A spin ray alone can lose a spatial record. [Derivation](Aethic-Spin.html#restrict)

## 140 · Reconstruction from analyzer data

*19 December 2026 · Cubic foundation v0.9*

The real matrix with entries twice the pairwise qubit fidelities minus one must be a Gram matrix of unit vectors in dimension at most three. Two anchors leave a sign graph. A calibrated quadrature test can determine the remaining reflection on a nondegenerate triple. [Derivation](Aethic-Spin.html#signcheck)

## 141 · A spatial node does not choose a spin preparation

*19 December 2026 · Cubic foundation v0.9*

The spin bilinear is even under the lift sign. The rotational derivative of the covariant Berry term gives its angular response. A stationary localized curl current can carry angular momentum even at fixed total mass. [Derivation](Spin-at-a-Node.html#gravity)

## 142 · Two different optical phases

*19 December 2026 · Cubic foundation v0.9*

Squaring a direction spinor constructs the circular screen vectors. A polarization cycle at fixed direction gives half the Poincaré solid angle with the chosen sign. A definite helicity transported in direction space gives the full signed solid angle. [Derivation](Spin-at-a-Node.html#light)

## 143 · A projective geodesic reverses the screen

*19 December 2026 · Cubic foundation v0.9*

Parallel transport along a half great circle followed by the deck identification returns the tangent and reverses both transverse vectors. A common Jones sign leaves the Stokes coordinates fixed. [Derivation](Spin-at-a-Node.html#screen)

## 144 · Held and mobile selection differ

*19 December 2026 · Cubic foundation v0.9*

The Berry gradient form of the joint state selects one doublet at any nonzero held interior bias. The symmetric moving model has a four-dimensional ground sector with dimensionless gap 12. Both statements depend on the chosen line and operator. [Derivation](Spin-Selection.html#moving)

## 145 · A conditional correction to the cubic

*19 December 2026 · Cubic foundation v0.9*

Within either moving ground doublet the mean bounded weight is one third or two thirds. The signed coordinate sends squared norm two ninths outside the lowest sector. The cubic correction is one eighteenth of the closing coefficient under the optional P1 identification. There is no flavor phase derivation. [Derivation](Spin-Selection.html#bias)

## 146 · The determinant from a coherent experiment

*19 December 2026 · Cubic foundation v0.9*

The excess above independently optimal pairwise phase loss yields the old covariance determinant to fourth order in a small calibrated patch. Finite complete agreement requires a closed semicircle of a great circle. [Derivation](Collective-Interference.html#fit)

## 147 · Calibrating the positive norm

*19 December 2026 · Cubic foundation v0.9*

A one-chart collection can run away in the trial negative-line fit. Two complementary centered collections with nonzero spread give reciprocal scales. Spanning data fix a unique negative line. A dynamical transfer to the ordinary plane remains open. [Derivation](Collective-Interference.html#positive)
