# How much of a quantum Lagrangian can the scaffolding supply?

**A construction with an exact test for extra information**  
Active reasoning · research supplement to R1516 and *Before the Saddle*

**Reading route.** Sections 1–2 give the common operation. Sections 3–4 specialize it to active space. Sections 5–7 are the core examples of an enlarged domain, with a comparison test, the many-particle extension and the response of a shared scaffold. Section 8 explains where apparent unification can become empty.

A laboratory may determine a particle's local equations extremely well and still lack the information needed to compare that particle across two different localizations. This note builds a model where this happens. It asks what the constraints contribute to the laws and what an experiment could retain from the larger domain.

**Main result.** One derivative and one common mass, restricted by a pair of moving subspaces, give a gauge connection and a position-dependent mass matrix. A single geometric expression measures how much of the original operation leaves the admitted subspaces. Its three parts give gauge curvature, a covariant derivative of the mass link and a scalar potential. This is a conditional reconstruction of familiar terms. The underlying action, admissible subspaces and statistical law of the scaffolding are different ingredients.

**Most useful counterexample.** With the paper's own reference kernel, two different reference separations can give exactly the same fermion Lagrangian and different comparisons of held records. There is also a precise failure. The simplest universal rule gives the same Dirac mass to the charged lepton and its neutral partner if both right slots are included. That rules out this version as a realistic electroweak theory.

### Origin of the question

The available brief's Entry 1039 retrospectively describes the 2024 ideas about the quotient, indistinguishability, complex transformations and a closed path connecting records. Entry 1070 asks for a common cause of the matter and Einstein tensors. Entries 1124 and 1128–1129 ask what varies before the second classical limit, whether a Lagrangian can follow from that variation, and how one deeper construction might support several different inferences. I could verify these later accounts in the supplied files. I did not locate the original 2024 pages. The specific Bloch-arena motivation is later, as the author's provenance correction notes.

The especially important distinction is between the possible scaffold arrangements and the agreeing superposition. The former supply candidates for the conditions of a comparison. For a given preparation and report, the latter specifies which alternatives are combined coherently. Several scaffolds could enter one such comparison. A single scaffold could admit many quantum histories.

## 1. Make the proposal precise

Let $s$ label admissible scaffolding data. For now fix a local rendered patch with spin structure, spacetime derivative and an identification of laboratory operations. Write
$$
V_a(s,x)^\dagger V_a(s,x)=I,\qquad
P_a=V_aV_a^\dagger,\qquad a=L,R.
$$
Each $V_a$ is an isometric inclusion of the states the rendering admits into a common larger internal space. The columns may turn as the scaffold varies. A change of basis in the columns is gauge. A change of the subspace itself can be physical.

Take a common internal multiplicity of free Dirac fields with real mass $\mu>0$, in units $c=\hbar=1$. Restrict the two spacetime chiralities **before variation**,
$$
\Psi_L=V_L\psi_L,\qquad \Psi_R=V_R\psi_R .
$$
The product rule gives exactly
$$
\begin{aligned}
\mathcal L_{\rm red}={}&i\bar\psi_L\gamma^\nu(\nabla_\nu+A_{L\nu})\psi_L
+i\bar\psi_R\gamma^\nu(\nabla_\nu+A_{R\nu})\psi_R\\
&-\mu(\bar\psi_L X\psi_R+\bar\psi_R X^\dagger\psi_L),\\
A_a={}&V_a^\dagger dV_a,\qquad X=V_L^\dagger V_R .
\end{aligned}
$$
The derivative $\nabla$ already contains the spacetime spin connection if needed. Under $V_a\to V_a U_a$, $A_a\to U_a^\dagger A_aU_a+U_a^\dagger dU_a$ and $X\to U_L^\dagger X U_R$. The two coefficients have the required transformation laws. For constant backgrounds the physical mass parameters are the singular values of $\mu X$. For varying backgrounds these are local mass coefficients and need not be pole masses.

**What was saved?** There is no independent matrix-valued gauge potential or Yukawa matrix in the parent fermion action. The price is the constraint. If one varies the free ambient fields first and subsequently discards their other components, there are extra equations and the result generally fails. In a singular direction of mass $m$ the omitted part of the bare mass map has norm $\sqrt{\mu^2-m^2}$. A very light effective particle places a particularly stringent demand on whatever enforces the constraint.

One can impose it exactly with Lagrange multipliers for the orthogonal components. That supplies a well-defined constrained variational example and leaves their physical origin open. If there is a finite energy penalty instead, the exact retained inverse propagator is a Schur complement $D_{PP}-D_{PQ}D_{QQ}^{-1}D_{QP}$. When the inverse omitted block has norm at most $1/\Delta$ the correction is bounded by $\|D_{PQ}\|\|D_{QP}\|/\Delta$ on the regulated subspace considered. This estimate fails near additional light modes.

