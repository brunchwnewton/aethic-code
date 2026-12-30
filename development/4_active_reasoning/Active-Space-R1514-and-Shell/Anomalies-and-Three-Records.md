# Anomaly cancellation and three records in active space

**A derivation for Papers I, II and the paper on records · R1514**

There are two distinct questions. Can the proposed frame freedom act consistently as a quantum gauge symmetry? Can a three-dimensional record space be used to generate three genuinely different flavor directions? The first has a substantial answer within the exterior-algebra assumption. The second has a concrete conditional construction with a sharp failure test.

Read alongside *Ortho-Charge-and-Handedness.md*. Conventions are $Q=T^3_L+Y$, one left Weyl field counts positively, and a right Weyl field can equivalently be counted as its left conjugate. The space with three complex components has signature $(2,1)$ before selecting a reference. Its defining complex dimension, the number of colors and the number of replicated generations must be distinguished throughout.

## 1. What an anomaly tests

A classical change of frame can preserve every term in a classical action yet fail to preserve the quantum measure. For ordinary four-dimensional chiral fermions the local gauge test in Hermitian-generator conventions is proportional to
$\operatorname{Tr}_{L-R} A\{B,C\}$. The mixed gravitational test for an Abelian generator is $\operatorname{Tr}_{L-R} A$. Exact numerical factors do not affect their vanishing. These are consistency conditions assuming ordinary four-dimensional chiral quantum matter, not a derivation of its quantization. Canceling these coefficients also does not solve the metric field equations.

Paper II's “Charges in thirds” already records the count $n(2k-3)=3$. It deserves a proof, because it says which premise supplies the three. A lepton doublet has $Y=-1/2$ and its right singlets have $0,-1$. A shifted doublet at level $k$ has $y=k/3-1/2$ and right singlets $y\pm1/2$. With $n$ copies of the shifted doublet the weak mixed coefficient, ignoring a common index, is

$$
\mathcal A_{22Y}=-\tfrac12+n y.
$$

A doublet of general hypercharge $y$ with these singlets contributes $2y-(y+1/2)-(y-1/2)=0$ to the mixed gravitational trace and
$2y^3-(y+1/2)^3-(y-1/2)^3=-3y/2$ to the cubic trace. Thus

$$
\mathcal A_{YYY}=-\tfrac32\mathcal A_{22Y},\qquad
\boxed{n(2k-3)=3}.
$$

The positive integer solutions are $(2,3)$ and $(3,1)$. The second is a mirror-like completion. Choosing the observed fractional shift $k=2$ forces three copies within this spectrum. If the fractional shift is freed, the same condition permits $y=1/(2n)$. Thus the denominator three supplied by the active determinant convention is doing essential work.

The remaining familiar tests also have short explanations. For fundamental color carried equally by the two hands, the pure color coefficient is proportional to $2-1-1$, and the mixed color coefficient to $2y-(y+1/2)-(y-1/2)$. Both vanish. A single traceless generator has zero trace in the other mixed tests. There is no local cubic weak anomaly in doublets. There are four left weak doublets per usual family counting colors, so the usual mod-two global $SU(2)$ test on spin spacetime passes. This is not an audit of every global anomaly on exotic spacetime structures or of extra fields. All of this works one family at a time. Replicating it any number of times preserves the cancellations.

## 2. A stronger route from gravity to the gauge group

Start one step earlier than Paper II. Allow independent **unitary** changes of the two lift slots and the three hidden factor slots, without imposing the joint determinant condition. Let $V=E\oplus F$ have dimensions $2+3$, where $F=pC$ in the paper. Take a block generator $H$ and its natural exterior action $d\Lambda(H)$, with zero charge on the empty state. Use $\Lambda^{\rm odd} V$ as the 16 independent left Weyl fields, including left conjugates of the right states. Do not count the conjugate half again.

Each fundamental slot occurs in eight odd subsets. It follows that

$$
\operatorname{Tr}_{\rm odd} d\Lambda(H)=8\operatorname{tr}_V H .
$$

**Conditional reconstruction.** With this natural lift and no additional anomaly-canceling sector, the maximal connected subgroup of $U(2)\times U(3)$ passing the mixed gravitational trace condition is

$$
\boxed{S(U(2)\times U(3)).}
$$

Indeed the infinitesimal condition is $\operatorname{tr}H_E+\operatorname{tr}H_F=0$. Integrating gives the joint determinant-one condition in the connected group. For phases common to each block, $2h_E+3h_F=0$. Normalizing $h_E=-1/2$ gives $h_F=+1/3$. For the photon the lift eigenvalues are $0,-1$, so equal color slots must again carry $+1/3$. This supplies an independent reason for the same relative phases the paper obtains from determinant one. It selects an allowed Lie algebra, without requiring every allowed turn to be gauged.

