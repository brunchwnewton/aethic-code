# The two possible weak currents and the records that distinguish them

**Research continuation for Paper II and the paper on records · 30 December 2026**

**Main result.** Starting with the two internal rotations already available on the four lepton slots, a symmetric model of distinguishable returns has two equivalent minima. Either minimum suppresses one of the charged currents. If the returns are indistinguishable the preference disappears. This result requires a specific fluctuation law and a fixed total alignment strength. The fermion anomaly calculation is independent and cannot choose the winning hand.

The mathematical work below tests a possible mechanism. There is no experimental inference of new gauge bosons or a right-handed neutrino. I have left the manuscripts intact.

## 1. Where the electroweak construction stands

Read Paper II, “A second column”, “Two meanings of one phase”, “Neither, radius, charge, both” and “Three names” alongside the following notes.

| Previously developed | Location | What survives |
|---|---|---|
| Comparison of several reference structures | *Active-Electroweak.md*, §§2–5 | Explicit local connection, all four potentials and nonlinear curvatures, a conditional mass form |
| The second charged transition | *Ortho-Charge-and-Handedness.md*, §§2–5 | An exact operation exchanging the two hands while preserving charge |
| Chiral anomaly tests | *Anomalies-and-Three-Records.md*, §§1–3 | Full one-family cancellation in the usual four-dimensional chiral quantization |
| Sum over closed comparisons | *Active-Fields.md*, §§7–8 | A route to gauge kinetic energy, with the real loop cost blind to conjugation of a family |

The first construction uses a shared comparison space. For local reference connections $\mathcal A_j$, weights $w_j$ summing to one, and unitary identifications $V_j$ with the common doublet,

$$
\mathcal A=\sum_j w_j(V_j^\dagger\mathcal A_j V_j-iV_j^\dagger dV_j).
$$

The identifications are essential. A single canonical active-space reference with a parallel selected vector cannot support a nonflat pure photon on a patch. Two oppositely turning calibrated disks can. With $\eta_0=\sinh^2\rho\,d\phi$ their common connection is $\operatorname{diag}(3w-1,3w-2)\eta_0$. At $w=1/3$ the first component is neutral, and the second has curvature $-d\eta_0$. With sufficiently many independently adjustable comparisons arbitrary smooth local potentials are representable.

In the aligned weak doublet and with $D=d+i\mathcal A$,

$$
\mathcal A=
\begin{pmatrix}
g_Z Z/2 & g W^+/\sqrt 2\\
g W^-/\sqrt 2&-e A+g_Z(\sin^2\theta_W-1/2)Z
\end{pmatrix},
\qquad
\mathcal F=d\mathcal A+i\mathcal A\wedge\mathcal A .
$$

Here $g_Z^2=g^2+g'^2$, $e=g\sin\theta_W$, and $W^-=\overline{W^+}$. The curvature includes the interactions between charged and neutral potentials. For example its charged components are $dW^\pm\pm i(eA+g\cos\theta_W Z)\wedge W^\pm$. All four real gauge directions are present. Any given field configuration still requires boundary data, sources, and a dynamical law. The identification with an internal weak space separate from physical spin is an assumption.

## 2. The object that can carry both hands

Write $r,c$ for the two internal slots called radius and charge. Neither slot is a distance. Use the exterior algebra of the doublet with basis $1,r,c,r\wedge c$. Let $a_i^\dagger$ mean add a slot by exterior multiplication and $a_i$ remove it by contraction. These operations change labels of one state. They are not operators creating another physical particle.

| Internal label | Lepton reading | Quark reading for each color |
|---|---|---|
| $1$ | $N_R$ if present | $u_R$ |
| $r$ | $\nu_L$ | $u_L$ |
| $c$ | $e_L$ | $d_L$ |
| $r\wedge c$ | $e_R$ | $d_R$ |

The assignment of these internal sectors to spacetime chirality is what has to be explained physically. The exterior algebra alone has no Lorentz helicity.

With $N=n_r+n_c$ there are two commuting triples,

$$
L_+=a_r^\dagger a_c,\qquad L_3=(n_r-n_c)/2,\qquad L_-=L_+^\dagger,
$$

$$
R_+=a_c a_r,\qquad R_3=(1-N)/2,\qquad R_-=R_+^\dagger .
$$

