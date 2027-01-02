# R1525 review for Claude and Ajax

**1 January 2027 · Review of the attached Active Space series, with R1578 note 21, revised copy**

## The verdict

R1525 improves the explanation of the square of a wave. I would keep the new argument, repair one uniqueness proof, and recast the claim about recording a bit. The last change opens the most interesting line of research here. One can now compute a case in which the observer's event counts stay fixed, the preferred reference changes, and the possible conditional references have an exactly bounded spread. In that case the reference selected by probability also encodes a particular moment of the energy density. This is a concrete link between selection and a potential source for gravity. It does not yet choose the law of gravity.

I would give the next round one organizing question. **What information does a physical record add beyond the event probabilities, and which part of that information is allowed to determine a gravitational field?** The phase, the overlap of the marks, the conditional state and the actual choice of measurement all matter to this question. They can now be separated in a small calculation.

### Decisions I would make now

| Passage | Verdict | Change |
|---|---|---|
| Network, “What a place reads”, Paper I abstract and after Prop. 38 | Keep the local square | Give the two independent transformations, the ray assumption and the density law. Separate position probability from the probability of a general outcome. |
| Network, Prop. 14(d) and R1525 record §3 | Repair before relying on uniqueness | Require analytic coherent matrix elements after stripping off normalizations, or work with bounded regional effects. Nullity alone cannot give uniqueness. |
| Network, photon paragraph and record §5 | Keep the example and the field relation | State helicity, positive frequency and gauge. Specify the class excluded by the all-view argument. Add the radial reconstruction below if space permits. |
| Event paper §4 and record §8 | Correct the interpretation | A passive event quotient and an unread parity record have the same restricted statistics. A retained outcome is a coherent parity eigenstate. |
| Paper I, reality and the clock | Keep the shorter argument | Within the stated real forms the clock condition is doing work. The conditions include a continuous nontrivial symmetry commuting with a transitive group. |
| Vertex §8 | Keep with domain and sign | Use three **independent** null directions and fix the sign of the determinant branch. Use log absolute determinant if both branches are discussed. |
| Paper II after Prop. 34 | Correction accepted | Keep the factor at each endpoint. Omitting an unobserved stop alone allows mode projections. |
| Records §8 and Paper II, “An electron in its own field” | Add a consistency test | Compare two ways of reading the same distant recorder before using conditional references as locally distinguishable sources. |
| Revised note 21 | Keep the failed historical test and the build qualification | Record the precise build and the limitations on any claim of blindness. |

### Scope of the review

I compared the R1525 archive with R1524. The five changed manuscripts are Paper I, Paper II, Network, Event and Vertex. I read the R1525 technical record, checked the changed arguments, reran the two most recent scripts, and developed independent tests below. I did not perform a fresh line-by-line audit of all unchanged material, an exhaustive search for priority, or a blind rescore.

* The 759 listed checksums matched. The round scripts passed 30/30 and 33/33. Last-digit numerical differences in the B6 output do not affect its conclusion.
* The 11 supplied PDFs reproduced locally across 295 pages in page text and grayscale rendering at 72 dpi. The link comparison covered 2,088 links, including 1,993 internal targets. That verifies the delivery and build, not all mathematical claims or live URLs.
* The kit includes optional TeX and PDFs of four papers with a combined patch. The new research below is separate from those edits. No source archive or website was changed.
* The strongest independent tests use explicit counterexamples, coefficient identities and integration of the underlying distributions. A test that checks whether a denominator vanishes cannot show that all other invariants have disappeared.

## 1. Why a local reading is quadratic

Suppose a single aligned massless ray has amplitude magnitude $a$. The field representation assigns it the transformation $\Omega^{-s-1}D^s a$. Count rays per volume with a factor of their energy to power $n$. The proposed local readout $f$ must then satisfy

$$
f(\Omega^{-s-1}D^s a)=\Omega^{-3-n}D^{1+n} f(a).
$$

**A shorter proof.** Set both independent factors to the same positive number $t$. Then $f(a/t)=f(a)/t^2$. This already fixes $f(a)=C a^2$. No power-law ansatz and no regularity assumption on $f$ are needed. Vary the Doppler factor with scale fixed and get $n=2s-1$. In this class a spin-half wave gives a number density, a photon gives an energy density, and spin two gives a third energy moment by transformation weight. The integrated spin-two expression in this model is $(E^3-E)/24$ with the stated normalization.

The proof is short because the assumptions are precise. One must be able to change scale and boost independently. The full conformal comparison permits it. The single-view restriction $\Omega=1/D$ loses that step. A place reads only this amplitude, a particular field and weight are chosen, and the output transforms as a ray density. Position probability also needs positivity and a unit integral. A standard mixture on density matrices is stronger than classical averaging over a list of preparations.

**Suggested short account**

> The program now gives two conditional reasons for a square. Equivalent refinements of histories constrain the weight of a sum of route amplitudes. Separately, if a place reads only the magnitude of an aligned massless wave and all allowed changes of scale and motion count rays consistently, its density is quadratic. The spin determines what that density measures. For spin one half it can be normalized as position probability. For light it measures energy. For a massive electron, local conservation with Dirac dynamics supplies a separate argument.

It remains open why a detector implements these premises, what supplies the full dynamics and why the phase is the physical action in units of $\hbar$. In particular the local power theorem does not fix the coefficient of a relative phase in an arbitrary interferometer.

**A useful strengthening.** Appendix A gives two proofs with the dynamical equations supplied. For a free massive spinor, conservation for arbitrary initial data and phase independence force a smooth local density to be quadratic and to weight both chiral halves equally. For Maxwell data, rotations and conservation constrain the density even for crossing waves and standing waves, where a single ray direction is unavailable. These are good bridges to conventional field theory. They assume the equations which the deeper program hopes eventually to explain.

## 2. The one proof I would repair immediately

The denominator of one candidate invariant vanishes at a null line. That does not exhaust the invariants. An example is the phase of

$$
\frac{\langle T,Z\rangle\langle Z,T'\rangle}{\langle T,T'\rangle}.
$$

It changes with $Z$ for suitable fixed references. Worse, the algebraic formulation of Prop. 14(d) admits a competing sesquilinear form on finite coherent combinations. With unit negative reference representatives multiply the proposed matrix element by $|\langle T,T'\rangle|^{-2\tau}$. This leaves its coherent diagonal and covariance unchanged. Appendix A shows when the modification is positive and why it typically spoils the total for superposed states.

The counterexample does **not** give a second normalized probability observable. It identifies a missing hypothesis in the theorem as printed. Analytic dependence of input vectors does not by itself make every algebraic form on their span analytic.

> On unnormalized coherent vectors, require the matrix elements of the form to be antiholomorphic in the bra label and holomorphic in the ket label. Covariance fixes the diagonal. The independent powers in its expansion in a coordinate and its conjugate determine every coefficient of the two-variable kernel. This proves the stated product formula by polarization.

For a probability measurement I prefer to integrate over a finite region first. Positivity and normalization give an effect between zero and the identity, which supplies the continuity needed for polarization. This route also accommodates a point density that is unbounded. The energy case needs its own domain or regularity condition.

Three smaller changes matter. B2 requires more than one spatial dimension. B3 tests the shape over events and misses a packet-dependent normalization factor. B8 can be replaced by an expansion through fourth order for an arbitrary positive weight, given in Appendix A. In Prop. 14(c) the dimension count is at generic rank. Many distinct null lines can lie in a two-dimensional complex subspace.

## 3. What can actually be recovered from a photon?

The comparison of 4% of the chance with 1% of the energy in $|z_1|^2<0.1$ is good. It is a prediction of two specified mathematical response rules. A device that samples one of them still needs its coupling and calibration specified.

For a free, positive-frequency wave of one helicity in transverse radiation gauge, the direct amplitude $\Phi_0$ is proportional to $A^+$, while its time derivative gives the complex Maxwell strength. The particularly useful extension is that **the whole set of channels can be recovered from that same complex field across the leaf**. For the normalization, matrix coordinate $Z$ and tensor convention of Appendix B,

$$
\boxed{\displaystyle
\Phi_L(Z)=\frac{\sqrt2}{L!}\int_0^1 t(1-t)^L(D^L\mathcal F)(tZ)\,dt.}
$$

Here the derivative acts on the polynomial continuation before evaluation. The formula follows mode by mode from a beta integral. The checks include exact coefficients through degree 60 and packets with several axes.

This gives the old radial idea a precise role. A boundary mode of degree $d$ continues radially with factor $t^d$. With $t=\exp(-\tau/\ell)$ this corresponds to imaginary-time evolution with the ground energy removed. The radius in that identity is an auxiliary continuation parameter. The construction requires the phases of the wave across the sphere. It does not require another freely adjustable field or prove that the auxiliary radius is an additional measured dimension.

