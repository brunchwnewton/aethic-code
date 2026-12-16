# Kerr–Newman on the leaf: provenance of a construction

*Projective Gravity working note · Ajax Benander · 16 December 2026*

---

## In brief

Ajax Benander's Projective Gravity (PG) takes the spatial universe to be a finite round "leaf": a three-sphere of radius ℓ, held static by matter and a cosmological term. Over two days of work, 15–16 December 2026, a rotating, charged black-hole geometry was built on that leaf from a single object: the **complexified separation** between a point of the leaf and a complex source point. Nobody edited the Kerr–Newman formulas by hand; the geometry came out of that one object.

The spacetime that results is a known exact solution of general relativity, a special case of a family found by Marc Mars in 2001. What is new is the route to it, and above all what the route exposed at its end.

**The highlight is the equal-footing construction (Entry 713).** Benander proposed that the body's own complex angle Z and the observer's complex position ζ be treated as the same kind of object, with an exchange between them. The result: a single symmetric comparison of two complex arguments assembles the whole metric. The **horizon** appears when the position is flattened to its real part, and the **ergosurface** when the source is. Developed further in calculation round r492, that comparison turns out to be the overlap of two light rays, built from two-component spinors. At one distinguished value of its single parameter it equals the quantum disagreement probability between the two spinors.

The exchange is realized exactly in an eight-dimensional geometry that carries both objects. That geometry has a **double Kerr–Schild form** (Entry 716): two orthogonal null directions, one per complex object, deformed by a single common profile. In each four-dimensional sector, the horizon of one is the ergosurface of the other.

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

> λ = 2m / sin 2α,  so m = λ sin α cos α,

and define, for two complex arguments,

> D_λ(X, Y) = |sin X cos Y|² + |cos X sin Y|² − 2λ Re[ sin X cos Y · conj(cos X sin Y) ].

It is symmetric under X ↔ Y. At λ = 1 it is simply D₁(X, Y) = |sin(X − Y)|². Writing Π for "take the real part" (flattening):

> **V = D_λ(Πζ, Z)**  (horizon function)
> **N = D_λ(ζ, ΠZ)**  (stationary-limit function, whose zero is the ergosurface)

**The two causal surfaces of a rotating black hole arise by flattening opposite members of one comparison.**

| Reading | Flattened | Left complex | Its zero is |
|---|---|---|---|
| V | position ζ | source Z | the Killing horizon |
| N | source Z | position ζ | the ergosurface |

Explicitly, with K_λ = sin²(σ − α) − ½(λ − 1) sin 2σ sin 2α,

> V = K_λ + sinh²η,  N = K_λ + sinh²y,  V − N = sinh²η sin²θ.

The difference V − N is exactly the angular function of the rotating metric. What separates the horizon from the ergosurface is how much imaginary structure survives in each reading.

### The whole metric from one comparison

The same comparison assembles every coefficient of the metric. In units ℓ = 1, with k = dτ + sinh²y dφ and a horizon-regular form adapted from Mars, the metric is

> ds² = 2k dσ − (V/S) k² + S [ dy²/U + U (dφ − k/S)² ],

with

> S = D_λ(ζ, 0),  V = D_λ(Πζ, Z),  N = D_λ(ζ, ΠZ),  U = V − N,  sinh²y = D_λ(ζ, 0) − D_λ(Πζ, 0).

The Kerr–Schild profile is

> 2H = 1 − D_λ(ζ, ΠZ) / D_λ(ζ, 0).

Mass and charge no longer appear in the gravitational profile. In their place are two complex arguments, one comparison law, and the choice of which argument is flattened. (Round r492 confirms this form solves the Einstein–Maxwell–fluid equations and is the same spacetime as the Kerr–Schild construction; see Part I, step 7.)

### The exchange, and the symmetric and antisymmetric parts

Exchanging Z and ζ with λ fixed swaps the two readings and reverses the angular function:

> V ↔ N,  U → −U.

Split the two functions into symmetric and antisymmetric parts:

> 𝒮 = K_λ + ½(sinh²η + sinh²y),  𝒜 = ½(sinh²η − sinh²y),  V = 𝒮 + 𝒜,  N = 𝒮 − 𝒜.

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

> D_λ(X, Y) / (2 m\*(X) m\*(Y)) = cosh(u_X − u_Y) − λ cos(v_X − v_Y).

This is one comparison between two points on a cylinder: a non-compact hyperbolic direction, a compact phase direction, an exact exchange symmetry and one parameter. The extremality relation reads cosh χ = λ cos v_Z. The separation of the two horizons is tied directly to the phase of the source's complex gnomonic coordinate.

