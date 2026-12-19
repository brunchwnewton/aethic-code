# Projective Gravity — the cubic foundation (new series, v0.6)

*Ajax Benander's program. This new foundational document, begun 19 December 2026, starts from the cubic structure of PG's matrix space. It also gathers the two working notes of 18–19 December, "Several spotlights, one metric" and "The wider action, a Machian background, and the scale of the leaf", together with calculation rounds r499–r504. The v46.2 archive remains the record of everything earlier; this document is meant to be merged with it later.*

**Status tags.**
- **[exact]**: an identity, checked to rounding.
- **[numerical]**: a reproduced numerical control.
- **[literature]**: a known result from the literature.
- **[proposal]**: a suggested construction or reading, not derived.
- **[open]**: not yet settled.

**The calculations.**
- Every number here is printed by one of the scripts in `calcs_r499/` to `calcs_r504/`.
- Each script uses NumPy and SciPy only and prints byte-identical output under the SkylakeX, Haswell, Zen and Prescott BLAS kernels and the default.
- r504 passes 33 of 33 checks. Script SHA-256 prefix 5113c5c96312ef79, output ef3505babd2e6024.
- r505 passes 5 of 5 checks. Script SHA-256 prefix 2059cfc3806dbce3, output 50498c7c40383632.
- v0.2 adds §8b (r505): spinors inside each spotlight's block, Koide's two numbers as PG's two invariants, a hidden quartic, and the Einstein–Hilbert term as torsion.
- r506 passes 8 of 8 checks. Script SHA-256 prefix 8792e942cc6443e4, output 54016bb5b93c1cb5.
- v0.3 adds §8c (r506): cubic twistors, the Klein correspondence lifted to 3×3, and the Weyl structure of a spotlight's block.
- r507 passes 6 of 6 checks. Script SHA-256 prefix 1b7e15bad115b7f8, output 09913331db760bd7.
- v0.4 adds §8d (r507, with the archive's Parts XXII–XXIII): handedness, charge, Majorana and Dirac masses, and anomalies.
- r508 passes 5 of 5 checks. Script SHA-256 prefix 43e4a3a48379d633, output 95898b49271f9dc9.
- v0.5 adds:
  - §0b: the programme's context, gathered from the discussion of 19 December (the 2×2 → 3×3 ladder, the nesting, why 3 is the cap, the literature, Koide and the conveyor, what the 3×3 forced);
  - §8e (r508): the same $i$ — the archive's doubled leaf read off a spotlight's block, the spinor's ortho partner, and the lanes as the two chiralities.
- r509 passes 14 of 14 checks. Script SHA-256 prefix a54bf85bed3da1f3, output c92a74dad2638412.
- r510 passes 10 of 10 checks. Script SHA-256 prefix d4c83905b53137e9, output 97e0fa315ec39096.
- r511 passes 12 of 12 checks. Script SHA-256 prefix 3872cebacdea681f, output 3ba6d2eae6134164.
- r512 passes 8 of 8 checks. Script SHA-256 prefix 354059adb6169635, output 663b3e14ce100e62.
- v0.6 adds:
  - §8f (r509): the Einstein–Hilbert term as the lanes' torsion, and Law I(a–c) read off the lanes;
  - §8g (r510): the lanes as chiralities — Bloch spheres, the Berry phase as lane torsion, the lanes' Dirac operators;
  - §8h (r511, Entries 838–839): total celestial space from the gnomonic extraction, chiral layering, the galaxy plane against P1, the falloff, galaxies indexed by the two chiral rotations;
  - §8i (r512, Entry 840): a naive quantum field in the full space, for clues only;
  - a correction: stray copies of contents lines, which the v0.2–v0.5 patches had inserted under the headings of §§8–8d, are removed.

---

## Contents

0b. Why 3×3: the ladder, the nesting, the cap, and the context

**Part A — The cubic structure (r504)**
1. One object: the Jordan algebra $J=\mathbb R I\oplus L$
2. The symmetry ladder, and the group with rotations and reflections
3. The counterpart of the conformal class, and built-in anti-flattenability
4. The flavor cycle, and what it does to spacetime
5. Spotlights, Minkowski blocks and a moduli space of ordinary spacetimes
6. The rotradic adjustment before closing, and hopscotch holonomy
7. The ortho tilt, and centrades as scaffolding
8. Connections: the lanes, the dark normal, and galaxies as reductions of one object
8b. What else the 3×3 structure carries (r505)
8c. Cubic twistors and the Weyl structure (r506)
8d. Handedness, charge and anomalies (r507)
8e. The same i: the doubled leaf, the spinor's partner, and the lanes as chiralities (r508)
8f. The Einstein–Hilbert term as the lanes' torsion, and Law I(a–c) (r509)
8g. The lanes as chiralities: Bloch spheres, the Berry phase and the lanes' Dirac operators (r510)
8h. Total celestial space, the galaxy plane, the falloff, and galaxies indexed by the lanes (r511)
8i. A naive quantum field in the full space (r512)

**Part B — Several spotlights, one metric (r499–r501)**
9. Selection by several centrades
10. How general relativity puts several bodies into one metric, and why it is PG's algebra
11. What the quotient to the gravity base must become, and the hopscotch constraints

**Part C — The wider action and the Machian background (r502–r503)**
12. The wider action
13. The Entry 811 chapters, reproduced
14. The Machian background (Entries 815, 819)
15. ℓ and G (Entry 816), and a static leaf without tuning (Entry 817)

**Part D — Status and next steps**
16. Status table
17. Open problems and next steps

References

---

## 0. The short version

- **PG's two invariants are one cubic.**
  - Add the identity to $L$. The result is $J$, the nine-dimensional Jordan algebra of $J$-Hermitian $3\times3$ matrices.
  - Its cubic norm is the characteristic polynomial: $N(tI+X)=t^3-Q(X)\,t+D(X)$.
- **The star product is the Jordan product.**
  - $X\star Y$ is the traceless Jordan product.
  - $X\star X$ is the traceless adjugate. It is half the gradient of $D$.
  - It is also the spatial part of the special conformal generator along $I$.
- **The symmetry ladder.**
  - Rotations $\mathfrak{su}(2,1)$ (8).
  - Adding the star "boosts" gives $\mathfrak{sl}(3,\mathbb C)$ (16), which preserves $N$ exactly.
  - Adding the scale gives the structure algebra (17).
  - Adding translations and special conformal maps gives $\mathfrak{su}(3,3)$ (35).
  - $SU(3,3)$ is the cubic counterpart of the conformal group, and the cubic class $[N]$ is the counterpart of the conformal class.
- **The cubic class is rigid where a conformal class is not.**
  - In general it has no torsion-free compatible connection: 152 torsion components on $L$ and 180 on $J$ survive every choice.
  - On $J$ that torsion is the whole obstruction: torsion-free means locally flat.
  - Metrics and conformal classes have no first-order invariant at all; that is the equivalence principle.
  - So anti-flattenability is built in. It is triggered by anisotropic strains with gradients, and by nothing isotropic.
- **The flavor cycle.**
  - $X\star X$ doubles the flavor angle ($\theta\to-2\theta$). It is the eigenvalue cycle on exactly six patterns, those with $\cos3\theta=-\tfrac12$.
  - The plain eigenvalue cycle keeps four of $L$'s directions and turns the other four by exactly a quarter turn out of the real spacetime.
  - The version that keeps spacetime real is a cubic Lorentz map, a signed cycle that moves the unit.
- **One spotlight against several.**
  - One spotlight foliates $J$ into Minkowski blocks over $\mathbb R\times$(the Ernst target).
  - Two distinct spotlights do not: the best-fitting block surface misses by the Frobenius tensor, an imperfect minimum.
- **Hopscotch.**
  - Loops of boosts come back rotated at second order and with a changed metric at third order.
  - The boosts toward three spotlights generate the whole structure algebra, so every structure map, the conveyor included, is the holonomy of some loop.
- **The ortho tilt.**
  - The archive's ordinary–ortho pairing is the 90° tilt, and its half turn is Law I(a)'s partner map.
  - At a centrade fixed by a quarter-turn tilt, both the Nijenhuis tensor and the Weyl tensor vanish, and the Ricci part is left free. Centrades pin the conformal structure where they sit.
- **What else the 3×3 carries (r505).**
  - Each spotlight's block comes with its spinors, and a spinor's square is a null vector.
  - Koide's 2/3 and its phase are PG's quadratic and cubic invariants.
  - A quartic on 20 dimensions has exactly SU(3,3) as its symmetry.
  - The cubic class's only invariants are torsions, which makes a torsion form of the Einstein–Hilbert term the natural candidate action.
- **Twistors and the Weyl equation (r506).**
  - Penrose's coincidence $SU(2,2)\cong Spin(4,2)$ is the 2×2 case of "the conformal group of $n\times n$ Hermitian matrices is $SU(n,n)$". The twistor side survives to 3×3; the orthogonal side does not.
  - A null twistor of the 3×3 world is a whole Minkowski spacetime, where in 4D it is a light ray.
  - Around a spotlight, the cubic norm's spinor–vector–spinor term has the form of the Weyl kinetic term. Its field equation forces masslessness and makes the spinor square to its own momentum.
- **Handedness, charge and anomalies (r507).**
  - On PG's real slice a spotlight's spinor obeys the Majorana condition: its right-handed half is the conjugate of its left-handed half. An independent second chirality exists only off the slice.
  - The spotlight's own phase charges only the spinor, axially, and it is anomalous if gauged. A vector phase would be anomaly-free but drags spaciousness off the real slice.
- **The same i (r508).**
  - The archive's doubled leaf is a spotlight's block, complexified: the signature (4,4) with both rows Lorentzian, the Norden pairing (multiplication by $i$), the tilt and Law I(a)'s partner all come out.
  - The same $i$ puts the spinor's independent right-handed partner in the ortho.
  - The block's Euclidean real form is the round leaf $S^3$, where the two chiralities' $SU(2)$s act independently as the two lanes. Its Lorentzian real form, the rendered spacetime, ties them.
- **The Einstein–Hilbert term is the lanes' torsion, and it carries Law I (r509).**
  - On every group-shaped leaf each lane's teleparallel torsion scalar is exactly $-R$, with no boundary term. That includes the complexified cubic leaf with the cubic class's own metric $-D^2\log N$.
  - Law I(a): of all rotations of the leaf, only the identity and the antipode keep both lanes' frames — exactly $\mathbb CZ\cap\mathcal Q=\{Z,-Z\}$. On the rendered block the partner is PT, reached only through the ortho; on spinors one lane gives $\gamma^5$, Jost's strong reflection.
  - Law I(b): the torsion action descends to $RP^3$ with the factor ½. The doubled leaf's torsion scalar is four times the selected row's, the mixed three quarters locked by the Norden pairing and unlocked by freezing.
  - Law I(c): the exchange is multiplication by $i$, central, with $E^2=A$; it keeps the Einstein tensor and flips the action.
- **The lanes as chiralities give the Berry phase (r510).**
  - Each chirality's Berry connection is its lane's coframe, and its Berry curvature its lane's torsion; spin precession is their Euler–Lagrange flow.
  - The archive's relative phase $\Phi=2p_2t$ is the chiralities' relative Berry phase.
  - Each lane's Dirac operator is the Levi-Civita one shifted by its axial torsion, $\pm3/2$.
- **Total celestial space is the leaf's null twistors, and layering should be chiral (r511).**
  - The gnomonic map is the block's traceless part over its half trace. A ray's labels are $u=e-m$, $v=e+m$ in its gnomonic Plücker coordinates; with time, they are the Bloch vectors of the null twistor's two halves.
  - Layering by one chiral label is $SO(4)$-covariant, the other chirality re-indexing within layers.
  - P1 meets the block in $\{A,M\}$, its complement in $\{b,N\}$, the tangent plane of the waist where leaf and rendering share real points.
  - A galaxy's rotation is a pair of chiral generators whose imbalance drifts the disk along its normal. The exponential falloff has two exact mechanisms.
- **A naive quantum field (r512), for clues only.**
  - Modes on the leaf carry one quantum number per lane.
  - The doubled leaf is the arena of analytic continuation: positive energy is holomorphy into the ortho.
  - Hawking's identification is an ortho translation along the horizon generator, and the leaf is anomaly-free.
  - The vacuum stress does not descend with Law I(b)'s factor ½.
- **Parts B and C** carry forward the notes of 18–19 December:
  - several spotlights select one plane;
  - stationary Einstein–Maxwell theory is a harmonic map into PG's own SU(2,1) orbit;
  - the wider action;
  - the Machian selection;
  - ℓ and G;
  - the static leaf;
  - the galaxy-local background.

## 0b. Why 3×3: the ladder, the nesting, the cap, and the context

*Gathered from the discussion of 19 December (Entries 830–833 and the replies to them). Tags as elsewhere; the literature here was checked against its sources on that day.*

**[exact] The 2×2 → 3×3 ladder adds exactly one new invariant.**
- Special relativity on the 2×2 Hermitian matrices: time is the trace, and space is the three traceless directions. $\tfrac12\operatorname{tr}X^2$ is the Euclidean length. On a traceless 2×2 matrix the determinant is $-\tfrac12\operatorname{tr}X^2$, so it says nothing new.
- PG on the $J$-Hermitian 3×3 matrices: time is again the trace, and space is the eight traceless directions, $L$, with $\tfrac12\operatorname{tr}X^2=B$.
- But on a traceless 3×3 matrix the determinant is a cubic, $D$, that $\operatorname{tr}X^2$ does not fix.
- $D$ is the first genuinely new invariant the ladder produces, and everything in Part A grows from it.

**[exact] The 2×2 picture is nested, not replaced.**
- Each spotlight's Peirce block is a 2×2 Minkowski space inside the 3×3 object, with its own $SO(4,2)$.
- The ordinary conformal groups of just two spotlights generate all of $SU(3,3)$ (§2).
- So special relativity is one slice, and the 3×3 object is the smallest thing all the slices fit into.
- In the twistor language of §8c, ordinary spacetimes are the light rays of the 3×3 world.

**[exact] The metric is itself extracted.**
- The metrics a cubic class carries are the Hessians of $\log N$ at a chosen unit (§3).
- So the chain runs: cubic norm → unit (the rotradic adjustment) → metric → quotient → Einstein–Hilbert.
- The Einstein–Hilbert term thus lives on a quotient of an extraction from a 3×3 object, and §8f shows it is exactly a torsion term upstairs wherever the leaf is a group, the cube's complexified leaf included.

**[literature] Why 3 may be the cap.**
- Hermitian matrices over the octonions form a Jordan algebra only up to 3×3. The 3×3 octonionic algebra is the exceptional outlier of the Jordan–von Neumann–Wigner classification.
- Several programmes tie that 3 to the three generations:
  - Dubois-Violette, and Dubois-Violette and Todorov, read the exceptional algebra as the internal space of a generation's fermions, with triality giving three generations;
  - Boyle relates three generations to $SO(8)$ triality;
  - Baez, Bokor and Boyle (July 2026) relate the bi-Cayley Jordan triple to the Standard Model.
- One recent review notes that even complexified, the 27-dimensional algebra cannot by itself hold three complete generations (45 or 48 states).
- **How PG differs.**
  - It uses the complex rung, with an indefinite $J$, which is what makes its group Kinnersley's $SU(2,1)$ and ties it to stationary GR.
  - It reads the 3×3 object as the full space, with spacetime a block inside it, not as an internal space attached to each point of Minkowski space.
- **[open]** A careful comparison with this literature.

**[literature + exact] Koide and the conveyor.**
- The charged-lepton trigonometric form is Brannen's, with phase 2/9 radians.
- A circulant matrix is a polynomial in the cyclic shift, so the conveyor is the symmetry behind that form.
- §8b shows Koide's 2/3 and its phase are PG's quadratic and cubic invariants. §4 shows the real version of the conveyor is the signed cubic Lorentz map.
- **Caution.** $X\star X$'s 3-cycles sit at multiples of $2\pi/9$. That is not Koide's $2/9$ radians: both come from tripling an angle, and the resemblance is not to be leaned on.

**[reading] What the 3×3 structure forced, unasked.** None of the following was put in:
- the first-order rigidity of the cubic class (§3);
- the six flavor patterns on which $X\star X$ is the cycle (§4);
- the nine-component cubic conformal factor (§3);
- spinors squaring to light rays (§8b);
- a quartic with exactly $SU(3,3)$ symmetry (§8b);
- the real slice as the Majorana condition (§8d);
- the two lanes as the two chiralities' $SU(2)$s (§8e).

So far the leaf, the ortho space and the flavor extraction have discharged into one structure; the dynamics (the closing, the action) have not yet been derived from it.

---

# Part A — The cubic structure (r504)

## 1. One object

**[definition]** $J$ is the set of $3\times3$ complex matrices with $X=JX^\dagger J$. It is a nine-dimensional real vector space. With the Jordan product $X\circ Y=\tfrac12(XY+YX)$ it is a Jordan algebra: the isotope of the Hermitian $3\times3$ matrices by PG's antidiagonal $J$. Its traceless part is PG's $L$.

**[exact] The cubic norm.**
$$N(tI+X)=\det(tI+X)=t^3-Q(X)\,t+D(X),\qquad Q=B(X,X)=\tfrac12\operatorname{tr}X^2,\quad D=\det X .$$
- $B$ and $D$ are the trace and determinant parts of one cubic.
- The trace form $\operatorname{tr}(xy)$ on $J$ has signature (5,4). On $L$ it is $2B$.

**[exact] The star product is the traceless Jordan product.**
- $X\star Y=\tfrac12(XY+YX)-\tfrac23B(X,Y)\,I$.
- $B(X\star Y,Z)=\tfrac32C(X,Y,Z)$, the polarization of $D$.
- $X\star X$ is half the $B$-gradient of $D$.

**[exact] The star square.**
- $X\star X$ is the traceless part of $\operatorname{adj}X=X^\sharp$, the Jordan "sharp".
- $X\star(X\star X)=\tfrac Q3X$ and $(X\star X)\star(X\star X)=DX-\tfrac Q3\,X\star X$.
- $Q(X\star X)=Q^2/3$ and $D(X\star X)=D^2-\tfrac2{27}Q^3$.
- So $\operatorname{span}\{X,X\star X\}$ closes under the product. It is the Cartan plane of $X$.

**[exact] Idempotents.**
- $X\star X=X/3$ exactly when $X=P-I/3$ with $P$ the projector onto a non-null line.
- The $J$-positive lines give the Ernst orbit, and $-A/3$ is one of them. The $J$-negative lines give the CH² orbit.
- Rank-two projectors give $X\star X=-X/3$, and $A\star A=-A$.

**[exact] The star flow is the gradient flow of $D$.**
- Along $dX/ds=X\star X$: $Q'=3D$ and $D'=\tfrac23Q^2$.
- The flow conserves the discriminant $4Q^3-27D^2$ and keeps every eigenline.
- From six patterns spread around the flavor circle it runs into a wall where two eigenvalues meet, always with $D>0$: the (2,−1,−1) walls of the Ernst idempotents. The largest gap ratio at the end is 0.038.
- The conveyor permutes the three walls.

**[exact] Cubic light rays.**
- The rank-one elements form a five-dimensional cone. It is the singular set of the cubic cone $N=0$: the gradient, the adjugate, vanishes there, while rank two is a smooth point.
- Inside $L$ they are the square-zero records $ZZ^\dagger J$ with $Z$ $J$-null.

## 2. The symmetry ladder, and the group with rotations and reflections

**[exact] The ladder.** Minkowski space is the $2\times2$ Hermitian matrices, with $\det$ as its metric. PG's $J$ is the $3\times3$ analogue, and the two ladders run in parallel:

| | Minkowski (Herm(2), $\det$) | PG's $J$ (cubic $N$) |
|---|---|---|
| rotations: the derivations | $\mathfrak{so}(3)$ | $\mathfrak{su}(2,1)$, 8 |
| rotations + boosts, preserving the norm | $\mathfrak{so}(3,1)=\mathfrak{sl}(2,\mathbb C)$ | $\mathfrak{sl}(3,\mathbb C)$, 16, Killing signature (8,8) |
| + scale: the structure algebra | $\mathfrak{co}(3,1)$, 7 | $\mathfrak{str}=\mathfrak{sl}(3,\mathbb C)\oplus\mathbb R$, 17 |
| + translations and special conformal maps | $\mathfrak{so}(4,2)=\mathfrak{su}(2,2)$, 15 | $\mathfrak{su}(3,3)$, 35 = 9 + 17 + 9, Killing (18,17) |
| conformal compactification | $U(2)$ | $U(3)$ |
| null relation between points | $\det(x-y)=0$ | $N(X-Y)=0$ |

**The three kinds of generator.**
- The boosts are the Jordan multiplications $L_Y$. On $L$ they act as $Y\star(\cdot)$ plus a time part $\tfrac23B(Y,\cdot)$.
- Two boosts commute to a rotation: $[L_a,L_b]=\tfrac14\operatorname{ad}[a,b]$, a derivation.
- The 35 generators close under the bracket; the closure residual is below $10^{-6}$. The Killing signature (18,17) tells $\mathfrak{su}(3,3)$ apart from the other real forms of that dimension.

**[exact] The counterpart of the conformal class is the cubic null relation.** Hua's identity reads
$$N(X^{-1}-Y^{-1})=-\frac{N(X-Y)}{N(X)N(Y)} .$$
So the inversion preserves $N(X-Y)=0$, as do the translations and the structure group. This is exactly as $SU(2,2)$ preserves $\det(x-y)=0$ between events.

**[exact] $X\star X$ inside the group.**
- The special conformal field along $I$ is $x\mapsto x^2$.
- On $L$ its traceless part is exactly $X\star X$, and its time part is $\tfrac23Q$.
- Its flow is $X(I-sX)^{-1}$: inversion, then time translation, then inversion.

**[exact] The group with rotations and reflections.**
- **The rotation.** Time translation plus the special conformal map along $I$, $x\mapsto I+x^2$, generates a compact rotation:
  $$R_t(X)=(\cos t\,X+\sin t\,I)(\cos t\,I-\sin t\,X)^{-1},\qquad R_\pi=\mathrm{id}.$$
  Its spatial velocity on $L$ is $X\star X$, and its time part is $1+\tfrac23Q$.
- **Special elements of the rotation.**
  - The quarter turn $R_{\pi/2}$ is the inversion $X\mapsto -X^{-1}=-X^\sharp/N(X)$.
  - Projectively, the sharp map $[X]\mapsto[X^\sharp]$ is an involution, since $X^{\sharp\sharp}=N(X)X$.
  - $R_{\pi/3}$ has order three. It cycles the eigenvalues of the pattern $(0,\sqrt3,-\sqrt3)$, where the eigenvalue angles $\arctan\lambda$ are spaced by $\pi/3$.
- **The reflections.**
  - The parity $P:X\mapsto -X$, in the structure group with $N\mapsto -N$, reverses the rotation: $PR_tP=R_{-t}$. So $\langle R_t,P\rangle\cong O(2)$, and $\langle R_{\pi/3},P\rangle\cong D_3=S_3$.
  - Complex conjugation $\sigma$ (time reversal in the Ernst dictionary) commutes with all of these. It is the outer, antilinear reflection.

**[exact] Ordinary conformal geometry sits inside.**
- The Peirce-zero space of the Ernst idempotent $c=P_{e_2}$ is a four-dimensional Jordan algebra with norm $|\alpha|^2-df$ of signature (3,1): a Minkowski space inside $J$.
- The cubic conformal fields tangent to it restrict to a 15-dimensional algebra with Killing signature (8,7), which is $\mathfrak{so}(4,2)$.
- Generated by its own translations and special conformal maps, it has 15 dimensions.
- **Two different spotlights' algebras together generate all 35 of $\mathfrak{su}(3,3)$.** The cubic conformal group is what ordinary conformal transformations generate when seen from more than one spotlight.

**[exact] Cubic and quadratic together.**
- The conformal algebra $\mathfrak{so}(6,5)$ of the trace form (55) shares only 18 dimensions with $\mathfrak{su}(3,3)$: the translations, $\mathfrak{su}(2,1)$ and the scale.
- Their two special conformal fields along $I$ bracket to a cubic field. Further brackets with the quadratic field have degree 4 and 5, computed as exact polynomial brackets.
- Together they generate fields of every degree, so no finite-dimensional group.

**So, the group generated by this and conformal transformations:**
- with the conformal transformations of spotlight blocks, exactly $SU(3,3)$;
- with a conformal group of a quadratic form on the whole space, nothing finite.

## 3. The counterpart of the conformal class, and built-in anti-flattenability

**[exact] The cubic class.**
- It is $[N]$ on $J$: the field of cubic cones, up to scale. On $L$ it is $[D]$.
- Its linear symmetries are $\mathfrak{str}$ (17) on $J$ and $\mathbb R\oplus\mathfrak{su}(2,1)$ (9) on $L$. Compare $\mathfrak{co}(4,4)$ (29) for the conformal class $[B]$.
- Since $D\mapsto\mu^3D$ while $B\mapsto\mu^2B$, $[D]$ determines $[B]$.

**[exact] The metrics a cubic class carries: a nine-component conformal factor.**
- For each base point $u$ with $N(u)\neq0$, the cubic class carries the metric
  $$h_u=-D^2\log N(u),\qquad h_u(x,y)=\operatorname{tr}(u^{-1}x\,u^{-1}y).$$
  At $u=I$ it is the trace form, which is $2B$ on $L$.
- Every element $g$ of the structure group carries $h_u$ to $h_{gu}$.
- An adjustment acts on $h_I$ only through the image of the unit $g(I)$: the map $\mathfrak{str}\to J$ is onto, with kernel exactly $\mathfrak{su}(2,1)$.
- So two metrics compatible with one cubic class differ by a unit, which is nine functions: the scale plus eight boost parameters. That is the **cubic conformal factor**. A conformal class has one.

**[exact] Rigidity counted.** For a $G$-structure, the first prolongation $\mathfrak g^{(1)}$ counts the compatible connections that share the same torsion. The intrinsic torsion is the part of the torsion that no choice of compatible connection can remove.

| structure | linear symmetries | first prolongation | intrinsic torsion | second order (Spencer $H^2$, homogeneity 2; 3) |
|---|---|---|---|---|
| metric, $O(4,4)$ on $L$ | 28 | 0 | **0** | — |
| conformal class $[B]$, $CO(4,4)$ on $L$ | 29 | 8 | **0** | **300** (the 8-dim Weyl tensor); 0 |
| cubic class $[D]$ on $L$ | 9 | 0 | **152** of 224 | — |
| the cubic form $D$ itself | 8 | 0 | 160 | — |
| cubic class $[N]$ on $J$ | 17 | 9 (the special conformal maps) | **180** of 324 | **0**; 0 |

**Reading.**
- A metric or a conformal class always has a torsion-free compatible connection, Levi-Civita or Weyl, so normal coordinates exist. The equivalence principle is exactly this absence of a first-order invariant.
- A cubic class in general does not: 152 or 180 torsion components survive every compatible connection.
- On $J$ that torsion is the whole obstruction. Spencer cohomology vanishes in homogeneities 2 and 3, so there is no curvature-type invariant, and torsion-free means locally flat. This is what the theory of parabolic geometries predicts for this grading; here it is checked directly. A conformal class is the opposite case: no torsion, and all of its obstruction is Weyl curvature.

**[exact] What triggers it.**
- Deform a frame field by $\exp(s(x)H)$. It then acquires the intrinsic torsion of $ds\otimes H$.
- Rank of that map, from the gradient to the intrinsic torsion, for the cubic class $[D]$:

  | $H$ | rank |
  |---|---|
  | scale | 0 |
  | $\mathfrak{su}(2,1)$ rotation | 0 |
  | star multiplication | 8 |
  | the $B$-antisymmetric 20-part | 8 |
  | the $B$-symmetric 27-part | 8 |
  | the spotlight's own boost $X\mapsto X_0\star X$ | 8 |

- For the conformal class every rank is 0. The same deformation is first-order invisible to $[B]$ and visible to $[D]$.
- On $J$, the Jordan boosts lie in $\mathfrak{str}$ and give rank 0; a generic strain gives rank 9.
- So isotropic deformations and rotations never produce torsion, while every anisotropic strain with any gradient does.

**[numerical] Two centrades.**
- Setup: two centrades a distance 2 apart, with Gaussian weights of width 1. Each deforms the structure by its spotlight's own boost, with strength 0.4; the second spotlight is an $SU(2,1)$ image of the first.
- Measure: the least torsion any compatible connection can reach (the *imperfect minimum*, in an auxiliary Euclidean norm).

  | position on the segment | 0 | ¼ | ½ | ¾ | 1 |
  |---|---|---|---|---|---|
  | least torsion | 0.013 | 0.0317 | 0.05 | 0.0273 | 0.0043 |

- The least value on a grid over $[-\tfrac12,\tfrac32]$ is 0.0043. Nowhere on the segment is the structure flat to first order, not even at the centrades themselves.
- Controls:
  - One anisotropic centrade alone is flat to first order only at its own center.
  - The same strain at both ends gives zero only at the midpoint.
  - Scale-and-rotation strains give zero everywhere, and so does the conformal class.

**[proposal] The design reading.**
- If the full space's fundamental structure is the cubic class, anti-flattenability is automatic and first-order.
- The ordinary metric read after closing is still first-order flattenable, as every metric is. So GR's equivalence principle survives for the metric.
- The full space keeps a residual, the imperfect minimum, wherever anisotropic matter varies.

## 4. The flavor cycle, and what it does to spacetime

**[exact] The flavor plane.**
- $A$ and $M$ commute. In the frame $U_3$ they are diagonal, on the eigenlines $e_1+e_3$, $e_2$ and $e_1-e_3$, with $J$-norms $+,+,-$.
- With $\zeta=\lambda_1+\omega\lambda_2+\omega^2\lambda_3=re^{i\theta}$, the star square acts as
  $$\lambda_i\mapsto\lambda_i^2-\overline{\lambda^2},\qquad \zeta\mapsto\bar\zeta^2/3:\quad \theta\to-2\theta,\ r\to r^2/3 ,$$
  where $\overline{\lambda^2}$ is the mean of the squared eigenvalues.
- It commutes with the conveyor (the eigenvalue cycle) and with conjugation.
- It fixes the walls $\theta=0,2\pi/3,4\pi/3$ and has 3-cycles at multiples of $2\pi/9$.
- **It is the flavor cycle on exactly six patterns.**
  - These are $\theta=4\pi/9,10\pi/9,16\pi/9$ (the cycle) and $2\pi/9,8\pi/9,14\pi/9$ (its inverse).
  - Equivalently, $\cos3\theta=-\tfrac12$, which is $27D^2=Q^3$ with $D<0$.
  - There $X\star X=(r/3)$ times $X$ with its eigenvalues cyclically permuted.
  - Since $-2\theta=\theta\pm2\pi/3$ has no other solutions, these are the only patterns it cycles.

**[exact] What the plain eigenvalue cycle does to spacetime.** As a similarity $X\mapsto CXC^{-1}$ the cycle is linear, so nothing diverges. But it does not preserve PG's real form. The principal angles between $L$ and its image are 0, 0, 0, 0, 90°, 90°, 90°, 90°, and the same for its square.
- **Kept:** the flavor plane $A$, $M$, and the lines $V-U$ and $y-t$.
- **Turned a full quarter turn into $iL$, out of the real slice of $\mathfrak{sl}(3,\mathbb C)=L\oplus iL$:** $b$, $N$, $V+U$ and $y+t$.
- **Of the ordinary plane** P1 $=\{A,M,V,U\}$:
  - $A$, $M$ and the timelike $V-U$ stay real.
  - The spacelike $V+U$ leaves the real spacetime entirely.
  - The $V$ and $U$ coordinate lines each tilt by 45°.
- So no coordinate line warps smoothly or diverges. Instead, one spatial direction of the ordinary plane is carried wholly out of the real spacetime, and its real projection collapses to the origin. Whether $iL$ should be read as ortho is **[open]**: P1's ortho complement lies inside $L$.

**[exact] The version that keeps spacetime real is a cubic Lorentz map.** Let $g=U_3\,C\,U_3^T$, with $g^3=1$, $\det g=1$ and $g^\#=Jg^TJ$. The map $X\mapsto gXg^\#$:
- keeps $J$-Hermiticity and the cubic norm exactly;
- cycles the flavor idempotents with signs, $c_1\to c_2\to-c_3\to c_1$. On eigenvalue triples this is $(\lambda_1,\lambda_2,\lambda_3)\to(-\lambda_3,\lambda_1,-\lambda_2)$: the product is kept, the trace is not;
- moves the unit to $\operatorname{diag}(-1,1,-1)$, so it changes the trace form;
- is the exponential of a generator of $\mathfrak{sl}(3,\mathbb C)$ with a rotation part of norm 1.7101 and a boost part of norm 2.4184.

Part XXXV found that no conformal map of $b$ cycles the flavor lines. The cubic class can do it.

**[exact] Light rays under the cubic Lorentz group, and why the conveyor needs a boost.**
- In Minkowski space, a photon's momentum is a rank-one Hermitian matrix $\psi\psi^\dagger$. Its determinant is 0 (it is null), and its trace is twice its energy. $SL(2,\mathbb C)$ keeps it rank one. Rotations keep the trace; boosts change it, which is the Doppler shift.
- The cubic version is exact.
  - A cubic light ray is a rank-one element $vv^\dagger J$. Every cubic Lorentz map keeps it rank one.
  - Its trace is $v^\dagger Jv$, which in the Ernst dictionary is the Killing norm $F$.
  - Rotations ($SU(2,1)$) keep $F$; cubic boosts shift it.
- Because PG's $J$ is indefinite, a boost can carry $F$ through zero. A Euclidean $|\psi|^2$ cannot do that.
- The conveyor must carry the $J$-positive line $e_2$ to the $J$-negative line $e_1-e_3$. No rotation can, which is why its generator needs a boost part. Along its one-parameter path, $e_2$'s $F$ falls from +1 to −1 and vanishes at $t=0.5342$. There the ray is a square-zero, $J$-null record: in the Ernst dictionary, an ergosurface.
- By continuity, *every* path of cubic Lorentz maps from the identity to the conveyor crosses there. A flavor step carries one flavor's ray across $F=0$. **[the crossing is exact; its reading as an ergosurface uses the Ernst dictionary of §10]**

**[proposal] Reading.** In the complexified algebra the flavor cycle simply permutes eigenvalues. A real spacetime cannot follow it: either half of $L$ turns out of the real slice, or the unit and two signs move each step. The cycle rearranges what counts as time and which directions are real, rather than warping any one line.

## 5. Spotlights, Minkowski blocks and a moduli space of ordinary spacetimes

**[exact] One spotlight foliates $J$.**
- Let the spotlight at $x$ be the spectral idempotent $c(x)$ of $x$'s distinguished eigenvalue. Then the Peirce-zero blocks $J_0(c(x))$ are integrable, with Frobenius tensor below $10^{-6}$.
- The leaves are the affine Minkowski blocks $\lambda c+J_0(c)$.
- The map $x\mapsto(\lambda,c)$ has rank 5, with kernel exactly $J_0(c)$.
- So $J$ is foliated by ordinary four-dimensional blocks over $\mathbb R\times$ the Ernst target. The Ernst target is the space of $J$-positive idempotents, $SU(2,1)/S(U(1,1)\times U(1))$.
- This is a moduli space of ordinary blocks, each a Peirce reduction of the one object $J$.

**[numerical] Two distinct spotlights do not.**
- Let the spotlight at $x$ be the dominant idempotent of $w_1(x)c_1+w_2(x)c_2$.
- One centrade, or two that share a spotlight, give a constant block field (Frobenius tensor below $10^{-12}$).
- Two distinct spotlights give a Frobenius tensor of size 0.11, 0.107 and 0.0573 at points along the segment. So no ordinary four-surface is tangent to the blocks.
- The best-fitting surface, with an optimal second fundamental form, still misaligns at first order by exactly the Frobenius tensor: residual 0.05181, equal to half its square. That is the imperfect minimum.

## 6. The rotradic adjustment before closing, and hopscotch holonomy

**[proposal] The adjustment.** Reduce in two steps:
1. Apply a position-dependent element of the structure group, or of $SU(3,3)$: the rotradic adjustment.
2. Then apply the closing to the gravity base.

By §3, the metric the base reads depends on the adjustment only through the adjusted unit, the cubic conformal factor. In this sense the space is cubic-conformally related to the gravity base.

**[numerical] Hopscotch loops.**
- Take a rectangle of two cubic boosts, $L_a$ then $L_b$ then back, toward the Ernst spotlights $-A/3$ and $h(-A/3)h^{-1}$.
- It returns with a holonomy whose logarithm is $\varepsilon^2[L_a,L_b]+O(\varepsilon^3)$. Here $[L_a,L_b]=x\mapsto\tfrac14[[a,b],x]$ is an $\mathfrak{su}(2,1)$ rotation: a cubic Thomas–Wigner rotation.
- Halving the hop size divides:

  | quantity | divided by |
  |---|---|
  | the rotation part | 4.00, 4.00 |
  | the boost part | 8.00, 8.00 |
  | the unit's displacement (the metric's change on return) | 8.00, 8.00 |
  | a spotlight's displacement | 3.92, 3.96 |

