# Law I when several centrades share a background

*Projective Gravity P1 · 17 December 2026 · The rotating shell, agreeing structure and the first two-source test*

**Begin with the picture as a constraint on possible closings.** The full eight-real-dimensional P1 pair is the [spotlight](Spotlight-Holonomy.html) of a localized body and the structure providing its inertial background. A two-body problem has to establish what both bodies can share, which distinctions remain admissible and whether an ordinary gravity base exists. There is no presumption of an eight-dimensional manifold per body or of an embedding of the one-body solution into the general answer.

Three results below separate the questions. Hard localization of two complex centrades can leave a line of backgrounds or none at all. One quotient can remove the observable rotation of an isolated shell and the corresponding path record together. On a branch admitting a common round space, a second mass preserves Law I's antipodal identification but changes the orbital prediction in a definite way.

**Collective extension** · [One projective metric for several poles](Projective-Sources.html) tests a static charged branch alongside the initial-data construction. [The pair example](Shared-Plane.html#hops) separates simultaneous records from released hops.

## 1. Conjoin first, then ask what can appear

Follow Entries 540 and 557 and the field guide's §XL.4. Write $\Omega=\sum_\omega w_\omega\,\omega$ for a carved set of weighted opening alternatives. A picture $P$ specifies requirements on a closing. Examples are “an isolated shell with no independent directional record” and “two bodies sharing a gravity base.” For each opening let

$$
\mathcal D_P(\omega)=
\{r:\ r\text{ is a valid closing of }\omega\text{ and satisfies }P\}.
$$

The support of the conjunction consists of those $\omega$ for which $\mathcal D_P(\omega)$ is nonempty. If a single closing must satisfy both pictures,

$$
\mathcal D_{P\cdot Q}(\omega)
=\mathcal D_P(\omega)\cap\mathcal D_Q(\omega).
$$

It is essential to retain the witness $r$. Having a way to realize each picture separately can be much weaker than having a way to realize them together. A sequence of localizations instead needs a pair of witnesses with an allowed transition. That is a third condition.

On carved alternatives the surviving opening weights are the original weights followed by any specified conditioning. Counting every possible closing as another occurrence of an opening would introduce a multiplicity. The finite-temperature integral in [the modes chapter](Modes-and-Centrades.html#fit) is a possible additional measure. The existential rule alone supplies no such measure. The field guide explicitly restricts the term-by-term distribution rule for uncarved agreeing alternatives.

**Agreeing structure** in that account is what all valid survivors must share, the core of their image in the validity quotient. One operational consequence can be derived by specifying admissible records $O$ and comparing appearances by all of them. Locally the invisible directions are

$$
K_P=\bigcap_{O\text{ admissible under }P}\ker dO .
$$

At constant rank the number of locally distinguished directions is the rank of the stacked differential. Two compatible readings reveal the quotient by $K_1\cap K_2$. Their shared information is the quotient by $K_1+K_2$. A single opening point can have several appearances with different kernels, as in §XIII.4. A joint kernel is justified only when the readings are jointly meaningful.

This is how the dimension of the **recorded object** can change. A change of spacetime dimension would require those equivalence classes to form a physical spacetime with the appropriate metric, causal interpretation and dynamics. A one-body picture and a two-body picture may even be mutually exclusive. Setting a mass to zero within one already constructed answer need not recover the other picture's set of records.

## 2. Two anchors, one closing, and the boundary sky

The [complex trial](Modes-and-Centrades.html#spotlight) supplies a concrete opening. Let each normalized centrade be $z_i\in SL(2,\mathbb C)$ up to sign. Backgrounds are $(H,K)\in\mathbb H^3\times\mathbb H^3$. Hard placement on the real sphere requires $H=z_iKz_i^\dagger$. For two such requests a **single** $K$ must be fixed by $z_2^{-1}z_1$.

| Relative map on hyperbolic three-space | Joint hard backgrounds |
|---|---|
| Identity, including the central sign | All three parameters of the first anchor graph |
| A nonidentity rotation about a geodesic | Its one-dimensional axis |
| A boost of nonzero translation length, a screw motion of nonzero translation length or a nonidentity parabolic | None in the interior |
| More anchors with rotation axes meeting at only one interior point | One background if that point satisfies every constraint |

For example on a hyperbolic axis take rapidities $h,k\in\{-1,0,1\}$. The two requirements $h=k$ and $h=k+1$ admit three and two pairs respectively. They share none. No amount of reweighting can make a prohibited joint closing exist. One may instead test two separate localizations, a soft common fit or a closing in which the bodies have different clock readings. These are changed pictures.

For an explicit $3\to1\to0$ sequence, use $z_0=I$ and the two rotations $z_x=-i\sigma_x$, $z_y=-i\sigma_y$. The first constraint gives $H=K$. Adding $z_x$ restricts $K$ to the hyperbolic axis along $x$. Adding $z_y$ leaves $K=I$ alone. The final zero is the dimension of the remaining background freedom. The ordinary sphere itself has not lost its three spatial coordinates.

### How much mismatch is irreducible?

For a **soft** two-body picture, minimize the cost in [the modes chapter](Modes-and-Centrades.html#fit) over $H$ first. Set $g=z_1^{-1}z_2$ and $D(K)=d_{\mathbb H}(K,gKg^\dagger)$. The determinant of the weighted sum of the two displaced points gives

$$
\min_H F(H,K)=
\tfrac12\left(\sqrt{w_1^2+w_2^2+2w_1w_2\cosh D(K)}-w_1-w_2\right).
$$

Suppose $g$ is diagonalizable with eigenvalues $e^{\pm i(\phi+i u)}$. In its diagonal frame write $K$ with off-diagonal entry $b$ and positive diagonal entries of product $1+|b|^2$. Direct substitution gives

$$
\cosh D(K)=\cosh(2u)+[\cosh(2u)-\cos(2\phi)]|b|^2 .
$$

The smallest displacement is $2|u|$, attained along the axis $b=0$. For equal weights $w$ the remaining cost is $w(\cosh u-1)$. **Even a soft two-body optimum generically leaves one real parameter undetermined.** More records can choose a point along that axis. A nontrivial parabolic has a different failure mode. For $g$ upper triangular with ones on and above the diagonal and $K=\operatorname{diag}(e^r,e^{-r})$, the displacement has $\cosh D=1+e^{-2r}/2$. Its infimum is zero but no finite optimum realizes agreement.

A common axis can supply the plane that determines the [complementary real section](Spotlight-Holonomy.html#pair). Holding both graphs everywhere leaves only one axis to follow. Releasing one and switching to another can allow a closed loop enclosing area. This is why the distinction between sequential and simultaneous constraints matters for holonomy.

### Why the original two lanes reappear

A boundary point of the positive Hermitian model is a rank-one ray $K\sim\xi\xi^\dagger$. Each anchor map extends to the boundary as $[\xi]\mapsto[z_i\xi]$ on $\mathbb{CP}^1$. In a frame where the anchor is unitary the induced map is a rotation of the sphere. In quaternion axes the relation reads

$$
a=z_i b z_i^{-1}.
$$

That is the field guide's agreeing sky at the node, §XLII.71. Thus the ordinary node's graph of two lane directions can be obtained as the **boundary of the graph of possible real backgrounds**. This uses the product of the two separate ideal boundaries. One matching direction on the sky does not imply a common interior frame. A pure boost, for instance, has two fixed boundary directions and no fixed interior point.

## 3. What Law I requires when a shared spacetime exists

Start with the entire opening. One $L_i$ is a spotlight conditioned on a centrade and its inertial background. Changes of localization can change the pairing itself. A [joint response experiment](Matter-and-Gravity.html#joint) lets transported constraints alter a signed weight, while [the general law](Matter-and-Gravity.html#law) specifies what must agree between the outputs. Neither a single eight-dimensional parent manifold nor a universal common contrast is required.

Apply the [canonical Law I(a–c)](Foundations-P1.html#law) to a successful closing.

* **(a) Line identity.** Each event maps to its complex line. Normalization leaves the two signs. Both bodies must use the same event comparison on their overlap. There is one global antipodal deck operation on the round representation, regardless of how many bodies source it. Independent signs of the source representatives leave their lines unchanged. Distinct source lines do not become one just because they are jointly realized.
* **(b) Gravitational descent.** There is one metric on the common gravity base. Its lifted metric and the total effective stress have to descend. Vary the complete matter and conditioning dependence on that metric. Summing one-body metrics or inserting a second Einstein–Hilbert term would require additional dynamics.
* **(c) Exchange covariance.** Exchange the entire closing, including the observer, all source records, admissibility conditions, partner map, transported orientations and boundaries. Swapping a single source while keeping the rest of a shared background fixed requires a separate symmetry.

There is a concrete way to implement (c) in the hyperbolic test. Interchange $H,K$ and invert every $z_i$. The mismatch $d(H,z_iKz_i^\dagger)$ becomes $d(K,z_i^{-1}H z_i^{-\dagger})$, exactly the same by isometry. The hard condition and the soft cost transform together. This gives an exchange rule for the comparison data. Its identification with the entire physical row exchange, including electric orientation, still needs a lift.

### Two complex records can share a clock family without being simultaneous

Take normalized vectors whose complex span is a nondegenerate plane. By a complex orthogonal choice of coordinates they can be written

$$
z_1=e_0,\qquad
z_2=\cos(\phi+i u)e_0+\sin(\phi+i u)e_1 .
$$

Indeed $s=B(z_1,z_2)=\cos(\phi+i u)$ and the normalized residual along $e_1$ has coefficient $\sqrt{1-s^2}$. Choose the quarter-turn $Je_0=e_1$. This is the selected leaf with two different signed clock readings. The identities $|1\pm s|=\cosh u\pm\cos\phi$ give

$$
\boxed{\cos d=\frac{\big||1+s|-|1-s|\big|}{2},\qquad
\cosh u=\frac{|1+s|+|1-s|}{2}.}
$$

There is one relative transformation behind both calculations. Polarizing the determinant gives $s=\operatorname{tr}(z_1^{-1}z_2)/2$. Thus the **translation length** $2|u|$ of the relative map measures the least background mismatch. Its **rotation angle** $2\phi$ about the same axis gives the separation weight in §5 after folding by the representative sign. A pair alone does not fix the ambient frame.

Here $0\le d\le\pi/2$ is the projective distance **in this shared plane construction**. Either sign of either vector gives the same answer. A nonreal bilinear product precludes the two records at the same $u$ on a common selected leaf. The appearance of an imaginary displacement as a relative clock is therefore doing real work.

A gravity source at every time requires a worldline, not just the one event. For the static benchmark extend each record along $Z(t,n_i)=\ell(\cosh t\,n_i+i\sinh t\,Jn_i)$ at its fixed position. This extra worldline assumption makes a same-time comparison possible. More bodies can obstruct a common clock, as the [four-record counterexample](Modes-and-Centrades.html#clock) shows. A failed fit cannot be repaired by silently moving an incompatible source onto the leaf.

## 4. One shell, two shells and which-path information

The thought experiment in Entries 244, 377, 540, 557 and 642 asks what the absence of outside matter does to the *allowable records*. Test the minimal rotational constraint that a simultaneous change of every angular history by the same function $\lambda(t)$ is unreadable. Work with angular velocities about one axis. This is a choice about records. The absence of outside matter by itself does not establish this symmetry.

Introduce a shared angular reference $A$ and positive inertial weights $I_i$. The simplest quadratic cost invariant under $\theta_i\mapsto\theta_i+\lambda,\ A\mapsto A+\dot\lambda$ is

$$
L=\tfrac12\sum_i I_i(\dot\theta_i-A)^2.
$$

Variation fixes $A_*=\sum I_i\dot\theta_i/\sum I_i$. With $D=\operatorname{diag}(I_i)$ and $\mathbf i=(I_i)$,

$$
L_*=\tfrac12\dot\theta^T P\dot\theta,\qquad
P=D-\frac{\mathbf i\mathbf i^T}{\sum I_i}.
$$

$P$ has rank $N-1$. For one shell this channel carries no rotation. Requiring a nonzero *relative* angular velocity with only that record and no other reference makes the picture unsatisfiable. With a second body the retained coefficient is $I_1I_2/(I_1+I_2)$ multiplying the squared relative rate in the kinetic term. A massive external reference makes a thin shell's rotation readable relative to it.

### The same matrix can decide whether two alternatives leave different traces

Let a path produce a vector $d$ of angular changes. Give the record a normalized Gaussian amplitude proportional to $\exp(-|y-P^{1/2}d|^2/(4s^2))$ with a common width $s>0$ and consistent units. The normalized overlap is

$$
\Gamma(d,d')=\exp\!\left[-\frac{(d-d')^TP(d-d')}{8s^2}\right].
$$

It is a positive semidefinite kernel because it is a Gram matrix of record amplitudes. The same null direction that cost no rotational effort leaves **exactly identical records**. With one shell this channel cannot distinguish any two angular histories. With two, opposite changes can leave distinguishable records while a shared change remains invisible. For coherent amplitudes $a,b$ and these records alone the observed intensity is $|a|^2+|b|^2+2\operatorname{Re}(\bar a b\Gamma)$. The relative phase still matters. Losing which-path information does not automatically remove interference.

Even an isolated body could retain an internal clock, a gyroscope, material strain or counter-propagating signals. Any such record can invalidate the single-angle premise. The [Brill–Cohen calculation](https://journals.aps.org/pr/abstract/10.1103/PhysRev.143.1011) concerns dragging by a slowly rotating shell with gravitational boundary conditions. The gauge rule here is an independent trial. It models a possible common origin of rotational inertia and path agreement without deriving the path phases, quantum probabilities or a vanishing spacetime dimension.

## 5. The two-source response on a common round gravity base

Now assume the closing admits the ordinary round base $\mathbb R\times\mathbb{RP}^3$ and the [weak rigid-closure benchmark](Walkthrough.html#twins). In units with light speed one, let $\mu_i=GM_i/\ell$ and $c_i=n\cdot n_i$. On the unit projective three-space,

$$
(\Delta+3)\Phi=\frac{4\pi G}{\ell}\sum_i M_i\delta_{[n_i]},\qquad
\boxed{\Phi(n)=-\sum_i\mu_i\,F(c_i),\quad
F(c)=\frac{2c^2-1}{\sqrt{1-c^2}}.}
$$

The expression is even in each $c_i$. Each source occurs once downstairs. The two poles of its lift are the representatives of that source. Away from the poles $(1-c^2)F''-3c F'+3F=0$ and the local flux fixes the normalization. The $l=1$ kernel on $S^3$ is odd and absent on the projective base. There is no freedom to restore those dipoles. Linear superposition works here because this specified equation is linear.

The dimensionless angular acceleration is $\sum_i\mu_i F'(c_i)(n_i-c_i n)$, with $F'(c)=c(3-2c^2)/(1-c^2)^{3/2}$. At a point orthogonal to a source its contribution vanishes. This does not force the other contributions to vanish.

### What becomes of the orbital plateau?

Place $n_2=\cos d\,n_1+\sin d\,b$ with $0<d<\pi/2$. Examine $n=\cos\chi\,n_1+\sin\chi\,e$ with $e,b$ unit tangent vectors at $n_1$. Then

$$
c_2=\cos d\cos\chi+\sin d\sin\chi\,(e\cdot b).
$$

As $\chi\to\pi/2$, $\partial_\chi\Phi_2\to\mu_2\cos d\, F'(\sin d\,e\cdot b)$, generically nonzero. It reverses across opposite directions on the equator as required. A finite nonspherical force need not give a finite value when multiplied by $\tan\chi$. The one-center circular-orbit formula cannot be applied pointwise here.

A precise remnant survives. Average the **potential** over the two-sphere of $e$ at fixed $\chi$. The identity is

$$
\boxed{\langle F(c_2)\rangle_e
=\cos(\min(\chi,d))\,F\big(\cos(\max(\chi,d))\big).}
$$

Inside the source shell the regular homogeneous solution is proportional to $\cos\chi$, with its coefficient set at the center. Outside, projective smoothness selects $F(\cos\chi)$. The displayed expression is continuous and the jump of $\sin^2\chi\,\partial_\chi$ is $-1$, fixing the point source even at $d=\pi/4$ where the potential itself vanishes. This also follows by directly integrating over $e\cdot b\in[-1,1]$ with measure $dt/2$.

For $\chi>d$ the monopole is therefore

$$
\overline\Phi=-(\mu_1+\mu_2\cos d)\frac{\cos2\chi}{\sin\chi},
\qquad
\boxed{\lim_{\chi\to\pi/2^-}\tan\chi\,\overline\Phi'
=3(\mu_1+\mu_2\cos d).}
$$

For equal masses at $60^\circ$ this is $4.5\,GM/\ell$. The near-coincident limit gives $6\,GM/\ell$. For a finite set of sources strictly inside the chosen hemisphere the coefficient is the sum of their masses weighted by the cosine of projective distance to the chosen center. A source exactly on its cut locus needs a separate limit. This is an exterior monopole about a specified reference. It is neither a new total mass nor the average speed of actual nonspherical orbits.

The planar branch in §3 now gives a direct route from the sign-invariant complex pair to the cosine weighting. It depends on having a common clock family, compatible static source histories and the particular weak response. Line identity alone fixes none of those three choices.


## 6. Where the sources begin to interact in the Einstein constraint

There is a stronger test than adding weak potentials. Follow the Einstein-static **slice** of field guide §XLII.14(e). Set extrinsic curvature and matter momentum to zero. Take the physical spatial metric $h=\ell^2\psi^4\gamma$ for unit round $\gamma$ on $\mathbb{RP}^3$, and hold the homogeneous physical density $\rho_0$ fixed with $\Lambda+8\pi G\rho_0=3/\ell^2$. Add a smooth rest mass $\rho\,dV_\gamma$ with physical density $\rho/(\ell^3\psi^6)$. These density choices matter.

The scalar curvature transformation and Hamiltonian constraint give

$$
R(h)=\ell^{-2}\psi^{-5}(-8\Delta\psi+6\psi),\qquad
-8\Delta\psi+6\psi=6\psi^5+\frac{16\pi G}{\ell}\rho\,\psi^{-1}.
$$

The momentum constraints vanish by assumption. Let $\rho=s\rho_1+t\rho_2$, $A_i=16\pi G\rho_i/\ell$ and expand $\psi=1+s u_1+t u_2+st\,w_{12}+\cdots$, suppressing the pure quadratic terms. The first derivatives obey

$$
-8(\Delta+3)u_i=A_i .
$$

Thus $\Phi_i=-2u_i$ obeys exactly the benchmark equation as a spatial perturbation. Equating it with a dynamical lapse or an orbital potential requires an additional spacetime assumption. Because the projective space removes the odd $l=1$ modes, the linearized elliptic operator is invertible. The implicit function theorem on Hölder spaces gives a locally unique positive conformal factor near one for sufficiently small smooth sources with these fixed data.

The first term involving both bodies is fixed too,

$$
\boxed{-8(\Delta+3)w_{12}
=120u_1u_2-A_1u_2-A_2u_1.}
$$

Even if the source supports are disjoint, their first-order fields can overlap on the whole base. For constant $A_1=A_2=1$ the check gives $u_1=u_2=-1/24$ and $w_{12}=-7/576$. The mixed term is present without imposing a second metric. If the inferred positions, density law, length scale or background records respond to the perturbation, varying them produces further terms. The point-source singularities in §5 cannot be multiplied indiscriminately in this expansion.

This is an initial-data result for smooth perturbations. A stationary rotating binary, a stress model holding it in equilibrium, evolution of the selected conjugation and the full matter action have yet to be constructed.

## 7. What would count as recovery of the idealized full space?

| Constraint on the opening | Required output of a closing |
|---|---|
| One dominant localized body and the records supplying its inertial background | Recover the paired eight-real-coordinate P1 description, its source dictionary, partner descent and the held-source regime where applicable |
| Two incompatible perfectly real anchors at once | Reject this precise closing if the two graphs miss. Retain any different admissible picture separately |
| Two lines on one selected clock family | Supply compatible worldlines, a shared projective comparison and one complete stress tensor |
| Weak static round regime | Recover the projective response and its reference-dependent monopole if the rigid closure holds |
| No independent angular record | Test which directions enter the common kernel, including path-sensitive records |

The forward test is to predict which records exist when the second body is admitted. A choice fixed only after seeing the angular response could reproduce almost any apparent dimension. The model should specify the association rule, use it to infer the shared background and which comparisons can be made, then test the resulting dynamics.

### Source trail and checks

* The supplied research brief, Entries 206, 210, 244, 251, 377, 385–386, 405, 476, 489, 540, 549, 557, 642, 653, 668, 705–709, 728 and 767. In particular 540 and 557 state the ordering of the Aethus conjunction.
* Field guide v45.6, XIII.4, XXVI.2 and .6, XXVIII.3, XXIX.13, XXXV.34 and .40, XXXVIII.47, XL.4, XLI.4, XLII.14(e), .31 and .71. The finite validity and overlap models in that archive motivate the distinction between existence, weighting and distinguishability.
* See [the conformal method for the Einstein constraints](https://arxiv.org/abs/1507.01913) for general background. The choice of compact projective slice, background and density powers above is explicit. The one-body assumptions are in [Foundations](Foundations-P1.html), the mode comparison in [Modes and centrades](Modes-and-Centrades.html), and the interference example with three associations in [Records and masses](Records-and-Masses.html).
* Run [many_centrades.py](checks/many_centrades.py) with NumPy, SciPy and SymPy. It checks the finite common-witness example, 220 complex pair inversions, 200 independent angular integrations, the derivative jump, the mixed Einstein constraint and 120 angular quotient and overlap tests.

