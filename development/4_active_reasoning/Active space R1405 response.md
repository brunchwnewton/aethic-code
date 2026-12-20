# Active space, R1405: what was added, what was left out, and what needs your judgment

The paper grew from 35 to 52 pages. Every addition was recomputed first (79 numerical checks, 25 symbolic checks and a curvature computation, all passing; the R1403 script still passes). Each added or changed passage has a `% R1405` tag. The license block of the other extraction papers (CC BY-NC-SA 4.0) is now at the end.

## Added
- **Remark 15, after the two framings:** Law I(a–c) named and stated, from your notes §8f and the handoff §2.1. It says plainly that the clauses are adopted rules and that the paper derives none of them.
- **Section 11, the two framings as lanes:**
  - the Berry connection as a lane component;
  - curvature as the torsion scalar of either lane;
  - the curvature density as a volume of the phase connection;
  - the Schrödinger kinetic term;
  - descent and vacuum energies;
  - the Dirac operator of the events and its exact return phase;
  - the stress of a lowest mode;
  - the exact two-polarization solution;
  - the two real forms of the block;
  - a time for the turn of the lift;
  - light rays as null twistors.
- **Section 12, a central body in the neutral P1 exterior:**
  - the deformed lanes;
  - the correction to the phase curvature;
  - the radial Dirac operator and the forced second component;
  - the mass function and its densities;
  - Hellmann–Feynman;
  - the Euler density.
- **Section 7:** record projectors (with z against iz) and the one-sphere test.
- **Section 8:**
  - events cannot supply the likelihood;
  - the selected line gives no Lorentzian plane;
  - the loss of a common phase.
- **Section 9:**
  - poles and residues of the column form;
  - the two factors of the complexified block and the mass bilinear.
- **Section 10:**
  - the source as a response, with the reduced state from ChatGPT's note;
  - the probe identity;
  - a map that keeps the pairing and changes the cubic;
  - four new open questions.
- **Appendix A:** the curvature of the relative connection.
- **New Appendix D:** the trial energy, with held and mobile settings.
- **The handoff's two repairs:** the marker-only settings in Proposition 41 and the log-likelihood differential after Proposition 51.
- **Abstract, results list, conclusion and declarations:** updated. The Sources line now says your notes were supplied and read in part. The bibliography entry for the notes has the document's title. Six standard references were added; I did not open them, and the declarations say so.

## Found while checking (Claude's, flagged as such in the tags)
- For every sample, the event-only likelihood is even under ζ ↦ −ζ. So an estimate made from events alone is either the starting reference or not unique.
- On S³, exp(−iπℓD) = i·A, where A is the antipode. This explains the return phase iδ on the events.
- For the massless column, the vacuum energy on the events is exactly half (17/1920 per ℓ against 17/960), for both spin structures. The conformal scalar does not halve.
- ψᵀεη is invariant under the tied Lorentzian group. Under independent lanes it is invariant only on their diagonal, and no column–row bilinear is invariant under both lanes.
- In U(2) the central phase is timelike and the Hopf turn is spacelike, and both produce the same turn of the lift. Their difference is null. So reading R's clock as conformal time is a choice of how to extend the lift, not something the lift forces.
- For P1's lapse, the Euler density gives the trace anomaly at first order (−24μ cos2χ/sin χ). The Weyl term enters only at second order.

## Needs your judgment
1. **Your notes, §8i.** They read that a trace arises under deformation only through Weyl curvature. That holds at unit lapse, but not for P1 (Proposition 97). The paper states the qualification; your notes are untouched.
2. **The Claude note you passed on overstates three things.** The paper keeps the strength your notes give:
   - "a structural reason" for Assumption 1: your notes call it an equivalence of two principles, not yet a reason;
   - "on spinors, Jost's strong reflection": your notes call the block sign a geometric counterpart, and say CPT needs field-theory hypotheses;
   - "the vacuum stress does not halve": this fails for spin ½, and the note's citation should be §8i, not §19.4.
3. **Title of the notes in the bibliography.** It is now "Projective Gravity: The Cubic Foundation", working notes, new series, version 0.9. Please confirm.
4. **Not added, and why.** These are left for a companion projective-gravity paper, as the handoff itself suggests:
   - the calibration j(x);
   - the reality fit;
   - Machian best matching;
   - the full charged and rotating P1 tensor (its source chapter was not supplied);
   - the stress readout with comparison coefficients;
   - the Law I audit table;
   - Z(u,n) and AdS₃;
   - the segment cubic D_λ;
   - flavor and Koide;
   - polarization and the screen;
   - the charge primitive and the weak angle (not checkable here).
   
   They all check where they can be checked (supplement). I can add any of them.
5. **Not added: the two research hypotheses from ChatGPT's notes.** These are "the lanes as underlying comparison structures" and the "Matter inhabits… gravity inhabits…" formulation. They are proposals, not results, so I left them out rather than put new positions in your name.

## Files
- `active_space.tex` and `active_space.pdf`.
- `supplement/`: the four check scripts with their outputs.
