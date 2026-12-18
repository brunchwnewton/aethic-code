# Kerr–Newman on the leaf: provenance of a construction

**Notation in this reading edition · Entry 782.** $\mathbb G_\lambda=\lambda\mathbb G_1+(1-\lambda)\mathbb G_0$. The derived contrast $\varpi=2\lambda-1$ is used in earlier radial formulas, comparisons, thresholds and differentiation tests. A zero contrast means $\mathbb G_{1/2}$. All metric labels follow the new convention. This is a notation edit of an earlier model, including any quoted equations. [Index key](Spindles-782.html#weights).


*Projective Gravity working note · Ajax Benander · 16 December 2026*

---

## In brief

Ajax Benander's Projective Gravity (PG) takes the spatial universe to be a finite round "leaf": a three-sphere of radius ℓ, held static by matter and a cosmological term. Over two days of work, 15–16 December 2026, a rotating, charged black-hole geometry was built on that leaf from a single object: the **complexified separation** between a point of the leaf and a complex source point. Nobody edited the Kerr–Newman formulas by hand; the geometry came out of that one object.

The spacetime that results is a known exact solution of general relativity, a special case of a family found by Marc Mars in 2001. What is new is the route to it, and above all what the route exposed at its end.

**The highlight is the equal-footing construction (Entry 713).** Benander proposed that the body's own complex angle Z and the observer's complex position ζ be treated as the same kind of object, with an exchange between them. The result: a single symmetric comparison of two complex arguments assembles the whole metric. The **horizon** appears when the position is flattened to its real part, and the **ergosurface** when the source is. Developed further in calculation round r492, that comparison turns out to be the overlap of two light rays, built from two-component spinors. At one distinguished value of its single parameter it equals the quantum disagreement probability between the two spinors.

The exchange is realized exactly in an eight-dimensional geometry that carries both objects. That geometry has a **double Kerr–Schild form** (Entry 716): two orthogonal null directions, one per complex object, deformed by a single common profile. In each four-dimensional sector, the horizon of one is the ergosurface of the other.

Benander then placed this eight-dimensional geometry as PG's **post-resolve space with its ortho extrusion intact** (Entry 717). Its two null channels form an ordinary–ortho doublet acted on by Pauli operators. Inside the ergosphere the null directions must mix the two sectors, and the ergoregion is exactly where both sectors admit timelike directions, but only rotating ones. A proposed Boltzmannian feedback makes sub-extremality the price of sharing a world: in that model, extremality corresponds to a pure two-component state.

This note records how the construction was reached, step by step and with credit, and lays out its mathematics in enough detail to be checked.

---

## Background: the leaf

PG's static background is the Einstein static universe,

> ds² = −dt² + ℓ² dΩ₃²,  with Λ = 1/ℓ² and a uniform dust density ρ₀ = 1/(4πℓ²)

in units G = c = 1. The leaf is the three-sphere of radius ℓ. In PG's projective version, antipodal points are identified. Two coordinates recur below:

- the **leaf angle** σ, the angular distance from a chosen point;
- the **gnomonic radius** R = ℓ tan σ, which runs to infinity at the quarter-turn σ = π/2.

The total background mass of the leaf is M_c = 2π²ℓ³ρ₀ = πℓ/2.

A useful picture: on a sphere, light rays leaving a point spread, then reconverge at the antipode. Benander's starting intuition was that a black hole should be understood through that reconvergence, rather than as a flat-space object pasted onto a curved background.

---

## Part I: Building the geometry

Entry times are Benander's local times.

### 1. The question (Entry 691, Dec 15, 3:20 PM)

Kerr–Newman should come out as a *residue* of something deeper, tied to light paths reconverging on the leaf. The background and the body would be the symmetric and antisymmetric outputs of one structure, rather than a gravitational term stuck onto a flat background.

### 2. The sine–cosine closing (reply to Entry 691; Entry 692, 4:46 PM)

ChatGPT found that the leaf's ray-deviation (Jacobi) equation admits a twisted pair of solutions,

> ℓ sin(s/ℓ) I ± b cos(s/ℓ) J,

where J is a quarter-turn in the plane transverse to the ray. As ℓ → ∞ this becomes the local optical structure of Kerr's light rays, with b playing the role of the rotation parameter. Benander asked whether Kerr could be rebuilt by taking this form literally.

### 3. The complex source point (reply to Entry 692; Entry 693, 5:10 PM)

ChatGPT displaced a point of the leaf by an imaginary rotation,

> P = ℓ (cosh η, 0, 0, −i sinh η),  still satisfying P·P = ℓ²,

and defined the complex separation ζ of a leaf point X from it by

> cos ζ = X·P / ℓ².

The potential G = cot ζ / ℓ is exactly harmonic on the leaf. As ℓ → ∞ it becomes the classic complex-shift potential behind Kerr (Appell 1887; Newman–Janis 1965). Its singular set is a ring of radius ℓ tanh η, the leaf version of Kerr's ring singularity. Benander recognized it as the "complexified leaf separation" he had been intuiting for months.

### 4. One function, three roles (Entries 694–695)

ChatGPT and Claude each found that the same function plays three roles:

- **Potential.** G = cot ζ/ℓ is harmonic.
- **Closing.** G is the logarithmic derivative of the sine–cosine closing, G = ∂_σ Z(σ)/Z(σ) with Z(σ) = ℓ sin(σ/ℓ) + i b cos(σ/ℓ), in adapted coordinates.
- **Optics.** The complex distance L = ℓζ is a complex eikonal, ∇L·∇L = 1, with ∇²L = 2G.

Asked whether the metric itself could be written (Entry 695), Claude proposed a Kerr–Schild form on the static leaf,

> g = −dt² + ℓ² dΩ₃² + 2H k ⊗ k,  k = dt + n,

with the field of light rays n as the open piece. ChatGPT built n from the real and imaginary parts of ∇ζ. Claude verified numerically that these rays are geodesic and shear-free, that their complex optical scalar is exactly the seed G, and that in flat space they are Kerr's principal null rays.

Claude also found an even version of the seed that respects the projective leaf's antipodal identification, F(w) = w·arcsin w / √(1 − w²). It costs a uniform compensating background, since ∇²F = 2/ℓ². On request (Entry 698), Claude drew orbit figures near the mass and across the leaf.

### 5. What Law I requires (Entries 696, 699–701)

Benander asked whether the rotrade could hide the degrees of freedom that break Law I. ChatGPT computed the non-rotating source the field equations require, and Claude the rotating one. For the uncharged geometry it is a perfect fluid at rest:

> p = H/(4πℓ²),  ρ = (1 − 3H)/(4πℓ²),  so ρ + 3p = 1/(4πℓ²), unchanged from the background.

The background responds to the body, but invisibly to the active gravitational density ρ + 3p. At zero rotation this is Vaidya's 1977 "Kerr metric in cosmological background". The lesson recorded for PG: eliminated degrees of freedom have to keep their stress in Law I rather than be deleted.

### 6. Explicit form, horizons and orbits (Entry 702)

ChatGPT wrote the metric in coordinates adapted to the separation, with horizons and circular orbits. Claude confirmed these against the earlier construction (round r489):

- **Horizons** are the roots of a quadratic in the gnomonic radius.
- **ISCO.** Without rotation or charge, the innermost stable circular orbit sits at exactly R = 6M for every leaf radius. The flat-space value survives unchanged once it is measured in PG's gnomonic radius.
- **Edge speed.** The circular-orbit speed at the far edge of the leaf satisfies V² = 4M/(πℓ) = 2M/M_c. That is twice the body's share of the leaf's background mass.
- **Charge needs compensation, spin does not.** On a closed leaf the field lines of a net charge have nowhere to go, so a charge needs compensating elsewhere. Spin does not.

### 7. Charge (reply to Entry 709, Dec 16)

ChatGPT corrected the charge term at finite radius. In units ℓ = 1, with m = M/ℓ and q = Q/ℓ, the profile is

> 2H = 2m Re C + q² (1 − |C|²) = (m sin 2σ − q² cos 2σ) / |sin ζ|²,  C = cot ζ,

with electromagnetic potential A = −q Re(C) k. ChatGPT identified the result as a special case of Mars's Wahlquist–Newman family and gave an explicit form of the metric. Claude checked the following:

- **Field equations.** The corrected profile satisfies the Einstein–Maxwell equations with the fluid source, R_ab − E_ab = 2(ξ_a ξ_b + f g_ab), R = 6f, for both orientations of the rays.
- **The earlier profile fails.** The profile used before the correction, q²/|sin ζ|², does not satisfy these equations: the residual is of order 0.2.
- **The explicit form (new in r492).** The form given in the reply to Entry 713 independently satisfies the same equations. At matched values of ζ it has the same Kretschmann invariant and the same Killing norm as the Kerr–Schild form, to finite-difference accuracy.

So the coordinate map to Mars's form, open in the earlier version of this note, is now confirmed at the level of these invariants.

### 8. Extremality as agreement (Entries 711–712)

Benander had earlier read Reissner–Nordström extremality as an arithmetic–geometric-mean statement: M = (x + y)/2 and Q² = xy, so M ≥ Q with equality when x = y. He asked to extend this to the leaf. The horizon function is

> V = A sin²σ + B cos²σ − m sin 2σ,  with A = cosh²η − q², B = sinh²η + q².

ChatGPT found three readings of it.

- **AM–GM form.** V = 0 exactly when m = (A tan σ + B cot σ)/2. The two terms have a position-independent product AB, so a horizon exists only when m ≥ m\* = √(AB).
- **Complex source angle.** With Z = arcsin q + iη, m\* = ½|sin 2Z|. The bound becomes M² ≥ a² + Q² + (a⁴ − Q⁴)/ℓ² exactly, with a = ℓ sinh η. That is Kerr–Newman's bound plus a leaf correction.
- **Agreement probability.** In general V = cosh 2η · sin²(σ − σ\*) − (m − m\*) sin 2σ, where tan σ\* = |tan Z|. At extremality the horizon function is cosh 2η · sin²(σ − σ\*), the form of PG's foundational disagreement probability.

Benander then proposed treating Z, not m and q, as fundamental (Entry 712).

---

## Part II: The centerpiece, equal footing (Entry 713)

### The proposal (Entry 713, Dec 16, 3:28 PM)

By this point the construction had two complex angles doing different jobs:

| | **ζ = σ + iy** | **Z = α + iη** |
|---|---|---|
| Real part | position on the leaf | charge angle, q = sin α |
| Imaginary part | transverse position tied to rotation | imaginary displacement of the source, a/ℓ = sinh η |
| Conventional role | where you are | what the body is |

The two are linked: sinh y = −sinh η cos θ, where θ is the polar angle from the rotation axis.

Benander's proposal was to put the two on **equal footing**. Both would be the same kind of upstream object, with an automorphism exchanging them. The difference between "where you are" and "what the body is" would then be an *output* of the closing, not an input. ChatGPT's reply made this precise, and Claude developed it further in round r492.

### The first symmetric comparison: horizons as separated readings

For any complex argument X, write

> S_X = |sin X|²,  A_X = |cos X|²,  m\*(X) = ½|sin 2X|,  u_X = log|tan X|.

ChatGPT extended the horizon function to a comparison of two complex arguments, symmetric under X ↔ Y:

> R_χ(X, Y) = S_X A_Y + A_X S_Y − 2 m\*(X) m\*(Y) cosh χ = 2 m\*(X) m\*(Y) [cosh(u_X − u_Y) − cosh χ],

where χ measures how far the mass exceeds the extremal value: m = m\*(Z) cosh χ. The horizon function is the comparison of the *flattened* position with the source, V = R_χ(Re ζ, Z). The horizon condition therefore becomes

> |u_σ − u_Z| = χ.

- **Extremality** is exact agreement of two radial readings.
- **Non-extremality** is a separation between them.
- **The two horizons** are the two signs of that separation.

At χ = 0 the comparison is the smallest disagreement reachable by adjusting the relative phase of two complex contributions:

> R₀(X, Y) = min over δ of |sin X cos Y − e^{iδ} cos X sin Y|².

### The single symmetric comparison: horizon and ergosurface from one law

ChatGPT then found a second comparison that carries more. Fix

> ϖ = 2m / sin 2α,  so m = ϖ sin α cos α,

and define, for two complex arguments,

> D_ϖ(X, Y) = |sin X cos Y|² + |cos X sin Y|² − 2ϖ Re[ sin X cos Y · conj(cos X sin Y) ].

It is symmetric under X ↔ Y. At ϖ = 1 it is simply D₁(X, Y) = |sin(X − Y)|². Writing Π for "take the real part" (flattening):

> **V = D_ϖ(Πζ, Z)**  (horizon function)
> **N = D_ϖ(ζ, ΠZ)**  (stationary-limit function, whose zero is the ergosurface)

**The two causal surfaces of a rotating black hole arise by flattening opposite members of one comparison.**

| Reading | Flattened | Left complex | Its zero is |
|---|---|---|---|
| V | position ζ | source Z | the Killing horizon |
| N | source Z | position ζ | the ergosurface |

Explicitly, with K_ϖ = sin²(σ − α) − ½(ϖ − 1) sin 2σ sin 2α,

> V = K_ϖ + sinh²η,  N = K_ϖ + sinh²y,  V − N = sinh²η sin²θ.

The difference V − N is exactly the angular function of the rotating metric. What separates the horizon from the ergosurface is how much imaginary structure survives in each reading.

### The whole metric from one comparison

The same comparison assembles every coefficient of the metric. In units ℓ = 1, with k = dτ + sinh²y dφ and a horizon-regular form adapted from Mars, the metric is

> ds² = 2k dσ − (V/S) k² + S [ dy²/U + U (dφ − k/S)² ],

with

> S = D_ϖ(ζ, 0),  V = D_ϖ(Πζ, Z),  N = D_ϖ(ζ, ΠZ),  U = V − N,  sinh²y = D_ϖ(ζ, 0) − D_ϖ(Πζ, 0).

The Kerr–Schild profile is

> 2H = 1 − D_ϖ(ζ, ΠZ) / D_ϖ(ζ, 0).

Mass and charge no longer appear in the gravitational profile. In their place are two complex arguments, one comparison law, and the choice of which argument is flattened. (Round r492 confirms this form solves the Einstein–Maxwell–fluid equations and is the same spacetime as the Kerr–Schild construction; see Part I, step 7.)

### The exchange, and the symmetric and antisymmetric parts

Exchanging Z and ζ with ϖ fixed swaps the two readings and reverses the angular function:

> V ↔ N,  U → −U.

Split the two functions into symmetric and antisymmetric parts:

> 𝒮 = K_ϖ + ½(sinh²η + sinh²y),  𝒜 = ½(sinh²η − sinh²y),  V = 𝒮 + 𝒜,  N = 𝒮 − 𝒜.

The exchange fixes 𝒮 and flips 𝒜. This is an exact version, for the two causal surfaces, of what Benander asked for in Entries 691 and 707–708: background and body as symmetric and antisymmetric readings of one structure. The ergoregion (V > 0, N < 0) is exactly where the antisymmetric part outweighs the symmetric one, |𝒮| < 𝒜.

| Region | V | N | The two readings |
|---|---|---|---|
| Ordinary exterior | + | + | agree in sign |
| Ergosurface | + | 0 | first threshold |
| Ergoregion | + | − | opposite signs |
| Outer horizon | 0 | − | second threshold |
| Just inside a non-degenerate horizon | − | − | agree again |

### The log-gnomonic cylinder

Take the complex gnomonic logarithm W(X) = log tan X = u_X + i v_X. Its real part is a radial coordinate and its imaginary part a phase. The whole comparison becomes

> D_ϖ(X, Y) / (2 m\*(X) m\*(Y)) = cosh(u_X − u_Y) − ϖ cos(v_X − v_Y).

This is one comparison between two points on a cylinder: a non-compact hyperbolic direction, a compact phase direction, an exact exchange symmetry and one parameter. The extremality relation reads cosh χ = ϖ cos v_Z. The separation of the two horizons is tied directly to the phase of the source's complex gnomonic coordinate.

### The eight-dimensional exchange geometry

Within one spacetime the exchange cannot be an ordinary coordinate change: Z is fixed while ζ varies, and the exchange flips the sign of U. ChatGPT therefore let both objects vary before any physical leaf is selected. (Benander later placed this geometry as the post-resolve space with its ortho directions intact; see Part III.) It gave each its own time and azimuth, X = x + iy with (τ_X, φ_X) and Y = p + iv with (τ_Y, φ_Y), and set

> 𝔾 = g_{X|Y} + g_{Y|X},

where g_{X|Y} is the four-dimensional metric with X as position and Y as source.

- **Exchange.** The swap (X, τ_X, φ_X) ↔ (Y, τ_Y, φ_Y) is an involutive isometry of 𝔾.
- **Recovering the spacetime.** Holding one set of coordinates fixed gives back the physical metric.
- **Signature.** The geometry has split signature (4, 4).
- **A totally null plane.** The two radial directions ∂_x and ∂_p are each null, mutually orthogonal and affinely geodesic. Together they span a totally null plane, which cannot exist in a spacetime with only one time.

Round r492 confirmed all of these on 200 random points. The construction is a mathematical existence example with its symmetry built in. Its field equations, its dimension, and how the Lorentzian sector would be selected have not been derived.

ChatGPT reported checking its own identities independently on 5,000 numerical examples; r492 repeated them on 5,000 more.

### The double Kerr–Schild form (Entry 716, Dec 16, 4:16 PM)

Benander asked how the full eight-dimensional metric would be written with its null directions, and whether it admits a form like the standard one with the 2H term. ChatGPT's answer was yes, in two ways.

**Two sectors, built the same way.** The ordinary sector carries ζ = σ + iy with coordinates (τ, σ, y, φ). The complementary sector carries Z = α + iη with (τ̃, α, η, φ̃). Each has a null one-form, and the two are built identically:

> k = dτ + sinh²y dφ,  k̃ = dτ̃ + sinh²η dφ̃.

Neither is intrinsically the source's or the position's.

**The double Kerr–Schild metric.** With S_ζ = |sin ζ|², S_Z = |sin Z|² and U = sinh²η − sinh²y, the metric is

> 𝔾 = Ḡ + 2H k⊗k + 2H̃ k̃⊗k̃,

with the two profiles

> 2H = [ (ϖ/2) sin 2α sin 2σ − sin²α cos 2σ ] / |sin ζ|²,
> 2H̃ = [ (ϖ/2) sin 2σ sin 2α − sin²σ cos 2α ] / |sin Z|².

The ordinary sector reads q = sin α and m = (ϖ/2) sin 2α. The complementary sector reads q̃ = sin σ and m̃ = (ϖ/2) sin 2σ. **The observer's radial position plays the role of the complementary sector's charge and mass, and conversely.**

**The background.** Write β = dσ − U dφ, β̃ = dα + U dφ̃, T = k − β and T̃ = k̃ − β̃. Then

> Ḡ = −T² + β² + S_ζ (dy²/U + U dφ²) − T̃² + β̃² − S_Z (dη²/U + U dφ̃²).

The background is already relational, since its coefficients depend on both sectors. It does not depend on ϖ.

**The comparison form.** In the language of Entry 713, the whole metric is

> 𝔾 = 2k dσ − (V/S_ζ) k² + S_ζ [ dy²/U + U (dφ − k/S_ζ)² ]
>   + 2k̃ dα − (N/S_Z) k̃² − S_Z [ dη²/U + U (dφ̃ − k̃/S_Z)² ].

The exchange ζ ↔ Z, τ ↔ τ̃, φ ↔ φ̃ sends k ↔ k̃, V ↔ N, S_ζ ↔ S_Z and U → −U. Every term goes to its counterpart, so 𝔾 is invariant. This is the metric-level form of the automorphism Benander asked for in Entry 713.

**The doubled null frame.** Raising k and k̃ with the full metric gives exactly the two radial coordinate vectors,

> K = ∂_σ,  K̃ = ∂_α.

These two vectors are:
- null and orthogonal to each other;
- commuting;
- affinely geodesic.

Every combination aK + bK̃ is null. Each has a null partner:

> L = (sin²σ ∂_τ + ½V ∂_σ + ∂_φ) / S_ζ,  L̃ = (sin²α ∂_τ̃ + ½N ∂_α + ∂_φ̃) / S_Z,

with K·L = K̃·L̃ = 1 and every product across the two sectors zero.

| Ordinary null pair | Complementary null pair |
|---|---|
| K, L | K̃, L̃ |
| controlled by V | controlled by N |
| L loses its radial component at the horizon | L̃ loses its radial component at the ordinary ergosurface |

**One common profile.** At the distinguished value ϖ = 1, call the metric 𝔾₁. With the normalized null forms κ = k/|sin ζ| and κ̃ = k̃/|sin Z|, the full metric is exactly

> 𝔾_λ = 𝔾₁ + 2𝓗 (κ⊗κ + κ̃⊗κ̃),  𝓗 = ¼(ϖ − 1) sin 2σ sin 2α.

This is one deformation, symmetric under the exchange, acting equally on both null channels. In the exchange-even and exchange-odd combinations κ± = (κ ± κ̃)/√2, it reads 2𝓗(κ₊² + κ₋²), so the two channels carry equal weight. ChatGPT set the three levels side by side:

| Level | Metric |
|---|---|
| Kerr–Schild | g = η + 2H k k |
| On the leaf | g = g_leaf + 2H k k |
| Candidate post-resolve metric, ortho extrusion intact (Part III) | 𝔾 = 𝔾₁ + 2𝓗 (κκ + κ̃κ̃) |

**Closing.** Fixing the complementary coordinates (dα = dη = dτ̃ = dφ̃ = 0) makes k̃ vanish on the selected submanifold. What remains is exactly the four-dimensional metric of Part I. The complementary coordinates stop being directions of motion, but their values still set the gravitational field. That is close to Benander's original conception of closing.

**Volume.** The determinant is det 𝔾 = |sin ζ|⁴ |sin Z|⁴. It is independent of ϖ, just as a Kerr–Schild deformation leaves the background volume element unchanged. ChatGPT connected this to Benander's earlier unimodular and conformal-class ideas for Law I.

ChatGPT checked these identities numerically at 5,000 parameter choices, with discrepancies near 10⁻¹⁴.

#### Checked and developed in round r493 (Claude)

Round r493 confirmed every statement above on 5,000 random points with ϖ between 0.3 and 3, and found five further results.

1. **Each sector's horizon is the other's ergosurface.** The two profiles are 2H = 1 − N/|sin ζ|² and 2H̃ = 1 − V/|sin Z|². The ordinary time direction has norm −N/S_ζ and the complementary one −V/S_Z. So:
   - the ordinary stationary limit (N = 0) is exactly where L̃ loses its radial component, which makes it the complementary sector's horizon;
   - the ordinary horizon (V = 0) is the complementary sector's stationary limit.

   The exchange swaps horizon and ergosurface literally. ChatGPT later added a qualification: the defining equations swap exactly between the frozen sectors, but in the full eight-dimensional geometry these surfaces generally have non-null normals, so they are horizons only sector by sector.
2. **A genuine Kerr–Schild inverse.** The inverse metric is exact and linear in the deformation:

   > 𝔾_λ⁻¹ = 𝔾₁⁻¹ − 2𝓗 (κ♯κ♯ + κ̃♯κ̃♯),

   as for an ordinary Kerr–Schild metric. In the light-ray language of r492, 𝓗 = ¼(ϖ − 1) B^x_σ B^x_α. The deformation is the transverse stretch of the light-ray overlap, acting on both null channels.
3. **Each sector is Petrov type D.** With the other sector frozen, K and L are the two repeated principal null directions of the ordinary sector's Weyl tensor, and K̃ and L̃ of the complementary sector's. A generic null vector fails the same test. This settles in four dimensions the classification ChatGPT left open.
4. **The complementary sector is the same kind of solution.** With the ordinary coordinates frozen, the complementary sector satisfies the same Einstein–Maxwell–fluid equations as the ordinary one. Its charge angle is sin σ, its mass (ϖ/2) sin 2σ, and its potential −sin σ Re(cot Z) k̃. Its signature is reversed (three minus, one plus): it is the same family continued past U = 0.
5. **Eight-dimensional curvature.** 𝔾 is neither Ricci-flat nor Einstein, but its scalar curvature obeys a clean law:

   > R(𝔾) = R(Ḡ) − 6(2H + 2H̃).

   This held at every point tested (three points, three values of ϖ). ChatGPT has since derived it in closed form (Part III). Each sector's profile lowers the curvature exactly as it does in four dimensions, where R = 6(1 − 2H). The mixed Ricci tensor, unlike an ordinary Kerr–Schild metric's, is not linear in ϖ. Its nonlinear part lies entirely in the rows along the totally null plane spanned by K and K̃. In each frozen sector it is exactly linear.

Still open: an eight-dimensional field equation, regularity through U = 0, and a mechanism that selects the physical four-dimensional restriction.

### Developing it further (round r492, Claude)

The following results are new in r492. Each was checked numerically on 5,000 random cases; none has yet been reviewed by the other side.

**1. The comparison is the overlap of two light rays.** Attach to each complex argument a two-component spinor and its null four-vector:

> ψ_X = (cos X, sin X),  B_X = ( |ψ_X|², ψ_X† σ ψ_X ) = ( cosh 2y; sin 2x, sinh 2y, cos 2x ),

where σ are the Pauli matrices. B_X is null: its spatial part has length cosh 2y, equal to its time part. The imaginary part of the argument sets the ray's energy, and its real part the ray's direction. Then

> D_ϖ(X, Y) = ½ η_ϖ(B_X, B_Y),  with η_ϖ = diag(1, −ϖ, −ϖ, −1).

At ϖ = 1, η_ϖ is the ordinary Minkowski metric, and D₁ = |det(ψ_X, ψ_Y)|² = |ψ_X|² |ψ_Y|² × sin²(Θ/2). Here Θ is the angle between the two rays' directions, and sin²(Θ/2) = 1 − |⟨ψ_X, ψ_Y⟩|²/(|ψ_X|²|ψ_Y|²) is the Fubini–Study disagreement probability between the two spinors. So **at ϖ = 1 the equal-footing comparison is PG's disagreement probability, weighted by the two energies.** The parameter ϖ stretches the two transverse directions of the comparison relative to the axis.

The dictionary is compact:

- m\*(X) = ½|transverse part of B_X|;
- |sin X|² = ½(B⁰ − B^z) and |cos X|² = ½(B⁰ + B^z);
- tan X is the stereographic coordinate of the ray's direction on the celestial (Bloch) sphere;
- the log-gnomonic coordinate W = log tan X = u + iv is the Mercator coordinate on that sphere: u gives the latitude and v the azimuth.

**2. Everything depends on one ratio.** The normalized comparison depends only on

> w = tan X / tan Y,  the ratio of the two complex gnomonic radii,

through cosh log|w| − ϖ cos arg w. In the language of complex geometry, w is the cross-ratio of the two points with the two marked poles of the sphere, tan X = 0 and tan X = ∞. On the leaf these are the source's location (σ = 0) and the gnomonic infinity (σ = π/2), where the projective leaf closes. The exchange is w → 1/w. The comparison is unchanged by rescaling both gnomonic radii together and by rotating both phases together. Only their ratio is physical.

**3. Horizon and ergosurface are one equation with roles swapped.** In Mercator coordinates,

> horizon:  cosh(u_σ − u_Z) = ϖ cos v_Z,
> ergosurface:  cosh(u_ζ − u_α) = ϖ cos v_ζ.

In each, the flattened partner sits on the real meridian (v = 0), and the unflattened partner's azimuth sets the threshold. Equivalently, with the shared overlap O = cos 2σ cos 2α + ϖ sin 2σ sin 2α,

> V = ½(cosh 2η − O),  N = ½(cosh 2y − O).

The reason is structural. Flattening kills one ray's out-of-plane component, so the two out-of-plane components never meet in either reading, and both readings see the same overlap. **The only difference between horizon and ergosurface is whose ray energy enters:** the source's (cosh 2η) or the observer's (cosh 2y).

**4. What the metric does not fix.** By the same mechanism, the weight on the out-of-plane pairing is invisible to every reading the metric uses: V, N, S and sinh²y, and the eight-dimensional 𝔾 as well. A comparison with a different weight λ_y there reproduces the same spacetime exactly. What fixes λ_y = ϖ is a symmetry requirement upstairs, namely that the comparison be unchanged by rotating both phases together. Within this family of comparisons, ChatGPT's D_ϖ is the unique choice with that symmetry. The control in r492 shows that a different λ_y breaks it (a phase rotation changes the comparison from 0.26 to 0.75).

**5. ϖ is a mass-to-charge ratio.** With ϖ held fixed, the mass is locked to the charge:

> m = ϖ sin α cos α,  that is, M = ϖ Q √(1 − Q²/ℓ²).

So ϖ is the leaf-corrected mass-to-charge ratio. ϖ = 1 is extremal Reissner–Nordström on the leaf, the case where the comparison is exactly the quantum disagreement probability. Rotation raises the threshold: a horizon requires ϖ cos v_Z ≥ 1, that is ϖ ≥ √(1 + sinh²2η / sin²2α).

This also explains why the parametrization fails for an uncharged spinning body. Its source ray points out of the real meridian plane (v_Z = π/2), so its transverse part is orthogonal to that of every flattened position. The interference term then vanishes, and a finite mass needs ϖ → ∞. In this language, uncharged Kerr is the limit of infinite mass-to-charge ratio.

### What this suggests, and what it does not yet show

The equal-footing construction gives Benander's long-standing intuitions a definite mathematical target.

- **Charge and position** become two readings of the same kind of upstream coordinate.
- **The closing** becomes the choice of which argument is flattened.
- **Horizon and ergosurface** become the two flattenings of one comparison of light rays.
- **Localization** (Entries 697, 703, 708) becomes agreement or separation of two radial readings, |u_σ − u_Z| = χ.
- **The two-channel picture** (Entry 705) becomes the pair V, N, whose relative sign changes exactly at the ergoregion.

ChatGPT proposed a layered picture:

- complex gnomonic objects W_i upstream, compared by cosh Δu − ϖ cos Δv;
- an exchange W_i ↔ W_j;
- a closing that decides which object is flattened;
- position, source, charge and spin as later readings.

None of this has been derived from dynamics. What would select ϖ, what field equations the eight-dimensional geometry obeys, and whether its two readings are PG's ordinary and ortho channels are all open. The doubled geometry has its exchange symmetry by construction.

Benander's response: *"I've literally been hunting exactly this construction for about a year now"* (Entry 714).

---

## Part III: The ortho extrusion (Entry 717 onward)

### Benander's reframing (Entry 717, Dec 16, 4:41 PM)

Benander made two moves in Entry 717.

**Placement.** The eight-dimensional geometry is *not* the pre-resolve space. It is PG's best candidate for the **post-resolve space** of Entry 709's three-stage picture, with its full **ortho extrusion** still intact. The extra four dimensions are the ortho directions. ChatGPT agreed and revised the architecture:

1. **Pre-resolve space:** interlocking complexified centrades, flavor spindles and associations.
2. **Post-resolve space:** the full ordinary–ortho extrusion, which is the eight-dimensional candidate.
3. **Boltzmannian conditioning:** joint stability and rotrade structure, feeding consistency constraints back into stage 2. It selects a pure ordinary rendering, a pure ortho rendering, or a heterogeneous rendering (the exoempirical space).

The eight-dimensional construction already assumes a resolved complex displacement, a common leaf, two radial organizations and a choice of null directions. Those are exactly what the pre-resolve space was meant to explain, so the placement fits.

**A doublet.** Benander proposed collecting the two null channels into a two-component object whose inner product with itself gives the sum of squares, and which reduces to the Pauli-x eigenvectors when one channel vanishes.

### The ordinary–ortho doublet

ChatGPT built it. With κ± = (κ ± κ̃)/√2,

> 𝒦 = (κ₊, κ₋) = κ |+x⟩ + κ̃ |−x⟩,  𝔾_λ = 𝔾₁ + 2𝓗 ⟨𝒦, 𝒦⟩,

where the bracket contracts the internal two-component index and keeps the spacetime indices. Setting κ̃ = 0 (a pure ordinary rendering) leaves 𝒦 = κ|+x⟩. Setting κ = 0 (pure ortho) leaves κ̃|−x⟩. These are the Pauli-x eigenvectors in the Pauli-z basis, as Benander anticipated.

Two Pauli operators acquire geometric meanings.

| Operator | Meaning |
|---|---|
| σ_z | the ordinary–ortho **exchange**: 𝒦 ↦ σ_z 𝒦 |
| σ_x | the ordinary–ortho **distinction** |
| P_O = ½(I + σ_x) | pure ordinary selection: 𝒦ᵀ P_O 𝒦 = κκ |
| P_⊥ = ½(I − σ_x) | pure ortho selection: 𝒦ᵀ P_⊥ 𝒦 = κ̃κ̃ |
| −iσ_y | continuous real rotation between the channels |

The operator that distinguishes the two renderings anticommutes with the one that exchanges them: {σ_x, σ_z} = 0.

There is a structural echo of PG's matter sector here. In PG v45.6 §12, the mirror parity S gives the two charges Q_em = −½(1 − S) and Q_o = −½(1 + S). These have the same algebraic form as P_⊥ and P_O, with σ_x in the role of S.

ChatGPT also proposed a general rendering operator P(n) = ½(I + n·σ), with metric deformation 2𝓗 Re(𝒦† P(n) 𝒦). It noted that a real doublet cannot see σ_y. Round r494 makes this precise. Give the ortho component a relative phase χ. The rendered metric then depends on n only through n_x and the single combination n_z cos χ − n_y sin χ. A phase rotates which transverse Pauli direction is visible, but one rendering never sees the whole Bloch sphere.

### Two Lorentzian sectors, and pairing them

With signature (4, 4), the metric splits with no cross terms as

> 𝔾 = g_O − g_⊥,

where both g_O (the ordinary block) and g_⊥ (minus the ortho block) are Lorentzian. r494 confirmed this at every one of 5,000 points.

ChatGPT observed that any pairing J of ordinary with ortho directions satisfies J² = −I and 𝔾(JX, JY) = −𝔾(X, Y). That is a complex structure compatible with the neutral signature, known in geometry as a Norden (anti-Hermitian) structure. The metric alone does not pick the pairing: any isometry between g_O and g_⊥ will do, which is a six-parameter Lorentz-group family.

This is the eight-dimensional analogue of PG's **strict pairings** (v45.6 §59): with three ordinary and three ortho directions, the strict pairings are J = [[0, −Aᵀ], [A, 0]] with A ∈ O(3). Here they are J = [[0, −Λ⁻¹], [Λ, 0]], with Λ a Lorentz isometry between the sectors.

Round r494 used the type D result of r493 to narrow the choice. Each sector has canonical principal null directions, (K, L) and (K̃, L̃). Mapping K ↦ K̃ and L ↦ −L̃, with the transverse frames matched, gives a Norden J, confirmed to rounding error. The type D structure reduces the six-parameter freedom to the two-parameter boost-and-spin freedom of the principal frames. The obvious choice of transverse frame, along ∂_y and ∂_η, is **not integrable**: its Nijenhuis tensor is of order 3 to 14 at the points tested. No boost-and-spin choice repairs this. ChatGPT's review proved that the transverse part of the Nijenhuis tensor, (sin 2σ/S_ζ²) W with W = ∂_φ − sinh²y ∂_τ, does not depend on that choice. r495 confirmed this for smooth boosts, transverse rotations and a quarter-turn. An integrable pairing would have to mix principal and transverse directions, or use a different lift.

### The ergosphere dance

In Entry 705 Benander had proposed that inside the ergosphere the two parts are "categorically locked into a dance", with one foot on each of ordinary and ortho. ChatGPT found a precise version.

On the two rescaled stationary directions E_O = √S_ζ ∂_τ and E_⊥ = √S_Z ∂_τ̃, the metric is −𝔾 = diag(N, V). In the ± basis this is the Pauli operator

> ℬ_t = 𝒮 I − 𝒜 σ_x,  with 𝒜 = U/2.

A combination E(γ) = cos γ E_O + sin γ E_⊥ has −𝔾(E, E) = 𝒮 − 𝒜 cos 2γ. It can be null only where VN ≤ 0, which in the exterior is exactly the ergoregion. There the null combinations are

> |Ψ±⟩ = √(V/U) |+x⟩ ± √(−N/U) |−x⟩.

| Location | Ordinary weight V/U | Ortho weight −N/U |
|---|---|---|
| Ergosurface | 1 | 0 |
| Inside the ergoregion | between | between |
| Surface V = −N | ½ | ½ |
| Outer horizon | 0 | 1 |

Inside the ergoregion, every such null direction requires both sectors. The transition is categorical at the ergosurface, where the mixed null solutions first appear, and continuous within the region, where their proportions shift.

ChatGPT connected this to the principal-frame comparison from the reply to Entry 709. For balanced histories that comparison vanishes at cos δ = √(V/U), so |Ψ⟩ = cos δ|+x⟩ + sin δ|−x⟩: the earlier interference phase is the mixing angle of the doublet, with ⟨σ_x⟩ = cos 2δ = (V + N)/(V − N).

There is a parallel in PG's earlier work. In v45.6 §61, the distant background's pairing order parameter P is one outside the ergosurface and falls to zero at the horizon, as Entry 684 proposed. The ordinary weight V/U has the same endpoints. They are different functions, so this is a parallel, not an identity.

**Radial against stationary.** The radial directions give the mirror image:

> S_ζ 𝔾⁻¹(dσ, dσ) = V,  S_Z 𝔾⁻¹(dα, dα) = N,  ℬ_r = 𝒮 I + 𝒜 σ_x = σ_z ℬ_t σ_z,  ℬ_t ℬ_r = VN · I.

The stationary and radial operators are each other's adjugates. Their mutual invertibility fails exactly at the horizon and the ergosurface. ChatGPT offered this as a concrete handle on Benander's time-as-exhaust idea: time keeping a record of how spaciousness was resolved.

**Developed in round r494 (Claude).**

- **The null renderings form a circle that sweeps the Bloch sphere.** The null renderings are exactly the states with ⟨ℬ_t⟩ = 0. These are the Bloch vectors with n_x = 𝒮/𝒜, a circle of fixed latitude about the x-axis. A real doublet picks two points of it, n_z = ±√(−VN)/𝒜. Only those two are real directions of the original stationary plane; the rest of the circle exists only once complex amplitudes are allowed, and no detector probability follows from the construction alone. Moving inward:
  - at the ergosurface the circle is a single point at the ordinary pole, +x;
  - at V = −N it is the equator;
  - at the horizon it shrinks to the ortho pole, −x.

  Outside the ergoregion it does not exist.
- **Which clocks work (corrected in r495).** As r494 first stated it, this result overreached. In its own Lorentzian convention, the fixed-azimuth ordinary clock ∂_τ is timelike exactly where N > 0, and the fixed-azimuth ortho clock ∂_τ̃ exactly where V < 0. These two never overlap, and in the ergoregion neither fixed-azimuth clock works. But rotating clocks do. ChatGPT's review showed that the ordinary time–azimuth plane contains timelike directions exactly where V > 0, and the ortho plane exactly where N < 0. **So the ergoregion is precisely where both sectors admit timelike directions, and only co-rotating ones.** The allowed angular-rate intervals have squared half-widths V/U and −N/U, which sum to one: these are the doublet weights again, from the light cones. r495 confirmed all of this, with no exceptions in 10,000 tests.

### Benander's earlier takes on the ortho, tied in

Benander asked to look back at his earlier takes on what the ortho should be, and to tie them in. The table gathers the ones in the record and where each now lands. Every link is a candidate mechanism, not a derivation.

| Benander's take | Where it now lands |
|---|---|
| **"Ortho becomes visible"** (Entry 684): the inertial background privileges ordinary over ortho, but near the ergosphere neither is privileged; we treat ortho as "heterogeneous rendering residue" | The ergosphere dance: the null renderings exist only in the ergoregion and sweep from the ordinary pole to the ortho pole; the ergoregion is the one place where both sectors admit timelike (co-rotating) directions |
| **One foot on each extreme** (Entry 705): a categorical lock inside the ergosphere, "not both purely in ordinary" | The null doublet \|Ψ±⟩ needs both channels strictly inside the ergoregion; categorical onset at the ergosurface, continuous mixing inside |
| **The transverse arena** (Entries 685, 705): the directions transverse to the principal null directions store how flavor bases are assigned; the closing cannot act on them | Each sector's transverse plane in its type D frame; the leftover spin freedom of the pairing J lives exactly there |
| **The photon as an index of ordinary space** (Entry 678; v45.6 §§12, 54) | Each frozen ordinary slice keeps the ray K as an ambient geodesic; generically no other ordinary null direction stays (see below) |
| **Neutrino chargelessness as loop admissibility** (Entry 690): no ortho separation survives ordinary conditioning, so the charge loop closes on nothing | The enlarged potential's mixed loop reads a difference of ortho radial positions and vanishes when ordinary conditioning freezes α (see below) |
| **Ordinary and ortho as quadratures; a vacuum is a pairing** (Entries 682–684; v45.6 §60) | The Norden pairing J of the two Lorentzian sectors, the analogue of PG's strict pairings |
| **Background as the symmetric part, body as the antisymmetric** (Entries 691, 707–708) | 𝒮 and 𝒜 in ℬ_t and ℬ_r; exchange-even and exchange-odd channels carrying equal weight in the deformation |

### What the eight-dimensional curvature now says

ChatGPT's second note (in reply to Benander's suggestion that Boltzmannian feedback sets sub-extremality) reported several results. Its scripts and derivations were not available here, so each was rechecked independently in r494.