## 2. One geometrical operation gives three kinds of interaction

Double the ambient space by the two sectors. Write $V=\operatorname{diag}(V_L,V_R)$, $P=VV^\dagger$, and let $J$ swap the two identical ambient copies. Use the standard superconnection convention in which an odd internal map anticommutes with a one-form. The parent operation is
$$
\mathbb D_0=d+\mu J,\qquad \mathbb D_0^2=\mu^2 I.
$$
This is an internal device for combining transport and the mass link. It does not replace spacetime spin matrices. On the admitted states,
$$
\mathbb D=V^\dagger\mathbb D_0V=d+A+\mu T,\qquad
T=\begin{pmatrix}0&X\\X^\dagger&0\end{pmatrix}.
$$
Inserting $P+(I-P)=I$ between the two operations proves
$$
\boxed{\mathbb D^2-\mu^2 I=-V^\dagger\mathbb D_0(I-P)\mathbb D_0V.}
$$
The expression on the right acts on sections, with derivatives also acting on moving projectors. It asks precisely what is lost when each intermediate state must be admissible. Group the left side by form degree.

| Degree | Contribution | Familiar role |
|---|---|---|
| Two | $F_a=dA_a+A_a\wedge A_a$ | Curvature of gauge transport |
| One | $\mu DX$, with $DX=dX+A_L X-XA_R$ | Change of the link between the two hands |
| Zero | $\mu^2(XX^\dagger-I_L)$ and $\mu^2(X^\dagger X-I_R)$ | Failure of the two selected subspaces to coincide |

A **proposed** positive Euclidean cost is the squared norm of this expression. With an ordinary sum of traces and orthogonal form degrees it is proportional to
$$
\int\left[
\|F_L\|^2+\|F_R\|^2+2\mu^2\|DX\|^2+
\mu^4\big(\|I_L-XX^\dagger\|^2+\|I_R-X^\dagger X\|^2\big)
\right]dV .
$$
Here the form norm includes the usual $1/p!$ on degree $p$. This gives the Yang–Mills, scalar gradient and quartic structures. Which norm, which trace over matter, how it arises from the count over scaffolds and whether a Lorentzian quantum theory follows are open. The constant in the potential matters if gravity responds to it.

The motivation for this particular subtraction is that the unconstrained internal operation has square $\mu^2I$. The cost compares the reduced square with that inherited value. An Einstein–Hilbert analogy is helpful as a search principle. It does not prove a curvature-squared cost, or make this expression the spacetime Ricci scalar.

**Important precedent.** Roepstorff's 1998 paper already treats a $U(2)$ exterior bundle with odd doublet, even singlets and a Higgs superconnection. Superconnection curvature actions and projected connections are established mathematics. The specific proposal being tested here is to constrain the matrices by the existing active reference kernels and use the same inclusions in record comparisons. No priority claim is made.

### An exact restriction on the apparent freedom

Put $B_a=(I-P_a)dV_a$. Then
$$
F_a=B_a^\dagger\wedge B_a,\qquad
DX=B_L^\dagger V_R+V_L^\dagger B_R.
$$
For a simple singular value $c=m/\mu$ with $Xv=cu$, $X^\dagger u=cv$, the Cauchy–Schwarz inequality along any direction $\xi$ gives
$$
|\partial_\xi c|\le\sqrt{1-c^2}
\big(\|B_L(\xi)u\|+\|B_R(\xi)v\|\big).
$$
Indeed only the normal component of the other included vector contributes and that component has length $\sqrt{1-c^2}$. Thus the angle $\arccos(m/\mu)$ cannot change faster than the two underlying subspaces bend. If a square $X$ is unitary on a patch, the images coincide, $DX=0$ and $F_LX=XF_R$. Minimizing just the simplest cost could eliminate the independent chiral transport that one wanted to explain.

## 3. Use active space to restrict the subspaces

### The doublet from Paper II's overlap

Use the kernel in “Kernels between centrades” on negative lines of $\mathbb C^{2,1}$. In ball coordinates $z\in\mathbb C^2$, $\|z\|<1$, choose normalized vectors $|z;k\rangle$ with overlap
$$
\langle z;k|w;k\rangle
=\frac{(1-\|z\|^2)^{k/2}(1-\|w\|^2)^{k/2}}{(1-z^\dagger w)^k},
\qquad k=1,2,\ldots .
$$
The holomorphic power expansion has positive coefficients, giving an explicit Hilbert realization by symmetric tensors. It is enough to use this realization for comparisons. The stronger resolution-of-identity integral over all references in the paper needs $k>2$. No such integral is used here. The power $k$ is unrelated to the occupation number of the color labels.

