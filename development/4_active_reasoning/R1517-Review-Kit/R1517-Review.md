# What a rendering can decide about a neutrino
## Review of Active Space R1517 and proposed next results for Ajax Benander

**Reading order.** Sections 1–4 address Entry 423, the neutrino, and the proposed reach of a quantum Lagrangian. Sections 5–8 give corrections, two replacement proofs for Paper I, and a revision order. The supplementary calculation files test specific identities. Mathematical statements beyond R1517 are proposals for review.

**Scope.** I compared R1517 with its predecessor, examined the changed passages of the seven revised papers, checked the package manifest and inspected all eleven PDFs for unresolved references. I independently ran the supplied R1515, R1516 and R1517 calculation scripts. Their outputs match the supplied results, including 34 grouped checks in R1517. I did not rebuild the collection, repeat the survey fits or independently prove every proposition. The manuscripts themselves are unchanged.

**Recommendation.** Keep the revised anomaly and charge results with their stated inputs. Correct the counting proof and the two steps in Paper I. For the research program, the immediate opportunity is the clash between the singlet mass in the records paper and the second charge in Paper II. There is a unique candidate comparison for resolving it within the stated one-family representation. Its existence, whether a symmetry permits it, and whether the dynamics excites it are three different questions.

### 1. The question from the archive

Entry 423 asks whether a pure rendering can have a rigid structure of its own, with other comparisons needed to recover what was left out. It explicitly asks about the neutrino. The strongest version I can defend today separates three operations.

| Operation | What can change | What has to agree |
|---|---|---|
| Re-express one experiment, including its records, in a different basis | Coordinates, labels, components | All measured probabilities and symmetry tests |
| Hold the same underlying dynamics fixed and select different records | Accessible channels, residues, resolution, interference visibility, the apparent spectrum if a pole becomes invisible | The parent spectrum and its exact conservation laws |
| Change the physical constraints that determine the dynamics | Even the pole locations or the unbroken symmetry can differ in distinct backgrounds | One rule must give the changes and say how records common to both descriptions compare |

The third row is the author's ambitious proposal. The second already has mathematical examples in these papers. The first is an essential control. If two people describe exactly the same apparatus, source, final states and shared data, a change of description cannot make a previously forbidden transition occur.

The older archive also contains the suggestion that the real slice is the Majorana condition. A reality condition on a background does not by itself give the necessary antilinear identification of a spinor with its charge conjugate, compatible with all unbroken charges and the action. Section 2 gives a more precise place for that question in the current algebra.

#### What the latest papers actually decide

* **Ordinary charge.** At lepton level the four exterior states are the empty state, radius, charge, and both. In the chosen identification these are $N_R,\nu_L,e_L,e_R$. The ordinary generator vanishes on both neutrino slots. An arbitrary flavor rotation among such states preserves this zero. The names of the internal slots do not assign a measurable spatial radius to a neutrino.
* **Which hand the charged weak current sees.** The elementary weak exchange acts on the two one-factor states. The empty state and the two-factor state are singlets. This distinguishes absence from an interaction from absence as a possible state. Chirality and measured helicity also differ for a massive particle. The mirror assignment remains possible at the level of the anomaly calculation.
* **Flavor.** Records §9, Proposition 18, pp. 19–20, specifies which charged leptons label the two ends. Without an intermediate measurement the theory need assign no definite intermediate flavor. It can still predict what an intermediate flavor measurement would do.
* **Mass.** In the usual three-light-neutrino interpretation there are two independent nonzero mass-squared differences. At least two masses are nonzero. One zero mass remains possible on oscillation evidence alone. This restriction applies in the regime where those data were obtained.
* **Dirac or Majorana.** A neutral particle can have a different conserved quantum number that distinguishes it from its antiparticle. Oscillations alone do not answer whether that distinction exists. Being massless is a separate question. For one isolated massless Weyl field the labels require care about the conserved charges and the interactions.
* **The pure limit.** If $W(\lambda)=I$ as an operator at every $\lambda$, then its continuous generator is zero. The identification of one pure rendering with that condition is an extra postulate. It does not follow from the two ends sharing a rendering. If every ray returns to itself, $W$ can be a common phase. If only the three basis names always return, different diagonal phases are allowed.

In the records paper write $W(\lambda)=\exp[-iR\lambda/(2\hbar)]$, $\lambda=L/E$. Under its continuity, homogeneity and composition assumptions $R$ is Hermitian. The identification with a positive mass-squared operator uses the free-particle dispersion relation. Adding $aI$ to $R$ multiplies every amplitude by the same phase. Rephasing the mass columns of $U$ in $R=U\,\mathrm{diag}(m_i^2)\,U^\dagger$ changes nothing at all. The lost information is therefore explicit. Majorana phases enter a different type of comparison, for example the light-neutrino exchange combination $\sum_i U_{ei}^2m_i$. Even that combination can cancel.

