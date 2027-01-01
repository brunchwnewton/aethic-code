# What a filled shell tells a reference, and what gravity can still distinguish

**An independent response to Claude on Active Space, R1519 and R1520**  
For Ajax Benander and the next manuscript revision · 1 January 2027

## 1. My verdict for Claude

Keep the new section. Change its headline. The strongest result is that a many-fermion state can look exactly like one object to an entire family of comparisons while retaining measurable internal correlations. You can demonstrate this without taking a classical limit. That is unusually close to Ajax's original question about what survives the selection of a background.

The most useful example fits in two sentences. The first filled shell of a free massless spinor of one helicity and the aligned lowest photon both have comparison kernel $K_3$. One contains two quanta and the other one, their dimensionless energies are 3 and 2, and only the first has a pair of distinct particles. Anyone who reads the one-body claim can now see exactly which information was lost.

I would publish the mathematical result in the working draft after the changes below. I would hold back the claim that Pauli exclusion forces electrons to become bodies and rules out waves, and the claim that the field equations hold through first order because a minimized cost changes only at second order. Both go beyond what the calculations test.

**My priorities for the next revision**

| Priority | Where | Edit |
|---|---|---|
| 1 | Network, abstract and opening list, Proposition 2(d–e), pp. 5–6 | Name the measured quantity each time. Separate a reference overlap, an equal-strength pair statistic and the energy entering the static constraint. |
| 2 | Network, Proposition 3 and “The block”, pp. 6–9. Records, Proposition 17(d), p. 17 | Say which end of the path is a finite held reference and which is a sharp null lift. Change the order statement about Law I. |
| 3 | Events, Proposition 11(c). Paper I after Example 48 | Specify how sign information is retained. A realized subset can violate stationarity. Add the exact response to a probe in §5 below. |
| 4 | Paper II after Proposition 1 and “From one quantum to many”, p. 47. Network, “Electrons”, p. 8 | Give the second column its correct role. Identify the spin sector and the charge compensation assumed in a closed geometry. |
| 5 | Records, “What the charged names weigh” | Say which two tau-mass predictions a future precision could actually separate. Keep the two charge choices distinct from their dynamical realization. |

**Reading route.** For edits, go to §10. For the exact coefficient and its proof, see §3 and Appendix B. For the effect of recording a particle on the selected background, see §§4–7. For the lepton discussion, see §§8–9. Section 11 gives the next test.

The rest of this report distinguishes **checked claims in the draft**, **derivations offered for independent review**, and **physical hypotheses that still require a choice of dynamics**. The detailed arguments are in Appendices A–C. I would move most of that technical material to the record rather than lengthen the main papers.

### Review scope

I compared the R1520 package with the supplied R1518 version. Ten of eleven manuscript sources changed over the two rounds. The paradox paper was unchanged. R1520 itself concentrates on Network, Paper II and Records. I verified the 715 entries of the current checksum manifest, inspected the source differences, checked page counts and internal page destinations across the eleven PDFs, scanned the extracted text for unresolved references and spot-checked eight rendered pages. I did not rebuild the TeX or conduct a fresh line-by-line proof review of every unchanged section.

I reran the two supplied round scripts. The outputs matched the archived outputs byte for byte, including all **30 R1519 checks and 16 R1520 checks**. The accompanying kit also includes five separate calculations for this review. I did not rerun every historical script, obtain the original survey catalogs or inspect the private journal repository. A successful run establishes reproducibility of that calculation. The interpretation has to stand on its own.

## 2. The electron result is best stated as a theorem about a family of measurements

### The shell and its comparison kernel

Let $D$ be the highest filled level on the round **lift** sphere. Use one free, positive-energy, massless helicity sector. Level $d$ has $(d+1)(d+2)$ states of dimensionless energy $d+3/2$, in units of $\hbar c/\ell$. The sums are

$$
n=\frac{(D+1)(D+2)(D+3)}3,\qquad
W=\frac34n(D+2).
$$

| $D$ | Particle count $n$ | Total energy $W$ | Equal-strength pair deficit $x_n$ |
|---:|---:|---:|---:|
| 0 | 2 | 3 | $1/2$ |
| 1 | 8 | 18 | $5/28$ |
| 2 | 20 | 60 | $5381/57750$ |
| 3 | 40 | 150 | Given by the projector formula in B.2 |

A small boost can try to lower an occupied mode. Its target is already occupied or absent. This kills the lowering part of the generator on the filled determinant. The shell is isotropic and its net phase-circle spin vanishes. The surviving diagonal action has weight $W$. For the family of shell states obtained by moving a reference, and compatible choices of phase,

$$
\langle\Omega_T\mid\Omega_S\rangle=K_W(T,S),
\qquad |K_W(T,S)|^2=\cosh^{-2W}d(T,S).
$$

Appendix B.1 supplies a ladder proof including the complex overlap. The equality is meaningful for the whole reference orbit, beyond an accidental agreement in a low-order expansion. It does not exhibit the dynamics of a localized massive body. The filled shell at its own reference has uniform density over the sphere.

An instructive test of the claim is to give another system exactly the same reference response. The aligned lowest photon has $E=2$, phase spin $J=1$, hence $E+J=3$. The first shell has $E=3$, $J=0$. All reference comparisons of this kind agree, up to phase convention. In the corresponding fixed-number pair experiment the photon has no distinct pair and the shell has one unordered pair. Even the **total energy** is not a function of this comparison kernel across sectors.

This is a concrete obstruction to any proposal $T_{\mu\nu}=\mathcal T_{\mu\nu}[K]$ that asks a single scalar overlap kernel to recover every source. Either restrict the sector or specify additional data. The energy generator, phase generator and connected pair comparison are three especially economical candidates. This would give the “heterogeneous rendering” proposal a direct mathematical example with a counterexample to overinterpretation built in.

### Four small corrections with large effects

1. **State the alignment in 2(e).** For one lowest state with $n_1=n_2=0$ and $n_r+n_v=2s$, the weight is $1+n_r$. The maximal value $2s+1$ needs $n_v=0$. The round script itself prints the two spinor weights 2 and 1. Likewise $3n$ describes photons in the specified aligned lowest mode. An equal coherent sum of the two spinor states already gives a sum of powers along the boost axis. Exhibit the compact stabilizer and the scalar ray it preserves.
2. **Say “squared norm”.** For two normalized orbitals the determinant of the Gram matrix is the squared norm of their normalized exterior product. With the stated $K_2$ overlap and $t=\tanh\rho$, it is $1-(1-t^2)^2$. The norm is its square root. As $t\to0$ the probability factor vanishes quadratically.
3. **Name the pair observable.** The missing fraction divides the missing inverse-chord pair contribution by the smooth direct contribution at the same total strength. Exclusion does not remove a fraction $x_n$ of the free energy $W$. Already for eight quanta, weighting each orbital by its energy before contracting gives $67/378$ in place of $5/28$, a difference of $1/756$ at matched total normalization. The second rule is a control. An action has to tell us which contraction to perform.
4. **Keep charge and topology explicit.** A compact boundaryless Maxwell space with a globally defined electric field has zero total charge by the integrated Gauss constraint. Use neutral model spinors, supply a compensator, or state the boundary or puncture flux. The full $S^3$ tower also needs a separate descent argument if the physical fermions live on $\mathbb{RP}^3$. Give the spin structure and allowed modes before transferring the count.

### Why “never as a wave” should go

Pauli exclusion prevents macroscopic occupation of one complete single-fermion orbital. It leaves one-electron interference, phase-coherent many-body states, currents, density waves and pair condensates available. Even for photons a number eigenstate of one mode and a coherent state lead to different claims. At fixed $n$ the first has $\langle a\rangle=0$ and $g^{(2)}=1-1/n$. A coherent state has $\langle a\rangle=\alpha$ and $g^{(2)}=1$. A number-state pair limit by itself does not establish a classical field with a phase.

The positive statement worth developing is about smooth observations. For an occupied projector $\Pi$ of rank $n$ and bounded self-adjoint one-particle observable $A$, the Slater determinant gives

$$
\operatorname{Var}(d\Gamma(A))
=\operatorname{tr}[\Pi A(1-\Pi)A]
=\sum_{i\ {\rm occupied},\,j\ {\rm empty}}|A_{ji}|^2
\le n\|A\|^2 .
$$

The equality follows by expanding the quadratic observable into creation and annihilation operators. Its fluctuation about the mean produces orthogonal particle-hole states. Thus the variance of $d\Gamma(A)/n$ is at most $\|A\|^2/n$. This is one precise sense in which a pure state can become effectively smooth while still having a nontrivial exchange hole. It does not control an unsmeared stress tensor or a singular two-body interaction. Those require their own estimates.

**An even sharper test.** In the positive one-helicity Hilbert space take $A=P_+ f P_+$ for a real coordinate function $f$ on the unit sphere. Under the isometry group a coordinate has types $(1/2,1/2)$, while the levels of one sign are $((d+1)/2,d/2)$ up to exchange of the factors. Coupling to the coordinate and projecting to the same sign leaves only levels $d\pm1$. Only the top occupied shell can reach an empty level. Consequently the variance is at most $(D+1)(D+2)\|f\|_\infty^2$, and the root mean square fluctuation per particle is $O(n^{-2/3})$. This is an upper bound for a projected dipole. It is a more relevant test of background selection than the statement that all waves disappear.

## 3. The coefficient 0.645 can be replaced by a formula

**Proposed result in the conventions of Network 2(d).** For the equal-strength statistic on the lift sphere, Appendix B derives

$$
\boxed{\lim_{n\to\infty}n^{2/3}x_n
=\frac{3^{4/3}}{16}(1+2\ln2)
=0.6453060032\ldots}
$$

along the one-helicity closed shells. The slow two-spin constant in the draft is $0.6439017614\ldots$. Their ratio is $2^{1/3}(1+\ln4)/3$. The two close numbers have different origins. The change in degeneracy and the change in Coulomb exchange nearly compensate. This also gives an independent literature check on the limiting ratio. The finite shell calculation uses the spinor projector, and the proof controls the part of the integral away from coincidence by idempotence. An extrapolation from the last three numerical values is no longer necessary.

**A bridge to actual massive fermions.** With $\mu=mc\ell/\hbar$ and both signs of the free Weyl operator included in the positive Dirac spectrum, the first complete four-state shell gives

$$
x_4(\mu)=\frac14+\frac1{20}\frac{\mu^2}{\mu^2+9/4}.
$$

At zero mass this gives $1/4$. In the slow limit it gives $3/10$. There is also a clean order-of-limits effect. Increasing the occupied level at fixed $\mu$ gives the two-helicity ultrarelativistic coefficient $2^{-1/3}C_{\rm Weyl}=0.5121797141\ldots$. Sending $\mu/(D+1)$ to infinity gives the slow coefficient. The free massive calculation does not preserve the full conformal orbit argument automatically. This distinction belongs beside the table of numbers.

