# One choice of charge, two lepton mass patterns

## A follow-up to Active Space R1517 for Ajax Benander

**Main result.** Within a specified family of comparisons, a joint minimization decides which lepton is electrically neutral and which is allowed a Majorana seesaw. The two minima exchange the neutrino and charged-lepton roles while preserving the left-handed charged current. The symmetry does not set the scale of either mass. A separate test of the charged-lepton spectrum recovers the earlier $1776.9093$ MeV value for the tau and gives an alternative, distinguishable answer if the correction comes from averaging after squaring. The weak-angle displacement is far too large to apply unchanged to the flavor angle. Threefold comparisons give a specific way for a common fluctuation to affect the two differently.

**Reading the archive.** Entry 150 in the supplied brief asks for a map exchanging accessible and inaccessible leptons. Entries 288–294 put $2/3$ and $2/9$ in the undisturbed formula, with a correction on the mass itself. Entries 354–360 single out two different factors, a heavy partner and the $\pm\pi/4$ offset. Entries 785 and 787 ask about the entropy of a threefold mode. Entry 931 makes the corresponding proposal for $30^\circ$. Entries 1178–1180 bring the charged names at the ends of the neutrino passage back into the problem. This note works from those entries, Paper II, especially Proposition 30 and pp. 37–41, the records paper §9, and the preceding R1517 review. I reconstructed the numerical split model from the description and the quoted result. I did not find its original fit script among the available files.

This is a derivation note. Its proposed stationarity functional, the trial mass blocks and the assignments of different harmonics are new hypotheses for these papers. Neither the supplied papers nor experimental data establish those choices. No manuscript has been edited.

## 1. What would it mean for conditioning to remove a charge?

Keep the two internal lepton slots called radius and charge. Use 0 for the empty exterior state, $r,c$ for the two single states, $rc$ for the pair. Let $j$ count the three name factors and $n_r,n_c$ the two occupations. Write
$$
N=n_r+n_c,\qquad Q=j/3-n_c,\quad
B-L=2j/3-1,\quad Q_{\rm o}=Q-(B-L),\quad
Y=j/3-N/2 .
$$

In the two columns below the names of states are held fixed across the comparison. The sign of the second generator is chosen so that the particle with unit charge in either column has charge $-1$.

| Held label | Exterior slot | $Q$ | $-Q_{\rm o}$ |
|---|---|---:|---:|
| Right neutrino $N_R$ | empty | 0 | $-1$ |
| Left neutrino | $r$ | 0 | $-1$ |
| Left electron | $c$ | $-1$ | 0 |
| Right electron | $rc$ | $-1$ | 0 |
| Up quark, both hands | $j=2,n_c=0$ | $2/3$ | $-1/3$ |
| Down quark, both hands | $j=2,n_c=1$ | $-1/3$ | $2/3$ |

An electric charge is a relation between a generator and a state. The state may retain a nonzero complementary charge while the surviving electromagnetic generator has eigenvalue zero on it. The distinction matters. Screening a force, averaging opposite charges, making the electromagnetic generator annihilate a state, and breaking a symmetry are four different operations. Only the third is the exact neutrality intended here.

In ordinary electroweak physics a charged fermion can have a Dirac mass. Neutrality does not require a tiny mass. It permits an extra kind of comparison if no further conserved charge forbids it. A useful candidate for the user's joint conditioning is that an unbroken photon and a large extra comparison are selected together.

### 1.1 A single rotation exchanges both hands

Let $a_r^\dagger,a_c^\dagger$ be exterior creation, with adjoints $a_r,a_c$. On the 32 internal states define
$$
K=(a_r^\dagger-a_r)(a_c^\dagger-a_c),\qquad
V_\alpha=e^{\alpha K}=\cos\alpha\,I+\sin\alpha\,K .
$$
The exterior anticommutation rules give $K^\dagger=-K$, $K^2=-I$. With the order $r,c,1,2,3$, its two lepton rotations are
$$
0\mapsto rc,\quad rc\mapsto-0,\qquad
r\mapsto c,\quad c\mapsto-r
$$
at $\alpha=\pi/2$. Here 0 in a state label means the vacuum vector. The generator has even exterior parity. It exchanges the two left-handed states with each other and the two right-handed states with each other. It also satisfies
$$
[K,C_r]=0,\qquad C_r=a_r^\dagger+a_r,\qquad
KQK^\dagger=-Q_{\rm o},\qquad
KYK^\dagger=-(Y-(B-L)).
$$
The common mass step $C_r$ is unchanged. $T_3$ changes sign and $T_+\mapsto-T_-$, preserving which hand carries the exchange. The whole representation, including color, is conjugated, so anomaly traces and multiplicities agree. This is different from switching $r$ and $c$ on the left alone, which would leave the singlet charges wrong.

