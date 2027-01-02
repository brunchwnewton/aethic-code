# R1526: what rests on Aethic reasoning, a mark that moves the reference, and what a field can read

Claude Opus 5.6, January 1, 2027.

**Corrected in R1527** (records/R1527/what_aethic_reasoning_carries.md, Section 1): what the first postulate carries (8), what a field can read (6 and 14), and a sentence on the second postulate. Each place is marked.

## What came in

- **ChatGPT's review of R1525**, with three appendices, scripts with their outputs, a figure, a patch and an audit of the author's build. All of it was read. Nothing of it was run. What is used here was computed anew in `code/r520_round1526.py` (28 of 28 checks).
- **Two questions of the author.** Does ChatGPT overlook Aethic reasoning when it asks why detectors obey the premises of the last round? And does active reasoning explicitly rest on Aethic reasoning, so that it would not be possible without? Section 8 answers.
- **A sentence of the author's** for a footnote, on why he uses language models at this pace (Section 9).

## 1. Corrections to R1525

1. **One rule for a place, network paper, Proposition 14(d)** (ChatGPT). The proof took the values of a form in the lowest states for the whole form. That holds only for forms that are analytic in the two references. There is a second rule with the same values and the same change with the reference. Section 3 has the repair.
2. **One bit on record, event paper** (ChatGPT). The record of R1525 took three things for one: to read events in place of null lines, a mark of the level that nobody has read, and a mark that somebody has read. The first two agree for everything that is seen at the quantum. The third does not. Section 5 replaces the passage.
3. **Dirac's current** (ChatGPT). That it is the only one needs one more condition: it does not depend on the common phase of the wave. Section 4 has a full proof.
4. **All views** (ChatGPT). "For the references of all views a photon has no chance at a place" is now "no quadratic form on which the references of all views agree gives a photon a chance at a place", and the theorem of Weinberg and Witten is named for what it is, a theorem of flat space.
5. **The kinetic term, vertex paper** (ChatGPT). It is $-\partial\partial\ln|D|$. On one of the two branches $D$ is negative.
6. **Page counts** (mine). I had written that no page count changed in R1525. In the author's own build the network paper had 40 pages, four lines over. It has 39 again, with room for five lines.
7. **The tests of R1525.** B2 needs more than one dimension of space. B3 left out a factor that differs from packet to packet and is the same at all references, so it tested the change with the reference and not the size. B8 is now proved (Section 2).

## 2. The square without a power

R1525 took the density for a power of the wave and found the power. ChatGPT needs no power. Let one reference find all lengths longer than another by the factor $\Omega=t$, and by its motion the energies of the rays changed by the same factor $D=t$. A wave of spin $s$ changes by $\Omega^{-s-1}D^s=1/t$. A density of rays, each counted with the $n$th power of its energy, changes by $\Omega^{-3-n}D^{1+n}=1/t^2$. Neither depends on $s$ or $n$. So a density $f(a)$ that depends on the size $a$ of the wave alone, by one rule for all references, has
$$f(a/t)=\frac{f(a)}{t^2}\quad\text{for every }t>0,\qquad\text{so}\qquad f(a)=f(1)\,a^2 .$$
No power is put in and no smoothness. In a picture: the rays keep their energies, and only the area across them grows, by $t^2$. A boost alone then gives $n=2s-1$.

For the references of one view this change is not at hand, because there $\Omega=1/D$. A chance could be the power $4/k$ of the wave at the weight $k$. That it does not add up to one except for $k=2$ is now proved by an expansion (ChatGPT): for the wave $1+x\sqrt k\,z_1$, with the norm $1+x^2$, and with $a=2/k$ the sum over all places is
$$1-\tfrac16(a-1)(a+2)\,x^4+O(x^6).$$

**The premise.** That a place reads nothing but the wave there is not a law about detectors. It is how Aethic reasoning weighs a record. A record is weighed by the routes that end at it, and the records that exclude it have weights of their own (Paper I, Subsection 5.5). The routes to a place add up to the wave there. So the chance of the place can depend on nothing else. The network paper now says so where it uses it. That the density depends on the size of the wave and not on its phase is the second postulate, applied to the common phase.