Define the unit Hilbert–Schmidt vector $D_z=|z;k\rangle\langle z;k|$. This removes the phase of the chosen representative. At the origin the coherent expansion begins with $(1-\|z\|^2)^{k/2}(|0\rangle+\sqrt{k}\sum z_j|j\rangle+\cdots)$. The normalized holomorphic derivative of $D_z$ at zero therefore defines an isometry
$$
W_0 e_j=|j\rangle\langle 0|.
$$
At an arbitrary selected reference $p$ use the corresponding tangent frame. Equivariance of the kernel gives the natural invariant connection on the tangent doublet as in Section 7 of *Before the Saddle*. In coordinates centered at $p$, a second reference $q$ has coordinate $z$, with $\|z\|=\tanh\rho$ in the paper's distance convention. The projection is exactly
$$
\boxed{h=W_p^\dagger D_q=\sqrt{k}(1-\|z\|^2)^k z.}
$$
This is a doublet built from a relation between two references. Here $D_q$ is a proposed comparison marker, not a fundamental mixed state of the particle.

### One universal mass on the constrained states

Let $\mathcal K$ denote the Hilbert–Schmidt space just used. Let $b$ be a unit comparison vector in it, initially $D_q$. On the exterior algebra of $\mathcal K$ use
$$
c(b)=b\wedge+\iota_b,\qquad c(b)^\dagger=c(b),\quad c(b)^2=I.
$$
Contraction uses the Hermitian adjoint of exterior multiplication. This is an **internal** exterior algebra. Its degrees do not count the number of particles in the apparatus. Take the same ambient odd space for both chiralities, and choose the two isometries
$$
V_L=W_p,\qquad V_R=c(b)\,\Lambda^{\rm even}(W_p).
$$
The first maps the weak doublet into degree one. The second takes the vacuum and the occupied pair into degrees one and three. The parent mass is still $\mu I$. By wedging and contracting once,
$$
\boxed{X=V_L^\dagger V_R=[h,\widetilde h],\quad
h=W_p^\dagger b,\quad\widetilde h=(-\bar h_2,\bar h_1)^T.}
$$
The same $h$ now enters the fermion mass, its covariant derivative and the scalar potential. In the conventions of Paper II $h$ has hypercharge $-1/2$ and $\widetilde h$ has $+1/2$. If $h$ points along the radius slot, the neutral component couples to the empty slot and the charged component to the pair. Electric charge leaves that choice of $h$ fixed.

For fixed $b$, $A_L=W_p^\dagger dW_p$ and $A_R=\operatorname{diag}(0,\operatorname{tr}A_L)$. Hence the charged weak transition acts only in the doublet. This uses the already selected spacetime chiral carriers. The relative chirality test in *Before the Saddle* still requires its minimal family and anomaly hypotheses. A lone lepton doublet is not a consistent stand-alone gauged chiral spectrum.

**Cross-check on normalization.** With the conventional weak generators $T_3$ and $Y$ on these slots, the positive kinetic traces give $\operatorname{tr}T_3^2=1/2$ and $\operatorname{tr}Y^2=3/2$. A single common coefficient yields $\sin^2\theta_W=1/4$ for this trace. Counting all quarks with the same weight instead gives $3/8$. The construction does not select either trace or a scale of comparison with measured couplings.

### The first failure and its value

Since $X^\dagger X=\|h\|^2I$, both Dirac masses are identical. Three flavor copies with identical maps give no new hierarchy. Omitting the empty slot removes the neutral Dirac term and leaves the charged one, but that omission is a physical assumption. The most general equivariant two-column function of one doublet has the form $[h f_0(\|h\|^2),\widetilde h f_2(\|h\|^2)]$. This follows by looking at the stabilizer of $(r,0)$ and then rotating back. Introducing adjustable functions solely to recover the masses would transfer the original freedom to a different notation.

For a single reference pair the common mass coefficient is
$$
m(\rho)=\mu\sqrt{k}\tanh\rho\,\operatorname{sech}^{2k}\rho .
$$
It vanishes at coincident references and at the infinite-distance limit. Its maximum is at $\tanh^2\rho=1/(2k+1)$, where $m/\mu=\sqrt{k/(2k+1)}[2k/(2k+1)]^k$. This is a **proposed four-dimensional coefficient**, distinct from the five-dimensional Klein–Gordon eigenvalue quoted for $K_k$ in Paper II.

The two-column potential from Section 2 is $4\mu^4(1-\|h\|^2)^2$ up to the common coefficient. In this restricted model it prefers the turning point. At that point the derivative of the radial magnitude of $h$ vanishes. Its kinetic term alone therefore provides no quadratic kinetic energy for a pure change in separation with fixed direction and $p$ fixed. A stiffness of the underlying references or another mode would be needed for an ordinary propagating radial Higgs there. The potential by itself is an inadequate explanation.

### Can exact reference balance still give a nonzero mass link?