- So matter frames whirl at second order, and the metric space changes at third.

**[numerical] Scrambling.**
- The Lie algebra generated by the boosts toward $k$ random spotlights has dimension 1, 4, 17, 17 for $k=1,\dots,4$, and 1, 4, 16, 16 without the scale.
- So from three spotlights on it is all of $\mathfrak{str}$, and the traceless boosts give all of $\mathfrak{sl}(3,\mathbb C)$.
- The conveyor's generator lies inside. So the flavor cycle can arise as the holonomy of a hopscotch loop, and a rich enough localization ontology can cycle the flavor lines.

**[proposal] Constraints.**
- Holonomy in $SU(2,1)$ means the metric returns unchanged while frames may rotate.
- Holonomy with a boost part means "the metric space is different when you get back".
- Small loops meet the first condition automatically to second order.
- A natural constraint to explore: tie the boost part of the adjustment connection's curvature to matter, and leave its rotation part free.

## 7. The ortho tilt, and centrades as scaffolding

**[exact] The tilt is the archive's pairing (§XLIII.9(b)).**
- On ordinary ⊕ ortho, with the Norden metric $G=g_O-g_\perp$, the pairing $J=\begin{pmatrix}0&-\Lambda^{-1}\\\Lambda&0\end{pmatrix}$ has $J^2=-1$ and $G(JX,JY)=-G(X,Y)$.
- The ortho tilt is $T_\beta=\cos\beta+\sin\beta\,J$. Its quarter turn $T_{\pi/2}=J$ carries ordinary to ortho and ortho to minus ordinary.

