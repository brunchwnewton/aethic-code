# Active space and its offshoots

## A technical and editorial review for Ajax Benander

**27 December 2026 · Review of `offshoot_papers.zip` · 12 manuscripts · 302 PDF pages**

### My verdict

I would continue this program, and I would change the order in which a new reader meets it. Start with **Two References Share One Event**. It asks a question that can be understood in one paragraph, gives a theorem with an obstruction and a recovery result, and makes the role of the reference indispensable. Follow it with Paper I. The most valuable general idea is that one can ask *exactly which distinctions a specified measurement retains, which it loses, and which can be recovered by combining records*. The sign and phase quotients make this a calculation.

The strongest new mathematical direction is the inverse problem in **Network**. The most testable physical proposal is **Paper III**, provided the mass assignment is treated as part of the law under test. The papers with the largest gap between title and demonstration are **Count** and **Paradox**. Both contain useful results. Both currently claim a physical mechanism where the decisive step is an extra assumption.

I would **pause the strongest claims of unification** for one revision cycle. I found counterexamples to several literal statements. The most interesting one is internal to the proposed bridge from reference selection to gravity. Two different actions really do see the same first moment at a balanced frame. Their finite changes of reference differ in a phase-sensitive second moment. That difference is calculable. It gives a sharper problem to work on than the claimed identification of the two actions.

**Two new results worth trying in the papers.** In §2.4 I give a proof that two exact event distributions recover a shared population away from one exceptional pair, even when individual reports are unmatched. A third suitable reference resolves the pair. In §12.3 I give two preparations with one spin ray and identical quadratic response whose reference costs separate at fourth order. Both have explicit limits. Neither presupposes the galaxy or black-hole interpretation.

### Five changes before the next public revision