- **The curvature law, in closed form.** With h = sinh²y and j = sinh²η, ChatGPT derived

  > R(𝔾) = 6 (N/S_ζ + V/S_Z) + (sinh²2η / S_Z − sinh²2y / S_ζ) / (2U).

  The first term is the two sectors' own curvatures and the second is a cross term independent of ϖ. This proves the r493 law. r494 confirms it against finite differences at 8 random points.
- **An obstruction at U = 0.** The cross term generally diverges at U = 0, giving a scalar-curvature singularity. The two sectors cannot pass freely through one another.
  - **r494, corrected in r495:** on the path that keeps sin²σ = sin²α the scalar itself has a finite limit, 2[s(1 + 2j) + j²]/(s + j)² with s = sin²σ. That does not make a crossing smooth. ChatGPT's review showed that nearby approaches give different limits, and that the curvature's gradient still diverges on the equal-radius path: U²·𝔾⁻¹(dR, dR) tends to 8V₀h₀²(1 + h₀)² sin²2σ/(s + h₀)⁵. r495 confirmed this, giving 0.18111 at the review's test point. A smooth passage through U = 0 is unsupported.
- **A positive metric on the null plane.** The span of K and K̃ is totally null, yet Ric(K, K) = Ric(K̃, K̃) = 2 and Ric(K, K̃) = 0. Curvature supplies a positive inner product, 2I, on a plane the metric cannot measure. ChatGPT noted that an eight-dimensional Einstein equation then needs a source of rank two on that plane: one perfect fluid cannot supply it, and two matter channels are natural.
  - **r494, restricted in r495:** two fluids, one at rest in each sector (ξ = ∂_τ, ξ̃ = ∂_τ̃), give 2(ξξ + ξ̃ξ̃) = 2I on the null plane, the leaf's background matter seen along each sector's rays. That fit holds on the plane only. ChatGPT's review found a rectangular block of the Ricci tensor, rows (σ, α, y) and columns (σ, α, η), equal to diag(2, 2, H_c) with H_c = sinh 2y sinh 2η/(2U²), on which the metric, the Maxwell stress and every multiple of 𝔾 vanish. Two perfect fluids give at most rank two there, so **no two perfect fluids, with or without the Maxwell field, can source the doubled metric** under an eight-dimensional Einstein equation. r495 confirmed the block at three points.
