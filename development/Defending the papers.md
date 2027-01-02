# Defending the papers

A study guide in descending order of importance. Each section has the claim in standard language, the notation, the derivation, the questions you're likely to get, and the weak spot you should raise before someone else does.

**How to use it.** Cover the derivation and try it on paper first. You own a result when you can do three things without notes: state it in the field's own words, derive it, and say what would make it fail.

**What's been checked.** The algebra and the worked numbers were checked by computer, apart from the general proofs, which you should check line by line. Items marked † are standard results or names I gave from memory, so look them up before you cite them.

## Contents, by priority

| | Topic | Why it's ranked here | Know by heart |
|---|---|---|---|
| 0 | Your terms in standard language | Nothing else can start without it | the first table |
| 1 | Counterfactuals | It's under consideration at Synthese | 1.2, 1.3 |
| 2 | Records and interference | The center of the framework, and what physicists will ask first | 2.1, 2.2, 2.4 |
| 3 | Bell's theorem | The standard way to attack any claim about definite values | 3.1 |
| 4 | Black holes | The boldest claim, so it gets the hardest questions | 4.1, 4.3 |
| 5 | The galaxy law | The one that data can settle | 5.1, 5.3, 5.7, 5.8, 5.10 |
| 6 | Einstein's equations from counting | Short, and very easy to be asked about | 6.1, 6.3, 6.5, 6.6 |
| 7 | Newcomb's problem | Simple math, hard philosophy | 7.1 |
| 8 | Dempster's rule | A good warm-up with a clean example | 8.1 |
| 9 | Three small theorems | Your safest first talk | any one |
| 10 | Active space in three theorems and one angle | Nobody else can explain it for you | 10.1, 10.3, 10.5, 10.8 |
| 11 | Stops that can be left out, and what gravity counts | The newest part. It says where an action, an amplitude and the source of gravity come from, and what a record says about spacetime | 11.1, 11.2, 11.8 |
| 12 | Scoping and implementation, with Einstein and Hilbert | Your thesis on who gets the credit for a theory, and the one a historian will test | 12.2, 12.3 |

---

## 0. Your terms in standard language

Use the right-hand column when you talk to people who haven't read you. Bring in your own word only when the standard one would mislead.

| Your term | Closest standard language | Where they differ |
|---|---|---|
| Aethus | a partial, deductively closed state of information; the index of evaluation | It isn't anyone's belief, and it isn't a quantum state |
| attribute, pin | a variable and one of its values | |
| determinate relative to $A$ | $A$ entails a value for the variable | "Determinate" on its own is incomplete, like "simultaneous" without a frame |
| blank | undetermined by $A$ | You say it's open, not unknown |
| agreeing superposition | alternatives with no stated exclusion; physically, a coherent superposition | It's a category of content, prior to any amplitude. Don't call the two identical |
| disagreeing superposition | mutually exclusive alternatives; physically, what a mixture describes | Same caution |
| determinate node | an event of which there is a record | In active space it is the state that belongs to one reference (11.4) |
| centrade | in active space, a line that a localization leaves in place: a reference, or a ray of light | Say "reference" or "ray" first |
| proper child, refinement | an extension of the information state | |
| third postulate, $\exists\forall$ | $A$ is valid iff some refinement has no contradiction below it. In modal notation, $V=\Diamond\Box\,\neg\mathrm{Base}$ | |
| reopening | contraction, as in AGM belief revision | You contract by the *question*, even when its answer is already "yes" |
| reopen, then restate | the Levi identity†: contract, then expand | Same caution |
| settling | an intervention, $do(X=x)$ | |
| path kernel | the path-integral amplitude $e^{iS/\hbar}$ | It's put in, not derived. The one exception is a free quantum without mass in active space (11.2) |
| leaf | a round three-sphere with opposite points identified, $S^3/\mathbb{Z}_2$ | One for each galaxy. It's the same thing as a cosmological constant of the galaxy's own, $\Lambda=3/\ell^2$ (5.7) |
| celestial space | the gnomonic projection of that sphere | |
| reference (active space) | a timelike line of $\mathbb{C}^{2,1}$ | |
| event (active space) | two null lines that are opposite for a given reference | It isn't a point of spacetime. Two references share exactly one |

**The 20-second version.** "Facts are settled only relative to a body of information. What that information leaves out is open rather than hidden. Alternatives interfere unless a record could tell them apart."

---

## 1. Counterfactuals

**The claim.** "On my reading of conjunctive antecedents, the conditional violates Cautious Monotony. So no smooth preferential model represents it, and that includes the Lewis and Stalnaker semantics."

### 1.1 Notation

| Symbol | Meaning |
|---|---|
| $X$ □→ $Y$ | if $X$ had been the case, $Y$ would have been |
| $X \mid\!\sim_A Y$ | the same, read as a consequence relation at the state $A$ |
| KLM | Kraus, Lehmann and Magidor (1990), the axioms for such relations |
| **Cut** | from $X \mid\!\sim Y$ and $X\wedge Y \mid\!\sim Z$, infer $X \mid\!\sim Z$ |
| **Cautious Monotony (CM)** | from $X \mid\!\sim Y$ and $X \mid\!\sim Z$, infer $X\wedge Y \mid\!\sim Z$ |
| **Strong centering** | if $X$ and $Y$ are both true, then $X$ □→ $Y$ |
| **Smoothness** | every $X$-point either is a best $X$-point or has a best $X$-point better than it. This is the job that Lewis's limit assumption does |

The procedure, in four steps:

1. **Reopen.** Remove the antecedent's variables from $A$, together with as much of what they rest on as needed. Keep everything else.
2. **Restate.** Put in the antecedent.
3. **Prune.** Drop every completion that breaks a law.
4. **Read off.** "Would" means true in all survivors. "Might" means true in some.

### 1.2 Derivation: the counterexample to Cautious Monotony

**Setup.** Rain $x$, sprinkler $s$, wet lawn $y$, gutters overflow $z$.

- Laws: $s \to y$, and $(x \wedge s) \to z$.
- The state $A$ contains $s$, and therefore $y$. It's silent on $x$ and $z$.
- The lawn's only ground is the sprinkler.

**Step 1: suppose $x$.** Rain is already open, so nothing is removed. You have $\{s,y\}$ and add $x$. The second law forces $z$. The only survivor is
$$(x, s, y, z).$$
So $x \mid\!\sim y$ and $x \mid\!\sim z$.

**Step 2: suppose $x \wedge y$.** Now both $x$ and $y$ get reopened. Leaving $y$ open means giving up $s$, because $s$ entails $y$. Nothing is left. Add $x$ and $y$ and keep what's lawful. The one case excluded is $s \wedge \neg z$, so the survivors are
$$(x,s,y,z),\quad (x,\neg s,y,z),\quad (x,\neg s,y,\neg z).$$
The last one fails $z$. So $x\wedge y \not\mid\!\sim z$.

**Conclusion.** $x \mid\!\sim y$ and $x \mid\!\sim z$, but $x \wedge y \not\mid\!\sim z$. Cautious Monotony fails. ∎

**In words:** supposing the wet lawn directly removes the reason it was wet, and the overflow depended on that reason.

### 1.3 Derivation: why no ranking of worlds can do that

Take any set of points with any "better than" relation. Let $m(X)$ be the best $X$-points, and let $X \mid\!\sim Y$ mean that every point in $m(X)$ satisfies $Y$.

**Claim.** If the relation is smooth, Cautious Monotony holds.

**Proof.** Suppose every point in $m(X)$ satisfies both $Y$ and $Z$. Take $u \in m(X\wedge Y)$.

- If $u \in m(X)$, then $u$ satisfies $Z$ and we're done.
- If not, smoothness gives some $v \in m(X)$ better than $u$. But $v$ satisfies $Y$, so $v$ is an $(X\wedge Y)$-point better than $u$. That contradicts $u$ being best. ∎

Section 1.2 breaks Cautious Monotony, so no smooth ranking gives those answers. Lewis's and Stalnaker's semantics are cases of this, so they can't either.

### 1.4 Derivation: dropping smoothness doesn't rescue the ranking

**Claim.** *Any* fixed ranking validates Cut, smooth or not.

**Proof.** Suppose every point in $m(X)$ satisfies $Y$. Take $u \in m(X)$. Then $u$ satisfies $X \wedge Y$. A better $(X\wedge Y)$-point would also be a better $X$-point, and there is none. So $m(X)\subseteq m(X\wedge Y)$. If everything in $m(X\wedge Y)$ satisfies $Z$, so does everything in $m(X)$. ∎

**The counterexample to Cut.** Variables $p, r, x, y$.

- Laws: $p \to y$, and $p, r, x$ can't all hold.
- The state contains $p$ and $r$, and therefore $y$ and $\neg x$.
- The only ground of $y$ is $p$. The grounds of $\neg x$ are $p$ and $r$ together.

*Suppose $x$.* You have to give up $p$ or $r$, but not both. That leaves two equally good options, $\{p,y\}$ and $\{r,y\}$. Adding $x$ gives two survivors:
$$(p,\neg r,x,y),\qquad (\neg p, r, x, y).$$
Both have $y$, so $x \mid\!\sim y$. They differ on $r$, so $x \not\mid\!\sim r$.

*Suppose $x\wedge y$.* Opening $y$ removes $p$. Then $r$ alone no longer forces $\neg x$, so $r$ stays. The only survivor is $(\neg p, r, x, y)$, so $x\wedge y \mid\!\sim r$.

Cut would give $x \mid\!\sim r$, and that's false. ∎

### 1.5 What they'll ask

**"Isn't this just your odd reading of 'and'?"**
Yes, and the theorem says so. If you treat $x\wedge y$ as one yes-or-no question, nothing is removed and the example goes away. The result is conditional on reopening each conjunct separately. Whether speakers do that is an empirical question, and Ciardelli, Zhang and Champollion (2018) is the kind of experiment that could test it.

**"How is this different from Pearl's interventions?"**
Pearl's $do(x,y)$ sets the lawn wet and leaves the sprinkler on, so the gutters overflow. For his recursive models, Galles and Pearl (1998) call the matching rule *composition*, and it holds. Reopening gives up the lawn's actual cause. They answer different questions: what the mechanism would do, and what your information still supports.

**"You lose strong centering. Isn't that bad?"**
It's a real cost. After a fair toss lands heads, "if I had tossed it, it would have landed heads" comes out false. Some people like that verdict. A Lewisian won't. Say that it's a commitment and don't call it a theorem.

**"How does this relate to Kit Fine?"**
"Counterfactuals without possible worlds" (2012) is the closest relative. You share the rejection of worlds. You differ in evaluating at an information state, in having grades as well as would and might, and in declaring what's held fixed.

**"Isn't the ordering hiding in 'what rests on what'?"**
The dependence is declared once, before any antecedent. A single fixed ordering would validate Cut, and Section 1.4 shows that it fails. So whatever structure is left, it isn't one ordering.

### 1.6 Weak spot

You haven't shown that the *graded* version (probabilities of the answers) can't be represented by some ordering. The paper leaves that open. Say so first.

---

## 2. Records and interference

**The claim.** "Interference between alternatives disappears exactly to the extent that something else could tell them apart. My framework takes that as the definition of the quantum-classical boundary, and derives the classification of allowed superpositions from it."

The first half is textbook physics. The second half is yours. Keep them apart when you speak.

### 2.1 Derivation: a record kills the fringes

Two paths, and an environment that ends up in $|e_0\rangle$ or $|e_1\rangle$:
$$|\Psi\rangle = \tfrac{1}{\sqrt2}\big(|0\rangle|e_0\rangle + e^{i\varphi}|1\rangle|e_1\rangle\big).$$

Project the particle on $|+\rangle = \tfrac{1}{\sqrt2}(|0\rangle+|1\rangle)$. The environment is left in $\tfrac12\big(|e_0\rangle + e^{i\varphi}|e_1\rangle\big)$. The probability is its squared length:
$$P(+) = \tfrac14\big(2 + 2\,\mathrm{Re}\,[e^{i\varphi}\langle e_0|e_1\rangle]\big) = \tfrac12\big(1 + |\gamma|\cos(\varphi+\delta)\big),\qquad \gamma = \langle e_0|e_1\rangle = |\gamma|e^{i\delta}.$$

The visibility is
$$V = \frac{P_{\max}-P_{\min}}{P_{\max}+P_{\min}} = |\gamma|.$$

- Identical environment states: $\gamma = 1$, full fringes.
- Orthogonal ones, meaning a perfect record: $\gamma = 0$, no fringes. Nobody has to read it.

The same thing in the reduced density matrix, at $\varphi=0$:
$$\rho = \tfrac12\begin{pmatrix}1 & \bar\gamma\\ \gamma & 1\end{pmatrix}.$$
The record multiplies the off-diagonal terms by the overlap.

### 2.2 Derivation: $V^2 + D^2 = 1$

How well can the best measurement tell $|e_0\rangle$ from $|e_1\rangle$? That's the trace distance, $D = \tfrac12\big\lVert\, |e_0\rangle\langle e_0| - |e_1\rangle\langle e_1| \,\big\rVert_1$.

The operator $M = |e_0\rangle\langle e_0| - |e_1\rangle\langle e_1|$ has trace 0 and rank 2, so its eigenvalues are $\pm\lambda$. From
$$\mathrm{Tr}\,M^2 = 2 - 2|\gamma|^2 = 2\lambda^2$$
we get $\lambda = \sqrt{1-|\gamma|^2}$, and $D = \lambda$. So
$$V^2 + D^2 = |\gamma|^2 + 1 - |\gamma|^2 = 1. \qquad ∎$$
This is for equal paths and a pure environment. With a mixed one it becomes $V^2 + D^2 \le 1$. The standard name is Englert's duality relation (1996).

### 2.3 Derivation: the eraser, in two lines

Take $\gamma = 0$ and measure the environment in $|e_\pm\rangle = \tfrac{1}{\sqrt2}(|e_0\rangle \pm |e_1\rangle)$. The particle is then left in $\tfrac{1}{\sqrt2}(|0\rangle \pm e^{i\varphi}|1\rangle)$, with fringes $\tfrac12(1\pm\cos\varphi)$. Add the two groups and the fringes cancel. So nothing changed in the past. You sorted the data.

### 2.4 Derivation: which superpositions are allowed

Give each path $s$ a signature $\sigma(s)$: the list of everything any record says about it. Group paths with equal signatures into classes $E_1,\dots,E_k$. Consider the claim "it went through exactly the paths in $T$, coherently."

- **$T$ is one whole class.** No record separates its members. Allowed.
- **$T$ is only part of a class.** It draws a line that no record draws. Rejected as over-specified.
- **$T$ meets two classes.** Some record separates two of its members, and by assumption that record stays reachable. The claim is contradicted at every refinement. Rejected.

**Count for $n$ paths.** One empty claim, $k$ allowed ones, $\sum_j (2^{|E_j|}-2)$ over-specified, and the rest pruned, out of $2^n$.

**Example.** Four slits with classes $\{a,b\}$ and $\{c,d\}$: $16 = 1 + 2 + 4 + 9$.

**Assumptions you must say out loud:** the records are complete, and they're persistent (they can't be erased later). If a record can be erased, it doesn't count as this kind of record.

### 2.5 Derivation: the Born and Lüders rules on this setup

Input: each path $p$ has an amplitude $K(p)$, and a set of paths has the vector
$$|T\rangle = \sum_{p\in T}K(p)\,|x(p)\rangle,\qquad W(T) = \langle T|T\rangle .$$

Suppose a record sorts the endpoints into groups $\Sigma_j$. Let $P_j = \sum_{x\in\Sigma_j}|x\rangle\langle x|$. Keeping only the paths that end in group $j$ is the same as applying $P_j$, because $P_j$ keeps exactly those terms of the sum:
$$|T\cap E_j\rangle = P_j|T\rangle .$$

