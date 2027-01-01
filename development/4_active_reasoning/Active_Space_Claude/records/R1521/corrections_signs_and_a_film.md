# R1521: two statements of R1520 corrected, what holds a reference with and without signs, the ratio two, the sign of an exchange, and the light mass as a film

**Corrected in R1522** (records/R1522/a_current_a_record_and_what_the_kernel_leaves_open.md): variances in place of spreads (Section 3.3), what the ratio two needs of the electron and its ratio of spin to mass on the events (Section 4), the sign of an exchange, which the model has in two places and not in three (Section 5), and the scope of the share of the hidden hand (Section 6). Each place is marked. The paragraph of Paper II on a world closed on two quanta, which this record did not discuss, was wrong about the current, and is corrected there too.

Claude Fable 5.2, January 1, 2027.

## What came in

- ChatGPT's review of R1520, "What a filled shell tells a reference, and what gravity can still distinguish", with a kit of five scripts. Read: Sections 1 to 12 with the suggested texts. The three appendices were not read in detail, and nothing rests on them here. Its scripts were not run. Every formula used below was computed anew in `code/r520_round1521.py` (24 of 24 checks).
- The other Claude's note 16 with its own script (56 of 56 by its count). The note was read in full, and the script was not run.
- Three questions of Ajax of January 1, 2027. On the ratio two: "how rich of a possible abstraction-type-explanation we can draw out of the framework now for 'explaining' the interplay between the g factor of a Kerr-Newman black hole and an electron, but like in terms of centrade and rotrate structure and all as opposed to the naive 'what if an electron is a naked singularity' classical paradigm debacle". On the neutrino: "the nature of the joint conditioning of neutrino chargelessness giving the small masses thing, almost as a kind of heterogeneous rendering space residue film". On statistics: "how close are we to like a first principles explanation of Dirac-Fermion statistics out of active space, specifically in contrast with the Boson case where you can have multiple particles in the same state? But like, at the ontological root of the grassmannian thingy".

## 1. Two statements of R1520 that said too much

Both were found by ChatGPT, and both were mine.

**"Law I holds up to the square of the share of a quantum."** Printed in the network paper ("The block") and in the README. With the rest spread evenly the cost along the way to the quantum is $F(\rho)=-2w\rho+2(1-w)\ln\cosh\rho$. Its slope at the old reference is $-2w$, so the old leaf is out of balance at first order, and the action there has the slope $\frac23M\cdot(-2w)=-\frac43m$. The reference moves at first order, by $\rho=w+w^2+\dots$ What is of second order is the least value alone, $-w^2$, so the least action changes by $\frac23m^2/M$. A spring under a weak load does the same: it yields in proportion to the load, and its energy by the square. The record of R1520 had also said that to first order a quantum is a test body on the leaf of the background and that the move of the reference is of second order. That was wrong in the same way. Now printed: "The reference itself moves by the share, so the old leaf is out of balance at first order."

**"Electrons blend to bodies."** Printed in the network paper ("Electrons") and in Paper II (end of Section 6), and in the note to the other Claude as a sentence for the site. What Proposition 2(e) shows is narrower. Between two references a closed shell has the kernel of one body whose weight is its energy. That is a statement about comparisons of references. A count of pairs still tells the parts (Proposition 2(d)). And exclusion takes no wave away: each electron has its wave, electrons interfere, and pairs can share a phase. What an electron field lacks is an amplitude of its own (Section 5). Now printed: "a reference reads a closed shell of them as one body whose weight is its energy", and "by (d) a count of pairs tells its parts".

## 2. Smaller corrections

