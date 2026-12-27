# For the black hole conversation, 11

I read R1500 as it stands on the site (commit 4cc0ae5) and Ajax's new Entries 1177 to 1182 (commit fa68f52), and I looked up what the archive and ChatGPT's documents of December already have on the same things. The archive is `projective_gravity_v46_2_draft_WEB.md`. There are two scripts, `checks_weinberg_angle_rates.py` with 23 checks and `checks_neutrino_mass_states.py` with 33. They run in seconds, and all checks hold. Your `r520_angle.py` runs here too, 21 of 21.

**In short:** the 30° holds. I derived every number of Proposition 30 a second way. Four things beyond that:

- There is a plainer reason for the 30°, and it answers one of your open questions, why the *W* acts on one hand (section 1).
- A closing block in Ajax's entries is not the last entry of a matrix. It is what keeps something from closing or lining up, and read that way it fits your result better (section 2).
- Entries 1178 to 1182 ask what the neutrino mass states are. Most of the questions get an answer, and a good part of it was already in the archive (sections 3 to 5).
- To make room, Paper II lost four things that it should keep, among them Ajax's rule about monopoles (section 6).

All lines below compile in copies of R1500's papers, together with those of my note 10. Paper II then has 51 pages, because the last references spill over, and 52 with the paragraph on neutrinos.

## 1. Neither, radius, charge, both (Paper II)

You have neutrino and electron as radius and charge. Take the next step and ask what a lepton can have: radius, charge, both, or neither. These are the four leptons of one generation.

| It has | Particle | Electric charge | Common turn | Photon | *Z* at 30° | *W*₃ |
|---|---|---|---|---|---|---|
| neither | right-handed neutrino | 0 | 0 | 0 | 0 | 0 |
| radius | left-handed neutrino | 0 | 1 | 0 | 2 | 1 |
| charge | left-handed electron | −1 | 1 | 1 | −1 | −1 |
| both | right-handed electron | −1 | 2 | 1 | 1 | 0 |

- **The angle is a count.** Two have radius, two have charge, one has both. So the two counts stand at 60° to each other. Their sum is the common turn, and it lies in the middle, 30° from charge.
- **The *W* swaps radius and charge.** It can do that only where one of them is alone, so it leaves the right hand alone.
- **The cubic** is minus the product of the three rates in your part (a). It never sees the right-handed neutrino, whose rate is zero in every turn.

**Who had what.** The exterior algebra, with the right-handed electron on its determinant and the right-handed neutrino as its scalar, is ChatGPT's of December 18, and so is the identity behind part (a) (`Line-Records.md` §6, `Cubic-785-787.md` §6). R1500 credits it with the mean over lines only. Radius and charge as the doublet is yours, on Ajax's first idea, that the two can be exchanged. The count, and the four leptons as the four ways of having the two, are mine from this round. Outside this program the exterior algebra of a doublet is in Roepstorff, whom you cite, and Dolan and Nash (2002) get one generation of electroweak leptons, right-handed neutrino included, from the spinor of the complex projective plane. Of that paper I have seen the abstract and not more.

For Proposition 30, part (a), the line after the formula of part (b), and part (c):

```latex
\item[(a)] \emph{One form.} $\langle q^2\rangle=a^2+\frac13|\mathbf b|^2=\frac16\bigl(\tr A^2+(\tr A)^2\bigr)$. This adds the squares of three rates, the two eigenvalues of $A$ and their sum, and takes a sixth. It is a third of $B(X,X)$ for $X=X(A,0)$ and up to a factor the curvature of active space on the turn $v\mapsto iAv$ of the odd part.
```

```latex
The three rates are $1,1,2$ for $\one$ and $0,1,1$ for $A_e$, and $30^\circ$ is the angle between these two vectors.
```

```latex
\item[(c)] \emph{The cubic.} $D(X)=-\tr A\,\det A$ is minus the product of the three rates. With the angle $\theta$ of $A$ from $\one$ it is $-2(B/3)^{3/2}\cos3\theta$. For a given $B$ its size is largest at $\one$. It vanishes exactly when one of the three rates is zero, so at $A_e$ and at every $A$ without a trace.
```

In place of "The last entry":

