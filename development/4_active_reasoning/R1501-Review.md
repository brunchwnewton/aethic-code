# R1501 | What a mixed rendering can explain

**Technical review for Ajax Benander and the paper editor · 27 December 2026**

I used the TeX and PDF versions in `Archive.zip` and the brief through Entry 1182. The archive contains eleven paper pairs. The separate weak-sector memo, notes 10 and 11, and the reported 83-check suite were absent. I checked the critical passages against the mathematics and ran the independent calculations at the end of this note. I did not certify every theorem or the edit history. Line numbers below refer to the supplied TeX. The papers remain unchanged.

**The most useful result is in §5.** The averaged cost in Paper I splits exactly. Its oscillation before averaging contains the ray response used to define the proposed weak angle in Paper II. The strength of a particular time harmonic measures how much the ray participates in the selected turn.

**Editorial verdict.** Keep the angle calculation, the endpoint account of flavor, the matter example and the revised distinction between scales on events and on lifts. Rewrite Proposition 17 before circulating it. The strongest new question is whether the same physical change of localization could affect the two sectors in different ways. There is already a way to disprove one simple version of that idea.

| Passage | Verdict | Priority change |
|---|---|---|
| II, Proposition 30(d), pp. 34–35 | Correct as an ensemble identity | State the order of averaging, the equality case and the observable |
| II, paragraph on counting the two components | Useful pure identity | Separate the original cubic from the deformed angle |
| *Unitarity in Response to Records*, §9, Proposition 17 | Conditional propagation result | Remove the inference to absolute zero mass and the identification of two different unitary groups |
| §9, the two remaining axes | Correct linear algebra given one extra line | State the symmetry that supplies the line and the symmetry that must be broken |
| I, Proposition 45(d), and III, p. 23 | Substantial improvements | Keep the restrictions on which data are averaged or retained |
| II, paragraph following Proposition 31 | A real advance for the 2024 question | Fix an exact versus large-weight mass equality |

## 1. What the closing block could measure

Entry 1177 asks if the Weinberg angle can be a nearly constant metric parameter. There is a precise sense in which this works. The metric measures **how differently two internal turns act on the population of rays**. A change in the apparent angle need not tilt the physical directions of a room.

For a normalized lift $z$ define $P_z=zz^\dagger=(I+\mathbf n\cdot\boldsymbol\sigma)/2$. For a Hermitian generator $A=aI+\mathbf b\cdot\boldsymbol\sigma$ take the real phase response $q_A(z)=z^\dagger A z$. The form in II.30(a) is the bilinear form $K(A,B)=\mathbb E(q_A q_B)$. Isotropic pure rays give

$$
K(A,A)=a^2+\frac{|\mathbf b|^2}{3}
=\frac{\operatorname{tr}(A^2)+(\operatorname{tr}A)^2}{6}.
$$

The turn fixing a normalized **vector** $e$ satisfies $Ae=0$. In two dimensions this gives $A_e=I-ee^\dagger$ up to scale. Preserving only its **ray** would allow $Ae=\alpha e$, a weaker requirement. This is an important choice for a program built around equivalence of records.

For uniform rays, $q_{A_e}$ is uniform on $[0,1]$. Its squared mean is $1/4$, its variance is $1/12$, and its mean square is $1/3$. The common part accounts for $3/4$ of that squared norm and the variation accounts for $1/4$. These are shares of a squared response. Calling them proportions of two kinds of photon would change the claim.

The horizon result $q_{A_e}=(Q/M)^2$ is a different observable. It tells how far one horizon lift points into the charged component. The angle in Proposition 30 compares two generators over a population. Changing the charge on a body can change the former while keeping the latter fixed.

### The exact equality case and a measurable deficit

Average the rates in each unresolved group first. Write $\rho=\sum_i w_iP_{z_i}$ with nonnegative shares summing to one, $\mathbf r=\sum_i w_i\mathbf n_i$, and $s^2=\mathbb E|\mathbf r|^2$. All lifts must first be put in one common comparison frame. For $\mathbb E\mathbf r=0$ and $\mathbb E(\mathbf r\mathbf r^T)=s^2I/3$, with the test generator fixed,

$$
K_s(A,A)=\mathbb E[(\operatorname{tr}\rho A)^2]
=a^2+\frac{s^2}{3}|\mathbf b|^2,\qquad
y:=\sin^2\theta=\frac{s^2}{3+s^2}.
$$

A single pure lift **in each group** gives $30^\circ$ when the groups together have these moments. One isolated ray supplies only a rank-one form. When $s=0$ the traceless part is invisible and the form is degenerate. The angle zero is its limit.

Expanding $\operatorname{tr}\rho^2$ gives the useful identity

$$
\boxed{\frac{1-4y}{1-y}=1-s^2
=4\,\mathbb E\sum_{i<j} w_iw_j(1-|z_i^\dagger z_j|^2).}
$$

Strict decrease requires different **rays** in a positive fraction of groups. Repeated versions of one lift, its negative and any of its phase rotations all give equality. For two equal shares $s^2=\mathbb E|z_1^\dagger z_2|^2$. That is a mean transition probability for a specified projection test. Two distinct rays can have overlap squared $1/2$ while their chance of being identical is zero.

**Suggested replacement for the end of 30(d).** “In this ensemble the angle is at most $30^\circ$. Equality holds precisely when the conditional ray is pure almost surely. A phase ambiguity alone preserves equality. For two equally weighted renderings the squared factor is the mean fidelity of their rays.”

### The physically decisive choice

A detector retaining a mean response and a detector retaining a mean energy need not agree. For the same collection of lifts,

$$
\mathbb E\sum_i w_i q_i^2-\mathbb E\left(\sum_i w_i q_i\right)^2
=\mathbb E\,\operatorname{Var}_{w}(q_i).
$$

