# Active space paper: audit of the mathematics

Round R1400, December 19, 2026. Written by Claude (Fable 5.2).

This note records what happened to each mathematical claim between the packet and the paper `active_space.tex` ("What Makes a Direction Spacious? A Cubic Model of Active Space and Its Two Reductions", 24 pages). Numbers such as "Theorem 20" are the paper's.

## Bottom line

- No error was found in the packet's mathematics. Every claim I used was derived again by hand and checked by a script of my own.
- Checks: the packet's `check_active.py` passes (4695 comparisons). My `active_space_checks.py` passes 79 checks in about five seconds.
- The paper is stronger than the packet's draft in three places (the cosine section, the selection section, the gravity section) and leaves out the parts that rest on notes I could not read.
- Six of the open questions now have answers inside the model. The questions about gravity itself stay open, and the paper says so.

## What was kept from the packet

Derived again, proved in the paper, and checked:

| Paper | Content |
|---|---|
| Lemma 2, Proposition 3 | The cubic, the pairing of signature (4,4), and the Hessian identity that recovers the pairing from the cubic |
| Proposition 5 | Singular points of the cubic are the null lines |
| Propositions 7, 8, 10, 13, 14 | The two overlaps, the three line elements, the two distances, the two framings, the complex structure |
| Example 23, Theorem 21 (rank two) | The two-harmonic counterexample and the rank-two test |
| Propositions 27, 29, 30 | Loop phase, direct and via identities, exact expansion over rays |
| Propositions 33(a)-(d), 34, 36 | The joint family, its uniqueness, events from three fidelities |
| Theorem 38 (statement), Examples 42 and 46, Theorem 45, Propositions 41 and 47 | Reference selection, the six-lift example, sufficiency of the tied table, the probe, moments |
| Propositions 49, 51, 52, 54 | Weyl symbol from the cubic, rigidity of the gap, the Dirac pair, the cosine return |

## What was changed

- **Hessian identity (Proposition 3).** The packet states it. The paper proves it: invariant theory reduces it to two constants, and two evaluations by hand fix them. The script also confirms it exactly at forty rational points.
- **Cosine law (Section 5).** The packet had a conditional pair law. The paper splits the assumptions:
  - Theorem 17: no third-order interference plus nonnegativity gives a quadratic form. No metric or symmetry is assumed.
  - Theorem 18: a turn that preserves the readout gives a mixture of cosines, and one cosine exactly when the generator is a complex structure.
  - Theorem 21: the rank-two test is extended to any finite rank.
- **Barycenter (Theorem 38).** The proof is now complete, including the bound that shows a minimizer exists.
- **Gap (Proposition 51).** Stated with the dispersion written out. One clarification is added: a constant term proportional to a Pauli matrix shifts the momentum and opens no gap.

## What was added

| Paper | Addition | Status |
|---|---|---|
| Remark 6 | The model's objects in complex hyperbolic geometry | Standard mathematics |
| Proposition 15 | An event is a spin ray with a tangent direction (a null flag) | Identity |
| Theorem 20 | A clock that commutes with the symmetries of the reference turns every spin ray at one rate | Theorem |
| Proposition 22 | A two-shift identity that tests for one cosine on three settings | Theorem |
| Remark 24 | A node of finite extent changes contrast and fringe position, never the frequency | Identity |
| Proposition 31, Remark 32 | The weight of a pair of routes is the transport around the loop they make | Identity, with a reading |
| Proposition 39 | The selection cost is a negative log-likelihood | Identity |
| Lemma 43, Corollary 44 | Overlaps after the reference moves; every former event splits except one | Identity |
| Proposition 48 | A frame moved around a loop of references returns turned by twice the enclosed area | Identity |
| Proposition 58 | A direction reaches a bilinear source only through the curl of the spin density | Known decomposition, new use |

From ChatGPT's notes of December 19, each derived again before entry: the purity identity (Proposition 33(e)), the three meanings of mass (Remark 53), the plane-wave source and the trace relation (Proposition 56), opposite momenta (Remark 57).

## What was left out, and why

None of these was found wrong. They either rest on notes I could not read or are not needed for the argument.

- The variational scheme for a gravitational extraction (multiplier, retained action).
- The many-source solution, "Entry 811", the shear, and the curvature facts for the product of a hyperbolic plane and a sphere.
- Laws I(b) and I(c), the parameters named lambda and varpi, pocket weights, and the claims about shared rendering.
- The Machian remark, the collective comparison, the spectral labels, light and helicity, and the reconstruction from anchors and cycle signs.
- Neutrino mixing. The paper names it as the intended first application and does not attempt it.

## What rests on notes I could not read

- **Assumption 12 (event identity).** The packet attributes it to "Projective Gravity, Cubic Foundations v0.9". The paper states it as its own assumption, gives three facts of the model in its favor, and says the notes were not available.
- The long Aethic paper does not contain the cubic, "Law I", or the spotlight construction. Nothing in the paper is attributed to the long paper that is not in it.

## The open questions

| Question | Result | Status |
|---|---|---|
| Why one frequency? | Isotropy of the reference forces it (Theorem 20) | Settled in the model |
| Does a new rendering factor through the old events? | Only if the reference has not moved (Corollary 44) | Settled |
| Does the event reading factor through the Hilbert ray? | Not through the spin ray; yes through the joint ray with a partly coherent reference (Proposition 33(c)) | Settled |
| Why the logarithm in the selection rule? | It is a likelihood (Proposition 39) | Settled |
| Does scrubbing around a loop return the rendering? | Yes; a transported frame returns turned (Proposition 48) | Settled |
| Can one column have a mass? | No (Proposition 51) | Settled |
| Do the two coincidence conditions give the kernel? | They give its kinematic term; the energy term is not produced (Proposition 31) | Partly |
| Is the source's quotient the records' quotient? | No, if the source is bilinear: it sees at most the ray (Propositions 15 and 58) | Conditional |
| Does any direction reach the base geometry? | Under the standard coupling, only the spin density through its curl, so only at the edge of a node | Conditional |
| Field equations, particle mass versus gravitating mass, the coupled loop of cluster and geometry, time, boosts | Not treated | Open |

## Sources

- The author's manuscripts were read in his source files.
- Twelve references were confirmed from listings returned by a web search on December 19, 2026. I saw listings, abstracts or short excerpts, not the papers line by line.
- Twelve standard references were given from memory or from the packet and were not opened. The paper's declarations name both groups.

## For the author's verdict

1. **Who prepared the packet.** The files do not say. The paper says "another language model" and notes that the accompanying notes are from ChatGPT.
2. **The unread notes.** The bibliography lists "Projective Gravity: Cubic Foundations" under the author's name as unpublished working notes. Correct the entry if the authorship or title is different.
3. **Assumption 12.** Its wording and the three supporting facts are mine.
4. **The word "spacious".** The paper defines a direction as spacious when events differ along it. The definition is mine.
5. **"Scrubbing".** Defined in the paper as a change of the localization, after the scrubbing of a timeline in film editing.
6. **Remark 16.** It connects the sketch in the long paper (a point and a tangent direction at each node) to Proposition 15. It is labeled a reading, and it says the match is one of data types.
7. **Section 10.** The answer on direction and gravity is conditional on a source bilinear in the Dirac field. The paper keeps the general question open, as in the author's message.
8. **The declarations** say the author has not yet reviewed the draft.
