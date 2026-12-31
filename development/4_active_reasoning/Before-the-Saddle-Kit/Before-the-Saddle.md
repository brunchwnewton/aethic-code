# Before the scaffolding settles

**Mass, field propagation and short distances in active reasoning**  
Research supplement to the R1516 manuscripts · 30 December 2026

The starting question is what a classical trajectory forgets. There are at least three operations one can perform on the same action. One can find a stationary path, compare the values on two paths, or vary the geometry on which they are evaluated. They retain different information. The second question is what changes if one also retains the range of scaffolds compatible with the records.

The main mathematical results below are a three-record integral, a continuum limit of a neutral network, and a criterion for which moments of a fluctuating reference exist. Each has explicit hypotheses. For a short route through the note, read Sections 1–2 on mass, 7 and 9 on handedness, and 5–6 on ultraviolet behavior. Section 8 treats anomaly matching.

The identification of a statistical cost with a physical clock phase, an ensemble of network strengths, and a measure on weak alignments are separate proposals. The original manuscripts are unchanged.

## 1. Why mass can disappear and come back

For a structureless, freely falling massive test body, take

$$
S_m[x,g]=-mc^2\int_x d\tau .
$$

At fixed background and fixed endpoints, $\delta_x S_m=0$ is equivalent to $\delta_x\int d\tau=0$ for every constant $m>0$. The same factor survives in

$$
\Delta\phi=-\frac{mc^2}{\hbar}(\tau_1-\tau_2),\qquad
\delta_g S_m=\frac m2\int u^\mu u^\nu\,\delta g_{\mu\nu}\,d\tau
$$

for signature $(-+++)$, with $u=dx/d\tau$. The second formula compares the same worldline in two metrics. Source normalization in a gravitational action also depends on the convention for the spacetime volume coordinate. The massless limit needs its own variational formulation.

In weak, slowly varying gravity, subtract the common rest phase at fixed coordinate time. Then

$$
L=m(\dot x^2/2-\Phi),\qquad
i\hbar\partial_t\psi=\left(-\frac{\hbar^2}{2m}\nabla^2+m\Phi\right)\psi.
$$

The classical path depends on the ratio of passive gravitational to inertial mass. This equation assumes they agree. The ratios $m/\hbar$ and $\hbar/m$ remain visible to phase and spreading. With $\psi=\sqrt p\,e^{im s/\hbar}$ the real equation is

$$
\partial_t s+\tfrac12|\nabla s|^2+\Phi
=\frac{\hbar^2}{2m^2}\frac{\Delta\sqrt p}{\sqrt p}.
$$

This holds away from nodes. In a uniform field the wave packet centroid still falls with the same acceleration for every mass. In tidal fields, different packet widths can change the sampled field. Equal initial velocity and equal momentum are different experimental preparations. A closed interferometer also includes its beam splitters, supports and phase references. The proper-time term alone need not be its total signal.

**Why this matters for active reasoning.** A path observed merely as a track can be insensitive to multiplication of the action by a constant. A comparison or source retains that normalization. Classical action values, momentum and backreaction can retain it too. This pattern is already present in standard mechanics. A stronger test is whether the network determines the normalization or predicts an extra relation between observables.

### Two limits already visible in the archive

The network paper's “Two limits” takes a large number of relations to select a prevailing table. The phase comparison in Paper I uses an action in units of $\hbar$. A third operation integrates over references, as in “One half” and “How far a quantum extends”. Entries 609, 1124–1128 and the rotating-shell question motivate keeping the three operations separate. For example, a probability law over references can be broad even with a sharp reported direction.

When no common spacetime is stipulated, compare each alternative's reading of the **same experimental operation**, such as a round-trip clock ratio registered by named instruments. The alternatives need a rule matching their preparations and reports. An integral over their coordinate positions alone supplies no such rule. The following example uses common reported lifts and tests what can already be calculated with that restricted identification.

## 2. A phase comparison calculated from three records

### What is given and what is being tried

Use a reference $t\in\mathbb C^2$, $|t|<1$, and a lift $z_i\in S^3$. Define

$$
A_i(t)=\frac{|1-t^\dagger z_i|^2}{1-|t|^2},\qquad
P_i(t)=A_i(t)^{-2},\qquad dV(t)=\frac{d^4t}{(1-|t|^2)^3}.
$$

Here $P_i$ is a likelihood density relative to normalized uniform measure on lifts. In the paper on records, “What pruning leaves”, the static matter cost per record in units $c=1$ is $-(m/3)\log P_i$. This fixes a real function. It does not by itself identify an elapsed proper time, a quantum Hamiltonian or an observable phase.

Suppose three distinct directions have each been held $r$ times, with conditionally independent readings. Use $dV\prod_i P_i^r$ and normalize it. Although $dV$ alone has infinite volume, this posterior is proper for every integer $r\ge1$. Section 6 gives the threshold. Treat one reference as shared by both comparisons. Set

$$
Y=\log(A_1/A_2),\qquad V_r(q)=\left|\mathbb E_r e^{iqY}\right|.
$$

This characteristic function is well defined even if there is no physics attached to $q$. As a **trial matching to a clock**, let a differential specific action accumulated by a probe be $(2c^2T/3)Y$. This would give $q=2mc^2T/(3\hbar)$ for one probe over an exposure $T$. An overall minus sign leaves the contrast unchanged. The repeated records constrain the reference. They are not $r$ additional traversals by the probe. The time calibration, which reference fluctuations persist during a run, and why either arm would couple in precisely this way must be derived or tested.

### Exact result on a common complex circle

Suppose the three boundary points lie on the boundary of one complex geodesic, for example $z_j=(e^{2\pi i j/3},0)$ for $j=0,1,2$. Then

$$
\boxed{
V_r(q)=\left|\frac{\Gamma(r+iq)\Gamma(2r)}
{\Gamma(2r+iq)\Gamma(r)}\right|^2
=\prod_{j=r}^{2r-1}\frac{j^2}{j^2+q^2}.}
$$

For one copy of each record the centered log ratio has the symmetric Laplace density $e^{-|Y|}/2$. For integer $r$, it is distributed as a sum of independent centered Laplace variables with rates $r,\dots,2r-1$, after removing a deterministic offset. Equivalently it is a log ratio of two independent $\mathrm{Beta}(r,r)$ variables. These are representations in distribution. No microscopic random kicks were assumed.

**Proof.** Write $Z_i=(z_i,1)$ with the Hermitian form of signature $(2,1)$. Changing the representatives by $Z_i\mapsto\lambda_i Z_i$ shifts $Y$ by a constant. A common isometry preserves $dV$. We may therefore take the three points to $\infty,0,i$ in the complex line of the Siegel model. In coordinates $(U,w,1)$ use the form $|w|^2-2\operatorname{Re}U$, $U=\rho+|w|^2/2+i\tau$, $\rho>0$ and $dV=d\rho\,d\tau\,d^2w/(2\rho)^3$. The three $A_i$ are proportional to $1, |U|^2, |U-i|^2$, each divided by $2\rho$. Compare the last two. Put $K=2r$. Up to factors independent of $q$, the unnormalized transform is

