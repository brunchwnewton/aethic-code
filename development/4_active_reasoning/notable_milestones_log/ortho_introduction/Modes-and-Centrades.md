# How a common background can emerge from complex centrades

*Projective Gravity P1 · 17 December 2026 · Follow-up to Entries 767–768*

**The starting point is a collection of complex centrades that cannot all be made real together.** The ordinary background, the operation that conjugates with respect to it, and the clock through a chosen node will be outputs of a selection. The central question from Entry 728 is how much of the opening one perfectly localized body could let us explore.

Here is one answer that can be worked out exactly. A possible real background is specified by **two points in hyperbolic three-space**. Holding one centrade real relates those points, leaving a three-dimensional family. This three-dimensional family describes admissible choices of an ordinary background. The [spotlight](Spotlight-Holonomy.html) is the full eight-real-dimensional paired geometry associated with a localization and its blown-up inertial background. Switching centrades can change the relation between ordinary and ortho inside that geometry.

A second result makes the surrounding structure indispensable. Two perfectly held bodies can give six independent real readings of a common eight-component input. Change the other associations while keeping the same two bodies and the rank can rise to eight. The additional information comes specifically from the transverse directions.

This is a proposed model of the three steps. The real forms, minimization and ranks below follow from its definitions. The choice of those definitions and their physical realization remain open. Law I and the interacting P1 metric retain their current status.

