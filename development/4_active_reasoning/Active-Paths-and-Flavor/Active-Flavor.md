# What a quark could be in active space

*A research note for the Active Reasoning papers · 29 December 2026 · based on R1505*

## The proposal in one picture

Imagine leaving the ordinary reference exactly where it is. Separate its records into three sets. Each set can now point partly away from that reference, provided their departures cancel. We can ask two different questions.

1. What survives if we compare the sets in order, before taking their mean?
2. How do we compare the hidden amplitudes of one such set with those of another, when several amplitude descriptions give exactly the same record?

The first question gives a candidate for **flavor mixing**. Reversing the comparison can reverse the sign of a weak CP invariant with no change in the average cubic. The second gives a possible home for **color**. A quark would have an index that requires this second comparison. A lepton would have no such index. Both would use the first comparison.

Here is the useful distinction for thinking about a strange quark. The word *strange* would pick a standing combination of three family slots in the down sector. *Down-type* sets its electric charge. *Color* tells us what further comparison has to be made to use its amplitude elsewhere. Changing its color cannot turn it into a bottom quark. Changing the family combination cannot erase its color.

This is a proposed extension. The benchmark below establishes that a restricted construction can encode measured mixing, and that a closely related construction fails. Neither the Yukawa couplings nor the gluon dynamics have been derived.

### Where this came from

| Entries or manuscript | Question retained here |
|---|---|
| 130, 144, 150, 168 | Can a cyclic mass formula and the original idea of comparing different presentations of a particle be separated from literal antipodal components? |
| 351–353, 431, 768, 782 | Can a complete answer in one set of directions leave each of another set equally open? What determines the change of basis at a weak vertex? |
| 678, 680–681, 920 | Does a quark require an extra comparison to close, with the gluon field accounting for the comparison? Entry 680 is especially important because it explicitly allows the literal pole picture to be abandoned. |
| 820, 828, 830–831, 930–931, 999 | Do the cubic roots cycle, does the order of squaring matter, and could the cost of closing across contexts produce a local analogue of a global electromagnetic constraint? |
| 1179–1182 and *Unitarity in Response to Records*, Proposition 17 | Separate charged-lepton names at the endpoints from eigenmodes in propagation. |
| Paper I, Lemma 2 and Proposition 45, Paper II, Proposition 30 and “Charges in thirds”, R1505 clock note | The cubic, null records, date information, and two choices of clock action. |

## 1. What one cubic can distinguish

### A positive class inside the actual cubic

In an adapted frame put $J=\operatorname{diag}(1,1,-1)$. Paper I uses $X^\dagger J=JX$, $\operatorname{tr}X=0$ and

$$
\det(zI-X)=z^3-Bz-D,\qquad B=\tfrac12\operatorname{tr}X^2,\qquad D=\det X.
$$

A general member need not have three real, distinct roots. In particular, an individual null record gives a rank-one matrix $ZZ^\dagger J$ whose square vanishes. Calling its three eigenvalues the generations would already fail.

Choose a reference and normalized null records $Z_j=e^{i\chi_j}(z_j,1)^T$, with $\|z_j\|=1$, $w_j\ge0$, $\sum w_j=1$. Use the following moment as a candidate source for the family operator.

$$
M=\sum_jw_jZ_jZ_j^\dagger=
\begin{pmatrix}\rho&b\\ b^\dagger&1\end{pmatrix},\quad
\operatorname{tr}\rho=1,\quad b=\sum_jw_jz_j,\qquad L=MJ .
$$

Here $M$ is a dimensionless moment. It has no connection by definition to a centrade's mass. It discards the common phase of each column. The earlier dated tensor $T=\sum w_jZ_jZ_j^T$ retains it. Both statistics can be formed, and they do different jobs.

**Identity.** If $M>0$, then $L$ is in the active cubic and is similar to the Hermitian matrix $M^{1/2}JM^{1/2}$. It has two positive roots and one negative root by inertia. In the balanced case $b=0$, a unitary choice of the upper basis gives

$$
M_0=\operatorname{diag}(x,1-x,1),\qquad L_0=\operatorname{diag}(x,1-x,-1),\quad 0<x<1 .
$$

**Converse.** Every positive definite moment of the displayed block form is realized by three normalized null records. Put $S=\sqrt M$, diagonalize $SJS=V\Lambda V^\dagger$, and form $A=SVF_3$ with the unitary Fourier matrix. Then $AA^\dagger=M$. The diagonal of $A^\dagger JA=F_3^\dagger\Lambda F_3$ vanishes since every Fourier entry has squared modulus $1/3$ and $\operatorname{tr}\Lambda=0$. Each column is nonzero, null and hence has a nonzero last component. Divide by that component and take its squared modulus as the weight. The weights sum to $M_{33}=1$. This proves realizability of the examples as records. It says nothing about which records a physical system will select.

### Where three families might live

For simple spectrum let $P_i$ be the spectral projectors of $L$. A candidate family space is the three-dimensional algebra of responses

$$
\mathcal F_L=\mathbb C[L]=\operatorname{span}_{\mathbb C}\{I,L,L^2\}
=\bigoplus_i\mathbb C P_i,\qquad
\left\|\sum f_iP_i\right\|^2=\sum |f_i|^2 .
$$

The positive norm also equals $\operatorname{tr}(F^\sharp F)$ for $F=\sum f_iP_i$ and $F^\sharp=JF^\dagger J$. The projectors transform by conjugation. Their coefficients are scalars under a simultaneous change of reference coordinates. This avoids identifying the negative direction of the original $J$ with a negative-norm particle. The physical hypothesis is to attach a copy of a whole particle family to each coefficient. At $x=1/2$ this algebra has dimension two. A theory that always has three families needs a reason for a simple spectrum, or extra data that resolve the degenerate pair.