The first exchanges $c$ and $r$. The second exchanges the pair and the empty slot. Each obeys $[T_+,T_-]=2T_3$. This is the internal $\mathfrak{spin}(4)=\mathfrak{su}(2)_L\oplus\mathfrak{su}(2)_R$ algebra of the two complex modes. It is distinct from the Lorentz algebra of spacetime. The standard left–right symmetry framework is an established precedent.

There is a particularly useful involution,

$$
J_r=a_r+a_r^\dagger,\qquad J_r^2=1,\qquad
J_r L_iJ_r=R_i.
$$

It toggles the radius label. In the notation of the earlier notes $k=0$ for leptons and $k=2$ for quarks. Define $X=(B-L)/2=k/3-1/2$. Then

$$
Q=L_3+R_3+X=k/3-n_c,\qquad Q_{\rm o}=Q-2X.
$$

$J_r$ preserves both charges. It exchanges the two ways a charge-raising transition can occur. The old complementary-charge rule cannot distinguish them. To turn this into parity of a physical theory one would have to specify the spacetime reflection, fermion action, and transformation of the background too.

**Kinematic reduction.** In a fixed frame the projection of an internal generator onto its degree-preserving part is

$$
\mathcal P_N(A)=\int_0^{2\pi}e^{i\alpha N}A e^{-i\alpha N}\,\frac{d\alpha}{2\pi}.
$$

$[N,L_\pm]=0$ while $[N,R_\pm]=\mp2R_\pm$. Thus $\mathcal P_N$ keeps $L_\pm$ and removes $R_\pm$. Ordinary complex-linear changes of the doublet preserve $N$ automatically. For a moving frame the invariant condition is $DN=0$. This is a reduction of the admissible transport. Applying an average to an arbitrary gauge potential without fixing the associated reduction would be gauge dependent. Averaging amplitudes can hide a transition while its squared strength survives. A physical suppression requires stronger dynamics or an actual restriction of the allowed comparisons.

## 3. A two-stage reduction to ordinary electroweak theory

Start with independent candidate transports for $SU(2)_L$, $SU(2)_R$, and $U(1)_X$, suppressing color. This enlarges the original $U(2)$ model. Choose a **bosonic comparison vector** $h_R$ with the transformation properties of the upper component of $(1,2)_{-1/2}$. It carries the internal labels of the empty lepton slot. It is not a vacuum expectation value of a fermionic neutrino.

A transformation preserving this vector must leave out $R_1,R_2$ and satisfy $\alpha/2-\beta/2=0$ for $\alpha R_3+\beta X$. Hence the remaining gauge algebra is

$$
\mathfrak{su}(2)_L\oplus\mathfrak u(1)_Y,\qquad Y=R_3+X.
$$

Only holding the ray would leave both Abelian directions. Holding the relative phase through a coherent comparison is essential. Replacing $h_R$ by $h_L=J_rh_R$ gives the mirror option. The subsequent smaller alignment of $h_L$ leaves only $Q$ in the electroweak sector.

For the usual isotropic doublet gradient cost and canonical gauge kinetic normalization, the neutral terms are

$$
\frac{v_L^2}{8}(g_L W_L^3-g_X B_X)^2+
\frac{v_R^2}{8}(g_R W_R^3-g_X B_X)^2 .
$$

The massless photon is exactly proportional to $(1/g_L,1/g_R,1/g_X)$ in these three coordinates. The charged terms give $m_{W_i}=g_i v_i/2$. As $v_R\gg v_L$,

$$
g_Y^{-2}=g_R^{-2}+g_X^{-2},\quad
m_Z^2=\frac{v_L^2}{4}(g_L^2+g_Y^2)
\left[1+O(v_L^2/v_R^2)\right].
$$

This is a conventional left–right completion in the active labels. A kinematic projection need have no physical $W_R$. A dynamical realization at finite $v_R$ has an additional heavy charged pair and a heavy neutral combination. A direct right-handed current is then possible at a suppressed level. These interpretations would have different experimental consequences.

## 4. An exact sense in which anomaly cancellation recovers the same direction

