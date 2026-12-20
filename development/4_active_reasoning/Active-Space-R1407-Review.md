# What Makes a Direction Spacious? — Review of R1407

**For the author and Claude · 20 December 2026**

I reviewed the supplied *active_space(3).tex*, compared the active text with R1403, and checked the gravity examples against the project chapters listed below. This is an editorial and mathematical review of selected claims. It is not a certification of every result or an edit of the source. The companion note *P1-Curvature-and-Analytic-Continuation.md* gives a separate calculation on the doubled metric.

## Editorial verdict

Keep the title, the two reductions as the centre of the paper, and the gravitational test in §§11–12. Give the reader **one small worked orbit** and **one paragraph on where the metric came from**. That would fill a real explanatory gap. Leave the full rotating metric, its doubled extension, the eight-dimensional curvature calculation and any observational fit for a companion paper.

The most compelling progression is already present. The model distinguishes a spin ray from a ray with a tangent. A marker can contain the missing direction in joint correlations. The same two calibrated frames used to identify events then take on roles in phase transport, the Dirac operator and round curvature. Introducing a central body lets the reader see exactly where the agreement between those readings starts to fail. That last test gives the mathematics more weight than another list of possible applications would.

### What has improved since R1403

- **Law I has its proper status.** Remark 15 states all three clauses, distinguishes the calibrated sign pair from a line in an unrestricted complex vector space, and explains the extra requirements for a gravitational action and a change of rendering. Keep the distinction between reconstructing the pair and justifying its gravitational interpretation. In the opening sentence of clause (a), qualify “normalized representatives” by “in the calibrated real section.” A complex line by itself has a circle of unit representatives.
- **The marker and selection calculations do different jobs.** The settings in §7 address what correlations recover. In §8 a likelihood estimates a reference from lifted data. Proposition 63 explains why still more structure is needed to obtain a Lorentzian four-plane for the pairing. This is crucial for the reader who wonders whether a single spotlight has already selected the ordinary background.
- **Section 9 identifies a real mathematical link.** The cubic supplies the column form and its dependence on the block. The same expression enters a Weyl symbol. Its use in a positive readout and its use as a wave equation require different block choices, as explained below.
- **Sections 10–12 now ask physical questions with definite calculations.** They separate the response under variation from an expectation on retained data, exhibit the round return of the massless spinor, distinguish a spin current from its cancellation in a pair, and show how the central body changes the lane and the spinor. In particular, a loop with radial extent can separate the round phase connection from a component of the deformed coframe. That is the kind of question the paper should foreground.

### What to shorten

The abstract and §1.3 currently make the reader absorb most of the result index before seeing the construction. Give the abstract one question, the two quotients, the marker experiment, the lane correspondence, and one boundary. Retain a short map in §1. Move the general research agenda at the end of §10 behind the tests in §12, keeping the source variation in §10. Preserve version history in the working source or ledger. The public text should cite the primary project chapters for formulas and put the history of assistance in the disclosure.

## Suggested replacement abstract

> What distinguishes a direction in physical space from one detectable only through quantum comparisons? We study a real eight-dimensional cubic model in which two reductions of the same sphere of lifts retain different information. A marked reference identifies the lifts with a three-sphere. Quotienting by phase gives the Bloch sphere. Quotienting by sign gives its unit tangent bundle, whose points we provisionally interpret as events. A phase turn leaves the ray fixed and rotates its tangent direction through twice the angle. In a spin–marker family, joint correlations can recover that direction even when both marginal states are maximally mixed. We give conditions for a single interference frequency and describe the information required to select a reference. On a supplied round geometry, the two calibrated frames that identify events also enter the phase connection, spin transport and a torsion formula for scalar curvature. A static central body separates some of these roles. The construction specifies what these different records can distinguish. Whether a physical process makes such records stable, selects a spacetime and couples matter to its gravitational field remains open.

## The gravity addition I would make