[The spire experiment](Cubic-785-787.html#spire-lab) tests which records can survive a change of node.

**Related derivation** · [What remains undetermined at fixed metric](Inside-the-Cubic.html#capacity).

**Localization test** · [How two centrades can select or lose a preferred axis](Selecting-Pi.html#joint)

**Collective extension** · [Closed solution of the real-form fit](Common-Reality.html#fit) · [Individual flattening](Common-Reality.html#real-lab) · [Coupling to the cubic plane](Common-Reality.html#joint).

## 1. Step 1 before there is an ordinary background

Take a complex four-dimensional vector space $V$ with a nondegenerate symmetric **complex bilinear** form $B$. We use units in which the normalized quadric is

$$
\mathcal Q=\{z\in V:B(z,z)=1\}.
$$

A centrade in the finite model carries a normalized complex line $[z_a]$, weights and admissible associations. The larger structure $\xi$ can carry paths and records as well. The two choices of normalized representative are $\pm z_a$. The formulas for the background are unchanged by flipping any of these signs, as required by Law I(a). Null lines require a separate normalization procedure.

There is no selected real subspace, Hermitian norm, observer, conjugation or common four-dimensional spacetime in this input. There are abstract scalars and a bilinear comparison. An auxiliary basis lets us compute. A simultaneous complex orthogonal change of basis takes the result along with it.

### A test that even a common involution may be impossible

A real structure compatible with $B$ is an antilinear map $\rho$ with $\rho^2=1$ and $B(\rho v,\rho w)=\overline{B(v,w)}$. If two normalized representatives are fixed, their bilinear product must be real. For example let $e_0,\ldots,e_3$ be a complex orthonormal basis. Put

$$
z_0=e_0,\qquad z_1=\cosh a\,e_1-i\sinh a\,e_0,\quad a\ne0.
$$

Both square to one, yet $B(z_0,z_1)=-i\sinh a$. No choice of signs makes both representatives real in one such structure. In particular no positive real form contains both lines as real unit vectors. An involution preserving only projective points with possibly different signs is a weaker condition. For an obstruction even to that condition take a pair with $B(z_0,z_1)=\cos(\phi+ia)$ having nonzero real and imaginary parts. The **square** of that product would have to be real.

This implements Entry 706's many-body distinction. One normalized centrade can always be made real. Several together carry invariants that defeat a simultaneous choice. They are allowed to remain complex in the selected description.

### Which eight dimensions?

| Object | Real dimension | What varies |
|---|---:|---|
| Ambient $V$, viewed over the reals | 8 | Four complex components |
| Normalized quadric $\mathcal Q$ | 6 | One complex equation has been imposed |
| Possible positive real forms $W$ | 6 | A choice of what “real” means |
| Forms containing one specified $z_a$ | 3 | The possible backgrounds after hard localization |
| A selected round spacetime | 4 | Three positions and one clock |
| Interacting paired P1 space | 8 | Two coupled real four-coordinate rows |

The real part of $B$ has signature $(4,4)$. This supplies a local comparison with a P1 tangent space. Identifying the entire interacting metric with this flat vector space would lose its curvature. Identifying the six-dimensional mode space with the quadric would also conflate a choice of background with a point.

## 2. The space of ordinary backgrounds and an anchor graph

Use the determinant realization $V=M_2(\mathbb C)$, $B(Z,Z)=\det Z$. For example $z\mapsto z_0 I-i\sum_{k=1}^3 z_k\sigma_k$ using the Pauli matrices. Thus $\mathcal Q=SL(2,\mathbb C)$. A computational reference $W_0$ is the real quaternion subspace, whose unit sphere is $SU(2)$.

Every positive real form $W$ has an orthonormal real basis. Hence it is the image of $W_0$ by a complex orthogonal transformation. Working with an orientation, the spin action is $Z\mapsto A Z D^{-1}$ with $A,D\in SL(2,\mathbb C)$. The stabilizer of $W_0$ on the cover is $SU(2)\times SU(2)$. The common central signs cancel. We get

$$
\boxed{\mathcal W=\frac{SO(4,\mathbb C)}{SO(4)}
\simeq\mathbb H^3_L\times\mathbb H^3_R.}
$$

Concretely the two points are $H=AA^\dagger$ and $K=DD^\dagger$. Each is positive Hermitian of determinant one. Write $H=h_0 I+\mathbf h\cdot\boldsymbol\sigma$. Its equation is $h_0^2-|\mathbf h|^2=1$ with $h_0>0$. Right multiplication of either frame by a unitary determinant-one matrix leaves its point unchanged. Daggers in this representation are coordinate devices. No individual pair $(H,K)$ is preferred.

**What does perfect localization do?** Adopt the constraint that the selected normalized centrade should lie on the selected real sphere. In its fitted frame this reads

$$
A^{-1}z_a D\in SU(2)
\quad\Longleftrightarrow\quad
\boxed{H=z_a K z_a^\dagger.}
$$

Thus each centrade defines the graph $\mathcal S_a$ of an isometry of hyperbolic space. Choose any $K$ and the answer for $H$ is fixed. With no anchor one can vary them independently. The graph is a copy of $\mathbb H^3$ with a constant metric rescaling in the product metric. A choice on this graph supplies one part of the data for the full spotlight. Its clock, complementary real section, exchange and interacting metric require additional structure.

The role of localization follows Entry 642. Conditioning on a determinate node first imposes a relation. Moving within that relation is then allowed. A tilt does not by itself establish that a node has been localized. At a single anchored body the complex stabilizer is $SO(3,\mathbb C)$ and the subgroup leaving its current real frame type unchanged is $SO(3)$. Their quotient gives the same three freedoms.

At the ideal boundary each graph gives the fractional linear map $[\xi]\mapsto[z_a\xi]$. In a unitary frame this is precisely the [pair of agreeing lane directions](Many-Centrades.html#boundary). The [two-body calculation](Many-Centrades.html#boundary) obtains the residual soft cost and the dimensions of common hard placements.

### When do two anchor graphs overlap?

A simultaneous real placement requires a positive determinant-one $K$ fixed by $g=z_b^{-1}z_a$ acting as $K\mapsto gKg^\dagger$. Equivalently $g$ is conjugate into $SU(2)$. One direction follows by taking $K=DD^\dagger$ and testing $D^{-1}gD$. The converse follows by reversing that argument. A nontrivial unipotent fails even though its trace is two. For several anchors the same $K$ must work for all the relative maps.

This is stricter than asking whether each body has its own real frame. An anchor may be exactly realizable while exact simultaneous realization is impossible. The ordinary construction below still works in this case.

## 3. Switching centrades and scrubbing the opening

The following test moves between background choices. The separate [closed-loop test](Spotlight-Holonomy.html#loop) returns to one background choice and asks what has happened to the ordinary–ortho comparison.

Suppose first that the associations tell us to **keep the left background** during a change from $a$ to $b$. The new right background is forced,

$$
(H,K)\in\mathcal S_a,\qquad
K'=z_b^{-1}H z_b^{-\dagger}
=(z_b^{-1}z_a)K(z_b^{-1}z_a)^\dagger.
$$

Here $z^{-\dagger}=(z^\dagger)^{-1}$. Keeping the right side instead gives $H'=z_b K z_b^\dagger$. These are two distinct choices of what the next localization inherits. They are hypotheses about the rotrade, the rule for associating records.

**A useful failure.** If every switch keeps the same side, the products telescope. Returning to the same body returns to the same pair. Merely collecting many different anchors then cannot explore the whole graph.

**An actual sweep.** Use a reference centrade $z_0=I$ in a convenient basis. Start at $(K,K)$. Hold the right side while moving to $a$. Hold the left side while coming back to $0$. The same reference now reads

$$
(K,K)\longmapsto(z_aKz_a^\dagger,z_aKz_a^\dagger).
$$

Reversing the order gives the inverse. This is a change of the selected inertial background even on returning to the original centrade. The intrinsic centrade lines have stayed fixed. The associating operation has changed which part of the opening the reference can read.

| Permitted switches | Reach from the reference |
|---|---|
| All preserve one side | A closed sequence returns exactly |
| One repeated diagonal boost, starting at $I$ | Discrete steps on a single hyperbolic axis |
| Rotations only, starting at $I$ | The central point stays fixed |
| The rotations and boost below | A countable orbit dense on the reference graph |

### A concrete dense example

Take three more centrades

$$
z_x=e^{i\pi\sqrt2\,\sigma_x/2},\quad
z_y=e^{i\pi\sqrt3\,\sigma_y/2},\quad
z_d=e^{d\sigma_z/2},\quad d>0.
$$

Powers of the first two approximate rotations by arbitrary angles about their respective axes, so the closure contains $SU(2)$. Conjugating those rotations by the boost supplies additional generators. For instance $\operatorname{Ad}_{z_d}(i\sigma_x)=i\cosh d\,\sigma_x-\sinh d\,\sigma_y$. We therefore have a Hermitian generator as well. Rotations give all three Hermitian directions. Together with the three anti-Hermitian ones they span the real Lie algebra of $SL(2,\mathbb C)$. The closed group is the whole connected group. Its action on $\mathbb H^3$ is transitive.

This proves arbitrary **approximation** to any chosen background on the reference graph in the example. A finite alphabet still has only countably many finite words. A finite union of these graphs does not fill the six-dimensional product. Reaching a general pair would require relaxing an anchor, a continuum of admissible anchors or an additional independent operation.

Two incompatible hard graphs have no common point to pass through. The discrete switch above replaces a constraint. The continuous path in §5 passes through softened constraints. A theory of time evolution must say which operation is physically possible and what it costs.

### What else could generate motion?

The complex stabilizers of two normalized independent vectors with nondegenerate span already generate the full complex orthogonal Lie algebra. In a basis of their plane and its perpendicular plane each stabilizer is three complex dimensional. They share the rotation of the perpendicular plane. Together they span five directions, and the bracket of two mixed rotations gives the missing rotation within the first plane. This is a statement about available generators. Applying one stabilizer to a background containing the other body's vector need not keep that vector real. It supplies no permission to move continuously between disjoint hard graphs.


## 4. Step 3 chooses which Step 2 fits the records

A particular localization $\mathcal L$ changes the admissible associations, their weights, or the constraints held exactly. Model inward conditioning by a positive mismatch. In the candidate frame write $A^{-1}z_aD=x_a+i y_a$ with $x_a,y_a$ real quaternions. The unit equation implies

$$
|x_a|^2-|y_a|^2=1,\qquad x_a\cdot y_a=0.
$$

The squared imaginary residue has a form independent of the frame representatives,

$$
\begin{aligned}
1+2|y_a|^2
&=\tfrac12\operatorname{tr}(H^{-1}z_aKz_a^\dagger)\\
&=\cosh d_{\mathbb H}(H,z_aKz_a^\dagger).
\end{aligned}
$$

Use $d_{\mathbb H}$ with curvature $-1$. The trace identity follows by substituting $H=AA^\dagger,K=DD^\dagger$ and taking the squared matrix norm. For positive weights test

$$
\boxed{F_{\mathcal L}(H,K)=
\sum_a w_{a,\mathcal L}\sinh^2\!\left(\frac{d_{\mathbb H}(H,z_a K z_a^\dagger)}2\right)
=\sum_a w_{a,\mathcal L}|y_a|^2.}
$$

This is a choice of what the surrounding records penalize. It can be evaluated **before** selecting a real background. Its zero set is exactly the simultaneous hard constraints. A minimum above zero describes a common compromise with irreducible complex displacements.

### An explicit construction of the common involution

With $K$ held, let $S=\sum_a w_a z_aKz_a^\dagger$. Then

$$
H_*=\frac S{\sqrt{\det S}} .
$$

To see this, minimize $\operatorname{tr}(H^{-1}S)$ at fixed $\det H=1$. The two positive eigenvalues have fixed product and their sum is least at equality. Holding $H$ instead gives the same normalization of $\sum_a w_a z_a^{-1}H z_a^{-\dagger}$. The joint fit must satisfy both equations.

If the weighted $z_a$ span $V$ over $\mathbb C$, a unique optimum exists. Here is a direct way to see why. In orthonormal coordinates, every other positive form can be reached as $e^{iL}W$ for real skew $L$ by polar decomposition. Along $W_s=e^{isL}W$, the variable part of $F$ is proportional to $\sum_a w_a\|e^{-isL}z_a\|^2$. Diagonalize the Hermitian matrix $iL$. The sum is a positive weighted sum of real exponentials, strictly convex for $L\ne0$ under the spanning assumption. The smallest eigenvalue of the positive frame matrix $\sum_a w_a z_a z_a^\dagger$ bounds this sum below by a positive constant times $\operatorname{tr} e^{-2isL}$. Eigenvalues of $iL$ occur in opposite pairs, so the cost diverges on escape to infinity. Existence and uniqueness follow. With fewer records directions can remain free.

In the optimum $W_*$ define $\rho_*(x+i y)=x-i y$ for $x,y\in W_*$. This is the selected conjugation. The construction chooses what “real” will mean while retaining the residual $y_a$ of each body. A single new involution does not make the original incompatible records compatible.

### How the records share an inertial background

Differentiating with respect to all six skew directions at the minimum gives

$$
\boxed{\sum_a w_a x_a\wedge y_a=0.}
$$

Each contribution is independent of the representative sign and reverses under conjugation. The cost is even. The background is stationary because the **oriented contributions cancel in aggregate**, even when each is finite. This is a version of Entries 707–708's symmetric background and antisymmetric contribution. The bivector is a candidate record of the body's residual displacement. No identification with the Kerr spin tensor, field strength or action difference has been imposed.

The second derivative in direction $L$ is $2\sum_a w_a\|L z_a\|^2$ in fitted coordinates. If one weight becomes very large, tilts for which $Lz_a\ne0$ become expensive. The three directions preserving that anchor remain available to the other records. A single highly localized body can therefore be very rigid in some directions while leaving a whole family open in others.

### One stationary comparison for the dual modes

**Interpretation.** In Step 2 each candidate P1 spotlight carries the two modes $\mathbb G_\pm=\mathbb G_{1/2}\pm B$. Both read the same tangent data. Both include the two rows. As with the celestial lanes, their meaning belongs to the joint construction. Step 3 settles the common comparison across participating centrades. The stationary reading in one spotlight has the form

$$
\mathbb G_{\lambda_*}=\mathbb G_{1/2}+(2\lambda_*-1)B .
$$

Here $\lambda_*$ means the selected weight, with no requirement of a radial double root. A change of rotrade may alter which records are associated, their transport, the admissible backgrounds and the pair itself. Only within a fixed calibration does a change of the coefficient alone describe the shift. Varying the coefficient generally changes the null cone under fixed point identification. Varying the overall positive scale preserves it.

**A trial rule, separate from the interpretation.** Normalize the existing positive weights to sum to one. Let $X_a=z_aKz_a^\dagger$, $d_a=d_{\mathbb H}(H,X_a)$ and let $b=\sum_a w_a\cos v_a>0$ measure agreement of transported phases in one retained convention. Keep $b$ fixed during the background variation. Use $r>0$ for a trial reciprocal contrast on the positive branch. One dimensionless conditioning cost is

$$
\mathcal I(H,K,r)=r\sum_a w_a\cosh d_a-b\log r
=r(1+2F_{\mathcal L})-b\log r .
$$

This choice integrates the [earlier ratio rule](Spindles-782.html#matrix) into the frame fit. The logarithmic term is a modeling assumption. The variations of $H,K$ give the old frame equations, multiplied by $r$. Varying $r$ gives $1+2F_{\mathcal L}-b/r=0$, with positive second derivative $b/r^2$. Eliminating $r$ gives $b[1+\log((1+2F_{\mathcal L})/b)]$, increasing with the old cost. Thus the minimizing frame is unchanged under these assumptions and

$$
\boxed{2\lambda_*-1=\frac1{r_*}=\frac{1+2F_*}{b}.}
$$

For fixed $K$, $1+2F_*=\sqrt{\det S}$ at the optimum in $H$. In fact
$$
\det S=1+2\sum_{a<c}w_a w_c[\cosh d_{\mathbb H}(X_a,X_c)-1].
$$
Expand the two-by-two determinant and use $\det X_a=1$ with $\operatorname{tr}(X_a^{-1}X_c)=2\cosh d_{\mathbb H}(X_a,X_c)$. This identifies the pairwise disagreement that survives after the oriented first variations have balanced.

**What a change of surroundings does.** Take $b=1$ and two equally weighted demands $X_1=\operatorname{diag}(e^u,e^{-u})$, $X_2=X_1^{-1}$ in a fixed comparison. Then $S=\cosh u\,I$ and $H_*=I$ for every $u$. Their demands balance in direction, yet $F_*=\sinh^2(u/2)$ and $\lambda_*=1+F_*=\cosh^2(u/2)$. At $u=0$ one gets $\mathbb G_+$. At $\cosh u=2$ one gets $\tfrac32\mathbb G_+-\tfrac12\mathbb G_-$. Both cases have the same central frame. Positive record weights have produced a signed metric combination without treating either mode as a separate history.

This trial concerns one response to a joint set of records. Different bodies may read different responses from a shared stationary background. It supplies neither a universal weight for every body nor a rule for summing their spacetime metrics. A measure and temperature are needed for finite fluctuations. If $b$ depends on the varied frame, the variation includes $-(\log r)\,\delta b$ and the old frame equations can change. The [coherent comparison](Cubic-785-787.html#a-coherent-way-to-obtain-the-signed-weights) is an independent implementation of the reciprocal rule. Its sign projection and success probability are optional assumptions. Neither example changes the gravitational action on the selected base.

[Verification of the stationary example](checks/joint_modes.py)

The [two-pair test](Matter-and-Gravity.html#joint) adds an independent orientation-insensitive reading to this trial. It distinguishes one complementary shear from a shared horizontal strain. The [stationary explorer](Matter-and-Gravity.html#joint-lab) shows when an extra set of preferences shifts the selected contrast.

### Feedback on the opening

At finite strength use the density proportional to $\exp(-\beta F_{\mathcal L})$ on admissible modes with a specified measure. A discrete candidate pre-resolve structure $\xi$ of prior weight $\pi(\xi)$ then receives weight

$$
\pi(\xi)\int_{\mathcal W_\xi}
 e^{-\beta F_{\mathcal L}(\xi,W)}\,d\nu_\xi(W).
$$

For alternative associations sum these integrals with their priors. A sharp constraint requires a measure on the constrained family or a specified limiting rule. Unconstrained infinite volume cannot be counted as evidence. Comparisons across temperatures, dimensions or measures need a common normalization.

This closes the proposed order of dependence. Step 1 provides the complex relations and allowed changes. Step 2 realizes a background and a reading. Step 3 compares the possible realizations and reweights the proposed structures themselves. The minimum and its curvature determine a selected frame and its fluctuations together. Converting fluctuations into a law of motion is an additional physical assumption.

## 5. Two bodies with the same locations and different surroundings

Write $L_{ij}e_i=e_j,\ L_{ij}e_j=-e_i$, zero on the remaining axes. Define

$$
U(s,r)=\exp(i s L_{01}+i r L_{23}),\qquad W(s,r)=U(s,r)\mathbb R^4 .
$$

Take the four records

$$
z_0=e_0,\quad z_1=U(a,0)e_1,\quad
z_2=U(0,b)e_2,\quad z_3=e_3 .
$$

The first pair is incompatible for $a\ne0$, the second for $b\ne0$. All are normalized. Their mismatch is

$$
\begin{aligned}
F(s,r)={}&w_0\sinh^2s+w_1\sinh^2(a-s)\\
&+w_3\sinh^2r+w_2\sinh^2(b-r).
\end{aligned}
$$

The stationary answer is especially simple. Put

$$
f(d,l,h)=\tfrac12\operatorname{artanh}
\frac{h\sinh(2d)}{l+h\cosh(2d)}.
$$

Then $s_*=f(a,w_0,w_1)$ and $r_*=f(b,w_3,w_2)$. The other four variations vanish by the two-plane support of the records. Strict convexity above makes this the full six-dimensional optimum for positive weights. Equal weights give $(a/2,b/2)$. Each record then retains a finite imaginary displacement. For the first pair the minimum is $2\sinh^2(a/2)$ with unit weights.

**Localize about $z_0$.** Holding the node exactly imposes $s=0$ in this family. If the rest of the records are balanced, $r=b/2$.

**Localize about $z_1$.** Now $s=a$. This alone says nothing about $r$. The same balanced surroundings still give $r=b/2$.

**Change the associations as well.** Suppose the first localization privileges the record $z_3$ and the second privileges $z_2$. In the strong limit the two backgrounds become $W(0,0)$ and $W(a,b)$. Throughout, $U(a,r)e_1=z_1$ for every $r$. The body used as anchor has not moved in the opening. Its transverse background has changed.

For a continuous interpolation take $w_0=1-\lambda,\ w_1=\lambda$ and either keep the other two weights equal or take $w_3=1-\lambda,\ w_2=\lambda$. For $0<\lambda<1$ the optimum traces a smooth path. The endpoints are the limits from the interior. With zero weights additional minimizers can occur. This gives a concrete distinction between changing a localized node and changing its centrade structure.

<!--MODES_DEMO-->

## 6. Step 2 builds a clock and an ordinary leaf

Selecting $W$ gives the unit sphere in $W$ and its conjugation. To recover the [background construction](Walkthrough.html#sphere) we still need a quarter-turn $J$ in $W$ with $J^T=-J$, $J^2=-I$. Then select

$$
Z(n,u)=\ell(\cosh u\,n+i\sinh u\,Jn),\qquad n\in S^3(W).
$$

Its bilinear square is $\ell^2$. Direct differentiation gives

$$
\operatorname{Re} B(dZ,dZ)=\ell^2(dn\cdot dn-du^2).
$$

Thus the old Einstein-static background can be constructed **after** selecting a real form. At $u=0$ the spatial frame is tangent to the sphere at $n$ and the unit clock direction in ambient units is $iJn$. The selected spacetime is not itself the fixed set of $\rho_W$. Conjugation reverses $u$. The complex line still identifies $n$ and $-n$ at equal $u$. The projective gravity response and the interacting source terms require the P1 field equations.

### Can the same records choose the quarter-turn?

For each orientation of a real four-frame choose a quaternionic triple of skew matrices $J_k$ obeying $J_kJ_l+J_lJ_k=-2\delta_{kl}I$. All orthogonal quarter-turns in that component are $J=\sum c_kJ_k$ with $|c|=1$. For example one triple is $L_{01}+L_{23},L_{02}+L_{31},L_{03}+L_{12}$. Reverse the second sign in each for the other component. The two spheres of choices give two orientation sectors. Over each $W$ this is two more continuous parameters. The resulting space of pairs $(W,J)$ has dimension eight per component, independently of the P1 coordinate count.

Let $n_a=x_a/|x_a|$, and compute the three components $v_{ak}=y_a\cdot J_k n_a$. They describe exactly the tangent displacement in an orthonormal triad. The squared error after projecting each $y_a$ onto its clock line is

$$
E(c)=\sum_a w_a|y_a|^2-c^T T c,\qquad
T=\sum_a w_a v_a v_a^T .
$$

Choose a top eigenvector of $T$, then compare the two sectors. A repeated top eigenvalue leaves an unresolved choice. A unique axis still leaves a sign for the time orientation. This is a second selection criterion, applied after the background fit.

In quaternion variables the two triples read the imaginary coordinates of $y_a\bar n_a$ and $\bar n_a y_a$ up to the orientation convention. These are precisely the two kinds of lane axes in [Entry 767](Celestial-767.html#lanes). A common clock means one set of axes is collinear, allowing opposite directions. The other set can remain dispersed. A first moment can vanish by balance while the axis is fixed by a second moment.

### Two controls on the “time as exhaust” idea

For the two-plane example either $J=L_{01}\pm L_{23}$ captures all the imaginary displacements. Each $z_a$ lies on the selected unit-radius leaf with its own signed $u_a$. The balance law implies $\sum_a w_a\sinh(2u_a)=0$. In this special regime the signed clock readings really do carry the full residual magnitudes, given positions and the chosen $J$.

There are also configurations where every single clock choice loses information. Let $D$ be the symmetric adjacency matrix of edges $01$ and $12$, with vertex 3 isolated. Set $w_j=1-\deg(j)/9$ and $z_j=(e_j+i D e_j/3)/\sqrt{w_j}$. Symmetry of $D$ gives the balance law at the computational real form. The records span, so it is the optimum. The displacements at $0$ and $2$ both point along $e_1$. An orthogonal $J$ cannot send two orthogonal vectors to the same line. The two sectors both give eigenvalues $(3,1,0)/9$. The total imaginary weight is $4/9$ and the best single clock loses $1/9$.

The apparent emergence of time here has a definite scope. A signed time coordinate can store an aligned displacement. The other two tangent components generally need other readings. Selecting a one-clock Lorentzian leaf remains an input to the model.


## 7. What can be reconstructed by hopping?

Use the actual clock of §6. At $u=0$ write a common ambient input $v=q+i p$ in real components of the selected frame. The ordinary reading is

$$
\mathcal R_{W,n,J}v=\left(p\cdot Jn,\ q-(q\cdot n)n\right).
$$

This gives four real numbers. On the six-dimensional tangent of the unit quadric at $n$, both $p$ and $q$ are perpendicular to $n$. What is hidden there is exactly the pair of imaginary directions transverse to $Jn$. Three independently selectable clock axes at the same node could recover that tangent. They would still miss the two normal components of an unrestricted ambient input.

### Same two anchors, two different answers

Take the first reading in the frame of $z_0$ and the second in the frame of $z_1$. Write $a$ for the difference of the two $s$ values and $b'$ for the difference in $r$. Use $J=L_{01}+L_{23}$ in each adapted frame. Then

$$
\mathcal R_0=(p_1,q_1,q_2,q_3),\qquad
\mathcal R_1=(-p'_0,q'_0,q'_2,q'_3),
$$

where $q'+i p'=U(-a,-b')(q+i p)$. With $c_d=\cosh d$ and $s_d=\sinh d$,

$$
\begin{aligned}
-p'_0&=-c_a p_0-s_a q_1,&
q'_0&=c_a q_0-s_a p_1,\\
q'_2&=c_{b'} q_2-s_{b'}p_3,&
q'_3&=c_{b'} q_3+s_{b'}p_2.
\end{aligned}
$$

The first two equations determine $p_0,q_0$. The last two reveal $p_2,p_3$ precisely when the transverse background changed. The stacked real matrix obeys

$$
\boxed{|\det \mathcal R_{\mathrm{stack}}|=\cosh^2 a\,\sinh^2 b'.}
$$

| Surroundings at the two localizations | Rank | Hidden part |
|---|---:|---|
| Same transverse fit, $b'=0$ | 6 | $p_2,p_3$ |
| Shifted transverse fit, $b'\ne0$ | 8 | None of this calibrated vector |
| Tiny transverse change | 8 | Noise is amplified like $1/|\sinh b'|$ |

At $a=0.9$, $b'=0.6$ the absolute determinant is $0.8324365$. An arbitrarily large mismatch in the first plane alone leaves rank six. This is why the **other centrades** attached to the localized body matter to the meaning of scrubbing.

The input must be the same vector in known relative frames with signed amplitudes retained. These are component readings, a stronger data set than the projected sky of Entry 767. A change of regime may instead change the history. One test is to infer $v$ from two complete readings and predict a third without fitting it. Failure could also reflect a calibration or transport error. This is neither simultaneous access to mutually exclusive quantum records nor reconstruction of an entire universe from two observations.

## 8. How this connects to the interacting eight dimensions

A local branch supplies a frame, a clock and a complementary space. The held dynamics proposed in [Entry 767](Celestial-767.html#hold) gives, in an adapted chart,

$$
H_{\mu}=H_g+\mu H_b,\qquad
\dot z^A=0,\quad\dot p_A=-\partial_A H_g\quad(\mu=0).
$$

The final two equations refer to the fixed opposite coordinates of that chart. A different selection may change which variables are held. In the complex model one can calculate the background and its directional stiffness. Identifying a particular susceptibility with $\mu$, specifying transport between P1 points, and proving that the chosen planes integrate to compatible gravitational solutions remain separate tasks.

### A useful distinction between two freedoms

In one calibrated split frame write a unit real null direction as $(p,q)\in S^3\times S^3$, so $G=-|p|^2+|q|^2$. The complex model has an additional invariant. In the convention $v=q+i p$,

$$
B(v,v)=|q|^2-|p|^2+2i p\cdot q .
$$

A complex orthogonal move preserves this expression, and positive renormalization preserves the zero or sign of its imaginary part. A transformation preserving only $G$ need not. A mode change is also different from physically moving the ray.

For a separate local experiment let the allowed generators in the two definite blocks be $T_i=(L(n_i),L(m_i))$, where $L(n)$ rotates the reference coordinate into the unit triad direction $n$. Assume both lists span three dimensions, either sign of each small step is available, and the frames can be compared. If the two Gram matrices coincide, one fixed orthogonal alignment carries every $n_i$ to $m_i$. These controls generate a single aligned $SO(4)$ and preserve an aligned dot product.

If even one mutual angle differs, use

$$
[[L(n_i),L(n_j)],L(n_i)]=L(n_j)-(n_i\cdot n_j)L(n_i).
$$

Subtracting the corresponding generators isolates one block. Further brackets with the spanning list generate the entire block, then the other one. The Lie algebra grows from dimension six to twelve. Independent $SO(4)$ rotations are transitive on the pair of unit spheres. This stronger control model in general changes the complex comparison. **It cannot be assumed to follow from complex-linear hopping.** To use it physically one must say how the complex structure or the dynamical identification changes.

As a calibration control, in these adapted blocks an ordinary reading keeps $p_0$ and $\mathbf q$. After tilts $\theta_i$ its clock reads $p_0\cos\theta_i+(n_i\cdot\mathbf p)\sin\theta_i$ and the spatial component on $m_i$ reads $(m_i\cdot\mathbf q)\cos\theta_i-q_0\sin\theta_i$. A baseline and three independent directions recover the common vector when the sines are nonzero. This is the four-reference experiment in the companion script. The two-reference result of §7 uses different complex changes of background.

### Which step is still missing?

The immediate physical test is to specify, independently of the outcome, which associations relax when one body is localized. The transverse fit then predicts a missing direction, an amplification of measurement error or an additional recoverable component. The [companion study](Records-and-Masses.html) tests how a distribution over associations can survive sharp selection and affect the lepton comparison.

A curved theory must also compare frames along paths. A pointwise Lorentzian four-plane can fail to be tangent to any four-dimensional submanifold. Even in flat coordinates a candidate clock $\cos\theta(x_2)\partial_t+\sin\theta(x_2)\partial_{z_1}$ has bracket with $\partial_{x_2}$ outside the selected plane if $\theta'\ne0$ and the transverse combination is excluded. The round map of §6 is an actual embedding locally. General tilts still need this integrability test, the gravitational and matter equations, a scale $\ell$ and a dynamical rule for conditioning. No threshold at a Kerr ergosphere has been inferred from the background fit.

### Source trail and checks

* The supplied research brief, Entries 379, 420, 478–479, 520–521, 609, 613, 621, 625, 635, 642, 648, 661, 678, 703, 705–709 and 728. In particular 642 makes localization precede tilt, 706 distinguishes individual and joint flattening, 707–708 propose the even and odd roles, 709 asks for the space of realizations, and 728 asks how one body could expose only a part of it.
* The v45.6 field guide, XVII.9, XXVI.6, XXVIII.5, XXXV.22, .40, .94–95, XXXVI.4–5, .8, .25 and XLII.5, .33. The distinction between a real structure, a selection and an exchange is retained. The new construction concerns the positive real forms of the complex sphere. The Lorentzian real sections of complex null directions discussed in XXXVI.4 answer a different question.
* For the spin-group identification see [Math 261 lecture notes, p. 28](https://web.ma.utexas.edu/users/vandyke/notes/261_notes/ALL.pdf#page=28). For polar decomposition see [Theorem 4.2.5](https://backend.orbit.dtu.dk/ws/portalfiles/portal/266352242/PhD_Thesis.pdf#page=83). The graph, objective, switches and reading tests are developed above.
* Run [complex_modes.py](checks/complex_modes.py) and [records_masses.py](checks/records_masses.py) with Python, NumPy and SciPy. The first checks the hyperbolic formula, optimality, covariance, clock fit and 160 two-reading experiments. The second checks the two-block controls and 120 four-reference reconstructions, then the association and mass calculations. They use no external data files.