In the previous note the possible extra mass insertion was $J_\nu=|\mathrm{top}\rangle\langle 0|$, with $\mathrm{top}=rc123$. The endpoint gives
$$
KJ_\nu K^\dagger=-|123\rangle\langle rc|=-J_e.
$$
$J_\nu$ maps $N_R$ to its conjugate. $J_e$ maps $e_R$ to its conjugate. The overall sign can be absorbed in a mass coefficient. They change $(Q,Q_{\rm o})$ by $(0,-2)$ and $(+2,0)$ respectively. Each is allowed by one photon and forbidden by the other. A Majorana mass still requires the usual Lorentz spinor contraction and the appropriate conjugation convention. The two ends of an arrow do not represent independent additional fermions.

**Scope of the exchange.** The original action induced on the exterior algebra by linear transformations of the five creators fixes the empty state. The exchange mixes creators with annihilators and changes which vector plays the role of that vacuum. The program must allow this change of polarization. If all states, apparatus and comparisons rotate together, the two descriptions are isomorphic. Physical differentiation requires a shared record against which two alignments can be compared. One cannot make an actual electron neutral by choosing different labels for the experiment.

## 2. A joint stationarity calculation

The rotation just exhibited presupposed common alignment. Let us allow three choices to disagree. Hold the degree record $N$ and the common mass comparison $C_r$ fixed across trials. Put
$$
P_{\rm odd}=N(2I-N),\qquad P_{\rm even}=I-P_{\rm odd},\quad
Q_\alpha=V_\alpha QV_\alpha^\dagger,
$$
$$
Q_{a,b}=Q_a P_{\rm even}+Q_b P_{\rm odd},\qquad
J_g=V_gJ_\nu V_g^\dagger .
$$
The angles $a,b,g$ orient the right singlets, the left doublet and the extra singlet comparison separately. The angles describe trial relations. The calculation makes no assumption of three new dynamical fields in spacetime. These real rotations form a controlled subfamily. They do not exhaust general complex scaffoldings.

Consider the positive functional
$$
\mathcal I=A\|[N,Q_{a,b}]\|_F^2
 +D\|[C_r,Q_{a,b}]\|_F^2
 +H\|[Q_{a,b},J_g]\|_F^2,\qquad A,D,H>0.
$$
The ingredients have distinct jobs. The first retains the grading of the lift records. The second demands that the Dirac comparison respect the photon. The third demands that the selected extra comparison be neutral. For an actual unbroken gauge symmetry the latter two must vanish exactly. We are using a sum of squares to find their common solutions. A small nonzero commutator would not be a physically permissible violation of the gauge law.

**Conditional theorem.** On this trial family let $p=\sin^2(a-g)$. Then
$$
\boxed{\mathcal I=
16 A\sin^2(2a)+32D\sin^2(a-b)+2H p(1+p).}
$$
Consequently its only zero minima modulo $\pi$ are
$$
(a,b,g)=(0,0,0),\qquad (\pi/2,\pi/2,\pi/2).
$$

**Proof.** Within each of the eight name states, $N$ is 0 and 2 on the even pair and constant on the odd pair. Rotating a charge projector in the even pair gives off-diagonal size $\sin(2a)/2$, hence squared commutator norm $2\sin^2(2a)$ per name state. The common mass comparison interchanges the even and odd pairs. The squared distance between the two corresponding rank-one charge projectors is $2\sin^2(a-b)$. It occurs in both off-diagonal blocks. Finally, the source and conjugate target of $J_g$ have charge means $-p,+p$ and second moments $p,p$. For a unit rank-one arrow $|v\rangle\langle u|$ the squared commutator norm is $\langle Q^2\rangle_u+\langle Q^2\rangle_v-2\langle Q\rangle_u\langle Q\rangle_v$. This gives $2p+2p^2$. All three terms can vanish simultaneously, proving the result.

The calculation extends to three families for an extra comparison of the form $J_g\otimes B$ with common orientation. Its cost acquires the factor $\|B\|_F^2$. A general family tensor or additional singlet directions require a new classification.