### The eight-dimensional exchange geometry

Within one spacetime the exchange cannot be an ordinary coordinate change: Z is fixed while ζ varies, and the exchange flips the sign of U. ChatGPT therefore let both objects vary before any physical leaf is selected. It gave each its own time and azimuth, X = x + iy with (τ_X, φ_X) and Y = p + iv with (τ_Y, φ_Y), and set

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

> 2H = [ (λ/2) sin 2α sin 2σ − sin²α cos 2σ ] / |sin ζ|²,
> 2H̃ = [ (λ/2) sin 2σ sin 2α − sin²σ cos 2α ] / |sin Z|².

The ordinary sector reads q = sin α and m = (λ/2) sin 2α. The complementary sector reads q̃ = sin σ and m̃ = (λ/2) sin 2σ. **The observer's radial position plays the role of the complementary sector's charge and mass, and conversely.**

**The background.** Write β = dσ − U dφ, β̃ = dα + U dφ̃, T = k − β and T̃ = k̃ − β̃. Then

> Ḡ = −T² + β² + S_ζ (dy²/U + U dφ²) − T̃² + β̃² − S_Z (dη²/U + U dφ̃²).

The background is already relational, since its coefficients depend on both sectors. It does not depend on λ.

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

**One common profile.** At the distinguished value λ = 1, call the metric 𝔾₁. With the normalized null forms κ = k/|sin ζ| and κ̃ = k̃/|sin Z|, the full metric is exactly

> 𝔾_λ = 𝔾₁ + 2𝓗 (κ⊗κ + κ̃⊗κ̃),  𝓗 = ¼(λ − 1) sin 2σ sin 2α.

This is one deformation, symmetric under the exchange, acting equally on both null channels. In the exchange-even and exchange-odd combinations κ± = (κ ± κ̃)/√2, it reads 2𝓗(κ₊² + κ₋²), so the two channels carry equal weight. ChatGPT set the three levels side by side:

| Level | Metric |
|---|---|
| Kerr–Schild | g = η + 2H k k |
| On the leaf | g = g_leaf + 2H k k |
| Candidate pre-resolve metric | 𝔾 = 𝔾₁ + 2𝓗 (κκ + κ̃κ̃) |

**Closing.** Fixing the complementary coordinates (dα = dη = dτ̃ = dφ̃ = 0) makes k̃ vanish on the selected submanifold. What remains is exactly the four-dimensional metric of Part I. The complementary coordinates stop being directions of motion, but their values still set the gravitational field. That is close to Benander's original conception of closing.

**Volume.** The determinant is det 𝔾 = |sin ζ|⁴ |sin Z|⁴. It is independent of λ, just as a Kerr–Schild deformation leaves the background volume element unchanged. ChatGPT connected this to Benander's earlier unimodular and conformal-class ideas for Law I.

ChatGPT checked these identities numerically at 5,000 parameter choices, with discrepancies near 10⁻¹⁴.

#### Checked and developed in round r493 (Claude)

Round r493 confirmed every statement above on 5,000 random points with λ between 0.3 and 3, and found five further results.

1. **Each sector's horizon is the other's ergosurface.** The two profiles are 2H = 1 − N/|sin ζ|² and 2H̃ = 1 − V/|sin Z|². The ordinary time direction has norm −N/S_ζ and the complementary one −V/S_Z. So:
   - the ordinary stationary limit (N = 0) is exactly where L̃ loses its radial component, which makes it the complementary sector's horizon;
   - the ordinary horizon (V = 0) is the complementary sector's stationary limit.

   The exchange swaps horizon and ergosurface literally.
2. **A genuine Kerr–Schild inverse.** The inverse metric is exact and linear in the deformation:

   > 𝔾_λ⁻¹ = 𝔾₁⁻¹ − 2𝓗 (κ♯κ♯ + κ̃♯κ̃♯),

   as for an ordinary Kerr–Schild metric. In the light-ray language of r492, 𝓗 = ¼(λ − 1) B^x_σ B^x_α. The deformation is the transverse stretch of the light-ray overlap, acting on both null channels.