| Priority | Finding | Keep | Change |
|---|---|---|---|
| [1](#s1) | I and III use different costs for varying a reference. | The first-harmonic solvability condition on the covering sphere. | Restrict the equivalence to balance at a specified frame. See §4.2 for the five-point example and an explicit correction term. |
| [2](#s2) | Count identifies two weighted sums that differ by factorials, and the on-shell bulk sum at fixed margins is constant. | The probability model, inverse scaling, spherical cut identity and conditional all-observer equivalence. | Use the normalized coefficient, retain the source terms and name the local curvature postulate. See §8. |
| [3](#s3) | II proves a potential coordinate can vanish while electric flux remains unchanged. Additivity of total amplitudes also leaves a choice of decomposition. | The rapidity identity, invariant flux and centered two-body phase. | Withdraw the categorical electron-neutrality and own-field inferences. See §§3.4–3.6. |
| [4](#s4) | III's exact point plateau is not universal for resolved sources. Its optical calibration and prospective test need their own assumptions. | The even kernel, transfer law and quantitative comparison. | Restore the profile factor, publish the source map and distinguish the two test protocols. See §§4.4–4.7. |
| [5](#s5) | Paradox uses a stronger copy assumption than indistinguishability and a potentially nonisometric final map. | The symmetric-projector moments, detailed balance and room bound. | Specify the ensemble and prove consistency for sequential instruments, or limit the scope. See §10. |

**One practical recommendation.** Keep the comprehensive archive. Give the website a small front door with the short Event paper, a revised guide, Paper I and the standalone empirical test. Put the other manuscripts in a clearly dated research series. A reader can value the event theorem without accepting a universe of a single galaxy. A failed static sky would leave the orbit-transfer identity intact. Those logical separations are a strength worth making visible.

### How to navigate this review

The numbers below are sections of **this review**. Plain ranges such as “151–172” in a paper's section mean the one-based lines of its original TeX file, including preamble and comments. Theorem names are preferable to numbers that may change after editing. I group the supplement with III.

| Section | Paper and file stem after `active_` | Pages | Immediate editorial decision |
|---|---|---:|---|
| [1](#s1) | What Makes a Direction Spacious? · `i` | 42 | Keep the algebra and reconstruction. Correct the gravity bridge. |
| [2](#s2) | Two References Share One Event · `event` | 9 | Lead with this after small corrections. |
| [3](#s3) | Charge as a Second Radius · `ii` | 50 | Separate geometric and physical claims. |
| [4](#s4) | Galaxy Rotation Curves from the Visible Matter · `iii` | 30 | Correct the asymptote and characterize the calibration. |
| [4.7](#s4-7) | Record of the Search · `iii_record` | 24 | Preserve the history and repair the references. |
| [5](#s5) | Nontrivial Topological Lensing in a Single-Galaxy Universe · `iv` | 22 | Give geometry and cosmology independent verdicts. |
| [6](#s6) | Interaction as a Fixed Axis · `vertex` | 18 | Feature the contact integral and its angle. |
| [7](#s7) | One Network Behind Matter and Curvature · `network` | 36 | Feature the inverse problem. Expand the wave proof. |
| [8](#s8) | Einstein’s Equations from Counted Relations · `count` | 17 | Correct the matching normalization and narrow the claim. |
| [9](#s9) | Unitarity in Response to Records · `held` | 23 | Specify instruments and the extra clock data. |
| [10](#s10) | What the Information Paradox Forgets · `paradox` | 25 | Reframe as a conditional finite-dimensional model. |
| [11](#s11) | Active Space, A Pocket Guide · `short` | 6 | Make it a worked guide to the core experiment. |
| [12–14](#s12) | Cross-paper decisions, revision order, check code and external sources | — | Use as the revision checklist. |

### Scope and evidence

I reviewed the supplied PDFs and TeX across all twelve works, compared repeated claims, examined the principal arguments, checked selected derivations and numerical values, scanned the PDF texts for unresolved references and inspected representative rendered pages. I did not prove every proposition, inspect every figure at publication resolution or verify every citation. I distinguish my calculations from numbers reported by the manuscripts. The archive contains the twelve PDF/TeX pairs plus macOS metadata. It does not contain the analysis scripts, source data, figure assets or full drafting ledgers referenced in the papers. The separate Aethic manuscripts and journal are not in this ZIP. I therefore assess their use here from the descriptions in these texts and the author's stated aims. The original drafts are unchanged.

This is a working referee report. It is not priority certification or independent replication of the observational, circuit or field-theory pipelines. Where I suggest a new calculation it is marked as a consequence, check or proposal. The most useful feedback is often that a theorem survives once its quantifiers are corrected.

<a id="s1"></a>

## 1. What Makes a Direction Spacious? A Cubic Model of Active Space and Its Two Reductions

**Source** — `active_i.tex`, 42 pages. **Recommendation** — Keep the foundational paper. Let the cubic, the two reductions, the interference experiment and the limit of reference selection carry it. Its best negative result should be in the abstract.

### 1.1 What I checked and would defend

Lines 238–305. I reconstructed the eight real coordinates using $P_{11}=a,P_{22}=b,P_{12}=c+id$ and the column $(e+if,g+ih)^t$. In these coordinates

$$
 B(X,X)=a^2+ab+b^2+c^2+d^2-e^2-f^2-g^2-h^2,\qquad\det G=3/4 .
$$

An exact symbolic expansion gave zero for

$$
 \det\mathrm{Hess}(D)+\frac{1024}{3}\det G\,B(X,X)D(X)^2 .
$$

I also formed the 64 cubics $x_j\partial_iD$, with one row for each of the 120 cubic monomials in eight variables. The coefficient matrix has rank **56** over the rationals. Thus the infinitesimal stabilizer has dimension 8. The metric-preserving group has dimension 28, giving 20 directions in its orbit of compatible cubics. These are actual algebraic results. They do not count a spectrum of twenty propagating matter fields. To establish that would require a local field theory, gauge identifications and constraints.

Tell the reader to take the quotient by $D^2$ as **polynomial division** in line 273. Numerical division at a singular point is undefined. Starting from the calibrated polynomial gives the pairing with scale. Starting only from its zero set loses calibration. This is one place where the word “cubic” should always mean the polynomial including its normalization.

The chain of spaces deserves a half page.

| Object | Real dimension | What is retained |
|---|---:|---|
| Traceless $J$-self-adjoint endomorphisms | 8 | Full local cubic datum and tangent directions |
| Nonzero critical cone of $D$ | 4 | Rank-one null elements with a real scale |
| Projectivized critical cone | 3 | Null lines, represented by unit lifts at a reference |
| Sign quotient of the lifts | 3 | Projective spatial reports |
| Phase quotient of the lifts | 2 | Spin-ray reports |
| Negative reference lines | 4 | Settings that change those reductions |

The zero locus $D=0$ has regular points too. It should never substitute for the critical locus. A ray report factors through the event report at a fixed reference because $\{\pm1\}\subset U(1)$. The reverse needs one circular datum. These are two quotients of one input with a definite information ordering. The physical hypothesis is that two particular types of measurement realize these maps. The geometry does not assign a detector to its reduction.

### 1.2 Bring the original interference question forward

The transit from 483–512 to 514–568 is now much stronger than a statement that phases can be represented in the complex plane. Put the experimental sequence on page 2. Start with an output whose admitted demands satisfy $|b|\le |M|$. Explain why one adjustment is shared, show the two exit disks, then refine a terminal label. Distinguish four steps.

1. The **common adjustment** and calibrated one-input responses are assumptions about which demands and controls are physically equivalent.
2. Homogeneity under attenuation together with differentiability at joint extinction makes the response its derivative at zero. Calibration fixes that derivative to addition. Keep the nondifferentiable counterexample immediately beside the result.
3. The particular symmetric recombiner, its normalization and a relative rotation give $r_+^2+r_-^2=r^2$. The cosine belongs to a cross term. It can be negative. The full admitted output weight cannot.
4. Equal calibration, all split phases, parent retention, exhaustion and additive masses imply additivity of $F(t)=m(\sqrt t)$. Nonnegativity makes it monotone, and $m(r)=m(1)r^2$ follows. I find the conditional proof sound. Its physical price is invariance under a rich class of equivalent refinements. The counterexample with direct and iterated quarters at 566 is exactly the right way to show that price.

**Suggested abstract sentence**

> For a shared, differentiable and attenuation-covariant response we obtain addition of calibrated route responses. If every downstream two-output refinement preserves its parent weight and equal output radii have equal weight, the unique nonnegative valuation is proportional to squared radius.

Distinguish the finite path sum from an integral over histories. Give the measure or regulated limit, its normalization, and the status of the phase $S/\hbar$. The stabilizer argument at 638–645 selects one generator **up to rate**, including the zero rate. It cannot choose the physical action or a universal Planck constant. At 704–730 the near-dark test reads out stationarity of a *supplied* action. For a small error in contrast or fixed background at the dark port the zero-order floor can swamp a quartic opening. Give the condition on the noise floor and relative gains. The disappearance of the sole path's global phase is a separate assertion from classical equations of motion.

### 1.3 Make the marker the answer to the title, with the right scope

Lines 731–797. Along $z\mapsto e^{i\theta}z$, $q=d\theta^2$ and $\eta=d\theta$. The induced length to the sign-equivalent endpoint is $\pi\sqrt{1-s^2}$. The reduced spin purity is $(1+s^2)/2$. Thus $L^2=2\pi^2(1-\mathrm{Tr}\rho_{\rm spin}^2)$ for this family. The phase is visible in correlations even where the spin marginal alone loses it. This gets close to the question that motivated the program.

Use a three-panel plot for $s=0,0.8,1$, with lengths $\pi,0.6\pi,0$ and purities $0.50,0.82,1$. State which joint observable distinguishes two nearby lifts in each case. The family lives in a constructed joint state space. Establishing that the extra length is physical distance, or that recordability singles out exactly three spatial dimensions, would require a ruler and dynamics. Avoid letting a model of one marked two-level system read as a restriction that forces all particles in a room to share a single spin label.

### 1.4 The reference, time and spinor claims

- **Lines 647–657.** There are three spaces here. A null vector modulo positive real scale retains a phase and yields the displayed $S^3\times S^1$ description. A complex null line divides out a further simultaneous phase. A nonperiodic physical time would use a cover with additional data. Label which has a metric, which retains a clock and which only identifies a null direction. If the radius is dimensional the displayed unit metric needs the corresponding overall $\ell^2$.
- **Lines 803–866.** Keep the likelihood and drift identity. The model is isotropy of data conditional on $T$. The computed likelihood is a function of the candidate reference. A probability density over references additionally needs a prior, a base measure and a finite normalizer. One set of weights can mean replication counts, another physical masses. Proportionality of the objectives alone does not give a probability of an agreeing route. Event-only records require summing a density over the two lifts relative to a specified recording frame.
- **Line 834.** Correct the asserted identity with the gravitational cost in III. See §4.2 below for a five-point counterexample and a way to preserve the balance connection.
- **Lines 969–976.** Put the negative theorem beside the first reference definition. A selected reference does not select an invariant Lorentzian four-plane for $B$. The even block has another quadratic form, its determinant. The determinant, the restriction of $B$, and the gravitational metric should be named separately each time.
- **Lines 1084–1139.** The quadratic column term really does yield the Weyl symbol. $P\operatorname{adj}P=(\det P)I$ is the mechanism. Keep “symbol” in the headline. Interpretation as momentum, a spacetime spin bundle, covariant derivative, second column, mass mixing, boundary conditions and choice of Green function are further data. The two-column completion is useful precisely because the additional input is visible. Give a notation line for $\bar P=\operatorname{adj}P$, since elsewhere a bar denotes conjugation.

### 1.5 A better end to Paper I

> This construction exhibits a common geometry in which the sign and phase reductions retain different records. The marker family provides a quantitative model of how much of one circular direction can be distinguished. The transition from such distinguishability to the physical distance measured by an apparatus, and the dynamics selecting a common spacetime, remain questions for the theory.

I would keep this as the end of the main argument, with the spinor completion and reference connections in technical appendices. Put the chronology of the motivating ideas in a short author note.

<a id="s2"></a>

## 2. Two References Share One Event

**Source** — `active_event.tex`, 9 pages. **Recommendation** — The best first technical read. Keep it short. It can stand alone after a few targeted revisions.

### 2.1 What works

Theorem at 121–137. Two distinct negative lines determine a real geodesic after phase alignment. Its two null endpoints furnish the one common pair. Composing the two pairings generates a map with attracting and repelling endpoints. Any common continuous label is constant by taking the attracting limit and using the pairing to cover the exceptional endpoint. Two *matched* reports distinguish the initial line except at that pair. A third reference off the geodesic separates it. This is unusually good exposition because the uniqueness, the loss and the recovery concern exactly the same data.

Lead with the diagram and the finite model at 195–205. Say “a reference event is an unordered pair of boundary lines.” It will stop a reader from thinking two observers inhabiting the same relativistic spacetime can physically meet only once.

### 2.2 An actual correction and an extra corollary

Lines 155–174. The displayed overlap makes the leading small-displacement behavior

$$
 1-|a'|^2=4(1-|c|^2)\rho^2+O(\rho^4).
$$

Consequently the Fubini–Study angle $d=\arccos |a'|$ is $2\sqrt{1-|c|^2}\,|\rho|+O(|\rho|^3)$ for fixed $|c|<1$. The **probability deficit** begins at second order. The generic ray distance is first order. At $|c|=1$ it stays zero. Change the end of line 174 accordingly.

A useful addition for the experiment at 171 follows by taking $c=0$. Then $a'=2\tanh^2\rho-1$. The orthogonality threshold is correct. At still larger boosts these particular rays come back together in projective distance. With $\tanh\rho=1/3,1/\sqrt2,0.95$ the transition probabilities are $49/81,0,0.648025$. Plot this nonmonotonicity. The threshold is the first distance at which **some** event can reach orthogonality. It does not mean every already separated pair keeps spreading.

### 2.3 What survives finite precision and what needs matching

The exact inverse for a noncollinear triple is continuous by compactness, as I 929 already notes. In fact with smooth standard metrics it is bi-Lipschitz onto its image **for a fixed triple**. Each component is a smooth local diffeomorphism, as the event quotient is a free finite covering composed with a change of reference. Thus on a sufficiently small ball the first report gives a local lower Lipschitz bound, uniformly over the compact domain by a finite cover. Off a neighborhood of the diagonal, injectivity and compactness give a positive minimum of the report distance. Bounded derivatives give the upper bound. This is a suggested corollary. It makes no claim of a uniform bound over triples approaching collinearity.

For data, plot $d(p_{T_3}N_+,p_{T_3}N_-)$ against transverse displacement of $T_3$ from the first two references' axis. Its half is a useful worst-case noise threshold for that ambiguous pair. Keep the matching premise for the individual-occurrence question in lines 239 and 271. I think the paper can go further on the statistical question.

### 2.4 Proposed theorem — recovering a distribution without matching individual reports

**This is the addition I would most like to see in the short Event paper.** Suppose all observers sample the *same* finite positive measure $\mu$ of underlying boundary lines, the references and maps are known, and one has the full distributions on their **event** quotients. Each observer may have scrambled the order of the records. No joint distribution of reports has been supplied. These hypotheses are important. Each quotient is by a pair, and each pushforward must use the same underlying weights. The statement does not apply as written to spin-ray distributions, observer-dependent reweightings or finite pixels.

**Claim.** Two distinct references determine $\mu$ uniquely except for the division of one atom of report mass between the two endpoints of the common pair. In particular two suffice for a measure giving those endpoints zero mass. A third reference off their geodesic determines the whole measure. A finite list with repeated observations is covered by taking its empirical measure. The theorem recovers multiplicities, leaving the identity of tokens that have identical records undecided.

**Proof.** Write $A,B$ for the fixed-point-free pairing involutions on the boundary, $p_A,p_B$ for the two quotient maps and $R=B\circ A$. A pushforward under $p_A$ determines its canonical equal split $S_A$ back onto the boundary. For any continuous test function average its values on the pair, then integrate that function of the event against the observed law. This gives

$$
 2S_A=\mu+A_*\mu,\qquad 2S_B=\mu+B_*\mu.
$$

If two finite measures give the same marginals, their signed difference $\nu$ satisfies $A_*\nu=B_*\nu=-\nu$, hence $R_*\nu=\nu$. By Event's dynamics, $R^n x$ goes to the attracting endpoint $p_+$ for every $x\ne p_-$, while $p_-$ stays fixed. For continuous $f$ on the compact boundary, dominated convergence with respect to total variation gives

$$
 \int f\,d\nu=\lim_{n\to\infty}\int f(R^n x)\,d\nu(x)
 =f(p_+)\nu(X\setminus\{p_-\})+f(p_-)\nu(\{p_-\}),
$$

where $X$ denotes the boundary. Thus $\nu$ is supported on just the two endpoints. Either pairing exchanges them, so $\nu=c(\delta_{p_+}-\delta_{p_-})$. Every such difference is indeed invisible to both reports. A third map taking the endpoints to distinct events forces $c=0$. This proves the claim.

**Constructive form.** Compute $D=2(S_B-B_*S_A)$ directly from the two observed distributions. Then

$$
 D=\mu-R_*\mu,\qquad
 \sum_{j=0}^{N-1}(R^j)_*D=\mu-(R^N)_*\mu.
$$

Test against any continuous function vanishing at both endpoints and take the limit. This recovers the distribution away from the pair. Total mass fixes the sum at the pair. The third report fixes the split. There is no paradox with the constant-label theorem. A continuous number that both observers can compute separately on one event is a much stricter requirement than determining a distribution from two complete sets of data brought together.

**An accompanying warning about noise.** Take $x$ off the two endpoints with the orbit of $x$ disjoint from that of $Ax$ under $R$, and let $\mu_N=N^{-1}\sum_{k=0}^{N-1}\delta_{R^kx}$, $\nu_N=A_*\mu_N$. The two underlying lists have disjoint supports. Their $A$ reports agree exactly. Because $p_B A=p_B R$, their $B$ reports differ only by replacing the first of $N$ records by one at the other end. Their total variation distance as $B$ reports is at most $1/N$ in the supremum-over-events convention, while the original distance is one. This rules out a uniform total-variation stability claim for the two-reference inverse even on samples avoiding the exceptional pair. It makes no assertion about the three-reference noise rate. For three fixed noncollinear references, the exact marginal map on probability measures at least has a continuous inverse on its image in the **weak topology**, by compactness and injectivity.

**What to do with this in the program.** State three questions separately. Can I match *this occurrence* to another? Can we recover a *population* from our two record sets? Did our apparatuses sample a *common preparation* in the first place? The argument addresses the second under the third assumption. If changing the localization physically changes the sampled ensemble, failure of consistency with a single nonnegative measure is a possible diagnostic. It can also arise from sampling noise, calibration or selection effects. For a finite proposed set of lines, build one column per candidate line, with one unit at its reported bin for each observer. Solve for a single nonnegative vector of weights fitting all histograms, with explicit uncertainty and detection-efficiency models. This is a concrete way of testing the shared-preparation premise. It cannot by itself certify a unique individual history or decide a Bell experiment.

### 2.5 Protect the Aethic comparison

Lines 215–255. There already **is** a common input space of null lines in this construction. There is no nonconstant continuous common output label computed separately by each observer. A Bell obstruction concerns a different question about joint assignments with probability constraints. Table 1's “No common space” should become “Restrictions on a common description.” Keep the difference in the table itself. At line 248 require distinct support or merge repeated lines as I 847 does. Lines of weight $0.3,0.3,0.4$ with the first two coincident give a counterexample to the unqualified wording. A refinement that selects a new reference keeps the special pair algebraically. Whether that pair is an actual recorded occurrence requires another premise.

<a id="s3"></a>

## 3. Charge as a Second Radius

**Source** — `active_ii.tex`, 50 pages. **Recommendation** — The largest gain from restructuring is here. The geometric paper can stand. The elementary-particle interpretation needs explicit conditional language in its title page, not only near the end.

### 3.1 Give the paper two tracks

The opening question about a dark port and a gravitational source is excellent. By the time a reader reaches the charge–radius construction at line 600, they have passed the source, two frames, spectra and spin structures, a slow limit, real forms, exact charged sources and radiation. Those are enough for another paper.

I would organize the public PDF around a geometric track, *Charge, radius and the two horizon lines*, using 519–640, 724–831 and the minimal block notation needed from I. Then offer a second track, *What a gravitational source can retain*, using 211–278, 672–701 and 974–1033. Keep the closed-sphere examples and the lane computations as named technical notes or linked appendices. This can be done with a new table of contents and explicit reading routes without increasing the number of public papers.

### 3.2 The precise role of the charge–radius exchange

Lines 604–635. In the antidiagonal convention the vector $(r,Q,(r-2M)/2)$ gives $N=r^2-2Mr+Q^2$. Setting $M=\lambda Q$ and holding $\lambda$ fixed makes that numerator invariant under $r\leftrightarrow Q$. The exchange carries the original mass $M=\lambda Q$ to $\lambda r$. It need not preserve the lapse $N/r^2$, the areal radius, boundary data, Maxwell flux, dimensions before geometrization, or even the same solution. Write the transformed vector and the original next to each other. The neutral $Q=0,M\ne0$ case needs its own limit.

**Replacement wording**

> In this parametrized family the lapse numerator has an exchange symmetry. Its realization in a three-component Hermitian space allows a cubic invariant absent from the traceless two-component subalgebra. We use this representation to compare radial and charge data. A symmetry of the coupled spacetime fields would require an additional transformation of the metric, gauge field and boundary conditions.

Why three? A symmetric two-variable polynomial alone does not force a three-component complex representation. The stronger motivation is the additional CR structure of the unit sphere at 620–626. Specify smooth invertible CR maps and identify the effective projective group. The round metric, horizontal distribution and its complex structure carry different amounts of information. An admissible boundary transformation preserving the last two need not preserve a fixed round metric up to scalar pointwise. This matters directly for III.

### 3.3 The two horizon lines are worth preserving

Lines 785–801. For $\delta=\sqrt{M^2-Q^2}>0$, the static representative moves along a geodesic in the negative region. Its two endpoint lines are the shared pair in Event. This is a concise application of an independent theorem. Add a four-row case table.

| Case | What can be identified |
|---|---|
| $0<\vert Q\vert <M$, static | Two finite radius roots and their algebraic endpoint pair. |
| $Q=0,\ M>0$ | Inner algebraic root at $r=0$, singular in the Schwarzschild reading. It is not a regular inner horizon. |
| $\vert Q\vert =M$ | Coalesced endpoints. The distinct-pair theorem cannot be applied at the limit as if there were still two. |
| Rotating | At fixed polar angle the roots of $g_{tt}=0$ are stationary-limit surfaces. Horizons use the rotating Killing fields and different radial roots. |

The paragraph at 801 contains important limiting information. Move this into I, Event and Held wherever “a static black hole is one event” occurs. In Paradox the two horizons meeting at a bifurcation sphere are the future and past branches of an eternal horizon. They are not the inner and outer radial roots. The same word “edge” cannot supply an identification of these objects.

### 3.4 A zero of potential, a flux and an electron

This is the most serious issue in II. Lines 944–972 contain both the interesting result and its limitation. The actual theorem starts with $|b_i|<a_i$. It provides rapidities $\xi_i$, say, such that $t_{ij}=\tanh(\xi_i-\xi_j)$. A common shift can set one chosen $\xi_i$ to zero. All differences remain unchanged. In the draft's own notation

$$
 \frac{q_i}{m_i}=\frac{\sum_j m_{ij}\tanh(\xi_i-\xi_j)}{\sum_j m_{ij}}
$$

is invariant. Put $\xi_1=0,\xi_2=\operatorname{artanh}(1/2)$. With only that partner, body 1 has vanishing chosen potential coordinate and flux ratio $-1/2$. This makes the distinction immediately intelligible.

The observed electron uses an overextreme ratio in the specified conventional units. Line 970 explicitly says no permitted reference motion crosses the sign of $M^2-Q^2$ and equal-ratio bodies of this subcritical family attract. That is the finding. The three “pure” descriptions on line 964 are proposals for a correspondence across different physical normalizations. They cannot be examples of one proven transformation. The dimensionless ratio of two measured forces cannot be altered by a passive change of units. Give rules for comparing forces, rods and clocks in each rendering and predict a measured dimensionless ratio from independent inputs.

**Retitle § on line 942** — *A body can set its potential coordinate to zero*. Follow it with *Can an electron be represented in this sector?* State that a map reproducing electron repulsion and the measured charge is outstanding. Move the particle reading of $t^2=32\alpha/(9\pi)$ to a box labeled “two-quantum model, input $\alpha$.” Preserve the numerical example. Drop the categorical answer from the guide.

### 3.5 What Law I requires beyond taking a partial trace

Lines 263–278. The retained-observable theorem is right for operators of the form $\hat T\otimes I_{\rm discarded}$. For a larger action sensitive to all cubic orientations it is precisely this factorization that has to be demonstrated. Two purifications with the same retained density can differ in a joint observable. For example $(|00\rangle\pm|11\rangle)/\sqrt2$ have the same first marginal but opposite $X\otimes X$ expectations. Do the upstream metric variations produce an operator of the first or second kind?

Give the extraction a name $E:q\mapsto g$, with $q$ including matter, orientation and the selected reference. A response on the metric is well-defined on the image of $DE$ when $dS_{\rm up}$ annihilates $\ker DE$. Surjectivity onto permitted metric variations then gives a unique covector on that space. Otherwise the stationary condition only tests the projected residual. For the convention $g^{ab}$ of line 276, the variational statement is schematically

$$
 (DE)^*\!\left[\sqrt{|g|}\,(G_{ab}+\Lambda g_{ab}-8\pi G_NT^{\rm eff}_{ab})\right]=0 .
$$

Choose compatible boundary conditions and function spaces. At full stationarity the vanishing on vertical variations follows because the metric action cannot see them. This is a useful on-shell fact. It does not by itself supply an independently computable source off shell. If a different selection changes the base itself, identify domains by a specified pullback before differentiating.

**A minimal worked test for Law I.** Vary only a conformal factor first. Only the trace is tested. Next vary the full metric and recover the remaining components. Finally perturb one retained marker and calculate both the partial expectation and the variational response. State a condition for their equality. This would make the three original ambitions operational, namely projective identity, genuinely upstream matter with gravity on the extracted base, and consistency when the localization is changed. It also shows why showing one scalar constraint in Network and proving all ten equations under the observer postulate in Count do different jobs.

### 3.6 A gap in the own-field argument, and a useful stronger result

Lines 976–991. Additivity of $R$ gives equality of the totals. It does not identify each summand of an alternative decomposition. If two individual route values are $a,b$, the values $a+c,b-c$ on the two-route list give the same sum for every complex $c$. More generally take antisymmetric shifts $c_{pq}=-c_{qp}$, adding $\sum_{q\in L}c_{pq}$ to the $p$-term in every list. All observed totals are unchanged. This is a counterexample to uniqueness of the route-level inference unless the field class rules those redistributions out. The proposition's displayed equality survives.

A sufficient additional test would let independent complex tags $z_p$ multiply the route contributions with the very same source field held fixed. Equality as a function of all tags would identify the coefficients. In this program a tag may itself produce a record or alter the source, so state that premise separately. Symmetry of a static self-energy under translations and rotations constrains the constant term. It does not automatically exclude history dependence, acceleration-dependent effects or radiative terms. For (e), mark $N-1$ as a first-order/product-state or mean-field statement where appropriate. Entanglement in (c) already supplies a reason an exact all-time product closure needs proof. Give the domain and regularization of the singular potential in (d).

**A result to feature.** The centered two-body phase in 982 tells you more than a generic appeal to semiclassical gravity. Row and column phases are local rephasings. The residual mixed phase can change purity. Relate it explicitly to the four-branch diagnostic in §9.3. That would join the particle and record papers without first settling the electron charge problem.

### 3.7 Lanes, supporting stress and photons

- **304–335.** On the invariant round frames $v=0$ and the Levi-Civita scalar is $-\mathbb T=6/\ell^2$, while the axial contraction changes sign. This is a good example where an orientation-sensitive measurement and scalar gravity differ. Do not infer a unique gravitational action or photon quantization from the scalar identity. For a general tetrad restore the divergence and state boundary data and the inertial connection convention. Distinguish the Euclidean $\omega\pm K$ split from the Lorentzian $\omega\pm iK$. “Every slice” in (c) is essential.
- **421–487.** The integral of the smooth dust density with proper volume is $-\int\Delta_hV\,dV_h/(4\pi)=0$. A nonnegative smooth dust then vanishes identically. Positive lumps require compensation or different boundary/source assumptions. This is an excellent restriction to publish. The stipulated static stress with $p=-\rho/3$, III's pressure from fixed volume and the punctured electrovacuum initial data in Network are different constructions. A reader needs a comparison table before inferring one physically realized medium.
- **489–519 and 672–690.** A spatial mode function can be proportional to an invariant coframe without being a quantized photon. Identify the vector potential, time factor, gauge and normalization first. Averaged and instantaneous polarization dependence differ. For the electron, keep the spherical, parity- and time-reversal-symmetric trap and $j=1/2$ attached to every summary of the spin result. For a stream of massive particles (d) additionally specify the homogeneous isotropic cosmological solution chosen. A uniform matter density alone does not force an isotropic geometry.
- **904–940 and 1001–1029.** A positive reproducing kernel, a transfer amplitude and the distributional inverse of a kinetic operator have different defining tests. Use a table with domain, measure, composition, singularity and boundary data. Specify the lowest-wave restriction before saying “propagator.” Keep the compensating spinor and required $\Lambda$ visible in the two-quantum example.
- **1037–1057.** On a physical number ladder $S|0\rangle=0$ prevents $S^{-1}=S^\dagger$ globally. Write $SS^\dagger=I,\ S^\dagger S=I-|0\rangle\langle0|$ for the downward shift, or use a bilateral reference and explain its idealization. Line 1048 hints at a reservoir with enough quanta. Specify a finite number window and bound the leakage. “A wave” in (c,d) needs a precise classical mixture and ideal counting statistics. A noninteger mean occupation does not by itself imply a coherent state.

<a id="s4"></a>

## 4. Galaxy Rotation Curves from the Visible Matter

**Source** — `active_iii.tex`, 30 pages. **Recommendation** — Preserve the empirical paper as a standalone investigation. It has a real comparison to make and two specific mathematical corrections to make first. It does not require the cosmology of IV.

### 4.1 The geometric result is clearer than the publicity surrounding it

Lines 190–253 and 282–318. The strongest sequence is the even Green kernel, the circular orbit transfer and the equation in the gnomonic chart. With $t=R/\ell$ one gets

$$
 F_3=\frac{1-t^2}{t\sqrt{1+t^2}},\quad
 U_p=\frac{1+3t^2}{t\sqrt{1+t^2}},\quad
 V^2=\frac{GM}{\ell}U_p
$$

at weak-field order for a point. The potential crosses zero at $t=1$, while the force does not. The minimum of $U_p$ is $2\sqrt2$ and its limit is 3. These are excellent hand checks. The point law approaches the Kepler result with relative correction $5t^2/2$. Combining $a_\ell=9GM/\ell^2$, $x=(GM/R^2)/a_\ell$ with $tU_p$ gives the advertised algebraic interpolation. This needs no phenomenological acceleration law in the derivation.

In lines 289–303 the identity for the Hessian of $s\Phi$ is a second result worth keeping even if the fit fails. Emphasize that $\varphi=s\Phi$ has the Newton-plus-linear form for the centered source. Test bodies respond through $\Phi$ with the given metric and clock. Differentiating $\varphi$ as a Newtonian potential in a flat metric would be a different law. The uniqueness test is within the stated second-order family, chart and multiplicative redefinitions. On a complete leaf specify the admissible behavior at the chart boundary. In 318 the omitted surface term can matter when $\varphi$ grows linearly. Use compactly supported variations or match two charts before interpreting the action globally.

### 4.2 Critical correction across Papers I, II and III — two different costs

Compare I 834–866, II 620–626 and III 598–615. This is my highest priority for the proposed physical unification. **The shared zero-dipole criterion at a given frame is real. The finite reference motion and the family of round conformal changes need not agree.**

For $z=(z_1,z_2)\in S^3\subset\mathbb C^2$ take the path of I in the real $e_1$ direction. Its contribution to the cost, in the base reference's coordinates, is

$$
 b_{\mathbb C}(z,t)=\log|\cosh t-z_1\sinh t|^2 .
$$

The logarithmic source term of III for a round conformal magnification in the same real direction is

$$
 b_{\mathbb R}(z,t)=\log(\cosh t-\operatorname{Re}z_1\,\sinh t).
$$

The first samples the imaginary part too. For $z=ie_1$ and $z=e_2$, the real cost is identical for every $t$. The complex costs are $\log\cosh(2t)$ and $2\log\cosh t$, respectively. No single reparametrization of the real boost or common change of normalization can remove the distinction. The contact-preserving boundary action can stretch the phase and horizontal directions by different factors. A round conformal action at a point has only one stretch factor.

**A direct five-point counterexample** uses equal weights on

$$
 e_1,\quad ie_1,\quad -ie_1,\quad e_2,\quad -e_2 .
$$

Symmetry and uniqueness put each minimizer on the real $e_1$ axis. Up to the factor $1/5$, the restricted costs are

$$
 C_{\mathbb R}=-t+4\log\cosh t,\qquad
 C_{\mathbb C}=-2t+2\log\cosh(2t)+4\log\cosh t .
$$

The first gives $\tanh t=1/4$, $t=0.255413$. The second gives $2\tanh(2t)+2\tanh t=1$, hence $\tanh t=0.169841$, $t=0.171503$. I solved the latter equation numerically. These are distances with the boost conventions as printed. The two-point directional comparison above is independent of a uniform rescaling. This example is on the **lift sphere**, deliberately, since 607 makes the selection claim there.

**The result that survives is useful.** For a fixed choice of lifts $x_i=\hat z_i(T)$ on a given round sphere, the obstruction to inverting $\Delta+3$ on the full sphere is the first harmonic $\sum m_i x_i$. The vanishing of this expression is also the first-order balance in I. Selecting $T$ first and then placing the masses at those newly computed lifts does give solvability. Varying $T$ with fixed underlying null lines **repositions the sources in round coordinates**. Varying the round conformal factor with a fixed source measure is a different optimization. On the sign quotient the odd obstruction already disappears. The quotient alone cannot use that obstruction to pick the reference.

**Proposed replacement for I 834 and III 615**

> The balance condition for reference selection has a gravitational interpretation. At any proposed reference, place the marked sources at their lifts. The first-harmonic solvability condition of the linearized, volume-constrained scalar equation on the covering sphere is precisely the vanishing of their weighted lift sum. This relation compares stationary conditions at a frame. Equality of the two finite actions would require a specified transport of the source measure and the metric.

**A way to push it further.** The difference $b_{\mathbb C}-2b_{\mathbb R}$ is exactly

$$
 \log\!\left(1+\frac{(\operatorname{Im}z_1)^2\sinh^2t}
 {(\cosh t-\operatorname{Re}z_1\sinh t)^2}\right).
$$

It is nonnegative, starts quadratically, and vanishes on the real subspace. At the origin the corresponding additional quadratic form is the weighted second moment of the component along the complex-rotated boost direction. This gives a precise location to look for matter sensitive to phase. Adding this difference by hand would be circular. Deriving it from a transport or comparison action would be a substantive bridge.

### 4.3 Stationary, locally stable and globally minimal are different claims

In III 601–615 the second variation with the first harmonics removed supports a local argument. The finite-dimensional minimization among **round** metrics cannot be extended without qualification to all conformal metrics with point masses. Write $h=u^4q$. Near one marked point take a nonnegative smooth bump of height $A$ and radius $A^{-3}$ on top of $u=1$, with the bump equal to one at its center before scaling. The gradient cost in three dimensions is $O(A^2 A^{-3})=O(A^{-1})$, and the excess volume is $O(A^6 A^{-9})=O(A^{-3})$. Renormalizing the volume costs vanishingly little. But that atom's contribution is $-2m\log(1+A)\to-\infty$. The other marked points can be avoided. Even paired bumps work on the projective cover. Thus a literal unrestricted minimum with delta masses fails. State the finite-dimensional result narrowly. Use resolved source profiles or a justified short-distance regulator for a larger optimization. This is a natural use of the program's insistence on finite record size.

Lines 623–647. The derivation gives $\lambda K=0$. The conclusion $K=0$ needs the nonzero multiplier branch or a separate argument at zeros. Constant total volume by itself fixes an integral, not the local trace. Spell out that the clock is varied, the foliation has timelike gradient, and which interval has nonzero multiplier. Line 619 honestly says a supporting $\rho+p$ remains necessary. Describe the constrained clock as a model for that stress. Saying it costs no new substance does not remove its stress, and the degree-of-freedom statement should name the Hamiltonian branch [5]. If one wants the centrades to hold the volume, derive the multiplier, its sign and its stability by varying the comparison action. That result is still missing.

Also keep the sign conventions visible. In 606 the log length perturbation has a positive $F_3$ coefficient. The orbit potential in 297 has a negative one. State the relation between clock lapse and spatial perturbation in the chosen weak-field gauge. In 608 distinguish stationarity in the scale direction from stationarity against arbitrary inhomogeneous variations. A round metric with localized nonconstant density cannot solve the stated scalar equation pointwise.

### 4.4 The extended disk remembers some of its radial profile

**Correct 270–273, 310, 542, the guide and IV 481.** III 199–214 already gives the right general expression $C=\Psi''(\pi/2)$. Figure 2 even plots a profile dependence. The later statement that the whole galaxy always pulls as one point at infinity does not follow. In the gnomonic picture infinity is a *finite* place on the leaf, so this is exactly where one should expect some difference from the usual far-field argument.

For a uniform ring at $\chi'$, put $a=\sin\chi'$ and

$$
 y=\cos\chi\cos\chi'+a\sin\chi\cos\phi,\qquad
 H(y)=\frac{2y^2-1}{\sqrt{1-y^2}} .
$$

Then $H'=y(3-2y^2)/(1-y^2)^{3/2}$ and $H''=3/(1-y^2)^{5/2}$. At the equator $y=a\cos\phi,\ y'=-\cos\chi'$ and $y''=-y$. Therefore

$$
 C(a)=\frac1{2\pi}\int_0^{2\pi}
 \left[(1-a^2)H''(a\cos\phi)-a\cos\phi\,H'(a\cos\phi)\right]d\phi
 =3-\tfrac34 a^2+O(a^4).
$$

I integrated this expression directly for rings strictly inside the hemisphere.

| $a=\sin\chi'$ | $C(a)$ | $V_\infty^4$ divided by point prediction |
|---:|---:|---:|
| 0 | 3.00000 | 1.0000 |
| 0.1 | 2.99252 | 0.9950 |
| 0.3 | 2.93473 | 0.9570 |
| 0.5 | 2.83612 | 0.8937 |
| 0.7 | 2.79439 | 0.8676 |
| 0.85 | 3.25833 | 1.1796 |

For a smooth axisymmetric superposition with justified exchange of derivatives and integration, average $C$ with the actual **leaf** masses. With $M_s=M_b$, the corrected law is

$$
 V_\infty^4=\frac{C_{\rm disk}^2}{k}\,G M_b cH_0 .
$$

The fourth power survives exactly for a homologous family with common $C$, and the coefficient $9/k$ is the point or compact approximation. For compact profiles $C_{\rm disk}^2/9=1-\langle\sin^2\chi'\rangle_m/2+\cdots$. The paper's reported frequency of one-percent agreement for real galaxies is a sample claim, not a contradiction of this correction. Check whether the code used a point limit or a resolved profile when calibrating light and forecasting the outer sample.

**This is a potential discriminator.** At fixed baryonic mass and tilt, retain a narrow ring at each of two observed radii. Use its independently measured gas mass and predict the response difference of the two placements, including any component renormalization. At finite $R$ compute the difference of the radial derivatives of the two averaged kernels. At infinity the fixed-total-mass difference in $V^2$ is $G\,\delta m[C(a_2)-C(a_1)]/\ell$. Compare to a model with a mass-only plateau and the same inner baryonic map. Include thickness convergence and distance errors. A shape signature that persists across surveys would be stronger evidence for the leaf than another optimized value of $k$.

### 4.5 How much of the claimed numerical success survives checking?

The empirical work has improved in an important way. The current main rule makes its source mapping explicit in 279 and its two main calibrations distinguishable in 366–390. The figures usefully show difficult individual curves. The most informative results need to be in one table with one score and one caption.

| What information was used | Reported outer error (km/s) | Inference |
|---|---:|---|
| Newtonian visible matter | 78.4 | Large discrepancy under these inputs |
| Halo fits to inner data | 27.4 NFW, 26.9 isothermal | Specific fit procedures, not all halo theories |
| Keep every ring's mass, current setup | 35.7 | The map of mass to the leaf matters considerably |
| Area scalar / volume scalar | 23.1 / 22.9 | Small separation, cannot identify the exponent from these scores alone |
| Empirical relation calibrated from light | 22.7 | Matched zero-speed comparator to 22.9 |
| Empirical relation calibrated from curves | 21.0 | Different calibration, label separately |
| One known speed, leaf / empirical / constant extension | 9.2 / 9.6 / 12.6 | Conditional outer-shape predictions |

The table combines 375–387, 427 and 487. These are the authors' reported fits. I did not have the fitting scripts or data products. At the default ratio the reported paired interval $0.87$ to $1.15$ around the light-calibrated ratio is compatible with both directions of difference. The zoom interval $0.84$ to $1.09$ is also compatible with either ordering. The caption quotes a third, both-calibrated-on-curves ratio. Give the actual missing leaf RMSE for that fit. The printed table does not make this contrast reconstructible. Do not compare the default light-calibrated leaf to the empirical curve fit while calling that a same-calibration contest.

**Independent spot check.** Mistele et al. [6], Table 2, give the four all-galaxy bins below for the shorter radial interval. Their velocities are **inferred** via stacked weak lensing and a deprojection with spherical symmetry. They are not measured Doppler speeds.

| $\log_{10}(M_b/M_\odot)$ | Published km/s | Prediction printed in III | My point plateau at $k=35$ |
|---:|---:|---:|---:|
| 10.10 | $137.3\pm11.5$ | 131 | 130.74 |
| 10.66 | $182.1\pm10.8$ | 180 | 180.47 |
| 10.96 | $204.7\pm8.2$ | 213 | 214.49 |
| 11.29 | $260.2\pm6.2$ | 257 | 259.37 |

I used $G=4.30091\times10^{-6}$ in kpc, km/s and solar-mass units and $H_0=0.070\ {\rm km\,s^{-1}\,kpc^{-1}}$. Treating printed errors as independent and using point plateaux gives $\chi^2\simeq1.79$ at 35 and best $k\simeq35.83$. The associated $a_\ell\simeq1.749\times10^{-10}\ {\rm m\,s^{-2}}$ and $M_b/\ell^2\simeq139.41\,M_\odot{\rm pc}^{-2}$ check. This supports the **scale** of the paper's claim. It is not a reproduction of the finite-bin likelihood, parameter interval or survey pipeline. Supply unrounded predictions, weights and covariance. At fixed $H_0$ report $k$, otherwise the data constrain $cH_0/k$.

**The essential observational gap.** The equality of clock and spatial potentials under specified weak-field equations is not a complete lensing analysis. To use [6] as a direct lensing prediction, derive image separation and shear from the optical map in the same distance convention, including lens and source redshifts, the critical surface density or its replacement, line-of-sight integration, impact parameter, stacking and deprojection. Show that the estimator under the new theory returns the velocities in the comparison above. Until then call it “calibration against lensing-inferred circular speeds under the published conversion.” This becomes especially important if IV changes the distance–redshift law. A successful calibration using conventional distances cannot also be counted as independent evidence for IV.

### 4.6 What a fair claim about the gas would look like

Line 279 keeps each component's catalog mass but changes its radial allocation. Write $w(R)=\cos^4\chi$ and give the mapping explicitly for component $j$,

$$
 dm^{\rm leaf}_j(R)=M_j\frac{w(R)\,dm^{\rm cat}_j(R)}
 {\int w(R')\,dm^{\rm cat}_j(R')}.
$$

A change to an outer ring can therefore change the normalized inner-ring weights even at fixed $M_j$. At $R=\ell$ the unnormalized weight is $1/4$. Plot cumulative fractions in both measures for a gas-rich disk, a compact disk and a bulge-dominated case. The figure should show where the matter contributing to the acceleration is placed. A ring's coordinate may be retained while its mass changes.

The geometric evolution law is linear in the assigned source **on a fixed leaf**. The predictive pipeline varies $\ell$ with total mass and normalizes components. Superposition over catalogs need not hold. Line 543 should distinguish absence of a special dependence on a spatially uniform external field from ordinary differential tides and changes of leaf assignment. The small Solar System correction also relies on the adopted host radius. State that dependence in the guide.

Acknowledge the fitted exponent $p=0.44$ with interval $0.40$–$0.48$ at the default stellar ratio (488), which does not include $1/2$ as printed. The free-disk scaling in 520 is a different analysis. Present both and give the covariance with gas fraction, distance and stellar calibration. The $B\ell^{-2}$ branch in 527 requires a stated exclusion, for example regularity as the leaf scale tends to zero. The symbol $k$ denotes both a kernel homogeneity and a calibration near 35. Use $w$ or $\nu$ for homogeneity and $k_{\rm gal}$ for the calibration.

**Proposed conclusion**

> For the stated mapping of the observed density to a projective leaf, calibration on four lensing-inferred velocity bins gives an outer SPARC error of 22.9 km/s. The comparably calibrated empirical relation gives 22.7 km/s. Preserving the mass of each observed ring changes the leaf error to 35.7 km/s. The radial mass assignment and its optical justification are therefore central to the hypothesis. An independent test has yet to be reported here.

<a id="s4-7"></a>

### 4.7 III Supplement — Record of the Search

**Source** — `active_iii_record.tex`, 24 pages, dated December 22. **Recommendation** — Preserve the historical record, repair it, and issue a short current protocol separately. The supplement should not silently change its past decisions.

This is an asset. Lines 304–307 say precisely what a reader needs to know. Outer speeds were withheld during individual fitting and were seen during model selection. This distinguishes prediction across radii from prediction on new galaxies. Put that sentence in the main paper by Table 1. The search record documents genuinely informative negative controls. Keep the failed mass-preserving and alternative-kernel results accessible.

**Two protocols are in circulation.** The dated supplement explicitly presents itself as historical. A current registration or decision document is mentioned but does not accompany these files.

| Feature | Supplement 336–353 | Main paper 538–544 |
|---|---|---|
| Primary | R1, smooth shared-center correction based on $D_0$, finite core | Each assigned source once through $F_3$, $k=35$ |
| Other rules | R2-S and R2-V with $F_0$, inner fit for $\ell$ | One-speed zoom and other diagnostics |
| Comparison | Empirical relation with specified fixed constant | Name precisely which empirical calibration and which anchor convention |
| Threshold | 1.10 with interval-based three-way decision | Within 20%, and the anchored score should not exceed the comparator |
| Status | Proposed, explicitly unregistered there | Stated to be fixed in a separate record |

These can coexist as two historical stages. Give a dated reason for the change of rule, comparator and tolerance. A 20% margin is substantially more permissive. Do not justify it using the already observed SPARC difference. If any new outcomes have been inspected, document when and which. Do not imply a public preregistration unless a dated immutable version is supplied.

**Retain 358–364.** The exact mass-transfer calculation already includes the change of component normalization. It is better than an unnormalized delta-ring illustration. Translate the formula to the current $F_3$, $n=4$ and mass-set $\ell$, and add the ring limit of §4.4. In particular, the approximation $\delta m(C_2-C_1)$ uses a specified **leaf** transfer. A catalog transfer requires the supplement's normalization terms. That qualification belongs in the figure caption.

**Minimal prospectively usable protocol**

1. Name the release, unique galaxies, cross-match against SPARC and any design sample, radius and inclination criteria, exclusions based on metadata, handling of upper limits, beam smearing, noncircular motion and missing gas. Log every exclusion before computing outcomes.
2. Freeze the density mapping, mass-to-light and gas factors, distance policy, negative gas contributions, finite-thickness kernel, numeric grids, interpolation, outer support and failure policy. The law uses the outer baryonic map. Describe the forecast as conditional on that map.
3. Freeze the primary comparison and one decision rule. For example, for the new zero-speed primary compute $Q=\sqrt{\sum_{g,j}e_{gj,\rm leaf}^2/\sum_{g,j}e_{gj,\rm comparator}^2}$ over the same outer points. With a justified tolerance $q_*$, support if the paired upper confidence endpoint lies below $q_*$, fail if the lower endpoint lies above it, otherwise report inconclusive. Select and justify $q_*$ before unblinding. Include a precision or power calculation at the **galaxy** level. Resample galaxies, retaining all their radii and both models. Also report a galaxy-equal score and median signed residuals.
4. Make the anchored test secondary or specify an explicit joint decision. For the mechanistic question, include a fixed, non-leaf plateau control with the same calibrated $M_b^{1/4}$ scale, source map and anchor information. Freeze its shape before release. Compare the ring responses and residuals against gas fraction and dimensionless compactness. A fit to an almost constant outer speed is a serious baseline.
5. Publish a prediction table before the held-out speeds are joined. Include a log of all unit conversions and hashes of the input catalog and code. Return the fail cases and curves at the validity limits as well as successes. Give an unambiguous policy for any $V^2<0$ or a missing model value.

**Production defect.** The supplied supplement PDF contains 35 instances of `??` on pages 2, 5, 6, 10, 12, 17, 18, 19, 20, 21 and 22. Some are stranded references to figures, propositions and appendices that have moved. Examples include “Appendix III.??” on page 2 and placeholders of the form “Proposition III.?? stood here.” A fresh build against the current paper alone may not restore removed targets. Use a frozen edition reference with an exact title, date and stable equation name for each historical target. Do not change an obsolete numerical statement into the current result. Add a crosswalk headed **Which version did this number describe?** Include kernel, source weight, calibration, sample, per-galaxy parameter count, score and whether the outcome had been seen.

<a id="s5"></a>

## 5. Nontrivial Topological Lensing in a Single-Galaxy Universe

**Source** — `active_iv.tex`, 22 pages. **Recommendation** — Circulate the geometry as a serious mathematical investigation. Give the static sky and the single-galaxy interpretation their own clearly falsifiable status. This is the paper in which the most different kinds of assertion currently travel under one title.

### 5.1 Begin with the normal and the plane

Lines 275–315 and 373–389. The paper already contains the observation needed to fix its own ambiguous phrase “the normal of the plane at $z$.” There are three objects.

1. On the unit lift sphere the phase vector is $Jz=iz$. The horizontal plane $H_z=\ker\eta_z$ inside $T_zS^3$ is perpendicular to it. This plane field is contact, $\eta\wedge d\eta\ne0$, so no surface has $H_z$ as its tangent everywhere.
2. At a **chosen center** $e_0$, put $k=Je_0$. The great disk surface on the cover is $D=S^3\cap k^\perp$. Its intrinsic unit normal in the sphere is the constant vector $k$, since $k\perp z$ on $D$. It agrees with $Jz$ at the center. For $z=\cos\chi\,e_0+\sin\chi\,v$ in $D$ we have $\langle Jz,k\rangle_{\mathbb R}=\cos\chi$. Therefore $Jz$ is tangent to the actual disk at its equator. It cannot be the disk normal there.
3. On the sign quotient the complete disk is $\mathbb{RP}^2\subset\mathbb{RP}^3$. The deck map sends the chosen normal to its negative. There is no continuous choice of unit normal over that entire projective plane. A finite visible patch can have an ordinary measured normal. The obstruction concerns extension around a noncontractible loop.

Make this a figure showing $k$, $Jz$, $H_z$, the actual disk tangent and $\chi$ at three positions. Then a reader sees why a phase direction can be lost by the ray map and why a local disk normal can still be well defined. The physical questions are what selects the center and complex structure, and what keeps luminous matter dynamically close to that surface. A rule of observation can suppress information without doing the dynamical work of a disk.

### 5.2 What the two-route experiment does and does not select

Lines 286–295. A horizontal reconstruction of a great circle loses $s\cos\alpha/\ell$ of phase. For the prescribed opposite routes the relative factor $-e^{i\pi\cos\alpha}$ gives a planar port share $\cos^2(\pi\cos\alpha/2)$ with matched amplitudes, unit visibility and the stated choice of output. It is 1 in the plane, $1/2$ at $60^\circ$ from the axis and 0 along it. This is a good diagram for the guide.

But passage through the same **spatial event** is not necessarily arrival at the same spacetime record. If the lengths are $s$ and $\pi\ell-s$ at common speed $c$, simultaneous emission gives

$$
 \Delta t=(\pi\ell-2s)/c .
$$

Equal travel time holds at one value. Specify delayed preparation, a stationary source with sufficient coherence or an apparatus making the clocks indistinguishable. Otherwise use $P=(1+\mathcal V\cos(\pi\cos\alpha+\delta_{\rm extra}))/2$ for a normalized balanced port with instrumental and propagation phase included. Zero visibility gives no directional selection by this mechanism. The algebra of horizontal lifting itself survives this test. A claim about actual light creating a disk requires the additional optics.

Lines 302–314. The angular average of $1/(2\sin\theta\sin\gamma)$ over isotropic directions indeed gives $\pi/(4\sin\theta)$. It has the near-field inverse-distance singularity. Globally $\csc\theta$ obeys $\Delta_{S^3}\csc\theta=\csc\theta$ away from its poles on the unit sphere. It is neither the volume-locked $F_3$ nor the compensated Laplace kernel. III 579–592 already assigns the three different weights. Say exactly what new operator or weighting is imposed between the circle average and $F_3$.

### 5.3 The change of hand is a projection result

Lines 317–389. The reflection proof is strong for the specified central Hamiltonian. $d\log R/d\phi=\tan\chi\,p/L$ changes sign through the equator with radial momentum and angular momentum signs fixed. The angular velocity retains its sign. Thus winding in the image can reverse without the orbit switching its conserved angular momentum. The reflected continuation is an especially good example of the author's original distinction between dynamics and rendering.

Give three controls on the same figure. Show an orbit below the crossing threshold, one above it, and a nonresonant return. On each plot use a time arrow, distinguish the shifted image azimuth from the intrinsic $\phi$, and keep the branch at infinity visibly disconnected. Retain line 366's warning. A locus of test orbits is not yet a stellar-density pattern. For a population, specify injection phases, the residence-time factor, visibility of return branches and a velocity field. A joint image and velocity test could distinguish the reflected-return story from viewing a rotating disk from its other side.

At 382 write $\operatorname{sign}(-F_3')=\operatorname{sign}(\cos\chi)$ away from the zeros, or refer to the force for the stated potential. The derivative of $F_3$ itself has the opposite sign. Moreover $\cos\chi$ changes sign under exchanging lifts. A signed label observable on an event needs a specified choice of branch or a second quantity that changes sign with it. Keep the sign coincidence separate from a cosmological redshift derivation.

### 5.4 Twistors of the cubic, or a cubic from twistors?

Lines 397–465. The strongest precise direction in this paper is **twistor data plus a marked view give an instance of the cubic model** [10]. In IV's original convention a positive line $e\subset\mathbb C^{2,2}$ has $e^\perp$ of signature $(1,2)$. Reverse the overall Hermitian sign as line 443 does. Form the real vector space

$$
 \mathcal A_e=\{X\in\mathrm{End}_{\mathbb C}(e^\perp):\ \mathrm{tr}X=0,\ X^{\dagger_J}=X\},
 \qquad D_e(X)=\det X .
$$

This has eight real dimensions. The complement alone has three complex dimensions. It carries the representation from which the algebra is built. Correct the shorthand “active space is the part orthogonal to a view” in the abstract, IV 440, Vertex 351 and the guide.

For a maximal totally null twistor plane $P$, $P\cap e^\perp$ is a single null line. This gives a very concrete sequence of reductions. A point of compactified spacetime supplies a null line for a given view, and a reference in that three-component geometry then specifies the sign pairing. A whole twistor event, that null line, and one event of Paper I have different mathematical types. The null-line projection can lose information even before the sign quotient.

The inverse direction needs care. Starting with the three-component representation, one may adjoin a complementary line of chosen sign. The $15=8+1+6$ block decomposition and the cubic identity in 445–455 are useful checks. The local polynomial alone has not picked an actual embedding, an identification of other observers' data with ours, or the quaternionic and chart choices used for physical centers and directions. The upper-right block and lower-left block should be described as data for varying views. A six-real-dimensional view comprising center, radius and normal is different from a four-real-dimensional negative-line reference in a fixed complement. Line 463 recognizes this. Move it to the beginning.

**Suggested bridge to the single-galaxy question.** Choose one local comparison observable transported through three candidate views. Specify the identification maps on overlaps and the allowed holonomy on returning to the first view. Show which reported quantities must return unchanged. A theory that allows mass, apparent structure, history and all comparison data to change without restriction cannot distinguish re-rendering from an unrelated source. A restricted map with one measurable consistency relation can.

### 5.5 The static redshift model needs a physical center and a common clock rule

**Keep the identities at 145–153.** The stereographic expression and the far-end linear term check. The latter follows from the second pole of an even unit-pole kernel. It is therefore weak evidence for the special $F_3$ and still weaker evidence for a cosmology. A coordinate that diverges at a lift of the same event needs an optical rule to become an angular-diameter distance to a separate observed source.

**Lines 172–215.** The inversion $\tilde r=\ell_i^2/r$, use of the entire galaxy's mass in one clock, and identification of the chart's $r$ with angular-diameter distance are physical inputs. With them the reduced lapse $f=1-2r/L$ does give $1+z=f^{-1/2}$ and $D_L=Lz(1+z/2)$ for the stipulated center and reciprocity assumptions. The numerical coefficient is not predicted. Line 193 gives the two values $cH_0=GM_b/(4\ell^2)$ and $cH_0=35GM_b/\ell^2$. Their ratio is 140. Put this in the abstract. A simultaneous rescaling of all rulers does not resolve a dimensionless ratio. The relative scale between the orbital chart and the optical chart must be derived or independently measured.

**A local obstruction worth stating explicitly.** In the simplified static metric the areal radius approaches zero at the observer, yet $f'(0)=-2/L$. A smooth spherically symmetric scalar at a regular center has vanishing first derivative there. For this metric

$$
 {}^{(4)}R=-f''-4f'/r+2(1-f)/r^2=12/(Lr).
$$

The divergent density in line 227 is the corresponding warning. The form $f=1-2r/L$ has a well-defined limiting clock value but a singular center. Restoring the omitted $r_s/r$ does not authorize dropping it all the way to $r=0$. Show a domain and matching construction. A finite, smooth static core generally loses the leading linear gravitational redshift at its true center. Report explicitly whether the model is an intermediate-distance approximation or describes observations all the way down. This is an interesting constraint on the hoped-for reframe.

**The mirror test.** In one static metric stationary clock rates telescope around a round trip. IV instead uses an observer-specific metric for each leg. Specify the map of frequency standards and wave covectors at the reflecting worldline. If an emitted photon is redshifted by a factor $D>1$ in both directions and reflection in the mirror frame is elastic with the identical local calibration, naive composition gives $\nu_{\rm back}=\nu_{\rm sent}/D^2$. If it returns unchanged, at least one rule differs from that naive composition. State which, and check a relay with three observers and two routes to the same receiver. A passive mirror, absorption and independent re-emission, and comparing two intrinsic spectral lines are different experiments. Merely writing two metrics does not specify a frequency comparison.

Limit “no observation along the light cone” in 215 to the central redshift, distance, time stretching and surface brightness predictions actually calculated. State photon-number conservation, null propagation and the assumed distance reciprocity. Thermal equilibrium is required before applying Tolman's law in 268. Preserving an assumed Planck spectrum is different from producing the radiation, its angular spectrum, polarization and temperature correlations.

### 5.6 What the fits actually say

Lines 223–273. The radial equations yield the stated local expansion. From $r=s-s^2/2+\dots$ and $N=1-s+\Omega s^2/4+\dots$, one gets $D_L/L=z+(1/2+\Omega/4)z^2+\dots$. Matching an acceleration coefficient is a genuine low-order degeneracy. Keep it. The new effective density and the optical ruler law are important additional inputs.

- **Supernovae.** Report the residual $\Delta\chi^2=6.6$ relative to the stated reference after the fitted density, along with 48.2 before. Clarify why the figure uses 1.28 while the supernova optimum is 1.13. Label whether 1.28 is the clustering optimum. The Pantheon+ analysis reports 1,701 light curves of 1,550 distinct supernovae [8]. Thus the 1,580 on line 252 cannot all be distinct supernovae from that release. Give the redshift, calibrator and repeat-observation cuts, counts of entries and unique objects, systematic covariance, peculiar velocity corrections and nuisance intercept. Report separate alternative pole-stress fits as exploration.
- **Clustering.** Line 260 reports 41 versus 11 for 13 distances with an adjustable ruler and density. If the 13-dimensional statistic is a correctly whitened Gaussian $\chi^2$ and two parameters were estimated on those data, the illustrative upper-tail probability is $P(\chi^2_{11}\ge41)\approx2.41\times10^{-5}$. Even 13 nominal degrees give about $9.53\times10^{-5}$. These are diagnostic calculations from the draft's statistic, not a reanalysis of DESI [9]. Verify covariance, data-vector dimension and parameter count first. The correct headline is substantial remaining tension. Percent proximity is poor reassurance when reported errors are smaller.
- **Ruler.** With constant proper ruler the manuscript says the fit fails by thousands. The empirical factor $(1+z)^{-s}$ with $s$ near 1 does much of the work. State the physical formation and transport mechanism. Test the transverse/radial ratio, where a common ruler cancels, before fitting any ruler evolution. Compare the resulting dimensionless statistic directly to the anisotropic measurements with their covariance.
- **Stress and consistency.** Density and sum of pressures are not a matter model. Derive $p_r,p_t$ from the remaining Einstein components, test conservation $p_r'=-(\rho+p_r)N'/N+2(p_t-p_r)/r$ in areal coordinates with $c=1$, and give the allowed boundary conditions. Distinguish conservation of the sum from separate equilibrium of the assumed pieces. Explain how a population of repeated views can contribute to a density calculation based on many independent randomly placed galaxies without counting the same matter repeatedly. This is central to the single-galaxy claim.
- **Predictions.** Keep the drift test at 271. State fixed source and observer worldlines and fixed view assignment. An evolving assignment can reintroduce a drift, so decide whether the static theory allows this before the measurement. Add a resolved lensing test using one emitter, a foreground object and the receiving clock.

**Proposed abstract ending**

> The central distance law is conditional on an inversion scale and a prescription for clocks. The natural chart gives a coefficient 140 times smaller than the value inferred from the galaxy calibration. A trial static stress model improves the supernova comparison but leaves substantial tension with the clustering distances. The hypothesis that different galaxies are views of one object requires an independent cross-view prediction.

### 5.7 An observational question specific to “one galaxy”

Lines 399–425 and 477–504. For equal radius and distinct centers the expression for the common pair $X_\pm$ has opposite signs, product of signed radial coordinates $-4\ell^2$ and sum $|D|$. It is the solution of a geometric matching condition. Distinguish matched points on the stereographic sphere from full twistor null lines including direction. The normal-transport restriction in (d) is exactly the kind of prediction that makes the idea interesting. Say which subclass the paper's inclined-galaxy example rules out, and list the extra independent normals restored by the twistor extension. If a normal can be freely chosen for each image, no cross-galaxy alignment prediction remains from that restricted construction.

The merger rule in 481 follows from the stipulated mass addition and common mass per area, with the point plateau or equal shape factor. The sign quotient itself does not imply additive mass over views. A future version could use two lines of sight with independently determined calibrated centers and normals to predict a third report before looking at it. Publish a null model in which galaxies are unrelated. Identify a statistic that cannot be made arbitrary by choosing a new orientation or zoom. At present the single-galaxy reading has no such compulsory map in this package.

<a id="s6"></a>

## 6. Interaction as a Fixed Axis

**Source** — `active_vertex.tex`, 18 pages. **Recommendation** — Lead with the contact integral and its angle. Move the survey of other theories to an appendix. The paper gets sharper as soon as “fixed axis” is posed as a question about amplitude invariants.

### 6.1 The missing distinction between four different vertices

| Lines | What has been established or proposed | What would elevate the claim |
|---|---|---|
| 150–186 | Complex displacement packages specified static multipoles. | Derive the moment prescription for the species or expose it as a constitutive input. |
| 198–227 | A real collinear massless split admits a null coefficient vector. | Construct a little-group compatible incidence map to the physical active space of I. |
| 229–275 | A definite invariant contact integral and a balancing equation. | Give the full Mellin derivation, conventions and normalization tests. |
| 279–309 | A Wick expansion enumerates weighted matchings. | Specify its regulator, source normalization and relation to physical amplitudes. |

Line 227 is crucial. It says that the space of legs has not been identified with the space whose null lines become spatial events. Promote this to the abstract. An isomorphism of Hermitian spaces does not choose the physical identification. In Held 339 individual diagrams can change or disappear under field redefinition. I would ask whether the proposed axis can be assigned to a factorization channel, on-shell residue or invariant amplitude instead. Try the author's own free field in redefined variables. A rule that assigns actual localized interactions to terms that cancel in the free theory needs to say what is left after summing them.

### 6.2 A tractable result to add to the contact section

Starting from the printed Mellin integral at 255, take $k_1=k_2=k_3=1$, so $k_{ij}=1/2$. Use $|\Gamma(1/2+i\nu)|^2=\pi/\cosh(\pi\nu)$. With $x=\pi\nu$ this gives

$$
 f(\alpha)=\frac{\pi^3}{2}\int_{\mathbb R}\frac{\cosh(2\alpha x/\pi)}{\cosh^3 x}\,dx
 =\pi^3\Gamma(3/2+\alpha/\pi)\Gamma(3/2-\alpha/\pi).
$$

For the last equality substitute $u=e^{2x}$ in the integral of the exponential and use the beta integral. I independently evaluated the one-dimensional integral and the gamma product.

| $\alpha$ | $f(\alpha)$ |
|---|---:|
| 0 | $\pi^4/4=24.352273$ |
| $\pi/4$ | 25.829486 |
| $\pi/2$ | $\pi^3=31.006277$ |

More generally the positive gamma product in 255 makes the reduced $f$ even and strictly increasing with $|\alpha|$ in the admissible range. Compare the integrands for two positive angles. **At fixed pair prefactors this vertex sees the magnitude of the Cartan angle and is blind to its sign.** That explains why the cosine from the cubic suffices here. A handed coupling would need an orientation-sensitive ingredient, for instance the imaginary part of the ordered triple product with its scale removed. Conjugate the triple as a control. This observation connects to the sign question in IV without supposing the two physical hands are already identified.

This checks a consequence of 255, not the full reduction at 260–264. Give the branch of each power, identify the one surviving Mellin variable, state contour and pole conditions, justify integration order or analytic continuation, and publish the two numerical configurations of 267. Combine coincident legs before applying the half test. The finite integral is generally spread out. The balanced reference is a **mode**. A reproducing identity in a holomorphic space also does not make a measure a point mass. The $2/K$ normalized second moment in 275 is the better quantitative description.

### 6.3 Smaller corrections that protect the physics

- **Lines 156–183.** The harmonicity premise belongs in (b). For spin $1/2$, $(\boldsymbol\sigma\cdot\nabla)^2\Phi=\Delta\Phi$. The series does not truncate for an arbitrary potential with a source at the evaluation point. State analytic source-free neighborhood, symmetrization of operator products and exclusion of contact distributions at $r=0$. “Exactly” in (c) means within this static one-exchange prescription. Do not imply an exact interacting electron potential or a derivation of the radiative anomaly. Keep the good caveat at 223.
- **Lines 200–215.** With real positive-energy momenta and full conservation the split is collinear, hence $\mathbb P=0$. A light-front vertex with unconserved intermediate energy is a different kinematic question. For nonzero legs $0<x<1$, the two exceptional sets $Z_1=0$ or $Z_2=0$ are soft limits. “Every null line” includes these only on closure. The individual spinor phases are little-group choices. Explain which observables are unchanged. Specify the crossing convention for the parent, the parent helicity average, and that the displayed real-emission shapes omit endpoint distributions and color factors. Use positive spin magnitudes for 303 and signed helicities for 208.
- **Lines 284–294.** Put the factorials inside a single denominator, write the fields as normal ordered with an explicit subtraction scheme, and refer to the normalized coefficient $Z$ in §8 of this report. A vanishing regular part of a singular propagator is not $G(x,x)=0$. With a group of bodies distinguish mass of the cut from sum of individual masses.
- **Lines 301–309.** The integral triangle test does not give the full invariant spin singlet rule. Three spins $1/2$ satisfy the triangle inequalities and the integral test with weights $2,2,2$, but have three ends and no singlet. The paper gives the parity condition separately. Add this example so the closing sentence of the abstract inherits the qualification.
- **Lines 314–324.** One marked site has no off-diagonal partner. This count therefore does not assign it pair mass. That fact alone says nothing universal about the gravitational response of a one-particle wave packet with a background. Say which limiting operation removes the background in II.
- **Lines 351–365.** A non-null view $e$ makes $N\cap e^\perp$ a line for maximal null $N$. It need not be a different line for every different view. Choose a null line $L\subset N$, and two distinct negative lines $e_1,e_2\subset L^\perp$ in the signs of this section. Both intersections equal $L$. Replace “a different line for different views” by “a line which can vary with the view.” This is a useful instance of a shared record.

<a id="s7"></a>

## 7. One Network Behind Matter and Curvature

**Source** — `active_network.tex`, 36 pages. **Recommendation** — Keep as a technical paper. Make the reconstruction at rest the main result. Give the inverse problem for waves its own proof appendix before taking it as the interpretation of fluctuations.

### 7.1 The best bridge to the foundations

Lines 283–325 and 394–421 are worth slowing down for. At fixed marked sites, fixed kernel and positive factors, the table is much more constrained than a generic graph. An observer who only knows the row and column sums loses information. An observer who knows the table can test whether it could have arisen in the stated geometry. That is a precise example of your original question about which distinctions survive a rendering. Put the inverse test in the abstract.

Give the reader the following derivation before the likelihood. Set $a_i=m_i+q_i,\ b_i=m_i-q_i,\ M=\sum m_i$. With zero total charge both totals are $M$. Every edge incident on $i$ consumes either a row or a column there, never both. So the mass of all entries avoiding $i$ is exactly $M-a_i-b_i=M-2m_i$. A complete positive off-diagonal solution for $n\ge3$ needs **every $m_i<M/2$**. The prose “no body has half” is logically weaker. The neutral triple $(6,3,1)$ has no body with exactly half but is impossible. At equality a boundary table may exist with extra zeros. Two sites are a separate case. This edit propagates into Count, Vertex and the reference-selection analogy.

Then separate three reconstructions.

1. **Given sites and margins.** The Hessian of the log-factor objective on a variation $(u,v)$ is $\sum_{i\ne j} M_{ij}(u_i+v_j)^2$. For $n\ge3$ the only zero direction is the reciprocal rescaling. This short calculation makes the uniqueness transparent.
2. **Given the full table.** The directed ratios must close on triangles. The reciprocal squared geometric means must pass the stated Lorentzian Gram signature and rank test. This is much stronger than matching the margins. Give one table that passes one test and fails the other. Take three sites with forward cycle entries 2 and reverse entries 1. All net charges vanish, the undirected sizes are identical, yet the two cycle products are 8 and 1. It cannot be the static factorized table.
3. **Given proper densities.** Line 323 explicitly fixes the coordinate measures $\mu_\pm=(\rho\pm\rho_q)\sqrt h$. Specify the background integration measure in that formula. Giving the scalar $\rho$ first and solving for the volume form at the same time is a different nonlinear problem. Count line 142 currently reads as though it solves that problem too. State integrability, positive total and the precise kernel hypotheses used for continuum scaling. In particular the diagonal singularity is integrable in three dimensions but the kernel is unbounded.

The same half threshold appears in the boundary barycenter problem. Here it is a capacity limit on a bipartite graph. There it is escape of a minimizer to infinity. This is a good correspondence. To upgrade it to a common mechanism, exhibit a map intertwining the two objectives or their stationary conditions. The equality of two thresholds alone permits many inequivalent objectives.

### 7.2 What a fluctuation can tell you

Lines 443–468, 536–608. I would make “The other networks are waves” the most carefully qualified proposition in the paper. It claims a local surjection, which would be interesting even if no unique wave can ever be recovered.

- Define the target as **off-diagonal** tables and state whether the masses include the diagonal terms and the contributions from motion in “Relations in any motion.” The zero diagonal is a feature of the reference configuration. Nonnegative self-relations arising at second order can change how measured masses are held fixed.
- Write the linear map on compactly supported metric and electric-flux variations, the allowed constraint and gauge conditions, and its finite-dimensional target. Choose finitely many admissible test functions with independent images. Apply the ordinary inverse function theorem to their coefficients after proving differentiability of the elliptic solutions. Say whether support refers to the freely specified perturbation or also to the solved fields.
- In line 601 the phrase about odd and even terms needs a signed radial parameter along a line through the pole, an analytic expansion, and the singular factor explicitly separated. Explain why the displayed radial equation admits no surviving smooth modes. Include a check at $n=4$, where the dimension is 5, consisting of two position parameters and three independent cycles, with no extra symmetric size parameter. At $n=6$ there is exactly one extra size parameter.
- A local surjection does not identify a physical probability law on waves. A Poisson law on tables weights preimages only after one supplies a conditional distribution or a measure on the fields. This distinction matters for lines 604–606. Even a zero-mean first variation does not give a specified second-order bias.

**Suggested replacement** for the claim after the proposition.

> In a neighborhood of the reference table, the stated perturbations can realize the changes in its off-diagonal entries. The table retains only finitely many measurements of the fields. The count gives weights to those measurements. Recovering a distribution over wave configurations would require additional information.

Lines 735–755 make the $1-1/n$ and early-time dynamical claims do too much work in a few sentences. Give the product initial state, symmetry class, Hamiltonian, regularity of $U$, observable and order of the remainder. Compare the second and fourth time derivatives for two particles explicitly. A smooth bounded interaction does not automatically justify a Newton singularity. Keep the factorial moment $\langle n(n-1)\rangle$ distinct from a gravitational source law for a generic quantum state.

### 7.3 A compact test that would help both the mathematics and the writing

Publish a four-site example containing the marked points, positive factors, predicted masses, charges, Gram spectrum, a triangle product, the fitted factors modulo scale and one perturbed table. Use the same points in the count figure. The reader should be able to reproduce a failure as well as a success. Say explicitly when a conformal map of the real sphere is allowed and when a unitary transformation preserving its additional complex structure is required. The former can forget data the latter preserves.

<a id="s8"></a>

## 8. Einstein’s Equations from Counted Relations

**Source** — `active_count.tex`, 17 pages. **Recommendation** — Substantial revision. Lead with the exact conditional equivalence and the round cut bound. Fix the counting formula before further circulation.

### 8.1 A falsifiable normalization error

**Correct now.** Compare Count 151–172 with Network 329–349 and Vertex 281–297. Let $B_{ij}=2G_{ij}/\epsilon$ off the diagonal, $B_{ii}=0$, with margins $a_i=k_i^+$, $b_i=k_i^-$. Define

$$
 Z_{ab}=[x^a y^b]\exp\!\left(\sum_{ij}B_{ij}x_i y_j\right)
 =\sum_{N:\,\mathrm{margins}=a,b}\prod_{ij}\frac{B_{ij}^{N_{ij}}}{N_{ij}!}.
$$

A matching of **labelled** plus and minus ends instead gives the permanent of the matrix with repeated rows and columns,

$$
 W_{ab}=\left(\prod_i a_i!\,b_i!\right) Z_{ab}.
$$

Network distinguishes these in its proof. Count calls the weighted number of ways both the coefficient and the permanent. The elementary coefficient bound applies to $Z$. Applying it to the labelled $W$ as written can fail by an arbitrarily large amount.

**Small reproducible check.** Choose three equidistant sites, absorb the common weight into units so $B_{ij}=1$ off diagonal and take all six margins equal to 3. The three clockwise entries can all be $j$, the other three $3-j$, $j=0,\ldots,3$. Thus

$$
 Z=\sum_{j=0}^3\frac1{(j!)^3((3-j)!)^3}=\frac7{27},
 \qquad W=6^6Z=12096 .
$$

The minimum of the claimed coefficient objective is attained at $x_i y_j=3/2$ off diagonal. Its value is $9(1-\log(3/2))=5.350814$. I get $\log Z=-1.349927$ and $\log W=9.400630$. The upper bound fails for $W$. The conditional table probabilities survive because the missing factor is constant **at fixed margins**. It is not constant when comparing different matter content.

**Fix.** Use $Z$ everywhere the coefficient bounds appear, or add $\sum_i\log(a_i!b_i!)$ to both bounds on $\log W$. Distinguish the fitted Poisson *mean* from a most probable integer table. Nonintegral means cannot themselves be a table of counts. Add the strict interior hypothesis for the finite maximum likelihood estimate. Counts of zero give boundary fits and $\log k$ needs a convention.

### 8.2 A more consequential issue with “the action is the logarithm”

At the fitted margins,

$$
 \sum_{ij} M_{ij}/\epsilon=\sum_i a_i=\sum_i b_i=K .
$$

So the bulk expression identified with this sum is **constant at fixed total count**. The position dependence in the minimized coefficient bound lives in the logarithms of the fitted endpoint factors. Removing those terms erases exactly the dependence one might hope to explain. Keep the Legendre transform, source insertions, normalization and ensemble in the headline. A useful exact identity is

$$
 \log Z=K-\sum_i a_i\log x_i^*-\sum_i b_i\log y_i^*
 +\log\Pr_{*}\{\text{specified margins}\}.
$$

It follows by factoring the independent Poisson probabilities with means $B_{ij}x_i^*y_j^*$. This also identifies the origin of the finite-size correction without any asymptotics.

Two further distinctions matter.

- The integral of $R-2|e|^2$ vanishes pointwise on the source-free punctured geometry of part (a). Part (b) uses smooth sources. To equate the integral to a nonzero sum over punctures, specify an excision or smoothing prescription, use boundary terms, and remove the divergent same-site contribution. Demonstrate it for two ends. Network 337 acknowledges the subtraction. It belongs in Count's statement.
- Two unconstrained real integration fields with a cross kinetic term have an indefinite Gaussian. Use the conjugate contour of Network 345, a mode cutoff, normalized expectation and normal ordering at each site. For $L=-\Delta+3/4$, $L^{-1}=G/(4\pi)$, the quadratic action $\int\bar\psi L\psi/(2\pi\epsilon)$ gives covariance $\epsilon G/2$. The **rescaled** insertions $2\psi/\epsilon$ give $2G/\epsilon$, as Network 349 notes. The unscaled insertions in Count 168 differ by an overall factor at fixed degree. Specify which correlator equals $W$ and which equals $Z$. A positive real metric saddle and a convergent conjugate-field integral need a separate account of the contour.

### 8.3 Where all ten equations actually enter

Count 200–237, Network 633–645. Keep the following argument intact. For the exponential image of the rest plane through $x$, the second fundamental form vanishes **at the center**. Gauss gives ${}^{(3)}R(x)=2G_{\mu\nu}u^\mu u^\nu$. If every such observer obeys ${}^{(3)}R=16\pi T(u,u)$, the quadratic form of $G-8\pi T$ vanishes on the open timelike cone by homogeneity. Polarization determines all components. For signature $(-+++)$ the cosmological term requires ${}^{(3)}R=16\pi T(u,u)+2\Lambda$. State the factor of two.

What requires a new law is applying the scalar count to all these local slices. The matching of a metric jet to a conformally flat jet does not produce a positive network with the specified margins, the kernel's boundary conditions, or compatible counts in boosted frames. A local curvature scalar uses two derivatives. An inverse elliptic operator also uses the rest of the domain. One cannot infer its local count solely from equality of two metric jets. In particular, show how stresses and fluxes arise in $T(u,u)$ for radiation or matter under tension. In line 207 they enter as the given stress tensor. A continuum phase advance is also generally nonintegral. Call it an expected count, and specify the sampling and coarse graining.

**Replacement title** — *Counted relations on a time-symmetric slice and an observer formulation of Einstein’s equations*.

**Replacement abstract core**

> For conformally round time-symmetric data we represent mass and charge by the margins of a positive table. A conditional Poisson model recovers its factorization in the interior of the feasible region. We postulate the resulting scalar curvature law on each observer’s local rest slice and prove that this postulate is equivalent to the Einstein equation with the specified stress tensor. A separate spherical calculation bounds the mean crossing count for a prescribed counting time.

Line 206 also assumes the focal signs, amplitudes and half frequency. The damped sum checks out. Write $1/[2\sin(\chi/2)]$ unambiguously. Show a neighboring frequency and identify which additional symmetry rules it out. Lines 186–198 classify invariant **polynomials of fixed degree on representatives**. Products have rescaling weights on projective lines. Weyl's theorem neither assigns positive probabilities nor excludes invariant ratios and other nonpolynomial observables. State precisely which class the uniqueness claim quantifies over.

Lines 241–269. Replace the wedge bracket used as a “symmetric product” by two symbols. On repeated input the evaluation of a two-form is zero, whereas the determinant of $\theta(v)$ generally is not. Define the metric by polarizing $-\det\theta(v)$. Keep the exterior contraction for the action. State coframe nondegeneracy, complex versus real variations, reality conditions, allowed polynomial operations, boundary conditions and equivalence modulo exact and characteristic forms. A tetrad plus chiral connection already carries significant geometrical structure.

### 8.4 The strongest result in this draft

Lines 351–391. The spherical bound is easy to inspect and rewarding. Setting $A_1=q_+c_-$, $A_2=q_-c_+$, the excess over the squared sum in line 373 is exactly

$$
 r-(\sqrt{A_1}+\sqrt{A_2})^2
 =\left(\sqrt{q_+q_-/\rho}-\sqrt{c_+c_-\rho}\right)^2 .
$$

Print this identity. It shows why saturation occurs at a stationary sphere. Give the neutral Misner–Sharp version beside it. Mark $2\pi r$ as the stipulated duration unless a physical clock is shown to realize it. On a one-sided projective surface specify whether a crossing means a lift, a chosen connecting path or mod-two intersection. Endpoints alone cannot give an inside/outside cut there. A mean number equaling a quarter-area in these units is a valuable identity. Identifying it with the logarithm of a state dimension also needs a state measure. Preserve the caveats in lines 391 and 399–403 in the abstract.

<a id="s9"></a>

## 9. Unitarity in Response to Records

**Source** — `active_held.tex`, 23 pages. **Recommendation** — Keep the record/instrument distinction and the clock geometry. Give each a separate theorem. Let the black-hole and gravitational proposals appear as applications with stated extra premises.

### 9.1 Three different maps that deserve three names

Lines 151–178 are a good place to make Aethic reasoning precise. Put the following three objects on one page and keep the same symbols in Paradox.

| Question | Operation | What is guaranteed |
|---|---|---|
| A particular outcome was obtained | $C_r\rho C_r^\dagger/p_r$ for $p_r>0$ | Conditional update, generally nonlinear after normalization |
| A measurement took place, outcome unread | $\sum_r C_r\rho C_r^\dagger$ | Trace-preserving channel if the effects sum to identity |
| The apparatus and record are retained coherently | $V\psi=\sum_r C_r\psi\otimes \vert r\rangle$ | Isometry, extendible to a unitary with an initialized apparatus |

The proposition assumes unitary segments and a nontrivial projective measurement. The conclusion “without a record the evolution is unitary” comes from the first assumption. No-record alone is not a proof that there is a closed, reversible evolution in the chosen arena. In the precise single-projector-time model the nonzero branches remain orthogonal under the common later unitary, so the unread entropy for pure input is exactly the Shannon entropy. Keep the inequality for a stated generalization. Line 178 should require a conserving dilation to claim energy conservation. An isometry alone gives norm conservation. For example a unitary bit flip changes the energy of a ground state in a nondegenerate two-level system.

Line 162 needs the partial marker of I. If the two environmental states have overlap $s$ in magnitude with $0<s<1$, the cross term is attenuated, not eliminated. A perfect record requires distinguishable alternatives. A quantum eraser restores conditional fringes in complementary subensembles. The unconditional screen marginal is unchanged by a trace-preserving operation on the remote marker. Specify whether “can be stated” means orthogonal now, potentially measurable with some error, or recoverably encoded in a larger system. This is a necessary bridge from the Aethic rule to the continuous marker metric.

### 9.2 The extra data that select a clock

Lines 182–196, 246–272 and 471. The three constructions are attractive. The heading suggests a classification by the number of fixed events. The hypotheses do more.

- In (a) there is pointwise action on the plane and trivial action on the quotient, followed by selection of a future timelike translation. Setwise stabilization of infinity alone also permits Lorentz transformations and dilations.
- In (b) an ordered transverse pair and a **centralizer** condition select a dilation direction up to rate and orientation. The generator also fixes a sphere of events, as the proposition already says. “Two marked endpoints” and “exactly two fixed events” are different counts.
- In (c) one chooses a positive plane and asks for the central flow of its stabilizer. With no marked event, the plane is still data. A return period for projective events need not be the spinor return period.

Replace “With two there is exactly one” by “A transverse pair determines a central one-parameter subgroup of its connected stabilizer. Orientation and a unit for its parameter select a clock.” Distinguish a fixed plane of a group action from a physical trace left by a detector. Give a map or say that the identification is an additional model postulate. A global positive-frequency statement should use the stated free massless solution space, a specified norm and treatment of zero modes. The sign condition $E_X\ge0$ and the analyticity class do real work. Mere continuation to a domain does not by itself prove a uniform boundary norm bound. Show the estimate or cite the theorem supplying it. A thermal restriction of the chosen vacuum needs assumptions on state and region [4].

### 9.3 Two places where the paper can become more distinctive

**Diagrams.** Keep the free field in changed variables at 315–339. If an individual interaction vertex can disappear on changing field variables, any ontology of vertices needs to say what is invariant. This is the best internal check on Vertex. In 341–350 give the graph calculation in one line. With $E$ edges, $V_i$ internal vertices and $k\ge1$ fixed external vertices of a connected graph, the relative winding count is $E-V_i=b_1+k-1$ when the target supplies a single integer winding. Explain the topology of the deleted edge and why the propagator on the cover leads to the claimed image sum. The rank calculation alone cannot set the dynamical weights.

**Time.** Lines 456–473 correctly motivate a conditional Schrödinger equation with decoupled clock, a constraint and covariant clock readings. A classical cancellation of rest and pair energies on a particular configuration does not supply a quantum constraint, a clock Hilbert space or an ideal time observable. Make this a proposed realization. For part (c) supply rank-one preparation, memory registers, subsequent interaction model and conditioning.

**Gravity.** Lines 477–503 finally make two alternatives distinguishable. For two branches on each mass, print the four phases $\phi_{ij}$. A separable phase law has $\Delta=\phi_{00}+\phi_{11}-\phi_{01}-\phi_{10}=0\bmod 2\pi$. For an equal input superposition and purely diagonal unitary the concurrence is $|\sin(\Delta/2)|$, by the determinant of its $2\times2$ coefficient matrix. Supply $\Delta$ for each prescription and the status of any direct interaction and which-path trace. A single shared geometry forbids entanglement only if it yields product evolution under the stated conditions. This would make a more informative research target than a general assertion that gravity counts only records.

<a id="s10"></a>

## 10. What the Information Paradox Forgets

**Source** — `active_paradox.tex`, 25 pages. **Recommendation** — Reframe before circulation. The finite-dimensional comparison is informative. The present claims about a single evaporating hole are considerably stronger than the derivation.

### 10.1 Separate the five implications

1. **Kinematics.** Lines 166–174. For a pure bipartite state, the room bound follows from Schmidt rank. With radiation dimension $k$ use the stronger $1/\min(k,W)$. Local changes to the other system leave the marginal invariant for trace-preserving operations with outcomes unconditioned. A selected outcome is different.
2. **Detailed balance.** Lines 202–220. Summing transition probabilities in the two subspaces gives the stated ratio given the equal weighting, initial ensembles, time reversal and the correct reversed channel. Define the reversed quantum's momentum and helicity, and separate gross absorption from net absorption with stimulated emission. The Planck denominator shown is bosonic. The $1/W$ final bound in (e) applies to the uniform mixture of beginnings and a specified rank-one output, not to a given pure initial state.
3. **Thermodynamics.** The analytic continuation factor and black-hole first law are inputs. The infinitesimal ratio yields the derivative of a smoothed log density under those inputs. Unitarity alone does not imply a finite state space, the exponential area law, or a unique endpoint. The proof begins by giving $W$ states. Reverse the sentence in the summary at line 474 that makes finiteness follow from unitarity.
4. **Copy model.** Lines 230–261 give a clean moment formula under full collective unitary invariance and support on the symmetric subspace. These are independent physical hypotheses. Distinguish output $\mathbb E\,\mathrm{Tr}(\rho_R^N)$ from the moment of an individual fixed radiation density and from $\mathrm{Tr}[(\mathbb E\rho_R)^N]$.
5. **History.** A family of typical states at successive factorizations of a Hilbert space gives a Page-shaped benchmark. A trajectory of one system requires an evolution law, a preparation class and a prescription for the emitted subsystem. The fixed circuit illustrates compatibility. It cannot establish that the gravitational dynamics samples this family.

### 10.2 A two-copy example that should appear in the paper

For $k=W=2$, $d=4$, each of the following preparations has the same single-copy mean $I_4/4$ and is invariant under interchange of copies.

| Preparation | Expected radiation SWAP |
|---|---:|
| Prepare the same unknown computational product basis vector twice, chosen uniformly | 1 |
| Prepare the same unknown Bell basis vector twice, chosen uniformly | $1/2$ |
| Draw a pure vector with the unitary-invariant measure and use that same vector twice | $4/5$ |
| Draw two independent pure vectors from that measure | $1/2$ |

The first two rows also obey $P_{12}\rho_2=\rho_2$. They distinguish the role of full unitary invariance. The fourth row is invariant under **conjugation** by a swap, but fails the left-action condition. Explicitly $P_{12}I_{16}/16\ne I_{16}/16$. It shows why ignorance of copy labels alone is insufficient. The third row is the draft’s symmetric-projector model. That model works for its premises. This is the cleanest answer to the question of what the records select and what additional prior enters [1, 2].

**A missing hypothesis at 267–277.** For a common de Finetti measure the family needs consistent restrictions $\mathrm{Tr}_{N+1}\rho_{N+1}=\rho_N$. Take all copies $|0\rangle$ for odd $N$, all copies $|1\rangle$ for even $N$. Every left permutation condition is satisfied. The one-copy restrictions disagree. Add consistency or explicitly inherit the preceding symmetric-projector family, for which it can be proved directly. With the compatible family the purity argument is good. “One common latent pure state” is the statistical conclusion. It does not establish the physical preparation of gravitational replicas.

**A new interpolation worth adding.** In the common Haar-unitary setting let two normalized starting vectors have squared overlap $c$. The two-copy twirl is $aI+bF$, with $F$ the whole swap. Its trace and swap trace give

$$
 a=\frac{d-c}{d(d^2-1)},\qquad b=\frac{dc-1}{d(d^2-1)} .
$$

Taking the trace with the radiation swap gives

$$
 \mathbb E\operatorname{Tr}(\rho_{R,1}\rho_{R,2})=
 \frac{k(W^2-1)+c\,W(k^2-1)}{k^2W^2-1}.
$$

This includes both endpoints in line 498 and predicts the entire interval **for that stated ensemble**. Independent starts with mean $c=1/d$ give $1/k$. At $k=256,W=8$ the endpoints are approximately 0.003845 and 0.128843. The quoted numbers are sensible. Call the observable a SWAP expectation or purity when identical, not entropy. The second Rényi entropy is minus the log of purity. A circuit of finite depth need not be a perfect second design. Publish the gates, initial states, partition, seeds if any, times, covariance between successive kicks, and residuals. Compare a nonmixing circuit as a control. Separate “distinct preparations” from “a record of a difference.” A flag attached outside an unchanged pair of systems need not alter their reduced SWAP expectation.

### 10.3 The most important consistency test anywhere in the black-hole branch

Lines 331–358 and 493. The proposed meeting $V$ can be nonisometric. The formula $w(o)=\|VC_o\Phi\|^2$ has denominator

$$
 Z_{\mathcal I}=\langle\Phi|\sum_o C_o^\dagger V^\dagger V C_o|\Phi\rangle .
$$

When the instrument $\mathcal I$ changes, this can change too. A trace-preserving instrument **before** a filter does not make the composite trace preserving. On a full input space, asking the success weight to be invariant under every preceding unitary forces $V^\dagger V$ to be scalar there. A dimension-reducing map cannot obey that with a positive scalar on the whole larger space. A restricted code or restricted operations may help.

Try the smallest example. Use a Bell pair and let the partner be mapped by $V=\langle0|$. With no intervention the normalized outer state is $|0\rangle$. With a bit flip on the partner before $V$, it is $|1\rangle$. Even the success norms are equal. This demonstrates a real difference between conditioning on success and an unconditional channel. It does not establish a usable signal in the proposed spacetime. It requires the paper to state which interventions are allowed, when the success is known, and what a distant observer can condition on.

Line 354 already flags the nonadditivity and line 356 entertains an outside effect. Move both into the opening summary. At $r=2,f=1$, the draft's coarse question gives $1/10$ and its fine test gives $1/4$. Draw the two instruments. If the coarse event really is the union of fine events in one recorded experiment, additivity is required. If the apparatus differs, exhibit it and state which refinement comparison is inadmissible. The Aethic proposal has a chance to contribute here precisely because it asks what counts as the same record. It needs a criterion independent of which probabilities came out [3].

### 10.4 The endpoint and the scope of the evidence

Lines 382–455 and 490–493. A count in a small mass interval, a density of states and an integer dimension cannot all be $W$ without a conversion. For the neutral formula $e^{4\pi M^2/\hbar}-1$, the limit at zero is zero. The pure-endpoint calculation previously used **one** remaining state. Separate a possible discrete vacuum of weight one from a continuum of excitations, give the bin width and normalization, and state which enters each ratio. For the charged formula write

$$
 \log W=S_++\log(1-e^{-(S_+-S_-)})+\text{normalization}.
$$

The extra derivative is negligible at large gap and important near degeneracy. This explains why an exact finite-energy continuation of the earlier formula and an exact subtraction cannot simply be asserted together. Distinguish the eternal bifurcation sphere in 164, the collapse model, and a late-state approximation. State what is traced at each step.

**Replacement closing sentence**

> An exchangeable model of a common unknown preparation gives the Page moments under our invariant prior. The role of a physical horizon in selecting that prior, and the consistency of successive interior and exterior measurements under our proposed meeting rule, remain open.

<a id="s11"></a>

## 11. Active Space, A Pocket Guide

**Source** — `active_short.tex`, 6 pages. **Recommendation** — Rewrite the last three pages. The first half already knows what a pocket guide should do. It invites the reader to perform a calculation. The second half asks the reader to accept answers even the long papers qualify.

### 11.1 Page-level changes

| PDF page | What to retain | Specific revision |
|---|---|---|
| 1 | The dark detector, frame, alignment and pixel. | Give the experiment before the glossary. Introduce “centrade” only when marking an axis changes a calculation. |
| 2 | Shared adjustment, the $3/4$ demand, and the terminal-refinement argument. | The table gives squared radii. Show the radii too. At $\pi/2$ each is $1/\sqrt2<3/4$. Label $D$ a normalized area before the valuation theorem. |
| 3 | The two lifts, $a=1/\sqrt2$ and third reference. | Add one picture of the paired endpoints and a marker of intermediate strength. Cross-link directly to Event. |
| 4 | The explicit three-component vector and the manual check of its norm. | Move the black hole to a sidebar with $0<\vert Q\vert <M$. Keep one physical question about a source, with a two-term state and one lost overlap. |
| 5 | The point-source limit and a single graph of the transfer. | Give the density prescription and a three-row empirical comparison. Move the second pole to a short open question. |
| 6 | The four-record partitions at line 246. | Lead with this exercise. Replace the series of yes/no verdicts by three results, three inputs and three unresolved experiments. |

The lack of figures in this six-page guide is particularly noticeable given how much work the diagrams do in the long papers. Reuse the port drawing from I and the chord picture from Event with fewer labels. For the galaxy page, plot $U_p(t)$, $1/t$ and the horizontal asymptote 3, then add just one resolved example with its own $C$. Put a visual mark on what is measured, what the model takes in, and what comes out. Keep green references, but use words as well as color.

### 11.2 Wording I would replace immediately

| Location | Suggested text |
|---|---|
| 45–49 | “A localization frame specifies the anchor, reference, calibration and questions that can be resolved. The chosen reference is a distinguished line in the model. A detector pixel that fired fixes a record cell in that frame.” |
| 139 | “For a nonzero final amplitude we may normalize the conditional state. Its conditional expectation loses the overall amplitude. The probability of that record still depends on the amplitude.” |
| 149–161 | “In the symmetric spin-half trap considered in II, the spin direction enters the momentum density while the scalar energy density is isotropic.” |
| 171–188 | “The point law has a flat outer speed. Extended disks retain a calculated profile factor. Assigning masses by the volume-density rule gives a reported 22.9 km/s error. The same calibration source gives 22.7 for the empirical relation.” |
| 195–197 | “The second pole produces a linear term in a stereographic chart. Reading it as redshift requires an optical prescription. The natural scale disagrees with our galaxy calibration and the static clustering fit remains poor.” |
| 211–216 | “Small systems in a much larger host leaf have suppressed point-law corrections. On a finite visible disk a normal exists. A continuous normal cannot be extended over the entire projective disk.” |
| 227–236 | “A particular class of lowest modes has an overlap kernel. The counted network gives a conditional observer formulation of the Einstein equation. The unknown-state model gives Page moments with explicit preparation assumptions.” |
| 237–240 | “A reference change can reset one body's potential coordinate. The flux is invariant. Whether an electron's physical interaction arises this way remains open.” |

### 11.3 A possible opening for a genuinely useful pocket guide

> A detector is bright with either route open and dark with both. What changed? In the model, the routes now have to satisfy **one demand with one adjustment**. Two responses of equal size and opposite phase can each meet the demand on their own. Together their sum is zero, so the same adjustment can meet only the zero demand.
>
> The missing response has a place to go. A second exit reverses one sign. For a balanced device the two admitted areas, in units of the original area, are $\cos^2(\delta/2)$ and $\sin^2(\delta/2)$. They add to one. Calling those areas probabilities takes a further argument about which ways of subdividing a record count as the same experiment.
>
> Now mark one route. The marker may be hard to read or easy to read. How much of the phase comparison survives, and where can the lost distinction be found? Active space proposes a geometry in which both questions can be asked of the same underlying data.

Move the rest of the program into a final reading map. The short piece earns its place if someone who has never heard the vocabulary can finish it, calculate a nontrivial result and state one thing that would falsify a physical interpretation.

<a id="s12"></a>

## 12. Decisions for the whole series

### 12.1 Settle the objects before settling the vocabulary

The latest collection has moved away from the tentative proposal of Entry 1001. I 171–179 now expressly distinguishes the frame from the line it contains. I think this is productive, provided the other papers adopt the same choice. I would retain it for this revision. It preserves the old axis intuition and still lets the author discuss changing a whole frame without changing that one line.

| Term | Recommended type | Test of correct use |
|---|---|---|
| Aethus or information state | Facts and admissible refinements | What is fixed, and which comparisons are allowed? |
| Rotrade structure | The available structured data, locally $(\mathcal A,D)$ | Which operations and invariants exist before choosing a report? |
| Centrade | In the local model a complex line $\ell$ represented by a real projective eigenvector of the cubic | Is it negative, positive or null, and what operation distinguishes it? |
| Reference | A negative line in the chosen sign convention | Does its orthogonal complement have the required definite signature? |
| Localization frame | $C=(U,a,\mathcal F,\mathcal O)$ as defined in I | Can two apparatuses share the same reference but have different resolution? Yes. |
| Localization | Establishing or changing the frame | What is transported and what stays fixed? |
| Reduction | The map $\pi_{C,k}$ | Can the proposed output be computed from the specified input? |
| Rendering | Its attained report space or geometry | Which differences of input are lost? |
| Determinate node | An endpoint fixed to a record's resolution | Which cell of the reduction is known? |
| Stored trace | Physical correlations with another system | Are records orthogonal, partial, recoverable, or conditioned upon? |

A centrade in I is an axis in a particular representation. A fixed twistor plane, a node of a record and a source location are not automatically objects of the same type. Held 122, 153 and 219–221, Vertex 317 and Short 45–47 need a shared sentence. I would use “A held node may supply an anchor for a localization frame. In models where this selects a distinguished line, we call that line the centrade associated with the node.” For a null line the generator is nilpotent, and a periodic angular tilt is unavailable. For a non-null line the orthogonal complement also has fixed projective lines under the tilt. “The distinguished axis” is safer than “the only thing held fixed.”

**Notation that would prevent real mistakes.** Reserve $E_T$ for a paired event, $P$ for a twistor plane, $\mathcal R$ for a record, and $B$ for the trace pairing. Give a sign-convention box in IV and Vertex. Distinguish $G_N$ from the chord kernel $G_{ij}$, $W$ as a dimension from a weighted matching sum or density, the particle mass from a background source mass, and $\ell$ from $\ell_i$. Always write inverse products using parentheses or fraction bars. Several formulas such as “$1/2\sin(\chi/2)$” are needlessly ambiguous.

### 12.2 Six connections to keep separate until they are derived

| Repeated theme | Established connection | Missing step |
|---|---|---|
| Selection and probability | Under a sampling model the selected reference maximizes a likelihood. | A distribution over actual frames, a prior, and dynamics that make physical records obey that sampling model. |
| Geometry and spin | The lift has both sign and phase reductions. The marker changes a joint-state metric. | A physical identification of detector degrees of freedom and spatial rulers with those reductions. |
| Gravity and records | Vertical stationarity can make an upstream first variation descend. | Which variations survive, why the needed variations lift, and how conservation works across a changed base. |
| Geometry and gravity | A balanced lift list removes a first-harmonic obstruction on the cover. | A finite action whose reference changes transport both metric and sources as needed. |
| Graphs and fields | Conditional count means have a Green-kernel factorization. Wick expansion reproduces normalized coefficients. | A compatible stochastic process for changing observers, fields and time. |
| Black holes and information | Shared unknown preparation plus symmetry gives Page moments. | Why a physical history has those state weights and gives additive probabilities for all admissible recorded tests. |

This is where I would restore the force of the author's original question. If a proposed identification fails, the residual is often meaningful. The extra phase-sensitive term in §4.2, the centered two-particle phase in §9.3 and the odd-in-angle part invisible to §6.2 are three examples of distinctions that one measurement loses and another might recover. None needs rhetorical claims about a complete theory.

### 12.3 Make one comparison genuinely new

If I could commission one mathematical follow-up, I would choose the comparison of the real and complex selection functionals. Work on the lift sphere with a marked complex structure $J$, fix the same list and weights, and write the Hessian difference at a balanced reference. In direction $u$, for normalized weights,

$$
 \left.\frac{d^2}{dt^2}\left(C_{\mathbb C}-2C_{\mathbb R}\right)\right|_{0}
 =2\sum_i w_i\,\langle Ju,z_i\rangle_{\mathbb R}^2 .
$$

Here $C$ denotes the weighted costs in §4.2, with the factor $1/5$ restored in the example. A perfectly balanced list can have a very anisotropic second moment. Thus a first-order agreement about the background need not imply agreement about its resistance to a tilt.

A particularly simple pair of tests uses four equal weights on $\{\pm e_1,\pm e_2\}$ and $\{\pm i e_1,\pm e_2\}$. Both sums vanish at the origin. In direction $u=e_1$ the additional second derivative is 0 in the first case and 1 in the second. Their phase-quotient ray histograms are identical. Their spatial event reports differ. Specify the same oriented perturbation in both experiments. The two lists are related by a unitary transformation, so moving the perturbation together with the lists would erase the contrast. One needs a calibrated fixed direction.

**One more exact check.** Use $m$ equally weighted phases $z_j=e^{2\pi ij/m}e_1$ on the same ray and perturb along the calibrated real $e_1$. For every $m\ge3$ the first moment vanishes and the second moment in this real two-plane is isotropic. The product of the $m$ complex factors can nevertheless be taken explicitly. With $q=\tanh t$, the identity $\prod_{j=0}^{m-1}(1-qe^{2\pi ij/m})=1-q^m$ gives

$$
 C_{\mathbb C,m}(t)=2\log\cosh t+\frac{2}{m}\log(1-\tanh^m t).
$$

Thus $C_{\mathbb C,4}-C_{\mathbb C,6}=-t^4/2+O(t^6)$. One spin ray, equal first moments and equal quadratic response still leave a distinction at **fourth order**. The chosen orientation matters. Rotating the polygon by $\theta$ changes the last logarithm to $\log|1-e^{im\theta}\tanh^m t|$. This is a simple calculation a reader can perform without assuming a matter model. It identifies an explicit comparison that a phase-blind report cannot predict.

If I could commission one empirical follow-up, I would choose a **resolved gas redistribution** test using independent gas maps, the present mass convention and no velocity tuning. A small residual correlated with a specific kernel response, predicted before seeing the velocities, would do more for the physical program than another internal fit of the same 132 curves.

### 12.4 Editorial and authorship recommendations

The strongest prose is the concrete question followed by the exact map and a counterexample. The weakest is a succession of short declarations that change the meaning of a noun. “One event,” “the light,” “the hole,” “the count,” “the metric,” and “the background” each denote several different objects. Give the reader one sentence saying which one is meant whenever the mathematical type changes. In particular replace an unqualified “is” by the actual relation. A quantity can *equal* a number, *represent* a state, *determine* a class, *be consistent with* a phenomenon or *be proposed as* its explanation. These are different conclusions.

For each paper use a 120–180 word abstract with one question, two explicit inputs, one result and one limit. The repeated status-of-the-program paragraph can become a two-line series note. In the rendered first pages of Network, Paradox and Vertex the abstract and series material occupy much of the page. Move the chronology to the end. Keep the author's distinctive questions. Move the most arresting “big reveal” sentences to after the assumptions that make them intelligible.

**Suggested disclosure, to adapt only to what actually happened**

> The research questions, interpretive framework and selection of problems arose from my own work, including the dated journal entries identified below. I used language models in mathematical exploration, drafting, code development and criticism. The accompanying record distinguishes earlier conjectures from proposed derivations, identifies calculations checked independently of their original implementation, and gives the surviving limitations. I take responsibility for the claims in this version.

Only use the sentence about an accompanying record once it is actually linked. State per paper which systems were used and what the author checked personally. Distinguish rerunning the same script, reimplementing an identity, inspecting its analytic proof and independent expert review. Agreement among models is not a count of independent referees. I 1175–1181 and III 714–721 already provide a reasonable basis. When giving history, preserve the author's distinction between the 2024 active-space motivation for interference and the articulated Bloch-arena proposal in early 2026. Cite the exact dated versions when available. I did not inspect those earlier deposits here.

**On originality.** Do not sell a known ingredient as new. Give a two-column comparison to the nearest cited prior construction and state the incremental claim as a specific map, theorem, restriction or measured discrepancy. I would investigate priority for the exact combination of the event split with matched recovery, the cubic contact integral, the inverse characterization of the charged network and the specified projected-source test. I would not certify priority for any of them from this review. The original question of which distinctions become spatial can be intellectually worthwhile independently of a priority claim.

<a id="s13"></a>

## 13. Revision order and reproducibility

### 13.1 What I would ask the next editor to do, in order

| Pass | Files | Deliverable and acceptance test |
|---|---|---|
| 1. Correct shared mathematics | I, II, III, IV, Short | Search for every assertion of equality of selection actions and every claim of a universal point plateau. After revision the five-point example and the ring at $a=0.7$ should agree with all statements, including captions, abstracts and FAQs. |
| 2. Fix normalization and logic | Network, Count, Vertex | One convention for labelled and unlabelled counts. Recompute the bounds, exposed observables, variations and claims about entropy with that convention. Check the three-site example by hand. |
| 3. Separate gauge, records and dynamics | II, Held, Paradox, Short | For each categorical claim show the invariant measurement and the additional dynamical or ensemble assumption behind it. Include the cases of a shifted potential, a coarse versus a fine record and a nonisometric map. |
| 4. Give readers an entry point | Event, I, Short | Have a reader draw the two lifts, predict both detector areas and say which matching data recover a lift at another reference. If the reader needs the black-hole proposal to do this, the ordering is still wrong. |
| 5. Freeze what is to be tested | III, Record, IV | Distinguish a reconstruction of the historical search from a new forecast. Publish the planned scoring procedure and model predictions separately from the fitted sample. Document each cosmological distance and ruler calibration. |
| 6. Produce the release | All twelve | Build from a fresh directory, verify every cross-reference, and repeat the decisive calculations from a single manifest. Retain earlier versions with stable dates. |

The most important first edit is small. **Move the five-point test into the series itself.** It makes a constructive point about what the phase-sensitive geometry sees. If the proposed common action is right at a deeper level, it must explain the discrepancy under a specified change of variables, source transport or new physical assumption. An exact obstruction followed by a narrower successful theorem is a strong opening for further work.

### 13.2 What the supplied archive can reproduce

The PDFs let a reader examine the arguments. The archive does not yet let a reader rebuild the collection. I count **36 graphics calls naming 34 distinct assets** in the TeX. Those graphics are missing as separate source files. Eleven documents embed bibliography material via `filecontents`. A missing standalone `.bib` in those cases is expected. The inter-paper `xr-hyper` dependencies mean each target also needs the correct edition's auxiliary files. A single isolated compile will miss some references.

- **Recover the targets in Record.** In `active_iii_record.tex` 44–49 only I–III are loaded. I find `eq:metric2025`, `prop:hands`, `prop:hubble`, `prop:orbits`, `prop:plane`, `sec:hubble` and `sec:plane` in IV. When the current text is intended, define `\externaldocument[IV-]{active_iv}` with a matching reference macro and redirect just those references after checking their meanings. For historical assertions, cite the exact older edition.
- **Handle deleted labels explicitly.** Cases deserving a manual search through previous editions include `app:glance`, `app:table`, `fig:distance`, `fig:eventsrays`, `fig:rar`, `prop:discmarker`, `prop:eventmap`, `prop:grouping`, `tab:full` and II’s `prop:roundsource`. If the target is gone, supply its actual content in a historical footnote or name the archived result in words. Do not quietly substitute a similar theorem.
- **Build in stages.** Generate the auxiliary files in a clean shared build directory, run the bibliography backend for each relevant job, then rebuild the full set until external labels stabilize. Check the logs for missing files, unresolved names and multiply defined targets. Search the final PDF texts for `??` and click the links in the version delivered to readers. A numbered reference can still point to the wrong paper.
- **Release a minimal evidence package.** Include a per-paper manifest of source, graphics, data provenance and versions, code entry points, target table or proposition, units, expected values, tolerances and software environment. Examples already advertised are `active_space_checks.py` in I 1181 and `r520_leaf_law.py` among the programs at III 721. If data redistribution is restricted, supply retrieval instructions, version checks and the exact exclusions. Publish the model-selection history separately from the frozen prediction package. Archive the numerical values underlying every figure.
- **Treat the personal website as a versioned publication.** Give the reader a citation for each edition with author, title, date, version, permanent file URL and linked change log. Use unambiguous document and round identifiers. Make superseded texts retrievable. This also preserves the priority of the author's earlier questions without claiming that a timestamp validates a proof.

### 13.3 Independent checks that can be copied into one file

I ran the following with Python 3.12.16, SymPy 1.14.0 and SciPy 1.17.0. Save the block as `review_checks.py` and run `python review_checks.py` in an environment with both libraries. It checks the polynomial identities with exact arithmetic and uses numerical quadrature and a scalar root finder for the indicated examples. It takes no files from the authors' workflows. The two cost formulas, the ring integrand and the reduced Mellin integral are inputs. The code checks their consequences. It cannot establish those premises, reproduce an astronomical fit or validate a physical interpretation.

```python
from itertools import combinations_with_replacement
from math import pi, log, factorial as fac, atanh, cos, cosh, gamma
import sympy as s
from scipy.optimize import brentq
from scipy.integrate import quad

# Section 1.1. Eight real coordinates, determinant and orbit.
x = s.symbols("a b c d e f g h", real=True)
a,b,c,d,e,f,g,h = x
P = s.Matrix([[a,c+s.I*d],[c-s.I*d,b]])
v = s.Matrix([e+s.I*f,g+s.I*h])
X = P.row_join(v).col_join((-v.H).row_join(s.Matrix([-a-b])))
D = X.det().expand()
B = (s.trace(X*X)/2).expand()
R = s.det(s.hessian(B,x)/2)
J = s.hessian(D,x)
assert s.expand(J.det(method='domain-ge')+s.Rational(1024,3)*R*B*D**2)==0
p = [s.Poly(s.diff(D,i)*j,*x) for i in x for j in x]
rows = [[q.coeff_monomial(s.prod(m)) for q in p]
        for m in combinations_with_replacement(x,3)]
rank = s.Matrix(rows).rank()
print("Gram determinant, orbit rank", R, rank)
assert R == s.Rational(3,4) and rank == 56

# Section 4.2. Use x = tanh(t).
r = brentq(lambda x: 2*x+4*x/(1+x*x)-1,0,1)
print("round, complex", .25, r, atanh(.25), atanh(r))

# Section 4.4. Differentiate the equatorial kernel, then average.
def C(a):
    def kernel(t):
        y = a*cos(t)
        return 3*(1-a*a)/(1-y*y)**2.5-y*y*(3-2*y*y)/(1-y*y)**1.5
    return quad(kernel,0,2*pi)[0]/(2*pi)

for a in [0,.1,.3,.5,.7,.85]:
    c0 = C(a)
    print("ring", a, c0, c0*c0/9)

# Section 6.2. Reduced Mellin integral only. Truncate its decaying tails.
for alpha in [0,pi/4,pi/2]:
    def integrand(t):
        return cosh(2*alpha*t)/cosh(pi*t)**3
    numeric = pi**4/2*quad(integrand,-25,25)[0]
    exact = pi**3*gamma(1.5+alpha/pi)*gamma(1.5-alpha/pi)
    print("angle", alpha, numeric, exact)
    assert abs(numeric-exact)<1e-8

# Section 8.1. Three sites with margins (3,3,3) on each side.
Z = sum(1/(fac(j)*fac(3-j))**3 for j in range(4))
W = fac(3)**6*Z
bound = 9*(1-log(1.5))
print("Z, W, log Z, bound, log W", Z, W, log(Z), bound, log(W))
assert log(Z)<bound<log(W)
```

The first output should be $3/4$ and 56. The two boost parameters should be about 0.255413 and 0.171503. At $a=0.7$ the fourth-power ratio should be about 0.867623. The last line gives a bound of 5.350814 between the two logarithms. Each of these is small enough to turn into a regression test in the relevant paper's own script.

<a id="s14"></a>

## 14. External sources used for specific checks

These are focused comparisons for the revisions above. They cover assumptions, definitions and the observational inputs most likely to change how a reader evaluates the papers. They are not a systematic novelty search.

1. Caves, Fuchs and Schack, [*Unknown quantum states: The quantum de Finetti representation*](https://arxiv.org/abs/quant-ph/0104088). Use for exchangeability, extendibility and the distinction between a mixture of products and a specific pure-state prior in §10.
2. Page, [*Average Entropy of a Subsystem*](https://arxiv.org/abs/gr-qc/9305007). Compare the ensemble and observable in the entropy calculation before attributing a conclusion about a particular evaporating state to a typicality result.
3. Bousso and Stanford, [*Measurements without Probabilities in the Final State Proposal*](https://arxiv.org/abs/1310.7457). A reason to test the full sequence of measurements in §10. It is a challenge to answer for this particular model, not a verdict on every proposal involving a final condition.
4. Crispino, Higuchi and Matsas, [*The Unruh effect and its applications*](https://arxiv.org/abs/0710.5373). A reference for which field, state, trajectory and detector enter the thermal response discussed in §9.
5. Gomes and Guariento, [*Hamiltonian analysis of the cuscuton*](https://arxiv.org/abs/1703.08226). Check the treatment of the homogeneous sector and constraints before generalizing the volume-clock interpretation in §4.3.
6. Mistele and colleagues, [*Indefinitely Flat Circular Velocities and the Baryonic Tully-Fisher Relation from Weak Lensing*](https://arxiv.org/pdf/2406.09685). See the inference procedure and **Table 2** for the lensing comparison in §4. A comparison to the original shear statistic would answer a different question.
7. Lelli, McGaugh and Schombert, [*SPARC: Mass Models for 175 Disk Galaxies with Spitzer Photometry and Accurate Rotation Curves*](https://arxiv.org/abs/1606.09251). A starting point for specifying the input mass models, sample and galaxy identifiers. The exclusions, source mappings and held-out scores in these drafts remain the authors' own analysis.
8. Brout and colleagues, [*The Pantheon+ Analysis: Cosmological Constraints*](https://arxiv.org/abs/2202.04077). Use when specifying supernova data, calibration, nuisance parameters and covariance in §5.
9. DESI Collaboration, [*DESI DR2 Results II: Measurements of Baryon Acoustic Oscillations and Cosmological Constraints*](https://arxiv.org/abs/2503.14738). Compare the radial and transverse definitions, the compressed quantities and their correlations with the proposed static observer map in §5.
10. Atiyah, Dunajski and Mason, [*Twistor theory at fifty: from contour integrals to twistor strings*](https://arxiv.org/abs/1704.07464). Use to distinguish the standard incidence construction from the extra choice of a marked view and a galactic plane in IV.

**My recommendation to the author.** Make the next public result the shortest one a skeptical reader can verify and a sympathetic reader can build on. Event gives that reader a concrete theorem. Paper I explains why it matters. The most revealing new calculation would be to derive the phase-dependent second variation from a specified physical record. The most revealing new observation would be a frozen source-redistribution test. Each could fail in an informative way. Neither requires the reader to decide the fate of the whole program first.
