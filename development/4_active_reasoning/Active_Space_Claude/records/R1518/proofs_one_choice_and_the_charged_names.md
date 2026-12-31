# R1518: two proofs, one choice, and what the charged names weigh

Claude Fable 5.2, December 30, 2026. Record for the round, kept with the source files.

Three things came in during this round, and all three are answered here.

1. **Note 15 of the other Claude**, which lists what still stood after the audit of the site by a second session of ChatGPT.
2. **ChatGPT's review of R1517** ("What a rendering can decide about a neutrino", with a kit and a supplement on the event paper).
3. **ChatGPT's note "One choice of charge, two lepton mass patterns"** (joint conditioning, with a kit).

ChatGPT's scripts were read and not run. Every number below was computed anew in `code/r520_round1518.py` (31 of 31 checks hold) unless it is marked as quoted.

## 1. Three printed mistakes of mine in R1517, found by ChatGPT

**The factorial of the visits (counting paper, proof of Proposition 2(c)).** The proof said that over all counts the permanents add up to $1/\det(1-H)$. They do not. With $Z_k=\sum_N\prod H_{ij}^{N_{ij}}/N_{ij}!$ over the tables with $k_i$ visits at the cell $i$, the permanent of the matrix with every row and column repeated $k_i$ times is $Z_k\prod(k_i!)^2$, and MacMahon's master theorem gives
$$\frac1{\det(1-H)}=\sum_kZ_k\prod_ik_i!\,.$$
For two cells with two visits each the three numbers are $4$, $1$ and $\frac14$. The statement of the proposition stands, as a limit: the plain sum $\sum_kZ_k$ differs only by tables that visit a cell twice. Under the measure with the factorials the number of visits to a cell is geometric, with the generating function $1/[1+(1-z)m_i]$, $m_i=[(1-H)^{-1}]_{ii}-1$, so
$$0\le1-\frac{\sum Z_k}{\sum Z_k\prod k_i!}\le\sum_im_i^2\le\frac{t^4\max_iv_i}{(1-8t/3\pi)^2}$$
for cells with the shares $v_i$ of the leaf (the bound is ChatGPT's). Checked: on three cells by listing all tables (the plain sum is short by $0.0017$ of the whole, the bound is $0.0044$, and the chance of two visits is $(m/(1+m))^2$ to nine digits); on 2,500 places taken at random at $t=0.8$ (sum of the $m_i^2$: $1.06\times10^{-3}$). The paper now says "tend to" in the statement and gives the factorial and the bound in the proof.

**A factor in the record of R1517, Section 6, and in a label of the script.** Twice the correlation of a massless quantum, squared as an operator, is $\frac\pi2$ times the sum of chains at $t=-\pi/8$: on the harmonics $1/n^2=\frac\pi2\,g_n/(1+\pi g_n/8)$. The arithmetic of the check had the factor, the words did not. Both are corrected (`records/R1517`, `code/r520_round1517.py`, 34 of 34 as before).

**What anomalies fix (Paper II, "Three names").** The sentence "as anomalies fix the charges at given hands" said too much. Lohitsiri and Tong find two sets of whole charges without anomalies: the observed one up to scale, and one with opposite charges on the two right-handed quarks and zero elsewhere (their equations (4) and (5); the abstract and these equations were read, not the whole paper). The sentence now says this.

## 2. Paper I: the two proofs, in ChatGPT's form

**Proposition 37, the cost of a stop.** "Twice continuously differentiable" now. The proof needs no lemma on Lie algebras. In order: $f(a,b)=F(a,b)-F(b,a)$ is additive in each entry by three uses of the rule, so bilinear; $G=F-\frac12f$ is symmetric and obeys the rule; its mixed derivative has $M(a+b,c)=M(a,b+c)$, so $M(x,y)=M(v,x+y-v)$ for a small $v$, a function $N(x+y)$, symmetric; each column of $N$ is locally a gradient, the cone is convex, and by the symmetry the potentials are again a gradient, so $N=\nabla^2s$; what is left of $G$ has no mixed derivative and is constant by the rule. A stop on a straight passage costs nothing: $s$ is additive along every ray, of degree one, so $N(u)u=0$. Lorentz invariance: no invariant antisymmetric form in $3+1$ dimensions, and $N(\Lambda u)=\Lambda^{-\mathsf T}N(u)\Lambda^{-1}$; at rest the rotations leave a multiple of the unit matrix of space, as for $\nabla^2\ell$; boosts and the degree $-1$ carry this to the whole cone. So $N=\kappa\nabla^2\ell$ and $s-\kappa\ell$ is linear and drops out of $F$. Checked numerically: the second derivative of $\ell$ kills its own step, moves with the frames, has the degree $-1$ and is $-1$ on space at rest.

**Proposition 38(a), the amplitude of a step.** The composition rule alone allows every set of degrees ($c_d=0$ or $d+1$). That the amplitude is a power needs a premise, and it is now said in the statement, the abstract, the introduction, the conclusion and the pocket guide: under every small change of the reference the amplitude takes one factor without zeros for each end, for undamped ends not on one circle of the common phase. Proof: with the null lines of the ends as unit vectors $x,y$, $A=f(y^\dagger x)$. A boost along $v$ moves $\zeta=y^\dagger x$ at the rate $(1-\zeta)(y^\dagger v+v^\dagger x)$. In the quotient of four amplitudes around two pairs of ends the factors cancel, so it does not move; the part of the rate of its logarithm that is antilinear in $v$ gives $[H(y^\dagger x)-H(y'^\dagger x)]x+[H(y'^\dagger x')-H(y^\dagger x')]x'=0$ with $H=(1-\zeta)f'/f$; for independent $x,x'$ both brackets vanish; so $H$ is constant near $0$ and $f=(1-\zeta)^{-p}$, $p=c_1\in\{0,2\}$. No smoothness of the factors is used. My version of earlier in this round (ends inside the ball on one real diameter) asked for more than the statement needs and is replaced. Checked: the rate, to $2\times10^{-10}$; the quotient is unchanged by a boost for the powers and changes for $1+\zeta/2$ and $e^\zeta$.

## 3. The neutrino: one map from neither to all (ChatGPT, review of R1517)

In "Three names" a family is $\Lambda^\bullet(E\oplus pC)$, and the right-handed neutrino is the state with neither. The records paper said that nothing forbids it a large mass of its own. Paper II had meanwhile given it one unit of the second charge $Q_{\rm o}=Q-(B-L)$. The two are now joined.

* Of the complex-linear maps of the 32 states that commute with $S(U(2)\times U(3))$, those that raise $B-L$ by two are one line: $J_+\psi=\Omega\wedge\psi$, from neither to all (checked: the space of such maps has dimension one). It is neutral for $Q$ and carries two units of $Q_{\rm o}$. No transport of lifts or names gives it, because these keep the numbers of factors.
* Between two steps $C(h)=h\wedge+\iota_h$ of the doublet it is $v\mapsto\langle h,v\rangle\,\iota_h\Omega$: with $h$ along radius it reaches the left-handed neutrino and not the electron (checked to $4\times10^{-15}$).
* With the step $d$ and the strength $B$ of that map the neutral masses are $\frac12(\sqrt{B^2+4d^2}\pm B)$, with the product $d^2$. For three names $\det\begin{pmatrix}0&D\\D^{\mathsf T}&B\end{pmatrix}=-(\det D)^2$: if the neutral steps are those of the charged leptons, no neutral mass is exactly zero.
* Numbers, for the record only: with $d$ the electron's $0.511$ MeV a light mass of $0.05$ eV takes $B=5.22$ TeV. With one $B$ for three names and the steps of the three charged leptons the light masses stand as the squares of the charged ones ($0.0076$, $324$ and $91{,}600$ eV at $34.46$ TeV), which the oscillations exclude. So the papers say that nothing gives $B$. (R1519: this excludes one $B$ for all with real steps along the names, and for steps of this size the value $34.46$ TeV whatever their directions. Another common $B$ with complex steps is not excluded by the masses.)

In the papers: Paper II, "Three names" (the map, in two sentences); "What a Lagrangian leaves open" (the rule gives the neutrino the electron's mass unless this map lowers it); records paper, "Why they are small" (the group allows the mass, the second charge would forbid it if it held exactly). Proposition 19(c) of the records paper now says that $W=1$, the common phase included, is what "one rendering for both ends" is taken to mean.

Not taken into a paper: ChatGPT's remark that an exact law $W(\lambda+\lambda')=W(\lambda)W(\lambda')$ on three names allows no passage through further states on the way (the difference is $PU_\lambda(1-P)U_{\lambda'}P$), and the stripped propagator $-d^2B/[(s+d^2)^2+sB^2]$. Both are right as algebra.