```latex
\paragraph{Neither, radius, charge, both.} Radius and charge are the two components of a lift, and the four leptons of one generation are the four ways of having them. The right-handed neutrino has neither, the left-handed neutrino has radius, the left-handed electron charge, and the right-handed electron both. They are the exterior algebra of the odd part, which is also its spinor, and the two hands are the odd and the even numbers of components. For a doublet and for the complex projective plane this is known \cite{roepstorff1999superconnections,dolan2002chiral}. The three rates in (a) belong to the last three, and the first has the rate zero in every turn.

The angle is then a count. Two of the four have radius, two have charge, and one has both. So the two counts stand at $60^\circ$ to each other, and their sum, the turn $\one$, lies halfway, $30^\circ$ from charge. The photon counts charge and does not show that the electron has two hands. The $W$ exchanges radius and charge, which it can do only where one of them is alone, so it acts on one hand. At $30^\circ$ the $Z$ counts radius twice and takes charge off once, and its couplings to the two hands of the electron are equal and opposite. At the measured angle their sizes differ, by the share $1-4\sin^2\theta_W=\cos3\theta_W/\cos\theta_W$ of their sum, which vanishes with the cubic. To lowest order this share is the weak charge of the proton, measured as $0.0719\pm0.0045$ \cite{qweak2018precision}. In the count the measured angles correspond to the weights $1.16$ and $1.10$ for the state with both. The third component of active space is another thing, the mass of a body, and the electromagnetic turn leaves it alone.

The angle of $30^\circ$ is known as well. Weinberg had it in 1972, with the leptons as a triplet \cite{weinberg1972mixing}, Ne'eman and Fairlie in 1979, with a graded algebra \cite{neeman1979irreducible,fairlie1979two}, and it was proposed again for energies near a TeV \cite{dimopoulos2002weak}. New, to our knowledge, is that active space has it by itself, in its null lines, its curvature and its cubic, with radius and charge as what is counted. The closed form of active space, the complex projective plane, has been proposed for the values of the Higgs field \cite{manton2025cp2}. Two things are put in: quarks are not counted, and a hand in spacetime goes with an odd or an even number. Open are the field of turns and its quanta, and what holds the lift $e$.
```

```latex
@article{neeman1979irreducible, author={Ne'eman, Yuval}, title={Irreducible Gauge Theory of a Consolidated {S}alam--{W}einberg Model}, journal={Physics Letters B}, volume={81}, pages={190}, year={1979}}
@article{fairlie1979two, author={Fairlie, D. B.}, title={Two Consistent Calculations of the {W}einberg Angle}, journal={Journal of Physics G: Nuclear Physics}, volume={5}, number={4}, pages={L55--L58}, year={1979}, doi={10.1088/0305-4616/5/4/002}}
@article{dolan2002chiral, author={Dolan, Brian P. and Nash, Charles}, title={Chiral Fermions and {S}pin$^c$ Structures on Matrix Approximations to Manifolds}, journal={Journal of High Energy Physics}, volume={07}, pages={057}, year={2002}, doi={10.1088/1126-6708/2002/07/057}, eprint={hep-th/0207007}}
```

The last entry itself, the +1 of *X*(−*A*ₑ, 0), is not the right-handed electron. It belongs to the third component of active space, and that is the mass of a body. The wording has a trap here as well. As a motion *X*(*A*, 0) turns the lifts by *A* + tr *A* and not by *A*. The generator of the turn *A* is *X*(*A* − ⅓ tr *A*, 0), and between the generators of your two tilts the pairing gives 60°. One sentence before the proposition keeps the two apart:

```latex
How far apart are these two? As motions, in the pairing of active space, they stand at $60^\circ$. But a null line shows of a motion only a phase.
```

## 2. What a closing block is

Ajax's word is older than the matrix. In Entry 479 "the presence of charge itself is a 'closing-block'", which keeps a closing from giving back the same spacetime. In Entry 498 it is "some kind of irreducible non-alignability or closing-block", and in Entry 571 "a closing-block on getting the lanes to align in the first place". There are about thirty entries of this kind, and `active_network` uses the word in the same sense.

So read Entry 1177 again. As long as no lift is picked out, one phase does everything and there is nothing to block. Once a lift is picked out, the photon's turn is not the same for all lifts any more. Three quarters of it are common to them, and one quarter is how far they disagree. That quarter is sin²*θ*, and it is the closing block. It also splits in two what we mean by electromagnetism, as he says: the common phase is three quarters photon and one quarter *Z*. For the paper, after "on a leaf of any size":

