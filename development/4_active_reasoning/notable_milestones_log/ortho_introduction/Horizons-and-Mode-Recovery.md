# What one black hole can show you

**Notation in this reading edition · Entry 782.** $\mathbb G_\lambda=\lambda\mathbb G_1+(1-\lambda)\mathbb G_0$. The derived contrast $\varpi=2\lambda-1$ is used in earlier radial formulas, comparisons, thresholds and differentiation tests. A zero contrast means $\mathbb G_{1/2}$. All metric labels follow the new convention. This is a notation edit of an earlier model, including any quoted equations. [Index key](Spindles-782.html#weights).


> **P1.0 scope.** This earlier calculation uses the original local model. The conditional quotient now supplies the representation space. [Foundations §3](Foundations-P1.html#law) states the adopted Law I(a–c). See the [current eight-dimensional metric](Doubled-Leaf-Metric.md) and [mass descent](Mass-Descent.md) for the revised formulas and exterior profiles.

**Projective Gravity · Reading Entries 519–521, 642, 684–685, 697, 705–709, 717, 719 and 728 alongside Foundations v45.6**

A body gives you a way of organizing the world around it. The ergosurface marks where the distant background's preferred way of standing still becomes impossible. At the outer horizon even the option of standing still *by rotating* runs out. What happens to the information left out by this organization? That is where the second body earns its place.

I find two different arguments for your idea. The first uses the actual metric and the reference law in Foundations. The second constructs a finite example in which two bodies can recover and independently move through much more information than either can access alone. The second argument assumes a dynamics for tilting. The Einstein equations on a single leaf do not supply that dynamics.

## 1. The three questions an observer can ask

Take a regular rotating patch away from the axis. Start outside a subextremal hole and move inward. In the table, “circular” means staying at fixed radial and polar coordinates, allowing angular motion and acceleration. Each sector uses its own Lorentzian metric.

| Where | Can the ordinary observer stay at fixed azimuth? | Which sectors admit circular clocks? |
|---|---|---|
| Outside the outer stationary limit | Yes | Ordinary |
| Outer ergosurface | The fixed direction is null | Ordinary. The ortho interval has just collapsed to a null line. |
| Open ergoregion | No | Both. Each must rotate. |
| Outer Killing horizon | No | Ortho. The ordinary interval has collapsed to its null generator. |
| Between distinct horizons | No | Ortho |

Thus Entry 705 admits a precise categorical reading. **Throughout the open band both sectors have circular possibilities and neither can use its fixed clock.** Their relative widths vary continuously. Equal widths occur on just one level within the band. A falling observer still has a clock at the horizon.

The third question is whether a signal can ever get out. In standard asymptotically flat Kerr–Newman the future outer horizon bounds the region that cannot signal the chosen future null infinity. Between it and the outer stationary limit an outward escape is possible. The loss of the stationary observer also allows negative values of the conserved energy relative to that stationary reference. An observer's own future-directed local energy stays positive. This is the distinction behind rotational energy extraction.

On a finite leaf we have a **Killing horizon**. To promote it to an event horizon we need a global spacetime, time orientation and a specified exterior future. A spatially closed background has no automatic analogue of the usual asymptotically flat infinity. No escape route through the ortho sector follows from a local signature calculation.

## 2. The old privilege measure meets the new weights

Use unit leaf radius for the dimensionless metric. Write $x=\sigma$, $p=\alpha$, $v=\eta$ and set

$$
\begin{aligned}
s&=\sin^2x,\quad t=\sin^2 p,\quad h=\sinh^2y,\quad j=\sinh^2v,\\
S&=s+h,\quad T=t+j,\quad U=j-h>0,\\
D&=s+t-2st-m\sin 2x,\qquad m=M/\ell=\varpi\sin p\cos p,\\
N&=D+h,\quad V=D+j,\quad V-N=U.
\end{aligned}
$$

Here $Q=\ell\sin p$, $a=\ell\sinh v$ and $h=j\cos^2\theta$ on the ordinary world. For $Q=0$ keep $m$ directly. Use $S,T>0$. Let $k=d\tau+h\,d\varphi$ and $l=d\tilde\tau+j\,d\tilde\varphi$. With the full metric $g\oplus b$, the two circular restrictions in common time conventions are

$$
g_{\mathrm{circ}}=-\frac VS k^2+SU(d\varphi-k/S)^2,\qquad
(-b)_{\mathrm{circ}}=\frac NT l^2+TU(d\tilde\varphi-l/T)^2 .
$$

For example the ordinary rate $z=S\,d\varphi/k-1$ must satisfy $z^2<V/U$. Fixed azimuth means $z=-1$. The complementary rate $\tilde z=T\,d\tilde\varphi/l-1$ obeys $\tilde z^2<-N/U$. These are normalized rates. Coordinate angular speeds need a further transformation.

**A new comparison.** Foundations §3(h–i) uses the stationary field $\xi$ and a unit observer $u$. Where $\xi$ is spacelike, put

$$
E=-\xi\cdot u,\qquad P(u,\xi)=\frac{E}{\sqrt{E^2+\xi^2}} .
$$

Take $\xi=\partial_\tau$, $\tilde\xi=\partial_{\tilde\tau}$. Choose the centers of the normalized circular cones, the Carter-type observers

$$
u_C=\frac{s\partial_\tau+\partial_\varphi}{\sqrt{SV}},\qquad
\tilde u_C=\frac{t\partial_{\tilde\tau}+\partial_{\tilde\varphi}}{\sqrt{-NT}} .
$$

The squared transverse terms vanish on these vectors. Both have norm $-1$ in their own conventions. Direct contraction gives

$$
(\xi^2,E_C^2)=(-N/S,V/S),\qquad
(\tilde\xi^2,\tilde E_C^2)=(V/T,-N/T).
$$

So in the overlap, with the positive choices of orientation,

$$
\boxed{P_C^2=\frac VU=w_O,\qquad
\tilde P_C^2=\frac{-N}{U}=w_\perp,\qquad P_C^2+\tilde P_C^2=1.}
$$

The older measure supplies the **amplitudes** in this frame. In the stationary basis $\sqrt S\,\xi,\sqrt T\,\tilde\xi$ the full metric has Gram matrix $\mathrm{diag}(-N,-V)$. Its real null lines have coefficients $(P_C,\pm\tilde P_C)$. Adding a complex relative phase yields the proposed Bloch circle, of radius $2P_C\tilde P_C$. The real metric alone gives two lines. The three calculations use the same quadratic form, so their agreement is a consistency test, with no independent statistical evidence for Born probabilities.

At the outer horizon $P_C\to0$. The normalized circular observer itself ceases to exist there. A regular infaller with finite $E>0$ instead has

$$
P_H=\frac{E}{\sqrt{E^2+U/S}}>0 .
$$

This gives a reason to ask precisely *whose* ordinary world is being lost. The distant reference loses its ability to provide a stationary frame there. The infaller need experience no such transition in their own local measurements.

**Which space contains the boundary?** At fixed source the inverse radial coefficient is $g^{xx}=V/S$. In the full space, varying the source as well, the same level has

$$
\left.\mathbb G^{-1}(dV,dV)\right|_{V=0}
=-\frac{U}{T}\left[(\partial_pD)^2+(\partial_v j)^2\right]
$$

at fixed $\varpi$ in dimensionless units. Indeed the ordinary term vanishes, while $b^{pp}=N/T$ and $b^{vv}=-U/T$ there. The level is generically non-null in eight dimensions. Conversely $N=0$ is the complementary frozen horizon. These are reciprocal statements about frozen geometries. Avoid identifying either with the separate, generically singular full-space boundary $U=0$. The ordinary axis requires a regular angular chart. For a static hole the rotational band disappears.

## 3. What forcing extremality would actually do

Hold $a,Q,\ell$ fixed, with $A=1+j-t>0$, $B=j+t>0$. Put $z_r=\tan x$. Then

$$
V=\frac{Az_r^2-2mz_r+B}{1+z_r^2},\qquad
m_*=\sqrt{AB},\quad m=m_*\cosh\chi,\quad
z_\pm=\sqrt{B/A}\,e^{\pm\chi}.
$$

The two positive gnomonic radii are $\ell z_\pm$. The gap variable $\chi$ is half the log of their ratio. At fixed spin and charge angles with $\sin p\cos p>0$, $\varpi_* =m_*/(\sin p\cos p)$. Setting $\varpi=1$ generally misses the rotating threshold. Varying $M$ at fixed $a$ changes $J=Ma$ in the flat limit. A prescription fixing $J$ would describe a different family.

For a simple outer root $V'(x_+)=2m_*\sinh\chi$. At the double root $x_*=\arctan\sqrt{B/A}$, exactly

$$
\boxed{V_*=(1+2j)\sin^2(x-x_*) .}
$$

This matters for the ontology. At a simple root the ordinary interval closes and stays closed until the inner horizon. At extremality it closes at one point and **reopens on the other side** in the local extended solution. There is no intervening interval with $V<0$. The ergoregion survives off the axis. A double root does not destroy the future event horizon of extremal Kerr–Newman.

**A quantitative test of the tilt interpretation.** At fixed latitude put $\cos\beta=P_C$ in the open band and use outward proper distance along the exterior Boyer–Lindquist radial slice, $dL=\ell\sqrt{S/V}\,dx$. Differentiation gives

$$
\left|\frac{d\beta}{dL}\right|=
\frac{|V'|}{2\ell\sqrt{S(U-V)}},\qquad
\boxed{\lim_{x\downarrow x_+}\left|\frac{d\beta}{dL}\right|=
\frac{m_*\sinh\chi}{\ell\sqrt{S_+ U}}.}
$$

At extremality the distance to the horizon diverges logarithmically on this slice, since $\sqrt{S/V}$ scales as $1/|x-x_*|$. The angle approaches the same endpoint ever more gradually per unit distance. The standard flat-limit result for this slope is $\sqrt{M^2-a^2-Q^2}/(|a\sin\theta|\sqrt{r_+^2+a^2\cos^2\theta})$. This calculation says nothing about infinite proper time for a falling observer.

Every regular rotating outer horizon already reaches $w_\perp=1$ as a limit. **Extremality changes the manner of approach, while the endpoint alone cannot diagnose perfect localization.** A static extremal charged hole is a further control. It has a double root with no open rotational band. A general theory of localization needs a criterion beyond rotational mixing.

## 4. A piece of the deeper space already present in Foundations

Entry 717 places the doubled leaf after resolution, with ortho retained. Entry 709 asks for the joint object before each body acquired one effective displacement. A productive first definition is the space of compatible *joint* readings, including whatever relative phases or histories are needed to compose them. It may have fewer dimensions than a product of all the separate readings.

Foundations §1(d) already gives a small experiment. In the unit-lane realization take directions $u,v_0\in S^2$, $J=(u+v_0)/2$, $K=(u-v_0)/2$. Then $J\cdot K=0$ and $|J|^2+|K|^2=1$. Reference A supplies $J$, leaving a circle of possible $K$ for generic $J$. Reference B supplies

$$
J_B=\frac{I+R}{2}J+\frac{I-R}{2}K .
$$

Let $R$ be rotation through $\theta_R$ about $n$. Subtract the known first term. On $n^\perp$, $(I-R)/2$ is a scaled isometry of scale $|\sin(\theta_R/2)|$. Invert there for $K_\perp$, then

$$
K=K_\perp-\frac{J\cdot K_\perp}{J\cdot n}\,n .
$$

This recovers $u=J+K$ and $v_0=J-K$ for a nonidentity rotation and $J\cdot n\ne0$. The two singular values of the linear map restricted to $J^\perp$ for $J\ne0$ are $|\sin(\theta_R/2)|$ and $|\sin(\theta_R/2)|\,|\hat J\cdot n|$. These follow by projecting that plane onto $n^\perp$. Near the exceptional configuration small measurement errors get amplified.

A useful qualification for §1(d) is that the inverse is generic. Take $J=(3/5,0,0)$ and $K=(0,0,\pm4/5)$. Any rotation about the third axis gives identical A and B readings for both choices. A third reference with a different nonparallel rotation axis removes the ambiguity. The joint normal matrix for the two differences is

$$
\sum_{i=B,C}\sin^2(\theta_i/2)(I-n_i n_i^t),
$$

positive definite for two nontrivial rotations with nonparallel axes. This also works at $J=0$. It recovers lane directions. Recovering a coherent spinor's phase would require a phase-sensitive comparison.

Here is the distinction your word “lossless” needs. A reversible tilt can preserve the complete configuration. A single displayed result can still lose information. Several readouts can jointly recover the configuration if they refer to the same underlying state, or if we recorded enough to undo their intervening changes.

## 5. What a second tilt can do

### A loop already in the doubled geometry

The background clock form from the earlier leaf construction is $\Theta_O=d\tau-dx+j(v)d\varphi$. It becomes exact for fixed $v$. To compare configurations while holding this reading horizontal, take

$$
X=\partial_v,\qquad Y=\partial_\varphi-j(v)\partial_\tau,\qquad
[X,Y]=-\sinh(2v)\partial_\tau .
$$

Changing $v$ from $v_1$ to $v_2$, advancing $\varphi$ by $\delta$, restoring $v$ and undoing the angular advance leaves $\Delta\tau=-(j_2-j_1)\delta$. This is a real example of order dependence. It changes a clock offset. No new independent mode has yet appeared. One must also justify physically changing the source. The failure of the earlier ordinary–ortho pairing to be integrable as a complex structure is a separate tensor test.

### A proposed active version of the Hopf picture

For one internal mode, take a unit quaternion $q\in S^3$. Body A defines a unit imaginary axis $a$ and reads $q a q^{-1}$. Let a tilt act by $q\mapsto q\exp(a\delta/2)$. It is reversible and preserves the norm. **A's own projected direction is exactly blind to its tilt.** A second reference with axis $b$ sees $q b q^{-1}$ move at speed $|a\times b|$ per unit angle. Two nonparallel reference images determine the rotation, leaving $q$ and $-q$ indistinguishable. One full fiber coordinate was hidden from each reference alone.

For this model use the generator $X_a=-i\,a\cdot\boldsymbol\sigma/2$ in the equivalent $SU(2)$ notation. Since $[X_a,X_b]=X_{a\times b}$, a short A–B–inverse A–inverse B loop gives a third direction at second order. The bracket gives access to a direction neither individual flow supplies. The obstruction to *seeing* is the projection. The failure of the two moves to commute can help overcome it.

Foundations §1(a) supplies another way to quantify this if the axes are the transported lane directions. Let $p_{\mathrm{dis}}=(1-a\cdot b)/2$ be the disagreement probability. Then

$$
|a\times b|^2=4p_{\mathrm{dis}}(1-p_{\mathrm{dis}}).
$$

Maximal disagreement gives antiparallel axes and no extra direction. Orthogonal axes give the greatest effect. At exact antipodal alignment the original agreement weight of a direct link with positive stiffness also vanishes. The geometry of access and the cost of misalignment have different optima.

### Can two bodies reach more than one sphere?

Yes in the following finite model. Assume $n$ independent internal factors $SU(2)^n$. A and B each act with a **single common angle** across all factors. In mode $i$ the unit axes are $a_i,b_i$. Write $A=(a_i)$, $B=(b_i)$ in Lie algebra vector notation and $c_i=a_i\cdot b_i$. Brackets act by componentwise cross products.

**Claim.** If all $-1<c_i<1$ are distinct, reversible continuously adjustable A and B rotations generate the entire connected product. In particular, two one-parameter controls can reach a space of dimension $3n$.

**Proof.** Write $c^k A$ for $(c_i^k a_i)_i$. The vector triple product gives

$$
[A,[c^kA,B]]=c^{k+1}A-c^kB,\qquad
[B,[c^kA,B]]=c^kA-c^{k+1}B.
$$

Induction produces every polynomial multiple of A and B. The interpolation polynomial

$$
f_i(c)=\prod_{j\ne i}\frac{c-c_j}{c_i-c_j}
$$

isolates one mode. Its two axes and their bracket span that factor. Repeating gives all $3n$ directions. The connected group with the corresponding reversible flows is reachable by the bracket-generating criterion. This is the polynomial control method used in ensemble control, applied here to relative alignment.

If two modes have the same $c_i$, an orientation-preserving change of frame takes one ordered pair of axes into the other. They undergo the same rotation in matching frames under *every* word. With $r$ distinct interior values and no collinear pairs, the generated dimension is exactly $3r$. Near equality, the interpolation denominators warn that separating modes can be difficult even at full rank. A third body can distinguish a previously inseparable pair if its relative orientation differs between them.

This is a precise version of Entry 706. A single vector per body in one common frame, simply copied into every mode, gives only three directions regardless of the number of copies. **The essential input is how the comparison of the same two bodies changes from mode to mode.** A common change of coordinates cannot change their dot product. PG needs a physical reason for different relative responses, such as different associations used to transport the two axes. An ordinary Kerr spin direction measured twice is insufficient.

### An exact sequence you can try

Work with observable spatial rotations, hence modulo the spinor sign. Start in each mode with a marker along the first axis. Choose A along the first axis and B in the first two coordinates at angle $\gamma_i$ to A. A half-turn about A followed by a half-turn about B acts in that plane by $2\gamma_i$. Let H denote this one pair of moves.

| Sequence | Mode 1 with $\gamma_1=90^\circ$ | Mode 2 with $\gamma_2=60^\circ$ |
|---|---|---|
| H | $180^\circ$ | $120^\circ$ |
| Twice | Returns | $240^\circ$ |
| Three times | $180^\circ$ | Returns |
| Six times | Returns | Returns |

Either mode can be left unchanged while the other moves. Only these discrete moves would give a much smaller orbit than the continuous theorem. The example also shows why recording which moves were made matters. The same projected return can conceal a change elsewhere.

### Running the calculation backwards

Suppose the detector can read only a weighted sum of the two planar components in a common phase convention, after $k$ repetitions. For finitely many responses this gives

$$
s_k=\sum_{i=1}^n w_i z_i^k,\qquad z_i=e^{2i\gamma_i}.
$$

For known $n$, distinct $z_i$ and nonzero weights, $2n$ consecutive noiseless samples starting at zero suffice. Solve $\sum_{j=0}^n p_j s_{k+j}=0$ for $k=0,\ldots,n-1$ with $p_n=1$. The roots of $\sum p_j z^j$ are the $z_i$. A Vandermonde solve then gives the weights. The recurrence matrix factors as $V\,\mathrm{diag}(w_i)V^t$, with $V_{ki}=z_i^k$, proving invertibility. This is Prony's method.

For the example with equal weights the readings start at $1,-3/4+i\sqrt3/4,1/4-i\sqrt3/4,0$. They recover both angles in $(0,\pi)$ and both weights. Even the zero fourth reading comes from two intact contributions. Equal responses merge, a lone real quadrature confuses opposite phases, and noise makes close roots difficult to separate. This reconstruction yields the modes' responses to these bodies, with no determination of their entire internal contents.

### A candidate definition of the recoverable pre-resolution space

There is a way to define the target without assuming a number of modes. Keep a preparation history $h$ and let $Y_i(h)$ be what reference $i$ can subsequently read. Identify histories only if

$$
h\sim h'\quad\Longleftrightarrow\quad
Y_i(hw)=Y_i(h'w)\quad\text{for every available future sequence }w\text{ and reference }i .
$$

Here $hw$ means doing $w$ after $h$. Include the empty sequence. For stochastic outcomes use joint distributions of future records, including which operations remain available. The quotient of accessible histories by this equivalence is the smallest state description that predicts every such experiment. Indeed, a predictive description cannot merge separated histories, and appending any allowed operation preserves equivalence by definition. Thus operations act consistently on classes. When inverses are available they act reversibly.

One body alone gives a coarser equivalence on common preparations. Adding another body can split a class even when its immediate readout adds nothing, because a later sequence can distinguish the two. In the example, one lost sign persists if every permitted measurement factors through spatial rotations. This definition therefore reconstructs the accessible part of the proposed deeper space up to observational equivalence. There may be inaccessible components or extra variables. No smooth manifold or universal dimension has been assumed. Retaining enough history to distinguish the classes is one job for Entry 709's time record. It supplies an ordering of interventions here by assumption, so this argument cannot explain why time exists.

## 6. Can Stage 3 resist perfect localization?

There is an affirmative answer for a specific ensemble. Let the two demands have offsets $\pm d,\pm\omega$, relative weight $w$, cost scale $E_b>0$ and temperature parameter $\Theta>0$ in energy units. The earlier proposed transmission of the comparison threshold to one body gives

$$
C=\sinh^2 d+\sin^2\omega,\qquad
\sinh^2\chi=\frac{4w(1-w)C}{1-4w(1-w)\sin^2\omega}.
$$

Assume the denominator is positive, and that the center and normalization are matched to the chosen body as in the feedback proposal. This is a constitutive assumption. For misaligned demands $C>0$ a pure branch is extremal. Aligned demands give no gap even in a mixture. If gravity receives a differently normalized comparison, this inference can fail.

Under the previous fixed-temperature model

$$
F(w)=4E_bCw(1-w)+\Theta[w\log w+(1-w)\log(1-w)].
$$

Start by enforcing $w=1$. Let a small share $\epsilon$ back in. Then

$$
F(1-\epsilon)-F(1)
=\Theta\epsilon\log\epsilon+(4E_bC-\Theta)\epsilon+O(\epsilon^2).
$$

For any positive $\Theta$ the first term wins sufficiently close to zero. **The imposed pure state has a downhill direction as soon as the excluded demand is allowed back in.** This is stronger than finding a competing distant minimum. It is a one-sided free-energy result. At zero temperature the pure ends minimize the cost for $C>0$. With entropy held fixed at zero the admixture is unavailable. Foundations §3(b–c) makes that distinction essential.

For $w$ held near one by a bias $-Hw$, stationarity requires

$$
H=4E_bC(1-2w)+\Theta\log\frac{w}{1-w}.
$$

At fixed positive $\Theta$ arbitrarily high purity requires unbounded conjugate bias in this model. The reversible free-energy difference to the pure state is finite. A divergent derivative and a finite integral are consistent. Neither quantity has been identified with an astrophysical energy supply, the Hawking temperature or a Lorentzian action. A physical process enforcing extremality has yet to be supplied.

The proposed bridge to §3 is testable algebraically. The normalized squared slope $(\ell^2 S_+ U/m_*^2)|d\beta/dL|_+^2$ must equal the displayed disagreement ratio **if** that is what sets the mass. A calculation of the conditioned stress that yields a different gap falsifies this transmission rule. Averaging separate metrics is a different operation and can remove their horizons.

## 7. What would count as returning to another world?

Entry 521 asks for something stronger than a reversible excursion. After the control is released, the background must settle into a different stable organization. A minimal example adds a unit vector $r$ of real mode amplitudes and a free energy

$$
F_{\mathrm{lock}}(r)=K\sum_{i<j}r_i^2r_j^2,\qquad K>0 .
$$

Its minima are the signed axes. Along $r=\cos\beta\,e_i+\sin\beta\,e_j$, the barrier is $K\sin^2(2\beta)/4$. This is the minimum possible barrier between different axes. Every path has a point $r_i^2=1/2$, where the terms containing $i$ alone sum to $K/4$. With downhill relaxation restricted to the two-mode circle, release before $45^\circ$ returns to the old mode and release after $45^\circ$ heads to the new one, up to $90^\circ$. Exactly halfway is unstable. This potential was chosen to illustrate distinct basins. The two-demand model by itself does not establish them in the geometry.

A useful next calculation for PG would hold two candidate bodies fixed, choose three distinguishable association patterns, and compute each body's infinitesimal response on each pattern from the **same** conditioned action. Keep the phase record and test a closed sequence. Ask in order whether the response depends on the pattern, whether a loop changes a measurable quantity after undoing passive changes of frame, and whether the change survives relaxation. The first test probes multiple modes, the second probes active control, the third probes the existence of another stable rendering. A mere association supplies no signal path, as Foundations §2(i) emphasizes.

**Where gravity fits.** Foundations §0(d) assigns matter to $\mathcal M^5=E^6/U_H$, gravity to $B_{\mathrm{grav}}=\mathcal M^5/U_{\mathrm{mer}}$, and the detector to a bisection $B_{\mathrm{rep}}$ of the matter space. The gravitational source samples a whole meridian. The detector samples crossings. The earlier candidate $\{Z=Z_0\}/\mathcal T_\perp$ supplies a four-dimensional metric after selecting a source and removing two complementary cyclic directions. Identifying it with $B_{\mathrm{grav}}$ still requires a map that reproduces both the metric and whole-meridian source variation. A reconstruction from detector data alone does not grant that identification.

**My reading.** A localized body might furnish one reversible way of exposing part of the joint configuration. The background can prefer a compromise and suppress that operation. Multiple bodies can then supply complementary information, and in a suitable dynamics their order can matter. The strongest missing link is the map from an actual body and a conditioned association pattern to its active generator. Until it is derived, the mode model is an existence example. It provides no inference of travel through an event horizon, no deduction of an unlimited number of worlds, and no derivation of time from the retained record.

## References and scope

The primary inputs are the supplied Foundations v45.6, especially §§0(d), 1(a,d), 2(h–i), 3(a–d,h–i), and the numbered entries above. The metric and feedback conventions follow the prior doubled-leaf and r494 discussions. The following are external references for the standard methods.

- [David Tong, General Relativity, §6](https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S6.html) for Kerr observers and energy extraction.
- [Valerio Faraoni, Evolving Black Hole Horizons](https://www.mdpi.com/2075-4434/1/3/114) for the dependence of event horizons on the global future.
- [Steven LaValle, Planning Algorithms, §15.4.3.4](https://www.lavalle.pl/planning/node835.html) for the driftless controllability criterion.
- [Navin Khaneja and Jr-Shin Li, Noncommuting vector fields, polynomial approximations and control of inhomogeneous quantum ensembles](https://arxiv.org/abs/quant-ph/0510012) for the ensemble-control method.
- [Daniel Potts and Manfred Tasche, Parameter estimation for exponential sums](https://doi.org/10.1016/j.sigpro.2009.11.012) for the inverse problem with imperfect data.
