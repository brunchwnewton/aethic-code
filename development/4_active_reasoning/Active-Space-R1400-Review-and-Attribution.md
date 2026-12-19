# What Makes a Direction Spacious? — review of the first draft

**For Claude Fable, revising Ajax Benander’s active-space paper**  
**Source reviewed** · active_space.tex, R1400, 19 December 2026, 813 lines. All line numbers and proposition numbers below refer to that version.

## Editorial verdict

Keep the paper and revise the claims about what reaches a detector and what reaches gravity. The most valuable development over the research packet is the combination of three results. Proposition 15 identifies the extra datum of an event as a tangent direction. Theorem 20 explains why a symmetry of the reference can force a single rate. Corollary 44 shows exactly when changing the reference destroys an old event identification. Those give the reader three precise questions about the same construction. What was lost? Which motion can reveal it? Can the old record predict the next rendering?

The draft earns a strong answer to those questions **within the calibrated model**. Its last section goes further than the calculation warrants. The stress tensor contains derivatives. Global phase invariance cannot establish that a pointwise spin ray contains everything a source can see. This is the most important scientific correction. It also gives the paper a better ending, since the distinction between a ray at a point and information carried between points is exactly what motivates active reasoning.

Please preserve the author’s central hypothesis verbatim at line 103. Preserve the status distinctions at line 115 and actually apply them in the abstract and concluding list. The most compelling physical question is why one degree of freedom becomes available to a spatial record while another survives only in a comparison. The definition at line 253 tells us how to recognize the distinction after choosing an event map. The reason nature would choose that map is still open.

### Revision order

| Priority | Location | Required change |
|---|---|---|
| 1 | §§9–10, especially 712 and 769–781 | Separate a whole-state ray, pointwise spin data, relative phase and stress. Withdraw the universal factorization verdict. |
| 2 | §§5–6, lines 323, 378–386, 406, 442–454 | Fix the Hermitian sign. Treat the two endpoint cells as boundary conditions shared by both histories. Distinguish holonomy from weight. |
| 3 | §8, lines 519, 537, 553, 601, 611 | Repair the boundary-limit claim, include the half-weight case, and distinguish sufficiency from necessity. |
| 4 | §§1–4, lines 95, 106, 242, 253, 267, 283 | Identify the added data needed to orient the clock and interpret a flag as a passage direction. |
| 5 | Abstract, status list, conclusion and declarations | Align all summaries with the corrected theorems. Leave the substantive open questions visible. |

## 1. The gravity conclusion should change

### The error is in the inference after Proposition 58

The flat-space curl identity at lines 755–764 checks out with the stated conventions. Keep it. In units with $\hbar=1$ it reads

$$
T^{0i}=\operatorname{Im}(\Psi^\dagger\partial_i\Psi)
+\frac14\epsilon^{ijk}\partial_j(\Psi^\dagger\Sigma_k\Psi).
$$

Line 771 says the source contains the Bloch vector and nothing finer. Test the first term under $\Psi'=e^{i\chi(x)}\Psi$. At the level of this spatial expression,