$$
\int_0^\infty dh\int_{\mathbb R}d\tau\,
\frac{h^{3K-2}}{(h^2+\tau^2)^{K-iq}(h^2+(\tau-1)^2)^{K+iq}} .
$$

Indeed $h=\rho+|w|^2/2$ and integrating $0<\rho<h$ gives the displayed power. Combine the denominators with a beta parameter $s$. The prefactor depends on $q$ through $1/|\Gamma(K+iq)|^2$. Translate $\tau$, integrate it and scale $h$ by $\sqrt{s(1-s)}$. The two integrations yield a constant times $[s(1-s)]^{-K/2}$. The remaining integral is $\mathrm B(K/2-iq,K/2+iq)$. Dividing by the value at zero proves the claim. This proof works for real $q$ by absolute convergence.

### A precise way to test the mass intuition

$$
\operatorname{Var}_rY=2\sum_{j=r}^{2r-1}j^{-2}\sim\frac1r,\qquad
V_r(u\sqrt r)\longrightarrow e^{-u^2/2}.
$$

The second limit follows by expanding the log of the product, with total remainder $O(1/r)$ at fixed $u$. Thus at fixed $q$ sharp reference selection restores contrast, at fixed $r$ large $|q|$ removes it, and in between a finite trace of the spread survives. Substituting just the most likely reference would give unit contrast at every mass. At $q=1$, $V_1=1/2$, $V_2=18/25$ and $V_{10}\simeq0.948$.

This is a concrete example of the two limits failing to commute. A separately established relation between mass, exposure and record count could make the distinction empirical. A freely adjustable exposure coefficient could also hide it entirely. Ordinary classical uncertainty in a clock can give a similar loss of contrast. Coherent summation over different references would require a two-reference overlap kernel. The calculation here is the diagonal, shared-reference case.

**Important constraint.** If $T$ were literally a laboratory dwell time and the rest-energy prefactor entered unsuppressed, $q$ would be enormous even for ordinary matter waves. A successful model must identify what survives common-mode cancellation and explain existing high-contrast experiments. These formulas are tests of the proposed coupling. They do not establish a variable $\hbar$.


## 3. The cubic enters before the stationary reference is selected

The preceding answer depends on the geometry of the three records. For one reading of each, put

$$
C=\langle Z_1,Z_2\rangle\langle Z_2,Z_3\rangle\langle Z_3,Z_1\rangle,\quad
\alpha=\arg(-C),\qquad L(k)=\frac{\pi k}{\sinh\pi k},\quad L(0)=1.
$$

The same complex triple product is $\operatorname{tr}(X_1 X_2 X_3)$ for $X_i=Z_i Z_i^\dagger J$ and $J=\operatorname{diag}(1,1,-1)$. Define

$$
F_q(\alpha)=\int_{\mathbb R}\frac{dk}{2\pi}\,
L(k)L(k+q)L(k-q)\cosh(2\alpha k).
$$

Then for distinct lifts

$$
\boxed{
\mathcal Z_3=\int dV\,P_1P_2P_3=\frac{6\pi^2}{|C|^2}F_0(\alpha),\qquad
V_1(q)=\frac{F_q(\alpha)}{F_0(\alpha)|\Gamma(2+iq)|^4}.}
$$

This is an angular dependence of the *integrated* evidence and contrast. It is even in $\alpha$, so it cannot distinguish a triple from its complex conjugate. With an improper prior use the first identity as a relative weight with common normalization or a limit of broad proper priors.

**Derivation.** In the coordinates above choose canonical representatives $(1,0,0),(0,0,1),(A,a,1)$, where $\operatorname{Re}A=|a|^2/2$ and $|C|=|A|$. For $q=0$ the integral is $8\int\rho^3\,d\rho\,d\tau\,d^2w/(|U|^4|U+\bar A-\bar a w|^4)$. Compare the last two records by giving these two moduli squared powers $2-iq,2+iq$ in the denominator.

Combine the holomorphic factors with parameter $s$ and the antiholomorphic factors with parameter $t'$, using the same exponents in both. Their real parts before taking powers are positive. At $q=0$ the two prefactors are $6$ each. Integrating $\tau$ gives $40\pi$ times an inverse seventh power. Gaussian integration of $w$ by a Laplace parameter gives $\pi/6$ times $(2\rho+D)^{-6}$ with