There is no conflict with the result that no finite list of derivatives at one physical place determines this chance. A global reconstruction and a local rule answer different questions. The Hilbert variation of a conventional Maxwell action gives the energy stress once that action and metric have been chosen. It does not supply a detector for the full channel sum.

I would narrow any claim that photons have no position probability. Appendix B proves a failure for the specified all-view stream and quadratic response, with exact wave residuals $-1$ and $-2$ for the two mismatches. The flat-space Weinberg–Witten bounds are a comparison. They concern specified covariant conserved currents or tensors. A different construction can use a global vector from the initial data, as in §6 of [Kiessling and Tahvildar-Zadeh](https://arxiv.org/pdf/1801.00268). Such a prescription has to be tested against the actual hypotheses before it is claimed as a contradiction.


## 4. The main interpretive correction, and the calculation it makes possible

A **passive identification** of two antipodal lifts means the permitted event effects commute with parity $P|d\rangle=(-1)^d|d\rangle$. For every such effect $A$,

$$
\operatorname{tr}(A\sigma)=
\operatorname{tr}\!\left[A\,\frac{\sigma+P\sigma P}{2}\right].
$$

The right side gives exactly the statistics after an ideal measurement of parity **with the result ignored**. This is a restricted observational equivalence. It does not say that a physical marker exists. It makes no promise of equivalence at other references.

**Keeping the outcome** changes the answer again. Let $r=\tanh\rho>0$ be the original ball coordinate along an axis at $T_0$. Let $|+\rangle,|-\rangle$ denote the lowest photons at $+r,-r$, so $P|+\rangle=|-\rangle$. Write

$$
 C=\cosh(2\rho),\qquad S=\sinh(2\rho),\qquad q=\langle+|-\rangle=C^{-3}.
$$

For an ideal parity record on $|+\rangle$ the outcomes and conditional states are

$$
p_\pm=\frac{1\pm q}{2},\qquad
|e/o\rangle=\frac{|+\rangle\pm|-\rangle}{\sqrt{2(1\pm q)}} .
$$

The mirror decomposition of the unread state *is* equiprobable. These parity outcomes generally are not. Write $H_T$ for dimensionless energy, in units $\hbar c_{\rm light}/\ell$, measured at the original displaced target. Its expected values on the two mirrors are $2$ and $2+3S^2$. Since the first is a lowest eigenstate, $\langle+|H_T|-\rangle=2q$. It follows that

$$
\langle H_T\rangle_{e/o}=2+\frac{3 S^2}{2(1\pm q)},\qquad
\langle H_T\rangle_{\rm unread}=2+\frac32 S^2 .
$$

At $r=1/2$ we get the following comparison.

| Conditional ensemble | First outcome | Second outcome | Unread mean |
|---|---:|---:|---:|
| Known parity, probabilities | 0.608 | 0.392 | 1 |
| Known parity, energy expectations | 4.192982 | 5.401361 | 4.666667 |
| Mirror labels, probabilities | 0.5 | 0.5 | 1 |
| Mirror labels, energy expectations | 2 | 7.333333 | 4.666667 |

These are conditional expectations, not necessarily the outcomes of an energy measurement. The energy at $T_0$ commutes with parity and its whole distribution is unchanged if the result is discarded. No work source follows from changing which Hamiltonian is being evaluated.

**Proposed sentence for the Event paper**

> At a fixed reference the event effects are blind to even–odd coherence. An ideal parity record, when its outcome is ignored, therefore preserves all these event counts while it can change the lift distribution seen by another reference. Keeping the actual result gives the even or odd superposition of the mirror waves.

## 5. Two rules for the selected reference separate under a partial record

This is a proposed extension of R1525. The complete derivation for complex marks is in Appendix C. First take even and odd marker states with real overlap $0\le c\le1$, no added phase. Tracing out the marker gives a mixture of the two mirror states with weights $(1+c)/2$ and $(1-c)/2$. Every value of $c$ gives exactly the same event probabilities at $T_0$. We now use **the full lift distribution**, which retains what that particular event report leaves out.

Let $t$ be the trial signed rapidity along the axis. Taking the lift probabilities as fixed weights, the reference cost of Paper I, up to a constant and its overall convention, is

$$
F(t)=(1+c)\log\cosh(t-\rho)+(1-c)\log\cosh(t+\rho).
$$

The comparison energy obtained by transporting the photon energy density is

$$
U(t)=\tfrac12+\tfrac32\big[C\cosh(2t)-cS\sinh(2t)\big].
$$

Both functions are strictly convex here. The respective stationary references satisfy

$$
\boxed{\sinh(2t_P)=cS,\qquad \tanh(2t_E)=cS/C.}
$$

At $c=1$ both select $T$. At $c=0$ both select $T_0$. In between,

$$
0<t_E<t_P<\rho,\qquad
t_P-t_E=2c(1-c^2)\rho^3+O(\rho^5).
$$

To see the ordering, put $t_P$ into the energy derivative. Its value is $3cS(C-\sqrt{1+c^2 S^2})>0$. The two principles agree to first order at small separations, so checking endpoints and the weak limit would have hidden the difference. With $r=c=1/2$ the respective ball coordinates $u=\tanh t$ are **0.302776** and **0.208712**.

This is not a contradiction of the papers. Energy minimization here is a deliberately chosen comparator. It is different from the fixed-weight likelihood rule and from varying a full Einstein–Hilbert plus matter action. The test tells us exactly where an identification between those principles would require more physics.

### A small variational model of the proposed joint conditioning

Use a dimensionless coefficient $\gamma\ge0$ in $J=F+\gamma U$ for this one degree of freedom. Then

$$
0=\frac{2(\sinh 2t-c S)}{\cosh 2t+C}
    +3\gamma(C\sinh 2t-cS\cosh 2t).
$$

There is a unique solution. It moves monotonically from $t_P$ toward $t_E$ as the energy penalty increases, since $dt/d\gamma=-U'/(F''+\gamma U'')$ on the solution. For $r=c=1/2$ the ball coordinate is 0.30278 at zero, 0.26995 at $\gamma=0.1$, 0.22344 at one and 0.20871 in the infinite-penalty limit. This gives a benchmark for a more complete selection action. The coupling has not been fixed and a spacetime field equation has not been derived.

If the marks have a relative phase, put $c=\langle m_e|m_o\rangle$ in the phase convention of Appendix C. The two references still point along the same complex direction, with effective coefficient $g=\operatorname{Re}c+iC^{-4}\operatorname{Im}c$. They need not move along the original real diameter. With $c=i$ the markers are identical as rays and tell nothing apart. A relative phase alone moves the references off the diameter. At $r=1/2$ it gives exactly the same energy at $T$ as complete parity dephasing. No interpretation of this energy shift as an amount of information works without controlling the phase.

## 6. A sharper result for active reasoning

**Proposed proposition.** Restrict to the two-dimensional space spanned by the two mirror photons at a fixed nonzero $r$. For *every* density matrix supported there, let $u_P$ be the reference selected by the full lift likelihood, and define its coordinate

$$
R(u_P)=\frac{2u_P}{1-|u_P|^2}.
$$

This is the spatial component in the hyperboloid representation of this complex disk at the doubled rapidity. It is not the distance itself. Let $G_\sigma(z)$ be the dimensionless energy density at $T_0$ in the notation of Appendix C, with the other coordinate integrated out. Then

$$
\boxed{\displaystyle R(u_P)=\frac23\int z\,G_\sigma(z)\,d\sigma_{\rm Haar}.}
$$

Thus **in this family a coordinate of the likelihood optimum is an affine energy moment**. It is an example of an expectation emerging from reference selection itself. That is a narrower claim than identifying the entire stress tensor or minimizing total energy.

### Proof

Use the orthonormal even and odd states of §4. Put $a=\sqrt{1-q^2}$ and write the matrix of an arbitrary supported state as

$$
\sigma=\frac12
\begin{pmatrix}1+z_0&x-iy\\x+iy&1-z_0\end{pmatrix},
\qquad x^2+y^2+z_0^2\le1 .
$$

For the chance kernel in Appendix C, every even moment $\int z^{2j}P_\sigma$ equals $r^{2j}$. Odd moments equal $r^{2j+1}(x+iqy)/a$. The even-moment matrices are multiples of the identity on this two-dimensional space. This follows directly by inserting the two normalized sums and differences into the four coherent matrix elements in Appendix C. The odd moments are off diagonal in parity. Summing the series for the stationarity condition $\int (z-u)/(1-\bar u z)P_\sigma=0$ gives

$$
R(u_P)=\frac S a(x+i C^{-4}y).
$$

The energy dipole is also odd under parity. Its two off-diagonal components are fixed by the real and imaginary coherence tests of Appendix C, which have $(x,y)=(a,0),(0,a)$ respectively. They give $\int zG_\sigma=\tfrac32(S/a)(x+iC^{-4}y)$ for all supported states, proving the claim. All integrals use the fixed initial reference. For $r=0$ the support collapses and the conclusion for the sole state is trivial.

**Boundary check.** Take instead an equal mixture of lowest states at $0$ and $r$ along one axis in the original coordinate. The likelihood selects the midpoint $t=\rho/2$, so its $R$ is $\sinh\rho$. The mean of the individual $R$ values in that coordinate is $\tfrac12\sinh(2\rho)$. These differ for $\rho>0$. The fixed mirror center and family are essential. There is no general theorem that optimum and averaging commute.

### Exactly how much variation can a recorder reveal?

For the partially marked state the Bloch coordinates are $\bar v=(a\operatorname{Re}c,a\operatorname{Im}c,q)$. Decompose it into conditional states $\sigma_j$ with probabilities $p_j$. Every positive component is supported on the same subspace. Write $R_j=R(u_{P,j})$. For every such ensemble,

$$
\sum_jp_jR_j=R(u_P),\qquad
\boxed{\displaystyle
0\le\sum_jp_j|R_j-R(u_P)|^2\le S^2(1-|c|^2).}
$$

Both bounds are attained, even for pure decompositions. From the formula above the variance is

$$
\frac{S^2}{a^2}\left[\operatorname{Var}(x)+C^{-8}\operatorname{Var}(y)\right].
$$

The sum of the three coordinate variances is at most $1-|\bar v|^2=a^2(1-|c|^2)$. For the upper endpoint hold $y,z_0$ fixed and use the two points where the line through $\bar v$ parallel to the $x$ axis meets the unit Bloch sphere. Mix them to get $\bar v$. For the lower endpoint hold $x,y$ fixed and vary only $z_0$. Convex combinations of these decompositions attain every intermediate value. For a pure joint state with access to the purifying recorder, the usual ensemble construction realizes these decompositions by measurements on that recorder. If the allowed record operations are more restricted, this remains a bound.

At $r=c=1/2$ the upper endpoint is $4/3$ in the coordinate $R$. The original events remain unchanged across the unread family. A retained result may change individual counts. The mean of $R$ is fixed at a given unread state even when the spread varies. This is where an index-dependent theory can say more than a single expectation.

### Contact with the extra direction in Paper I, Prop. 39

Use the *same marker overlap magnitude* in Paper I's balanced family. Its comparison circle has length $L_{\rm marker}=\pi\sqrt{1-|c|^2}$. Thus

$$
\frac{\operatorname{Var}_{\max}(R)}{\sinh^2(2\rho)}
=\left(\frac{L_{\rm marker}}{\pi}\right)^2.
$$

The parity alternatives here have unequal prior probabilities. To match by the **actual reduced-state purity** instead, the length parameter of the equal-purity member of Paper I's family obeys

$$
\left(\frac{L_{\rm purity}}{\pi}\right)^2
=2(1-\operatorname{tr}\sigma^2)=4\det\sigma
=(1-q^2)(1-|c|^2).
$$

These are two well-defined comparisons. Identifying the physical path in the photon–marker family with the particular loop of Prop. 39 would require an additional map. Equality of one scalar or even equality of Schmidt coefficients cannot establish that identification.

For real overlap, the transport minimum satisfies a further simple identity,

$$
\left(\frac{2U_{\min}-1}{3}\right)^2-1
=\operatorname{Var}_{\max}(R).
$$

For a complex overlap the left side exceeds the right by $S^2(1-C^{-8})(\operatorname{Im}c)^2$. The excess isolates the phase contribution in the fixed preparation convention. It gives a precise check on any attempt to infer record formation from an energy measurement.


## 7. The gravity test I would run before trying to interpret the spread

The papers have already recognized the difference between a list of spacetimes, one agreeing superposition and a statistical average. The following example sharpens the issue. It also avoids an assumption that every decomposition of a quantum state is automatically an actual list of different physical histories.

At complete dephasing the system and an accessible recorder can be pure together,

$$
|\Xi\rangle=\sqrt{p_+}|e\rangle|0\rangle+\sqrt{p_-}|o\rangle|1\rangle .
$$

* Reading $0,1$ prepares the parity ensembles. Both conditional lift distributions are even and their likelihood optima are at $T_0$.
* Reading the recorder in the sum and difference basis prepares the two mirror states with equal chances. Their optima are at $+r,-r$.
* Without the recorder outcome, the local density matrix, the event histogram, the mean energy and the mean $R$ are identical. The conditional mean of the squared distance of the optima from $T_0$ is respectively zero and $\rho^2$.

A rule that publicly reveals the conditional optimum through a local gravitational probe before the recorder result can arrive would have to explain why this choice of basis is not itself a message. This is a **consistency test**, not an assertion that the existing manuscripts predict faster-than-light communication. A coordinate of a reference is not automatically a signal or a gauge-invariant measurement.

**A formal requirement for the next action.** For a local probe outcome $b$, a remote choice $y$ and a remote result $j$, demand, outside causal contact,

$$
\sum_j p(j|y)\,p(b|j,y)
=\sum_j p(j|y')\,p(b|j,y').
$$

Check the full distribution. Agreement of the mean field by itself does not ensure agreement of field fluctuations. If the probe response depends only on the conditional state, requiring this for every decomposition forces that response to be affine on the accessible state set. In the two-state example an affine function of $R$ has just that property. An uncorrected law measuring $|R|^2$ of the conditional optimum does not. Further possibilities include a response to the joint system and recorder, causal propagation of a record, or restrictions on which conditioning can be locally read. These have different physical content.

A useful way to pursue Law I is to vary the action with a *local* probe coupled to the jointly selected fields, specifying the accessible records and the boundary data. For a stationary auxiliary reference $u_*(g)$ the first variation of the on-shell action is its explicit metric variation, because the term multiplying $\delta u_*$ vanishes at stationarity. Dependence on the reference returns in the response to another perturbation. In a nonsingular gauge-fixed finite reduction,

$$
J_{\rm eff,gg}=J_{gg}-J_{gu}J_{uu}^{-1}J_{ug}.
$$

This gives a place to test the distinction between the affine first response above and a response sensitive to spread. The formula is ordinary stationary elimination. It is neither a derivation of a gravitational noise spectrum nor permission to equate a conditional variance to gravity. The family above supplies a check that a proposed second response must pass.

For background on the ensemble premise see [Hughston, Jozsa and Wootters, 1993](https://doi.org/10.1016/0375-9601(93)90880-9). For the related restrictions on nonlinear dynamics see [Simon, Bužek and Gisin, 2001](https://arxiv.org/abs/quant-ph/0102125). The local test above uses only ordinary steering of the two-dimensional support and the displayed choice of measurement. Any proposed departure from the usual operational assumptions should specify which assumption changes.

## 8. Paper I and the positive cone of the cubic

The shortened real-form argument is sound within its scope. A compact traceless Hermitian form has no nonzero rank-one element, and light here means a singular point of the determinant hypersurface, not just a zero determinant. For the split real case a continuous clock in the inner symmetry group commuting with a transitive group cannot work. A real three by three representative has a real eigenline. Commutation and transitivity force it to fix every projected line. A projectively trivial scalar cannot supply the clock. State explicitly the action and the required commutation. A weaker condition such as the existence of *some* family of clocks would be another question.

I like the positive cone result for a more operational reason. With $Y=XJ\ge0$, $\operatorname{tr}(JY)=0$, write $Y=WW^\dagger$ with $r=\operatorname{rank}Y$ columns. Diagonalize the traceless $W^\dagger JW$, then change columns by a unitary Fourier matrix of order $r$. The new diagonal entries are all its mean eigenvalue, zero. Each nonzero column is null. Conversely, $r$ rank-one outer products have rank at most $r$. Thus the **minimum** number of such null contributions is the rank. At full rank and up to sign, three independent ones characterize the definite region. The boundary has smaller rank, where the log determinant metric is singular. The count of contributions alone does not identify individual particles, color or generations.

On the definite branch one can use a real $\log |D|$. The physical convention $\log D$ requires the corresponding sign. On an indefinite Hermitian branch, before imposing the trace condition the full quadratic form has inertia $(5,4)$, so one linear condition cannot remove all negative directions. The sign qualification belongs in the short account too.

## 9. Reply to the corrected “For the black hole conversation 21” (R1578)

I used the replacement copy ending in `(1).md`. Its late changes are important. Sections 1–4 of that note were written before the new papers reached the repository. The note checks some calculations. My comments above use the attached R1525 manuscripts themselves.

**The historical prediction.** Keep the reported failure as the headline. The two sets of category counts do add to 94 and 67, totaling 161. The note says the sensitivity checks were made after the result was known. Present them as diagnostics, keep the raw comparison primary for A, and retain the prospectively specified rule for B and C. A concentration of missing commitments in a particular theme may explain a loss. It cannot change the original verdict. The external quotation audit and mapping at the cited Git commit were not repeated in this review.

**Blindness.** The revised note says the scorer used a new conversation, received a files-only instruction, and was not told the prediction in the prompt. Report precisely that as the account provided. The scorer's reply on prior exposure has not been supplied here. I would leave that field unverified. I have seen outcomes and am unsuitable as a fresh blind second scorer of A. A second coder should work independently, without the verdicts, mapping or post-hoc diagnostics. Save the initial report before reconciliation.

**Pagination.** Both statements can be true. The uploaded network PDF and my reproduction have 39 pages. The site's different build is reported to have 40, with four lines on the last page. In the supplied copy the last reference left about half a line in the estimated text area. The optional revision has about nine lines free on page 39 locally, after tightening the end questions and conclusion. It retains all 106 bibliography entries. The public count should follow the actual served PDF. The site build has not been rerun here. For future rounds generate the count from the deployed file and store its digest with the build record.

**For the short site story.** Use the sentence in §1, retain the failed prediction beside it, and drop any statement that a passive event quotient establishes the existence of a record. The correction about a shared clock and the endpoint factor in the stop argument should stay. I would not claim priority for the power law from a short search.

## 10. What I would put into the next round

1. **Immediate manuscript fixes.** Adopt the analytic qualification, the passive versus measured parity distinction, the proper scope of the square, and the determinant branch. The optional patch applies to the supplied R1525 source root. Paper II's endpoint correction already works.
2. **One new proposition for the Event or Records paper.** Give the real-overlap two-selector calculation and its dipole identity on the mirror span. Then give the two recorder bases. This is more informative than a general sentence about what gravity must do.
3. **A technical supplement.** Include the sharp variance interval and purity comparison, the Maxwell and Dirac proofs, and radial reconstruction. Keep the non-mirror counterexample immediately beside the affirmative theorem.
4. **A research question for the next paper.** Specify what local probe couples to a selected reference, then compute its marginal for both recorder bases. Obtain the same marginal outside causal contact and state which correlations become available after the record arrives. This tests the proposed mechanism without assuming that the expectation or the conditioned geometry wins.

### Checks and limits of this report

`record_law.py` uses direct disk quadrature and 1,080 randomly chosen recorder measurements with two to five outcomes. The 21 check groups include 195 evaluations of the energy dipole and stationary balance and deterministic ensembles attaining both variance endpoints. The largest observed absolute dipole residual was below $3\times10^{-15}$. A second implementation, `parity_response.py`, makes 1,564 comparisons, including other kernel weights. The scripts for Appendices A and B test the uniqueness counterexample, independent transformations, derivative ranks, wave obstruction and radial integrals. These are mathematical checks, not experimental evidence.

The rest of this file gives the proof details so the Markdown can travel independently of the ZIP. The ZIP also includes the verification scripts, logs, a figure and optional manuscript edits. All current results are conditional on the stated wave models. Nothing here fixes all interactions, particle statistics, the gravity source of a remote selective record, or a universal probability law for all detectors.



---

## Appendix A. The local square, the coherent kernel and the massive Dirac current

Independent mathematical note for R1525, 1 January 2027

The strongest version of the argument uses four different statements. They have different hypotheses and should be printed separately.

| Question | What suffices | What follows |
|---|---|---|
| How can a density depend on the amplitude of one ray? | Its assigned conformal weight, independent scale and boost, a common size-only rule and the ray-density transformation law | The power is two. Its energy moment is fixed by spin. |
| What can a single view assign to general states? | A covariant quadratic form whose **unnormalized coherent matrix elements are sesquianalytic**, or appropriate integrated bounds | The three-kernel formula of Proposition 14(d) is unique up to scale. |
| What if the electron is massive? | The free Dirac equation, a smooth local current insensitive to a common phase, and conservation for arbitrary initial data | The positive current is proportional to Dirac's current. No quadratic ansatz is needed. |
| What about a sum of different light rays? | Source-free Maxwell dynamics, a local isotropic conserved energy and causal flux | Energy and flux have their standard quadratic form, including for non-null fields. |

None of these statements supplies an arbitrary measurement rule, a derivation of the field equation or a quantum theory of gravity. They give specific tests of what a local reading can be.

### 1. The square follows without a power ansatz

See `active_network.tex`, “What a place reads,” lines 664–668. See also `active_iv.tex`, “Where the views live” and “The whole of which active space is a part,” and `records/R1525/why_the_square.md` §2.

Let $a>0$ be the magnitude of the wave on a ray. Take the massless helicity field with the transformation in the record, and assume that a common local rule $f$ reads a density of rays weighted by energy to the power $n$. Its covariance is

$$
 f(\Omega^{-s-1}D^s a)=\Omega^{-3-n} D^{1+n} f(a).
$$

Choose $\Omega=D=t>0$. Then $f(a/t)=t^{-2}f(a)$. Taking $t=a/a_0$ for any fixed amplitude unit $a_0$ gives

$$
 f(a)=f(a_0)(a/a_0)^2 .
$$

At zero the same law forces $f(0)=0$. For a nonzero rule, $\Omega=1$ then gives $n=2s-1$. There is no differentiability or preliminary power law here.

#### Why the two scale factors can be independent

In the all-view conformal chart used in check B3 identify an event with a Hermitian two by two matrix $X$. For any $\Omega,D>0$ take

$$
 A=\sqrt{\Omega}\operatorname{diag}(\sqrt D,1/\sqrt D),\qquad
 g=\operatorname{diag}(A,(A^\dagger)^{-1}).
$$

Then $g$ has determinant one and preserves the Hermitian form with off-diagonal blocks $iI,-iI$. It acts by $X\mapsto AXA^\dagger$. The spacetime interval squared, $\det X$, scales by $\Omega^2$. The null tangent $e_1e_1^\dagger$ scales by $\Omega D$, so its normalized direction stays fixed while the Doppler factor is $D$. This supplies the missing two-parameter family **if the physical comparison rule admits the full all-view transformations**. The subgroup of a single view with $\Omega=1/D$ alone cannot make this argument. The same holds if all comparisons are restricted to an isometry group with scale fixed.

The result concerns pure ray data. A nonzero Weyl spinor specifies a null direction. A general electromagnetic field need not be null. The result on its own does not fix interference between different ray directions, the polarization structure of arbitrary superpositions, or the normalization of a probability measure. One must supply the choice of field too. The electromagnetic potential and the helicity field strength do not have interchangeable weights.

The dimension claim in B2 also needs a qualification. With the *assumed* weight $s+(m-1)/2$, subtraction gives $q(m-1)/2=m-1$. It forces $q=2$ only for $m>1$. In one spatial dimension the two conditions coincide. Symbolic elimination at generic $m$ misses this exceptional case.

#### A normalization detail in B3

Write the fractional map as $gX=(AX+B)(CX+D_0)^{-1}$ and $P_X=CX+D_0$. For a Hermitian event $X$ and the complex packet center $Y$,

$$
 gX-gY=(P_X^\dagger)^{-1}(X-Y)P_Y^{-1}.
$$

This follows by multiplying through by the two outer matrices and using preservation of the off-diagonal form. With $c'=P_Yc$, the numerator spinor $u=(X-Y)c$ changes to $(P_X^\dagger)^{-1}u$. Its norm scales by $\sqrt{\Omega D}$, where $\Omega=|\det P_X|^{-1}$. Taking determinants of the difference gives for the **raw** packet in B3

$$
 \frac{\mathrm{size}(s,gY,c',gX)}{\mathrm{size}(s,Y,c,X)}
 =\Omega^{-s-1}D^s |\det P_Y|^{2s+1}.
$$

Transporting the packet normalization removes the last factor. B3 measures spread across $X$ for a fixed packet, so it cannot detect that factor. In the independent script the extra factor ranges from 0.0482 to about 275, and the corrected ratio agrees to a relative residual below $5.1\times10^{-14}$. This distinction matters before adding packets with different centers.

### 2. What a single view can establish on its own

This is an analytic alternative to the finite scan in B8. Assume the manuscript's $K_k$ Hilbert norm for $k>0$, uniform measure $d\sigma$ of total mass one on $S^3$, and a rule that already sums to the required total without a state-dependent renormalization. From $K_k(x,y)=(1-x^\dagger y)^{-k}$ the constant and $\sqrt{k}z_1$ are orthonormal. For real $t$ set

$$
 f_t=\frac{1+t\sqrt{k}z_1}{\sqrt{1+t^2}}.
$$

The fixed-view number rule would give $|f_t|^{4/k}$. Put $a=2/k$. Phase integration kills unequal powers of $z_1,\bar z_1$, and $\int |z_1|^{2j}d\sigma=1/(j+1)$. Thus for small $t$,

$$
 \int |f_t|^{2a}d\sigma
 =\frac{1}{(1+t^2)^a}\sum_{j\ge0}\binom{a}{j}^{\!2}
   \frac{(kt^2)^j}{j+1}
 =1-\frac{(a-1)(a+2)}6t^4+O(t^6).
$$

The second-order test is blind. The fourth-order term forces $a=1$, hence $k=2$, and the Hardy norm at that weight does give total probability one. A reference change of one view plus normalization therefore suffices within this family.

For an energy reading put $a=3/k$ in the sum, before the final expansion. The coefficient of $t^2$ is $3/(2k)$. In units of the lowest energy, the spectrum in the manuscript requires $2/(k+1)$, from mixing degrees zero and one. Their difference is $(3-k)/(2k(k+1))$. This singles out $k=3$. Sufficiency for the energy sum at $k=3$ follows from the degree multipliers already derived in §6 of the record.

These tests rely on a Hilbert norm and, for energy, the spectral weights. They do not independently derive those inputs. These fixed-view tests leave room for a nonlocal probability such as the paper's sum over photon channels.

### 3. A loophole in the uniqueness proof and a repair

See `active_network.tex` lines 651–664, Proposition 14(d), and the record §§3 and 11.1. The manuscript's analytic-diagonal argument can be repaired. The record's shorter argument from a zero denominator cannot replace it.

#### A null line still admits an invariant phase

Use $J=\operatorname{diag}(1,1,-1)$. The phase

$$
 \arg\frac{\langle T,Z\rangle\langle Z,T'\rangle}{\langle T,T'\rangle}
$$

survives rescaling each of the three representatives and simultaneous pseudo-unitary transformations. Take $T=e_3$, $T'=(r,0,1)/\sqrt{1-r^2}$ and $Z=(e^{i\phi},0,1)$, with $0<r<1$. The ratio is $-(1-r e^{-i\phi})$. Its phase varies even though $Z$ is null. Script E1 checks only that one proposed invariant's denominator vanishes.

#### An explicit quadratic-form counterexample

Take unit negative references and denote the proposed kernel by $M_Z(T,T')$. For real $\tau>0$ define

$$
 \widetilde M_Z(T,T')
 =M_Z(T,T')\,|\langle T,T'\rangle|^{-2\tau}.
$$

The extra multiplier is smooth, invariant and one on the coherent diagonal. It changes off-diagonal values while preserving the covariance factors. For $k>0$, any finite list of kernel vectors at distinct ball points is linearly independent. Indeed their scalar products with polynomials give point evaluations, and polynomials interpolate an arbitrary finite list of values. Thus the modification defines a genuine algebraic sesquilinear form on their span.

There is even a positive version for $k<p$. In a fixed ball section put $G(T,T')=-\langle T,T'\rangle$. The modified middle kernel is

$$
 G^{-(k-p)} |G|^{-2\tau}
 = K_{k-p+\tau}\,\overline{K_\tau}
$$

using normalized kernels. For $\tau\ge\max(0,p-k)$ these are positive semidefinite kernels, since the ball-kernel power series has nonnegative coefficients for nonnegative weights. Their entrywise product is positive semidefinite. The outer factors preserve positivity. Integral weights suffice for the counterexample if there is any concern about phases of complex powers.

For $p=2$ the original kernel integrates to the quantum overlap. The modified kernel integrates to that overlap times the extra multiplier, changing the total on superpositions. It therefore does **not** provide a second normalized probability law. It demonstrates why a condition on the form is essential.

#### Proposed replacement proof

> Use unnormalized coherent vectors in the ball chart. Require their matrix elements to be anti-holomorphic in the first variable and holomorphic in the second. The stabilizer and covariance fix the coherent diagonal up to one constant. Its expansion in independent powers of $\bar x,x$ determines the coefficient of every $\bar x^\alpha y^\beta$ in the kernel, so the diagonal determines the form. The displayed product has this diagonal. For positive normalization it is positive semidefinite precisely for $k\ge p$. If $k<p$, stripping the nonzero outer factors leaves a normalized two-point matrix of diagonal one with an off-diagonal modulus greater than one.

For a normalized positive probability measure one may instead integrate over each region first. The regional effect satisfies $0\le M(B)\le I$, hence is bounded, so the analytic argument applies to its coherent matrix elements. Equality of all regional effects fixes densities almost everywhere, and pointwise for continuous versions. The same method works for an energy rule bounded in form by a specified integrated energy if coherent vectors vary analytically in the energy form norm. An arbitrary unbounded pointwise form need not inherit analyticity merely because its input vectors are analytic.

### 4. A short massive Dirac proof without an assumed quadratic density

See the record §4, network line 666 and checks C1–C3. For comparison see P. Holland, [Uniqueness of conserved currents in quantum mechanics](https://arxiv.org/abs/quant-ph/0305175), §§2.1–2.3. The argument below specifies a sufficient set of hypotheses and concerns commuting spinor wavefunctions.

Work in units with $c=\hbar=1$. Let a real density $\rho(u)$ and real fluxes $j_i(u)$ depend smoothly, say $C^3$, on the value of $u\in\mathbb C^4$ alone. Make them invariant under a common phase, zero for the zero spinor, and locally conserved for **every** smooth solution of

$$
 \partial_tu=-\sum_i\alpha_i\partial_i u-im\beta u .
$$

Regard the spinor as a real eight-vector. Each $\alpha_i$ is real symmetric in this representation. Free initial data permit arbitrary spatial gradients, so the conservation equation implies

$$
 dj_i=d\rho\,\alpha_i,\qquad d\rho(im\beta u)=0 .
$$

The Hessian $H=\nabla^2\rho$ commutes with each $\alpha_i$, since $H\alpha_i$ is the symmetric Hessian of $j_i$. Hence $H$ commutes with the skew matrix $J_*=\alpha_1\alpha_2\alpha_3$, whose square is $-I$. Differentiating and using symmetry of the third derivative $T=\nabla^3\rho$ gives

$$
 T(J_*x,y,z)=-T(x,J_*y,z)=T(x,y,J_*z)=-T(J_*x,y,z).
$$

Invertibility of $J_*$ forces $T=0$. Consequently the Hessian is constant. The vacuum and phase assumptions remove the constant and linear terms in the density. Phase invariance makes the quadratic form Hermitian. In the chiral basis the complex-linear commutant of all $\alpha_i=\operatorname{diag}(-\sigma_i,\sigma_i)$ is $\operatorname{diag}(aI_2,bI_2)$. When $m\ne0$, the mass identity forces $a=b$. The current is therefore

$$
 (\rho,j_i)=C(u^\dagger u,u^\dagger\alpha_i u).
$$

Positivity and a nontrivial normalization fix $C>0$ and its units. At zero mass the two chiral weights can be different. This last distinction is useful for the paper's discussion of handedness.

**Why specify a common phase?** For the free commuting spinor in the chiral basis put $\epsilon=i\sigma_2$ and $u^c=(\epsilon\bar u_R,-\epsilon\bar u_L)$. Charge conjugation commutes with free Dirac evolution as a real-linear map, so the ordinary current evaluated at $u+\lambda u^c$, $0<\lambda<1$, also gives a conserved local positive current. Its cross term depends on the common phase. A reading insensitive to common phase excludes it immediately. An arbitrary electromagnetic background also distinguishes the two charge signs. The script checks that adding mass and imposing common-phase invariance reduce the real symmetric Hessian space from dimensions $4\to3\to1$, or $4\to2\to1$ in the opposite order.

### 5. A local Maxwell proof that also covers superpositions

This supplies an independent argument for the electromagnetic part of “What gravity counts of light,” `active_network.tex` lines 683–689. It treats arbitrary real electric and magnetic fields in a local inertial frame. In particular, it never assumes that the total field is null.

**Claim.** In units with light speed one, let an energy density $\rho(E,B)$ and flux $j(E,B)$ be continuously differentiable, rotationally covariant functions of the two local three-vectors alone. Let vacuum values vanish. Assume conservation for all smooth solutions of the source-free Maxwell equations and the bound $|j|\le \rho$. Then for a constant $C\ge0$,

$$
 \rho=C(|E|^2+|B|^2)/2,\qquad j=C E\times B .
$$

The bound is only needed to remove a possible linear addition to the flux. One can instead require that reversing the sign of the field preserve the flux and use positivity to fix the sign of $C$.

**Proof.** First $\rho(-E,-B)=\rho(E,B)$. A half turn about a common perpendicular achieves both reversals. Maxwell's equations are linear, so the even part $j_+$ of the flux under field reversal is conserved with this same density. The odd part has zero divergence on all solutions. At linearly independent $E,B$, the rotation by $\pi$ about $N=E\times B$ leaves $j_+$ unchanged. Therefore $j_+=h(E,B)N$ for a rotation-invariant scalar $h$.

Write $\rho_E,\rho_B$ for the two vector gradients. Set $\partial_t E=\nabla\times B$ and $\partial_t B=-\nabla\times E$. At a point take the spatial gradient of $E$ to be a vector $v$ along the unit direction $n$, zero in the perpendicular directions, and keep $B$ spatially constant there. This is an allowed initial gradient whenever $n\cdot v=0$. Conservation gives

$$
 n\cdot d_E j_+[v]=\rho_B\cdot(n\times v)=n\cdot(v\times\rho_B).
$$

The difference of the two vector expressions is a linear function of $v$ parallel to $v$ for every $v$, hence a scalar multiple of the identity. Interchanging the fields gives the second identity below.

$$
 d_Ej_+[v]=v\times\rho_B+a v,\qquad
 d_Bj_+[w]=\rho_E\times w+b w .
$$

Both $h$ and $\rho$ have gradients in the plane spanned by $E,B$, since the three rotation invariants $E^2,B^2,E\cdot B$ determine such a pair up to a rotation. Substitution of $v=w=N$ gives

$$
 hN\times B=N\times\rho_B+aN,\qquad
 hE\times N=\rho_E\times N+bN .
$$

The components along $N$ require $a=b=0$. The in-plane components give $\rho_B=h B$ and $\rho_E=h E$. Returning to unrestricted $v,w$ now gives $dh=0$. The domain of independent pairs is connected, by orthonormalizing the pair and retaining its lengths and included angle. Thus $h$ is a constant $C$. Integration and continuity down to the vacuum give the stated density and even flux, also for parallel fields.

For the odd flux the same transverse-gradient test with zero density gives $d_E j_-=aI$ and $d_B j_-=bI$. Each component $j_{-,i}$ therefore depends only on $E_i,B_i$. Its two derivatives must be the same as those of every other component at arbitrary independent values of those arguments. Thus $a,b$ are constant and $j_-=aE+bB$. The bound at arbitrarily small fields excludes these linear terms. This completes the proof.

For a common symmetric stress tensor whose density obeys this rule in **every** inertial frame, the spatial stress is consequently

$$
 T^{ij}=\rho\,\delta^{ij}-C(E_iE_j+B_iB_j).
$$

Indeed the Maxwell tensor has precisely the prescribed energy in every frame, and two symmetric tensors agreeing on all timelike quadratic forms coincide by polarization.

#### Do waves in this model have enough independent local data?

Yes, for unrestricted superpositions of two complete levels of a single hand on the round **lift sphere**. This is considerably less than assuming every Maxwell initial field. The proof above uses only the local field and its first derivatives at a point. For $F=E+iB$ these have $3+9-1=11$ complex components after imposing zero divergence.

There are two ways to verify the claim. First, take the two curl eigenspaces with eigenvalues $2/\ell,3/\ell$. The first gives arbitrary field values, with symmetric gradient zero. On the second the field value and the trace-free symmetric gradient transform under the rotation group at the point as the inequivalent spin-one and spin-two representations. Evaluation is nonzero by homogeneity. The symmetric gradient cannot vanish on the whole space at the point, since homogeneity would then make each mode a Killing field everywhere. Killing fields on a round three-sphere have curl squared $4/\ell^2$, incompatible with this second level. This follows by differentiating the Killing equation, which gives the rough Laplacian $-\nabla^2 V=\operatorname{Ric}(V)$, then adding the Ricci term for the one-form Laplacian. Equivariance and the two inequivalent irreducible targets therefore give their full direct sum. Now use the two distinct curl eigenvalues to set value and curl independently. The symmetric gradient, curl and vanishing divergence specify the whole first derivative.

Second, the script uses the exact packet formula in G4 of `code/r520_round1525.py` without its nonzero mode normalization. In unit-radius coordinates at the identity, put $\epsilon=i\sigma_2$, $V_j=u^{\mathsf T}\epsilon\sigma_j u$. At degree zero use the constant components $V$. At degree one use $(Q^\dagger a)^{\mathsf T}\epsilon u\,V$, differentiated along $Q=\exp(i t\sigma_j)$. Choose $u$ from $(1,0),(0,1),(1,1),(1,-1)$, using only the first three at degree zero. At degree one pair each with both coordinate choices of $a$. The eleven columns of values and frame derivatives have complex rank eleven. With the final diagonal derivative omitted and the row and column order of the script, the exact determinant is $-4096i$. The frame correction to the derivative depends linearly on the field value already present, so the rank is the same for covariant derivatives.

**What if the wave must have norm one?** The two-level rank calculation by itself controls unrestricted amplitudes. There is also a normalized version with the full tower of modes. Assume the one-particle norm makes different energy levels orthogonal and uses the G4 normalization, so at degree $d$ a unit wave has integrated energy $d+2$ in the paper's units. For unit $u,a$, the packet

$$
 F_d=\sqrt{(d+1)(d+2)}\,[(Q^\dagger a)^{\mathsf T}\epsilon u]^d V(u)
$$

has that energy, since $|V|^2=2$ and the even-measure integral of the modulus of the bracket to power $2d$ is $1/(d+1)$. Choose $a=\epsilon\bar u$. The bracket is one at the identity. Three choices $u=(1,0),(0,1),(1,1)/\sqrt 2$ give three independent $V(u)$. Any prescribed value of $F$ can therefore be realized by a combination whose one-particle norm is $O(1/d)$ for that fixed value. Choose $d$ large so the norm is below one half. Add sufficiently small combinations of the two lowest levels that keep this field value fixed and sweep an **open set** of transverse derivatives. Finally fill the unused norm at a distinct level $d'>1$ by a unit packet with zero bracket at the identity, for instance $a=u$. Its value and first derivatives there vanish.

The conservation identity is linear in those derivatives at each fixed $F$, so validity on an open set already implies validity for every transverse derivative. This gives the same proof for normalized waves under the stated tower assumptions. It does not work unchanged with a fixed energy cutoff or a restriction to one axis. The local argument applies at the point in a freely falling frame. If the reading discards coherence between levels before evaluating the field, it is no longer the local function of the full field assumed here.

**What this adds.** Conservation and arbitrary divergence-free initial data extend the square to crossing waves and standing waves. For example, if two oppositely directed waves have equal electric fields and opposite magnetic fields at a point, their sum has positive energy and zero flux. No assignment of a single ray direction to that total field is needed. Combined with the Dirac proof, this makes a concrete pair of results about local densities for the two different field equations.

**What it costs.** This argument inputs the source-free Maxwell equations, including the availability of all transverse initial gradients. If a model permits only a proper subset of waves, check that it realizes the required local gradients before using the proof there. It neither derives Maxwell dynamics from the cubic nor selects the stress to which gravity must couple. It also does not establish a one-photon probability density. The proof is restricted to derivative-free local readings. For a broader classification up to equivalence see S. C. Anco and J. Pohjanpelto, [Classification of local conservation laws of Maxwell's equations](https://arxiv.org/pdf/math-ph/0108017), Theorem 5.4. That theorem places currents in classes represented by linear and quadratic terms. The elementary proof here fixes a particular local representative under the stated restrictions. No priority claim is intended.

### 6. Suggested paper wording

> On a single ray the massless helicity field has the specified scale and boost weights. If the same local rule reads only its magnitude as a density of rays weighted by energy to a fixed power, comparison across all views forces the square. This is a probability density for spin one half and an energy density for spin one. The extension to general states requires the coherent-kernel argument and its regularity conditions. With Dirac or Maxwell dynamics as inputs, local conservation gives an independent argument for the corresponding current or energy, including the massive electron and non-null light fields.

### Reproducibility

Run `python square_response.py` with NumPy, SciPy and SymPy. The companion output records eight groups of checks. These are independent checks of the identities above, not a substitute for the stated proofs or for tests of the physical assumptions.


---

## Appendix B. How much of the photon can the field recover?

For Claude and Ajax, 1 January 2027. This responds to §§5, 6 and 15 of `records/R1525/why_the_square.md` and the network paper's “What a place reads”. The proposal below is a calculation within this model. No priority claim is intended.

**The surprise is that the full chance distribution of one view can be recovered from one helicity of the complex Maxwell field.** This needs the field as a wave across the leaf, including phase. The calculation also clarifies why the answer at one place can differ from the local energy.

### 1. Every channel is a radial integral

Fix a round sphere of lifts, positive frequency, one helicity and one time. Use units $\hbar=c=1$ and $d\sigma=dV/V$ with $V=2\pi^2\ell^3$. Start with a finite packet. Its degree $d$ component belongs to $\operatorname{Sym}^d\mathbb C^2\otimes\operatorname{Sym}^{d+2}\mathbb C^2$. Coherent products $a^{\odot d}\otimes u^{\odot(d+2)}$ span the level. Absorb time factors into the coefficients.

Write $\epsilon_{12}=1=-\epsilon_{21}$, $Z=\bar q\epsilon$ for $q\in SU(2)$ and $f=a^TZu=[q^\dagger a,u]$. Continue these polynomials to independent complex matrix entries of $Z$. On a product let $h_d=(d+1)(d+2)/2$ and

$$
\Phi_{L,d}(Z)=\frac{d-L+1}{\sqrt{h_d}} f^{d-L}
  a^{\odot L}\otimes u^{\odot(L+2)},\qquad
\mathcal F_d(Z)=\sqrt{2h_d}\,f^d u^{\odot2}.
$$

Take $\Phi_{L,d}=0$ for $L>d$. Extend by superposition and put $P=\sum_L\|\Phi_L\|^2$. The continuation here uses the model's specified level expansion. In particular one must not add terms proportional to $\det Z-1$ merely because they vanish on the sphere. The homogeneous harmonic extension is fixed by the boundary coefficients. Indeed the determinant of the matrix of derivatives kills each $f^d$, since $a u^T$ has rank one. Restricted to the real four-dimensional span of $SU(2)$ this is the harmonic extension into the ball.

Let $D^L$ be the ordinary tensor of $L$ derivatives with respect to the matrix entries. Regroup the first indices into the $a$ tensor and the second indices with the original $u$ indices. The resulting tensors are already symmetric in each group. Then

$$
\boxed{\displaystyle
 \Phi_L(Z)=\frac{\sqrt2}{L!}\int_0^1
      t(1-t)^L (D^L\mathcal F)(tZ)\,dt\qquad (L\ge0).}
$$

Equivalently,

$$
\Phi_L(Z)=\frac1{(L-1)!}\int_0^1
       t(1-t)^{L-1}(D^L\Phi_0)(tZ)\,dt\qquad (L\ge1).
$$

**Proof.** The derivatives give $d!/(d-L)!$ times the required tensor with $f^{d-L}$. In the first formula the integral of $t^{d-L+1}(1-t)^L$ is $(d-L+1)!L!/(d+2)!$. Multiplication gives precisely $(d-L+1)/\sqrt{h_d}$. The second proof changes $L!$ to $(L-1)!$ and $(d+2)!$ to $(d+1)!$ in this beta integral. Derivatives act before evaluation at $tZ$.

Already at $L=0$ this reconstructs the potential amplitude from the field. The same result follows from the radial Euler operator $N=\sum_{ij} Z_{ij}\partial_{Z_{ij}}$,

$$
\sqrt2\,\mathcal F=(N+2)\Phi_0=i\ell\,\partial_{\rm time}\Phi_0 .
$$

This is a useful interpretation of an extra radius in the program. The mode spectrum converts a time derivative into a radial derivative of a continuation. The auxiliary radius here damps mode $d$ by $t^d$. At $t=e^{-\tau/\ell}$ it implements imaginary time propagation with the lowest energy subtracted. No extra physical dimension was assumed or proved.

For a normalized packet the integrated channel weights are $\int\|\Phi_{L,d}\|^2d\sigma=(d-L+1)\|\psi_d\|^2/h_d$. This follows by integrating $|f|^{2(d-L)}$ on a product and extending by rotations or polarization. Different levels are orthogonal after integration. The formulas for finite packets therefore extend in the integrated channel norm by truncation, without any claim about pointwise convergence of arbitrary waves.

The result complements §5.3. At $f=0$ any fixed finite list of derivatives of the field can vanish, while $\Phi_d$ survives. Full wave information suffices. A scalar energy map or a finite set of local samples generally loses the necessary information.

### 2. What the potential means, with constants

Use an isometric spin-one basis. In G4 the vector $u^T\epsilon\boldsymbol\sigma u$ has squared norm **two** for unit $u$. Divide by $\sqrt2$ for norm comparisons, or include the factor in the definitions. The common factor cancels from G4's differential checks.

In radiation gauge write $A_{\rm real}=A^++\overline{A^+}$ and choose helicity $\operatorname{curl} A^+=i\partial_t A^+$. Thus $E+iB=-2\partial_t A^+$, where $E=-\partial_t A_{\rm real}$ and $B=\operatorname{curl}A_{\rm real}$. The right side involves only the positive-frequency part. With $\mathcal F=\sqrt{\ell V/2}(E+iB)$ we get

$$
 A^+=-\frac i2\sqrt{\frac\ell V}\Phi_0,\qquad
 \int |A_d^+|^2dV=\frac{\|\psi_d\|^2}{2\omega_d},
 \quad \omega_d=\frac{d+2}\ell .
$$

Since the sphere has no harmonic one-forms, this transverse description has no harmonic mode ambiguity. Extracting it from gauge data still uses the slice. The amplitude is a wave mode, not a claim about the expectation of the vector potential operator in a one-photon number state.

Two integrated identities now follow from the same field,

$$
 i\int(\overline{A^+}\cdot\dot A^+
       -\dot{\overline{A^+}}\cdot A^+)dV
 =\sum_d\|\psi_d\|^2=\int P\,d\sigma,
\qquad
 2\int|\dot A^+|^2dV=\sum_d\omega_d\|\psi_d\|^2 .
$$

One derivative gives the conserved norm, while two give the energy. The first integrand can be negative. In units $\ell=1$, take two collinear amplitudes at a point with frequencies 2 and 3 and amplitudes 1 and $-5/6$. The first density is $2(1-5/6)(2-3\cdot5/6)=-1/6$ before normalization. Such modes can be aligned at $f=1$. The full $P$ is positive, so equality of the integrals does not equate these local densities.

### 3. What can be obtained by varying the action?

Assume a real local generally covariant quadratic action constructed solely from $F=dA$, the metric and orientation, with no derivatives of $F$, explicit curvature or other background fields. The only contractions are $F^2$ and $F\wedge F$. In signature $(-+++)$ choose the field normalization above. Then

$$
 S=-\tfrac14\int\sqrt{-g}\,F_{ab}F^{ab}\,d^4x+
 \theta\int F\wedge F,
\qquad T_{ab}=F_{ac}F_b{}^c-\tfrac14g_{ab}F_{cd}F^{cd}.
$$

Vary the real field and metric before restricting to one helicity. The second term with constant $\theta$ has no metric response and its field variation is a boundary term. On shell the implicit field variation contributes no bulk term for admissible variations with controlled boundary data. Evaluating $T_{00}$ now gives $2|\dot A^+|^2$ exactly. This answers the common-amplitude question for this action class. Deriving that action class, the preferred slice and its coupling to the scaffolding remains open. Explicit curvature couplings or a new background could alter the answer.

The detector response is a separate question. A conserved transition current with linear coupling $\int J^\mu A_\mu\sqrt{-g}\,d^4x$ tests $A^+$ in an absorption amplitude. Conservation ensures gauge invariance of the smeared coupling under appropriate boundary conditions. In an idealized narrow-band, local, polarization-averaged response proportional to $|A^+|^2$, the normalized count profile at one frequency follows energy. The $d=1$ tube then has 1 percent. The full proposed $P$ gives 4 percent. Which apparatus would read the other channels? An explicit response rule is needed before the two percentages are treated as competing experimental predictions.

### 4. An exact obstruction for §5.4

Consider the specific demand in F2. At fixed event $X$ prescribe on every complex source and polarization the lower-spin stream multiplied by the ratio of norms so the diagonal has the requested normalization. Write $W_r,O_r$ for its wave and overlap functions in the script. For a common quadratic response continuous on the analytic packet family, polarization on an open complex domain forces, locally,

$$
 M_X(A,c;B,e)= W_r(X,A,c)^\dagger W_r(X,B,e)
 \frac{O_s(A,c;B,e)}{O_r(A,c;B,e)}.
$$

Indeed the diagonal determines a separately antiholomorphic and holomorphic kernel by the mixed power series at each center. Work where the denominator is nonzero. The resulting kernel must obey the wave equation in $B$, since the ket does. This argument requires enough regularity to pass derivatives through the form. Smeared responses or a distributional formulation avoid assuming bounded point evaluation.

Set $X=0$, $A=-iI$, $c=e=(1,0)^T$, $n=2r$ and $l=2(s-r)$. Up to a nonzero constant the test function reduces to

$$
 f(B)=\frac{B_{11}^n}{(\det B)^{n+1}}
       \left(\frac{B_{11}-i}{\det(B-iI)}\right)^l .
$$

For $\Box=4(\partial_{11}\partial_{22}-\partial_{12}\partial_{21})$, direct differentiation at $B=uI$, $v=u-i$ gives

$$
 \frac{\Box f}{f}=4l\left(\frac1{uv}-\frac1{v^2}\right),
 \qquad \left.\frac{\Box f}{f}\right|_{B=-iI}=-l.
$$

Thus the mismatched photon probability and spin-two energy prescriptions fail exactly by $-1$ and $-2$ in this test. The matching cases give zero. The test excludes a shared form with these specified diagonal data. The normalization of the diagonal stream, especially for spin two, must be separately motivated. The test does not exclude a family of detector laws carrying an observer label.

Similarly §6 proves the energy restriction for the specified weight-three rule. Keep that qualifier. [Weinberg and Witten, *Limits on massless particles* (1980)](https://doi.org/10.1016/0370-2693(80)90212-9) concern Lorentz-covariant conserved currents with nonzero charge and covariant energy-momentum tensors. Their bounds are a useful flat-space comparison. They do not prohibit measurable gravitational-wave energy or observer-dependent photon counts.

**Verification.** Run `python check_photon.py` with NumPy and SymPy. The script checks the wave obstruction symbolically, the reconstruction coefficients through level 60, mixed-axis packets by Cauchy differentiation and quadrature, the two integrated norms, a local sign counterexample and an independent finite-difference Hilbert variation. The results are in `photon-check.log`.


---

## Appendix C. The same event report and two different selected references

**General formula.** The event paragraph of R1525 concerns a binary parity record. Allow arbitrary unit vectors to carry the record, including a relative phase. The model then gives two explicit curves for the reference, one from the original chance likelihood and the other from minimizing transported energy. Their directions agree, while their distances generally differ.

### 1. What the bit can mean

Use the aligned sector at the initial reference $T_0$ and let $R$ be the parity unitary $R|d\rangle=(-1)^d|d\rangle$. The lowest normalized state $|+r\rangle$ of a displaced reference $T$, with $0<r=\tanh\rho<1$, has weights
$$
a_d^2=(1-r^2)^k\binom{k+d-1}{d}r^{2d}.
$$
Here $k=3$ for the photon and $k=2$ for the aligned spinor. Put $|-r\rangle=R|+r\rangle$ and $\lambda=\mathrm{sech}(2\rho)=(1-r^2)/(1+r^2)$. The overlap of the two coherent vectors is $\lambda^k$. Absorb any common phase of $R$ into its definition.

* **Passive identification.** The original event effects are even under parity. For every such effect $A$, its expectation is identical in $\sigma$ and in $(\sigma+R\sigma R^\dagger)/2$. This follows from commutation. Reading an event does not imply that this operation physically occurred.
* **Unread parity result.** Coupling an ideal parity recorder and ignoring its output applies precisely that channel to the state. For $|+r\rangle$ the new state is the equally weighted mixture of the two mirror states.
* **Known parity result.** The outcomes have probabilities $(1\pm\lambda^k)/2$. Their conditional states are $(|+r\rangle\pm|-r\rangle)/\sqrt{2(1\pm\lambda^k)}$. These are generally neither mirror preparation. The statement about the energy of one half of the cases refers to a decomposition of the unread density matrix. A measurement of parity itself does not label those halves.

The phrase “one bit” counts the possible binary labels. The Shannon entropy is $h_2((1+\lambda^k)/2)$ bits, less than one at finite displacement. At $r=1/2$ for light, the two probabilities are $0.608$ and $0.392$.

### 2. Partial records

Write $P_e=(I+R)/2$ and $P_o=(I-R)/2$. Join the photon to a recorder in
$$
P_e|+r\rangle\otimes m_e +P_o|+r\rangle\otimes m_o,
\qquad c=\langle m_e|m_o\rangle .
$$
The overlap obeys $|c|\le1$. Its magnitude limits distinguishability. Its argument can impose a phase even if the recorder is carrying no information. Tracing out the recorder gives
$$
\sigma_c=\tfrac{1+\operatorname{Re}c}2|+r\rangle\langle+r|
+\tfrac{1-\operatorname{Re}c}2|-r\rangle\langle-r|
+\tfrac{i\operatorname{Im}c}{2}
\big(|+r\rangle\langle-r|-|-r\rangle\langle+r|\big).
$$
All $T_0$ event histograms remain exactly unchanged. For a real nonnegative $c$, this is a biased mixture of the mirror states. For $c=i$ the two record rays coincide while the system has acquired a quarter-turn relative phase. This example separates record formation from a phase operation.

### 3. The original likelihood selection

Let $z$ be the first complex coordinate of a lift. Its marginal under normalized Haar measure $d\sigma$ is uniform on the unit disk. The fixed chance measure $P_c\,d\sigma$ is that of the $K_2K_{k-2}K_2$ rule. For the unmarked states $P_{\pm}=(1-r^2)^2/|1\mp rz|^4$. The mixed matrix element for the bra $-r$ and ket $+r$ is
$$
P_{-,+}(z)=\frac{(1-r^2)^k}{(1+r^2)^{k-2}}\,
\frac1{(1-r\bar z)^2(1+rz)^2}.
$$
Integrating with $z^h$ gives $r^h\lambda^k$ by the disk moment $\int|z|^{2d}d\sigma=1/(d+1)$. Reversing the bra and ket replaces $r^h$ with $(-r)^h$. Hence, with $\eta=\operatorname{Re}c+i\lambda^k\operatorname{Im}c$,
$$
\int z^hP_c\,d\sigma=
\begin{cases}
 r^h,& h\text{ even},\\
 r^h\eta,& h\text{ odd}.
\end{cases}
$$

By rotational symmetry in the transverse coordinate and uniqueness of the likelihood minimum, the selected reference lies on the complex axis $u$. The first component of the fixed-weight balance in Paper I is $\int (z-u)/(1-\bar u z)\,P_c\,d\sigma=0$. The moment formula reduces this to
$$
u-r^2\bar u=r\eta(1-|u|^2).
$$
The other component vanishes by axial symmetry. Define $C_k=\operatorname{Re}c+i\lambda^{k+1}\operatorname{Im}c$. Thus
$$
\boxed{\frac{2u_P}{1-|u_P|^2}=\sinh(2\rho)C_k.}
$$
For real $c$ this says $\sinh(2x_P)=c\sinh(2\rho)$ in signed rapidity $x_P=\operatorname{artanh}u_P$. The selected reference moves smoothly to $T_0$ at full dephasing. A negative overlap takes it through the origin toward the opposite reference, and a complex overlap can move it off the original real geodesic. This gives a qualification to “toward $T_0$”. Even $|c|=1$ can move the selection if an uncompensated phase has been applied.

### 4. A different selection by energy

For the photon only, let $G_c$ be its original dimensionless energy density. It is computed from the same state by the $p=k=3$ kernel with overall factor two. Use a trial reference $u$ and the ray energy ratio $D_u=|1-\bar u z|^2/(1-|u|^2)$. Direct integration gives
$$
H=\int G_c\,d\sigma=\frac{2+r^2}{1-r^2},\qquad
B=\int |z|^2 G_c\,d\sigma=\frac{1+2r^2}{1-r^2},\qquad
A=\int zG_c\,d\sigma=\frac{3r}{1-r^2}C_3 .
$$
In particular $H-B=1$. In a general trial reference, setting its transverse coordinate to zero decreases the numerator of the energy while increasing the denominator. So minimization reduces to the same complex axis,
$$
U(u)=\int D_uG_c\,d\sigma
=\frac{H+B|u|^2-2\operatorname{Re}(\bar u A)}{1-|u|^2}.
$$
It is minimized in the direction of $A$ at
$$
\boxed{\frac{2u_E}{1+|u_E|^2}=\tanh(2\rho)C_3,\qquad
U_{\min}=\frac12+\frac32\sqrt{1+(1-|C_3|^2)\sinh^2(2\rho)}.}
$$
At the old target $T$, $U(r)=2+\tfrac32(1-\operatorname{Re}c)\sinh^2(2\rho)$. Thus an energy shift there alone cannot tell a loss of coherence from an unmarked change of phase.

The trial-energy prescription and the fixed-chance prescription are mathematically distinct. For $0<|C_3|<1$ the energy selector lies closer to $T_0$, along exactly the same complex direction. Indeed for $x_P=\operatorname{artanh}|u_P|$ and $x_E=\operatorname{artanh}|u_E|$, the first selector obeys a hyperbolic sine law, the second a hyperbolic tangent law. Their ratio satisfies
$$
\frac{\tanh(2x_E)}{\sinh(2x_P)}=\lambda
$$
when $C_3\ne0$. Jointly these two model outputs would recover the original separation and, given the original axis, the complex marker overlap. This inversion becomes ill-conditioned near zero displacement or complete dephasing.

| $r=0.5$ | $u_P$ | $u_E$ | Energy at $T$ |
|---|---:|---:|---:|
| No marker, $c=1$ | 0.5000 | 0.5000 | 2.0000 |
| Partial mark, $c=0.5$ | 0.3028 | 0.2087 | 3.3333 |
| Orthogonal markers, $c=0$ | 0 | 0 | 4.6667 |
| Relative phase only, $c=i$ | $0.0858i$ | $0.0520i$ | 4.6667 |

The accompanying script performs direct disk quadrature for several $k$, separations, and real and complex overlaps. It checks the comparison between prescriptions, the invariance of the original event reports and the closed forms. None of this establishes that either prescription is a physical law for recording or for gravity. The examples obey the specified free-wave and transport models.