If two equally weighted readings give 0 and 1, the first energy is $1/2$ and the second is $1/4$. In an isotropic pure population the first prescription leaves the angle at $30^\circ$ at every mixing strength. The second gives the paper’s result. The physical burden is to explain why the unresolved variance is unavailable to the gauge kinetic term. No selection of $\rho$ alone answers that question.

There is also a distinction between the phase component and the whole motion. In general $\dot P_z=i[A,P_z]\ne0$. A ray can move visibly. Give an operational reason for retaining the phase response, such as a calibrated comparison around a loop. The additional hypothesis is especially important since a common phase is itself invisible in an isolated ray.

### A test using the direction of conditioning

Let $\mathbf n$ be a common underlying unit Bloch vector. For retained records $\mathcal C$, put $\mathbf r_{\mathcal C}=\mathbb E[\mathbf n\mid\mathcal C]$. If the finer records $\mathcal D$ include all of $\mathcal C$, the tower property gives

$$
s_{\mathcal D}^2-s_{\mathcal C}^2
=\mathbb E|\mathbf r_{\mathcal D}-\mathbf r_{\mathcal C}|^2\ \ge0.
$$

The cross term vanishes by conditioning on $\mathcal C$. When both populations satisfy the moment conditions, **a refinement of knowledge about the same rays can only raise the angle or leave it unchanged**. If localization lowers it, localization must do more than furnish extra information. It could change the ensemble, change the transport identifying the rays, or erase a previously usable comparison. This is where the proposed change of rendering has real mathematical content.

Proposition 45(c) of Paper I does not supply the missing isotropy. Consider uniform phases on two orthogonal rays with equal frequencies. Its reference cost agrees with the fully isotropic population by 45(c), while its ray second moment has eigenvalues $(1,0,0)$ instead of $(1/3,1/3,1/3)$. The reference can be settled and the kinetic metric still undetermined. This example pinpoints what a gravity-to-electroweak derivation must add.

## 2. How to turn the angle into a physics hypothesis

### A minimal gauge action

Use $Q=T_3+Y$ with $T_j=\sigma_j/2$ and $Y=I/2$ on the Higgs doublet. Choose the lower component for its vacuum. Then $Q=A_e$. Place the gauge couplings in the kinetic coefficients of the unnormalized connection. Apply $K_s$ to its **field strength**, contracting spacetime indices separately with the rendered metric. Up to a common positive normalization $C$ this gives

$$
\mathcal L_{\mathrm{kin}}=-\frac14\left(K_2 W^j_{\mu\nu}W^{j\mu\nu}
+K_Y B_{\mu\nu}B^{\mu\nu}\right),\qquad
K_2=C\,s^2/3,\quad K_Y=C.
$$

After canonical normalization $1/g^2=K_2$, $1/g'^2=K_Y$, so $\tan^2\theta_W=g'^2/g^2=s^2/3$. This supplies the missing step between the comparison form and the tree-level coupling ratio. It assumes the gauge group, representations, curvature action and normalization. If the same leaf volume multiplies both terms it cancels from their ratio. A large $\ell$ by itself fixes neither $s$ nor its spatial variation.