### Near Remark 15

> One motivation for the sign identification is that the two representatives have the same gnomonic position. In the central-body example of §12, a smooth response respecting that identification admits circular orbits whose local speed approaches a finite, nonzero value as the chart radius grows. This supplies a concrete test of what the choice of response contributes beyond the identification itself.

This is enough to give the galaxy motivation early. If the motivation is stated explicitly as an interest in the dark-matter problem, add a single sentence about the observed flat outer parts of many disc-galaxy rotation curves and cite the observations. Avoid a claim that a chart change measures a dark-matter distribution.

### At the beginning of §12

Replace the sentence that reports the imported metric through an unread chapter once the author or drafter has checked the primary equations in *Mass-Descent*, §§2–4, and *Foundations-P1*. Suggested text follows.

> We use the neutral, nonrotating member of the analytic P1 family as a test geometry. The family was constructed to preserve the projective identification at finite leaf radius and the local Kerr–Newman limit of its rotating, charged member. In the static case the even profile also matches a specified weak-field circular-speed law. At finite radius the field equations require a supporting stress, whose sign we examine below. We take this geometry as an input to the active-space model.

If the paper has room for one more displayed equation, the radial coefficient makes the provenance transparent. With geometrized source length \(m_g=G_N M_{\rm src}/c^2\), geometrized charge \(Q_g\) and spin length \(a\), restore units of length squared in the project radial function,

\[
\Delta_\ell=\ell^2\sin^2\chi+a^2+Q_g^2\cos2\chi
                -2m_g\ell\sin\chi\cos2\chi.
\]

At \(a=Q_g=0\), division by \(\ell^2\sin^2\chi\) gives exactly the \(f\) in §12. At fixed \(r_*=\ell\chi,a,Q_g,m_g\), the large-\(\ell\) limit gives \(r_*^2+a^2+Q_g^2-2m_g r_*\). The remaining coefficients and the regularity qualifications are in *Mass-Descent* §4. The radial polynomial alone would not establish the full metric limit. Specify this as a Kerr–Newman **limit**. The neutral example already shows the importance of the finite-leaf matter sector, including the negative energy density near a neutral horizon in Proposition 99.

### After Proposition 99 — proposed short corollary

> **Circular speed at the quarter turn and at large chart radius.** In a calibrated central chart write \(q=\cos\chi\,I+i\sin\chi\,\hat n\cdot\boldsymbol\sigma\). The vector defined by
> \[
> \mathbf R\cdot\boldsymbol\sigma=-i\ell\left(\frac{2q}{\operatorname{tr}q}-I\right)
> \]
> is unchanged by \(q\mapsto-q\). On \(0<\chi<\pi/2\) its length is \(R_g=\ell\tan\chi\), whereas the areal radius of the metric is \(r=\ell\sin\chi\). For \(x=r/\ell\), let \(V\) be the tangential speed of a circular timelike geodesic measured by a local static observer. Then
> \[
> \frac{V^2}{c^2}=\frac{x f_x}{2f}=
> \frac{\mu(x^{-1}+2x)}{1-2\mu(x^{-1}-2x)}.
> \]
> Indeed, in the orbital plane the radial geodesic equation gives \(2rr_\chi(d\phi/dt)^2=c^2f_\chi\), and the static observer measures \(V=r|d\phi/dt|/\sqrt f\) in physical time units. Require \(f>0\) and \(0<V^2/c^2<1\). At \(\chi=\pi/4\), \(R_g=\ell\), the excess enclosed mass of Proposition 99 vanishes and \(f=1\), yet
> \[
> \frac{V^2}{c^2}=2\sqrt2\,\mu,\qquad
> \ell^2\mathring R=6-4\,\frac{V^2}{c^2}.
> \]
> For \(0<\mu<1\), the circular branch near the outer turn obeys
> \[
> \lim_{R_g\to\infty}\frac{V^2}{c^2}=\frac{3\mu}{1+2\mu}.
> \]
> This limit is approached at a finite areal radius. At the turn itself both derivatives in the radial balance vanish, so the limiting speed is a property of the approaching family. Matching this curve to observations requires a separate prescription for inferred radii and velocities.