The root formula gives the old $120^\circ$ cycle exactly where there are three real roots.

$$
\lambda_i=2\sqrt{B/3}\cos(\delta+2\pi i/3),\qquad
D=2(B/3)^{3/2}\cos(3\delta),\quad i=0,1,2 .
$$

Increasing $\delta$ by $2\pi/3$ cycles a listing of the roots. It leaves the unordered spectrum unchanged. An active $SU(2,1)$ transformation also cannot exchange a negative-norm eigenline with a positive one. Paper I's $L\circ L=L^2-\operatorname{tr}(L^2)I/3$ doubles the cosine angle up to scale and preserves the eigenspaces. It gives no universal three-cycle.

There is a precise counterpart to Entries 351–353. Fix an order and let $C=P_1+\omega P_2+\omega^2P_3$, $\omega=e^{2\pi i/3}$. The unit vectors $P_i$ and the three vectors $I,C,C^2$ divided by $\sqrt3$ form mutually unbiased bases. Each squared cross-overlap is $1/3$. Multiplication by $C$ is a phase in the first basis and a cyclic shift in the second. This realizes the desired loss of directional information. Identifying either basis with literal spatial axes requires another argument.

**The obstruction to a pure permutation.** If every sector acts by multiplication by a function of this same $L$, the operators commute. For nondegenerate masses the weak mixing matrices then reduce to relabelings and rephasings. Even an arbitrary assignment of three masses can be interpolated by a quadratic polynomial at three distinct roots. Reproducing the masses this way has no predictive content. A physical change of flavor basis requires additional comparisons.

## 2. What the word quark would mean

Keep the convention $Q=T_3+Y$. Write $E$ for the doublet with electric charges $(0,-1)$ and $p$ for the complex reference line. With the determinant-one clock, $g=\operatorname{diag}(tU,t)$ with $t^3\det U=1$, so $p^3=(\det E)^{-1}$. In this convention $Y_p=1/3$. Paper II supplies the shift by $p^2$. The following extension separates family and color explicitly.

$$
\begin{aligned}
\mathcal L &= \Lambda^\bullet E,\\
\text{lepton labels} &=\mathcal F_L\otimes\mathcal L,\\
\text{quark labels} &=\mathcal F_L\otimes\mathcal L\otimes p^{\otimes2}\otimes\mathcal C,
\qquad \mathcal C\simeq\mathbb C^3 .
\end{aligned}
$$

| Part of the exterior algebra | Lepton charges | After the shift | Possible assignments in three generations |
|---|---|---|---|
| Degree zero, right singlet | $0$ | $+2/3$ | $u_R,c_R,t_R$ |
| Degree one, left doublet | $(0,-1)$ | $(+2/3,-1/3)$ | $(u,d)_L,(c,s)_L,(t,b)_L$ before choosing mass bases |
| Degree two, right singlet | $-1$ | $-1/3$ | $d_R,s_R,b_R$ |

The first lepton singlet is a possible right-handed neutrino. This table assigns internal representations. It does not establish such a particle. The tilt that gave a bare departure Higgs charges in Paper II differs from this determinant-one clock. Keeping both requires separate objects or a derived intertwining rule. Neutrino neutrality by itself fixes no mass.

**Why a linear mixture fails.** A superposition of states with integer charges cannot be an eigenstate with a fractional charge. Tensor products of ordinary leptons alone also have integer charge. The additional line character changes the charge spectrum. The connection to leptons is the reuse of the whole exterior algebra. This formulation gives no literal lepton constituents or lepton-to-quark transition.

One accompanying lepton family and $n$ identical copies shifted by $p^k$ satisfy the mixed weak anomaly condition
$$
-\tfrac12+n(-\tfrac12+k/3)=0,\qquad n(2k-3)=3.
$$
For the singlets shown the cubic hypercharge anomaly is proportional to the same expression. Positive integer $n$ and integer $k$ give $(2,3)$ and $(3,1)$ in the order $(k,n)$. Selecting thirds fixes three copies here. Repeating the whole anomaly-free combination any number of times still cancels. This argument counts copies within a family. It cannot count generations or force a color gauge field.

### The generation distinction at a vertex

With a family mass map $A_f$, let $U_f$ diagonalize $H_f=A_fA_f^\dagger$ on the left. In the neutrino sector the analogous Hermitian propagation operator can be specified even without choosing Dirac versus Majorana masses. In the convention of a common weak basis,

$$
V_{\rm CKM}=U_u^\dagger U_d,\qquad U_{\rm PMNS}=U_e^\dagger U_\nu
$$

up to the usual phase choices and possible additional Majorana phases. With exact color symmetry the quark mass-squared operators are $H_f\otimes I_{\mathcal C}$ by Schur's lemma. For instance a strange mass eigenstate has a separate amplitude to meet each of $u,c,t$ at a charged-current vertex. Those three amplitudes are the strange column of $V_{\rm CKM}$, with conjugation for the reverse vertex. The color contraction at that vertex is the identity. This is the operational distinction between a flavor change and a color comparison.


## 3. Comparing contexts before the reference settles

Let $M_a$ be the conditional moments of separate groups of records, all expressed at one reference. Call each such group a context. The mean is $M_0$ of §1. Hereafter $M_0$ as a mean will be denoted $\bar M$ to avoid confusion with context number zero. A context can have $b_a\ne0$ while $\sum w_ab_a=0$. No law selecting the groups or their order is assumed to have been found.