With the usual doublet kinetic term and vacuum magnitude $v/\sqrt2$, the neutral mass term is $v^2(gW^3-g'B)^2/8$ in canonical fields. It has one zero eigenvalue for every positive $K_2,K_Y$. The two directions are

$$
A_\gamma=\sin\theta_W W^3+\cos\theta_W B,\qquad
Z=\cos\theta_W W^3-\sin\theta_W B.
$$

The unbroken generator protects the zero. The kinetic form sets the angle. The Higgs magnitude sets the mass scale. The calculation does not establish the proposed Higgs potential, its minimum, or a second physical universe. A low-momentum probe sees a photon pole $1/p_E^2$ and a short-range contribution $1/(p_E^2+m_Z^2)$ in Euclidean momentum. Neutral weak effects remain measurable even at low momentum. A determinate quantum node need not be a high-energy probe. A derivation from the earlier two electromagnetic sectors would need to supply the charged $W$ generators and their noncommuting algebra as well.

**A check on the count.** On the four lepton states the trace weights are $\sum T_3^2=1/2$ and $\sum Y^2=3/2$. With a complete quark generation, including color, those totals become $2$ and $10/3$. A trace over all these fermions would therefore give $2/(2+10/3)=3/8$. The pure-ray metric survives this objection if it is the primitive gauge form. The lepton count can then illustrate it. A claim that all matter states generate the form needs to explain their weights.

### Keep the two cubics distinct

In II.30(c), $D(X(A,0))=-2a(a^2-|\mathbf b|^2)$. For $A_e$ it vanishes for **all** ensembles. Yet $1-4y=3(1-s^2)/(3+s^2)$ can be nonzero. The identity $\cos(3\theta)/\cos\theta=1-4\sin^2\theta$ is correct. Its use in the paragraph after 30(d) risks applying the pure angle formula to a different metric.

There is a clean repair. Define $A_s=aI+s\mathbf b\cdot\boldsymbol\sigma$. Then $K_s(A,A)=K_1(A_s,A_s)$ and, for the original $A=A_e$,

$$
D(X(A_s,0))=-\frac{1-s^2}{4},\qquad
1-4y=-\frac{12D(X(A_s,0))}{3+s^2}.
$$

$A_s e=(1-s)e/2$. Use $A_s$ only for the effective response. Substituting it for the physical generator would lose the very neutral direction that protects electromagnetism. The original gauge generator can stay fixed while the response to it changes.

Also separate $X(A,0)$ as an algebraic insertion from the element that actually generates $iAv$ on the odd column. Commuting $X(P,0)$ with the odd block gives the column $(P+\operatorname{tr}P\,I)v$. Thus the latter representative uses $P=A-\operatorname{tr}(A)I/3$. This explains why a different motion pairing can give $60^\circ$. Write the precise curvature contraction if retaining the curvature identification in (a).

In II, line 901, label $L=\pi\cos\theta_W$ as the path to the opposite lift or the circumference after the sign quotient. The full phase orbit on the sphere of normalized doublets has length $2\pi\cos\theta_W$ in that metric. Use different symbols for the comparison marker $\sin\theta_W$ and the mixed-ray factor $\sqrt3\tan\theta_W$.

### What the numbers do and do not check

| Input $y$ | Angle | Inferred $s^2$ | Constant smaller eigenvalue $(1-s)/2$ | Inferred leading $k$ |
|---|---:|---:|---:|---:|
| $0.23122$ at the $Z$ scale | $28.741^\circ$ | 0.90229 | 2.506% | 39.91 |
| $0.23868$ in the low-energy limit | $29.245^\circ$ | 0.94052 | 1.510% | 66.24 |

These are inversions. The last two columns require extra assumptions. An rms length does not determine the mean minority eigenvalue. Use the [PDG definitions and fits](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf) and label the [low-energy running calculation](https://arxiv.org/abs/1712.09146) separately from the [Qweak proton measurement](https://arxiv.org/abs/1905.08283). $1-4y$ is a tree-level expression for the weak charge. Direct insertion of $0.23868$ gives $0.04528$, which illustrates why radiative corrections matter when quoting $0.0719\pm0.0045$. Likewise $1-0.8814^2\simeq0.2231$ is an on-shell mass-ratio definition, distinct from the running coupling ratio.

At one loop in the Standard Model with ordinary hypercharge normalization, $1/g_i^2(\mu)=1/g_i^2(M_Z)-b_i\log(\mu/M_Z)/(8\pi^2)$. The [coefficients](https://arxiv.org/pdf/1409.0805#page=5) are $b_Y=41/6$ and $b_2=-19/6$. Setting $g'^2/g^2=1/3$ gives

$$
\mu_* = M_Z\exp\!\left(\frac{8\pi^2(1-4y_Z)}
{e_Z^2(b_Y-3b_2)}\right)\simeq3.68\ {\mathrm{TeV}}
$$

using $1/\alpha_Z=127.95$ and $M_Z=91.1876$ GeV. Claude’s scale is a sound one-loop estimate. It depends on convention, thresholds, particle content and higher orders. A $30^\circ$ **boundary condition** at one scale allows running through it. An **all-scale bound** on a specified renormalized coupling ratio is stronger. The latter requires a predicted observable, a matching prescription and a comparison including loop effects. State which claim is intended before looking for a crossing. Neither the finite-sample estimate nor every possible weak-angle observable obeys the ensemble bound. Two sampled responses $0,1$ give $1-\bar q^2/\overline{q^2}=1/2$.

The simple nested-refinement model in §1 would also have trouble if increasing momentum transfer always meant adding records. The low-energy and $Z$-scale values in the table go in the opposite direction. The paper has yet to identify a physical localization map with changing renormalization scale.

### The cloud of references can be calculated further

Here is one explicit transport convention under which the expansion in II, line 936 works. Normalize $|K_k(T,S)|^2dS$ by II.31(c), set $T$ at the center and let $v=|w|^2$ in the ball. The volume element gives $v\sim\operatorname{Beta}(2,k-2)$ for $k>2$. Set $w=\sqrt v\,u$ with uniform complex unit $u$. Compare lifts by the boost along $u$ with no additional unitary rotation,

$$
z'=\frac{\sqrt{1-v}\,z+\big((1-\sqrt{1-v})u^\dagger z-\sqrt v\big)u}
{1-\sqrt v\,u^\dagger z}.
$$

For fixed $z$, $x=|u^\dagger z|^2$ is uniform on $[0,1]$. Project perpendicular to $z$ and average the azimuth of $u^\dagger z$. With $d=1-\sqrt{1-v}$ the mean loss is

$$
h(v)=\mathbb E[1-|z^\dagger z'|^2\mid v]
=\frac v2+d^2(1-v)\int_0^1\frac{x(1-x)}{1-vx}\,dx.
$$

Rotational covariance makes the averaged Bloch vector parallel to the initial one. Its length at large $k$ is $s=1-2\mathbb E h$. Since $h(v)=v/2+v^2/24+O(v^3)$,

$$
s=1-\frac{2}{k}-\frac{1}{2k(k+1)}+O(k^{-3}).
$$

I checked this by integrating the azimuth directly and independently integrating the one-dimensional expression. The exact integrals give $y=0.231148$ at $k=40$, $0.231610$ at 41, $0.238597$ at 66 and $0.238767$ at 67. Choosing $k$ after seeing $y$ is a calibration. The proposed integer weight would make a discrete prediction **if** the choice of kernel, transport, scale and allowed weights were independently fixed. The overlap factor alone does not choose how frames at different references are compared.

One consistency point for §9 of *Unitarity*. At large $k$, a higher $k$ means a **smaller** angular deficit. If the seesaw partner’s $M$ is proportional to $k$ at fixed $\ell$, the claimed opposite trend fails. If $k$ follows the light mass, a different trend is possible. No identification of these masses is presently established. Remove the asserted sign until an equation for $k(M)$ is supplied.

## 3. What the neutrino passage determines

**Suggested replacement for Proposition 17, p. 17, `active_held.tex` lines 506–517**

> Represent the three ideal charged-current tags by an orthonormal basis in a closed three-channel space. Suppose coherent vacuum propagation is a continuous unitary family depending only on $\lambda=L/E$ and composing under addition of $\lambda$. Then $W(\lambda)=\exp[-iR\lambda/(2\hbar)]$ for a Hermitian $R$ in units $c=1$. The conditional transition probabilities are $|W_{\beta\alpha}|^2$. A common shift $R\mapsto R+c_0 I$ leaves these probabilities unchanged. With the relativistic dispersion relation, eigenvalue differences are mass-squared differences. If the traceless part tends to zero, no preferred propagation axes are left in that limit. The three-dimensional space of possible tags remains. If the neutral sector is annihilated by the electromagnetic generator and the evolution stays in that sector, electric neutrality is preserved throughout.

This preserves the point of Entries 1179–1181. The source fixes which superposition is prepared, the detector fixes the comparison, and the intervening coherent passage has its own invariant rates. There is no need to assign one definite intermediate flavor. A change of intermediate basis cancels against its inverse. One can still ask which charged-current outcomes would occur at an intermediate detector. At 1 GeV the ideal three-dimensional model does not imply three equally available experimental detection channels.

**Why each change matters**

1. The earlier proposition on records starts with unitary steps. An unread environment can still remove coherence from the three-channel subsystem. Lack of a recorded label in the laboratory is insufficient to establish closure.
2. Spatial isotropy permits energy-dependent generators of many forms. In a stationary, homogeneous vacuum one may first get $W(L,E)=\exp[-iH(E)L/\hbar]$. The relativistic expansion $E_i(p)=p+m_i^2/(2p)+\cdots$ supplies the leading $1/E$. Composition alone does not. A Hermitian generator need not even be positive without a physical dispersion assumption.
3. Let $R=m_0^2 I$ with $m_0>0$. The flavor probability matrix is exactly the identity for every $L/E$. If one demands **amplitude** identity for every $\lambda$, differentiating at zero forces $R=0$. That demand is extra. At a single baseline even unequal rates can give a revival. More generally a diagonal $R$ in the tag basis can give no flavor transitions despite distinct eigenvalues. The [PDG review, discussion of absolute masses, p. 41](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-neutrino-mixing.pdf#page=41) separates oscillation observables from absolute masses.
4. In $R=m_0^2I+\epsilon H$, the axes of a fixed nondegenerate $H$ stay fixed for nonzero $\epsilon$. At $\epsilon=0$ any orthonormal basis works. The strained-glass analogy is good here. An isotropic glass can keep a nonzero common refractive index after it has lost its birefringence.
5. Writing three commuting phase projectors is exact in the positive flavor space. Paper I’s ortho tilts preserve a form of signature $(2,1)$. In a fixed basis $U(3)\cap U(2,1)=U(2)\times U(1)$, since preserving both forms requires commuting with $J=\operatorname{diag}(1,1,-1)$. A moving indefinite form can always be adapted to a particular eigenbasis. What selects it physically? Until that is answered, call the factors phase rotations **of the same form as** ortho tilts. Every three-channel Hermitian system already has a cubic characteristic equation. Its three roots count multiplicity. They need not give three physically distinguished lines.
6. $Q|_{\mathcal H_\nu}=0$ protects all superpositions. Merely requiring $[Q,R]=0$ permits a common nonzero charge. Explain where the zero representation was chosen. A singlet in $\Lambda^0\mathbb C^2$ carries neither of the two internal counts. It can carry energy and have Yukawa interactions. It is not forced to exist in nature by the exterior algebra.

### The seesaw and the 100 km example

For one real family the mass matrix with rows $(0,m_D)$ and $(m_D,M)$ gives the positive light mass $(\sqrt{M^2+4m_D^2}-M)/2\simeq m_D^2/M$ when $M\gg m_D$. The “only at infinite mass” statement needs fixed nonzero $m_D$ and that matrix. With several families $m_{\mathrm{light}}\simeq-m_D M_R^{-1}m_D^T$ can have a zero mode at finite $M_R$. One heavy singlet alone gives rank at most one in this minimal construction. Distinguish this mass matrix from the **mass-squared** operator $R$. The light spectrum is controlled by the mass couplings, which have yet to be obtained from the cubic.

The numerical example is worth keeping. At 100 km, 1 GeV, $\Delta m^2_{31}=2.5\times10^{-3}$ and $\Delta m^2_{21}=7.388\times10^{-5}$ in $\mathrm{eV}^2$, the two relative phases are $36.29^\circ$ and $1.07^\circ$. They do not require a small $m_1$. With density $2.7\ \mathrm{g\,cm^{-3}}$ and electron fraction $0.5$, the electron forward-scattering term gives $2.99^\circ$. In natural units the constant-density generator is

$$
H_\nu=R/(2E)+\sqrt2 G_F n_e\,P_e,\qquad P_e=|e\rangle\langle e|.
$$

The exponent contains the sum. The terms generally do not commute. For changing density use a path-ordered exponential. Distinguish the full relative phases from the half-phases in the usual $\sin^2$ formula. The solar illustration should give its density and eigenstate convention. A fixed flavor-dependent limiting speed gives a phase scaling as $LE$, disfavoring that particular explanation of the vacuum term. A slowly varying scalar contribution to a mass operator remains possible. “No bend of the metric” is too broad.

Centering the three squared rates gives $D/[2(B/3)^{3/2}]\simeq0.99697$ for those inputs and normal ordering. That is a spectral hierarchy. One can choose a basis with any desired orientation and keep this number. Quantify “three parts in a hundred” by $\Delta m^2_{21}/|\Delta m^2_{31}|\simeq0.02955$, not by a supposed measurement of orientation.

## 4. Do the two demands really force the three lines?

**Yes given a democratic eigenline. No from universality and one distinguished electron alone.** This is the logical step to clarify at line 525.

A universal phase is generated by $I$. The operators made from $I$ and $P_e$ alone are $aI+bP_e$. Their $\mu,\tau$ space is degenerate. No direction in it is singled out. A different hypothesis is that there exists a nondegenerate propagation line with equal overlap magnitudes on all three tags. After harmless row rephasings this line is

$$
d=(1,1,1)^T/\sqrt3 .
$$

With that phase convention it is also the unique line invariant under the full permutation action on these coordinates. If another eigenline fixes the electron vector under its phase turn, that line must be perpendicular to both $e$ and $d$. Solving $x=0$ and $x+y+z=0$ gives $v_3=(0,1,-1)^T/\sqrt2$. Project $e$ off $d$ and normalize to get $v_1=(2,-1,-1)^T/\sqrt6$. This fixes the three lines up to phases. Assigning the eigenvalue labels is an additional choice.

For an explicit operator, set $P_2=dd^\dagger$ and

$$
P_1=\frac{(I-P_2)P_e(I-P_2)}{1-|\langle e,d\rangle|^2},\qquad
P_3=I-P_1-P_2,\qquad R_0=\sum_i m_i^2P_i .
$$

This construction ensures orthogonality. A naive sum of the universal, electron and democratic projectors generally destroys $d$ as an eigenline because $P_e d$ is not parallel to $d$. Ordinary matter can distinguish $e$ through $P_e$. That fact does not make the **vacuum** operator democratic.

### An obstruction that makes Entry 1182 actionable

All functions built from $I,P_e,P_2$ using sums and products commute with the interchange of $\mu$ and $\tau$. The odd line $v_3$ is protected. Changing coefficients, including a density-dependent coefficient of $P_e$, cannot give it electron content. Moreover,

$$
P_{ee}=1-4\sum_{i<j}|U_{ei}|^2|U_{ej}|^2
\sin^2\!\left(\frac{\Delta m_{ij}^2 L}{4E\hbar}\right).
$$

If every rendering keeps $U_{e3}=0$ and the usual identification of the small splitting, no classical averaging over those renderings restores the fast vacuum reactor terms. A change of relative axes or of endpoint couplings is needed. This is a stronger diagnostic than comparing the sizes of the decimal discrepancies.

The unperturbed columns give [tribimaximal mixing](https://arxiv.org/abs/hep-ph/0202074). [Daya Bay](https://arxiv.org/abs/2211.14988) finds $\sin^2(2\theta_{13})=0.0851\pm0.0024$, decisively away from zero. [JUNO](https://arxiv.org/abs/2609.37895) reports $\sin^2\theta_{12}=0.3036\pm0.0064$. The gap to $1/3$ is about 4.65 quoted errors, a one-number comparison rather than a joint fit. This is a useful symmetry limit with a required breaking mechanism.

### A concrete deformation and two tests

Entry 1182 asks whether **one combination** can survive even as individual angles vary. A minimal trial rotates the physical charged-lepton tags in the $e,\mu$ plane relative to the propagation axes, identically at production and detection. Let $U=V_{e\mu}^\dagger U_0$ where $U_0=(v_1,d,v_3)$ and $V_{e\mu}$ can have a complex phase. [Charged-lepton corrections have precedents](https://arxiv.org/abs/hep-ph/0508044). The active-space problem is to produce $V$ from the selection, including why this plane is special.

The untouched $\tau$ row implies

$$
c_{23}^2 c_{13}^2=\tfrac12,\qquad
s_{12}^2s_{23}^2+c_{12}^2c_{23}^2s_{13}^2
-2s_{12}c_{12}s_{23}c_{23}s_{13}\cos\delta=\tfrac16 ,
$$

with $s_{ij}=\sin\theta_{ij}$ and $c_{ij}=\cos\theta_{ij}$. For $s_{13}^2=0.022$ and $s_{12}^2=0.3036$, these give $s_{23}^2=0.48875$ and $\cos\delta=-0.1532$ ($98.8^\circ$ or $261.2^\circ$). These are conditional predictions. Preserving the democratic column instead gives $s_{12}^2=1/[3(1-s_{13}^2)]\simeq0.3408$, even farther from the cited solar result. Preserving the first column gives $0.3183$. Decide which symmetry has an independent motivation before comparing the fits.

**Test 1. Do the two ends select the same frame?** For physical endpoint couplings $V_S,V_D$ in a common basis, the amplitude at zero length is $V_D^\dagger V_S$. Exact absence of wrong tags at zero length forces that product to be diagonal up to label convention. Averaging cannot cancel positive wrong-tag probabilities. A common change at both ends can rotate the measured axes while preserving this check. A passive change of coordinates would cancel everywhere.

**Test 2. Could the same single rotation explain the weak angle too?** This is a deliberately restrictive trial of my own. Suppose two equal weak renderings have fidelity $\cos^2\alpha$, and use the same angle $\alpha$ in the common $e,\mu$ rotation just described. Then

$$
s_{13}^2=\tfrac12\sin^2\alpha
=\frac{1-4y}{2(1-y)}.
$$

At $y=0.23122$ this gives $0.04886$. At $y=0.23868$ it gives $0.02974$. The reactor value near $0.022$ would instead require $y\simeq0.24166$. Neither conventional benchmark works as a direct substitution. The electroweak doublet and the flavor plane act on different indices, so there is no automatic reason to identify their rotation angles. A shared cause can have different responses. A theory of that cause would need to specify the two maps and a matching scale independently.

## 5. A stronger result connecting Paper I and Paper II

**Suggested addition to I.45(d), with a cross-reference in II.30.** The inequality in (d) can be replaced by an exact identity. The nonconstant part of the same function then supplies the phase response of II.30(b). This was the most useful additional result of the review.

### Proposition. Mean cost and the resolved phase response

Use the Hermitian product conjugate-linear in the first slot. Let $P$ be a negative real two-plane with orthonormal basis $T,U$ for the real metric. Choose the sign of $U$ so $c=\operatorname{Im}\langle T,U\rangle\ge0$. Put

$$
p=\frac{T+iU}{\sqrt{2(1+c)}},\qquad
f=\frac{T-iU}{\sqrt{2(c-1)}}\quad(c>1),\qquad
\tau^2=\frac{c-1}{c+1}.
$$

Here $p$ represents $T_P$ in the paper. The vectors $T+iU$ and $T-iU$ are Hermitian orthogonal with squared norms $-2(1+c)$ and $2(c-1)$. The orthogonal complement of the negative direction is positive, hence $c\ge1$. At $c=1$ the second vector is zero and $P$ is a complex line.

For a nonzero null $Z$, write $Z=-\langle p,Z\rangle(p+z)$ with $z\perp p$, $\|z\|=1$. Let $A=\langle T+iU,Z\rangle$ and $B=\langle T-iU,Z\rangle$. Then

$$
\frac{|B|^2}{|A|^2}=\tau^2|\langle f,z\rangle|^2\le\tau^2<1.
$$

That strict inequality resolves which of the two values in the existing proof is larger, for **every** $Z$. Indeed,

$$
|e^{i\phi}Z|_P^2
=\tfrac14|A e^{i\phi}+\overline B e^{-i\phi}|^2 .
$$

Put $h_Z(\phi)=\log|e^{i\phi}Z|_P^2$ and $b=\overline B/A$. The convergent series

$$
h_Z(\phi)=\log(|A|^2/4)+
2\operatorname{Re}\sum_{j\ge1}
\frac{(-1)^{j+1} b^j e^{-2ij\phi}}{j}
$$

immediately gives the following results.

**1. Complete loss of timing.** For normalized weights and the same null representatives as I.45,

$$
\boxed{\bar F(P)=\mathcal F(p)+\log\frac{1+c}{2}.}
$$

The extra cost is independent of the list of sources at fixed $p,c$. The selection over negative real planes reduces to the original reference selection and a positive penalty that vanishes precisely on complex lines. A minimum still requires the original reference problem to attain one. For $c=\cosh 2t$ the penalty is $2\log\cosh t=t^2+O(t^4)$. Physically, time is averaged at fixed source labels. This is different from postulating an extra material stress.

**2. The information removed by the average.** For $c>1$ define a complex Fourier coefficient using the individual record before the angular average,

$$
C_2(Z;P)=\frac1{2\pi}\int_0^{2\pi} h_Z(\phi)e^{2i\phi}\,d\phi
=\frac{\overline B}{A}.
$$

Choose the neutral lift $e$ perpendicular to $f$ in $p^\perp$. This space has complex dimension two, so $ff^\dagger=I-ee^\dagger$ in an orthonormal frame. Consequently,

$$
\boxed{\frac{|C_2(Z;P)|^2}{\tau^2}=|\langle f,z\rangle|^2
=z^\dagger A_e z=q_{A_e}(z).}
$$

The second harmonic is the first nonconstant one because a sign change leaves the squared projection unchanged. Its power is independent of the arbitrary phase origin. On an exactly complex plane $C_2=0$ for all rays. To measure the normalized response there one needs a specified direction of departure and a limiting comparison. There is no selected $f$ at $\tau=0$.

**3. The connection to the angle.** Hold the same probe $p,f,\tau$ fixed. For each unresolved group form $P_{\mathrm{obs}}=\sum_i w_i |C_2(Z_i;P)|^2$. Then $P_{\mathrm{obs}}=\tau^2\operatorname{tr}(\rho A_e)$ and, under the comparison prescription,

$$
\sin^2\theta=1-\frac{(\mathbb E P_{\mathrm{obs}})^2}{\mathbb E(P_{\mathrm{obs}}^2)}
=\frac{\operatorname{Var}(P_{\mathrm{obs}})}{\mathbb E(P_{\mathrm{obs}}^2)}.
$$

For uniform pure rays, the powers are uniform on $[0,\tau^2]$, and the ratio is $1/4$. The probe strength cancels. Thus the same function whose mean selects the reference contains precisely the statistic that the proposed angle uses. This is a way to formulate the closing block inside the existing papers. We have not shown why nature should use the second moment of these powers as the energy of a gauge field. That is a fourth moment in the Fourier amplitude.

There is an independent check. The variance of the individual log cost over time is $2\sum_{j\ge1}(\tau^2 q)^j/j^2=2\tau^2 q+\tau^4q^2/2+\cdots$. Even the $q^2$ contribution has a place in the expansion. Averaging that variance over resolved sources gives a mean square, which differs from the square of the conditional mean in 30(d).

**4. Partial timing.** For an arbitrary distribution of $\phi$ the same series simply weights each term by $\mathbb E e^{-2ij\phi}$. In the symmetric small-tilt calculation the leading correction uses $\kappa=\mathbb E\cos2\phi$. For a general finite tilt the higher moments matter. This provides an extension of the interpolation below I.45(d) and a reason to specify how much timing information a record carries.

The calculation in the appendix checks the logarithmic average on 250 random planes, the coefficient and its power, the variance identity and an asymmetric clock distribution. The largest absolute error in the mean was $1.6\times10^{-15}$ on this sample. The proof is independent of those checks.

## 6. Other edits and replacements

### III. Letting the scale respond

The coefficients at `active_iii.tex` lines 619–625 check out in the stated perturbation. With $\psi=1+f$ and $\langle\psi^6\rangle=1$, one has $\langle f\rangle=-5\langle f^2\rangle/2+O(f^3)$. For a harmonic of eigenvalue $\lambda=n(n+2)$ the quadratic cost divided by $M$, including the source entropy term and density perturbation $\delta$, has coefficients

$$
\left(6+\frac{4(\lambda-3)}{3\mu}\right)\langle f^2\rangle
-2\langle\delta f\rangle+\frac16\langle\delta^2\rangle .
$$

Minimizing at $\lambda=8$ leaves $1/6-1/(6+20/(3\mu))=5/(30+27\mu)$. The given $D_u$ has $\langle D_u^2\rangle=2/9$, giving $10/(270+243\mu)$ for the quartic term. An even scale field cannot cancel the first odd change. State explicitly that the source distinctions are kept while restricting the scale to be even. If the source data too are first folded, the odd signal itself may be lost. This is a local stiffness calculation, with volume constrained.

One proof needs an extra line. Four $D_u$ summing to zero allow all four overlaps with $Y$ to vanish. Write $Y=x^THx$ with $H$ symmetric and traceless, and let $J$ be multiplication by $i$. The sphere fourth moment gives

$$
\langle Y D_u\rangle=-u^T(H+3J^THJ)u/18 .
$$

The map $H\mapsto J^THJ$ is an involution, so $H\mapsto H+3J^THJ$ has eigenvalues $4,-2$ and no kernel. For $H\ne0$ the resulting traceless symmetric matrix has both signs. This proves the desired existence of a sliding direction. Along it $t_*^2=[-\langle YD_u\rangle/\langle D_u^2\rangle]_+$ at leading order, where $[a]_+=\max(0,a)$.

### II. Chains, clocks and the original interference question

Keep the chain paragraph at lines 978–982. At fixed subdivision and weight $k>2$ the reproducing identity really does decompose an amplitude into products of overlaps. Cross terms pair two chains, and the real part gives the cosine of the relative phase. Specify the invariant measure and its normalization at each insertion. This is a resolution of one kernel at each chosen depth. Summing again over all depths without weights would count that kernel repeatedly.

There is a consequential finite-$k$ correction. The coefficient of the phase action is exactly $\hbar k$. Proposition 31(b) gives $m_{\mathrm{KG}}c\ell=\hbar\sqrt{k(k-4)}$. Replace the second equality in the action display with an asymptotic equality at large $k$ or define $m_{\mathrm{phase}}=\hbar k/(c\ell)$ separately. For $k=4$ the wave-equation mass vanishes while the clock phase still winds four times. Paper I, line 581, needs the same qualification. A chosen connection and phase representation now supply an action for this family of paths. The physical action and propagator of arbitrary interacting matter remain open.

### Network, mirror and guide

- **Network, line 471.** The diffusion interpretation works for generators $\Delta\pm E\cdot\nabla$ with killing rate $s$. Write $M_{ij}/(2r)+o(r^{-1})$ for $j\ne i$. The mass relation uses the limit of $r$ times the two escape probabilities, excluding $M_{ii}$. A probability by itself is dimensionless.
- **IV, line 215.** Keep the echo inconsistency. Give the clock convention and assume coherent reflection without retiming. For two equal redshift factors $1+z$, a single shared intermediate clock record and composable transfer imply the round-trip factor $(1+z)^2$. State what a transported written record or modulated signal would show under each proposed rule. The contradiction identifies a missing record-transport law.
- **II, line 609.** The no-monopole-in-the-whole motivation is back. Zero net charge on a closed regular slice follows by integrating Gauss’s law. It permits compensating local charges and does not independently eliminate isolated magnetic sources in a subregion. Common electric duality phase is an additional condition.
- **Suggested wording for the guide on p. 4**  
   “For an isotropic ensemble, comparing mean phase rates gives $30^\circ$ for pure rays and a smaller angle when distinct rays are mixed. Identifying this comparison with weak gauge energy is a proposal.”
- **Suggested wording for the guide on p. 6**  
   “Charged leptons label the endpoints. Relative phase rates between the propagation axes measure mass-squared differences.”

## 7. Order of work for the next revision

1. Correct Proposition 17, the cubic sentence and the clock-mass equality before adding more physics.
2. Replace the inequality in I.45(d) with the identity. Put the second-harmonic result immediately after it, then cross-reference it in II.30. This can replace some repeated analogies.
3. Specify a measurable comparison that selects the order of averaging. State whether the weak angle is a matching condition or a bound on a defined running quantity.
4. Identify an independent source of $\mu,\tau$ symmetry breaking. Specify which flavor combination is protected and what happens at zero baseline. Use oscillation data only after those choices.

The cleanest shared question is what survives as a record. A phase average can leave a sharply selected reference while deleting the harmonic that distinguishes two rays. A coherent neutrino passage can preserve relative phase rates while deleting access to a common mass shift. These are two precise, different kinds of lost information. The theory can now ask which selection operation is responsible for each.

## Appendix. Reproducible checks

The Python block below is self-contained. I ran it with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. Its angular cloud integration uses the particular boost and probability measure in §2. Numerical agreement with those premises does not validate the physical identification. The test of I.45(d) uses 1,024 clock phases per plane. The algebraic results above do not depend on the numerical seed.

```python
from math import pi, sqrt, exp, degrees, acos, asin
import numpy as np
from numpy.testing import assert_allclose as same
from scipy.special import roots_jacobi, roots_legendre
from scipy.linalg import expm

# II.30. A finite exact second-moment quadrature over three axes and their negatives.
E = np.eye(3)
N = np.vstack((E, -E))
a, b = .43, np.array([.31, -.27, .82])
for s in (0., .71, 1.):
    q = a + s*N@b
    same(np.mean(q*q), a*a+s*s*(b@b)/3)
    f = (1-s*N[:, 0])/2
    y = 1-f.mean()**2/np.mean(f*f)
    same(y, s*s/(3+s*s), atol=1e-14)
    same(1-4*y, 3*(1-s*s)/(3+s*s))
    same(1-4*y, -12*(-(1-s*s)/4)/(3+s*s))
# Pairwise loss for a mixture with unequal weights.
w = np.array([.1, .2, .3, .4])
n = N[:4]
F = (1+n@n.T)/2
same(1-np.linalg.norm(w@n)**2, 4*np.triu(np.outer(w,w)*(1-F),1).sum())
for y in (.23122, .23868):
    s = sqrt(3*y/(1-y))
    print("y, angle, s^2, fixed impurity, leading k:", y, degrees(asin(sqrt(y))),
          s*s, (1-s)/2, 2/(1-s))
e2 = 4*pi/127.95
print("one-loop crossing, TeV", .0911876*exp(8*pi*pi*(1-4*.23122)/(e2*(41/6+3*19/6))))
# Cloud convolution. Compare the direct azimuthal quadrature with the phase integral.
x, dx = roots_legendre(64)
x, dx = (x+1)/2, dx/2
for k in (39, 40, 41, 60, 66, 67, 100):
    v, dv = roots_jacobi(64, k-3, 1)
    v, dv = (1+v)/2, dv/sum(dv)
    s = 1.
    for V, weight in zip(v,dv):
        d = 1-sqrt(1-V)
        loss = V/2 + d*d*(1-V)*sum(dx*x*(1-x)/(1-V*x))
        if weight > 1e-10:
            A = np.sqrt(x[:,None])*np.exp(2j*pi*np.arange(256)/256)
            direct = (1-x)*np.mean(abs((d*A-sqrt(V))/(1-sqrt(V)*A))**2,axis=1)
            same(dx@direct, loss, atol=2e-12, rtol=1e-11)
        s -= 2*weight*loss
    print("k, s, s (asymptotic), y:", k, s, 1-2/k-.5/k/(k+1), s*s/(3+s*s))
    assert abs(s-(1-2/k-.5/k/(k+1))) < 1/k**3

# Held.17. Projectors, common phase, exchange symmetry and experimental scales.
I = np.eye(3)
e = I[0]
d = np.ones(3)/sqrt(3)
Pe, Pd = np.outer(e,e), np.outer(d,d)
P1 = (I-Pd)@Pe@(I-Pd)/(1-(d@e)**2)
P3 = I-Pd-P1
U = np.column_stack(([2,-1,-1], [1,1,1], [0,1,-1])) / np.sqrt([6,3,2])
same(U.T@U,I,atol=1e-14)
for j,P in enumerate((P1,Pd,P3)):
    same(np.outer(U[:,j],U[:,j]),P,atol=1e-14)
    same(P@I[[0,2,1]], I[[0,2,1]]@P,atol=1e-14)
R = U@np.diag([0,.03,1])@U.T
same(abs(expm(-2j*R))**2,abs(expm(-2j*(R+.73*I)))**2,atol=1e-14)
same(abs(expm(-2j*.73*I))**2,I,atol=1e-14)
assert np.linalg.norm(R@Pe-Pe@R)>1.e-3
delta = np.array([0.,7.388e-5,2.5e-3])
centred = delta-delta.mean()
B = centred@centred/2
print("normalized cubic and small splitting ratio:",np.prod(centred)/(2*(B/3)**1.5),delta[1]/delta[2])
print("100 km phases, degrees:", np.degrees(2*1.26693*100*delta[1:]),
      degrees(7.63e-14*2.7*.5*1e5/1.973269804e-7))
x,y = .022, .3036
z = 1-.5/(1-x)
cp = (y*z+(1-y)*(1-z)*x-1/6)/(2*sqrt(y*(1-y)*z*(1-z)*x))
print("fixed tau row:", z, cp, degrees(acos(cp)))
print("fixed columns 1, 2:",1-2/(3*(1-x)), 1/(3*(1-x)))
print("JUNO discrepancy in quoted errors:", (1/3-y)/.0064)
# III. Average D^2 using the S^3 moments E[x^4] and E[x^2 y^2].
same((4/9)*(1-2*(1+3)/4+(1+9)/8+6/24), 2/9)
for mu in (.03,.4,1.,17.):
    q = 1/6-1/(6+20/(3*mu))
    same(q,5/(30+27*mu))
    same(q*2/9,10/(270+243*mu))
# Paper I.45(d). Random negative planes in C^{2,1}, with a common boost.
rng = np.random.default_rng(1501)
J = np.diag([1.,1.,-1.])
def ip(a,b):
    return a.conj() @ J @ b
def unit(d):
    z = rng.normal(size=d) + 1j*rng.normal(size=d)
    return z/np.linalg.norm(z)
theta = 2*pi*np.arange(1024)/1024
angles = np.exp(1j*theta)
def times(weight,ratio):
    h = np.arange(1,240)
    coeffs = np.fft.fft(weight)/len(theta)
    return 2*np.real(np.sum((-1)**(h+1)*ratio**h * coeffs[2*h]/h))
worst = 0.
for _ in range(250):
    r = rng.uniform(0,1.6)
    w = unit(2)
    H = np.zeros((3,3),complex)
    H[:2,2] = w
    H[2,:2] = w.conj()
    boost = expm(r*H)
    p = boost[:,2]
    q = boost@np.r_[unit(2),0.]
    t = rng.uniform(0,1.5)
    T = np.cosh(t)*p + np.sinh(t)*q
    V = -1j*(np.cosh(t)*p - np.sinh(t)*q)
    Z = np.r_[unit(2),1.]
    c = ip(T,V).imag
    A,B = ip(T+1j*V,Z),ip(T-1j*V,Z)
    assert abs(B/A)**2 <= (c-1)/(c+1) + 1e-12
    f = np.log((angles*ip(T,Z)).real**2 + (angles*ip(V,Z)).real**2)
    f0 = np.log(abs(ip(p,Z))**2)+np.log((1+c)/2)
    worst = max(worst, abs(f.mean()-f0))
    weight = 1+.5*np.cos(2*theta+.37)+.2*np.sin(4*theta)
    same(np.mean(f*weight), f0+times(weight,np.conj(B)/A),atol=1e-11,rtol=0)
    # The coefficient of exp(-2 i theta) in the individual log cost
    C2 = np.mean(f*angles**2)
    same(C2, B.conjugate()/A, atol=1e-12, rtol=0)
    z = -Z/ip(p,Z) - p
    same(ip(p,z), 0., atol=1e-12)
    same(ip(z,z), 1., atol=1e-12)
    same(abs(C2)**2, np.tanh(t)**2 * abs(ip(q,z))**2, atol=1e-12)
    v2 = np.tanh(t)**2 * abs(ip(q,z))**2
    harmonics = np.arange(1,300)
    same(np.var(f), 2*np.sum(v2**harmonics/harmonics**2), atol=1e-12)
assert worst<1e-11
print("I.45(d), maximum absolute error:",worst)
# Joint weak/endpoint rotation trial, with a common rotation at both ends.
for yweak in (.23122,.23868):
    f = 3*yweak/(1-yweak)
    c,s = sqrt(f),sqrt(1-f)
    V = np.array([[c,s,0],[-s,c,0],[0,0,1]])
    Urot = V.T@U
    same(Urot[0,2]**2,(1-4*yweak)/(2*(1-yweak)))
    same(Urot[2]**2,[1/6,1/3,1/2])
    print("weak y, one-angle trial reactor parameter:",yweak,Urot[0,2]**2)
print("All assertions passed.")
```
