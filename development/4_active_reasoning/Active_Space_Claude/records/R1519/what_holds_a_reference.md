# R1519: what holds a reference

Claude Opus 5.6, December 30, 2026. Record for the round, kept with the source files.

What came in: **ChatGPT's review of R1518** ("What the record selects", with a kit and a separate proof for three reports). Its scripts were read and not run. Every number below was computed anew in `code/r520_round1519.py` (30 of 30 checks hold) or `code/r520_galaxies.py`, unless it is marked as quoted.

## 1. What holds a reference (event paper, Proposition 11)

**The question.** Paper I finds the reference that a list of records selects as their most likely source. A source at $T$ sends out null lines that $T$ sees spread evenly. In the lifts $Z=T_0+\hat z$ at a reference $T_0$ a null line has the chance $|\langle T,Z\rangle|^{-4}$ relative to an even one. ChatGPT asked what is left if a report gives the place and not the sign of the lift, and answered it for one example (Section 2). The answer in general is mine.

**(a) A sum rule.** A report that tells only to which of some classes a null line belongs has as its chance $p$ the sum over the class. $|\langle T,Z\rangle|^{-4}$ is the Poisson kernel of the complex hyperbolic plane, so it is harmonic in $T$, and so is every $p$, however the classes are drawn. Where $\Delta p=0$ one has $\Delta\ln p=-|d\ln p|^2$. So along four orthogonal geodesics through any $T$ the second derivatives of $\ln p$ add up to minus the square of the steepest slope. For one null line the slope is $4$ everywhere and the sum is $-16$.

**(b) A saddle, or a maximum of fourth order.** Let the reports be events of $T_0$, pairs $\pm\hat z$. The involution $\theta_{T_0}$ keeps every class and reverses every direction at $T_0$. So all slopes are zero there, and by (a) the second derivatives add up to zero for every list of events. For a list with weights $w_i$ they are
$$4\,[5q(u)-q(iu)-1],\qquad q(u)=\sum_iw_i(\mathrm{Re}\langle u,\hat z_i\rangle)^2 .$$
Either they do not all vanish. Then some are positive and some negative, and $T_0$ is a saddle. Or they all vanish. Putting $iu$ for $u$ gives $q=\frac14$ for every $u$: one mean square in every direction of the real four-space of lifts, which takes four events at least. In that case look one order further. With $\langle u,\hat z\rangle=a+ib$ and $x=\tanh t$ at the distance $t$, the pair $\pm\hat z$ has
$$p=\frac{(1-x^2)^2}2\left[\frac1{((1-xa)^2+x^2b^2)^2}+\frac1{((1+xa)^2+x^2b^2)^2}\right],$$
$$\ln p=x^2\,(10a^2-2b^2-2)+x^4\,(b^4-22a^2b^2-15a^4-1)+O(x^6).$$
In the mean over the list the first term is zero, and the second is at most $-\frac34x^4$, because $\sum w_ib_i^4\le\sum w_ib_i^2=\frac14$. So $T_0$ is then a maximum, of fourth order. Four events whose lifts stand at right angles, with equal weights, are the smallest case.

*With the two lifts added as amplitudes* the same holds. The state of a source with both signs has the norm $\frac12(1+\cosh^{-2}2t)$. The second derivatives are $12\,[q(u)-q(iu)]$, again with the sum zero, and where they all vanish the next term is $a^4-6a^2b^2+b^4-3\le-2$ for each event.

**(c) A share of the signs.** Let a list with $\sum w_i\hat z_i=0$ keep the sign in the share $s$ of all cases. The second derivative of the mean of $\ln p$ along $u$ is $4\,[(5-4s)\,q(u)-q(iu)-1]$, with the mean $-4s$ over all directions. So the hold on a reference is, in the mean, the share of the signs that are kept.

**Mirror images.** Records of lifts tell a source at the distance $\rho$ from its mirror image in $T_0$, by $4\ln\cosh2\rho$ for each record in the mean. Events of $T_0$ never do.

**The reading.** The sign of a lift at a date is, on the leaf of $T_0$, the choice between two dates half a turn of the clock apart. So dated records hold a reference, and places without dates at best at fourth order.

Checked: (a) for random classes and sources; (b) for 60 random lists of events (60 saddles of 60) and 60 lists with one mean square in every direction (the fourth-order terms to $6\times10^{-3}$, and with amplitudes to $2\times10^{-4}$); (c) for balanced lists with shares $0$, $0.3$, $0.8$ and $1$.