The quarter-turn statement assumes \(2\sqrt2\,\mu<1\) for an actual timelike orbit. At this radius the value of the deformation is zero and its derivative is nonzero. The orbit responds to the derivative. This makes the connection to the curvature and mass discussion useful even to a reader with no interest in dark matter. The quarter turn here is a radial location. Do not identify it with a spinor phase turn without another map.

## Checks and limits for the gravity companion

### What the rotation curve really tests

Let \(u=R_g/\ell\). The exact expression in the chart is

\[
\frac{V^2}{c^2}
 =\frac{\mu(1+3u^2)}{u\sqrt{1+u^2}-2\mu(1-u^2)}.
\]

The Newtonian-looking inner regime requires \(\mu\ll x\ll1\). The outer limit is finite in the chart. The chart does no dynamical work in this calculation. In particular \(R_g\,d\phi/dt\) is not the speed measured by the static observer. The great circles of the round problem in Proposition 95 and the timelike circular geodesics of §12 are different curves in different metrics.

For a smooth reflection-even lapse in this gauge, the limit at \(\chi_e=\pi/2\), assuming \(f_e>0\), is \(-f_{\chi\chi}(\chi_e)/(2f_e)\). Parity fixes the first derivative at the turn. It leaves the second derivative free. For example \(f=1-2\mu\cos^4\chi/\sin\chi\) has the same pole and symmetry and gives zero limiting speed. In *Mass-Descent* §4A, matching the \(3\mu\) leading speed squared is one of the conditions fixing the two-harmonic profile. Its exact finite-\(\mu\) law is a consequence. Claiming a parameter-free prediction of the leading plateau from Law I(a) would be circular.

Two additional mathematical checks matter if the orbit becomes its own result.

- The derivative with respect to \(x\) of \(V^2/c^2\) is \(\mu(2x^2-16\mu x-1)/(x+4\mu x^2-2\mu)^2\). The quarter turn is a minimum to leading weak-field order only. Its curvature identity is exact.
- For specific angular momentum \(J\), set \(h=J^2/(c^2\ell^2)\). With dimensionless proper time \(s=c\tau/\ell\) the radial equation is \((d\chi/ds)^2+\mathcal V=\text{constant}\), with \(\mathcal V=f(1+h/x^2)\). On the circular branch
  \[
  h_{\rm circ}=\frac{\mu x^2(1+2x^2)}{x-3\mu+2\mu x^2}.
  \]
  Differentiate at fixed \(h\) before evaluating on that branch. The squared radial frequency is \((1-x^2)\mathcal V_{xx}/2\), where
  \[
  \left.\frac{\mathcal V_{xx}}{2}\right|_{h_{\rm circ}}
  \longrightarrow \frac{\mu(7-22\mu)}{1-\mu}.
  \]
  Thus in the weak regime \(0<\mu<7/22\) the circular orbits sufficiently near the turn are radially stable, with a restoring frequency that tends to zero. At \(\mu=7/22\) this leading test is inconclusive. An exact orbit at the turn requires a separate analysis.

**An observational test worth stating in the companion.** Observers obtain radii and speeds through light propagation, inclinations, distances and redshifts. A model must supply that map and handle distributed baryons. If we provisionally identify the local limiting \(V\) with the observed flat speed, take a weak field and set \(M_{\rm src}\) proportional to baryonic mass \(M_b\), then \(V_\infty^2\simeq3G_N M_{\rm src}/\ell\). A common \(\ell\) predicts \(M_b\propto V_\infty^2\). For the approximate observed benchmark \(M_b\propto V_f^4\), the selected leaf radius would instead have to scale as \(\ell\propto\sqrt{M_b}\). This is an opportunity to test the galaxy-specific inertial-background proposal. A stronger test would infer \(\ell\) independently of the outer speed and compare the predicted curve with resolved measurements.