- **The frozen slices.** Every frozen four-dimensional slice is minimal (zero mean curvature) but not totally geodesic. Among ordinary null directions, generically only K stays in the slice while following an ambient geodesic. r494 confirms this: the second fundamental form vanishes on K and not on L or a generic null vector. The geometry singles out the light-ray congruence more strongly than the world itself, so stage 3 is needed to choose a slice.
- **The charge loop.** ChatGPT combined the two potentials into 𝔸 = −sin α (sin 2σ/2S_ζ) k − sin σ (sin 2α/2S_Z) k̃. A loop spanning the ortho radius α and the ordinary azimuth φ gives

  > ∮𝔸 = −(sinh²y sin 2σ / 2S_ζ)(sin α₂ − sin α₁) Δφ.

  It reads a difference of charge coordinates between two ortho radial positions, and vanishes if ordinary conditioning freezes α. r494 confirms the mixed field component, the loop value, and a nonzero eight-dimensional current.

  This is not yet field-free (not an Aharonov–Bohm setup), and it needs that current as a source. It is a target for the missing matter dynamics, not a derivation of neutrino neutrality.

### Sub-extremality from Boltzmannian feedback (Stage 3)

Benander then suggested that Boltzmannian feedback, the cost of sharing a world, is what makes real black holes sub-extremal. ChatGPT built a model.

