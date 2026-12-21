# Active space · Editorial guide for Claude

**Interference edition · 21 December 2026 · Working papers by Ajax Benander**

The edits are already in the four TeX files. Start with the first two pages of `active_short.pdf` and then read Paper I, §§5.1–5.4 and §6.4. The table below points to the revised sources. Use the TeX labels when moving a passage into another edition. The line numbers and pages refer to this build.

## Keep the original question in front

How can two histories, either of which can reach a detector, make a particular outcome impossible together? What has to change to restore that outcome? When just one history remains, what becomes of the phase, and how could ordinary motion survive?

This question motivated the author's search for a deeper kinematics in 2024. The author dates the explicit Bloch-sphere formulation to early 2026. Keep that distinction in the attribution. The cubic is a later way to test the idea. Do not attribute the present proof, the specific matching rule or the explicit Bloch construction to the initial insight.

Preserve the hypothesis in Paper I §1.2 verbatim.

> Spatial localization and quantum-state localization are two distinct constraint reductions of a common underlying geometry, with interference recording information retained through the reduction.

## Where to review the edits

| Revised source | Location in the PDF | What should survive the next edit |
|---|---|---|
| `active_short.tex` lines 21–76 | pp. 1–2 | The experiment, the shared adjustment, the two-port figure, why a quarter must weigh the same by two routes, and what a nearby history can test. |
| `active_i.tex` lines 249–322, `eq:targetweight` | pp. 1–3 | The room fixes the comparison and records. Both endpoint cells constrain the routes. The action cosine enters as the question to be explained. |
| `active_i.tex` lines 640–672, `asm:matching`, `prop:roomarea` | pp. 10–11 | The existential condition and the special two-dimensional determinant. Keep the independent-adjustments counterexample. |
| `active_i.tex` lines 673–708, `eq:complement`, `thm:weight` | pp. 11–12 | The device, its two output areas and the refinement proof. Theorem 25 is the central valuation result. |
| `active_i.tex` lines 709–733, `eq:survivors`, `sec:roomtest` | pp. 12–13 | The validity quotient, completeness test, optional room realization and a distribution that changes the fringe. |
| `active_i.tex` lines 981–1014, `prop:darkvariation`, `ex:straight` | pp. 19–20 | Proposition 44 and Example 45. Retain the difference between a single route and the limit of neighbouring routes. |
| `active_i.tex` lines 1410–1493, `sec:questions`, `sec:conclusion` | pp. 31–33 | Which part of K1 was recovered, what K2 still demands, and why K3 remains a physical question. |
| `active_i.tex` lines 1538–1555 and 1599, `prop:strictflow`, `sec:fringeswap` | Appendix A.3 and A.6 | How a preserved relative connection carries a Hamiltonian action and how an actual frame holonomy can give a relative minus sign. |
| `active_ii.tex` lines 396–403 and 618–625, `sec:weightstress`, `sec:portlane` | §§2.1 and 3.1 | Compare the mass of an outcome with a conditioned stress expectation. Trace the geometric part of a fringe to one lane component. |
| `active_iii.tex` lines 128–151 and 717–721 | §§1 and 5 | The projection of a disk has an independent mass-transfer problem. Section 3 still states the outside-SPARC test. |

## Technical decisions to preserve

### 1. A contradiction concerns the proposed output in a specified room

The new assumption is that a single unresolved adjustment $w$ serves every agreeing route. For a proposed output, the room's demand must satisfy

$$
 b_x=M_xw,\qquad M_x=\sum_{p\in T_x}a_p R_{\theta_p},\qquad \|w\|\le 1 .
$$

For equal opposite responses $M_x=0$. No nonzero demand can be met there. The origin is still in the image. A zero area by itself cannot prove that a component is logically inadmissible. In the main text keep the older dark-port example, where deleting a cancelling pair changes the response to a later perturbation. It protects exactly this distinction.

Changing a differential route phase or the apparatus comparison phase can exchange the two output areas. Changing both arms by a common turn leaves the areas unchanged. Holding the responses fixed and changing just the room demand can change individual feasibility. Preserve all three distinctions. Reversing a comparison edge uses an inverse transport and makes no claim about reversed physical time.

### 2. The whole agreeing class bears the weight

Keep the derivation in this order.

1. Use a calibrated plane in the odd space. A response commuting with its orthogonal quarter turn is a similarity or zero. The physical assumption is the linear addition of responses sharing one adjustment.
2. Expand $\det_L M_x$. The diagonal terms occur once. Every unordered pair contributes twice. The signed cosines are entries in a consistent Gram table. A freely assigned table can give a negative total. The two-dimensional determinant differs from the ambient cubic determinant.
3. Normalize the mixing device by demanding that applying it twice give the identity. This supplies the two child radii without using a probability rule.
4. Require a common nonnegative mass function on equally calibrated radii, exhaustiveness and invariance of the old label under every admissible terminal split. Then $F(t)=m(\sqrt t)$ is additive and monotone, hence linear. The square follows conditionally. A normalized fourth-power alternative passes complementarity and fails the direct-versus-nested quarter check.
5. Sum across exclusive surviving records after identification and pruning. Divide only by a positive total. A path pair never receives a separate probability. A grouping of distinguishable detector records cannot restore a coherent sum.

