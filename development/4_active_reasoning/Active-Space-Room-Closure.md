# When can two histories close in the same room?

*Active space · Research note · 21 December 2026*

**Question.** Could the cosine of an action difference be what remains after imposing the conditions of an empirical room on a pair of histories? Could those very same kinematics leave only spatial motion when an agreeing class contains one path?

**Result.** There is a finite construction. In a real comparison plane, turn a single adjustable vector along every agreeing route to one fine outcome. Require their combined response to match one fixed condition of the room. Some combinations have no solution. The area of the combinations with a solution is quadratic and contains the cosine. At an ideal dark fringe the reachable area collapses. With one route, rotating the adjustment absorbs every scalar phase. The room never needs to inspect the value of an action.

Two further results make the construction worth pursuing in this particular program. Paper I's moving references admit an explicit sign reversal with the final rendering held fixed. Its relative connection also has a natural class of motions for which one equation gives both a Hamiltonian trajectory and the accumulation of action. The physical coupling of the room to the two routes, the selection of the Hamiltonian, and the identification of ordinary spatial coordinates remain open.

## 1. The question inherited from Aethic reasoning

In the author's account, the 2024 seed was that interference should have kinematics in a deeper arena. The articulated Bloch-space proposal came later. Four passages sharpen the question.

- **Entry 213** asks how the real two-vector comparison of amplitudes enforces transitivity of phase differences across three histories.
- **Entry 382** puts the determinate nodes of a spin experiment first. **Entries 574 and 584** ask how the comparisons of quantum histories interact with the lanes.
- **Entry 673** locates a possible obstruction in the joint conditioning of the room and imagines changing that conditioning to dissolve it. The room there can include the apparatus, reference relationships and retained records. Its walls have no privileged status.
- **“Toward Active Reasoning”** gives the Dual Path proposal. The two end records constrain position and direction of passage to the available grain. It asks how a Lagrangian leaves an imprint between those ends.

A determinate node is a cell. Take a preparation cell and a destination cell, including whichever directions are recorded. First select histories compatible with both. Within a fine channel, only histories that the retained records allow to agree are combined. Exclusive fine outcomes in the same coarse pixel contribute separate weights. If a record stores the arm, changing the granularity of the displayed pixel alone does not restore interference.

The older quantum paper already gives the two complementary port weights in *The interferometer revisited*. Its section *Structural Availability and Positive Weight* also makes an essential distinction. A declared terminal cell can have weight zero. One rule of descent keeps it and another omits it. In particular a contradiction in the bright cell can make the two rules disagree. We cannot settle that question by renaming a small probability a contradiction.

The extra proposal below supplies a precise local use of “invalid”. For fixed room data, the assertion that a specified output was realized requires a joint solution of a matching equation. **Absence of such a solution is proposed as an incompatibility of the enlarged assertion.** This supplies one possible additional condition for the base contradictions. Its physical force is an assumption. Whether the cell is listed in the first place is a separate question.

## 2. A yes-or-no test with no cosine in it

### 2.1 One common adjustment

Use a copy of the real comparison plane with the quarter turn $J$ of Paper I, $J^2=-I$. Let $R_p$ denote the rotation acquired on the route $p$. Once an orthonormal pair $(e,Je)$ is chosen this is multiplication by $e^{i\theta_p}$. We initially leave the angles unspecified.

Let $x$ be a fine output. Let $a_{xp}\geq0$ be the strengths of routes ending there, with any fixed scattering phases included in $R_p$. A possible adjustment is a vector $w$ in the unit disk $D$ of that plane. The same $w$ is used in every term for that output. The room supplies a demand $r_x$ in the plane.

> **Proposed compatibility rule.** Accept the stated output for this room precisely when there exists an allowed common adjustment satisfying
>
> $$r_x=\sum_{p\to x} a_{xp}R_p w . \tag{1}$$

The elementary statement is existential. We count different room demands once each, regardless of how many adjustments witness them. The adjustment is an unresolved freedom of comparison. We have yet to identify a physical variable that realizes it.

There is a limited motivation for (1). Assume a group's response is linear in its adjustment, commutes with the common quarter turn, and adds under disjoint union of agreeing routes. A real linear map commuting with $J$ has the form $aI+bJ$. Its nonzero part is a strength times a rotation. Additivity now yields (1). Agreement motivates testing a shared adjustment, but record indistinguishability alone supplies no proof of linear addition or sharing. This is where part of the usual superposition input remains.

### 2.2 Area of the surviving room conditions

Write $M_x=\sum_{p\to x}a_{xp}R_p$. The admitted region is the image $M_xD$. Since $M_x=cI+dJ$,