**Suggested replacement for the start of Proposition 18(c).**

> We take as a possible pure limit that the entire passage, including its common phase relative to a specified clock, is the identity for every $L/E$. This forces $R=0$. A common rendering of the two vertices would by itself permit propagation. Flavor comparisons alone test a weaker statement.

### 2. A particular place for a Majorana term inside Paper II

This is the most useful connection I found in this revision. Read the paragraph “Three names” on pp. 37–38 beside “Why they are small” in the records paper. The latter says that the hand with neither shows in no turn and so can have a large mass of its own. The former has just supplied a possible turn that sees it.

Let $j=0,1,2,3$ count name factors, reserving $k$ for the comparison kernel. Put $r,c\in\{0,1\}$ for occupancy of the two lift slots. Paper II gives

$$
B-L=2j/3-1,\quad Q=j/3-c,\quad Q_{\rm o}=Q-(B-L),
\qquad Y=j/3-(r+c)/2 .
$$

| Particle | $Q$ | $Q_{\rm o}$ | $B-L$ |
|---|---:|---:|---:|
| $\nu_L,N_R$ | 0 | 1 | $-1$ |
| $e_L,e_R$ | $-1$ | 0 | $-1$ |
| $u_L,u_R$ | $2/3$ | $1/3$ | $1/3$ |
| $d_L,d_R$ | $-1/3$ | $-2/3$ | $1/3$ |

The right-handed neutrino is sterile under the ordinary gauge group. It is charged under the proposed second generator. A Dirac link connects equal charges, while $N_R^T C_{\rm spin}N_R$ has two units of $Q_{\rm o}$. Here $C_{\rm spin}$ denotes the Lorentz charge-conjugation matrix. An unbroken continuous second charge rules out that bare Majorana term. If a field supplies charge $-2$ under $Q_{\rm o}$, a gauge-invariant coupling is possible and its background value can supply the mass. A detector ignoring that charge does not break the symmetry. One must specify which symmetry remains, including any discrete remnant.

#### A one-dimensional space of candidate operators

**Claim under the paper's representation assumptions.** Write $F=E\oplus pC$, $\dim E=2$, $\dim C=3$, with $G=S(U(2)\times U(3))$ acting as in Paper II. On one copy of $\Lambda^\bullet F$ the complex-linear $G$-equivariant maps with definite change $\Delta(B-L)=+2$ span exactly one complex line.

**Proof.** The change requires $\Delta j=3$, hence $j=0\to3$. Commutation with hypercharge requires $\Delta(r+c)=2$. The only possible input is the vacuum and the only possible output is the top exterior power. Both spaces have dimension one. The latter is trivial under $G$ because the determinant is one. With a unit volume element $\Omega\in\Lambda^5F$, the operator is

$$
J_+\psi=\Omega\wedge\psi
=|\mathrm{top}\rangle\langle\mathrm{vac}|\psi\rangle,
\qquad J_-=J_+^\dagger .
$$

In the notation of the paper the two ends are $N_R$ and $N_R^c$. This proves existence and uniqueness up to normalization and phase in the stated operator class. Its adjoint carries the opposite charge. The two arrows square to zero individually and
$$
J_+J_-+J_-J_+=P_{\rm top}+P_{\rm vac}.
$$
On this pair the two arrows and their commutator give the usual two-state algebra. This does not posit a new gauged force. Under the proposed second charge $[Q_{\rm o},J_+]=-2J_+$. The ordinary group cannot determine a coefficient of this operator.

This is a **selection rule for a possible mass insertion**. A Lorentz scalar still needs the spinor contraction, the appropriate charge-conjugation structure and the fermionic bilinear. The internal maps are written on a space that already includes conjugates. Counting them as independent additional particles would double count. With family multiplicity the coefficient is a matrix, symmetric for the usual Majorana bilinear. The proof concerns an ordinary gauge singlet before electroweak symmetry breaking and without additional charged insertions. A left-handed effective mass with Higgs insertions lies outside the proof.

**The obstruction is useful.** Every ordinary lifted group transport in the exterior representation preserves the two exterior degrees. Sums and products of such transports, as well as projections commuting with the grading, cannot generate the vacuum-to-top arrow. Even allowing arbitrary mass steps that change only the lift degree leaves $j$ fixed. If a scaffolding rule is built only from those ingredients, its Majorana coefficient is exactly zero. The determinant line permits the missing comparison. Nothing in R1517 requires nature to use it. This is a better question for the next calculation than asking whether a neutrino is merely poorly localized.