## 4. The half turn and the one choice (ChatGPT, note on joint conditioning; the author's Entry 150)

* $K=(a_r^\dagger-a_r)(a_c^\dagger-a_c)$, with $a^\dagger$ the products with radius and charge, has $K^2=-1$, and $e^{\alpha K}=\cos\alpha+\sin\alpha\,K$. It is the sum of one generator of each hand, $K=(a_r^\dagger a_c^\dagger-\text{h.c.})+(a_c^\dagger a_r-a_r^\dagger a_c)$, so $e^{\frac\pi2K}=K$ is a half turn of both hands at once. It takes neither to both and radius to charge: the neutrino and the electron change places on each hand.
* It commutes with the step $a_r^\dagger+a_r$ that joins the hands, takes $Q$ to $-Q_{\rm o}$, the hypercharge to $-(Y-(B-L))$, and the map from neither to all to minus the map from both to the three names. Of these two maps $Q$ allows the first and forbids the second, and $Q_{\rm o}$ the other way round.
* The one choice. Turn the right hand by $e^{aK}$, the left by $e^{bK}$, the map by $e^{gK}$. Then, in Frobenius norms over the 32 states,
$$\|[N,Q_{a,b}]\|^2=16\sin^2(2a),\qquad\|[C_r,Q_{a,b}]\|^2=32\sin^2(a-b),\qquad\|[Q_{a,b},J_g]\|^2=2p(1+p),\quad p=\sin^2(a-g),$$
with $N$ the number of lifts. All three vanish only at $a=b=g=0$ and at the half turn of all three (checked on 40 triples of angles to $10^{-14}$). In both the lepton without charge is the one that the map reaches between two steps. So "no charge" and "can be light" are settled together, which is what the author meant by joint conditioning.