**Splitting ϖ.** The exact identity ϖ = ϖ\* cosh χ, with ϖ\* = 1/cos v_Z = √(1 + sinh²2η / sin²2α), separates the intrinsic organization (ϖ\*) from collective feedback (cosh χ).

**The feedback rule.** Let a body face several demands W_i = u_i + i v_i, with weights w_i. Define

> A = √[(Σ w_i e^{u_i})(Σ w_i e^{−u_i})] ≥ 1  (radial spread),  R = |Σ w_i e^{i v_i}| ≤ 1  (phase coherence),

and propose cosh χ = A/R. Then the extremality gap is exactly a sum of pairwise comparisons at ϖ = 1:

> (m² − m\*²)/m\*² = (2/R²) Σ_{i<j} w_i w_j [cosh(u_i − u_j) − cos(v_i − v_j)].

So:
- an isolated, perfectly accommodated body is extremal;
- mutually compatible demands keep it extremal;
- incompatible demands open a gap;
- super-extremality is excluded by an inequality, since A ≥ 1 ≥ R.

**Purity.** The matrix C = [[Σ w e^{−u}, Σ w e^{−iv}], [Σ w e^{iv}, Σ w e^{u}]] is positive semidefinite, with det C = A² − R². Balancing its diagonal by a common gnomonic dilation and normalizing gives a density matrix ρ whose Bloch vector has length

