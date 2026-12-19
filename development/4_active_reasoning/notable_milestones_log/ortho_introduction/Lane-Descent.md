# What survives the antipode?

**Cubic foundation v0.9.** The [closed screen comparison](Spin-at-a-Node.html#screen) distinguishes a polarization ray from a transported transverse frame.

**Foundational convention.** Gravitational identity belongs to the complex event line. On the connected determinant-normalized two-by-two group leaf we equivalently identify the points related by a symmetry preserving both calibrated lane coframes individually. This means fixed frames, with no compensating rotation of their labels.

**Quantum spin.** [From the two lanes to a quantum spin](Spin-Paths.html) derives the two-state sector, the discrete path sum and the endpoint term of the Berry phase.

*Projective Gravity · Cubic foundations v0.7 · A reading of Entries 827–841*

The strongest development in v0.6 is the coexistence of two descriptions of the same pair on the group leaf. Normalizing an event line leaves two representatives. Preserving both invariant frames also leaves exactly two possibilities. Those statements can be tested without a particle model. What happens to a spinor, a complete light ray or the old gravitational ruler requires three more calculations.

[Law I](#law) · [Which spacetime?](#block) · [Spin structures](#spin) · [Celestial phase](#sky) · [Disk test](#disk) · [Limits](#audit)

## 1. Why the agreement on Law I(a) matters

On a connected matrix group write $\theta_L=q^{-1}dq$ and $\theta_R=dq\,q^{-1}$. A map preserving $\theta_L$ point by point in a fixed basis satisfies $d(f(q)q^{-1})=0$, so it is left multiplication by a constant $a$. To preserve $\theta_R$ as well requires $\operatorname{Ad}_a=I$. This leaves the center.

For $SU(2)$ and $SL(2,\mathbb C)$ the center is $\{I,-I\}$. Meanwhile on a complex block with $\det q=\ell^2\ne0$ the normalized representatives of the line satisfy $\det(\lambda q)=\lambda^2\ell^2=\ell^2$. They are exactly $q$ and $-q$. On $SL(3,\mathbb C)$ both arguments give cube roots of unity. The other two scalar multiples of a nonzero Hermitian-type matrix leave its real slice.

There is an operational assumption here. This argument preserves ordered, calibrated coframes. Preserving the metric, the existence of flat connections, or just the set of lanes up to a constant rotation gives more freedom. For instance $q\mapsto aqb^{-1}$ rotates the two coframes separately by constant adjoint maps. The identity criterion needs records that fix those frame comparisons, or a separate reason to demand equality. The conclusion also needs the actual group-leaf hypotheses. In a deformed geometry a line identification can survive even if the two global invariant frames cease to exist.

### What it says about (b) and (c)

For a bi-invariant group metric the invariant frames have flat metric connections with torsion $\mp[X,Y]$. The contracted torsion vector vanishes by unimodularity. With the signs in §8f of the foundation the teleparallel identity $R=-\mathbb T+2\,\operatorname{div}v$ then gives $R=-\mathbb T$ pointwise. The central antipode preserves both frames. Integrating a descended local density over a degree-two cover counts it twice. This is a clean realization of the local integrand and factor in Law I(b). It leaves the choice of a gravitational action, the quotient source and general field equations to be established. The torsion of a chosen lane connection and the intrinsic torsion of a cubic structure live in different constructions. See [the teleparallel review](https://arxiv.org/abs/2106.13793).

For (c), multiplication by $i$ on the complexified block commutes with left and right multiplication and squares to the antipode. It exchanges the two oppositely normalized quadrics. On a given manifold replacing $g$ by $-g$ preserves the Levi-Civita connection, the curvature with one raised index, the covariant Ricci tensor and $G_{ab}$. It reverses the scalar curvature **and the all-lowered Riemann tensor**. The scalar-curvature part of the action reverses sign. At fixed $\Lambda$, $\Lambda g_{ab}$ reverses too. Covariance of the complete sourced equation needs the corresponding matter and cosmological prescription. The algebra does not turn the two readings into gauge equivalents.

The [phase lift](Cubic-Transport.html#lift) now distinguishes an antipode on one block, a central element on the whole cube and the sign of an off-diagonal spinor. Equating these three would lose the dependence on the chosen spotlight.

## 2. Do the original gravity plane and the Minkowski block coincide?

Work at $c=E_{22}$ in the antidiagonal convention. The original P1 directions in the traceless space are

$$
A=\operatorname{diag}(1,-2,1),\quad M=E_{13}+E_{31},
\quad U=E_{12}+E_{23},\quad V=U^T .
$$

Write the full block on axes 1 and 3 as

$$
x=\begin{pmatrix}a+ib&M_0+N\\M_0-N&a-ib\end{pmatrix},
\qquad \det x=a^2+b^2+N^2-M_0^2 .
$$

Its literal embedding has zero middle entry and generally nonzero trace. The **traceless lift** fills the middle entry with $-2a$. For this lift $B=3a^2+M_0^2-b^2-N^2$ on the diagonal quadratic reading. Its intersection with P1 is $\operatorname{span}(A,M)$. Without the lift only $M$ belongs to both. The remaining $b,N$ belong to the old complementary directions. In fact projecting the lifted block straight into P1 loses them both and yields only the rank-two positive reading $3a^2+M_0^2$. This cannot be the desired Lorentzian metric.

An explicit repair at one point is possible. Set $S=(U+V)/\sqrt2$, $T=(U-V)/\sqrt2$. Then

$$
\boxed{j(x)=\frac{a}{\sqrt3} A+bM+NS+M_0T,\qquad
 B(j(x),j(x))=\det x.}
$$

This sends time to the old timelike line and the waist tangent to a spatial two-plane. It preserves the partner sign. It is one choice of how to identify rods and clocks. It rotates some block data into the off-diagonal slot. In particular it is not the native inclusion. Any Lorentz transformation on its image supplies another pointwise choice. A spacetime identification requires a transport law for $j$, rank four and the [quotient conditions](Ernst-Bridge.html#descent). Matching the two quadratic forms alone does not supply that law.

### A test for the proposed photon

Consider the native phase $D_\theta=\operatorname{diag}(1,e^{i\theta},1)$ acting by conjugation. A scalar multiple puts the same adjoint action in $SU(2,1)$. It fixes the entire block and the scalar line. But in the [earlier basis](Shared-Plane.html#algebra),

$$
\begin{aligned}
D_\theta U D_\theta^{-1}&=\cos\theta\,U+\sin\theta\,\widetilde U,\\
D_\theta V D_\theta^{-1}&=\cos\theta\,V+\sin\theta\,\widetilde V.
\end{aligned}
$$

At a quarter turn both null directions are entirely complementary. Only $\theta\in\pi\mathbb Z$ keeps the P1 plane as a set. The active phase with fixed old fibers is precisely the angular motion excluded by the original gravity test, except at these signs.

There is a short obstruction stronger than the example. If $j$ identified a neutral block equivariantly with P1 for this same continuous phase, its entire image would have to be fixed. Only $A,M$ in P1 are fixed. Even if one changes the plane inside the eight-dimensional admissible orbit, the infinitesimal stabilizer of a plane in that orbit is zero by the rank-eight tangent test. In the full traceless space the phase-fixed subspace has signature $(2,2)$, so it cannot house a neutral four-dimensional Lorentzian plane for $B$ at all.

This makes the old photon question much sharper. One option is to let the identification map and projector transform with the phase, while requiring all ordinary observations to descend unchanged. A second is to realize the physical photon by a different combined action on material channels. A third is to change the gravity extraction. Simply declaring the native phase to be electromagnetism while retaining the old fixed projection fails. This calculation says nothing by itself about a photon mass.

## 3. A genuine two-way choice of spinor descent

The scalar, spinor and vector slots in the cubic give the exact determinant identity
$\det Y=\alpha\det x-\psi^\#\operatorname{adj}(x)\psi$ in the block convention. For nonzero rank-one momentum $p$, the equation $\operatorname{adj}(p)\psi=0$ identifies a spinor line. The commuting rank-one bilinear $\psi\psi^\#$ then has the same image as $p$ and is proportional to it for a nonzero solution. The full scalar part $\psi^\#\psi$ of the Jordan square need not be invariant under a general block Lorentz congruence. It is the block-valued rank-one map that is equivariant.

A real-slice column and its conjugate row carry the data of one two-component spinor. They can be packaged as a Majorana-type pair. Reality does not choose its mass, statistics or gauge representation. A nonzero Majorana mass for a single charged Weyl species would break a continuous phase under which that mass term is charged. A Lorentzian spacetime permits independent left and right fields. The proposed restriction is a condition on the field slots. The two Euclidean lane factors are not automatically weak isospin.

### The spatial antipode and the two lifts

For the round spatial quotient $\mathbb{RP}^3$ at fixed cylinder time, fix a left-invariant orthonormal frame upstairs. Its deck transformation has identity differential **in that frame**. Its spin lift is a sign. The two spin structures are

$$
\psi(-q)=\varepsilon\psi(q),\qquad \varepsilon=\pm1.
$$

The spin change of frame between left and right trivializations is represented by $q$ or its inverse. It changes sign under $q\mapsto-q$. Thus a section with sign $\varepsilon$ in the left frame has sign $-\varepsilon$ in the right frame for the **same** spin structure. An antiperiodic coefficient in one lane can be periodic in the other. A choice of lane cannot by itself manufacture a second species.

Use the orientation convention in §8g. At degree $k$ the left-frame Levi-Civita eigenvalues are $(k+3/2)/\ell$ and $-(k+1/2)/\ell$, with multiplicities $(k+1)(k+2)$ and $k(k+1)$. Coefficients have parity $(-1)^k$. Reindex the negative branch by $n=k-1$ and the positive by $n=k$. The quotient then retains precisely

$$
\boxed{\lambda_n=\frac{\varepsilon(-1)^n(n+3/2)}{\ell},
\qquad m_n=(n+1)(n+2),\quad n=0,1,\ldots .}
$$

| $n$ | Multiplicity | $\ell\lambda_n$, even left-frame lift | $\ell\lambda_n$, odd left-frame lift |
|---|---|---|---|
| 0 | 2 | $+3/2$ | $-3/2$ |
| 1 | 6 | $-5/2$ | $+5/2$ |
| 2 | 12 | $+7/2$ | $-7/2$ |
| 3 | 20 | $-9/2$ | $+9/2$ |

The spectra of the squares coincide. The signed Dirac spectra differ. As a check the regularized signed count is $\eta(0)=\varepsilon/4$. Indeed the alternating generating series is $2/(1+t)^3$. Equivalently the signed heat sum for $|\ell D|$ is $2\varepsilon e^{-3s/2}/(1+e^{-s})^3$. Its constant term at $s=0$ gives $\eta(0)$ by the Mellin transform. This agrees with [the spherical space-form result, Corollary 3.3](https://www.math.uni-potsdam.de/fileadmin/user_upload/Prof-Geometrie/Dokumente/Publikationen/determinante.pdf). This spectral fact is established mathematics. Its use here is a check on the two frames and on what a detector of the sign could distinguish.

### What this does to the proposed mass coupling

For two Weyl fields in a **common** frame with deck signs $\varepsilon_1,\varepsilon_2$, the bilinear $\psi_1^T\epsilon\psi_2$ transforms by their product. A constant untwisted scalar mass requires equal signs. Opposite signs require a compensating odd coefficient or a different bundle map. If the two fields were first recorded in opposite lane frames, one sign must be converted before making this comparison. In a simple doubled Hamiltonian with blocks $D,mI,mI,-D$ in this common bundle, squaring gives $D^2+m^2$ in both blocks. The energies are $\pm\sqrt{(n+3/2)^2/\ell^2+m^2}$ in natural units. This construction supplies neither $m$ nor an electroweak assignment.

The spatial deck map of $\mathbb R\times S^3$ fixes the time coordinate. In contrast the full Lorentzian block map $x\mapsto-x$ reverses its time direction. A specified embedding and a lift to fields are necessary to compare them. The block calculation with $\gamma^5$ does not force charge conjugation on an equal-time quotient. In particular the complex Lorentz step in [the CPT argument](https://arxiv.org/abs/hep-ph/0309309) requires further field-theory hypotheses to give CPT.

The round scalar vacuum example in §8i illustrates a different effect. Keeping odd or even positive frequency labels in $\sum n^3/(2\ell)$ gives respectively $-7/(240\ell)$ or $1/(30\ell)$ under the same zeta prescription. Their sum is the cover answer. A change of spin lift for the free Dirac operator instead leaves all $|\lambda_n|$ unchanged. The scalar vacuum-energy test cannot be carried over unchanged to spinors.


## 4. The two lanes label a ray up to one circle

For an oriented orthonormal pair $x,w$ in the Euclidean block, the gnomonic line has direction and moment $e=x_0\vec w-w_0\vec x$, $m=\vec x\times\vec w$. Its chiral labels are $u=e-m$ and $v=e+m$. They are unit vectors. For fixed observer $e\ne0$, the sky direction is $\hat e=(u+v)/|u+v|$. If the labels enclose angle $2\delta$, each differs from the sky direction by $\delta$. The angular difference starts at **first order**. The scalar deficit $1-u\cdot v=2\sin^2\delta$ starts at second order. Equality to first order applies only to appropriate symmetric observables.

The lane pair describes an oriented great circle, a four-real-dimensional datum. A null geodesic on the Einstein cylinder has one more parameter specifying where it passes at the chosen time. For the two normalized spinors $a,b$ in the ordinary null twistor, the common phase is redundant. The relative phase is a circle,

$$
\mathcal T=(S^3\times S^3)/U(1)_{\mathrm{diag}}
\longrightarrow S^2_u\times S^2_v .
$$

The left side has dimension five, the right side four. Thus the earlier total celestial space is the base of the relative phase bundle. It is recovered by forgetting the time offset. Identifying $q$ and $-q$ at the same time rotates the relative phase by $\pi$. For one spatial great circle a half period of motion also reverses the position, but at a different time on the covering cylinder.

### A global obstruction to synchronizing the two lanes

Use $A=i\psi^\dagger d\psi$ with curvature $-\omega/2$ on a unit Bloch sphere, $\int\omega=4\pi$. Choose the relative phase convention $A_{\mathrm{rel}}=A_u-A_v$. A common phase cancels and

$$
F_{\mathrm{rel}}=\tfrac12(\omega_v-\omega_u),\qquad
c_1(\mathcal T)=(-1,+1).
$$

The ordered pair means the two fluxes divided by $2\pi$ on the two sphere factors. Nonzero flux precludes a global smooth choice of relative phase. A single chiral layer with $u$ fixed already carries one unit of flux. After the antipodal identification the fiber coordinate is squared, the transition functions square, and the class doubles to $(-2,+2)$. A loop that closes only up to a sign needs its endpoint transition included in a Berry holonomy. After a bundle and lift have been chosen the physical phase is not arbitrarily defined modulo $\pi$.

On the graph $v=f(u)$ of a degree-$d$ map the integrated class is $d-1$. An orientation-preserving rigid re-indexing $v=Ru$ gives zero curvature pointwise. Since the sphere is simply connected it permits a parallel relative phase. An orientation-reversing isometry gives two units of flux in magnitude. A general degree-one map can have nonzero local curvature even when the net flux vanishes. Consequently one can separate local and global obstructions to simultaneous alignment. The projection onto a chiral label is fully rotation covariant, but its missing phase cannot be chosen canonically over the entire layer.

## 5. A stricter test for the proposed visible plane

Let $k$ be the polar axis. Write $\mu_u=u\cdot k$ and $\mu_v=v\cdot k$. The criterion $2p_2=\mu_u-\mu_v=0$ sets $\mu_u=\mu_v=\mu$. Away from the poles $\omega=d\phi\wedge d\mu$. On the matching locus,

$$
\boxed{F_{\mathrm{rel}}|_{p_2=0}=\tfrac12\,d(\phi_v-\phi_u)\wedge d\mu .}
$$

**Equal axial labels do not force equal transported phases.** For example a rectangle in $(\phi_v-\phi_u,\mu)$ of widths $0.6$ and $0.4$ has $p_2=0$ throughout and relative flux $0.12$ radians for positive orientation. This is consistent with the phase accumulated along each individual fixed-label ray being zero. The rectangle compares different rays. It does not contradict the single-ray identity.

On a smooth two-dimensional family where $\mu$ varies, zero pulled-back curvature requires the relative azimuth to be locally a function of $\mu$ alone. A constant offset is the simplest example. There can still be periods on a nonsimply connected family. The original disk proposal now has two criteria to test separately, agreement along a ray and the ability to compare neighboring rays without residual phase. Which is required by an actual image depends on the detector model.

### A falsifiable scaling law for the dephasing trial

Suppose the rate error is $k_z=\gamma\tan\alpha$ for uniformly distributed $\alpha$ modulo $\pi$. Its density is $\gamma/[\pi(k_z^2+\gamma^2)]$. The coherent amplitude at height $z$ is $e^{-\gamma|z|}$. A channel seeing the same phase multiplied by integer $s$ has amplitude $e^{-|s|\gamma|z|}$ and coherent intensity $e^{-2|s|\gamma|z|}$. If two channels genuinely sample this same rate and one uses the squared phase bundle, its coherence length is half that of the first. Gaussian rate noise instead predicts a quadratic dependence of the exponent on $s$. Both the distribution and what is measured are assumptions. An ensemble of unit-modulus amplitudes has mean individual intensity one even when its coherent component disappears.

A finite rate variance gives a quadratic loss of coherence near zero, since the characteristic function has two derivatives there. The cusp of the exact exponential requires an unbounded heavy tail. A finite cutoff rounds the central profile, a useful check on whether a proposed physical distribution could generate the idealized law. The geometry supplies no value for $\gamma$ yet.

## 6. Which claims survive an adversarial check?

### Anisotropy alone is insufficient

In local coordinates let $\alpha$ be a constant covector and $v$ a nonzero constant vector in its kernel. Define $H=v\otimes\alpha$ and $s=\alpha(x)$. Then

$$
H^2=0,\qquad e^{sH}=I+sH=D\!\left[x+\tfrac12\alpha(x)^2v\right].
$$

The coframe is an exact Jacobian. Pull back any constant cubic by this nonconstant anisotropic shear. It is flat in the new coordinates, with zero intrinsic torsion. $H$ can be chosen outside the cubic symmetry algebra. Thus the reported ranks for sampled generators in §3 cannot imply that every anisotropy with any gradient produces torsion. The intrinsic-torsion dimensions count possible obstructions. For a candidate environment compute the actual obstruction, including the relation of the gradient to the strain.

The distinction matters in §8f too. A constant cubic on a flat matrix chart can give a curved normalized group hypersurface with nonzero lane torsion. A pure homogeneous quadratic functional of the ambient intrinsic torsion vanishes there. Its pointwise restriction alone cannot produce that nonzero group curvature. A unit field, the embedding, a derivative of the reduction, or a separate connection must carry additional information. This offers a simple rejection test for proposed actions.

### More checks for the next calculations

* **Flavor.** For $\dot X=X\star X$, $4Q^3-27D^2$ is conserved. From a nonzero discriminant no collision occurs at any finite regular point. If $Q$ grows, the *normalized* discriminant can tend to zero. A finite limiting projector requires separate rescaling. The angular patterns $2\pi/9$ and the lepton fit $2/9$ radians remain distinct.
* **The sign of the extraction metric.** At the identity $-D^2\log\det=\operatorname{tr}(XY)$. On the compact skew-Hermitian tangent it is negative definite. A table using $-\operatorname{Re}\operatorname{tr}(XY)$ uses the opposite sign from the real part of this Hessian. Compare scalar curvatures only after matching conventions. The torsion identity survives a simultaneous sign choice.
* **The doubled action.** For the quoted six-dimensional group metric scaled by $a,b$ on the two triples, the volume factor is $(ab)^{3/2}$. At $a=b=1$ the derivative of $(ab)^{3/2} R$ with respect to $a$ alone is $24$ and the derivative along $a=b$ is $48$, using the stated scalar $R=6/a+24/b-6a/b^2$. The scalar derivatives alone are $-12,-24$. Neither comparison replaces variation after quotienting. A noncompact group also requires a volume prescription for an integrated action.
* **The three mass normalizations.** For uniform density on the round projective sphere and $r=\ell\sin\chi$, averaging $\ell/r$ gives $\int_0^{\pi/2}\sin\chi\,d\chi/\int_0^{\pi/2}\sin^2\chi\,d\chi=4/\pi$. A background potential sum of $3/4$ in that same convention gives $G\mathcal M/(\ell c^2)=3\pi/16$. Changing the radius convention or weighting changes this relation. In a normalized dragging fraction $s/(s+3/4)$, $4s/3$ is only the leading term. Duplicating the same mass measure in the numerator and denominator on a cover leaves a normalized fraction unchanged.
* **The galaxy-local clock.** In the static homogeneous trial zero expansion is imposed by an extra action. At a static point clock tension has the required stress. This does not show why the galaxy's record fit generates that term. Positive volume stiffness, vanishing bulk expansion and a vanishing angular drift are independent constraints.

### The decisive next comparison

Determine a field of maps $j$ from the block to the actual measured gravity directions by the collective selection, then transport it around the [complex loop](Cubic-Transport.html#area). Does the identification absorb the shear, violate the old fibers or leave a relative displacement visible to matter? The phase obstruction and the rank-two failure in §2 make this a sharper test than correspondence of dimensions. No inference about actual neutrino masses, galaxy morphology or a new gravitational coupling follows until that choice is specified.

[Verification program](checks/transport_841.py) · [Recorded results](checks/transport_841.txt) · [Background fitting](Common-Reality.html)