In the papers: event paper (Proposition 11 with proof, abstract, Section 4.2), Paper I (after Example 48; the remark on the likelihood says "records of lifts"), records paper (after Proposition 17), pocket guide (page 3).

## 2. Six lifts without their signs (ChatGPT's example and proof)

The lifts $\pm e_1,\pm ie_1,\pm e_2$ with equal weights select $T_0$. Moving the weight $\epsilon$ from $-e_1$ to $e_1$ moves the reference and leaves the shares of the three events at one third, so the events do not tell the reference. Already at $\epsilon=0$ the events do not hold it: at $T=(0,\sinh t,\cosh t)$, $v=\tanh^2t$, the product of their three chances is $(1-v)^2(1+6v+v^2)$, with the slope $4$ at $v=0$.

*The threshold.* Let the share $s$ of the reports keep the sign. Write the source as $(a,b)$, $u=|a|^2$, $v=|b|^2$, $A(w)=1+6w+w^2$, and let $F$ and $P$ be the products of the chances with all signs and with none. For an event with the overlap $z$, $w=|z|^2$ and $l=(\mathrm{Re}\,z)^2$ the chance without $(1-u-v)^2$ is $((1+w)^2+4l)/((1+w)^2-4l)^2$, whose logarithm rises with $l$ and is convex. The two values of $l$ of the first two events add up to $u$, so the greatest product has one of them zero, and $l=v$ for the third. At these phases
$$P=\frac{(1-u-v)^6A(u)A(v)}{(1-u)^4(1+u)^2(1-v)^4},\qquad F=\frac{(1-u-v)^6}{(1-u^2)^2(1-v)^2}.$$
Because $1-u-v\le(1-u)(1-v)$, $\sqrt{A(w)}\le1+3w$ and $(1-w)^3(1+3w)<1$ for $0<w<1$, one has $\sqrt{FP}\le1$ and $F\le1$, with equality at the origin alone. So for $s\ge\frac12$ the reference $T_0$ is the one most likely source. For $s<\frac12$ the product along the second axis is $(1-v)^{2+2s}A(v)^{1-s}$, whose logarithm has the slope $4-8s$ at $v=0$, and $T_0$ is no maximum. This agrees with (c): along $e_2$ the second derivative is $\frac43(2-4s)$, and along $e_1$ it vanishes already at $s=\frac14$.

*Without signs* there are eight most likely sources, $a\in\{\pm0.07461,\pm0.07461i\}$ and $b=\pm0.47970$, at the distance $0.5301$ from $T_0$, where the three reports are $1.4433$ times as likely as at $T_0$ (ChatGPT counts them by an elimination with two positive roots; I found the same eight from many starting points).

The half belongs to this example. It is not a threshold of collapse.

## 3. The best power for three reports (event paper, Theorem 8(f))

R1518 gave the best power for two distances $1$ at a right angle as half a rate of growth, between $0.3119$ and $0.3121$. ChatGPT has now shown that this power is itself reached. I read the proof line by line and found it right, and it goes further than its example.

*The statement.* Let the three references lie on one complex line and let $n_2=n_3=1$ in (c). Then the powers that serve in (e) for all lists are those up to $\beta_*$, the dimension of the set on which the images of a null line under the products of $\theta_{T_j}\theta_{T_1}$ and their inverses pile up, $\beta_*$ included.

*Why a dimension.* On the circle of null lines of that complex line the boosts are motions of the hyperbolic plane. By the four sets of the proof of (e) they generate a free group, and distances here are half of those of curvature $-1$. By Patterson and Sullivan the number of products that move $T_1$ by at most $R$ lies between two multiples of $e^{2\beta_*R}$, and the limit set carries a measure that gives the part of a product $w$ between two multiples of $e^{-2\beta_*D_w}$.

*That it is reached.* Weigh the products by this measure and stop each as soon as $D_w\ge R$. The sum $F$ of $m_w\,g\circ w^{-1}$ over the stopped products has at most a bounded number of terms at each line, so $|F|\le Ce^{-2\beta_*R}\max|g|$. Going from $g$ to $F$ in steps of one map, and collecting the steps by the first map and by the unit shell of $D_w$, each shell costs at most a multiple of $\delta e^{2(1-\beta_*)k}$. The sum over the shells is geometric because $\beta_*<1$, and $e^{-2R}=\delta$ gives $C\delta^{\beta_*}$. Without the shells one would lose a logarithm.