$$
M_x^{\mathsf T}M_x=(c^2+d^2)I,\qquad
\det M_x=c^2+d^2.
$$

The map is a similarity, possibly collapsed to zero. Its area, in units of the original disk, is

$$
\boxed{\frac{\operatorname{area}(M_xD)}{\operatorname{area}(D)}
=\det M_x
=\sum_p a_{xp}^2+2\sum_{p<q}a_{xp}a_{xq}\cos(\theta_q-\theta_p).} \tag{2}
$$

A determinant of a real two-dimensional response has given the usual squared complex modulus. The cosine measures the change of the reachable area due to combining two routes. It can have either sign. All total areas are nonnegative. The image-area ratio is the same for any common measurable shape of nonzero finite area. A round disk is especially useful because it hides the phase of a single path even at the level of individual demands.

Equation (2) is an area ratio. For arbitrary gains the ratio can exceed one. The next construction supplies a normalized experiment and the measure on room demands. There is no uniform probability on a space of all continuum paths being assumed here.

### 2.3 An existing measure in active space

Fix a selected reference $T$. Paper I's isotropic measure $\mu_T$ on null lines gives a uniform lift $Z=(z_+,z_-)$ on $S^3\subset\mathbb C^2$ in a frame adapted to $T$. In this trial use a **room** lift, separate from the particle's spin lift. The two complex channels require a calibrated decomposition chosen by the apparatus. The model supplies the geometry of such decompositions and leaves their material realization open.

Write

$$
Z=\left(\sqrt t\,e^{i\alpha},\sqrt{1-t}\,e^{i\beta}\right).
$$

The round metric has diagonal entries $1/[4t(1-t)],t,1-t$. Its normalized volume is $dt\,d\alpha\,d\beta/(4\pi^2)$. Thus $t$ is uniform on $[0,1]$ and each complex coordinate is uniform **in area** on the disk. The radii are linked by $|z_+|^2+|z_-|^2=1$. This law descends through $Z\sim-Z$ for the tests below. Neither an extra uniform radial prior nor a probability for the value of $T$ was used.

**Physical assumption.** Residual room conditions at the selected reference are sampled this way. The maximum likelihood construction of $T$ does not establish that assumption. For instance, four equal-weight lifts $\pm e_1,\pm e_2$ are perfectly centered, yet their empirical $t$ takes only the values zero and one. Centering records and drawing a residual condition from an isotropic ensemble are different operations.

### 2.4 Two complementary outputs

For equal strengths and a balanced comparison choose coordinates so that the first rotation is the identity. Let the second be $R_\delta$. Set

$$
M_+=g(I+R_\delta),\qquad M_-=g(I-R_\delta),\qquad r_\pm=z_\pm .
$$

These are the symmetric and antisymmetric comparisons. They can be implemented by a two-output recombiner. Their opposite signs are apparatus data. Let $b_\pm$ be the image radii. Each test accepts when $|z_\pm|<b_\pm$, away from ties. In terms of $t$ the plus test accepts below $b_+^2$ and the minus test accepts above $1-b_-^2$. For exactly one test to pass almost everywhere, the two boundaries must agree. Since $b_+^2+b_-^2=4g^2$, this fixes $g=1/2$ for nonnegative gain.

We obtain

$$
\boxed{P_+=\frac{1+\cos\delta}{2},\qquad
P_-=\frac{1-\cos\delta}{2},\qquad
P_+-P_-=\cos\delta.} \tag{3}
$$

The cosine is the **difference of the fractions** of the common room ensemble accepted by the two output claims. Summing the fractions restores one. The complement is the other output. The number $-\cos\delta$ alone cannot be a probability or a normalized overlap kernel.

At $\delta=\pi$ the plus response is zero for every adjustment. In a room requiring a nonzero response at that output, the assertion of a plus record is incompatible with the pair. Either arm by itself has a nonzero response. At $\delta=2\pi/3$, the plus image has radius $1/2$ and occupies one quarter of its disk. Changing the room coordinate from $t=0.6$ to $t=0.1$ then restores plus feasibility while holding the pair fixed.

**An important edge case.** A collapsed image still contains the origin if the zero adjustment is allowed. To make an exact dark-port exclusion use a nonzero demand for an asserted signal, or require an interior solution in the image. With the first convention the two poles $t=0,1$ may be excluded from the sample space. On the remaining boundary $t=b_+^2$ either assign the tie to one positive-radius channel or leave it undecided. These sets have zero measure. Their logical treatment matters if validity is existential. With unrestricted zero demands and no extra condition one obtains zero weight, and cannot conclude absolute impossibility.

### 2.5 What changes the result?

