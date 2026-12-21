# Why a whole agreeing superposition gets one weight

*Active space · Research note · 21 December 2026*  
*Companion to Active-Space-Room-Closure.md*

**Question.** Given a sum over pairs of paths, why should its value be the relative Aethic weight of an agreeing class? Does a second stochastic process have to act on the paths?

**Short answer.** In a finite model there is a direct route. A closed comparison contributes a signed term to the area carried by a whole class. The area adds under exclusive record refinement and composes under successive scalar comparisons. If refinements of the same measured event must agree in weight, a small family of reversible comparisons forces the area law. No random selection of a path, pair, phase or room coordinate is needed in this argument. The connection between the resulting valuation and the outcomes experienced in centric unfolding remains a physical commitment.

## 1. Exactly what bears the weight?

Fix an Aethic reference state $A$ and a particular record arrangement. An elementary agreeing class $T_x$ includes both end nodes. Even the destination $x$ is part of its specification. At a node of finite extent, $x$ includes whatever fine outcome data matter to this experiment. All intervening routes in $T_x$ have to respect the two records, including any recorded directions. No admissible record in that arrangement separates them.

The prior blank has several possible resolutions. If two labels identify the same measured alternative in the validity quotient, count that alternative once. If independent physical records distinguish two fine alternatives that the displayed readout groups together, sum their weights. A current blank, an earlier choice of instrument, and a later stated outcome are different indices.

| What is being compared? | Operation |
|---|---|
| Two paths in one agreeing class | A signed comparison, which can be negative |
| All compatible path pairs in one class | One nonnegative number for the whole class |
| Distinct exclusive surviving records in a fixed resolution | Addition of those numbers |
| The event that a particular record obtains | Division by the total surviving mass, if positive |

This is the distinction between blend and enumeration in *Toward Active Reasoning*. It also matters for gravity. Under the Disagreeing Metric Principle the geometry is attached to a pocket. The calculation below gives no reason to average its metric with the metrics of exclusive pockets.

## 2. A closed path is one entry in an area calculation

Work in a calibrated real comparison plane $L$ with a quarter turn $J$, $J^2=-I$. Let a route contribute a linear response

$$
M_p=a_p R(\theta_p),\qquad R(\theta)=I\cos\theta+J\sin\theta,\qquad a_p\geq0 .
$$

For a pure scalar action $\theta_p=S[p]/\hbar$. Any additional geometric or apparatus phase enters exactly once. A finite discretization can absorb route measure factors in $a_p$. Assume the room construction's common adjustment, so the response of an entire fine class is $M_x=\sum_{p\in T_x}M_p$.

Write $M_x=c_x I+d_x J$. Let $\Omega$ be the oriented area form on the comparison plane. The pullback of this form through the response is

$$
M_x^*\Omega=D_x\Omega,\qquad
D_x=\det M_x=c_x^2+d_x^2.
$$

Expanding the determinant on this special two-dimensional family gives

$$
\boxed{D_x=\sum_{p,q\in T_x}a_pa_q\cos(\theta_q-\theta_p)
=\sum_p a_p^2+2\sum_{p<q}a_pa_q\cos(\theta_q-\theta_p).} \tag{1}
$$

Thus the number multiplying area is precisely the closed-path sum. This result uses the similarity form of $M_x$. A general real matrix can reverse orientation. The determinant in (1) is a two-dimensional area multiplier and should be distinguished from the cubic determinant defining the ambient active-space model.

The pair $p,q$ uses the inverse transport along one comparison edge. The diagonal terms $p=q$ are essential. Each distinct unordered pair has two orientations. Dropping the diagonal or counting the pair terms as independent probabilities would destroy the argument. Two equal routes at phase difference $\pi$ give $1+1-2=0$.

### Starting with loops alone

Suppose only the relative turns $R_{pq}$ have been given. For a common scalar comparison they must satisfy $R_{pp}=I$ and $R_{pq}R_{qr}=R_{pr}$. Choosing one route as an origin recovers the individual turns up to a common rotation. The area is independent of that choice. The choice need not be shared by different output classes.

Equivalently, the matrix $K_{pq}=\cos(\theta_q-\theta_p)$ is the Gram matrix of the real unit vectors $(\cos\theta_p,\sin\theta_p)$. Hence $D_x=a^{\mathsf T}Ka\geq0$. Arbitrary independently assigned loop cosines are unsafe. For example, giving three unit routes mutual cosines $-1$ would yield $3-6=-3$, and no three phases obey those comparisons. This is the content of Entry 213's transitivity concern. A vector-valued internal sector can have larger Gram rank and needs its own consistent comparison law.

### Several fine outputs