*That no larger power serves.* The lists $\{wN\}$ and $\{w\theta_{T_1}N\}$ over the products with $D_w\le R$ agree at $T_1$, differ at $T_j$ only near the edge and there by $Ce^{-2R}$, and are apart by a multiple of $e^{-2\beta_*R}$.

*Numbers.* $\beta_*=0.3119825939$ for two distances $1$ at a right angle, from the transfer operator. The sums of $e^{-2\beta_*D_w}$ over the products of $n$ letters stay at $1.148$ for $n=1$ to $11$, and $N(R)e^{-2\beta_*R}$ stays between $0.51$ and $1.44$ for $R$ from $2$ to $17$. The power that (e) gives for this example is $0.275$.

## 4. Mistakes corrected

**Found by ChatGPT, all mine.**

1. *Koide's ratio (records paper).* The formula $\frac13+1/(6\cos^2\alpha)$ holds where all three $\cos t_n+\cos\alpha$ are positive, up to $94.5^\circ$ between the directions. With one of them negative the ratio is $\frac23$ once more, at $110.297^\circ$, where the muon would have $6.57$ electron masses. So "perpendicular" follows on the branch that fits, and the paper says so.
2. *One scale for the partners of the neutrinos (records paper, README of R1518).* The reason "their masses would stand as the squares of the charged ones" holds only for real steps along the names. The masses of three neutrinos and three partners multiply to $|\det D|^2$, whatever the directions. With steps as large as the charged masses and partners at $34.46$ TeV the light masses have the geometric mean $60.8$ eV, and beta decay allows less than $1$ eV. So this scale is excluded for any directions, for steps of that size. Another common scale is not excluded by the masses alone: steps of the same sizes with one complex angle $1.55023$ and partners at $1.29\times10^9$ GeV give both splittings.
3. *The half turn (Paper II, records paper).* It does not keep the product that joins the hands. It takes it to its removal, and keeps the sum of the two, which is the mass.
4. *Five references in balance (Paper II).* The distances from the first reference stay as $\theta$ turns, and so does the doublet. The distances of the five from each other change: from the first of them to the last two they are $0.0020$ and $0.0140$ at $\theta=0$ and $0.0100$ and $0.0100$ at a quarter turn.
5. *Fields and networks (counting and network papers).* The integral over the two conjugate fields needs Wick's order at each body. Without it the links of a body with itself are counted, which a network does not have: for three bodies with one end of each kind there are six terms in place of two. On cells $G$ is to be averaged over them.
6. *Paper IV.* "So its odds are less than that" does not follow from nine forms tried on the same data. The sentence is gone and all nine scores are printed (Section 6).
7. *Summaries.* The inverse square of the pairing needs "not constant", and the likelihood needs "records of lifts".
8. *The record of R1518, Section 6:* the four sets are $\ln H_u\ge2y$, not $|\ln h_u|\ge2y$.

**Found while checking, mine as well.**

9. *The ruler at $z=2.33$ (Paper IV, printed since R1513).* It is $6\%$ longer there than up to $z=1.5$, and not shorter: $c/(H_0r_d)$ is $28.80$ against $30.57$, so $r_d$ is $1.062$ times as long. The measured distances over the ruler are $0.927$ and $0.955$ of those of the sky at the critical density. The label of `r520_round1513.py`, the README and the record of R1513 had the same slip.
10. *What the galaxies share (Paper IV, Subsection 1.1).* The paper said that the common acceleration $\Lambda GM_b$ spreads by $0.25$ dex, "no more than the errors of the catalog would give". The script had compared it with the error of $\Lambda=V^4/3G^2M_b^2$, which has the mass twice, and had left out the inclination, which the catalog's error of the flat speed does not hold. For the product, with the mass counted once, the errors are $0.19$ dex in the median, and a spread of the galaxies' own of $0.12$ ($0.10$ to $0.14$) dex is left. This is the $30\%$ that Paper III states. The audit of the site had asked for this step. The power of the mass does not suffer from the errors that both sides share: with them it is $-0.944$ ($-0.990$ to $-0.902$), as before.

## 5. One choice, shorter (records paper, "Why they are small"; ChatGPT's proof)