Assume the ordinary four-dimensional chiral measure and the table in §2 including all three quark colors. For any $H=\alpha R_3+\beta X$, the mixed gravitational trace $\operatorname{Tr}_{L-R}H$ and the cubic trace $\operatorname{Tr}_{L-R}H^3$ vanish with all 16 states. For instance $X$ is vectorlike, the two members of each right doublet have opposite $R_3$, and $3(1/6)-1/2=0$ removes the $R_3^2 X$ term. Both weak triples have four doublets including colors and pass the usual mod-two test on spin spacetime.

Now consider precisely the **15-state light spectrum** with the empty lepton slot omitted, with no compensating fields or terms. The only subtracted state was right-handed with eigenvalue $(\alpha-\beta)/2$. Its sign in the former trace was negative. Therefore

$$
\boxed{
\operatorname{Tr}_{L-R}^{15}H=\frac{\alpha-\beta}{2},\qquad
\operatorname{Tr}_{L-R}^{15}H^3=\left(\frac{\alpha-\beta}{2}\right)^3 .
}
$$

Both tests independently leave only the direction $\alpha=\beta$, namely $Y$, within this two-dimensional span. This is **the same condition as preserving $h_R$**. It uses the imposed omission of the state. With the 16th state retained both coefficients vanish for every direction in that plane. A heavy field integrated out can also leave additional terms in a low-energy action. The 15-state argument applies to the stated standalone spectrum.

Under $Y$ the mixed weak coefficient is $-1/2+3(1/6)=0$. The color coefficient is proportional to $2(1/6)-2/3-(-1/3)=0$, and color is vectorlike. There are four left doublets. The even number is essential for the separate large-transformation sign test. Under the surviving ordinary gauge group $N_R$ is a complete singlet, so one can restore or omit it without affecting these cancellations.

A useful warning follows. Trying to gauge the right triple on only the remaining three right quark doublets would fail the usual $SU(2)$ global test. Simply erasing one component of the lepton doublet does not even preserve the full right algebra. Projecting the allowed symmetry and projecting the states have to be consistent.

**What this settles.** With conventional chiral quantization the surviving anomaly coefficients are the standard ones, family by family. Anomaly freedom does not distinguish a consistently mirrored theory. It also does not force three replicated generations. The bosonic determinants below do not calculate the phase of a chiral fermion measure.


## 5. Could records select a hand without an explicit preference?

Here is a finite model inspired by the distinction between held and summed alternatives. The new ingredients are real nonnegative shares $x,y$ of a fixed total strength $x+y=1$, two exchange-related bosonic channels, and a space of possible return labels. Their unit record vectors $v_L,v_R$ have overlap magnitude $\eta=|v_L^\dagger v_R|$. This is the distinguishability of the two possible returns. It is distinct from the phase coherence of the lift within a single return.

Suppose the two sectors have the same positive comparison matrix $D$ and endpoint map $B$ after identifying them by $J_r$. In the simplest version all fluctuations are complex Gaussian. Couple each sector to a common bank of singlets with blocks

$$
C_L=s\sqrt{x}\,(v_L^\dagger\otimes B),\qquad
C_R=s\sqrt{y}\,(v_R^\dagger\otimes B).
$$

The total Hermitian precision matrix is

$$
\mathscr D=\begin{pmatrix}D&0&-C_L\\0&D&-C_R\\-C_L^\dagger&-C_R^\dagger&I\end{pmatrix}.
$$

Take $M=B^\dagger D^{-1}B$ with eigenvalues $\lambda_j$ and $a_j=s^2\lambda_j<1$. Eliminating the two upper blocks gives the singlet precision $I-s^2(xv_Lv_L^\dagger+yv_Rv_R^\dagger)\otimes M$. The two-record matrix has trace one and determinant $xy(1-\eta^2)$ on their two-dimensional span, using a second zero direction when the records coincide.

The Gaussian integral is proportional to $1/\det\mathscr D$. Its negative log, with the uncoupled part removed, is exactly

$$
\boxed{
F(x)=\sum_j\log\left[1-a_j+a_j^2(1-\eta^2)x(1-x)\right].
}
$$

This is the key finite calculation. No term favoring the left over the right has been inserted.