$$
D=s(1-t')\bar A+t'(1-s)A.
$$

The radial integral gives $1/(320D^2)$. Thus the whole expression at $q=0$ becomes $6\pi^2\int_0^1\int_0^1 s(1-s)t'(1-t')D^{-2}ds\,dt'$. With the imaginary exponents it acquires a factor $|\Gamma(2+iq)|^{-4}\exp[iq(\operatorname{logit}s+\operatorname{logit}t')]$ under the integral, up to conjugation. Only the modulus is needed. For $\operatorname{Re}A>0$, the real part of each combined holomorphic denominator is bounded below by $\rho+|w-sa|^2/2+s(1-s)|a|^2/2$, and similarly for $t'$. Bounding the one with the larger last term by that bound and integrating the other gives an absolute integral bounded by a constant times $s(1-s)t'(1-t')/\max(s(1-s),t'(1-t'))^2$ after including the parameter weights.

Write $x=\operatorname{logit}s$ and $y=\operatorname{logit}t'$. The rational factor before $ds\,dt'$ becomes $|A|^{-2}f(x-y-2i\alpha)$ where $f(x)=1/[4\cosh^2(x/2)]$, up to the sign of $\alpha$. The measures give $f(x)f(y)dx\,dy$. Fourier transformation of $f$ by the beta integral gives $L$, proving both formulas. The limiting complex-circle case follows by continuity for separated records or directly from Section 2. For a uniform bound near the boundary, divide the directions into three disjoint caps and their complement as in Section 6.

### Two checks that separate the effects

Let $j=0,1,2$ and $a_j=2\pi j/3$. Compare the triples of lifts

| Lifts $z_j$ | Best reference | $\lvert\alpha\rvert$ | $\mathcal Z_3$ | $V_1(1)$ |
|---|---|---:|---:|---:|
| $(\cos a_j,\sin a_j)$ | origin | $0$ | 0.6922193 | 0.3359314 |
| $(e^{ia_j},0)$ | origin | $\pi/2$ | 0.5483114 | 0.5 |
| $(\sqrt b\,e^{ia_j},\sqrt{1-b})$, $b=\sqrt3/2$ | displaced | $\pi/2$ | 1.2997010 | 0.5 |

The first two have the same stationary reference and peak likelihood one. The reference distribution tells them apart. The first and third have the very same three pair magnitudes $3/2$. The ratio of integrated weights, third to first, is $4/(12-\pi^2)$, due entirely to the triple phase. Here $F_0(0)=3/4-\pi^2/16$ and $F_0(\pi/2)=1/4$, obtained by expanding $\sinh^{-3}$ or by integration. No new handedness follows.

After $r$ repetitions per point, put $K=2r$. Around the origin the log likelihood divided by $K$ is $-3|t|^2+\operatorname{Re}\sum(t^\dagger z_j)^2+O(|t|^3)$. For the real triangle the symmetric sum of outer products $z_j z_j^T$ is $3I/2$. For the circle it vanishes. Gaussian integration therefore gives leading weights $4\pi^2/(27K^2)$ and $\pi^2/(9K^2)$ respectively. Their ratio tends to $4/3$ even though their extensive stationary costs agree. This is a fluctuation determinant. Calling every leftover of this sort an anomaly would conflate two different effects.

## 4. How much of a field can be recovered from the counts?

### Exact for fixed strengths

Use the neutral directed tables of “Counted relations”. Strip factors constant at fixed margins. With no self links, $A_{ij}=g_{ij}e^{i\theta_{ij}}$, $g_{ij}=g_{ji}\ge0$, $\theta_{ij}=-\theta_{ji}$, define

$$
Z_{\mathbf k}(A)=\sum_{\mathrm{row}=\mathrm{col}=\mathbf k}
\prod_{i\ne j}\frac{A_{ij}^{N_{ij}}}{N_{ij}!}.
$$

The phases are trial sources. Under $\theta_{ij}\mapsto\theta_{ij}+\alpha_i-\alpha_j$, the change cancels table by table. This finite conservation law precedes the saddle. It establishes no fermion measure.

Take a triangle with $k$ ends of each sign at each vertex. Clockwise counts all equal $u$, reverse counts all equal $k-u$. Each unordered edge has exactly $k$ links. Nevertheless the circulation is variable. If $\varphi$ is the total oriented phase, then

$$
\frac{Z_{\bf k}(A)}{Z_{\bf k}(g)}
=\frac{\sum_{u=0}^k\binom ku^3 e^{i(2u-k)\varphi}}{\sum_{u=0}^k\binom ku^3}.
$$

For $k=1$ this is $\cos\varphi$ and for $k=2$ it is $(4+\cos 2\varphi)/5$. Stirling expansion about $k/2$ gives $\operatorname{Var}(2u-k)\sim k/3$. On the scale $\varphi=z/\sqrt k$ the ratio tends to $e^{-z^2/6}$. Replacing circulation by its mean first gives one. Charge conservation and a finite loop response coexist. The cosine here follows from equal orientations. It supplies neither the action nor $\hbar$.

### An exact bridge to field integrals

Let $T=\operatorname{diag}(t_i)$ contain nonnegative activities and $H=\sqrt T A\sqrt T$. With independent circular complex variables of unit variance and moments $\omega_k=\mathbb E|z|^{2k}$,

$$
\Xi_\omega=\mathbb E\,e^{z^\dagger H z}
=\sum_{\mathbf k} Z_{\mathbf k}(A)\prod_i t_i^{k_i}\omega_{k_i}.
$$

Expanding the exponential and integrating each phase enforces equal in and out counts. This identity holds coefficient by coefficient, with an actual integral where convergent. Unit phases give $\omega_k=1$. Complex Gaussians give $\omega_k=k!$ and $\Xi_{\rm G}=1/\det(I-H)$ if $I-H>0$. This is MacMahon's master theorem. Pairing each incoming end with an outgoing one supplies just those $k!$ routings. Which strengths to sum over is extra information. The original fixed-margin probabilities cannot decide among these measures.

**A finite interacting example from the reference law.** Try independent copies of the R1514 prior $(1-|t|^2)^{B-3}d^4t$ at the sites, $B>2$, and project on a unit column $u$, setting $z=\sqrt B\,u^\dagger t$. The independent copies and comparison columns are a new hypothesis. Integration over the other column gives $|z|^2/B\sim\mathrm{Beta}(1,B-1)$ and

$$
\omega_k=k!\frac{B^k}{(B)_k},\qquad
U_B(z)=-(B-2)\log(1-|z|^2/B),\quad |z|^2<B .
$$

Here $(B)_k$ is the rising factorial. Apart from normalization the finite field action is $\sum_i U_B(z_i)-z^\dagger H z$. Its small-field potential starts with $(1-2/B)|z|^2+(B-2)|z|^4/(2B^2)$. The connected local fourth moment at zero hopping is $-2/(B+1)$. A local non-Gaussian coupling follows from a reference measure, with no independent quartic coefficient.

At zero probe phase, conditioning on $k$ ends of each sign at a vertex multiplies its radial weight by $|z|^{2k}$. Therefore $|t|^2\mid k\sim\mathrm{Beta}(k+2,B-2)$. Its mean is $(k+2)/(B+k)$. Increasing background strength at fixed $k$ draws the reference inward. Increasing $k$ at fixed $B$ drives it to the rim. This is one possible link between reference distance and relations. It differs from conditioning one global reference by the likelihoods in Section 2.

Two sites of real hopping $h$ give the exact series $\Xi_B=\sum_{k\ge0}(Bh)^{2k}/(B)_k^2$. At fixed $B$ it is finite for every finite $h$. At $|h|<1$ it tends to $1/(1-h^2)$ when $B$ grows. At $h=1$ it grows as $\sqrt{\pi B}/2$ by scaling $k$ as $\sqrt B$. This is rounding a large-occupation pole. The collision test below is a different limit.


## 5. A continuum field from a definite refinement of the counts

This section uses the sphere of lifts of unit radius with $d\sigma=dV_{S^3}/(2\pi^2)$. It concerns the network chord $G(x,y)=1/|x-y|$. The projective static galaxy potential $\cos(2\chi)/\sin\chi$ plays no role in this calculation.

**Extra hypothesis.** Divide the sphere into cells of normalized volume $v_i>0$ with mesh tending to zero. Sum over all neutral strengths, including empty cells, with activity $t v_i$ per visit, $0\le t<3\pi/8$, and use the *cell average* of the link before multiplying repeated links. This is a candidate refinement law. Holding every body's mass fixed as the number of relations grows is a different problem.

For $i\ne j$ set
$$
H_{ij}=\frac{t}{\sqrt{v_i v_j}}\int_{V_i\times V_j}G(x,y)\,d\sigma_x d\sigma_y,\qquad H_{ii}=0 .
$$

**Claim.** Even the unweighted choice $\omega_k=1$, the normalized reference measures of Section 4, and the Gaussian routing choice have the same limit for this partition sum,

$$
\boxed{\Xi\longrightarrow\det{}_2(I-tG)^{-1}.}
$$

The subscript 2 means the one-link trace is removed. The microscopic count excludes exactly that link.

**Proof.** Near the diagonal $G\sim1/\chi$. Direct integration gives $\int G(x,y)^2d\sigma_y=1$. The radial Green equation is $(-\Delta+3/4)G=4\pi\delta_{dV}$, using $\Delta$ nonpositive and volume before normalization. Therefore the integral operator on $d\sigma$ has eigenvalues and multiplicities

$$
g_n=\frac{2}{\pi(n^2-1/4)},\qquad n=1,2,\ldots,\qquad d_n=n^2 .
$$

The matrices converge in Hilbert–Schmidt norm to $tG$ by cell averaging and omission of a shrinking diagonal neighborhood. Since the entries are nonnegative, deleting the diagonal gives $\|H\|\le R=8t/(3\pi)<1$ by comparison with the positive compression, bounding absolute quadratic forms. For Gaussian weights the convergent log determinant is

$$
\log\Xi_{\rm G}=\sum_{l\ge2}\frac{\operatorname{Tr}H^l}{l}
\longrightarrow\sum_{n\ge1}n^2[-\log(1-tg_n)-tg_n].
$$

The bound $\|H\|_{\rm HS}^2 R^{l-2}$ controls the trace sum. To prove the same answer without Gaussian routing, write $C_H=(I-H)^{-1}$ and $d_i=(C_H)_{ii}-1$. Under the positive Gaussian routing weights the generating function of visits to cell $i$ is $[1-d_i(s-1)]^{-1}$, by varying its activity and using determinant linearity in a single row. Hence $\mathbb E[k_i(k_i-1)]=2d_i^2$. The other weights have $\omega_0=\omega_1=1$, $0\le\omega_k/k!\le1$. The relative difference is at most the probability of a repeated visit anywhere. Thus

$$
0\le1-\frac{\Xi_\omega}{\Xi_{\rm G}}\le
\sum_i d_i^2\le\frac{t^4}{(1-R)^2}\max_i v_i .
$$

Indeed $d_i=[H^2(I-H)^{-1}]_{ii}\le(H^2)_{ii}/(1-R)$ and Jensen's inequality gives $(H^2)_{ii}\le t^2v_i$. This proves the claim. The result has a price. The local interaction of the preceding section disappears in this dilute continuum limit. Retaining interactions will require a justified scaling or a different observation.

### Propagation and its contact term

With two exposed ends the sum of chains is
$$
G_t=G(I-tG)^{-1}=\frac2\pi
\left(-\Delta+\frac34-\frac{2t}{\pi}\right)^{-1}.
$$

One can also establish the Gaussian limit for smooth external probes. Insert $\exp(J^\dagger z+z^\dagger J)$ with $J_i=\int_{V_i}J(x)d\sigma/\sqrt{v_i}$ for a bounded test function. After dividing by the zero-source sum the limit is $\exp\langle J,(I-tG)^{-1}J\rangle$. The covariance of the summed site variable is $I+tG_t$. The identity term is a local contact. The propagating excess divided by $t$ is $G_t$.

To see that the same comparison bound applies, dominate the absolute difference in the expansions by replacing $J_i$ with $|J_i|$. The Gaussian has mean $\mu=C_H|J|$ in this comparison. Size biasing the Gaussian radial integrals gives
$$
\mathbb E k_i(k_i-1)=2d_i^2+4d_i|\mu_i|^2+|\mu_i|^4.
$$
This follows by averaging $|z_i|^4-4|z_i|^2+2$. Since $\mu=|J|+H\mu$, its components obey $|\mu_i|\le\sqrt{v_i}(\|J\|_\infty+t\|J\|_2/(1-R))$. The repeated-visit bound again vanishes, and the dominating Gaussian integral stays bounded. This derives a static scalar generating functional. Reflection positivity in time, a choice of vacuum, fermion statistics and a causal interacting theory are further requirements.

### A connection to the paper's equal-time quantum field

At unit radius write $C_4$ for the conformal scalar's equal-time covariance with operator eigenvalue $1/(2n)$. Its pointwise kernel on $d\sigma$ is $G(x,y)^2/2$, equivalently $G^2/(4\pi^2)$ on physical volume. The spectrum gives another exact identity, now with **operator** multiplication,

$$
\boxed{(2C_4)^2=\frac{\pi}{2}G(I+\pi G/8)^{-1}.}
$$

Indeed both sides have eigenvalue $1/n^2$. Thus squaring the chord pointwise and then composing that result twice has a representation by a signed chain sum of the original chord. The required activity is $-\pi/8$, within the convergence disk but outside the positive-count interpretation. A way of obtaining its sign from the composition of records would be particularly informative. This identity alone does not select the four-dimensional dynamics.

**An immediate ultraviolet control.** The one-link omission suffices for $G$ since $\sum n^2g_n^2=1$. Applied to $C_4$ the same test gives $\sum_{n\le L}n^2/(2n)^2=L/4$. The three-link trace diverges logarithmically as well. This is a test of the equal-time loop prescription, separate from a covariant spacetime loop calculation. If instead of averaging links first one integrates point positions *after* multiplying links, even two sites with two visits each give $\int_0^\epsilon r^2 r^{-4}\,dr=\infty$ at separation $r$. The finite-$B$ field bound does not fix it. Both the rule for refining space and the observable matter.


## 6. When a selected geometry has divergent fluctuations

Use the likelihood of Section 2 and prior $(1-|t|^2)^B dV$. For $B=0$ this is invariant volume. Take $N$ sharp records, grouping identical directions with multiplicities $m_i$ summing to $N$ and set $m=\max m_i$. Write $\delta=1-|t|^2$ and
$$
\Delta_*=B+2N-4m .
$$
Near the boundary the radial posterior is bounded above and below by positive constants times $\delta^{\Delta_*-1}d\delta$. For no records the corresponding exponent parameter is $B-2$.

**Proof.** In a cap around direction $i$, the other likelihoods are of order $\delta^2$ each. The angular integral of $P_i^{m_i}$ there is of order $\delta^{2-2m_i}$. To check it rotate the direction to $(1,0)$ and use angular coordinates $z=(\sqrt{1-|u|^2}e^{i\tau},u)$. Up to fixed constants the denominator in $P_i$ is $[(\delta+|u|^2)^2+\tau^2]^2$. Scale $u$ by $\sqrt\delta$ and $\tau$ by $\delta$. The cap volume element contributes $\delta^2$ and the scaled power is integrable. The largest multiplicity dominates. Multiplying by the invariant radial element gives the result.

Consequently a conditional quantity of order $\delta^{-p}$ has finite mean exactly for $\Delta_*>p$. At equality the divergence is logarithmic. The sharp reports use a likelihood density. Finite report windows with overlapping positive tails can erase the improved exponent, since their likelihoods can have a nonzero common boundary limit.

### How this tests the earlier tidal trace

Take the proposed unit source profile $P_t$ on the sphere. Its integral is one. Squaring and angular integration give

$$
\|P_t\|_2^2=\frac{1+2x+x^2/3}{(1-x)^2},\qquad x=|t|^2 .
$$

One proof expands the holomorphic fourth power in the first coordinate and uses $\int|z_1|^{2j}d\sigma=1/(j+1)$. Positive evenization $P_t^+=(P_t(z)+P_t(-z))/2$ reduces the squared norm by at most a factor of two. Subtracting the constant does not change its leading order.

The R1516 pressure-supported weak calculation, on the smooth projective leaf about the empty round solution, gives for one real conformal scalar

$$
\mathcal A^{(2)}
=\frac{2\hbar G_N^2}{45}\sum_{j=2,4,\dots}
\frac{j(j+2)}{j(j+2)-3}\,\|\rho_j\|_{L^2(dV_h)}^2 .
$$

This follows from $\mathcal A=(2\hbar G_N^2/45)\int\rho\,\Delta_h N_{\rm lapse}/(4\pi G_N)\,dV_h$ in that static system, and $(\Delta_h+3/\ell^2)\Phi=4\pi G_N\rho$ to first order. The multiplier lies between $1$ and $8/5$. For a weak density perturbation proportional to $P_t^+-1$ the **mean quadratic coefficient** is therefore finite iff $\Delta_*>2$. The coefficient is nonnegative and it senses spatial variations even if the mean profile is uniform. For any distribution with finite second moment the mean quadratic response equals the response of the mean plus the same positive quadratic form on deviations, averaged over the distribution.

The perturbation series need not be uniform at the boundary. This calculation tests differentiating before integrating. It does not prove divergence of a nonlinear solution at finite source amplitude. The smooth connected pressureless static equations of the previous review force uniform density. That special case cannot support this example.

More generally $\|P_t^+\|_{H^s}^2$ has order $\delta^{-2-2s}$ for nonnegative integer $s$. Each derivative costs at most $O(\delta^{-1})$ times the profile in local bounds. A matching lower bound follows from the orthonormal holomorphic harmonics $\sqrt{j+1}\,z_1^j$ at even $j$. Their squared projection amplitudes are $(j+1)x^j$ by the reproducing property, so the Sobolev sum already grows as claimed.

| Sharp records with $B=0$ | $\Delta_*$ | Normalizable | Mean quadratic trace | Mean squared first gradient |
|---|---:|---|---|---|
| Three distinct | 2 | yes | log divergence | divergent |
| Four distinct | 4 | yes | finite | log divergence |
| Five distinct | 6 | yes | finite | finite |
| Four with one pair repeated | 0 | no | undefined | undefined |

A unique most likely reference and control of its ultraviolet moments are different requirements. In particular the exactly soluble three-record interference example sits at the tidal threshold. Averaging over all reports with their physical probabilities must recover the corresponding prior expectation wherever such a normalized experiment exists. Selecting a favorable record pattern cannot serve as a universal regulator.

## 7. Can the geometry itself give handedness?

A useful strategy is to **remove the assumption assigning the spacetime hands** and see how much consistency restores. The following calculation strengthens the previous one-family check. It uses the ordinary four-dimensional chiral anomaly law and the proposed internal representation. It does not derive the fermion measure from the neutral network.

### First isolate the internal rotations

On $\Lambda^\bullet\mathbb C^2$ the four labels are $1,r,c,r\wedge c$. The radius symbol $r$ here is a column label, unrelated to repetition count or radial distance. The two raising operators are

$$
L_+=a_r^\dagger a_c,\quad R_+=a_c a_r,\quad
L_3=(n_r-n_c)/2,\quad R_3=(1-n_r-n_c)/2 .
$$

One triple acts on the odd pair $r,c$. The other acts on the even pair $1,r\wedge c$. Write $X=(B_{\rm baryon}-L_{\rm lepton})/2$, with values $-1/2$ for leptons and $1/6$ for each quark color. Both triples commute with $X$. The electromagnetic generator is $Q=L_3+R_3+X$. The unitary toggle $a_r+a_r^\dagger$ exchanges the triples while preserving $Q$. These are internal statements. A mirror copy is available whenever the construction treats the two choices equally.

An intrinsic geometric option already exists. If transport preserves the complex two-plane structure and acts by its exterior action, it preserves degree. Only the odd-pair charged generators survive. In the enlarged algebra the stabilizer of the **empty neutral line** is $\mathfrak{su}(2)_{\rm odd}\oplus\mathfrak u(1)_{R_3}\oplus\mathfrak u(1)_X$ before color. Its vector stabilizer combines the last two as $R_3+X$. The mirror construction uses the other neutral line. Holding a general superposition with both neutral components nonzero leaves no full weak triple in the line stabilizer. Indeed each raising or lowering generator sends one of its components into a distinct charged slot. Thus retaining a non-Abelian weak group singles out the two pure choices in this model.

### A joint solution for the neutral generator and relative chirality

Take just the occupied **15 Weyl components** after omitting the empty lepton slot. Assume one Weyl multiplet for each row below, three quark colors all in the same fundamental convention, independent weak and color actions commuting with Lorentz transformations, and no extra sector canceling anomalies. The entries are physical field charges, before conjugating right fields for the anomaly sum. Use the odd weak triple and try any commuting nonzero neutral direction $H=aR_3+bX$ in the indicated algebra. The words “doublet” and “singlet” have no spacetime hand assigned yet.

| Multiplet | Dimension | $H$ | Chirality sign |
|---|---:|---:|---:|
| Quark doublet | 6 | $b/6$ | $s_Q$ |
| Upper quark singlet | 3 | $b/6+a/2$ | $s_u$ |
| Lower quark singlet | 3 | $b/6-a/2$ | $s_d$ |
| Lepton doublet | 2 | $-b/2$ | $s_\ell$ |
| Charged lepton singlet | 1 | $-(a+b)/2$ | $s_e$ |

Write $s=+1$ for left and $-1$ for right. Local consistency does the following.

1. The color cubic gives $2s_Q+s_u+s_d=0$, forcing $s_u=s_d=-s_Q$.
2. The mixed weak-square–$H$ condition gives $b(s_Q-s_\ell)=0$. If $b=0$, the mixed gravitational trace forces $a=0$, excluded. Hence $s_Q=s_\ell=s$.
3. The mixed gravitational trace reduces to $-sb-s_e(a+b)/2=0$. For $s_e=-s$ it gives $a=b$. For $s_e=s$ it gives $a=-3b$.
4. On the second branch the cubic trace is $-6sb^3$, which is impossible for nonzero $b$. On the first branch it vanishes. The mixed color-square trace vanishes and the four weak doublets pass the usual mod-two test on spin spacetime.

Thus, up to normalization and simultaneous reversal,

$$
\boxed{H\propto R_3+X,\qquad
(s_Q,s_u,s_d,s_\ell,s_e)=\pm(1,-1,-1,1,-1).}
$$

Even fixing $H=Y=R_3+X$ first, the single cubic equation
$$
36\operatorname{Tr}_{L-R}Y^3=s_Q+32s_u-4s_d-9s_\ell-36s_e=0
$$
has precisely those two sign solutions among 32. The companion code checks both versions. This result is closely related to familiar anomaly-based charge reconstruction. The specific use here is a converse test of the exterior assignment. The odd-degree versus even-degree correlation with spacetime chirality no longer needs five independent decisions in this minimal spectrum.

**What this leaves open.** This does not prove that the independent fields are exactly these 15 or that the odd weak action is the surviving one. Singular choices, extra multiplets, anomaly matching terms, or several families allowed to cancel together change the inference. A neutral singlet with $Y=0$ has undetermined handedness under this test. Allowing all multiplets and their independent mirrors gives a vectorlike alternative. Also, the simultaneous reversal may be a convention until compared to some physically identified orientation. Parity violation is the existence of a one-sided current relative to spacetime chirality. Merely relabeling the two sides does not restore a missing mirror current.

A particularly economical next axiom to test is that the admissible connection preserves the complex structure already needed for the rendering. Its commutant keeps the degree-preserving weak action. One must show this for the actual comparisons between references, including their holonomy, and account for any dynamics outside the commutant. A pointwise choice of complex coordinates is insufficient.


### The geometric step can be taken on the reference space itself

There is a stronger answer for one specified arena. Let $\mathcal B$ be the negative complex lines of $\mathbb C^{2,1}$, let $p$ be the line and let $E_0=p^\perp$. Write $E=\operatorname{Hom}_{\mathbb C}(p,E_0)$ for the intrinsic lift two-plane, canonically the complex tangent bundle of $\mathcal B$. A phase-fixed convention can use $E_0$ instead. The two central actions differ, so it is important to specify which is used.

**Uniqueness.** Each bundle has exactly one $SU(2,1)$-invariant linear connection, even among real-linear connections on its underlying four real dimensions. Orthogonal projection of the flat ambient derivative to $p$ and $p^\perp$ constructs such a connection, with the induced connection on the homomorphisms. To see uniqueness, the difference of two linear connections at the reference is a real-linear map

$$
T_p\mathcal B\longrightarrow\operatorname{End}_{\mathbb R}(E_p).
$$

At the base line the group element $\operatorname{diag}(-1,-1,1)$ negates every tangent and acts as $-I$ on the fiber. It leaves every endomorphism fixed by conjugation. An equivariant difference must be its own negative. Transitivity finishes the proof. The argument also excludes an added invariant one-form in the even internal rotation algebra acting on the exterior module, since this algebra commutes with exterior parity. It places no such restriction on a new independent field, a connection with additional record tensors as arguments, or a general map mixing the two parities.

**Actual rotations.** For tangent columns $u,v\in\mathbb C^2$, the commutator of the two off-diagonal infinitesimal boosts has diagonal blocks $K=uv^\dagger-vu^\dagger$ and $-\operatorname{tr}K$. The induced curvature on $E$ is, up to overall sign, $K+\operatorname{tr}K\,I$. The four pairs
$$
(e_1,ie_1),\quad(e_2,ie_2),\quad(e_1,e_2),\quad(e_1,ie_2)
$$
span $\mathfrak u(2)$ under this formula. The canonical connection is complex-linear and its local holonomy has the full $\mathfrak u(2)$ algebra. Exterior transport contains $a_r^\dagger a_c$ and its adjoint. It cannot contain $a_r^\dagger a_c^\dagger$ or $a_c a_r$. The charged mirror current is absent at this stage for a geometric reason valid along whole paths. The argument does not require averaging it to zero.

**Even the central normalization fits.** In the determinant-one convention, an isotropy element has blocks $(U,t_0)$ with $\det U\,t_0=1$. The tangent doublet transforms by $U/t_0$, so $\det E=p^{-3}$ as a line character. Normalize the weak-center action on $E$ to $-1/2$ per occupied component. Then the charge of $p$ is $+1/3$. On $\Lambda^{N_E} E\otimes p^k$ the eigenvalue is $k/3-N_E/2$, exactly $R_3+X$ in the adopted slots. The geometric action and the anomaly calculation arrive at the same hypercharge from different inputs. The assumed color factor, level $k=2$ and fermion content remain critical.

This is the cleanest answer here to the Einstein–Hilbert analogy. The canonical connection is fixed **given the reference manifold, equivariance and carrier**. Identifying it with transport in the real weak interaction remains a dynamical hypothesis. A single map $p(x)$ pulls the curvature back as $F_{\mu\nu}=F_{\mathcal B}(\partial_\mu p,\partial_\nu p)$. Around a constant map this starts at second order in the perturbation, so $\operatorname{tr}F^2$ starts at fourth order. A free transverse gauge wave needs a quadratic action. Nonzero holonomy proves access to all generators, and still leaves this very concrete propagation problem. Testing a fluctuating collection of comparisons rather than a single smooth reference is warranted.

## 8. Which anomalies can “open up”?

The usual gauge variations must cancel for a valid gauged description, including contributions from modes removed from the low-energy theory. A finite classical symmetry alone does not prove the regulated chiral measure exists. An anomalous global current can change, and the response to changing scale can remain nonzero. The curvature trace in Section 6 is one example of the latter. A nonzero connected fluctuation by itself is neither of these anomalies.

### Neutral anomaly matching with an existing phase

In the full 16-slot assignment with the conventional relative signs, restore a right-handed neutral singlet. For $H=aR_3+bX$ both the linear and cubic chiral traces vanish. Omitting it leaves $(a-b)/2$ and $[(a-b)/2]^3$. Thus $Y$ is unaffected while $Y_o=R_3-X$ has traces $1,1$. The right comparison doublet's upper component also has $Y=0,Y_o=1$.

In a patch where this component is nonzero write it as $v\sqrt{y/2}\,e^{i\vartheta}$. In a neutral Abelian truncation normalize the corresponding connection $B_o$ so $\delta B_o=d\alpha$ and $\delta\vartheta=\alpha$. With $f_o=dB_o/(2\pi)$ the missing neutral contribution to the light-sector anomaly polynomial, taking the left contribution positive, is

$$
I_6^{\rm light}=\frac{f_o^3}{6}-\frac{f_o p_1(T)}{24}.
$$

Use a consistent descent scheme putting the mixed variation in the gauge current, with $\delta\Gamma_{\rm light}=\int\alpha(f_o\wedge f_o/6-p_1/24)$ in phase units. Then the local term
$$
\Gamma_{\rm match}=-\int\vartheta\left(\frac{f_o\wedge f_o}{6}-\frac{p_1(T)}{24}\right)
$$
has the required opposite variation. The same phase admits the gauge-invariant kinetic combination $v^2 y(d\vartheta-B_o)^2/2$. The matching coefficient here is fixed by the trace, while the stiffness is not. The formula is a local target for a heavy-fermion determinant. Counting both that determinant and its matching term would double count. Global patching, defects, the full non-Abelian theory and large gauge transformations need their own checks. A phase cannot be used at a zero of its order parameter.

### What changes before a hand is selected?

Use the determinant model in *Electroweak-Comparisons*, Section 5. Let $y$ be the right share of a fixed squared norm of two complex bosonic doublets. With $n$ identical independent sets of returns sharing that alignment, define $u=y(1-y)$, $c_j=a_j^2(1-\eta^2)/(1-a_j)$, $0\le a_j<1$, where $\eta$ measures overlap of the two returns. The determinant gives a factor $\prod_j(1+c_j u)^{-n}$. A **trial uniform measure** on the pair's $S^7$ supplies $6u\,dy$. Equivalently two quaternions forming a pair of total norm one map to $(2q_L\bar q_R,2y-1)\in S^4$ under the quaternionic Hopf map. The transverse squared length is $4u$. Neither the group of the two weak triples nor exchange alone specifies this prior.

The density in $y$ is proportional to $u\prod_j(1+c_j u)^{-n}$. Its log derivative with respect to $\log u$ is $1-n\sum_j c_j u/(1+c_j u)$. There is one central maximum until
$$
n\sum_j\frac{c_j}{4+c_j}>1.
$$
Beyond that threshold two mirror maxima appear. For $a=1/2,\eta=0$ the threshold is $n>9$. At $n=101$ they lie at $0.020417$ and $0.979583$. At large $n$ the minority fraction times $n\sum c_j$ tends to a gamma law of shape two and unit rate if some $c_j>0$. The unconditional mean of $y$ stays $1/2$. These modes depend on the measure and the physical variable whose distribution is reported. This finite system exhibits no compulsory symmetry breaking.

For a test of what comes back, consider a conventional gauge-invariant Majorana operator built from two copies of $h_R^\dagger L_R$ with coefficient $g_M/(2M)$ plus its conjugate. In the aligned frame its mass is $m_* y$, $m_*=|g_M|v^2/(2M)$, with phase $-2\vartheta$. Assume the same labeled probe can be compared across these slowly varying sectors. The average of the scalar denominator at Euclidean momentum squared $s$ is
$$
D(s)=\int_0^1 \frac{P_n(y)\,dy}{s+m_*^2 y^2}.
$$
If $P_n(y)\sim C_n y$ near zero, then $D(s)\sim C_n\log(m_*^2/s)/(2m_*^2)$ as $s\downarrow0$. Each fixed positive $y$ instead has finite $D(0)$. A sector described as heavy near one alignment cannot be removed uniformly over all alternatives. Restricting to a branch bounded away from zero removes this example of reopening. This threshold effect produces no new massless pole and gives no permission for an uncanceled gauge anomaly. In the ultraviolet $sD(s)\to1$ by dominated convergence. Mixing masses has not improved the leading propagator power.


## 9. Beyond one reference · a local construction that passes the propagation test

Section 7 has a specific obstruction for one constant reference. Can several comparisons give a kinetic term at quadratic order without losing the internal handedness result? There is a constructive answer **if a shared frame comparison is supplied**.

Let
$$
B(u)=\begin{pmatrix}0&u\\u^\dagger&0\end{pmatrix},\qquad
\mathcal R(M)=M_{11}^{(2\times2)}-M_{33}I_2 .
$$
Here $M_{11}^{(2\times2)}$ means the entire top left block. A local adapted frame $g(x)\in SU(2,1)$ gives $A_g=\mathcal R(g^{-1}dg)$ in the tangent doublet. Use anti-Hermitian potentials. Suppose several frames have physical comparisons identifying their doublets with a common one. In the resulting common gauge set $A=\sum w_a A_{g_a}$ with constant positive $w_a$ summing to one. The inhomogeneous term under a shared gauge transformation has the correct coefficient. Independent gauge changes require transforming the comparison maps too. Without these maps one cannot simply average unrelated connections. This construction does not derive the maps, their weights or their energetic cost.

### Six frames give the entire infinitesimal space

Use dimensionless coordinates $x^\mu$ on a four-dimensional patch. Let $g_a=\exp(s_a B(b_a))\exp(B(\xi_a))$ with small independent two-component columns $\xi_a(x)$. At zero perturbation, $A_{g_a}=0$ since the background derivative is off diagonal. Its first variation is
$$
\delta A_{g_a}=\mathcal R([B(b_a),B(\xi_a)])\,ds_a .
$$
The derivative $dB(\xi_a)$ is off diagonal and contributes nothing at this order. For one nonzero $b$ this map from $\xi$ has real rank three. Its kernel is the real span of $b$. Choose

$$
\begin{aligned}
(b_1,\ldots,b_6)&=(e_1,e_2,e_1+e_2,e_1+ie_2,e_1-e_2,e_1-ie_2),\\
(s_1,\ldots,s_6)&=(x^1,x^2,x^3,x^4,\sum_\mu x^\mu,\sum_\mu\mu x^\mu).
\end{aligned}
$$

The ranks after successive additions are $3,6,9,12,15,16$. The reproducibility script gives an exact minor of magnitude $62208$ before the common weight $1/6$. Its perturbation convention reverses every commutator, which leaves these ranks and the determinant of the 16-column minor unchanged. Rank three per frame also proves minimality **within this rank-one, frame-fixed ansatz for pointwise potentials**. It is no lower bound after removing gauge freedom or allowing different backgrounds.

There is a useful analytic proof. Undo the invertible trace map $K\mapsto K+\operatorname{tr}K\,I$. Under the real trace pairing the normal to the image for $b$ is $iP_{b^\perp}$. Call the six normals $N_i$. The first four form a basis, with $N_5=N_1+N_2-N_3$ and $N_6=N_1+N_2-N_4$. A covector annihilating the first four images has components $c_\mu N_\mu$. Annihilating the fifth requires $\sum c_\mu N_\mu\parallel N_5$, giving $c_4=0$. The sixth requires $\sum\mu c_\mu N_\mu\parallel N_6$, giving $c_3=0$. The fifth then forces $c_1=c_2=0$.

Since the linear map has a constant right inverse, **any smooth small target one-form** can be produced at first order. A cost proportional to $\int\operatorname{tr}(F^\dagger F)$ in Euclidean signature now has the full quadratic curl term. For example the closed-square expansion in *Active-Fields*, Section 7, supplies such a cost under its assumptions on transport and loops. The representation still permits no pair-creation generator. This is a test of possible kinetic terms on a rendered patch. It does not count physical polarizations or eliminate any extra modes in the scaffolding.

### An exact finite construction using sixteen frames

For four pairs $(b,v)$ choose $(e_1,ie_1),(e_2,ie_2),(e_1,e_2),(e_1,ie_2)$. Define $K_{bv}=\mathcal R([B(b),B(v)])$ and $d=2,2,1,1$ respectively. They form a real basis of $\mathfrak u(2)$. With
$$
g=\exp(x^\mu B(b))\exp(f(x)B(v))
$$
one obtains exactly
$$
A_g=K_{bv}\frac{\sinh(df)}{d}\,dx^\mu .
$$

Indeed the term $B(v)df$ is off diagonal. The first commutator in $\exp(-fB(v))B(b)\exp(fB(v))$ is diagonal. Each further pair of commutators multiplies that block by $d^2$, as direct multiplication gives. This yields the hyperbolic sine. For each of the four coordinates and four basis elements choose $f=\operatorname{arsinh}(16d\,a_{\mu,bv})/d$. The equally weighted mean is exactly $\sum a_{\mu,bv}K_{bv}\,dx^\mu$ on the patch. The number sixteen here counts coefficients of a connection. It gives no count of fermion species.

The construction strengthens local representability. It does not force any particular potential in nature. A field equation requires varying the comparisons, and a quantum theory requires a law for their measure. The six-frame construction shows why a spatially varying arrangement can support small gauge perturbations even when the mean gauge potential vanishes. The sixteen-frame construction exhibits the nonlinear freedom explicitly.

### Is the full-rank example stationary under anything natural?

A limited affirmative check is possible. On a bounded Euclidean patch with fixed boundary values let $p_a(x)$ be the negative line of $g_a(x)$ and try the sum of ordinary Dirichlet energies for the complex hyperbolic metric plus a positive common curvature cost,

$$
S_{\rm test}=\frac{\kappa}{2}\sum_a\int |dp_a|^2
+\frac{1}{2g^2}\int |F_A|^2,\qquad \kappa>0 .
$$

At zero perturbation each reference travels along a target geodesic as a function of the linear, hence harmonic, coordinate $s_a$. Its tension field is $\dot p_a\Delta s_a+(\nabla_{\dot p_a}\dot p_a)|ds_a|^2=0$. The common curvature is zero. For perturbations vanishing at the boundary the first part has second variation
$$
\kappa\sum_a\int\left(|\nabla\xi_a|^2-
\sum_\mu\langle R(\xi_a,\partial_\mu p_a)\partial_\mu p_a,\xi_a\rangle\right)\ge0
$$
by nonpositive sectional curvature of complex hyperbolic space. The curvature term contributes a nonnegative squared curl. So there are boundary-supported stationary examples with the required rank. This is a trial Euclidean action. Its gradient energy carries stress, and it modifies the spectrum beyond the pure curl term. With the boundary released a constant map costs less. One cannot conclude that a closed leaf spontaneously chooses the varying configuration.

There is a useful opposite test. On a connected closed Riemannian domain any smooth harmonic map to this unquotiented complex hyperbolic ball is constant. Composing with half the squared distance to a fixed target point gives a function with Laplacian at least $|dp|^2$ by convexity of squared distance on a simply connected complete nonpositively curved target. Integrating proves the claim. Thus at zero common curvature the simple positive gradient action **cannot** select this background on its own on a closed leaf. The real records, twisting of the comparison bundle, or time dependence would have to do work. This is a reason to test the actual scaffold action rather than presupposing the needed gradients.

## 10. What to try next

1. **Remove a free assumption from the handedness argument.** Derive which internal carrier an admissible comparison actually transports. If all compatible transports descend from the canonical tangent connection and its exterior action, degree mixing is excluded along every path. Check whether independent alignment fields or changes of rendering reintroduce a charged mirror current. Then construct the chiral kinetic measure on the same histories and verify the Ward identities, including the global weak sign. The anomaly trace by itself does not supply that measure.
2. **Test stationarity under the actual records.** Use the actual scaffold cost with reference identifications included and look for a stable background with zero average connection and full variation rank. The rank proof used specified gradients. A cost that forces all references to be constant would remove this mechanism. Project the quadratic action onto the kernel of the variation as well as onto the connection. Extra cheap modes or negative modes must be understood.
3. **Decide how mass probes a reference.** Compute the full clock and apparatus action for the same endpoints in two renderings. A useful quantity is the difference between the two specific actions after subtracting common phases. If the result is proportional to the logarithmic ratio in Section 2, its scale is then fixed. If it vanishes, the three-record integral still describes evidence, with no corresponding loss of matter-wave contrast.
4. **Run a gravitational short-distance test that holds the observable fixed.** Compare two refinements of the same jointly defined source, clock and probe. Test the connected stress two-point function, its conservation including contacts, and its variation under a change of the metric on the gravity quotient. Determine which divergent coefficients are fixed by the network and which demand new gravitational couplings. A finite partition sum at one smoothing scale is insufficient.

In $\hbar=c=1$ units $G_NE^2=(G_N/\ell^2)(E\ell)^2$. Writing the prefactor in leaf units cannot stop arbitrarily large mode number. Four-dimensional Einstein gravity is useful as an effective quantum theory and has a genuine pure-gravity two-loop divergence in its usual perturbation expansion. Choosing an emergent geometry can change which variables are integrated. It does not dispose of matter stress singularities or automatically ensure finite correlators of the replacement variables. The tests here delimit what the network can establish at present.

## Reading and reproduction

The primary local inputs are the R1516 archive's *Counted relations*, *Two limits*, Paper I's amplitude and reference likelihood, Paper II's *Three names*, and *Unitarity in Response to Records*, “What pruning leaves”. The earlier research notes used are *Active-Space-R1514*, *Active-Fields*, *Electroweak-Comparisons*, *Anomalies-and-Three-Records*, *Gravity-Before-the-Mean* and *R1516-Review*. The derivations in this supplement are independent proposed continuations. No priority claim is made.

Useful background sources for separating conventional results from the active-space hypotheses follow.

- [Neutron gravitational interference experiments](https://doi.org/10.1088/1367-2630/14/5/055010) give context for the mass and equivalence-principle distinction.
- [The negative-line model of complex hyperbolic space, Section 2.1](https://arxiv.org/pdf/1401.0308#page=7) gives geometric background on the manifold of references.
- [Etingof and Pak on MacMahon's master theorem](https://www.math.ucla.edu/~pak/papers/et6.pdf) give the determinant identity underlying the fixed-margin comparison.
- [Baez and Huerta on unified representations](https://arxiv.org/abs/0904.1556) and [Hypercharge Quantisation and Fermat's Last Theorem](https://arxiv.org/abs/1907.00514) give context for the exterior algebra and anomaly-based charge constraints.
- [Bilal's lectures on anomalies](https://arxiv.org/abs/0802.0634) and [D'Hoker and Farhi on removing a heavy fermion](https://www.sciencedirect.com/science/article/pii/0550321384905868) cover anomaly descent and effects left in a low-energy action.
- [Vassilevich's heat-kernel review](https://arxiv.org/abs/hep-th/0306138), [Donoghue on gravity as an effective theory](https://arxiv.org/abs/gr-qc/9405057) and [Goroff and Sagnotti on the two-loop divergence](https://www.sciencedirect.com/science/article/pii/0370269385914704) describe the distinct short-distance questions.

Run `python Before-the-Saddle-checks.py` in an environment with NumPy, SciPy and SymPy. The kit includes a captured output. The script checks selected integral forms, finite examples, spectra, signs, matrix ranks and explicit connections. Multiple numerical checks of one formula are counted separately. It does not prove all limiting arguments, fit observational data, or implement a quantum gravity theory.

