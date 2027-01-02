# R1524 review | What a place can read from a wave

**For Ajax and Claude, 1 January 2027.** I compared the R1524 package with R1523 and checked the mathematical points in the new message. This is a review and a set of candidate further results. I would ask an independent reader to test the new arguments before incorporating them into the numbered propositions.

## 1. Verdict for the next draft

I would keep the new rule. Its best feature is that one can ask the same precise question of two different quantities. **When can the reading of a wave at a place be the square of a single amplitude?** In the specified family the answer is when the wave weight $k$ is exactly the transformation weight $p$ of the quantity being read. The residual kernel $K_{k-p}$ tells us what remains when those numbers differ.

The most informative experiment on paper is now a single photon in its first excited wave. Give the disk coordinate the name $x=|z_1|^2$. The proposed position density and the energy density divided by total energy, relative to the same uniform measure, are

$$
\boxed{P(x)=\frac{1+4x}{3},\qquad \rho(x)/E=2x .}
$$

The tube $x<0.1$ receives 4% of the proposed position probability and 1% of the energy. This example is exact. It raises the question of what an actual detector samples, which matters even for a perfectly monochromatic photon. It belongs in the paper.

| R1524 finding | Verdict |
|---|---|
| One kernel for a prescribed transformation law | Holds on the stated scalar wave spaces, with the domain and regularity qualifications below. |
| Born rule from equal standing of references | A conditional reconstruction of the position measurement on the weight-two space. The Hilbert space and affinity on mixtures have already entered. |
| Energy of light and all the phases between levels | Holds for the stipulated covariant energy readout. One displaced reference can indeed suffice in the residual-overlap model. Section 4 gives a test that survives the antipodal quotient. |
| A clock selects the one-time real form | A good internal classification theorem. Specify the class of algebras, the meaning of light and the allowed symmetries of a clock. |
| No metric is put in | Too sweeping. The real-form criterion selects a conformal signature from specified algebraic structure. The lift, normalization, physical scale and interpretation still require choices. |
| Massive electron | The equal weights can be obtained without first assuming a diagonal left/right density. Section 6 gives a short proof under a locality condition. |
| First public account of these results | Unestablished. The precise content to compare with earlier work is the combination of the kernel classification, the reference-dependent quotient and the physical readouts. |

**Main editorial change.** Replace “demand just one thing” with “fix how the quantity transforms, and require every reference to use that same rule.” Without specifying what transforms as a probability or as energy, covariance alone does not pick the exponent.

## 2. The kernel argument, with its assumptions exposed

For the unnormalized coherent vectors of the ball, write $K_a(x,y)=(1-x^\dagger y)^{-a}$. Take $k,p>0$, a fixed scalar sector and its assigned reference transformations. On the coherent span require a positive sesquilinear density form whose matrix elements are analytic in the ket parameter and conjugate analytic in the bra parameter. The input probabilities of a mixture are assumed affine. The prescribed density at a normalized reference state is proportional to $|\langle T,Z\rangle|^{-2p}$.

Polarizing the diagonal gives

$$
M_Z(x,y)=K_p(x,Z)K_{k-p}(x,y)K_p(Z,y).
$$

The diagonal determines the coefficients because the monomials $\bar x^\alpha x^\beta$ are linearly independent as real-analytic monomials. One must remove normalization factors before using this argument. For $k\ge p$ the middle factor has a positive power series. For $k<p$ the obstruction is visible already at first degree. Put $Z=(1,0)$ in ball-boundary coordinates and vary the transverse coordinate $x_2$. The relevant normalized diagonal coefficient is $(k-p)/k<0$. The rank-one case is exactly $k=p$. “One square” means a squared **linear scalar amplitude**. Every nonnegative scalar function has a pointwise square root, which would be a vacuous criterion.

A density at an exact boundary point need not be a bounded operator. It is safer to use a quadratic form on a specified dense domain and, for $p=2$, a normalized positive operator-valued measure on measurable regions. The channel isometry in Appendix A constructs that measure.

### Which integral is which?

Let $t=x^\dagger y$. The uniform measure on the unit three-sphere gives

$$
\int M_Z(x,y)d\sigma(Z)=(1-t)^{-(k-p)}
\,{}_2F_1(p,p;2;t).
$$

This follows by integrating each matched degree, which gives the factor $1/(d+1)$. Divide the degree-$d$ coefficient by the coefficient of $K_k$ to obtain its eigenvalue on the normalized level.

| Reading, with the lowest total set to one | Degree-$d$ multiplier |
|---|---:|
| $p=2,\ k\ge2$ | $1$ |
| $p=3,\ k\ge3$ | $1+3d/(2k)$ |
| $p=k$ | $\lambda_{k,d}=(k)_d/[d!(d+1)]$ |
| $p=k=3$ | $(d+2)/2$ |
| $p=k=5$ | $(d+2)(d+3)(d+4)/24$ |

Here $(k)_d$ is a rising factorial. The photon energy requires the overall factor two in radius units. Comparing the $p=3$ multiplier to the assumed helicity spectrum normalized at $d=0$, namely $1+2d/(k+1)$, selects $k=3$ even at $d=1$. This supports B5 and supplies a proof beyond the finite test.

For a spin-two wave with $E=d+3$ in the same units the last entry is $(E^3-E)/24$. The third power in the text describes a **ray transformation weight**. The integrated operator differs from a constant times the cube of the quantum Hamiltonian. The resemblance to the Bel–Robinson tensor does not yet prove identity with it.