- If $\eta=1$ the cost is flat. There is no selection.
- If $\eta<1$ and at least one $a_j>0$, the two endpoints are exactly degenerate minima. The balanced point is a maximum on this interval.
- For weak coupling the excess relative to an endpoint begins as $(1-\eta^2)x(1-x)\sum_j a_j^2$. The first preference is fourth order in $s$.
- Holding the auxiliary variables at fixed values instead of summing them removes this determinant mechanism. That alternative is a different model of what is recorded.

An endpoint in this model means that a single alignment channel is active. Selecting the right alignment suppresses the right charged generators and leaves left gauge transport available. This reversal between *the hand aligned* and *the hand still free* is the reason the construction is potentially useful.

The finite system does not spontaneously choose a unique side. A symmetric probability distribution still has mean $x=1/2$. Repetition in many independent cells with one shared $x$ would multiply the cost difference by the number of cells. The next calculation addresses correlations between cells. A physical selection measure and an explanation for the actual branch remain open. The model assumes the fixed total and nonidentical return records. It does not generate the smaller second scale $v_L$, the spacetime chirality assignment or the quantum statistics. With exactly one endpoint and no further breaking there are still four unbroken electroweak directions.

### Numerical example

The script uses a four-site graph and sets the strongest $a_j$ to $0.40$. It evaluates the full block determinant independently at 21 shares for each overlap.

| Return overlap $\eta$ | Cost of equal shares above one endpoint |
|---:|---:|
| 0 | 0.0890075 |
| 0.60 | 0.0574762 |
| 0.95 | 0.0088779 |
| 1 | 0 to numerical precision |

These values have no particle mass calibration.

### Does the choice have to be the same across the graph?

We can drop the assumption of a common $x$. Keep the two direct channels identical and uncoupled, and give each return index $i$ a local share $x_i$, $y_i=1-x_i$. Define two maps into the enlarged record space by $W_L e_i=\sqrt{x_i}\,v_L\otimes e_i$ and $W_R e_i=\sqrt{y_i}\,v_R\otimes e_i$. The effective matrix and cost are

$$
K=W_L M W_L^\dagger+W_R M W_R^\dagger,\qquad
F=\operatorname{Tr}\log(I-s^2K).
$$

**Result.** On every connected component of the nonzero matrix entries $M_{ij}$ with positive diagonal, if $\eta<1$ the exact minima are the two uniform, single-channel choices. If $\eta=1$, every uniform share minimizes the cost, but varying it across a connected component costs extra. The graph that matters here is the one seen by the returns, which need not be the original nearest-neighbor graph.

**Proof.** The maps obey $\sum_a W_a^\dagger W_a=I$ and $\sum_a W_a W_a^\dagger\le I$. Take eigenbases of $M$ and $K$. Each eigenvalue of $K$ is a weighted sum of those of $M$ with weights $\sum_a|\langle f_i,W_a e_j\rangle|^2$. The column sums are one and the row sums at most one. Supply any row deficit with eigenvalue zero. Concavity of $\log(1-s^2u)$ gives $F\ge\operatorname{Tr}\log(I-s^2M)$. Either pure uniform choice attains this bound.

For strictness the second moment already suffices. The coefficient of $|M_{ij}|^2$ in $\operatorname{Tr}K^2$ is

$$
x_i x_j+y_i y_j+2\eta^2\sqrt{x_i x_j y_i y_j}
\le(\sqrt{x_i x_j}+\sqrt{y_i y_j})^2\le1.
$$

When $\eta<1$ a mixed share makes the diagonal coefficient strictly smaller than one. When $\eta=1$ equality on a link requires identical shares there. Higher moments cannot compensate, by applying the same weight argument to the convex functions $u^n$. This proves the statement for complex positive semidefinite $M$ as well.

**An abrupt boundary.** Partition the indices into two domains $A,B$ selecting opposite pure channels. Then $K$ only retains the principal blocks of $M$ on those two domains, plus zero modes. Set $D_A=I-s^2 M_{AA}$, $D_B=I-s^2 M_{BB}$, and $T=D_A^{-1/2}s^2M_{AB}D_B^{-1/2}$. The exact cost relative to uniform alignment is given by the Schur determinant,

$$
F_{\rm wall}-F_{\rm uniform}=-\log\det(I-T^\dagger T)
=\sum_j-\log(1-\sigma_j(T)^2).
$$