The share of the weight is then
$$\frac{W(T\cap E_j)}{W(T)} = \frac{\langle T|P_j|T\rangle}{\langle T|T\rangle},$$
which is the Born rule, and the renormalized state is $P_j\rho P_j/\mathrm{Tr}(P_j\rho)$, which is the Lüders rule. ∎

**Be careful:** the squared modulus was put in when you set $W(T)=\langle T|T\rangle$. You didn't derive Born's rule from nothing. You showed that it's what restriction to a record looks like, *given* the path amplitudes. Say it that way every time.

In active space there's a second principle that agrees with the square. The square of the amplitude in 11.2 is the measure for which all events of a reference count alike. That's a match and no derivation.

### 2.6 What they'll ask

**"Isn't this just decoherence?"**
The math is. Decoherence tells you when the off-diagonal terms vanish. It doesn't say why one outcome happens. Your answer is that "the outcome" is only defined relative to a state that has the record. That's a philosophical claim, and it should be defended as one.

**"How is it different from relational quantum mechanics?"**
In Rovelli's view facts hold relative to a *system*. In yours they hold relative to a *body of information*, and you add a rule for which coherent claims are allowed.

**"What about Wigner's friend?"**
The friend's memory alone doesn't destroy the lab's coherence. A copy *outside* the lab does. Whether such copies always exist for a real lab is a physical premise that your paper leaves open. Don't claim more than that.

**"Does it predict anything new?"**
For ordinary experiments, no. It does say that size and mass never matter by themselves. If superpositions were found to fail at some mass with no record around, it would be wrong.

### 2.7 Weak spot

Persistence does a lot of the work. "What counts as a permanent record?" is the question to have your best answer for.

---

## 3. Bell's theorem

**The claim.** "The open entries can't be read as ordinary ignorance of values that were there all along, unless those values are contextual or measurement independence fails."

### 3.1 Derivation: the CHSH bound

Alice measures $A_0$ or $A_1$, Bob measures $B_0$ or $B_1$, and all results are $\pm1$. Suppose all four values exist at once. Then
$$S = A_0B_0 + A_0B_1 + A_1B_0 - A_1B_1 = A_0(B_0+B_1) + A_1(B_0-B_1).$$

One of $B_0+B_1$ and $B_0-B_1$ is 0 and the other is $\pm2$. So $S=\pm2$ every time, and averaging gives
$$|\langle S\rangle| \le 2 .$$

**Quantum value.** Use $|\Phi^+\rangle = \tfrac{1}{\sqrt2}(|00\rangle+|11\rangle)$ with $A_0=Z$, $A_1=X$, $B_0=\tfrac{Z+X}{\sqrt2}$, $B_1 = \tfrac{Z-X}{\sqrt2}$. On this state $\langle ZZ\rangle = \langle XX\rangle = 1$ and $\langle ZX\rangle = \langle XZ\rangle = 0$. The four terms are $\tfrac{1}{\sqrt2},\ \tfrac{1}{\sqrt2},\ \tfrac{1}{\sqrt2},\ -\tfrac{1}{\sqrt2}$, and the last one is subtracted. So
$$\langle S\rangle = \tfrac{4}{\sqrt2} = 2\sqrt2 . \qquad ∎$$

### 3.2 Derivation: why quantum mechanics stops at $2\sqrt2$

With $A_i^2=B_j^2=1$, squaring the operator gives
$$S^2 = 4 - [A_0,A_1][B_0,B_1].$$
Each commutator has norm at most 2, so $\lVert S^2\rVert \le 4+4 = 8$ and $\lVert S\rVert\le 2\sqrt2$. This is Tsirelson's bound.

### 3.3 The form you actually use

Fine's theorem (Arthur Fine, 1982): for this setup, the four pairwise tables come from one joint distribution over $(A_0,A_1,B_0,B_1)$ *if and only if* all the CHSH inequalities hold. So violation means there is no single table of hidden values.