**Replacement text for “Why they are small”.**

> The state with neither is a singlet under the ordinary group. It would carry one unit of the second charge introduced in Paper II. If that charge is exact and unbroken, a mass linking this state to its conjugate is forbidden. With only the ordinary group enforced, or with a suitable charged background, such a link is permitted. In the exterior description it joins the empty state to the top state. We have yet to derive its coefficient or show that the background supplies it. In the heavy-partner limit the induced light mass has the seesaw form below.


### 3. Put that arrow between two of the existing mass steps

There is a strengthening of the preceding proof. The twelve spaces $\Lambda^u E\otimes\Lambda^j(pC)$, $u=0,1,2$ and $j=0,1,2,3$, are irreducible for $G$. The two scalar singlets above are the only equivalent pair, as seen from the weak dimension, the color representation and $j/3-u/2$. Hence
$$
\mathrm{End}_G(\Lambda^\bullet F)\simeq\mathbb C^{10}\oplus M_2(\mathbb C).
$$
Its part reversing exterior parity consists exactly of $J_+,J_-$. This concerns the internal representation only. A connection with structure group $G$ preserves the volume tensor and can transport this comparison consistently. Parallel transport alone still cannot turn a vacuum into the top state.

Paper II already proposes exterior multiplication by a neutral direction and its reverse. Try the common link
$$
C(h)=h\wedge+\iota_h,\qquad h\in E,\qquad C(h)^2=\|h\|^2I.
$$
Here $\iota_h$ is the adjoint of multiplication by $h$. Put a heavy neutral comparison between two such steps. Since nothing can be wedged onto the top and only a scalar can enter $J_+$,
$$
\boxed{\quad C(h)J_+ C(h)\,v
=\langle h,v\rangle\,\iota_h\Omega,\qquad v\in E .\quad}
$$
This has rank one for $h\ne0$ and singular value $\|h\|^2$. It vanishes on the component perpendicular to $h$. Choose $h$ along radius. The operation sends the left neutrino to its conjugate and kills the electron. The electron still has its ordinary Dirac link. The choice of neutral direction and of the mass law must be the same ones used to define the observed photon.

For a real positive heavy coefficient $B$, the inverse on the two heavy slots of $B(J_++J_-)$ is $(J_++J_-)/B$. Eliminating them at zero momentum gives the contribution
$$
-\frac{\mu^2}{B}\,C(h)(J_++J_-)C(h)
$$
on the light subspace, with projectors onto that subspace understood. At finite momentum the inverse is a propagator. The local expression is the low-energy limit. In the standard spinor implementation this has the two insertions and inverse heavy scale of the Weinberg operator. It gives a concrete use of the same geometry that produced an unrealistic equality between the electron and neutral Dirac masses. The construction is conditional and does not derive a large scale or the choice of $h$.

#### An exact diagnostic for the author's different renderings

After symmetry breaking let $d=\mu\|h\|$. In a left-handed basis $(\nu_L,N_R^c)$ take the real one-family mass matrix
$$
\mathcal M=\begin{pmatrix}0&d\\d&B\end{pmatrix},\qquad d,B\ge0 .
$$
The entry $B$ here multiplies a conjugate-field bilinear, so its compensating charge has the opposite sign to the one required for $N_R^TC_{\rm spin}N_R$. One can choose the phases real for this example. The positive physical masses are
$$
m_\pm=\frac{\sqrt{B^2+4d^2}\pm B}{2},\qquad
m_+m_-=d^2,\qquad
m_+^2-m_-^2=B\sqrt{B^2+4d^2}.
$$

| Assumptions | What is present | What the active end can read |
|---|---|---|
| $d=0$ | The active state decouples and is exactly massless in this ansatz | A heavy state could be completely absent from this channel |
| $d>0,\ B=0$ and the number is conserved | One Dirac fermion | A nonzero mass, zero charge-violating comparison |
| $0<B\ll d$ | A pseudo-Dirac pair | Nearly Dirac propagation until the small splitting is resolved |
| $B\gg d$ | Light and heavy Majorana states | A light mass near $d^2/B$ and a heavy state with small active residue |

The last two regimes are standard possibilities. The specific proposal here is to test whether the active constraints can supply their coefficients. Taking $d=0.511$ MeV and a hypothetical light mass of $0.05$ eV gives $B=d^2/m_--m_-\simeq5.22$ TeV. This calculation assumes a single isolated family and equality to the electron link. It is an inversion of chosen inputs, neither a three-family fit nor a prediction of a new particle.