For data and scatter see [Lelli, McGaugh and Schombert on SPARC](https://arxiv.org/abs/1606.09251) and [Lelli et al. on velocity definitions and the baryonic Tully–Fisher relation](https://arxiv.org/abs/1901.05966). The latter reports a fitted slope of \(3.85\pm0.09\) with systematic dependence on assumptions. Four is a useful approximate benchmark.

### What “double leaf” can mean

On the \(U=\sinh^2\eta-\sinh^2y>0\) patch of the doubled metric, hold \(\alpha,\eta\) fixed and quotient the two complementary translations. In the ordinary row the relationships are

\[
 |Q_g|/\ell=\sin\alpha,\quad a/\ell=\sinh\eta,\quad
 \sinh y=-\sinh\eta\cos\theta,\quad
 m_g/\ell=\varpi\sin\alpha\cos\alpha,\quad\varpi=2\lambda-1.
\]

The sign identification applies to the selected geometry as a further requirement. This is the concrete connection between the wider program and the central example. Start from a regular conditional metric before passing to the neutral nonrotating member. At fixed positive \(m_g\), the neutral limit needs unbounded signed contrast in this parametrization. Also \(a\to0\) collapses \(U\) at fixed \(\theta\). The simultaneous substitution \(\alpha=\eta=y=0\) into the displayed eight-dimensional chart is singular. Avoid the claim that a finite convex weight produces every physical mass on this branch.

Suggested wording if the double leaf is mentioned at all in the main text follows.

> The two frozen backgrounds admit descriptions as real sections of a common complex geometry. The rotating family also has an eight-real-dimensional extension in which one conditions on source parameters to recover an ordinary four-dimensional metric. Here we use only the resulting four-dimensional exterior.

The stronger claim that the coupled metric is the real part of a holomorphic four-complex-dimensional metric fails for the specific analytic P1 and earlier local profiles. The companion note gives the curvature proof. This distinction leaves intact the real-section observation and the algebraic comparison at a single tangent space. It should also prevent conflating the cubic's eight real dimensions with a derived globally parallel cubic structure on the curved metric.

## Revisions before circulating a new draft

### 1. Correct the scope of the folded-likelihood statement

**Highest priority.** Proposition 62(c) is right. The sentence immediately after it, “Counts of events at the starting calibration cannot move the reference,” is too strong. Revise the summary in §1.3, the abstract, and any corresponding language in the conclusion. Sign folding removes first-order information at the starting point and prevents a unique signed displacement. A symmetric distribution can have a minimum there.

Take the equal-weight events of \(e_1,e_2,(e_1+e_2)/\sqrt2\) and set \(\zeta=t e_1\) with real \(t\). The three quadratic coefficients in Proposition 62(b) are \(8,-2,3\). Therefore

\[
L(t e_1)-L(0)=3t^2+O(t^4).
\]

In this example the origin fails to maximize the folded likelihood. The log likelihood tends to \(-\infty\) as \(\|\zeta\|\to1\). At most one of the three distinct event pairs can become aligned with the limiting direction. Its diverging contribution is outweighed by the two others. More explicitly, with \(\epsilon=1-\|\zeta\|\), its log density is at most \(-2\log\epsilon+O(1)\), while the others are \(2\log\epsilon+O(1)\). Thus at least one interior off-centre maximizing pair exists. No uniqueness claim for that pair is needed.

Suggested replacement follows.

> Event counts at one calibration can favour a displaced reference. They cannot distinguish opposite displacements or reproduce the likelihood of the signed lifts in general. At the starting reference the folded score vanishes, and information about a displacement first appears at second order.

This is a useful positive result for the project. The surviving record can favour a direction up to sign while losing its orientation. Keep the reference likelihood separate from the coefficient of a path in an agreeing superposition.

Also retitle Proposition 63 “The selected line alone fixes no invariant Lorentzian four-plane for \(B\).” The obstruction concerns an equivariant choice for the restriction of \(B\). The determinant on Hermitian \(2\times2\) blocks still has Lorentzian signature.

### 2. Separate the two roles of the block in §9

In Propositions 67 and 74 the same expression \(Q_P(b)=b^\dagger\operatorname{adj}(P)b\) plays two roles. A future timelike \(P_{\rm obs}\) supplies a positive form. A future null \(P_{\rm wave}\) gives a semidefinite form, and any massless column satisfying \(\operatorname{adj}(P_{\rm wave})b=0\) has \(Q_{P_{\rm wave}}(b)=0\). This zero is exactly what one wants from a characteristic equation. It cannot normalize the very same nonzero solution.

Add a sentence explaining that a positive readout uses a timelike block chosen for the comparison. The propagation block can be null. The algebra relates the two uses, while choosing the measuring frame, dynamics, state normalization and statistical interpretation needs more input. This will help readers understand what the paper has actually obtained about interference.

### 3. Keep the action claim at the level established

Proposition 81 shows why fixing a quadratic pairing need not fix the cubic response. To turn this into a theorem about gravitational records one would need, for example, two admissible stationary configurations with the same reduced state under a specified readout and a different variation of the material action under the same lifted change of base metric. Equal quadratic forms alone do not provide this example.

Keep the current separation of a partial expectation from a variational source. Likewise the lane identity gives a torsion expression for the Einstein–Hilbert density with the appropriate divergence and conventions on supplied geometries. It leaves open why precisely this term, coupling and quotient appear, and whether the allowed variations span those needed for the full Einstein equations. The factor of one half on a two-sheeted cover requires an integrand that descends. It is not a prescription for averaging arbitrary nonmatching matter on the two sheets.

### 4. Give two short analytic proofs in §11.6

**Proposition 92.** Replace the numerical conformity check with the following differential identity. For Hermitian \(X\) and \(U=(I+iX)(I-iX)^{-1}\),

\[
U^{-1}dU=2i(I+iX)^{-1}dX(I-iX)^{-1},\qquad
\det(U^{-1}dU)=\frac{-4\det(dX)}{|\det(I-iX)|^2}.
\]

The target form in the proposition equals the determinant on \(\mathfrak u(2)\). The factor comparing it to \(-\det(dX)\) is positive. Here each determinant of a differential is evaluated on one tangent vector. Polarization gives the bilinear statement.

**Propositions 94–95.** In the abstract use “At fixed energy the ray action involves the difference of two solid angles.” The exact answer is \(E[2\pi w+(\Omega_a-\Omega_b)/2]\). Keep the energy factor, winding and choice of section in the main text. The phase in an exponential uses action divided by \(\hbar\) in physical units. When changing spanning surfaces or spinor sections, transform the winding consistently so the combined integral remains well defined.

For an analytic proof of the flat limit take a point \(X\in\mathbb R^3\) on the directed line with unit direction \(e\). Put

\[
q(X)=\frac{I+i X\cdot\boldsymbol\sigma/\ell}{\sqrt{1+|X|^2/\ell^2}},\qquad
q^{-1}dq=i\vartheta\cdot\boldsymbol\sigma,\qquad
\vartheta=\frac{\ell\,dX+X\times dX}{\ell^2+|X|^2}.
\]

Choosing \(b=qa\) at this point gives \(\theta=-E u_a\cdot\vartheta\), with \(-u_a=\vartheta(e)/|\vartheta(e)|\). Use \(E=P\ell\). For any vectors \(v,w\),

\[
\vartheta(v)\cdot\vartheta(w)=
\frac{(\ell^2+|X|^2)v\cdot w-(X\cdot v)(X\cdot w)}
{(\ell^2+|X|^2)^2}.
\]

The terms that are linear in \(\ell\) cancel by antisymmetry of the cross product. Hence \(\theta=P\ell\,\vartheta(e)\cdot\vartheta(dX)/|\vartheta(e)|=P\,e\cdot dX+O(\ell^{-2})\), with the same control on first derivatives on compact sets of line data. Taking \(d\) proves the stated limit \(P\sum_i de_i\wedge dX_i+O(\ell^{-2})\). This gives the gnomonic chart a reason to appear just before the central-body application.

### 5. Smaller corrections and conventions

- **§11.4, before Proposition 89.** With the displayed Dirac matrices and the ordering of Proposition 70 use \(l=(\mathrm{upper}-\mathrm{lower})/\sqrt2,\ r=(\mathrm{upper}+\mathrm{lower})/\sqrt2\). The matrix \(2^{-1/2}\left(\begin{smallmatrix}1&-1\\1&1\end{smallmatrix}\right)\) conjugates \(\tau_3\) to \(\tau_1\) and preserves \(i\tau_2\). State that the flux along the spin axis has sign \(k\). The formula \(T^{0a}=2\nu k\,u^a/3\) already contains that sign.
- **§12 and Remark 71.** Reserve \(M_{\rm src}\) for physical source mass, \(m_g=G_N M_{\rm src}/c^2=\ell\mu\) for the mass length, and \(m\) for the Dirac coupling. Proposition 99 uses \(M\) as a length after the opening used it as a mass. Use \(c=1\) consistently within a calculation or distinguish the speed of light from the fixed cotangent norm in Proposition 95.
- **After Proposition 101.** Keep the scheme qualification attached to the order statement. For a static scalar in this metric with signature \((-+++)\), the possible local term has \(\ell^4\Box\mathring R=\mu(58/x-132x)+O(\mu^2)\) away from the pole. The first-order distinction between Euler and Weyl-squared contributions is a statement about those two terms. A scheme-independent full local trace does not follow. To check, apply the round radial Laplacian \((1-x^2)\partial_x^2+(2/x-3x)\partial_x\) to \(\ell^2\mathring R=6+\mu(44x-30/x)\) at first order.
- **Appendix D, Proposition 106.** At \(s=0\), \(m=\pm1\) tie for \(k=1\), giving four lowest modes. Apply \(m=\operatorname{sign}s\) only for \(s\ne0\). Typeset the metric term as \(ds^2/[4(1-s^2)]\).
- **Disclosure.** Keep separate the origin of the physical questions, the production of formulas and prose, checks actually run, and the checks the author has personally completed. Preserve the corrected distinction between the 2024 interference motivation and an articulated Bloch-arena idea in early 2026. A numerical check by a second model does not substitute for the author's review of a proof.

## Source trail and scope

The review uses R1407's active text and the earlier R1403 source in the workspace. For the gravity material I consulted the available project chapters *Foundations-P1* §§3, 5–7, *Mass-Descent* §§2–4, *Walkthrough* §8, *Doubled-Leaf-Metric* §§1–5 and 8–9, *What-the-Full-Space-Is* §§2–3, and the available cubic foundations v0.9 §§8e, 8h and 8i. The paper cites v0.10. I did not independently check that edition. In a public manuscript, cite a stable accessible version of the actual project equations, and distinguish it from the [standard Kerr–Newman review by Adamo and Newman](https://arxiv.org/abs/1410.6626).

I checked the folded-likelihood example, orbit formulas, radial stability limit, quarter-turn curvature relation, leading scalar Laplacian, spinor change of basis and the gnomonic pullback algebraically. The companion note contains executable checks for the separate curvature-rank claim. A temporary build of the manuscript using substitute font and bibliography settings produced 55 pages and resolved the internal references and citation keys. The available installation lacked the original biblatex/Biber setup, so this was a structural build check. The submitted TeX remains unchanged.