3. **Each sector is Petrov type D.** With the other sector frozen, K and L are the two repeated principal null directions of the ordinary sector's Weyl tensor, and K̃ and L̃ of the complementary sector's. A generic null vector fails the same test. This settles in four dimensions the classification ChatGPT left open.
4. **The complementary sector is the same kind of solution.** With the ordinary coordinates frozen, the complementary sector satisfies the same Einstein–Maxwell–fluid equations as the ordinary one. Its charge angle is sin σ, its mass (λ/2) sin 2σ, and its potential −sin σ Re(cot Z) k̃. Its signature is reversed (three minus, one plus): it is the same family continued past U = 0.
5. **Eight-dimensional curvature.** 𝔾 is neither Ricci-flat nor Einstein, but its scalar curvature obeys a clean law:

   > R(𝔾) = R(Ḡ) − 6(2H + 2H̃).

   This held at every point tested (three points, three values of λ). Each sector's profile lowers the curvature exactly as it does in four dimensions, where R = 6(1 − 2H). The mixed Ricci tensor, unlike an ordinary Kerr–Schild metric's, is not linear in λ. Its nonlinear part lies entirely in the rows along the totally null plane spanned by K and K̃. In each frozen sector it is exactly linear.

Still open: an eight-dimensional field equation, regularity through U = 0, and a mechanism that selects the physical four-dimensional restriction.

### Developing it further (round r492, Claude)

The following results are new in r492. Each was checked numerically on 5,000 random cases; none has yet been reviewed by the other side.

**1. The comparison is the overlap of two light rays.** Attach to each complex argument a two-component spinor and its null four-vector:

> ψ_X = (cos X, sin X),  B_X = ( |ψ_X|², ψ_X† σ ψ_X ) = ( cosh 2y; sin 2x, sinh 2y, cos 2x ),

where σ are the Pauli matrices. B_X is null: its spatial part has length cosh 2y, equal to its time part. The imaginary part of the argument sets the ray's energy, and its real part the ray's direction. Then

> D_λ(X, Y) = ½ η_λ(B_X, B_Y),  with η_λ = diag(1, −λ, −λ, −1).

At λ = 1, η_λ is the ordinary Minkowski metric, and D₁ = |det(ψ_X, ψ_Y)|² = |ψ_X|² |ψ_Y|² × sin²(Θ/2). Here Θ is the angle between the two rays' directions, and sin²(Θ/2) = 1 − |⟨ψ_X, ψ_Y⟩|²/(|ψ_X|²|ψ_Y|²) is the Fubini–Study disagreement probability between the two spinors. So **at λ = 1 the equal-footing comparison is PG's disagreement probability, weighted by the two energies.** The parameter λ stretches the two transverse directions of the comparison relative to the axis.

The dictionary is compact:

- m\*(X) = ½|transverse part of B_X|;
- |sin X|² = ½(B⁰ − B^z) and |cos X|² = ½(B⁰ + B^z);
- tan X is the stereographic coordinate of the ray's direction on the celestial (Bloch) sphere;
- the log-gnomonic coordinate W = log tan X = u + iv is the Mercator coordinate on that sphere: u gives the latitude and v the azimuth.

**2. Everything depends on one ratio.** The normalized comparison depends only on

> w = tan X / tan Y,  the ratio of the two complex gnomonic radii,

through cosh log|w| − λ cos arg w. In the language of complex geometry, w is the cross-ratio of the two points with the two marked poles of the sphere, tan X = 0 and tan X = ∞. On the leaf these are the source's location (σ = 0) and the gnomonic infinity (σ = π/2), where the projective leaf closes. The exchange is w → 1/w. The comparison is unchanged by rescaling both gnomonic radii together and by rotating both phases together. Only their ratio is physical.

**3. Horizon and ergosurface are one equation with roles swapped.** In Mercator coordinates,

> horizon:  cosh(u_σ − u_Z) = λ cos v_Z,
> ergosurface:  cosh(u_ζ − u_α) = λ cos v_ζ.

In each, the flattened partner sits on the real meridian (v = 0), and the unflattened partner's azimuth sets the threshold. Equivalently, with the shared overlap O = cos 2σ cos 2α + λ sin 2σ sin 2α,

> V = ½(cosh 2η − O),  N = ½(cosh 2y − O).

The reason is structural. Flattening kills one ray's out-of-plane component, so the two out-of-plane components never meet in either reading, and both readings see the same overlap. **The only difference between horizon and ergosurface is whose ray energy enters:** the source's (cosh 2η) or the observer's (cosh 2y).

**4. What the metric does not fix.** By the same mechanism, the weight on the out-of-plane pairing is invisible to every reading the metric uses: V, N, S and sinh²y, and the eight-dimensional 𝔾 as well. A comparison with a different weight λ_y there reproduces the same spacetime exactly. What fixes λ_y = λ is a symmetry requirement upstairs, namely that the comparison be unchanged by rotating both phases together. Within this family of comparisons, ChatGPT's D_λ is the unique choice with that symmetry. The control in r492 shows that a different λ_y breaks it (a phase rotation changes the comparison from 0.26 to 0.75).