**Essential caveat.** This uses the ordinary exterior action. Adding a common charge offset to the 16 left fields changes the trace. In particular a centered spin lift opens a consistent additional Abelian direction, related to the old ortho-charge question. The definition of the vacuum slot has observable implications.

## 3. The active cubic and the disappearance of the gauge cubic

There is a single determinant identity behind the local cancellations. In complex dimension $d$, let $h_i$ be eigenvalues of a generator $H$. On an occupation subset $S$ define the centered action

$$
\widehat H=d\Lambda(H)-\tfrac12\operatorname{tr}H\, I,\qquad
\widehat h_S=\sum_{i\in S}h_i-\tfrac12\sum_i h_i .
$$

For odd $d$ the signed character is

$$
\begin{aligned}
\mathcal C_d(t)
&=\operatorname{Tr}_{\rm odd} e^{t\widehat H}
 -\operatorname{Tr}_{\rm even} e^{t\widehat H}\\
&=\prod_{i=1}^d 2\sinh(t h_i/2)
=t^d\det H+O(t^{d+2}).
\end{aligned}
$$

**Proof.** Choosing a term in each difference of exponentials is choosing a subset. The sign is positive precisely for odd subsets. Complementation interchanges the two halves and negates every centered eigenvalue. For each odd power the odd trace is therefore half the derivative of $\mathcal C_d$ at zero. The identities extend to arbitrary complex matrices by polynomial continuation at each order.

| Fundamental slots | Odd trace of $\widehat H$ | Odd trace of $\widehat H^3$ | First possible odd moment |
|---|---:|---:|---:|
| 3 | 0 | $3\det H$ | 3 |
| 5 | 0 | 0 | $\operatorname{Tr}_{\rm odd}\widehat H^5=60\det H$ |

For a traceless three-by-three active matrix $X$, the three-slot formula gives

$$
\frac13\operatorname{Tr}_{\rm odd}(d\Lambda X)^3
=\det X=D_3(X).
$$

For the five-slot family the cubic trace is identically zero for *every* centered generator. Expanding the polynomial at $aA+bB+cC$ gives all the mixed symmetric cubic traces too, even for noncommuting matrices. For a traceless fundamental generator the centering term vanishes. Thus **the group surviving the mixed gravitational trace in §2 also passes all the local cubic tests**. For the $2+3$ split the character factorization shows the mechanism explicitly. A factor starting at order two multiplies one starting at order three.

This is the most direct connection here to the active cubic. A cubic invariant on three slots can remain available to geometry while the chiral matter representation makes its cubic gauge coefficient vanish. Algebraically one can insert $0_2\oplus X$ into the formula. Identifying a physical gauge generator with a general $J$-self-adjoint active matrix requires an extra map. The color factor space and the space on which $X$ acts have different jobs, and a noncompact $SU(2,1)$ is not the compact color group. Nor is a nonzero invariant polynomial itself a quantum inconsistency. An anomaly depends on the spectrum and the gauging. This character argument is a way of seeing standard spinor-representation cancellations in the paper's variables.

## 4. The second charge is where the empty state matters

Centering the generator $0_2\oplus(2/3)I_3$ gives $2k/3-1=B-L$. Together with the traceless hypercharge generator this spans the two Abelian directions of the centered block algebra. Electric charge and $Q_{\rm o}=Q-(B-L)$ are another pair of labels after the weak direction is chosen. The character identity proves all mixed local anomaly cancellations for the centered algebra, including those involving $B-L$.

For the usual hypercharge spectrum one can simply remove the sterile singlet without spoiling any Standard Model anomaly. Its ordinary gauge charges vanish. Gauging an independent $B-L$ is a different test. In left-minus-right notation without $N_R$,

$$
\mathcal A_{\rm grav,\,B-L}=\mathcal A_{(B-L)^3}=-1
$$

per family. The right singlet of $B-L=-1$ supplies $+1$ in each trace. Thus minimal gauging of the proposed independent charge would favor a state invisible to the usual gauge fields. Unbroken $B-L$ forbids Majorana masses. Breaking it, or adding other chiral states, changes the inference. A global label is a weaker hypothesis than gauging it.

There is a parallel conditional test if one tries to gauge an independent family $SU(3)_F$ with each species in a fundamental triplet for both hands. The cubic coefficient is $6+2-3-3-1=1$ without the right neutrino triplet and zero with it. The mixed $SU(3)_F^2Y$ trace vanishes, and the mixed $SU(3)_F^2(B-L)$ trace needs the same completion if $B-L$ is gauged. This example has precedents and **assumes three families**. For larger fundamental $SU(n)_F$ with $n\ge3$ the same multiplicity cancellation works. An anomaly test of this kind cannot select three generations.