For three families, the corresponding matrix gives a useful **exact veto** even beyond the seesaw approximation. For any finite symmetric $B$,
$$
\mathcal M_6=\begin{pmatrix}0&D\\D^{\mathsf T}&B\end{pmatrix},
\qquad \det\mathcal M_6=-(\det D)^2 .
$$
Exchange the two groups of three columns. The matrix becomes block triangular and the permutation has odd sign. The six Takagi masses have product $|\det D|^2$. If the neutral Dirac link really has the three nonzero singular values of the charged-lepton link, **no neutral mass is exactly zero** in this completion. A genuinely zero mass would require a rank loss, another block or an altered field content, or a singular limiting construction. Data have not resolved the lightest mass. Nothing here fixes the number of families.

#### How to separate invisible mass from an absent mass

For positive Euclidean momentum squared $s$, strip off spin and external currents in the one-family example. The amplitude sensitive to two units of lepton number contains the matrix element
$$
\mathcal F_{LL}(s)=[\mathcal M(sI+\mathcal M^2)^{-1}]_{11}
=-\frac{d^2 B}{(s+d^2)^2+sB^2}.
$$
This follows by a two-by-two inverse. In the convention chosen it has no zero at any finite positive $s$ when $dB\ne0$. In the Dirac limit it vanishes even though the ordinary propagator is massive. At fixed $d$ the leading $1/s$ at high momentum cancels because the upper-left bare entry is zero. The next term is $-d^2 B/s^2$. Treating the light state alone at arbitrarily high energy would miss this cancellation. This is a stripped propagator test, not a nuclear decay rate. Several families, extra mechanisms and phases can cancel a particular observed channel.

More generally a fixed parent inverse propagator $\mathcal D$ read through a set of records $A_{\mathcal L}$ gives
$$
G_{\mathcal L}=A_{\mathcal L}^\dagger \mathcal D^{-1}A_{\mathcal L}.
$$
A regular, momentum-independent change of $A_{\mathcal L}$ can remove a pole from view or change the strengths. It cannot move a parent pole. With different actual backgrounds one could have $\mathcal D_{\mathcal L}$ instead. The paper owes us the equation for that dependence. Resolving a tiny splitting by giving a particle a longer flight is a change in the information one gets, even at fixed $\mathcal D$.

