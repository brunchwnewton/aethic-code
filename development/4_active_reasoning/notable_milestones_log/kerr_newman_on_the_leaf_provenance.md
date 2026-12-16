# Kerr–Newman on the leaf: provenance of a construction

*Projective Gravity working note · Ajax Benander · 16 December 2026*

## What it is

Ajax Benander's Projective Gravity (PG) takes the spatial universe to be a finite round "leaf": a three-sphere of radius ℓ, held static by matter and a cosmological term. This note records how a rotating, charged black-hole geometry was built on that leaf. It came from one object, the **complexified separation** between a leaf point and a complex source point, rather than from editing the Kerr–Newman formulas by hand. The resulting spacetime is a known exact solution of general relativity. What is new is the route to it and the structure that route exposes.

## How it was built

Entry times are Benander's local times, 15–16 December 2026.

1. **The question (Entry 691, Dec 15, 3:20 PM).** Kerr–Newman should come out as a *residue* of something deeper, tied to light paths reconverging on the leaf. The background and the body would be symmetric and antisymmetric outputs of one structure, rather than a gravitational term stuck onto a flat background.

2. **The sine–cosine closing (reply to Entry 691; Entry 692, 4:46 PM).** ChatGPT found that the leaf's ray-deviation equation admits a twisted pair, ℓ sin(s/ℓ) I ± b cos(s/ℓ) J. As ℓ → ∞ it becomes Kerr's local optical structure. Benander asked whether Kerr could be rebuilt by taking that form literally.

3. **The complex source point (reply to Entry 692; Entry 693, 5:10 PM).** ChatGPT displaced a source point on the leaf by an imaginary rotation, P = ℓ(cosh η, 0, 0, −i sinh η), keeping P·P = ℓ². The separation ζ, defined by cos ζ = X·P/ℓ², gives a potential cot ζ/ℓ that is exactly harmonic on the leaf. As ℓ → ∞ it becomes the classic complex-shift potential behind Kerr (Appell; Newman–Janis). Benander recognized it as the "complexified leaf separation" he had been intuiting for months.

4. **One function, three roles (Entries 694–695).** ChatGPT and Claude each found that the seed is the logarithmic derivative of the sine–cosine closing in adapted coordinates. Asked whether the metric itself could be written (Entry 695), Claude proposed a Kerr–Schild form on the static leaf, with the light-ray field left as the open piece. ChatGPT then built that field from the separation. Claude verified it numerically:
   - the rays are geodesic and shear-free;
   - their complex optical scalar is exactly the seed;
   - in flat space they are Kerr's principal rays.

   Claude also found an even version of the seed that respects the leaf's antipodal identification, at the cost of a uniform compensating background. Claude drew orbit figures on request (Entry 698).

5. **What Law I requires (Entries 696, 699–701).** Benander asked whether the rotrade could hide the degrees of freedom that break Law I.
   - ChatGPT computed the non-rotating source the field equations require.
   - Claude computed the rotating one: a perfect fluid at rest, with ρ + 3p unchanged from the background.

   The background responds, but invisibly to the active gravitational density. Eliminated degrees of freedom have to keep their stress in Law I rather than be deleted.

6. **Explicit form, horizons and orbits (Entry 702).** ChatGPT wrote the metric in coordinates adapted to the separation, with its horizons and circular orbits. Claude confirmed these against the earlier construction. Without rotation, the innermost stable circular orbit sits at exactly 6M in PG's gnomonic radius R = ℓ tan σ, for every leaf radius.

7. **Charge (reply to Entry 709, Dec 16).** ChatGPT corrected the charge term at finite radius, giving

   > 2H = (m sin 2σ − q² cos 2σ) / |sin ζ|², with m = M/ℓ and q = Q/ℓ.

   It also identified the result as a special case of Mars's Wahlquist–Newman family, giving an explicit coordinate map. Claude confirmed the corrected metric satisfies the Einstein–Maxwell equations with the fluid source, and that the earlier profile does not. Claude has not yet checked the coordinate map.

8. **Extremality as agreement (Entries 711–712).** Benander asked to extend his earlier arithmetic–geometric-mean reading of Reissner–Nordström extremality (M = (x + y)/2, Q² = xy) to this metric. ChatGPT found:
   - **AM–GM form:** the horizon condition is m = (A tan σ + B cot σ)/2, where A = cosh²η − q² and B = sinh²η + q². The product of the two terms is independent of position, so m ≥ √(AB).
   - **Complex source angle:** √(AB) = ½|sin 2Z|, with Z = arcsin q + iη.
   - **Agreement probability:** at extremality the horizon function is cosh 2η · sin²(σ − σ\*), the form of PG's foundational disagreement probability.

   Benander then proposed treating Z, not m and q, as fundamental (Entry 712).

9. **Exchange (Entry 713, 3:28 PM).** Benander proposed putting Z and the position angle ζ on equal footing, with an automorphism swapping them. ChatGPT found a single symmetric comparison of two complex arguments from which every coefficient of the metric can be assembled.
   - **Horizon:** flattening the position argument (taking its real part) gives the horizon function.
   - **Ergosurface:** flattening the source argument gives the ergosurface function.
   - **Their difference** is exactly sinh²η sin²θ.
   - **Log-gnomonic form:** in the coordinate W = log tan X, the comparison reads cosh Δu − λ cos Δv.

   ChatGPT also built an eight-dimensional geometry in which the swap is an exact symmetry. Benander: "I've literally been hunting exactly this construction for about a year now" (Entry 714).

## What is established, and what is not

- **Established.** All the identities above were checked numerically by Claude:
  - the extremality and exchange identities on 4,000 random parameter sets;
  - the charged metric against the Einstein–Maxwell equations by finite differences.

  Neither check covers the eight-dimensional geometry.
- **Not new.** The spacetime itself belongs to the literature.
- **Problems.**
  - The required fluid is unstable as an ordinary fluid (dp/dρ = −1/3).
  - Its density turns negative near the mass, and no fluid can stay at rest inside the stationary limit.
  - On a closed leaf, a net charge needs compensating elsewhere.
- **Not derived.** Why PG's deeper dynamics would select this geometry, the physical meaning of η, a stable source, and the global structure on the projective leaf.
- **Conjecture, not result.** The readings in terms of PG's ordinary/ortho channels, quantum interference and the "localization block". The eight-dimensional exchange geometry is a construction with its symmetry built in, not something derived.

## Prior work

- Appell (1887) and Newman–Janis (1965): complex-shift potentials.
- Kerr–Schild metrics on curved backgrounds.
- Rotating black holes in an Einstein universe:
  - Vaidya, "The Kerr metric in cosmological background", *Pramana* 8 (1977);
  - Nayak, MacCallum & Vishveshwara, [arXiv:gr-qc/0006040](https://arxiv.org/abs/gr-qc/0006040);
  - Ramachandra, Nayak & Vishveshwara, *General Relativity and Gravitation* (2003);
  - Sopuerta, [arXiv:gr-qc/9801103](https://arxiv.org/abs/gr-qc/9801103).
- The Wahlquist–Newman solution: Mars, *Phys. Rev. D* 63, 064022 (2001), [arXiv:gr-qc/0101021](https://arxiv.org/abs/gr-qc/0101021).

## Credits

The questions, ideas and direction are Ajax Benander's, from the Entries cited. The reviewer derivations are by ChatGPT. Independent verification, and parts of the construction (the light-ray metric proposal, the Law I source for the rotating case, the projective-leaf seed and the orbits), are by Claude. Scripts and outputs are in the project archive as calculation rounds r487–r491; the 4,000-case identity check has not been filed as a round yet.