### 2.1 What this derives and what it costs

The common minima are independent of the three positive coefficients. There is no need to impose an order in which the charge and the mass response arise. There are three qualifications.

* There must be a nonzero extra comparison. If its magnitude is free, zero can remove the last constraint. A potential choosing a nonzero magnitude would require its own motivation.
* The same grading must genuinely be retained across trials. If it co-rotates, the first penalty vanishes throughout the aligned family. If the original exterior vacuum is absolutely fixed, the second endpoint is unavailable.
* The action as written is a local compatibility test. It is not the full Boltzmannian action, a quantum effective action, or a derivation of a global stationary geometry. If both continuous charges stayed unbroken, neither arrow could acquire a bare coefficient.
* Retaining the right neutral state is consistent with the preceding anomaly argument. A new gauge field for each possible generator is optional. If both are gauged upstream, one needs a consistent kinetic term and symmetry-breaking sector. On the left lifts alone $Y$ and $Y-(B-L)$ are opposite scalars, so the ray-only kinetic prescription would have a null direction for their sum.

### 2.2 Why a neutral state can then be light

Take a common Dirac step $d>0$ in both slots and an extra singlet mass of size $B>0$ only on the neutral one. In the neutral sector
$$
\mathcal M=\begin{pmatrix}0&d\\d&B\end{pmatrix},\qquad
m_{\rm light}=\frac{2d^2}{\sqrt{B^2+4d^2}+B},\qquad
m_{\rm heavy}m_{\rm light}=d^2 .
$$
The charged sector keeps the ordinary Dirac mass $d$. For $B\gg d$ the light mass is approximately $d^2/B$. Under the other alignment the two roles exchange. With a common record fixing the original slot names, the electron slot can now carry the light residue and its partner the ordinary Dirac mass. The smallness requires $B\gg d$ in addition to exact neutrality. If the extra term vanishes, the two slots are degenerate in this minimal model.

### 2.3 A concrete version of conditioning on agreement

Consider a trial right singlet with probability $p$ in the empty slot. A uniform complex line gives a uniform prior on $p\in[0,1]$. Take $n$ independent readings in the fixed degree basis, conditioned on their all agreeing. The likelihood and normalized posterior are
$$
\mathcal L_n=p^n+(1-p)^n,\qquad
\pi(p\mid\mathrm{agreement})=\frac{n+1}{2}[p^n+(1-p)^n].
$$
The mismatch probability for two records is $2p(1-p)$, proportional to the first alignment cost. As $n$ grows the posterior concentrates equally at the two ends. An actual asymmetric background or a held outcome is required to favor one side. The unconditioned probability of unanimity is $2/(n+1)$. Calling a unanimous outcome intrinsically high entropy would be a mistake. To substantiate the entropy interpretation one would have to count compatible background microstates or derive the weighting from the action.

Given a specified unanimous outcome and unresolved azimuth, the conditional Bloch length is $n/(n+2)$. If this comparison is passed to a ray with a fixed identification and used in Paper II's isotropic rate metric, it gives $x=n^2/[3(n+2)^2+n^2]$ for $x=\sin^2\theta_W$. The reference value $x=0.23122$ would correspond to $n\simeq37.91$. The integer 38 is a calibration coincidence. The model supplies neither a count of 38 nor the identification with a renormalized coupling. These probabilities describe record information. Replacing the photon by an average of different generators would spoil exact neutrality.

## 3. The $2/9$ formula with the square only at leading order

Use the order $(e,\mu,\tau)$ and the positive roots
$$
t_i=\delta_0+\frac{2\pi}{3}(1,2,0)_i,\qquad
\delta_0=\frac29\ {\rm radians},\qquad q_i=1+\sqrt2\cos t_i .
$$
The leading masses are $m_0q_i^2$. Since $\sum q_i=3$ and $\sum q_i^2=6$, the Koide ratio is $2/3$. The phase is a separate input. The $Z_3$ parametrization and the numerical $2/9$ observation have prior literature.

### 3.1 Why the split by $\pi/4$ has a meaning