**Proposed comparison.** Let $Y_a=M_aJ$ and use the projectors of $\bar M J$. Define
$$
 K^{ab}_{ij}=\operatorname{tr}(P_iY_aP_jY_b).
$$
This is the ordinary trace of a closed comparison between two slots using two contexts. It is invariant under simultaneous conjugation. In the adapted basis it equals
$$
 s_i s_j(M_a)_{ij}\overline{(M_b)_{ij}},\qquad (s_1,s_2,s_3)=(1,1,-1).
$$
The two signs can be removed by one diagonal rephasing. The remaining matrix is a Schur product of positive matrices, hence positive. It is Hermitian in the family labels. Reversing the order of the contexts complex conjugates it.

For three equally weighted contexts keep the forward cycle,
$$
 K=\tfrac13(K^{01}+K^{12}+K^{20}).
$$
Averaging equally over both orientations erases the imaginary part. The need for an orientation is a genuine physical input. The preferred order cannot be obtained by just sorting the roots of the mean.

### Why a third context makes a difference

* With only two contexts whose weighted mean is diagonal, their off-diagonal entries are opposite real multiples. Every comparison in this prescription is real. If the other sector is diagonal, there can be mixing but no weak CP phase.
* If every context is individually balanced at the same reference, entries 13 and 23 vanish. Only the first two slots communicate.
* With a balanced mean and three individually tilted contexts, a CP-odd invariant can survive. Both the average geometry and the individual context spectra can stay fixed when we reverse the traversal.

For a diagonal $U=\operatorname{diag}(u_i)$ with distinct entries and a Hermitian $H$, direct expansion gives
$$
\det(i[U,H])=2(u_1-u_2)(u_2-u_3)(u_3-u_1)\,
               \operatorname{Im}(H_{12}H_{23}H_{31}).
$$
Here is another appearance of a traceless three-by-three determinant. This time it is on a positive family space. Its use is the standard commutator test for weak CP violation. The construction of its entries from the records is the proposal.

To see the effect with no experimental inputs, give all contexts the same diagonal $m=(x,1-x,1)$. Normalize each by dividing entry $ij$ by $\sqrt{m_i m_j}$, obtaining a correlation matrix $C_a$. Let its cyclic entries $12,23,31$ be
$$
 (r\omega^a,s\omega^a,t\omega^{-a}),\qquad r,s,t>0 .
$$
Choose the amplitudes small enough for positive definiteness. Each off-diagonal average vanishes. The normalized comparison has triangular product $r^2s^2t^2\omega^{-1}$. If all three windings were the same, that product would be real. The order seen by the third edge matters. This loop phase is invariant under rephasing the slots. It is not the convention-dependent CKM angle $\delta$.

One can make this test sharper. If each step is conjugation by a common diagonal phase matrix, the three edge phases multiply to one. That apparently natural way of cycling the contexts cannot do the job here. A true difference in the conditional records is needed.

## 4. An empirical fork about the order of squaring

The goal is a feasibility test. Use a basis in which the up quarks are already mass eigenstates. Let $V$ be the standard three-angle CKM matrix and $d=(m_d,m_s,m_b)$. Compare the two targets

$$
 T_1=V\operatorname{diag}(d)V^\dagger,\qquad
 T_2=V\operatorname{diag}(d^2)V^\dagger=T_1^2 .
$$

$T_1$ is the positive Hermitian representative of the mass map, $\sqrt{H_d}$. It makes no claim about the unobserved right-handed basis. In each test require the target to equal $AKA$ up to a diagonal rephasing, with $A>0$ diagonal, equal context weights and the same fixed diagonal $m$ in each context. These are restrictive assumptions. The comparison $K$ refers to the same functional rule, with independently adjustable records for each test.

Define the observable combinations for this basis,
$$
 R_{ij}=\frac{T_{ij}}{\sqrt{T_{ii}T_{jj}}},\qquad
 (r,s,t)=(|R_{12}|,|R_{23}|,|R_{31}|),\qquad
 \Phi=\arg(R_{12}R_{23}R_{31}).
$$
They are independent of $A$. With nonzero edges these four numbers and the three diagonal entries specify the target up to rephasing. This is why an entry-by-entry reconstruction is testable.

**Inputs.** PDG 2025, Eq. (12.28), gives $(\sin\theta_{12},\sin\theta_{23},\sin\theta_{13},\delta)=(0.22501,0.04183,0.003732,1.147)$, with the last in radians. For a common-scale benchmark use Huang and Zhou, Table 2, full Standard Model at $M_Z$, $d=(2.67,53.16,2839)$ MeV. These are running masses. This combines published inputs for an illustrative check, without a joint covariance or a new data fit.

| Target | $r$ | $s$ | $t$ | Loop phase $\Phi$ | Feasible here? |
|---|---:|---:|---:|---:|---|
| $T_1$ | .65812 | .29384 | .08501 | $66.01^\circ$ | Yes, explicit below |
| $T_2$ | .76933 | .91642 | .65420 | $20.46^\circ$ | No, bound $8.74^\circ$ |

### Proof of the obstruction for the second row

For a given edge write $z_a=(C_a)_{ij}$. We have $\sum_a z_a=0$ and $|z_a|\le1$ by positivity. Its Fourier expansion and comparison are exactly
$$
 z_a=c\omega^{-a}+d'\omega^a,\qquad
 k=\tfrac13\sum_a z_a\overline{z_{a+1}}=|c|^2\omega+|d'|^2\bar\omega .
$$
Of three cosines separated by $120^\circ$, the largest is at least $1/2$. Consequently
$$
 |c|^2+|d'|^2+|cd'|\le 1 .