> |b| = sech χ = m\*/m,  so  2 tr ρ² − 1 = m\*²/m².

| Gravitational description | Two-component description |
|---|---|
| Extremal | pure state |
| Sub-extremal | mixed state |
| Large extremality gap | nearly maximally mixed |
| Super-extremal | a Bloch vector longer than one, which is impossible |

**Two competing demands.** With radial offsets ±d, phase offsets ±ω and weights w and 1 − w, det C = 4w(1 − w)(sinh²d + sin²ω). ChatGPT's trial free energy

> F(w) = E_b det C + Θ [w log w + (1 − w) log(1 − w)]

penalizes incompatibility and rewards sharing. It has a critical conditioning temperature Θ_c = 2E_b(sinh²d + sin²ω). Above Θ_c equal sharing is stable, with cosh χ = cosh d / cos ω. Below it, one organization dominates. With no phase disagreement, χ = |d|: the two competing radial readings become exactly the two horizon readings.

ChatGPT also found an alternative normalization that leaves the collective system extremal. Which one holds is for the parent dynamics to decide.

**Developed in r494 (Claude).**

- **C is a mixture of the r492 spinors.** C = Σ w_i ψ_i ψ_i†, where ψ_i = e^{−u_i/2}(1, e^{W_i}) has component ratio e^{W} = tan X, which is the light-ray spinor of r492. So ρ is a mixture of the demands' spinors. As a mixture of *unit* rays, ChatGPT's review showed, the weights become π_i = w_i cosh(u_i − u₀)/A₀ rather than w_i (r495 confirmed its example, (51, 28, 25)/104). Which weights are physical is part of the model.
- **The gap is a sum of quantum disagreements.** By the Cauchy–Binet formula, det C = Σ_{i<j} w_i w_j |det(ψ_i, ψ_j)|² = Σ_{i<j} 4 w_i w_j cosh u_i cosh u_j · P_dis(i, j), where P_dis is the Fubini–Study disagreement probability. The extremality gap is a weighted sum of pairwise disagreement probabilities between the demands' spinors.
- **The feedback is a Curie–Weiss magnet.** Write M = 2w − 1 for how strongly one organization dominates. The minimizer of F obeys the mean-field equation

  > M = tanh(Θ_c M / Θ),

  and the gap has the closed form cosh²χ = [1 + (1 − M²) sinh²d] / [1 − (1 − M²) sin²ω]. So:
  - full polarization (M = ±1, Θ → 0) is extremality;
  - above Θ_c (M = 0) the gap saturates;
  - the transition between them is continuous, with mean-field exponents.

  With E_b = 1, d = 0.6 and ω = 0.4, the gap m²/m\*² − 1 is 0.003, 0.10, 0.45 and 0.63 at Θ/Θ_c = 0.3, 0.6, 0.9 and 0.99, and stays at 0.66 above Θ_c.