| Change | Consequence |
|---|---|
| Change the differential history phase by $\pi$ | The two reachable radii exchange. |
| Change the comparison phase of the apparatus by $\pi$ | The same exchange occurs with the intervening histories fixed. |
| Shift both histories by any common phase | The adjustment can absorb the turn. The disks stay fixed. |
| Change only the latent demand at fixed apparatus | Which output is feasible can change. Its ensemble probability remains fixed. A collapsed disk cannot serve a nonzero demand. |
| Sum over the two exclusive output records | The cross terms cancel. The routes are still coherent before the readout. |
| Give every route a separately adjustable unit disk | The reachable radius becomes the sum of strengths by the triangle inequality and alignment. The fringe disappears, and this choice generally spoils exclusivity. |

The exchange of the two **statistics** need not swap the outcome for every fixed $t$. With $b_+^2=0.7$ and $t=0.1$, plus can still pass when the radius squared changes to $0.3$. Swapping both demand coordinates together with the comparison maps exchanges the individual verdicts as well. A pure relabeling of the whole experiment has no physical consequence.

A screen in a generic double slit need not supply a second image at each pixel. These equations describe a balanced recombination or paired conditional channels. Complementary fringes are observed in quantum eraser experiments. No choice of future record here changes a past observation.

## 3. Tests of the idea beyond a balanced pair

### Finite nodes, markers and the limit of a single path

Take route strengths $a,b\ge0$ with $a^2+b^2=1$. Replace the scalar adjustment by a vector $w$ with $\|w\|\le1$, and choose two unit marker vectors $m_1,m_2$. The common response at a port is the linear functional

$$
w\longmapsto\frac{1}{\sqrt2}
\left(a\,m_1^\dagger w\ \pm b e^{i\delta}m_2^\dagger w\right).
$$

Its image is a disk. The radius is the row norm by Cauchy–Schwarz, attained on the corresponding normalized column. With $m_2^\dagger m_1=s e^{i\gamma}$ the fractions become

$$
P_\pm=\tfrac12[1\pm 2ab s\cos(\delta+\gamma)] .
$$

The independent case with a *shared norm budget* and orthogonal marker directions now gives exactly one half per port. The image is perfectly dark only for equal strengths, full overlap, and the appropriate phase. With visibility $V=2abs$, the minimum is $(1-V)/2$. A common phase shift of a whole bundle keeps this formula after coherent summation within each unresolved channel. Exclusive channels are then summed in weight. Different phase shifts inside the bundle require a fresh calculation.

If $b=0$ and $a=1$, both tests are phase independent for every room demand. This is a single incident route feeding a balanced output device, hence two possible final ports. If there is only one route to one fixed outcome its unnormalized weight is simply $a^2$. A one-path class and two fully marked paths have different record structures even when their two-port statistics agree.

### Three histories and a failure of pairwise vetoes

Three equal rotations through $0,2\pi/3,4\pi/3$ sum to zero as matrices. Every pair has image radius one for unit route gains. Thus no pair by itself has to be dark for the whole class to fail a nonzero demand. Holding a common adjustment across **the entire agreeing class** matters.

Entry 213 gives another obstruction. Phase differences obey $\Delta_{12}+\Delta_{23}+\Delta_{31}=0$ modulo $2\pi$. Adding $\pi$ to all three violates this. A single sign on each history flips exactly the comparisons that cross the chosen division into two groups. To do this for every edge of a graph requires a bipartite graph. There is no universal complementary history that reverses every pair in a triangle.

There is also no consistent assignment of classical signs $s_i=\pm1$ to the three paths that reproduces all three pair contrasts $-1/2$ as $\mathbb E[s_i s_j]$. The sum of three sign products is at least $-1$ for each sample, whereas the desired sum is $-3/2$. The room test applies to a joint output condition. The pairs cannot each carry a preassigned independent yes-or-no answer of that kind.

Because (2) is quadratic, the alternating sum $W(123)-W(12)-W(13)-W(23)+W(1)+W(2)+W(3)$ vanishes if each route map and the common normalization are held fixed. Physically opening or closing a slit can change these inputs.

### Arbitrarily many output records

For $n$ fine outputs let $b_j$ be their image radii with $\sum_j b_j^2=1$. There is a finite extension of the two-port test. Draw a uniform direction $Z\in S^{2n-1}\subset\mathbb C^n$ and select the output with smallest required adjustment norm $|z_j|/b_j$. A zero response has infinite cost for a nonzero demand. For two outputs this is exactly the previous threshold. In higher dimension the comparison of costs is an extra rule and the larger sphere is extra structure.