$$
The argument of $k$ lies between $120^\circ$ and $240^\circ$. If $R=|k|$ and $\epsilon\in[0,60^\circ]$ is the angular distance from the nearer endpoint, the larger and smaller powers are
$$
 a=R(\cos\epsilon+\sin\epsilon/\sqrt3),\qquad
 b=2R\sin\epsilon/\sqrt3 .
$$
The edge must obey $a+b+\sqrt{ab}\le1$. The left side increases to the midpoint because $a+b=R(\cos\epsilon+\sqrt3\sin\epsilon)$ increases and $ab=((a+b)^2-R^2)/3$.

The squared target permits at most $2.475^\circ,0.327^\circ,5.936^\circ$ of displacement on the three edges. Their product must be within $8.738^\circ$ of one of $0,\pm120^\circ$, since the three nearest endpoints add to one of those angles modulo a turn. Its actual nearest distance is $20.462^\circ$. This excludes **every** equal-diagonal three-context realization of $T_2$ under this ordered rule, even with arbitrary positive diagonal rescalings and either direction of traversal. The gap is positive at all 128 corners obtained by shifting the seven input parameters independently by twice their quoted uncertainties, using the larger side for asymmetric errors. This is a sensitivity check at discrete points, not a confidence interval or a proof for the entire box.

### Constructing the first row exactly

For $0\le\Phi\le120^\circ$ set
$$
 u^2=t(\cos\Phi+\sin\Phi/\sqrt3),\qquad v^2=2t\sin\Phi/\sqrt3 .
$$
Use cyclic entries
$$
 (C_{a,12},C_{a,23},C_{a,31})=
 (\sqrt r\,\omega^{-a},\ \sqrt s\,\omega^{-a},\
 u\omega^{-a}+\zeta v\omega^a),\qquad |\zeta|=1 .
$$
Fill in the conjugate entries and put ones on the diagonal. For negative $\Phi$ use its magnitude and conjugate the construction. This gives the desired $r,s,t,\Phi$. The phase $\zeta$ cancels from the comparison but matters for positivity.

**Sharp feasibility condition for this choice of two pure edges.** Complete the square in the determinant,
$$
 \det C_a=(1-r)(1-s)-
 \left|(u-\sqrt{rs})\omega^{-a}+\zeta v\omega^a\right|^2 .
$$
The least possible worst squared modulus is $g^2+v^2+|g|v$, $g=u-\sqrt{rs}$, attained by $\zeta=-\operatorname{sign}g$ for $g\ne0$. This follows from the same three-cosine bound. More generally the phases of the two pure edges can be absorbed into a fixed diagonal basis choice, and aligning the forward amplitude with $\sqrt{rs}$ minimizes its distance. Thus for $r,s<1$ strict positivity in this subclass is achievable precisely when
$$
 (1-r)(1-s)>g^2+v^2+|g|v.
$$

For the down-quark benchmark $u=0.281777,\ v=0.299464,\ \zeta=+1$. The three determinants are $0.221405,0.079481,0.079481$. The smallest eigenvalue among the three matrices is 0.043307. Each is a genuine positive record matrix after restoring $M_a=\operatorname{diag}(\sqrt m) C_a\operatorname{diag}(\sqrt m)$. Section 1 supplies the underlying null records. Finally choose $A_{ii}=\sqrt{T_{1,ii}}/m_i$ and remove two edge phases by rephasing the slots. The remaining edge matches by the loop identity. Squaring now gives the required $H_d$, with the full CKM matrix up to convention and $J_{\rm CKM}\simeq3.117\times10^{-5}$.

**What was paid for.** Three diagonal scales and four real shape parameters reproduce seven real inputs in this sector. The up mass basis is assumed aligned and its masses are inputs too. The forward orientation and distinguished edge were choices. This is an existence result and a discriminating failure of a neighboring prescription. There is no parameter-free prediction of the quark masses, Cabibbo angle or CP phase.

Even the three scales matter. Without relative rescaling the invariant $(K_{11}+K_{22})/K_{33}$ would be $x^2+(1-x)^2\ge1/2$. Allowing unequal context diagonals $x_a$ with equal weights only lowers the bound to $1/3$. The sum is then the mean of $x_ax_{a+1}+(1-x_a)(1-x_{a+1})$ around a triangle. Its minimum on the cube is attained at a vertex by separate affinity, and two of the three binary labels must agree. The benchmark gives 0.02143 for $T_1$ and 0.00212 for $T_2$. The observed hierarchy still requires an explanation.


### A sharper question from the original eigenvalue proposal

Can the contexts even have **identical cubic spectra**? The following more restrictive numerical experiment says yes at the level of the observed mixing accuracy. It was developed after inspecting the preceding reconstruction. Treat the numerical proximity as exploratory.

Keep the same diagonal $m$ and require one real context with a missing 31 comparison. The other two are a conjugate pair. Write their cyclic entries $12,23,31$ as three vectors
$$
 z_0=h=(a,b,0),\qquad z_1=-h/2-ik,\qquad z_2=-h/2+ik,\qquad k=(c,d,e)\text{ real}.
$$
This automatically balances the mean. Restoring the diagonal as before, all three $M_jJ$ have equal characteristic polynomials precisely when
$$
\begin{aligned}
0&=x(1-x)(3a^2/4-c^2)-(1-x)(3b^2/4-d^2)+xe^2,\\
0&=-3(a^2+b^2)/4+c^2+d^2+e^2-e(ad+bc).
\end{aligned}
$$
The first equation equates the quadratic invariants, the second the determinants. The two conjugate matrices already agree on both. The normalized comparison on edge $j$, with the harmless $J$ signs removed, is now
$$
 k^{\rm edge}_j=-h_j^2/4-k_j^2/3+i h_j k_j.