**The scope of “all”.** The aligned circular wave at a given view is the $K_3$ photon. Within the same multiplet the opposite spin projection has reference weight $2-1=1$ by Network 2(e). A literal extension of the same scalar $p=2$ or $p=3$ law to its $K_1$ orbit in that fixed view would fail the preceding positivity test. The construction uses the sector aligned with each view and then varies the view. This permits a common rotation-compatible readout on the leaf. It leaves a separate transformation problem for arbitrary packets under general boosts. The words “helicity”, “component about this axis” and “weight in the reference subgroup” should remain distinct.

### A small regression in Paper II

After Proposition 34, the current sentence makes the inverse square unique from omission of an unrecorded stop alone. The counterexample $1+2\zeta$ passes that omission test by orthogonality. In fact I.38 allows every subset of coefficients $c_d\in\{0,d+1\}$. Use the qualification from I.38 itself.

> Among nonconstant amplitudes of the pairing that acquire a nonvanishing factor at each end under a reference change, the inverse square is the unique one for which integrating out an unreported stop leaves the amplitude unchanged.

The corrected sign for a retained stop in I is right, off the singular set without damping. The general route phase, measure for interactions and universal numerical value of $\hbar$ are still separate matters.

## 3. Does a second reference really fix the phases?

**Yes, conditionally.** There are three arguments, with slightly different premises. They should be presented separately.

1. **Covariance on all reference states.** The polarized kernel already fixes every cross term for the specified scalar reading. This is the shortest proof.
2. **Balance of energy evaluated at the trial reference.** This is the C5 calculation. It uses an energy ratio in addition to the change of coordinates.
3. **Paper I's original likelihood balance applied to the position probabilities.** This uses fixed weights and also forces coherence. The proof is given below and in Appendix A.

Here is the exact distinction. Align a displacement $0<r<1$ with the first complex coordinate $z$. At the new reference put

$$
w=\frac{z-r}{1-rz},\qquad D_r(z)=\frac{|1-rz|^2}{1-r^2}.
$$

For its own unmarked lowest photon the old reference sees $P_*=D_r^{-2}$ and $\rho_*=2D_r^{-3}$ in normalized units. Then

$$
\int w P_*d\sigma=0,\qquad
\int wD_r\rho_*d\sigma=0,\qquad
\frac{\int w\rho_*d\sigma}{\int\rho_*d\sigma}=\frac{r}{2+r^2}.
$$

The last expression is **nonzero**, for example $2/9$ at $r=1/2$. Applying the original logarithmic cost with the old energy held fixed would place the reference incorrectly, even with perfect coherence. C5 correctly uses the middle expression. For a family of trial references, stationarity of the energy integral $\int D_T\rho\,d\sigma$ differs from stationarity of $\int\log D_T\,\rho\,d\sigma$ with the weights fixed.

For a possible loss of coherence, let $m_d$ be unit auxiliary vectors, $c_{de}=\langle m_d,m_e\rangle$, and $a_d^2=(1-r^2)^3\binom{d+2}{2}r^{2d}$. The original fixed-probability selection gives the exact deficit

$$
\operatorname{Re}\int wP_C\,d\sigma
=-(1-r^2)\sum_{h\ge1}r^{2h-1}\sum_{b\ge0}a_b^2(1-\operatorname{Re}c_{b+h,b}).
$$

Each term has the same sign. Zero forces all auxiliary vectors to coincide. This is the appropriate bridge to Paper I when places are sampled according to the proposed chance law. For this conclusion also to hold for gravity, the probability and energy readouts must use the same marked state, or energy must obey its own covariance condition. Replacing a state by a physically marked one can change the reference it selects. Nothing here prohibits physical decoherence.

**A useful variational identity.** At the candidate reference compare the two fixed-population logarithmic costs, one computed with $P_C$ and the other with $P_*$. Expanding the real logarithm gives

$$
\int\log D_r\,(P_C-P_*)\,d\sigma
=\sum_{h\ge1}\frac{r^{2h}}h
\sum_{b\ge0}a_b^2\,\|m_{b+h}-m_b\|^2 .
$$

This is an exact nonnegative sum of differences between records in the proposed Gram model. It compares **two populations at one reference**. Choosing whether to vary the population itself is an additional physical question.


## 4. A stronger second-reference test that needs only events

This is the extension I would examine first. C5 uses a first moment, which changes sign between opposite lifts. The paper's gravitational event quotient forgets precisely such a sign. **One can replace that test by a single antipodally even moment evaluated at the displaced reference.** It works separately for the probability and the energy models.

Use the same displacement and markers as in §3. The initial directed state is the known displaced lowest photon with possible loss of coherence between levels. The markers enter before re-indexing. No claims about all arbitrary unknown preparations are needed. Let the second reference report only the mean of $|w_1|^2$. It cannot distinguish $w$ from $-w$. In a uniform report the mean is $1/2$.

### 4.1 Probability version

Define $m_C=\int |w_1|^2 P_C\,d\sigma$ using the original density and the change of coordinates. For the aligned photon, the signed first coordinate $z$ is uniform on the unit disk under $d\sigma$. Appendix A derives

$$
P_C(z)=(1-r^2)^3\sum_{L\ge0}r^{2L}
\left\|\sum_{a\ge0}(a+1)(rz)^a m_{L+a}\right\|^2 .
$$

Use $1-|w_1|^2=(1-r^2)(1-|z|^2)/|1-rz|^2$. The denominator puts one more geometric series inside each norm. Angular integration retains equal powers. The radial integral of $|z|^{2n}(1-|z|^2)$ is $1/[(n+1)(n+2)]$. Thus

$$
1-m_C=(1-r^2)^4
\sum_{L,n\ge0}
\frac{r^{2(L+n)}}{(n+1)(n+2)}
\left\|\sum_{a=0}^{n}(a+1)m_{L+a}\right\|^2.
$$