For $n$ references $q_i$ with positive shares $w_i$ summing to one, try a direct sum of comparison spaces. Take $W=\bigoplus_i\sqrt{w_i}W_p$ as a column map and $b=\bigoplus_i\sqrt{w_i}D_{q_i}$. Both are isometric in the required sense. Then
$$
h=\sqrt{k}\sum_iw_i(1-\|z_i\|^2)^k z_i.
$$
In the frame of the reference minimizing $\sum_iw_i\log\cosh^2 d(p,q_i)$, differentiation gives $\sum_iw_i z_i=0$. Thus equal distances force $h=0$. Unequal distances can leave a residual, with leading term $-k^{3/2}\sum_iw_i\|z_i\|^2z_i$ for uniformly small displacements. This is a third moment in the displacements. It should not be identified with the active determinant merely because its order is three.

For example $z_1=e_1/5$, $z_2=-4e_1/5$, $w_1=4/5$, $w_2=1/5$ give exact balance and $h=0.096e_1$ for $k=1$. The first derivative selecting the common background vanishes while the comparison carried by the two subspaces remains nonzero. This example uses interior references. Sharp boundary lifts cannot be substituted for normalized interior marker states in this formula.


## 4. What a moving localization changes

The preceding result assumed a fixed comparison vector $b$. Allow it to vary in the common ambient trivialization, with the same rule $V_R=c(b)\Lambda^{\rm even}W$. Put $u=W^\dagger db$. In the ordered right basis (empty, pair), the induced connection is now
$$
A_R=\begin{pmatrix}0&0\\0&\operatorname{tr}A_L\end{pmatrix}
+(\Lambda^{\rm even}W)^\dagger c(b)c(db)\Lambda^{\rm even}W .
$$
The pair-from-empty element of the extra term is
$$
\boxed{(A_R)_{21}=h_1u_2-h_2u_1.}
$$
Apply $c(db)$ to the vacuum first, then take the pair component of $c(b)db$. The reverse entry is the negative conjugate. The diagonal corrections are $\langle b,db\rangle$ and $\langle b,db\rangle+u^\dagger h-h^\dagger u$, respectively. With fixed $p$ and one varying reference $q$ the off-diagonal term reduces exactly to
$$
k(1-\|z\|^2)^{2k}(z_1 dz_2-z_2 dz_1).
$$
Changes of distance or phase along the same complex line give zero. Changes transverse to that line can give a nonzero term. For a moving $p$, use $u=W^\dagger db$, not the full $dh$, since motion of the receiving frame contributes to the latter.

This is a new test of the constraint. The latter term gives a candidate charged mixing between the singlet slots if both exist. A basis rotation along one curve can trivialize a connection. Gauge-invariant tests must use relative transport with the generators and apparatus fixed or a loop. There is no inference of an observed right-handed weak boson. A reasonable demand is that the selected low-energy comparisons obey $h\wedge W^\dagger db=0$ or suppress the corresponding transition probabilities. Randomizing the sign of an amplitude alone does not meet that demand.


### A second construction keeps exactly the same link while blocking this current

Does the moving-marker term force a right charged current in all possible completions? There is an explicit counterexample. The additional room in the admitted-state construction is consequential here.

For a unit vector $v$ with $v^\dagger dv=0$ define the complex-linear isometry
$$
C_v u=\frac1{\sqrt2}
\left(\langle v,u\rangle,\ u\otimes v+v\otimes u-\langle v,u\rangle v\otimes v\right)
\in\mathbb C\oplus\operatorname{Sym}^2\mathcal K .
$$
It obeys $C_v^\dagger C_v=I$, $C_v^\dagger dC_v=0$, and $C_v^\dagger e_0=v/\sqrt2$ with $e_0=(1,0)$. To verify the first two identities decompose $u$ into its $v$ and perpendicular parts. The map sends $v$ to $(1,v\otimes v)/\sqrt2$, and $w\perp v$ to $(0,w\otimes v+v\otimes w)/\sqrt2$. The derivative of the map at fixed argument $v$ vanishes. At fixed $w$ its output is orthogonal to both types of image by $v^\dagger dv=0$ and cancellation of the first component against the $v\otimes v$ component.

There is even a way to avoid rescaling the mass. The coherent formula obeys $\|h\|\le t e^{-t^2}\le 1/\sqrt{2e}<1/2$ with $t=\sqrt{k}\|z\|$. Its weighted averages obey the same bound. Put $y=Wh$ and work in an enlarged comparison space with
$$
W'=(W,0,0)^T,\qquad
v=(\sqrt2\,y,\sqrt2\,\bar y,\sqrt{1-4\|h\|^2})^T .
$$
The second entry belongs to the conjugate space. Its phase variation cancels that of the first, so $v^\dagger dv=0$. With $\widehat W=C_v W'$ one gets
$$
\widehat W^\dagger d\widehat W=W^\dagger dW,\qquad
\widehat W^\dagger e_0=h .
$$
Use $\widehat W$ and the **fixed** marker $e_0$ in the same exterior construction. This preserves the entire doublet and $A_L$, and gives $A_R=\operatorname{diag}(0,\operatorname{tr}A_L)$ even for changing $h$. The additional right transition has disappeared. The construction uses no new fitted coefficient. It changes the underlying inclusion and hence generally changes finite comparisons between localizations. The examples in Sections 5–6 use the original inclusion.