For any angle $\alpha$,
$$
(1+\cos(t+\alpha))(1+\cos(t-\alpha))=(\cos t+\cos\alpha)^2 .
$$
Represent the three family positions by equatorial unit Bloch vectors at $t_i$ and the two comparison directions by angles $-\alpha,+\alpha$. Each factor is twice the squared overlap of the corresponding normalized spinors. With positive square roots and leading mass equal to the product, its Koide ratio is
$$
K_{\rm lead}=\frac13+\frac{1}{6\cos^2\alpha}
=\frac13+\frac{1}{3(1+\mathbf n_+\cdot\mathbf n_-)}.
$$
Thus on this branch $K_{\rm lead}=2/3$ means the two comparison directions are perpendicular on the Bloch sphere. The spinors themselves have squared overlap $1/2$. This geometrical equivalence does not yet tell us why those directions or the trine's orientation were selected.

With $\alpha=\pi/4$ put $a_i=1+\cos(t_i+\alpha)$ and $b_i=1+\cos(t_i-\alpha)$. Two exact identities are
$$
P_i=a_ib_i=\tfrac12 q_i^2,\qquad S_i=a_i^2+b_i^2=1+2q_i .
$$

### 3.2 The finite partner and its first correction

Consider a Dirac matrix with two different links and one common gap $M$,
$$
D_i=\begin{pmatrix}0&g a_i\\ g b_i&M\end{pmatrix}.
$$
Here $g,M$ have dimensions of mass. The parameter $g$ is not a gauge coupling. This ansatz would require an electroweak-compatible realization with the appropriate left and right partners. The extra charged partner is distinct from a Majorana mass for a charged electron, which is forbidden by electromagnetism.

The physical masses are singular values. Set $L_i=M^2+g^2 S_i$. The larger mass $H_i$ and smaller mass $m_i$ satisfy
$$
H_i=\sqrt{\frac{L_i+\sqrt{L_i^2-4g^4P_i^2}}{2}},\qquad
m_i=\frac{g^2P_i}{H_i}.
$$
For $g/M\ll1$, with $m_0=g^2/(2M)$ and $\epsilon=g^2/(2M^2)$,
$$
\boxed{m_i=m_0q_i^2\,[1-\epsilon(1+2q_i)+O(\epsilon^2)].}
$$
This is the proposal of Entry 293 in a precise form. The same correction changes both quantities inferred by pretending the leading square were exact. It also has an exact interpretation. The ratio of the actual light mass to the leading value is $M/H_i$.

If $p_L,p_R$ are the probabilities of the bare heavy components in the left and right light singular states, then
$$
p_L=\frac{g^2a_i^2-m_i^2}{H_i^2-m_i^2},\qquad
p_R=\frac{g^2b_i^2-m_i^2}{H_i^2-m_i^2},\qquad
\frac M{H_i}=\sqrt{(1-p_L)(1-p_R)}\left(1-\frac{m_i^2}{H_i^2}\right).
$$
To first order the fractional suppression is $(p_L+p_R)/2$. Thus the correction really can measure how much of the two admitted directions is outside the light states. The proposed relation to a physical centrade is extra. Swapping $a_i,b_i$ leaves all masses fixed and swaps the mixing probabilities. A weak current coupling only to the original left doublet could distinguish these fits, subject to the neutral sector, matching and other precision constraints.

### 3.3 What the charged masses say

Use the 2026 PDG lepton summary, in MeV, $m_e=0.51099895069(16)$, $m_\mu=105.6583755(23)$ and $m_\tau=1776.93(9)$. The error notation applies to the final digits. Do not silently substitute running masses here.

The pure square calibrated on $m_e$ gives $m_\mu=105.6594145$ MeV. The required relative reduction of $\mu/e$ is $9.83344$ parts per million. The difference is about 452 quoted experimental standard deviations with independent input errors and an exact model. This is a measurement-only diagnostic. It is not evidence for any particular correction. With $e,\mu$ fixed, imposing the Koide ratio alone gives $1776.96903$ MeV for the large tau solution, while imposing the phase alone gives $1776.96651$ MeV. These are individually allowed but cannot both hold for the same central inputs.

For the split matrix solve
$$
M^2=\frac{g^4P_i^2}{m_i^2}-g^2S_i+m_i^2
$$
for $i=e,\mu$. Their difference is quadratic in $g^2$. One root gives negative $M^2$. The physical root yields $g=147.07883$ GeV, $M=34.46126$ TeV, $m_0=313.86232$ MeV and $\epsilon=9.10769\times10^{-6}$. The fitted gap is a parameter of a two-link trial law. No particle of that mass has been established.