For a common input plane and output planes $L_x$, stack the responses as $M:w\mapsto(M_xw)_x$. With each output calibrated in the same units,

$$
M^*\left(\bigoplus_x\Omega_x\right)
=\left(\sum_xD_x\right)\Omega .
$$

No cross term has been added between distinct recorded outcomes. The direct sum represents their separation. For two consecutive scalar responses $M,N$, one also has $D(NM)=D(N)D(M)$. Neither identity makes empirical probability multiplicative for arbitrary joint assertions.

These equations show how the number behaves. They do not yet select it over every function of that number.

## 3. Why area is forced by how a record can be refined

Here is a possible replacement for one part of the weight axiom. Begin with an outcome whose response is a similarity of radius $r$, so $M^{\mathsf T}M=r^2I$. Let its unknown, unnormalized mass be $w(r)$.

### Hypotheses

1. **Common calibration.** At the specified index and within a family of equivalent channels, responses of equal radius carry equal nonnegative finite mass. This includes insensitivity to a common phase when no independent comparison of that phase is retained. Other preparation factors are held fixed.
2. **Exclusive addition.** When a record is refined into exclusive subrecords, its mass is their sum.
3. **Neutral refinement.** A terminal comparison can be attached within one output while preserving that output's coarse record and its weight. All outputs of the comparison are retained. It neither writes an earlier which-path record nor alters other alternatives. The same mass rule applies to the refined responses.
4. **Available comparisons.** One can reversibly mix the occupied channel with an unused channel, turn one component by any phase and undo the mixing before the final two labels are read. Assume the family can be iterated on the resulting outputs.

The last two are substantive assumptions about the realization of a refinement. The full $U(2)$ action on the odd space in Paper I offers the corresponding linear maps. Its existence as a symmetry of the geometry does not establish that two actual record channels realize the action.

### Proposition

On the reachable interval of radii, if the response at unit radius has positive mass, the only rule obeying these hypotheses is

$$\boxed{w(r)=w(1)\,r^2.} \tag{2}$$

**Proof.** A symmetric sum and difference comparison has the real linear map

$$
B=g\begin{pmatrix}I&I\\I&-I\end{pmatrix}.
$$

Demanding that it undo itself gives $B^2=I$ and therefore $g=1/\sqrt2$ for positive gain. This is an equation of maps, prior to assigning any probabilities.

Act on $(M,0)$ with $B$, turn the second response by $R(\alpha)$, and apply $B$ again. The two resulting channel maps are

$$
M_\pm=\tfrac12(I\pm R(\alpha))M .
$$

Their radii are $r|\cos(\alpha/2)|$ and $r|\sin(\alpha/2)|$. These are statements about lengths alone. Exclusive addition and neutrality require

$$
w(r)=w(r\cos u)+w(r\sin u),\qquad 0\leq u\leq\pi/2 .
$$

Put $F(t)=w(\sqrt t)$. Taking $r=\sqrt{x+y}$ and $\cos^2 u=x/(x+y)$ gives

$$F(x+y)=F(x)+F(y).$$

The zero case follows from $u=0$. Nonnegativity makes $F$ monotone. Additivity fixes its values on rational subdivisions and monotonicity squeezes every other value between them. Thus $F(t)=tF(1)$, proving (2). No continuity, stochastic sampling or law of large numbers was used. For responses bounded by a different reference radius, choose that radius as the unit. For an unbounded domain the same proof applies on each compatible interval.

With (1), the weight of a scalar agreeing class is now fixed up to a common scale. In particular, the assumed linear response followed by (2) also makes third-order interference vanish for fixed contributions. Paper I proceeds in the other direction by assuming the third sum rule to establish a quadratic readout.

### A four-record sanity check

At $\alpha=\pi/3$ the two radii for a unit input are $\sqrt3/2$ and $1/2$. The larger can be resolved into three equal responses, each of radius $1/2$, by two further comparisons. There are then four equally calibrated, exclusive records. Three belong to the first old label and one to the second. Forget the extra labels and the relative weights are $3:1$.

Choosing a fourth-power law would instead assign $9:1$ before refinement. The probability of the untouched output would change from $1/10$ to $1/4$ merely by resolving the other label more finely. That contradicts the stated neutrality. Simple normalization of an arbitrary positive score never tests this.

### What this does to the room picture

In the previous note the room lift was given the isotropic law on $S^3$, so a complex component was uniform in disk area. That is sufficient to represent the weights. The argument here runs in reverse. If a unit output admits a suboutput of radius $r$, its share must be $r^2$. In a representation by a threshold on the squared radius $t$, with acceptance for $t<r^2$, the consistent cumulative law must therefore be uniform in $t$.