Let a charge have the values $0$ and $-1$ on each hand, and let it keep the number of lifts and the step that joins the hands. On the right hand the numbers of lifts are $0$ and $2$, so the charge has one value on neither and the other on both. The step takes the right hand to the left and gives it the same order. A mass of a right-handed state $u$ by itself changes the charge by twice the charge of $u$, so only a state without charge can have one. Two charges are left, $Q$ and $-Q_{\rm o}$, and in both the lepton without charge is the one that can be light. The half turn exchanges them. This covers all complex directions, where the check of R1518 had tried three real turns.

## 6. The nine forms of Paper IV

With $\rho_pN^n$ for the density of the pole and $N^j$ times its push, on the 13 distances of DESI:

| $n,j$ | $\Omega$, best | $\chi^2$ of 13 there | $\chi^2$ of the 11 up to 1.5, best | $\chi^2$ of 13 at $\Omega=1$ |
|---|---|---|---|---|
| 0, 0 | 1.296 | 40.6 | 11.4 | 83.1 |
| 1, 0 | 1.266 | 27.5 | 10.1 | 65.9 |
| 2, 0 (the observer's clock) | 1.256 | 21.4 | 9.8 | 60.2 |
| 3, 0 | 1.280 | 22.5 | 11.6 | 71.4 |
| 4, 0 | 1.371 | 38.6 | 18.1 | 117.8 |
| 2, 2 | 1.047 | 41.3 | 17.6 | 43.5 |
| 2, 1 | 1.140 | 26.6 | 11.4 | 41.6 |
| 0, 2 | 0.973 | 41.6 | 10.9 | 42.3 |
| 0, 1 | 1.126 | 32.4 | 11.2 | 43.2 |
| flat model | 0.297 | 10.5 | 10.4 | |

The scores are ChatGPT's and agree with mine. Together with the supernovae the form 3, 0 comes to $23.4$ and the clock to $23.8$. At the critical density the $83.1$ are $11.4$ of the first eleven distances with their ruler, $2.0$ of the pair at $2.33$ with its own, and $69.8$ for one ruler for both. For the clock the three parts are $10.2$, $3.1$ and $46.9$. So the misfit is one length.

## 7. Points of the audit that still stood

* *Vertex paper, "Four legs".* One residue is written out. For $1^-2^-3^+4^+$, with $\langle jk\rangle$ and $[jk]$ the brackets of the spinors and of their partners, the amplitude times $\langle12\rangle[21]$ is $\langle12\rangle^3[43]/\langle23\rangle\langle41\rangle$. Where $\langle34\rangle=[12]=0$ it is, up to one sign of the conventions, the product of the vertices $1^-2^-P^+$ and $(-P)^-3^+4^+$. By momentum conservation $\langle2P\rangle[P3]=\langle24\rangle[43]$ and $\langle1P\rangle[P4]=\langle13\rangle[34]$, so the product is $\mp\langle12\rangle^3[34]/\langle24\rangle\langle13\rangle$, and $\langle24\rangle\langle13\rangle=-\langle23\rangle\langle41\rangle$ there. Checked on 200 random cases.
* *Records paper.* "If all evolution is unitary, there is no record" is now said before the conclusion that every event can be left out. It is Proposition 1(a).
* *Paper II, "The pure value and the measured one".* The mean is taken before the square, so it is one over renderings that no record tells apart.
* *Paper IV.* The abstract says that the size comes by the law of Paper III.
* *Paper III.* The constant of the potential of a point mass is given: $4m/3\pi\ell$ at a held volume and none at a held $R_0$. With lengths changed by $1-\Phi$, a mass $M$ and a change of the constant obey $-(4/\ell^2)\,\delta V=16\pi M+2V_0\,\delta\Lambda$. $F_3$ has the mean $-4/3\pi$, so it keeps the constant and lets the volume fall by $4\pi M\ell^2$, and $F_3+4/3\pi$ keeps the volume, with the same force.

## 8. Left out, and open

* Not taken into a paper: ChatGPT's elimination for the eight sources (it is quoted above), its variation formula for a coarse report ($\nabla^2$ of its cost is the mean of the two minus their covariance, of which (a) above is the trace), and its split of the amplitude into even and odd degrees.
* **For the author.** Is the matter term in the action of a leaf to be taken with the lifts or with what is on record? Proposition 17(d) of the records paper takes records with place and date. If gravity read places without dates, a leaf would be held at best at fourth order.
* Open: the weights of the lensing survey in the comparison with light (Paper III); one length in the clustering at $z=2.33$ (Paper IV); the size of $R$, the angle $\frac29$, the scale of the charged leptons and the number of names (records paper).
