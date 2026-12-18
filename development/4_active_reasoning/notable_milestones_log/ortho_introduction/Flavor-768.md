# Flavor directions and three ways to pair a record

*Entry 768 · 17 December 2026 · Projective Gravity P1*

**The useful three-cycle changes which records belong together.** In the four-label model, ordinary–ortho exchange and representative swaps can do everything that preserves a chosen pairing. To get a third-turn operation we need to compare two different choices of pairing. That is exactly the additional move suggested by the localization proposal.

There are three places to look for this operation. The older interference calculation pairs four records in three ways. Four distinguishable Bloch records can select a tetrahedron with three opposite-edge axes. In the full metric's signature $(4,4)$, Cartan triality has the same three-pair pattern. The mathematics permits a common labeling. Identifying the three constructions physically requires an additional comparison rule.

| Result | Status |
|---|---|
| Two quarter cycles with different squared swaps compose to an order-three operation | Exact permutation calculation |
| Triality of the full-space tangent model and three opposite-edge axes of a Bloch tetrahedron | Established representation theory and a conditional frame model |
| A three-site operator obtained from two internal two-state comparisons | Explicit construction with a chosen localization rule |
| A common flattening leaves one mass ratio invariant in that model | Conditional prediction |
| The charged-lepton masses fix the two comparison weights and one scale, up to a discrete ambiguity | Inverse reconstruction |
| Unique mass scale, pole spectrum, phase near $2/9$ and the dynamics selecting these data | Open |