$$
Five real entries subject to two constraints leave three shape variables at a regular point. That puts one of the four CKM quantities at risk.

**How the check was run.** Calibrate $x=0.694687351$ with the charged-lepton prescription in §5. Hold the three down masses and three CKM sines above fixed. Treat $\delta_{\rm CKM}$ as unknown. The 31 comparison is negative real, so its distance from either sector endpoint is $60^\circ$. For the positive-phase branch allocate the remaining angle $\Phi-60^\circ$ between 12 and 23 in fractions $f,1-f$. Recover the magnitudes of the two Fourier coefficients on each edge by the formulas in §4, allowing their signs. Solve the two invariant equations for $f$ and $\delta_{\rm CKM}$. The condition that all three records be positive is a further check.

| Quantity | One admissible solution |
|---|---|
| $h$ | $(0.640996,\ 0.718419,\ 0)$ |
| $k$ | $(0.866033,\ 0.336708,\ 0.505178)$ |
| Roots of each $M_jJ$ | $(-0.857626,\ 0.021594,\ 0.836032)$ |
| Smallest eigenvalue among normalized positive packets | $0.03719$ |
| $f$ | $0.34623$ |
| $\delta_{\rm CKM}$ | $1.16467$ radians or $66.73^\circ$ |
| $J_{\rm CKM}$ | $3.14135\times10^{-5}$ |

PDG Eq. (12.28) gives $1.147\pm0.026$ radians or $65.72^\circ\pm1.49^\circ$. The $67.02^\circ$ phase of the *edge product* for this solution is a different quantity. The numerical root solver leaves the measured CKM phase out of its equations. The design process had already seen that phase. It also tried different locations for the absent edge and different signs. The optional search reports positive solutions on a finite grid of initial seeds. It cannot establish uniqueness. Conjugation always supplies the opposite CP sign if the orientation is free.

At fixed $x$, varying the strange mass by the quoted one-error amount moves the answer to $67.29^\circ$ or $66.25^\circ$. Varying $x$ to .65 or .75 gives $64.66^\circ$ or $71.09^\circ$. This dependence is why the lepton calibration cannot simply be chosen again using the answer. A serious next step would derive the missing edge and its orientation from the reduction, and propagate a common-scale covariance matrix.

**What actually changed?** These contexts have the same three roots as one another, though their common spectrum differs from that of their mean. Because $M_j>0$, their $J$-self-adjoint matrices have eigenvectors with $J$-norm sign equal to the eigenvalue sign. With simple roots they are related by changes of eigenframe in $SU(2,1)$. That does not entail a single fixed order-three motion preserving the reference. The information in this example resides in the relative positions of the eigenframes. Any recipe retaining only three lists of roots would lose it.


## 5. Leptons as a check on the same construction

### Keeping the older cosine idea honest

On a branch with positive square roots, test the charged-lepton pattern
$$
 \sqrt{m_i}=\overline{\sqrt m}\,(1-\beta\lambda_i),\qquad
 (\lambda_e,\lambda_\mu,\lambda_\tau)=(x,1-x,-1).
$$
With $q_i=\sqrt{m_i}/\overline{\sqrt m}$, the inverse is $\beta=q_\tau-1,\ x=(1-q_e)/\beta$. The three running masses at $M_Z$, $(0.48307,101.766,1728.56)$ MeV from Huang and Zhou, give $x=0.694687,\ \beta=1.382171$. This is a calibration. The Koide ratio is
$$
 \frac{\sum m_i}{(\sum\sqrt{m_i})^2}
 =\frac13+\frac{\beta^2\sum\lambda_i^2}{9}.
$$
The value $2/3$ requires $\beta^2\sum\lambda_i^2=3$. Tracelessness alone does not give that value or the proposed angle $2/9$. Running masses and pole masses should be kept distinct. The feasibility test in §4 works for any simple balanced $x$ in the allowed range because the free diagonal factors absorb it.

### Neutrino passage with a charged name at each end

Take the charged-lepton basis fixed. With a unitary oscillation matrix $U$, the positive root $T_\nu=U\operatorname{diag}(m_i)U^\dagger$ is a Dirac-type representative or an oscillation surrogate. A Majorana mass matrix itself would be complex symmetric. For a relativistic neutrino of energy $E$ in vacuum, in natural units the measured amplitude would read
$$
 \mathcal A_{\alpha\to\beta}(L_{\rm path})
 =\left[\exp\left(-iT_\nu^2 L_{\rm path}/(2E)\right)\right]_{\beta\alpha}.
$$
Thus it is meaningful to compare before squaring even though propagation is controlled by mass squared. Neither the inverse-energy law nor the quantum probability rule was derived here. A common mass-squared shift drops out of oscillations. An actual physical law for the unsquared root could therefore carry information that oscillations leave undetermined.

Use the two **normal-ordering** central examples of NuFIT 6.0, Table 1. Choose $m_1=10$ meV for illustration. The two scenarios use $\Delta m_{21}^2=74.9\ \mathrm{meV}^2$, and respectively $\Delta m_{31}^2=2534,2513\ \mathrm{meV}^2$. The two sets of $(\sin^2\theta_{12},\sin^2\theta_{23},\sin^2\theta_{13},\delta)$ are $(.307,.561,.02195,177^\circ)$ and $(.308,.470,.02215,212^\circ)$.