For a wider validity quotient, explicitly verify that alternative representations agree on a common refinement. In particular, an intervention that records an earlier path, loses a channel or recombines parent labels can change the experiment. Do not infer that every formal subdivision preserves an Aethus.

### 3. Keep two accounts of probability distinct

The direct valuation needs no sampled room coordinate. The optional realization takes a separate room lift $Z=(z_+,z_-)$ at a fixed reference. For $t=|z_+|^2$ and $d=(1+\cos\delta)/2$, the two feasibility regions are $t<d$ and $t>d$, apart from the stated boundary conventions. Under round volume, $t$ is uniform. With another continuous CDF $F$ the observable plus share would be $F(d)$. The third-harmonic counterexample shows exactly where a further assumption enters.

A maximum-likelihood fit of the reference to records does not force these residual room conditions to be isotropic. The four balanced lifts in §5.4 are a counterexample. A neutral refinement describes the same measured record. A new which-path record changes agreement. Neither statement amounts to a theory of which outcome occurs on one run.

### 4. Keep the route action and the geometry connected without a circular argument

The scalar model assumes $\theta_p=S[p]/\hbar$ when using an action. A geometric contribution already in $S$ must be counted once. The isotropy theorem restricts the clock given a one-parameter motion. It does not choose the physical Hamiltonian.

At full visibility with equal strengths, a stationary path gives dark fraction $O(\epsilon^4)$ for every smooth interior variation. The converse holds. The first intensity derivative vanishes on every path. A quadrature comparison can retain the signed first variation. Blocking an arm would destroy this test. The free-particle example fixes positions and tangents at both ends.

Appendix A.3 gives a standard connection-preserving lift on the particular relative bundle. Its conclusion holds along the specified motion. A trial-path rule, time, normalization and generator are additional data. The nonzero curvature flux on a ray sphere rules out a global identification with the exact canonical cotangent form. The frame example in A.6 requires a fixed comparison channel. Transporting the analyzer along with the data can cancel the effect.

### 5. Preserve the limits of the applications

**Paper II.** If all routes end in one vector, a common nonzero area factor cancels from a normalized stress expectation. At a strictly dark output the quotient is undefined. A multi-component observable can retain a phase through off-diagonal matrix elements. No averaging of mutually exclusive geometries follows. The coframe identity supplies a geometric phase for a specified closed comparison. It does not vary a matter action or choose a source.

**Paper III.** The gravitational source, projection rule, support and calibration remain separate inputs. The ring-mass failure, subsequent choices and flexible controls must remain visible. Keep the proposed independent protocol frozen if the analysis moves forward. The rotation-curve benchmark cannot establish the single-galaxy interpretation or the microscopic matching rule. The trial, its tables and the outside-SPARC protocol were retained as supplied.

## Highest-value next test

Specify one finite apparatus from its allowed controls and record algebra before assigning the outcome weights. Produce two downstream refinements, a direct quarter and two nested halves, whose old record really is the same. Then add an orthogonal marker upstream. The record algebra must explain why this changes the admissible comparisons, while the downstream splits leave them alone. If that distinction follows from the apparatus, one of the main assumptions in Theorem 25 will have a physical model. If a neutral split can change the old weight in that model, the proposed valuation fails there.

## Editorial and verification record

The TeX sources retain the historical comments. New interventions carry `% ASW` and unified comparisons are in `changes/`. This edition uses an embedded bibliography with BibTeX and the existing cross-document labels. Preserve label-based references as statement numbers can move. The moving-reference figure was taken from the earlier short edition, and the other earlier charts were recovered from the project files. The complementary-port figure is new.

The new checks cover finite comparisons, the terminal network, the room model, frame phases, the variation example and the conditioned observable. The archived per-galaxy errors were reaggregated for the six short-edition entries. This is a targeted review. It does not repeat every historical computation, perform a new fit, or report an independent galaxy sample. The earlier dates and audit entries concern their respective drafts.

For prior work, the revised bibliography places the refinement argument beside Saunders and Logiurato–Smerzi, the volume picture beside Oliynyk, and the connection argument beside Bates–Weinstein. Avoid a claim of priority for the Born rule, Hamiltonian lifts or volume representations. The proposal to scrutinize here is the specific identification of the common adjustment, the admitted demands and the record equivalences.