The most useful negative test is already quantitative. Using the two orthogonal electromagnetic selectors themselves for the two flavor comparisons fails for every assignment of the charged leptons. The aligned neutral channel of the [paired action](Bi-EM-Action.html#loops) can be retained by keeping its charge and flavor indices separate.

The [subsequent comparison test](Records-and-Masses.html) derives the two parity factors under additional assumptions, evaluates the correction to the square and connects the three weights to [the background selection](Modes-and-Centrades.html).

The [loop comparison](Spotlight-Holonomy.html#loop) gives a continuously adjustable spatial rotation, including an order-three example. Identifying its representation on flavor labels and selecting its angle remain open.

[Entry 782](Spindles-782.html#return) constructs a continuous path to the discrete shift, then [tests it on this mass operator](Spindles-782.html#leptons).

## 1. What can curvature do to an antipode?

[Law I(a)](Foundations-P1.html#law) defines gravitational identity by a complex line. With the specified complex bilinear normalization $Z\cdot Z=\ell^2\ne0$, a point $cZ$ on the same line has the same norm exactly when $c^2=1$. Thus the two representatives are $Z,-Z$. A cube root of unity gives no third normalized representative. The projective line here means the one-dimensional vector subspace $\mathbb C Z$, which is one point of projective space.

On the round selection the deck operation $A$ sends $(t,n)$ to $(t,-n)$. On the selected P1 exterior in the circular chart its realization is

$$
(t,\chi,\theta,\phi)\mapsto(t,\pi-\chi,\pi-\theta,\phi+\pi).
$$

The metric passes this test, the aligned electromagnetic potential changes sign and its stress descends. A global interacting lift to normalized complex lines is still open. The row exchange $E$ carries a selected chart and its partner map to the exchanged chart. It does not implement this identification within the original reading.

### Three senses in which the far side might move

* **Anisotropic matter.** In the reference model $g'=[1+\beta(n_1^2-n_2^2)]g_{\mathrm{round}}$ with $|\beta|<1$ is an anisotropic, antipodally invariant spatial metric. Travel times and focusing may change without changing the sign pair. This is a descent example, with no field equation imposed. An invertible linear adjustment of the gnomonic chart also preserves signs.
* **A moved chart.** If $F$ sends the working coordinates to the normalized reference, the partner in working coordinates is $F^{-1}AF$. For example $F(\chi)=\chi+\beta\sin\chi$ on the polar interval gives $\chi'=\pi-\chi-2\beta\sin\chi+O(\beta^2)$ and reverses the direction on the polar sphere. The map still squares to the identity. This shift is a coordinate effect.
* **A physical focus.** A far endpoint of geodesic refocusing can split or depend on direction. [Entry 767](Celestial-767.html#optics) gives an example of partial refocusing. A caustic does not specify the deck map. A metric with an odd part under the declared partner fails to descend unless a different consistent identification is established.

A flat loop transport on the round gravity base has just the order-two generator of $\pi_1(\mathbb R\times\mathbb{RP}^3)$. Its square must be the identity. Curved transport can have other phases, since a contractible doubled loop can enclose curvature. That removes an obstruction to a phase, but selects no universal third turn. This topology argument concerns the round base with no deleted sets.

## 2. The missing operation is a change of pairing

Use four abstract records, labeled $1,2,3,4$. For the first grouping think of the two signs of one row and the two signs of its exchanged partner. This is a local bookkeeping model. The P1 construction has not established two independently acting global deck symmetries of the full interacting metric.

$$
P_0=12\mid34,\qquad P_1=13\mid24,\qquad P_2=14\mid23 .
$$

Read products right to left. In this model $E=(13)(24)$ exchanges the rows, $A_1=(12)$ reverses the first sign pair and $A_2=EA_1E=(34)$. Then

$$
J=EA_1=(1\,4\,2\,3),\qquad J^2=A_1A_2 .
$$

This realizes the proposed quarter-cycle possibility on the labels. Its square reverses **both** pairs. The group generated so far has order eight and fixes $P_0$. Reversing only the selected representative on the actual quotient has still less information. These operations cannot produce order three within this model. Two unrelated involutions in a different group could do so.

Now let $B=(23)$ change the grouping. Apply the same quarter-cycle rule in the new grouping,

$$
J'=BJB^{-1}=(1\,4\,3\,2),\qquad
(J')^2=(13)(24).
$$

The composite is

$$
\boxed{JJ'=(1\,2\,4),\qquad P_0\longrightarrow P_1\longrightarrow P_2\longrightarrow P_0.}
$$

Record 3 is held while three others move. Among all six four-cycles of four labels, two compose to order three exactly when their squares differ. If their squares agree they belong to the same cyclic subgroup. This is a concrete version of a local exchange combined with a reassignment extending beyond that local pair.

<!--PAIRING_DEMO-->

### What the group tells us about localization

The action of $S_4$ on the three groupings has kernel

$$
V_4=\{1,(12)(34),(13)(24),(14)(23)\}.
$$

Hence $S_4/V_4\simeq S_3$. The three nonidentity members of $V_4$ commute. Their **permutation by conjugation** supplies the cycle. In particular $E$ itself fixes all three grouping labels. The reassignment $B$ cannot be an internal relabeling of one already fixed quotient, since it changes which two representatives count as equivalent.

For $2n$ distinct records, the count of pairings is $(2n)!/(2^n n!)$. At four records each grouping has eight internal descriptions. Six records would instead give fifteen groupings. Thus the three here depend on a four-record comparison. The field guide had this combinatorics for the four reflectrons in §XXXII.3 and investigated its flavor reading around Entry 614. The new step is to compare the squared swaps belonging to different localization choices.

## 3. Why the eight-dimensional geometry matters

The tangent space of P1 has signature $(4,4)$. Its local spin group has a vector representation $V$ and two real half-spin representations $S^+,S^-$ of dimension eight. Cartan triality permutes their representation types through outer automorphisms. This is specific to the $D_4$ structure. It is distinct from color triality and from the earlier three Kerr–Newman parameter weights in field guide XIX.

### The pairing table appears again

Use the same four-positive and four-negative **frame** split that formed the two unit four-vectors in [Entry 767](Celestial-767.html#lanes). Its compact rotation factors have a cover by four copies of $SU(2)$. Write their complex doublets as $W_1,\ldots,W_4$ and abbreviate $W_i\otimes W_j$ by $ij$. After complexification the restrictions are

| Representation | Under the four doublets | Pairing |
|---|---|---|
| $V$ | $12\oplus34$ | $P_0$ |
| $S^+$ | $13\oplus24$ | $P_1$ |
| $S^-$ | $14\oplus23$ | $P_2$ |

The names of the two chiralities can be interchanged. To see the table, each four-plane contributes two half-spin doublets and its vector is their tensor product. In the spin representation of their direct sum, equal chiralities pair in one half and opposite chiralities in the other. The compact four-planes of this construction mix components from the two Lorentzian rows. Treating them as the two P1 rows would give a different frame split.

There is an even closer correspondence with the signs. Write $\Omega$ for the Clifford volume element. In signature $(4,4)$ it squares to $+1$ and anticommutes with vectors. With one chirality convention, the center acts as follows.

| Central element | $V$ | $S^+$ | $S^-$ |
|---|---:|---:|---:|
| $1$ | + | + | + |
| $-1$ | + | − | − |
| $\Omega$ | − | + | − |
| $-\Omega$ | − | − | + |

**Each nonidentity sign operation is invisible to one of the three readings and reverses the other two.** Triality permutes which one is blind. A vector sign alone cannot distinguish the last two rows. The spin center is an algebraic model for relative sign blindness. The normalized leaf operation $Z\mapsto-Z$ acts in a different space. Equating it with a particular central lift would require a specified map and spin structure.

The table also explains the main obstacle. A bilinear comparison of two inequivalent slots invariant under this full center must vanish. Pick a central element which reverses one input and fixes the other. A trilinear comparison using all three passes this sign test. The spin group indeed has a triality trilinear pairing by Clifford multiplication. To construct nonzero pairwise overlaps we will supply a localized comparison frame. A metric and its Levi-Civita transport do not implement an outer automorphism around an arbitrary spacetime loop. Nor do the representation labels alone specify particle statistics.

### A second derivation from Bloch records

Suppose four distinguishable normalized qubit records have Bloch vectors $n_i$. Use the field guide's distinguishing weight, the product of the six complementary Born probabilities $d_{ij}=(1-n_i\cdot n_j)/2$. Then

$$
\sum_{i<j}d_{ij}=4-\tfrac14\left|\sum_i n_i\right|^2,\qquad
\prod_{i<j}d_{ij}\le(2/3)^6 .
$$

Equality requires equal $d_{ij}$ and zero vector sum. This is exactly the regular tetrahedron. The three lines through opposite edge midpoints are mutually perpendicular. For example $n_1+n_2$ is perpendicular to $n_1+n_3$ by the tetrahedral dot products. Fixing one vertex leaves a threefold group among proper rotations. The remaining three vertices turn through $120^\circ$. This supplies a possible rule for the three internal directions once a record is held.

In an internal Pauli frame $Q_x=(I-i\sigma_x)/\sqrt2$ and $Q_y=(I-i\sigma_y)/\sqrt2$ give

$$
Q_x Q_y=\frac{I-i(\sigma_x+\sigma_y+\sigma_z)}2,\qquad (Q_x Q_y)^3=-I .
$$

Conjugation cycles the three Pauli directions. A single quarter turn need not preserve the tetrahedron. Their product does. This spin lift is a separate realization of the pairing cycle. The central minus sign cancels in conjugation. The discrete four-label permutations and these spin rotations act in different representations.

All three constructions admit a compatible labeling. Choosing to use one comparison index for them is the physical hypothesis to test. The orientation lives in the internal comparison, so turning a laboratory does not convert one species of lepton into another.

## 4. From a localization index to a lepton mode

Give the three pairings a complex amplitude space with basis $|j\rangle$, $j=0,1,2$. This is an **internal index space**. We are not adding an eight-vector and two spacetime spinors. One way to implement the comparison is to map a record from each sector to a common detector space using its selected frame. Write the three normalized outputs as $L_j$ and use the inner product of these outputs. This implements the extra comparison required by the center test in §3.

There is a rank condition. The three bare singlet contractions of four two-component spinors obey the Schouten relation $[12][34]-[13][24]+[14][23]=0$. Their corresponding invariant tensors span only two dimensions. Thus the combinatorial count alone does not give three independent amplitudes. We retain the association labels through the comparison. Below, the outputs are operators on two-state systems and can have a rank-three Gram matrix.

### Translation and actual cycling are different operations

Use $\omega=\exp(2\pi i/3)$, $(C v)_j=v_{j+1}$ with indices modulo three, and $(Z v)_j=\omega^j v_j$. The Fourier modes have components $(F_n)_j=\omega^{jn}/\sqrt3$. They obey

$$
C F_n=\omega^n F_n,\qquad ZF_n=F_{n+1},\qquad CZ=\omega ZC .
$$

Shifting the localizations gives each mode a phase. Weighting the localizations by relative phases cycles the modes themselves. This is the distinction between moving around the three sites of the field guide's ring and moving between its three momenta. Only a three-step return is required. A common phase on all three sites would not do the job.

For equal normalized comparisons on an oriented triangle, put

$$
X=I+h C+\bar h C^\dagger,\qquad h=\sqrt r\,e^{i\delta}.
$$

The quantity $r$ here is a squared overlap. Take $X$ positive semidefinite as it will be in the construction below. The amplitude eigenvalues and one proposed mass operator are

$$
x_n=1+2\sqrt r\cos(\delta+2\pi n/3),\qquad
M=m_* X^\dagger X,\qquad m_n=m_*x_n^2 .
$$

The $120^\circ$ spacing is group theory. The offset $\delta$ is comparison data. Multiplication by $Z$ moves between eigenmodes of unequal mass and therefore is not a symmetry of a fixed nondegenerate $M$. Conjugation by $Z$ changes the phase convention by a third turn and preserves the unordered spectrum. To turn a mass change into a physical transition would require a specific interaction.

### The three requested invariants

With $Y=\sqrt M=\sqrt{m_*}X$ the following quantities determine the unordered triple of positive square-root masses through the characteristic polynomial.

| Invariant | Value |
|---|---|
| $\operatorname{tr} Y$ | $3\sqrt{m_*}$ |
| $\operatorname{tr} Y^2$ | $3m_*(1+2r)$ |
| $\det Y$ | $m_*^{3/2}(1-3r+2r^{3/2}\cos\Phi)$ |

Here $\Phi=\arg(X_{01}X_{12}X_{20})=3\delta$ modulo $2\pi$ for $r>0$. The product is unchanged by independent changes of the phases of the three site representatives. The eigenvalues determine $\cos\Phi$. Distinguishing the two orientations requires additional labels. The first invariant sets the overall amplitude, the second its dispersion and the third the light-mode cancellation.

In particular the Koide ratio is

$$
\boxed{\mathcal K=\frac{\sum m_n}{(\sum\sqrt{m_n})^2}
=\frac{1+2r}{3}.}
$$

Thus $\mathcal K=2/3$ means that neighboring comparison states have squared overlap $1/2$. In the positive Gram model $r=1/2$ gives $\det X=-1/2+\cos\Phi/\sqrt2\ge0$. In the branch around zero this requires $|\delta|\le\pi/12$. At the endpoint one amplitude vanishes. The small electron mass corresponds to a comparison matrix approaching loss of rank.

### The original two factors in Entries 141–142

For $\theta_n=\delta+2\pi n/3$ at $r=1/2$,

$$
\boxed{
m_n=2m_*
[1+\cos(\theta_n-\pi/4)]
[1+\cos(\theta_n+\pi/4)] .}
$$

Expanding gives $m_*(1+\sqrt2\cos\theta_n)^2$. The factor 2 translates between the two scale conventions. The arguments of the factors differ by a quarter turn. This identity is preserved. A quarter turn acting on labels does not, by itself, impose half overlap on the comparisons.

## 5. A two-state construction of the loop and the masses

Use two local comparison spinors $u_j,v_j$. These carry internal binary information. Neither is assumed to be a charged lepton, a laboratory spin direction or a scalar condensate. Let

$$
u_j=\begin{pmatrix}\sqrt p\\\sqrt{1-p}\,\omega^j\end{pmatrix},
\quad
v_j=\begin{pmatrix}\sqrt q\\\sqrt{1-q}\,\omega^j\end{pmatrix},
\qquad 0\le p,q\le1 .
$$

The localization step turns both comparisons by the same third turn. Take the oriented comparison operator

$$
L_j=|u_j\rangle\langle v_j|=
\begin{pmatrix}
\sqrt{pq}&\sqrt{p(1-q)}\,\omega^{-j}\\
\sqrt{(1-p)q}\,\omega^j&\sqrt{(1-p)(1-q)}
\end{pmatrix}.
$$

Two entries stay fixed. The other two turn in opposite senses. The orbit spans one diagonal combination and two circular modes at generic $p,q$. This realizes the archive's one real direction and conjugate pair at the level of the characters of $C_3$. The diagonal combination can contain a scalar part. Equivalence with the entire irreducible spin-one representation under all rotations would be a further demand.

Define $X_{jk}=\operatorname{tr}(L_j^\dagger L_k)$. Positivity follows from the squared norm of $\sum c_j L_j$. Each diagonal entry is one. The off-diagonal link is

$$
\boxed{h=[p+(1-p)\omega]\,[q+(1-q)\bar\omega].}
$$

Writing $x=2p-1$, $y=2q-1$ gives $4h=1+3xy+i\sqrt3(y-x)$ and

$$
r=\frac{(1+3x^2)(1+3y^2)}{16}.
$$

The phase of the oriented triangle is a difference of two three-vertex geometric phases. With $\mathcal B(u)=\langle u_0|u_1\rangle\langle u_1|u_2\rangle\langle u_2|u_0\rangle$,

$$
\boxed{\Phi=\arg\mathcal B(u)-\arg\mathcal B(v)\pmod{2\pi}.}
$$

This realizes the field guide's loop holonomy with two explicit sets of Bloch records. Interchanging the sets sends $h$ to $\bar h$ and reverses the orientation. In the pairing basis this is equivalent to reflecting the two cyclic labels. The unordered masses are preserved. Matching this interchange with $E$ is a choice about transport of the records. The rule is covariant if the comparison order travels with the rendering.

### Agreement and the two ordered changes

Set $d=pq+(1-p)(1-q)$, $f=p(1-q)$ and $g=(1-p)q$. They are nonnegative and sum to one. Fourier transformation gives $x_0=3d$, $x_1=3f$, $x_2=3g$. For the labeling $(0,1,2)=(\tau,e,\mu)$ used in field guide XXXIV.3,

$$
\boxed{
\sqrt{m_\tau}:\sqrt{m_e}:\sqrt{m_\mu}
=\underbrace{pq+(1-p)(1-q)}_{\mathrm{agreement}}
:\underbrace{p(1-q)}_{\mathrm{first\ change}}
:\underbrace{(1-p)q}_{\mathrm{reverse\ change}} .}
$$

Under the proposed exchange the first contribution is unchanged. The other two exchange. These are weights of orthogonal matrix entries. Treating them as probabilities of two independent binary records gives one interpretation. Coherent comparison over all three sites is necessary for the phase calculation.

<!--FLAVOR_DEMO-->

### Where the extra square enters

A local mass term for an internal three-component Dirac field could be written $-m_*\bar\psi X^\dagger X\psi$ after selection. Equivalently two successive comparisons, out and back through $X$, produce $X^\dagger X$. This is an explicit choice of effective interaction. A single comparison used directly as a mass would give a different spectrum. The older heavy-partner calculation in XXXIV.10 realizes the square at leading order and corrects the light poles at finite gap. The present choice alone supplies no chiral electroweak completion.

## 6. What changes with localization?

Use the half log odds $\alpha=\tfrac12\log[p/(1-p)]$, $\beta=\tfrac12\log[q/(1-q)]$ in the interior of the probability square. These are internal response variables, distinct from the P1 coordinate $\alpha$. Put $\Sigma=\alpha+\beta$ and $\Delta=\alpha-\beta$. The ratios take a useful form,

$$
\boxed{m_\tau:m_e:m_\mu=
4\cosh^2\Sigma:e^{2\Delta}:e^{-2\Delta}.}
$$

Indeed multiplying $(d,f,g)$ by $4\cosh\alpha\cosh\beta$ gives $(2\cosh\Sigma,e^\Delta,e^{-\Delta})$. Thus the common bias affects the first channel and the relative bias splits the other two. The hyperbolic function here follows from the binary comparison alone. It does not identify $\Sigma$ with the gravitational subextremality parameter.

### A precise link to the patch blow-up

[Entry 767](Celestial-767.html#dilation) supplied a projective dilation of a gnomonic impact. Here test the same parameter on **both spinor component ratios**. This is an extra matching assumption between two different spaces. Multiplying the lower component by $\varepsilon>0$ and normalizing gives

$$
p_\varepsilon=\frac{p}{p+\varepsilon^2(1-p)},\quad
q_\varepsilon=\frac{q}{q+\varepsilon^2(1-q)} .
$$

This is a nonunitary conditional operation. It sends $\alpha,\beta$ to $\alpha-\log\varepsilon,\beta-\log\varepsilon$. Consequently

$$
\boxed{
\frac{m_e}{m_\mu}=e^{4\Delta},\qquad
\frac{m_\tau}{\sqrt{m_e m_\mu}}=4\cosh^2(\Sigma-2\log\varepsilon).}
$$

**Common flattening leaves the circular mass ratio invariant.** Independent rescalings would change that ratio by $(\varepsilon_v/\varepsilon_u)^4$. A shared flattening therefore cannot create the hierarchy of the two circular modes from identical comparisons. It can retain that hierarchy while changing the third mode. In the limit $\varepsilon\to0$ with interior seeds, the two circular masses both vanish at fixed $m_*$ and their ratio is understood by continuity.

At the benchmark reconstructed below, the invariant ratio is $0.00483633$. Holding the same fitted seeds and changing $\varepsilon$ from 1 to $1/2$ would change $m_\tau/\sqrt{m_e m_\mu}$ from about 242 to about 3,839. This is a strong reason to distinguish a change of comparison regime from an everyday change of apparatus. There is no empirical claim that an ordinary detector changes a lepton's pole mass.

### Can the residue change while the mass stays fixed?

Yes. Hold $M$ fixed and let $A_{\mathcal L}$ insert a localized source or detector. Its spectral response is

$$
G_{\mathcal L}(z)=\sum_n
\frac{A_{\mathcal L}^\dagger F_nF_n^\dagger A_{\mathcal L}}{z-m_n}.
$$

Here $z$ is a mass spectral variable. A single site has residue $1/3$ in each mode. A Fourier-matched detector can isolate one mode. More sharply, average over the four sign matrices $D_s$ from §3, acting on the three comparison labels. For a circulant $M$,

$$
\begin{aligned}
\langle D_s X D_s\rangle_s&=I,\\
\langle D_s(zI-M)^{-1}D_s\rangle_s
&=\frac I3\sum_n\frac1{z-m_n}.
\end{aligned}
$$

Averaging the comparisons first destroys the off-diagonal information. Averaging the response afterward retains all distinct poles. The loop product is invariant under every such sign choice. This is an explicit example of the blizzard mechanism in which loss of directional legibility can coexist with a measurable spectrum. A physical theory must specify which averaging the recorded comparison implements.

## 7. Testing the masses against the archive

Use the [2026 Particle Data Group lepton summary](https://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf), pages 1–2. The inputs in MeV are

$$
m_e=0.51099895069(16),\quad
m_\mu=105.6583755(23),\quad
m_\tau=1776.93(9).
$$

Here we compare reported masses directly. The field guide distinguishes the ideal pattern, measurements and corrected pole masses. Assigning these numbers to a microscopic operator at some running scale would require a matching calculation.

### Inverting the model

Let $(d,f,g)$ be the positive square roots in the order $(\tau,e,\mu)$ divided by their sum. The unknown $z=pq$ satisfies

$$
z^2-dz+fg=0,\qquad p=f+z,\qquad q=g+z .
$$

Thus a proposed assignment must have $d^2\ge 4fg$. The two roots give $(p,q)$ and $(1-q,1-p)$, which produce exactly the same matrix. The scale is $m_*=(\sum\sqrt{m_i}/3)^2$. At the reported central values,

| Quantity | Reconstructed value |
|---|---:|
| $d,f,g$ | 0.79314427, 0.01345015, 0.19340558 |
| $p,q$ on the high-weight branch | 0.80330097, 0.98325640 |
| $\Sigma,\Delta$ | 2.73995436, −1.33289969 |
| $m_*$ | 313.85093 MeV |
| $\mathcal K$ | 0.66666446 ± 0.00000508 |
| $r$ | 0.49999670 ± 0.00000762 |
| $\delta$ | 0.22222476 ± 0.00000626 rad |
| $\Phi$ | 0.66667429 ± 0.00001878 rad |

The errors are approximate linear propagation of independent input errors. The estimates share the same input data and are highly correlated. Three parameters were recovered from three masses. The two phase contributions in the given comparison convention are $0.71129283$ and $0.04461854$ radians. Their difference is the loop phase. No independent measurement of these two numbers is available here.

### Four discriminating tests

1. **A lone two-state comparison loses a mode.** Three vectors in $\mathbb C^2$ have Gram rank at most two. Half overlap can hold there, but one mass must vanish. Keeping the oriented operator comparison in §5 allows rank three.
2. **The ideal tetrahedron gives the cycle and misses the mass law.** Viewed about a held tetrahedral vertex, the other three directions have height $-1/3$, or $+1/3$ for the opposite convention. If both sets are precisely such orbits then $p,q\in\{1/3,2/3\}$, $r=1/9$ and $\mathcal K=11/27$. The regular frame alone cannot account for the masses.
3. **The two exact charge selectors cannot be reused unchanged.** If $u_j$ and $v_j$ are orthogonal in the same two-state frame, then $q=1-p$. This forces $d^2=4fg$. The measured values of $m_i/(4\sqrt{m_jm_k})$ for the three possible agreement labels $(\tau,e,\mu)$ are respectively $60.45725$, $0.00029483$ and $0.87659$. None equals one. In fact only the $\tau$ assignment passes the broader inequality $d^2\ge4fg$ of this model. Thus the data single out the agreement label under these assumptions, up to exchange of the other two. A viable flavor comparison needs additional structure.
4. **The ideal phase cannot be taken as an exact uncorrected fit.** Imposing $\mathcal K=2/3$ alone with the electron and muon held gives the heavy root $m_\tau=1776.96903$ MeV. Imposing also $\delta=2/9$ and calibrating with the electron gives $m_\mu=105.6594145$ MeV. The difference of about $0.0010390$ MeV is much larger than the reported muon uncertainty. The near equality of two separately quoted dimensionless numbers hides that constraint.

For comparison the simplest equal-hop correction of field guide XXXIV.10 satisfies $m_n(1+m_n/\Lambda)=m_*x_n^2$. Fixing the ideal template and fitting the electron and muon yields $\Lambda\simeq10.693$ TeV and $m_\tau\simeq1776.690$ MeV. This is a check of one restricted correction. The distinct two-hop strengths in XLII.163 give a larger fitted family. No new heavy particle is inferred here.

The field guide's one-loop elimination test (XLII.154 and .164) remains relevant. The simple Gaussian elimination tested there does not select the observed interior phase. Finite-order eigenphases are rational multiples of $2\pi$. An exact offset of $2/9$ radians cannot come from an order-three eigenvalue. The continuous Bloch parameters allow an interior phase but do not explain why it takes the measured value.

### Charge and spatial information

Keep an internal product space $\mathbb C^2_{\mathrm{charge}}\otimes\mathbb C^3_{\mathrm{comparison}}$. The ordinary charge $-P_e\otimes I$ commutes with $I\otimes M$. Distinct neutral and charged flavor operators can also be used block diagonally. A flavor comparison then leaves the categorical charge of a neutral vector intact. This construction predicts neither neutrino oscillation parameters nor a charged-lepton conversion process.

The old deletion question has a simple check. Removing one site leaves each normalized Fourier mode with squared norm $2/3$. The surviving normalized modes have pairwise overlap magnitude $1/2$ and rank two. A local record can therefore preserve the same fraction of all three while losing their complete distinguishability. This is the sense of information loss in Entries 351–353. Rotating the actual spatial triad must not rotate the particle labels with it.

## 8. How to fit the three layers together

| Layer | Proposed object | Constraint or test |
|---|---|---|
| Pre-resolve centrade structure | Four relational records and admissible ways of pairing them | Keep information about the other pairings before fixing one quotient. A spin or internal lift must actually exist where used. |
| Rendering and localization | A selected pairing, a held vertex, an orientation and comparison maps | The internal rotation moves the pairing index. A change of coordinates on one already selected leaf cannot implement the missing recoupling. |
| Boltzmannian and Aethus conditioning | Weights on the shared and conflicting records, including which comparisons survive | Distinguish the isotropic frame weights from the two biased local comparisons. Compare a change of residues with a change of poles. |

One finite variational test is to let the record ensemble score agreement and distinguishability with costs $-w_a\log r-w_d\log(1-r)$, for positive weights. The optimum in $r$ is $w_a/(w_a+w_d)$. Equal weighting gives $r=1/2$ and the Koide ratio. This postulates a balance between two kinds of records. Exchanging $p$ and $q$ preserves $r$, so the row swap does **not** force equality of the two costs. The phase remains free. If the weights depend on which pairings are jointly compatible, this cost can feed back on the choice of realization. The counting measure and those weights require derivation.

### Local versus nonlocal interference

Each overlap can be read at a particular localization. The phase which survives rephasing is the product around the triangle. Taking only one edge cannot recover it. This supplies a specific meaning for the proposed nonlocal spillover in the space of constraints. It does not require a spacelike signal. A physical spacetime holonomy would additionally require a connection, paths, a scale and a reason its phase is independent of where the particle is observed.

The strongest next test is to obtain the two responses from **independently specified** compatibility data. For example define $\alpha,\beta$ by half the log ratios of two pairs of positive completion weights, each pair evaluated at the same node under conjugate orderings. A necessary target is $|\alpha-\beta|\simeq1.33290$ with $|\alpha+\beta|\simeq2.73995$ at the given scale. Weighting both ratios by the same local factor cannot repair a wrong first value. A successful model must also explain how a change of reference preserves the measured poles or supply a measurable alternative. This makes the common and relative responses separate tests of the rotrade proposal.

### Source trail and reproducibility

* The supplied brief, Entries 141–142 and 288, gives the two factors and phase question. Entries 317–319, 345, 351–353 and 369 motivate the complementary information and discontinuous changes of fiber. Entries 420, 433, 614, 621, 641 and 678 concern charge, interference and record assignments. Entries 685–687, 691, 703, 706–709 and 728 motivate the three alternative flattenings. [Entry 767](Celestial-767.html#records) supplies the conditioning comparison.
* The supplied field guide v45.6, XIX.1–2, XXI.4, XXIV.26, XXXII.3, XXXIV.2–4, .10, .14, .21 and .23, XXXVII.12, XLII.13, .31–32, .154, .163–164 and .179. Its Fourier construction, four-record counting, one-loop phase test and finite-gap qualifications are retained.
* For the representation theory see [De Andrade, Rojas and Toppan, §5](https://arxiv.org/pdf/hep-th/0005035) on split triality and [the four doublet factors in §7](https://arxiv.org/pdf/1304.3952) for the complexified branching. For the cyclic mass convention see [Żenczykowski](https://arxiv.org/abs/1301.4143). For the geometric phase see [the three-vertex Bargmann invariant](https://arxiv.org/abs/1107.5447). Changing the orientation convention reverses a phase sign.
* Run [flavor_768.py](checks/flavor_768.py) with Python and NumPy. It enumerates all four-label permutations, constructs real split Clifford matrices, checks the two spin weight systems and internal rotation, and verifies the interference model, inversions, empirical comparisons and common rescaling. The code tests the stated algebra. The correspondence between triality, the chosen record ensemble and physical lepton species is a proposal.