| Example | Normalized edges $12,23,31$ | Loop phase | Minimum determinant of the three $C_a$ | A zero of the restricted positivity margin as $m_1$ varies |
|---|---|---:|---:|---:|
| IC19 without SK atmospheric | .172, .606, .271 | $1.54^\circ$ | .2584 | 2.90 meV |
| IC24 with SK atmospheric | .168, .608, .265 | $-16.53^\circ$ | .1215 | 7.54 meV |

Both pass at 10 meV with the same formula, equal diagonals and the same distinguished edge as the quarks. These examples require different conditional records. The same $K$, rescaled only by changing the diagonal factors, would preserve all three normalized moduli. Even permutations cannot reconcile those of the down sector with these neutrino examples. The crossing values in the last column depend on the chosen edge, ordering, fitted phase and restricted wave content. They are **not experimental lower bounds**. In the full-rank model with invertible scales strict Schur positivity already forbids an exactly zero mass. Boundary moments or singular couplings change that statement.

### A separate failure if one uses the same records for the weak angle

Paper II, Proposition 30(d), makes an isotropic average of the lengths of Bloch vectors. To test a literal identification, average over common upper-frame rotations so that the second moments are isotropic. Suppose the unrotated upper $2\times2$ conditional blocks here are precisely the mixtures used there. With $p_{12}=\langle|C_{a,12}|^2\rangle$,
$$
 s_W^2=(2x-1)^2+4x(1-x)p_{12},\qquad
 \sin^2\theta_W=\frac{s_W^2}{3+s_W^2}.
$$
Here $s_W$ denotes the contraction of the Bloch vector, not the sine. For the calibrated $x$, the pooled mean gives .04811 and the explicit quark witness .19136. Allowing all Fourier mixtures on edge 12, the edge bound in §4 gives $p_{12}\le r(\cos\epsilon_{\max}+\sqrt3\sin\epsilon_{\max})$. Consequently $\sin^2\theta_W\le .21148$ for the specified pairing. The illustrative $\overline{\mathrm{MS}}$ value .23122 at $M_Z$ lies above this ceiling. An actual comparison would require a prescription matching a geometrical angle to a renormalized coupling ratio. This already cautions against making the same conditional grouping do all three jobs. Changing the group of records used for a particular question should follow from a rule for that question.

## 6. Can color arise from the hidden part of a record?

### Two independent appearances of three

For one full-rank $M$ write $M=WW^\dagger$. The minimum number of complex columns in a square-root description is three. Fix $\det W>0$ real. Then $W$ and $WV^\dagger$ give the same moment precisely for $V\in SU(3)$. Without fixing the determinant phase the group is $U(3)$. The left slot algebra depends on the spectrum of $MJ$. The right freedom describes the unresolved factor of $M$. At $x=1/2$ the first has only two distinguished slots while the second still acts on three columns. This is a direct demonstration that the two counts have different meanings.

There is even a center check on the representation proposed in §2. Let $W\mapsto gWV^\dagger$. The joint center $g=V=\omega I$ fixes $W$, all lifts and the cubic. It fixes the quark labels because $p^2$ picks up $\omega^2$ and the fundamental of color picks up $\omega$. A single quark would therefore transform consistently under the joint quotient. A color-only singlet needs the stronger condition of invariance under every $V$, not just its center.

**Physical price.** The columns of $W$ are compressed amplitudes. They cannot generally be treated as three individually identifiable null records. A generic unitary combination of null columns need not be null. If one insists on retaining $WW^T$ for the very same square factor as well as $WW^\dagger$, the right group with determinant fixed drops to $SO(3)$, since $V^\dagger\bar V=I$ requires real $V$. One must specify what is unobservable, how dated information is retained separately, and why the redundancy has a physical connection. A density matrix by itself does not carry quarks.

### A precise version of the gluon as a comparison correction

Use the Hilbert–Schmidt norm in a fixed reference and compare neighboring factors with least change. This is the standard Uhlmann construction of parallel transport, applied to our restricted record family. One may normalize $M$ by its constant trace two. A reference change outside the compact adapted group requires a transported norm.

For a tangent $D_a$ of $M$, the horizontal lift is $X_a=G_aW$, where
$$
 G_a^\dagger=G_a,\qquad G_aM+MG_a=D_a .
$$
Indeed $W^\dagger X_a=X_a^\dagger W$ is orthogonality to vertical variations. For the right action $W\mapsto WU$ the connection form solves $\{W^\dagger W,\mathcal A\}=W^\dagger dW-dW^\dagger W$. Exterior differentiation on horizontal vectors gives
$$
 \{W^\dagger W,\mathcal F_{ab}\}=2W^\dagger[G_a,G_b]W .
$$
Using the inverse convention for the color frame reverses the corresponding sign convention. At $W=\operatorname{diag}(\sqrt{m_i})$,
$$
 (G_a)_{ij}=\frac{(D_a)_{ij}}{m_i+m_j},\qquad
 (\mathcal F_{ab})_{ij}=\frac{2\sqrt{m_i m_j}}{m_i+m_j}[G_a,G_b]_{ij}.
$$
The curvature is traceless anti-Hermitian. The entrywise factor on the right is invertible and is one on the diagonal.

**Rank result for these records.** A normalized moment has seven real tangent directions. Take the diagonal $\operatorname{diag}(1,-1,0)$, and the real and imaginary Hermitian edge matrices for $12,13,23$.

| Variations admitted before taking the mean | Real tangent dimension | Dimension spanned by curvature at the diagonal moment |
|---|---:|---:|
| Every packet separately balanced | 3 | 3 |
| Also one complex component of departure on 13 | 5 | 8 |
| Both complex components of departure | 7 | 8 |