## 5. When three eigenvalues become flavor information

A single matrix $X$ has characteristic polynomial $t^3-\frac12\operatorname{tr}(X^2)t-\det X$ if traceless. Its roots can permute without changing any invariant. An indefinite self-adjoint matrix need not even have three real eigenvalues. Physical mass squares need a positive form and an assignment of states. If two mass operators are functions of a single Hermitian operator they commute. Relabeling its three roots cannot supply a physical CP phase.

There is a more informative alternative. Use the *same three records* to form two differently weighted means. It sharpens the cycle discussed in “Mixing and the order of three” in the paper on records.

### A factorization valid before and after selecting a positive form

Let $V=(Z_1,Z_2,Z_3)$ with null columns for $J=\operatorname{diag}(1,1,-1)$. For any nonsingular Hermitian form $h$ set

$$
G_h=V^\dagger h V,\quad
A=V\operatorname{diag}(a_i)V^\dagger h,\quad
B=V\operatorname{diag}(b_i)V^\dagger h,\qquad
\Delta_{ij}=a_i b_j-a_j b_i .
$$

Here $a_i,b_i$ are real. Then

$$
\boxed{\frac{\det[A,B]}{2i}
=\det G_h\,
\Delta_{12}\Delta_{23}\Delta_{31}\,
\Im(G_{12}G_{23}G_{31}).}
$$

**Proof.** The commutator is $VKV^\dagger h$ with $K_{ij}=\Delta_{ij}G_{ij}$. Its diagonal is zero. The only surviving permutation products are the forward and reversed three-cycles. They give the difference of a complex number and its conjugate. The outer factors give $\det G_h$. The polynomial identity includes dependent columns.

**In the original active form.** Write $X_i=Z_i Z_i^\dagger J$ and let $D$ be the symmetric polarization of the cubic of Paper I. Then $\det G_J=-|\det V|^2=6D(X_1,X_2,X_3)$ and $\Gamma=\Im\operatorname{tr}(X_1X_2X_3)$. Hence exactly

$$
\boxed{\frac{\det[A,B]}{2i}
=6D\,\Gamma\,\Delta_{12}\Delta_{23}\Delta_{31}.}
$$

The commutator is traceless, so $\operatorname{tr}[A,B]^3=3\det[A,B]$. The apparent sixth-order comparison in the paper on records is now a product of **the cubic and the oriented part of Paper I's triangle**, times the relative weights. This is an algebraic identity in the supplied model. The indefinite version alone has no interpretation as a CKM observable.

**On selecting a reference.** For $T^\dagger JT=-1$, flip the negative line with $h_T=J+2JT T^\dagger J$. This gives a positive form. In its adapted basis $T=(0,0,1)$ it is $I$. Normalize the null representatives with $T^\dagger J Z_i=-1$, so $Z_i=(z_i,1)$, $|z_i|=1$. Now $G_{h_T,ij}=G_{J,ij}+2$ entry by entry and $\det G_{h_T}=-\det G_J$. One must recompute the triple phase. Substituting positive weights gives two positive operators. Reading them as mass-squared operators is a proposal. For such a reading with nondegenerate spectra, dividing the absolute determinant by twice the products of the three eigenvalue gaps in each sector gives the absolute value of the conventional Jarlskog invariant.

This makes the requirements transparent. Three independent columns are needed. The triangle must have an orientation visible to the chosen form. The ratios $a_i/b_i$ must be pairwise distinct when $b_i>0$. Geometry without differential weighting fails, as does differential weighting with real overlaps. If each sector is **independently** centered at the same reference, the corresponding means are block diagonal in $2+1$ and the determinant of their commutator vanishes. The common balance of their sum is a weaker condition.


### Exact example with the reference chosen by the same records

Take $-1\le t\le1$ and

$$
z_1=(1,0),\qquad
z_{2,3}=\left(-\tfrac12\pm i\tfrac{\sqrt3}2t,\ 
\pm\tfrac{\sqrt3}2\sqrt{1-t^2}\right).
$$

These are unit vectors with sum zero. For equal total weight the origin is balanced. Choose $a=(1,2,3)/4$, $b=(3,2,1)/4$, so every record has total weight one, yet the two lifts of the weighting differ. The product of the three minors is $1/32$.