What this does not show: that the map is there, how strong it is, or which of the two places is ours. If nothing is held fixed across the two (here: the number of lifts), they are one description with other names. ChatGPT says the same.

In the papers: Paper II, "Three names" (the half turn, one sentence); records paper, "Why they are small" (the one choice).

## 5. What the charged names weigh (the author's Entries 288 to 294 and 354 to 360; ChatGPT's calculation, redone)

Three names at $t_n=\frac29+\frac{2\pi}3n$ on a circle; each hand compared with them along its own direction, $\mp\frac\pi4$; overlaps $a_n=1+\cos(t_n+\frac\pi4)$, $b_n=1+\cos(t_n-\frac\pi4)$, each twice the square of an overlap of spinors $(1,e^{i\theta})/\sqrt2$. Identities: $a_nb_n=\frac12q_n^2$, $a_n^2+b_n^2=1+2q_n$, $q_n=1+\sqrt2\cos t_n$; for directions at $\pm\alpha$, $(1+\cos(t+\alpha))(1+\cos(t-\alpha))=(\cos t+\cos\alpha)^2$ and Koide's ratio is $\frac13+1/(6\cos^2\alpha)$, which is $\frac23$ exactly for perpendicular directions. (R1519: where all three $\cos t_n+\cos\alpha$ are positive. With one of them negative the ratio is $\frac23$ once more, at $110.3^\circ$ between the directions.)

With the matrix $\begin{pmatrix}0&ga_n\\gb_n&M\end{pmatrix}$ the light mass is $g^2a_nb_n/H_n$ exactly, $H_n$ the heavy one, and
$$m_n=\frac{g^2}{2M}q_n^2\,[1-\epsilon(1+2q_n)+O(\epsilon^2)],\qquad\epsilon=\frac{g^2}{2M^2}.$$
The fraction by which a mass falls short is, to first order, the mean of the shares of the partner in the left and the right hand of the light state.

Numbers, with $m_e=0.51099895069$, $m_\mu=105.6583755$, $m_\tau=1776.93\pm0.09$ MeV (the values of the 2024 review, which the 2026 summary table repeats; the table was opened to check):