The diagonal commuted with the 12 and 13 matrices supplies both skew directions on each edge. Mixed 12 and 13 commutators supply both 23 directions. Commuting real and imaginary parts of each of 12 and 13 supplies two independent traceless diagonals. This proves the rank for all positive $m_i$ in this family. The script also computes it exactly at $x=3/5$ and $1/2$.

The particularly relevant point for inward conditioning is that the two packets $\bar M+\epsilon D$ and $\bar M-\epsilon D$ remain admissible for sufficiently small $\epsilon$. Their mean stays fixed under variations of $D$. Comparing a labeled packet around a small loop can detect curvature even though transport of the pooled mean around that same loop is trivial. This establishes a real distinction between averaging first and comparing first. The two-packet construction can have this curvature even though it failed the weak CP test in §3.

These ranks refer to two-planes of the space of records. A four-dimensional spacetime has six independent tangent two-planes at a point. The result does not imply eight freely specifiable propagating vector fields. Around a constant record the induced curvature starts at second order in gradients, so a squared-curvature action alone supplies no ordinary quadratic gluon kinetic term in those perturbations. Obtaining independent links or dynamical collective degrees of freedom is a further step.


## 7. What it means to close a quark

A free color index at $x$ cannot be compared with one at $y$ until their frames are related. For a path $\gamma$ from $x$ to $y$, take $U_\gamma\mapsto V_y U_\gamma V_x^\dagger$. Then
$$
 \bar q(y)U_\gamma q(x)
$$
is a color singlet. Transport three quarks to one junction and contract with $\epsilon_{ijk}$ for another singlet. Their total electric charges behave correctly, for example $uud$ has $+1$ and $udd$ has zero. These statements concern color. Charged leptons still require electromagnetic gauge covariance and a suitable dressing. The proposed special feature of a quark is the extra unresolved comparison.

### A subtle danger for the proposal

If $W$ itself is available as an independent local physical field, then $Wq$ already contracts the whole color index at one point. There is a concrete connection with the original lepton idea. Project its visible index onto the reference line $p$. The internal electroweak representation becomes
$$
 p^3\otimes\Lambda^\bullet E
 \cong(\det E)^{-1}\otimes\Lambda^\bullet E
 \cong\Lambda^\bullet E^* .
$$
The last identification reverses the exterior degrees. The charges are those of the dual lepton table. This is a representation identity, with no conclusion about charge-conjugating a Lorentz spinor or the physical existence of the composite. If an inexpensive local field supplies that missing index, two widely separated sources could be screened locally. A term $\|W_x-W_y U_{yx}\|^2$ with a full-rank fixed factor also penalizes all infinitesimal color turns about a constant background. One cannot simultaneously assume unrestricted use of $W$ as local matter and claim that a distant partner is compulsory.

This is a sharper form of Entry 680's “inability”. **What physical operation is unavailable at one endpoint?** A promising option to test is that only the moment and comparisons of its resolutions enter the local record algebra. Local access to an individual resolution as material that carries the compensating index would need its own dynamical justification or exclusion.

### What the leaf actually tells us about a string

The compact electromagnetic example is useful precisely because it separates two effects. On an ordinary round $S^3$ with a point source and an opposite sink at the antipode, away from the poles flux conservation gives
$$
 A(d)=4\pi\ell^2\sin^2(d/\ell),\qquad
 E(d)=q/A(d),\qquad \phi(d)=\frac{q}{4\pi\ell}\cot(d/\ell)+\text{constant}.
$$
Here $d$ is proper radial distance and rationalized units are used. This is the antisymmetric source–sink example on the covering sphere. It is not the even gravitational kernel on the projective quotient, and descent of an electromagnetic field would need a choice of parity. In stereographic radius $r=2\ell\tan(d/(2\ell))$,
$$
 \frac1\ell\cot(d/\ell)=\frac1r-\frac{r}{4\ell^2},
 \qquad
 \frac1\ell\cot(d/\ell)=\frac1d-\frac{d}{3\ell^2}+O(d^3/\ell^4).
$$
The linear coefficient changes with the radial convention. The second singularity is a physical compensating sink in this example. A general compact Maxwell problem requires net charge zero in the absence of boundaries, not this particular sink. Neither a constant string tension nor a thermal photon distribution follows from the algebraic $1/r+r$ shape. Photons carry no electric charge whose total must be neutralized.

**The useful common calculation is the available transverse area.** At fixed total flux $Q$, the Cauchy–Schwarz inequality on a cross-section gives
$$
 \tfrac12\int_A |E|^2\,dA \ \ge\ \frac{Q^2}{2A}.
$$
Equality holds for a uniform normal field. If the available area grows as $4\pi d^2$, the energy per unit length falls as $1/d^2$. If it remains bounded by $A_*$ all along an unscreened separation, the energy costs at least $Q^2/(2A_*)$ per unit length. The distinction is local spreading versus a sustained restriction on spreading. A small positively curved sphere that closes once does not by itself supply a long tube.

An illustrative realization of the cylinder idea is a channel with metric $ds^2+a^2d\Omega_2^2$. Its transverse curvature is $\mathcal K_\perp=1/a^2$, area $4\pi a^2$. In a fixed-flux approximation with $Q^2=g_s^2 C_F$, $C_F=4/3$, its uniform-field tension is
$$
 \sigma=\frac{g_s^2 C_F}{8\pi}\mathcal K_\perp .
$$
This is a conditional relation for a channel, not a calculation of the QCD string tension. If the tube belongs to ordinary physical space, it also restricts ordinary electric flux. To get the intended selectivity the restricted cross-section must belong to the unresolved color comparison, or a field must pay specifically for that flux. A toy variational version adds a positive cost $\mathcal B A$ per unit length for maintaining an open color region of area $A$.
$$
 \min_{A>0}\left[\frac{g_s^2C_F}{2A}+\mathcal B A\right]
 =g_s\sqrt{2C_F\mathcal B},\qquad
 A_*=g_s\sqrt{\frac{C_F}{2\mathcal B}}.
