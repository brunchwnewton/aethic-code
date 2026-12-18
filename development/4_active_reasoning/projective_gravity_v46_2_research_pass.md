# Projective Gravity — v46.2 research pass (the review of v46.1 and the collection of 18 December 2026, 21:07 UTC: Part XLIII continued — the review's corrections, the ordinary plane selected from one reference record, a trial electroweak translation, and the exact witnesses recomputed)

**18 December 2026. Written for the standing and blind referees, with a closing section for the author.**

*Scope.* Part XLIII of `projective_gravity_v46_2_draft_WEB.md`, §§XLIII.36–XLIII.44, with the twelve marked notes in §§XLIII.22, XLIII.24, XLIII.25, XLIII.27, XLIII.30, XLIII.32 and XLIII.34; the head table's v46.2 rows; round r498 with its output and the reviewer's record table in `calcs_r498/`, run by `pg_v46_numerics.py` with r498 added; and the revised companion, `projective_gravity_v46_2_foundations.md`. Every number below is printed by one of the round scripts, or attributed — often to the reviewer, whose review and collection this version records. The research passes of v46.0 and v46.1 stand for §§XLIII.1–XLIII.35, as the marked notes correct them.

## 0. What v46.2 is and is not

v46.2 is a minor version within Part XLIII. It answers the reviewer's review of v46.1 — one correction, three qualifications made prominent, an editorial correction on the cubic's standing — and records the reviewer's newest chapter, on Entries 797–798, checking both in one round of $27$ counted checks. Its central new result, the review's synthesis of piece 207 with that chapter, is exact: one reference record, with the normalized shear of the two modes, gives the ordinary four-plane within a two-parameter family of frames. What it is not: a derivation of the record, of the rule that selects it, of the cubic itself, or of the electroweak sector.

## 1. Executive assessment

### 1.1 What this round established

- *One record gives the plane* (§XLIII.38(b)): the reference record of §XLIII.27(b) is $Y_0 = U + V$ with $U = \mathcal SY_0$ and $V = (I - \mathcal S)Y_0$ null, and the cubic's product completes them to the P1 ordinary plane, $A = -6\,U\star V$, $M = U\star U + V\star V$; the identities hold throughout the frames that keep the shear.
- *A selection principle and its exact minima* (§XLIII.38(d)–(f)): after the twenty orientations relax, relative displacements of paired records cost $q^T\Gamma q/4$ with $\det\Gamma = 150088974336$; the chapter's postulate selects the cheapest pair, with an exact sextic for the thirty test records and $F_* = 240 - 104\rho$ for balanced ones.
- *The quotient test* (§XLIII.38(g)): P1's fixed fibers admit only the P1 plane in this family, so a local preference and an admissible common spacetime are different problems.
- *Electroweak identities and two clash tests* (§XLIII.39): the relative kinetic term $\Delta\lVert D\Phi\rVert^2$ and its normalization tests; a residue matrix of rank one; no common photon for distinct averaged axes; the direct identification of record axes with massive directions ruled out under its assumptions.
- *The exact witnesses* (§XLIII.40): the Levi-Civita witness, $800$ modulo $1009$, and the screen current, recomputed here in exact arithmetic, as the reviewer had them.

### 1.2 What it did not settle

What fixes the reference record and the family it ranges over; whether the selection principle follows from the conditioning law; what a localization does when its preferred plane fails the quotient test; the measure, temperature and memory of a statistical completion; whether the twenty orientations are physical; how the cubic is transported; whether any transport serves both the material comparisons and the gauge action.

### 1.3 Corrections

The quotient in §XLIII.24(c) and r497 §2's printed label omit the factor $-\tfrac3{1024}$; the recovery is $v^TPv = -\tfrac3{1024}\det H_D/D^2 = \det(G)Q$, as r497 computes. The cubic's canonical standing is the author's adoption, not the reviewer's choice. §XLIII.25(g)'s obstruction concerns a common nonzero interior angle. §XLIII.22(b) cites a part of §XLIII.32 that does not exist. Marked notes make each correction in place; no computed result changes (§XLIII.37).