To verify the weights, form $Z$ by normalizing $n$ independent circular complex Gaussians of density $e^{-|z|^2}/\pi$. The common normalization cancels in the ranking. The squared moduli before normalization are independent exponential variables of rate one. Dividing them by $b_j^2$ gives rates $b_j^2$. The chance that $j$ is first is $\int_0^\infty b_j^2 e^{-t\sum_i b_i^2}\,dt=b_j^2$. This is the volume partition of Oliynyk's finite hidden-measurement model in another form. The question here is how the input radii can arise from history comparisons.

### A test on the room distribution

If $t$ has cumulative distribution $F$ in the apparatus frame, the observed plus fraction would be $F((1+\cos\delta)/2)$. The exact cosine at all phases demands $F(u)=u$ on the entire unit interval. As an alternative model let the density be

$$
f(t)=1+\epsilon(6t^2-6t+1),\qquad -1\le\epsilon\le2 .
$$

Direct integration gives

$$
P_+-P_-=(1-\epsilon/8)\cos\delta+(\epsilon/8)\cos3\delta .
$$

The two outputs still exchange, their sum still equals one, and the ideal dark fringe stays dark. Those facts do not force a cosine. A fit to a calibrated phase scan could constrain this departure, subject to ordinary detector and phase errors. This is an example of a possible deviation, not a prediction of nonzero $\epsilon$.

There is an independent route to the same restriction. Suppose a loop yields a binary sign with mean $C(\delta)$. Compare a combined loop with either orientation of the second segment equally likely, against the product of signs from two independently sampled rooms. If the two procedures give the same mean for every pair of angles, then

$$
\tfrac12[C(\alpha+\beta)+C(\alpha-\beta)]=C(\alpha)C(\beta).
$$

This is Paper I's two-shift identity. Continuity, boundedness and $C(0)=1$ give a cosine. Monotone decrease from $+1$ to $-1$ on $[0,\pi]$ fixes its frequency in these units. Equality of these procedures would have physical content. Reusing a common room does not by itself imply the independence in the second procedure.

## 4. A sign reversal from the actual moving references

The apparatus phase in §2 could have been a free dial. Paper I already provides a different source of phase. This section uses its **relative line transport**, which must be distinguished from returning to the original rendering or transporting a whole frame.

In a complex disk of references use $v\in\mathbb C$, $|v|<1$. For a fixed null probe the comparison transported around a closed curve $C$ has multiplier

$$
h(C)=e^{-i\Phi(C)},\qquad
\Phi(C)=2\oint_C\lambda,\qquad
\lambda=\frac{\operatorname{Im}(\bar v\,dv)}{1-|v|^2}.
$$

For a positively oriented simple loop, $\Phi=4\int_{\mathrm{inside}}dx\,dy/(1-|v|^2)^2$. It is four times the disk area in the curvature $-4$ metric. Reversal conjugates the multiplier. At a fixed final reference every instantaneous rendering is restored. The transported comparison can retain a sign.

For $v=r e^{i\tau}$,

$$
\Phi=\frac{4\pi r^2}{1-r^2}.
$$

Paper I's $r=1/\sqrt{17}$ gives $\pi/4$. Four trips give $-1$. **A single circle at $r=1/\sqrt5$ gives $-1$ in one trip.** At that endpoint $z$ and $-z$ specify the same event and the same spin ray. Compared against a standard that has stayed put, the sign is visible.

### Can a selected reference really follow that loop?

Within Paper I's one-disk example, choose fixed boundary probes $a_j$ in cyclic order, $|a_j|=1$. At $v$ the normalized lifts have first components

$$
u_j=\frac{a_j-v}{1-\bar v a_j}.
$$

Their spin rays all coincide. We need positive record weights with $\sum w_j u_j=0$. If every cyclic gap $g_j$ from $u_j$ to $u_{j+1}$ is less than $\pi$, set

$$
t_j=\tan(g_j/2),\qquad w_j=\frac{t_{j-1}+t_j}{2\sum_k t_k}.
$$

They are positive, sum to one and are each below one half for at least three probes. Since $t_j(u_j+u_{j+1})=-i(u_{j+1}-u_j)$, their weighted sum telescopes to zero. Paper I's stationarity and uniqueness criteria are met at each step. The weights are constructed to steer the reference. A free physical law causing these weights to vary has yet to be found.

**Round loop.** For $n$ equally spaced probes the largest possible gap during one circle is

$$
g_{\max}=4\arctan\left(\frac{1+r}{1-r}\tan\frac{\pi}{2n}\right).
$$

Indeed, after rotating $v$ to $r$ the boundary map multiplies the tangent of the polar half-angle by $(1+r)/(1-r)$. Its angular derivative is largest at zero and decreases symmetrically away from it, so the worst interval straddles zero symmetrically. With unequal spacing an original gap of at least $2\pi/n$ exists and must pass that alignment. At $r=1/\sqrt5$ the four-probe bound is $189.278^\circ$, while the five-probe construction gives $161.545^\circ$. Thus five fixed boundary probes suffice and are minimal for this centered circle in the stated class.