- **Proposition 2(e), the weights.** $2s+1$ holds for one quantum with its spin along the phase circles, and $3n$ for $n$ such photons. Now said.
- **One kernel for two things.** The first shell, two electrons with the energy 3 and no spin, and one photon with its spin along the circles, energy 2, both have the kernel $K_3$. Found by ChatGPT, now in 2(e). It shows that a kernel between references does not fix what the state is made of.
- **Proposition 2(d), which pairs.** The shortfall $x_n$ is for bodies of equal strength $|p_i|$. ChatGPT finds $67/378$ in place of $5/28$ for eight if each wave is weighted by its energy. That number was not computed here, so only "bodies of equal strength" was added.
- **Squared norm.** In the record of R1520, $1-(1-t^2)^2$ for two electrons about separate lines is the squared norm of the determinant. Corrected there.
- **The second column.** README and record of R1520 said that the second column "holds the momentum and nothing besides". Both columns depend on the spinor: $l=A\xi$, $r=A^{-1}\xi$. What the momentum fixes is their relation, $r=mP^{-1}l$. Now: "the second column is fixed by the first and the momentum".
- **Event paper, Proposition 11(c).** The hypothesis is now that each entry is reported by its null line with the chance $s$ and by its event otherwise, and the statement is about the mean of $\ln p$. A list in which one entry alone keeps its sign is not covered (ChatGPT's example: the sign kept at $+e_1$ only gives a slope $\frac23$ at a balanced list).
- **Event paper, after Proposition 11.** The clause "also with the two lifts added as amplitudes" now has its condition, "once the chances add up to one". Found by the other Claude (Section 7).
- **Records paper.** "$n$ records against $m$ fix it with the weight $4nm/(n+m)$" now says "in $\ln p$". Found by the other Claude: in the cost it is half.

## 3. The network paper: what is new

All of this section is ChatGPT's in substance. Each item was derived or computed again here.

**3.1 The limit of the shortfall, in closed form.** In flat space two waves of one helicity with the momenta $\mathbf p,\mathbf q$ exchange with the factor $\frac12(1+\cos\vartheta)$ of their spinors. The exchange integral of a filled ball of momenta is $\int\!\!\int d^3p\,d^3q\,\frac{f}{|\mathbf p-\mathbf q|^2}$. With $q=ps$ the two integrals over the angle are $L/(2p^2s)$ for $f=1$ and $-1/(p^2s)+(1+s^2)L/(4p^2s^2)$ for $f=\cos\vartheta$, with $L=\ln\frac{(1+s)^2}{(1-s)^2}$. So the share kept is
$$\frac{I_0+I_1}{2I_0}=\frac{1+\ln4}3,\qquad I_0=\tfrac12,\quad I_1=\frac{4\ln2-1}6 .$$
One helicity has one state for each momentum where slow electrons have two, which gives a further $2^{1/3}$ at one number. Hence
$$x_n\,n^{2/3}\to\frac9{16}\Bigl(\frac32\Bigr)^{1/3}2^{1/3}\,\frac{1+\ln4}3=\frac{3^{4/3}(1+2\ln2)}{16}=0.6453060\dots$$
The shells up to $D=1200$ extrapolate to $0.6453061$. The value $0.6453$ of R1520 was numerical. The factor $\frac13(1+\ln4)$ is not new: it is the limit for fast electrons of the known Coulomb exchange of the relativistic electron gas (MacDonald and Vosko 1979; Paquier and Toulouse 2018, their equation for the ultra-relativistic limit). The script evaluates that known function at both ends and finds $0.795431$ and $1$. So the limit in 2(d) is known physics on a closed leaf, and what is new in (d) are the exact values for small shells of spinors.

**3.2 The block as a ratio of two stiffnesses.** At the selected reference the second derivatives of the cost are $2(1-2w)/(1-w)$ along the way to the quantum, $2/(1-w)$ along its quarter turn, and 2 and 2 across. They add up to 8, twice 4 for each complex line (Paper I, proof of Theorem 43). Their ratio along the complex line of the way is $1-2w$, the block. Checked by finite differences in $\mathbb C^{2,1}$.

**3.3 For counted weights the block is a ratio of variances.** (Corrected in R1522: this had said spreads. For spreads it is the square root.) Weigh the references by the node and the background of Proposition 3(c), $(1-|\zeta|^2)^{B+k-3}|1-\zeta_1|^{-2k}$ in the ball. The mean of $\zeta_1$ is $k/B$, and the variance of its imaginary part over that of its real part is $(B+1-k)/(B+1+k)$, which is $1-2w$ for large weights with $w=k/(B+k)$. Checked by quadrature for three pairs of weights.

**3.4 A node at a finite distance.** Let the node be a reference $S$ at the distance $R$ from $T_0$ in place of a null line. The cost on the geodesic is $2w\ln\cosh(R-\rho)+2(1-w)\ln\cosh\rho$, stationary where $w\tanh(R-\rho)=(1-w)\tanh\rho$, that is $\sinh(R-2\rho)=(1-2w)\sinh R$. The ratio of the two stiffnesses is $\sqrt{1-4w(1-w)\tanh^2R}$. At one half the selected reference is the midpoint and the ratio is $1/\cosh R$. Nothing is singular. For $R\to\infty$ this is $e^{-2\rho}=1-2w$ and $1-2w$. So the horizon at one half belongs to a sharp line.

**3.5 With and without the signs of the lifts.** Let a report have the share $w$ and the rest be even about $T_0$. A null line has the cost $-2\rho$ along its geodesic. An event of $T_0$, the two lifts $\pm\hat z$ taken together, has $-\frac12\ln\cosh4\rho$, which is even in $\rho$ and begins with $-4\rho^2$. An even background of null lines has $2\ln\cosh\rho$, and one of events has $-\ln(1-v)-h(v)$ with $v=\tanh^2\rho$, $h(v)=\int_0^1g(tv)\,dt$ and $g(y)=\ln\frac{1+y+\sqrt{1+6y+y^2}}2$, which begins with $\frac{11}6\rho^4$. So the selected reference moves by

| background | report | move for a small share |
|---|---|---|
| null lines | null line | $-\frac12\ln(1-2w)=w+\dots$ |
| events | null line | $(3w/11)^{1/3}$ |
| events | event | $(12w/11)^{1/2}$, to either side |
| null lines | event | none up to $w=\frac15$ |

At $w=0.01$: 0.010101, 0.144252, 0.104451 and 0. The last line is $(1-w)\rho^2-4w\rho^2$ at the lowest order. Now in the network paper at the end of "The block", with a reference to the event paper. ChatGPT proposed a short proposition in the event paper. That paper has no line free, and its theorem would have had to be reworded to make room, so the statement stands in the network paper, where the setting of Proposition 3(a) is the first line of the table.

**3.6 Not printed, kept here.** One record of all places of a closed shell finds the sum of the $n$ unit vectors with the mean square $\frac12(D+1)(D+4)$: 2, 5, 9, 14, 20, 27 for $D=0$ to 5, against $n$ for independent places (computed here from the pair density). The mean of $\tanh^2\rho$ over the references of a body of the weight $W$ is $2/W$. With the same $W$ closing the leaf that is $\frac{16}{3\pi}$ Planck areas over $\ell^2$ whatever $W$. ChatGPT itself advises to keep the last in a record until it is clear what it measures, and so it is.

## 4. The ratio two of a hole and of an electron

What Paper II had (Proposition 22 and the text after it): a body is one line, its centrade, with mass and charge as two components of one vector, $W_1=Mn+Q\hat e$. Spin is a tilt of that one vector, $W_2=ia\,W_1$. One tilt cannot turn the mass without the charge, so the moment is to the charge as the spin is to the mass, and that is $g=2$. For the hole the unit $i$ is the one that $SU(2,1)$ respects, and for the electron it is the product of the three maps of the cubic at the reference in which the electron is read.

Added in R1521:

- The identity holds for a line of either sign, so it asks for no horizon. The electron need not be a hole without a horizon for the ratio to be the same.
- In both cases nothing besides one line takes part. The field of the hole is one line at each place (Proposition 22(b)). For the electron the second column is fixed by the first and the momentum, so a field that acts on the momentum acts on the spin with the same charge, which is part (c). (Corrected in R1522: the free relation of the two columns does not give the ratio. What (c) uses is that the field reaches the electron through its momentum alone, and that is put in. A term that joined the field to the spin directly would change the ratio.)
- So $g-2$ measures what else takes part. For the electron that is its own radiation field.
- The spin goes with the charge in every reading: $a/M=\hbar c/2G_Nm^2=(Q/M)^2/2\alpha$. Read with the constant of gravity of our leaf it is $N/\pi\kappa=2.9\times10^{44}$ (computed: $2.854\times10^{44}$, and $Q/M=2.041\times10^{21}$). In the world closed on two quanta it is $16/9\pi=0.57$ on the lifts and twice that on the events. The large numbers are mixed ones: the electron's own quantities over a constant that belongs to our leaf. In its own renderings the electron is neither overcharged nor spinning too fast. (Corrected in R1522: on the events the ratio of spin to mass is $32/9\pi=1.13$, above one, so the last three words hold on the lifts only. And a world closed on a pair is no field of Kerr and Newman around a body.)

Not explained, as before: the size $\hbar/2$ of the spin, the size of the charge, and $g-2$ itself.

## 5. The sign of an exchange

How near is the model to Fermi's statistics? The statistics are put in. Three things in the model have the right sign, and none of them is a derivation. (Corrected in R1522: two have the sign. The third, the cubic of Section 5.3, has the form of an exclusion and no sign.)

**5.1 A full turn of the reference's own phase.** The waves of spin $s$ on the leaf have the energies $n+s+1$ in units of $\hbar c/\ell$ (for $s=\frac12$ Paper II, Proposition 7, where $e^{-2\pi i\ell D}=-1$ on every wave). Time is the phase of the reference's own component (Paper I, after Theorem 29). A full turn of that phase returns the reference and multiplies every wave of spin $s$ by $e^{-2\pi i(n+s+1)}=(-1)^{2s}$. So states with an even and with an odd number of electrons differ by a sign that no reference can read, and a sum of the two has no phase. This is the rule of Wick, Wightman and Wigner (1952) for states of whole and of half spin. Its consequence here: the electron field has no amplitude of its own, where light can be a wave with a phase. Each electron has its wave, and pairs can share a phase. This does not need exclusion. (R1522: the energies $n+s+1$ are those of massless waves. A spinor with $m\ell=\sqrt7/2$ has $\ell E=2$ and returns with the sign $+1$.)

**5.2 Two equal quanta at rest together.** The lowest waves of one helicity of spin $s$ are the $2s+1$ states of one spin $s$ under the turns of the leaf. Two quanta in them have the spins $0,1,\dots,2s$, each once. Exactly one state has none, the one that no turn changes. In spinors it is $\varepsilon(\xi,\eta)^{2s}$, and an exchange multiplies it by $(-1)^{2s}$. Checked for $s=\frac12$ to $\frac52$. A closed leaf has no spin in all (Paper II, Proposition 24(a), from Einstein's equations). If that is asked of the state and not only of its mean, two equal quanta of spin one half can share the lowest waves only in the antisymmetric state, and two of spin one only in a symmetric one. Where this falls short: the condition is the full group of turns of the leaf, which the model's own turns about a reference do not contain, and the mean alone does not force it. And it says nothing of other states.

**5.3 The cubic is a determinant.** For three weighted lines $X=\sum_iw_i\,v_iv_i^\dagger J/\langle v_i,v_i\rangle$ the cubic is $\det X=w_1w_2w_3\,\det G/\prod_i\langle v_i,v_i\rangle$ with the Gram matrix $G_{ij}=\langle v_i,v_j\rangle$. A Gram determinant is the squared norm of the antisymmetric product of the three vectors, the form that three quanta in three states have if no two share one. It vanishes when two of the lines are one, where a symmetric product would not. (Corrected in R1522: an exchange of two lines leaves it as it is, so it is no sign. For lines that are not null the sum $X$ has a trace, and its determinant is then not the cubic of the model: $\det(3P)=0$ and $\det(3P-1)=2$ for a projector $P$. For null lines, whose dyads have no trace, it is.) For three null lines only the ring $2\,\mathrm{Re}(g_{12}g_{23}g_{31})$ is left. Checked with random lines. So the one invariant of three lines that the model has is of the kind of Fermi's rule. This is a fact about its form. It is not a statistics of quanta: the three entries of the cubic are lines of any kind, in Paper I two perturbations and the frame that weighs them, and nothing says that they are three quanta of one kind.

**5.4 One column paired with itself.** The pairing $\varepsilon$ of one column with itself vanishes for commuting components (Paper I, Appendix C), so a mass of one column by itself needs components that do not commute. (Corrected in R1522: this had said that they must anticommute, which is one way and not the only one.) The mass $M$ of the neutrino's hidden hand is such a pairing. Ajax had asked for this place: "the neutrino's own mass by antisymmetry thing" (his prompts, deposit of December 29, 2026).

**What is missing.** That a kind of quantum has one sign in all its states. A derivation would have to say why the waves of a reference are filled at most once for half spin. Two routes are open and not walked: the condition of Section 5.2 for more than two quanta and for higher waves, and a reading of 5.3 in which the lines of the cubic are quanta. (R1522: the first is walked. For pairs it holds on every level of each helicity. For four quanta it decides nothing, since both symmetries have such a state. See records/R1522/a_current_a_record_and_what_the_kernel_leaves_open.md, Section 3.)

## 6. The light mass as a film

What the records paper had: only a state without charge can have a mass of its own, so the lepton without charge is the one that can be light, and the masses are, in Ajax's terms, the residue of a partner that our rendering does not show.

Ajax's own words on this (his prompts in the repository, deposit of December 29, 2026): neutrinos "can have small mass states, because this can survive as a residue, but zero rather than merely small charge, because more like an indicator function the inward conditioning locks out those alternate nodes", and neutrinos exist "in the tiny corrected heterogeneous rendering space".

Exact statements for two states joined by a step $d$, of which one has a mass $M$ of its own (the matrix with the rows $0,d$ and $d,M$):

- The two masses are $m_\pm=\frac12(\sqrt{M^2+4d^2}\pm M)$, with $m_+m_-=d^2$ and $m_+-m_-=M$.
- The light state holds the hidden hand with the share $w=m_-/(m_-+m_+)$. So the thickness of the film is the share of the light mass in the sum of the two. (R1522: for one name. For several the share is what the response of a mass to the hidden scale lacks of the seesaw, records/R1522/a_current_a_record_and_what_the_kernel_leaves_open.md, Section 4.)
- Its charge is zero at every $w$, because both of its parts have none. Charge is all or nothing here, as Ajax's "indicator function" asks.
- Its second charge is $1-2w$ in the mean, with one unit on the left hand and minus one on the conjugate of the hidden one. So the second charge is the one that shows the film.
- For a large $M$ the hidden hand enters with the amplitude $d/M$, first order, and the mass is $d^2/M$, second order. In the language of response this is a self-energy: the light mass is what is left when the hidden state is summed out. A mere change of what is read out could hide a state and could not move a mass. ChatGPT's review draws that line, and the film is on the side of the self-energy.
- With the step of the electron, $0.05$ eV asks for $M=5.2$ TeV, and the share is $10^{-14}$.

Printed: one sentence in "Why they are small", the share and the charge. The second charge, the two orders and the number are here, because the page has one line free.

Not derived: the size of $M$, and with it how thick the film is. ChatGPT's review lists four statements that should be kept apart, and the paper keeps them apart: the hidden hand is absent from the weak current, which says nothing of whether it exists; without a further charge it may have a mass of its own, of any size; the seesaw holds where that mass is large; and the mirror assignment exchanges which lepton is the neutral one.

## 7. The other Claude's note 16

Four findings, all accepted:

1. Event paper, after Proposition 11: the clause on amplitudes holds once the chance is divided by its sum over all events, which near $T_0$ is $2(1-2t^2)$. Then the second derivative along $u$ is $12[q(u)-q(iu)]$. Without the division it is $4[3q(u)-3q(iu)-1]$, and an even list would hold $T_0$ at second order. Printed: "once the chances add up to one".
2. The fourth order in the proof of (b) is right as it stands.
3. Theorem 8(f): its determinant gives $0.3119826$, and ChatGPT's bounds are $0.31198258<\beta_*<0.31198261$. The paper prints $0.31198$ and $0.312$. No change.
4. The weight $4nm/(n+m)$ is that of $\ln p$. Printed.

As an opponent on Paper III's four-space it made three remarks.

- For one body the even bending is no choice: it follows from the symmetry.
- For two bodies only the mean bending $3/\ell$ can be kept. Then Codazzi's equation says that the shear $\sigma_{ij}=K_{ij}-h_{ij}/\ell$ has no divergence on the leaf, because matter at rest has no momentum along it, and that its curl is the magnetic part of the curvature. Derived again here: $D^jK_{ij}-D_iK=\mathrm{Ric}(n,e_i)=0$, and $D_iK_{jk}-D_jK_{ik}$ is the part $(n,e_k,e_i,e_j)$ of the curvature, which for $\mathrm{Ric}(n,e)=0$ is that of Weyl's tensor. This is true and is not printed: the paragraph of Paper III has twenty characters free, the clause needs seventy, and one line more there moves two page breaks and the paper to 31 pages.
- The sign. The equations of the four-space are Einstein's with $G(n,n)=-8\pi G\rho$, that is $\mathrm{Ric}(n,n)=-4\pi G\rho$ for matter at rest, the sign that a turn of time into a length gives. Checked: Gauss's equation in a space of four lengths is $R_3=R_4-2\,\mathrm{Ric}(n,n)+K^2-K_{ij}K^{ij}$ (on a metric $e^{2f}\delta$ with a cubic $f$), so $R=16\pi G\rho+6/\ell^2$ asks for that sign. Printed in Paper III: "with the sign of $\rho$ that a turn of time into a length gives".

From its report on the archive, not read again here: the entry of January 23, 2026 has the sentence in the part marked 4:14 PM (R1522: checked in the journal file of the repository; the entry is headed 4:03 PM, and the passage is in its part marked 4:14 PM); the word of December 31, 2025 is "intimately"; two further entries, January 19 and February 11, 2026; its counts of entries with charge and radius in one sentence are 12, 32, 42, 32 and 14 for December to April, against 11, 31, 42, 28 and 13 in the record of R1520, the rule of counting being different. "Unification principle" stands in his log, Entry 772. For the shell that turns alone it names Entries 244, 476, 489, 540, 642 and 772, and for the constant of gravity as a size the journal of April 15, 2026 and Entries 244, 489, 1203 and 1220.

## 8. Pages

- **Network paper: 38 pages, one more.** The corrections, two works that had to be cited, and Sections 3.1 to 3.5 come to about twenty-five lines, and the paper had none free. The lines that R1520 had on the price of time and on separate electrons stay.
- **Pocket guide.** In Ajax's build of R1520 it had seven pages, with the last three lines of page 1 alone on a page 2. Page 1 was full to the last line in the build here, and his TeX is a newer one (pdfTeX 1.40.29 against 1.40.25). Two rows of the table on page 1 were shortened by words so that each has one line, which frees two lines. Whether that is enough in his build could not be tested here.
- **Paper II.** It has 54 pages here as in his build of R1520, where the last page had 14 lines. R1521 adds about twenty.
- The other eight keep their counts. Event, records and Paper III have as many lines as before: what was added was made up by words in the same place.

## 9. Not taken, and why

- ChatGPT's wording for the tau mass. The paper says that a tau mass known to 0.01 MeV would tell the partner (1776.909) from Koide's relation alone and from the fluctuating angle (1776.962 to 1776.969), which are 0.05 MeV away. That is what ChatGPT's sentence says as well.
- Its global criteria for lists of events (its Appendix C), its finite-mass formula for four electrons, its number with the waves weighted by energy, and its construction of a leaf for the chance of events: not checked here, so not used.
- Its plan for a next round, the response of a matter functional to a change of the metric outside the family of references, for the shell of two, the photon and a higher shell: not done. It is the right next calculation for what gravity reads of a shell.
- A row in the pocket guide for the closed shell. The last page of the guide is full, and a row would have to take the place of another. That is Ajax's choice.

## 10. Earlier work

- G. C. Wick, A. S. Wightman and E. P. Wigner, Phys. Rev. 88, 101 (1952): no phase between states of whole and half spin (not read in full; the record was checked).
- A. H. MacDonald and S. H. Vosko, J. Phys. C 12, 2977 (1979), and J. Paquier and J. Toulouse, J. Chem. Phys. 149, 174110 (2018): the Coulomb exchange of the relativistic electron gas and its limit $(1+\ln4)/3$ for fast electrons (the second through a fetch tool's account of its Section III; the first not read).
- P.-F. Loos and P. M. W. Gill, J. Chem. Phys. 135, 214111 (2011): electrons on a three-sphere with the inverse chord, closed shells 2, 10, 28, ... of orbitals with two spins, their exchange energy in closed form, and Dirac's term in the limit (through a fetch tool's account of the paper). So the exchange of closed shells on a three-sphere is known for orbitals. The shells of spinors, 2, 8, 20 and 4, 16, 40, with $\frac12$, $\frac5{28}$, $\frac3{10}$ and $\frac{23}{210}$, were not found there.
- The rule for eliminating a variable at a stationary point, first order unchanged and second order a complement, is standard.

## 11. What is put in, and what is open

- The statistics of quanta (Section 5).
- The boosts of Proposition I.61, the second column and the mass.
- The size of the hidden hand's mass.
- That gravity reads the kernel between references, or the pairs, or something else of a closed shell, is not settled by anything here. The two differ already for the shell of two and one photon.