**Only for two settings on each side.** Give each side five settings with fair signs. Let equal settings always agree, and let different ones have the correlation $-\tfrac14$. Every choice of two settings on each side passes all the CHSH inequalities. But one table for all ten would make $A_i=B_i=S_i$. Then the mean of $(\sum S_i)^2$ is $5+20\cdot(-\tfrac14)=0$, and a sum of five signs is odd, so its square is at least 1. Quantum mechanics gives exactly this table. So never say "CHSH holds, so the values could have been there." Say "for these four." (ChatGPT found the example. It's in the long paper now, after the Deflation Reductio.)

### 3.4 What they'll ask

**"So does your view beat hidden variables?"**
No. It rules out *noncontextual, measurement-independent* ones. Bohmian mechanics is contextual and survives. Your case against it is comparative.

**"Is your theory local?"**
The tables obey no-signaling: Alice's statistics don't depend on Bob's choice. "Local" has several meanings, so ask which one they mean.

---

## 4. Black holes

**The claim.** "The unitary calculation and Hawking's calculation hold different events on record. If the number of horizon edges shared between copies is on nobody's record, you sum over it, and the sum gives Page's curve."

### 4.1 Derivation: the two-copy purity

This is the one to be able to do on a whiteboard.

Light has $k$ states and the hole has $D$. Take a random pure state of both together, in dimension $N=kD$. You want the average of $\mathrm{Tr}\,\rho^2$, where $\rho$ is the state of the light.

**Step 1: the swap trick.** For any $\rho$, $\mathrm{Tr}\,\rho^2 = \mathrm{Tr}\big[(\rho\otimes\rho)\,\mathrm{SWAP}\big]$. *Check it with indices:* $\sum_{ij}\rho_{ij}\rho_{ji}$ on both sides.

**Step 2: average two copies.** By symmetry the average of $(|\psi\rangle\langle\psi|)^{\otimes2}$ is the normalized projector on the symmetric subspace:
$$\overline{(|\psi\rangle\langle\psi|)^{\otimes 2}} = \frac{\mathbb 1 + \mathrm{SWAP}}{N(N+1)} .$$

**Step 3: apply the test.** The test swaps the light only. The full swap is $\mathrm{SWAP}=\mathrm{SWAP}_{L}\otimes\mathrm{SWAP}_{H}$. You need two traces:

- With $\mathbb 1$: $\mathrm{Tr}(\mathrm{SWAP}_L)\cdot\mathrm{Tr}(\mathbb 1_H) = k\cdot D^2$.
- With SWAP: $\mathrm{SWAP}_L^2=\mathbb 1$, so $\mathrm{Tr}(\mathbb 1_L)\cdot\mathrm{Tr}(\mathrm{SWAP}_H) = k^2\cdot D$.

**Step 4: add.**
$$\overline{\mathrm{Tr}\,\rho^2} = \frac{kD^2+k^2D}{kD(kD+1)} = \frac{D+k}{Dk+1}. \qquad ∎$$

**Read it:**

| Case | Result | Meaning |
|---|---|---|
| $D\to\infty$ | $1/k$ | maximally mixed light, Hawking's answer |
| $k\gg D$ | about $1/D$ | limited by what the hole can still hold |
| $D=1$ (hole gone) | $1$ | pure light |

The first term in the numerator is "each copy has its own edge." The second is "both copies share one." They're equal at $k=D$, which is Page's time.

### 4.2 Derivation: a record ends unitarity

Unitary steps with one record $\{P_r\}$ in the middle give the operators $C_r = U_2P_rU_1$. If the value is left open, the map is $\rho\mapsto\sum_r C_r\rho C_r^\dagger$.

If that equaled $W\rho W^\dagger$ for a unitary $W$, every $C_r$ would have to be a multiple of $W$, since two Kraus sets for one map are linear combinations of each other. But $P_r$ has a kernel when at least two $P_r$ are nonzero, so $C_r$ isn't invertible. Contradiction. ∎

Include the system that keeps the record and it's unitary again: $\psi\mapsto\sum_r C_r\psi\otimes|r\rangle$ preserves lengths, because $\sum_r C_r^\dagger C_r=\mathbb 1$.

### 4.3 Derivation: how many states a hole has

Let a hole of mass $M$ have $W(M)$ states, number unknown. **Say the assumption first:** the number is finite, and all the states count alike. Between two far-away records the evolution is a unitary matrix $U$.

**Step 1: count both ways.** Add up $|U_{fi}|^2$ over all $W(M)$ states of the hole and all $W(M-E)$ states of the smaller hole with the quantum outside. Call the total $S$. The chance of giving the quantum off is the mean over beginnings, $e=S/W(M)$. The chance of taking it in is $a=S/W(M-E)$, if the law is the same backward. So
$$W(M)\,e = W(M-E)\,a .$$

**Step 2: the geometry.** Half a turn around the edge on each of the two sides costs $e/a = e^{-E/T}$ with $T=\hbar/8\pi M$. This is Hartle and Hawking's result, and it's an input.

**Step 3: put them together.** $\ln W(M)-\ln W(M-E)=E/T$, so $d\ln W = dM/T = 8\pi M\,dM/\hbar$, and
$$\ln W = \frac{4\pi M^2}{\hbar}+\text{const} = \frac{A}{4\hbar}+\text{const},\qquad A=16\pi M^2. \qquad ∎$$

**What you may claim:** how the number grows with the area. **What you may not:** the constant. Section 4.4 shows how the count ends. The argument is 't Hooft's. Yours is the reason why the evolution is unitary there: nothing is held between the two records.

### 4.4 Derivation: two legs, two horizons, and how the count ends

This is now in Paper II (Proposition 27) and in the black hole paper (Propositions 9 and 10). It answers two questions: "why start from a charged hole?" and "what's left at the end?"

**The legs.** A hole with mass $M$ and charge $Q$ has horizons at $r_\pm=M\pm\sqrt{M^2-Q^2}$. Split it into two legs with $m_\pm=\tfrac12(M\pm Q)$. Then
$$(\sqrt{m_+}\pm\sqrt{m_-})^2 = m_++m_-\pm2\sqrt{m_+m_-} = M\pm\sqrt{M^2-Q^2} = r_\pm . \qquad ∎$$

| Case | Legs | Horizons |
|---|---|---|
| Cold, $Q=M$ | one leg only | both at $M$ |
| Charged | unequal | two radii |
| Schwarzschild, $Q=0$ | equal, of opposite charge | $2M$, and the inner one cancels to $0$ |

So Schwarzschild is the balanced case, and the inner horizon is there with radius zero. String theorists have had the same picture since 1996, as equal numbers of branes and antibranes (Horowitz, Lowe and Maldacena; Danielsson, Güijosa and Kruczenski; Saremi and Peet).

**One event.** In active space every place between the two horizons is a reference, and a reference pairs null lines into events. The two horizons are null lines, and they're one pair for every place between them. No two of these places share another pair. That's all "a black hole is one event" says. It's exact, and it's for a hole *without spin*.

**The count.** An area is itself a number of relations: on average there are $\Lambda=A/4\hbar$ of them at spheres smaller than $A$. Assume that relations are independent, and that a relation inside is what joins the two sides of the calculation.

*Step 1.* A set of $n$ independent relations weighs $\Lambda^n/n!$. So everything behind the sphere $A$ adds up to $\sum_n\Lambda^n/n!=e^{\Lambda}$.

*Step 2.* Coming from outside, the two sides meet at the first relation inside. If it lies between $\Lambda$ and $\Lambda+d\Lambda$, whatever is behind it is free, so this case counts $e^{\Lambda}d\Lambda$.

*Step 3.* Add up the cases:
$$W=\int_{A_-}^{A_+}e^{A/4\hbar}\,\frac{dA}{4\hbar}=e^{A_+/4\hbar}-e^{A_-/4\hbar}. \qquad ∎$$

**In words:** $W$ is the number of sets of relations with at least one inside. The "$-1$" of a neutral hole is the one empty set. A hole without any relation is no hole.

| Case | $W$ |
|---|---|
| Cold, $A_-=A_+$ | $0$ |
| Large | $e^{A_+/4\hbar}$, the rest is far too small to matter |
| Neutral, $A_-=0$ | $e^{4\pi M^2/\hbar}-1$, which goes to $0$ with the mass |
| Three dimensions, no spin, exact | $e^S-2+e^{-S}$ with $S=A_+/4\hbar$, which also goes to $0$ |

**What you may claim:** the count goes to zero at the end wherever it's known exactly, and in four dimensions under two assumptions: relations are independent, and relations inside join the two sides. The first is the same assumption that gives Einstein's equations in the count paper. So $W_0=1$ no longer has to be put in by hand. **What you may not:** the size of the "$-1$" as a fact, or the count as proved. Three sums found by others test it. The nearly cold hole and the hole in three dimensions agree exactly. Two-dimensional gravity agrees very closely when the law of gravity changes slowly, and is off by a quarter near the lowest mass when it changes fast.

### 4.5 Derivation: how long a hole needs

This is Proposition 9(f). It gives the scrambling time without choosing a starting surface by hand.

**Where the light starts.** Let $x$ relations lie between the light and the edge. The two areas differ by $4\hbar x$, and $S=A_+/4\hbar$. So close to the edge
$$\Big(\frac{r}{2M}\Big)^2 = 1+\frac{x}{S} \quad\Rightarrow\quad \frac{r}{2M}-1\approx\frac{x}{2S}.$$

**How long it takes.** Write $r^*=r+2M\ln\lvert r/2M-1\rvert$. Light going out keeps $t-r^*$, and whatever falls in with the speed of light keeps $t+r^*$. Count time by $t+r^*$, which is "when did light fall in." Between the crossing and the radius where $r^*=0$, about $2.6M$, it moves on by
$$\tau(x) = -2r^* = -4M-4M\ln\frac{x}{2S} = 4M\Big(\ln\frac{2S}{x}-1\Big). \qquad ∎$$

**Read it:**

- $x=1$ is the least that the count can tell from none. For a hole as heavy as the Sun, $\tau(1)=708\,M=3.5$ milliseconds.
- That place is $4M\sqrt{x/2S}$ outside the edge, which for $x=1$ is $0.80$ Planck lengths for every mass.
- $x$ grows by the factor $e$ in the time $4M=\hbar/2\pi T$. That rate is the known bound on chaos.

**What you may claim:** where the light starts. **What you may not:** the time itself. It's Hayden and Preskill's, and Sekino and Susskind's.

### 4.6 What they'll ask

**"We already have this from replica wormholes. What's new?"**
Not the sum, its weights or the curve. Those are from Penington, Shenker, Stanford and Yang, and from Almheiri and coauthors. New is the *reason* for the sum, and a rule for which observer uses which sum.

**"Why should you add the ways to share an edge, and with those weights?"**
Because the copies are alike and nothing tells them apart. A state that treats every basis alike and doesn't change when the amplitudes are permuted is unique, and it gives all ways the same weight (Proposition 4). You no longer have to borrow the weights.

**"Is this one black hole or an average over many?"**
One, if its state is like one drawn at random. If the exchange changes nothing for any number of copies, all copies are in the same pure state, and what's open is which (Proposition 5). An average over many different holes gives Hawking's curve. What isn't shown is that the law of a given hole leads to such a state. Say that too.

**"Isn't this the final-state proposal?"**
The mathematics is the same as in Horowitz and Maldacena, and Lloyd and Preskill. What's added is why the map comes last: an event is held where it happens, and the two sides can only meet behind it.

**"Then can somebody inside signal out?"**
Only to someone outside who already knows the exact state of that one hole. Anyone who knows just the geometry sees nothing (Proposition 7(b)). Say this before they do.

**"String theory has had a neutral hole as equal branes and antibranes since 1996. What's new?"**
Not the picture. Say so at once, and name them. New, as far as a search showed, is a count of the states of a neutral hole with a term for each horizon. Also new is the reason: which metric is the ground and which is only a limit.

**"Why do all areas count alike?"**
Because an area is a number of relations, and independent relations don't care where they sit. Then do the three steps of 4.4.

**"What does 'a black hole is one event' mean?"**
The two horizons are one pair of null lines for every place between them. Add at once that "event" here isn't a point of spacetime.

**"Real holes spin."**
Then the null lines sit at the static limits and not at the horizons, so the picture doesn't carry over as it is. The count is for round holes only.

**"So charge isn't real?"**
It is. The maps that change it lead to another solution of the equations, and not to another observer in the same spacetime. What charge and acceleration have in common is what they're relative to: something held at infinity.

**"What happens in the last step?"**
A hole without mass has no states, and "no hole" counts one. So the last quantum leaves the state without a hole, and the light is pure.

**"How long until the information is back out?"**
Once half of the hole is gone, not before about $4M\ln S$ after something fell in (4.5). Light that was already more than one relation outside the edge when the thing fell past it was no part of the hole any more, so it holds no trace of the thing beyond its weight. Then the light has to come out too, and that's the slower half. A hole as heavy as the Sun gives off about one photon or graviton in 31 milliseconds, against 3.5 for the first step. Both halves are in the paper now, under "How soon what fell in comes out".

**"Whose refinements count?"**
Everyone's. A trace counts wherever it is, also behind a horizon.

**"Renner and Wang?"**
They trace the paradox to a missing reference. That's your nearest neighbor. Read it closely before you give any talk on this.

### 4.7 Weak spots

1. **Independence.** The whole count rests on relations being independent and on relations inside joining the two sides. Neither is proved. If they ask what would break it, say: any pull or push between relations.
2. **What has just fallen in.** The old worry, that a record kept inside would shrink the count, is answered in the paper (Proposition 9(e)): the values of the event share the sets among them, and none is lost. The room for it takes an age of about $4M\ln S$ (4.5). **Know this one:** when something falls into an *old* hole, it adds relations, and they have no room at first. They can't count for the light that has already left, because nothing that happens at the hole can change that light any more. So for the light that is out at some moment, count the hole as it was $4M\ln S$ earlier. That's an answer and not a gap in the argument. The surface in Penington's calculation lies about that far back in time as well.
3. **The size of the "$-1$".** The count gives one, and three dimensions give two. It belongs to Planck's scale. Lean on the zero at the end, which holds in every exact sum.
4. **Spin.** The one-event picture and the count are for holes without it. With spin each horizon has a clock of its own.
5. **The rule came after the answer.** Explaining a known sum counts for less than predicting an unknown one.

*Fixed since the first version:* the paper now says that an event inside can show outside, the refuting test says "nobody", and the claim is how the count grows and not the number itself. The clash between the two meetings is answered, and "all areas count alike" is now derived from independent relations. It also states how long a hole needs, it says that what has just fallen in doesn't count yet for light that has left, it says why a plus stays a plus after one trip around the closed space, and it names the string theorists who had the balanced pair first.

---

## 5. The galaxy law

**The claim.** "Put each galaxy on a closed three-sphere whose volume is held. The potential of a point mass becomes $\cos2\chi/\sin\chi$. Seen in the flat picture, this gives flat rotation curves from the visible matter, with one constant for all galaxies."

**Or shorter, without a held volume (5.8).** "Every star of a galaxy is a straight line through one point of a flat four-dimensional space. Ordinary gravity between two such lines is exactly my function."

### 5.1 Derivation: the potential, in five lines

On the unit three-sphere a function of the angle $\chi$ alone has
$$\Delta f = \frac{1}{\sin^2\chi}\frac{d}{d\chi}\!\left(\sin^2\chi\,\frac{df}{d\chi}\right).$$

Put $f = g/\sin\chi$. The first-derivative terms cancel and you get $\Delta f = (g''+g)/\sin\chi$.

The equation with the volume held is $(\Delta+3)f=0$ away from the mass (5.2 shows why it's 3). So
$$g''+4g=0 \quad\Rightarrow\quad g = a\cos2\chi + b\sin2\chi .$$

Opposite points are the same point, so $f$ has to be unchanged under $\chi\to\pi-\chi$. That kills the sine. Newton's law near the mass, $f\to1/\chi$, sets $a=1$:
$$F_3(\chi)=\frac{\cos2\chi}{\sin\chi}. \qquad ∎$$

### 5.2 Derivation: where the 3 comes from

At a moment of rest Einstein's constraint is $R = 16\pi\rho + \text{const}$. When the volume is held, the constant is free: it's the Lagrange multiplier. Write the metric as $e^{2\phi}$ times the round one. In three dimensions
$$R = e^{-2\phi}\big(6 - 4\Delta\phi - 2|\nabla\phi|^2\big) \approx 6 - 12\phi - 4\Delta\phi .$$
So to first order
$$(\Delta + 3)\,\phi = -4\pi\rho + \text{const}.$$
The 3 is the curvature term of the unit sphere. ∎

**Two more ways to get the 3.** It is $2^2-1$, with the 2 the spin of gravity (5.8). And it is three times the curvature of closed space. In any universe with closed space whose matter is at rest, the potential obeys $(\Delta+3K)\Phi=4\pi Ga^2\rho$ with $K=1$, whatever the size $a$ of space does. That's a textbook equation of cosmology (Wayne Hu, *Covariant Linear Perturbation Formalism*, 2004, equation 32, up to signs). So a cosmologist knows your equation already.

### 5.3 Derivation: from the potential to a flat curve

The potential is $-(GM/\ell)F_3(\chi)$, and the picture's radius is $R=\ell\tan\chi$. Write $t=R/\ell$. To first order the circular speed is
$$v^2 = \frac{GM}{\ell}\,U,\qquad U = -\tan\chi\,F_3'(\chi).$$

Differentiate:
$$F_3' = -\frac{2\sin2\chi\sin\chi+\cos2\chi\cos\chi}{\sin^2\chi}.$$

Substitute $\sin\chi = \tfrac{t}{\sqrt{1+t^2}}$ and $\cos\chi=\tfrac{1}{\sqrt{1+t^2}}$. The numerator becomes $\tfrac{1+3t^2}{(1+t^2)^{3/2}}$, and
$$\boxed{\,U(t)=\frac{1+3t^2}{t\sqrt{1+t^2}}\,}$$

- **Small $t$:** $U\to1/t$, so $v^2\to GM/R$. Newton.
- **Large $t$:** $U\to3$, so $v^2\to 3GM/\ell$. Flat.
- **A real disk** ends a little lower. Infinity in the picture is a place on the leaf, so out there the leaf still knows how the matter is spread. The 3 becomes a number $C$, and for a thin ring at the angle $\chi'$ it is $3-\tfrac34\sin^2\chi'+\dots$ In your galaxies that takes about 1% off the speed, and 3% at most.
- **In between:** the lowest value is $U(1)=2\sqrt2\approx2.83$, about 6% under 3. In speed that's about 3%.

### 5.4 Derivation: the link to modified dynamics

At large radius $a = v^2/R$, so
$$a^2 = \frac{9G^2M^2}{\ell^2R^2} = \underbrace{\frac{9GM}{\ell^2}}_{a_0}\cdot\frac{GM}{R^2}.$$
That's the deep form of Milgrom's law, $a^2=a_0\,g_N$, and it also gives $v^4 = a_0GM$, the Tully-Fisher relation. For $a_0$ to be the same for every galaxy, **$M/\ell^2$ has to be the same for every leaf**. Paper III assumes that. Paper IV gives a reason for it (Section 2.3): if Hubble's law is the other end of the same function, two galaxies that see each other at one redshift and one distance must have the same $M/\ell^2$.

With $y=g_N/a_0 = 1/(9t^2)$ the law is exactly
$$\frac{a}{g_N} = \frac{1+\frac{1}{3y}}{\sqrt{1+\frac{1}{9y}}},$$
which goes to 1 for large $y$ and to $1/\sqrt y$ for small $y$.

### 5.5 What they'll ask

**"So it's MOND with extra steps."**
Turn this one around. For one isolated point mass the rotation curve *is* a MOND interpolation function, and that's the result. MOND puts its function in by hand. Here it comes out of Einstein's equations on a closed leaf that keeps its volume.

For a whole galaxy the two are different formulas. MOND's rule acts on the total pull, and the leaf adds up the stars one by one. They still land together. With the same matter and the same constant, the outer speeds of 132 galaxies typically differ by 2.3%. In km/s the two are 5.8 apart, and each misses the data by about 23.

There's a neat way to say how they're related (Paper III, after Proposition 7). **MOND's rule with your function in it is your law with a separate leaf for every radius,** each sized by the gravity of the visible matter there. So the real question is whether a galaxy has one leaf or one for every radius. The data don't decide that yet: galaxies with a lot of gas lean toward one for every radius, and the others slightly toward a single leaf. Why every radius should have its own is not derived, so say that first.

Two more things MOND doesn't have:

- **Newton for small systems.** The law is linear. A pull from outside that is the same all over a galaxy does nothing to it, and only tides do. MOND has an external field effect. Planets and wide binaries stay Newtonian, where MOND expects wide pairs to be about 20% faster. That's where data can tell the two apart. Two analyses of Gaia disagree so far, and yours sides with the Newtonian one.
- **Field equations.** Einstein's, with a held volume, in time as well.

Then say what goes in, before they do: the held volume (or the straight lines of 5.8), one mass per area for every leaf, and that a path in our space is bent as by the pull on the leaf (5.7). That all leaves share one follows in Paper IV, if Hubble's law is the other end of the same function (5.4). Its size comes from lensing, not from fitting the curves. So the *shape* of MOND's law is derived, and its *scale* is measured. If someone presses, that's the honest edge of "first principles".

**"Your $a_0$ is too big."**
Compare like with like. With one set of star weights (0.5) your galaxies give $1.48\times10^{-10}\ \mathrm{m/s^2}$. The law gives 1.56 where the curve is lowest and 1.75 on its plateau, so it's 5 to 18 percent high. The usual 1.20 comes with a systematic error of 0.24, and with heavier stars (0.7) your own galaxies give 1.22. It's in Paper III, Section 3.12.

**"Which one fits better?"**
They're even. Errors in km/s on the 1,079 outer speeds of 132 galaxies, with the star weight 0.5 and with the same matter for both:

| How it's counted | Your law | Empirical relation |
|---|---|---|
| every speed once, both constants from light | 22.9 | 22.3 |
| the same, with one speed of each galaxy given | 9.2 | 8.8 |
| every galaxy once, both constants from light | 20.7 | 21.6 |
| the same, with one speed given | 8.4 | 8.5 |
| every speed once, both constants from the curves | 22.9 | 21.1 |

With the constants from light the error bars of the ratio include one in every row. With the constants from the curves the empirical relation is a little ahead. So say: "The data don't decide between them yet."

**Don't use the 8.4 against 10.1.** Up to R1512 Paper III had that in "Galaxy by galaxy" and called it a ratio of 0.84. It compared two kinds of gas and not two laws. Your law got a smooth fit of the gas, and the empirical relation got the gas with all its bumps. With the same gas for both the ratio is 0.99 (0.92 to 1.06), and your law is the closer one in 67 of the 132 galaxies, not in 80. The paper now says it in one sentence: "So once the size of a galaxy is known the two laws do equally well." If you find the claim anywhere that the leaf does better galaxy by galaxy, it's wrong.

**"What about clusters, the CMB and the Bullet Cluster?"**
Those are the standard objections to any theory without dark matter. Unless you have a calculation, say "not addressed yet."

**"Einstein's static universe was unstable. Isn't yours?"**
His could do two things: change its size, and clump. Yours can't change its size, because its volume is held. Matter can still clump, as it does in Newton's theory. In fact it has to. On a closed leaf you can balance bodies at rest, four at right angles for example, but no such balance is stable (Paper III, Subsection 3.2). So nothing in a galaxy can stand still, and nothing does. It turns.

**"How do you prove that for any number of bodies?"**
There are nine ways to change the shape of a leaf without changing its volume. Do each of them to all the bodies at once and take the second derivative of the energy. For every pair of bodies the nine add up to a negative number, $-\frac{2G}{\ell}\,m_am_b\,(3-3p^2+2p^4)/\sqrt{1-p^2}$, with $p$ the cosine of the angle between the two. So at least one of the nine goes downhill. *Example:* four equal bodies at right angles come apart at the rate $\gamma^2=6\,Gm/\ell^3$. *Limit:* it's about bodies at rest that only their pulls hold. It says nothing about a disk that turns.

**"Did you see the data first?"**
Yes, the law took its form with SPARC in view. That's why the test on other galaxies is fixed in advance. It's your most important next step.

### 5.6 Weak spots

Four things are put in: the held volume (or the straight lines of 5.8), one mass per area for all leaves, that a path in our space is bent as by the pull on the leaf, and reading a galaxy's *density* from its picture point by point. The third hides in 5.3, where $v$ is the speed on the leaf. It's the one to raise first, and 5.7 has it in full. The last is the least motivated. Without it the fit gets clearly worse if the gas reaches out as SPARC's curves say (35.7 km/s against 22.9), and only a little worse if the gas is smooth (25.4). And there is a space on which it isn't needed at all (5.9). There is one hint in its favor. Only with that reading do the leaf and MOND's rule agree on a whole galaxy. If every ring of the picture keeps its mass instead, they part by 27 km/s. With a leaf for every radius this input isn't needed at all, and the fit is about as good (23.2).

### 5.7 Derivation: one galaxy already needs a cosmological constant of its own

Paper IV opens with this now (Proposition 1). Leading with it was your idea (Entries 1191 and 1192, and before them 1172). It assumes no closed sphere and no other galaxy.

**The claim.** "Suppose that gravity at rest is Einstein's, that free bodies follow the straight lines of the space we survey, and that the visible mass is all the mass. Then a galaxy has a cosmological constant of its own, about ten billion times the usual one or more."

**Step 1.** Take a second ruler with the same straight lines, alike in all directions, and equal to ours at the center. It can differ from ours only by one constant $K$ (Beltrami):
$$h=\frac{dR^2}{s^4}+\frac{R^2d\Omega^2}{s^2},\qquad s^2=1+KR^2 .$$

**Step 2.** This $h$ has the scalar curvature $6K$. Einstein's equation at rest and without matter says that the scalar curvature is $2\Lambda$. So $K=\Lambda/3$.

**Step 3.** Write the potential of a mass as $\Phi=\varphi/s$. Outside the mass the law is $s^2\varphi''+2\varphi'/R=0$, so $\varphi'$ is a multiple of $s^2/R^2$. Newton near the mass fixes the multiple:
$$\varphi'=\frac{GM\,s^2}{R^2},\qquad \varphi=-\frac{GM}R+\tfrac13\Lambda\,GM\,R .$$
A constant could be added to $\varphi$. Leave it out, and say so: with it the speed would grow without end.

**Step 4.** On a circle $V^2=Rs^2\,\Phi'$. With $\Phi'=\varphi'/s-KR\,\varphi/s^3$ this is $\frac{GM}{Rs}(1+3KR^2)$, so
$$V^2=\frac{GM}R\,\frac{1+\Lambda R^2}{\sqrt{1+\Lambda R^2/3}}. \qquad ∎$$

**Read it.**

- **Small $R$:** Newton.
- **Large $R$:** $V^4\to3\Lambda(GM)^2$. That's Tully and Fisher's relation if $\Lambda M$ is the same for all galaxies.
- **At $R=1/\sqrt\Lambda$** the speed already has its far value. So the length of the constant is the radius where the curve turns flat.
- It's the formula of 5.3, with $t=R\sqrt{\Lambda/3}$. Your closed leaf comes out at the end, as one of the two spaces that complete the picture. The other is the full three-sphere.

*Example.* Our galaxy has $6.0\times10^{10}$ solar masses and a flat speed of 217 km/s. That gives $\Lambda=1.2\times10^{-41}$ per square meter, against $1.2\times10^{-52}$ in cosmology, and $1/\sqrt\Lambda=9.5$ kpc.

**"That would tear the galaxy apart."**
It would if it acted alone. Here space is at rest, and what holds its volume brings a pressure with it. For the two together $\rho c^2+3p=0$, so they neither pull nor push.

**"By which ruler do you read the speed?"**
By our own, the flat one. Gravity's ruler tells only how strong the pull is. $V^2/R$ is that pull, and a star answers it in our space.

**"Isn't a star free on the leaf?"**
If it were, it would circle at $s$ times that speed, and the curve would rise without end. The galaxies exclude that by far, with 149 km/s against 23. And in our own galaxy you don't need a Doppler shift, because we see the stars move sideways and know how far away they are:

| kpc from the center | 8 | 15 | 20 | 25 |
|---|---|---|---|---|
| the law | 219 | 196 | 191 | 190 |
| free on the leaf | 235 | 242 | 265 | 297 |
| measured | 229 | 217 | 201 | 198 |

**"And light?"**
Light too. It's bent in our space by twice the pull. A ray that ran freely on the leaf would bend half as much. Then galaxies as lenses and galaxies as wheels would ask for two different constants, 9 and 35.

**"So stars look as far away as they are?"**
Yes. Rods, lamps, speeds and light all go by one ruler, ours. That's what Michelson and Morley need as well.

**"Isn't it MOND?"**
For one point mass the curve is a law of that type. Two things differ: it's linear, and it comes from a curvature.

**Weak spot.** In general relativity one geometry gives both the pull and the paths. Here the pull comes from the leaf, and the paths are in our space. That's a premise. Raise it before they do, and then say that it was tested: the galaxies and our own both ask for it. The other weak spot is the third premise. That the visible mass is all the mass is the hypothesis and not a result.

### 5.8 Derivation: your function in two lines

*Paper III, Proposition 10(e).* That a mass is a straight line of space, with its distance as a sine, is yours from June 3, 2026. That Einstein's equations act among such lines in flat four-space is yours from early August. The second line below is new since December 29.

**The claim.** "Every star of a galaxy is a straight line through one point of a flat four-dimensional space. Between two such lines ordinary gravity gives exactly $\cos2\chi/\sin\chi$. The 2 is the spin of gravity."

**Step 1.** Take two lines through the origin at the angle $\chi$. Go out to the distance $\ell$ on the second. From there the first line is $\ell\sin\chi$ away. So Newton's potential is $-GM/(\ell\sin\chi)$.

**Step 2.** For bodies in motion gravity has a factor. In relativity it is $2\gamma^2-1$, with $\gamma$ the pairing of the two four-velocities. Here the two directions pair to $\cos\chi$, and the factor is $2\cos^2\chi-1=\cos2\chi$. Multiply:
$$\Phi=-\frac{GM}\ell\,\frac{\cos2\chi}{\sin\chi}. \qquad ∎$$

**Why it's the spin.** Light has spin one, and its factor is $\gamma$, here $\cos\chi$. A scalar field has the factor 1. A field of spin $n$ has $\cos n\chi$.

**Check it with 5.1.** Put $g=\cos n\chi$ into $\Delta f=(g''+g)/\sin\chi$. You get $\Delta f=-(n^2-1)f$. For gravity the number is 3.

*Example.* Turn the angle into a speed and you have two rockets that pass each other: $\cosh2y/\sinh y$, with $y$ the rapidity. It's one function, once for bodies with a velocity between them and once for stars with an angle between them.

**It's the leaf of held volume.** Move each sphere about the point a little, by lengths of the order $GM$. Then the whole metric is
$$(1+2\Phi)\,dr^2+(1-2\Phi)\,r^2d\Omega^2 .$$
That's the static form of 5.2, with the way outward in the place of time. So nothing has to hold the volume.

**"Why four dimensions, and why are they all alike?"**
Because an event is a pair of opposite unit vectors in $\mathbb C^2$, and $\mathbb C^2$ is a flat space of four dimensions. A pair of opposite points is a line through the origin.

**"Isn't that just Wick rotation?"**
The step from a rapidity to an angle is, and it's known for gravity (Miller and White 2012†). What's new is that a galaxy uses it, and that it equals Einstein's law on a closed leaf that keeps its volume.

**"Do the data know about the 2?"**
Leave the spin free, and ask for the value at which light and orbits give one constant. It's 1.98, with 1.77 to 2.18. A second computation with other code gives 1.96, with 1.7 to 2.2.

**Weak spot.** Why gravity acts between the lines in that space, and what the distance $\ell$ from the point is. Both are put in. Say this first.

### 5.9 Derivation: every star a center

**The claim.** "There is a space in which my law is just Newton's pull plus a constant one, and every star can be its own center."

**Step 1.** Stretch the leaf until its circles are as long as they are in the picture. You get the hyperbolic space with $R=\ell\sinh\sigma$.

**Step 2.** Let a mass pull with $\frac{GM}{R^2}+\frac{3GM}{\ell^2}$. On hyperbolic space a circle of the radius $\sigma$ has the curvature $\coth\sigma/\ell$. So a body on it has
$$V^2=\ell\tanh\sigma\Bigl(\frac{GM}{\ell^2\sinh^2\sigma}+\frac{3GM}{\ell^2}\Bigr)=\frac{GM}\ell\,\frac{1+3\sinh^2\sigma}{\sinh\sigma\cosh\sigma}.$$

**Step 3.** Write $t=\sinh\sigma$. That's the formula of 5.3. ∎

**Read it.** On this space even the largest circle still bends by $1/\ell$, and so a constant pull holds the curve flat. And since every place is like every other, you can add up the stars one by one.

**Weak spot.** It fits the outer speeds nearly as well as the leaf (24.5 against 22.9 km/s) and the shape of single curves less well (11.9 against 9.2). Light and orbits agree less well on the constant, too. Don't lead with it.

### 5.10 Derivation: your law in Newton's words

*Paper III, Subsection 3.2.*

**The claim.** "Write my law the way Newton would. You get his equation with a second density beside the visible one. Near a body it adds to the pull, far away it takes back what it gave, and all of it together is exactly minus the body's mass."

**Step 1.** Take $(\Delta+3/\ell^2)\Phi=4\pi G\rho$ and move the 3 to the other side. That's Poisson's equation with the density $\rho+\rho_2$, where $\rho_2=-3\Phi/(4\pi G\ell^2)$.

**Step 2.** The potential of a body is $-(Gm/\ell)\cos2\chi/\sin\chi$. Inside $45^\circ$ it's negative, and the second density is positive. Outside it's positive, and the second density is negative.

**Step 3.** Add it up with Gauss's law. Out to the angle $\chi$ the second density holds
$$m\,\bigl[\cos\chi\,(1+2\sin^2\chi)-1\bigr].$$
That's most at $45^\circ$, where it is $(\sqrt2-1)\,m$, and it's $-m$ at $90^\circ$. ∎

**Why exactly $-m$?** Space is closed. No flux gets out, so everything has to add up to zero. At a right angle the pull of a body ends.

**"How much dark matter is that?"** At most $0.41\,m$, on the leaf. In the flat picture it's $1.83\,m$ inside $R=\ell$, because the ruler doubles the pull there.

**"So far out it pushes, like dark energy?"** No. The second density is negative out there, but the pull stays inward all the way to the equator. Don't say that it pushes.

**"Then why doesn't the curve fall beyond $45^\circ$?"** Because the circles on the leaf stop growing. Near the equator an orbit is almost a free path, and it needs hardly any pull.

**Weak spot.** Most of the halo is the ruler. So most of it rests on the premise on paths (5.7).

### 5.11 Derivation: what matter does to the lines

*Paper III, "The radial fibers".*

**The claim.** "In my picture gravity isn't a force on a sphere. The sphere is one of a stack, straight lines run through the stack, and matter bends them. The pull is that bending."

**Step 1.** Let each sphere bend evenly, by $1/\ell$ everywhere. Let the lines cross at right angles, and let $N$ be the gap to the next sphere, compared with the gap without matter.

**Step 2.** Put that into Einstein's equations in four dimensions. One of them is $\Delta N=4\pi G\rho N+3(1-N)/\ell^2$.

**Step 3.** For little matter write $N=1+\Phi$: $(\Delta+3/\ell^2)\Phi=4\pi G\rho$. That's the law of the galaxies. ∎

**Read it.** A line is bent along the leaf by $-\nabla\ln N$, so $V^2/R$ is the bending of a line. The gap between two leaves and the rate of clocks are one function.

**"Where does the 3 come from this time?"** It's three times the curvature of space (5.2). A cosmologist has the same equation for a closed universe with matter at rest.

**"Is it exact?"** For one body, yes, down to where the leaves meet, which is just outside its Schwarzschild radius. For many bodies it holds as long as gravity is weak, and in a galaxy that's a part in a million.

**"And smooth matter at rest?"** Take the three exact equations together and you get $\rho\,dN=0$: matter at rest that no stress holds can only sit where the gap doesn't change. That's of second order, so the law of the galaxies stands. It's the statement of 5.5 again. Nothing in a galaxy stands still.

**Weak spot.** Even bending is put in. So is Einstein's equation for a space whose fourth direction is not time. And with two bodies a stack of evenly bent spheres exists to first order only. Beyond that just the mean bending can be kept, and the pulls between the bodies shear the leaves. What the shear is can be said exactly. Keep the mean bending $3/\ell$, and write $\sigma_{ij}=K_{ij}-h_{ij}/\ell$. Matter at rest has no momentum along the leaf, so Codazzi's equation gives the shear no divergence, and its curl is the magnetic part of the curvature.

### 5.12 Derivation: if the only body is a shell that turns, does it turn?

*Paper II, after Proposition 24. The thought experiment is yours. Entry 244 of your log (October 10, 2026) has the shell that "sets the inertial frame" once it is heavy enough, and Entry 772 (December 17) says of a shell with nothing outside: "maybe it disallows it to apparently rotate at all". The calculation is of December 30.*

**Step 1.** In flat space people answer with Brill and Cohen†: the frames inside follow the shell by $\frac43GM/Rc^2$ of its turn.

**Step 2.** That answer uses a frame at infinity. Ask what holds it.

**Step 3.** On a closed leaf nothing is at infinity. Let matter turn slowly at the rate $\Omega$, and let $\omega$ be the rate at which the frames of inertia turn. Then
$$(\sin^4\!\chi\,\omega')'=\frac{16\pi G\ell^2}{c^2}\,\rho\,\sin^4\!\chi\,(\omega-\Omega),$$
and matter is the only source.

**Step 4.** With one thin shell $\sin^4\!\chi\,\omega'$ is zero on both sides of it. So $\omega$ is one number everywhere, and the jump at the shell makes that number $\Omega$. The frames turn with the shell, all of them. So nothing can tell that it turns. ∎

**Step 5.** Put a second shell on the leaf. Now the two turn against each other, and what passes between them is $\Omega_a-\Omega_b$ over the sum of three weights: one for each shell and one for the empty space between them. Make the outer shell heavy and the inner one light, and Brill and Cohen's $\frac43GM/Rc^2$ comes back.

**Read it.** Only turns against something mean anything on a closed leaf. That much is known for closed universes (Lynden-Bell, Katz and Bičák 1995†). What's new is the law on the leaf of held volume.

**Weak spot.** It's to first order in the speeds. And it leaves open what balances a galaxy that turns on its own leaf. The field that holds the volume has no flow, so it can't be that. Say so first.

---

## 6. Einstein's equations from counting

**The claim.** "If every observer finds the same simple law at the observer's own place, that alone gives all ten equations."

### 6.1 Derivation

Take an observer with velocity $u$ at an event. Look at the space made of the geodesics leaving at right angles to $u$. It has no extrinsic curvature at that event.

**Step 1.** Gauss's equation then says that the scalar curvature of that space is
$$R^{(3)} = 2\,G_{\mu\nu}u^\mu u^\nu .$$

**Step 2.** The law at rest is $R^{(3)}=16\pi\,T_{\mu\nu}u^\mu u^\nu$. So
$$\big(G_{\mu\nu}-8\pi T_{\mu\nu}\big)u^\mu u^\nu = 0\quad\text{for every timelike unit } u.$$

**Step 3.** Let $S_{\mu\nu}$ be the bracket. $S(u,u)$ is quadratic in $u$ and vanishes on an open set of directions, so it vanishes for all vectors. Then
$$S(u,w) = \tfrac12\big[S(u+w,u+w)-S(u,u)-S(w,w)\big]=0 .$$
So $S_{\mu\nu}=0$, which is $G_{\mu\nu}=8\pi T_{\mu\nu}$. ∎

### 6.2 What's yours and what isn't

Steps 1 to 3 are known geometry. What's yours is where the law at rest comes from: relations between bodies, counted in whole numbers. That's the part to practice explaining, because that's where the questions will go. "Why whole numbers?" "Why that weight?" "What does the count add?" The last one is 6.3.

**On a napkin.** "Three bodies, one line out of each and one line into each: there are two networks. Put in a fourth body as a probe, and there are nine. Divide, and you have Einstein's $\psi^2$ at the place of the probe."

- *The two.* Nobody is joined to itself, so the lines run around, $1\to2\to3\to1$ or back. A line weighs $g_{ij}$, which goes as one over the distance. Together that's $2\,g_{12}g_{23}g_{31}$.
- *The nine.* In three of them the four fall into two pairs. In six the lines run around all four, with the probe between two of the others, one way or back. They add up to a square: $(g_{23}\,g_{1x}+g_{31}\,g_{2x}+g_{12}\,g_{3x})^2$.
- *Divide.* On a triangle with the side 1, with the probe in the middle and $g=2/\epsilon$ at the distance 1, you get $432/16=27$, over $\epsilon$. Einstein's $\psi$ for three masses $\epsilon$ is $\frac{3\sqrt3}2\sqrt\epsilon$ there, and $4\psi^2/\epsilon^2$ is the same $27/\epsilon$. ∎

*Why a square?* The probe has two ends, one out and one in, and each finds its way by $\psi$. *Exact for more lines?* No. There it's 7% off with two ends of each kind and 2% with twelve, and in the limit it's right again. *What does it show?* "How large space is here" and "how many ways there are to join something here" are one number.

**Say the condition too.** The law at rest is the most likely network when there are at least three bodies and each has less than half of the mass. In the field of a single body the half is its horizon.

### 6.3 "Jacobson got this from heat in 1995. What do you add?"

This is the question you'll get first. Take it in four steps.

**Step 1: what heat fixes.** Heat says $\delta Q = T\,\delta S$ at every edge through an event. That gives $S(k,k)=0$ for light rays $k$ only, with $S_{\mu\nu}$ the bracket of 6.1. A symmetric tensor that vanishes on all light rays is a multiple of the metric, $S_{\mu\nu}=-c\,g_{\mu\nu}$. So nine of the ten equations follow, and the number $c$ is left. Heat also works in other theories of gravity, each with its own entropy for an edge. So by itself it doesn't say which theory holds.

**Step 2: which theory.** Double all the line ends, $\psi\to2\psi$. A sum over pairs grows by $2^2$. With the metric $\psi^4ds^2$, a curvature term with $m$ derivatives grows by $2^{6-2m}$. So $m=2$. Of the curvature terms with two derivatives, only the total scalar curvature is a sum over pairs (Proposition 7(c)), and that is Einstein's.

**Always say both premises:** a relation has two ends, *and* light gives it the weight one over the distance. The weight is where the $\psi^4$ comes from. Two ends alone leave other theories, for example one with four derivatives and the metric $\psi^{-4}ds^2$.

**Step 3: how much an area scatters.** An edge of the area $A$ has $N=A/4\hbar$ relations. If they're independent, the variance of $N$ is $N$. Einstein's theory gives exactly that for an accelerated observer in empty space, in every dimension. In the two rival theories that were tried, heat works as well and the variance comes out different.

**Step 4: where there is no heat.** Across a great sphere of an empty closed leaf there's no horizon and no temperature, and the count still finds a quarter of the area (6.5). Heat has nothing to say there.

**In one sentence:** "Heat is my count, read at an edge, where you only see the total."

### 6.4 Derivation: the chance of $N$ relations

$N$ relations across an edge count $e^N$. Their energy costs $e^{-Et/\hbar}$, with $t$ one turn of the clock. The law at rest gives the energy of a space with that edge. At the radius $x$ it goes with $x^3-x$, while the number is $N=N_0x^2$. With $y=N/N_0$ the chance is
$$w(N)=\exp\big[N-N_0\,(y^{3/2}-y^{1/2})\big].$$
Take derivatives of the exponent at $y=1$. The first is zero, so $N_0$ is the most likely number. The second gives the variance $N_0$. The third gives the third cumulant, $\tfrac34N_0$. Independent relations have $y\ln y$ where this has $y^{3/2}-y^{1/2}$, and $1$ where this has $\tfrac34$. ∎

This is Proposition 8 in the paper, for any number of dimensions. Two things to keep apart: this is the chance of an *area*. On a space with that area, the *number* of relations scatters once more.

**"So the action is the logarithm of the number of networks?"** Yes, if you say what is held. Hold the strengths and leave the numbers of line ends open. Then the networks of relations add up to $e^{I/\epsilon}$ exactly. If you hold the numbers of ends instead, $I/\epsilon$ is only the number of relations, and it doesn't notice where the bodies stand. A referee can catch you on this one.

### 6.5 Derivation: a quarter of the area, by counting

This one needs no heat, no horizon and no quantum field. Take a space at rest that looks the same all around, and a sphere in it with the area $A=4\pi r^2$. Lay it out on flat space, with $\rho$ the distance from the middle there.

**Step 1.** By Newton's shell theorem the line ends inside act as if they sat in the middle, and those outside add a constant. So at the sphere $\psi = q/\rho + c$.

**Step 2.** Every relation that crosses joins an end inside with an end outside. Together these relations have the mass $E=2qc$.

**Step 3.** The metric is $\psi^4ds^2$, so
$$r=\rho\,\psi^2 = \frac{q^2}{\rho}+c^2\rho+2qc \;\ge\; 4qc = 2E,$$
because $a+b\ge2\sqrt{ab}$.

**Step 4.** In the time $2\pi r$ the number of these relations is $N=2\pi rE/\hbar$. So
$$N\le\frac{\pi r^2}{\hbar}=\frac A{4\hbar},$$
with equality exactly where $r$ neither grows nor shrinks. That is what an edge is. ∎

On a closed leaf, like the one your Paper III gives each galaxy, every great sphere is such an edge. And $2\pi rE/\hbar$ is Bekenstein's bound† on the entropy of what is inside.

This is Proposition 9 in the paper, which also covers charge. Have three answers ready:

- **"What is put in?"** The time $2\pi r$, once around the sphere for light. For an empty leaf nothing has to be put in. Opposite places are one event there, so all light is back after $\pi\ell$. In that time the relations across a great sphere, all of them, number a quarter of its area. Without that identification it would be half.
- **"Really all of them?"** $N$ above counts one direction, with the plus end inside. The rule in the paper covers both cases: count for as long as light needs to come back along the edge. An edge with two sides, like a black hole's, gets a quarter in each direction. An edge with one side, like a great sphere on your leaf, gets a quarter in all.
- **"Has that rule been tested on anything else?"** On a black hole whose two sides are glued into one (the $\mathbb{RP}^3$ geon†). The rule gives half of the usual number for its edge at rest. Louko and Marolf got the same half in 1998 from a rough path integral. Say the other part too: late on, an observer far away sees the usual temperature, and heat then gives the whole number.

### 6.6 Derivation: what a relation is

"A relation between two bodies" sounds like a figure of speech. It has a meaning that you can say in one breath: **let something wander at random from the one body. The relation is the chance that it comes out at the other.** Here is why, for neutral bodies at rest.

The space is $\psi^4ds^2$ with $\psi=\sum_j\psi_j$ and $\psi_j=p_j/|x-x_j|$. The relation of two bodies is $M_{ij}=2p_ip_j/|x_i-x_j|$, and the mass is $m_i=\sum_jM_{ij}$.

**Step 1.** Take the shares $f_j=\psi_j/\psi$. They add up to one. Close to body $j$ the share $f_j$ is one, and close to any other body it is zero.

**Step 2.** $\psi^2\nabla f_j=\psi\nabla\psi_j-\psi_j\nabla\psi$ has no divergence, because $\psi$ and $\psi_j$ both solve Laplace's equation. In the space $\psi^4ds^2$ that says $\nabla^2f_j=0$.

**Step 3.** A function with $\nabla^2f=0$ that is one at one exit and zero at the others is the probability that a random path leaves by that exit. So $f_j(x)$ is the chance that a path from $x$ comes out at body $j$.

**Step 4.** Start close to body $i$, at the small distance $s$. There $\psi\approx p_i/s$, so the sphere around it has the radius $r=s\,\psi^2=p_i^2/s$. And
$$f_j\approx\frac{p_j}{|x_i-x_j|}\cdot\frac{s}{p_i}=\frac{p_ip_j}{|x_i-x_j|\,r}=\frac{M_{ij}}{2r}.$$
So the relation is $2r$ times the chance of coming out at $j$, and the mass is $2r$ times the chance of getting to *any* other body. ∎

**In one sentence:** "The mass of a body at rest says how easily a random path gets from it to the others." With an electric field, the field blows like a wind. The chance with the wind gives $m+q$, the chance against it $m-q$.

### 6.7 Derivation: the relations give back the space

Now spread the matter out. You get only a table: how strongly each place is related to every other. No positions, no distances. Read it as a rule for averages: $Pf(x)$ is the mean of $f$ over all relations that leave $x$. Since $\psi(x)=\int G(x,y)\,p(y)\,dy$, that mean is
$$Pf=\frac1\psi\int G\,p\,f .$$

**Step 1.** Undo it. In flat coordinates $-\nabla^2$ undoes $G$, up to $4\pi$. With $g=Pf$ you get $-\nabla^2(\psi g)=4\pi p f$ and $-\nabla^2\psi=4\pi p$.

**Step 2.** Multiply out $\nabla^2(\psi g)=\psi^{-1}\nabla\!\cdot(\psi^2\nabla g)+g\nabla^2\psi$. So
$$f=P^{-1}g=g-\frac{1}{4\pi p\,\psi}\,\nabla\!\cdot(\psi^2\nabla g).$$

**Step 3.** The Laplacian of the space $\psi^4ds^2$ is $\nabla_h^2g=\psi^{-6}\nabla\!\cdot(\psi^2\nabla g)$, and the density of the matter there is $\rho=2p/\psi^5$. Put both in:
$$2\pi\rho\,\bigl(P^{-1}-1\bigr)=-\nabla_h^2 .$$
A Laplacian knows its metric, so the table of relations gives the space. ∎

**"Isn't that circular? You computed the table from the positions."** In that direction, yes. The point is the other direction: hand me the table alone, and I hand you back the space with its distances.

**"Does every table work?"** No. For separate bodies there is an exact test (One Network, "Which tables are networks"), and from six bodies on most tables fail it.

### 6.8 Weak spots

1. **No measured number of its own.** Where the count goes beyond heat, it agrees with ordinary quantum gravity. Say so before they do.
2. **Independence is assumed, and it isn't perfect.** The $\tfrac34$ is the first place where it shows.
3. **A new field wouldn't refute it.** A light scalar field looks like a departure from Newton's law, and the count would take it as matter. What would refute it is a departure that no field explains.
4. **The constant goes in by hand,** as one number that all observers share. On the leaf of a galaxy it is the leaf's own, $\Lambda=3/\ell^2$. For ours that is about $6\times10^{10}$ times the usual cosmological constant if the size of the leaf comes from light, and $10^{11}$ times if it comes from the orbits (5.7). Expect "the Solar System rules that out". The answer: it's the curvature of a space whose volume is held, and in Paper III its clocks run alike, so it doesn't push anything. What the relations of an empty leaf belong to is still open.

---

## 7. Newcomb's problem

### 7.1 Derivation: the threshold

The clear box holds $t$. The closed one holds $M$ if one-boxing was predicted. The predictor errs at rate $\varepsilon$. Keep the accuracy fixed while you suppose each act:
$$EU(\text{one})=(1-\varepsilon)M,\qquad EU(\text{two})=t+\varepsilon M .$$
One box wins when $(1-2\varepsilon)M>t$, so
$$\varepsilon<\tfrac12-\tfrac{t}{2M}.$$
For $t=10^3$ and $M=10^6$ that's $\varepsilon<0.4995$. At a 1% error rate it's 990,000 against 11,000.

### 7.2 The two camps in standard terms

- **Evidential** decision theory uses $P(\text{state}\mid\text{act})$ and takes one box.
- **Causal** decision theory uses act-independent chances for the state. Two boxes then win by $t$ in every state (dominance).
- **You:** dominance needs the outcome to have the *same* distribution under both acts. If the prediction is still open to you and tied to your act, it doesn't.

### 7.3 What they'll ask

**"That's just evidential decision theory."** The numbers agree in this case. Separate the two with the smoking lesion: the rule says smoke, because once your desire is stated, the gene gives no further information about the act.

**"The money is already there!"** This is the real disagreement. You say "already there" is relative to a state that has the record, and yours doesn't. Someone who rejects that will take both boxes, and no arithmetic will move them.

**"Why both when the boxes are transparent?"** The contents are then on your record, so they're the same under both acts and dominance applies. This assumes the predictor can err. The cost is that someone with the opposite policy tends to walk away richer, and the paper accepts that cost.

---

## 8. Dempster's rule

### 8.1 Derivation: combine two reports

A mass function $m$ spreads weight 1 over *sets* of values. Multiply two reports and send each product to the intersection:
$$(m_1\cap m_2)(T)=\sum_{S\cap S'=T}m_1(S)\,m_2(S'),\qquad K=(m_1\cap m_2)(\varnothing).$$
Dempster's rule throws away the conflict $K$ and rescales:
$$(m_1\oplus m_2)(T)=\frac{(m_1\cap m_2)(T)}{1-K}.$$

**Your version.** Keep the contradictory products as elements. Then identify things in two steps: contradictions count as zero, and an overall factor doesn't matter. After both, what's left is Dempster's rule. That's why the rule is a *quotient*: it's the same product, with some differences ignored.

### 8.2 Bayes as a special case

Prior $0.2, 0.8$ and likelihoods $0.9, 0.3$. All sets are single values, so only matching pairs survive: $0.18$ and $0.24$. Rescaled, the first is $0.18/0.42 = 3/7$. That's Bayes' rule.

### 8.3 Zadeh's example

One doctor says meningitis 0.99, tumor 0.01. The other says concussion 0.99, tumor 0.01. The only agreement is tumor, with weight $0.0001$, so $K=0.9999$. After rescaling, tumor gets **1**. The answer looks absurd because the rule erased a conflict of 99.99%. Your first step still has it, which is the point of the paper.

### 8.4 Ignorance isn't 50-50

Total ignorance about $\{a,b\}$ puts weight 1 on the *set* $\{a,b\}$. The uniform distribution puts $\tfrac12$ on each value. Combine each with a report that puts $\tfrac12$ on $\{a\}$ and $\tfrac12$ on the whole set. Ignorance returns the report unchanged. The uniform one gives $a$ weight $\tfrac23$. So they behave differently, and they aren't the same state.

---

## 9. Three small theorems

These don't need the framework at all. Any one would make a good first seminar talk.

### 9.1 One selected record

Records come from a known law $\mu$. Each is *kept* with an unknown probability $w(x)$. The overall rate is $h=\int w\,d\mu$. You see one kept record.

**Claim.** If $h\ge\varepsilon$, the chance that it lands in a set $D$ is at most $\mu(D)/\varepsilon$.

**Proof.** The kept record has the law $w\,d\mu/h$, so
$$Q(D)=\frac{1}{h}\int_D w\,d\mu\le\frac{\mu(D)}{h}\le\frac{\mu(D)}{\varepsilon},$$
because $w\le1$. If $\mu(D)\ge\varepsilon$, the trivial bound 1 is reached by $w=\varepsilon/\mu(D)$ on $D$ and 0 elsewhere. If $\mu(D)<\varepsilon$, the bound is reached by $w=1$ on $D$ and $w=\frac{\varepsilon-\mu(D)}{1-\mu(D)}$ outside. ∎

**So:** rejecting "$h\ge\varepsilon$" when the record falls in $D$ has error rate at most $\delta$ exactly when $\mu(D)\le\delta\varepsilon$. *Example:* to reject $h\ge0.01$ at the 5% level, $D$ must have baseline probability at most $0.0005$, and it has to be chosen before you look.

### 9.2 Impossible against probability zero

Two bits that always match, with probability $\tfrac12$ each way. Model one *allows* a mismatch with weight 0. Model two *forbids* it. Same table.

- **New evidence** can't tell them apart: it multiplies the table, and the tables are equal.
- **Changing the weights** can. In model one a mismatch can come back, and in model two never.
- **Replacing a mechanism** brings an outcome back exactly when *every* factor that blocks it gets replaced. It doesn't matter how each one blocked it.

**Proof idea for all three:** an outcome's weight is a product over the factors. It's zero exactly when some factor is zero or forbids it. Ask which factors each operation can change.

### 9.3 Interference data that don't fit together

At one point, the weights of single routes and pairs fix the amplitudes up to a common phase and *one* complex conjugation. The reason is $|z_1+z_2|^2-|z_1|^2-|z_2|^2=2\,\mathrm{Re}\,z_1\bar z_2$, and conjugating everything leaves the real part alone. So each point has one free bit: conjugated or not.

**The square.** Two sources, each with the list $(1,i)$. Two outputs. Every edge multiplies the whole list by one complex number.

- Output 1 receives $(1,i)$ from both. So its bit equals both source bits, and **the two source bits are equal**.
- Output 2 receives $(1,i)$ from the first and $(1,-i)$ from the second. So its bit equals one source bit and differs from the other, and **the two source bits differ**.

That's a contradiction. Yet every point and every edge passes its own test. ∎

**In general:** mark each edge by whether it needs a conjugation. The data fit together exactly when every loop has an even number of marks (a *balanced signed graph*, Harary).

---

## 10. Active space in three theorems and one angle

**The claim.** "In a model with one Hermitian form on $\mathbb C^3$, what counts as one event depends on the reference. Two references share exactly one event. Three pin down everything."

**Set up.** Write $\langle a,b\rangle=\bar a_1b_1+\bar a_2b_2-\bar a_3b_3$.

| Symbol | Meaning |
|---|---|
| $N$ | a null line, the multiples of a $Z$ with $\langle Z,Z\rangle=0$. Think of a ray of light |
| $T$ | a reference, with $\langle T,T\rangle=-1$. Only its line counts |
| $\hat z$ | the lift. Every null line has exactly one vector $T+\hat z$ with $\hat z\perp T$, and then $\langle\hat z,\hat z\rangle=1$ |
| event at $T$ | the pair $\hat z$, $-\hat z$. So it is a pair of null lines |

### 10.1 Derivation: two references share one event

**The picture first.** Draw a circle. A point inside is a reference, and a point on the rim is a null line. An event at a reference is a chord through it, with its two ends. Two points have exactly one chord in common. That's the theorem, for the part of the model with real coordinates.

**The algebra, for all of it.** Let $R_T$ keep $T$ and turn the sign of everything orthogonal to it. It exchanges the two null lines of every event at $T$. An event that two references share is a pair that $R_T$ and $R_{T'}$ both exchange. Then $G=R_{T'}R_T$ leaves each of its two lines where it is.

On the plane of $T$ and $T'$ take the two null vectors $n_\pm=T\pm u$. $R_T$ exchanges them. $R_{T'}$ exchanges them too, up to factors. So $G$ multiplies $n_+$ by $e^{2d}$ and $n_-$ by $e^{-2d}$, with $d$ the distance of the two references, and it leaves the direction orthogonal to both alone. That direction isn't null. So the only null lines that $G$ leaves in place are $n_+$ and $n_-$, and they are the one shared event. ∎

**What can both of them know?** Let $f$ be a continuous function of the null line that each of the two can work out from its own events. Then $f(R_TN)=f(N)=f(R_{T'}N)$, so $f(GN)=f(N)$, and again and again: $f(G^kN)=f(N)$. But $G^kN$ runs to $n_+$, whatever $N$ was, except for $n_-$ itself. So $f$ has one value everywhere. The two references have nothing to say that both could work out alone. ∎

### 10.2 Derivation: reports that nobody has matched

Each reference reports which events occurred, and how often. Nobody says which event of $T$ belongs to which event of $T'$. How much is left?

**Step 1.** Suppose two collections of light give the same two reports. Let $\nu$ be their difference. Same report at $T$ means that $\nu$ changes its sign under $R_T$: what one line of a pair has too much, the other has too little. The same holds for $R_{T'}$.

**Step 2.** So $\nu$ is unchanged under $G$, and under $G^k$. But $G^k$ pushes everything toward $n_+$. So $\nu$ can only sit on $n_+$ and $n_-$.

**So:** two unmatched reports fix everything, except how the weight of the shared event is divided between its two lines. A third reference off the line of the first two shares a *different* event with each of them. That settles the rest. ∎

**How firmly?** The paper has a number for it (Theorem 8(c)). If two collections differ in $d$ null lines, their reports at three such references differ in at least $c\,d$ entries, with $1/c=n_2+n_3$. Each $n$ is a whole number. It is 1 for a reference that is far from the first one, and it grows as the two come close or as the two directions line up. If the directions are at a right angle and both distances are above $\log(1+\sqrt2)$, then $c=\frac12$.

**And if the reports are a little off?** (Theorem 8(e).) "Three references can still say everything if their reports are slightly wrong. I can bound the error."

- Let $f$ depend on the null line and change slowly. $f(N)+f(R_TN)$ is the same for both lines of an event, so the report of $T$ fixes it, up to an error of the order $\delta$.
- So with two references $\nu(f)$ hardly changes under $G$. Do it $n$ times, and the error has grown like $S^n\delta$.
- Three references give two such pushes and their two opposites. String them together, never a push and its opposite in a row, and start with one of the first two: $2\cdot3^{n-1}$ words. They take one region to as many places that don't overlap.
- Add up the copies. Since they don't overlap, the sum is no larger than one of them, and it changes no faster than the steepest. So each further push costs an error of the order $S^n\delta$ for the whole sum, and not for each copy.
- The sum of the copies is three times larger at each step, and it can't be larger than 2 in all. Stop at $S^n=1/\delta$, and what's left is $\delta^\beta$ with $\beta=\ln3/\ln S$. ∎

It's a guarantee and no estimate. At a right angle, just beyond the distance 0.881, $\beta$ is 0.31. So reports a thousand times better make the list more than eight times better. The power can't be one, and the paper now knows the best one in one case (Theorem 8(f)): for two references at the distance 1 from the first, at a right angle, it is 0.312, where the argument above guarantees 0.27. It is the dimension of the set on which the copies pile up. *Weak spot:* for references that nearly lie on one line $\beta$ goes to zero.

All this sounds like a contradiction to 10.1, and that's the point. No single quantity can be worked out by both, and the two together still know nearly everything.

### 10.3 Derivation: which records select active space

A reference is a complex line. Why that, and not some other frame? A general frame is a real plane $P$ on which the form is negative, with a basis $T,U$ of two vectors of square $-1$, $\mathrm{Re}\langle T,U\rangle=0$. Give it the cost $F(P)=\sum_iw_i\log|Z_i|_P^2$, where $|Z|_P^2=(\mathrm{Re}\langle T,Z\rangle)^2+(\mathrm{Re}\langle U,Z\rangle)^2$. The frame with the least cost is selected. The phase of $Z$ is the *time* of the event on its ray.

**The times are known.** Say that all events happen at one time for $T_0$, so $\mathrm{Re}\langle iT_0,Z_i\rangle=0$. Every plane $P$ contains some $T$ orthogonal to $iT_0$. Swap $P$ for the plane of $T$ and $iT_0$. The second square is now gone, so the cost went down. The winner always contains $iT_0$: it is a frame *at rest*, which is ordinary geometry.

**The times are left open.** Now average over the phase of every $Z_i$.

- Use $\text{mean of }\log(A+B\cos\phi)=\log\tfrac12\bigl(A+\sqrt{A^2-B^2}\bigr)$. The mean of $\log|Z|_P^2$ becomes the larger of $\log\tfrac14|\langle T\pm iU,Z\rangle|^2$.
- $T\pm iU$ have the squares $-2(1\pm c)$ with $c=\mathrm{Im}\langle T,U\rangle$. The form has one minus sign, so $|c|\ge1$. Call the vector with the negative square $T_P$, after scaling it to square $-1$.
- So the cost of $P$ is at least the cost of the reference $T_P$, plus $\log\frac{1+|c|}2\ge0$. Equality needs $|c|=1$, and then $P$ is a complex line.

The winner is always a reference of active space. ∎

ChatGPT saw that the inequality is an equality. On null lines the larger of the two is always the one of $T_P$. So every frame costs what its reference costs, plus $\log\frac{1+|c|}2$ exactly (Proposition 47 of Paper I, in other letters).

**In one sentence:** "Keep the times and you get ordinary space. Leave them open and you get active space." That is your second postulate applied to the time of a ray.

### 10.4 Derivation: why action over $\hbar$ is an angle

The pair sum needs $\cos\bigl((S_1-S_2)/\hbar\bigr)$. For a chain of references that angle doesn't have to be put in.

**Step 1.** Compare two neighboring references: $-\langle T,T+dT\rangle=1-i\,\mathrm{Im}\langle T,dT\rangle$. So each step turns the phase by $\mathrm{Im}\langle T,dT\rangle$.

**Step 2, moving.** Take one complex direction near the start, $T\approx(\zeta,0,1)$ with $\zeta=x+iy$. Then $\mathrm{Im}\langle T,dT\rangle=x\,dy-y\,dx$, which is twice the area swept out. Two routes with the same ends differ by twice the area between them.

**Step 3, waiting.** $T\to e^{-i\beta}T$ gives $\mathrm{Im}\langle T,dT\rangle=d\beta$. That's the clock.

**Step 4.** A quantum of the mass $m=k\hbar/c\ell$ counts every such turn $k$ times. So its phase is $S/\hbar$ with $S=mc\ell\int\mathrm{Im}\langle T,dT\rangle$, which is $mc^2$ times the time for waiting and $\oint p\,dq$ for moving. ∎

**In plain words:** an action is an area between two routes. On a curved space an area *is* an angle: slide an arrow around a loop, and it comes back turned by the area inside, in units of the curvature. $\hbar$ says how much action makes one radian.

### 10.5 Derivation: Weinberg's angle, by counting

**Set up.** A lift has two components, and in the model they are radius and charge. Ask what a lepton can have of the two: neither, one of them, or both. These are the four leptons of one generation.

| It has | Particle | Electric charge |
|---|---|---|
| neither | right-handed neutrino | $0$ |
| radius | left-handed neutrino | $0$ |
| charge | left-handed electron | $-1$ |
| both | right-handed electron | $-1$ |

**Step 1.** Write each component as a list over the four rows: radius is $r=(0,1,0,1)$ and charge is $q=(0,0,1,1)$.

**Step 2.** One phase that turns both components alike has the rate $r+q=(0,1,1,2)$. The photon sees charge alone, which is $q$. The electroweak theory calls the first one hypercharge, and Weinberg's angle is the angle between the two.

**Step 3.**
$$\cos\theta=\frac{(r+q)\cdot q}{|r+q|\,|q|}=\frac{3}{\sqrt6\,\sqrt2}=\frac{\sqrt3}{2},\qquad \theta=30^\circ,\qquad \sin^2\theta=\tfrac14 .$$
That's Weinberg's angle in the model. ∎

**See it without the formula.** The lists $r$ and $q$ are equally long, and they share one of their two ones. That makes $60^\circ$. Their sum lies in the middle, so it is $30^\circ$ from each.

**What you can read off.**

- The $W$ swaps radius and charge. That does something only where one of them is alone. So it acts on the left hand and leaves the right hand be.
- The $Z$ is at right angles to the photon: $2r-q=(0,2,-1,1)$. At exactly $30^\circ$ it pulls equally hard on the two hands of the electron, in opposite directions.

**A second way, with light.** On a ray that has the share $x$ of its lift in charge, the photon's turn has the rate $x$. Over all rays $x$ is spread evenly between $0$ and $1$. Its mean is $\frac12$ and its scatter $\frac1{\sqrt{12}}$, so $\tan\theta=\frac{1/\sqrt{12}}{1/2}=\frac1{\sqrt3}$, which is $30^\circ$ again. Three quarters of the photon's turn are the same for all rays. The last quarter is how far they disagree, and that's your closing block.

### 10.6 What they'll ask

**"Doesn't relativity say that all observers agree on coincidences?"**
Yes, and the model agrees where relativity speaks: move everything together, and coincidences are kept. The model has a second operation that relativity lacks. Change the reference and keep the light. Then coincidences change, all but one.

**"Is this spacetime?"**
One reference sees a closed space of events at one moment. All references together give the events of flat spacetime. Gravity comes in with the relations of section 6.

**"Isn't this twistor theory?"**
It uses the same grammar with one dimension fewer, and the papers say so. New is what it's used for: place and spin as two ways of forgetting a phase, and events that depend on the reference.

**"Isn't the phase in 10.4 well known?"**
Yes. Loops of overlaps go back to Bargmann†, and Daubechies and Klauder made the sum over such routes exact in 1985. What is new here is that the points are references, so the phase between routes comes with the space.

**"Where does $\hbar$ come from?"**
It isn't derived. What comes out is that it multiplies an angle. Its size goes in with the mass, or with one measured spin.

**"The measured angle isn't $30^\circ$."**
It's $28.7^\circ$ at the mass of the $Z$. Couplings change with energy, and the usual one-loop formulas reach $30^\circ$ near 3.7 TeV. So it's a statement about short distances. One number explained with one number isn't a test yet.
Paper II has a second reading (Proposition 30(d)). The angle is exactly $30^\circ$ if every ray has one lift, and smaller if a ray is read with several lifts at once. The sign is the one that nature shows, and the size isn't derived. Above 3.7 TeV the two readings part: with the usual loops the angle goes past $30^\circ$, with mixed readings it never does.

**"Isn't one quarter an old number?"**
Yes. Weinberg had it in 1972, with the leptons as a triplet, and others found it again. What's new is that the two things counted are the two components of the model's own lift.

**"Why don't you count the quarks?"**
With them you get $\frac38$, the value of grand unification†. That only leptons count is put in.

**"Do you have the quarks at all?"**
Their charges, yes, and no force yet (Paper II, Section 5.6). A mean record of full rank takes three null records, and the paper calls them names. The changes that keep the reference form $S(U(2)\times U(3))$, which is the group of the standard model. Now take the two components of a lift and the three names, and list all the ways of having some of these five things. On that list the group acts as on one family with its antiparticles. Say at once that the list is known from Georgi and Glashow's $SU(5)$, and that it's put in.

**"Can your records tell matter from antimatter?"** (*Unitarity in Response to Records*, Section 9.)
Yes, if there are three names. Take two groups of records, and look at the first one in the three directions that the two together pick out. Go around, from 1 to 2 to 3 and back to 1, and multiply. You get a complex number that no choice of phases makes real. Go around the other way and you get its mirror image. With two names there's no way around, and everything is real. Kobayashi and Maskawa found in 1973 that it takes three families, and this is the same count. What I don't have is a reason why nature makes that comparison.
If they know Jarlskog's measure†, add that it's the same thing. Without any choice of directions, the first closed product with an imaginary part is $\mathrm{tr}\,[Y_1,Y_2]^3$.

**"What are the neutrino's mass states, then?"** (*Unitarity in Response to Records*, Section 9.)
Electron, muon and tau are the names of the two ends, where a charged lepton is left behind. In between nobody holds anything, so the passage is unitary. It turns about three lines at once. These lines are the mass states, and the rates of the turns go with the squares of the masses.

**"Why are the masses so small, and the charge exactly zero?"**
A mass puts radius in or takes it out, and it never touches charge. For the electron that connects "charge" with "both". For the neutrino it connects "radius" with "neither". The state with neither shows up in no turn of the standard model, and its group allows it one mass of its own. If that mass is large, a neutrino can only step into the state and back, and that leaves the tiny mass $m^2/M$. This is the usual seesaw† in the model's words. The charge stays exactly zero all along, because no step touches it.
There's a sharper form (Paper II, "Three names"; *Unitarity in Response to Records*, Section 9). A half turn of both hands of a family exchanges the neutrino and the electron, and it takes the charge to minus a second charge, which is 1 on the neutrino and 0 on the electron. Ask that the charge keeps the number of lifts, and that the step which joins the hands and the neutrino's own mass keep the charge. Then only two arrangements are left, and in both the lepton without charge is the one that can be light. So no charge and a small mass are one choice. Which of the two arrangements is ours isn't derived, and neither is that the neutrino's own mass is there. The second charge would forbid it if it held exactly.

**"What do the charged leptons weigh?"** (*Unitarity in Response to Records*, Section 9.)
Put three names on a circle at $\frac29+\frac{2\pi}3n$, and compare the two hands with them along two directions at a right angle. With a heavy partner of the mass $M$ the three masses are
$$m_n=\frac{g^2}{2M}\,q_n^2\,\bigl[1-\epsilon\,(1+2q_n)\bigr],\qquad q_n=1+\sqrt2\cos\bigl(\tfrac29+\tfrac{2\pi}3n\bigr),\qquad \epsilon=\frac{g^2}{2M^2}.$$
Without the bracket that is Koide's relation† with its known angle $\frac29$. The bracket is the share of the partner. Put in the masses of electron and muon, and you get $g=147$ GeV, $M=34.5$ TeV and the tau at 1776.909 MeV. Measured is $1776.93\pm0.09$. Koide's relation alone gives 1776.969, so the tau doesn't decide yet. A mass known to 0.01 MeV would.
The exact $\frac29$ and $1/\sqrt2$, with the offset from the measured masses left to a correction in the mass, are your proposal of October 22, 2026 (Entry 354 of your log). Say at once that the circle, its angle and the two directions are put in.

**"Does $\hbar$ change when the Earth is in two places?"** (Paper II, "Limits". The question is yours, of December 30, 2026.)
No. The phase between alternatives is a weight times an area in the space of references (10.4). Where that space is nearly flat, the area times the weight is an action over $\hbar$. The Earth takes its reference along by its share of the records, drags the frames, and moves in a curved space of references. Each changes the phase by a known small part, and none changes the unit. If everything moves together, nothing changes at all. *Limit:* the sizes are for the leaf of our galaxy, and the weight of a body is put in as its mass.

### 10.7 Weak spots

1. **That $\hat z$ and $-\hat z$ are one event is an assumption.** A record of place that tells the two apart, at one fixed reference, would refute it.
2. **There is no force yet.** 10.4 and section 11 have free motion only.
3. **Why this cost?** 10.3 holds for the cost $\sum w\log|Z|^2$. With the amplitude of 11.2 it's a likelihood: the winner is the most likely common source of the records. What you still have to defend is that the most likely source is the one that gets selected.
4. **The count in 10.5 is a choice too.** It takes one generation, leptons only, each state once. And the reason was found after the number was known, so don't sell it as a prediction.

### 10.8 Derivation: what holds a reference

*Two References Share One Event, Proposition 11.*

**The claim.** "A reference is the most likely source of its records. Records of light hold it in place. Its own events alone don't. A place needs a date to say whose place it is."

**Set up.** A source at $T$ sends light evenly. At $T_0$ the light with the lift $\hat z$ then has the chance $|\langle T,Z\rangle|^{-4}$ with $Z=T_0+\hat z$ (11.2). Move $T$ away from $T_0$ by the distance $t$ along a unit vector $u$, and write $\langle u,\hat z\rangle=a+ib$.

**Step 1, one ray.** The logarithm of the chance is $4at+2(a^2-b^2-1)\,t^2+\dots$ Take four directions at right angles, $u$, $iu$, $v$ and $iv$. Over them the $a^2$ add up to one, and so do the $b^2$. So the four second derivatives add up to $-16$, for every ray.

**Step 2, one event.** An event is the pair $\pm\hat z$, and the report doesn't say which of the two. Add the two chances. The slope $4at$ cancels, and $8a^2t^2$ comes in its place. Now the four second derivatives add up to zero.

**Step 3, a list.** Let the records balance at $T_0$, $\sum_iw_i\hat z_i=0$, and write $q(u)=\sum_iw_i\,(\mathrm{Re}\langle u,\hat z_i\rangle)^2$. If the share $s$ of them is reported as rays and the rest as events, the second derivative along $u$ is
$$4\,\bigl[(5-4s)\,q(u)-q(iu)-1\bigr],$$
which is $-4s$ in the mean over all directions. ∎

**Read it.** With rays alone every direction goes downhill in the mean, and the reference is held. With events alone what goes down one way comes up another. Then $T_0$ is a saddle. At best, if the lifts are spread evenly, it's a maximum of the fourth order. What an event leaves out is the sign of a lift. On the leaf that's the choice between two dates that are half a turn of the clock apart.

*How much the sign matters.* Give one report a hundredth of the weight, against an even background. If all of it is rays, the reference moves by 0.010. If the background is events and the report a ray, it moves by 0.144. If both are events, it moves by 0.104, to either side. If the report is an event and the background is rays, it doesn't move at all, up to a fifth of the weight.

*Example.* Take the six lifts $\pm e_1$, $\pm ie_1$, $\pm e_2$. Here $q$ is $\frac13$ along $e_1$, $ie_1$ and $e_2$ and zero along $ie_2$, so along $e_2$ the formula gives $\frac43(2-4s)$. $T_0$ is held from $s=\frac12$ on. With the events alone eight other references are more likely, at the distance 0.53 from $T_0$, though no place has moved.

**"And if the two lifts add as amplitudes?"** Then it's the same, once the chance is divided by its sum over all events. The second derivative is $12\,[q(u)-q(iu)]$, which again adds up to zero over the four directions.

**Weak spot.** That the reference is the most likely source of its records is the supposition of 10.7, point 3. And the statement is about what happens near $T_0$.

### 10.9 Derivation: does your space have a radius?

*Paper II, after "One gravity on both slices". The question is yours, of December 29, 2026: what becomes of active space if the leaf is continued to the whole four-space.*

**The claim.** "The space of a galaxy is a sphere in four dimensions. You may ask what the fourth direction is. It's already in the algebra: the eight dimensions of active space are eight functions on that four-space."

**Step 1.** Fix a reference. Four of the eight directions leave it alone: a clock and three turns. Four move it, and four numbers are a point of $\mathbb R^4$.

**Step 2.** Take a point at the distance $r$ in the direction $\hat z$. Read it as light with the lift $\hat z$ and the energy $r^2$. Every element of active space gives that light a number. So it's a function on the four-space.

**Step 3.** Work it out and you get $r^2$, the three parts of Hopf's map, and the four coordinates times $r$. That's eight. ∎

**"So why does nobody see the radius?"** Because it's an energy. Change the reference, and all energies in one direction change by one factor. You can compare two of them, but no reference tells you one by itself.

**"Doesn't that add a dimension?"** No. The eight are told apart on one sphere already: each of them comes back as a mean over the unit sphere.

**Weak spot.** The four-space of gravity has two more turns than active space. If you want those to act as well, you need the bigger algebra with fifteen dimensions.

### 10.10 Derivation: why two electrons don't share a state

*Charge as a Second Radius, after Proposition 35. The argument is from the other conversation (R1521, corrected in its R1522). The state in step 3 and its sign were checked here for the lowest waves, for spins ½, 1, 3⁄2 and 2. Steps 3 and 4 as they stand now were not checked again here.*

**The claim.** "The statistics of electrons are put in. But my model has the sign that goes with them in two places of its own."

**Step 1.** Ask what a full turn of a reference's own phase does. It returns the reference. A wave of spin $s$ without mass has the energies $n+s+1$, so the turn multiplies it by $(-1)^{2s}$. For spin one half the energies are $n+\frac32$, and every such wave changes its sign. *It has to be without mass.* A spinor with $m\ell=\sqrt7/2$ has $\ell E=2$, since $\frac94+\frac74=4$, and comes back with $+1$.

**Step 2.** So a state with one such electron and a state with two can't be added with a phase that any reference could read. A field of electrons has no amplitude of its own, where light does.

**Step 3.** Put two equal quanta of spin $s$ on the leaf, and ask for a state that no turn of the leaf changes. Each level has exactly one, and an exchange gives it the sign $(-1)^{2s}$.

**Step 4.** Ask the same of four. On the second level there is one such state of either symmetry, so this demand doesn't choose. ∎

**"So you've derived Pauli's principle?"** No. That a kind of quantum has this sign in all its states is put in. Step 3 asks that a closed leaf has no spin in all, as a condition on the state, and step 4 shows where that stops deciding.

**"What does gravity see of many electrons?"** Careful here. Between two references a closed shell of electrons has the amplitude of one body whose weight is its energy. A count of pairs still tells its parts. So don't say that electrons turn into bodies. (*One Network Behind Matter and Curvature*, Proposition 2(e).)

**"And one quantum among many?"** It moves the reference in proportion to its share, and the least action by the square of it. Don't say that the law holds up to the square of the share.

---

## 11. Stops that can be left out, and what gravity counts

**The claim.** "I ask two things: that a stop on the way can be left out, and that no observer is special. If a record tells of the stop, that fixes the action of a free body, up to its mass. If no record tells of it, that fixes the amplitude of a free quantum without mass. Once all such stops are out, only the held events are left, and gravity can count nothing else."

This is Section 6.4 of Paper I (Propositions 37 and 38) and Section 8 of *Unitarity in Response to Records* (Proposition 17).

### 11.1 Derivation: the action, from a stop on record

Let $F(a,b)$ be the turn between "first the step $a$, then the step $b$" and the direct passage.

**Step 1.** Of two stops, either can be left out first:
$$F(a,b)+F(a+b,c)=F(b,c)+F(a,b+c).$$

**Step 2.** Write this for $(a,b,c)$, $(a,c,b)$ and $(c,a,b)$. Take the first, minus the second, plus the third. The difference $f(a,b)=F(a,b)-F(b,a)$ then adds up: $f(a+b,c)=f(a,c)+f(b,c)$. That part is a uniform field.

**Step 3.** What's left is symmetric, and it comes from one function: $s(a+b)-s(a)-s(b)$.

**Step 4.** Ask for Lorentz symmetry. Then there's no such field. If a stop on a straight line costs nothing, $s$ is a number $\kappa$ times the proper length. Add up the steps:
$$S=-mc^2\int d\tau,\qquad m=\hbar\kappa/c. \qquad ∎$$

*Example.* Ten years at home, or five out and five back at 0.6 of the speed of light. The traveler's clock shows eight. The stop costs the two years that are missing, times $\kappa c$.

### 11.2 Derivation: the amplitude, from a stop that nobody records

Now nobody records the stop, so all its places add up. A place is a unit vector $z$ in $\mathbb C^2$. For two events at the time $\beta$ apart only $\zeta=e^{-i\beta}z'^\dagger z$ enters. Up to a phase, $1-\zeta$ is the pairing of active space.

**Step 1.** Write the amplitude as $A=\sum_dc_d\,\zeta^d$. Ask that the sum over all places of the stop gives $A$ again.

**Step 2.** You need one integral. The mean of $(z'^\dagger w)^d(w^\dagger z)^d$ over all $w$ is $(z'^\dagger z)^d/(d+1)$, and terms with different $d$ give zero. *Check it for $z=z'$:* $|w_1|^2$ is spread evenly between 0 and 1, and the mean of $x^d$ is $1/(d+1)$.

**Step 3.** So $c_d^2=(d+1)\,c_d$. Each $c_d$ is 0 or $d+1$.

**Step 4.** No reference is special. When the reference changes, the pairing changes by one factor for each end, and only a power of the pairing does the same. $(1-\zeta)^{-p}$ has $c_1=p$, so $p=2$, or $p=0$, which is the same number everywhere. That leaves
$$A=1+2\zeta+3\zeta^2+\dots=\frac1{(1-\zeta)^2}. \qquad ∎$$

**Read it.** The amplitude is the inverse square of the pairing, given the premise of Step 4: a change of the reference gives the amplitude one factor for each end. Name that premise whenever you state the result. Its square $|A|^2$ is the measure for which all events of the source count alike. *Example:* for a source at $|t|=\frac12$ the nearest place gets 9 times the mean, and the farthest $\frac19$ of it.

### 11.3 Derivation: the axis, left open as well

An active space has one axis, and nobody records it either. So add it up.

**Step 1.** For the axis $n$ you have $1-\zeta=v_n^\dagger Mv_n$. The matrix $M$ is the same for all axes, and its eigenvalues are $\lambda_\pm=1-e^{-i(\beta\pm\chi)}$, with $\chi$ the angle between the two places.

**Step 2.** Over all axes the share $x$ of one eigenvector is spread evenly between 0 and 1:
$$\int_0^1\frac{dx}{\bigl(x\lambda_++(1-x)\lambda_-\bigr)^2}=\frac1{\lambda_+\lambda_-}=\frac{e^{i\beta}}{2(\cos\beta-\cos\chi)}. \qquad ∎$$

Up to a phase and a constant this is the propagator of a field without mass on a closed universe at rest. The factor $1/2E$ of relativity comes out, and nobody put it in.

### 11.4 Derivation: gravity counts only what is held

**Step 1.** An event without a record can be left out (11.2). The sum over its places is the identity, so the evolution is unitary there.

**Step 2.** Leave out every event without a record, one after the other. Only the held ones remain. So whatever is computed from the amplitudes depends on them alone.

**Step 3.** Suppose that nothing is held. Then every change of reference leaves the source of gravity as it is. The translations make it the same everywhere, and the changes of scale make it zero.

**Step 4.** So a source that isn't zero needs a held event. And a record ends unitarity for the index that holds it (4.2). ∎

**The node.** If a record leaves a single state, and that state looks alike from every side about one reference, then it belongs to that reference and to no other. That's how a determinate node puts a centrade into space.

**Don't say more than this.** One held event is enough, and a preparation is one. So the proof says that gravity needs something held. It doesn't say that something collapses wherever there is gravity.

### 11.5 Derivation: both ends held, one variation and two halves

You asked whether varying the space itself says more than the expectation value (Entries 1194 to 1196). It does, and here is how much. It's in *Unitarity in Response to Records*, Section 8.

**Step 1.** Hold $S$ at the beginning and $T$ at the end. Let $a=\langle T|U|S\rangle$ be the amplitude on a given space. Change the space a little. Then $\delta\ln a$ is a complex number with two halves, a change of size and a change of phase.

**Step 2, the size.** The chance is $p=|a|^2$, so the real half is $\frac12\,\delta\ln p$.

**Step 3, the phase.** If nothing is recorded at the end, add up over all endings. That gives $\langle S|U^\dagger\delta U|S\rangle$. From $U^\dagger U=1$ it has no real part. What's left is $\frac i\hbar$ times the expectation value of the change of the action. ∎

**In one sentence:** "The expectation value is what's left of the variation when the end isn't on record. With both ends held there's a second half, how the space changes the chance."

In active space $\delta\ln a=-2\,\langle T,XS\rangle/\langle T,S\rangle$ for a small motion $X$, and with the same reference at both ends the real half is zero. Your papers already use both halves, in two places: Proposition 17(c) of *Records* the phase, and 17(d) the chance, as $-\frac m3\ln p$.

**Known:** in field theory this is the "in-out" action of Schwinger and DeWitt, and in the laboratory the weak value of Aharonov, Albert and Vaidman. Dressel and Jordan showed in 2012 that its second half is the change of the chance.

### 11.6 What they'll ask

**"Isn't that the rule that every propagator obeys?"**
The rule is. What's new is asking that the amplitude depends on the pairing alone. Then only one is left. The function itself is known, as the kernel of Cauchy and Szegő for the ball†.

**"Do relativistic propagators obey it?"**
Not in this simple form. The sum over the axes in 11.3 is the propagator of a massless particle, and there a stop is left out with a derivative in time. That's known (Halliwell and Ortiz 1993†).

**"So you derived Born's rule?"**
No. You put the square in. What you find is that it agrees with a second principle.

**"Why does the path run there and back?"**
One passage alone has a phase that changes with the reference. In a closed chain it drops out, because every held event is entered once and left once. The shortest closed chain through two held events goes there and back, and it's the chance. With three events you get the first phase that all references share.

**"Why should all axes count alike?"**
With the power two, you never have to say how the axes are spaced. Another spacing gives the same sum, up to one overall factor. With any other power you'd have to choose.

**"Where is the mass?"**
Open. The first half leaves it as the one free constant. The second half is for a quantum without mass.

**"The whole is still unitary if you count the recorder."**
Yes. "Not unitary" is said of an index. Say this yourself.

**"Can it be tested?"**
In its strict form, where gravity counts held events and nothing else, yes. Take two masses, each in a superposition of places, and no record of where they are. Their gravity then wouldn't entangle them. Experiments on this have been proposed (Bose and others 2017†; Marletto and Vedral 2017†). If they find entanglement, the strict form is wrong.

### 11.7 Weak spots

1. **Free motion only.** There's no force, and the amplitude has no mass.
2. **What's put in.** For the action, that a stop on a straight line costs nothing. For the amplitude, that a step depends on the pairing and not on its conjugate, which is positive energy, and that each passage has one axis.
3. **The premise of 11.4.** That the source is computed from the amplitudes between held events is an assumption. Without it the proof says nothing about gravity.
4. **Which half?** Whether gravity reads the phase, the chance or both is open (11.5). Your long paper asks for a source that is real and keeps both nodes, and the phase is one. If it reads the phase alone, the source between two far references can lie outside of everything that a measurement could give. *Example:* from $|t|=\frac12$ to the reference opposite, the mean level is $-0.4$, and the lowest level is 0.

### 11.8 Derivation: a mixed state is a list of spacetimes

This is your proposal in Entry 1200, with a proof (*Unitarity in Response to Records*, Proposition 18).

**The claim.** "If gravity follows the records, a record doesn't change a spacetime at a moment. It says which spacetime you have, as a whole. So a mixed state is a list of spacetimes, and the average over it is the source of none of them."

**Derivation: no jump.**

**Step 1.** Einstein's equation is $G_{\mu\nu}=8\pi T_{\mu\nu}$, and the divergence of $G$ is zero for every metric. So $T$ has none either.

**Step 2.** Let $T$ change at one moment, from the average to one outcome. The divergence there is the jump of the energy and momentum at each place. So the jump is zero at each place.

**Step 3.** But the average over "left" and "right" has half of the mass on each side, and the outcome has all of it on one. That is a jump. So $T$ belongs to one outcome all the time, before the record too. ∎

**Derivation: which spacetimes?** A mixed state can usually be split in many ways. In active space there is one way.

**Step 1.** A reference is a point $t$ of a ball, and its state is $k_t(w)=(1-|t|^2)/(1-\bar t\cdot w)^2$ (11.2). States with different $t$ blow up at different places. So finitely many of them are independent.

**Step 2.** Let $\sum_ip_i|k_{t_i}\rangle\langle k_{t_i}|=\sum_jq_j|k_{s_j}\rangle\langle k_{s_j}|$. Every state on the right lies in the span of those on the left. By Step 1 it has to be one of them.

**Step 3.** The projections on independent states are independent. So the weights agree too. ∎

*Example: heat.* The heat of one quantum is the list of all references at one distance $\rho$, with $\tanh\rho=e^{-\epsilon}$, all equally likely.

**"Doesn't everybody take one branch at a time?"**
In practice, yes. Page and Geilker† took it for granted in 1981. What you add is the reason, and what the list is.

**"The early universe is computed with an average, and it works."**
Because there all spacetimes of the list agree. For $N$ quanta of heat they differ by about $1/\sqrt N$. For one quantum the average is no spacetime at all.

**"So the past changes?"**
Not for anyone who could compare. An index has one spacetime with one past. An index with one more fact has another, and it keeps every fact of the first. Nobody has both. It is one world, as each index has it, and not many side by side.

**"A collapse that takes time gets around your first derivation."**
Yes, if a new law carries the energy over. Then it's another theory, and it has effects that one can look for.

**Weak spot.** That gravity follows the records is a premise. The experiment of 1981 supports it and doesn't prove it. And the second derivation is for free quanta in the model. Say both first.

---

## 12. Scoping and implementation, with Einstein and Hilbert

Your thesis of January 1, 2027. It stands in full in *Inductive Reasoning as Art, Not Algorithm*, in the section on scoping and implementation, and its model is in the appendix of *Continuous Ability, Discontinuous Output*. The history below is from six sources that I opened only through a short account of each page. Check each against the source before you cite it.

### 12.1 The two words

**Scoping.** What the strong implication criterion settles about a theory before any formulation of it exists: the commitments the theory has to make, of necessity, in what it attributes to the world, with the motivating abstractions behind them. For general relativity it's the motivation under the equivalence principle and under general covariance.

**Implementation.** The formulation that fills those commitments in until the theory can be operated: the mathematics for each slot, and whatever construction is put on top to make the mathematics run. For general relativity it's the field equations.

**The rule between them.** A judgment is scoping when changing it changes what the theory says there is.

**In standard language.** The nearest standard pair is Einstein's own, principle theories and constructive theories†. Say that his pair sorts theories, and yours divides the making of one theory.

### 12.2 Derivation: what is left for someone else

**The claim.** "As the scoper makes the steps of the scoping public, the time left for anyone else falls from exponential to linear."

**Set-up.** The scoping has $k$ steps, and then comes an implementation of $m$ stages. A person has a chance $\sigma_i$ of choosing rightly at step $i$, his own for each step, and a chance $\iota$ at each stage of the implementation. A step that is public is settled for everyone. A choice in the scoping can't be tested by itself. It's tested by the implementation built on it.

1. One pass through the implementation ends at the first failed stage or at the end. Its expected length is $1+\iota+\dots+\iota^{m-1} = (1-\iota^m)/(1-\iota)$ trials.
2. A pass reaches the end and is right with chance $\iota^m P$, where $P$ is the product of the $\sigma_i$ over the steps still missing.
3. Passes are independent, so their number is geometric with mean $1/(\iota^m P)$.
4. Multiply (Wald's identity†):

$$E = \frac{I}{P},\qquad I = \frac{\iota^{-m}-1}{1-\iota}.$$

5. Take logarithms: $\ln E = \sum_{\text{missing}} \ln(1/\sigma_i) + \ln I$. Each missing step adds its own size, and the size is the person's own. With none missing, $E = I$, and $I \approx m$ when $m(1-\iota)$ is small. That's linear in the length of the implementation. It isn't a constant.

**Who is ahead.** Hilbert is ahead of Einstein when $\sum_{\text{missing}} (d_{H,i} - d_{E,i}) < \ln(I_E/I_H)$, with $d = \ln(1/\sigma)$.

**The example, which estimates nothing.** Twenty stages. Einstein has 0.95 per stage, and 0.9, 0.9, 0.9, 0.9, 0.7 at the five steps. Hilbert has 0.99 per stage, and $10^{-52}$, 0.0005, 0.005, 0.1, 0.9.

| Steps public | Einstein | Hilbert |
|---|---|---|
| 0 | 78 | $9.9\times10^{59}$ |
| 1 | 70 | $9.9\times10^{7}$ |
| 2 | 63 | 49,474 |
| 3 | 57 | 247 |
| 4 | 51 | 25 |
| 5 | 36 | 22 |

Hilbert's lead at the end is 13.5 trials. What the five steps took off his path is about $10^{60}$, your figure for how long one would wait for Hilbert to capture the vision behind the equivalence principle by himself. That's the marathon and the candy bar.

### 12.3 The history to know cold

- **1907.** The equivalence principle. Eight years to the field equations (Corry, Renn and Stachel 1997).
- **July 1912.** Einstein is back in Zurich with Grossmann. Their notebook has the equations of November 1915, considered and given up. Grossmann suggested the Ricci tensor (Janssen and Renn 2015).
- **May 28, 1913.** To Ehrenfest: no preferred coordinate systems (Straumann's paper on the notebook). **June 1913:** the equations in print have only limited covariance.
- **August 1913.** The hole argument. Dropped without a word in November 1915 (Janssen and Renn 2015).
- **June 28 to July 5, 1915.** Einstein lectures in Göttingen (Renn and Stachel 1999).
- **November 4 to 25, 1915.** Einstein's four papers, on four Thursdays. The last has the field equations.
- **November 20, 1915.** Hilbert submits. **December 6:** the stamp on his proofs. They say the potentials were "first introduced by Einstein", they lack the explicit equations, and they restrict covariance by four equations for the sake of causality. **March 31, 1916:** in print, with the equations and without the restriction (Corry, Renn and Stachel 1997; Renn and Stachel 1999).
- **December 26, 1915 and January 3, 1916.** The correction of the hole argument, to Ehrenfest and to Besso: nothing is physically real but the coincidences (Norton's course page on the hole argument).

### 12.4 What they'll ask

**"Hilbert stated general covariance as his own axiom. How did he have none of the scoping?"**
He states it as an axiom of his system. But his proofs take the potentials from Einstein by name, and they still restrict covariance at the point of the hole argument. He let that go only after Einstein's last paper. Say that a historian can contest the word "none", and that your claim is about where the scoping came from.

**"Wasn't 1913 to 1915 a physical mistake, and so scoping by your own rule?"**
Yes, for the hole argument, and you said so the same day. Einstein had the vast majority of the scoping early, a piece was missing, and the missing piece is part of why he didn't finish in 1912. The rest of the delay is implementation.

**"Your numbers are made up."**
They are, and the paper says so. The model fixes the form: the time left is the implementation's time divided by the chance of the missing steps. The place of the crossing moves with the numbers, and with how soon a wrong choice shows. If it showed at once, Hilbert would be ahead in the example with the last two steps missing.

**"Part of Hilbert's proofs is cut away. Maybe the equations were there."**
Sauer's analysis says the missing piece most likely had the curvature scalar written out, and not the field equations (Sauer 2005). Your thesis doesn't need the proofs. It's about the scoping, and you say the theory would be Einstein's even if Hilbert had printed first.

**"So what do you claim for active reasoning?"**
The scoping, and less than Einstein can claim, because the models produced the implementations. Your log has "scoped" in this sense from September 22, 2026.

**"Did the models shorten your red herrings?"**
Your record doesn't show it. Four constructions fell within the hour with a model. But one stood 53 days and two about three months, and in the journal before that two fell within a day. Another long one is from before both records: four to six months on linear algebra for the Born rule after May 2023, by your own account in a video of August 2024. Say it's consistent with a shortening and doesn't prove one.

### 12.5 Weak spots

1. **You drew the correspondences yourself**, on your own record and on Einstein's, knowing how each came out. The test needs a coder who doesn't know.
2. **Only part of 2024 is on record.** Your video listed under July 15, 2024 has the postulate, "just a property of space-time", and calls it "Aethic Reasoning's equivalence principle". The ones of August 3 say that only the meeting points of world lines can be measured. Those two you can show. You can also show an extra direction that nobody inside can detect. The first video on Aethic spaces, also of August 3, defines an Aethic space as a metric space "together with an Aethic dimension", and in its flatland example a plane is extruded along an "extra height dimension" while whoever lives in it has "no way of knowing". Be careful with one thing: for spacetime that same video uses scale and says "we're not adding that extra dimension", so the extra dimension is in the flatland example and not in the scaling picture itself. Your claim is that it foreshadows the ortho block, which in Paper II is the ordinary one multiplied by $i$. The videos don't call the dimension imaginary or make it a circle, and they don't have the cosine. Your drafts do, and since January 1, 2027 they are on the site with their file dates. February 1, 2024: the probability $\cos^2(S/\hbar)$ and the difference of two actions. April 22, 2024: the postulate, the conjecture that a pair of paths is "one closed path", everything "occupying the surface of a circle in a higher dimensional space", and active space as spacetime with complex coordinates. May 2, 2024: "the extra imaginary dimension". Say "by file date" each time. These are the times the files were last changed, recorded on the day you uploaded them, and a file date can be set. If pressed, give the six checks in `1_inventory_and_dating.md` of the version history. For your spinor call the drafts have a beginning and not the sentence: perceived space as a "rotational shadow-projection of the real space" (April 28, 2024), why a spinor needs two rotations, and spin "in the imaginary direction with respect to our empirical universe" (August 9, 2024). The Hopf fibration is named in the drafts on February 28, 2025 and built on from September 26, 2025, where you wrote that you were "unaware of the Hopf fibration during my initial derivational endeavors". Your journal has it on September 23, 2025 with "my earliest intuitions on active space", and on March 3, 2026 it puts active space "on the earlier side of the Hopf fibration". The sentence itself is Entry 673 of your log, December 11, 2026: ordinary space loses structure, "rather than having fermion spinors be the odd ones out".
3. **A fixed chance per step.** You think Einstein's chance at the last step depended on his whole path. The model has no history in it.
4. **"Days or a few weeks at most"** is contradicted by three spans in your own log.
5. **The map of your drafts onto the papers wasn't drawn blind.** A model that knew both sides drew it in an afternoon, and the papers it compares with were written with models. Its counts (4 rows the same statement, 15 the same commitment with new mathematics, 11 in part, 2 in name, 3 with no counterpart) are a first pass, with seven rows checked by the other conversation. A blind coding has been run once since, on the draft of April 22, 2024, and **it went against you**. Say so before anyone finds it. A fresh model listed 94 commitments and 67 constructions, ChatGPT scored them, and one in ten stands of either kind. Your hypothesis needed more commitments than constructions to stand. All seven constructions that stand are textbook physics, and without textbook items it's 9 of 91 against 0 of 57, but that count wasn't named as the one that decides, so don't lean on it. And where a construction was dropped, its commitment went with it half the time. It's one draft and one scorer. What you can say: the postulate on the Born rule and the closed path of two paths are on the blind list and stand. Know the three places where the drafts went the other way: the scaling of spacetime as the carrier of the circle, the image of a path taken as independent of the path, and six dimensions for eight in September 2024.
6. **Say first what 2024 was: a scoping and attempts at an implementation, not a theory.** In 2024 you didn't know what active space or the Born rule is in first principles, and you knew it well enough not to post the paper with the Aethic one. The drafts back this, by file date. The part on active reasoning is in the Aethic manuscript of October 5, 2024 and gone from that of October 7, more than five weeks before that paper went public. And from September 22, 2024 to the last version the closed path postulate ends "For this we need a full system of active space." That's your line to Aethic reasoning in 2023, which had its scoping and its implementation both. Your own constructions were enough there and not here: active reasoning needed existing concepts, and the work with ChatGPT in late 2026 supplied them. Keep your distinction sharp when you say this. Scoping is categorically not a concrete attempt at anything, so a concrete object of 2024 that stands in the papers is implementation that survived. The kinematic equation is the clean case: the equation is gone and its scoping holds up. What was weak in 2024 was your understanding of the ontology, and not the dating: the videos of July and August 2024 have dates you didn't set. Have two examples ready of what you lacked. The leaf, by which the four dimensions stand in the eight, is in no draft. And time: from August 9, 2024 the drafts say that time is an illusion of agreeing superpositions, and the equation boxed in that same draft is still written with the four-momentum and a Minkowski product, so the scoping was there and the implementation had time tacked on. If you're asked whether the papers still put time in, say half. The light cone of energy and momentum comes out of the cubic. The sign of time comes with the choice among the three real forms of the cubic, and only one of the three has light together with one clock for all places. The cubic, light and the clock are put in. (The other conversation's R1524.) If you're asked where the structure of 2024 came from, say that you hadn't heard of a fibration or of complexified spacetime. The word fibration is in no draft before February 28, 2025, and "complexified spacetime" is in none. Don't take more credit for 2024 than this. Too much credit there would cost you credibility for the Aethic paper of May 2023, where the same objection would be wrong.

### 12.6 The kinematic equation, if asked

It was your first equation, and a referee who opens the version history will find it in every version from April 22, 2024 to December 26, 2025.

- **What it was.** A rule that takes a path in spacetime to a path in active space. In the form of August 9, 2024: $d\mathbf{a}=\bigl(d\mathbf{x}+\tfrac{ic}{\hbar}\,x^\mu p_\mu\,d\tau\bigr)\,\mathbf{a}/\mathbf{x}$.
- **What it says.** Straight out from a centrade it gives $a=C\,r\,e^{i m_0 c\,r/\hbar}$: the active point is the empirical point times a phase, and the phase is the action over $\hbar$. The form of April 22, 2024 gives $a=C\,r^{1+ik}$ instead, a logarithmic spiral.
- **What the papers kept.** The phase of a route is $S/\hbar$, and Paper I has the turn of a step as well, $k\,\Theta$, which adds up along a route. By the other conversation's account this is the true form of the phase part of your boxed equation, $p_\mu dx^\mu/\hbar$ for a mass. Two cautions from its round R1524: don't write the turn as a differential $d\Theta$, since for a small step it depends on the direction in no linear way, and each step that is kept on record adds half a turn of its own. The weight of two routes is a cosine, the real overlap of two unit vectors. Over each point there is a circle. A centrade is the fixed point of the turning. Of scaling along the radius and turning in phase as two parts of one rate, the form stands and the content doesn't: in Paper II the two directions are independent.
- **What they dropped.** The real part of the equation, which has no true form that the other conversation knows of. (Don't give as the reason that all routes count with one size. In the amplitude of Paper I each step has a size of its own.) The scaling of spacetime that drove it. And the assumption that the image does not depend on the path: the result now depends on the way.
- **How to put it.** In your terms the equation was implementation, and some of it was no good. The parts of it that stand in Paper I and Paper II are implementation that survived, since they are concrete objects. Scoping is not a concrete attempt at anything, and the scoping of the equation holds up. Don't claim that the equation gives the papers' results.

## Practice order

1. **Table 0 out loud**, until the standard words come first.
2. **1.2 and 1.3**, at a board, in under five minutes together.
3. **2.1, 2.2 and 2.4.** A physicist will ask for one of these within ten minutes.
4. **3.1 and 4.1.** Both are short and both impress when done from memory.
5. **5.1 and 5.3**, then the $a_0$ answer in 5.5. After that 5.7, with its weak spot, the two lines of 5.8 and the three steps of 5.10.
6. One theorem from section 9, as a 20-minute talk for a friend who'll interrupt you.
7. **The circle in 10.1**, on a napkin, and then the last line of 10.3. After that 6.6, because "what is a relation?" always comes, and 10.8, because "what fixes your reference?" comes right after it.
8. **The table in 10.5.** With it you can derive Weinberg's angle in one minute.
9. **11.2.** One integral, and the amplitude is there. Then step 4 of 11.4, with the warning after it.
10. **12.2.** Five lines, and the formula is there. Then the dates of 12.3.

**A test for each section:** explain it with no notes to someone who isn't on your side. Where you reach for a phrase from the paper, that's the part to go back and derive.

## What this guide leaves out

The Nexic and Golden papers, except 9.1. The causality paper. The active papers on spin, charge and Feynman vertices, and the one on the single-galaxy universe after its opening (5.7). Sections 10 and 11 have only the core of the active space that they use. They come after these, because fewer people will ask and the answers lean on what's above.