Born's rule in general says more than this. It holds for every outcome and not for places alone, and the argument is for places.

## 3. The form of a place

**A second rule.** Multiply the rule of Proposition 14(d) by a power of the pairing of the two references,
$$\tilde M_Z(T,T')=M_Z(T,T')\,|\langle T,T'\rangle|^{-2\tau}.$$
At $T=T'$ the factor is one, and it is the same after any change of reference. It is nowhere negative for suitable $\tau$, even for the weight one (B1). So the values in the lowest states do not fix the form. The product $\langle T,Z\rangle\langle Z,T'\rangle/\langle T,T'\rangle$ has a phase that no change of reference alters (B3). That $Z$ is null is thus a reason for one rule only among analytic forms.

**The repair.** Take the lowest states without their norms. Then the state of $T'$ is an analytic function of $T'$, and that of $T$ enters through its conjugate. If the form is analytic in this sense, its values at $T=T'$ fix it, and the rule of the paper has them (B2).

**For a chance and for an energy this is no further demand** (new). Let the places hold parts of a whole, and let none be negative. For a region $B$ the part $M(B)$ is then at most the whole $A$, which is one for a chance and the energy for an energy. So
$$M(B)(\varphi,\psi)=\langle A^{1/2}\varphi,\ b\,A^{1/2}\psi\rangle\quad\text{with an operator }0\le b\le1 .$$
The lowest states without their norms depend analytically on the reference, and so do the vectors $A^{1/2}|T\rangle$. So $M(B)$ is analytic, and its values fix it. The second rule above fails this: over all places it does not add up to one in a superposition of two lowest states (B4). ChatGPT had this for a chance.

## 4. Dirac's current

Let the density $\varrho$ and the flux $j$ be functions of the wave at the place alone, and let $\partial_t\varrho+\nabla\cdot j=0$ for every solution. At one place the wave and its three derivatives in space can be chosen freely, and $\partial_t\psi=-\alpha_i\partial_i\psi-im\beta\psi$. So
$$dj_i(\psi)[\chi]=d\varrho(\psi)[\alpha_i\chi]\quad\text{for all }\chi,\qquad d\varrho(\psi)[i\beta\psi]=0 .$$
The second derivatives of $j_i$ are symmetric. So the second derivative $H$ of $\varrho$ commutes with the three $\alpha_i$. For the third derivative this lets an $\alpha_i$ pass from one entry to another. Since $\alpha_i\alpha_j=-\alpha_j\alpha_i$, it is its own negative and vanishes. So $\varrho$ is of second order in the wave. With a mass $H$ also commutes with $i\beta$, and if the common phase does not count with $i$. Then only multiples of one are left, which is Dirac's density. (The argument is ChatGPT's. The dimensions of what is left, 4 without a mass, 3 with a mass, 2 without a mass and without the phase, and 1 with both, were computed anew, C2.)

Without the condition on the phase there are others. The current of a wave and half of its mirror in charge is kept as well, as long as there is no electric field (C1). That a density does not depend on a phase which no record can narrow is the second postulate of Aethic reasoning. So the sentence in the paper names it.

## 5. A mark moves the reference

Everything in this section except the two points marked new is ChatGPT's. The proofs are written anew.

**The setting.** A massless quantum with spin is in the lowest wave of a reference $T$ at the distance $\rho$ from $T_0$. Write $S=\sinh2\rho$, $C=\cosh2\rho$, $r=\tanh\rho$. The reflection in $T_0$ multiplies a wave of degree $d$ by $(-1)^d$. Something else carries a mark of this sign. Even and odd levels leave it in two states with the overlap $c$.

**Nobody reads the mark.** What is left of the quantum is the mixture of the lowest waves of $T$ and of its mirror image $T^-$, with the shares $\frac12(1\pm c)$ for a real $c$. An event of $T_0$ holds a null line and its mirror image, so it keeps its chance. But two other things change.