It is positive if the two domains communicate through $M$. An important distinction emerged in the numerical check. For this **abrupt pure boundary** the cost is independent of $\eta$. The two direct channels cannot propagate into one another across it, even for identical auxiliary labels. Distinguishability penalizes local mixing. Communication penalizes spatial disagreement. For unit overlap, a gradual change can spread the cost out. No finite universal surface tension or cosmological domain distribution follows from the finite graph result.

On the four-return example the cost of a sharp two-against-two boundary was $0.03321814$ at each of the four overlaps. I checked all $5^4$ configurations on a five-value grid of shares at each overlap. The first three overlaps gave two minima each. At unit overlap all five uniform choices minimized the cost.


## 6. One comparison law for curvature and alignment

For the surviving weak doublet give a graph edge $ij$ direct transport $tU_{ij}$ with $U_{ji}=U_{ij}^\dagger$. Also permit a route via one auxiliary singlet on the edge, with links $s h_i,s h_j$ into the endpoint doublets. Each $h_i$ is a unit vector. A change of frames $g_i$ takes $h_i\mapsto g_i h_i$, $U_{ij}\mapsto g_i U_{ij}g_j^\dagger$. Use a Hermitian adjacency matrix $\mathscr A$ with these blocks and assume $\|\mathscr A\|<1$. Sum the same bosonic closed walks as in *Active-Fields.md*,

$$
-\log Z=\operatorname{Tr}\log(I-\mathscr A)
=-\sum_{n\ge1}\operatorname{Tr}(\mathscr A^n)/n .
$$

**Triangle.** Three starting points cancel $1/3$ and the two orientations give $-2ts^2\operatorname{Re}(h_i^\dagger U_{ij}h_j)$. Relative to alignment this is

$$
\boxed{ts^2\|h_i-U_{ij}h_j\|^2.}
$$

**Square.** On an ordinary hypercubic graph the elementary direct square gives $2t^4(d-\operatorname{Re}\operatorname{tr}U_\square)$ in representation dimension $d$. This is the two-route interference cost. On a smooth patch it begins with curvature squared. The triangle begins with $|D_\mu h|^2$. Together they supply the leading forms of a gauge kinetic term and a fixed-length Higgs orientation term. New ingredients were required to admit a second route and identify its endpoints. A propagating radial Higgs particle requires additional dynamics.

In an aligned frame $h=(1,0)^T$, write a small Hermitian link generator as $A=\left(\begin{smallmatrix}a&c\\\bar c&b\end{smallmatrix}\right)$. Then $\|Ah\|^2=a^2+|c|^2$. The lower diagonal direction is invisible and gives the unbroken photon. A ray comparator, which uses only $hh^\dagger$, would lose the upper phase as well and leave a second diagonal freedom.

### A difference between holding and summing the intermediate comparison

Let $z$ be the degree of a regular graph, $A_U$ its direct adjacency before multiplying by $t$, $D=I-t A_U$, and $B$ the map whose edge column is $h_i,h_j$ at the two ends. The full block precision is $\left(\begin{smallmatrix}D&-sB\\-sB^\dagger&I\end{smallmatrix}\right)$.

**Held auxiliary values.** Conditional on all singlet amplitudes equal to one, integrating the doublets gives the direct closed walks plus an open term with source $\kappa h=zs\,h$. With $c_0=1-zt>0$ and $L_U=zI-A_U$, the open term measured from exact alignment is

$$
\kappa^2\langle h,(c_0^{-1}I-D^{-1})h\rangle
=\frac{\kappa^2t}{c_0^2}
\langle h,L_U(I+tL_U/c_0)^{-1}h\rangle .
$$

Its leading long-wavelength form is a common alignment stiffness. For a homogeneous generator on one axis, uniform $h$, the quadratic coefficient is exactly $\kappa^2t/c_0^2$ times $a^2+|c|^2$. This is the contribution of the held source. It leaves out the purely kinetic fluctuations of the direct determinant.

**Summed auxiliary values.** Integrating the singlets as well gives the exact cost $\log\det(D-s^2BB^\dagger)$. Longer closed paths matter. On an infinite hypercubic graph of spatial or Euclidean dimension $d_0$, let $C=\sum_i\cos k_i$ and write

$$
p=[1-2tC-2s^2(d_0+C)]^{-1},\qquad
q=[1-2tC]^{-1}.
$$

