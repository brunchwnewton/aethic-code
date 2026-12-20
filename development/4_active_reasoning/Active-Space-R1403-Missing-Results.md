# What the active-space paper still leaves out

**Research and editorial handoff for Ajax Benander and Claude Fable**  
19 December 2026 · Reviewed against *What Makes a Direction Spacious?*, R1403, and *Projective Gravity · Cubic Foundations*, v0.9

## The short answer

The strongest omission is a connection between three things R1403 already uses. **On the round leaf the Berry curvature is a component of one lane’s torsion, up to scale and sign. Either calibrated lane gives the gravitational curvature through its torsion scalar.** This can be shown on one page, with all signs fixed. It gives a reader a concrete reason that gravity enters a paper about quantum spin.

The most important missing qualification concerns what the selection procedure can actually see. The likelihood in §8 uses information that the event quotient discards. Even after it selects a unique reference, that reference is insufficient to choose the Lorentzian gravity plane by symmetry alone. Both claims have short proofs in §3. They identify specific work for the matter and localization theory.

The other large omission is dynamical. The archive already contains a proposed energy on the paper's own joint spin–marker states. A held setting can select one spin doublet. Letting that setting move restores a four-dimensional ground space. This is a particularly direct example of the author's claim that the answer to a physical question can depend on what a localization holds fixed.