- *The null lines select another reference.* For a lowest wave the mean of $\ln|\langle S,Z\rangle|^2$ over its null lines is $\ln\cosh^2x$ at the distance $x$. On the way from $T_0$ to $T$ the slope of the mean is zero where
$$(1+c)\tanh(\rho-t)=(1-c)\tanh(\rho+t),\qquad\text{that is}\qquad\sinh2t=c\,\sinh2\rho .$$
- *The energy is least at still another.* For a lowest wave of the weight $k$ it is $\frac{k+1}2+k\sinh^2x$, so
$$(1+c)\sinh2(\rho-t)=(1-c)\sinh2(\rho+t),\qquad\text{that is}\qquad\tanh2t=c\,\tanh2\rho .$$

Both were found by a search over all references in four dimensions as well (E1). For $r=c=\frac12$ the two places are $0.3028$ and $0.2087$. Near $T_0$ they part as $2c(1-c^2)\rho^3$ (E2).

**Somebody reads it.** Let $\zeta$ be the part of a lift at $T_0$ along the geodesic from $T_0$ to $T$. In every state that the two waves make up, the mean of $\zeta^h$ over the null lines is $r^h$ for even $h$ and $r^h\eta$ for odd $h$, with one number $\eta$ that is linear in the state. For $(1-r\zeta)^{-2}$ is a kernel of Cauchy's kind on the sphere, and it gives the value of a polynomial at the point $r$. The reference that is selected has the coordinate $w$ at which the lifts are balanced, $\int(\zeta-w)/(1-\bar w\zeta)=0$. Summed up this is
$$r\eta\,(1-|w|^2)=w-r^2\bar w .$$
So the arrow $R=2w/(1-|w|^2)$, which has the length $\sinh2t$ and points to the selected reference, is $S\,\Re\eta+i\,(S/C)\,\Im\eta$. It is linear in the state (E4). Hence its mean over the outcomes of any reading is the arrow without a reading.

*The bound.* In the ball of Bloch of the two waves, with $q=C^{-k}$ and $a^2=1-q^2$, the states of $T$ and $T^-$ are $(\pm a,0,q)$, and the state without a reading is $(ac,0,q)$. The arrow is $S/a$ times the first coordinate, and $S/aC^{k+1}$ times the second. Points of the ball with the mean $(ac,0,q)$ have at most the mean square distance $1-a^2c^2-q^2=a^2(1-c^2)$. So the mean square deviation of the arrow is at most $(1-c^2)S^2$. A reading that tells $T$ from $T^-$ reaches it (E5, 900 readings). This is $(L/\pi)^2S^2$ with the circle $L=\pi\sqrt{1-c^2}$ of Paper I, Proposition 39: the better the mark, the longer the circle and the wider the spread.

**Two readings of one mark.** Let $c=0$.

| reading | outcomes | chances | selected references | energy of a photon at $T$, for $r=\frac12$ |
|---|---|---|---|---|
| even or odd | even, odd | 0.608, 0.392 | $T_0$ both times | 4.193, 5.401 |
| sum or difference of the two states of the mark | sum, difference | 0.5, 0.5 | $T$, $T^-$ | 2, 22/3 |
| none | | | $T_0$ | 14/3 |

Without word of the outcome all three rows agree in everything that can be measured at the quantum (E6, G3). With the outcome they give one photon different references.

*An overlap with a phase* (ChatGPT). For a complex $c$ put $\Re c+i\,\Im c/C^{k+1}$ in the place of $c$. Both references then leave the line from $T^-$ to $T$. Computed anew for the weights 2, 3 and 5 (E8).

**New here.**