$$
The unknown $\mathcal B$ contains the missing scale. Nothing here fixes it from the galaxy radius, the vacuum state, or the CMB.

### A discrete energy theorem under explicit assumptions

For a finite connected graph with independent $SU(3)$ links, impose Gauss's law at every vertex and take only the electric Hamiltonian
$$
 H_E=\sum_e \varepsilon_e C_2(R_e),\qquad \varepsilon_e>0 .
$$
Assume static fundamental sources, no dynamical screening matter, and no external boundary flux. This is an electric-limit lattice model. The comparison geometry above has not derived these independent links or this Hamiltonian.

* For a quark and antiquark the minimum is $4/3$ times the shortest weighted path length.
* For three quarks the minimum is $4/3$ times the least total edge weight of a tree joining the three locations, with a junction allowed at any graph vertex.
* A single unscreened fundamental is inadmissible on a closed graph. An ordinary lepton requires no color energy.

To prove the lower bound, color center charge modulo three is conserved at every vertex. Every component of the edges carrying nonzero center charge must have zero total external center charge modulo three. For either source list all sources must therefore be connected. The smallest nonzero quadratic Casimir in the stated normalization is $4/3$, attained by the fundamental and its conjugate, as follows from $C_2(p,q)=(p^2+q^2+pq+3p+3q)/3$. Fundamental flux along a minimum path saturates the pair bound. For three sources use fundamental lines oriented into the common junction and the invariant alternating tensor. Extra source-free cycles can only add cost.

This gives a mathematically explicit way for a requirement of completing a comparison to turn into an energy. With dynamical quarks, pair creation can break a long string. A literal linear potential to arbitrarily large separation would miss that behavior in real QCD. With no energy functional at all, a singlet requirement alone says nothing about the cost of separation.

## 8. What to carry into the papers

**Paper I.** The positive-moment converse, the algebra of responses for simple spectra, and the difference between an average held fixed and a comparison performed before averaging are mathematical statements. Keep the generation reading conditional. The restricted curvature-rank result is worth separating from any claim about gluons.

**Paper II.** After “Charges in thirds”, distinguish the $p^2$ shift, a hidden triplet, and a family space. State the risk of local screening by $W$. Keep the metric/clock convention visible wherever a Higgs interpretation is used.

**Unitarity in Response to Records.** A focused extension of Proposition 17 could introduce the ordered trace and its reversal, followed by the two-context obstruction. The two orderings of the mass comparison belong in an explicit numerical appendix with the assumptions beside the table.

**The next test I would actually run.** Specify, before another fit, which records a weak vertex groups together, which ordering survives, and why the response is an amplitude before squaring. Constrain at least one of the four shape parameters or the three relative diagonal factors from that rule. A useful first restriction would be a predicted ratio of the two opposite Fourier amplitudes on the third edge. The down benchmark requires $|v/u|\simeq1.063$ in the two-pure-edge example. Equal amplitudes would give a loop phase of $60^\circ$, compared with $66.01^\circ$ at the stated central inputs. The uncertainties in the running masses matter for this test. For color, the decisive question is whether an action on the records gives independent transport with finite energy and a reason that a compensating local factor cannot simply be accessed for free.

### Reproduction and sources

Run `python Active-Flavor-Checks.py` with Python 3.10 or later, NumPy and SymPy. Add the optional flag `--scan` with SciPy installed to repeat the exploratory search over positions, signs and starting values for the equal-spectrum example. The script uses the printed inputs, reconstructs all example packets from null vectors, tests phases and spectra, computes the curvature ranks exactly at two points and checks small flux networks. Its finite examples support the proofs above. They do not establish new particle physics.

- The supplied *Claude Brief on Radical Cosmology Idea*, entries listed above, and *Active Space* R1505, Papers I and II and *Unitarity in Response to Records*. Related project notes are *Active-Electroweak*, *R1502-Next*, *R1503-Review* and *R1505-Clock*.
- [Particle Data Group, CKM Quark-Mixing Matrix, 2025](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-ckm-matrix.pdf), §§12.1, 12.4. [Electroweak model, 2025](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf), Table 10.2. [Quantum chromodynamics, 2024](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-qcd.pdf), §9.1.
- [Huang and Zhou, *Precise Values of Running Quark and Lepton Masses in the Standard Model*](https://arxiv.org/abs/2009.04851), Tables 2 and 3. [Esteban et al., *NuFit-6.0*](https://arxiv.org/abs/2410.05380), Table 1.
- [Dittmann and Uhlmann, *Connections and Metrics Respecting Standard Purification*](https://arxiv.org/abs/quant-ph/9806028) and [Uhlmann, 1995, Eqs. 62–67](https://www.physik.uni-leipzig.de/~uhlmann/PDF/Uh95a.pdf). The frame redundancy and parallel transport have a standard mathematical history.
- [Tong, *Line Operators in the Standard Model*](https://arxiv.org/abs/1705.01853) for global gauge groups. [Hamiltonian lattice QCD](https://arxiv.org/abs/2307.05593) for the electric-link setting. [Bulava et al., *String breaking by light and strange quarks in QCD*](https://arxiv.org/abs/1902.04006) for screening at large separations.

*Status. This note proposes an interpretation of results within a restricted model. It makes no claim of literature priority, experimental confirmation or a derivation of the Standard Model.*