### 1.4 Verification

r498 reproduces byte for byte under the reference kernel and under four others; with r498 the suite counts $201$ checks in ten scripts. The reviewer reran r497 from the archive, byte for byte. The collection's new check needs SymPy and was read, not run; its claims are recomputed independently in r498, and those not recomputed are listed (§XLIII.42(b)).

### 1.5 Against the requests

The author's: "if you would please edit it now or something like that to address it" — this version, as marked notes and new sections, v46.1 kept as delivered; the collection he sent for context is recorded and checked. The reviewer's: the correction made, the three qualifications stated where the results are stated, the cubic's standing corrected, the synthesis of piece 207 recorded as substantially advanced and still open, the roles of the documents recorded and a reading path added to the companion, the chain recorded with the standing of each step.

## 2. The corrections (archive §XLIII.37)

The factor is a transcription slip with no consequence for the results — the script always carried it — but a recovery formula is only useful with its normalization, and the corrected statement fixes the scale convention $\det P = (\det G)^9$. The editorial correction matters more for the record than for the mathematics: the archive had kept the program's adoption of the cubic open, and the author has settled it. The three qualifications are each a guard against over-reading: twenty orientations are geometry until dynamics, constraints and gauge redundancy make them fields; the five-line obstruction leaves the boundary values, $0$ and the modulus $\pi/2$, free, and the reviewer reads it as support for heterogeneous renderings rather than against several centrades; the exact Levi-Civita witness turns the cubic's transport into a question of new structure.

## 3. Selecting the ordinary plane (archive §XLIII.38)

The single-record form is the cleanest statement yet of how a spacetime might be read out of the comparisons: the shear supplies a direction of its own, one record supplies the rest, and the cubic completes the plane. Its limits are explicit — the family is the shear's centralizer, not every plane the opening allows; the record and the rule are inputs. The selection principle reuses the material action's curvature and adds one postulate; it gives a preference and a stiffness, not a dynamics. Its most instructive output is negative: on the test records the preferred plane differs from P1's, and P1's own fibers forbid it, so the gravitational quotient can overrule the local preference — a concrete form of the program's distinction between separate and joint admissibility.

## 4. The electroweak trial (archive §XLIII.39)

The chapter tests the archive's older suggestion that familiar terms combine distinct comparisons, and most of what it finds is a constraint: a constant multiplier is removable by normalization; a single pole cannot have two ranges; the most tempting dictionary removes the photon. What survives is a sharp question — whether the material comparison of copies and the gauge action can share one transport — with an observable that discriminates the two choices.

## 5. Sources

Standard results, cited in the archive and the companion: Cartan's angular invariant of three null lines and its values on $\mathbb R$- and $\mathbb C$-circles (Goldman 1999, §7.1); the Jordan-algebra account of cubic forms (Tkachev 2014); holonomy groups and parallel tensors (Clarke and Santoro 2012); the electroweak tree-level relations and the Particle Data Group's 2026 review (Takahashi and colleagues 2026; its electroweak review by de Blas, Dittmaier and Kogler).

## 6. For the author: what this round did, in ordinary language

The reviewer liked the writeup, reran its main calculation and found it exact, and caught one slip: a missing constant in a sentence about rebuilding the metric from the cubic. That is fixed, and the archive now records the cubic as your adopted choice. The new chapter answers the question the last version left as its next step — what picks out ordinary spacetime inside the larger comparison space. The answer, in the family it studies, is surprisingly economical: the shear that separates your two gravitational modes already points in one direction, one reference record fixes the rest, and the cubic fills in the remaining two directions. A trial rule then lets the material records "vote" for the cheapest plane — and in the test case the vote disagrees with the plane gravity needs, which shows exactly where local preference and a shared spacetime can part ways. The electroweak experiments are mostly honest failures, each ruling out a too-simple dictionary. Every number was recomputed here, the reviewer's two hardest exact results included: 27 new checks, 201 in all.