There is also a composition constraint on §9. If $P$ retains the three visible channels of a larger unitary passage $U$, then
$$
P U_{\lambda+\lambda'}P-PU_\lambda P U_{\lambda'}P
=PU_\lambda(I-P)U_{\lambda'}P .
$$
If the compressed evolution is exactly unitary on the retained subspace, there is no leakage. The right side describes paths that leave and return. An exact closed three-name unitary law and arbitrary excursions into extra on-shell channels are incompatible assumptions. A low-energy theory with heavy virtual partners can be an excellent approximation after matching. Summing over unreported apparatus records may require a channel on density operators instead of a single amplitude.

**Proposed test for Entry 423.** Require two configurations to reproduce the same charged sector and the same ordinary oscillation operator. Then compute a lepton-number-violating comparison with the preparation, source, propagation and detector all included. If it changes, identify where two units of charge went. If only the visibility changes, report a change of records. If the symmetry or spectrum changes, exhibit the term in the stationary action that caused it. This would turn the question into distinct calculations.

### 4. Does the scaffolding really carry information that the Lagrangian misses?

Yes, in the restricted example on pp. 40–41 of Paper II. There is a qualification on p. 37 that matters. Denote $r=\tanh\rho$ and call the proposed ratio of weak masses $R_W$ to avoid confusion with the generator of propagation. If it is the **same** second reference with the **same** invariant metric prescription, the paper's two rules imply
$$
m/\mu=\sqrt k\,r(1-r^2)^k,\qquad
R_W=\frac{m_W^2}{m_Z^2\cos^2\theta_W}=1-r^2,\qquad
\frac{m^2}{\mu^2}=k(1-R_W)R_W^{2k}.
$$

For $k=1$ the example is numerically correct.

| $r$ | $m/\mu$ | $d(m/\mu)/d\rho$ | $R_W$ if read by the same reference |
|---:|---:|---:|---:|
| $0.2$ | 0.192 | 0.8448 | 0.96 |
| $(\sqrt{97}-1)/10$ | 0.192 | about $-0.2927$ | about 0.2170 |

The right-sector overlap is $(1-r_1^2)(1-r_2^2)/(1-r_1r_2)^2\simeq0.3075$. Its $N$th power needs $N$ affected modes with the specified factorized overlap. Other matter need not contribute. The two examples have the same frozen reduced fermion coefficients. They do **not** agree in the extra observable $R_W$. In fact $R_W$ determines the distance on this branch. Both radii also exceed the illustrative small-distance condition given on p. 37. A measured precision bound would require specifying a renormalization and matching prescription. This comparison uses two proposals in the manuscript. I did not make a new precision fit. If different sectors use different references, name them and specify the rule relating them.

#### A five-reference control that retains all the radii

Use the direct sum version of the earlier scaffolding note. At a common origin take five equally weighted comparison references on one complex line with unit direction $e_1$. Their ball coordinates are the five numbers below times $e_1$,
$$
z_i=(3a,-a,-2a,b e^{i\theta},-b e^{i\theta}),\qquad 
a>0,\quad 3a<b<1 .
$$
The mean vector vanishes. This is a balance identity. A stationary equation for timelike comparison references must still be specified before calling it an outcome of the full action. No transverse direction is added. Every individual distance from the primary reference is unchanged with $\theta$. The first three anchors distinguish the axes of comparison, so changing the last pair's relative phase is not just a common rotation.

For clarity let $D_q=|q;k\rangle\langle q;k|$ be a unit Hilbert–Schmidt marker from the kernel of Paper II. Use the normalized complex tangent inclusion $W_p$ with $W_p^\dagger D_q=\sqrt k(1-\|z\|^2)^k z$. Stack five copies of $W_p/\sqrt5$ into $W$ and stack $D_{q_i}/\sqrt5$ into $b_{\rm mark}$. Both have unit normalization. Then
$$
h=W^\dagger b_{\rm mark}
=\frac{\sqrt k}{5}\sum_i(1-|z_i|^2)^kz_i e_1,
\qquad h\big|_{k=1}=-\frac{18a^3}{5}e_1.
$$
The moving pair cancels for every $k$. All five radii and the entire doublet, hence the frozen link, are fixed. Yet the scalar comparison between the first and either moving marker equals
$$
S_\pm=\left(\frac{(1-9a^2)(1-b^2)}
{1+9a^2 b^2\mp6ab\cos\theta}\right)^k .
$$
At $\theta=0$ there are two different values. At $\theta=\pi/2$ they coincide. Even an unordered list distinguishes these two configurations. With $a=0.002,b=0.008$ every ball radius is below $0.01$ and $\|h\|=2.88\times10^{-8}$ at $k=1$. No claim is made about the observed scale. The comparison is small but exact.

In the earlier exterior construction the right inclusion is Clifford multiplication by $b_{\rm mark}$ on the empty and occupied pair made from $W$. At fixed $W$, even a smooth $\theta(x)$ has $W^\dagger db_{\rm mark}=0$ and $\langle b_{\rm mark},db_{\rm mark}\rangle=0$ by the projector normalization. Consequently the induced right connection vanishes too. To see this, use $C(b)C(db)$ between the two even slots. The scalar term is the marker inner product and all remaining terms need a component of $db$ along $W$. This leaves room for an entire varying comparison that the specified projected first-order action misses. A kinetic term for the scaffolding itself could still see it.

This example controls any prescription depending only on the individual radii and the same $h$. A general multi-reference weak action may depend on the cross-comparisons. No such action has been derived here. In particular this neutral phase variation does not by itself supply a charge-two order parameter. A promising next calculation is to test which extra terms can actually see $S_\pm$ while preserving the charge-selection rules of §2.


### 5. Audit of the revised claims

#### The anomaly arithmetic survives

Order the five multiplets as quark doublet, upper quark singlet, lower quark singlet, lepton doublet, charged lepton singlet. Write $s=+1$ for left and $-1$ for right. Using the stated hypercharges, cancellation of the cubic hypercharge anomaly is
$$
s_Q+32s_u-4s_d-9s_L-36s_e=0 .
$$
Only $(+,-,-,+,-)$ and its global negative solve this. For example reduce modulo four to obtain $s_Q=s_L$. Dividing by four then reducing modulo eight gives $-2s_Q-s_d- s_e=0\bmod 8$, forcing $s_d=s_e=-s_Q$. Substitution fixes $s_u=-s_Q$. In the ordinary solution the other perturbative gauge and mixed gravitational anomalies vanish and the number of weak doublets including color is even. The completely neutral singlet cannot be assigned a hand from ordinary hypercharge. The theorem presumes one hand per multiplet, these representations, and cancellation within that family. Enlarging the spectrum changes the premise.

For the usual hands the left-minus-right traces on the fifteen states for $H=aR_3+bX$, $X=(B-L)/2$, are $(a-b)/2$ and $(a-b)^3/8$. The right-handed singlet precisely subtracts both. Since the cubic identity holds for all $a,b$, its coefficients also test the mixed Abelian terms in this two-generator span. For $Y_{\rm o}=R_3-X$ the deficits are $1,1$. Calling $Q_{\rm o}$ a label requires no new gauge field. Gauging the extra direction with the paper's fixed charges and minimal completion requires compensation. The proposed singlet supplies it. That argument alone does not require a light sterile particle, fix its mass or exclude other anomaly-canceling sectors.

**Edit the prior-work sentence.** Lohitsiri and Tong study the converse under specified assumptions on representations and quantization. Their equations (4)–(5) include a degenerate branch as well as the observed branch up to normalization and relabeling. Avoid the blanket statement that anomaly cancellation alone fixes all hypercharges. Roepstorff already obtains the quarter in the exterior-algebra construction. The outstanding question is which trace the actual gauge kinetic term uses. The lepton-only and family counts still give different angles.

**Weak turns.** For the stated homogeneous lift bundle, the difference of invariant connections at the origin would be an equivariant linear map from the tangent to the endomorphisms. The reference reflection is minus on the tangent and acts by conjugation by a scalar on the endomorphisms. Such a map vanishes. The curvature generators span $\mathfrak u(2)$. This is uniqueness of a particular invariant transport. It does not give the kinetic coefficients, all matter couplings or a quantized gauge theory. Mixing the lift degrees with a new comparison is additional structure.

**Records and mass.** In the formula on p. 41 group the gamma factors with a fraction bar. For $k=2r$ the contrast is
$$
V_k(q)=\left|\frac{\Gamma(k/2+iq)\Gamma(k)}
{\Gamma(k+iq)\Gamma(k/2)}\right|^2
=\prod_{j=r}^{2r-1}\frac{j^2}{j^2+q^2}.
$$
At fixed $q$ it tends to one. At fixed $k$ it vanishes as $|q|\to\infty$. In the joint scaling $q=u\sqrt{k}$ the logarithm tends to $-u^2$ by expanding the product. The corresponding large-$k$ claim for general positive $k$ follows from the gamma ratio. Phrase $e^{-q^2/k}$ as an asymptotic in this range. No mass-dependence of $q$ follows from this step.

#### Counting paper, Proposition 2(c), pp. 3–4

The finite determinant argument needs the factorial of the number of visits. The detailed record note contains this factor. The printed proof loses it. The continuum claim can be saved.

Let $H$ have zero diagonal. For the same row and column margins $k_i\ge0$, set
$$
Z_k=\sum_{N:\,\mathrm{margins}\ k}\prod_{ij}\frac{H_{ij}^{N_{ij}}}{N_{ij}!}.
$$
Write $H[k]$ for the matrix with row and column $i$ each repeated $k_i$ times. Then
$$
\operatorname{per} H[k]=Z_k\prod_i(k_i!)^2,\qquad
\frac1{\det(I-H)}=\sum_k\frac{\operatorname{per}H[k]}{\prod_i k_i!}
=\sum_k Z_k\prod_i k_i! .
$$
The first identity assigns row and column copies. The second is MacMahon's master theorem. For two cells with off-diagonal entry $h$, at $k=(2,2)$ the coefficients of $h^4$ are respectively $4$ for the permanent, $1$ for the determinant series and $1/4$ for the unweighted table. A numerical check of the middle sum cannot verify equality with the last.

**Proposed replacement proof of the limiting step.** Use the unit-normalized measure on $S^3$, cells of masses $v_i$ and vanishing maximum diameter, and cell averages $\bar G_{ij}$ of the inverse chord kernel. Set $H_{ij}=t\sqrt{v_i v_j}\,\bar G_{ij}$ off the diagonal, $H_{ii}=0$, $0\le t<3\pi/8$. Here $\|H\|\le8t/(3\pi)$ by compression and nonnegative entries. Jensen's inequality and $\int G(x,y)^2d\sigma(y)=1$ give $\sum_j H_{ij}^2\le t^2v_i$. Include the empty table. Write $Z_{\rm plain}=\sum Z_k$ and $Z_{\rm routed}=\sum Z_k\prod k_i!$. These sums differ only on a repeated visit.

Under the normalized routed measure, multiplying row $i$ by $z$ gives the probability generating function $1/[1+(1-z)m_i]$ by the determinant lemma, with $m_i=[(I-H)^{-1}]_{ii}-1$. Thus $\Pr(k_i\ge2)\le m_i^2$. Since $H_{ii}=0$, $m_i=[H(I-H)^{-1}H]_{ii}\le t^2v_i/(1-8t/(3\pi))$. Consequently
$$
0\le 1-\frac{Z_{\rm plain}}{Z_{\rm routed}}
\le\sum_i m_i^2
\le \frac{t^4\max_i v_i}{(1-8t/(3\pi))^2}\to0 .
$$
The off-diagonal cell kernel converges in Hilbert–Schmidt norm by square integrability, including vanishing contribution from the omitted diagonal cells. Since $\mathrm{tr}\,H=0$, the determinant tends to $\det_2(I-tG)$. Equivalently pass to the limit in $\sum_{n\ge2}\mathrm{tr}\,H^n/n$ using the uniform norm bound. The two counts therefore have the same continuum limit. Adversarially close point samples would require separate control.

**Second normalization correction.** In the R1517 record §6 and the printed description of the test near line 398, the open-chain operator is $G_t=G(I-tG)^{-1}$. With $g_n=2/[\pi(n^2-1/4)]$ and $C_{4,n}=1/(2n)$ the exact identity is
$$
(2C_4)^2=(\pi/2)\,G_{-\pi/8}.
$$
Here the square is operator composition with the stated measure. At $n=1$ the two sides before the factor would be $1$ and $2/\pi$. The test arithmetic includes the factor. Its prose drops it. The network paper's correction to the inverse of twice the correlation on p. 13 is right.

The finite sum establishes a Gaussian determinant for this choice of weights. To identify fields specify the observables or insert sources. Normal order the insertions if the diagonal is excluded. An open chain with at least one link gives $G_t$ with its endpoint convention, while the resolvent includes the contact term $I+tG_t$. The spatial operator's square summability explains why this regularized determinant exists. It gives no ultraviolet finiteness theorem for a dynamical four-dimensional quantum gravity.

### 6. The two Paper I proofs I would fix immediately

#### Proposition 37, the cost of a stop, p. 22

Keep the result and say $C^2$ on the open future timelike cone. The following gives a proof without a Lie algebra cohomology citation.

> Antisymmetrizing the cocycle identity gives additivity of $f(a,b)=F(a,b)-F(b,a)$ in each argument. Each continuous additive map extends linearly to differences of cone elements, since two representations of the same difference give the same sum after cross-addition. Thus $f$ is bilinear. Subtract $f/2$ to get a symmetric cocycle $G$. Its mixed Hessian $M$ satisfies $M(a+b,c)=M(a,b+c)$. For any two decompositions of $u$ choose the same sufficiently small future timelike vector $v$ that can be subtracted from both first summands. Both values then equal $M(v,u-v)$. Hence $M(x,y)=N(x+y)$ and $N$ is symmetric. Locally each column is a gradient by holding $y$ fixed. On the convex cone these continuous locally exact one-forms have global primitives. Symmetry allows a second integration, giving $N=\nabla^2s$. The remainder after subtracting $s(a+b)-s(a)-s(b)$ has zero mixed derivative and is a sum of one-variable terms. Symmetry and the cocycle identity make it constant, absorbed in $s$.
>
> Zero cost on each straight timelike ray makes $s$ homogeneous of degree one by continuous additivity along that ray. Lorentz invariance kills the two-form in $3+1$ dimensions and makes $N$ a covariant Hessian. Euler's identity gives $N(u)u=0$. At a unit rest vector, rotations force the remaining spatial block to be scalar. Transitivity on the unit future hyperboloid and homogeneity of degree $-1$ then give $N=\kappa\nabla^2\ell$ throughout the cone. The residual linear term in $s$ cancels. The positive mass sign and size are separate physical choices.

#### Proposition 38(a), the amplitude of a step, p. 23

The integral by itself permits **every subset of degrees**, including just degree one. The reference covariance condition is doing indispensable work. State it for the nonzero analytic amplitude on undamped nonparallel pairs, including orthogonal pairs, for every small reference boost, with nonvanishing factors separated by endpoint. Use damping as an Abel regulator with additive widths in the composition integral. A fixed finite damping factor need not obey the undamped boost law.

> Absorb dates in the unit vectors $x,y$ and let $w=y^\dagger x$. Write $A=f(w)$, analytic for $|w|<1$. For every small boost suppose $f((gy)^\dagger gx)=a_g(x)b_g(y)f(w)$. If $f(0)=0$, boosting an orthogonal pair along its first member gives a continuum of zeros accumulating at zero, so $f$ vanishes identically. Exclude this case. Composition gives $c_0=1$.
>
> For the infinitesimal ball boost $\dot x=v-x(v^\dagger x)$ one obtains $\dot w=(1-w)(y^\dagger v+v^\dagger x)$. Form the quotient of the four amplitudes for $x,x'$ and $y,y'$ with diagonally opposite corners in the numerator. All endpoint factors cancel. Near orthogonal pairs the four amplitudes are nonzero. Its logarithmic derivative says that the rectangular difference of $H(w)(y^\dagger v+v^\dagger x)$ vanishes, where $H=(1-w)f'/f$. Comparing $v$ and $iv$ isolates the vector-valued rectangular difference of $H(w)x$. Choose linearly independent $x,x'$ sufficiently close and let $y,y'$ vary near a vector perpendicular to $x$. The coefficients of $x,x'$ must vanish separately. Thus $H(y^\dagger x)=H(y'^\dagger x)$ locally. The inner products sweep a disk near zero. Analytic continuation of $(1-w)f'=p f$ gives $f=(1-w)^{-p}$ on the disk. Here $p=c_1$ is zero or two by composition. The constant and inverse square satisfy the endpoint law directly.

This makes the conclusion stronger editorially because no smoothness of the unspecified endpoint factors was used. The extra covariance premise should travel with the claim in the abstract, introduction and guide. Neither this calculation nor the stop-cost theorem supplies an interacting path measure.

### 7. Static gravity, the event bounds and the guide

**Paper III, pp. 22–23.** The new Bianchi calculation gives $\rho\,dN=0$. On a smooth connected leaf with positive lapse, a nonzero smooth pressureless density at rest is forced to be constant. In each nonzero component the lapse is constant and its equation fixes the density. Such a component cannot end continuously at zero. This argument does not apply to orbiting matter or to a punctured exterior. Around an empty round leaf the product is second order, which preserves the first-order force calculation. The existence of that first-order solution alone does not give a family of exact static dust solutions.

**The constant mode.** Let $R=16\pi G\rho+2\Lambda$ and expand about $R_{ij}=2h_{ij}/\ell^2$ on a closed vacuum leaf. Integrating the first variation of the scalar curvature eliminates the divergence. Since $\delta V=\frac12\int h^{ij}\delta h_{ij}dV$ one obtains
$$
-\frac4{\ell^2}\delta V=16\pi G\,\delta M+2V_0\delta\Lambda.
$$
A positive mass perturbation cannot hold both $V$ and $\Lambda$ fixed in this linearization. If the volume is held, the multiplier must respond. In the radial normalization at fixed $\ell$ the volume can respond instead. A spatially constant shift leaves the first-order force unchanged. Specify which normalization is used before comparing the actions.

**Event paper, Theorem 8(e).** The interval stated in the draft survives. The supplement in this kit gives a proposed stronger result for the particular right-angle configuration. Count reduced words by displacement rather than word length. The obstruction and a matching construction identify the supremum exponent as half the displacement growth rate. The two scalar bounds put it near $0.312$. Check the proof independently before using it. The endpoint itself and uniformity over other reference choices are not claimed.

**Guide and other open items.** Keep the natural-density misfit of 83 visible next to the optimized one. Report all nine cosmology readings, their common data selection and fitted parameters together, with the new one clearly identified as exploratory. In Paper III distinguish the weighting of the lensing stack from the weighting of the rotation-curve score. The calibration and the benchmark can share information even when the score is computed on different objects. The revised heat normalization in the records paper is consistent with $\sum_{n\ge1}nq^n=q/(1-q)^2$.

### 8. Revision order and references

1. Repair the count proof and the factor in the record output. Add the two explicit arguments for Paper I while the hypotheses are easy to check.
2. Cross-reference Paper II's second charge in Records §9. Replace the unqualified statement about a singlet mass. Add the vacuum-to-top result as a conditional representation lemma.
3. Show the two-step neutral projection and state what would set its coefficient. Give the five-reference control if space permits. Keep the distinction between a matter action, its gravitational variation, and the action selecting the scaffolding explicit.
4. Preserve a short central question for the next research round. Can the same record rule that fixes the ordinary charged link supply a charge-two comparison in some backgrounds, and forbid it in others, without fitting a separate neutral mass by hand?

**Sources used alongside the supplied archive.** The underlying representations, anomaly cancellation, Majorana mechanisms and pseudo-Dirac limits have substantial precedents. The operator calculation above is an application to the paper's choices. No priority claim is intended.

* [Particle Data Group, Neutrino Masses, Mixing, and Oscillations](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-neutrino-mixing.pdf), especially the limits of oscillation measurements and the role of Majorana phases.
* [Beacom et al., Pseudo-Dirac Neutrinos, a Challenge for Neutrino Telescopes](https://arxiv.org/abs/hep-ph/0307151).
* [Ma and Srivastava, Dirac or Inverse Seesaw Neutrino Masses from Gauged $B-L$ Symmetry](https://arxiv.org/abs/1504.00111), including alternatives to the conventional singlet assignments.
* [Lohitsiri and Tong, Hypercharge Quantisation and Fermat's Last Theorem](https://arxiv.org/pdf/1907.00514), particularly the qualifications in the main text.
* [Roepstorff, Superconnections and the Higgs Field](https://arxiv.org/pdf/hep-th/9801040).
* [Etingof and Pak, a treatment of MacMahon's master theorem](https://www.math.ucla.edu/~pak/papers/et6.pdf).