This fixes only the measured radial distribution in that representation. It does not prove the existence of a sampled hidden room coordinate, the full law over room microstates, or simultaneous predetermined values for incompatible measurements. A deterministic geometry with a weight on possible records already supplies the numerical rule.

## 4. A second proof directly in relative Aethic weights

The algebra paper distinguishes relative weights from absolute coefficients. One can work entirely with fractions. Let $t$ be a geometric area fraction in a terminal split and $G(t)$ the as-yet unknown share of the valid parent's weight. Suppose a calibrated split has the same relative rule wherever it occurs in this family, and a given refined record receives the same share however the equivalent intermediate labels are grouped.

For complementary outcomes and successive nested refinements, respectively, this requires

$$
G(t)+G(1-t)=1,\qquad G(tu)=G(t)G(u).
$$

In the second equation, the left side measures the descendant relative to its ancestor directly. On the right the intervening parent's weight cancels in the ratio of ratios. This uses nested conditioning. There is no assumption of statistically independent outcomes.

For $s=x+y>0$ with $s\leq1$,

$$
G(x)+G(y)=G(s)\big[G(x/s)+G(y/s)\big]=G(s).
$$

With $G(1)=1$ and $G\geq0$, the same rational argument forces $G(t)=t$. Here the composition of geometric area fractions meets the composition of Aethic weight ratios directly.

A numerical check shows why both conditions matter. The alternative $G_4(t)=t^2/[t^2+(1-t)^2]$ passes every binary complement check. Yet $G_4(1/4)=1/10$ while $G_4(1/2)G_4(1/2)=1/4$. It assigns two weights to the same final quarter when the direct and nested descriptions are equivalent.

The two proofs expose a common cost. Equivalence of descriptions of the **same** refinement is indispensable. If the new apparatus couples to the upstream alternatives or changes the validity constraints, it may implement a different experiment. Mere equality of a number at one setting is insufficient to conclude full Aethic equivalence, as Paper I's dark-port example illustrates.

## 5. When the number really is a weight on the validity quotient

Work on a finite exclusive record partition, after identifying its measured alternatives at a fixed index $A$. Let $\mathcal V_A$ be the surviving cells. For a union $E$ of those cells set

$$
\mu_A(E)=c_A\sum_{x\in E\cap\mathcal V_A}D_x,\qquad
P_A(E)=\frac{\mu_A(E)}{\mu_A(\mathcal V_A)}
$$

when the denominator is positive. This is the pure calibrated case. For an existing exclusive mixture, apply its nonnegative coefficients linearly to its component masses before the appropriate normalization. If the coefficients are already probabilities of prepared subensembles, use the normalized conditional outcome laws in those subensembles. Squaring a mixture coefficient again would change the model.

To descend through the validity identification, representatives of a measured event must give the same total on surviving cells. This holds on a common fine partition when differences are additions of discarded cells, relabelings, or neutral refinements just proved. More generally one must check this consistency or supply a common refinement. A raw path enumeration does not prove it for all Aethae.

In particular, a valid elementary class can receive zero mass by cancellation if the structural declaration keeps dark cells. This valuation then lacks faithfulness on all declared valid cells. A physical rule excluding a nonzero recorded demand with no solution is a further constraint. The positive structural coefficients $\gamma_j$ used to declare children in the quantum paper are not automatically $D_j$. If an additional recorded fact removes a formerly bright cell, normalization is over the remaining compatible alternatives, when their total is positive. No distribution exists by this prescription if the total is zero.

The additivity is across exclusive cells, never across arbitrary subsets of one agreeing class. For example, adding a second route with opposite phase can lower the weight to zero. The two routes are not two mutually exclusive recorded events in that arrangement. Claiming a global probability measure over all subsets of interfering paths would give the wrong result.

## 6. Why a complete future can drop out of a closed-path sum

Suppose a downstream linear network takes input channel coefficients $a_i$ to output coefficients $\sum_i U_{yi}a_i$. Its contribution on summing all final records is

$$
\sum_y\left|\sum_i U_{yi}a_i\right|^2
=\sum_{i,j}\bar a_i a_j\sum_y\bar U_{yi}U_{yj}.
$$

If $U^\dagger U=I$, the future closes to $\delta_{ij}$. All off-diagonal comparisons of *different input channels* cancel in the complete sum, and each diagonal input is counted once. The individual output patterns may still interfere strongly. Conversely, preserving this total for every complex input forces $U^\dagger U=I$ by polarization. For a square finite network this is unitarity.

The balanced mixing maps and phase rotations above have this property, and composition preserves it. It is a useful finite test for the quantum paper's K2. Arbitrary real path actions, or preservation of one scalar phase along each path, do not establish it for the full propagator. Nor does an isometry on an entire network automatically preserve a particular upstream recorded label if the network can recombine its channels. An attached neutral refinement must retain the old label.