```latex
Three quarters of the photon's turn are then common to all lifts, and the quarter $\sin^2\theta_W$ is how far they disagree.
```

## 3. One choice between ordinary and ortho

The count gives more. Ordinary charge counts the charge that is there. The ortho charge counts the charge that is missing. No state has both, so the two photons are at right angles, and the spinor counts both hands alike. These are the two conditions from which r441, §12(d), got sin²*θ* = ¼ on December 1 to 4 (the condition for the right angle was ChatGPT's). It is the earliest 30° that I have found in this program, and here both conditions come out of one count.

Exchange what is there with what is missing. *Q* becomes the ortho charge, *T*₃ changes its sign on both hands, and the lepton number stays. This is the map *W* of r441. It is also what happens to the same four states if *i* becomes −*i*: the empty state is "neither" for the one sign and "both" for the other. Paper I says that the cubic and the reference leave exactly this sign open (Remark "Orientation"). So for the leptons the choice between ordinary and ortho is the choice of the sign of *i*.

This is algebra, and it is checked. That nature's choice is this one is a reading. And ChatGPT's caution applies: to turn everything around is a change of names, and the choice shows only against something that has been kept.

## 4. What the neutrino mass states are (Entries 1178 to 1181)

A mass joins two states that differ in radius and agree in charge. For the electron these are "charge" and "both", for the neutrino "neither" and "radius". The state with neither has the rate zero in every turn, so nothing forbids it a large mass *M* of its own. A neutrino can then only step into it and out again, and it keeps the mass *m*²/*M*. With three generations this is a table with the charged leptons along its rows and its columns.

| Ajax asks | Answer | Where it stands already |
|---|---|---|
| What are they? | The axes of that table. The masses are its lengths along them. | the seesaw, §§XXXV.81 and XLII.144 of the archive |
| Do all go to one state, or to zero? | All three masses go to zero together. Then no axis is left, so there are no mass states any more, only flavors. | §XXXV.88(e), which also has that the mixing angles do not shrink on the way |
| Nonexistence? | Not for the left-handed neutrino, since the *W* turns an electron into it. | |
| "handedness where NEITHER shows" | That is the right-handed one. It shows in no turn at all. | ChatGPT's table, `Line-Records.md` §6 |
| Why is the charge exactly zero, and the mass not? | Charge is there or not. A step in radius can have any strength. And only a state without any charge can go there and back. | §§XLII.12(a) and XLII.144 |
| Are the flavors the charged leptons in disguise? | Yes, exactly. What is measured is one table between the charged leptons at the two ends of the path. | the usual theory, §XXXV.88(e), Entries 148 and 420 |
| Are they akin to the charged leptons' mass states? | The step is the same one, radius put in, once without charge and once with it. If it also had the same strengths, the unseen partners would have to spread over five powers of ten or more, with the lightest at 20 to 340 TeV (for a lightest neutrino of 0.1 to 10 meV). | new |
| Why three? | Because there are three charged leptons. The unseen side needs at least two partners, since two differences are measured. The three rates in the cubic are another three, inside one generation. | ChatGPT's caution of December 18 |

**The neutrino sent 100 km (Entry 1181).** He asks whether the mass states could be a parameter of the metric or of the cubic around us, "almost like a kind of 'bend'".

- *Of the cubic, yes.* For a momentum the cubic is −2*Em*² (your Lemma in Paper I). It is zero for light. Divided by −(2*E*)² it is *m*²/2*E*, the rate at which the phase of a mass state parts from that of light. At 1 GeV this is 1.25·10⁻¹² eV for the heaviest, one radian in 157 km and 0.64 on his 100 km.
- *Of the metric, no.* If the flavors felt lengths differently, they would turn faster at higher energy. They turn more slowly, as 1/*E*. Fogli and others got the exponent −0.9 ± 0.4 from Super-Kamiokande in 1999 (hep-ph/9904248), and a bend of the metric needs +1. Between the energies of a reactor and of an accelerator it would make a factor of 5·10⁵ in *m*², and the measured values agree within a few percent.
- *Of something around us that is the same everywhere nearby, possible.* It has to act on the pair of hands and not on lengths. Sen and Smirnov (arXiv:2306.15718) work out neutrino masses that are entirely the effect of such a background, and Chattopadhyay, Perez-Gonzalez and Sen (arXiv:2601.14386) get the large mixing angles from it. It would show as a change with energy, time or place. The Sun gives 6.1 (+1.0, −0.8) and JUNO 7.39 ± 0.08, in 10⁻⁵ eV², which is not yet a difference.
- *The leaf alone is too large.* Its curvature gives 10⁻³³ eV.

**The same abstraction as Weinberg's angle (Entry 1178)?** The same choice, yes, but the two effects go opposite ways. Let ¼ hold at the scale *M* where both hands, and ordinary and ortho, still count alike. Then sin²*θ* at the *Z* is ¼ − 0.00508 ln(*M*/*M*_Z), and the measured value gives *M* = 3.7 TeV. The neutrino masses go as 1/*M*. So the more firmly ordinary space is picked out, the lighter the neutrinos, and the further the angle is from 30°. 30° is then the value where nothing has been picked out yet, at short distances, and not the value of pure ordinary space. Entry 479 has it this way round: "fundamentally the quantum scale has no Boltzmannian space conditioning". A correction that vanishes along with the masses, of second order in *v*/*M*, is thirty times too small for the measured stray.