**A smaller construction for a different loop.** Four probes at $1,i,-1,-i$ suffice if the path is a geodesic square with vertices $v_j=\rho\,i^j$ and

$$
\rho^2=\tan(\pi/8)=\sqrt2-1.
$$

The condition on the gaps says precisely that $v$ is inside the ideal polygon of the probes. The disk map sending $v$ to zero preserves its geodesics, and through zero these are diameters. The square is strictly inside that polygon. To compute the phase, map the start $v$ of each edge to zero. Along the resulting radial segment the form $\lambda$ vanishes, and the pullback under this map is $\lambda+d\arg(1-\bar v z)$. Hence the integral on the original edge $v\to w$ is $-\arg(1-\bar v w)$. Summing the four edges gives

$$
\Phi=8\arctan(\rho^2)=\pi .
$$

Three fixed probes confine the selected point to the interior of an ideal triangle. Its phase area is $\pi$, by the triangle defect formula in Paper I, and a simple closed curve strictly inside encloses less. Thus four are minimal for a simple one-trip sign reversal compared with a fixed standard in this disk construction. This bound says nothing about repeated circuits, two moving standards or probes off the disk.

**The decisive control.** Every fixed null probe acquires the same scalar on the same loop. If both interfering comparisons undergo that loop, $h^*h=1$. The phase contribution to the fringe is

$$
\Delta_{\mathrm{ref}}=-\Phi(C_q)+\Phi(C_p).
$$

Only a *relative* transport can switch the output pattern. An apparatus would have to retain one comparison as a separate standard, or couple the histories differently without keeping a distinguishing record. If a durable mark tells which history went around the loop, visibility can vanish instead. A global re-description of the empirical room cannot do this work.

### A stronger test with one room history for both alternatives

There is a way to use a *single* moving reference without proposing a different room history for each arm. It uses another transport that Paper I already distinguishes. In an adapted frame, the unitary transport of the odd two-component space around a loop in the disk is

$$
U_C=\operatorname{diag}(e^{-2i\psi},e^{-i\psi}),\qquad
\psi=\oint_C\lambda=\Phi/2.
$$

The first component lies along the complex disk and the second across it. To see the rates directly, write $D=1-|v|^2$, $T=(v,0,1)/\sqrt D$, $e_\parallel=(1,0,\bar v)/\sqrt D$ and $e_\perp=(0,1,0)$. Their phase connections in the adapted frame are $-\lambda,\lambda,0$, respectively, including the negative sign of the norm of $T$. The two directions of the tangent space are maps from the reference line to the two perpendicular lines. Subtracting the connection of the domain gives $2\lambda,\lambda$. There is no mixing between the two directions along this disk.

**Extra coupling hypothesis.** The two *coherent channels* are these two components of one object. The output analyzer is kept in its original calibration. There is no separate copy of the channel label in an external marker. Apply $U_C$ to the incoming column $(e^{i\delta},1)^{\mathsf T}/\sqrt2$ and read it in the fixed sum and difference basis. The output comparison coefficients are, up to a sign on one channel,

$$
c_\pm=\tfrac12 e^{-i\psi}(e^{i(\delta-\psi)}\pm1).
$$

The same common-adjustment test gives $P_\pm=[1\pm\cos(\delta-\psi)]/2$. Two trips around the five-probe circle make $\psi=\pi$ and $U_C=\operatorname{diag}(1,-1)$. The scalar fixed-probe multiplier is then **+1**, yet the two-component comparison has reversed its fringes. In the sum and difference basis the matrix is exactly the swap. A single trip puts an initially bright comparison into quadrature and a pair of equal port fractions.

A simple one-trip example uses the same five probes at the fifth roots of unity. Follow the inscribed geodesic pentagon with vertices $\rho\,e^{2\pi i j/5}$, where $\rho^2=(\sqrt5-1)/2$. Each edge contributes $\pi/5$ to $\psi$ by the edge formula, so the pentagon gives $\psi=\pi$. It is strictly inside the ideal pentagon and the same stationary weights apply. The bound from triangulating an ideal $n$-gon is $\Phi<(n-2)\pi$ for a simple interior loop. Thus five are minimal in this class for the frame swap with $\Phi=2\pi$.