This distinction sharpens what has to be derived. No experiment measuring only the specified frozen coefficients can tell us which rule for moving the records is right. A comparison or selection principle is required. The larger construction is a proof of possibility. The simple equal-mass failure persists.



## 5. A larger domain with exactly the same local dynamics

Here is the direct test of the author's underdetermination idea. Initially hold $W$ fixed, choose $h$ fixed with $a=\|h\|<1$, and allow
$$
b(n)=Wh+\sqrt{1-a^2}\,n,\qquad n\in S^{d-1}\subset(\operatorname{im}W)^\perp .
$$
Choose a real orthonormal family in the complex orthogonal complement, with all mutual inner products real. This example allows general unit markers. Section 5.2 gives a version with the specific coherent states.

For **any smooth variation** $n(x)$ in that sphere, $W^\dagger db=0$ and $\langle b,db\rangle=0$. Consequently $A_L=A_R=0$, $X=[h,\widetilde h]$ is constant, and the reduced fermion action and the three contributions in Section 2 are identical for every such function. Yet the speed squared of the changing included vacuum is $(1-a^2)\|dn\|^2$. The possible extra information can be an entire field of choices rather than a single spare parameter.

### 5.1 What two determinate nodes could compare

Use the same physical apparatus to specify the incoming and outgoing slot bases. For two admitted configurations define $S_{ij}=V_i^\dagger V_j$ when they are compared through the common larger space. On the right slots,
$$
\boxed{
V_R(n_i)^\dagger V_R(n_j)=s_{ij} I_2,\qquad
s_{ij}=a^2+(1-a^2)n_i\cdot n_j .}
$$
This follows by expanding $c(b_i)c(b_j)$ on the vacuum and pair. The effect is absent on the common left subspace. Measuring the same fixed slot in one configuration cannot determine these cross-comparisons.

**Reconstruction test.** A proposed real matrix of phase-calibrated comparisons $S=(s_{ij})$ with unit diagonal can be obtained by this rule iff
$$
\frac{S-a^2\mathbf1\mathbf1^T}{1-a^2}
$$
is positive semidefinite. Its rank is the smallest number of real ambient directions needed for $n$. Necessity follows by taking inner products. Sufficiency follows by factoring the positive matrix into a real Gram matrix. Pairwise checks alone can fail. For example at $a^2=1/2$ three comparisons all equal to zero satisfy the pair bounds, but the required three unit vectors would all have to be antipodal to one another. The matrix has a negative eigenvalue. This is a literal compatibility test on a set of reports.

For a pair, $2a^2-1\le s_{ij}\le1$. In unrestricted real dimension the smallest possible magnitude is $\max(0,2a^2-1)$. This bound links a mass coefficient $a=m/\mu$ to the amount of distinguishability this particular hidden structure could carry, if $\mu$ is fixed separately. A sign requires an interferometric phase convention. Absolute visibilities alone cannot reconstruct the signed Gram matrix.

**Which experiment is being described?** A comparison through the larger space is an added operational rule. Moving continuously under the reduced equation and then bringing everything back with all record differences erased predicts no extra visibility loss here. Repeatedly projecting onto a smooth changing ray also gives unit limiting survival probability along a finite interval, since each probability loss is second order in the step. A direct overlap of two alternatives that leave different final records is a different operation. If all accessible instruments couple only to the identical reduced fields, the hidden alternatives are operationally redundant for them. Existence of a larger mathematical space alone gives no empirical evidence of an extra physical domain.

### 5.2 Two genuinely active references with the same fermion law

At $k=1$ on a fixed real radius line, $h=r(1-r^2)e_1$. Set
$$
r_1=1/5,\qquad r_2=\frac{\sqrt{97}-1}{10}.
$$
They satisfy $r_1^2+r_1r_2+r_2^2=1$ and give **exactly** $h=0.192e_1$ at both references. The time-independent and spatially uniform fermion Lagrangians are identical. For unit pure-projector markers, however,
$$
s=\langle D_{r_1},D_{r_2}\rangle
=|\langle r_1;1|r_2;1\rangle|^2
=\frac{(1-r_1^2)(1-r_2^2)}{(1-r_1r_2)^2}
\simeq0.30751157.
$$
The cross-overlap of the two **right** inclusions is $sI_2$. This follows again from the wedge calculation because their $h$ vectors coincide. The left inclusions coincide exactly.