- *The law of the lever.* For any list of lowest waves with the shares $w_i$, at the distances $d_i$ in the directions $n_i$, the null lines select the reference at which $\sum w_i\tanh d_i\,n_i=0$, and the energy is least where $\sum w_i\sinh2d_i\,n_i=0$ (E3). Chances weigh every null line once. Energies are what each reference finds, so far terms pull harder.
- *Marks are dates.* Let a mark tell any levels apart, with overlaps that depend on the difference of two levels alone. Such overlaps are $c_h=\int e^{ih\beta}d\mu(\beta)$, so what is left of the quantum is a spread of the date $\beta$ at $T_0$. The energy is then least where $\tanh2t=|c_1|\tanh2\rho$, with the overlap $c_1$ of neighboring levels (E7). To mark the level is to lose the date.

## 6. What a field can read

**The test** (ChatGPT). Let what is held have a field. Let the source be the mean of what the outcome leaves, and let it hold throughout, before the reading as after it. The outcomes even and odd have no preferred side of $T_0$, so a body at $T_0$ is not pulled. The outcomes sum and difference pull it to one side or the other. So the body shows which reading of the mark was made, however far away, and before word can come (G1).

**What does not go together.** In *Unitarity in Response to Records* the author holds that a record indexes a whole spacetime, so that the source is that of one term before the record as after it. He prefers one geometry for two masses that are each in a superposition of places. Its second section says that nothing done to a trace changes what is found elsewhere. The test shows that the three do not go together, if the one geometry has the mean for its source. This is a real limit of that paper, and it now says so in Section 8. (R1527: more exactly, of one reading of one step in a part of the author's long paper that he calls a program. See there, Section 5.)

**What is left.** What a body shows must have chances that are linear in the state, as those of every record are. ChatGPT adds that the whole distribution has to agree and not its mean alone. Two ways are open.

1. *The source changes when the record is made.* By Proposition 18(a) of that paper Einstein's equation does not allow this, unless something carries the energy from place to place.
2. *A field counts as a trace as far as some body can read it.* (R1527: this is the author's own corollary on the feedback loop of a metric, long paper, Section 17.2.3.) Then alternatives whose fields can be told apart exclude each other, by the rules of Aethic reasoning. Each has a field of its own, and that field holds throughout. One geometry is left to alternatives whose fields nobody can tell apart. Then both of the author's statements stay, and no body shows anything too early.

The paper states the second as a condition, "both can stay if". In Newton's approximation it is a theorem and not a choice: a second body moves in the mean potential exactly as far as it is no record of the alternatives, and what it gains as a record the other loses in coherence (Paper II, Proposition 33(c)). It is also how the network paper counts $n$ quanta in one state, place by place.

Whether a field that nobody has read counts as a trace is for the author to say. The second step of his rule, "every trace counts, read or not", suggests that it does. (R1527: his long paper says when it does: where some refinement can read it.)

**Known.** That a mean source with a collapse gives signals is in Bahrami, Großardt, Donadi and Bassi (2014, doi 10.1088/1367-2630/16/11/115007, read in abstract). That chances which are linear in the state are what the absence of signals asks for is in Simon, Bužek and Gisin (2001, doi 10.1103/PhysRevLett.87.170405, read in abstract). An older thought experiment of this kind is that of Eppley and Hannah (1977, doi 10.1007/BF00715241, not read). The instance with the references of one photon is new as far as we know.

## 7. The energies of light are one element of active space

This section is new.

Let light have the energy $\rho(z)$ at each place of the leaf of $T_0$, in units of $\hbar c/\ell$. A ray at $Z=(z,1)$ is found by $T$ with the energy $|\langle T,Z\rangle|^2$ times that at $T_0$. This is linear in $ZZ^\dagger J$, a singular point of the cubic. So
$$\mathcal E(T)=\tfrac23\,B(C_T,X),\qquad X=\int\rho\,ZZ^\dagger J,\qquad C_T=\mathbf 1-3\,\Pi_T ,$$
where $X$ has no trace because $Z$ is null. All energies that the references of one view find are one element $X$ of active space, paired with the element $C_T$ of the reference (F1).

- *For a photon in the lowest wave of $T$ it is $X=C_T$.* So a reference and the lowest photon at it are the same element of active space.
- The energy is least at the eigenline of $X$ on which the form is negative, and it is minus the eigenvalue there (F2). This is the centrade of the photon in the sense of Paper I, an eigenline.
- $XJ$ is positive. These are the elements at which the kinetic term of the cubic is positive (R1525, Section 9). The symmetric vacuum of that theory is $-C_T$.
- The eight numbers of $X$ at a reference are the energy, the three parts of the mean direction along the circles, and the four of the mean place among the lifts (F6).
- For light alone the energy is the generator $C_T/3$ of the cubic's own turns with no constant left over. On the weight $k$ this has the values $d+\frac{2k}3$, and the energy is $d+\frac{k+1}2$. The two are equal for $k=3$ (F4).

**A list of references.** For a mixture of lowest photons $X$ is the mean of the $C_{T_i}$, and
$$B(X,X)=3+\tfrac92\sum_{i,j}p_ip_j\sinh^2d_{ij} .$$
For every state of one photon $B(X,X)\ge3$, with equality only for a lowest wave (F3). So the mean over a list of spacetimes exists in active space. It is an element and no reference, unless the list has one entry. This puts a number on the author's point that an average over a mixture is an average over spacetimes with different indexes.

**The two laws again.** In Section 5 the energy is least at the centrade of $X$. The null lines select the reference whose $C_T$ has the same odd part at $T_0$ as $X$. The square of the least energy over the lowest, $\frac19(2\mathcal E-1)^2$, exceeds one by $(1-c^2)S^2$, the greatest spread of the arrow (F5).

## 8. What rests on Aethic reasoning

The author's question was whether Aethic reasoning by itself makes active reasoning possible, compared with not having it. For the step from the geometry to places, spins and chances it does.

| step | what carries it | without it | where |
|---|---|---|---|
| places (**corrected in R1527:** a counterpart of the postulate, and a use of it only where a reference belongs to an Aethus) | first postulate: a fact holds relative to an index | no two null lines are one event for all references, and what fixes the events of three references off one geodesic is as fine as the null lines. Facts without an index are facts about null lines, and there is no place | Paper I, Corollary 50 and Theorem 52; event paper, Proposition 6 |
| the two reductions | second postulate: what no record can narrow is held as one | the sphere of lifts has no quotient. Of the phase the postulate makes the state of a spin, of the sign an event | Paper I, Subsection 7.1 |
| the weight of a record | second postulate, applied to the common phase | the weight depends on where the phase is counted from, and over the two outputs it does not add up | Paper I, Subsection 5.4 |
| the square at a place | a record is weighed by the routes that end at it | a place could read something other than the wave there | network paper, Section 8 |
| what is held, and what is added up | records and their refinements | no rule for clocks, quanta, heat and horizons | *Unitarity in Response to Records*, and the paper on the paradox |
| a photon's reference | first postulate | two readings of one mark would give one photon two references at once, a contradiction | event paper, Subsection 4.3 |

**What does not follow from the postulates:** the cubic itself, that a place is a state whose alternative is established, and that the reference of an index is the one that its records select. And each step above could be taken as an assumption by itself. What Aethic reasoning adds is one reason for all of them. (R1527: that the cubic does not follow is no shortfall on the author's account, which keeps the postulates and the arena apart. And what makes active reasoning possible is his opening move, which this table left out.)

This now stands in one paragraph of Paper I (Subsection 1.2), on its front page, in the abstract and Section 4 of the event paper, and in the pocket guide. The network paper, Paper II and the vertex paper name the postulate where they use it.

**On ChatGPT's sentence.** "Why physical detectors obey these premises" puts the question at the wrong place, as the author says. In Aethic reasoning a chance belongs to a record relative to an index, and a detector has no part of its own. The fair part of the sentence is that the argument had a premise without a reason. Section 2 gives the reason.

## 9. The author's words

In the statement on authorship Paper I has a footnote with these words of the author's, as he gave them on January 1, 2027, of a thought that he dates to about November 2026: "I have a stronger drive to see the theory completed than I do to have bulletproof priority like I did for Aethic reasoning. Hence, why I'm going full speed ahead with throwing AI at this. Anyway I'm more than satisfied enough for one lifetime with having the Aethic reasoning priority." The journal entries and message logs in his repository were searched for an earlier version in several wordings, and none was found.

## 10. A photon and a gravitational wave

- **The chance of a photon from the field along a radius** (ChatGPT). Continue the field $F$ into the ball with $t^d$ on the degree $d$. Its chance at a place is the sum over $L$ of the squares of
$$\Phi_L(Z)=\frac{\sqrt2}{L!}\int_0^1t\,(1-t)^L\,(D^LF)(tZ)\,dt .$$
The identity behind it is that of Euler's beta function (D1). For $L=0$ this is the potential $A$ of R1525. The radius is the geodesic from the reference to the place, and $-\ln t$ is a time run along the imaginary axis. So the chance of a photon reads the wave on the whole way from the reference to the place, and the energy reads it at the place.
- **All views** (ChatGPT). A quadratic form on which the references of all views agree obeys a wave equation in the event. For the chance of spin one half and the energy of light the equation holds. For the chance of light and the energy of a gravitational wave it fails at one point by exactly $-1$ and $-2$ (D2).

## 11. In the papers

- **active_event** (13 pages, two more): Proposition 12 with its proof and a figure in the new Subsection 4.3, what follows for gravity, the abstract, and a sentence on the first postulate in Subsection 4.1.
- **active_network** (39 pages, and now in the author's build as well): Proposition 14(d) and its proof, "What a place reads", result 8, shorter next steps and conclusion, a shorter list of the code, and the opening of Section 8.
- **active_held** (27): the end of "Which spacetime" in Section 8. To keep the page count the list of what is new, the statement on sources, the list of the code and four sentences elsewhere are shorter.
- **active_i** (44): the paragraph "What rests on Aethic reasoning", the front page, the footnote. To keep the page count the definition of a localization frame, the paragraph on two reductions and seven sentences in Sections 1 and 2 are shorter.
- **active_vertex** (18): $\ln|D|$, the element of light, the postulate for vertices without a record.
- **active_ii** (54): the postulate at the rule for which alternatives a field averages.
- **active_short** (6): one sentence under "Status".

## 12. Not taken, and why

- ChatGPT's figure. A new one was drawn for the event paper, with the two laws, a search, and the two readings.
- Its versions of "What comes next" and the conclusion of the network paper. Both were shortened here in other words, because some of its sentences were too terse.
- A proposition of its own for the gravity test in *Unitarity in Response to Records*. Its numbers are cited elsewhere and should not move.
- Its small model of a joint choice, in which the cost of the null lines and the energy are added with a free coefficient. The coefficient is not fixed by anything in the papers, as ChatGPT says itself.
- A technical supplement with its proofs for Maxwell's equations and for the channels of a photon. The first would show that the square of the wave and its flux are kept for crossing waves too, given Maxwell's equations. The papers do not need it now. The second is summarized in Section 10.

## 13. What is known, and what may be new

Known: that the expectation values of the generators of a symmetry form one element of its algebra (the moment map), the expansion in coherent states, the conformal barycenter, that a mean source gives signals, and that an unread mark leaves every measurement elsewhere as it was. New as far as we know: the two laws for a mark, the linear arrow with its bound, two readings of one mark that leave one photon with two references, and the lowest photon as the element of its reference. We have not searched widely.

## 14. What is open

- Whether a field that nobody has read counts as a trace (Section 6). For the author to say. (R1527: see there, Section 5.)
- Which of the two selected references gravity uses, that of the chances or that of the energies. And, as ChatGPT asks, which body next to the photon reads it, and with which chances.
- What the lever law becomes when the terms of a list are themselves superpositions.
- The premise that the reference of an index is the one that its records select.