For equal markers $P_C=P_*$ and $m_C=1/2$. Subtract and use the weighted squared-distance identity for unit vectors. The answer is

$$
\boxed{\displaystyle
m_C-\frac12=(1-r^2)^4
\sum_{L,n\ge0}\frac{r^{2(L+n)}}{(n+1)(n+2)}
\sum_{0\le a<b\le n}(a+1)(b+1)
\|m_{L+a}-m_{L+b}\|^2 .}
$$

This is nonnegative. At any single $0<r<1$, equality forces all the markers to coincide. Even the terms $n=1$ already connect every adjacent pair. The formula respects complex phases, including differences of phase between collinear markers, in the fixed state convention.

A finite-precision observation also gives an explicit, though progressively weak, bound. If $m_C-1/2\le\epsilon$ then

$$
\|m_{L+1}-m_L\|^2\le
\frac{3\epsilon}{(1-r^2)^4 r^{2L+2}} .
$$

The high levels become difficult to test at small displacement. Exact uniqueness does not imply uniform sensitivity.

**General scalar weights.** With $p=2$ and any $k\ge2$, the same argument replaces the outer factor $(1-r^2)^4$ by $(1-r^2)^{k+1}$ and each $L$ summand by $(k-2)_L/L!$ times itself. This follows by expanding the bypass kernel. At $k=2$ only $L=0$ survives, and its growing sequence of inner sums still enforces equality at every level. The saturation criterion is not peculiar to photons.

### 4.2 Energy version

The energy readout can use the same test without assuming the $p=2$ apparatus. Put $\rho_C=2(1-r^2)^3\|\sum_d h_d (rz)^d m_d\|^2$ with $h_d=\binom{d+2}{2}$, and define the energy at the second reference by $E'_C=\int D_r\rho_C\,d\sigma$. This explicitly uses the ray energy transformation. Only the adjacent modes contribute to its nonconstant cross terms. Direct integration gives

$$
E'_C=2+\frac{2r^2}{1-r^2}\sum_{d\ge0}
a_d^2(d+3)(1-\operatorname{Re}c_{d+1,d}) .
$$

In particular the correct ground energy at its own reference is enough. More directly, the product $D_r(1-|w_1|^2)=1-|z|^2$ does not depend on the displacement. It kills every interference term upon integration against $\rho_C$ and the remaining integral is exactly one. The energy-weighted report at the second reference therefore has