This example fixes the receiving reference $p$ and compares two possible assignments of the surrounding reference $q$. It does not assert that either is selected by the same full gravitational stationary law. It is a concrete case where a mass measurement and the entire local fermion propagation law underdetermine a cross-localization comparison. A decision to use the projector marker rather than the coherent ket matters. The latter has an overlap of magnitude $\sqrt s$. This choice deserves its own physical test.

## 6. From one quantum to a field and an agreeing superposition

For a laboratory record $R$ of finite extent let $C_\gamma$ map a common preparation into the larger final record space along alternative $\gamma$. Let $E_R$ be the positive effect representing the accepted cluster. The following is a finite quantum realization of a joint comparison,
$$
p(R)=\left\|E_R^{1/2}\sum_\gamma a_\gamma C_\gamma|\psi_{\rm in}\rangle\right\|^2
=\sum_{\gamma,\eta}\bar a_\eta a_\gamma
\langle\psi_{\rm in}|C_\eta^\dagger E_R C_\gamma|\psi_{\rm in}\rangle .
$$
The matrix in this sum is a Gram matrix. Hence the result is nonnegative even though the individual real pair contributions can be negative. For normalized probabilities one also needs a normalized output and a complete collection of effects, or an explicit conditioning denominator. Arbitrary separately normalized path maps do not guarantee that. This uses the quantum norm rule, already addressed conditionally in Paper I. It does not derive the action phase or the norm rule from the scaffold alone.

A record at each end can be sharp enough to fix a measurement site without selecting every intervening location. An unresolved variable gets summed coherently if the final state carries no distinguishing information about it. A distinguishing record elsewhere reduces the cross term even when the local detector reports the same pixel. The point of the joint construction is to determine that overlap from the scaffold when possible. One should not infer coherence merely from ignorance of a variable.

For an equal-amplitude two-route comparison with a real surviving overlap $s$, the complementary output probabilities are $(1\pm s\cos\Delta\phi)/2$. In the example above a single right-sector marker would yield visibility $0.3075$ if retained and unit visibility if both alternatives leave the identical marker. Any actual erasure protocol must account for its other outcomes.

### Extension to many fermions