Each forward cyclic entry of $G_{h_T}$ is $1/2+i\sqrt3\,t/2$. Each corresponding entry of $G_J$ is $-3/2+i\sqrt3\,t/2$. Direct substitution gives

$$
|\det V|^2=\frac{27}{4}(1-t^2),\qquad
\Gamma_J=\frac{3\sqrt3}{8}t(9-t^2),\qquad
\Gamma_{h_T}=\frac{3\sqrt3}{8}t(1-t^2).
$$

The positive determinant divided by $2i$ is therefore
$\frac{81\sqrt3}{1024}t(1-t^2)^2$. At $t=0$ all records are real. At $|t|=1$ they lose rank. The largest absolute value of the **unnormalized determinant** occurs at $|t|=1/\sqrt5$. This is not a prediction of a mixing angle. At $t=1/2$ the two determinants divided by $2i$ are approximately $-0.44956$ before and $+0.03853$ after selecting the positive form. Independent diagonalization of the positive pair gives $|J_{\rm mix}|=0.05920$ in this example. This is an existence test, far from a quark fit. In fact the two spectra here are identical as unordered lists because of the deliberate symmetry of the weights.

**Why this example is useful.** Complex conjugating all records reverses the invariant while leaving both spectra, the common balanced reference, the determinant magnitude and all pairwise overlap moduli alone. No prescription based exclusively on those data can recover the sign. A differentiating measurement must retain an oriented three-record comparison. A symmetric rule assigning all three equivalent records the same weight in each sector would kill the effect. The sector-specific weighting is the missing dynamics.

### What would count as progress on generations?

If the *whole* family space is the image of these three active components with no additional copies, its rank is at most three. A nonzero commutator determinant requires all three. Thus rank three is necessary and sufficient for the dimension **under that image assumption and a nonzero three-state CP signal**. Rank three alone does not guarantee the signal. An arbitrary extra spectator sector or a replicated representation evades the proposed upper bound.

A concrete next test is to specify the two weights using charge-sensitive records upstream of mass fitting. Any assignment depending on the same scalar by a common proportionality fails. So does an assignment extracted only from the symmetric individual data of the example. A successful rule must distinguish the sectors while keeping their combined reference stationary. It should then predict spectra and normalized mixing together. The quark CP invariant provides a measured target. Extending the test to neutral leptons requires distinguishing oscillation phases from possible Majorana phases.

## 6. Proposed text for the papers

**Paper II, after “Three names”**

> The joint determinant condition has an independent interpretation. With the ordinary exterior action, the independent left Weyl fields are the odd half of the five-slot algebra. Their linear trace is eight times that on the slots. Cancellation of the mixed gravitational anomaly therefore requires the joint generator to be traceless. For a traceless generator with eigenvalues $h_i$ the difference of the two parity characters is $\prod_i 2\sinh(th_i/2)$. It starts at order five, so all symmetric cubic gauge traces on the odd half vanish as well. The argument is conditional on this spectrum and on the charge of the empty slot. It works separately for every generation.

**Paper on records, after “Mixing and the order of three”**

> For two sums of the same three null records with real weights $a_i,b_i$, the determinant of their commutator divided by $2i$ is $6D\Gamma\prod_{\rm cyc}(a_i b_j-a_j b_i)$, with the cubic and oriented triangle of Paper I. Indeed, factoring out the three columns leaves a zero-diagonal matrix whose determinant contains just the two cycles. A positive mass interpretation needs a positive inner product. The same factorization then uses the Gram determinant and the triangle for that new inner product. Balance of the total can coexist with a nonzero cycle.

## Sources and checks

The companion script verifies the character coefficients, mixed traces with noncommuting generators, the two possible integer completions and near misses, general complex triples, the balanced examples, and the independent mixing quartet. These computations check algebra. No physical model of particle masses was fitted.

- [A. Pich, The Standard Model of Electroweak Interactions, appendix C.1](https://arxiv.org/abs/hep-ph/0502010).
- [E. Witten, An SU(2) anomaly](https://doi.org/10.1016/0370-2693(82)90728-6).
- [Baez and Huerta, The Algebra of Grand Unified Theories](https://arxiv.org/abs/0904.1556).
- [Heeck, Unbroken B−L Symmetry](https://arxiv.org/abs/1408.6845) and [Hošek, A model that underlies the Standard model](https://arxiv.org/abs/1606.03292) for related model choices.
- [C. Jarlskog, Physical Review Letters 55, 1039](https://doi.org/10.1103/PhysRevLett.55.1039) and [Particle Data Group, CKM quark-mixing matrix](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-ckm-matrix.pdf).

The aim of this note is to connect the paper's own constructions to known consistency tests. It makes no literature-priority claim.