**Where to start.** [Law I](#law-i) · [What selects the reference](#reference) · [The ordinary and ortho readings](#rendering) · [The two lane identities](#lanes) · [A Dirac source](#dirac) · [Propagation](#propagator) · [Mass feedback](#feedback) · [The editorial omission](#editorial)

**For the latest questions about propagation and mass, go to §§9.8–9.11.** The inverse of the column Hessian has a positive-energy pole whose residue is a Bloch projector. On the supplied round projective spacetime the free massless operator has an exact return phase. In neutral P1 the spherical Einstein constraint gives a separate test for how a change of occupied energy could alter the mass coefficient in the coframe. These are three different levels of the argument.

### How to use this handoff

The numbered sections below are self-contained enough to evaluate without the project archive. Section references prefixed **R** refer to R1403. **F** refers to the cumulative v0.9 foundation. Other filenames identify the detailed sources at the end. Line numbers include the historical comments in the supplied TeX. Only the active manuscript text counts as part of the manuscript here.

| Priority | Material | Location in R1403 | Editorial action |
|---|---|---|---|
| 1 | The frame, Berry and torsion calculation, with Law I(a–c) | §§3, 6 and 10 | Add a short connecting subsection and one worked example |
| 1 | What data the likelihood uses and why the selected line is insufficient for gravity | §8 after Proposition 48 | Add two short propositions or remarks |
| 1 | When an Aethic record really is representable by a projector | §§1, 5 and 7 | State the criterion and apply it to $z$ and $iz$ |
| 1 | Which variations supply a gravitational source | §10 before the open questions | Give the extraction test and one pair of cubic probes |
| 1 | Pole residues, projective return and the response of the source mass | §§9–10 | Give the inverse of the column Hessian. Keep the full spherical matching test with the gravity paper |
| 2 | Full curvature of the moving comparison and the clock | Appendix A | Restore the three curvature coefficients and their consequence |
| 2 | The fixed and mobile spin spectra, exact propagation, and two spin structures | §7, §9 or a new appendix | Include the lowest modes and one control with the connection removed |
| 2 | Collective phase agreement, a common real slice and statistical concentration | §8 or a companion note | Give the three-record counterexample and state what is optimized |
| 2 | Polarization, the screen and a gravitational comparison | §10 or an optics appendix | A second matter example independent of the Dirac field |
| 3 | P1, source profiles, celestial geometry, paired gauge fields, flavor and Machian tests | Discussion and a dedicated projective-gravity paper | Retain the map of dependencies and the negative tests. Avoid turning the spin paper into a complete cosmology |

**Status language.** A *branch postulate* is an adopted rule of projective gravity. An *identity* is a deduction under the stated mathematical hypotheses. A *trial* supplies additional dynamics or a comparison rule. An *open problem* is a missing inference. The two tests in §3, the extensions in §8 and the worked applications in §§9.2–9.5 and 9.8–9.11 are deductions made for this review. They should be credited separately from the material already in the archive. There is no claim of literature priority.

**Already in R1403.** Keep the cubic Hessian reconstruction, the count of twenty additional orientations, the orientation sign, the two-frame symmetry proof, the finite two-endpoint bound, the clock hypotheses, the joint correlations, the likelihood, the projected loop and its three transport prescriptions. Keep the distinguishability table in §10, the multiple-reference result and the two-electron appendix. They need connections to the other results, not repetition.

---

## 1. The shortest route from the question of the title to gravity

### 1.1 What the lanes are

R §§3–4 use $q=(z,\varepsilon\bar z)\in SU(2)$ and the two matrix-valued forms $q^{-1}dq$ and $dq\,q^{-1}$. In the project vocabulary a **lane** here means the corresponding left- or right-invariant frame and the comparison obtained by declaring that frame parallel. Both frames exist on the same round leaf.

On a connected group a map preserving the first calibrated form is $q\mapsto aq$. To preserve the second as well, $a$ must be central. The center of $SU(2)$ is $\{\pm I\}$. On the other hand, $\det(cq)=c^2$ makes $q,-q$ the two determinant-one representatives of $\mathbb C q$. This is the archive's foundational equivalence for Law I(a). It matters that the two frames are ordered and calibrated. Allowing independent constant rotations of their labels admits more symmetries.

The paper already proves this in substance. The missing step is to use **the very same forms** in the spin and gravity calculations.

### 1.2 One coframe, two curvature calculations

Take the unit round group first and introduce the radius $\ell$ through the orthonormal coframe $e^a=\ell\vartheta^a$. Choose the convention

$$
q^{-1}dq=i\sigma_a\vartheta^a,\qquad z=q\binom{1}{0},\qquad
\eta=\operatorname{Im}(z^\dagger dz).
$$

The upper-left entry of the matrix form gives $z^\dagger dz=i\vartheta^3$, so $\eta=\vartheta^3$. The real Berry potential used in the action of R §6 is $a_{\rm B}=i z^\dagger dz=-\eta$. The Maurer–Cartan equation gives $d\vartheta^3=2\vartheta^1\wedge\vartheta^2$ with this basis. In the flat connection that declares this frame parallel, the torsion two-forms are $\Theta^a=de^a$. Therefore

$$
\boxed{a_{\rm B}=-e^3/\ell,\qquad
F_{\rm B}=d a_{\rm B}=-\Theta^3/\ell
=-2e^1\wedge e^2/\ell^2.}
$$

The curvature on the right is the pullback of minus half the oriented area form on the unit Bloch sphere. Its integral gives the geometric phase $-\Omega/2$ modulo $2\pi$. If the chosen lift ends at $-z(0)$, include the endpoint overlap phase of $\pi$. Ignoring the endpoint is a way to lose the very sign that the gravitational quotient forgets.

The opposite frame has the opposite structure constants. Different conventions for the Pauli generators or for $i z^\dagger dz$ versus $\operatorname{Im}z^\dagger dz$ reverse displayed signs. Use one convention throughout. The Berry form picks a component of torsion in a specified frame. It is neither the entire torsion tensor nor the Ricci scalar.

### 1.3 What the Einstein–Hilbert statement actually proves

For a flat metric-compatible teleparallel connection let $v_b=T^a{}_{ab}$ and use

$$
\mathbb T=\tfrac14T^{abc}T_{abc}
+\tfrac12T^{abc}T_{cba}-v_bv^b,\qquad
\mathring R=-\mathbb T+2\mathring\nabla_a v^a .
$$

The circle denotes Levi-Civita quantities. This identity is established teleparallel geometry. For the round group, $T^a{}_{bc}=\pm(2/\ell)\epsilon^a{}_{bc}$ and $v=0$. The contractions give $6/\ell^2-12/\ell^2=-6/\ell^2$ in either frame. Adding a flat time direction with metric $-dt^2$ changes neither contraction. Thus on this cylinder, with the positive round spatial convention,

$$
\boxed{\mathring R=6/\ell^2=-\mathbb T_{\rm left}=-\mathbb T_{\rm right}.}
$$

Both frames survive the spatial antipode. The integral of $\mathring R$ per unit cylinder time is $12\pi^2\ell$ on the cover and $6\pi^2\ell$ on the projective base, before the gravitational coupling. There is one curvature term with two ways of calculating it. Adding both as independent sources counts the same term twice. R §10 uses the other spacetime signature in its spinor calculation. Convert the scalar and action conventions consistently if combining them.

For a general tetrad the divergence need not vanish. Equality of local densities in this example does not settle the variational boundary conditions. To obtain a gravitational theory one must allow the appropriate field variations, supply the coupling, the cosmological term and the matter action, and verify descent. No variation of the single round radius can stand in for all metric variations.

**The decisive negative result.** The intrinsic torsion of an ambient cubic structure is a different object from the torsion of an invariant frame on a selected group leaf. A constant ambient cubic on a flat matrix chart has vanishing intrinsic torsion. Its normalized group hypersurface can still have the nonzero lane torsion just computed. A homogeneous quadratic expression in ambient intrinsic torsion alone therefore cannot give this density by pointwise restriction. A selected unit field, the embedding, derivatives of the reduction or additional connection data must enter. This is the important qualification in F §19.6 to the earlier claim in F §8f.

**Suggested wording for the paper**

> On the round group leaf, the same two calibrated frames that single out the event pair also connect the spin and gravity calculations. In a left-invariant frame the Berry potential of the first column is a component of the coframe. Its curvature is the corresponding torsion two-form with the chosen sign and scale. The Levi-Civita scalar of the static cylinder is the negative teleparallel torsion scalar of either invariant frame, and the density descends to the spatial sign quotient. This exhibits a common geometric realization. The choice of a gravitational action for varying fields and its derivation from a general active-space structure remain open.

*Sources* · F §§8f–8g, 19.1, 19.6, 20.4. See also the project chapters on lane descent and spin paths, and the external references at the end.

---

<a id="law-i"></a>

## 2. Restore Law I and distinguish three different reductions

### 2.1 The branch rule, stated in full

**Law I(a) — Gravitational identity.** In a jointly admissible representation the gravitational event belongs to the underlying complex event line. The representation provides its two bilinearly normalized signs. In a matrix description the event line is $\mathbb C q$. A spin ray is $\mathbb C z$ and an underlying probe is a null line $[N]\subset\mathbb C^{2,1}$. The equality of two event readings at one reference does not identify the original probes in the opening. The assignment of the same event across localizations requires compatible maps.

**Law I(b) — Gravitational descent and material response.** Where the constraints admit a regular common spacetime, require the metric and full source to agree under changes of representative. Put one Einstein–Hilbert action on that base. Retained matter may involve the wider cubic comparisons. Its complete response to a common metric variation supplies the source, including any metric dependence of selection. A duplicated local integrand on a two-sheeted cover carries a factor of one half. Distinct physical contributions require their own counting rule.

**Law I(c) — Exchange covariance.** Apply the same prescription when an admissible change transports the realization, observer, sources, comparisons, couplings, partner map and boundary conditions together. The entire comparison must be transported. The rule neither declares every localization gauge-equivalent nor calls for a second gravitational action. A new localization can change the pairing itself.

These are adopted rules of the P1 branch. An active-space paper may cite them as a program without assuming their empirical validity. The Disagreeing Metric Principle addresses a different question, namely which agreeing histories share a geometry. Inside such a geometry, Law I asks which representatives describe an event and how the source descends.

### 2.2 How the older spacetime is obtained

The P1 spotlight has two rows $(\tau,\sigma,y,\varphi)$ and $(\tilde\tau,\alpha,\eta_{\rm K},\tilde\varphi)$ and a split metric of signature $(4,4)$. The subscript on $\eta_{\rm K}$ keeps the source spin coordinate distinct from R1403's connection $\eta$. The local construction is

$$
\mathcal R_{Y_0}=
\{\alpha=\alpha_0,\ \eta_{\rm K}=\eta_0\}/
\langle\partial_{\tilde\tau},\partial_{\tilde\varphi}\rangle,\qquad
\mathcal B_{Y_0}=\mathcal R_{Y_0}/\langle A\rangle .
$$

Fixing source parameters takes eight dimensions to six. Removing the two translations takes six to four. Identifying the two partners preserves four local dimensions. The translations leave $\sigma$ unchanged and cannot supply its partner $\pi-\sigma$. The ordinary metric generally depends on both of the fixed source angles, so forgetting all four complementary coordinates fails the metric test.

On a regular patch the tensor to be pulled back from the base must annihilate vertical vectors and have vanishing Lie derivative along the fibers. For the discrete step require $A^*g=g$. In the round static case $A(t,n)=(t,-n)$, giving $\mathbb R\times\mathbb{RP}^3$. Only the horizontal block descends directly. The restricted higher-dimensional metric can still have a vertical part, and its Ricci scalar does not serve as the four-dimensional trace equation.

For several centrades one needs compatible overlaps $f_{ij}$, a genuine cocycle, $f_{ij}A_i=A_jf_{ij}$ and $f_{ij}^*g_j=g_i$, plus regularity of the quotient. If the vertical distribution is itself varied, check integrability and global separation of leaves. A projector at one point supplies none of those global facts.

### 2.3 Why this matters to the original gravitational motivation

For $n=(\cos\chi,\sin\chi\,\hat e)$ the gnomonic vector $\ell\tan\chi\,\hat e$ is identical on the two representatives. The old massive term proportional to $\cot\chi$ changes sign, however. The geometry of the chart passes a test that the old gravitational field fails.

With $\mu=G_NM/(c^2\ell)$, the weak spherical trial on the unit sphere uses $(\Delta+3)F=0$ away from the pole. Substitution of $F=w/\sin\chi$ gives $w''+4w=0$. The pole fixes one coefficient and antipodal evenness kills the other. Thus

$$
F=\frac{\cos2\chi}{\sin\chi},\qquad
\frac{v^2}{c^2}=-\mu\tan\chi\,F'(\chi)
=\mu(\csc\chi+2\sin\chi)\longrightarrow3\mu .
$$

This is a limit of nearby circular orbits. Evenness alone does not fix it. The even profile $(2/\pi)(\pi/2-\chi)\cot\chi$ has the same leading pole and gives $4\mu/\pi$ instead. The benchmark needs its response equation.

In the rotating P1 ansatz, write $w_{\rm P1}$ for the deformation of the radial metric coefficient. With the aligned Maxwell field and angular sector held as in that ansatz, define $\mathcal J=w_{\rm P1}''+4w_{\rm P1}$. Pole slope $-2m$ and evenness about the equator give

$$
\int_0^{\pi/2}\mathcal J\cos2\chi\,d\chi
=[w_{\rm P1}'\cos2\chi+2w_{\rm P1}\sin2\chi]_0^{\pi/2}=2m .
$$

The old zero-forcing medium fails for nonzero mass. A smooth exterior repair can keep the old near-source caps and change the stress elsewhere. The integral gives a concrete target for any proposed material source, subject to its boundary assumptions. This is more useful to the paper than an assertion that an Einstein equation can be written down.

*Sources* · Foundations-P1 §§2–3, 6–7, Walkthrough §§2–3, 8, Mass-Descent, F §§8f, 11, 19.1. The earlier standalone Law-I chapter uses older terminology for the intermediate quotient.

<a id="reference"></a>

## 3. Two tests of selection that R1403 needs

### 3.1 What is being sampled?

R §8 assumes an isotropic sampling law in a candidate reference. In the ball chart $\zeta$ and a fixed starting frame, its density on lifted directions is

$$
p_\zeta(z)=\frac{(1-\|\zeta\|^2)^2}{|1-\zeta^\dagger z|^4},\qquad z\in S^3 .
$$

The uniform reference distribution is the input hypothesis. The fitted reference is the output. With independent samples and rational empirical weights $w_i=n_i/N$, the relative likelihood is $e^{-2N\mathcal F}$ using the prescribed normalization of representatives. The isotropy assumption concerns the generating law. A fitted finite sample need only have zero weighted first moment in the selected frame. Its second moment can be anisotropic.

| Quantity | Meaning | What would justify identifying it with another quantity? |
|---|---|---|
| $\mathcal K(p)$ | Complex route contribution | A specified map from geometry and action to the amplitude |
| $W_x(C)$ | Weight at a fine endpoint of an agreeing cluster | Normalization and the empirical frequency assumption |
| $w_i$ | Importance or frequency of a particular probe | A sampling rule within the declared information state |
| $p_\zeta(z)$ | Density of a lifted direction given a candidate reference | A declared sample space and measure |
| $e^{-2N\mathcal F(\zeta)}$ | Likelihood of the reference given the sample | A prior and a finite normalizing integral to obtain a posterior |
| $\lambda$ | Signed affine coefficient in the P1 metric family | An additional physical rule. The primary P1 range extends beyond one |
| $t=(1+s)/2$ | Occupation coefficient in the joint spin–marker example | A preparation model |

One can test the blizzard analogy precisely here. For a regular isolated minimum with positive Hessian $H$, a smooth nonzero prior nearby and conditions ensuring concentration there, the local Gaussian approximation has covariance $(2NH)^{-1}$. This gives widths of order $N^{-1/2}$. Correlated records do not justify replacing $N$ by the number of objects in a galaxy. The choice of prior, normalization and sampling mechanism matter. This is a statistical model of concentration, with a further physical step needed to explain a common inertial background.

### 3.2 New test A · Can a gravitational event supply the likelihood data?

**Generally no, if an event is all that was retained.** The manuscript states both the sign quotient and the likelihood. Put them next to one another. Write $c=\zeta^\dagger z$. Then

$$
\frac{p_\zeta(z)}{p_\zeta(-z)}
=\left|\frac{1+c}{1-c}\right|^4.
$$

At $\zeta=z/3$ the two densities differ by a factor of 16, although the two lifts are one event at the starting reference. In R §8's six-lift example, moving weight from $-e_1$ to $e_1$ leaves every starting event count unchanged. It changes the selected reference. That existing example is already the required counterexample.

What if one really records only $[z]=\{z,-z\}$ at a fixed initial calibration? Relative to the pushforward of uniform probability, the correct event density is

$$
\bar p_\zeta([z])=\tfrac12\big(p_\zeta(z)+p_\zeta(-z)\big).
$$

It is invariant under $\zeta\mapsto-\zeta$. In particular, for real $t$ near zero,

$$
\bar p_{tu}([z])=
1+t^2\left[12(\Re u^\dagger z)^2-2|u^\dagger z|^2-2\|u\|^2\right]+O(t^4).
$$

Every event-only score vanishes at the origin. The Fisher information there is zero in these reference coordinates, whereas the lifted model gives $4g_{\rm ref}$. This is a local loss of first-order information. There can still be second-order information. Nor does this calculation model a detector whose own partition changes with the candidate reference.

Averaging *densities* before taking the logarithm is important. Treating each reported event as two known lifts of half weight would average log densities instead and yield a different fitting problem.

**Implication for Aethic reasoning.** R1403 can consistently put selection upstream of the event quotient, using a retained family of comparisons or a tied complex table. It must state where the information distinguishing the lifts resides. If only gravitational event counts are available, the same selection proof cannot simply be reused. This is a concrete reason to keep the wider matter data in Law I(b). It does not imply that the sign of an isolated quantum state has become observable.

### 3.3 New test B · Does the selected reference determine the gravitational plane?

Here is the precise distinction between three projectors.

| Symbol used here | Domain | Job |
|---|---|---|
| $\Pi_T=-TT^\dagger J$ | Complex three-space | Selects one negative line and defines the even and odd split of active space |
| $c_+=vv^\dagger J/(v^\dagger Jv)$, $v^\dagger Jv>0$ | Complex three-space | Marks a positive line in the earlier stationary-field and block construction |
| $P_{\rm g}$ | The real eight-dimensional matrix space or its coframe pullback | Selects a nondegenerate four-plane of signature $(3,1)$ in the P1 construction |

The two line projectors lie on different $J$-unitary orbits. A negative line leaves a positive complex two-plane. A positive line leaves a plane of signature $(1,1)$. None of the three projectors by itself constructs a quotient manifold.

**Claim.** In R1403, no equivariant rule using only the cubic, the marked negative line and its complex orientation can single out a Lorentzian four-plane for the recovered pairing $B$.

**Proof.** Put $T=e_3$. Under its connected stabilizer the real matrix space decomposes as

$$
\mathcal A=
\underbrace{\mathbb R C_T}_{1,\,+}
\oplus
\underbrace{\{X(P,0):\operatorname{tr}P=0\}}_{3,\,+}
\oplus
\underbrace{\{O_z:z\in\mathbb C^2\}}_{4,\,-}.
$$

The three-dimensional summand is the adjoint rotation representation. The odd four-plane is real irreducible because the stabilizer acts through the full $U(2)$ on the complex column and is transitive on its unit sphere. The line is trivial. The three summands are inequivalent, each occurring once. Invariance thus leaves exactly two possible four-planes, the even $1+3$ and the odd $4$. The former is positive definite and the latter negative definite. Choosing the orientation retains the connected symmetry used in this proof. Neither plane is Lorentzian. $\square$

There is no conflict with the Weyl symbol in R §9. For $P=E I-\mathbf p\cdot\boldsymbol\sigma$,

$$
\det P=E^2-|\mathbf p|^2,\qquad
B(X(P,0),X(P,0))=3E^2+|\mathbf p|^2 .
$$

The determinant is a Lorentzian quadratic expression on a block. It is a different quadratic expression from the restriction of the recovered eight-dimensional metric. The proof concerns the latter. It leaves routes through the determinant, further matter records, derivatives, broken symmetry or a different extraction open.

**An immediate research question.** Can the same ensemble that fixes $T$ leave enough anisotropy to mark an ordinary time direction? The condition $\sum_iw_i z_i=0$ does not constrain all higher moments. A generic real second moment can have distinguished eigenlines, whereas an isotropic population does not. For example, one distinguished negative real line in the odd four-plane plus the positive traceless three-plane gives signature $(3,1)$. This is a candidate construction offered here, not an identification with P1. It must still reproduce the actual ruler, its vertical directions and a smooth descent. At an eigenvalue crossing it may fail to define a unique line. There is a real tension between using overwhelming isotropy to select the origin and using residual anisotropy to select axes.

**Suggested wording for §8**

> The sample used here consists of lifted probes. Two probes identified at a fixed event can have different likelihoods at another reference. Selecting a reference therefore requires comparisons available before that identification, unless a new sampling model is supplied for the quotient. Even the selected line leaves its full unitary stabilizer. Its invariant four-planes for the cubic pairing are definite. The construction selects an origin for comparisons and leaves the selection of a Lorentzian ruler to additional structure.

*Sources* · R §§2–5, 8, 9 and Appendix B. Compare F §§9, 18.2, 19.2 and 25.5. The original unmarked-cubic obstruction is in Matter-and-Gravity §1. The marked-line proof and folded-density test above extend that discussion.

---

## 4. The Aethic part that should come before the Hilbert space

### 4.1 What the older papers contribute

The 2024 motivation concerned an active arena for interference. The articulated connection with determinate nodes and a Bloch arena belongs to early 2026 in the author's account. The development worth carrying into the argument is the order in which the physical questions are asked.

1. **What is admissible together?** Specify the information state, the permitted refinements and which records can persist jointly. A blank in a description and a claim that alternatives must stay unresolved have different requirements. A label obtained by renaming the target supplies no independent test.
2. **Which alternatives contribute within one term?** For the finite classification theorem with a complete persistent record signature $r$ and its within-class rule, a nonempty claim of maintained nonresolution must satisfy $S=r^{-1}(r(S))$ and $|r(S)|=1$. The statement concerns this type of claim. It does not forbid a set of possible outcomes with several labels.
3. **How are weights assigned?** For a fine recorded endpoint $x$, write $\Phi(C)=\sum_{p\in C}\mathcal K(p)|x(p)\rangle$ and $W_x(C)=|\sum_{p\in C,\ x(p)=x}\mathcal K(p)|^2$. A coarse reported outcome sums the appropriate fine weights. The same covered paths can be combined coherently in one description and separately in another when the records differ.
4. **Which further quantitative assumptions enter?** In the finite-domain paper K1 supplies the kernel weight law and its polarization, K2 the unitary propagation requirement for a closed system, and K3 the frequency calibration. A product structure is additional input for a spin and marker. The cosine results in R §5 isolate part of K1 under stated assumptions. They do not select the action offset, $\hbar$, all route strengths, the empirical calibration or which records persist.

This would make the phrase “active reasoning” do more work in the main text. It also protects the older inference from being recast as an assumption that a Hilbert space with a detector partition is already fundamental.

### 4.2 When the record can actually be a quantum projector

Let $E_j$ be the alternatives with record $j$. Over a specified family of preparations $\mathcal P$, define

$$
H_j=\operatorname{span}\{\Phi(C\cap E_j):C\in\mathcal P\}.
$$

One common family of orthogonal projections with $P_j\Phi(C)=\Phi(C\cap E_j)$ exists exactly when these spans are mutually orthogonal, under the finite disjoint record decomposition. Necessity follows from the orthogonality of the ranges. Sufficiency follows by projecting onto those spans and distributing any unused complement. A restricted state can be normalized only at positive weight.

**Apply it to the paper's favorite quarter turn.** The two events of $z$ and $iz$ have event distance $\pi/2$ and identical spin ray. If each is independently preparable, their nonzero spin-only images cannot serve as distinct orthogonal position registers. A joint marker at $s=0$ separates this pair. For arbitrary pairs, different joint rays may still overlap. There is a difference between reconstructing a table over repeated trials and recording an unknown event on one trial.

The first-order dark-port example already in R §1 gives the companion warning. Equal end vectors at a single setting can hide different routes and different responses under variation. This is also why a source calculation must specify which histories and which variations are retained.

### 4.3 A test for one common Bloch sphere

R §6 measures the orientation of a triple. F §22 supplies the missing preliminary question. Given reciprocal pure-state transition probabilities $F_{ij}$ on one calibration, can all the records be placed on a single Bloch sphere? Form $C_{ij}=2F_{ij}-1$ entrywise. For a complete noiseless table the necessary and sufficient test is

$$
C=C^{\mathsf T},\quad C_{ii}=1,\quad C\succeq0,\quad\operatorname{rank} C\le3 .
$$

Factor $C$ as a Gram matrix of real unit vectors. This gives the projectors up to an overall orthogonal transformation. With three independent anchors of Gram matrix $G$, an additional vector of dot products $c$ must satisfy $c^{\mathsf T}G^{-1}c=1$. With only two independent anchors, points can lie on either side of the anchor plane and relative signs must be consistent around every observed cycle.

For instance, give three additional vectors the same in-plane projection $(\sqrt3/2,0)$ and absolute height $1/2$. A pairwise transition probability $3/4$ demands opposite heights. Each pair can satisfy this separately, but three such opposite-sign requirements around a triangle are impossible. This failure concerns the existence of shared states. A nonzero Berry phase around a valid triangle is a different phenomenon.

*Sources* · F §§22.1–22.5, the finite-domain quantitative paper, the finite record-projector paper, the paper on local tables that fail to glue, and the original “Toward Active Reasoning” passage. The projector paper deserves its own bibliographic entry if this result is included.

## 5. What the joint state can do dynamically

### 5.1 The part of the moving connection missing from Appendix A

R Appendix A contains the relative connection, its uniqueness and the fixed-probe holonomy. The companion note also computed its curvature for simultaneous changes of reference and ray. Complete the negative unit $T$ and positive unit $z$ to a pseudo-orthonormal triple $T,z,w$. Set

$$
p=\langle z,dT\rangle,\quad q=\langle w,dT\rangle,\quad r=\langle w,dz\rangle,\qquad
\mathcal A=\operatorname{Im}(\langle z,dz\rangle+\langle T,dT\rangle).
$$

Here $q$ denotes a one-form only in this subsection. Resolve the two derivatives in the moving frame, with $a_-=-\operatorname{Im}\langle T,dT\rangle$ and $a_+=\operatorname{Im}\langle z,dz\rangle$. Then $dT=i a_-T+zp+wq$ and $dz=T\bar p+i a_+z+wr$. Differentiating gives

$$
\boxed{d\mathcal A=\operatorname{Im}\left(2\bar p\wedge p+\bar q\wedge q+\bar r\wedge r\right).}
$$

The relative coefficients are $2:1:1$. A reference displacement in the chosen complex direction affects both lines. A perpendicular displacement affects one, as does an internal ray displacement. At fixed $T$ one recovers the Hopf curvature. For a fixed null probe $r=-q$ and one recovers four times the reference Kähler form, exactly as used in Appendix A.

The resulting two-form is nondegenerate on the six-dimensional space of pairs of lines. Thus $\mathcal A\wedge(d\mathcal A)^3$ is nonzero on its seven-dimensional unit circle bundle. The unit phase turn is the Reeb vector, the unique field $V$ with $\mathcal A(V)=1$ and $\iota_V d\mathcal A=0$. This gives the clock in R §5 a second geometric characterization. Varying a pure integral of the connection permits only this vertical motion in the absence of further terms. The physical rate and generator of a change of reference still require dynamics.

For the covariantly carried marker of Appendix A, the internal comparison metric at fixed $s$ is

$$
g_{\rm int}=|r|^2+(1-s^2)\mathcal A^2 .
$$

The two component columns have identical derivative norms in the transported frame and opposite imaginary connections. Subtracting the squared joint imaginary overlap gives this expression. A laboratory-fixed marker has a different prescription. This formula connects the paper's transport experiment to its earlier distinguishability metric.

### 5.2 The trial kinetic energy selects different sectors in different regimes

The existing §7 family is

$$
\Psi_s(q)=\sqrt{(1+s)/2}\,qe_1\otimes|+\rangle+
\sqrt{(1-s)/2}\,qe_2\otimes|-\rangle .
$$

F §24 studies sections transforming like the amplitudes $\langle\Psi_s|\xi\rangle$. This choice imposes $f(-q,s)=-f(q,s)$. Take $a=-s\eta$, $D_a=d-ia$ and the positive kinetic quotient

$$
\mathcal K[f]=
\frac{\int g^{ij}\overline{(D_a)_if}(D_a)_jf\,dV_g}
{\int|f|^2dV_g}.
$$

This is a trial spectral problem. The line bundle, connection, inner product and kinetic functional are inputs. The result is valuable because it tests whether the very geometry used to define the family can select its states again.

**Held $s$.** For $-1<s<1$, odd harmonic degree $k$ and circle character $X_3f=-im f$ with $m=-k,-k+2,\ldots,k$, the eigenvalues are

$$
E_{k,m}(s)=k(k+2)-m^2+\frac{(m-s)^2}{1-s^2},
\qquad\text{multiplicity }k+1\text{ per allowed }m .
$$

The horizontal part subtracts $m^2$ from the round spectrum. The vertical derivative shifts $m$ by $s$ and the inverse vertical metric divides by $1-s^2$. The lowest modes have $k=1$, with $m=+1$ for $s>0$ and $m=-1$ for $s<0$. They tie at $s=0$. The splitting of the two doublets is $4|s|/(1-s^2)$. It need not equal the gap to the closest excitation. Setting $a=0$ while keeping the squashed metric makes the answer even in $m$. The connection is essential to the preference.

**Mobile $s$.** Include $ds^2/[4(1-s^2)]$ in the state metric. The angular fiber has squared length coefficient $1-s^2$, so the two volume factors cancel and the normalized measure is $d\mu=(ds/2)d\nu(q)$ with $\nu$ normalized Haar measure. Smooth finite-energy behavior at the collapsed ends gives the radial equation

$$
-4[(1-s^2)R']'+E_{k,m}(s)R=ER .
$$

Removing the factors $(1-s)^{|m-1|/4}(1+s)^{|m+1|/4}$ gives the Jacobi polynomial problem. With radial degree $j\ge0$ the spectrum is

$$
E_{k,m,j}=k(k+2)-m^2+(|m|+2j)(|m|+2j+2)-1 .
$$

The minimum is $4$ with four modes, the four components of the bra $\langle\Psi_s|$. The next value is $16$. The symmetric mobile model retains both sectors. This is a concrete example of why a property selected by a held localization need not survive when the localization itself is varied. Giving this energy a physical timescale remains open.

### 5.3 The finite propagator and the part lost in the lowest modes

The tetrahedral resolution in R §6 already covers a qubit. The full joint family has its own identity,

$$
4\int|\Psi_s(q)\rangle\langle\Psi_s(q)|\,d\mu=I_4.
$$

Average over $q=I,i\sigma_1,i\sigma_2,i\sigma_3$ and $s=\pm s_0$ with equal weights. The four rotations kill traceless Pauli components and the two settings balance the column weights. Thus each of the eight rank-one terms has coefficient $1/2$ in the resolution of $I_4$. Inserting these sums between exact propagators gives an exact finite path expansion. Quadrature labels are not eight mutually exclusive microscopic records. A propagator still has to be supplied.

Let $P_0$ project onto the four ground modes and $Z$ act by the two signs on the doublets. The conditional densities of $s$ are $(1\pm s)/2$ relative to $ds$. Direct integration yields

$$
P_0sP_0=Z/3,\qquad P_0s^2P_0=I_4/3,\qquad
P_0s(1-P_0)sP_0=2I_4/9 .
$$

The last term measures how much of a normalized ground state leaves the ground sector after multiplication by $s$. This is an exact distinction between reducing an operator before or after squaring it. The $2/9$ is a squared transition amplitude in this measure. Identifying it with a proposed lepton angle in radians would require a separate mechanism.

### 5.4 The sign of the spinor on the gravitational quotient

R §9 mentions the two spin structures. State a consequence. In a common left-invariant trivialization, $\psi(-q)=\epsilon\psi(q)$ with $\epsilon=\pm1$. Switching to the other invariant spin frame multiplies coefficients by $q$ or $q^{-1}$ and reverses the recorded sign for the same spin structure. A constant scalar mass term connecting two columns needs equal signs **in the same trivialization**. Opposite signs need a compensating odd coefficient or a different bundle map.

For the round spatial quotient, in the archive's orientation convention the retained signed Dirac spectrum is

$$
\lambda_n=\epsilon(-1)^n(n+3/2)/\ell,\qquad
d_n=(n+1)(n+2),\quad n=0,1,\ldots .
$$

The squares agree but the signed spectra differ. On the cover the left and right invariant frame descriptions require opposite axial connection shifts of magnitude $3/(2\ell)$ to recover the Levi-Civita result. This geometric inverse length differs from the freely chosen Dirac mass in R §9 and from the pole strength sourcing a gravitational solution.

A useful caution about Law I(b) follows from the archive's free conformal scalar check. The cover frequencies are $n/\ell$ with multiplicities $n^2$. Zeta regularization gives $1/(240\ell)$ for the full zero-point sum. Keeping odd or even $n$ gives $-7/(240\ell)$ or $1/(30\ell)$ respectively, by splitting $\sum n^3$. These sum to the cover value. Neither is half. A global mode selection is a different operation from integrating a duplicated local density. Treat this as a specific spectral prescription, with renormalization and physical field content to be specified.

*Sources* · Active-Space-Spin-and-Scrubbing §§1–2 and 6, F §§8g–8i, 19.3, 20.3–20.5 and 24, Spin-Selection and Lane-Descent.

---

## 6. The collective calculation most relevant to the blizzard analogy

### 6.1 One set of phases must work for the whole experiment

In a trial coherent recombination with matched input and output amplitudes $\sqrt{w_i}$, positive weights summing to one, normalized qubit records $z_i$ and one adjustable phase $b_i$ per alternative, put

$$
I_*=\max_b\left\|\sum_i w_i e^{-ib_i} z_i\right\|^2,\qquad
U=\sum_{ij}w_iw_j|z_i^\dagger z_j|,\qquad
\Delta_{\rm phase}=U-I_*.
$$

$U$ allows each pair its own best phase. $I_*$ uses a single assignment that must work everywhere. The difference is the minimum of the following expression over phases, omitting pairs with zero overlap.

$$
2\sum_{i<j}w_iw_j|G_{ij}|
\left[1-\cos(\arg G_{ij}-b_j+b_i)\right],\qquad G_{ij}=z_i^\dagger z_j .
$$

For a complete qubit comparison, zero loss is equivalent to all Bloch vectors lying on a closed semicircle of one great circle. To see necessity, rephase to make every overlap nonnegative real. If the records span two complex dimensions, Gram–Schmidt on an independent pair puts all vectors in a common real plane, where their angular spread is at most $\pi/2$. The Bloch map doubles that spread. Half-angle lifts give the converse. A single common ray is immediate.

**The smallest striking example.** Three equatorial records $z_j=(1,e^{2\pi ij/3})/\sqrt2$ with equal weights have $G_{01}G_{12}G_{20}=-1/8$. The best pairwise bound is $2/3$ and the simultaneous maximum is $1/2$. Indeed their average spin density is $I/2$, so Cauchy–Schwarz bounds the optimized norm squared by $1/2$, attained at equal phases. The missing $1/6$ arises entirely from the loop. All three rays have a common real description after a rotation, yet they cannot be made simultaneously constructive.

This problem uses phases that can be adjusted in an experiment. Aethic agreement is defined by admissible records. One must specify which phases and which outputs the information state permits before using this cost.

### 6.2 How that experiment recovers a flattening functional

Let $z_i=(1,\epsilon\zeta_i)/\sqrt{1+\epsilon^2|\zeta_i|^2}$, $\zeta_i=x_i+iy_i$, with bounded fixed inputs and small $\epsilon$. The pair phases start at $\epsilon^2\operatorname{Im}(\bar\zeta_i\zeta_j)$. The leading phase loss is a least-squares problem in edge differences. With $\mu=\sum w_i\zeta_i$, its optimum has $b_i-\bar b=\epsilon^2\operatorname{Im}(\bar\mu\zeta_i)+O(\epsilon^4)$. The leftover edge area is the imaginary product of the centered vectors. If $\Sigma$ is the weighted real covariance of $(x,y)$, the squared-minor identity gives

$$
\boxed{\Delta_{\rm phase}
 =\epsilon^4\det\Sigma+O(\epsilon^6)
 =4\epsilon^4\sum_{i<j<k} w_iw_jw_k\,\mathcal S_{ijk}^2+O(\epsilon^6).}
$$

Here $\mathcal S_{ijk}$ is the signed Euclidean triangle area in the unscaled chart. The same $\det\Sigma$ is exact for the earlier quadratic shear cost with straight comparisons and complete product weighting. The compact spin phase and unbounded shear differ beyond the small-patch limit.

Two freely adjusted locations make no triangle. Three can. If the complex positions may vary at fixed positive total spread and collinearity is allowed, the lowest determinant occurs on one affine real line. With no spread constraint collapse is possible. With fixed positions one only evaluates the mismatch. **The calculation can favor a common real direction in one complex variable.** It does not create a common real form of every active variable or select an absolute orientation.

### 6.3 Three different notions of a common background

- **Centering.** The logarithmic cost in R §8 chooses the negative line of a reference from weighted null probes.
- **Reality.** In the old complex event model take bilinearly normalized columns $Z=(\sqrt{w_i}z_i)_i$ spanning $\mathbb C^4$, and $M=ZZ^\dagger$. A trial fit of the squared imaginary components gives the unique positive solution of $C\bar M C=M$, with $C\bar C=I$. The antilinear map $z\mapsto C\bar z$ defines a fitted conjugation. This uses different data from the three-dimensional Hermitian model. A transport rule must carry the real forms consistently around loops.
- **Physical inertia.** A projective best-match trial on moving unit records $n_i$ minimizes $\sum_i w_i\|\dot n_i-\Omega n_i\|^2$ over antisymmetric $\Omega$. With $C_0=\sum_iw_i n_i n_i^T$ the equation is $\Omega C_0+C_0\Omega=\sum_iw_i(\dot n_i n_i^T-n_i\dot n_i^T)$. Unconstrained rotations remain when the sample spans too little. This describes how a motion can be defined relative to the surrounding matter, given participating records and weights.

The author's stronger proposal places the relevant Machian background within one's own galaxy. It deserves its own test. A fit of axes does not fix the strength of frame dragging, the scale $\ell$ or $G_N$. The older mass and shell weightings give different radial scalings. The galaxy-local model needs a physical participation rule. It should not inherit distant masses from a different interpretation merely to reproduce a normalization.

There is a fourth, related trial in F §25.5. Reversing the negative line produces a positive norm $H_T=J+2JTT^\dagger J$. For positive input representatives $v_i$ the cost $\sum_iw_i|T^\dagger Jv_i|^2$ can run away for one comparison family and have a finite minimum for two complementary families. Its data and objective differ from the likelihood in R §8. The half-weight theorem belongs specifically to the logarithmic null-line problem.

*Sources* · F §§14–15, 18.6, 25.1–25.5, Common-Reality §§2–6, Collective-Interference and Many-Centrades. The archiving of a galaxy-local hypothesis does not certify a galaxy model.

---

<a id="rendering"></a>

## 7. How the ordinary rendering can carry Law I without erasing ortho

### 7.1 What survives and what changes

A rendering fixes which comparisons supply rods, clocks, events and a metric for one jointly admissible experiment. The data that enter the construction can be richer than those needed to label its outcome. In the P1 example of §2, $\alpha_0$ and $\eta_0$ are held fixed through a given spacetime. Changing them changes that spacetime's measured metric. They have ceased to be freely traversable coordinates in this description, yet the description still depends on them. That is a particularly clear instance of the intended meaning of rendering.

Distinguish three steps in the author's proposal.

1. **Opening.** Conjoin admissibility and agreement constraints on relations between centrades. Neither a common real slice nor a universal ordinary–ortho pairing has been selected. An eight-dimensional spotlight already includes a localized body and the blow-up that supplies its effective inertial background.
2. **Available modes.** The two P1 references are modes within the same spotlight. A change of localization can change the transport used to compare its ordinary and complementary directions with another centrade's. Going around a loop can change that comparison. Whether such a loop is measurable requires specified records.
3. **Stationary selection.** A compromise among transported records may make one real form, a choice of plane and a set of mode weights stable together. A single unmarked spotlight is deliberately insufficient to select the ordinary background. A stable fit for one of these items need not select the others. A fluctuation law around a stationary point requires a measure as well.

R1403 exhibits a sphere of lifts and projections of it inside one local algebra. Its sign quotient has three real dimensions. The sphere's two-dimensional spin quotient is a second reading of those lifts. **Neither statement deletes the complementary row of P1.** The working hypothesis is that an admissible identification relates these descriptions. The correspondence of complete fields is unfinished.

There is an explicit check. In the antidiagonal convention of Lane-Descent §2 let $A_0=\mathrm{diag}(1,-2,1)$, $M_0=E_{13}+E_{31}$, $U=E_{12}+E_{23}$ and $V=U^T$. With $S=(U+V)/\sqrt2$ and $T=(U-V)/\sqrt2$, the old plane has basis $A_0,M_0,S,T$. The block

$$
x=\begin{pmatrix}a+ib&m_0+d\\m_0-d&a-ib\end{pmatrix},
\qquad \det x=a^2+b^2+d^2-m_0^2
$$

on axes 1 and 3 can be lifted to a traceless matrix by filling the middle entry with $-2a$. Its direct orthogonal projection into the old plane retains only $a A_0+m_0 M_0$, of squared size $3a^2+m_0^2$. Two components were in the old complementary directions. A different calibration works at one point,

$$
j(x)=aA_0/\sqrt3+bM_0+dS+m_0T,\qquad B(j(x),j(x))=\det x .
$$

This map intertwines the sign. It needs a reason to be selected and a transport law on overlaps. The calculation rules out identifying the new block with the old spacetime by just dropping its ortho entries. It also shows why giving the ortho data an active role can help.

### 7.2 The action and where to vary it

For one admissible cluster, collect fields, material comparisons and selection variables as $F$. Let $\mathcal E(F)=(\mathcal B_F,g_F)$ be the full extraction, including the steps in §2. Compare nearby regular realizations using specified maps to one abstract base and specify how boundaries move. A trial functional, in units $c=1$, is

$$
S[F]=S_{\rm up}[F]+\frac{1}{16\pi G_N}
 \int_{\mathcal B_F}(\mathring R[g_F]-2\Lambda)\,dV_{g_F},
\qquad S_{\rm up}=S_{\rm material}+S_{\rm selection}.
$$

This permits matter to depend on all the cubic orientations. For instance a finite contribution is $\tfrac12\sum_i k_i(D(v_i)-r_i)^2$ for transported comparison vectors $v_i$, recorded values $r_i$ and positive stiffnesses $k_i$. It becomes a covariant field theory only after the integration measure, transport and field variations have been specified. For varying gravitational fields use suitable boundary terms or compactly supported variations.

Two precise ways of making the variational statement are useful.

* In a formulation with an independent inverse metric, constrain it to equal the extracted inverse metric with a symmetric tensor density multiplier. Vary the metric, multiplier and upstream fields. The multiplier is a reaction to the constraint. Calling it new matter without solving the upstream variation can hide a missing source equation.
* In the eliminated formulation let $J$ be the derivative of the inverse-metric extraction. At stationarity the upstream first variation vanishes on $\ker J$. If every test variation $\delta g^{ab}$ has a lift $K\delta g$ with $JK=I$, define

$$
\delta S_{\rm up}[K\delta g]=-\tfrac12\int_{\mathcal B}
 T^{\rm eff}_{ab}\delta g^{ab}\,dV_g.
$$

Two lifts differ by a kernel variation, so this answer is independent of the lift. Varying the full action gives

$$
\boxed{\mathring G_{ab}[g]+\Lambda g_{ab}=8\pi G_N T^{\rm eff}_{ab}
\quad\text{on }\mathcal B .}
$$

Here the curvature is four-dimensional. For an isometric covering $\pi$ the pullback of this Einstein tensor equals the Einstein tensor of $\pi^*g$ locally. Conversely an invariant equality upstairs on the representation cover is an equality downstairs by surjectivity and local invertibility. This argument applies to the last discrete step. It cannot be applied to the dimension-changing conditioning of the eight-dimensional metric.

If the image of $J$ is too small, the residual equation is tested only against $\mathrm{im}\,J$. Varying only the radial profile or only $\ell$ can miss field equations, including the lapse equation. A multiplier formulation can display the missing reaction but does not prove it vanishes. Diffeomorphism invariance of the full construction with its other equations imposed must account for $\nabla^aT^{\rm eff}_{ab}=0$. If selection is prescribed externally, exchange of stress with that external sector must be treated explicitly.

For a tilt $A$ from the marked plane into its orthogonal complement, write $h_v=P_{\rm g}L(v)$ and $n_v=(1-P_{\rm g})L(v)$. At fixed coframe the extracted bilinear has response

$$
\delta H(v,w)=B(Ah_v,n_w)+B(Ah_w,n_v).
$$

If the records already lie in the plane there is no first-order gravitational signal of this tilt through $H$. A second variation can still matter. After removing gauge directions, an isolated nonsingular stationary selection $s$ gives the relaxed Hessian $S_{gg}-S_{gs}S_{ss}^{-1}S_{sg}$. For a positive selection Hessian the correction is negative semidefinite. Competing options can therefore alter susceptibility without an averaging of metrics. Distinct agreeing clusters keep their own conditional geometries. At a singular Hessian, crossing of minima or change of quotient topology this local argument stops.

### 7.3 How cubic matter can measure a metric variation

For an invertible real coframe $L$ write $\mathbb G(v,v)=\tfrac12\mathrm{tr}\,L(v)^2$ and $D(v)=\tfrac13\mathrm{tr}\,L(v)^3$. At one background $L_0$, fix probes such that $X=L_0(v)$, $X^3=0$, $X^2\ne0$, and $L_0(n)=X^2$. Hold the probes fixed during the variation. Since $(X+X^2)^2=X^2$,

$$
\boxed{\dot D(v+n)-\dot D(v)=\mathrm{tr}(X^2\dot L(n))
=\dot{\mathbb G}(n,n).}
$$

The archive exhibits ten independent responses of this kind for a specified common metric lift, alongside twenty orientation responses in a rank-thirty calculation. It separately tests what happens if other metric components are left free. These are differential measurements at an eligible background. They do not establish a global inverse for $J$, or that a microscopic apparatus supplies those probes. They explain how a material action using the cubic can contribute to a metric source even when one never first wrote the material cost on an ordinary spacetime.

### 7.4 What is already known of the field equations on P1

On the regular paired exterior of Mass-Descent §§2–3, use dimensionless coordinates with $\ell=G_N=1$, $x=\sin\chi$, $S=x^2+a_*^2\cos^2\theta$, $W=q_e^2\cos2\chi+w$, $f=1+W/S$, and the two orthogonal rank-two blocks $g_\parallel,g_\perp$ of that metric. Put $\xi=\partial_t$. Define

$$
b[W]=\frac{\cos 2\chi\,W-\frac12\sin2\chi\, W'}{S^2},
\qquad c[W]=-\frac{W''+4W}{2S}-b[W].
$$

The computed Ricci tensor is $2\xi^\flat\otimes\xi^\flat+2fg+c[W]g_\parallel+b[W]g_\perp$. Taking its trace and subtracting half the trace times $g$ gives **all components**, not just the scalar equation. At $\Lambda=1$ they have the following source.

$$
\begin{aligned}
8\pi T^{\rm EM}&=\frac{q_e^2}{S^2}(g_\perp-g_\parallel),\\
8\pi T^{\rm mat}&=2\xi^\flat\otimes\xi^\flat+(1-f)g
-b[w]g_\parallel-c[w]g_\perp .
\end{aligned}
$$

The aligned source-free Maxwell equations hold locally off the sources in this family. The metric and these stresses descend for the even paired profile. The electromagnetic field strength itself changes sign under the indicated partner map. A sign-twisted gauge sector or other consistent gluing is needed. A charged Dirac field cannot just be given a sign and assumed to solve that transition problem.

The archive's inverse construction gives a local covariant material action by prescribing the required response functions in material coordinates before varying. It establishes local realizability. Obtaining those functions from independent microscopic matter would be substantially stronger. The old medium with $b[w]=c[w]=0$ cannot carry the required smooth massive even response. No result here establishes a globally regular source interior, a maximal extended quotient, or a universal interacting Einstein–Dirac–Maxwell solution.

*Sources* · Foundations-P1 §3, Lane-Descent §§1–3, Matter-and-Gravity §§1–8 and 11, Shared-Plane, Projective-Sources, Mass-Descent §§2–5, F §§9–13 and 19, Active-Reasoning §12.

---

<a id="lanes"></a>

## 8. Further derivations from the two lanes

The following calculations extend the archive for this review. They fix a calibration and test what remains true when the gravitational metric changes. The deformed frames below are a choice. The algebra has yet to select how to transport a spin comparison into a field with a centrade.

### 8.1 The gravitational density and the interference connection on the round quotient

Use the convention in §1. On the oriented round spatial section,

$$
a_{\rm B}\wedge da_{\rm B}
=2\vartheta^1\wedge\vartheta^2\wedge\vartheta^3
=\frac{2}{\ell^3}\,dV_3 .
$$

Hence the entire curvature density of this static cylinder can be written

$$
\boxed{\mathring R\,dV_4
=3\ell\,dt\wedge a_{\rm B}\wedge da_{\rm B}.}
$$

The integral of $a_{\rm B}\wedge da_{\rm B}$ is $4\pi^2$ on $S^3$ and $2\pi^2$ on $\mathbb{RP}^3$. This is an especially short bridge back to the motivating question. A loop samples the connection. The exterior product of the same form with its curvature measures the three-dimensional volume in this calibration. The round Einstein–Hilbert curvature integral is proportional to that volume.

Two cautions matter. The formula is on the total space of lifts or its sign quotient. A three-form cannot live nontrivially on the two-dimensional Bloch base. And $a_{\rm B}$ here is the canonical form on that total space with a calibrated frame. Adding an exact form changes the density by an exact form, so a local equality of representatives needs the chosen calibration. The integral on a closed section is insensitive to a globally defined exact change. This is a contact-volume identity on a family of round geometries. Varying it as a free three-dimensional gauge action would give a different theory.

### 8.2 A centrade in the neutral, nonrotating exterior

Set $s=\sin\chi$, $c=\cos\chi$, and let $n$ be a unit three-vector. Here $s$ is a trigonometric abbreviation, unrelated to marker coherence. With physical time $t$ the metric is

$$
ds^2=-N^2dt^2+\ell^2(N^{-2}d\chi^2+s^2d\Omega^2),\qquad
N^2=f=1+\frac{w}{s^2}.
$$

For analytic P1, $w=-2\mu s\cos2\chi$. Work on a static patch $N>0$ away from the poles. Consider the two orthonormal coframes with $\epsilon=\pm1$,

$$
e^0=Ndt,\qquad
\frac{\mathbf e_\epsilon}{\ell}=
\frac{n}{N}\,d\chi+sc\,dn+\epsilon s^2 n\times dn .
$$

They rescale only the radial part of the round spatial lanes. Their square follows from $n\cdot dn=0$ and $|n\times dn|^2=|dn|^2$. Under $(\chi,n)\mapsto(\pi-\chi,-n)$ every term is unchanged for even $f$. Both choices therefore define frames on the regular projective exterior. They need not be invariant group frames of the deformed metric.

Declare each displayed frame parallel in its own flat metric connection. In this frame $\Theta_\epsilon^a=de_\epsilon^a$. Primes below are $\chi$ derivatives. Direct contraction gives, for **both** signs,

$$
\begin{aligned}
v&=\left[-\frac{N'}{N}+2(N^{-1}-1)\cot\chi\right]d\chi,\\
\ell^2\mathbb T_\epsilon
&=-2\left[(N-1)^2\cot^2\chi
+2(N-1)N'\cot\chi+2N+1\right],\\
\ell^2\mathring R
&=-\ell^2\mathbb T_\epsilon+
\frac{2}{s^2}\frac{d}{d\chi}\left(s^2 f v_\chi\right)
=6f-\frac{w''+4w}{s^2}.
\end{aligned}
$$

For a short derivation rotate the axes at the evaluation point so $n=e_3$ in the internal basis. In an orthonormal frame the nonzero independent torsion components, multiplied by $\ell$, are
$T^0{}_{30}\ell=N'$,
$T^1{}_{31}\ell=T^2{}_{32}\ell=(N-1)\cot\chi$,
$T^1{}_{23}\ell=T^2{}_{31}\ell=\epsilon(1+N)$ and
$T^3{}_{12}\ell=2\epsilon$.
Insert these in §1.3. Both signs give the same quadratic scalar. The volume is $\ell^3 s^2\,dt\,d\chi\,d\Omega$, since the lapse cancels the radial stretching. That gives the derivative in the last line. Expanding $w=s^2(f-1)$ yields the Ricci trace obtained independently from the P1 tensor.

**What changed?** The equality of the two torsion scalars survives this radial deformation, but the divergence is generally nonzero. On a shell it gives a flux of $s^2 f v_\chi$ at the ends, with the appropriate area and scale. The equatorial flux vanishes for a smooth even profile. Poles, excised cores and horizons require their own analysis. On overlapping charts retain the inertial connection when changing the tetrad gauge. This result is for the specified pair, not an equality of torsion scalars in all gauges with the connection set to zero after each transformation.

### 8.3 A test that distinguishes two meanings of spin transport

Hold the old group lift $q=cI+i s\,n\cdot\sigma$ fixed as the spin comparison. Its Berry curvature is still the one computed from $q$. But $\mathbf e_+/\ell$ now differs from the old $\boldsymbol\vartheta$ by $(N^{-1}-1)n\,d\chi$. Differentiating gives

$$
\boxed{F_{\rm B}=-\Theta_+^3/\ell+
(N^{-1}-1)\,dn^3\wedge d\chi .}
$$

For a comparison confined to a sphere of fixed $\chi$ the correction pulls back to zero. A small mixed radial and angular loop can measure the distinction *in the model*. The vanishing for angular loops follows from the form of the correction, without a weak-field expansion. A physically specified spin experiment would have to tell us which connection is actually transported. The rescaled form $-e_+^3/\ell$ is not automatically a normalized connection on the original Hopf fibers.

There is also a useful identity for the part that is odd under exchanging these coframes,

$$
\sum_{i=1}^3 e_\epsilon^i\wedge de_\epsilon^i
=\frac{\epsilon(4+2N)}{\ell}\,dV_h,
$$

where $dV_h$ is the spatial volume. For the spatial Levi-Civita operator $D_h=-i\sigma^i\nabla_i$ its scalar connection contribution in this spin frame is one quarter of the displayed coefficient. This follows by using Cartan's torsion-free equation with $\omega_{ab}=\langle E_a,\nabla E_b\rangle$ and the identity term $i\epsilon^{iab}I$ in $\sigma^i\sigma^a\sigma^b$. There are also the derivative and frame-divergence terms. The scalar piece tends to $\epsilon\,3/(2\ell)$ on the round section. It depends on the frame. It is neither a new particle mass nor a separately observable splitting between two species.

This calculation locates three different readings of the lane. Its selected component controls a phase in the round calibration. Its handed part appears in the spin connection. Its quadratic contraction, with the divergence, gives the curvature in the Einstein action. The last two readings can behave differently under lane exchange. In particular lane exchange within this one metric is distinct from the ordinary–ortho change of rendering in Law I(c).

---

<a id="dirac"></a>

## 9. A Dirac source on the actual gravity base

### 9.1 What follows from the cubic and what has to be supplied

R §9 exhibits the Weyl symbol. To turn a symbol into a particle theory requires a soldering of momentum to a physical cotangent frame, a time direction, a spin structure and a dynamical law. For the particular complex-linear Dirac completion in R, supply a second chirality and a real gap $m_{\rm D}$. The coframe of a chosen spacetime tells that particle how to propagate. Nothing in the block identity equates the gap with the centrade's gravitational pole strength.

For this subsection take $\hbar=c=1$ and use the particle convention $(+---)$ of R §10. Use the usual Hermitian symmetrized action for a neutral spinor with the Levi-Civita spin connection,

$$
S_{\rm D}=\int dV_g\left[
\tfrac i2\bar\Psi\gamma^a\overleftrightarrow{\nabla}_a\Psi
-m_{\rm D}\bar\Psi\Psi\right].
$$

Variation gives $(i\gamma^a\nabla_a-m_{\rm D})\Psi=0$. On shell, with the consistent physical sign convention, the symmetric stress and its trace are

$$
T^{\rm D}_{ab}=\tfrac i4
\bar\Psi(\gamma_a\overleftrightarrow{\nabla}_b+
\gamma_b\overleftrightarrow{\nabla}_a)\Psi,\qquad
T^a{}_a=m_{\rm D}\bar\Psi\Psi=-2m_{\rm D}B(O_l,O_r).
$$

Use the sign of the stress variation appropriate to the chosen signature and matter action. In §§7–8 and the Einstein equations below we use the gravitational convention $(-+++)$, keep the same measured energy, pressure and contravariant spatial flux, and the trace there is $-\rho+\sum_i p_i$. Quantized fields on a curved background require an actual state and renormalized stress. Replacing the Levi-Civita derivative by the derivative of a parallel lane without the compensating contortion changes the dynamics. Giving torsion independent field equations would change the theory again.

In a common lifted spin frame the deck sign multiplies both $\Psi$ and $\nabla\Psi$. It therefore cancels in the stress, current and scalar pairing. The condition is an equivariant spin lift compatible with the connection. A row exchange, a reversal of time and a flip of electric charge are different operations. None follows from that cancellation.

### 9.2 An exact spin-dependent stress that survives the sign quotient

**New worked example.** Take the round static base $\mathbb R\times\mathbb{RP}^3$. Use a lowest spatial Killing spinor of unit pointwise norm with

$$
\nabla_{\hat a}\xi=i(k/3)\sigma_a\xi,\qquad
D_h\xi=k\xi,\qquad k=\pm\frac{3}{2\ell}.
$$

A choice of spin structure selects the sign at the lowest magnitude in the convention of §5.4. Work in the Dirac basis with
$\gamma^0=\mathrm{diag}(I,-I)$ and spatial off-diagonal blocks $\sigma_a,-\sigma_a$. Define
$E=\sqrt{m_{\rm D}^2+k^2}$,
$A=\sqrt{(E+m_{\rm D})/(2E)}$,
$B_0=k/(2EA)$, and let $\nu$ be the constant number density of this mode. Then

$$
\Psi=e^{-iEt}\sqrt\nu\binom{A\xi}{B_0\xi},\qquad
u^a=\xi^\dagger\sigma_a\xi.
$$

The Hamiltonian acting on the two real coefficients is the matrix with diagonal $m_{\rm D},-m_{\rm D}$ and off-diagonal $k$. The eigenvalue is $E$. Since $A^2+B_0^2=1$ and $2AB_0=k/E$, direct substitution gives the physical orthonormal components

$$
\boxed{\rho=\nu E,\qquad T^{\hat0\hat a}=
\frac{2\nu k}{3}\,u^a,\qquad
T^{\hat a\hat b}=\frac{\nu k^2}{3E}\,\delta^{ab}.}
$$

For the flux, the spatial derivative on the spinor gives $\nu k u^a/6$ and the time derivative multiplying the spatial current gives $\nu k u^a/2$. The anticommutator of the Pauli matrices gives the isotropic pressure. The particle-convention trace is $\nu m_{\rm D}^2/E$. Although $\xi$ may pick up a sign, the vector field $u$ is well-defined on the quotient. A change of spin frame rotates its components and the basis together.

This goes beyond the flat single-momentum example in R. A single lowest mode on the round quotient has a **nonzero momentum current** even with spatially uniform density. Its magnitude is $\nu/\ell$. Its orientation reverses with the preparation. Such a mode alone is incompatible with the zero mixed Einstein tensor of the assumed static, unshifted cylinder. A compensating source or a geometry that responds to the current is required. Comparing orientations presupposes a relational reference against which they differ.

### 9.3 Two polarizations give a complete round Einstein–Dirac benchmark

Use two orthogonal solutions in the same lowest multiplet with equal density. The second spatial spinor can be $i\sigma_2\bar\xi$ in this convention. It satisfies the same Killing equation and its vector is $-u$. Add stresses of two independent occupied modes or two classical fields. A coherent sum of their amplitudes in a single field would entail extra cross terms. The pair gives

$$
\rho_{\rm pair}=2\nu E,\qquad
p_{\rm pair}=2\nu k^2/(3E),\qquad
T^{\hat0\hat a}_{\rm pair}=0 .
$$

In the gravitational convention the complete static cylinder equations now reduce by symmetry to

$$
3/\ell^2-\Lambda=8\pi G_N\rho_{\rm pair},\qquad
\Lambda-1/\ell^2=8\pi G_Np_{\rm pair}.
$$

The mixed and spatial off-diagonal components vanish on both sides. Thus choosing
$4\pi G_N(\rho_{\rm pair}+p_{\rm pair})=1/\ell^2$
and $\Lambda=1/\ell^2+8\pi G_Np_{\rm pair}$ gives an exact classical solution on the projective cylinder with the specified matter and parameters. If normalizing one particle per mode on the spatial base, $\nu=1/(\pi^2\ell^3)$, so these become constraints on the parameters. No vacuum term has been computed here. Positive pressure forces a positive $\Lambda$ in this two-field benchmark unless another medium is added.

This is a useful calibration for the author's question. Spin information can survive to a possible gravitational current and still disappear from the combined stress. The sign quotient removes neither contribution by itself. This illustrative solution has no distinguished central pole. It does not derive a preferred scale, stable staticity, or the active-space material action.


### 9.4 What a central field does to the lowest Dirac mode

Use the static neutral metric and the actual deformed lanes of §8.2. In a time-independent tetrad with zero shift the symmetric Hamiltonian on the spatial volume measure has the form

$$
H=\begin{pmatrix}m_{\rm D}N&K\\K&-m_{\rm D}N\end{pmatrix},
\qquad K=N^{1/2}D_hN^{1/2}=\tfrac12\{N,D_h\}.
$$

The derivative of the lapse in this expression is essential. In the chosen lane consider a two-component field

$$
\Phi=(F(\chi)I+iG(\chi)\,n\cdot\sigma)\xi_0,
$$

with $\xi_0$ a constant spinor in the lane frame. Each of the upper and lower Dirac components can have its own pair of scalar functions. This subspace closes under $K$. Define $C=\cot\chi$ and $\partial=\partial_\chi$. In the coefficient basis $(F,G)$ the operator is

$$
\boxed{\ell K=
\begin{pmatrix}
\epsilon N(1+N/2)&N^2\partial+N[(N+1)C+N'/2]\\
-N^2\partial-N[(N-1)C+N'/2]&\epsilon N(-1+N/2)
\end{pmatrix}.}
$$

Here $\epsilon$ labels the coframe of §8.2. To derive it, use the spatial dual frame $E_i$ and write
$D_h=-i\sum_i\sigma_i(E_i+\tfrac12{\rm div}_h E_i)+\epsilon(1+N/2)/\ell$.
The radial and angular identities are

$$
\ell E_i\chi=N n_i,\quad
\ell\,{\rm div}_h E_i=2(N-1)C n_i,\quad
\ell\sum_i\sigma_i E_i(n\cdot\sigma)=2C I-2i\epsilon n\cdot\sigma .
$$

Insert $\Phi$, use $(n\cdot\sigma)^2=I$, then apply the two factors of $\sqrt N$. The two off-diagonal entries are formal adjoints in the radial weight $s^2/N$ with boundary flux controlled. This derivation uses the ordinary compatible spin connection, not a new microscopic torsion force.

**What the quotient retains.** With deck sign $\delta$ in this common lane, the required matching is

$$
F(\pi-\chi)=\delta F(\chi),\qquad G(\pi-\chi)=-\delta G(\chi).
$$

$N$ is even, while $C$ and $N'$ are odd. The differential operator sends each such pair to a pair of the same prescribed parities. The second angular channel can therefore enter the dynamics without breaking Law I(a). For $\delta=+1$ the smooth equatorial conditions include $F'=0,\ G=0$ there. For $\delta=-1$ they include $F=0,\ G'=0$. Switching lane descriptions also changes the spin-frame transition as in §5.4.

**Why the second channel matters.** Try keeping $G=0$ for both upper and lower components of a stationary state of energy $\omega$. At every radius of nonzero support the remaining two algebraic equations require

$$
\omega^2=N^2\left[m_{\rm D}^2+(1+N/2)^2/\ell^2\right].
$$

The right side is strictly increasing in positive $N$. The old pure constant-spinor angular form therefore cannot remain a stationary mode on an interval with nonconstant lapse. Within this sector a centrade forces a second angular component. This result concerns a choice of frame and subspace. It does not create a second particle, imply a level splitting, or give a normalizable bound state without inner conditions. No horizon boundary condition has been imposed.

### 9.5 A stronger source test than matching the trace

In the neutral analytic P1 exterior at $\Lambda=1/\ell^2$, write $x=\sin\chi$ and $w=-2\mu x\cos2\chi$ with $\mu>0$. The material correction in §7.4 has energy density in the static orthonormal frame

$$
8\pi G_N\ell^2\,\rho_{\rm extra}=b[w]
=\mu(4x-6/x)<0,\qquad 0<x\le1 .
$$

Thus the **extra response alone** is negative throughout its static domain. Including the old medium gives

$$
8\pi G_N\ell^2\,\rho_{\rm mat}=3f-1+b[w]
=2+16\mu x-12\mu/x .
$$

At a lapse root $x_h<1/\sqrt2$ substitute $\mu=x_h/[2(1-2x_h^2)]$. The limit from the static region is $-4(1-x_h^2)/(1-2x_h^2)<0$. The argument uses an open static neighborhood of the root. A static observer on the horizon itself is not required.

For a free neutral classical mode $e^{-i\omega t}\Psi(\mathbf x)$ in the same static frame the symmetric stress gives
$\rho_{\rm D}=(\omega/N)\Psi^\dagger\Psi$. The time component of the static spin connection is a boost and cancels from this component by the Clifford anticommutator. A sum of positive-frequency occupied-mode stresses therefore cannot by itself produce the correction, or even the entire required medium near that root. This is more restrictive here than a general comment about energy conditions for spinors.

A particle **propagating in** the geometry and matter **supporting** that geometry answer different questions. This test leaves room for additional collective stress, altered radial profiles, interactions or a specified quantum stress. None is justified just by naming it. A proposed replacement should compute its full response before comparing all tensor components and the mass integral of §2.3.

### 9.6 How interference reaches such a source

Let $\Psi_i$ be solutions in a common bundle of one agreeing cluster and let $C_{ij}$ be its retained comparison coefficients at the readout. In the simplest pure comparison they are $\bar c_i c_j$. A record sector can also supply a Gram factor $\langle r_i|r_j\rangle$. With a fixed positive normalization $\mathcal N$ and transported data, the candidate stress takes the form

$$
T^{\rm read}_{ab}=\frac{1}{\mathcal N}\sum_{ij}
C_{ij}\,\frac{i}{4}
\bar\Psi_i(\gamma_a\overleftrightarrow\nabla_b+
\gamma_b\overleftrightarrow\nabla_a)\Psi_j .
$$

The first derivative in a pair acts on the right field and the second on the left field. Two fields carrying the same spin lift give an even pair term. With opposite signs it is odd unless compensated by another record or bundle factor. Averaging an uncompensated odd term on the cover kills it. The surviving terms can carry *relative* phases, including a Berry phase. A common phase cancels. If every path ends in exactly one transported vector and the state is nonzero, its common coefficient cancels from the normalized source. Finite endpoint clusters and spin comparisons can prevent that rank-one collapse.

For two paths whose surviving coefficient contains $e^{i\varphi}$, the cross contribution to the numerator is $2\Re(e^{i\varphi}T_{12})$ in a suitable normalization. The norm can have its own cross term. Even a zero state overlap does not force a matrix element of a local stress operator to vanish. R §10's two-wave example makes that distinction explicit. The term can be absent after averaging, absent by parity, or absent because a record resolves the routes. These are distinct tests.

For fixed coefficients, the polarized Dirac stress is conserved by polarization of the on-shell conservation identity. For weights varying over spacetime, derivatives of $C_{ij}/\mathcal N$ produce additional terms. A detector, selection mechanism and other fields must then balance the exchange. A normalized expectation is a proposed readout. To identify it with the action derivative of §7.2, include changes of the readout, normalization, transport, measure and constraints, or prove the relevant variations cancel. For example $\delta(U/V)=(\delta U-(U/V)\delta V)/V$. Holding a metric-dependent $V$ fixed can change the answer.

### 9.7 Audit against all three clauses of Law I

| Clause | What has a concrete realization | What is still needed |
|---|---|---|
| I(a) | Line and calibrated-frame agreement on the group, deck-invariant radial frames, and explicit spinor matching | Derive the global event map for generic interacting and overlapping spotlights |
| I(b) | One base action, quotient measure, full P1 tensor with specified material sector, an exact round two-spinor solution, and a local radial propagation test | Derive independent material and selection dynamics with full metric variations and a conserved source for the actual interacting configuration |
| I(c) | Transporting the entire realization by a specified isomorphism gives the same prescription. The tests of I(a) and I(b) then transport with it | Construct the physical lift of ordinary–ortho exchange to both chiralities, gauge transitions, state, couplings and boundary data |

Specifically require $A_{E s}=E A_s E^{-1}$ on the appropriate representatives and pullback agreement of metric, action and source for equivalent realizations. The two lane frames of one metric do not implement this exchange. Even the useful block operation $x\mapsto ix$ with square $-x$ requires care. At fixed curvature convention $g\mapsto-g$ keeps the covariant Einstein tensor but flips the scalar curvature and the fixed-$\Lambda$ term $\Lambda g$. It supplies no automatic equality of complete actions. The mass bilinear is symmetric in the two columns. Their kinetic operators exchange only together with the appropriate momentum reversal. R §10 correctly leaves the larger matter transformation open.

**Verdict.** The field equations belong on the gravity base in this proposal. A regular quotient and the required variations make that statement precise. We have explicit examples satisfying the equations. We do not yet have a derivation from the cubic alone of a unique rendering and sourced equations meeting the whole of Law I for arbitrary centrades.

*Sources and scope* · R §§9–10, Lane-Descent §§1–3, Spin-at-a-Node §§1–3, Mass-Descent §§2–5, F §§8f–8i, 19 and 23. The contact-density calculation, the specific deformed frames and radial operator, the explicit lowest-mode flux and pair benchmark, and the positive-frequency comparison here are additional deductions for this handoff. They are not claims of historical priority.

<a id="propagator"></a>

### 9.8 How much of a propagator is already in the cubic?

There are three questions here. What is the algebraic response to a forcing at one momentum? Which modes actually propagate? How does a disturbance travel from one event to another? The first has an immediate answer in the cubic once the block and column have been identified. The second also needs a choice of dynamics. The third requires a spacetime and conditions on the inverse.

Use R §9's particle convention $p^2=\omega^2-|\mathbf p|^2$, $P=\omega I-\mathbf p\cdot\sigma$, $\bar P=\operatorname{adj}P$. The bar here means adjugate. Write the cubic from R as

$$
D(X(P,b))=-\operatorname{tr}(P)\det P+b^\dagger\bar P b .
$$

With $P$ fixed, differentiate once in $b$ and once in its conjugate. The resulting mixed Hessian in the column variables is exactly $\bar P$. Off the characteristic cone its inverse is therefore

$$
\boxed{\left[\partial_{\bar b}\partial_b D\right]^{-1}
=(\bar P)^{-1}=\frac{P}{\omega^2-|\mathbf p|^2}.}
$$

The component convention on the Hessian is $H_{ij}=\partial^2 D/(\partial\bar b_i\,\partial b_j)$. Adding a source $-b^\dagger j-j^\dagger b$ to this quadratic comparison and varying gives $\bar P b=j$. The inverse tells how the column responds. The numerator and the location of the singularity are algebraic. The interpretation of $P$ as a physical momentum is an extra identification.

**The residue is the spin ray.** Put $p=|\mathbf p|>0$, $\hat p=\mathbf p/p$. Partial fractions give

$$
(\bar P)^{-1}=\frac{\Pi_-}{\omega-p}+\frac{\Pi_+}{\omega+p},
\qquad \Pi_\pm=\tfrac12(I\pm\hat p\cdot\sigma).
$$

At the positive pole of this inverse, $\Pi_-=P(p)/(2p)=zz^\dagger$ is the projector onto the very Weyl line singled out by the cubic. A residue is the coefficient of the simple pole, obtained by multiplying by $\omega-p$ and taking the limit. Here it tells us *which input component can excite the propagating mode*. The positive-pole sign reverses for the other chirality. The pole at zero spatial momentum is degenerate and does not define this directional split.

The earlier geometry now reappears without choosing a phase for the eigenvector. For a smooth family of rank-one residues $\Pi=zz^\dagger$,

$$
F_{\rm B}=i\,\operatorname{tr}(\Pi\,d\Pi\wedge d\Pi),\qquad
\operatorname{tr}(\Pi_1\Pi_2\Pi_3)
=(z_1^\dagger z_2)(z_2^\dagger z_3)(z_3^\dagger z_1).
$$

The first identity follows by differentiating $z^\dagger z=1$. The second follows by multiplication. The phase of the nonzero triple product is the oriented comparison phase, with sign reversed if the order of transport is reversed. Thus a single pole residue forgets the lift phase, but a loop of such residues carries geometric phase information. On identifying this ray family with the Hopf family of §1, the curvature pulls back to the lane expression there. **Calibration is essential.** A momentum-direction sphere does not by itself identify a point of physical space. And an arbitrary massive particle at fixed momentum can have a two-dimensional polarization space.

With the second column and real mass of R §9, let
$\Gamma(p)=\left(\begin{smallmatrix}0&P\\\bar P&0\end{smallmatrix}\right)$. As $\Gamma(p)^2=p^2 I$,

$$
(\Gamma(p)-m_{\rm D}I)^{-1}=
\frac{\Gamma(p)+m_{\rm D} I}{p^2-m_{\rm D}^2}.
$$

This is the algebraic inverse off shell. The usual flat time-ordered quantum propagator has $i$ multiplying the numerator and $+i0$ in the denominator. A retarded inverse instead displaces both energy poles below the real axis in the convention $e^{-i\omega t}$. Both share the off-shell algebra. Time orientation, quantization, state or boundary prescription and an event-to-event kernel are additional choices. The determinant cannot decide between advanced and retarded support on its own.

### 9.9 A propagator on the actual projective space, including a return phase

For the free static cylinder fix the spin structure and use an orthonormal eigenbasis of the spatial operator in §5.4. Each mode reduces the Hamiltonian to

$$
H_n=\lambda_n\tau_1+m_{\rm D}\tau_3,\quad
E_n=\sqrt{\lambda_n^2+m_{\rm D}^2},\qquad
U_n(t)=\cos(E_nt)I-i\frac{\sin(E_nt)}{E_n}H_n .
$$

The $\tau$ matrices here act on the two Dirac blocks in the basis of §9.2. Summing $U_n(t)$ against the spinor eigensection kernels, with all multiplicities, gives the free time evolution. For the equation $i\partial_t-H$ the retarded Green operator is $-i\,\Theta(t)U(t)$. This is a genuine propagation law for the supplied system. The cubic contributes the kinetic matrices. The geometry, spin lift and time evolution supply the rest.

There is a sharp prediction of this idealized operator. In the convention $\lambda_n=\delta(-1)^n(n+3/2)/\ell$, $\delta=\pm1$ in the left frame. Each signed spatial eigenvalue has **exactly the same** phase at $t=\pi\ell$,

$$
\boxed{e^{-i\pi\ell D_h}=i\delta I,\qquad
e^{-i2\pi\ell D_h}=-I.}
$$

For even $n$ this follows by dropping a multiple of $2\pi$. For odd $n$ the reversal of sign restores the same phase. A Weyl Hamiltonian $-D_h$ gives its complex conjugate. The massless four-component Hamiltonian above gives $U(\pi\ell)=i\delta\tau_1$ in block notation. A generic nonzero mass destroys the common spacing. This exact return concerns the whole ideal free wave packet. It differs from parallel transport of a test spinor along one geodesic. A common phase needs a comparison route to become observable. With time in seconds restore $\pi\ell/c$.

The same quotient can be implemented by images. In a deck-adapted frame, integrating over a single fundamental domain with quotient volume uses

$$
K_\delta(t;x,y)=K_{\rm cover}(t;x,y)+\delta K_{\rm cover}(t;x,Ay).
$$

The appropriate spin-fiber identification is implicit. Split the covering integral into its two domains and use $\psi(Ay)=\delta\psi(y)$ to prove this formula. A factor of one half instead occurs in the projection on the full cover. Confusing the domains doubles or halves the propagator. The two terms can interfere without turning the two lifts into two distinct gravitational sources.

For an interacting static geometry, provided a common domain and a well-defined inverse exist, let $R_\omega=(\omega-H)^{-1}$. Differentiation gives $\partial_\mu R_\omega=R_\omega(\partial_\mu H)R_\omega$, after identifying Hilbert spaces and holding the boundary prescription fixed. This is one concrete direction of influence from a centrade to propagation. The other direction needs a gravitational equation.

<a id="feedback"></a>

### 9.10 Does the mass in the propagator feed back into the centrade's mass?

**Only via a source model.** Distinguish the particle parameter $m_{\rm D}$, the energy $\omega$ of an occupied mode, and the geometrized parameter $M$ in $z_\lambda$. Changing $m_{\rm D}$ moves a pole. A moving pole is not, by itself, an occupied mode. In a test calculation $M$ remains fixed. In a coupled calculation the source can change the solution whose exterior coefficient is $M$.

The relevant derivatives already have a simple form. For a normalized stationary eigenspinor on a fixed static slice the Hamiltonian derivative is $\partial_{m_{\rm D}}H=N\beta$ with $\beta=\gamma^{\hat0}$. Differentiate $H\Psi=\omega\Psi$ and take the inner product with $\Psi$. For a differentiable eigenbranch in a fixed self-adjoint domain,

$$
\boxed{\frac{\partial\omega}{\partial m_{\rm D}}
=\int_\Sigma N\bar\Psi\Psi\,dV_h
=-2\int_\Sigma N B(O_l,O_r)\,dV_h.}
$$

At degeneracy first diagonalize the perturbation within the eigenspace. This is the Hellmann–Feynman identity applied to R's pairing. On the round cylinder it gives $m_{\rm D}/E_n$. Multiplication by $m_{\rm D}$ measures the integrated classical trace contribution in the particle convention. A massless occupied mode can carry energy with zero classical trace. The full tensor matters.

In an isolated, weakly bound, approximately flat source cap, with all other energies held fixed, an extra energy $\Delta E$ contributes approximately $\Delta M\simeq G_N\Delta E/c^4$ to the geometrized mass. At fixed physical momentum, one occupied positive free mode has $E=\sqrt{p^2 c^2+m_{\rm D}^2c^4}$. In that limited estimate,

$$
\frac{\partial M}{\partial m_{\rm D}}
\simeq \frac{G_N}{c^2}\,\frac{m_{\rm D}c^2}{E}.
$$

For a slow constituent the familiar rest-mass conversion is recovered. This estimate is not an exact global mass law on the compact projective quotient. Binding, pressure, occupation, geometry, the other matter and selection can all respond. The source of an actual state must be specified even when the propagator of the theory is known. A quantum vacuum response requires a separately defined renormalized effective action.

### 9.11 A direct mass matching equation in the neutral P1 model

Here is a way to ask the feedback question without appealing to an infinity that the compact space lacks. Use the areal radius $r=\ell\sin\chi$ on the increasing-radius side and $x=r/\ell$. In this subsection $c=1$, $M=\ell\mu$ is a length, and $\Lambda=1/\ell^2$. Define a spherical mass with the cosmological term removed by

$$
1-\frac{2\mathcal M(r)}r-\frac{\Lambda r^2}{3}
=g^{ab}\partial_a r\,\partial_b r .
$$

In a static patch the right side is $(1-x^2)f$. Writing it as $A(r)$, the time component of the Einstein tensor is $G^t{}_t=(A-1+rA')/r^2$. The time equation therefore gives $\mathcal M'=4\pi G_Nr^2\rho_{\rm total}$, with the prime now denoting an areal derivative. For the neutral P1 lapse of §8, direct substitution yields

$$
\boxed{\mathcal M(r)=\frac{r^3}{3\ell^2}
+M\,W(x),\qquad W(x)=(1-x^2)(1-2x^2).}
$$

The first term is the mass of the supporting round material in this cosmological convention. The excess relative to that background is **radius dependent**. It approaches the pole coefficient in the formal small-$x$ expression, vanishes at $x=1/\sqrt2$, changes sign, and returns to zero at the turn. The formal pole limit is not a regular static interior. On the projective base the second pole of the cover is not another independent copy of that source.

Differentiate the boxed expression. The excess density satisfies
$8\pi G_N\ell^2(\rho_{\rm total}-\rho_{\rm round})=\mu(16x-12/x)$, exactly the result of §9.5. With $\ell$ fixed, two nearby solutions in this same family must obey

$$
\boxed{W(r/\ell)\,\delta M
=\delta\mathcal M(r_0)
+4\pi G_N\int_{r_0}^r u^2\,\delta\rho_{\rm total}(u)\,du.}
$$

Take the two matching radii in a common regular region and vary at fixed areal radius. The inner boundary term contains the response of the core. The integrand includes the Dirac fields, the supporting material, changes of selection and any other sectors required by the action. It is the energy measured in the static orthonormal frame of each solution. The radial constraint uses $4\pi r^2 dr$, which is distinct from an integral of local energy over proper spatial volume. One must also satisfy the pressure and flux equations. The construction is restricted to spherical, static total stress.

This gives a practical test for the feedback claim. Away from the zeros of $W$, compute the right side from the proposed source, divide by $W$, and repeat at a second radius. Both answers must give the same $\delta M$. Where $W=0$ the right side must vanish. A strictly positive extra central contribution, with all surrounding matter and inner data otherwise held unchanged, cannot generally stay in this fixed one-parameter family. The supporting response must compensate it, or the solution must leave that family. This conclusion follows from the constraint and is independent of any proposed ontology of the particle.

**Why the quarter turn is so informative.** At $\chi=\pi/4$ the mass shear in $z_\lambda$ and the mass excess $MW$ both vanish. Yet

$$
N=1,\qquad N'=2\sqrt2\,\mu,\qquad
\ell^2\mathring R=6-8\sqrt2\,\mu .
$$

Here the prime is again a $\chi$ derivative. The lapse derivative enters the spin derivative in §9.4, and the scalar gives a frame-independent check that the geometry has changed. A value of one matrix entry at a point therefore cannot decide how a wave propagates through its neighborhood. An actual return amplitude also depends on the rest of the path, state and boundary conditions.

At fixed $\ell$ and $P$ the feedback into the coframe would be
$\delta(z_\lambda-z_{1/2})=(\delta M/\ell)P(\sigma)\bar w$
when the comparison form $w$ is also held fixed. If the frame or the radius responds, vary the full product. This identifies the missing link precisely. A mode contributes to stress, the coupled constraint and boundary data fix a response of the source parameter if one exists, and that response changes subsequent propagation. The cubic supplies the pairing at both ends of this calculation. It has not supplied a universal rule identifying a propagator mass with a centrade.

---

## 10. Other substantial material worth preserving

These are companion results. An index paragraph in the paper can tell readers where the much larger program lives. Giving every topic equal space would obscure the paper's central derivation.

### 10.1 The earlier ordinary and ortho geometries remain available

Both frozen backgrounds use a complex bilinear unit sphere with a compatible quarter turn $J$. Set

$$
Z(u,n)=\ell(\cosh u\,n+i\sinh u\,Jn),\qquad
\operatorname{Re}(dZ\cdot dZ)=\ell^2(dn\cdot dn-du^2).
$$

Choosing the compact section $\sum_{j=0}^3 n_j^2=1$ gives the round $S^3$ of the ordinary cylinder. Taking the two transverse coordinates imaginary gives $n_0^2+n_3^2-r_1^2-r_2^2=1$. After choosing the complementary overall spacetime sign the three-dimensional section is locally $\mathrm{AdS}_3$ and the remaining direction is spacelike. The group representatives are $SU(2)$ and $SU(1,1)$ within $SL(2,\mathbb C)$. The same real algebra does not have to forget that alternative merely because one calculation uses the compact section.

These formulas hold with the opposite data frozen. Moving both sets at once generates derivative terms. The eight real dimensions of the P1 spotlight do not by themselves prove an integrable complex four-manifold, a global product, or a smooth passage through the chamber boundary. The limit of a nonrotating conditional solution must also be distinguished from a simultaneous limit of the full polar coordinates. For example $\sinh y=-\sinh\eta_{\rm K}\cos\theta$ makes their ratio a retained direction of approach. The full curvature can be sensitive to that ratio even when the conditional solution has a regular nonrotating limit.

*Sources* · What-the-Full-Space-Is §§1–3, Doubled-Leaf-Metric, Leaf-Reductions and the projective observations log.

### 10.2 Where the dual modes, mass and a candidate line reside

In the primary P1 chart $P(\sigma)=\sin\sigma\cos2\sigma$, $C_P=\sin(2\alpha)P(\sigma)$, $\varpi=2\lambda-1$. In a common coframe the complex entry $z_\lambda$ is a one-form. It is unrelated to the unit spinor denoted $z$ in R. In geometrized units,

$$
z_\lambda=z_{1/2}+\tfrac12\varpi C_P\bar w,\quad
M/\ell=\tfrac12\varpi\sin2\alpha,\quad
|Q|/\ell=\sin\alpha,\quad a/\ell=\sinh\eta_{\rm K}.
$$

The neutral positive-mass limit holds the product fixed as $\alpha$ tends to zero. At $\sigma=\pi/4$ the shear vanishes but its radial derivative need not. Sampling one location can therefore miss a dynamical distinction.

Let $A=L_+-L_-$, with $+$ at $\lambda=1$ and $-$ at $\lambda=0$. The only nonzero slots of $A$ are $A_{12}=C_P\bar w$ and $A_{23}=C_Pw$. Thus $A^2=C_P^2|w|^2 E_{13}$ and $A^3=0$. The square selects a common null image line wherever nonzero. This gives one comparison mark. It does not supply the whole event map. Evaluating on one arrow gives

$$
\begin{aligned}
\mathbb G_\lambda&=\lambda\mathbb G_++(1-\lambda)\mathbb G_-,\\
D_\lambda&=\lambda D_++(1-\lambda)D_-
-\lambda(1-\lambda)C_P^2|w|^2(L_{1/2})_{31}.
\end{aligned}
$$

The quadratic reading is affine and the cubic detects an additional term. This is the concrete version of the author's nonlinear superposition question. The primary branch has $\lambda=\cosh^2(\xi/2)\ge1$. An interpretation as probabilities of two alternatives would fail there. On a separately chosen bounded segment, setting $\lambda=(1+s)/2$ produces the same factor $(1-s^2)/4$ as a marker calculation. No physical identification follows from that algebra.

In a different static, balanced, many-source trial one can use a round reference $h$ and

$$
ds^2=-H^{-2}dt^2+H^2h,\qquad
H=1+\sum_i (M_i/\ell)\,\frac{\cos2\chi_i}{\sin\chi_i}.
$$

Here $M_i$ is an individual pole strength in a shared field, with additional curved-background matter and a domain requiring regular $H$. The strengths, the particle gap $m_{\rm D}$, the momentum of a mode, the inverse scale $3/(2\ell)$ and a cluster's total gravitational response have different definitions. Matching them requires solving a source problem with specified ends. In the standalone spotlight $M=G_N m_{\rm source}/c^2$ is a geometrized calibration. Determining its dimensionless ratio to $\ell$ cannot separately fix $G_N$ and $\ell$.

*Sources* · Inside-the-Cubic §15, Matter-and-Gravity §§9–11, Projective-Sources §§1–7, F §21, Horizons-and-Mode-Recovery.

### 10.3 The threefold possibility and its actual symmetries

The canonical comparison is richer than the quadratic metric. For traceless $X=L(v)$ put $Q=\mathrm{tr}(X^2)/2$ and $D=\det X$. Distinguish the two polynomials

$$
\tfrac13\mathrm{tr}(uI+X)^3=u^3+2uQ+D,\qquad
\det(uI+X)=u^3-uQ+D .
$$

The polarized traceless product is
$X\star Y=(XY+YX)/2-(2/3)B(X,Y)I$.
Cayley–Hamilton gives $X\star(X\star X)=QX/3$. In the normalized diagonal circle used in the archive, the normalized square sends $\theta\mapsto-2\theta$. It gives the indicated cyclic permutation of distinct eigenvalues on the six patterns satisfying $\cos3\theta=-1/2$. Squaring is even in $X$ and is not a globally invertible rotation. It cannot alone furnish a transformation group acting on arbitrary active structures. The equivalence class of cubic data under changes of frames and scale is a separate question from a metric conformal class. Fixing the metric leaves the twenty orientation parameters of R.

A precise group comparison does exist for a marked rank-one projector $c$,

$$
U_c(\beta)=e^{i\beta}(I-c)+e^{-2i\beta}c .
$$

The step at $\pi/3$ has order six. Its square is a cubic central scalar, and its cube is $2c-I$, acting as a sign on the complementary block by left multiplication. The center acts trivially by conjugation. Its existence does not cycle physical lepton masses. For varying $c$, the connection $[c,dc]=\tfrac12(2c-I)d(2c-I)$ preserves the decomposition. Indeed $dc+[[c,dc],c]=0$. This determines the part mixing the two subspaces, leaving any stabilizer connection to be fixed. It is a useful example of why switching localizations and comparing their internal directions require transport.

The separate circulant ansatz with a unitary three-cycle $C$ of all three characters, $X_f=I+hC+\bar h C^\dagger$, gives masses $m_*[1+2|h|\cos(\arg h+2\pi n/3)]^2$. The usual Koide ratio gives $|h|^2=1/2$ on the branch of nonnegative bracketed roots. A change of sign can alter that inference. A spindle permutation preserves the unordered masses. Neither the phase $2/9$, the small corrections, nor a physical identification of three spatial axes with three generations has been selected. The leakage coefficient $2/9$ in §5 is a different mathematical quantity.

*Sources* · F §§1–8 and 18, Inside-the-Cubic, Cubic-Transport, Flavor-768, Spindles-782, Cubic-785-787.

### 10.4 The light ray, its screen and its spin

The word *lane* has two related uses. The invariant frames in §1 give two calibrated ways to describe a tangent. A pair of celestial directions labels an oriented great circle. A moving point on that circle, a time registration and the original full null direction can carry extra information. With a specified relative frame alignment, normalized split null vectors give a pair of unit four-vectors. An independent pair spans an oriented plane, a point of $\mathrm{Gr}^+_2(\mathbb R^4)\simeq S^2\times S^2$. A common plane forgets the initial angle and the separation within that plane. Collinear pairs are exceptional. A single phase convention need not synchronize all returned rays.

The full interacting principal-ray calculation gives a particularly instructive comparison with the spin reductions. On that family of rays the matrix gnomonic law is
$\mathcal G/\ell=\tan u\,I_2\oplus(u I_4+\gamma(u)\mathcal N)$ with $\mathcal N^2=0$. The ordinary block retains the tangent law. The complementary shear can be invisible to a determinant. The Hamiltonian trial $H_\varepsilon=H_{\rm ordinary}+\varepsilon^2H_{\rm ortho}$ freezes complementary positions at zero while their momenta can still respond to gradients. Its singular endpoint is an additional dynamical prescription. Following one full geodesic and holding source parameters fixed are different experiments.

For polarization choose a spinor representing propagation direction $n=z^\dagger\sigma z$ and set

$$
\epsilon_+^i=z^Ti\sigma_2\sigma_i z/\sqrt2,\qquad
\epsilon_-=\bar\epsilon_+ .
$$

At the north pole this gives $(1,i,0)/\sqrt2$ and its conjugate. Rotation covariance supplies a transverse pair for each direction. Rephasing $z$ by $\theta$ turns the two vectors by opposite phases $\pm2\theta$. The sign is lost. The two Jones amplitudes in this basis have a separate polarization sphere. With the archive's convention the phases of a polarization loop at fixed direction and a direction loop at fixed helicity $h=\pm1$ are respectively $-\Omega_{\rm pol}/2$ and $-h\Omega_{\rm dir}$. They must be compared using a specified screen and endpoint frame.

On a round projective geodesic of length $\pi\ell$, a transverse ambient vector is constant under transport along the covering great circle. The return map differentiates to $-I$ on that screen. Both amplitudes change sign together. A Stokes measurement loses that sign. An independent coherent route can test it if dynamical phases and arrival times are controlled. Plane-wave Maxwell stress averaged over a cycle depends on intensity and propagation direction and can miss that polarization information. An event, a spin preparation and a polarization therefore need independent labels.

*Sources* · Celestial-767 §§1–4, Lane-Descent §4, Spin-at-a-Node §§4–5, F §§19.4 and 23.

### 10.5 Electromagnetism, the weak angle and the meaning of a residue

In the aligned stationary bi-electromagnetic trial let $r=\sin\sigma$, $b=\sin\alpha$. With vanishing offsets, common normalization and the specified orientation, the mixed comparison integrates to

$$
d\Psi=b\,dr+r\,db,\qquad \Psi=rb+\mathrm{constant}.
$$

The two charge readings are the two partial derivatives. They describe a family of stationary solutions. A gauge-covariant derivative of a matter field is a different operation. The primitive alone supplies neither a gauge connection on arbitrary configurations nor a microscopic theory of charge. On the projective exterior the sign of the field strength in §7.4 is a concrete test for any proposal involving charged spinors.

A separate line-record trial predicts $\sin^2\theta_W=1/4$ **at a proposed matching scale** if a pure internal line is probed by a squared projected response with the stated isotropy in spacetime and weak isospin. A unit three-vector has isotropic second moment $I_3/3$, which fixes the normalizations in that trial. Direct identification with one fixed celestial lane fails its isotropy test. Varying the accepted comparisons or response model changes the result. No inference about the measured weak angle follows without further dynamics and scale matching. Neither a massless surviving photon nor neutrino neutrality is secured by entropic averaging alone.

The author's heterogeneity principle suggests a useful distinction for the $Z$ or a neutrino. For a localization $\mathcal L$, let $D_{\mathcal L}$ be a kinetic operator and $A_{\mathcal L}$ the chosen coupling to apparatus. A readout $A_{\mathcal L}^\dagger D_{\mathcal L}^{-1}A_{\mathcal L}$ can lose a pole's residue while the underlying mode retains finite mass. A change of detector, a change in the spectrum and a failure to define the same particle across two renderings are different propositions. R's spin and marker results give a controlled example of this methodology. A physical electroweak reconstruction remains separate.

*Sources* · Bi-EM-Action, Exchange-and-Charge, Paired-Electroweak, Line-Records §§1–4 and 7–10, Scale-Test, Selecting-Pi, Records-and-Masses.

---

<a id="editorial"></a>

## 11. Why Law I fell out of the manuscript and how to put it back

### 11.1 What the actual record shows

The omission is traceable. There is no evidence that an attempted proof of Law I failed during drafting.

- The earlier handoff **Active-Reasoning.md**, §12, and the preliminary draft **Active-Reasoning.tex**, around line 520, explicitly name I(a), I(b) and I(c). They explain the distinction between conditioning and sign identification, and why restricting variations can lose equations. The guide also identifies the event line. That handoff gives the gravitational application much less detail than the quantum construction. It does not walk the writer through the lane-torsion calculation as part of the main argument.
- R1403, abstract and §10 opening, lines 101 and 990 onward, limits the finite model to one without time, a Lorentzian quotient or a field equation. It asks what a stress calculation would receive **if** the additional structures were supplied.
- R §3, near line 301, explicitly says the identification is one clause of a law known indirectly from the packet and review. It gives the event line and the justification from the two framings, but omits the law's name and remaining clauses. This is partial preservation of I(a).
- R §10, near line 1142, asks for the lift of the exchange to the columns. This is part of the unfinished work for I(c). The source expectation in §10 addresses one issue of I(b), but no complete metric variation or lane action is supplied.
- R's declarations, near line 1315, say the three Aethic manuscripts were read and that the cited *Projective Gravity · Cubic Foundations* notes were not read. The source was listed in the bibliography. That is different from checking its derivations against the paper.

The editorial diagnosis is a loss of continuity between a deliberately narrow finite model and the wider research program. A brief description of the full law was already available. The missing detailed source helps explain the absence of the torsion argument. It does not explain away the failure to name the whole law. The previous reviews should have checked the transfer of foundational commitments explicitly. There is no way to infer the writer's private reasoning from the files.

### 11.2 Proposed short insertion after Proposition 14

> **Relation to projective gravity.** The wider proposal calls this identification Law I(a). A gravitational event is carried by a complex line whose two normalized representatives differ by sign. In the group example this is equivalent to preserving both ordered calibrated frames. The proposal has two further clauses. Law I(b) asks for a regular four-dimensional base on which the metric and the complete material response descend, with a single Einstein–Hilbert action there. Law I(c) requires covariance when an admissible change of rendering transports the observer, the sources, the event pairing and the remaining data together. The present event space implements the spatial identification. A change of reference can split a former pair of lifts, so comparing different renderings also requires specifying which comparisons are retained. A common Lorentzian base is an additional construction.

### 11.3 Proposed short insertion in §10

> **A shared frame for the two calculations.** On the round group section write $q^{-1}dq=i\sigma_a e^a/\ell$ and use its first column $z$. Then $i z^\dagger dz=-e^3/\ell$. In the connection for which this coframe is parallel, $d(i z^\dagger dz)=-\Theta^3/\ell$, with $\Theta^a=de^a$. The torsion vector vanishes, and either invariant frame gives the same torsion scalar $-6/\ell^2$. On adding a flat time direction, the Levi-Civita scalar in the positive spatial convention equals its negative. These statements descend through the sign quotient. The same spatial comparison thus enters both a phase measurement and a representation of the gravitational curvature. The latter uses the teleparallel identity with a divergence in general. A field equation requires varying the gravitational and material action on the selected spacetime. Neither the choice of action nor the selection of that spacetime follows from the contact form alone.

Insert the round spinor current from §§9.2–9.3 as the first worked curved application if space permits. Reserve the radial operator and P1 source test for a companion article unless the paper expands its title and scope. Keep the pair of independent-particle examples. They prevent interpreting a geometrical spin direction as the only state that can occupy a place.

### 11.4 Two smaller repairs in the active text

1. **R §7, near line 660.** Define $M$ to consist of axes for which **joint** spin–marker correlations with the stated spin settings are available. Additional marker-only settings are harmless but cannot contribute $L_s\mathbf v$ to the reconstruction span. The marker marginal by itself is independent of the unknown frame. If all these joint settings were intended, the change is a clarification.
2. **R §8, near line 783.** The real and imaginary parts of $-2\langle\hat z_N,dT\rangle$ are $db_N$ and $\mathcal A_N$. In the stated density convention, the differential of the log-likelihood is $-2db_N$. Use “the differential of the cost and the phase drift” or give the factor explicitly. The displayed proposition already contains the right differential.

### 11.5 What the next draft should answer

A reader should be able to identify the starting data, which equalities are proved, what the sign quotient retains, and exactly which assumptions enter the first Einstein equation. Keep these three questions visible at the end.

1. Can a transported ensemble select a reference, a suitable plane and a common real structure simultaneously, while still leaving the controlled complementary comparisons required for matter?
2. Does a complete varied material action account for the sign and magnitude of the necessary radial response, including the test in §9.5, while giving the correct response of small spin probes?
3. Does a real ordinary–ortho exchange carry the spin, charge and boundary data together in the interacting theory, or do some localization changes describe genuinely distinct possibilities?

The hardest remaining question is why a particular class of records becomes persistently spatial while other comparisons remain available only through quantum preparation and interference. The round calculation supplies an explicit instance of a common geometry serving both functions. That is a reason to keep the question open in a sharper form.

---

## 12. Sources, reproduction and scope of verification

### Primary project sources

- Ajax Benander, *What Makes a Direction Spacious? A Cubic Model of Active Space and Its Two Reductions*, R1403, supplied as **active_space(2).tex**. The editorial comments above refer to active text, with source locations counted in the unmodified file.
- *Projective Gravity · Cubic Foundations*, **projective_gravity_cubic_foundations_v0_9.md**, particularly §§8f–8i, 9–15 and 18–25. Check an earlier status label against later qualifications, especially §19.6.
- **Foundations-P1.md**, **Matter-and-Gravity.md**, **Lane-Descent.md**, **Mass-Descent.md**, **Projective-Sources.md**, **Common-Reality.md**, **What-the-Full-Space-Is.md** and **Spin-at-a-Node.md** are the main sources for the gravity comparison. The source lists after individual sections identify the specialized chapters.
- **Active-Reasoning.md** and **Active-Reasoning.tex**, especially the sections on the gravitational branch, **Active-Reasoning-Guide.md**, **Active-Space-Spin-and-Scrubbing.md**, the earlier reviews, and the author's Aethic manuscripts supplied in **papers-aethic-extraction-tex.zip** provide the bridge to the finite model. The author's corrected dating distinguishes the 2024 interference program from the articulated early-2026 Bloch argument.

### Standard comparisons to cite where the calculations enter

- [Bahamonde and Böhmer, *New classes of modified teleparallel gravity models*](https://www.sciencedirect.com/science/article/pii/S0370269317308389) and [Bahamonde et al., *Teleparallel Gravity: From Theory to Cosmology*](https://arxiv.org/abs/2106.13793) for the torsion scalar, divergence and conventions. The identity itself is established geometry.
- [Bär and Schopka, *The Dirac Determinant of Spherical Space Forms*](https://www.math.uni-potsdam.de/fileadmin/user_upload/Prof-Geometrie/Dokumente/Publikationen/determinante.pdf), especially Corollary 3.3, for the quotient spectrum and spin structures.
- [Alcubierre, *The Dirac equation in General Relativity and the 3+1 formalism*](https://arxiv.org/abs/2503.03918) for tetrads, spin connection and stress. [Finster, Smoller and Yau, *Particle-Like Solutions of the Einstein-Dirac Equations*](https://arxiv.org/abs/gr-qc/9801079) provides an important earlier spherical two-fermion comparison. The compact projective cylinder calculation above has different geometry and boundary data.
- [Palmerduca and Qin, *Photon topology*](https://arxiv.org/abs/2308.11147) for the helicity bundles, and [Itoh and Satoh on Fisher geometry](https://www.mdpi.com/1099-4300/17/4/1814) for the reference-selection comparison.
- [Bär, *Green-hyperbolic operators on globally hyperbolic spacetimes*](https://arxiv.org/abs/1310.0738) and [*Feynman Propagator for the Dirac Spinor Field*](https://cns.gatech.edu/~predrag/courses/PHYS-7147-18/KapDirProp.pdf) for inverses and causal prescriptions. [MIT 8.962, Lecture 21](https://web.mit.edu/8.962/www/lecnotes/8_962TA-lec-all.pdf#page=96) for the ordinary spherical mass constraint. The weight in §9.11 is obtained by inserting this project's metric.

These references support the standard ingredients. They are not sources for the author's ontology, P1 matter model or the particular identifications proposed in this handoff.

### Checks made for this review

The archived scripts **common_geometry_09.py**, **node_records_09.py**, **collective_09.py** and **matter_extraction.py** completed successfully. Their calculations cover selected spectra, finite resolutions and propagators, record and screen tests, collective comparisons, and the ranks and example responses of the cubic probes.

Additional checks for this handoff used exact symbolic contractions and numerical evaluations. They verified the radial scalar benchmark and forcing moment, both round torsion signs, the stabilizer commutant and 200 samples of the folded likelihood expansion. For the new gravity calculation the torsion identity was simplified symbolically for arbitrary positive lapse and its first two derivatives. The coframes were tested at 75 sampled static points for each of the two orientations. The stress was computed directly with gamma matrices for 160 choices of spinor and parameters. The two-channel differential operator was compared with the spin derivative built from the tetrad by the torsion-free Cartan equations in 170 evaluations. The signs of the extra density and the limiting total density were checked symbolically. The off-shell inverses, rank-one residues and projector curvature were checked in 120 samples. The signed return at half the covering period and massive evolution were checked on 200 modes. Symbolic checks verified the quarter-turn lapse derivative, scalar curvature, spherical mass, zeros of its response and the differentiated energy equation.

The tests check the formulas in the stated sectors. They do not check every archive calculation, reconstruct a complete microscopic action or prove existence, stability or empirical uniqueness of the proposed spacetime. A revised paper should distinguish calculations independently rederived by its writer from statements taken from this handoff.

<details>
<summary>Reproduction script for the additional checks</summary>

This self-contained Python block uses NumPy and SymPy. It reads no files. Run it with assertions enabled. Numerical comparisons use the tolerances given in the code. The four existing archive scripts mentioned above are separate from these checks.

```python
# Python 3.10+ with NumPy and SymPy. Run without the -O flag.
# Part one covers selection, signs, and the mass moment.
import sympy as sy
import numpy as np
from itertools import product
x, t, m = sy.symbols('x t m', positive=True)
F = sy.cos(2 * x) / sy.sin(x)
assert sy.simplify(F.diff(x, 2) + 2 * sy.cot(x) * F.diff(x) + 3 * F) == 0
assert sy.trigsimp(-sy.tan(x) * F.diff(x) - sy.csc(x) - 2 * sy.sin(x)) == 0
w = -2 * m * sy.sin(x) * sy.cos(2 * x)
assert sy.integrate((w.diff(x, 2) + 4 * w) * sy.cos(2 * x), (x, 0, sy.pi / 2)).simplify() == 2 * m
print('Radial equation, speed and sum rule verified')

# spin sign convention
I = sy.I
s1, s2, s3 = [sy.Matrix(a) for a in ([[0, 1], [1, 0]], [[0, -I], [I, 0]], [[1, 0], [0, -1]])]
Y = [I * a for a in (s1, s2, s3)]
assert Y[0] * Y[1] - Y[1] * Y[0] == -2 * Y[2]
for lane in [1, -1]:
    T = lambda i, j, k: 2 * lane * sy.LeviCivita(i, j, k)
    tor = sum((T(i, j, k) ** 2 / 4 + T(i, j, k) * T(k, j, i) / 2 for i, j, k in product(range(3), repeat=3)))
    assert tor == -6 and all((sum((T(i, i, k) for i in range(3))) == 0 for k in range(3)))
print('Both lane torsion scalars and Maurer-Cartan signs verified')

# U(2) representation on +1,+3,-4 in the R1403 matrix model
O = lambda v: sy.zeros(2).row_join(-v).col_join(v.adjoint().row_join(sy.zeros(1)))
eye = sy.eye(2)
basis = [sy.diag(a, -sy.trace(a)) for a in [eye, s1, s2, s3]] + [O(v) for v in (eye[:, 0], I * eye[:, 0], eye[:, 1], I * eye[:, 1])]
B = lambda a, b: sy.trace(a * b) / 2
G = sy.Matrix(8, 8, lambda i, j: B(basis[i], basis[j]))
assert G == sy.diag(3, 1, 1, 1, -1, -1, -1, -1)
H = sy.Matrix(8, 8, sy.symbols('h:64'))
eq = []
for g in [I * b for b in basis[:4]]:
    rep = G.inv() * sy.Matrix(8, 8, lambda i, j: B(basis[i], g * basis[j] - basis[j] * g))
    eq.extend(H * rep - rep * H)
eq.extend(G * H - H.T * G)
sol = next(iter(sy.linsolve(eq, list(H))))
print('Self-adjoint commutant diagonal', sy.Matrix(8, 8, sol).diagonal())
assert sy.Matrix(8, 8, sol) == sy.diag(sol[0], *[sol[9]] * 3, *[sol[36]] * 4)
assert len(set(sol) - {0}) == 3
rng = np.random.default_rng(1403)
for _ in range(200):
    z = rng.normal(size=2) + 1j * rng.normal(size=2)
    z /= np.linalg.norm(z)
    a = rng.normal(size=2) + 1j * rng.normal(size=2)
    a *= rng.uniform(0, 0.85) / np.linalg.norm(a)
    c = np.vdot(a, z)
    R = np.linalg.norm(a) ** 2

    def dens(w):
        return (1 - np.linalg.norm(w) ** 2) ** 2 / abs(1 - np.vdot(w, z)) ** 4
    p = (dens(a) + dens(-a)) / 2
    assert np.isclose(p, (1 - R) ** 2 * ((1 + abs(c) ** 2) ** 2 + 4 * c.real ** 2) / ((1 + abs(c) ** 2) ** 2 - 4 * c.real ** 2) ** 2)
    eps = 0.0001
    assert np.isclose(((dens(eps * a) + dens(-eps * a)) / 2 - 1) / eps ** 2, 12 * c.real ** 2 - 2 * abs(c) ** 2 - 2 * R, atol=1e-06)
print('200 folded reference densities and expansions verified')

# Part two covers deformed lanes, Dirac stress, propagation and mass matching.
"""Local lane and on-shell Dirac checks. Natural units. No external project imports."""
import numpy as np
import sympy as s
from itertools import product

def check(x, y):
    np.testing.assert_allclose(x, y, atol=2e-10, rtol=2e-10)

# Static metric with ell=1. Use F=sqrt(lapse squared), P=F', Q=F'', C=cot.
F, P, Q, C = s.symbols('F P Q C', real=True, positive=True)
d = lambda u: P * s.diff(u, F) + Q * s.diff(u, P) - (1 + C ** 2) * s.diff(u, C)
v = -P / F + 2 * (1 / F - 1) * C
div = d(F ** 2 * v) + 2 * C * F ** 2 * v
R = -d(d(F ** 2)) - 4 * C * d(F ** 2) + 6 * F ** 2 + 2 * (1 - F ** 2) * (1 + C * C)
g = [-1, 1, 1, 1]
for h in [1, -1]:
    T = s.MutableDenseNDimArray.zeros(4, 4, 4)

    def entry(a, i, j, z):
        T[a, i, j] = z
        T[a, j, i] = -z
    entry(0, 3, 0, P)
    entry(1, 3, 1, (F - 1) * C)
    entry(2, 3, 2, (F - 1) * C)
    entry(1, 2, 3, h * (1 + F))
    entry(2, 3, 1, h * (1 + F))
    entry(3, 1, 2, 2 * h)
    V = [sum((T[i, i, a] for i in range(4))) for a in range(4)]
    assert s.expand(V[3] - F * v) == 0 and V[:3] == [0] * 3
    tau = sum((g[i] * g[j] * g[k] * T[i, j, k] ** 2 / 4 + g[j] * T[i, j, k] * T[k, j, i] / 2 for i, j, k in product(range(4), repeat=3))) - sum((g[i] * V[i] ** 2 for i in range(4)))
    assert s.expand(tau + R - 2 * div) == 0
    assert s.expand(T[1, 2, 3] + T[2, 3, 1] + T[3, 1, 2] - h * (4 + 2 * F)) == 0
    print('lane', h, 'torsion scalar', s.factor(tau))

# independent derivative check in (t,chi,theta,phi), complex step

def frame(x, h, m):
    t, r, a, b = x
    S = np.sin(r)
    K = np.cos(r)
    f = 1 - 2 * m * np.cos(2 * r) / S
    n = np.array([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)])
    dn = np.array([[0, 0, 0], [0, 0, 0], [np.cos(a) * np.cos(b), np.cos(a) * np.sin(b), -np.sin(a)], [-n[1], n[0], 0]])
    e = np.zeros((4, 4), dtype=x.dtype)
    e[0, 0] = np.sqrt(f)
    e[1:, 1] = n / np.sqrt(f)
    e[1:] += (S * K * dn + h * S * S * np.cross(n, dn)).T
    return e
rng = np.random.default_rng(803)
for _ in range(75):
    x = np.r_[0.0, rng.uniform(0.43, 2.7), rng.uniform(0.2, 2.9), rng.uniform(0, 6.28)]
    m = rng.uniform(0.001, 0.16)
    r = x[1]
    S = np.sin(r)
    K = np.cos(r)
    for h in [-1, 1]:
        e = frame(x, h, m)
        inv = np.linalg.inv(e)
        N = e[0, 0]
        check(frame(np.array([0.0, np.pi - r, np.pi - x[2], x[3] + np.pi]), h, m) @ np.diag([1, -1, -1, 1]), e)
        check(e.T @ np.diag(g) @ e, np.diag([-N * N, 1 / N ** 2, S ** 2, S ** 2 * np.sin(x[2]) ** 2]))
        de = np.array([frame(x + 1e-20j * y, h, m).imag / 1e-20 for y in np.eye(4)])
        tor = de.transpose(1, 0, 2) - de.transpose(1, 2, 0)
        axes = np.einsum('aij,ib,jc->abc', tor, inv, inv)
        axial = sum((axes[k, 1 + k % 3, 1 + (k + 1) % 3] for k in [1, 2, 3]))
        check(axial, h * (4 + 2 * N))
        vv = np.einsum('ia,aij->j', inv, tor)
        check(vv, [0, -de[1, 0, 0] / N + 2 * (1 / N - 1) * K / S, 0, 0])
        if h == 1:
            dr = np.array([0, 1.0, 0, 0])
            dz = np.array([0.0, 0.0, -np.sin(x[2]), 0.0])
            da = -tor[3] + (1 / N - 1) * (np.outer(dz, dr) - np.outer(dr, dz))
            e0 = frame(x, 1, 0)
            check(da, -2 * (np.outer(e0[1], e0[2]) - np.outer(e0[2], e0[1])))
            check(np.linalg.det(e), np.linalg.det(e0))
print('150 frames, deck, axial, determinant, metric, torsion trace and Berry correction passed')

# Matter convention (+---) for flat gamma matrices, physical upper components
pauli = [np.array(t) for t in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
gamma = [np.kron(pauli[2], np.eye(2))] + [np.kron(1j * pauli[1], t) for t in pauli]
for sign in [1, -1]:
    for _ in range(80):
        ell = rng.uniform(0.2, 3)
        m = rng.uniform(0, 4)
        k = sign * 1.5 / ell
        E = np.hypot(k, m)
        xi = rng.normal(size=2) + 1j * rng.normal(size=2)
        xi /= np.linalg.norm(xi)
        v = np.array([np.vdot(xi, t @ xi).real for t in pauli])
        a = np.sqrt((E + m) / (2 * E))
        b = k / (2 * E * a)

        def tensors(z):
            u = np.kron([a, b], z)
            du = [-1j * E * u] + [1j * k / 3 * np.kron(np.eye(2), t) @ u for t in pauli]
            check(1j * sum((gam @ du[i] for i, gam in enumerate(gamma))), m * u)
            check(np.vdot(u, gamma[0] @ u), m / E)
            h = np.array([1, -1, -1, -1])
            U = np.array([[-h[j] * np.vdot(u, gamma[0] @ gam @ du[j]).imag for j in range(4)] for gam in gamma])
            return (U + U.T) / 2
        T = tensors(xi)
        check(T[0, 0], E)
        check(T[0, 1:], 2 * k / 3 * v)
        check(T[1:, 1:], np.eye(3) * k * k / (3 * E))
        pair = T + tensors(1j * pauli[1] @ xi.conj())
        check(pair, 2 * np.diag([E] + [k ** 2 / (3 * E)] * 3))
        rho, p = (pair[0, 0], pair[1, 1])
        GN = 1 / (4 * np.pi * ell ** 2 * (rho + p))
        Lam = 1 / ell ** 2 + 8 * np.pi * GN * p
        check(8 * np.pi * GN * pair, np.diag([3 / ell ** 2 - Lam] + [Lam - 1 / ell ** 2] * 3))
print('160 Killing spinor Dirac stresses, opposite pair and static equations checked')
x = s.symbols('x', positive=True)
m = x / (2 * (1 - 2 * x * x))
assert s.simplify(2 + 16 * m * x - 12 * m / x + 4 * (1 - x ** 2) / (1 - 2 * x ** 2)) == 0
print('horizon energy sign checked')

# Independent curved derivative of the radial test spinor. Spatial frame

# Levi-Civita connection from the torsion-free Cartan linear equations.
I = np.eye(2)
for h in [1, -1]:
    for _ in range(85):
        x = np.r_[0.0, rng.uniform(0.43, 2.7), rng.uniform(0.2, 2.9), rng.uniform(0, 6.28)]
        r, a, b = x[1:]
        m = rng.uniform(0.001, 0.16)
        C = 1 / np.tan(r)
        e = frame(x, h, m)
        inv = np.linalg.inv(e)
        N = e[0, 0]
        de = np.array([frame(x + 1e-20j * y, h, m).imag / 1e-20 for y in np.eye(4)])
        T = np.einsum('aij,ib,jc->abc', de.transpose(1, 0, 2) - de.transpose(1, 2, 0), inv, inv)
        T = T[1:, 1:, 1:]
        omega = np.array([[[(T[i, j, k] + T[j, k, i] - T[k, i, j]) / 2 for k in range(3)] for j in range(3)] for i in range(3)])
        check(T, omega - omega.transpose(0, 2, 1))
        check(omega, -omega.transpose(1, 0, 2))
        xi = rng.normal(size=2) + 1j * rng.normal(size=2)

        def fields(x):
            r, a, b = x[1:]
            n = np.array([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)])
            H = sum((u * t for u, t in zip(n, pauli)))
            return (np.cos(2 * r), np.sin(3 * r) * np.cos(r), H)
        F, G, H = fields(x)

        def wave(x):
            f, g, H = fields(x)
            return np.sqrt(frame(x, h, m)[0, 0]) * (f * I + 1j * g * H) @ xi
        psi = wave(x)
        grad = np.array([(wave(x - 2 * y * 0.0001) - 8 * wave(x - y * 0.0001) + 8 * wave(x + y * 0.0001) - wave(x + 2 * y * 0.0001)) / 0.0012 for y in np.eye(4)])
        got = 0.0
        for k in range(3):
            sc = sum((omega[i, j, k] * pauli[i] @ pauli[j] / 4 for i, j in product(range(3), repeat=2)))
            got += -1j * np.sqrt(N) * pauli[k] @ (inv[:, k + 1] @ grad + sc @ psi)
        P = de[1, 0, 0]
        u = -2 * np.sin(2 * r)
        v = 3 * np.cos(3 * r) * np.cos(r) - np.sin(3 * r) * np.sin(r)
        f2 = N * h * (1 + N / 2) * F + N * N * v + N * ((N + 1) * C + P / 2) * G
        g2 = N * h * (-1 + N / 2) * G - N * N * u - N * ((N - 1) * C + P / 2) * F
        check(got, (f2 * I + 1j * g2 * H) @ xi)
print('170 checks of two-channel radial operator against spin derivative passed')
r, mu = s.symbols('r mu', real=True)
x = s.sin(r)
w = -2 * mu * s.cos(2 * r) * x
bb = (s.cos(2 * r) * w - s.sin(2 * r) * w.diff(r) / 2) / x ** 4
assert s.factor(s.expand_trig(bb - mu * (4 * x - 6 / x)).expand().subs(s.cos(r) ** 2, 1 - x ** 2)) == 0
f = 1 + w / x ** 2
assert s.factor(s.expand_trig(3 * f - 1 + bb - 2 - 16 * mu * x + 12 * mu / x).expand().subs(s.cos(r) ** 2, 1 - x ** 2)) == 0
print('extra sector energy density and total density passed')

# Spin projector residue, curvature and chiral resolvent
for _ in range(120):
    n = rng.normal(size=3)
    n /= np.linalg.norm(n)
    k = rng.uniform(0.2, 3)
    p = k * n
    E = rng.uniform(4, 5)
    m = rng.uniform(0, 1)
    dot = lambda u: sum((x * b for x, b in zip(u, pauli)))
    P = E * I - dot(p)
    Pb = E * I + dot(p)
    R = (I - dot(n)) / 2
    check(R @ R, R)
    check(np.trace(R), 1.0)
    check((k * I + dot(p)) @ R, 0.0)
    check(np.linalg.inv(Pb), R / (E - k) + (I - R) / (E + k))
    ga = np.block([[0 * I, P], [Pb, 0 * I]])
    check(np.linalg.inv(ga - m * np.eye(4)), (ga + m * np.eye(4)) / (E * E - k * k - m * m))
    u, v = rng.normal(size=(2, 3))
    u -= u.dot(n) * n
    v -= v.dot(n) * n
    check(1j * np.trace(R @ (dot(u) @ dot(v) - dot(v) @ dot(u))) / 4, n.dot(np.cross(u, v)) / 2)
for sign in [1, -1]:
    for j in range(100):
        lam = sign * (-1) ** j * s.Rational(2 * j + 3, 2)
        assert s.simplify(s.exp(-s.I * s.pi * lam) - sign * s.I) == 0
        H = np.array([[0.75, float(lam)], [float(lam), -0.75]])
        energy = np.hypot(float(lam), 0.75)
        d, V = np.linalg.eigh(H)
        check(V @ np.diag(np.exp(-1j * d * 0.78)) @ V.T, np.cos(0.78 * energy) * I - 1j * np.sin(0.78 * energy) * H / energy)
print('120 Weyl residues, Berry curvatures and Dirac inverses, 200 signed returns and evolutions checked')
a = s.pi / 4
assert s.simplify(s.sqrt(f).diff(r).subs(r, a) - 2 * s.sqrt(2) * mu) == 0
curv = 6 * f - (w.diff(r, 2) + 4 * w) / x ** 2
assert s.simplify(curv.subs(r, a) - 6 + 8 * s.sqrt(2) * mu) == 0
print('quarter-turn lapse derivative and scalar checked')

# Static spherical mass with fixed cosmological constant, c=ell=1
y = s.symbols('y', positive=True)
lapse2 = 1 - 2 * mu * (1 - 2 * y ** 2) / y
mass = y * (1 - (1 - y ** 2) * lapse2 - y * y / 3) / 2
weight = (1 - y ** 2) * (1 - 2 * y ** 2)
assert s.simplify(mass - y ** 3 / 3 - mu * weight) == 0
assert s.simplify(2 * mass.diff(y) / y ** 2 - 2 - 16 * mu * y + 12 * mu / y) == 0
assert weight.subs(y, 1 / s.sqrt(2)) == 0 and weight.subs(y, 1) == 0
assert s.simplify(weight.diff(y).subs(y, 1 / s.sqrt(2)) + s.sqrt(2)) == 0
print('P1 spherical mass, compensation and radial energy constraint passed')
```

</details>