| Quantity | Electron | Muon | Tau |
|---|---:|---:|---:|
| Fractional suppression in parts per million | 9.8425 | 19.6759 | 52.4446 |
| Correction to the common leading formula in MeV | $-0.00000503$ | $-0.002079$ | $-0.09319$ |
| $p_L$ | $1.12\,10^{-11}$ | $3.91\,10^{-5}$ | $4.28\,10^{-5}$ |
| $p_R$ | $1.97\,10^{-5}$ | $2.40\,10^{-7}$ | $6.20\,10^{-5}$ |

**The tau check is $1776.90927$ MeV**, about $0.23$ experimental standard deviations low. Propagating only the independent electron and muon errors gives about $0.00017$ MeV uncertainty, excluding theory errors. With $a_i=b_i=q_i$ instead, refitting gives $1776.68984$ MeV. The split matters. The earlier version already used the tau for model development, so this is a reproduction and cross-check rather than a blind forecast.

The quantities one would infer from the physical masses are
$$
K=\frac{\sum m_i}{(\sum\sqrt{m_i})^2},\qquad
\delta_{\rm eff}=\arctan\frac{\sqrt3(\sqrt{m_\mu}-\sqrt{m_e})}{2\sqrt{m_\tau}-\sqrt{m_\mu}-\sqrt{m_e}} .
$$

| Residual | From the central measured masses | From the split model |
|---|---:|---:|
| $K-2/3$ | $-2.2033\,10^{-6}$ | $-3.3738\,10^{-6}$ |
| $\delta_{\rm eff}-2/9$ in radians | $+2.5397\,10^{-6}$ | $+3.9820\,10^{-6}$ |

Their observed uncertainties are highly correlated through the tau mass. There is one remaining test after fitting two masses. Counting these two shifts as independent successes would double count that test. Pole-mass corrections at this precision require radiative matching in any fundamental particle model.


## 4. Can the same conditioning shift the weak angle?

Write $x=\sin^2\theta_W$. Proposition 30(d), under its isotropy and choice of phase metric, gives
$$
s_W^2=3\tan^2\theta_W=\frac{3x}{1-x},\qquad s_W^2=\langle 2\,\mathrm{tr}\,\rho^2-1\rangle.
$$
For the 2026 PDG $\overline{\mathrm{MS}}$ benchmark $x(M_Z)=0.23122\pm0.00006$, $\theta_W\simeq28.741^\circ$, $s_W=0.94988775$ and $1-s_W^2=0.09771326$. Equating a ray statistic with this renormalized coupling is a proposed matching prescription. The Standard Model already has scale dependence and different definitions of the angle. A macroscopic limit of exactly $30^\circ$ is not an experimental inference from these numbers.

**Exact neutrality is compatible with a changed angle.** A symmetry-preserving kinetic metric changes how generators are normalized. The photon can retain exactly the same null line. In contrast, averaging charge projectors $I-|v_i\rangle\langle v_i|$ leaves only the intersection of their null spaces. A mixture of distinct rays typically has no null vector. Keep the phase-readout statistic and the generator distinguished throughout.

### 4.1 Two simple identifications that fail

1. If one dephased heavy-light admixture in §3 supplies $1-s_W^2=4p(1-p)$, the largest value across all the fitted hands and flavors is $0.0002481$. This is about 394 times too small. It rules out that single-admixture reading.
2. Suppose the very same angular blur that reduces a single weak Bloch vector also reduces the two cosine factors of the charged mass. Send $a_i,b_i$ into $1+\lambda\cos(t_i\pm\pi/4)$. With a random rotation at one end and the other fixed, $\lambda=s_W$ for an isotropic contraction. Two independently rotating ends give $\lambda=s_W^2$. The leading $\mu/e$ ratio then becomes about $4.35$ or $2.80$ respectively, compared with the observed $206.77$. The near-zero electron factor makes this an unusually sensitive discriminator.

