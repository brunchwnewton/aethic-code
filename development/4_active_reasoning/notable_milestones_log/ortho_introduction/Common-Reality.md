# How a common real slice can emerge

*Entry 811 · The ordinary background · A companion to the three derivations*

**What would the surroundings actually have to agree on?** A common rule for calling a displacement real is already a substantial result. Even after that rule is fixed, a given body can retain a complex displacement. If its ordinary position is obtained by flattening, two different upstream records can have exactly the same ordinary position. The residuals then matter for any attempt to reconstruct the opening.

There are two spaces here. The cubic comparison uses a real eight-dimensional tangent space. The old sphere construction starts in a complex four-space with a symmetric bilinear form. Both admit a precise notion of agreement. To claim that they describe the same ordinary space we have to exhibit a map between them and test it over a patch.

[Fit the conjugation](#fit) · [Flatten an individual record](#flatten) · [Change the weights](#real-lab) · [Join the two selections](#joint) · [Check transport](#patch)

## 1. What the cubic minimum gives us

A [strict pair minimum](Shared-Plane.html#pair) fixes a Lorentzian four-plane $P$ inside the comparison space. Each cubic supplies its own real five-space $S_i=P+\mathbb R n_i$ from the leakage of its products. For the example $n_1=N$ and $n_2=RN$ are independent, so $S_1\cap S_2=P$. This holds locally while the two selected planes agree and the leakage lines remain independent. With three frustrated families even the first equality of the planes can fail. A fit to them then defines a representative plane, with an error attached to it.

Each $S_i$ carries a conjugation of the corresponding matrix model. On its real eight-space it acts as a real-linear reflection, fixing $S_i$. A common fixed space can exist without the two reflections agreeing elsewhere. It would be an error to extend equality of their fixed vectors to equality of their two notions of reality.

The pair comparison norm picks a timelike line in $P$ by the generalized eigenproblem of the first chapter. Let $T$ be either of its unit choices, $B(T,T)=-1$. Write $S=T^\perp\cap P$. A positive real form in the complexification of the selected plane now follows *without choosing spatial axes*,

$$
W_P=S\oplus i\mathbb R T,\qquad
\rho_P(s+zT)=\bar s-\bar zT,\qquad s\in S_{\mathbb C}.
$$

The bar in this formula uses the real space $S$. Its fixed vectors have squared norm $B(s,s)+t^2$ for $s+itT\in W_P$. Thus $W_P$ is positive and the formula is independent of the sign of $T$. Equivalently, flip the timelike sign of the metric on $P$ to obtain $B+2T^\flat\otimes T^\flat$, then identify the flipped line with $iT$. This is an algebraic change of real form. It performs no analytic continuation of a spacetime solution.

This already gives a candidate ordinary sphere at the chosen comparison. It lives in $P_{\mathbb C}$. The older event records live in a potentially different complex space $V$. The rest of the chapter supplies an independent way to choose the real form of $V$ and a test of whether the choices fit.

## 2. A closed solution for the real form of the event records

Take a complex orthogonal coordinate system for the bilinear form $z^T z$ on $V$. There is no physical conjugation selected by this computational choice. A unit record has $z_a^Tz_a=1$ and represents a line up to sign. Let the positive weights be $w_a$, put $w_\Sigma=\sum_a w_a$, and write

$$
Z=(\sqrt{w_1}z_1,\ldots,\sqrt{w_N}z_N),\qquad M=ZZ^\dagger.
$$

Here $M$ is unrelated to the earlier basis matrix called $M$. Assume the columns span $V$. A positive real form can be written $W=G\mathbb R^4$ with $G^TG=I$. Its conjugation is $\rho_W z=C\bar z$, where

$$
C=GG^\dagger>0,\qquad C\bar C=I.
$$

Conversely the positive square root of such a $C$ is complex orthogonal and may be used as $G$. The unobservable real orthogonal basis change on the right of $G$ leaves $C$ fixed.

In fitted coordinates $G^{-1}z_a=x_a+i y_a$ the [earlier mismatch](Modes-and-Centrades.html) is

$$
F(C)=\sum_a w_a |y_a|^2
=\tfrac12\{\operatorname{tr}(C^{-1}M)-w_\Sigma\}.
$$

Stationarity under all six infinitesimal imaginary rotations gives $\sum_a w_a x_a\wedge y_a=0$. This says exactly that $G^{-1}MG^{-\dagger}$ is real. Multiplying the latter equality by $G$ and $G^\dagger$ gives a solvable matrix equation,

$$
\boxed{C\bar M C=M,\qquad
C_*=\bar M^{-1/2}\big(\bar M^{1/2}M\bar M^{1/2}\big)^{1/2}\bar M^{-1/2}.}
$$

All square roots in the second expression are positive Hermitian square roots. Sandwich the first equation by $\bar M^{1/2}$ to prove uniqueness among positive matrices. Conjugation and inversion show that $\bar C_*^{-1}$ solves the same equation. Thus $C_*\bar C_*=I$ automatically. No alternating fit of two frames is needed. The [two hyperbolic frame equations](Modes-and-Centrades.html) describe the same optimization in different coordinates.

**Why a minimum?** In the fitted coordinates every rival positive form is reached, up to a real basis change, by $e^{isL}$ for real skew $L$. The variable part of the cost is a positive sum of exponentials in $s$, as seen by diagonalizing the Hermitian $iL$. The second derivative at the fit is $2\sum_a w_a\|L G^{-1}z_a\|^2$, strictly positive for nonzero $L$ under the spanning assumption. The stationary point minimizes on every such path.

Under a simultaneous complex orthogonal relabeling $O$, $M$ changes to $OMO^\dagger$, $C_*$ to $OC_*O^\dagger$ and $\rho_*$ to $O\rho_*O^{-1}$. The intermediate coordinate conjugation has dropped out. A single record fails the spanning test and leaves continuous freedom. In this model the collective comparison is defined on overlaps. No one-body plane potential or one-body assignment of a global conjugation is used.

### The entire minimum can be read from line comparisons

Let $K=Z^T Z$ be the complex symmetric matrix of weighted bilinear comparisons. Its singular values are unchanged by the independent representative signs. Then

$$
\boxed{2F_*=\|K\|_* - w_\Sigma.}
$$

The star subscript here means the sum of singular values. Indeed the nonzero eigenvalues of $K^\dagger K=Z^\dagger\bar M Z$ are those of $\bar M^{1/2}M\bar M^{1/2}$. Their positive square roots sum to $\operatorname{tr}(C_*^{-1}M)$. Thus the cost can be known **before placing the records in an ordinary chart**. A zero cost means actual simultaneous reality in a positive form. A positive cost is the price of the best common reading. A positive real form cannot make a nonreal bilinear comparison real by changing frames.

For incomplete data, a singular $M$ prevents using this inverse formula. A single unit vector can be made real with a family of choices. There can even be an unattained infimum. Take $z_1=e_0$ and $z_2=e_0+e_1+i e_2$. Both have unit bilinear norm and mutual product one. Real unit representatives with that product would coincide. An imaginary rotation in the 12 plane can shrink $e_1+i e_2$ arbitrarily, so the infimum is zero but no finite fit realizes it. Treat such a limit separately from a common slice.

## 3. What flattening does to one centrade

With the *same* $G_*$ for all records, resolve

$$
G_*^{-1}z_a=\cosh r_a\,n_a+i\sinh r_a\,b_a,\qquad
n_a\perp b_a,\quad |n_a|=|b_a|=1,\quad r_a\ge0 .
$$

The unit constraint makes this exact. At zero tilt the $b_a$ direction is redundant. For an active record the nearest point of the ordinary unit sphere in the fitted Hermitian norm is $n_a=x_a/|x_a|$, since it maximizes the real part of the overlap. Its squared distance from the record is $2\cosh r_a(\cosh r_a-1)$. The minimized background cost used $\sinh^2 r_a$ instead. These agree to quadratic order. A model minimizing the actual squared distance over backgrounds could choose a different frame.

An explicit partial flattening is

$$
z_a(s)=G_*\big(\cosh((1-s)r_a)n_a+i\sinh((1-s)r_a)b_a\big),\qquad 0\le s\le1.
$$

It is generated for each record by an imaginary rotation in its own $n_a,b_a$ plane. It preserves the unit quadric and commutes with the sign change $z_a\mapsto-z_a$. For $s<1$ the map at fixed background can be inverted. At $s=1$ the ordinary position loses three real data, the length and two angular coordinates of a tangent vector. Keeping $r_ab_a$ alongside the position reconstructs the record exactly. In fact the unit complex quadric is parametrized by the tangent bundle of the ordinary sphere once the conjugation is chosen.

**Why several different rotations?** A single complex orthogonal transformation preserves every bilinear comparison. If the records cannot be simultaneously real, a common transformation cannot flatten them all. The endpoint here changes what is retained. If the real placement itself feeds back into the fit, its new weights and residuals must be varied too. One cannot erase all residuals and then recover the force that had balanced them.

For the ordinary event line the observable endpoint is $[G_* n_a]$. Two records at $n$ with different $r,b$ give a concrete example of lost information. A hard identification of their *original* complex lines would be false. Law I(a) must specify whether identity is being evaluated on the selected event map or on the upstream records.

## 4. A case in which every step can be seen

Let $R(t)$ be the complex rotation in the 01 plane taking $e_0$ to $\cosh t\,e_0+i\sinh t\,e_1$ and $e_1$ to $\cosh t\,e_1-i\sinh t\,e_0$. Use $R(a)e_0,R(b)e_1,e_2,e_3$ as records. Their first mutual product is $i\sinh(a-b)$. Keep both spectator weights positive. Write $p,1-p$ for the first two weights and keep $0<p<1$. Then

$$
\begin{aligned}
F(t)&=p\sinh^2(a-t)+(1-p)\sinh^2(b-t),\\
t_*&=\tfrac14\log\frac{p e^{2a}+(1-p)e^{2b}}{p e^{-2a}+(1-p)e^{-2b}},\\
1+2F_*&=\sqrt{1+4p(1-p)\sinh^2(a-b)}.
\end{aligned}
$$

All other components of the bivector equation vanish. Hence this is the full optimum, including variations outside the 01 plane. The two signed contributions $p\sinh(2a-2t_*)$ and $(1-p)\sinh(2b-2t_*)$ cancel. For equal weights the fitted tilt is the midpoint. Both records still need individual flattening unless $a=b$.

<!--REAL811-->

In the [trial contrast rule](Modes-and-Centrades.html), division of $1+2F_*/w_\Sigma$ by the fixed phase agreement gives the signed contrast. Use the total weight including the spectator axes for that application. In the full-rank case the numerator is just $\|K\|_*/w_\Sigma$. This links the older $2\lambda-1$ proposal to line data. It generally exceeds one for unit phase agreement and positive mismatch, so it cannot be interpreted as a probability difference without changing that model.

### A distance that the real-form cost cannot see

Rotate the second real direction through an arbitrary angle $\theta$ in the same plane. Use
$z_1=R(a)e_0$ and $z_2=R(b)(\cos\theta\,e_0+\sin\theta\,e_1)$, keeping $e_2,e_3$ with positive weights. Their complex comparison is

$$
z_1^T z_2=\cos\theta\cosh(a-b)+i\sin\theta\sinh(a-b).
$$

For every trial $R(t)$ the imaginary squared lengths are still $\sinh^2(a-t)$ and $\sinh^2(b-t)$. Their oriented areas in the 01 plane also stay the same. All transverse components vanish. Therefore for every full-rank member the **same global conjugation and the same minimum cost** work for every $\theta$. Yet the flattened bodies have projective separation $\arccos|\cos\theta|$. This is an exact example where even a uniquely selected background and a known minimum fail to determine an ordinary separation. The fitted real positions must be retained as well.

For $a\ne b$ even $\theta=0$ has full rank. The two original lines differ, but their flattened positions coincide. The field of §5 in the [projective example](Projective-Sources.html#poles) would then see one pole of strength $M_1+M_2$. The records still distinguish the two tilts. At $\theta=\pi/4$ the mutual kernel vanishes, and at $\theta=\pi/2$ it equals $-1$, with exactly the same minimum real-form cost. This also separates changing a location from changing the convention of reality.

## 5. How to join the two selections

To compare $W_P$ and $W_*$, supply a complex bilinear isometry $A_P:P_{\mathbb C}\to V$ on an overlap. This is a **transport hypothesis**. No common reality is required of $A_P$. Given enough paired complex calibration records, a candidate is determined by mapping one full basis of columns to its partner. It is an isometry exactly when their bilinear Gram matrices agree. Further paired columns test the same map. Four arbitrary correspondences generally fail this test.

The real form $A_P W_P$ has a conjugation $C_P\circ\mathrm{conj}$ in event coordinates. In this section $C_P$ denotes that matrix, distinct from the radial shear coefficient. Equality with the independently fitted form is the test $C_P=C_*$. Allowing $A_P$ to float freely would make that test empty. Fix its law from the overlaps first.

Here is a single local compromise that allows the surrounding records to affect the plane. Let $x$ denote the plane coordinates relative to the [pair minimum](Shared-Plane.html#third), $C$ the trial event conjugation, and $F_{\mathrm{planes}}$ the common-plane comparison. Assume a smooth rule for $T(P)$ and $A_P$. Set

$$
\begin{aligned}
I(x,C)&=F_{\mathrm{planes}}(x)+F(C)+\frac{\gamma}{8}\,
 \operatorname{tr}\big(C_P^{-1}C+C^{-1}C_P-2I_4\big).
\end{aligned}
$$

Use this term only where the requisite joint structure exists. The final trace is nonnegative since the relative positive eigenvalues occur as $s$ and $1/s$ in the two terms. It vanishes precisely at equality. At agreement it adds no first derivative. For a fixed plane $\operatorname{tr}(C_P^{-1}C)=\operatorname{tr}(C^{-1}C_P)$ by conjugation and reality of the trace. **The real-form minimization remains exactly soluble.** Replace $M$ by $M+\gamma C_P/2$ in §2 and retain the additive constants when evaluating the action. The induced frame can be calculated at each trial plane before varying the plane. The coefficient $\gamma$ and transport rule remain choices.

### How much of an incompatible tilt actually survives?

Use skew tilt coordinates $y$ for $C$ in the fitted frame, normalized so the last term to second order is $\gamma\|y-d-Jx\|^2/2$. For example take $C=e^{2iL}$ and norm $\|L\|_{\mathrm{F}}$ at the identity. The matrix $J$ here is the linear response of the transported tilt. Denote the two uncoupled positive Hessians by $K$ and $R$ and the initial discrepancy by $d$. The local energy is

$$
\tfrac12 x^TKx+\tfrac12 y^TRy+\tfrac\gamma2\|y-d-Jx\|^2 .
$$

Direct differentiation gives

$$
\begin{aligned}
f&=(\gamma^{-1}I+R^{-1}+JK^{-1}J^T)^{-1}d,\\
x_*&=-K^{-1}J^Tf,\quad y_*=R^{-1}f,\quad d+Jx_*-y_*=\gamma^{-1}f,\\
I_* - I_{\mathrm{independent}}&=\tfrac12 d^Tf .
\end{aligned}
$$

Thus a weakly held combination of cubic directions can absorb a substantial tilt. A rigid background moves little. As $\gamma\to\infty$ the final discrepancy vanishes while the individual displacements and the cost can stay finite. The four pieces of the interpretation are now separately visible, namely the ordinary plane, the convention of reality, the price of linking them, and the unflattened material residuals. If there is no overlap or the Hessians are singular, this inverse formula has no automatic application.

## 6. From a fitted frame to a conventional ordinary neighborhood

The unit sphere in $W_*$ gives three local spatial coordinates. Choose an orthogonal quarter-turn $J_0$ on it. The [older clock fit](Modes-and-Centrades.html) minimizes unused residual by maximizing $\sum_a w_a(y_a\cdot J_0 n_a)^2$ in each handedness. A simple leading eigenvalue selects an axis in one sector. Ties, the choice of sign and a vanishing residual can leave a clock undetermined. In particular perfect flattening of the stored records before this calculation destroys its input.

At an origin $n$, the ordinary Lorentzian tangent is $T_n S^3\oplus i\mathbb R J_0n$ in the complex event space with the **real part** of its bilinear form. At exact compatibility one can take $n=A_P(iT)$ as the reference point. Then $A_P S$ is the spatial tangent and $A_PT=-i n$. Sending this last vector to $iJ_0 n$ gives a real-linear isometry onto the ordinary tangent, up to the clock sign. This extra step is essential because the clock of the old construction lies tangent to the complex quadric. Its finite extension is

$$
Z(u,n)=\ell(\cosh u\, n+i\sinh u\,J_0 n),\qquad
\operatorname{Re}(dZ\cdot dZ)=\ell^2(dn^2-du^2).
$$

Conjugation fixes the spatial section and reverses $u$. Taking the event line identifies $n$ and $-n$ at fixed $u$. A local blow-up in the gnomonic coordinates $\mathbf r=\ell\tan\chi\,\hat r$ has spatial metric

$$
h=\frac{d\mathbf r^2}{1+|\mathbf r|^2/\ell^2}
-\frac{(\mathbf r\cdot d\mathbf r)^2}{\ell^2(1+|\mathbf r|^2/\ell^2)^2}.
$$

In a patch of size $R\ll\ell$ the relative correction to the Euclidean ruler is of order $R^2/\ell^2$. This is a second sense of flattening. Projecting away an imaginary offset, taking a small inertial patch and requiring a flat connection have distinct mathematical effects. The first loses data, the second is an approximation and the third is a curvature condition. In the interacting example the sphere supplies reference coordinates and the actual rods carry the extra [field factor](Projective-Sources.html#round).

### When can different patches call the same directions real?

For complex orthogonal transports $O_{ij}$ from patch $j$ to $i$, require $C_i=O_{ij} C_j O_{ij}^\dagger$. In fitted frames $G_i^{-1}O_{ij}G_j$ then preserves both the unitary and bilinear products, hence is real orthogonal. Conversely a real orthogonal transition implies the displayed equality. Transport around any loop must fix the base real form. A connected comparison graph admits such a parallel form precisely when all return maps fix one positive form at one vertex. Transport that form along a spanning tree and test the remaining edges. With independently measured fits, check those fits too.

This leaves room for genuine real rotational holonomy. Requiring every return map to be the identity would be much stronger. A nonzero imaginary rotation $R(t)$ with eigenvalues $e^{\pm t}$ cannot preserve any positive form. Even an exact local optimum at each node then fails the global test for the stipulated transports.

For a small mismatch on a cycle, linearize to commuting offsets $a_e$ and minimize $\sum_e k_e\|\theta_{\mathrm{head}}-\theta_{\mathrm{tail}}-a_e\|^2/2$. With one consistently oriented loop the residuals are $-k_e^{-1}(\sum a_e)/(\sum k_e^{-1})$ and the irreducible cost is

$$
F_{\mathrm{loop}}=\frac{\|\sum_e a_e\|^2}{2\sum_e k_e^{-1}}.
$$

The signs follow by telescoping the differences. Most of the mismatch is absorbed on the least rigid edges. A common offset remains free until the surrounding record fit fixes it. This is exact for the commuting quadratic model. For finite noncommuting hops the ordered product, including commutators, is needed. Changing or projecting the transitions to remove an obstruction changes the transport law. One must keep an account of the removed part.

### What the minimization has and has not explained

The model selects a positive real structure from a spanning ensemble and can couple it to a plane selected by two cubics. It explains how conventional real coordinates and hidden offsets can coexist. It still needs the comparison transports, an admissible time direction, descent to one metric and a law for which records count as observable. The [gravity test](Ernst-Bridge.html#descent) can reject a locally preferred plane. A minimization by itself has no theorem that a sector unobserved in one experiment can never be spacious in another.

[Verify the fit](checks/reality_811.py) · [Return to the plane](Shared-Plane.html) · [Continue to stationary gravity](Ernst-Bridge.html)