**[exact] The tilt is a complex conformal transformation, and Law I(a) is its residue.**
- $T_\beta$ carries $G$ to $\cos2\beta\,G+\sin2\beta\,\tilde G$, where $\tilde G(X,Y)=G(JX,Y)$. That is a complex conformal factor $e^{2i\beta}$ on $g_{\mathbb C}=G+i\tilde G$.
- Its half turn is $-1$, Law I(a)'s partner map $Z\to-Z$, and it is the square of the quarter turn.
- The bilinear normalization $Z\cdot Z=\ell^2$ survives only $\beta=0$ and $\pi$.
- Read this way, Law I(a) says that gravitational identity is tilt-invariant, while the normalized representative breaks the tilt down to $\pm1$.

**[exact] Light rays under the tilt.**
- The tilt is not a boost. It is the imaginary partner of a dilation: a dilation multiplies by $e^\eta$, the tilt by $e^{i\beta}$. Together they make one complex scale $e^{\eta+i\beta}$.
- An ordinary null vector stays null at every tilt angle, and at the quarter turn it is an ortho null vector. This is the tilt's version of null geodesics staying null under a conformal map.
- An ordinary timelike vector has $G=-1$. At the quarter turn it is $G$-spacelike ($+1$; the quarter turn is an anti-isometry), and at the half turn it is timelike again ($-1$; the isometry $-1$ of Law I(a)).
- [proposal] Read as one complex scale on the representative, the real part $e^\eta$ is a redshift factor of the kind §XXXI.28 asks for, and the imaginary part is the ortho tilt. The closing (Law I(a)) forgets both, up to $\pm1$.