| What follows the same five-probe circular loop? | One trip, initial plus fraction 1 | Two trips |
|---|---:|---:|
| Only one fixed-probe comparison against a stationary standard | 0 | 1 |
| Two fixed-probe comparisons with the same scalar transport | 1 | 1 |
| The two components of the frame, measured against the original analyzer | 1/2 | 0 |
| The complete frame and its analyzer together | 1 | 1 |

The last row follows because a common unitary preserves inner products. In the third row the **relative frame of the analyzer and the transported object** has changed. The geometry has supplied an explicit candidate comparison with no separate memory of which path the room followed. This still needs a physical identification of the coherent channels, the means of holding a comparison standard, and a check that no independent marker is left. Identifying these channels with two measured spatial directions of the endpoint would generally change that endpoint. In this proposal they are compared before the final record.


## 5. What actually moves in active space?

### A kinematical principle to try

Paper I's appendix *Transport between references* gives a six-real-dimensional space $B$ of pairs of lines, one negative reference line $[T]$ and one positive spin line $[z]$ perpendicular to it. A relative phase gives a circle bundle over $B$. For unit representatives the connection is

$$
\mathcal A=\operatorname{Im}\big(\langle z,dz\rangle+\langle T,dT\rangle\big)
=-B_{\mathrm{cub}}(IO,dO).
$$

Here the bracket is indefinite, $O$ is the odd element, $I$ its quarter turn and $B_{\mathrm{cub}}$ the polarization of the quadratic trace. The opposite signs of the two line norms make the phase relative. Locally write $\mathcal A=d\theta+A$. The paper proves that $dA$ is nondegenerate. At a fixed reference this includes the spin connection. On a fixed-probe family it is the reference curvature used in §4.

Consider the following **additional principle**.

> Free evolution carries the rule for comparing nearby phases along with it.

Implement this by a smooth flow with generator $\widetilde X$ preserving $\mathcal A$, so $\mathcal L_{\widetilde X}\mathcal A=0$. Give the phase an action scale $\hbar$ and define $H=-\hbar\,\mathcal A(\widetilde X)$. This flow preserves the circle generator because it preserves the defining equations of the Reeb field, $\mathcal A(R)=1$ and $\iota_Rd\mathcal A=0$. Thus $H$ is constant along a fibre and the flow projects to a vector field $X$ on $B$.

Cartan's formula gives two statements together,

$$
\boxed{\iota_X\omega=dH,\qquad
\dot\theta=-A(\dot x)-H/\hbar,\qquad \omega=\hbar\,dA.} \tag{4}
$$

Here $\iota_X\omega$ means the one-form $\omega(X,\cdot)$. The first equation fixes the projected motion for a specified $H$. The second fixes the accumulated rotation of the comparison. Conversely each smooth $H$ on the base defines such a lift by these equations. A time-dependent generator is allowed, with the spatial differential taken at each time.

This is the classical connection-preserving lift of geometric prequantization. The useful fact for this project is that Paper I already supplies the bundle, the specific form and its nondegenerate curvature from the cubic. Choosing which such motion occurs and what supplies time remains a physical input.

**An explicit generator.** In the cubic model any fixed $K\in\mathfrak{su}(2,1)$ preserves the connection under its simultaneous action on both lines. Its energy function in this convention is

$$
H_K=-\hbar\operatorname{Im}\big(\langle z,Kz\rangle+\langle T,KT\rangle\big).
$$

With $T=e_3$ and $K=\operatorname{diag}(-i\Omega/2,i\Omega/2,0)$ this gives $H_K=\hbar\Omega n_3/2$ where $n_3=|z_1|^2-|z_2|^2$. The two spinor components rotate oppositely. After a $2\pi$ physical rotation the column has changed sign, its event and spin ray have returned, and a comparison against an unturned arm can reverse. This computation specifies a generator. It leaves the occurrence and value of $\Omega$ to the dynamics.

### An imprint of the Lagrangian

For any trial base path use the same clock rule to assign

$$
S_A[p]=\int_p(-\hbar A-H\,dt),\qquad \theta_p=S_A[p]/\hbar .
$$

This extension from the actual flow to trial histories is a choice. Paths in a path integral need not each solve the projected equation. On an overlap of local sections $A\to A+df$ the change is a boundary term, which cancels in the difference for common endpoints. With multiple charts include their transition phases. With only coarse endpoint records, supply a comparison within each fine endpoint channel or a specified closing transport. Endpoint membership alone does not choose that transport.

In local canonical coordinates $\omega=\sum dq^i\wedge dp_i$ one has $-\hbar A=\sum p_i\,dq^i+dF$. Consequently

$$
S_A[p]=\int (p_i\dot q^i-H)\,dt+F_{\mathrm{end}}-F_{\mathrm{start}}.
$$