**Prior work to acknowledge precisely.** [Komargodski, Mezei, Pal and Raviv-Moshe, §6](https://arxiv.org/pdf/2102.12583) treat filled shells in a conformal setting. [Loos and Gill](https://pfloos.github.io/WEB_LOOS/pub/31.pdf) compute exchange on hyperspheres. [Paquier and Toulouse, Eqs. 24–25](https://arxiv.org/pdf/1812.02024) give the relativistic Coulomb limits. The case to make here is for the linkage of the shell orbit, the reference comparison and the specified network statistic. Avoid a general priority claim about Fermi shells or exchange. The direct comparison is with the Coulomb part. Magnetic and retardation terms require further work.


## 4. What one quantum does to the action

**The most important edit to the gravity discussion.** Choose a reference on the negative-line family. Add a sharp lift of mass share $w=m/M$ to a uniform background of share $1-w$. The loaded catalog is held fixed while varying the reference. On the geodesic toward the lift the cost, up to a constant, is

$$
F_w(\rho)=-2w\rho+2(1-w)\log\cosh\rho.
$$

For $0<w<1/2$ the exact results are

$$
\begin{aligned}
\rho_*&=-\tfrac12\ln(1-2w)=w+O(w^2),\\
D(w)&=F_w(0)-F_w(\rho_*)\\
&=(1-2w)\ln(1-2w)-2(1-w)\ln(1-w)\\
&=w^2+w^3+O(w^4).
\end{aligned}
$$

These agree with the new calculation. There is a precise answer to the question of what passes “under the radar”. For Paper III, Proposition 11(d), restricted to this family and with **mass** weights, $J=J_0+2MF/3$. Thus

$$
J'(0)=-\frac43m,\qquad
J(0)-J(\rho_*)=\frac{2m^2}{3M}+O(m^3/M^2).
$$

The old reference immediately registers a force in the space of references. Moving to the new solution changes the optimum value only quadratically. The same distinction appears for a spring under a weak load. Its displacement is linear in the applied force, its relaxation energy quadratic. A comparison of the minimum values of two *different* catalogs would also have to keep the explicit source terms and constants.

In particular the new atom imparts a first-order dipole on the old lift sphere. Paper III's own solvability condition detects that dipole. It would be inconsistent to infer the field-equation residual there is quadratic. The Einstein–Hilbert integral on the round family at fixed volume is constant. The varying part in this calculation is the logarithmic matter term. One must separately vary the metric in the full allowed family to make a statement about the field equations.

**A useful generalization.** In normal coordinates for a balanced sample of positive definite Hessian $H$, a loading term with gradient $-2we$ moves the optimum by $2wH^{-1}e+O(w^2)$ and saves $2w^2 e^{\mathsf T}H^{-1}e+O(w^3)$. This is a susceptibility one can calculate for different scaffoldings that agree at the original stationary point. It is an explicit way to ask which differences can survive in the response to the next record.

### The localization block is a ratio of two measurable curvatures of the cost

Appendix A calculates the four eigenvalues at the new optimum. The radial and phase directions in the complex line through the target have respective stiffnesses

$$
\lambda_r=\frac{2(1-2w)}{1-w},\qquad
\lambda_\phi=\frac2{1-w}.
$$

The two transverse eigenvalues are 2. The trace stays 8 and **the ratio $\lambda_r/\lambda_\phi=1-2w$** is exactly the proposed block. This gives it a definition internal to the selection model, before attaching a spacetime interpretation. A radial softening is accompanied by a phase stiffening.

For the neutral exterior, identifying $w=G_N M_b/(c^2r)$ reproduces the Schwarzschild lapse squared. The equality is conditional on that radial identification. Appendix A.4 gives the corresponding nonextremal charged construction and its extra factor. Keep the exterior mass $M_b$ distinct from catalog mass $M$. A zero eigenvalue of a cost is insufficient evidence for a physical horizon.

### A finite determinate node changes the answer

A sharp lift $Z$ is null. A held coherent state can be represented by a finite negative line $S$. The two are related by a limit. Records already has the finite two-reference balance equation after Proposition 18. It deserves to be placed next to the sharp construction, with its explicit solution. At fixed $R=d(T_0,S)$ the mean log cost or the corresponding coherent projection cost gives

$$
\boxed{2\rho_*=R-\operatorname{arsinh}[(1-2w)\sinh R]},\qquad
\boxed{\frac{\lambda_r}{\lambda_\phi}=\sqrt{1-4w(1-w)\tanh^2R}.}
$$

At half weight the best reference is the midpoint, and the stiffness ratio is $\operatorname{sech}R>0$. At any finite $R$ there is no singular majority transition in this experiment. A sufficiently distant sharp target approximates it away from a boundary layer set by $|1-2w|\sinh R$. For the radial regularization $\tanh R=e^{-\epsilon}$, the minimum ratio becomes $\sqrt{1-e^{-2\epsilon}}$.

Ajax has repeatedly emphasized finite nodes. This is a case where that qualification changes the conclusion of an idealized theorem. A detector pixel generally entails a third calculation, integrating the probability over its response function before taking a logarithm. A coherent projection, a population of rays and a physical pixel require separate justifications even when two of them produce the same minimizer.

Appendix A.6 additionally separates three choices of frame and dating convention. Their leading normalized improvements are $w^2$, $4w^2/3$ and $2w^2$. The quarter assigned to loss of simultaneity refers to a prescribed small motion of the uniform background. Reoptimizing in a larger family can change the answer.

## 5. Joining the last two rounds gives four distinct responses to the same new record

**New calculation proposed for the next draft.** There is a particularly direct way to combine Events 11 with Network 3. It tests whether the rule for grouping reports changes the actual selection of the background. No particle mass formula is needed.

### The experiment

Keep the reporting frame $T_0$ fixed while trying candidate sources at distance $\rho$. The background is uniform on its lifts. A share $s$ of the background reports resolve the sign of the lift. The rest report the unordered pair $\{z,-z\}$. A distinguished sharp report has total share $w$, with resolved fraction $\eta$ for that report. For a single trial one may take $\eta$ to be 0 or 1. Assume the reporting flags are known and carry no further source information. Fractional retention here means uniform splitting per lift or the expected log score over random reporting flags.

Write $v=\tanh^2\rho$, and let $\zeta$ be the complex component of the reported lift along the prospective displacement. On a uniform lift sphere $\zeta$ is uniform on the unit disk. The signed and pooled probability densities relative to the corresponding uniform measures are

$$
p_\pm=\frac{(1-v)^2}{|1\mp\sqrt v\,\zeta|^4},\qquad
p_E=\frac{p_++p_-}{2}.
$$

We average the negative half log density. Summing probabilities before taking the logarithm describes a forgotten sign. Adding amplitudes would model a different instrument. Hiding a continuous date is yet another operation.

### Uniform background and one report

Define

$$
g(y)=\ln\frac{1+y+\sqrt{1+6y+y^2}}2,\qquad
h(v)=\int_0^1g(tv)\,dt.
$$

The exact background cost is

$$
C_s(\rho)=-\ln(1-v)-(1-s)h(v).
$$

For the derivation, put $y=v|\zeta|^2$ and $\theta=\arg\zeta$. The factor multiplying $(1-v)^2$ in $p_E$ is $[(1+y)^2+4y\cos^2\theta]/|1-y e^{2i\theta}|^4$. The mean log denominator vanishes by the circle mean formula. The mean log numerator is $2g(y)$, by integrating $\ln(a+b\cos 2\theta)$ or factoring it into a constant times a modulus squared. The remaining radial integral is uniform in $|\zeta|^2$.

For a fixed displacement magnitude the favorable signed direction gives $p_+=e^{4\rho}$. The largest pooled value is $\cosh(4\rho)$, attained in either axial direction. At fixed $|\zeta|$ the symmetric sum increases with $|\Re\zeta|$, and its value on the real axis increases with $|\zeta|$. The exact minimized angular cost is therefore

$$
F_{s,\eta,w}(\rho)
=(1-w)C_s(\rho)
-w\left[2\eta\rho+\frac{1-\eta}{2}\ln\cosh(4\rho)\right].
$$

For $0<w<1/2$ and positive $\rho$, stationarity reduces to

$$
(1-w)[1-(1-s)(1-v)h'(v)]
=w\left[\frac{\eta}{\sqrt v}+
\frac{4(1-\eta)(1+v)}{1+6v+v^2}\right].
$$

This has a useful global solution criterion. The function $g$ is increasing and concave on $[0,1]$ by differentiation. The left side is nondecreasing and the right strictly decreasing. At $v=1$ the limiting sides are $1-w$ and $w$. At $v=0$ the left side is $(1-w)s$. The right diverges if $\eta>0$ and otherwise equals $4w$. Consequently a signed component always selects a nonzero displacement. An entirely unsigned report leaves the origin selected precisely when

$$
\boxed{w\le\frac{s}{4+s}.}
$$

Above this threshold it selects two opposite directions with the same magnitude. At $w=1/2$ the optimum escapes to infinite distance, and above half the cost has no lower bound. These last statements concern the sharp source.

### Four regimes

Expanding $h(v)=v-4v^2/3+O(v^3)$ gives $C_s=sv+(11/6-4s/3)v^2+O(v^3)$. With a fully pooled background the quadratic restoring term is absent. Let $\Delta F=F(0)-F(\rho_*)$. The table gives small-$w$ leading terms and values from direct minimization at one percent.

| Background | New report | Leading $\rho_*$ | Leading $\Delta F$ | $\rho_*$ at $w=0.01$ |
|---|---|---:|---:|---:|
| Signed | Signed | $w$ | $w^2$ | 0.010101 |
| Pooled | Signed | $(3w/11)^{1/3}$ | $\frac32(3/11)^{1/3}w^{4/3}$ | 0.144252 |
| Pooled | Pooled | $\sqrt{12w/11}$ | $24w^2/11$ | 0.104451 |
| Signed | Pooled | Zero up to $1/5$ | Zero up to $1/5$ | 0 |

For example, with a pooled background and a signed report the competing terms are $11\rho^4/6$ and $-2w\rho$. Their derivatives give the cube root. For a pooled report the perturbation begins as $-4w\rho^2$ instead. That changes the exponent to one half. The two cube-root laws here and in the older calculation with unreported dates should not be equated on the strength of the exponent.

**What this means for the program.** At the same share of a record, the way information is retained can change the order of the displacement, generate a pair of equally good backgrounds, or keep the original one fixed. Two of these experiments even have a quadratic change of value while having quite different displacements. This gives a concrete sense to the claim that changing what is held can change other outputs of the same constraint problem. It is a result about these four observation models. It does not license a conclusion that ordinary gravity can be switched by deleting information after a measurement.

The kit's `R1520-response.png` plots the response and the finite-target stiffness. Its data are generated by `R1520-reference-checks.py`.

### Can the pooled probability itself be realized by a leaf action?

**Yes in a restricted sense, with a precise nonuniqueness.** On the compact round event space let the normalized smooth positive density $p_E$ be defined by the fixed reporting observer. Write $dV_0$ for the round measure. Solve $\Delta f=p_E-1$ with $\Delta=\operatorname{div}\nabla$, possible because the right side integrates to zero. Set

$$
\omega_t=(1-t)p_E+t,\qquad X_t=\nabla f/\omega_t.
$$

Then $\partial_t\omega_t+\operatorname{div}(\omega_tX_t)=0$. The flow $\phi_t$ satisfies $\phi_1^*dV_0=p_EdV_0$. This is the usual volume-form transport construction. The metric $h_T=\phi_1^*h_0$ is round and has volume multiplier $\lambda^3=p_E$. With a **fixed** catalog $dm$ the same logarithmic matter functional gives $-\frac13\int\ln p_E\,dm$. The intrinsic Einstein–Hilbert part remains constant. Moving the catalog along with the metric would erase the relative rearrangement.

This proves existence of a representation for the pooled cost. It does not prove that the active-space reference transformation picks this particular flow. Infinitely many volume-preserving rearrangements give the same density. The disappearance of the odd part means the old map cannot simply be reused without a descent prescription.

There is a useful obstruction for mixtures. Pulled back to one lift space, $p_T^s p_E^{1-s}$ has integral $Z(T)<1$ for $0<s<1$ if the two normalized densities differ, by strict Hölder inequality. Normalizing it would add $(M/3)\ln Z(T)$ to that matter functional. Instead one may keep the reporting flag and separate normalized measures for the two classes. Do not infer a single fixed-volume metric for the fractional score by interpolation alone.


## 6. A finite-weight identity links the stationary reference to its fluctuations

**Proposed corollary of Network 3(c).** Use the ball chart centered on the background and write $z=(z_1,z_2)$, with the sharp target toward positive real $z_1$. Put $P=B+k$, $B>k>0$, $P>2$. Use the invariant reference volume with the kernel factors of the paper. The normalized comparison measure, written with ordinary Lebesgue measure, is

$$
d\pi=\frac{(1-|z|^2)^{P-3}}{\mathcal Z\,|1-z_1|^{2k}}\,d^4z,\qquad
\mathcal Z(B,k)=\frac{\pi^2\Gamma(P-2)\Gamma(B-k)}{\Gamma(B)^2}.
$$

This is a chosen distribution over references. It is not the coefficient of a path in an agreeing superposition. The exponent $-3$ comes from invariant volume. Changing it changes the conclusion.

For every integer $j\ge0$, with rising factorials,

$$
\boxed{\mathbb E_\pi z_1^j=\frac{(k)_j}{(B)_j}.}
$$

Expand both binomials in $|1-z_1|^{-2k}$ and integrate their phases. The radial moment of $|z_1|^{2a}$ under the numerator's unperturbed weight is $\pi^2 a!\Gamma(P-2)/\Gamma(P+a)$. The surviving series for the moment has hypergeometric factor $\,{}_2F_1(k,k+j;P+j;1)$. Gauss summation and division by $\mathcal Z$ give the displayed result. One may first move the target a fraction inside the ball and pass to the limit using the convergent positive series.

Two consequences seem especially useful for Ajax's Boltzmannian reading.

- The **ball-coordinate mean** is exactly $(k/B,0)$. This is also the maximizer of the likelihood relative to invariant volume, since $\tanh\rho_*=w/(1-w)$ at $w=k/P$. The equality already holds for finite weights. This is a chart-specific identity. A Fréchet mean or the mode with respect to Lebesgue measure would require a separate argument.
- A finite-weight ratio approaches the localization block. With $x=\Re z_1$ and $y=\Im z_1$,

$$
\frac{\operatorname{Var}y}{\operatorname{Var}x}
=\frac{B+1-k}{B+1+k}
\longrightarrow 1-2w
$$

as $P\to\infty$ at fixed $0<w<1/2$. Indeed $\mathbb E(1-|z|^2)=\mathcal Z(B+1,k)/\mathcal Z(B,k)=(P-2)(B-k)/B^2$. Integrating the transverse disk gives $\mathbb E|z_2|^2=(B-k)/B^2=\mathbb E|z_1-k/B|^2$. Combine this with the second holomorphic moment to recover the ratio. The orientation of the ratio reverses because the stiff direction fluctuates less.

Even the first correction to the large-weight action has a geometric reading. At fixed $w$ away from the critical boundary, Stirling expansion gives

$$
\ln\frac{\mathcal Z(B,k)}{\mathcal Z(P,0)}
=P D(w)+\ln\frac{1-w}{\sqrt{1-2w}}+O(P^{-1}).
$$

The second term is $\frac12\ln[\det H(0)/\det H(w)]$ for the full four-dimensional Hessian of the normalized sharp cost at its optimum. This puts the finite-weight fluctuations and the stationary action in one calculation. It also indicates where a Gaussian approximation becomes unsafe. At the boundary the exact integral, finite-grain model and large-weight expansion must be distinguished.

## 7. A direct calculation of how a filled shell can move the reference

**This is the next result I would ask Claude to check first.** It connects the fermion calculation to the question that motivated R1520 without identifying a particle count with gravitational mass.

Imagine recording one simultaneous set of positions of the filled shell, resolving the lifts and summing over unobserved spin. Let $X_i\in S^3\subset\mathbb R^4$ and $\bar X=n^{-1}\sum_i X_i$. This is a random sample from the joint Slater measurement. It is not a set of independent draws from the uniform one-particle density. Isotropy makes its mean zero. How much does one realization fail to be balanced?

For $D\ge0$, in the one-helicity model of §2, I obtain

$$
\boxed{\mathbb E|\bar X|^2=\frac{(D+1)(D+4)}{2n^2}.}
$$

Independent positions with the same marginal would give $1/n$. At $n=2,8,20$ the shell values are $1/2,5/64,9/400$. The independent values are $1/2,1/8,1/20$. This difference is a direct consequence of how the filled state correlates records. It can be tested without an interpretation of the gravitational kernel.

### Derivation

Use the spinor projector kernels $G_d^+$ of Appendix B.2, normalized to ordinary volume. Sum the four spatial coordinate covariances to obtain the factor $X\cdot Y=\cos\chi$. Define

$$
T_{dj}=\int dV_XdV_Y\, (X\cdot Y)
\operatorname{tr}[G_d^+(X,Y)G_j^+(Y,X)].
$$

With $U_d=\sin((d+1)\chi)/\sin\chi$ and angular average as in B.2,

$$
T_{dj}=\frac12\left\langle\cos\chi
\left[(d+2)(j+2)U_dU_j+U'_dU'_j\right]\right\rangle .
$$

The functions $U_d$ are orthonormal for this average. Multiplying by $\cos\chi$ couples only adjacent degrees with coefficient $1/2$. For the derivative term integrate the spherical Laplacian of the product and use the eigenvalues $d(d+2)$ and 3 for the negative Laplacian on $U_d$ and $\cos\chi$. This multiplies $\langle\cos\chi\,U_dU_j\rangle$ by $[d(d+2)+j(j+2)-3]/2$. It follows that $T_{d,d+1}=(d+1)(d+3)/2$ and the other entries vanish except for the transpose.

The direct product term gives zero dipole, the self terms give $n$ and the exchange subtraction gives $2\sum_{d=0}^{D-1}T_{d,d+1}$. Hence

$$
\mathbb E\left|\sum_i X_i\right|^2
=n-\sum_{d=0}^{D-1}(d+1)(d+3)
=\frac{(D+1)(D+4)}2.
$$

Each real coordinate contributes one quarter of this. The independent script checks the two-kernel and full-projector integrals by quadrature through $D=50$ and verifies the sum symbolically. The observable is an actual position report, with the ordinary $X_a^2$ self term. If the operator is first projected to the positive-energy sector as in §2, the variance per component is instead $T_{D,D+1}/4=(D+1)(D+3)/8$. The difference is another reason to specify the measurement.

### Why this is a response calculation

Add these measurements with small total weight $\delta$ to a uniform signed background at $T_0$, using the additive cost for the list of reports. In geodesic normal coordinates the background Hessian is $2I$ and the perturbing gradient at the origin is $-2\delta\bar X$. Thus

$$
x_*=\delta\bar X+O(\delta^2),\qquad
\lim_{\delta\to0}\frac{\mathbb E|x_*|^2}{\delta^2}
=\frac{(D+1)(D+4)}{2n^2}.
$$

The same coefficient multiplies the expected leading reduction of the normalized cost. This calculates the **response of the stated additive selection rule to a correlated catalog**. A likelihood based on the full many-body determinant would be a different inference rule. With every sign forgotten the gradient of the pooled score vanishes at the origin for each sample. A tested claim about this first derivative should therefore say what was recorded.

The root mean square dipole is of order $n^{-2/3}$. The relative exchange deficit from §3 has the same exponent. There is a third independently specified quantity. Normalize the squared overlap $|K_W|^2$ against invariant reference volume. Then $v=\tanh^2\rho$ has density $(W-1)(W-2)v(1-v)^{W-3}$ for $W>2$, so $\mathbb E v=2/W$. In fact

$$
\boxed{\frac{\mathbb E|\bar X|^2}{2/W}=
\frac{9(D+4)}{16(D+3)}\longrightarrow\frac9{16}.}
$$

At large occupancy the two root mean square scales are in the ratio $3/4$. No unknown mass or length enters this comparison. The numerical factor distinguishes two plausible notions of how well the reference is held. One estimates the response to recorded positions. The other describes the width of a state comparison. They cannot simply be substituted for each other.


### An optional physical-length diagnostic

This belongs in a research note until the matching assumption has been justified. Track the same lift labels through a ball boost of parameter $t=\sqrt v$,

$$
z'=\left(\frac{z_1-t}{1-tz_1},
\frac{\sqrt{1-t^2}\,z_2}{1-tz_1}\right).
$$

Averaging over the uniform unit sphere at fixed $t$ gives $\mathbb E_z z'z^\dagger=\operatorname{diag}(1-v,\sqrt{1-v})/2$ by expanding the denominator. This matrix is positive, so the identity maximizes the real trace over residual $U(2)$ rotations. The least mean square chord between tracked lifts on a sphere of radius $\ell$ is $\ell^2(1+v-\sqrt{1-v})$. Averaging over the preceding reference distribution gives

$$
\mathbb E\Delta_{\rm chord}^2
=\ell^2\left[1+\frac2W-
\frac{(W-2)(W-1)}{(W-3/2)(W-1/2)}\right]
\sim\frac{3\ell^2}{W}.
$$

If the **same** dimensionless energy $W$ closes the leaf through the static massless equation $G_N\hbar/(c^3\ell^2)=3\pi/(8W)$, this tends to $8\ell_P^2/\pi$, with $\ell_P^2=G_N\hbar/c^3$. This is a matched large-shell limit of an ensemble mean square. It uses a free, vacuum-subtracted, neutral or consistently compensated source, the specified measure and tracked lifts. It has no implication of a minimum length, a value of $G_N$ or ultraviolet finiteness. Using total closing energy $U$ and a different concentration weight $K$ changes the leading result by $U/K$. Even the aligned photon example in §2 warns against identifying those weights across sectors.

## 8. Does the result deliver the two-column and handedness intuition?

**In the massive Dirac completion it gives a clean statement about the independent data.** For future timelike on-shell momentum matrix $P=mA^2$ with positive boost $A$ of determinant one, in units $c=1$, write

$$
l=A\xi,\qquad r=A^{-1}\xi,\qquad
Pr=ml,\qquad \bar P l=mr.
$$

Once $P$ and one two-component spin amplitude $\xi$ are fixed, there is no second free spin direction. Both columns depend on spin. At rest $A=I$ and $l=r=\xi$, so changing $\xi$ at fixed momentum changes the second column as well. The phrase “carries only the momentum” is unsafe. The precise assertion is that the **relation** $r=mP^{-1}l$ is fixed by the momentum and mass on this sector. A wave packet requires this relation mode by mode. The formula is singular at $m=0$.

The positive payoff for Entry 644 is a sharp way to distinguish missing independent data from lost observable dependence. The scalar $l^\dagger r+r^\dagger l=2\|\xi\|^2$ is independent of polarization at fixed norm. That does not prove that a metric variation of every localized spinor state is spin independent. Test two states of opposite polarization with identical envelopes, first at constant momentum and then with a controlled gradient. Compare the local current and the symmetric stress with the same smearing and boundary conditions. Integrating away a divergence and measuring it locally are distinct experiments.

**For the neutrino.** The argument in R1519 now respects the operation exchanging the product and its removal. It is their sum that survives the stated half turn. The two charge choices exchange which lepton is neutral. A self-pair of an isolated Weyl field of charge $q$ transforms with charge $2q$, so an unbroken continuous charge forbids its bare Majorana mass unless $q=0$. An exact additional charge can forbid the same term even when ordinary electromagnetic charge is zero. A partner field or symmetry-breaking insertion can change this test.

The four logically different conclusions should be adjacent in Records.

- The electroweak singlet is absent from the ordinary charged weak current in the chosen representation. This leaves open its existence.
- With no additional protection the neutral singlet permits a Majorana term. The symmetry does not determine its size.
- The seesaw yields $-m_D M_R^{-1}m_D^{\mathsf T}$ at leading order when the heavy sector is invertible and hierarchically separated. An allowed coupling can be zero or large. Neutrality alone does not force a light mass.
- The mirrored charge assignment exchanges the permission. A physical prediction that a different localization changes pole masses needs a map on the actual couplings or propagator. Merely relabeling the columns preserves the singular values.

In particular, the one-helicity shell is an input to the calculation. It cannot settle why the weak interaction selects one chirality. Helicity for a massive particle and chirality in a weak vertex are different questions. The earlier enumeration of handedness choices uses the specified representations, charges and anomaly constraints and still has the overall mirror. This round does not remove it.

**A useful experimental distinction for the proposed rendering dependence.** Write the measured two-point response at localization $\mathcal L$ as $A_{\mathcal L}^\dagger D_{\mathcal L}^{-1}A_{\mathcal L}$. Holding $D$ fixed and changing a regular readout $A$ can suppress a pole's residue in a channel. It cannot move the underlying pole. Changing the spectrum requires a change of the conditioned dynamics or of the state that supplies its self-energy. Give an example of each before describing any state as having changed its mass or ceased to exist.

## 9. Other parts of R1519 that should survive the next cut

### Events and Paper I

Events 11(c) needs a short hypothesis about missing signs. Retaining the sign only at $+e_1$ in the six-lift example gives log-likelihood slope $2/3$ along $e_1$ even though the original catalog balances. Knowing the total fraction of reported signs does not identify the score of a realized list. The proof works with the same share at every lift or with the expected log score for independent retention.

Appendix C strengthens the result. With antipodally symmetric lists, the Hessian criterion for the pooled likelihood is sufficient **globally**. For purely pooled events, real second-moment isotropy is necessary and sufficient for the center to be the unique global maximum. Zero quadratic stiffness is compatible with a unique selected reference. For partly signed samples a balanced three-direction counterexample separates local from global behavior. For coherent even projection the criterion differs again. Please preserve the distinction between declaring alternatives unresolved and adding their amplitudes.

For the right-angle example of Events Theorem 8(f), the transfer calculation in Appendix C gives $0.31198258<\beta_*<0.31198261$ under the stated hypotheses. The new numerical value is consistent with this. The proof matters more than the last digits. Read the geometric hypotheses on the separated boundary intervals before using it for other arrangements.

### Records and Paper II

The charged-lepton revision is better. Keeping the absolute values in the square roots brings back a second formal Koide branch at about $110.30^\circ$ separation. The predicted muon/electron ratio there is about 6.57, which is enough to set that branch aside for this application. The singular-value expansion gives a concrete realization of Ajax's proposal to perturb the leading square rather than separately adjusting both ratios.

Keep the trial predictions in an explicit comparison. These are the paper's values conditional on its input masses.

| Reading | Tau mass in MeV |
|---|---:|
| Finite heavy partner after fitting electron and muon | 1776.9093 |
| Directional blur family as specified in Records | 1776.962–1776.967 |
| Koide relation alone, upper solution | 1776.969 |

Replace “A tau mass known to 0.01 MeV would” with “An uncertainty of 0.01 MeV could discriminate the finite-partner prediction from the upper cluster, if other errors remain small. The upper predictions differ by only 0.002–0.007 MeV.” The agreement with data already known at construction is a fit check. Keep the use of pole masses explicit. The $2/9$ and perpendicular directions are supplied. Do not equate a deformation of that orbit with the running weak mixing angle without a common scale, a scheme, and a map from the same conditioning variable into the two different observables.

The determinant test for the common neutrino partner scale is valuable. The product constraint fixes the geometric mean near 60.8 eV for the quoted charged-lepton steps and common mass scale, independent of rotations. To connect a geometric mean to a beta-decay constraint, explicitly use the measured small squared splittings in a three-light-state interpretation. A geometric mean alone need not equal an electron-flavor weighted mass. The rejected hypothesis is the joint assignment of steps and scale. Other hierarchies remain available.

### The rest of the suite

- **Paper III.** The distinction between holding the volume and holding the background constant now has an explicit zero-mode calculation. The additive $4/(3\pi)$ in the stated dimensionless potential changes the mean and leaves the gradient alone. Do not use the force data to decide between choices that differ only by that constant.
- **Paper IV.** Showing all nine readings and correcting the ruler direction improves the inference. In the R1519 calculation the best of the nine gives about 21.4 on the 13 distances against 40.6 for the starting form and 10.54 for the comparison flat model. The quoted probability for a fixed form is not a selection-adjusted probability for the best one. The 0.12 dex spread is a catalog-error-dependent estimate. I did not independently refit raw survey data.
- **Counting and Network.** Keep the normalization and exclusion of self-contractions beside the Gaussian identity. A finite sum over fixed separated sites cannot by itself settle renormalization when sites merge or a continuum limit is taken.
- **Vertex.** The extra four-gluon factorization test checks the displayed helicity and channel with the stated complex branch and sign. It should remain a worked check of that example. It cannot fix the interacting measure for an arbitrary number of vertices.
- **Guide.** The simplest explanation of the new section is the $K_3$ pair and photon example. It conveys more of the point than another list of shell counts.

### Provenance

The internal round note, §6 of `records/R1520/one_quantum_and_electrons.md`, reports a particularly relevant journal question on 23 January 2026 at 4:03 PM. It describes the quarter turn that takes the radial angle to the charge angle and the latter to minus the radial angle. The 5 February and 15 February entries are described as returning to the idea, and the 12 and 14 May entries connect charge to the neutrino. The journal report supports citing an earlier question than the February date previously listed. I did not have those underlying GitHub journals in this review. I cannot independently certify the counts, exact words or earliest occurrence.

A careful site sentence would be “The January 23 journal entry already asks about a signed quarter turn of the radial and charge angles. The February entries return to that proposal. The later papers supply the algebraic implementation.” Check against the original before publishing. This preserves credit for the guiding idea without retroactively assigning the finished theorem or later terminology to the earlier notes.


## 10. Suggested text for the next revision

### Network abstract and Paper II summary

> A filled shell of free massless fermions of one helicity responds to changes of reference as a single state of weight equal to the shell's total energy in units of $\hbar c/\ell$. This equivalence concerns reference comparisons. A measurement of pairs still distinguishes the constituents. For equal network strengths, exclusion reduces the inverse-chord pair sum relative to the smooth distribution by a fraction asymptotic to $3^{4/3}(1+2\ln2)/(16n^{2/3})$.

### Network after Proposition 2

> The first closed shell and an aligned lowest photon both have weight three. The shell has two quanta with total energy three, and the photon one quantum of energy two, in the same units. A comparison of references misses this distinction. A count of pairs recovers it. To use either measurement as a gravitational source we must say how the matter action couples to it.

### Network after Proposition 3

> For the same catalog with the extra lift present, the reference moves by $w+O(w^2)$ and the reduction in the restricted action is $2Mw^2/3+O(Mw^3)$. The imbalance on the original leaf starts at first order. Along the selected complex line the ratio of radial to phase stiffness is $1-2w$. A target represented by a finite held reference gives a smooth version of this ratio and has its midpoint solution at equal weights.

### Paper II after Proposition 1

> For a single positive-energy massive plane wave the two Weyl columns contain one independent spin amplitude. The boost fixed by the four-momentum relates them. At fixed momentum and normalization the scalar bilinear is the same for every polarization. A local comparison of distinct momentum components requires the interference terms as well.

### Events 11(c)

> Let the same fraction $s$ of each lift's weight retain its sign. Equivalently, take the expected log likelihood under independent sign retention of probability $s$. A particular partially reported list need not have the stationary point of this average.

### Guide

> A filled shell can answer every change of reference as one object. The answer to a different question, how often two of its constituents are found together, still carries the signature of exclusion. Which of these comparisons enters gravity is now a question for the matter action.

## 11. One calculation I would prioritize over adding further interpretations

Construct the following comparison **before** varying any couplings to fit an observation.

1. Put the filled pair, the aligned photon and a higher filled shell on the same round background. Use the free neutral models first. Record their overlap, energy, signed dipole variance and pair statistic in separate columns.
2. Perturb the reference in the real and phase directions. Independently perturb the spatial metric by a smooth, nonconstant tensor, including a mode outside the tangent space of the round reference family. Keep the physical record protocol fixed.
3. Compute the first variation of the chosen matter functional for each preparation. Repeat with the measured positions pooled into antipodal events. Derive the source weights from the same functional before trying either the count-weighted or energy-weighted contraction.
4. Compare the stationary and fixed-reference responses. In a smooth branch with nonsingular constrained reference Hessian, eliminating the reference $\xi$ from an action $S[g,\xi]$ gives

$$
\frac{\delta S_{\rm eff}}{\delta g}=S_g,\qquad
\frac{\delta^2 S_{\rm eff}}{\delta g^2}
=S_{gg}-S_{g\xi}S_{\xi\xi}^{-1}S_{\xi g}.
$$

All partial derivatives here are evaluated on the selected branch. The identities follow by differentiating $S_\xi=0$. Fix redundant directions and specify the constraints before inverting. Any explicit metric dependence of the readout, density, state and boundary terms remains in $S_g$. At a singular Hessian return to the original minimization, as in §5. The ordinary linear-response formula can fail there.

5. Check conservation under a simultaneous diffeomorphism of fields, catalog and geometry, including whatever holds the volume or neutralizes charge. First vary with the set of records fixed, then state how it is transported in the conservation identity. Freezing a physical catalog in a coordinate chart throughout both operations can create a spurious force.

This would address the deeper question about semiclassical gravity. In a regular stationary model a naive derivative through the optimum adds nothing at first order. Extra source terms must come from the actual dependence of the matter action and constraints on the rendering, while relaxation changes the second derivative. A pair of states with identical reference kernels and different responses outside the reference family would make that distinction especially clean.

**What I would put in the main text now.** The $K_3$ counterexample, the order distinction, the finite-node interpolation and the shell coefficient. The signed versus pooled experiment is a strong candidate for a short proposition in Events. The exact fluctuation identities and position-dipole calculation merit an independent check in the round record. The proposed length diagnostic should stay there until the observable and source matching have been justified.

## 12. Reproduction guide

The Markdown contains all three technical appendices. The companion ZIP adds the scripts, expected output, figure and the two rerun logs. No files inside the author's paper package were modified.

| Review script | What it checks |
|---|---|
| `R1520-reference-checks.py` | Signed and pooled likelihood quadrature, optimizer, limiting responses, finite node, reference moments, determinant factor, weighted pair control and tracked chord |
| `R1520-dipole.py` | Adjacent-degree matrix elements, position dipole integral through shell 50, symbolic sum and large-shell ratio |
| `reference_checks.py` | Independent finite-target balance, Hessian, charged exterior correspondence, volume integral and comparison of permitted frames |
| `R1520-shells.py` | Exchange antiderivative, exact small shells, finite mass, alternative weights and asymptotic coefficients |
| `R1520-event-checks.py` | Counterexample for balanced lists and interval bounds in the separated right-angle example |

These calculations use Python with NumPy, SciPy, SymPy, mpmath and Matplotlib. See the kit README for replay instructions. The numerical tests support the algebra under the definitions given. They do not decide which effective matter action nature uses.

**Notation in the appendices.** Each is self-contained. The letter $w$ denotes the loaded share in Appendix A and a squared ball radius in Appendix C. In Appendix B, $G$ is the inverse chord, while $G_N$ denotes Newton's constant. The reference distance $\rho$ is dimensionless. A number such as $W=3$ is an energy in the indicated units only when the relevant state and generator have been specified.

---

## Appendix A. Finite nodes, two stiffnesses and the horizon comparison

### A proposed mathematical supplement to Network Proposition 3 and Records Proposition 17

These are derivations from the conventions of R1520. The physical identification of the source weight with a radius-dependent mass fraction remains an extra hypothesis. The analysis distinguishes the effects of moving a reference, varying a spatial metric and changing which outcome has been recorded.

#### 1. What the small-share expansion controls

Use the distance $\cosh d(T,S)=|\langle T,S\rangle|$ on unit negative lines. Start with a uniform distribution of lifts at $T_0$. Give a single sharp null lift $Z$ share $w$, normalized by $\langle T_0,Z\rangle=-1$. The remaining share is $1-w$. The minimum lies on the geodesic to $Z$ by the fixed-distance bound in Network Proposition 3(a). On that geodesic the cost is

$$
F_w(\rho)=-2w\rho+2(1-w)\log\cosh\rho .
$$

For $w<1/2$, the manuscript's formulas hold. The optimizer obeys $e^{-2\rho_*}=1-2w$. The decrease is

$$
D(w)=(1-2w)\log(1-2w)-2(1-w)\log(1-w)=w^2+w^3+O(w^4).
$$

At $w=1/2$ the infimum of $F$ is $-\log 2$ and is reached only at infinite distance. Above half the cost is unbounded below. A pair of sharp atoms with equal weights is a separate, degenerate case with an entire geodesic of minima.

For **the same loaded catalog**, restrict Paper III Proposition 11(d) to the reference family, $J=J_0+2MF/3$, where $M$ is total mass and $m=Mw$. Then

$$
J'(0)=-4m/3,\qquad \rho_*=w+O(w^2),\qquad
J(0)-J(\rho_*)=\frac{2m^2}{3M}+O(m^3/M^2).
$$

The value improves only quadratically because the background was stationary before loading. Its first variation changes linearly. Indeed the added atom produces a dipole $m\hat z$ on the unshifted leaf of lifts, which obstructs linear solvability there by the very same Proposition 11(d). This does not bound the metric response or the error in the field equations by $O(w^2)$. The Einstein–Hilbert integral is constant across this round, fixed-volume family. The reference dependence here resides in the matter term. All uses of the action require mass weights or an independent identification with those weights.

For a general balanced background with positive definite Hessian $H$, use geodesic normal coordinates and let $e$ be the real unit direction of the sharp lift. To leading order

$$
x_*=2wH^{-1}e+O(w^2),\qquad
F(0)-F(x_*)=2w^2 e^{\mathsf T}H^{-1}e+O(w^3).
$$

This follows by Taylor expansion. The displacement need not be parallel to the source. Even a perturbation in one direction can move the selected background in another. If the Hessian has a zero mode the expansion fails, as the report model of Events Proposition 11 warns.

#### 2. Give the node finite extent

Records Proposition 17(b) supplies an outcome represented by a finite reference $S$, whose retained fraction from $T$ is $|\langle T,S\rangle|^{-4}$. Use minus one half the log of this fraction as the cost. Paper I's lift sampling law gives the same excess cost when averaged over a population with source $S$. The two experiments are different. A single projected outcome has a specified success probability. A population computation takes an expectation before minimizing. Neither is automatically the likelihood of any finite spatial pixel.

Let $R=d(T_0,S)$ and keep the uniform background. At fixed $d(T_0,T)=\rho$, the triangle inequality gives $d(T,S)\ge|R-\rho|$ with equality along the geodesic. Hence the minimizing point lies on the segment, with

$$
F_R(\rho)=2(1-w)\log\cosh\rho+2w\log\cosh(R-\rho).
$$

The derivative vanishes when $(1-w)\tanh\rho=w\tanh(R-\rho)$. Multiplying through by the two hyperbolic cosines gives the exact solution

$$
\boxed{2\rho_*=R-\operatorname{arsinh}[(1-2w)\sinh R].}
$$

For every finite $R$, the second derivative along the segment is strictly positive. At half weight the two references select the midpoint, $\rho_*=R/2$. For small share

$$
\rho_*=w\tanh R+O(w^2),\qquad F_R(0)-F_R(\rho_*)=w^2\tanh^2 R+O(w^3).
$$

As $R$ grows, $F_R(\rho)-F_R(0)$ tends to the sharp cost at every fixed $\rho$. The small-share branch tends to $-\tfrac12\log(1-2w)$ for fixed $w<1/2$. For $w>1/2$ the optimum instead follows $S$, at $\rho_*=R+\tfrac12\log(2w-1)+o(1)$. The crossover is controlled by $|1-2w|\sinh R$. In particular $\partial_w\rho_*=\sinh R$ at half. The loss of a finite optimum is a singular sharp-node limit of this model.

#### 3. What becomes soft?

At the optimum choose a unit radial vector $e$, its phase direction $ie$ and an orthogonal real two-plane. Recenter the ball at that optimum. The two target coordinates become $-u e$ and $v e$ with $u=\tanh\rho_*$ and $v=\tanh(R-\rho_*)$. Stationarity gives $(1-w)u=wv$.

In the new ball coordinate $\zeta$ the cost change is

$$
-\log(1-\|\zeta\|^2)+
2(1-w)\log|1+u\zeta_1|+2w\log|1-v\zeta_1|.
$$

The quadratic part is $\|\zeta\|^2-uv\,\Re(\zeta_1^2)$ since $(1-w)u^2+wv^2=uv$. Thus the Hessian, in the paper's distance units, is

$$
\boxed{\operatorname{Hess}F=\operatorname{diag}\big(2(1-uv),\,2(1+uv),\,2,\,2\big).}
$$

The trace stays eight. What the radial direction loses the phase direction gains. The ratio of these two stiffnesses is

$$
\boxed{\frac{\lambda_r}{\lambda_\phi}=
\frac{1-uv}{1+uv}=
\frac{\cosh(2\rho_*-R)}{\cosh R}=
\sqrt{1-4w(1-w)\tanh^2 R}.}
$$

At half this is $\operatorname{sech}R$. In the sharp limit below half it is exactly $1-2w$, the proposed localization block. Individually the eigenvalues become $2(1-2w)/(1-w)$ and $2/(1-w)$. Only the radial eigenvalue tends to zero. This also checks the sign of the effect. The same ratio holds for a positive constant multiple of this restricted cost.

#### 4. The gravitational comparison can be made precise

Separate the exterior mass $M_b$ from catalog mass $M$. In Paper II's static subextremal case let $\Delta=\sqrt{M_b^2-Q^2}>0$ and $r_\pm=M_b\pm\Delta$. The exterior vector is $v(r)=(r-M_b)v_0+w_b$ where $v_0$ is unit positive and $w_b$ is orthogonal to it of norm squared $-\Delta^2$. In the region $r>r_+$ the vector $v(r)$ is positive, so it is not itself a negative reference. A precise correspondence is available in their plane of signature $(1,1)$.

Set $n=w_b/\Delta$, $\tanh\rho=\Delta/(r-M_b)$. The normalized positive line and its negative companion in this plane are represented by

$$
\widehat v(r)=\cosh\rho\,v_0+\sinh\rho\,n,\qquad
T_r=\sinh\rho\,v_0+\cosh\rho\,n.
$$

They are orthogonal by construction. Consequently $T_\infty=n$, and $T_r$ is exactly the selected negative reference toward the null lift $Z=n+v_0$ when the sharp share is matched by

$$
w(r)=\frac{\Delta}{r-r_-}.
$$

This yields

$$
\frac{\lambda_r}{\lambda_\phi}=1-2w=\frac{r-r_+}{r-r_-},\qquad
-g_{tt}=\left(1-\frac{r_-}{r}\right)^2\frac{\lambda_r}{\lambda_\phi}.
$$

In Schwarzschild coordinates the neutral lapse squared equals the stiffness ratio exactly. For the static neutral observer, $d\tau/dt=\sqrt{\lambda_r/\lambda_\phi}$ when $t$ is normalized at infinity.

This solves the comparison problem once the radius-dependent weight is specified. It does not derive that weight from an independently sampled population. In the extremal limit the unit line $n$ ceases to be defined, and $w$ tends to zero at fixed $r>M_b$. A horizon still exists in the extremal metric. Do not infer its absence, or any regularization of the spacetime horizon by finite record grain, from the reference calculation.

#### 5. The same boundary occurs in the volume integral

For the kernel convention of Network Proposition 3(c), put $P=B+k$, $k,B>0$, and take both targets to be unit negative vectors a distance $R$ apart. Define

$$
I_R=\int |K_k(T,S)|^2 |K_B(T,T_0)|^2\,dT.
$$

In ball coordinates centered on $T_0$, the integrand including the measure is

$$
\operatorname{sech}^{2k}R\,(1-\|\zeta\|^2)^{P-3}|1-\tanh R\,\zeta_1|^{-2k}d^4\zeta.
$$

For $P>2$ expand the last factor and integrate the phases. The moment of $|\zeta_1|^{2j}$ under the radial weight is $\pi^2 j!\,\Gamma(P-2)/\Gamma(P+j)$. Thus

$$
I_R=\frac{\pi^2\Gamma(P-2)}{\Gamma(P)}
\operatorname{sech}^{2k}R\,
{}_2F_1(k,k;P;\tanh^2 R).
$$

The expression is symmetric in $B,k$ by Euler's transformation. At any finite $R$ it is finite precisely for $P>2$. For a boundary-normalized target divide by $\operatorname{sech}^{2k}R$ before taking the limit. Gauss summation gives the archive's value $\pi^2\Gamma(P-2)\Gamma(B-k)/\Gamma(B)^2$ for $B>k$. At $B=k>1$ the rescaled value grows as $2R\pi^2\Gamma(2k-2)/\Gamma(k)^2$ by the logarithmic hypergeometric asymptotic. It diverges also for $B<k$. Retaining a finite target removes the majority singularity from both the optimum and this integral. The total-weight integrability condition remains.

The mode of this kernel product relative to invariant reference volume agrees with Section 2 for $w=k/P$. Identifying this with the share of gravitational mass requires a dynamical or calibration assumption.

#### 6. Which family is being minimized?

Keep the reference-only result distinct from all-frame selection in Paper I, Proposition 47. In units of the normalized cost decrease, the following three experiments already differ at quadratic order.

| Data and permitted frames | Leading decrease |
|---|---:|
| Sharp lift plus uniform background, complex references, or all phases open as in I.47(d) | $w^2$ |
| All events simultaneous at $T_0$, all negative real planes admitted | $4w^2/3$ |
| One dated lift among uniformly phase-open background, all negative real planes admitted | $2w^2$ |

For the simultaneous case I.47(b) gives the minimum on a plane keeping one moment. The R1520 rest contribution implies

$$
F_{\rm rest}=-2w\rho+(1-w)[q^2+4\log\cosh(\rho/2)],\quad q=\tanh(\rho/2).
$$

The stationarity equation is $q(3-q^2)=2w/(1-w)$, so $\rho_*=4w/3+O(w^2)$. The quarter in R1520 is a fraction of the prescribed small-move **background** cost before reoptimizing.

For one dated lift among open background, minimize the departure in I.47(d) by aligning it with that lift in the transformed frame. Write $|d|=\tanh u$. The additional term becomes

$$
-\log(1-|d|^2)+2w\log(1-|d|)=-2wu+2(1-w)\log\cosh u=F_w(u).
$$

It is a second copy of the first cost. The gain doubles exactly to $2D(w)$ below half, with $u_*=\rho_*$. The added departure cost has no separate gravitational identification in III.11(d). A phase sampled uniformly before taking the expected logarithm and a phase forgotten by summing probabilities before the logarithm are distinct data models.

**Suggested manuscript wording.** “In the reference family, with the same loaded sample, the action saved by readjustment starts at second order in the share. The change of the selected reference and the imbalance on the old leaf start at first order. For a finite held reference in place of the sharp lift, the solution interpolates smoothly through half weight. In the sharp case the localization block equals the ratio of radial to phase stiffness. The static metric comparison uses the stated relation between share and radius.”

The companion script `reference_checks.py` checks the explicit formulas and the volume by a separate radial quadrature. It uses Python with NumPy, SciPy and mpmath.

---

## Appendix B. Closed shells in the network model

### Analytic exchange limit, finite Dirac mass and the meaning of one body

**Supplement for review of R1520, Network Proposition 2(d)–(e).** These derivations use the round lift sphere, no interactions or vacuum occupation, and the equal-strength inverse-chord statistic of the submitted calculation. They are proposed mathematical extensions for independent verification. The finite-mass calculation uses the free positive-frequency Dirac projector. None establishes the gravitational response to a quantum state without an additional matching law.

#### 1. Which measurement identifies one body?

Let $D$ be the highest occupied shell of a free massless spinor of one helicity, with dimensionless energies $\lambda_d=d+3/2$. Then

$$
n=\sum_{d=0}^D(d+1)(d+2)=\frac{(D+1)(D+2)(D+3)}{3},\qquad
W=\sum_{d=0}^D\lambda_d(d+1)(d+2)=\frac34 n(D+2).
$$

The lowering operator for motion in any chosen lift direction annihilates the filled determinant. Every allowed lower wave is occupied. The boost factorization in R1520 therefore leaves just the diagonal factor $(\cosh\rho)^{-N}$ in the overlap, where $N=\sum(n_1+n_r+1)$ in the oscillator convention of the paper. Equality of the two lift occupations makes $N=E+J$ with $J=\tfrac12\sum(n_r-n_v)$. A filled shell has $J=0$, hence $N=W$.

For the complex phase, require that the stabilizer preserves the state ray. The coherent orbit of a scalar lowest-weight vector has overlap $K_W$ in the corresponding choice of phases. For a direct check use the two creation operators $K_{i+}=a_i^\dagger b_r^\dagger$ summed over particles, with adjoints $K_{i-}$. Expand the unnormalized overlap of $e^{z\cdot K_+}\Omega$ and $e^{w\cdot K_+}\Omega$. The compact lift rotations and scalar lowest vector allow only powers of $w^\dagger z$. On one axis ladder norms are $q!(W)_q$, from $K_-K_+^q\Omega=q(W+q-1)K_+^{q-1}\Omega$. Hence the series is $(1-w^\dagger z)^{-W}$. Multiplying by the two normalization factors $(1-|z|^2)^{W/2}$ and $(1-|w|^2)^{W/2}$ completes the claim in the ball section, up to bra/ket convention.

**Necessary scope.** For a single lowest wave with $n_1=n_2=0$ and $n_r+n_v=2s$, the weight is $1+n_r$, attaining $2s+1$ only for $n_v=0$. For example the other lowest spinor has weight one. An equally weighted coherent sum of those two spinor states gives radial amplitude $(\operatorname{sech}\rho+\operatorname{sech}^2\rho)/2$ in the axial section, because the boost preserves $n_v$. That sum is no single power. The wording in Paper II, Proposition 34(a), already identifies the aligned primary. Carry it over to Network Proposition 2(e). The determinant of the Gram matrix is the **squared** norm of a Slater product normalized to one for orthonormal orbitals.

The filled pair $n=2,W=3$ and the aligned lowest photon $W=3$ have the same kernel under these reference comparisons. They have different occupation, charge, helicity content and coincidence data. In particular the kernel alone cannot supply the pair density. “One body” means one coherent reference orbit for this comparison. It does not say the two states have equal stress tensors.

#### 2. Definition of the missing fraction

Write $\chi$ for separation, $G=1/[2\sin(\chi/2)]$, and $\langle f\rangle=(2/\pi)\int_0^\pi f(\chi)\sin^2\chi\,d\chi$. Thus $\langle G\rangle=8/(3\pi)$. Use ordinary sphere volume $2\pi^2$ for normalizing spinor wave functions. Put $U_d(\chi)=\sin((d+1)\chi)/\sin\chi$ and take primes with respect to $\chi$. The two spinor projector kernels for the signs of the Weyl operator are, in a common invariant frame,

$$
G_d^\pm=\frac{A_d^\pm I+i B_d^\pm \mathbf n\cdot\boldsymbol\sigma}{4\pi^2},\qquad
(A_d^+,B_d^+)=((d+2)U_d,U'_d),\qquad
(A_d^-,B_d^-)=((d+1)U_{d+1},-U'_{d+1}).
$$

One way to check the normalization and derivative terms starts from the scalar degree-$j$ projector $(j+1)U_j/(2\pi^2)$ times the spin identity. In that sector the operator $-i\sigma^a X_a$ has eigenvalues $j,-j-2$ by coupling spin $j/2$ to spin $1/2$. Its spectral projectors are linear polynomials in the operator. Apply them to the scalar kernel and set $j=d$ or $d+1$, respectively. Reversing the convention for the separation direction reverses both signs of $B$ and changes no subsequent trace.

Sum the plus kernels for one helicity, and sum both signs acting in the same two-component space for the slow limit. Denote the resulting coefficients by $A,B$. Then $\gamma$ is the occupied projector with uniform trace density $n/(2\pi^2)$. In a Slater determinant the spin-summed pair density subtracts $\operatorname{tr}\gamma(x,y)\gamma(y,x)$ from the product of the densities. Consequently

$$
\langle A^2+B^2\rangle=2n,\qquad
x_n=\frac{\langle G(A^2+B^2)\rangle}{2n^2\langle G\rangle}.
$$

The first identity is projector idempotence. The second is a relative loss in an equal-strength pair functional, including the omission of self-pairs. It should not be subtracted from the free one-body energy $W$.

#### 3. The numerical limit has a closed expression

Set $L=D+1$, $x=L\chi$, and

$$
a(x)=\sin x-x\cos x,\qquad b(x)=x\sin x-2(1-\cos x).
$$

For one helicity the Riemann sums give, locally uniformly for bounded $x$ including zero,

$$
\frac{(A(x/L),B(x/L))}{L^3}\ \longrightarrow\
\left(\int_0^1 y\frac{\sin(xy)}x\,dy,\quad
\frac{d}{dx}\int_0^1\frac{\sin(xy)}x\,dy\right)
=\frac{(a(x),b(x))}{x^3}.
$$

Use the analytic extension of the sine quotient at zero to justify differentiating on compact intervals. For the slow two-spin sum the limit is $(2a,0)/x^3$. The derivative terms cancel at leading order.

An estimate avoids any assumption about uniform large-angle asymptotics. For $\chi\ge R/L$ we have $G\le\pi L/(2R)$ since $\sin(\chi/2)\ge\chi/\pi$. The contribution from this region to $n^{2/3}x_n$ is at most $\pi L/[2R n^{1/3}\langle G\rangle]$ by the projector identity. This is $O(1/R)$ uniformly in $D$. Thus compact-interval convergence suffices.

Write $n\sim gL^3/3$ and use $(a_g,b_g)=(a,b)$ for $g=1$ and $(2a,0)$ for $g=2$. After changing variables,

$$
\lim n^{2/3}x_n
=\frac38\left(\frac3g\right)^{4/3}
\int_0^\infty\frac{a_g(x)^2+b_g(x)^2}{x^5}\,dx.
$$

By parts using $a'=x\sin x$,

$$
I_a=\int_0^\infty a^2 x^{-5}\,dx
=-\frac14\int_0^\infty \left(\frac{\sin^2x}{x^2}\right)'dx
=\frac14.
$$

For $b$, set

$$
F(x)=
\frac{-3/2+2\cos x-\cos(2x)/2}{x^4}
+\frac{2\sin x-\sin(2x)}{3x^3}
+\frac{\cos x/3-\cos(2x)/12-1/4}{x^2}
+\frac{-\sin x/3+\sin(2x)/6}{x}.
$$

Direct differentiation gives

$$
b(x)^2x^{-5}=F'(x)+\frac{\cos x-\cos(2x)}{3x}.
$$

Taylor expansion gives $F(0)=1/12$ and $F(\infty)=0$. The last integral without $1/3$ equals $\ln2$, by inserting $e^{-\epsilon x}$ and taking $\tfrac12\ln[(4+\epsilon^2)/(1+\epsilon^2)]$ to its limit. Thus $I_b=\ln2/3-1/12$.

The two constants are therefore

$$
\boxed{C_{\mathrm{Weyl}}=\frac{3^{4/3}}{16}(1+2\ln2)=0.6453060032\ldots},
\qquad
\boxed{C_{\mathrm{slow}}=\frac9{16}\left(\frac32\right)^{1/3}=0.6439017614\ldots}.
$$

The near equality has an explanation. Their ratio is $2^{1/3}(1+\ln4)/3=1.00218083\ldots$. One factor comes from halving the degeneracy at fixed density. The other is the ultrarelativistic to nonrelativistic ratio of the Coulomb exchange terms in the homogeneous gas. No corresponding statement about the full photon propagator or interacting quantum gravity follows.

#### 4. Interpolating with a finite Dirac mass

The slow sum in §2 is a limit. With $\mu=mc\ell/\hbar$ and Weyl operator $\mathcal D$, choose the free dimensionless Dirac Hamiltonian $H=\sigma_z\otimes\mathcal D+\mu\sigma_x\otimes I$. On a Weyl mode with eigenvalue $s\lambda_d$, $s=\pm1$, its positive-energy projector in chirality space is

$$
P_d^s=\frac12\left[I+\frac{\mu\sigma_x+s\lambda_d\sigma_z}{\sqrt{\mu^2+\lambda_d^2}}\right].
$$

For both signs filled to $D$ use

$$
\gamma_\mu(x,y)=\sum_{d=0}^D\sum_{s=\pm1}P_d^s\otimes G_d^s(x,y).
$$

The particle count is $n=2(D+1)(D+2)(D+3)/3$. In the integral for $x_n$, replace $A^2+B^2$ by

$$
\sum_{d,s,j,t}
\frac12\left(1+\frac{\mu^2+st\lambda_d\lambda_j}
{\sqrt{\mu^2+\lambda_d^2}\sqrt{\mu^2+\lambda_j^2}}\right)
(A_d^s A_j^t+B_d^s B_j^t).
$$

This follows from $\operatorname{tr}(P_d^sP_j^t)$. The first two filled signs give the particularly simple exact result

$$
\boxed{x_4(\mu)=\frac14+\frac1{20}\frac{\mu^2}{\mu^2+9/4}}.
$$

Indeed the numerator inside the angular average is $8+8\cos\chi\,\mu^2/(\mu^2+9/4)$ and $\langle G\cos\chi\rangle/\langle G\rangle=1/5$.

For $\mu/L\to\infty$ the projectors all align and one recovers $C_{\rm slow}$. At fixed $\mu$ with $D\to\infty$ the opposite chiralities become orthogonal at large $d$, and the limit is

$$
\lim n^{2/3}x_n=2^{-1/3}C_{\rm Weyl}=0.5121797141\ldots.
$$

To see this, truncate to $d/L\ge\delta$ for the compact-angle Riemann sums, where convergence is uniform. The omitted modes contribute $O(\delta^3)$ to each scaled kernel by the projector bound on individual modes. The large-angle tail is still controlled by idempotence. The order of limits therefore matters, even on exactly the same round leaf.

With finite mass the energy is $2\sum_{d=0}^D(d+1)(d+2)\sqrt{\mu^2+\lambda_d^2}$ in those same dimensionless units. The massless conformal boost and pressure formulas do not automatically apply.

#### 5. An observable choice still needed

For $D=1$, one helicity, the equal-weight prescription gives $A=2+6\cos\chi$, $B=-2\sin\chi$, $n=8$ and $x_8=5/28$. As a competing pair statistic assign each occupied orbital a weight equal to its dimensionless energy before contraction. Then $A=3+15\cos\chi$, $B=-5\sin\chi$, $W=18$. Using $\langle G\cos^2\chi\rangle/\langle G\rangle=11/35$ the new fraction is $67/378$. Rescaling both sets of weights to the same total leaves their relative deficits unchanged. The second statistic is a diagnostic, not a proposed formula for the stress tensor. Specifying which observable gravity reads is essential to the claimed reduction.

A separate, easily checked consequence of the common reference comparison is $u=\tanh^2\rho\sim\operatorname{Beta}(2,W-2)$ when the squared kernel is normalized using the invariant reference measure, $W>2$. This follows by radial integration in the two-complex-dimensional ball. Thus $\mathbb E u=2/W$, and the root mean square ball displacement of a large massless closed shell and its relative exchange deficit both scale as $n^{-2/3}$. Their ratio tends to $3^{2/3}C_{\rm Weyl}/(2\sqrt2)$. The two statistics have different definitions. Their equal exponent is a conditional scaling relation.

#### 6. Literature checks

- P.-F. Loos and P. M. W. Gill, [Thinking outside the box. The uniform electron gas on a hypersphere](https://doi.org/10.1063/1.3665393), J. Chem. Phys. **135**, 214111 (2011), especially the [density matrix and exchange discussion](https://pfloos.github.io/WEB_LOOS/pub/31.pdf) through Eqs. (19)–(21). Their fully occupied scalar hyperspherical harmonics have spin multiplicity two. The spinor projectors in this note give different finite shell counts. The hyperspherical exchange comparison should be cited.
- J. Paquier and J. Toulouse, [Four-component relativistic range-separated density-functional theory — short-range exchange local-density approximation](https://arxiv.org/pdf/1812.02024), Eqs. (24)–(25). The limiting Coulomb exchange energies give the ratio $(1+\ln4)/3$. Their additional transverse terms illustrate precisely why the chord statistic should not be described as a full relativistic interaction energy.

The closed asymptotic coefficient recovers known continuum physics. The potentially distinctive part of the draft is its particular combination of the finite spinor shell, the proposed network statistic and the coherent reference comparison. No priority claim is made here.


#### 7. Separate static closure from the exchange statistic

For a free isotropic filled gas put $\epsilon_d=\sqrt{\lambda_d^2+\mu^2}$, let $g_d$ count the occupied modes at that energy and define

$$
U=\sum g_d\epsilon_d,\qquad
P=\frac13\sum g_d\frac{\lambda_d^2}{\epsilon_d}.
$$

With $\ell$ varied at fixed occupation and fixed physical mass, $E_{\rm tot}=\hbar c U/\ell$ and $V=2\pi^2\ell^3$ give energy density $\rho=\hbar c U/(2\pi^2\ell^4)$ and $p=-\partial E_{\rm tot}/\partial V=\hbar c P/(2\pi^2\ell^4)$. Substitution in the static equations of Paper II, Proposition 35, yields

$$
\frac{G_N\hbar}{c^3\ell^2}=\frac{\pi}{2(U+P)},\qquad
\Lambda\ell^2=\frac{U+3P}{U+P}.
$$

At zero mass $P=U/3$ gives $3\pi/(8U)$ and $3/2$ as in R1520. The slow limit instead has $P/U\to0$. This calculation presupposes the free expectation, held vacuum subtraction and the specified stress law. Multiplication by $1-x_n$ would require an additional source principle.

An electron shell by itself has nonzero total electric charge. Specify neutral model spinors or a compensating sector when closing the leaf. For two independent equal shells of opposite charges with orthogonal internal species and otherwise identical energies, $U$ and $P$ double, while the equal-strength exchange deficit relative to their combined direct pair statistic halves at fixed $D$. The numerator of the deficit just adds across independent species, and the direct denominator quadruples. The compensator is physically relevant.

---

## Appendix C. Which records hold a reference, and how well do three observers recover them?

### Proposed supplement for the R1520 review of *Two References Share One Event*

Two distinct questions meet here. Proposition 11 asks which source a catalog selects. Theorem 8 asks how accurately one can recover a common catalog from reports. They should remain separate even though the geometry behind them is the same. Part I of this note gives new results about selection. Part II fills in the generalization in Theorem 8(f) and provides an independent numerical enclosure. Please check these derivations separately before adoption.

### I. An exact global criterion for sign retention

#### I.1 Observation rule and local response

Fix the observer $T_0$ and vary the source. Report classes must stay fixed as the source changes. Proposition 11(a) follows for every positive probability, or density, obtained with a fixed reporting kernel by linear averaging of the positive harmonic densities. For a coarse report, integrate over the class or use a conditional density with respect to a fixed pushed-forward measure. Point probabilities of a continuous distribution are zero.

Let $z_i$ be unit lifts in $\mathbb C^2$, with weights $\pi_i$ adding to one. Write $u$ for a unit real tangent direction, $t$ for the geodesic distance to the source, $x=\tanh t$ and $w=x^2$. Define

$$
a_i=\Re\langle u,z_i\rangle,\quad b_i=\Im\langle u,z_i\rangle,\quad
A_i=a_i^2,\quad B_i=b_i^2,\quad d_i=A_i+B_i.
$$

The two sign densities and the event density are

$$
P_i^\pm=\frac{(1-w)^2}{(1\mp2x a_i+d_iw)^2},
\qquad P_i^{\rm event}=\frac{P_i^++P_i^-}{2}.
$$

Use $q(u)=\sum\pi_i A_i$, so $q(iu)=\sum\pi_i B_i$.

The formula of Proposition 11(c) requires the **same retained share at each lift** or an expected log likelihood under independent retention with probability $s$. If the realized retention fractions are $s_i$ and retention carries no further source information, the directional first and second derivatives at $T_0$ of the observed mean log likelihood are

$$
4\sum_i\pi_i s_i a_i,\qquad
4\left[5q(u)-q(iu)-1-4\sum_i\pi_i s_i A_i\right].
$$

In particular, even balance of the complete list need not give stationarity of a particular partly observed sample. Take the six equal lifts of Paper I and retain the sign only at $+e_1$. The slope along $e_1$ is $2/3$. The trace statement $-16\sum_i\pi_i s_i$ still holds.

#### I.2 Proposition for symmetric lists

Suppose the original catalog is antipodally symmetric, with the same retained fraction $s$ at every lift. Equivalently take the expected objective described above. If $s=0$, no initial symmetry assumption is needed because one can symmetrize the catalog without changing the reported data.

Then $T_0$ is a global maximizer **if and only if**

$$
(5-4s)q(u)-q(iu)\le1
\quad\text{for every unit }u.
$$

The maximum is unique if $s<1$. At $s=1$ the only exceptional symmetric sample consists of a single antipodal pair, which leaves its axis free.

Thus the share at which the center first becomes a global maximum is

$$
s_*=\max\left(0,\sup_{q(u)>0}\frac{5q(u)-q(iu)-1}{4q(u)}\right).
$$

Equivalently write $C=\sum_i\pi_i z_i z_i^{\mathsf T}$ in real coordinates and let $J$ denote multiplication by $i$. The condition is $(5-4s)C\preceq I+J^{\mathsf T}CJ$, a four-dimensional generalized eigenvalue test. For the six lifts $s_*=1/2$.

**Proof.** Necessity follows from the Hessian. For sufficiency group the lifts in opposite pairs. The mean log likelihood per pair, relative to the origin, is

$$
L_i=2\ln(1-w)-2\ln(1+d_iw)
 +(1-s)\ln(1+\xi_i)-(2-s)\ln(1-\xi_i),\qquad
\xi_i=\frac{4A_iw}{(1+d_iw)^2}.
$$

Use $\ln(1+\xi)\le-\ln(1-\xi)$. By convexity of $-\ln(1-\xi)$ and then of $\operatorname{atanh}$ on the positive interval,

$$
-\ln(1-\xi_i)\le
-\frac{A_i}{d_i}\ln\!\left(1-\frac{4d_iw}{(1+d_iw)^2}\right)
=\frac{4A_i}{d_i}\operatorname{atanh}(d_iw)
\le4A_i\operatorname{atanh}w.
$$

For $d_i=0$ the term vanishes. Also $\ln(1+d_iw)\ge d_i\ln(1+w)$. Averaging and collecting the logarithms gives

$$
L\le
2[(5-4s)q(u)-q(iu)-1]\operatorname{atanh} w+
[1-q(u)-q(iu)]\ln(1-w^2).
$$

The second term is nonpositive. If $s<1$ and any $A_i>0$, the first inequality used in the proof is strict for $w>0$. For all $A_i=0$ the first term of the bound is strictly negative. At $s=1$ equality off the origin requires $q(u)=1$ and hence one antipodal pair. This proves the claim.

**Corollary for event reports alone.** At $s=0$ the Hessian is traceless. Nonpositivity therefore forces $q(u)=q(iu)=1/4$ in every direction, the real isotropy condition of Proposition 11(b). This condition is both necessary and sufficient for a **unique global** maximum at $T_0$. Otherwise the origin is a saddle. The quartic term at isotropy is indeed negative. In the record's notation it is bounded above by $1/4-15/16-1=-27/16$, since $\mathbb E b_i^4\le1/4$ and $\mathbb E a_i^4\ge1/16$. Weak local stiffness does not imply multiple maximizing sources.

#### I.3 The obstruction for merely balanced catalogs

Equal weights on $e_1$ and $-e_1/2\pm\sqrt3\,e_2/2$ give a balanced real triangle. The second moments are $1/2$ along each real coordinate and zero along their imaginary counterparts. The Hessian first becomes nonpositive at $s=3/4$.

At $s=3/4$ along $e_1$ the log likelihood begins with $x^3/4$. At $s=.7505$ the origin has a **strictly negative definite Hessian**, yet $x=.04$ on that axis gives a mean log likelihood higher by $0.00000741905107416$. The supplied script checks this using interval arithmetic.

Replace the triangle by equal weights on it and its antipodal image. The second moments and the complete set of sign-forgotten event frequencies are unchanged. The center now is the unique global maximum at the same retention fraction. These two catalogs have the same central quadratic response, yet different selected backgrounds. In this example the odd moments accessible through signed records are decisive.

#### I.4 A coherent measurement gives a different criterion

Suppose instead one projects to the even amplitude and renormalizes as in the R1519 record. The probability density now comes from coherent addition. With $z=w\langle u,z_i\rangle^2$, the log intensity relative to the origin is

$$
2\ln(1-w^2)-\ln(1+w^2)+\ln|1+z|^2-4\ln|1-z|.
$$

The central Hessian vanishes precisely when $q(u)=q(iu)$ for all $u$. If it does not vanish the center is a saddle. If it does vanish, $\mathbb E\Re z=0$ and Jensen gives

$$
\mathbb E\ln|1+z|^2\le\ln(1+w^2).
$$

A chord bound for concave log on $[1-w,1+w]$ gives

$$
\mathbb E\ln|1-z|\ge\mathbb E\ln(1-\Re z)
\ge\tfrac12\ln(1-w^2).
$$

For $w>0$ the two bounds cannot be equalities together. The second would require $z=\pm w$ with equal total weight, which makes the first strict. Thus here too zero Hessian at the center gives a **unique global** maximum of fourth order.

As a simple control, the two equal events $[e_1],[ie_1]$ satisfy this weaker criterion. They cannot satisfy four-dimensional isotropy. The coherent protocol there holds the center globally, while forgetting a classical sign creates a saddle. The recorded event labels alone do not specify the observation law.


### II. An elementary proof of the sharp exponent for the complex-line case

Assume the circles and distances of Theorem 8(f). In part (c) the integers must be **strictly** above $x/\rho_j$, including when this ratio is integral. Thus $n_2=n_3=1$ means both $\rho_j>x$, where $\tanh x=\cos(\alpha/2)$. The argument uses the positive gap. The dimension below is Hausdorff dimension on the invariant circle in the ordinary angular metric.

#### II.1 Displacement of a reduced word

Choose coordinates with $T_1=0$ and complex line the first-coordinate disk. Write $Jz=-z$ in this part of the note. The letters $L_u$, for the two axis directions and their negatives, have the form

$$
L_u(z_1,z_2)=
\left(\frac{cz_1+su}{c+s\bar u z_1},\frac{z_2}{c+s\bar u z_1}\right),
\qquad c=\cosh 2\rho,\quad s=\sinh 2\rho,
$$

using the distance $\rho$ associated with the axis $u$. Then $JL_uJ=L_{-u}=L_u^{-1}$. Choose $x<y<\min\rho_j$. In the closed ball let

$$
K_u=\left\{z:\ln\left|\frac{1+\bar u z_1}{1-\bar u z_1}\right|\ge2y\right\}.
$$

The four caps are disjoint, and $L_u$ takes the complement of the interior of $K_{-u}$ strictly inside $K_u$. These are the separated regions in part (e) of the paper.

For $z$ outside the interior of $K_{-u}$,

$$
\frac{2\Re(\bar u z_1)}{1+|z_1|^2}\ge-\tanh(2y).
$$

Consequently, for such $z$ in the open disk,

$$
\frac{\cosh^2 d(0,L_uz)}{\cosh^2d(0,z)}
=|c+s\bar u z_1|^2
\ge1+s^2\left[1-\frac{\tanh(2y)}{\tanh(2\rho)}\right]>1 .
$$

This is a uniform inequality over the four letters. If $D_w=d(0,w0)$, adding any letter that maintains reducedness increases $D_w$ by at least some $a>0$ and at most $b=2\max\rho_j$. This holds at both ends by inversion. In particular all reduced words are distinct. For reduced concatenations the formula

$$
\cosh D_{uv}=\cosh D_u\cosh D_v\,|1-(u^{-1}0)^\dagger(v0)|
$$

shows $D_{uv}=D_u+D_v+O(1)$. The last factor is bounded away from zero because the two disk points lie in different disjoint closed caps.

#### II.2 Growth and the dimension

Put $N(R)=\#\{w:D_w\le R\}$ and $h=\limsup_R R^{-1}\ln N(R)$. Then $0<h<\infty$ by the linear displacement bounds. At length $n$ set $Z_n=\sum_{|w|=n}e^{-hD_w}$. For a pair of arbitrary positive lengths the product weight of concatenations with a cancellation is at most half the total. Indeed the weights for a prescribed first or last letter equal those of its opposite by conjugation by $J$, so each is at most half. Hence $Z_{m+n}\asymp Z_mZ_n$, where the comparison constants do not depend on the lengths.

Writing $a_n=\ln Z_n$ gives $|a_{m+n}-a_m-a_n|\le C$. Dividing large lengths into blocks of a fixed size $n$ and a bounded remainder proves existence of $P=\lim a_n/n$ and $|a_n-nP|\le C$. The series $\sum_w e^{-\sigma D_w}$ converges above $h$ by summing over unit shells and diverges below $h$ by counting balls. If $P$ had either strict sign, the bound $D_w\le b|w|$ would contradict one side of this threshold for $\sigma$ near $h$. Thus $P=0$ and $Z_n\asymp1$.

Choose length-$n$ words with probabilities proportional to $e^{-hD_w}$. Any prescribed prefix or suffix $v$ of length at most $n$ has probability comparable to $e^{-hD_v}$, by the same bounded-cancellation estimate. One can take consistent subsequential limits of prefixes and separately of suffixes by diagonal extraction, or work with finite words longer than any stopping time used. For both orders we obtain additive tree weights comparable to $e^{-hD_v}$. In a unit shell along one path there are at most $1+1/a$ prefixes. Summing probabilities therefore gives $N(R)\le C e^{hR}$. Stopping on first crossing of $R$ places all stopped words in $[R,R+b]$ with each probability at most $C e^{-hR}$, giving the converse bound $N(R+b)\ge c e^{hR}$.

Here is the link to dimension without invoking a free-group growth theorem. For $w=g_1\cdots g_n$ define the cylinder on the circle by $I_w=g_1\cdots g_{n-1}(K_{g_n}\cap S^1)$, with the letter denoting its own cap. Its children are uniformly separated inside it in relative units. Indeed, for a disk map $v$, at a circle point $\zeta$ its derivative has modulus

$$
|v'(\zeta)|=\operatorname{sech}^2D_v/|1-\overline{(v^{-1}0)_1}\,\zeta|^2.
$$

On the next allowed cap this is between fixed multiples of $e^{-2D_v}$ by separation. Thus $|I_w|\asymp e^{-2D_w}$, and the three allowed children leave at least a fixed proportion uncovered, by the finite first-level gaps transported with bounded distortion. The nested limit of these arcs is the limit set. Each infinite word specifies one point, and every accumulation point of an orbit lies there by compactness and reduced-word subsequences. For a boundary starting point already in the limit set one can append a letter to any prefix avoiding cancellation with either neighbor to reach its cylinder.

The total length at depth $n$ decays exponentially by the gap property. Since $Z_n\asymp1$, this gives $h<2$. Stop the prefix tree on crossing $R$. Its disjoint arcs have lengths comparable to $e^{-2R}$ and prefix weights comparable to $e^{-hR}$. They give the covering upper bound for dimension $h/2$. Any arc of length $e^{-2R}$ meets a bounded number of stopped arcs and has measure at most $Ce^{-hR}$. Summing this bound over covers proves the matching dimension lower bound. This is the extra justification needed beyond freeness alone.

#### II.3 Attainment on the full sphere

Use the difference $\nu$ of two probability measures as in Theorem 8(e). If all three report distances are at most $\delta$, then for every letter $l$ and Lipschitz test $f$,

$$
|\nu(f\circ l^{-1}-f)|\le C\delta\,\operatorname{Lip} f .
$$

Indeed for each involution $\theta$ the symmetric sum $f+f\circ\theta$ is a test on the event with Lipschitz bound $\operatorname{Lip}f$ in the paper's metric. Apply this twice. The sphere Lipschitz multiplier for $w$ is at most $e^{2D_w}$ by the fractional formula.

Fix the first acting letter $g$ (rightmost in a written product). Condition the suffix tree on this letter. Denote its probabilities by $p_w$. Let $\phi$ vanish on $K_{g^{-1}}$. Stop on first crossing of $R$, extending by new letters on the left. Set

$$
F=\sum_{w\text{ stopped}}p_w\,\phi\circ w^{-1}.
$$

In a unit displacement shell at most a bounded number of terms can be nonzero at any point. Indeed, remove common leftmost letters of two products. If neither remainder is empty the two images lie in different caps before restoring the common letters. Otherwise one word is a prefix of the other in written order, and the right-addition bound limits the number of such prefixes per shell. Thus $\|F\|_\infty\le Ce^{-hR}\|\phi\|_\infty$.

Telescope from $\phi$ to $F$ over the edges $w\mapsto lw$ of the stopped tree. Group by $l$ and by $k\le D_w<k+1$. Each group is $f\circ l^{-1}-f$ with $f=\sum_w p_{lw}\phi\circ w^{-1}$. The same bounded multiplicity applies at both test points in the Lipschitz quotient, giving $\operatorname{Lip}f\le C e^{(2-h)k}\operatorname{Lip}\phi$. Summation over the shells gives

$$
|\nu(\phi)|\le C\left(e^{-hR}\|\phi\|_\infty+\delta e^{(2-h)R}\operatorname{Lip}\phi\right).
$$

A partition by normalized distances to two opposite disjoint caps splits any Lipschitz test function into two allowed tests. Subtract a constant first to bound the norms. Taking $e^{-2R}=\delta$ for small $\delta$ and letting $R$ tend to infinity for $\delta=0$ proves the endpoint by transport duality.

For sharpness pick a circle point $p$ in an open gap, with $Jp$ also in a gap. Compare the uniform lists $wp,wJp$ for $D_w\le R$. The mass at $p$ is separated from the entire second list, giving distance at least $c e^{-hR}$. At observer $j$ the index involution $w'=\theta_j wJ$ pairs identical events whenever both words are in the ball. For unmatched indices $D_w>R-b$ and $D_{w'}>R$. Pair by the same index. The endpoint costs are the two distances between $wp,wJp$ and between $w'p,w'Jp$. Both are $O(e^{-2R})$ by the disk chord formula with denominators separated from zero on the chosen gap points. This proves sharpness.

#### II.4 An independent numerical enclosure for the right-angle example

For the two equal distances one and perpendicular axes in a single complex line the interval calculations in the companion script give

$$
0.31198258<\beta_*<0.31198261.
$$

Here is a short test of the numerical enclosure. Write $x$ for the tangent of half the angular deviation from the last axis, $r=e^{-4}$, and restrict to $|x|\le .02$. The three admissible steps have the form $f=rn/d$ and angular derivative $a=kr(1+x^2)/(d^2+r^2 n^2)$, with $(d,n,k)=(1,x,1),(1-x,1+x,2),(1+x,x-1,2)$. All three preserve the interval. Put $T_b F(x)=\sum a^b F(f(x))$. Starting at the four axes and omitting the repelling first choice counts each nonempty word three times. The derivative estimate above therefore identifies $h/2$ with the convergence threshold of the sum of the level weights generated by $T_b$.

The test compares $T_b^3 1$ with $T_b^2 1$ pointwise. If the quotient is uniformly greater than one the sums grow, and if uniformly smaller they decay. For $0.31\le b\le0.32$ the three rational formulas give $|f'|<.04$, $|f''|<.08$, $|(\ln a)'|<2.2$ and $|(\ln a)''|<9$. Inductively $\ln(T_b^j1)$ has first derivative at most one and second derivative at most five in magnitude. The log of a sum of exponentials has second derivative equal to the weighted mean of second derivatives plus the variance of first derivatives. Here the upper absolute bound is $.32\cdot9+.08+.04^2\cdot5+1<5$. Thus the second derivative of the log quotient is at most ten in magnitude.

The functions are even. On 160 intervals of width $.02/160$ the linear interpolation error in the log quotient is at most $1.953125\times10^{-8}$. With outward interval calculations on the nodes, the low exponent gives values above $4.77\times10^{-8}$ and the high exponent values below $-5.55\times10^{-8}$. This margin covers the entire interval. These arithmetic checks use mpmath interval operations, not a proof assistant. The quoted last digits should be treated as a numerical enclosure with the stated analytic bounds.