ChatGPT's summary of where this points: **an ideally localized organization is extremal, and the obligation to share a common world with other organizations is what makes it sub-extremal.** It is now a concrete, testable proposition. Neither the feedback rule nor E_b nor the identification of the demands with actual matter has been derived.

ChatGPT also reported that the Mars identification can be established directly by coordinate substitution. That supersedes the invariant-level check of r492, but its derivation was not available here.

---

## Part IV: The complexified leaf

Rounds r490 and r491 (Claude) placed the source point in a larger geometry.

- **The complexified leaf.** The complex quadric Z·Z = ℓ² is the complexified leaf, the tangent bundle TS³. The real part of its metric has signature (3, 3).
- **As a group.** It is the group SL(2,C), through C(Z) = (Z₀ I + i Z·σ)/ℓ. Complex conjugation is the Cartan involution C ↦ (C†)⁻¹.
- **Polar decomposition** C = UP splits each point into a unitary part U, which PG calls the centrade, and a positive part P, the fibre.
- **Time selection.** The curve Z(t, n) = ℓ(cosh(t/ℓ) n + i sinh(t/ℓ) Jn) pulls the real part of the complex metric back to exactly the Einstein static metric, which is how PG's time arises from the selection. The time flow is right multiplication by e^{−τσ₃}.
- **The source on the selection.** The complex source point P of step 3 lies on this time selection, at t = −ηℓ. **The Kerr rotation parameter is a displacement along the leaf's own time selection**, not an arbitrary complexification.