For a regular momentum–velocity relation, eliminating momentum gives the usual Lagrangian. For two histories with common endpoints the comparison is the closed transport up one and back along the other. The reverse edge denotes the inverse comparison. It need not be a second physical experiment run backward in time. The relative phase is $(S_A[q]-S_A[p])/\hbar$ modulo $2\pi$ plus independently specified apparatus phases. Geometric contributions already in $A$ must be counted only once.

The need for a choice here is substantive. Transitivity of the $SU(2,1)$ action on $B$ implies that a scalar $H$ invariant under that whole group at fixed time is constant on $B$. It would give $X=0$. A nontrivial example needs at least a chosen generator, reference relation, applied field or material record.

### Exactly how much space does one path recover?

There are three separate tests.

1. **No scalar interference.** For one term, $r=aR_\theta w$ has the same solutions up to rotation of $w$ for every $\theta$. With an isotropic adjustment disk, even the set of admissible rooms is unchanged. An independently transported standard restores a second comparison.
2. **Ordinary equations locally.** Projecting the flow of (4) forgets the comparison phase and retains Hamilton's equations. Darboux coordinates yield three canonical pairs locally. Identifying which three coordinates are recorded as position requires more.
3. **The whole spatial quotient.** In Paper I, multiplying an event lift by $e^{i\theta}$ rotates its retained tangent by $2\theta$. The event quotient removes signs only. Discarding the entire phase of that very lift could discard a spatial direction. If end directions are always locked to the transported lifts, two paths meeting the exact same event at a common final ray can differ in that lift only by a sign. Continuous dynamical phase needs a separate relative comparison, or endpoints whose apparatus does not lock that direction. The room model assigns the phase to comparison of histories. It does not identify it with a turn of the recorded tangent.

One explicit way to keep the distinction uses the $U(2)$ ambiguity of Paper II. Write $q_z=(z,\varepsilon\bar z)\in SU(2)$ and extend a transport to $U=e^{i\theta}q_z$. Acting by conjugation on the Pauli matrices gives the whole oriented frame and removes the central phase. The first column alone cannot distinguish this motion from $q_z\operatorname{diag}(e^{i\theta},e^{-i\theta})$, which rotates the frame. Using the central extension for the scalar history clock is an extra decision. This construction does not by itself identify the frame with a physical position.

There is a global obstruction as well. On the fixed-reference sphere take $z=(\cos(\vartheta/2),e^{i\varphi}\sin(\vartheta/2))$. Then $A=\sin^2(\vartheta/2)d\varphi$ in one chart and

$$\int_{S^2}\omega=2\pi\hbar .$$

The canonical symplectic form on a cotangent bundle is exact, so it integrates to zero on every closed two-cycle. The whole six-dimensional pair space cannot be globally identified symplectically with the ordinary canonical $T^*\mathbb{RP}^3$. A local description, a reduction, or a larger space retaining spin remains possible. Paper II's lane construction on the cotangent bundle is a distinct starting point. Equality of the dimensions gives no proof that these are the same phase space.

## 6. How classical dynamics can remain when the phase disappears

Fix an equal-strength, fully coherent pair and calibrate the minus port to be dark at identical histories. Compare $x$ with $x_\epsilon$ whose first variation is $\xi$, supported away from the endpoints. This respects both position and direction at both nodes. Assume all other response factors match. Then

$$
P_-(\epsilon)=\sin^2\left(\frac{S[x_\epsilon]-S[x]}{2\hbar}\right)
=\frac{\epsilon^2}{4\hbar^2}\big(\delta S_x[\xi]\big)^2+O(\epsilon^3).
$$

Hence for smooth actions

$$
\boxed{\delta S_x=0\quad\Longleftrightarrow\quad
P_-(\epsilon)=O(\epsilon^4)\ \text{for every interior variation}.} \tag{5}
$$

The first derivative of the dark intensity vanishes on **every** history. Its second derivative is the discriminating quantity. At a stationary path the leakage can be smaller still on a zero mode. In §5's conventions the first variation is $\int[\omega(\dot x,\xi)-dH(\xi)]\,dt$. Thus the curves selected by (4) are precisely those satisfying (5) for all interior variations. For a configuration-space action this gives the Euler–Lagrange equations.

A comparison with one arm shifted into quadrature keeps the sign of the first variation. In the convention $C=P_+-P_-=\cos(\Delta-\phi)$, setting $\phi=\pi/2$ gives $C'(0)=\delta S_x[\xi]/\hbar$. For $S=\int L\,dt$ integration by parts makes this the pairing of $\xi$ with $\partial L/\partial q-d(\partial L/\partial\dot q)/dt$. Thus the classical equation is recoverable from **how the matching condition changes near the one-path limit**. At the diagonal itself $C=1$ for every path.