**5. λ is a mass-to-charge ratio.** With λ held fixed, the mass is locked to the charge:

> m = λ sin α cos α,  that is, M = λ Q √(1 − Q²/ℓ²).

So λ is the leaf-corrected mass-to-charge ratio. λ = 1 is extremal Reissner–Nordström on the leaf, the case where the comparison is exactly the quantum disagreement probability. Rotation raises the threshold: a horizon requires λ cos v_Z ≥ 1, that is λ ≥ √(1 + sinh²2η / sin²2α).

This also explains why the parametrization fails for an uncharged spinning body. Its source ray points out of the real meridian plane (v_Z = π/2), so its transverse part is orthogonal to that of every flattened position. The interference term then vanishes, and a finite mass needs λ → ∞. In this language, uncharged Kerr is the limit of infinite mass-to-charge ratio.

### What this suggests, and what it does not yet show

The equal-footing construction gives Benander's long-standing intuitions a definite mathematical target.

- **Charge and position** become two readings of the same kind of upstream coordinate.
- **The closing** becomes the choice of which argument is flattened.
- **Horizon and ergosurface** become the two flattenings of one comparison of light rays.
- **Localization** (Entries 697, 703, 708) becomes agreement or separation of two radial readings, |u_σ − u_Z| = χ.
- **The two-channel picture** (Entry 705) becomes the pair V, N, whose relative sign changes exactly at the ergoregion.

ChatGPT proposed a layered picture:

- complex gnomonic objects W_i upstream, compared by cosh Δu − λ cos Δv;
- an exchange W_i ↔ W_j;
- a closing that decides which object is flattened;
- position, source, charge and spin as later readings.

None of this has been derived from dynamics. What would select λ, what field equations the eight-dimensional geometry obeys, and whether its two readings are PG's ordinary and ortho channels are all open. The doubled geometry has its exchange symmetry by construction.

Benander's response: *"I've literally been hunting exactly this construction for about a year now"* (Entry 714).

---

## Part III: The complexified leaf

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
- the scalar-curvature law R(𝔾) = R(Ḡ) − 6(2H + 2H̃), by finite differences at the points tested.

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
- What fixes λ.
- An eight-dimensional field equation, regularity through U = 0, and the selection of the four-dimensional restriction.

**Conjecture, not result.**

- The readings in terms of PG's ordinary and ortho channels, quantum interference, and the localization block.
- The eight-dimensional exchange geometry: it has its symmetry by construction and has not been derived.
- The interpretation of λ as a fundamental constant rather than a parameter of each solution.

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
- **Spinors as null vectors, the Riemann sphere as the celestial sphere,** and the Fubini–Study metric are standard; see R. Penrose and W. Rindler, *Spinors and Space-Time*, vol. 1 (1984).

---

## Credits and record

**Ideas and direction.** The questions, ideas and direction are Ajax Benander's, from the Entries cited (691–716). Among them:

- the residue-of-reconvergence question;
- the complexified leaf separation;
- the arithmetic–geometric-mean reading of extremality;
- treating Z as fundamental;
- the equal-footing exchange of Entry 713;
- the request for the full metric in Kerr–Schild form (Entry 716).

**ChatGPT** supplied the reviewer derivations:

- the sine–cosine closing;
- the complex source point;
- the light-ray field;
- the adapted metric;
- the corrected charge;
- the Mars identification;
- the extremality forms;
- the comparisons R_χ and D_λ, the reconstruction of the metric, and the eight-dimensional geometry;
- its double Kerr–Schild form, doubled null frame and common profile.

**Claude** did the independent verification and parts of the construction:

- the Kerr–Schild metric proposal;
- the Law I source for the rotating case;
- the projective-leaf seed;
- the orbits;
- the complexified-leaf reading;
- the r492 developments (null-vector reading, cross-ratio form, mass-to-charge reading of λ, the λ_y result, and the curvature check of the Mars form);
- the r493 developments (horizon–ergosurface swap between sectors, exact inverse, type D in each sector, the complementary sector as a solution, and the eight-dimensional curvature law).

| Round | Contents |
|---|---|
| r487 | complex separation, light rays, Kerr–Schild fluid, orbits |
| r488 | extremality and collective blocks |
| r489 | adapted coordinates, horizons, orbits, edge speed, charge compensation |
| r490 | time from the selection; the source on the selection |
| r491 | SL(2,C), polar decomposition, Thomas–Wigner rotation, two channels |
| r492 | the equal-footing exchange, checked and developed; the charged metric and the Mars form |
| r493 | the double Kerr–Schild form of the eight-dimensional geometry; type D sectors; eight-dimensional curvature |