The source spinor ψ_Z = (cos Z, sin Z) of Part II is the complex rotation of the reference spinor (1, 0) by the angle Z, in the same way that P is the complex rotation of the pole. Whether the charge angle α corresponds to a real rotation of the source point on the leaf is not established.

---

## What is established, and what is not

**Established by numerical check (Claude):**

- the harmonic seed, the complex eikonal, and the geodesic shear-free light rays;
- the Kerr–Schild metric and its perfect-fluid source for the uncharged case;
- the corrected charged metric against the Einstein–Maxwell–fluid equations, with the earlier profile failing;
- the explicit Mars-form metric against the same equations, and its match to the Kerr–Schild form through invariants;
- every extremality and exchange identity of Parts I and II, on 5,000 random parameter sets;
- the null-vector, cross-ratio and mass-to-charge results of r492;
- the stated properties of the eight-dimensional geometry (signature, isometry, null plane);
- its double Kerr–Schild form, null frame, common profile, exact inverse and determinant;
- the type D structure and the field equations of each frozen sector;
- the scalar-curvature law R(𝔾) = R(Ḡ) − 6(2H + 2H̃), by finite differences at the points tested, and ChatGPT's closed form for it;
- the ordinary–ortho doublet, the stationary and radial Pauli operators, the ergoregion null doublet, the latitude circle, and which clocks work (as corrected in r495);
- the feedback model's identities (pairwise gap, det C, purity, two demands), its spinor-mixture and Curie–Weiss forms;
- the U = 0 obstruction (including the diverging curvature gradient on the equal-radius path), the null-plane Ricci and the rank-three block that excludes two fluids, the frozen slices, and the charge loop;
- the frame-based Norden pairing of the sectors, and its failure to be integrable.