## 7. What remains of stochasticity?

**Numerical valuation.** In this model one computes the relative weight of an elementary class without a stochastic dynamics. No individual loop has to fire. No path has to be chosen from the interior of the class. The numerical measure is defined prior to stating the resulting record.

**Realization.** In the terminology of the manuscripts, centric unfolding supplies the interpretation of these weights for the possible resolutions of the prior blank. The Randomness Universality Principle allows the same kind of resolution as for classical blanks. The weighting formula itself specifies neither a finite-step mechanism of selection nor the outcome of an individual trial.

**Frequencies.** There is a further deterministic statement about the total weight of records of repeated experiments. Suppose the repeated preparations and records factor, with product weights, and one label has normalized share $p$. Grouping the $2^N$ exclusive binary strings by the number $k$ of such labels gives

$$
W_N(k)=\binom Nk p^k(1-p)^{N-k}.
$$

The weight outside $|k/N-p|<\varepsilon$ is bounded by $p(1-p)/(N\varepsilon^2)$, by summing the squared deviations. For $p=3/4$ and $N=10{,}000$, records departing by at least five percentage points carry at most $0.0075$ of the total weight. This concentration follows from factorization and counting. A correlated model assigning weight $p$ to the all-plus string and $1-p$ to the all-minus string has exactly the same one-run marginal and no such concentration. One-run probabilities alone do not settle frequency behavior.

The calculation concerns how much weight frequentist records have. The identification of that weighting with empirical realization is K3's remaining bridge. Neither consistency nor concentration forces a particular observer to experience any one string.

## 8. What could be claimed in a paper?

> Given the common linear response of an agreeing class and a family of calibrated refinements preserving an existing record, the only finite nonnegative mass depending on the response radius and additive over those refinements is proportional to its area multiplier. For a scalar phase action this multiplier equals the sum of the real closed-path comparisons, including the diagonal. A separate sampling dynamics for paths is unnecessary. Whether the physical records admit the required refinements and whether centric unfolding realizes this mass remain additional questions.

| Clause in the Aethic quantum paper | What the argument contributes |
|---|---|
| K1, the weight law | A conditional derivation of the quadratic readout in the scalar comparison model. Linear combination of agreeing contributions, the path data and equivalence of calibrated refinements are inputs. |
| K2, unitarity | A necessary and sufficient norm-preservation test in a finite linear network, with explicit examples. Deriving the physical propagator remains open. |
| K3, calibration | Weight concentration under product repetition. The relation to actual realization remains interpretive and empirical. |

The difference from Paper I's third-sum-rule argument concerns which assumption explains quadraticity. Here a proposal about the harmless refinement of records can do the work. Its most important next test is whether the same coarse event and the same validity constraints survive a fine readout in an explicit coupling of active space to an apparatus.

### Checks on the derivation

For a finite numerical check, 64 sets at each size from one through 32 routes were drawn with NumPy default_rng seed 2112. The route strengths were uniform on the unit interval and the phases and one refinement angle were uniform from $-\pi$ to $\pi$. The largest absolute discrepancy between the direct ordered cosine sum and the determinant was below $4\times10^{-14}$. The discrepancy between the original and the two refined determinants summed was below $5\times10^{-14}$. Normalization and the variance of the binary count law at $p=3/4$ were checked with exact rational arithmetic for one through 29 trials. These are checks of identities, independent of the physical interpretation of the weights.

### Project sources and precedents

- **Aethic Reasoning in Brief**, the definition of a unit Aethus and weighted superposition, the reduced-form coupling discussion, and the kernel's residue over whole terms.
- **The Weight Algebra of Aethae**, the definition of a child and proper child, the discussion *Where probability lives*, and its separation of raw component coefficients from probabilities after validity restriction.
- **Record Partitions and Quantum Representation on Finite Path Domains**, *The One Axiom*, the finite correspondence model, recovery part (iv), and *What the kernel adds to the probabilities*.
- **Toward Active Reasoning**, *What a pocket is, exactly* and the Disagreeing Metric Principle. **Active space I**, the quadratic readout, single-frequency clock, finite nodes and dark port. **Active-Space-Room-Closure.md**, sections 2–3.
- Simon Saunders, [Derivation of the Born Rule from Operational Assumptions](https://arxiv.org/abs/quant-ph/0211138), especially the passage from unequal to equal components by refinement. Fabrizio Logiurato and Augusto Smerzi, [Born Rule and Noncontextual Probability](https://arxiv.org/abs/1202.2728), especially equations (39)–(45). These are precedents for the functional-equation and refinement arguments. The application here concerns the room response and the Aethic record distinction. No claim of historical priority is made.