Now use the exterior powers of the **one-particle state space**. This second exterior algebra implements exchange statistics. It is separate from the earlier two internal slots. For occupied orthonormal modes $\phi_i$ and $\chi_j$ the Slater overlap is the determinant of $\langle\phi_i|V_s^\dagger V_{s'}|\chi_j\rangle$. Identical occupied orbitals in a common spectator system supply a factor one. There is no multiplication by the number of atoms anywhere in the room unless their joint states actually differ.

If exactly $N$ orthogonal occupied modes each see the same comparison $s$ and all others agree, the visibility magnitude becomes $|s|^N$. In the explicit active pair the one-, two- and four-mode factors are about $0.30751,0.09456,0.00894$. This is an overlap of prepared modes at comparison time. A massive Dirac particle need not stay in a chiral subspace during propagation.

For a state with indefinite occupation of the affected modes, the comparison on fermionic Fock space has the particularly simple form
$$
\boxed{\mathcal C(s)=\langle s^{\widehat N_{\rm affected}}\rangle
=\sum_{n\ge0}p_n s^n.}
$$
The equality assumes one-particle contraction $I$ on spectators and $sI$ on the affected subspace. Thus if the overlap can be varied and calibrated one can read occupation statistics beyond the mean. Two states with mean one, one always containing one affected fermion and the other having equal probabilities of zero and two, give $s$ and $(1+s^2)/2$. Their difference is $(1-s)^2/2$. The latter statistics can arise in a fixed-total-particle state by transferring occupants to spectator modes. This test needs no superposition of total charge sectors.

For infinitely many modes a product can vanish. For $0<s_i\le1$ the diagonal product stays nonzero exactly when $\sum_i(1-s_i)$ converges. A continuum quantum field also needs a vacuum, a regulator and a test of compatible representations. The finite-mode determinant is not a construction of the full interacting vacuum.

### A state-level version of the second limit

For smoothly nearby alternatives with $n_i\cdot n_j=\cos\theta$, the visibility in the identical $N$-mode case has a joint limit
$$
\left[a^2+(1-a^2)\cos(u/\sqrt N)\right]^N
\longrightarrow \exp[-(1-a^2)u^2/2].
$$
On the other hand, a spectator sector contributes identically one at every $N$. The amount of matter alone cannot specify what becomes a determinate node. What counts is the number, contrast and correlations of comparisons actually carrying a difference. This is a concrete version of the requested “vast extension” idea. It does not assume that every possible scaffold is a physically coherent alternative.


## 7. The stronger distinction appears when the scaffolding responds

The two radii in Section 5.2 have the same mass. Now probe each arrangement by increasing its reference distance $\rho$ in the same orientation using the same invariant metric. Use real radial motion and hold $p$ fixed. The comparison generates no extra connection along this motion. Yet

$$
\frac{1}{\mu}\frac{dm}{d\rho}=(1-r^2)(1-3r^2)
=\begin{cases}
+0.844800 & r=r_1,\\
-0.292717\ldots & r=r_2 .
\end{cases}
$$

Thus even if the two arrangements have **identical frozen particle actions for every particle state**, the force those states exert on a movable reference can differ in magnitude and sign. In the mass sector the scalar source for the distance coordinate is proportional to $m'(\rho)\bar\psi\psi$. A comparison of signs needs a common convention for an increase of distance. A sign flip of a completely isolated fluctuation variable has no physical content. The unequal magnitudes already distinguish equal, independently calibrated displacements.

This addresses the common-cause question in Entry 1070 more directly than counting hidden variables. If a change in a gravitationally selected variable also moves a reference distance, the source can involve the derivative of a mass even where the measured mass gives no indication of that derivative.

### Recover an interaction from a shared constraint

Suppose a real scaffold displacement $\xi$ affects several such sectors with profiles $\delta\rho_i=L_i\xi$. Expand a stable **Euclidean** scaffold cost to $\langle\xi,K\xi\rangle/2$ with $K>0$ after removing any gauge directions. Keep the linear matter coupling, with
$$
J=\sum_i L_i^\dagger [m'_i\bar\psi_i\psi_i].
$$
In the Gaussian model both stationarity and normalized integration yield the same induced term
$$
\boxed{\Delta S_{\rm matter}=-\tfrac12\langle J,K^{-1}J\rangle .}
$$
The integral also has a determinant if $K$ varies with the remaining fields. The expression is exact for the linear Gaussian model and the leading exchange term for a more general expansion. A quadratic matter coupling from $m''$ can contribute even when $m'=0$. It must be retained for a fluctuation calculation at the turning point.

The parent particle theory can therefore be quadratic and the jointly reduced theory interactive. A local stiffness gives a local four-fermion term at this order. A differential stiffness gives a propagator for the response. The same single scalar mode requires the matrix of exchange coefficients for a common profile to be an outer product. Thus $C_{12}^2=C_{11}C_{22}$ for two real couplings in that case. A kernel with $d$ independent common modes has rank at most $d$ at fixed momentum in a translation-invariant linear model. The laws of the scaffold impose consistency conditions across interactions. A measurement that required higher rank would exclude the corresponding simple model.

Nothing identifies this variable with the physical Higgs, a graviton or an extra force yet. Taking $\xi$ as an ordinary dynamical field, as a statistically conditioned variable, or as a coherently summed degree of freedom gives different predictions in real time. The static calculation alone does not select among them.

### What Law I would have to vary

If a scaffold $s$ gives both $g(s)$ and $V(s)$, the variation of the matter action contains contributions from the metric, the induced connections, the mass link and any changing endpoint comparisons. Schematically,
$$
\delta_s S_{\rm m}=\tfrac12\int\sqrt{|g|}\,T^{\mu\nu}\delta_s g_{\mu\nu}
+\sum_a\langle j_a,\delta_s A_a\rangle
-\mu\int\sqrt{|g|}\,(\bar\psi_L\delta_s X\psi_R+\mathrm{h.c.})+\cdots .
$$
The first term uses the Hilbert stress at fixed remaining arguments. In a closed-time quantum treatment the source should follow from a specified variation of that generating functional. A conditioned transition amplitude is not automatically a real conserved source.

For two scaffold variations with the same metric variation to give the same response **from the matter part alone**, that response must vanish along the kernel of the metric map's derivative. In finite dimensions this criterion is also sufficient for a linear response to factor through its image. A nonzero force along a variation leaving $g$ unchanged is a separate scaffold equation. It cannot simply be relabeled as extra stress. At a stationary solution the variation of the total action in such a direction cancels. If the internal variables relax uniquely, a second derivative of the reduced action contains the Schur complement
$$
S_{gg}-S_{gs}S_{ss}^{-1}S_{sg}
$$
in local coordinates separating the free metric directions from the remaining scaffold. Gauge zero modes, branches, boundary terms and conservation need attention. The first derivative of a fully stationary action already obeys the envelope theorem. Adding the entire relaxed response to that first derivative again would double count.

## 8. What prevents a purely formal unification?

Any smooth collection of connections and strictly submaximal mass matrices can be hidden in enough arbitrary dimensions on a local patch. This provides a control for the more restricted construction above.

For $\|X\|<1$ form $G=\left(\begin{smallmatrix}I&X\\X^\dagger&I\end{smallmatrix}\right)$, $H=\sqrt G$ and
$$
B=\begin{pmatrix}A_L&dX/2\\dX^\dagger/2&A_R\end{pmatrix},\qquad
C=H^{-1}(B-H\,dH)H^{-1}.
$$
Since $B+B^\dagger=dG$, $C$ is anti-Hermitian. Choose $U^\dagger U=I$, $U^\dagger dU=C$. To see local existence, write $C=\sum_{j=1}^J c_j T_j dx^{\nu_j}$ in constant anti-Hermitian generators with real coefficients. Stack blocks $\sqrt{(1/J\pm c_j/L)/2}\exp(\pm Lx^{\nu_j}T_j)$ for a constant $L>J\max|c_j|$ on a bounded patch. Direct differentiation verifies the two identities. Then $[V_L,V_R]=UH$ realizes the desired data since its Gram matrix is $G$ and its matrix of derivative overlaps is $B$.

This explains why a universal fitting theorem alone cannot be the achievement. More informative tests were the forced equal masses, the constraint on the moving mirror current, the positive-semidefinite comparison test, and the rank of the induced interaction. Those statements eliminate options.


### Flavor as a sharper test of how much was really explained

There is a second control within the exterior model itself. With the fixed-marker kinetic rule let the generation factor in the left sector be included by $U=(I,0)^T$ in a doubled family space. Use independent constant isometries
$$
T_i=\begin{pmatrix}Y_i\\\sqrt{I-Y_i^\dagger Y_i}\end{pmatrix},\qquad i=0,2,
$$
for the two right slots, with any two contraction matrices $Y_i$. Tensor the left columns with $U$ and the right columns with their respective $T_i$. The two right columns are already orthogonal and have no off-diagonal connection. Their kinetic terms remain unchanged. The link becomes
$$
X=[h\otimes Y_0,\ \widetilde h\otimes Y_2] .
$$
Thus conventional unequal Yukawa matrices and mixing can be realized with a common bare scale. Orthogonality to the neutral family space can remove the neutral Dirac term. Importantly, this realizes **every** contraction, including the wrong ones. A genuine simplification requires $Y_i$ to be inferred from the same held comparisons used elsewhere. This calculation neither explains three generations nor predicts their angles. It distinguishes a serious problem for the minimal model from an obstruction to the whole approach.



### Priority for the next paper

1. Start from an explicit record configuration and a rule selecting exactly which columns are admitted. Determine whether a fixed comparison vector is stationary or whether allowed motions generate an unwanted charged mirror transition.
2. Require the same rule to select the flavor spaces. Test a family with both neutral and charged masses before choosing any separate couplings. Disprove or repair the equal-mass obstruction using independent evidence about which records can be shared.
3. Derive a response operator $K$ from the same scaffold selection functional that fixes the reference. Compute its physical null directions and its coupling to two matter sectors. Compare that response with what the held-node interference calculation requires.
4. Reproduce the analysis when the metric and the matching of apparatus operations emerge as well. A finite spinor calculation on a supplied patch, even one with a successful interaction, is still short of this target.

The individual and joint questions now differ sharply. The frozen particle Lagrangian describes motion with the reference held. A proposed deeper theory must also describe how localizations are compared, which distinctions survive into a determinate record and what changes the conditions of the next experiment.

### Sources and verification

The manuscript inputs are Paper II's “Kernels between centrades” and “Three names”, the network paper's “Two limits”, the records paper and the entries named above, all from the supplied working set. The preceding supplement *Before the Saddle* covers the geometrical connection and one-family anomaly tests.

- [G. Roepstorff, *Superconnections and the Higgs Field*](https://arxiv.org/abs/hep-th/9801040), particularly Sections 2–3 and the $U(2)$ discussion, is the closest direct precedent for the exterior construction.
- [*Noncommutative Geometric Gauge Theory from Superconnections*](https://arxiv.org/abs/hep-th/9602159) gives prior work on geometric gauge and Higgs actions.
- [Massamba and Thompson, *The Universal Connection and Metrics on Moduli Spaces*](https://arxiv.org/abs/math/0311198) gives background on universal connections.
- [Arkani-Hamed and Schmaltz, *Hierarchies without Symmetries from Extra Dimensions*](https://arxiv.org/abs/hep-ph/9903417) is a different physical example of using overlaps to explain couplings.
- [Baez and Huerta, *The Algebra of Grand Unified Theories*](https://arxiv.org/abs/0904.1556) and [Bilal, *Lectures on Anomalies*](https://arxiv.org/abs/0802.0634) supply standard representation and quantum consistency context.

The companion script checks explicit finite matrices, coherent kernels, reference balance, response derivatives, record comparisons, occupation factors and the Gaussian exchange calculation. It tests examples of the derivations. It does not compute an empirical fit, a chiral path integral or the dynamical selection of the proposed constraints.