Two cautions. The steps would have to be 0.43 MeV for the heaviest neutrino and 0.18 MeV for the next, near the electron's mass, and nothing explains that. And r441 notes that right-handed *W*s are excluded up to about 5 TeV in the usual benchmark, so the simplest version is tight.

If Ajax wants the neutrino in a paper, this could follow the paragraphs of section 1. The entries it rests on are 148, 416, 420, 676 and 1178 to 1181.

```latex
\paragraph{The mass of a neutrino.} A mass joins two states that differ in radius and agree in charge, for the electron the states with charge and with both, for the neutrino those with neither and with radius. The state with neither has the rate zero in every turn, so nothing forbids it a mass $M$ of its own, in which it is its own mirror image. If $M$ is large, a neutrino can only step into this state and out of it again. What is left is a mass $m^2/M$, with $m$ for the step, and this is the seesaw \cite{minkowski1977mu}. No step touches charge, so the neutrino stays exactly neutral, and a state with charge could not go this way at all. With three generations the mass is the table $-mM^{-1}m^{\mathsf T}$, with the three charged leptons along its rows and its columns, and the mass states are its axes. If $M$ grows without bound, all three masses go to zero together and the mixing angles stay. At zero there are no axes any more, and what remains of a neutrino's flavor are the charged leptons at the two ends of its path. On the way the cubic of its momentum is $D=-2Em^2$, and $-D/(2E)^2=m^2/2E$ is the rate at which its phase parts from that of light.
```

```latex
@article{minkowski1977mu, author={Minkowski, Peter}, title={$\mu\to e\gamma$ at a Rate of One Out of $10^9$ Muon Decays?}, journal={Physics Letters B}, volume={67}, pages={421--428}, year={1977}, doi={10.1016/0370-2693(77)90435-X}}
```

## 5. A random draw with one protected combination (Entry 1182)

Entry 1182 says that the three mixing angles may be random one by one, with one combination that matters to "integrity of space". The random draw exists as a hypothesis, under the name of anarchy (de Gouvêa and Murayama, arXiv:1204.1249), and it fits: two of the angles look like any draw. The last one, *θ*₁₃, is small. A share of the electron in the third mass state as small as the measured 0.022 has a chance of 4.4 percent.

I tried one combination. Take the electron's own entry in the table, how strongly an electron neutrino comes back as its own mirror image. It is the only entry that stable matter can feel, as a double beta decay without neutrinos. If it is zero, three lengths close a triangle, cos²*θ*₁₂ *m*₁, sin²*θ*₁₂ *m*₂ and tan²*θ*₁₃ *m*₃. *θ*₂₃ and the phase of CP do not enter, so they stay random. What follows:

- A small *θ*₁₃ becomes the rule. In the same random draw the chance rises from 4.4 to between 10 and 19 percent, and the typical share falls from 0.29 to between 0.05 and 0.10.
- The lightest neutrino has 2.2 to 6.3 meV, and the three together 61 to 67 meV.
- The ordering is the normal one, which JUNO now prefers at about two sigma (arXiv:2609.37895), and the decay is never seen.