Here is a stronger conditional bound for the second test. Put $P_i(\lambda)=(1+\lambda\cos(t_i+\pi/4))(1+\lambda\cos(t_i-\pi/4))$. For $0\le\lambda\le1$, $P_\mu/P_e$ increases strictly. Its derivative numerator is approximately $0.539862-0.744706\lambda+0.378673\lambda^2$, positive by its discriminant. For any positive $g,M$ the exact heavy singular value is
$$
H_i=\tfrac12\left[\sqrt{M^2+g^2(a_i+b_i)^2}+\sqrt{M^2+g^2(a_i-b_i)^2}\right].
$$
At positive $\lambda$ both squared combinations are larger for the muon, so $H_\mu>H_e$. The finite gap can only lower the ratio further. Solving $P_\mu/P_e=m_\mu/m_e$ with the central inputs therefore requires
$$
1-\lambda \le 7.752\times10^{-9}.
$$
This constraint depends on the specified cosine model. Other forms of decoherence require their own test.

### 4.2 A common motion can satisfy both requirements

The important alternative is to move both ends of the comparison together. Let $\mathbf n_i,\mathbf u_\pm$ denote the Bloch directions of the family position and the two fixed comparison directions. Each history can rotate them all by $R$ with
$$
(R\mathbf n_i)\cdot(R\mathbf u_\pm)=\mathbf n_i\cdot\mathbf u_\pm .
$$
The entire charged spectrum then survives even though an independent fixed probe sees a single direction with reduced mean $\mathbb E[R\mathbf n_i]=s_W\mathbf n_i$. For an explicit distribution choose the identity rotation with probability $s_W$ and a uniform rotation otherwise. This is one common ensemble with two different observables. The comparison must be made within each history before averaging. If the detector axes rotate with everything too, there is no weak-angle effect.

For example, let a fraction $f$ of trials use independently sampled endpoint rotations and the rest use the same one. Then $\lambda=1-f(1-s_W^2)$, so the preceding test requires $f\lesssim7.93\times10^{-8}$ for the central inputs. The model can tolerate substantial common movement and almost no uncorrelated drift of the two factors. These auxiliary Bloch directions are a representation of the mass comparison. Identifying their motion with a weak readout needs a common physical reference, not an identification of generations with weak charges.

## 5. A second correction law with a narrow, different tau window

Entry 293 can also be tested without any heavy charged partner. Suppose the effective mass coefficient is the average **after** squaring,
$$
m_j=m_0\,\mathbb E\{[1+\sqrt2\cos(\phi+2\pi j/3)]^2\},\qquad
j=0,1,2\quad(\tau,e,\mu).
$$
Require that the circular mean direction be $2/9$, so $\mathbb E e^{i\phi}=s_f e^{2i/9}$, $0<s_f\le1$. This is an alternative to §3. A statistical mixture of events with different pole masses does not in general produce the pole of the averaged mass. This test assumes that the averaging defines a coefficient in the effective action before propagation.

### 5.1 A no-go test independent of the shape of the phase distribution

Write $f_j=1+\sqrt2\cos(\phi+2\pi j/3)$, $u_j=\mathbb E f_j$, $r_j=\sqrt{\mathbb E f_j^2}=\sqrt{6m_j/\sum m_i}$. Then $\sum u_j=3$, $\sum u_j^2=3(1+s_f^2)$, and $r_j\ge |u_j|$. Thus
$$
3(1-s_f^2)=\sum_j(r_j-u_j)(r_j+u_j)
\le 2r_{\max}\bigl(\sqrt{6/K}-3\bigr).
$$
Even without the mean direction assumption, this forces $s_f\ge0.99999607$ at the central masses, or $s_f\ge0.9999870$ with the tau one quoted standard deviation lower. Exact $K=2/3$ in this averaged-square model forces an exactly sharp first harmonic. A single identical harmonic attenuation of $0.9499$ is untenable.

### 5.2 An exact test of every distribution centered at $2/9$

Set $\omega=e^{2\pi i/3}$ and define
$$
Z=\frac{4(m_\tau+\omega^2m_e+\omega m_\mu)}{m_e+m_\mu+m_\tau},
\quad A=2\sqrt2 e^{i\delta_0},\quad B=e^{-2i\delta_0}.
$$
For $a=\mathbb E e^{i\phi}$ and $b=\mathbb E e^{2i\phi}$ the discrete Fourier transform gives $Z=2\sqrt2 a+\bar b$. The variance inequality $|b-a^2|\le1-|a|^2$ gives a necessary **and sufficient** test,
$$
\boxed{\exists\,0<s_f\le1:\quad
 |Z-As_f-Bs_f^2|\le 1-s_f^2.}