Take $2d_0 t+4d_0s^2<1$ as a sufficient positive bound. In the aligned frame at zero background the two diagonal propagators are $p,q$. Apply the same small generator $A$ to every link of direction one only. The quadratic cost per site is

$$
I_\parallel a^2+I_\perp|c|^2+0\cdot b^2,
$$

$$
\begin{aligned}
I_\parallel &=2ts^2\int \sin^2 k_1\,p^2,\\
I_\perp &= I_\parallel+2t^2\int \sin^2 k_1\,(p-q)^2 .
\end{aligned}
$$

Integrals are normalized Brillouin-zone averages. To verify, at second order the matrix change inside the logarithm is $2t\sin k_1 A+t\cos k_1 A^2$. Use the expansion of $\operatorname{tr}\log$ and integrate $\partial_{k_1}(\sin k_1\,p)$ and $\partial_{k_1}(\sin k_1\,q)$ to zero. A constant unbroken photon only translates periodic momentum in the second channel. This statement concerns the infinite lattice. On a finite torus winding holonomies may matter.

For positive couplings the summed model splits the stiffnesses. At $d_0=4,t=0.06,s=0.10$ a $32^4$ momentum grid gives $I_\parallel=0.000814617$, $I_\perp=0.000883124$, ratio $1.08410$. The held case gives ratio one. **These are responses of the alignment to a uniform twist, not pole masses.** A prediction for the $W/Z$ ratio would require the kinetic responses at nonzero momentum, conversion of graph units and the rest of the quantum theory. The distinction nevertheless shows why a seemingly innocuous choice of what to sum can matter.

## 7. Does the earlier angle survive?

For a direct loop of $U$ acting on a doublet $E$, the full exterior space has character $1+\operatorname{tr} U+\det U$. If $U=e^{iH}$, the quadratic trace in that representation is

$$
\operatorname{Tr}_{\Lambda E}(d\Lambda H)^2
=\operatorname{tr}H^2+(\operatorname{tr}H)^2
=6\,\langle(z^\dagger H z)^2\rangle_{z\in S^3}.
$$

This supplies exactly Paper II's isotropic phase-response metric, up to normalization, from ordinary direct loops counting every exterior slot. A gauge kinetic count need not be the set of fermions in the anomaly measure.

| Representation used by equal direct loop weights | $\sin^2\theta_W$ with that kinetic normalization alone |
|---|---:|
| Bare doublet | $1/2$ |
| Four exterior slots of one lepton family | $1/4$ |
| Quarks and leptons of a whole family | $3/8$ |

These are different candidate matching rules. A mass scale, renormalization prescription and a physical reason for weighting the comparisons are needed before comparing to data. The real loop trace also gives the same cost for conjugate exterior families. Section 5 introduces extra information capable of distinguishing alternatives. It does not derive a chiral fermion determinant from a real count.

### Recommended next test

Allow the overlap, the reference and the gauge transport to relax together. Compute the momentum dependence of the charged and neutral propagators about one aligned region. In particular, test whether the cost for spatial disagreement survives that joint variation, and whether the smaller second alignment can arise without an independently specified second scale.

### Checks and standard background

Run `python EW-Loop-Checks.py` with NumPy. The kit includes the results. The tests cover 48 finite graphs, the two ways of treating singlets, direct Fourier determinants, the parity map, 81 Abelian charge combinations, and the two-stage neutral mass matrix. These are internal checks with no experimental fit. The earlier electroweak and field scripts were also rerun separately.

- [Particle Data Group, Electroweak Model and Constraints on New Physics](https://pdg.lbl.gov/2025/reviews/rpp2024-rev-standard-model.pdf), for conventional fields and normalizations.
- [Baez and Huerta, The Algebra of Grand Unified Theories](https://arxiv.org/abs/0904.1556), for left–right and exterior constructions.
- [Bilal, Lectures on Anomalies](https://arxiv.org/abs/0802.0634) and [Wang, Wen and Witten, A New SU(2) Anomaly](https://arxiv.org/abs/1810.00844), for the distinction between local traces and global consistency.
- [Kazakov and Migdal, Induced QCD at Large N](https://arxiv.org/abs/hep-th/9206015), for a precedent in induced gauge theory.

The finite comparison models are proposed continuations. The references do not validate their physical interpretation.