**[exact] What a centrade forces.** Take a point fixed by a tilt that keeps the pairing and the complex conformal class. There:
- a Nijenhuis tensor (the pairing's non-integrability) is carried to $e^{3i\beta}$ times itself;
- the conformally invariant Weyl tensor is carried to $e^{-2i\beta}$ times itself.

| tilt | Nijenhuis at the point | Weyl at the point |
|---|---|---|
| quarter turn | must vanish | must vanish |
| half turn (Law I(a)'s partner) | must vanish | allowed |
| third of a turn | allowed | must vanish |

In every case the Ricci (Schouten) part is unconstrained.

**[proposal] Centrades as scaffolding.**
- Take the author's definition: a centrade is a point that admits a quarter-turn ortho tilt fixing it.
- Then a centrade is a point where the ordinary–ortho pairing is integrable and the conformal curvature vanishes, while matter is left free.
- Generic points of a Kerr geometry are not centrades:
  - the archive's transverse Nijenhuis tensor for principal-plane pairings, $\propto\sin2\sigma$, is nonzero there;
  - Kerr's type-D Weyl tensor is nonzero there.
- The isotropic center of a regular body is a candidate, since isotropy alone kills the Weyl tensor there.
- So centrade structure pins the conformal structure where centrades sit. The Ricci part, which the field equations set from matter, is left free.
- This makes centrades a common cause for the conformal part of the geometry. It is not yet a derivation of Einstein's equations.

**[exact] Hopscotch by tilts.**
- A tilt by $\beta$ about one centrade, followed by $-\beta$ about another, is a translation by $(1-e^{-i\beta})(p_2-p_1)$.
- At a quarter turn this is $(1+i)(p_2-p_1)$: the separation once along the ordinary direction and once along the ortho.
- So the loop returns displaced, and tilts about all centrades generate the translations.

## 8. Connections: the lanes, the dark normal, and galaxies as reductions of one object

- **The lanes carry torsion of the same kind.** In §XL.7(g) the two lanes are flat connections with torsion $\mp[X,Y]$. Their mean is torsion-free with curvature $1/\ell^2$.
  - Each lane is an absolute parallelism whose intrinsic torsion is the bracket.
  - The archive's darkness off the plane and the cubic class's anti-flattenability are both torsion that no choice of frame removes. **[exact as mathematics; the identification is a proposal]**
- **The holonomy closing rule is the U(1) case.** §XL.7(f) has relative phase $\Phi=2p_2t$, a relative transport $2(x_3dx_4-x_4dx_3)$ with curvature, and closing only in the plane. That is the U(1) case of §6's hopscotch holonomy: the extra group element is a phase there, and here it can be any element of the structure group or of $SU(3,3)$.
- **Integrable versus contact planes match one spotlight versus several.** In the archive, the planes perpendicular to the lanes' difference are integrable and those perpendicular to one lane are contact. §5's integrable and non-integrable block fields are the same distinction.
- **The round leaf is a spotlight's compactified block. [literature + proposal]**
  - Compactified Minkowski space is $(S^3\times S^1)/\mathbb Z_2$. Its conformal group $SO(4,2)$ has maximal compact subgroup $SO(4)\times SO(2)$, and $SO(4)$ acts on $S^3$ by left and right multiplication: the two Hopf fields.
  - Each spotlight's Minkowski block carries this $\mathfrak{so}(4,2)$ inside $\mathfrak{su}(3,3)$ (§2).
  - So the round leaf with its two lanes is what a spotlight's block looks like after conformal compactification, with ℓ as the conformal gauge. This was not computed here.
- **Galaxies as reductions of one object. [proposal]**
  - §5's foliation gives a moduli space of ordinary blocks, $\mathbb R\times$ the Ernst target. Each block is a Peirce reduction of $J$.
  - Other galaxies would be other leaves. Two leaves are related by a structure-group element whose scale part is one number per pair. That is the form §XXXI.28 requires of a redshift factor ($1+z=e^\eta$, one number per galaxy).
  - Whether that number grows linearly with separation (Hubble's law) depends on a moduli metric not yet chosen. **[open]**

## 8b. What else the 3×3 structure carries (r505)

**[exact] Spinors inside each spotlight's block.**
- The Peirce decomposition of a spotlight $c$ splits $J$ as 1 + 4 + 4:
  - a scalar along $c$;
  - a four-dimensional $J_1$, the $e_2$ row and column;
  - the four-dimensional Minkowski block $J_0$.
- The block's own $SL(2,\mathbb C)$, acting by $X\mapsto gXg^\#$, fixes the spotlight. It moves $J_0$ as a Lorentz vector, keeping the block determinant, and $J_1$ as a two-component complex spinor, $\psi\mapsto G\psi$.
- A spinor's Jordan square is a scalar plus a null vector:
  $$X^2=(\psi^\#\psi)\,c+\psi\psi^\# ,$$
  and the block part has rank one and determinant zero. This is the null vector built from a spinor, as in two-spinor calculus and the archive's records, and the map is equivariant under the block's $SL(2,\mathbb C)$.
- **[proposal] Reading.** Particle physics attaches its fields to spacetime through the 2×2 structure: spinors are $\mathbb C^2$, vectors are Herm(2), and the group is $SL(2,\mathbb C)$. In the 3×3 object, each spotlight's Peirce decomposition hands it exactly that field content (scalar, spinor and vector) together, and the spinors square to its light rays.

**[exact] Koide's two numbers are PG's two invariants.**
- Write the square-root mass matrix as $Y=tI+X$, with $X$ in the flavor plane. Then
  $$\frac{\sum m}{(\sum\sqrt m)^2}=\frac13+\frac{2Q}{9t^2}$$
  exactly.
- So Koide's 2/3 is the cone $Q=\tfrac32t^2$: $Y$ at 45° from the unit in the trace form.
- On that cone the eigenvalues are $t\,(1+\sqrt2\cos(\theta-2\pi j/3))$, which is Brannen's form, with $\cos3\theta=27D/(2(3Q)^{3/2})$.
- The quadratic invariant gives the 2/3 and the cubic one gives the phase. With Brannen's 2/9 for the charged leptons, the square-root ratios are 0.0170 : 0.2438 : 1.
- The 2/9 itself is not derived; that is **[open]**.

**[exact] A hidden quartic: the Freudenthal triple system of $J$.**
- On $\mathbb R\oplus\mathbb R\oplus J\oplus J$ (20 dimensions), take
  $$q=(\alpha\beta-T(A,B))^2+4\big(\alpha N(A)+\beta N(B)-T(A^\sharp,B^\sharp)\big).$$
  It is built from the cubic norm, the trace form and the sharp alone.
- Its linear symmetries form a 35-dimensional algebra with Killing signature (18,17). The algebra is closed and lies inside $\mathfrak{sp}(20)$: it is exactly $\mathfrak{su}(3,3)$, the cubic conformal algebra of r504, now acting on twenty dimensions.
- On the face $(\alpha,0,A,0)$, $q$ is $4\alpha N(A)$: the cubic norm itself.
- **[literature]** In the complex "magic" supergravity built on the same 3×3 algebra:
  - the 20-dimensional triple system carries the black-hole charges, and its automorphism group is $SU(3,3)$;
  - the extremal black-hole entropy is $S=\pi\sqrt{|\Delta|}$, with $\Delta$ the quartic;
  - in five dimensions the entropy is set by the cubic norm of the charge matrix.
- **[proposal]** PG's cubic norm and its quartic extension may be entropy-type invariants. That would fit PG's Kerr–Newman bodies and their Ernst description. Untested.

**[literature + proposal] The Einstein–Hilbert term as torsion.**
- The cubic class has torsion invariants only (§3: Spencer cohomology (180, 0, 0)), so any action for it must be built from torsion.
- General relativity has such a form: in its teleparallel equivalent the Ricci scalar differs from a torsion scalar by a boundary term, $\mathring R=-T+B$, so the two actions give the same field equations.
- The archive's lanes are already teleparallel connections: flat, with torsion $\mp[X,Y]$.
- So the Einstein–Hilbert term on the quotient could descend from a torsion-squared term of the cubic class upstairs. **[§8f: exact on every group-shaped leaf, the cube's complexified leaf included; the cubic class's own intrinsic-torsion action is still open]**

## 8c. Cubic twistors and the Weyl structure (r506)

**[exact] Cubic twistors.**
- Cubic twistor space is $\mathbb C^6$ with the Hermitian form $H(Z,W)=i(\omega^\dagger J\pi'-\pi^\dagger J\omega')$, of signature (3,3).
- A point $X$ of $J$ is the 3-plane $L_X=\{(Xz,z)\}$. It is $H$-isotropic exactly when $X$ is $J$-Hermitian, so $J$ is the big cell of the space of maximal isotropic planes, on which $SU(3,3)$ acts.
- Two points are cubic-null separated exactly when their planes meet: $\dim(L_X\cap L_Y)=\dim\ker(X-Y)$. In 4D, two events are null separated exactly when their twistor lines meet.
- A twistor $(\omega,\pi)$ meets real points of $J$ only when it is null, $H(Z,Z)=0$.
  - Then its incidence set $\{X:X\pi=\omega\}$ is a four-dimensional affine space whose directions are exactly the Peirce-zero block of the idempotent along $\pi$.
  - **A null twistor of the 3×3 world is a whole Minkowski spacetime.** In 4D (the 2×2 control) it is a light ray, of dimension 1. In general the dimension is $(n-1)^2$.
  - The one-spotlight leaves $\lambda c+J_0(c)$ of §5 are exactly the incidence sets of the eigen-twistors $(\lambda v,v)$.

**[exact] The Klein correspondence, lifted.**
- Pair two points' planes by the determinant of their six spanning columns. For 3×3 the pairing is $N(X-Y)$, and for 2×2 it is $\det(x-y)$: null separation is orthogonality in both cases.
- **For 2×2 the pairing is symmetric**: a quadratic form on the six Plücker coordinates. That is why $SU(2,2)\cong Spin(4,2)$, Penrose's coincidence.
- **For 3×3 it is antisymmetric**: a symplectic form, so there is no orthogonal description. Indeed $\mathfrak{su}(3,3)$ has 35 dimensions, while the conformal algebra of any nine-dimensional quadratic form has 55. (Swapping the two blocks of $n$ columns multiplies the determinant by $(-1)^{n^2}$.)
- The Plücker image of a point is $(1,-N(X),X^\sharp,-X)$, its minors of orders 0, 3, 2 and 1 with signs. This is an element of §8b's Freudenthal system:
  - the quartic and its gradient vanish there, so it has rank one;
  - its $\mathfrak{su}(3,3)$ orbit is 10-dimensional, the cone over the nine-dimensional compactification, against 19 for a generic element, which fills a level set of the quartic.
  - This is the cubic Klein quadric.
- **[reading]** Penrose's coincidence is the $n=2$ member of the statement that the conformal group of $n\times n$ Hermitian matrices is $SU(n,n)$.
  - What survives to 3×3 is the twistor side: null separation as intersecting twistor planes, and the Plücker pairing as the null relation.
  - The orthogonal side is the 2×2 accident.
  - So the "algebraic coincidence" points at a property the deeper structure keeps, as the author expected, without making PG a twistor theory.

**[exact] The Weyl structure inside a spotlight's block.**
- Around the spotlight $c=P_{e_2}$, the cubic norm splits (Schur complement) as
  $$N(\alpha c+\psi+x)=\alpha\det x-\psi^\#\operatorname{adj}(x)\,\psi:$$
  a scalar times the Minkowski norm of the block vector, minus the spinor–vector–spinor term.
- Both terms are invariant under the block's $SL(2,\mathbb C)$. The second has the form $\psi^\dagger\bar\sigma\cdot x\,\psi$ of a Weyl spinor's coupling to a vector.
- Read $x$ as a momentum $p$. Varying $\psi^\#$ in $\psi^\#\operatorname{adj}(p)\psi$ gives $\operatorname{adj}(p)\psi=0$, which is $\bar\sigma\cdot p\,\psi=0$, the Weyl equation.
  - It has a solution only when $\det p=0$, so the field is massless.
  - Then $\psi\psi^\#\propto p$: the spinor squares to its own momentum, the null vector of §8b.
- **In the flavor frame**, with $J$-norms $+,+,-$, the cubic norm is
  $$\alpha_1\alpha_2\alpha_3-\sum_k\alpha_k s_{ij}|x_{ij}|^2+2s_{13}\,\mathrm{Re}(x_{12}x_{23}\bar x_{13}),$$
  where $\{i,j,k\}=\{1,2,3\}$, so each $\alpha_k$ multiplies the channel between the other two indices.
  - A determinant is a sum of three-point vertices, and the cyclic one couples all three flavor channels at once.
- **The Lorentzian signature comes with the spinors.** Every spotlight's block is a 2×2 Hermitian-type algebra, whose determinant is Lorentzian (§2: (3,1) for the Ernst block). That is exactly what lets a spinor square to a real null vector.

**[open] What is not yet derived.**
- **A Dirac mass.** It needs a second Weyl spinor of opposite chirality. One spotlight's $J_1$ holds one Weyl spinor, since the row is the $J$-conjugate of the column. Candidates for the second:
  - the ortho copy (§7's pairing, with the tilt as a chirality-like operator);
  - another spotlight's $J_1$.
- **The rest of a field theory.** Still missing:
  - the anticommuting (Grassmann) nature of the spinor;
  - the field theory over the base, with its derivatives and action principle on the quotient;
  - the coupling to the curved quotient metric.

## 8d. Handedness, charge and anomalies (r507)

**[from the archive] What was already there.**
- **Part XXII.** The left-handed charged lepton and the neutrino are two complementary renderings of one parent channel. $Q_{\rm em}$ is the generator our rendering selects, and $W^\pm$ is transport that changes the rendering.
- **Part XXIII.**
  - Weak chirality is gated by the rendering selector. One exchange-invariant projector, $\Pi=\tfrac12(1+\Gamma\otimes\gamma^5)$, reads as the left-handed doublet in our rendering and the right-handed doublet in the ortho rendering. Right-handed weak isospin belongs to the neutrino's rendering.
  - Given $Q=-1$, a common photon and $Q=T_3+Y/2$, $Y_R=-2$ is forced; $\nu_R$ is sterile.
  - A neutrino mass would be a map between renderings. The remaining choice is one $\mathbb Z_2$ sign.
- **§XXIII.4.** Anomaly cancellation holds rendering by rendering, over the fields local in each. Our rendering's chiral lepton content is the Standard Model's, so its arithmetic applies: $N_cY_Q=1$, which makes quarks mandatory. The ortho rendering cancels its own anomalies.
- **Entry 420.** A neutrino's exact neutrality is the centrades' indexing by the standard middle space. The reviewer's phrase: ordinary spaciousness "lacks the very relational channel in which that charge would be defined."

**[exact] What the cubic structure adds.** Around a spotlight $c$, the spinor $J_1$ has a column $\psi$ and a row $\chi$.
- **The spotlight's own phase indexes spaciousness and a charge together.** $\exp(i\theta c)$ is an automorphism of PG's real form and commutes with the block's $SL(2,\mathbb C)$.
  - It leaves the Minkowski block (spaciousness) and the scalar untouched.
  - It turns the column by $e^{-i\theta}$ and the row by $e^{+i\theta}$.
  - So one idempotent selects spaciousness and generates the phase under which only the spinor is charged.
- **The real slice is the Majorana condition.** On the real slice the row is the column's conjugate. In $\mathfrak{sl}(3,\mathbb C)$ the column and row are independent: the two factors of the complexified Lorentz group move them, as left- and right-handed spinors.
  - So the second chirality is independent only off the real slice, in the imaginary directions $iJ_1$.
  - The spotlight's phase is the axial rotation of the Dirac pair, and it keeps the Majorana condition.
  - A vector (equal) phase leaves the real slice. A quarter turn carries the spinor wholly into $iJ_1$ (the ortho tilt applied to the spinor), and a half turn is $-1$ (Law I(a)'s partner).
- **The vector phase drags spaciousness with it.** Turning the column and row alike changes $N$ (by 2.48 in the test). $N$ is kept only if the block also turns by $e^{-2i\phi}$ and the scalar by $e^{4i\phi}$. An electric-type phase of the spinor cannot happen inside the real structure without tilting spaciousness off the real slice.
- **Masses.** On the real slice the would-be second spinor equals the first, so a single real-slice spinor can carry only a Majorana mass. Off the slice, the Dirac mass $\psi^T\varepsilon\eta$ (with $\eta$ the conjugated row) is invariant under the block's $SL(2,\mathbb C)$ and the vector phase, and carries axial charge $-2$.
- **Anomalies.**

  | content | anomaly coefficients | verdict |
  |---|---|---|
  | the real slice alone: one Weyl spinor of the spotlight's charge −1 | cubic −1, gravitational −1 | the spotlight's phase cannot be gauged there |
  | the Dirac pair, vector phase | cubic 0, gravitational 0 | gaugeable, but no symmetry of $N$ without tilting spaciousness |
  | the Dirac pair, the spotlight's (axial) phase | cubic −2, gravitational −2, vector–vector–axial −2 | the ABJ pattern: anomalous |

**[proposal] Readings.**
- **Neutrino neutrality.** A spinor confined to the real slice is Majorana and can carry no vector charge. This is the cubic form of "spaciousness lacks the channel in which charge is defined": the channel is the vector phase, which is a tilt out of the real slice.
  - A consequence with a test attached: if neutrinos are real-slice spinors, they are Majorana. Neutrinoless double-beta decay would test that.
  - The remaining open question is the slice's axial phase: for that spinor it is a single Weyl fermion's phase, and it is anomalous if gauged.
- **The other handedness.** A charged Dirac fermion needs an independent second chirality, and that sits off the real slice. This agrees with "the other handedness hides in the ortho".
  - The identification of $iJ_1$ with the archive's ortho rendering is the step to settle.
  - Part XXIII keeps $\ell_R$ local in our rendering, so the two pictures differ on where the right-handed electron lives.
- **Spaciousness and the photon, indexed jointly.** The same $c$ selects the block and generates the phase. But on the Dirac pair that phase is axial and anomalous, so it is hypercharge-like or chiral, not QED-like. A vector-like electromagnetism would emerge after symmetry breaking, as $Q=T_3+Y/2$ does in the Standard Model.
- **Why only the ordinary parts are recovered.** The block $J_0(c)$ is the only part that is both a Lorentz vector space and neutral under $c$'s phase. Everything else is something other than spacetime:
  - $J_1$ is matter;
  - $J_2$ is a scalar;
  - the tilt directions are the phase that Law I(a) forgets for gravitational identity, since gravity sees the line, not its phase;
  - the choice of $c$ and of the unit is a modulus.

**[verdict] Anomaly cancellation in the ordinary reduction.**
- The cubic structure does not supply an anomaly-free chiral gauge theory by itself. Its native phases are chiral and anomalous spotlight by spotlight.
- So the ordinary reduction must still cancel anomalies as in §XXIII.4: within our rendering, with quark-like content, $N_cY_Q=1$.
- Nothing in the complex 3×3 algebra yet produces color or fractional hypercharge. The octonionic version is where others find $SU(3)_c$.
- What the cubic structure does contribute is a constraint: which phases are native (the chiral, spotlight-generated ones) and which require leaving the real slice (the vector ones).

## 8e. The same i: the doubled leaf, the spinor's partner, and the lanes as chiralities (r508)

**[context] The mechanism is standard.**
- In complexified spacetime, the unprimed and primed spinors (left- and right-handed) are independent. The real spacetime is where complex conjugation ties them (Penrose and Rindler).
- §8d found that structure in PG's 3×3 object. The novelty is its placement:
  - each spotlight's block carries the spinors;
  - PG's real form is the reality condition;
  - the ortho tilt is the step off the real slice.
- Status after §8d: settled as algebra, not yet as physics. Two conditions were named:
  1. the archive's ortho must be the same $i$;
  2. it must agree with observation.

  r508 settles the first at the linear level.

**[exact] The archive's doubled leaf is a spotlight's block, complexified.**
- Complexify the Ernst spotlight's block $J_0$ (determinant of signature (3,1)) to $\mathbb C^4$. Then $G=\mathrm{Re}\det$ on $J_0\oplus iJ_0$:
  - has signature (4,4);
  - has no cross terms;
  - has both rows Lorentzian, the ortho row being $-g_O$.
- Multiplication by $i$ carries ordinary to ortho to minus ordinary, with $G(iX,iY)=-G(X,Y)$. This is the archive's Norden pairing of §XLIII.9, with $\Lambda$ the identity.
- The tilt $e^{i\beta}$ turns $G$ into $\cos2\beta\,G+\sin2\beta\,\tilde G$.
- Its half turn $-1$ keeps the quadric $\det=\ell^2$: Law I(a)'s partner map. Every other angle moves the quadric to $\det=e^{2i\beta}\ell^2$.
- Every complex-linear identification of $\mathbb C^4$ commutes with multiplication by $i$. So once the archive's $\mathbb C^4$ is identified with a complexified block, the tilt is the same $i$.

**[exact] The same $i$ on the spinor.**
- On $\mathfrak{sl}(3,\mathbb C)=L\oplus iL$, multiplication by $i$ commutes with the spotlight's Peirce projections. It carries the block $J_0$ to $iJ_0$ and the spinor $J_1$ to $iJ_1$.
- A general column-and-row pair splits uniquely into a real-slice part (row tied to column) and an $iJ_1$ part. The $iJ_1$ part vanishes exactly when the row is the column's conjugate.
- So **the independent right-handed partner is the spinor's ortho component, by the same $i$ that makes $iJ_0$ the block's ortho.**

**[exact] The block's two real forms.** The complexified block group $SL(2,\mathbb C)\times SL(2,\mathbb C)$, acting by $x\mapsto gxh^{-1}$, keeps the determinant.

| real form of the block | kept by | the two factors | the spinors |
|---|---|---|---|
| Lorentzian, $J_0$ (the rendered spacetime) | a 6-dimensional subalgebra, Killing signature (3,3) | no element acts on one factor alone: $h^{-1}=g^\#$, one $SL(2,\mathbb C)$ | the right-handed one is tied to the left-handed one |
| Euclidean, $E$ | $\mathfrak{su}(2)\oplus\mathfrak{su}(2)$, Killing (0,6) | each factor acts alone (3 + 3) | the two chiralities are independent |

- $E$ is the quaternions. It is built from three spatial directions of $J_0$ ($\dim E\cap J_0=3$) and $i$ times $J_0$'s time direction ($\dim E\cap iJ_0=1$), with positive definite determinant.
- Its sphere $\det=\ell^2$ is **the round leaf** $S^3=\ell\,SU(2)$. Its two $SU(2)$ factors are left and right multiplication, **the archive's two lanes** (the left- and right-invariant fields of §XL.6–7, with torsions $\mp[X,Y]$).

**[proposal] Readings.**
- **"The other handedness hides in the ortho" now has two exact faces.**
  - Algebraic: the independent right-handed spinor is the $iJ_1$ component.
  - Geometric: on the Euclidean leaf the two chiralities' $SU(2)$s act independently as the two lanes. On the Lorentzian block, the rendered spacetime, the right factor is tied to the left by conjugation.
  - The passage between the two is the Wick rotation of the block's time direction into the ortho.
  - This fits the archive's "helicity as the lanes' imbalance" (Part XLI).
- **A distinction to keep.** These $SU(2)$s are spacetime chirality groups, not the internal weak isospin. Reading the right lane's loss of independence as Part XXIII's missing right-handed weak isospin would be a graviweak-type identification. It is suggestive, not derived.
- **Condition 2, observation, is still open.** Right-handed electrons are observed and interact electromagnetically; what nature lacks is right-handed weak isospin. Two options:
  - a charged Dirac fermion is an object straddling the real slice, and its locality in our rendering has to be shown;
  - or only the weak-isospin structure hides off the slice, as in Part XXIII.
- **The experimental hook.** If neutrinos are real-slice spinors, they are Majorana, testable by neutrinoless double-beta decay.
- **[open]** The global version of the identification: the archive's global line map, piece 199.

## 8f. The Einstein–Hilbert term as the lanes' torsion, and Law I(a–c) (r509)

**[from the archive] Law I(a–c)** (§XLIII.11, restated in §XLIII.31).
- (a) Gravitational identity belongs to the complex line: $\mathbb CZ\cap\mathcal Q_\ell=\{Z,-Z\}$, the partner of an event its antipode.
- (b) One Einstein–Hilbert term on the base $\mathcal B=\mathcal R/\langle A\rangle$, the complete stress varied and descending, a factor ½ for a duplicated integrand on the two-sheeted cover, the Einstein tensor intrinsic to the selected four-dimensional metric: "freezing the opposite row changes the curvature calculation, so the mixed terms of the eight-dimensional scalar impose no four-dimensional trace equation."
- (c) The same prescription after exchanging both rows together with everything else: covariance, not gauge equivalence.

**[exact] The Einstein–Hilbert density is each lane's torsion scalar.**
- The teleparallel identity is $\mathring R=-\mathbb T+B$, with $\mathbb T=\tfrac14T^{abc}T_{abc}+\tfrac12T^{abc}T_{cba}-v_bv^b$, $v_b=T^a{}_{ab}$, $B=2\,\mathrm{div}\,v$; $\mathring R$ is computed independently from the Koszul formula.
- On a Lie group with a bi-invariant metric each lane is flat and metric, with torsion $\mp[X,Y]$. The torsion vector vanishes (the group is unimodular), so $\mathbb T=-\mathring R$ exactly and $B=0$.
- Checked (radius 1):

  | leaf | signature | $\mathring R$ | each lane's $\mathbb T$ |
  |---|---|---|---|
  | the round leaf $S^3=SU(2)$ | (3,0) | 6 | −6 |
  | the Einstein static universe $\mathbb R\times S^3$ | (3,1) | 6 | −6 |
  | the doubled block leaf $SL(2,\mathbb C)$, Re det (Norden) | (3,3) | 24 | −24 |
  | PG's $\mathfrak{su}(2,1)=iL$ | (4,4) | 12 | −12 |
  | the compact cubic leaf $SU(3)$ | (8,0) | 12 | −12 |
  | the complexified cubic leaf $SL(3,\mathbb C)$, Re(−tr) | (8,8) | 48 | −48 |

- Controls: hyperbolic space as a non-unimodular group needs the boundary term and gets it ($\mathring R=-6$, $\mathbb T=-2$, $B=-8$; $H^2$ likewise).
- The cubic class's own metric $h_u=-D^2\log N=\mathrm{tr}(u^{-1}xu^{-1}y)$ is bi-invariant on the complexified cubic leaf $\{N=1\}=SL(3,\mathbb C)$. So the 3×3 object's extraction metric has two lanes, and its Einstein–Hilbert term is their torsion.
- The mixed connections $\nabla^s_XY=s[X,Y]$, $c=1-2s$, share the term as curvature $(1-c^2)\mathring R$ and torsion $c^2\mathring R$: Levi-Civita carries it all as curvature, the lanes all as torsion.
- So the suggestion of §8b holds wherever the leaf is a group: the Einstein–Hilbert term is a torsion-squared term upstairs, with no boundary term.

**[exact] Law I(a): the partner is what neither lane can tell apart.**
- The isometries of the leaf that keep both lanes' parallel frames are translations that are both left and right translations: the centre. For the block's $SU(2)$ and $SL(2,\mathbb C)$ it is $\{\pm1\}$, acting as $x\mapsto x$ and $x\mapsto-x$. A generic rotation misses by at least 0.963.
- The centre is exactly the normalized points of the complex line: $\mathbb CZ\cap\{\det=1\}=\{Z,-Z\}$.
- So "identity belongs to the complex line" and "identity is what both lanes see alike" pick out the same pairs. This is an equivalence of two principles, not yet a reason for either.
- For the cube the centre is $\{1,\omega,\omega^2\}$: the line meets $\{N=1\}$ in three points, of which only $X$ itself is real. The cube's Law I(a) is a triple whose other two members are 120° tilts into the ortho.
- On the Euclidean leaf the partner is a rotation, reached by one lane alone.
- On the rendered Lorentzian block, $x\mapsto-x$ is PT. Every tied element $x\mapsto gxg^\#$ keeps a future-pointing vector future-pointing (200 random), so the tied group never reaches it. The one-lane path reaches it through the ortho: its ortho part is 0.707, 1.000 and 0.707 at a quarter, a half and three quarters of the way.
- In the 3×3 object the partner lifts to $\mathrm{diag}(-1,1,-1)$, r504's image of the unit under the conveyor.
  - By the left lane it flips the block and the column (left-handed) and keeps the row; by the right lane, the block and the row. Both together flip only the spinor: $(-1)^F$.
  - On the Dirac pair one lane acts as $\mathrm{diag}(-1,+1)$, $\gamma^5$ up to sign, and reverses the current column × row with the block. It breaks the real slice's tie, which a sign on one chirality must restore.
- **[literature]** This is Jost's mechanism: spacetime inversion is connected to the identity in the complex Lorentz group but not in the real one, and on fields it acts as the strong reflection, which with Hermitian conjugation gives CPT (Jost 1957; Greenberg 2006). The archive's finding that the field needs charge conjugation across the identification (§XLIII.11(e)) is this structure.

**[exact] Law I(b): descent, the factor ½, and the intrinsic row.**
- The antipode is central, so it carries each lane's frame field to itself. The torsion scalar and the whole teleparallel action descend to $RP^3$: on the double cover the action is $12\pi^2\ell$ against $6\pi^2\ell$ on the base, the factor ½, with $B=0$ on both.
- On the doubled leaf the torsion scalar is $-24=4\times(-6)$:
  - one quarter is intrinsic to the selected row (ordinary legs into ordinary, −6);
  - three quarters are ordinary–ortho mixed components (ortho–ortho into ordinary, −6; ordinary–ortho into ortho, −12);
  - each type is locked to the intrinsic one by the complex structure.
- Freeze the opposite row. With the ordinary row scaled by $a$ and the ortho row by $b$, $R=6/a+24/b-6a/b^2$ (still $=-\mathbb T$). It equals four times the intrinsic $6/a$ only on the Norden lock $a=b$. The response to the selected row's scale at the lock is −12 with the opposite row frozen, against −24 locked.
- **[reading]** This gives the archive's sentence a precise form: freezing breaks the lock, and the mixed components then carry the frozen row's data. Law I(b)'s intrinsic prescription is the one that agrees with the doubled torsion action exactly where the pairing holds.

**[exact] Law I(c): the exchange is central.**
- The exchange $E$ is multiplication by $i$. It commutes with left and right multiplication (both lanes) and with the partner, and squares to it: $E^2=-1=A$.
- It carries the ordinary row $J_0$ to the ortho row $iJ_0$ and back to $-J_0$, reverses the metric ($G(iX,iY)=-G(X,Y)$) and reverses the quadric ($\det\to-\det$). So the transported partner $EAE^{-1}$ is $A$ itself, as Law I(c) requires.
- Under the exchanged metric $-G$, the Levi-Civita connection and the Riemann, Ricci and Einstein tensors are unchanged, while $\mathring R$ and $\mathbb T$ both change sign. The exchange keeps the field equations and flips the action: covariance, not gauge equivalence.
- The lane exchange is inversion $x\mapsto x^{-1}$; on the block it is also the reality map $x\mapsto x^\#$, an anti-automorphism. So the tie of the Lorentzian real form is a lane exchange.
- The lanes' torsion scalars agree. The one torsion invariant odd under the exchange is the axial torsion $\varepsilon^{abc}T_{abc}=-12$ (left) and $+12$ (right): the handedness datum of §XL.7(e).

**What this does not yet establish [open].**
- A reason why gravitational identity should be the lanes' joint symmetry.
- A dynamics for the cubic class's own intrinsic torsion (the 180 components of §3) whose restriction to a spotlight's leaf is this teleparallel action.
- The global line map (piece 199).

## 8g. The lanes as chiralities: Bloch spheres, the Berry phase and the lanes' Dirac operators (r510)

**[exact] Each lane's Hopf circles are one chirality's phase circles.**
- A leaf point $q$ is a 2×2 matrix moved by $(g,h)$ as $q\mapsto gqh^{-1}$. Its column $\psi=qe_1$ is moved by $g$ (left-handed); its conjugated row $\chi=q^{-1}e_1$ by $h$ (right-handed).
- The left lane's Hopf circles, the flow lines of its frame field $qe_3$, are the phase circles of $\psi$. Their base $q\mapsto q\sigma_3q^{-1}$ is $\psi$'s Bloch vector, turned by $g$.
- The right lane's Hopf circles are the phase circles of $\chi$, and their base is $\chi$'s Bloch sphere, turned by $h$. So the two lanes' Hopf bases are the two chiralities' Bloch spheres.

**[exact] Berry connection = lane coframe; Berry curvature = lane torsion.**
- $i\psi^\dagger d\psi=\theta^3$, the left lane's coframe; $i\chi^\dagger d\chi=-\tilde\theta^3$, minus the right lane's.
- So $F=d\theta^3=T^3_{\rm left}$, by Cartan's first structure equation with the lane's zero connection. It equals $-\tfrac12$ times the pulled-back Bloch area form: the spin-½ monopole.
- On latitude loops, three computations agree with $-\Omega/2$: the Pancharatnam product of overlaps, the coframe along a closed lift, and the torsion's flux through a cap inside the leaf.
- The archive's clash holonomy (§XXXIII.41(f)) was this Berry phase; r510 identifies its curvature with the lane torsion.
- On Law I(a)'s quotient the spinor is defined only up to sign. A loop that closes up to sign shifts the spin-½ phase by π, while the spin-1 state $\psi\otimes\psi$ keeps $-\Omega$. The partner quotient keeps the integer-spin Berry phase and leaves the half-integer one defined modulo π.

**[exact] Spin dynamics from the torsion.**
- The Schrödinger Lagrangian on $\psi=qe_1$ is $\theta^3(\dot q)-E(n)$: the lane coframe is the kinetic term.
- Its Euler–Lagrange equation, $d\theta^3(\delta q,\dot q)=dE(\delta q)$, holds along the exact evolution for $H=-B\cdot\sigma/2$, and it is the precession $\dot n=n\times B$. The lane torsion is the spin-½ symplectic form.

**[exact] Chirality, and the galaxy's relative phase.**
- The positive-energy band of the Weyl Hamiltonian $H=\chi\,\sigma\cdot p$ has Chern number $-\chi$ (lattice field strengths) and Berry phase $-\chi\Omega/2$: the two chiralities are the two signs of the spin-½ monopole.
- A ray $x\exp(tu)$ carries two labels, $u=x^{-1}\dot x$ (moved by $h$ only) and $v=\dot xx^{-1}$ (moved by $g$ only): the Bloch vectors of its right- and left-handed spinors.
- Along the ray the archive's relative phase (§XL.7(f)) is $\Phi=\int(\theta^k-\tilde\theta^k)=t\,(u-v)\cdot k=2p_2t$: the two chiralities' relative Berry phase, with $p_2=\tfrac12(u-v)\cdot k$ half the chiral imbalance along the galaxy's axis.
- From a galaxy centre on $k$'s rotating circle, $p_2=\cos a$, $a$ the angle from the normal. The disk ($p_2=0$) is exactly where the two chiral labels agree along $k$; along the normal they disagree most.

**[exact] The lanes' Dirac operators.**
- Built from each lane's own frame fields acting on harmonic polynomials, with no connection term, $D=i\sigma\cdot X$ has on degree $k$ the eigenvalues $k$ (multiplicity $(k+1)(k+2)$) and $-(k+2)$ (multiplicity $k(k+1)$) for the left lane, and the mirror image for the right: the archive's spectra of §XL.6(c), with a spectral asymmetry $2(k+1)$ per degree of opposite signs.
- Shifted by $-\tfrac18\varepsilon^{abc}T_{abc}$, which is $+3/2$ for the left lane and $-3/2$ for the right, both give the Levi-Civita spectrum $\pm(m+3/2)$ with multiplicity $(m+1)(m+2)$ (Bär). Each lane's Dirac operator is the Levi-Civita one plus its axial-torsion coupling, the two chiralities the two signs.
- Each lane's two constant spinors are its zero modes, and under Levi-Civita they have eigenvalue $\pm3/2$: the Killing spinors, at Friedrich's bound.

**[reading] Toward the Dirac Lagrangian.**
- The kinetic term is the lane coframe, the spatial operator in a lane's frame has no connection term, and the lane's torsion enters only as the axial shift, opposite for the two chiralities.
- On $\mathbb R\times S^3$ that axial torsion is a timelike axial vector. On Weyl fermions it acts as a chiral chemical potential $\pm3/(2\ell)$: "helicity as the lanes' imbalance" in Dirac form. **[proposal]**
- Still needed: the rendered, tied version; the mass term as the lane coupling (r507's $\psi^T\varepsilon\eta$); the time direction from the selection.

## 8h. Total celestial space, the galaxy plane, the falloff, and galaxies indexed by the lanes (r511, Entries 838–839)

**[exact] The gnomonic extraction from the 3×3 object.**
- From $X\in L$ take the spotlight block $x=a+b\,(is_3)+N\,(is_2)+M\,s_1$ (r508's frame, $M$ the block's time, $\det x=a^2+b^2+N^2-M^2$). Then $G(X)=2x/\mathrm{tr}\,x-I$ is the block's traceless part over its half trace.
- $G$ is projective, $G(\lambda X)=G(X)$, so Law I(a)'s pair $X,-X$ lands on one point.
- On the Euclidean leaf ($M=i\tau$) it is the gnomonic chart from the unit: great circles go to straight lines, and $|G|=\tan r$.
- On the rendered block the same map is the Beltrami chart of the quadric $\det=\ell^2$, de Sitter space, whose geodesics it also sends to lines. $G_E=(b,N,\tau)/a$ and $G_L=(b,N,M)/a$ are Wick rotations of each other.

**[exact] Total celestial space: Plücker lines, chiral Bloch pairs, null twistors.**
- A ray's gnomonic line has Plücker coordinates $(e,m)=(x_0\vec w-w_0\vec x,\ \vec x\times\vec w)$, with $|e|^2+|m|^2=1$ and $e\cdot m=0$.
- The archive's two labels are $u=e-m$ and $v=e+m$. The sky direction $e$ is the symmetric part and the moment the antisymmetric part, with $|m|=\sin\delta$ and $u\cdot v=\cos2\delta$, $\delta$ the closest approach to the observer.
- Rays through the observer have $u=v$ (tied); lines at the gnomonic infinity have $u=-v$.
- With time, the light rays of the leaf spacetime $\mathbb R\times S^3$ are the null twistors $(a,b)$, $|a|=|b|$, with $n(t)a=e^{-it}b$.
  - The two labels are the Bloch vectors of the twistor's two halves: one Bloch sphere per chirality.
  - The relative phase of $b$ is the time offset.
  - The partner, $-n(t)=n(t-\pi)$, moves each light ray half a circuit along itself.
- So total celestial space is the space of the leaf's null twistors. **[literature]** The Einstein static universe covers compactified Minkowski space, and its isometries form the maximal compact subgroup $S(U(2)\times U(2))$ of $SU(2,2)$.

**[exact] Covariance and layering.**
- $SO(4)$ acts on a ray's labels by two independent chiral rotations.
- Layering by the sky direction (the archive's celestial space proper) has as layers pencils of parallel gnomonic lines, which meet at one point at infinity. Rotations about the observer keep it; moving the observer separates layered rays (in every trial; median 0.248).
- Layering by one chiral label has as layers families of Clifford parallels, pairwise skew: an elliptic linear congruence. Every element of $SO(4)$ keeps it, and the other chirality's $SU(2)$ moves rays inside a layer without moving the sky.
- A chiral readout shows an off-observer ray displaced by exactly its offset $\delta$ from its sky direction, the two chiralities on opposite sides. Below ℓ the two layerings agree to first order; at ℓ they differ by the Hopf twist.

**[proposal] What to keep (Entry 838).**
- Keep the layering, made chiral. Re-indexing galaxies then stays covariant under all of $SO(4)$, and the extra rotations become exactly re-indexing within a layer.
- The displacement $\delta$ at ℓ is the test between the two layerings.

**[exact] The galaxy's plane against the selected plane (Entry 839).**
- On the block, L's trace form is $Q=(\mathrm{tr}\,x)^2-\det x$; on the block's traceless directions $Q=-\det$.
- The selected plane P1 meets the block in $\{A,M\}$ (the unit direction and the block's time). P1's complement meets it in $\{b,N\}$, spacelike for det.
- The waist $S^3\cap J_0$, where the Euclidean leaf and the rendered block share real points, is a great sphere through the observer and a plane in its gnomonic chart.
  - Its tangent plane there is $\{b,N\}$, exactly the block's share of P1's complement.
  - Its normal is the block's time $M$, Wick-rotated.
- The tied, rendered rotations $x\mapsto gx(s_1gs_1)^{-1}$ fix the waist's two poles $\pm is_1$ and keep it.
- Take the selection's complex structure to be left multiplication by the pole. Then the archive's $Z(u,n)=\ell(\cosh u\,n+i\sinh u\,Jn)$ is the Einstein static universe with time at the observer along $-M$: the selection's real time and the leaf's normal are one block direction, real in the rendering and Wick-rotated on the leaf.
- The flavor permutation (r504) keeps $\{A,M\}$ real and turns $\{b,N\}$ a full quarter turn into the ortho.

**[proposal] Readings.**
- PG has two candidate disk planes, complementary inside the block:
  - $\{b,N\}$: spatial for the rendered det, real on both real forms, its normal the block's time Wick-rotated;
  - $\{A,M\}$: spatial for L's trace form, kept by the flavor permutation, which turns $\{b,N\}$ into the ortho.

  Which one a galaxy's disk follows is now a precise question.
- If disks follow the waist, the leaf's normal is the rendering's Euclidean time, and "lanes off the plane cannot come back together" reads as "the normal is imaginary time for the rendering".
- Translated from the author's entries quoted in §XXXIII.41:
  - "the planar variable direction gets set by their agreement direction" is $p_2=0$;
  - "the difference/odd information should give whether they exit the galaxy plane" is the drift below;
  - the Berry phase "pruning out tunnelling" is the next item.

**[exact] The falloff.**
- Along the normal from a galaxy centre the chiralities disagree most, $p_2=1$. Continued to imaginary distance τ, their relative Berry phase becomes $\Phi=2ip_2\tau$, so $|e^{i\Phi}|=e^{-2p_2\tau}$: the leaf's oscillating lane phase is a real exponential in the rendering, the form of tunnelling under a barrier.
- A uniformly uncertain tilt angle seen through the gnomonic chart (rate $=\gamma\tan\alpha$) is Cauchy-distributed, and the ensemble coherence $\langle e^{i\,{\rm rate}\,z}\rangle$ is exactly $e^{-\gamma|z|}$. A Gaussian spread of rates gives a Gaussian, a uniform spread a sinc. Only the gnomonic image of a uniform angle gives the pure exponential.

**[proposal] The "irreducible alignment-maker block" (Entry 839).**
- The scale $h=1/\gamma$ is the width of an irreducibly uncertain tilt, seen gnomonically. Within $|z|<h$ the coherence stays near one, so space remains three-dimensional within bounds; beyond, it decays.
- The deterministic Wick route gives the exponential's form with $h=\ell/(2p_2)$ per unit lane charge. That is too thick for disks if ℓ is the disk scale, so a thin disk needs the gnomonic dephasing or a smaller vertical scale.

**[exact] Galaxies indexed by the two chiral rotations.**
- A leaf rotation $x\mapsto ax-xb$, with $(a,b)\in\mathfrak{su}(2)\oplus\mathfrak{su}(2)$ (one generator per chirality), turns its two invariant planes at $|a|+|b|$ and $\big||a|-|b|\big|$.
- It has a fixed plane, a disk and its axis, exactly when $|a|=|b|$. It is isoclinic, one lane's Hopf flow with no plane singled out, when one generator vanishes. Re-indexing by $SO(4)$ keeps both rates.
- About an axis $k$, the rates $(a,b)$ split into the disk's rotation at $a+b$ and a drift of the whole disk along its normal at $a-b$. Per revolution the centre moves $2\pi\rho$ along the normal, $\rho=(a-b)/(a+b)$.

**[proposal] Disk to elliptical.** ρ is invariant under re-indexing: $\rho=0$ is a perfectly planar disk, and $\rho\to1$ is one lane alone, with no plane. The chiral imbalance of a galaxy's rotation is offered as a morphology index; it has not been compared with data.

## 8i. A naive quantum field in the full space (r512, Entry 840)

*For inferential clues only, as Entry 840 asks. Nothing here is a result the programme relies on.*

**[exact] Operators in the lanes' labels.**
- On $\mathbb R\times S^3$ (radius 1) the conformal scalar has frequency $n$ on the degree $n-1$ harmonics, $n^2$ of them. Under the two lanes these are $V_j\otimes V_j$, $j=(n-1)/2$, with equal Casimirs.
- So $\phi=\sum(a_{n,m_L,m_R}e^{-int}Y+{\rm h.c.})/\sqrt{2n}$, with one magnetic number per chirality. The partner acts on the $n$-th level as $(-1)^{n-1}$.

**[exact] The vacuum, and a caution for Law I(b).**
- The regularized vacuum energy on $S^3$ is $1/240$ per ℓ, a traceless radiation stress with energy density $1/(480\pi^2\ell^4)$.
- On $RP^3$ it is $-7/240$ for a field even across the partner and $+1/30$ for an odd one: together $1/240$, but neither is half of it.
- So Law I(b)'s factor ½ holds for local classical densities, not for the vacuum stress. How the field crosses the partner, the archive's charge-conjugation question, sets the vacuum's sign and size.

**[exact] The doubled leaf as the arena of analytic continuation.**
- $F(z)=1/(4\pi^2\det z)$ is holomorphic off the complex null cone. On the Euclidean form it is the Schwinger function $1/(4\pi^2|x|^2)$, and its real and imaginary parts solve the (4,4) wave equation of $G={\rm Re}\det$.
- It has no zeros on the tube $x-iy$ with $y$ future-timelike, whose boundary value is the Wightman function, and positive-frequency modes are bounded there.
- **[reading]** The spectral condition is holomorphy into the ortho. And $F(-z)=F(z)$: Jost's strong reflection, the partner of §8f.

**[exact] Kerr: horizon, ergosurface and the thermal identification** ($M=1$, $a=0.7$).
- The horizon generator $\chi=\partial_t+\Omega_H\partial_\varphi$ is null on the horizon, $\partial_t$ on the ergosurface.
- Inside the ergoregion only co-rotating directions are timelike, and the window of rates closes on $\Omega_H=0.204184$ at the horizon. This is the archive's finding that there both rows need co-rotating clocks (§XLIII.9(d)).
- Near the horizon $-g(\chi,\chi)=\kappa^2\rho^2$ in proper distance, with κ from the metric equal to the formula, 0.208309. So the Euclidean section is regular only with period $2\pi/\kappa$ in imaginary time along χ, and $T_H=0.033153$.
- **[reading]** The thermal identification $(t,\varphi)\to(t+i\beta,\varphi+i\beta\Omega_H)$ is a translation in the doubled leaf's ortho time–azimuth plane, along the horizon generator.
- **[literature]** Kerr has no stationary state regular on both horizons (Kay and Wald). Any PG version would have to differ through the doubled leaf's ortho clocks.

**[exact] The trace anomaly.**
- $\langle T\rangle=(cW^2-aE_4)/16\pi^2$ plus a scheme-dependent $\Box R$ term, with $(a,c)=(1/360,1/120)$ for a real scalar, $(11/360,1/20)$ for a Dirac fermion and $(31/180,1/10)$ for the Maxwell field.
- On the leaf $\mathbb R\times S^3$: ${\rm Riem}^2={\rm Ric}^2=12$ and $R^2=36$, so $E_4=0$ and $W^2=0$. The trace vanishes for every field, and the Casimir stress is traceless.
- On a Kerr leaf (Ricci-flat, its Kretschmann scalar $K$ checked from the metric against the closed form), $\langle T\rangle=(c-a)K/16\pi^2$: $K/2880\pi^2$ for a scalar, $7K/5760\pi^2$ for a Dirac fermion, $-13K/2880\pi^2$ for the Maxwell field.

**[reading] What gets easier, and what does not.**
- Easier:
  - the lanes label the modes;
  - the ortho carries the analyticity (positive energy) and the thermal period;
  - the partner is the strong reflection;
  - on the round leaf the trace anomaly vanishes, and the only trace comes from deformation, through Weyl curvature.
- Since local trace anomalies exist only in even dimensions, the 9-dimensional cubic leaf $\mathbb R\times SU(3)$ would have none; the four-dimensional anomaly appears only on extraction to the block. **[literature + reading]**
- Not easier: the vacuum's descent through the partner (above), and the choice of state in the ergoregion.

---

# Part B — Several spotlights, one metric (r499–r501)

## 9. Selection by several centrades

**One spotlight cannot select the ordinary plane; several can.**
- **Selection as stationarity (Entry 803) [exact].**
  - The reviewer's angle potential is the balanced-record cost, with $K=104$.
  - A rotradic variation $\delta\Pi=[K,\Pi]$ moves the rendering, with residue $\varepsilon(I-\Pi)K\Pi X+O(\varepsilon^2)$.
  - The sixteen rendering directions split as 8 + 8: the SU(2,1) orbit plus eight relative moduli. The twenty orientations split as 6 + 6 + 8.
- **Symmetric criticality [exact].**
  - All 28 contraction invariants of $B$ and $D$ are stationary at P1, and every transverse Hessian of them is indefinite.
  - They share one hidden boost.
  - Of the 13 invariant forms P1's isotropy allows, they span only 8.
- **One centrade [exact].** All of a centrade's own Hessians vanish on two ten-dimensional subspaces: the orbit plus half of the hidden boost. This is the reviewer's $K_1=0$.
- **Two centrades [exact/numerical].**
  - The common symmetry drops from 8 to 0, and P1 becomes an isolated shared stationary plane.
  - A four-dimensional common flat remains, so no strict minimum is possible.
- **Three generic centrades** share no plane, since $3\cdot8-2\cdot16=-8$.
- **Four or more agreeing centrades [numerical].**
  - Definite compromises exist. The smallest eigenvalue is $6.0\times10^{-3}$ with each centrade's own weights. With one shared action it is $2.1\times10^{-4}$, $2.1\times10^{-3}$ and $6.8\times10^{-3}$ for $N=4,6,8$.
  - Their real slices meet in exactly P1.
- **Entry 804 [exact].**
  - The Law I source is $\partial S_{\rm up}/\partial g$ at upstream stationarity (the envelope theorem).
  - An extracted metric imposes Einstein's equations only in the image of the extraction.
  - With the lapse supplied, the minisuperspace gives $3H^2=\rho+C/a^3$. Compare mimetic dark matter and unimodular gravity.
- **The response is collective [numerical].** At four agreeing centrades with their own weights (smallest eigenvalue $6.0\times10^{-3}$):
  - **Hops keep the plane.** The Lorentz pairs $\mathfrak{so}(3,1)\oplus\mathfrak{so}(1,3)$ fix P1 and close under brackets (12 dimensions), so the holonomy of a loop of hops still fixes the plane.
    - A hop applied to one centrade keeps P1 stationary at every size but changes the stiffness. In the direction tested, P1 is still a strict minimum at hop sizes 0.1 and 0.3 and no longer one at 1.0.
    - The same hop applied to all four is only a change of description.
  - **Renderings move it, nonlinearly.** Perturbing two centrades' cubics by $\varepsilon$ moves the plane linearly, with $|\phi|/\varepsilon=2.18$. The mixed difference is $\varepsilon^2c$ with $|c|=18.0$.
  - **It is collective.** One centrade's own part of the compromise has rank 8 of 16 and is indefinite. Weighting the fourth centrade by 1.5 changes the plane's response to the first by a relative 2.78.
  - So at the level of selection PG is *more* nonlinear than GR's field.

## 10. How general relativity puts several bodies into one metric, and why it is PG's algebra

**The sources add; the metric does not.**

| configuration | what adds | what does not |
|---|---|---|
| Majumdar–Papapetrou, $ds^2=-H^{-2}dt^2+H^2d\mathbf x^2$ | $H=1+\sum m_k/r_k$ | $g_{tt}=-H^{-2}$, with cross term $-6\phi_1\phi_2$ |
| extremal charged dust | $\nabla^2H=-4\pi\rho^*$, $\rho^*=\rho H^3$ | the proper density $\rho=-\nabla^2H/(4\pi H^3)$ |
| two uncharged static bodies (Weyl–Curzon) | $\psi=\psi_1+\psi_2$ | the base factor $\gamma_{12}=-4m_1m_2/d^2$ on the axis between them |
| $N$ bodies at first post-Newtonian order | $U$ | $g_{00}=-1+2U-2U^2$, plus three-body terms |

**[literature]** Several facts frame the comparison.
- Exact superposition happens only when the forces balance. Otherwise a static configuration needs a strut.
- The rotating extremal superpositions (Israel–Wilson–Perjés) are generically nakedly singular.
- Kinnersley's internal symmetry group of stationary Einstein–Maxwell theory is SU(2,1). The target space is $SU(2,1)/S[U(1,1)\times U(1)]$, with signature (2,2).

**[exact] It is PG's algebra.**
- The linear maps preserving $D$ form exactly $\mathfrak{su}(2,1)$ on $L$.
- The orbit of $-A/3$ is four-dimensional and lies on $4Q^3=27D^2$. $B$ restricted to it has signature (2,2).
- For $v=(1,\Phi,\mathcal E/2)$:
$$v^\dagger Jv=\mathrm{Re}\,\mathcal E+|\Phi|^2=F,\qquad B(dX,dX)=-\tfrac12G_{\rm Ernst},\qquad F=\frac1{2B(X,E_{31})} .$$
- The lapse is a pairing with a fixed null element. Complex conjugation is time reversal.
- $J$-null lines are ergosurfaces (horizons, for static holes), and $J$-negative lines are ergoregions.

Stationary Einstein–Maxwell theory, in PG's variables, reads
$$R_{ij}(h)=-2B(\partial_iX,\partial_jX),\qquad \nabla\cdot(M\nabla M)=0,\quad M=\tfrac I3-2X .$$

**[exact/numerical] Several bodies in $L$.**
- **Majumdar–Papapetrou:** $X=-A/3+HU+(HU)^2$, with $U^2=E_{13}$, $U^3=0$ and $F=H^{-2}$.
  - The cross term between two bodies is $2H_1H_2U^2$.
  - The superposition lives in the nilpotent $U$, and the nonlinearity in its square.
- **Israel–Wilson–Perjés:** $X=-A/3+[z=V]+[d=|V|^2]$, with $B(\partial X,\partial X)=0$, so the base is flat.
  - The response $d=|V|^2$ has the cross term $2\,\mathrm{Re}\,V_1\bar V_2$.
- **Charged dust:** $\nabla\cdot(M\nabla M)=8\pi\rho^*Y$, along a fixed nilpotent $Y$.
- **Static vacuum:** its line is non-null, with $B(dX,dX)=-(dF/F)^2/4\neq0$. Its stress curves the base.

## 11. What the quotient to the gravity base must become, and the hopscotch constraints

**The quotient.**
- **One spotlight.** $\mathcal B=\mathcal R/\langle A\rangle$, with the chain $8\to6\to4\to4$.
- **Many centrades [definition; literature].**
  - There is no common group to quotient by.
  - Law I's overlap conditions $f_{ij}A_i=A_jf_{ij}$ form a cocycle, and descent $f_{ij}^*h_j=h_i$ makes the result a **Riemannian foliation** (Reinhart, Haefliger).
  - The gravity base is its leaf space.
- **[exact] The twist enters squared.**
  - O'Neill's $A$ tensor gives $K_{\rm base}=K+3|A|^2$.
  - Two twists $F_1+F_2$ produce the cross term $-\tfrac32F_{1,ab}F_{2,ab}$.
- **[proposal] The target.** The quotient should output a pair $(h,X)$, with $X$ a harmonic map into an SU(2,1) orbit and $R_{ij}(h)=-2B(\partial_iX,\partial_jX)$.
- **[exact as a map; proposal as physics]** A field of renderings $g(x)$P1 carries the field $X(x)=g(x)(-A/3)g(x)^{-1}$ on the Ernst orbit.

**Consistency with the hopscotch constraints.**
- **Law I(b).** Gravity is one action, and several bodies are poles of one harmonic map.
- **Law I(a).** The Ernst line in $\mathbb C^{2,1}$ is not the event line in $\mathbb C^4$; the two must not be conflated. **[open]**
- **Hops.** The Lorentz pairs never move the selected plane but change its stiffness. A large hop can unselect P1. Global SU(2,1) moves are covariance, not gauge equivalence.
- **The archive's hopscotch numbers are reproduced:**
  - $1+\xi\zeta\,a\cdot m/3$;
  - $r/(r+2)$;
  - $r(r-1)/((r+2)(r+3))$.
- **The hops' reach.** Two agreeing centrades share no symmetry, yet hopping along one's symmetries and then the other's generates all of $\mathfrak{so}(4,4)$ (28).

**Dimensionality [numerical/proposal].**
- The agreeing structure is $\mathcal A=T/(K_1+K_2)$. With centrades' flat spaces of dimension 10 out of 16:

  | | one centrade | two | three |
  |---|---|---|---|
  | what every centrade retains | 6 | 0 | 0 |
  | what none sees | 10 | 4 | 0 |

- Hopscotch quotients by the Lie closure of the kernels, not their sum. Which-path dimensionality loss, hopscotch reach and the gravitational twist are three readings of one bracket.

---

# Part C — The wider action and the Machian background (r502–r503)

## 12. The wider action

The proposal is $S_{\rm total}=S_{\rm matter}+S_{\rm selection}+S_{\rm EH}$, varied over the whole localization structure, including Π.

**[exact] First-order response.**
- With $\delta\Pi=[K,\Pi]$:
  $$\delta H(v,w)=B(Ah_v,n_w)+B(Ah_w,n_v),\qquad A=(I-\Pi)K\Pi .$$
- At an ordinary configuration ($n_v=0$) the metric moves only at second order, $H\to H-\varepsilon^2B(Ah_v,Ah_w)$, with inertia at most (3,1).
- A change of plane reaches, at first order, none of the ten metric components at an ordinary configuration, all ten with generic residues, and four with a single residue.

**[exact] Gravity enters only through residues or τ.**
- Its contribution to the plane's stiffness is $\int\sqrt{-g}\,\tau^{ab}B(Ae_a,Ae_b)$, with $\tau=(G+\Lambda g)/8\pi G-T$.
- This vanishes wherever Einstein's equations hold.

**[numerical] What τ is.** With the lapse supplied, $a^3(3H^2-8\pi G\rho)$ is conserved (drift below $10^{-9}$). The invisible part is a conserved dust: the mimetic constant.

**[numerical] The Schur complement on four agreeing centrades.**
- Frozen 0.0993, correction 0.1618, relaxed −0.0625.
- With free orientations the agreeing arrangement is a saddle.

**[numerical] Fluctuations.**
- A hop leaves the minimized value unchanged but changes $\log\det K$: −43.33 at rest, −43.56 after a hop of 0.1, −44.55 after 0.3.
- The smallest stiffness reaches zero at hop size 0.436.
- The reviewer's formulas are confirmed:
  - $\det K=(w_1w_2)^8\prod\sin^2\alpha_j$;
  - the third-comparison cost $w\varepsilon^2/[2(1+w)]$.

**[numerical; negative] Stiffness is not yet inertia.**
- Over the twelve hop generators, 11 of 12 curvatures of $\log\det K$ are negative.
- No sign separates boosts from rotations.

## 13. The Entry 811 chapters, reproduced

- **Star trace.** $W(\mathrm P1)=-A/3$, and $W$ is equivariant on the orbit. Its derivative has rank 4 on the orbit and rank 6 on the full chart.
- **Exact pair.** $\det[O_1\,O_2]=764411904/130321$.
- **Transverse variation.** For the line $(H,1,b)$:
  $$B(dX,dX)=2\,dH\,db/n-(H\,db+b\,dH)^2/n^2,\qquad n=1+2Hb .$$
  Its variation in $b$ at $b=0$ gives Laplace's equation for $H$.
- **Distance weights are not harmonic.** The weighted mean satisfies $\Delta H^*=-2\nabla\log W\cdot\nabla H^*$; its Laplacian is −5/27 at the test point.
- **Real-form fit.** $C^*=\bar M^{-1/2}(\bar M^{1/2}M\bar M^{1/2})^{1/2}\bar M^{-1/2}$, with cost $(\|Z^TZ\|_*-w_\Sigma)/2$. All 160 rivals tested cost more; the fit's minimum is 4.4054, and the smallest rival excess is 0.204.
- **Several poles.**
  - $H=1+\sum(M_i/\ell)K_i$, with $K=\cos2\chi/\sin\chi$, satisfies $(\Delta_h+3k)(H-1)=0$.
  - It gives the collection's isotropic charged fluid exactly.
- **One pole.**
  - Enclosed charge $M\cos\chi(1+2\sin^2\chi)$.
  - $v^2=\mu(1/x+2x)/(1-4\mu x)$.
  - The radial self term is $\mu\sin\chi\cos2\chi$.
- **Corrections accepted.**
  - Null subspaces of indefinite forms are not kernels.
  - A Lorentzian leaf space needs more than finite holonomy.
  - Internal hops give O'Neill's bracket only with a connection; §6 now supplies a candidate connection.
  - Distance-weighted averaging is not harmonic.

## 14. The Machian background (Entries 815 and 819)

**[exact] The selection (Entry 815).**
- Minimizing $(\ell^2/2)\sum w|\dot n-\Omega n|^2$ gives $\Omega C+C\Omega=J$, and so $\Omega_{ij}=J_{ij}/(c_i+c_j)$.
- The selection is projective, as Law I(a) requires.
- Its flat limit is $\mathcal I\omega=L$. This is Barbour–Bertotti best matching, and with zero net angular momentum it is Newtonian (Lynden-Bell–Katz).

**[numerical] Against general relativity.**
- Inside a rotating shell, Thirring's fraction is $4GM/(3Rc^2)$. Gravity Probe B measured −37.2 ± 7.2 mas/yr, against GR's −39.2.
- **Mass weights are excluded:** doubling $R$ quadruples the dragging, where GR's halves.
- **Potential weights $m/r^3$** give Thirring's value exactly when $\sum_{\rm bg}Gm/(rc^2)=3/4$ (1.333156×10⁻⁴ against 1.333333×10⁻⁴).
- A galaxy's own share of its inertial background is then about $(4/3)(v/c)^2\approx6\times10^{-7}$.

**The reviewer's response.**
- Selection must include the whole scaffolding: with free orientations the compromise is a saddle.
- Under $w\propto m/r^3$ the factor $wr^2\propto m/r$ puts the potential inside the inertia. **[open]** Derive this weighting from the projective geometry itself.
- Same stress is not the same theory.
- $3\pi/8=2\cdot(3\pi/16)$; the origin of that factor of two is **[open]**.
- A galaxy may set the orientation of its background while contributing little to its strength. **[proposal]**

**Entry 819: the Machian background is one's own galaxy [the author's].**
- The reviewer's reading: each galaxy $A$ has its own stationary structure $S_A$, and other galaxies are other renderings, related by maps $T_{AB}$.
- **The tension [exact].** If a galaxy alone sets its background, staticity needs $GM_{\rm gal}/(c^2\ell)\sim1$, while $GM/(c^2\ell)\sim(v/c)^2\sim10^{-6}$. The reviewer's way out is scaffolding stiffness not proportional to rest mass. **[proposal; open]**
- **[numerical] The galaxy-local test (r503).**
  - With mass weights the selected background corotates with the disk: $\omega=v/(3h_R)=24.4$ km/s/kpc, about **5.2 mas/yr** (the Sun's orbit is 5.7 mas/yr). That is the size the frame tests probe.
  - Potential weights do not rescue it.
  - A non-rotating halo holding 50% of the mass gives 1.3 mas/yr; one holding 90% gives 0.08 mas/yr.
  - So the galaxy-local version must pick $\omega\approx0$ by zero net participating angular momentum.

## 15. ℓ and G (Entry 816), and a static leaf without tuning (Entry 817)

**[exact] ℓ and G.**
- The Einstein-static leaf on RP³ with dust and $\Lambda=1/\ell^2$ gives $\ell=4GM/(\pi c^2)$.
- G and ℓ enter only through $\mu=GM/(c^2\ell)$, so the selection can fix that number, not G and ℓ separately.
- Three normalizations disagree:

  | condition | $GM/(c^2\ell)$ | $\sum Gm/(rc^2)$ |
  |---|---|---|
  | Einstein static, tuned Λ | π/4 | 1 |
  | clock tension (cuscuton), no Λ | 3π/8 | 1.5 |
  | matching Thirring's dragging | 3π/16 | 0.75 |

- **Positivity.** Under a full mass budget, π/4 keeps $H\ge1-\pi/4>0$. 3π/8 does not: $H=-0.178$ at a point orthogonal to all poles.
- **The plateau.** $(v/c)^2=(3\pi/4)m/M$, so 200 km/s needs $m/M\approx1.89\times10^{-7}$.

**[exact] A static leaf from a clock field, with no Λ.**
- The action is $-\mu^2\int\sqrt{-g}\sqrt X$. Its stress is $-\mu^2\sqrt X(g_{ab}+u_au_b)$.
- Its field equation is $\nabla\cdot u=0$, which freezes $3\dot a/a$.
- The static leaf has $p=-\rho/3$ and $\ell=8GM/(3\pi c^2)$.
- It is the Λ = 0, H = 1 member of the collection's round-reference family at the level of the background stress; their actions and perturbation dynamics may differ.
- **Caveats.**
  - The clock violates the null energy condition.
  - A rotating flow has no scalar clock.
  - ℓ is still set by GM.

---

# Part D — Status and next steps

## 16. Status

| statement | status |
|---|---|
| $N(tI+X)=t^3-Qt+D$; $X\star Y$ the traceless Jordan product; $X\star X$ the traceless adjugate | exact |
| ladder $\mathfrak{su}(2,1)\subset\mathfrak{sl}(3,\mathbb C)\subset\mathfrak{str}\subset\mathfrak{su}(3,3)$ (8, 16, 17, 35); Killing (8,8), (18,17) | exact |
| $X\star X$ = spatial part of the special conformal field along $I$; $R_t$ compact (period π), inversion its quarter turn, $P$ its reflection | exact |
| cubic class $[N]$ as the counterpart of the conformal class; Hua's identity; rank-one light rays | exact |
| compatible metrics $h_u=-D^2\log N(u)$; a nine-component cubic conformal factor | exact |
| intrinsic torsion: metric 0, conformal 0, $[D]$ 152, $D$ 160, $[N]$ 180; Spencer (180,0,0) against (0,300,0) | exact |
| anisotropic strains trigger torsion (ranks 0, 0, 8, 8, 8, 8); the conformal class never | exact |
| two centrades leave no first-order-flat point (least 0.0043) | numerical |
| $X\star X$: $\theta\to-2\theta$, the flavor cycle on six patterns ($\cos3\theta=-\tfrac12$) | exact |
| plain eigenvalue cycle: 4 directions kept, 4 turned by 90° out of the real slice; P1's spacelike $V+U$ leaves | exact |
| the conveyor as a cubic Lorentz map (signed cycle, unit moved) | exact |
| cubic light rays stay rank one; rotations keep their trace $F$, boosts shift it; every path to the conveyor carries $e_2$ through $F=0$ (at $t=0.5342$ on the one-parameter path) | exact |
| the tilt keeps ordinary light rays null at every angle; quarter turn an anti-isometry, half turn the isometry $-1$ | exact |
| one spotlight foliates $J$ over $\mathbb R\times$ Ernst target; two do not (Frobenius; imperfect minimum) | exact / numerical |
| two spotlights' $\mathfrak{so}(4,2)$ generate $\mathfrak{su}(3,3)$; with a quadratic conformal group, nothing finite | exact |
| hopscotch: rotation at second order, metric change at third; three spotlights' boosts generate $\mathfrak{str}$ | numerical |
| ortho tilt = the archive's pairing; half turn = Law I(a)'s partner; centrade ⇒ Nijenhuis = Weyl = 0, Ricci free | exact (weights); the definition of centrade is the author's |
| lanes, closing rule and round leaf as instances of the cubic picture | proposal |
| galaxies as leaves of the one-spotlight foliation; redshift as the scale part | proposal; open |
| a spotlight's Peirce decomposition is scalar + spinor + Minkowski vector; a spinor squares to a null vector | exact |
| Koide's 2/3 is $Q=\tfrac32t^2$ (45° from the unit); its phase is the cubic invariant's angle | exact; 2/9 not derived |
| the Freudenthal quartic on 20 dimensions has symmetry exactly $\mathfrak{su}(3,3)$; its face is the cubic norm | exact; entropy reading literature + proposal |
| the Einstein–Hilbert term as a torsion term of the cubic class | exact on every group-shaped leaf, the complexified cubic leaf included (§8f); the cubic class's own intrinsic-torsion action open |
| cubic twistors: points = isotropic 3-planes in $\mathbb C^{3,3}$; null separation = intersection; null twistors = Minkowski blocks | exact |
| Klein correspondence lifted: Plücker pairing = $N(X-Y)$, antisymmetric (2×2: symmetric, hence $SU(2,2)\cong Spin(4,2)$); Plücker image = rank-one Freudenthal element | exact |
| $N(\alpha c+\psi+x)=\alpha\det x-\psi^\#\operatorname{adj}(x)\psi$; Weyl equation, masslessness, $\psi\psi^\#\propto p$ | exact (as algebra); the field-theory reading is a proposal |
| a Dirac mass; Grassmann spinors; the field theory on the quotient | open |
| a spotlight's phase: an automorphism, block and scalar neutral, the spinor charged; axial on the Dirac pair | exact |
| real slice = Majorana condition; second chirality independent only off the slice; the vector phase needs the block tilted | exact |
| anomalies: the real slice's Weyl spinor and the axial phase anomalous; the vector phase anomaly-free | exact (arithmetic) |
| neutrinos as real-slice (Majorana) spinors; the other handedness off the slice; the native phase hypercharge-like | proposal |
| the doubled leaf = a complexified spotlight block: (4,4), both rows Lorentzian, Norden pairing = $i$, tilt, Law I(a) partner | exact (linear level); the global map (piece 199) open |
| the same $i$ carries $J_1$ to $iJ_1$; the independent right-handed partner is the spinor's $iJ_1$ part | exact |
| Lorentzian real form: one $SL(2,\mathbb C)$, right tied to left; Euclidean real form = quaternions, round leaf, two independent $SU(2)$s = the two lanes | exact |
| lanes as the two chiralities; the right lane's loss of independence on the rendered block as right-handed weak isospin | proposal (graviweak-type) |
| $D$ on traceless 3×3 as the ladder's first new invariant; spacetime as a nested slice; 3 as the cap | exact; literature |
| each lane's torsion scalar $=-R$, no boundary term, on the leaf, the doubled leaf and the complexified cubic leaf with $-D^2\log N$ | exact |
| Law I(a): the lanes' joint symmetry = the centre = $\mathbb CZ\cap\mathcal Q$; the cube's version $\{X,\omega X,\omega^2X\}$ | exact (an equivalence of principles) |
| the partner on the rendered block is PT, reached only through the ortho; on spinors one lane gives $\gamma^5$ (Jost's strong reflection) | exact; literature |
| Law I(b): descent with ½; the doubled torsion scalar four times the intrinsic, the mixed parts locked by the Norden pairing; freezing unlocks | exact |
| Law I(c): the exchange is central ($i$), $E^2=A$, Einstein tensor kept, action flipped; the axial torsion as the handedness datum | exact |
| Berry connection = lane coframe, Berry curvature = lane torsion; precession from the torsion | exact |
| $\Phi=2p_2t$ is the chiralities' relative Berry phase; the disk is where the chiral labels agree | exact |
| each lane's Dirac operator = Levi-Civita minus its axial torsion ($\pm3/2$); its zero modes are the Killing spinors | exact |
| total celestial space = the leaf's null twistors; labels $u=e-m$, $v=e+m$ | exact |
| chiral layering is $SO(4)$-covariant; sky-direction layering only about the observer | exact |
| keep the layering, made chiral | proposal |
| P1 ∩ block $=\{A,M\}$; complement ∩ block $=\{b,N\}$, the waist's tangent plane; its normal the block's time, Wick-rotated | exact |
| galaxy disks along the waist, or along $\{A,M\}$ | proposal |
| exponential falloff: the Wick-continued relative Berry phase; gnomonic (Cauchy) dephasing | exact as mechanisms; proposal as the falloff |
| galaxy morphology index $\rho=(a-b)/(a+b)$ from the two chiral rotation rates | exact kinematics; proposal as morphology |
| naive QFT: modes in lane labels; the doubled leaf as the analytic-continuation arena; the Hawking period as an ortho translation; the leaf anomaly-free | exact; reading |
| the vacuum stress does not descend with Law I(b)'s factor ½ | exact |
| Parts B and C: as in their own sections (selection by four centrades; Kinnersley's SU(2,1) in $L$; wider action; Machian weights; ℓ and G; static leaf; galaxy-local test) | as tagged there |

## 17. Open problems and next steps

1. **The cubic field theory.** Write an action for a field of cubic classes (with a unit field) whose canonical connection has minimal torsion. Test whether the imperfect-minimum residual sources the Ricci part.
2. **The adjustment connection.** Make the rotradic adjustment a connection with values in the structure algebra or in $\mathfrak{su}(3,3)$. Decide the constraint on its curvature (boost part tied to matter?) and compute the holonomy of the archive's hopscotch loops.
3. **Centrades.** Test the quarter-turn condition on concrete geometries:
   - the center of a static star;
   - Kerr's axis and equator, where the transverse Nijenhuis tensor ∝ sin 2σ vanishes;
   - the Majumdar–Papapetrou poles.
4. **The flavor cycle in spacetime.** Follow the quarter-turned direction ($V+U$) through Law I's closing. Decide whether $iL$ is ortho, and what a flavor change does to a leaf observer.
5. **Lanes in $\mathfrak{su}(3,3)$.** Compute the maximal compact subalgebra of a spotlight's $\mathfrak{so}(4,2)$ inside $\mathfrak{su}(3,3)$, identify the two Hopf fields, and express §XL.7's relative transport as a one-parameter subgroup.
6. **The galaxy moduli.** Put a metric on $\mathbb R\times$ Ernst target, compute the scale part of the structure-group element relating two leaves, and test it for linearity with separation.
7. **What else the 3×3 carries.**
   - Write the torsion-squared action of the cubic class and compare it with the teleparallel equivalent of GR on the quotient. (§8f did this on group-shaped leaves; what remains is the general invariant action on the cubic class's 180 intrinsic-torsion components, and its restriction to a spotlight's leaf.)
   - Test whether the Freudenthal quartic of a Kerr–Newman configuration's charges matches its entropy.
   - Put spinor fields on the blocks' $J_1$.
   - Find the second Weyl spinor for a Dirac mass (the ortho copy, or another spotlight's $J_1$), and test which gives a Lorentz-invariant mass coupling.
   - Write the Weyl action on a block with the derivative in the vector slot, and carry it to the quotient.
   - Decide whether $iJ_1$ is the archive's ortho rendering, and reconcile it with Part XXIII's local $\ell_R$.
   - Find the anomaly-free combination of spotlights' phases, and test whether any combination is $T_3+Y/2$-shaped.
   - Carry the block identification of §8e from the linear level to the archive's curved leaf (piece 199), and see where the leaf's time sits relative to the block's.
   - Decide between the two options for the right-handed electron (§8e), and test the lanes-as-chiralities reading against the archive's helicity results (Part XLI).
   - Find a reason for Law I(a)'s principle — why gravitational identity should be the lanes' joint symmetry — or show that it is a choice (§8f).
   - Build the rendered (tied) Dirac operator from the lanes, with the mass as the lane coupling (§8g).
   - Test chiral against sky-direction layering by the Hopf twist at ℓ (§8h).
   - Decide which block plane galaxy disks follow; compute a vertical profile from the gnomonic dephasing with $h$ set by the tilt width; compare ρ with measured rotation-to-dispersion ratios (§8h).
   - Settle how fields cross the partner (even, odd or charge-conjugated), using the vacuum energy as the discriminator (§8i).
8. **From Part C:**
   - a projectively intrinsic weighting law (dragging, staticity, ℓ and G from one distribution);
   - the factor of two;
   - the clock from the real-form fit;
   - relational terms for inertia;
   - zero net participating angular momentum for the galaxy-local hypothesis.
9. **From Part B:**
   - centrades on a 3-space with distance weights;
   - whether $X(x)=g(x)(-A/3)g(x)^{-1}$ is harmonic;
   - the Ernst line against Law I(a)'s event line.
10. **Send `calcs_r499`–`calcs_r512` to the reviewer.**

---

## References

**The cubic structure**
- K. McCrimmon, *A Taste of Jordan Algebras* (Springer, 2004): cubic norm structures, the sharp map, $x^{\sharp\sharp}=N(x)x$, Peirce decompositions.
- M. Koecher, *The Minnesota Notes on Jordan Algebras and Their Applications*, Lecture Notes in Mathematics 1710 (Springer, 1999): the conformal (Kantor–Koecher–Tits) construction.
- M. Günaydin, G. Sierra and P. K. Townsend, *Nucl. Phys. B* **242** (1984) 244: the 3×3 Jordan algebras and their conformal groups, including $SU(3,3)$.
- A. Čap and J. Slovák, *Parabolic Geometries I* (AMS, 2009): harmonic curvature as the complete obstruction to local flatness.

**What else the 3×3 carries (§8b)**
- C. A. Brannen, "The Lepton Masses" (2006).
- L. Borsten, D. Dahanayake, M. J. Duff and W. Rubens, "Black holes admitting a Freudenthal dual", arXiv:0903.5517.
- L. Borsten et al., "Small Orbits", arXiv:1108.0424, *Phys. Rev. D* **85** (2012) 086002.
- "Octonionic Magical Supergravity, Niemeier Lattices, and Exceptional and Hilbert Modular Forms", arXiv:2209.05004.
- "Teleparallel Gravity: From Theory to Cosmology", arXiv:2106.13793.
- M. Dubois-Violette, *Nucl. Phys. B* **912** (2016) 426.
- M. Dubois-Violette and I. Todorov, *Nucl. Phys. B* **938** (2019) 751.
- L. Boyle, arXiv:2006.16265.
- J. C. Baez, E. Bokor and L. Boyle, arXiv:2607.10833.
- "Sedenions, Clifford Algebras, and Three Fermion Generations: A Focused Review", arXiv:2609.10569.

- R. Penrose and W. Rindler, *Spinors and Space-Time*, vols. 1–2 (Cambridge University Press, 1984, 1986).
- R. Jost, "Eine Bemerkung zum CTP-Theorem", *Helv. Phys. Acta* **30** (1957) 409.
- O. W. Greenberg, "Why is CPT fundamental?", *Found. Phys.* **36** (2006) 1535; arXiv:hep-ph/0309309.
- R. F. Streater and A. S. Wightman, *PCT, Spin and Statistics, and All That* (Benjamin, 1964).
- R. Aldrovandi and J. G. Pereira, *Teleparallel Gravity: An Introduction* (Springer, 2013).
- M. V. Berry, "Quantal phase factors accompanying adiabatic changes", *Proc. R. Soc. Lond. A* **392** (1984) 45.
- T. Fukui, Y. Hatsugai and H. Suzuki, *J. Phys. Soc. Jpn.* **74** (2005) 1674.
- C. Bär, "The Dirac operator on space forms of positive curvature", *J. Math. Soc. Japan* **48** (1996) 69.
- T. Friedrich, *Math. Nachr.* **97** (1980) 117.
- H. Gluck and F. W. Warner, "Great circle fibrations of the three-sphere", *Duke Math. J.* **50** (1983) 107.
- M. J. Duff, "Twenty years of the Weyl anomaly", *Class. Quantum Grav.* **11** (1994) 1387.
- L. H. Ford, "Quantum vacuum energy in general relativity", *Phys. Rev. D* **11** (1975) 3370.
- G. W. Gibbons and S. W. Hawking, "Action integrals and partition functions in quantum gravity", *Phys. Rev. D* **15** (1977) 2752.
- B. S. Kay and R. M. Wald, *Phys. Rep.* **207** (1991) 49.

**Several spotlights (Part B)**
- W. Kinnersley, *J. Math. Phys.* **14** (1973) 651; **18** (1977) 1529.
- F. J. Ernst, *Phys. Rev.* **168** (1968) 1415.
- S. D. Majumdar, *Phys. Rev.* **72** (1947) 390.
- A. Papapetrou, *Proc. R. Irish Acad. A* **51** (1947) 191.
- W. Israel and G. A. Wilson, *J. Math. Phys.* **13** (1972) 865.
- Z. Perjés, *Phys. Rev. Lett.* **27** (1971) 1668.
- J. B. Hartle and S. W. Hawking, *Commun. Math. Phys.* **26** (1972) 87.
- A. Einstein, L. Infeld and B. Hoffmann, *Ann. Math.* **39** (1938) 65.
- B. O'Neill, *Michigan Math. J.* **13** (1966) 459.
- B. Reinhart, *Ann. of Math.* **69** (1959) 119.
- A. Haefliger, *Ann. Scuola Norm. Sup. Pisa* **16** (1962) 367.
- M. Henneaux and C. Teitelboim, *Phys. Lett. B* **222** (1989) 195.

**The Machian background (Part C)**
- H. Thirring (1918).
- D. R. Brill and J. M. Cohen, *Phys. Rev.* **143** (1966) 1011.
- C. W. F. Everitt et al., *Phys. Rev. Lett.* **106** (2011) 221101.
- J. Barbour and B. Bertotti (1982).
- D. Lynden-Bell and J. Katz, arXiv:astro-ph/9509158.
- N. Afshordi, D. J. H. Chung and G. Geshnizjani, arXiv:hep-th/0609150.
- A. H. Chamseddine and V. Mukhanov, *JHEP* **11** (2013) 135.
- B. Bertotti, I. Ciufolini and P. L. Bender, *Phys. Rev. Lett.* **58** (1987) 1062.
- arXiv:2105.05337.

*Calculations: `calcs_r499/` to `calcs_r512/`. The archive sections cited are those of v46.2.*