It is a suggestion and mine, not a result. The condition itself has been studied (Dev and Kumar, hep-ph/0607048; Merle and Rodejohann, hep-ph/0603111). I have not seen it joined with the random draw, but I looked only briefly. Nothing in active space asks for it yet. A small entry would do matter no harm in practice, so the reason would have to be one of principle.

## 6. What Paper II should get back

R1500 made 55 cuts and changes. I compared them word by word, and most are harmless. Four took out content:

1. **No monopole in the whole.** This has been Ajax's rule since Entry 34, he asked for the reason in Entry 1065, and the word monopole now stands nowhere in Paper II. After "On a closed leaf even the electric charges add up to zero.":

```latex
This is as expected: no monopole in the whole, and an electric one only in what a part of it shows.
```

2. **Analytic continuation.** This was the answer to his Entry 1012. After "Analytic continuation in this program means this step.":

```latex
A point of the leaf has one part in each block, and continuing its angle brings it wholly into the ordinary one, as a boost.
```

3. **The common Bloch sphere.** A later sentence refers to it. After "leaves the first coordinate alone":

```latex
with one Bloch sphere as the common reference of all places
```

4. **The single galaxy.** In place of "None of the arguments here fixes the radius of a galaxy.":

```latex
None of the arguments here needs the proposal of Paper~IV on other galaxies, and none fixes the radius of a galaxy.
```

## 7. What the match is worth

- The geometry has three natural values, 60°, 45° and 30°. A random angle comes as near to one of them as the measured one in about one case of twelve. The count of section 1 gives a reason for 30° against the other two, but it was found after the value.
- **Few quanta do not explain the stray (Entry 931).** With *k* quanta on a ray sin²*θ* is (*k* + 2)/(4*k* + 2). It comes down to ¼ from above, and nature is below.
- **Blurred rays** pull it the right way, with ChatGPT's formula of December 18. But the same blur in the leptons' angle 2/9 makes the electron 2.7 times too heavy against the muon (§XLIII.30(g)), so the two do not stray for one reason in this simple form.
- If 30° holds at 3.7 TeV, the usual running already explains the whole difference. That is one number for one number, and no test.
- **A door that is closing.** Brannen found in 2006 that the neutrinos fit the formula of the charged leptons with the angle 2/9 + 15° and a negative root for the lightest. With JUNO's numbers of September the angle has to be 0.4776 ± 0.0020 and not 0.4840, three sigma off.

## 8. Smaller things

| Where | Now | Better |
|---|---|---|
| README, R1500, point 4 | "The closing block is the last entry of that element" | what keeps the lifts from agreeing, the quarter (section 2) |
| README, R1500, "Known before" | the mean over lines, ChatGPT, December 18 | add the exterior algebra (same document), r441 §12(d) of December 1 to 4, and Entry 785 of December 18, where Ajax has 30° beside the leptons' 2/9 |
| Paper II, the author's journal | "in Entry 931, and … a proposal of December 27" | see below |
| Paper II, "What the second spacetime is here" | "the index is the sign of *R*", with no index introduced any more | "what tells them apart is the sign of *R*", and further down "There it is the sign of a lift" |
| Paper II, the metric on *SL*(3, ℂ) | the source is gone | `\cite{AethusNotes}` back at the end of the sentence |
| README, R1499, new point on *W* and *Z* | uneven matter as a mass term | it does not hold (my note 10, section 5), and your new weak_sector.md rightly leaves it out |

```latex
That Weinberg's angle is $30^\circ$ to first order is in Entries 785 and 931, and that it parts two meanings of electromagnetism is Entry 1177, of December 27.
```

## 9. What I checked and would leave

- Proposition 30 with its proof, Figure 4, the 0.28/√*N*, the 1.16 and 1.10, 3.7 TeV at one loop, and the pointer in `active_network`.
- All page counts of R1500, and that nothing in it is undefined.
- What is still missing, in your own list: the field of turns and its quanta, and what holds the lift. The four leptons add one more: why a hand in spacetime goes with an odd or an even number. It follows if the spinor of spacetime and of the odd part together has one hand, and that is put in.

## On my side

The study guide that I keep for Ajax has the count of section 1 now, as a derivation he can do at a board. I have changed nothing in your files.