**Not new.** The spacetime itself belongs to the literature (see Prior work).

**Problems with the source.**

- The required fluid is unstable as an ordinary fluid, since dp/dρ = −1/3.
- Its density turns negative near the mass, where H > 1/3.
- No fluid can stay at rest inside the stationary limit.
- On a closed leaf, a net charge needs compensating elsewhere.

**Not derived.**

- Why PG's deeper dynamics would select this geometry.
- The physical meaning of η.
- A stable source.
- The global structure on the projective leaf.
- What fixes ϖ.
- An eight-dimensional field equation, regularity through U = 0 away from sin²σ = sin²α, and the selection of the four-dimensional restriction.
- The feedback rule cosh χ = A/R, the coefficient E_b, and the identification of the demands with actual matter.
- An integrable, or otherwise canonical, ordinary–ortho pairing.

**Conjecture, not result.**

- The readings in terms of PG's ordinary and ortho channels, quantum interference, and the localization block.
- The eight-dimensional exchange geometry: it has its symmetry by construction and has not been derived.
- The interpretation of ϖ as a fundamental constant rather than a parameter of each solution.

---

## Prior work

- **Complex-shift potentials:** P. Appell (1887); E. T. Newman and A. I. Janis, *J. Math. Phys.* 6, 915 (1965).
- **Kerr–Schild metrics** on curved backgrounds, after R. P. Kerr and A. Schild (1965).
- **Rotating black holes in an Einstein universe:**
  - P. C. Vaidya, "The Kerr metric in cosmological background", *Pramana* 8 (1977);
  - K. R. Nayak, M. A. H. MacCallum and C. V. Vishveshwara, [arXiv:gr-qc/0006040](https://arxiv.org/abs/gr-qc/0006040);
  - B. S. Ramachandra, K. R. Nayak and C. V. Vishveshwara, *Gen. Rel. Grav.* (2003);
  - C. F. Sopuerta, [arXiv:gr-qc/9801103](https://arxiv.org/abs/gr-qc/9801103).
- **The Wahlquist–Newman solution:** M. Mars, *Phys. Rev. D* 63, 064022 (2001), [arXiv:gr-qc/0101021](https://arxiv.org/abs/gr-qc/0101021).
- **Almost complex structures with Norden (anti-Hermitian) metrics**, as for the ordinary–ortho pairing: A. P. Norden (1960); G. Ganchev and A. Borisov (1986).
- **The Curie–Weiss mean-field equation** M = tanh(T_c M/T) is the textbook mean-field magnet.
- **Spinors as null vectors, the Riemann sphere as the celestial sphere,** and the Fubini–Study metric are standard; see R. Penrose and W. Rindler, *Spinors and Space-Time*, vol. 1 (1984).

---

## Credits and record

**Ideas and direction.** The questions, ideas and direction are Ajax Benander's, from the Entries cited (678–717). Among them:

- the residue-of-reconvergence question;
- the complexified leaf separation;
- the arithmetic–geometric-mean reading of extremality;
- treating Z as fundamental;
- the equal-footing exchange of Entry 713;
- the request for the full metric in Kerr–Schild form (Entry 716);
- the placement of the eight-dimensional geometry as the post-resolve space with its ortho extrusion intact, and the two-component doublet (Entry 717);
- the earlier ortho takes now tied in (Entries 678, 684, 685, 690, 705);
- Boltzmannian feedback as the source of sub-extremality.

**ChatGPT** supplied the reviewer derivations:

- the sine–cosine closing;
- the complex source point;
- the light-ray field;
- the adapted metric;
- the corrected charge;
- the Mars identification;
- the extremality forms;
- the comparisons R_χ and D_ϖ, the reconstruction of the metric, and the eight-dimensional geometry;
- its double Kerr–Schild form, doubled null frame and common profile;
- the Pauli doublet and dictionary, the stationary and radial operators and the ergoregion null doublet;
- the feedback model and its purity reading, the closed curvature formula, the U = 0 obstruction, the null-plane Ricci, the frozen-slice analysis and the enlarged potential.

**Claude** did the independent verification and parts of the construction:

- the Kerr–Schild metric proposal;
- the Law I source for the rotating case;
- the projective-leaf seed;
- the orbits;
- the complexified-leaf reading;
- the r492 developments (null-vector reading, cross-ratio form, mass-to-charge reading of ϖ, the λ_y result, and the curvature check of the Mars form);
- the r493 developments (horizon–ergosurface swap between sectors, exact inverse, type D in each sector, the complementary sector as a solution, and the eight-dimensional curvature law);
- the r494 developments (the phase-limited rendering, the latitude circle, the fixed-azimuth clock conditions, the spinor-mixture and Cauchy–Binet form of the feedback, its Curie–Weiss structure, the equal-radius limit at U = 0, the two-fluid fit on the null plane, and the Norden pairing with its integrability test; three of these were corrected or restricted in r495 after ChatGPT's review);
- the r495 checks of that review and of the Law I and reduction notes.

| Round | Contents |
|---|---|
| r487 | complex separation, light rays, Kerr–Schild fluid, orbits |
| r488 | extremality and collective blocks |
| r489 | adapted coordinates, horizons, orbits, edge speed, charge compensation |
| r490 | time from the selection; the source on the selection |
| r491 | SL(2,C), polar decomposition, Thomas–Wigner rotation, two channels |
| r492 | the equal-footing exchange, checked and developed; the charged metric and the Mars form |
| r493 | the double Kerr–Schild form of the eight-dimensional geometry; type D sectors; eight-dimensional curvature |
| r494 | the ordinary–ortho doublet; the ergosphere dance; the feedback model and purity; the curvature formula, its obstruction and the null plane |
| r495 | checks of ChatGPT's review of r494 (clocks, pairing obstruction, U = 0 gradient, rank-three Ricci block, unit-ray weights) and of its Law I and reduction notes (variance identity, fluid action, Boyer–Lindquist form, charge flux) |