$$
For sufficiency choose a chord through $a$ in the complex unit disk and weights on its endpoints with mean $a$. Its centered second moment is $(1-|a|^2)e^{2i\psi}$, where $\psi$ is the chord direction. Varying the direction covers the boundary and mixing such distributions fills the disk. At unit modulus use the deterministic point.

To reproduce the numerical bound, minimize the squared left side minus the squared right side. The fourth powers cancel, giving
$$
D(s)=|Z|^2-1-2\Re(\bar Z A)s+[10-2\Re(\bar Z B)]s^2+2\Re(\bar A B)s^3.
$$
It is strictly convex on $[0,1]$ for these inputs. The ratio $m_e/m_\mu$ fixes a straight line traversed monotonically by $Z$ as $m_\tau$ varies. The admissible $Z$ form a convex set by mixing distributions with the same mean direction. Hence the two boundary crossings bracket the full interval. The kit solves the stationary quadratic and bisects these crossings at high precision.

For the central electron and muon masses the result is
$$
\boxed{1776.96231\ \mathrm{MeV}\ \lesssim m_\tau\lesssim1776.96748\ \mathrm{MeV}.}
$$
The propagated independent $e,\mu$ input uncertainties at the two endpoints are approximately $0.000050$ and $0.000039$ MeV. They are smaller than any realistic uncertainty in the underlying physical prescription. The interval lies within the measured tau uncertainty. The experimental central value itself is outside this interval.

For an explicit two-point example take $\phi=\delta_0\pm\alpha$ equally often. Fitting the electron-to-muon ratio determines the small solution $\alpha=0.00012021752$ radians and gives $1776.96732$ MeV for the tau. The split heavy-partner model gives $1776.90927$ MeV, about $53$ keV below even the bottom of this window. A sufficiently precise future tau measurement could discriminate the two fixed laws if the theoretical matching were comparably reliable.

## 6. One latent variable with a threefold symmetry

Here is an existence construction for the shared-conditioning idea. It is separate from the common-rotation control. Ask whether a broad weak readout and a sharp family comparison can arise from one distribution, where the family comparison is invariant under a cyclic re-indexing by one third of a turn. The lowest nonconstant Fourier harmonic invariant under $2\pi/3$ is the third. Choosing that harmonic is a hypothesis. The mere presence of three eigenvalues does not force it.

Let $\xi$ be a genuine angular change of a Bloch direction in a plane, not a global spinor phase. Read the weak direction through $e^{i\xi}$ and take the family phase to be $\phi=\delta_0+3\xi$ modulo $2\pi$. A first harmonic needs a fixed reference that can distinguish the three directions. A closed comparison around three links could keep $e^{3i\xi}$ when each link has the same phase. To realize this on the actual records one still has to specify those three links.

If $|\mathbb E e^{3i\xi}|=1$, the unit phase $e^{3i\xi}$ is constant almost surely. Thus the underlying angles can occupy at most three branches separated by $120^\circ$, up to a common rotation. More generally center the third moment and call $d$ the distance to the nearest branch. Then
$$
\mathbb E d^2\le\frac{\pi^2}{18}(1-|\mathbb E e^{3i\xi}|).
$$
This follows from $1-\cos(3d)\ge18d^2/\pi^2$ for $|d|\le\pi/3$. An almost perfectly coherent third harmonic does force tight clusters, though it does not force all three to be populated.

Choose $J=0,+1,-1$ with probabilities $1-p,p/2,p/2$ and an independent symmetric sign. Set
$$
\xi=\frac{2\pi J}{3}\pm\frac{\alpha}{3}.
$$
Then
$$
\mathbb E e^{i\xi}=(1-3p/2)\cos(\alpha/3),\qquad
\mathbb E e^{3i\xi}=\cos\alpha,\qquad
\mathbb E e^{6i\xi}=\cos(2\alpha).
$$
Give each family of comparisons a uniformly rotated baseline triad with a common orientation for its alternatives, so the population of line directions is isotropic. Within a line the Bloch length after averaging alternatives is the first moment above. The lepton formula sees only the much smaller intra-branch width. With the symmetric example of §5 and the chosen weak input, $p\simeq0.033408$. Those branch weights are inferred from the weak angle. The two adjustable pieces of the distribution fit two different effects. This demonstrates compatibility. The two fits supply no independent prediction of the branch weights.