**Worked free-particle check.** Use unit duration, a straight path $x_0(t)$, and $x_h=x_0+h f$ with $f=t^2(1-t)^2$. Both $f$ and $f'$ vanish at the ends. For $L=m\dot x^2/2$, $\int_0^1 f'^2\,dt=2/105$ and

$$
S[x_{h+\epsilon}]-S[x_h]=\frac{m}{105}(2h\epsilon+\epsilon^2).
$$

Halving a small perturbation reduces the leakage by a factor tending to 16 on the straight path and 4 on a bent one. This is a property of the comparison functional under controlled variations. It does not mean an experiment can isolate arbitrary individual Feynman paths, or that blocking an arm forces the surviving path to be classical.

## 7. What would advance the proposal?

The most informative next calculation would realize the comparison in §4 with a concrete apparatus and compare the two transports. Require the apparatus to finish in indistinguishable states for the two histories, apart from the comparison phase. Compute the differential holonomy, the residual marker overlap and the distribution of room demands from that same coupling. A common phase, a persistent route record, or a distribution incompatible with the observed fringe would each defeat a different part of the proposal.

The logical order is now testable. The two end coincidences admit histories for comparison. A shared linear response transports one adjustment along them. The final record asks whether their combined response can satisfy the room. A specified measure turns feasibility into weight. The single-path invariance is exact in that model. The Hamiltonian interpretation needs preservation of the comparison rule. The model has yet to produce a continuum path measure, universal propagator composition, an entangled many-body completion, the action scale, or the physical mechanism that realizes these choices. A hidden demand local to each detector with arbitrary independent responses should not be presumed to reproduce Bell correlations.

## Checks and related work

Run **check_room_closure.py** with Python 3 and NumPy. With seed 20261221, the script integrated the relative transport directly from successive indefinite inner products at 32,768 points per circle or square and 81,920 points around the pentagon. The single-turn sign circle and square gave phase magnitudes of $0.999999989\pi$ and $1.000000000\pi$ respectively. The pentagon gave $2.000000000\pi$. Both frame phases were integrated separately and the fixed and moving analyzers were checked. The largest residual in the computed centering equations was below $6\times10^{-16}$. Across 300,000 random lifts the maximum empirical discrepancy from a uniform radial-square distribution was 0.00217 or less. The binary partition passed 3,969 parameter settings. A four-output simulation and the two leakage ratios are included. These checks concern the construction only.

**Fringes-and-the-Room.html** lets the reader change a route phase, change a comparison, apply a sign to both or one arm, inspect a fixed room, and move continuously to one incident route. Its reference drawing uses the five-probe example. Intermediate positions show the accumulated comparison against the starting calibration along the arc followed by a radial-geodesic closure through the disk origin. The closed-loop result is independent of that illustrative choice.

### Sources within the project

- The author's radical cosmology brief, Entries 213, 382, 574, 584 and 673, and the long paper's *Toward Active Reasoning*, in particular the Target Principle and the Dual Path sketch.
- Aethic extraction manuscripts **quant.tex** and **quant_short.tex**, especially the distinction between structural availability and positive weight, and the interferometer with a dark port.
- **Active space I**, the supplied R1429 text. See *A dark port*, *Isotropy fixes the clock*, *A two-shift identity*, *Nodes of finite extent*, *Events at the end of two routes*, *The cost and a likelihood*, *A loop with one spin ray* and *Transport between references*.
- **Active space II**, the proposition *A time for the turn of the lift, and its ambiguity* and the canonical form of the lanes. Equations (1) and (4) here specify proposed uses of this material.

### Published precedents and comparisons

- [Walborn et al., A double-slit quantum eraser](https://arxiv.org/abs/quant-ph/0106078), experimental fringes and anti-fringes in conditioned channels.
- [Oliynyk, Hidden measurements, hidden variables and the volume representation of transition probabilities](https://arxiv.org/abs/quant-ph/0504019), especially Propositions 4.1–4.3. The minimum-cost partition above is the same inequality in radial coordinates. [Aerts and Sassoli de Bianchi](https://arxiv.org/abs/1401.2647) give a related account using uniform fluctuations.
- [Bates and Weinstein, Lectures on the Geometry of Quantization](https://math.berkeley.edu/~alanw/GofQ.pdf), the discussion of circle bundle automorphisms on page 95. This is the geometric background to (4).
- [Galley, Classical Mechanics of Nonconservative Systems](https://arxiv.org/abs/1210.2745), a different use of varying two paths before taking their common limit. The present argument uses fixed end records and an ideal dark-channel comparison.

The claim here is an explicit conditional realization inside the proposed program. No claim of priority or empirical detection is intended.