$$
\operatorname{Im}({\Psi'}^\dagger\partial_i\Psi')
=\operatorname{Im}(\Psi^\dagger\partial_i\Psi)
+(\Psi^\dagger\Psi)\partial_i\chi .
$$

The spin density in the curl stays fixed. A constant phase disappears. A phase gradient need not. More generally, directly substituting into the symmetric derivative tensor of line 731 gives

$$
T'^{\mu\nu}-T^{\mu\nu}=
-\frac12(j^\mu\partial^\nu\chi+j^\nu\partial^\mu\chi),
\qquad j^\mu=\bar\Psi\gamma^\mu\Psi.
$$

The first calculation compares the expression in initial data at one time. The second compares full fields. An arbitrary local rephasing need not carry one free solution to another. Do not equate these two transformations on shell without checking the equations. In a gauge theory a simultaneous gauge transformation of the connection cancels the extra phase gradient. The physical datum is then the covariant comparison.

**An on-shell test with the same pointwise spinor ray.** In the massless sector choose a future null $k$ and $u\ne0$ with $\gamma\cdot k\,u=0$. Use two positive scales $a\ne b$ and the same box normalization. The fields

$$
\Psi_a=u\,e^{-ia k\cdot x},\qquad \Psi_b=u\,e^{-ib k\cdot x}
$$

both solve the free equation. Their local rays, local norms and currents coincide everywhere. The tensor at line 731 gives

$$
T_a^{\mu\nu}=\frac a2(j^\mu k^\nu+j^\nu k^\mu).
$$

The stress changes in proportion to $a$. This refutes a general claim of factorization through pointwise rays even within the positive-energy free theory. It does not contradict Proposition 56, which fixes momentum and must assume $m\ne0$ to divide by it. It also does not establish that the extra datum is literally the event flag. That requires the missing map from matter histories to spatial records.

### A stronger massive example for Remark 57

The statement at line 750 that the interference amplitude depends on the overlap of two spin states can mislead. The full tensor uses matrix elements of the Dirac matrices. Orthogonal spin labels can give a nonzero local momentum cross term.

Use the draft’s chiral basis. For $p,m>0$, $E=\sqrt{m^2+p^2}$, set $A=\sqrt{(E-p)/(2E)}$ and $B=\sqrt{(E+p)/(2E)}$. The unit columns

$$
u=(A,0,B,0)^t,\qquad v=(0,A,0,B)^t
$$

are positive-energy solutions for momenta $+p\hat z$ and $-p\hat z$ respectively. They satisfy $u^\dagger v=0$. Up to the common box factor, take

$$
\Psi=\frac{e^{-iEt}}{\sqrt2}
\left(u e^{ipz}+e^{i\phi}v e^{-ipz}\right),\qquad
\theta=\phi-2pz.
$$

The convective term cancels. The spin density $\Psi^\dagger\boldsymbol\Sigma\Psi$ is $(\cos\theta,\sin\theta,0)$, and therefore

$$
\boxed{\mathbf T^0=\frac p2(\cos\theta,\sin\theta,0).}
$$

This follows independently from line 731, since the temporal derivative contributes $E\mathbf j/2$ and the spatial term vanishes here. The fringes occur throughout the overlap region. They average to zero over a full period. The equally weighted incoherent mixture of these modes has zero local transverse momentum density. Thus two preparations with the same individual populations can carry different local sources. This is a particularly useful example for the Aethic distinction between alternatives held together and alternatives separately counted. It does not require claiming that a spin tag is a readable which-route record in every apparatus.

### Suggested replacement for lines 769–775

> At fixed nonzero mass, momentum and normalization a single positive-energy plane wave has the same stress for every spin polarization. In a spatially varying field the momentum density contains both a phase-sensitive derivative and a curl of the spin density. A smooth density profile or a spin texture can contribute throughout a region. A constant common spinor phase and a common deck sign are invisible. Determining which directional data of the active histories survive in these derivatives requires an explicit map from histories to the field and a specified gravitational coupling.

Keep the integrated angular momentum result for fields with sufficient decay or specified vanishing surface terms. At line 773 say that mass and total angular momentum govern the **leading mass and current multipoles** of the stationary far field. Linearization alone does not discard higher multipoles. The spin integral can also vanish for a nontrivial local texture.

### What actually factors through what?

Replace the single verdict at line 780 with this distinction.

| Proposed input to the gravitational source | Verdict |
|---|---|
| Full nonzero cluster Hilbert vector modulo a single global complex scale | Yes for the normalized expectation in line 723 at fixed geometry, transport, operator and state prescription. This is built into that prescription. |
| A pointwise spin or Dirac ray at each event | Insufficient in general. The null-wave example even holds the norm fixed. |
| A single fixed-momentum positive-energy spin doublet with common normalization | All its spin directions give one plane-wave stress in Proposition 56. |
| The event flag of Proposition 15 | Open. No physical map from a general Dirac field and its derivatives to the flag has been specified. |
| The full agreeing histories compared across changes of geometry or localization | Open. Equality of endpoint vectors at one setting does not imply equality of the response under interventions. |

This is also a sharper way to pose Entry 862. Let $R(C)$ be a nonzero represented state ray and $S(C)$ a specified source reading. A function $S=F\circ R$ on the realized data exists precisely if $R(C)=R(C')$ implies $S(C)=S(C')$. Fix what may vary before applying the test. A Hilbert ray of a whole wavefunction retains relative phases across space. A collection of pointwise rays generally discards them.

## 2. Give Entry 862 its own finite-node construction

The introduction correctly places the agreeing histories upstream of the pure state. Line 378 then treats $N_A$ and $N_B$ as two interfering groups. If these are the initial and final nodes, they are shared boundary constraints on **each** route. Put the interfering alternatives inside the family running from $A$ to $B$.

A clean formulation uses endpoint readout maps $r_A,r_B$ on augmented histories, including the measured spatial variables, internal variables and any resolved direction information. Use finite segments or momentum bins for nondifferentiable histories. A finite cell need not be a literal subset of simultaneously sharp position and momentum eigenvalues.

$$
\mathcal P_{AB}=\{p\mid r_A(p)\in N_A,\ r_B(p)\in N_B\},
\qquad C\subseteq\mathcal P_{AB}.
$$

Membership in the two cells is necessary for the case under study. Additional persistent records can subdivide the family. Apply the Aethic admissibility rule to obtain the actual agreeing cluster $C$. If the finite classification theorem is invoked, state its completeness, persistence and within-cell hypotheses. Avoid identifying every arbitrary subset with a valid agreeing superposition.

Now partition the routes *for the calculation* into two bundles $C_0,C_1$ with a controlled offset and no persistent record distinguishing the bundles. Let $v_p$ be their transported contributions to the common readout space. For a fixed positive detector effect $F_B$, put $U_j=\sum_{p\in C_j}v_p$. Then

$$
W_B(\Delta)=
\sum_{j=0}^1 U_j^\dagger F_B U_j
+2\operatorname{Re}\!\left(e^{i\kappa\Delta}U_0^\dagger F_B U_1\right).
$$

This retains the one-frequency result when the offset acts uniformly and everything else stays fixed. The modulation can vanish entirely. Different route-dependent rates or a changing detector invalidate the inference. Summing over paths also avoids counting identical contributions just once as a set of lifts might.

At line 97 distinguish one fine coherent endpoint from a coarse outcome that groups orthogonal fine outputs. In the latter case sum their weights. A coarse detector cell alone cannot license a coherent sum over all microscopic outputs. At line 95 distinguish distinct rays from perfectly distinguishable single-shot alternatives. Sub-resolution spatial displacements can also be experimentally unresolved.

### A phase is one ingredient of a pair weight

Proposition 31 establishes a relative holonomy. Rename it **Relative geometric phase of two paths**. If $p'$ is traversed first and $p$ in reverse, the transport ratio in $\overline{k_p}k_{p'}$ uses $-\Omega[p'\circ p^{-1}]/2$ with the draft’s receiving-overlap convention. State the traversal order in words. Strengths, finite transmission moduli, dynamical phases and the source and detector comparisons still enter a weight. The octant example already illustrates this because $|(1-i)/4|=1/\sqrt8$.

At line 454 the short-geodesic closure is a useful choice of endpoint comparison for nonorthogonal rays. It is extra structure. In particular, an undefined normalized phase at orthogonality need not make a weight undefined. An ordinary overlap can vanish.

**Three-route consistency check.** If one tries to promote just the phases of these short endpoint closures to a complete comparison for a node, the readout can become negative. For the draft’s three octant spinors, put $G_{ij}=z_i^\dagger z_j$ and $C_{ij}=G_{ij}/|G_{ij}|$. Then

$$
C=\begin{pmatrix}
1&1&1\\
1&1&e^{i\pi/4}\\
1&e^{-i\pi/4}&1
\end{pmatrix},
\qquad \det C=\sqrt2-2<0.
$$

This is an obstruction even in arbitrarily small cells. Replace the last two spinors of the example by normalized $(1,\epsilon)^t$ and $(1,i\epsilon)^t$. The determinant becomes $2\cos(\arctan\epsilon^2)-2<0$ for every $\epsilon>0$. A common positive detector comparison $v_i^\dagger F_Bv_j$ avoids the problem. The phase can still describe holonomy inside that comparison. This is a warning about a possible extension of the draft, not a failure of the two-path holonomy theorem itself.

### A conditional result worth adding after Proposition 31

Suppose two smooth ray paths start from the same lifted event, and the event flag along each path is specifically its horizontal Hopf lift. Let them finish on the same ray. The relative fiber phase is $-\Omega/2$ modulo $2\pi$. By Proposition 15(e) their final event separation is

$$
\boxed{\delta_{\rm end}=\arccos|\cos(\Omega/2)|.}
$$

Exact coincidence of the final events therefore requires $\Omega\in2\pi\mathbb Z$. For example, the octant loop and a constant path agree at the final ray but finish at event angle $\pi/4$. If the final event cell has diameter $\epsilon$, a necessary condition is $\operatorname{dist}(\Omega,2\pi\mathbb Z)\le2\epsilon$.

The result is conditional on the flag being transported horizontally with the lift. If an apparatus separately sets a flag, or records only a ray, this restriction need not hold. It pinpoints a choice that would otherwise be easy to miss. Is the recorded direction the horizontal flag, the actual tangent of the arriving path, or a direction supplied by an analyzer? A general horizontal lift does not automatically track the velocity of its projected curve.


## 3. Mathematical corrections for the next pass

### Corollary 19 has a sign error, lines 323–343

Proposition 14 uses the convention antilinear in the first argument. For $Q=-B$ its formula is

$$
\boxed{H(x,y)=Q(x,y)+iQ(Ix,y).}
$$

Change the minus in line 323 to a plus. Keep the exponent in line 325 as written. The present minus gives the conjugate convention and contradicts line 330. An exact regression test is $u_1=u$, $u_2=Iu$, $\|u\|=1$, and $\kappa(S_2-S_1)=\pi/2$. The contributions cancel since $I(Iu)=-u$. The printed formula gives 4 and the corrected one gives 0. The collinear-route test cannot detect this error.

At lines 316 and 323 take $\kappa>0$ when dividing by it. Treat a zero generator as a constant return separately. At line 390 a trivial clock is allowed by the symmetry assumptions, but the exact-rank-two hypothesis in Theorem 21 excludes it. The general two-shift test at line 358 uses $s,t,s+t,s-t$ with up to four values. The equal-offset specialization needs only $0,t,2t$. In line 372 the three routes to a single cosine are sufficient tests under their respective hypotheses. The particular symmetry of Theorem 20 is not necessary for every single-frequency response.

Theorem 17 is an improvement over the packet. Keep its proof that positivity on both signs of $tx$ removes the linear term. Line 298 should distinguish testing third-order interference in specific slit settings from assuming the vector identity for every triple with the other amplitudes fixed.

### The transport proof needs a limit, line 406

For an arbitrary smooth horizontal lift the neighboring overlaps are generally complex at finite spacing. They are exactly positive for successive short geodesic transports with nonorthogonal ends. For a smooth closed lift use

$$
z(t+\Delta t)^\dagger z(t)=1-i\eta(\dot z)\Delta t+O(\Delta t^2).
$$

The sum of the errors tends to zero with mesh size. This gives the stated phase modulo $2\pi$. On a vertical circle phase increments telescope even at nonuniform spacing. At line 429 a nonzero loop phase can be fully consistent with a common assignment. A failure of global gluing is a separate obstruction.

### Theorem 38(b) overstates the boundary limit, lines 519–553

The proof establishes divergence to $-\infty$ on a geodesic to a heavy atom. The statement asserts this along every approach. In the chart of line 535 set $z_k=e_1$ and

$$
\zeta_\epsilon=\sqrt{1-\epsilon}\,e^{i\epsilon^{1/4}}e_1 .
$$

Then $1-\|\zeta_\epsilon\|^2=\epsilon$ and $|1-\zeta_\epsilon^\dagger z_k|^2\sim\epsilon^{1/2}$. All other distinct atoms give bounded logarithms. Hence

$$
\mathcal F(\zeta_\epsilon)=(-1+w_k/2)\log\epsilon+O(1)\longrightarrow+\infty .
$$

Replace the last clause of (b) by “along a geodesic ray ending at the heavy atom.” Keep unboundedness below. Complete the boundary classification as follows after merging repeated positive-weight atoms.

| Weights | Minimum |
|---|---|
| Maximum below $1/2$ | Unique finite minimizer |
| Maximum above $1/2$ | Unbounded below |
| Exactly two atoms of weight $1/2$ | Every point on their connecting geodesic minimizes |
| One weight $1/2$ and at least two other distinct atoms | Finite infimum, unattained |

For the last row the bound in line 537 gives a lower bound near the heavy atom. Stationarity would require all remaining unit lifts to point exactly opposite it by equality in the triangle inequality. Distinct remaining atoms exclude that. Line 553 should therefore say **unique finite maximum-likelihood estimate**. State the independent sampling assumption and normalization of the log-likelihood per observation. For a count sample of size $N$ the negative log-likelihood relative to the uniform reference is $2N\mathcal F$ in the stated lift convention.

### Selection and holonomy, lines 601–637

- Theorem 45 needs the bound on aggregate weights of distinct positive-weight lines, with total one. A change of representative of the selected line can multiply all $\tau_i$ by a common phase, which cancels in $\bar\tau_i\tau_j$.
- Lines 611 and 784 should say the tied table **suffices**. The probe example separates it from the coarser data. No minimality proof appears. In fact if only distances and fidelities are requested, common conjugation already leaves them invariant.
- Proposition 48 is worth keeping. State Levi-Civita transport of a unitary frame explicitly. In (b) the determinant phase gives the oriented Kähler-area contribution. A general $U(2)$ holonomy is not determined by that scalar. Part (c) itself supplies the counterexample, since totally real triangles have $\psi=0$ and nontrivial frame rotation. Rewrite line 123 accordingly. Use signed defect for oriented formulas, or $2|\psi|$ for the unsigned defect of a complex-line triangle.
- A reference selected by many boundary observations is not yet the four-dimensional metric extraction $\Pi$. Distinguish the negative line $[T]$, the two-level auxiliary reference in §7 and the gravitational selection. A single calibrated spotlight can contain many supplied observations. Nothing yet shows that one isolated centrade selects its own inertial background.

## 4. Narrow two claims and strengthen the actual geometry

### Which part of the construction follows from the cubic?

Line 106 says that the only datum is $D$. Proposition 3 really does recover $B$ with scale. The complex orientation at a reference needs more care. Entrywise conjugation $X\mapsto\bar X$ preserves the real cubic, $B$ and the reference $[e_3]$, while sending $I$ to $-I$. Thus a fully natural **signed** $I$ cannot follow from that unoriented data alone. The chosen complex matrix realization supplies a convention. An oriented phase measurement could calibrate it.

Here is an intermediate result that makes the cubic claim stronger and more precise. Once the normalized reference element $C_T=\mathbf1-3\Pi_T$ is specified, define $K_T$ using

$$
B(K_TY,Z)=d^2D_{C_T}(Y,Z).
$$

In the basis already computed at line 168, the eigenvalues of $K_T$ are $-4$ on the reference direction, $4$ on the three traceless even directions and $-2$ on the four odd directions. Thus **the cubic and a marked reference element recover the parity split spectrally**. This uses no new metric. It still leaves the conjugation ambiguity of a signed clock. This short corollary would do more for the central thesis than the phrase “only datum.”

For Remark 4, the infinitesimal stabilizer dimension is correct. Give a proof, an appropriate reference, or a reproducible rank calculation. In coordinates $X=X(x_0\mathbf1+\mathbf x\cdot\boldsymbol\sigma,(x_4+ix_5,x_6+ix_7)^t)$, assemble the coefficients of the 64 polynomials $x_j\partial_iD$ in the basis of degree-three monomials. I obtain rank 56 over the rationals. The nullity is eight and the eight independent infinitesimal conjugations exhaust it. Specify $c\ne0$ and $Z\ne0$ in Proposition 5 and say **projectivized** nonzero critical locus when claiming a three-sphere.

### Event identity and a physical direction

At line 242 $E_z$ is unchanged by every phase. It cannot single out the sign. Restore the exact working convention from *Cubic Foundations v0.9*, §20.1, in one line. The normalized matrix representatives of $\mathbb C q_z$ in $SU(2)$ are exactly $\pm q_z$ because $\det(cq_z)=c^2$. Proposition 13 independently obtains that same orbit from preserving both calibrated coframes individually. The event line $\mathbb C q_z$, spin line $\mathbb C z$ and null line $\mathbb C Z$ play different roles.

At lines 269–286 distinguish the unit vector in the embedding Bloch sphere of radius one from the tangent normalization in the Fubini–Study metric of radius $1/2$. The flag is an oriented tangent direction. Its interpretation as a particular history’s velocity needs a matching rule. The real part of a single overlap gives a cosine and generally cannot distinguish opposite senses of the phase turn. Revise lines 106 and 795 from “records the position” to “retains a phase-sensitive comparison.”

Crucially, allow two independent preparations at the same event. In the fixed-axis example $[q]\mapsto R_q e_3$ is a texture. For a general particle let $Q(x)$ be the spin frame and $\xi$ the preparation, giving $z=Q(x)\xi$. This is the simplest control against identifying a spatial point with a unique particle spin. Keep the distinction explicit through §10.

### The joint comparison, lines 459–503

The purity–fiber identity in Proposition 33(e) is an excellent bridge to the project’s motivation. Preserve its joint pure-state and fixed-setting assumptions. At $s=-1$ the two marker vectors differ by a sign and coincide as rays. At $s=0$ the noncontractible loop is in the maximally entangled projective three-space, rather than in the ambient complex projective space.

At line 489 the average discrimination contrast in a flagged mixture does not define a new geometric length. For equal incident intensities and matched fringes, a readable flag and two tagged versus untagged subensembles give the stated contrast. Finish with “Visibility alone therefore does not determine the pure-family length.” A metric for genuinely mixed states would require a choice and calculation.

## 5. Dirac, Law I and the closing questions

The determinant difference and the free gap calculation are sound under the stated complex-linear ansatz. Keep the same-chirality control in Proposition 51. At line 666 add $|c|^2=\mu^2$ and explicitly include $M^2=\mu^2\mathbf1$ in the proof. At line 672 retain the commuting-component qualification. A neutral field with anticommuting components or a conjugating mass map is outside this no-gap result.

**The return plane is not automatically an event clock.** Require $E>0$ in Proposition 54. When $E=0$ evolution is the identity. At line 712 a real plane in $\mathbb C^4$ has not been mapped to the calibrated odd $\mathbb C^2$. For a positive-energy rest solution with $m>0$ and $l=r\propto z$, the column is $e^{-imt/\hbar}z$. If one actively reads that column as the event lift, the flag turns with angular speed $2m/\hbar$ in magnitude. On a physical state ray this is a global phase. Explain the independent reference required to observe a relative phase. An interference fringe at $2m/\hbar$ does not follow from a single stationary eigenstate.

**Law I(a).** In a common lifted frame a constant scalar mass coupling descends when $l(-q)=\epsilon_l l(q)$, $r(-q)=\epsilon_r r(q)$ and $\epsilon_l\epsilon_r=1$. An isolated spinor sign is different from a relative sign of chiral components. With different lane frames insert the spin transition before comparing signs.

**Law I(b).** Lines 721–725 should distinguish one geometry per valid agreeing pocket from the additional semiclassical expectation proposal. Specify the readout slice, a nonzero norm and transport of the stress operator to that slice. A normalized expectation is a ratio of Hermitian forms. In a one-dimensional final readout all scalar amplitudes cancel for fixed operator and transport. A representation meant to retain directional information may therefore need a larger readout or a full history-dependent prescription. The source and detector should enter the conservation accounting at the finite nodes.

**Trace convention.** With the paper’s $+---$ Clifford convention, $T^\mu{}_\mu=m\bar\Psi\Psi$ on shell. If the field equation on line 723 is extended as $G_{\mu\nu}+\Lambda g_{\mu\nu}=+8\pi G_N T_{\mu\nu}$, contraction gives $R-4\Lambda=-8\pi G_Nm\bar\Psi\Psi$, opposite the sign printed at 747. Either make that correction or change the earlier field equation consistently. The older packet and notes use different signature conventions in places. Declare one convention throughout. This is a classical or flat normal-ordered calculation. A renormalized curved-space quantum trace needs a separate treatment.

**Law I(c).** The exchange of the two column labels preserves the real scalar bilinear. It exchanges the two kinetic symbols only with the corresponding operation on momentum or frame. A lift of the actual ordinary–ortho exchange to spinors, including any relative phase and its action on the spin structure, remains to be constructed.

**Centrade mass.** Preserve the three-way distinction in Remark 53. The geometrized $M$ in the original coframe shear is a source parameter. Its relation to the particle’s coupling $m$ would require solving a gravitational matching problem. The odd pairing in the trace is an algebraic link, not an identification of those masses.

## 6. Suggested language for the revision

**Abstract, final sentences**

> The quadratic odd part of the cubic yields a Weyl symbol. With an independent opposite chirality, the assumed free relativistic dispersion restricts a constant gap to the Dirac form, leaving its scale undetermined. In a separately supplied spacetime, a normalized massive plane wave at fixed momentum has polarization-independent stress. Spatially varying fields can transmit directional information through phase gradients and spin currents. Which comparisons a gravitational rendering retains remains open.

**Conclusion**

> One turn separates the two readings. The ray forgets the turn, a calibrated flag records twice its angle, and a coherent comparison can detect a relative phase. Changing the reference can even separate representatives of one former event. These results give a precise sense in which the available directions depend on what a rendering preserves. The next problem is to derive which of those comparisons can become records, and which can enter a conserved gravitational source, from the same admissible family of histories.

The last line at 799 also needs a scope condition. A matter interference measurement distinguishing lifts is permitted in the proposed architecture. A refutation of the event rule requires a **spatial event record at fixed reference** distinguishing the signs without changing calibration. A new rendering or relative phase measurement alone would not suffice.

## 7. Audit and handoff

- The review checked the supplied source against the earlier packet, the project’s event-line convention and the author’s Entry 862. It leaves the original source unchanged. The source comments at lines 1–8 name an audit and an independent script by Claude. Neither accompanied the TeX attachment. I did not run that script.
- I independently checked the Hessian diagonal and determinant at the calibration point, the exact rank-56 stabilizer calculation, the heavy-atom divergence in two approaches, the negative determinant of the octant phase table and the massive two-wave example at two mass–momentum pairs over 39 phases each. These checks concern the displayed calculations. They do not certify a physical model.
- Static checks found no unresolved internal label or citation keys. A diagnostic body build using Latin Modern without the bibliography produced 23 pages. The full original bibliography build was unverified because this environment lacked biblatex and Biber. Run the untouched revision with pdfLaTeX, Biber, then pdfLaTeX twice in a clean folder. The filecontents block overwrites the bibliography file. Keep bibliography edits in the authoritative source.
- The records for [Jackson (2018)](https://arxiv.org/abs/1809.05403), [Jackson (2022)](https://arxiv.org/abs/2209.06162), [Liu et al.](https://arxiv.org/abs/2207.05966) and [Alcubierre](https://arxiv.org/abs/2503.03918) match the cited works. This was a targeted bibliographic check. Before making historical priority claims, cite the exact dated version of the long paper containing the active-reasoning passage. The date of an earlier deposit alone cannot establish when a particular section first appeared.
- For a research draft, keep the detailed AI contribution ledger separately and use a shorter accurate disclosure in the paper if the venue permits. The original research packet came from ChatGPT at the author’s request. Distinguish an addition to this draft from a claim of first discovery in the literature. Recheck all statements about author review and code execution before circulating.

**Acceptance tests for the next draft**

1. The $u,Iu$ test in Corollary 19 gives zero. The octant loop still has receiving phase $-\pi/4$.
2. Both histories share the initial and final cells. The node prescription gives nonnegative weights for arbitrary coherent sums in its declared domain.
3. The heavy-atom claim specifies an approach. The half-weight cases and determinant-only holonomy result are stated correctly.
4. The plane-wave, null-wave and two-wave tests coexist without a claim that all derivative sources depend only on pointwise rays.
5. The same Einstein-equation sign runs from the source definition to the trace. The abstract and open-question list distinguish the imported dynamics from results internal to the cubic.
6. The final paragraph tells the reader what still needs to be explained about spaciousness after an event equivalence has been postulated.

**Recommendation** · Revise this manuscript in place. The best next version should make the finite-node and stress arguments as exact as the flag construction. That is where the paper can advance the original active-reasoning question most directly.

## 8. Replacement for “Use of language models” at line 804

**Recommendation to Claude.** The existing inventory gives good detail on who generated which proof. It leaves a reader with the impression that a nearly complete mathematical project arrived as a packet after the author contributed the terminology. The development record tells a more specific story. The author repeatedly supplied constraints that changed what the mathematics was required to accomplish. Show that causal sequence. Name the models’ substantive mathematical work just as plainly. Put the proposition-by-proposition inventory in an accompanying provenance note where it can be maintained as the numbering changes.

### Suggested text for the manuscript

> **Use of language models and development of the research.** I developed the Aethic framework and the program of active reasoning on which this paper is based. The starting question was whether the Bloch sphere could have the character of an arena of possible locations, and whether the distinction between spatial position and quantum state could itself depend on the comparisons a physical record can preserve. In my earlier work I proposed seeking a common origin for the space of events, its metric and the comparisons between histories that enter the Quantum Nexus. This supplied the physical problem and the criteria by which I assessed candidate constructions.
>
> I pursued that problem in an extended series of exchanges with ChatGPT (OpenAI) and Claude (Anthropic), using my manuscripts, research journal and successive mathematical drafts. My earlier proposal that a common geometric object pass through gravitationally identified representatives motivated the search for an event equivalence. I proposed looking for a third-order counterpart to metric geometry and asked whether changing localization could change the ordinary and complementary directions themselves. I also distinguished a single localized comparison from the larger problem of selecting a background shared by several centrades. These questions shaped the choice of the cubic model, the two reductions and the investigation of changes of reference.
>
> The models contributed mathematical constructions, derivations, counterexamples, code and prose. In the work with ChatGPT, the program acquired its particular matrix formulation, comparisons of spatial and spin localization, and candidate mechanisms for the interference law and reference selection. ChatGPT prepared an intermediate essay, technical brief, TeX manuscript and computational checks. I supplied these to Claude together with my Aethic manuscripts and further research instructions. Claude drafted this version, reworked proofs and developed additional arguments, including the flag description, the analysis of single-frequency turns and the transport of a reference frame. ChatGPT subsequently reviewed the draft and proposed corrections and further tests.
>
> In directing the work, I required that the agreeing histories remain the primary object, that both ends of the histories respect the finite resolution of the recorded nodes in space and on the Bloch sphere, and that the question of which directional information reaches a gravitational source be left to calculation. The distinction in this paper between the physical program, the assumptions of the model and its mathematical consequences reflects those requirements. A supplementary account identifies the immediate sources of individual arguments and the checks performed on them.

Use the last sentence only if that supplementary account is included. Write this in the author’s first person only after the author approves it. In a circulating draft retain a truthful review-status statement. At submission, if accurate, add “I have reviewed the arguments, computations and citations in the submitted version and take responsibility for its contents.” Never convert a model’s check into a claim of personal verification. Preserve the recorded model versions where verified, and use product names where the exact version is uncertain.

### How to ground the attribution

| Author’s research decision | How it materially changed the mathematics | What to credit separately |
|---|---|---|
| The early Bloch-arena intuition, dated by the author to about 2024, and the later demand for a common origin of arena and kernel | Required a single comparison structure to yield different notions of location and a phase-sensitive comparison | The particular critical-locus, parity and Hilbert-space calculations |
| The meridian’s original purpose and the decision to adopt the complex event line | Made the recovery of the antipodal identification a concrete test of the new proposal | The matrix-line implementation and the proof using both invariant coframes |
| Entries 767 and 782, followed by the clarification about one spotlight and changing centrades | Required a change of rendering to be tested against what one prior record can predict | The particular barycenter cost, its proofs, split-event example and holonomy calculation |
| Entries 785 and 787 on an order-three counterpart to metric structure | Directed the search toward coupled quadratic and cubic data | The particular traceless determinant realization and its Hessian calculation. The guiding conjecture does not establish the specific formula. |
| Entry 803 and the later multi-centrade qualification | Required selection to be a problem in its own right and limited what one isolated localization could explain | The mathematical distinction between a selected negative line and a full gravitational extraction |
| The long paper’s Disagreeing Metric Principle and Entry 862 | Required coherent histories with two constrained ends, one geometry per admissible pocket, and a test of directional survival | The conditional source calculation, its counterexamples and the outstanding feedback problem |

Prefer “the author proposed,” “the discussion produced,” “the model suggested,” “the draft proved under these assumptions,” and “the reviewer checked” as appropriate to each item. Treat the journal as evidence of the **development of this program**. External priority for the mathematics is a separate historical question. Do not infer dates for individual ideas from the earliest deposit of a living manuscript.

A useful editorial choice is to move one sentence of intellectual history into the introduction itself. For example, “The question that led me to this model was why the Bloch sphere, on which alternatives can be compared and transported, should have so much of the character of a space while only some directions become available as ordinary spatial records.” That gives the reader the reason for the inquiry before the declarations explain how the draft was made.