$$
\boxed{m_C^{E}=
\frac{\int |w_1|^2 D_r\rho_C\,d\sigma}{E'_C}
=1-\frac{1}{E'_C}\ge\frac12.}
$$

Equality again fixes every overlap to one. In both versions, an antipodally invariant second moment detects a loss of phase coherence which a particular first reference could miss. The comparison presupposes two actual readouts of the preparational family. Applying a change of coordinates to an already averaged first histogram cannot manufacture the second one.

### 4.3 A specific comparison for the paper

Compare full coherence with orthogonal markers for even and odd levels. The marked distribution is the half-sum of the original profile at $z$ and $-z$. The first observer's entire event histogram is identical for the two preparations. At $r=1/2$ one obtains

| Mean of the squared first coordinate | Fully coherent | Even and odd levels marked |
|---|---:|---:|
| First reference, probabilities | 0.589139 | 0.589139 |
| Second reference, probabilities | 0.500000 | 0.630378 |
| Second reference, energy weights | 0.500000 | 0.785714 |
| Total dimensionless energy at the second reference | 2 | 4.666667 |

These are calculations in the model, not observations. The energy of the marked input in its original preparation frame can change because the marker was diagonal in a different frame's energy levels.

**Figure in the review kit.** See `two-references.png` or `two-references.pdf` for the first and second reports.

The disk shows one complex coordinate, after integrating out the remaining phase. Each report averages opposite points in **its own** coordinates. The example turns the conceptual claim of the event paper into a single statistic.

### 4.4 The same defect in the cubic

At the second reference normalize the event counts and average both signs of each lift. Write $A=\langle ww^\dagger\rangle$ for the two complex components together. In this axial example the transverse phase is uniform, so $A=\operatorname{diag}(m,1-m)$. The signed first moment is zero by event symmetry. For the corresponding aggregate $X$ of Appendix B,

$$
\boxed{-4\det X=4m(1-m)=1-4(m-1/2)^2 .}
$$

Within this family, choosing the coherent report, recovering the uniform second moment and attaining the largest possible normalized cubic magnitude are equivalent. This is a relation **at the candidate reference**. It does not establish a new universal variational law. In particular the determinant is only quadratically sensitive to a small moment discrepancy.

Here is a counterexample to an overly quick identification of the determinant with the original selection cost. For three independent lifts $Z_i$ and fixed positive weights the normalized population has
$$
-\det X_T=\frac{w_1w_2w_3|\det(Z_1,Z_2,Z_3)|^2}
                 {\prod_i|\langle T,Z_i\rangle|^2}.
$$
The maximizing reference is independent of the weights. At $T=e_3$, choose $z_1=(1,0)$ and $z_{2,3}=(-2/3,\pm\sqrt5/3)$ with weights $(.4,.3,.3)$. The weighted sum is zero and the unweighted sum is $(-1/3,0)$. Paper I's cost is stationary here, while the determinant is not. The special coherent-family equivalence deserves attention precisely because it is not automatic for general populations.

## 5. How the two photon readings are related

The derivation in Appendix A gives explicit local output vectors $\Phi_L$ for the $K_2K_1K_2$ photon measurement. At time $t$ its position density is the sum of their squared norms. Normalize the positive-frequency Maxwell triplet $\mathcal F$ by $\|\mathcal F\|^2=\ell V T^{00}$. With $\hbar=c=1$,

$$
\boxed{P=\sum_{L\ge0}\|\Phi_L\|^2,\qquad
\mathcal F=\frac{i\ell}{\sqrt2}\partial_t\Phi_0 .}
$$

This uses the assigned photon spectrum, the coherent expansion and its level phases. It is an identity in the displayed realization of the probability measurement. It does not recover the field from the scalar probability alone. Unitary changes in a measurement's auxiliary output variables can preserve its probability. The degree-zero residual slot is distinguished here by the original decomposition of the bypass kernel at a chosen reference.

In the aligned normalized degree-$d$ mode with $x=|z_1|^2$,

$$
P_d(x)=\frac{\sum_{m=0}^d(m+1)^2 x^m}{\binom{d+2}{2}},
\qquad \frac{\rho_d(x)}{E_d}=(d+1)x^d
$$

using the same measure. The first example in §1 follows. A useful obstruction follows too. At $z_1=0$ the Maxwell profile is proportional to $z_1^d$ and has every spatial derivative of order below $d$ equal to zero. Its time derivatives leave the spatial zero in place. Yet $P_d(0)=1/\binom{d+2}{2}$. No universal rule using finitely many derivatives of the Maxwell field at that point can give this probability on the entire tower. Choose two different degrees above any proposed derivative order. They have identical zero data to that order and different probabilities. This is a reason to take the question of physical detector coupling seriously.

The comparison with the literature should separate a positive measurement, a sharp position projector and a detector conditioned on absorption. Terno's [Localization of relativistic particles and uncertainty relations](https://arxiv.org/abs/1308.0479), especially §§III–IV, treats inequivalent normalizations of energy-based detection. Białynicki-Birula and Białynicka-Birula discuss sharp localization limits in [Why photons cannot be sharply localized](https://arxiv.org/abs/0903.3712). Neither paper directly verifies this proposed compact-leaf measurement. A causal speed bound for its current in the chosen foliation does not prove that it transforms as a local Lorentz four-vector.

## 6. A stronger statement for a massive Dirac electron

R1524 asks whether it is necessary to assume that each chiral half is first read as in the massless case. In a local class that assumption can be dropped. Suppose a free Dirac spinor has $i\partial_t\psi=(-i\alpha^i\nabla_i+m\beta)\psi$ in a local orthonormal frame on the static leaf. Assume a derivative-free, phase-invariant quadratic density and current with state-independent parallel Hermitian coefficient matrices,

$$
j^0=\psi^\dagger A\psi,\qquad j^i=\psi^\dagger B^i\psi .
$$

Require the continuity equation for all smooth local Dirac solutions, with freely specifiable initial spinor and spatial first derivatives. At a point in a normal frame, matching the independent derivative terms and the mass term gives

$$
B^i=\alpha^i A=A\alpha^i,\qquad m[\beta,A]=0 .
$$

In the chiral basis the commutant of the three $\alpha^i$ is $\operatorname{diag}(aI_2,bI_2)$. A nonzero mass intertwines the two halves and enforces $a=b$. Positivity and normalization give the conventional density. The standard Dirac dynamics, locality, the allowed class of functions and richness of initial data are the premises. The reasoning does not automatically transfer to a restricted positive-frequency subspace or to a nonlocal measurement like §5. This is an application of established current-uniqueness reasoning. Compare Holland, [Uniqueness of conserved currents in quantum mechanics](https://arxiv.org/abs/quant-ph/0305175).

## 7. The signature result and the meaning of one clock

The time result is substantial as a classification **within three specified real forms**. Light means a nonzero singular point of the cubic hypersurface, represented by a rank-one traceless matrix. Merely asking for determinant zero admits a compact Hermitian counterexample $\operatorname{diag}(1,-1,0)$.

A clock needs to mean a nontrivial continuous internal projective symmetry commuting with a group transitive on those light lines. In the split real case a real three-by-three projective turn fixes at least one real eigenline. A transitive group on incident flags is transitive on their projected lines. Commuting with that group would force the turn to fix every line, making it projectively trivial. On the indefinite Hermitian side $SU(2)$ is transitive on the lifts and a nontrivial common phase commutes with it. That proves the selection without invoking a classification of transitive compact subgroups.

Appendix B replaces the 4,000-sample kinetic scan by an exact inertia argument. It also ties the positive cone of the negative logarithmic Hessian to sums of light records and recovers the reference comparison metric from the cubic. These calculations are useful because they make several parts of the framework answer to the same algebra. They select neither the future orientation nor a physical value for a clock rate. The four-dimensional conformal metric is on the normalized lifts before removing a phase or factorization freedom, distinct from the three-dimensional projective space.

## 8. Release and provenance

I checked all 751 entries of the supplied checksum manifest. The two supplied scripts pass 32/32 for repaired R1523 and 33/33 for R1524. The eleven manuscripts rebuild to 295 pages. Extracted page text and grayscale rendering at 72 dpi match. The 1,992 internal destinations resolve, and the ten email links use the intended protocol. Some internally generated anchor names vary with the TeX environment. This is a build check and targeted review of the changes, not a fresh proof audit of every earlier theorem.

The kit contains separately labeled optional edits to I, II and the network paper, with the original 44, 54 and 39 pages. The uploaded package is untouched. The longer new arguments are intentionally kept in the review. I recommend that Claude try to break the even-moment argument and the common-state interpretation before adopting either.

For the 161-item historical comparison, a scorer who has seen the mapping should be identified as informed. This review has seen R1524's descriptions, earlier discussions and selected historical pairings. I would not label it fully blind. The submitted ZIP mentions the exercise and lacks the item list. Its scoring programs concern galaxies. Use two independent fresh readers for a strictly blind test, give both the same frozen list and paper versions, and preserve disagreements before adjudication. A conceptual antecedent and a prior derivation are different results. Code them separately.

---


## Appendix A. From photon probabilities to the field

**Proposed derivation for review, 1 January 2027.** The network paper's Proposition 14(d) gives two distinct readings of a photon. In the probability reading there is a channel with no residual excitations. Its time derivative gives the field whose square measures energy. A second calculation connects the probability reading with the original fixed-weight selection rule of Paper I.

The results apply to free waves of one helicity on the round sphere of lifts. The conservation and positivity claims below concern one-particle states. I use $\hbar=c=1$ and normalized Haar measure $d\sigma=dV/V$. Thus a position probability density integrates to one, and a dimensionless energy density integrates to $\ell E$.

### 1. Constructing a current for arbitrary propagation axes

At level $d\ge0$ let

$$
\mathcal H_d=\operatorname{Sym}^{d}\mathbb C^2
       \otimes\operatorname{Sym}^{d+2}\mathbb C^2,
\qquad
E_d=(d+2)/\ell,\qquad
h_d=\binom{d+2}{2}.
$$

For a unit spinor $b$, the entries of $b^{\odot j}$ in the normalized symmetric basis are $\sqrt{\binom{j}{k}}b_1^{j-k}b_2^k$. Put $q\in SU(2)$ and use the signed Hopf frame $X_i(q)=q i\sigma_i/\ell$ for Pauli matrices $\sigma_i$. For unit spinors $a,u$ let

$$
[a,u]=a_1u_2-a_2u_1,\qquad
f(q)=[q^\dagger a,u],\qquad
n_i=u^\dagger \sigma_i u .
$$

Here $X_n f=i f/\ell$. To see this, move $q$ to $q\exp(i\tau\,n\cdot\sigma)$ and use invariance of the determinant to move the resulting inverse matrix from the first slot to the second. Since $u$ is the positive eigenvector of $n\cdot\sigma$, the step multiplies $f$ by $e^{i\tau}$.

For each $0\le L\le d$ define the linear map on coherent products by

$$
\boxed{
 W_{L,d}(q)
 [a^{\odot d}\otimes u^{\odot(d+2)}]
 =\frac{d-L+1}{\sqrt{h_d}}\,
 f(q)^{d-L} a^{\odot L}\otimes u^{\odot(L+2)}.
}
$$

Here square brackets around the input denote application of the map. The right side is homogeneous of degrees $d$ and $d+2$ in $a$ and $u$, so polarization defines the map unambiguously on the whole level. For a finite wave packet $\psi=\oplus_d\psi_d$ set

$$
\Phi_L(q,t)=\sum_{d\ge L} e^{-i(d+2)t/\ell}W_{L,d}(q)\psi_d,\qquad
P(q,t)=\sum_{L\ge0}\|\Phi_L(q,t)\|^2 .
$$

Let $J_i^{(L+2)}$ be the usual spin $(L+2)/2$ matrices. Define components of a probability current in the signed frame by

$$
j_i(q,t)=\sum_{L\ge0}
\left\langle\Phi_L,\left(I\otimes\frac{2J_i^{(L+2)}}{L+2}\right)\Phi_L\right\rangle .
$$

The physical spatial vector is $\mathbf j=\sum_i j_i X_i$. For each unit $v$ the absolute operator norm of $2v_iJ_i^{(L+2)}/(L+2)$, with the index summed, is one. This gives $|\mathbf j|\le P$. Positivity of the density is immediate. A mixture is treated by linear extension of these quadratic forms to density matrices.

#### 1.1 Why this is the proposed chance law

Take one common spin axis $u$ and a displaced reference labelled by $x$ in the complex two-ball. Use the unnormalized ket with level $d$ equal to $\sqrt{h_d}\,x^{\odot d}\otimes u^{\odot(d+2)}$. Its squared norm is $(1-\|x\|^2)^{-3}$. At time zero its channel $L$ is

$$
\sum_{d\ge L}(d-L+1)[q^\dagger x,u]^{d-L}
 x^{\odot L}\otimes u^{\odot(L+2)}
=\frac{x^{\odot L}\otimes u^{\odot(L+2)}}{(1-[q^\dagger x,u])^2}.
$$

Between references $x,y$ the channel inner products sum to

$$
\frac{1}{(1-\overline{[q^\dagger x,u]})^2}
\frac{1}{1-x^\dagger y}
\frac{1}{(1-[q^\dagger y,u])^2}.
$$

This is the $K_2K_1K_2$ probability rule of Proposition 14(d), in one choice of spinor coordinates. The residual factor $K_1$ has become the sum over $L$. Coherent reference vectors determine all matrix elements within that view.

#### 1.2 Normalization and transport

For a normalized product on level $d$, $|f|^2$ is uniform on $[0,1]$ under Haar measure. Hence

$$
\int\!\|W_{L,d}\psi_d\|^2d\sigma=\frac{d-L+1}{h_d}.
$$

This holds for every normalized vector on the level. In fact the integrated operator commutes with both rotation groups, and the level is irreducible. Cross terms between inequivalent levels integrate to zero. Summing the triangular sequence gives $\int P\,d\sigma=\|\psi\|^2$. This defines a normalized positive operator valued measure on regions, even when pointwise evaluation on the full Hilbert space is unbounded. The map into the Hilbert space of square-integrable channel vectors extends by completion.

With $u$ fixed, the current is $\mathbf j=P X_n$. All contributions to channel $L$ satisfy

$$
(\partial_t+X_n)\Phi_L=-i(L+2)\Phi_L/\ell.
$$

Thus $(\partial_t+X_n)\|\Phi_L\|^2=0$. The Hopf fields have zero divergence. We get $\partial_t P+\operatorname{div}\mathbf j=0$ on aligned packets.

For arbitrary finite superpositions, vary the complex amplitudes of two levels $d,e$ in the same aligned packet. This isolates the corresponding cross coefficient of the continuity equation. Left spinors can be varied independently. On the right the coefficient is a polynomial homogeneous of bidegree $(d+2,e+2)$ in $\bar u,u$. Vanishing on all unit $u$ implies vanishing for arbitrary $u$ by homogeneity, and then each polynomial coefficient is zero. This proves continuity even for superpositions of different propagation axes. The same argument shows that affine density and current readouts on all aligned packets determine the all-axis readouts uniquely.

This supplies a narrower test than code E1 of R1524. Replace the independent complex two-by-two array in that script by $\zeta_a=x_a u$ with $\|x\|<1$, since the above proof uses only the physical common-axis family. For finite packets every identity is pointwise. For norm limits the continuity statement is interpreted weakly.

### 2. The channel with no weight passing by

Let $\mathcal F$ denote the triplet normalized to $\|\mathcal F\|^2=\ell V T^{00}$ on a pure one-photon state in the Maxwell reading. The aligned level-$d$ wave is

$$
\mathcal F_d(q)=\sqrt{(d+1)(d+2)}\,f(q)^d u^{\odot2}.
$$

The scalar factor follows by integrating $|f|^{2d}$ and using $\ell E_d=d+2$. Use the same phases at successive levels as in the coherent reference expansion. This is the one-helicity evaluation into the spin-one triplet of the R1523 reconstruction. Compare with $W_{0,d}$. The ratio of coefficients is $\sqrt{2}h_d/(d+1)=(d+2)/\sqrt2$. Consequently

$$
\boxed{\mathcal F=\frac{i\ell}{\sqrt2}\partial_t\Phi_0,\qquad
\ell V T^{00}=\frac{\ell^2}{2}\|\partial_t\Phi_0\|^2.}
$$

On a single level the fraction of the full probability carried by channel zero is $2/(d+2)$. The other channels carry $d/(d+2)$ in total. At $d=0$ the two spatial profiles are proportional. At higher levels their difference is intrinsic to the two readouts. A photon can therefore have a normalized position measure within this model even though its Maxwell energy density alone need not furnish that measure.

For a packet with finite mean energy the derivative has finite spatial squared norm. This identity makes use of the prescribed spectrum, the channel decomposition and common phase convention. It would be too strong to claim that a measured scalar probability function alone determines $\mathcal F$. Taking a norm has already lost phase and channel data.

#### 2.1 Formal higher-spin interpretation

With a fixed $u$, the moving factor in channel $L$ has degree $d-L$ and circular spinor rank $L+2$. Its frequency after removing the phase $e^{-iLt/(2\ell)}$ is

$$
\ell\omega=d+2-L/2=(d-L)+(1+L/2)+1.
$$

This is the pattern of Paper II, Proposition 34(a), for spin $s_L=1+L/2$. The first symmetric tensor $a^{\odot L}$ supplies spectator components. The map into this larger space is strongly constrained by the original one-photon vector. It does not add independently specifiable quanta. Even the $L=2$ slot is a term in a probability decomposition. Its existence establishes no new local gravitational-wave energy tensor.

A difficulty deserving separate study is how this construction transforms under arbitrary changes of view. It is rotation-compatible and recovers the scalar rule separately on the aligned sector of each view. The common current obeys the continuity and speed bounds above. Those statements do not prove that it is a local, Lorentz-covariant four-current built solely from the Maxwell tensor. Indeed $\Phi_0$ already contains an inverse frequency compared to $\mathcal F$.

There is a useful warning from network Proposition 2(e). At a fixed view the opposite circular lowest state has weight $2-1=1$. If its boost orbit is represented by $K_1$ as in that proposition, demanding the very same scalar rule with $p=2$ on it contradicts the positivity condition $k\ge p$ in Proposition 14(d). Apply the scalar rule on the chart adapted to the direction of propagation. The transformation of arbitrary nonaligned superpositions is a further problem.


### 3. Two distinct ways of balancing a reference

Choose the displacement $r\in(0,1)$ on the first axis. Let $z$ be the corresponding complex coordinate on the lifts, with phase chosen so that $f=z$. Its marginal is uniform on the unit disk. A boost to that reference gives the first coordinate and ray-energy ratio

$$
w(z)=\frac{z-r}{1-rz},\qquad D(z)=\frac{|1-rz|^2}{1-r^2}.
$$

Two unmarked densities at the original reference are $P_*(z)=D^{-2}$ for chance and $\rho_*(z)=2D^{-3}$ for dimensionless energy.

Network test C5 asks for $\int wD\rho\,d\sigma=0$. This is the appropriate first-component condition when energy is recomputed at the candidate reference. Multiplying out gives the real equation reported in R1524. In contrast, the logarithmic functional of Paper I with weights fixed at their original values uses $\int w\rho\,d\sigma=0$ if those weights are the original energy. The two differ even on a fully coherent photon. Indeed under $z=(w+r)/(1+rw)$ the transformed measure $\rho_*d\sigma$ on the disk has density $2|1+rw|^2/(1-r^2)$. Thus

$$
\frac{\int w\rho_*\,d\sigma}{\int\rho_*\,d\sigma}
=\frac{r}{2+r^2},\qquad
\int wD\rho_*\,d\sigma=0 .
$$

The former is nonzero for every displaced reference. Geometrically, the C5 condition is stationarity of an integral of $|\langle T,Z\rangle|^2$ against the old energy weights. The Paper I condition is stationarity of its logarithm integrated against fixed weights. The two stationary rules have different inputs.

### 4. A closure result with the original logarithmic rule

Use instead the probabilities that the photon assigns to the lifts as the fixed sampling measure of Paper I. This is precisely the interpretation most directly suggested by likelihood selection.

Let the input packet have the coherent amplitudes $a_b=\sqrt{h_b}(1-r^2)^{3/2}r^b$. The scalar $a_b$ is a level amplitude, distinct from the spinor $a$. Let unit auxiliary vectors mark these levels, with positive semidefinite Gram matrix $C=(c_{de})$ and $c_{dd}=1$. We use $c_{de}$ for the overlap of the marker in the bra of level $d$ with that in the ket of level $e$. Applying the channel construction after adjoining the markers gives the chance density

$$
P_C(z)=(1-r^2)^3\!
 \sum_{L,d,e\ge0} r^{2L}(d+1)(e+1)c_{d+L,e+L}
 (r\bar z)^d(rz)^e .
$$

This follows by expanding in $L$ before taking the norm. At $C$ identically one it reduces to $P_*$. For $h\ge1$ the disk moments satisfy

$$
\int z^h P_C\,d\sigma=r^h\sum_{b\ge0}a_b^2 c_{b+h,b}.
$$

Phase integration keeps $d=e+h$. The radial moment $1/(e+h+1)$ cancels $d+1$. At $b=e+L$ the remaining sum $\sum_{e=0}^b(e+1)$ equals $h_b$. The same computation at $h=0$ proves normalization. Since $r<1$, the expansions and these moment sums converge absolutely.

Now use the usual fixed-weight first-component balance from Paper I. Expand $w=-r+(1-r^2)\sum_{h\ge1}r^{h-1} z^h$ to get

$$
\boxed{
\operatorname{Re}\int wP_C\,d\sigma
=-(1-r^2)\sum_{h\ge1}r^{2h-1}
  \sum_{b\ge0}a_b^2(1-\operatorname{Re} c_{b+h,b})
\le0.}
$$

Equality at a single fixed nonzero displacement forces every overlap to equal one. Each coefficient is positive, and $\operatorname{Re} c_{de}\le1$. Conversely full coherence gives an isotropic distribution at the displaced reference and hence exact vector balance. The other transverse component already integrates to zero by the azimuthal symmetry of the chosen probe. This is a continuous smooth probability distribution, so differentiation under the integral in the likelihood proof is legitimate. The fixed-weight log-cost is strictly convex on each geodesic for this full-support measure.

Thus, **if the displaced photon's own reference must be recovered by applying the original likelihood balance to its measured chances, the marked level labels cannot remain distinguishable in that readout**. To carry this conclusion over to the gravitational energy, require that the same markers act on the state before both readings, or impose the full reference covariance of the energy itself. If the apparatus is genuinely marking a displaced photon, the marked state need no longer select the unmarked reference. Physical dephasing has not been ruled out.

All this uses lifts. An event-only report from one reference already averages away odd differences of levels. The function $w$ at a displaced reference generally needs information about those signs. A second chart can expose a phase through a different antipodal pairing only when the underlying phase was retained and the observer has access to that chart's data. No agreement test can reconstruct coherence physically erased from the entire state using only one already-averaged histogram.

### 5. What to test next

1. **One charge law for both readings.** Determine whether the amplitude passed through the place in the probability construction couples to the gravitational variation by the time derivative found in §2. That would motivate the common-input requirement.
2. **Changes of view.** Compute the transformation of the channel current on a nonaligned packet and track which terms violate a fixed scalar covariance law. Test whether the physical transformation mixes channel or directional labels.
3. **Lift access.** State the comparison between two sets of event-only records which could certify the overlap defect in §4. It should specify what information about the two catalogs is shared before averaging.

The independent program `check_channels.py` verifies 11 groups comprising 83 numerical comparisons. It uses direct integration on the sphere for a mixed-axis packet through level five, finite differences of the full current, and disk integration of the chance and energy balances for coherent and complex marked states. Its output is in `channels.log`. These calculations test the conventions and normalization. The proofs supply the all-level claims.

## Appendix B. A clock in the cone of light records

**Additional proof for R1524.** This note treats the three traceless real matrix models in J1–J5. It assumes the determinant cubic, the specified real structures and their connected linear symmetries. The results select a real structure under a clock condition. They do not assign a time orientation, clock frequency, or law of matter.

### 1. What the word “clock” must mean

Use **light** for a nonzero projective singular point of the determinant on the traceless subspace. Indeed the derivative there vanishes exactly when the adjugate is scalar, and at a singular matrix this forces the adjugate to vanish. These matrices have rank one. Merely requiring determinant zero would admit the compact example $\operatorname{diag}(1,-1,0)$.

A **common clock** is an effective nontrivial one-parameter group of the connected linear symmetries of the cubic commuting with a subgroup transitive on the light lines.

* A nonzero Hermitian matrix of rank one has nonzero trace. Hence the compact case lacks light in this sense.
* A real rank-one light line is the incidence pair $([u],[v])$ with $v^T u=0$. Projection onto $[u]$ takes a transitive group to one transitive on $\mathbb{RP}^2$. Any projective linear turn of the real three-space has a real eigenline, by odd degree. If it commutes with this transitive group, its fixed set contains the orbit of that line, so every projective point is fixed. It is scalar and acts trivially. This gives the exclusion without a maximal compact subgroup theorem.
* With $J=\operatorname{diag}(1,1,-1)$ the light lines have representatives $(z,1)$ for $z\in S^3$. The $SU(2)$ action on $z$ is transitive. The commuting matrices $\operatorname{diag}(e^{it},e^{it},e^{-2it})$ act by $z\mapsto e^{3it}z$. This is the clock generated by $iC_{e_3}$ in Paper I.

This argument concerns internal projective symmetries. On the vector cones, before collapsing phases or factorization, a null-cone tangent plane modulo the real radial line has signature $(3,1)$ for the real part of $J$, and $(2,2)$ for the split form $du\cdot dv$. In both cases one hyperbolic plane is removed. The space of projective singular matrices itself is three-dimensional. Choosing the complex real structure alone does not select a preferred arrow of time.

### 2. An exact replacement for the kinetic scan

Let $D(X)=\det X$ and $F(X)=-\log|D(X)|$. At an invertible point the metric tested by J4 is the Hessian of $F$, with the minus sign,

$$
g_X(H,H)=\operatorname{tr}[(X^{-1}H)^2].
$$

On all real matrices the change $H\mapsto X^{-1}H$ gives signature $(6,3)$ by symmetric and skew decomposition. A single real trace constraint cannot make it definite.

For the other two forms write $Y=XJ$, $V=HJ$, taking $J=I$ in the compact case. Both are Hermitian. Diagonalize $Y$ with eigenvalues $y_i$. Before the trace cut the metric is

$$
\sum_i V_{ii}^2/y_i^2 + 2\sum_{i<j}|V_{ij}|^2/(y_i y_j).
$$

For inertia $(p,q)$ its signature is $(p^2+q^2,2pq)$. A mixed inertia in dimension three gives $(5,4)$, still mixed after the trace constraint. Thus positivity holds exactly where $Y$ or $-Y$ is positive definite. This is impossible for a compact traceless matrix and possible for $J$ at $X=C_{e_3}$. This provides a second, independent way of selecting the same real form, if positivity of this particular kinetic term is required.

### 3. The positive cone consists of light records

Orient the cone by $Y=XJ\ge0$. Its boundary and interior are generated by sums of $ZZ^\dagger$ with $Z^\dagger JZ=0$. For the converse take any such $Y$ with $\operatorname{tr}(JY)=0$. Factor $Y=WW^\dagger$ with $r=\operatorname{rank}Y$ columns. In an eigenbasis of $W^\dagger JW$, conjugate by the unitary Fourier matrix of order $r$. Each diagonal entry is then $\operatorname{tr}(JY)/r=0$. The corresponding transformed columns of $W$ are null and give the required decomposition. For $Y=0$ take the empty sum. The minimum number of columns is exactly $r$ by rank. In particular the interior of this cone is the positively oriented kinetic region of §2.

### 4. A population recovers the clock and measures departures from it

Normalize the records at $T=e_3$ as $Z_i=(z_i,1)$ and let $w_i\ge0$, $\sum_i w_i=1$. Define

$$
X=\sum_i w_i Z_i Z_i^\dagger J,\quad
XJ=\begin{pmatrix}A & b\\ b^\dagger&1\end{pmatrix},
\quad A=\sum_i w_i z_i z_i^\dagger,\quad b=\sum_i w_i z_i .
$$

Here $\operatorname{tr}A=1$. The Schur complement is a covariance, so

$$
-D(X)=\det(A-bb^\dagger)\le(1-\|b\|^2)^2/4\le1/4.
$$

At equality $b=0$ and $A=I/2$, precisely $X=C_T/2$. Conversely those two conditions attain the bound. The first is the reference balance of Paper I. The second demands an isotropic second moment. Balance alone does not give it.

At balance, write $A=(I+r\cdot\sigma)/2$. A direct multiplication gives

$$
-4D(X)=1-|r|^2=2(1-\operatorname{tr}A^2),\qquad
\Pi_T=\frac{X^2-X-D(X)I}{2-D(X)}.
$$

The projector formula follows because $X$ has eigenvalues $-1,a,1-a$. It recovers the negative line from the population **after normalization at the chosen reference**. It is a consistency relation, not a reference-independent algorithm. If $A$ is also the reduced marker state of I.39(e), the first identity gives $-4D(X)=(L/\pi)^2=1-s^2$. Every two-state density can be realized by taking its spectral lifts and their opposites in equal pairs, but the identification of a physical marker with a population remains an assumption.

### 5. The information metric and the kinetic metric

For a negative unit vector $T$, write $X_T=C_T/2=(I+3TT^\dagger J)/2$. At $T=e_3$, a horizontal variation $\delta T=(v,0)$ gives $g_{X_T}(\delta X_T,\delta X_T)=9\|v\|^2$. Invariance gives nine times the complex hyperbolic metric normalized by $\cosh d=|\langle T,S\rangle|$. This is the ambient Hessian pulled back to the orbit. The Hessian of the restricted function would vanish since the determinant is constant there.

The finite Bregman divergence of $F$ is equally simple,

$$
F(X_S)-F(X_T)-dF_{X_T}(X_S-X_T)
=\operatorname{tr}(X_T^{-1}X_S)-3
=\tfrac92(|\langle T,S\rangle|^2-1)
=\tfrac92(e^{D_{\rm KL}(\mu_T\|\mu_S)/2}-1).
$$

The last equality uses the relative entropy of lifts in Paper I, Remark 45. This links the clock orbit, the cubic kinetic term and the likelihood without equating the entire positive cone with spacetime. The accompanying script checks the formulas numerically.
