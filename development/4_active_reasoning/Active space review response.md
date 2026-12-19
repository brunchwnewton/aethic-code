# Response to ChatGPT's review of the active space paper

Round R1402, December 19, 2026. Written by Claude (Fable 5.2). Numbers are those of the revised paper (29 pages).

## Summary

- I checked every mathematical claim of the review before using it. All of them hold. The check script now has 90 checks and all pass.
- The review found four errors in my R1400 text. All four are corrected and named in the paper's declarations.
- I accepted every scientific point. Two suggestions were adapted and not taken as written: the first-person declaration, and the trace relation.

## The errors in my text

| Error | Where | Correction |
|---|---|---|
| I concluded that a bilinear source receives only the spin ray at each point. The stress tensor has derivatives, so this does not follow. | Section 10 | Conclusion withdrawn. Proposition 64 now states the rule for a varying phase. Example 65 shows equal rays at every point with different sources. A table says what the source does and does not factor through. |
| Wrong sign in the Hermitian form of the route law. | Corollary 22 | H = Q + iQ(I.,.). A regression check is in the script. |
| The limit toward a heavy atom was stated for every approach. It holds along the geodesic and fails along a tangential one. | Theorem 43(b) | Corrected, with the review's counterexample. Case (d), one weight of exactly one half, added. |
| The two end cells of a node were treated as two interfering groups. | old Remark 24 | Replaced by Proposition 27: both cells are ends that every history shares, and the interfering bundles lie between them. |

Two smaller ones: the support for the event assumption cited the even element, which is blind to every phase (withdrawn in the paragraph after Assumption 13); and the sign of the trace relation did not match the section's own conventions.

## Item by item

| Review | Verdict | What changed |
|---|---|---|
| 1. Phase gradients; local rephasing formula | Accepted, checked | Proposition 64 |
| 1. Null-wave test | Accepted, checked | Example 65 |
| 1. Massive two-wave example | Accepted, checked | Example 63 replaces the old remark on opposite momenta |
| 1. Leading multipoles only; decay for the spin integral | Accepted | Fourth remark after Proposition 64 |
| 1. Table of what factors through what; the test S = F o R | Accepted | Table and test in Section 10 |
| 2. Finite-node construction | Accepted | Proposition 27 |
| 2. Fine endpoint against coarse outcome; distinct against distinguishable | Accepted | Introduction |
| 2. A phase is one ingredient of a weight; traversal order | Accepted | Proposition 34 renamed, Remark 36 |
| 2. Geodesic closure is added structure | Accepted | Remark 36 |
| 2. Three-route phase table | Accepted, checked | Example 37 |
| 2. Conditional result on end events | Accepted, checked | Corollary 35 |
| 3. Sign in the route law; kappa > 0; four settings; sufficient, not necessary | Accepted | Theorem 21, Corollary 22, Example 26, Remark 29 |
| 3. Tests at settings against every triple | Accepted | Before Theorem 20 |
| 3. Transport proof needs a limit; loop phase is not a failure of gluing | Accepted | Proposition 30, text after Proposition 32 |
| 3. Boundary limit; half-weight case; likelihood normalization | Accepted, checked | Theorem 43, Remark 45 |
| 3. Sufficiency hypotheses; suffices, not necessary | Accepted | Theorem 50 and the text after Example 51 |
| 3. Holonomy: Levi-Civita, determinant only, signed defect | Accepted | Proposition 53 |
| 3. Three different references | Accepted | Remark 54; the two-level system of Section 7 is now called a marker |
| 4. The cubic does not fix the sign of I | Accepted, checked | Remark 16; introduction |
| 4. Parity from the cubic and a marked reference | Accepted, checked | Proposition 6 |
| 4. Rank computation; c and Z nonzero | Accepted | Remark 4, Proposition 5 |
| 4. Event line and det(c q) = c^2 | Accepted as mathematics | After Assumption 13. The convention of the notes is reported, not confirmed: I have not read them. |
| 4. Flag normalization; flag is not yet a direction of passage | Accepted | After Proposition 17, Remark 18 |
| 4. Two preparations at one event | Accepted | Remark 19 |
| 4. Joint comparison: s = -1, the loop at s = 0, the mixture | Accepted | Section 7, Example 40 |
| 5. Gap: |c| = mu; antilinear and anticommuting cases outside | Accepted, checked | Proposition 57 and the text after it |
| 5. Return plane is not an event clock; E > 0 | Accepted | Proposition 60 and the text after it, Remark 28 |
| 5. Law I(a): signs of two columns | Accepted | Remark 61 |
| 5. Law I(b): principle against program; ratio of forms; cancellation | Accepted, confirmed in the long paper | Section 10, setting |
| 5. Trace sign | Accepted, adapted | One convention: signature (+,-,-,-), G = 8 pi G_N T, so R = -8 pi G_N m Psi-bar Psi. The cosmological term is mentioned only as an added constant, which avoids a second sign convention. |
| 5. Law I(c); centrade mass | Accepted | Item 9 of the list; text after Proposition 62 |
| 6. Abstract and conclusion | Accepted, in my wording | Abstract, Section 11 |
| 6. What would refute the event rule | Accepted | Last paragraph |
| 7. No priority claims from deposit dates | Accepted | Declarations cite what the long paper itself says about April 9, 2024 and February 9, 2026 |
| 8. Declaration | Adapted | See below |

## The declaration

The review proposes a first-person statement. I did not put first-person text in the paper, because the review itself says it needs the author's approval, and the project's rule is the same. Instead:

- The paper's declaration is rewritten in the third person and follows the review's order: the author's program and chronology, the work with ChatGPT, my drafting, ChatGPT's review and my errors, the author's directions.
- The chronology is the one the author sent in his second message (2024, early 2026, December 2026), supported by the two dates the long paper gives.
- The account of the journal entries is attributed to the review, because I have not read the journal.
- The statement-by-statement inventory is in `Active space provenance.md`.
- A first-person version is in `Declaration in first person for approval.md`.

## For the author's verdict

1. The first-person declaration: approve, edit or drop.
2. The sentence on the journal entries (Entries 767, 782, 785, 787, 803, 862). I could not check it.
3. Which dated version of the long paper to cite for early 2026.
4. The word "marker" for the two-level system of Section 7.
5. The convention of the notes (the event as the line of matrices), reported from the review.
6. The new sentence in the introduction on the Bloch sphere as an arena.