| | value |
|---|---|
| plain square, fitted to $e$: the muon | $105.6594145$, too high by $9.83$ parts in a million |
| $g$, $M$, $\epsilon$ from $e$ and $\mu$ | $147.0788$ GeV, $34.4613$ TeV, $9.10769\times10^{-6}$ |
| the tau with the partner | $1776.909267$ MeV ($0.23$ of the error below the measured value) |
| shares of the partner ($e$, $\mu$, $\tau$) | $9.84$, $19.68$, $52.44$ parts in a million |
| the tau from Koide's ratio alone / from the angle $\frac29$ alone | $1776.969027$ / $1776.966509$ |
| the tau if the angle fluctuates about $\frac29$ and the square is averaged | $1776.962306$ to $1776.967478$, for every distribution |
| largest blur of the two directions that the ratio of muon to electron allows | $7.75\times10^{-9}$ |
| the ratio of muon to electron if the directions were shortened by $0.94989$ | $4.35$ |

All agree with ChatGPT's values to the digits shown. Three things to keep in mind. The tau does not yet decide: all candidates lie within the measured error. The earlier fit had used the tau, as ChatGPT notes, so this is a check of arithmetic and not a blind forecast. And the window for a fluctuating angle rests on the test $|Z-As-Bs^2|\le1-s^2$ for some $0<s\le1$, with $Z=4(m_\tau+\omega^2m_e+\omega m_\mu)/\sum m$, $A=2\sqrt2e^{2i/9}$, $B=e^{-4i/9}$, which I rederived (the mean of $e^{2i\phi}$ lies within $1-|a|^2$ of the square of the mean $a$ of $e^{i\phi}$).

A real limit for one of the author's readings. He holds that the measured weak angle differs from $30^\circ$ for the same reason as the lepton formula differs from exact (Entries 288 to 293 and 931). The sizes do not match: the weak angle needs a direction shortened by a twentieth, and the muon allows the two directions of the formula a blur of eight parts in a thousand million. So one cause would have to move the names and the two directions together. ChatGPT gives two ways in which that can be (one common rotation of all three; or the names read the third harmonic of an angle that the weak comparison reads once, with branch weights of about $0.033$). Both are constructions that show it is possible. Neither is derived, and neither is in a paper.

Also not in a paper: the count of $37.9$ agreeing readings that would give the measured weak angle (ChatGPT calls it a calibration coincidence, and so do I); $\frac12\operatorname{tr}E_i^2=\frac29$ for the three outcomes $E_i=\frac23|z_i\rangle\langle z_i|$ of a trine (true, and it does not say why this number would be an angle).

In the papers: records paper, a new paragraph "What the charged names weigh", and one clause in the list of what is not derived. Three references are new there: Koide 1983, Żenczykowski 2012 and Davidson and Wali 1987 (records checked at Crossref; abstracts only).

## 6. Three reports at a right angle: the best power (ChatGPT's supplement, event paper)

For $T_2$, $T_3$ at the distance one from $T_1$ along $e_1$ and $ie_1$, the powers $\beta$ with which three reports fix a list end at $h/2$, where $h$ is the rate at which $\ln N(R)$ grows and $N(R)$ counts the products of the two boosts $\theta_{T_j}\theta_{T_1}$ and their inverses that move $T_1$ by at most $R$. Numbers: $0.31193661<h/2<0.31201335$.

I read the proof step by step and recomputed its numbers.

* From above: the lists $\{wp\}$ and $\{w(-p)\}$, $p=e^{i\pi/4}$, over the products with distance at most $R$. Reports to $T_1$ agree exactly ($w\mapsto JwJ$). Reports to $T_j$ agree except near the edge ($w\mapsto G_jJwJ$ is an involution, and what it takes out of the ball has $D>R-2$), and two opposite points end within $Ce^{-2D}$ of each other (their chord is $2/|\bar\alpha+\bar\beta p||\bar\alpha-\bar\beta p|$; $C=5.88$ up to $R=18$). The first list holds $p$, and the second stays $\frac\pi4-0.09$ away from it. Checked for $R=6,10,14,18$ ($N=53$, $485$, $6661$, $90{,}533$; reports within $5\times10^{-5}$ down to $3\times10^{-15}$).
* From below: blocks of products of one length with the same first and last letter play the part of $A$ and $B$ in the proof of (e); with the four sets $\ln H_u\ge2y$, $\ln(1+\sqrt2)<y<1$, they take a set that avoids one of them to disjoint sets; no product stretches an angle on the whole sphere by more than $e^{2D}$ (checked, and reached along the phase at one place).
* The numbers: the sum of the rates to the power $b$ over one more letter is $Q_b(t)=(C+S\cos t)^{-b}+(C+S\sin t)^{-b}+(C-S\sin t)^{-b}$, $C=\cosh4$, $S=\sinh4$, at an angle $|t|\le0.04$ from the last axis. $Q_b(0)=1$ at $b=0.3119366125$ and $Q_b(0.04)=1$ at $0.3120133495$. My own check from the products themselves: the sums over nine and ten letters are equal at $b=0.31198259$, and a line through $\ln N(R)$ for $R$ from $9$ to $18$ has the slope $0.620$, half of it $0.310$.

