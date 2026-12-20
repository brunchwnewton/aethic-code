# Active space, R1408: what was taken from each review

The sixth version is done: 58 pages, every change tagged, every new mathematical statement checked (20 checks, all pass). The main fix is the one both reviews pointed at hardest. The paper used to say that counts of events cannot move the reference, and that was too strong. Counts of events can favour a displaced reference, but they can't tell which way it moved (Example 63). The paper is still one paper, but the introduction now separates the main line (Sections 2 to 8) from the applications and tests (Sections 9 to 12 and Appendix D).

## Taken from ChatGPT's review

- **The selection statement.** The overstatement after Proposition 62 is replaced. The new Example 63 uses ChatGPT's three events (e1, e2, (e1+e2)/sqrt2), with coefficients 8, -2, 3 and L(t e1) - L(0) = 3t^2. I added a short proof that the maximum lies away from the centre, and I found it numerically: it is at plus or minus 0.891 (e1+e2)/sqrt2, toward the two lifts of the third event. The abstract, the results map, the conclusion and one open question say the same thing now.
- **Proposition 64 retitled:** "The selected line alone fixes no invariant Lorentzian four-plane for B."
- **Remark 15(a).** The two representatives are now "of determinant one", not just "normalized", because a Hermitian norm would leave a whole circle of them.
- **The two roles of the block** (Remark 69). A positive readout needs a timelike block. The Weyl equation uses a null block, where the form vanishes on its own solutions.
- **After Proposition 82.** The claim is kept at the level actually shown: a response source isn't bound by Proposition 81's limit, and the text now says what an actual theorem would need.
- **Analytic proofs.**
  - Proposition 93: the Cayley identity replaces "verified numerically".
  - Proposition 96: an analytic flat limit using the gnomonic chart. The old numerical comparison is kept.
  - In Proposition 96 the norm of the covector is now E instead of c.
- **The lowest mode.**
  - The basis change was wrong: it should be l = (upper - lower)/sqrt2 and r = (upper + lower)/sqrt2. The other assignment flips the spatial gamma matrices.
  - The momentum density points along the spin for k > 0 and against it for k < 0.
- **Section 12.**
  - New notation: M_src for the mass of the source, m_g = G_N M_src/c^2 for its length, m for the Dirac coupling.
  - A paragraph on where the metric comes from, with the radial function of the rotating, charged member. Its neutral limit is the paper's f, and its large-l limit is the Kerr-Newman polynomial (both checked; Newman et al. 1965 cited).
  - The qualification after Proposition 103: the box-R term is also first order, with ell^4 box R = mu(58/x - 132x), and its coefficient depends on the scheme.
- **Appendix D.** At s = 0 the values m = +1 and -1 tie, giving four lowest modes. The metric term is now typeset as ds^2/[4(1-s^2)].
- **The open questions** now have their own section (13), after the tests of Section 12.
- **The disclosure** now says that a check by one model of another's work is not a substitute for your review of the proofs.

## Taken from Claude's review

- **Proposition 68(d)** has an exact proof. Proposition 31 holds only in the refinement limit, so the proof now uses the trace formula of Proposition 33 and the Van Oosterom-Strackee solid-angle formula (now cited). The statement is precise as well: the phase is Omega/2, positive when n1.(n2 x n3) > 0.
- **"Lane"** is defined right after Proposition 14, before its first use.
- **The gap in the route to superposition** (open question 14). The light-ray phase uses two spheres, the column and the row of the complexified model. The real odd part holds only one column, so the route has to be stated on the complexified model.
- **The abstract** is shorter, with no list of results, and the light-ray sentence now has the time winding and the energy factor.
- **The main line is walled off** from the applications and tests, rather than split into two papers.
- **Two new open questions:**
  - Does a rotating body split the torsion scalars of the two lanes?
  - Is the doubled leaf of your notes (section 8e: eight dimensions, signature (4,4), two Lorentzian rows) the curved carrier of the datum that Proposition 64 shows one reference can't supply?

## Where the reviews disagreed: circular orbits

ChatGPT wanted a short corollary on orbits. Claude advised leaving rotation curves out, because the limit invites a dark-matter reading that the paper can't back. I entered Corollary 101 in the middle ground:
- the orbit formula V^2 = mu(1/x + 2x)/(1 - 2mu(1/x - 2x));
- the identity ell^2 R = 6 - 4V^2 at the quarter turn, the most interesting part;
- the limit 3mu/(1+2mu).

The text after it says plainly that the limit is not a prediction. Evenness doesn't fix it, and an even profile with the same pole gives zero. By ChatGPT's account, the value 3mu was also one of the conditions used to choose the profile. The paper discusses no observed rotation curves, no dark matter and no Tully-Fisher scaling. If you'd rather keep only the quarter-turn identity, that is a two-line cut.

## Not taken, and why

- **Splitting into two papers now.** The wall in the introduction does most of the work, and a split is still open to you.
- **The dark-matter motivation and the scaling l proportional to sqrt(M_b)** (ChatGPT). These were left out for the reason above.
- **ChatGPT's curvature-rank result on the doubled metric** (ranks 12 and 27, the radial-charge plane). It is in a companion note that I read but haven't verified, and its exact-arithmetic script wasn't run. It is the kind of result that should be checked before it goes anywhere. It also bears on the new doubled-leaf question: the note says the parallel transport of those metrics keeps no four-plane splitting. If that holds, the missing plane would have to come from some other rule of comparison, and the question now asks for that rule.
- **Claude's points that rest on the archive** (sections XLIII.11 and XLIII.24, the SPARC record, the family of Mars 2001). The archive wasn't supplied, so none of them is cited. ChatGPT's account of the profile rests on project chapters I couldn't read either, and the paper says so.
- **Moving all mentions of "the review" out of the body into the disclosure** (ChatGPT). That would touch the whole paper and its attributions, so I left it for you to decide.
- **Removing the tags from the working source** (Claude). Your rule keeps them. Instead there is active_space_clean.tex, with every comment line removed. It compiles to exactly the same text, so it is the copy to submit or post.

## Found, not asked for

- A sentence before Proposition 14 still said the notes "were not available". They have been read since, so the sentence is removed.
- In Section 12 the letter c stood for cos(chi) as well as the speed of light. It is now written out.
- Three older tags in the declarations had been pushed below later paragraphs by the R1405 and R1407 insertions. They are back beside the lines they describe. This makes no visible change.

## Things that still need you

- The radial function and the account of how the profile was chosen come from ChatGPT's reading of chapters I don't have. Please check them against Mass-Descent and Foundations-P1.
- Before submission, the relevant sections of the notes should be deposited somewhere a reader can reach them (both reviews ask for this).
- The rotating-lane question can be computed once the full rotating metric is supplied.

## Checks

check_r1408.py runs 20 checks in about 2 seconds, all passing:
- the folded-likelihood example, including the boundary behaviour and where the maximum lies;
- the orbit formula two ways, the quarter turn, the limit and the counter-profile;
- the curvature and its Laplacian;
- the Cayley identity and the basis change;
- the radial function's two limits;
- the null block;
- the triangle phase against Girard's area on 200 random triangles;
- the gnomonic flat limit, with errors falling as 1/l^2;
- Appendix D;
- the flux of the lowest mode.

The one failure on the way, a symbolic simplification, was fixed by evaluating numerically.

Files: active_space.tex (tagged), active_space.pdf, active_space_clean.tex, R1408 check scripts.zip.