**An additional clue for Entry 360.** For three equatorial spinors $z_i$ separated by $120^\circ$, $E_i=(2/3)|z_i\rangle\langle z_i|$ obey $\sum E_i=I$ and $\tfrac12\mathrm{tr}(E_i^2)=2/9$. This is an actual occurrence of the number in a normalized three-outcome measurement. It explains neither why that quadratic weight would be an angle in radians nor the preferred offset of the trine. An overall rotation leaves the trace unchanged. An action or a comparison to an external axis is indispensable.

## 7. The neutral scale puts another proposal at risk

Could the $34.46$ TeV charged gap be the single neutral scale too? In the simple aligned model with $d_i=m_i$ and $B=M I$, the exact light neutral masses would be about
$$
(0.00758,\ 324,\ 91\,622)\ \mathrm{eV}.
$$
The predicted ratio of the smaller to larger mass-squared splitting is about $1.25\times10^{-5}$, against approximately $0.0296$ for the NuFIT 6.0 normal-ordering benchmark used previously. The aligned model also supplies no observed mixing. The first number in isolation looks plausible and the full family fails.

A second test allows arbitrary flavor orientation. In the six-state model with zero left Majorana block,
$$
\left(\prod_{\rm light} m_i\right)\left(\prod_{\rm heavy} M_i\right)
=|\det D|^2 .
$$
If the three Dirac singular values are those of the charged leptons, a physical heavy geometric mean of $34.46$ TeV forces a light geometric mean of about $60.8$ eV. A change of mixing angles cannot fix that. As a conservative illustration, a light geometric mean below $0.46$ eV requires a heavy geometric mean above $4.55\times10^6$ GeV. This illustration uses the usual three-light-state interpretation of the direct kinematic limit and the oscillation splittings. It is not a model-independent constraint on invisible extra species.

One could object that the two operations should be imposed together before taking a light limit. As a check, place the extra comparison on the bare singlet in the symmetric one-family block
$$
\begin{pmatrix}
0&ga_i&0&0\\ ga_i&0&M&0\\
0&M&0&gb_i\\0&0&gb_i&B
\end{pmatrix}.
$$
For $B=M$ exact diagonalization gives $0.00758,\ 324,\ 91\,628$ eV for the three lightest masses, one from each charged family. This particular simultaneous implementation has the same problem. More general neutral links, a separate scale, or a different residue law would need independent justification.

## 8. What I would put into the papers

**Paper II.** Add the two-hand swap and the joint compatibility calculation to “Three names.” State explicitly which grading remains fixed, why the second candidate vacuum is allowed, and what a record must retain to distinguish the two descriptions. Do not claim that agreement alone selects our branch.

**Records §9.** State that the charged weak vertices fix the active names. A shared comparison can give the same initial Dirac size in each slot while allowing the extra conjugate link only on the neutral branch. Exact zero charge can therefore coexist with a small positive mass. An unbroken independent second charge forbids that link. Which background supplies the missing comparison is still open.

**Separate technical note.** Keep the charged-lepton calculations together, including the failed common-scale trial and the two different tau values. The main empirical task is to derive a common matching prescription for pole masses, a renormalized gauge coupling and the charge-selection law. The most important theoretical task is to identify a comparison on the actual centrade records that changes under a single turn and becomes invariant after three.

### Data and prior work

- [PDG 2026 Lepton Summary Table](https://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf), masses and uncertainties on pp. 1–2.
- [PDG 2026 Electroweak Model and Constraints on New Physics](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-standard-model.pdf), Table 10.2. The benchmark is the $\overline{\mathrm{MS}}$ value at $M_Z$.
- [Żenczykowski, threefold parametrization and the charged-lepton phase](https://arxiv.org/abs/1210.4125), and [Koide, seesaw mass matrices and flavor-triplet scalars](https://arxiv.org/abs/hep-ph/0508301). These give precedents for the ingredients.
- [Ma and Srivastava, gauged $B-L$ and neutrino masses](https://arxiv.org/abs/1504.00111), for how additional symmetries affect the admissible masses.
- [Esteban et al., NuFIT 6.0](https://arxiv.org/abs/2410.05380), Table 1, and [KATRIN's published direct limit](https://www.katrin.kit.edu/1271.php).

**Reproduction.** The companion kit includes the Markdown, the calculation script, its text output and a figure with its source. The script checks the operators in 32 dimensions, the exact light and heavy spectra, both tau calculations, the phase bounds, the trial conditioning and the neutral mass tests. These computations check the derivations under their assumptions. They do not independently establish the dynamics of active space.