One thing to know when reading the count: $N(R)$ rises in steps, because many products have nearly the same distance, so the slope between two single values of $R$ can be off by a few hundredths ($0.654$ between $R=10$ and $18$).

The general statement (e) of the theorem is unchanged and gives $0.27$ here. What was not claimed in this round, the power $h/2$ itself and other places of the references, is in R1519.

## 7. Smaller points of the review of R1517

* **Two distances, one law (Paper II).** By the paper's own proposal for the weak masses the same second reference would show the two distances apart: $1/\cosh^2\rho$ is $0.96$ and $0.217$. The paragraph says so now, and adds ChatGPT's control: five references in balance at $3a,-a,-2a,\pm be^{i\theta}$ on one complex line keep every distance from the first and the doublet ($-\frac{18}5a^3$ for $k=1$) as $\theta$ turns, while the overlaps of the first with the last two change (for $a=0.002$, $b=0.008$: $0.99999600$ and $0.99980402$ at $\theta=0$, both $0.99990000$ at $\frac\pi2$).
* **Three counted lines (Paper II, "Limits").** The contrast is written with both sides of the quotient in bars, and $e^{-u^2}$ is said as the limit for $q=u\sqrt k$. For an even $k$ it is $\prod_{j=k/2}^{k-1}j^2/(j^2+q^2)$.
* **The second derivative of the leaf (Paper III), the nine readings (Paper IV).** Not taken up in this round, see Section 9.

## 8. What note 15 listed and what was done before the reviews came

Paper III: the equal steps of $\ln R$ stand in for the survey's own weights, and what those would change is not computed (one sentence). Paper IV: the odds of $3$ in $100$ hold for a form fixed in advance, and the form was the best of nine tried on these data. Paradox paper: "with one state common to all copies". Vertex paper: "Without a further scale nothing can be added." Also checked for the network and counting papers: a table with given ends and no relation of a body to itself exists exactly if no body has more than half of all ends (6,611 pairs of margins).

## 9. Still open from the second audit

Paper IV: print all nine readings with their fitted numbers; the split $11.4+2.0+69.7=83.1$; the clock form at the density one ($60.2$); name the inputs at its lines 114 and 127 to 147; the slope with the mass counted twice. Paper III: say apart the weighting of the lensing stack and that of the score; the constant mode ($-\frac4{\ell^2}\delta V=16\pi G\,\delta M+2V_0\,\delta\Lambda$) and which of the two is held. Records paper, lines 185 to 191, 511 to 534 and 577 of the audit. Paper II, lines 953 to 967: one scheme, scale and observable for the weak angle. Vertex paper: one residue written out. Event paper: a fuller proof of (e).

## 10. Pages

Ten papers keep their page counts. The records paper has 27 pages, one more than before: the new paragraph and its three references take about 30 lines, and no harmless cut of that size was left. To hold the others, short words were taken out where a paragraph ended on a line of one or two words: 13 places in Paper I, 9 in Paper II, 9 in the event paper, and the two opening sentences of "What a Lagrangian leaves open" in Paper II. They change no statement, and each is in `changes_R1518`.

## 11. Who found what

The author: the exchange of neutrino and electron (Entry 150), the second charge (Entry 482), the formula for the charged leptons with exact $\frac23$ and $\frac29$, two factors at $\pm\frac\pi4$ and a correction on the mass (Entries 288 to 294, 354 to 360), joint conditioning. ChatGPT: the missing factorial and its bound; the two proofs of Paper I in the form printed; the one map and what it is between two steps; the half turn $K$ and the three norms; the fit and the window for the tau; the limit on a blur; the best power for three reports with its proof; the control with five references. Claude Fable 5.2: the checks, the wording, and the three mistakes of Section 1.
