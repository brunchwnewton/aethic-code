# The wider action, a Machian background, and the scale of the leaf

*Projective Gravity, Ajax Benander's program. A working note on the reviewer's four replies (the wider action with Π varied; Entries 815, 816 and 817) and on the collection's Entry 811 chapters, 18–19 December 2026. Calculation round r502: 27 of 27 checks, byte-identical output under five BLAS kernels.*

Status tags: **[exact]**, **[numerical]**, **[literature]**, **[proposal]**, **[open]**.

---

## 0. The short version

*Updated with the reviewer's response to this round (§6) and with Entry 819 (§7).*

- **The reviewer's mathematics holds throughout**: the wider action, the multiplier τ, the Schur complement, the fluctuation term, the Machian selection, the scale relations, and the static leaf supported by a clock (cuscuton) field.
- **Gravity can steer the plane only through residues or τ.** When every record already lies in the plane, a tilt doesn't change the metric at first order, and gravity's contribution to the plane's stiffness vanishes wherever the full Einstein equations hold.
- **Stiffness is not yet inertia.** Relative hops between centrades leave the selected value unchanged. The fluctuation term then pulls toward softer selections, with no difference between boosts and rotations.
- **The Machian selection must weight by potential to agree with GR.** With weights m/r³ it reproduces Thirring's frame dragging exactly when the background has ΣGm/(rc²) = 3/4. A galaxy's own share of its inertial background is then about (v/c)² ≈ 10⁻⁶.
- **ℓ and G drop out together, not separately.** Only μ = GM/(c²ℓ) enters PG. Three candidate normalizations of it disagree.
- **A static leaf needs no tuned Λ.** The clock (cuscuton) tension supports it, and that stress is already the Λ = 0 member of the collection's own round-reference family.

---

## 1. The wider action (reviewer's first reply)

The proposal is S_total = S_matter + S_selection + S_EH on the extracted base, varied over the whole localization structure, including Π.

**First-order response [exact].**
- With δΠ = [K, Π] and K antisymmetric with respect to B,
  $$\delta H(v,w)=B(Ah_v,n_w)+B(Ah_w,n_v),\qquad A=(I-\Pi)K\Pi.$$
- Here h and n are the ordinary and complementary parts of the records. The formula was confirmed on a random coframe.

**A perfectly ordinary configuration [exact].**
- When every record lies in the plane (n_v = 0), the metric doesn't move at first order.
- At second order it moves exactly by H → H − ε²B(Ah_v, Ah_w).
- That change has inertia at most (3,1), because B on the complement has signature (1,3). A tilt alone cannot make an arbitrary metric change.

**How much of the metric a tilt reaches [numerical].** Of the ten metric components, a change of plane reaches at first order:
- none at an ordinary configuration;
- all ten with generic complementary residues;
- four, one row, when a single record carries a residue.

**New consequence: gravity enters only through residues or τ [exact].**
- At an ordinary configuration, gravity cannot move the selected plane at first order.
- Its only contribution to the plane's stiffness is
  $$\int\sqrt{-g}\,\tau^{ab}B(Ae_a,Ae_b),\qquad \tau=\frac{G+\Lambda g}{8\pi G}-T.$$
- This vanishes wherever the full Einstein equations hold. "Gravity choosing its own spacetime" therefore works through residues or through the constraint stress τ.

**What τ is [numerical].**
- Take the simplest case: a flat homogeneous metric with its lapse supplied before variation.
- Varying the scale factor alone leaves a³(3H² − 8πGρ) conserved (drift below 10⁻⁹).
- So the part of τ the extraction cannot see is a conserved dust, C/a³. That is the mimetic constant, fixed by initial data, not matter chosen at will.

**The Schur complement on PG's own compromise [numerical].**
- Setting: the four agreeing centrades of r500–r501, with one centrade's cubic perturbed.
- The relaxed curvature is S_εε − S_εφ K⁻¹ S_φε, confirmed against minimized values.
- Frozen 0.0993, correction 0.1618, relaxed −0.0625.
- If the centrades' orientations were free variables too, the agreeing arrangement would be a saddle along this change, not a minimum.

**Fluctuations [numerical].**
- A hop of one centrade (a Lorentz pair fixing P1) leaves the minimized value at P1 exactly unchanged.
- It still changes log det K: −43.33 at rest, −43.56 after a hop of size 0.1, −44.55 after 0.3.
- A common hop of all four centrades changes neither; its chart map has determinant one.
- Along that hop direction the smallest stiffness reaches zero at size 0.436. There the Gaussian estimate (1/2β) log det K fails, which is the reviewer's "nearly degenerate, then zero modes" regime.
- The reviewer's two-family formula det K = (w₁w₂)⁸ Π sin²α_j and the third-comparison cost wε²/[2(1+w)] are both confirmed.

**Inertia as stiffness [numerical; negative].**
- Common hops cost nothing, which is good for relativity.
- The selected value cannot see a relative hop at all.
- Over the twelve hop generators (boosts and rotations of the plane and of its complement), log det K has nonzero slopes, and 11 of 12 curvatures are negative.
- No sign separates boosts from rotations. The fluctuation term pulls toward softer selections instead of resisting a change of motion.
- Inertia would need relational (mixed) terms and a dynamical law.

---

## 2. The collection's Entry 811 chapters

**Reproduced independently [exact/numerical].**
- **Star trace.** W(P) = Σ(G⁻¹)^{ab} p_a ⋆ p_b, with B(X⋆Y, Z) = (3/2)C(X,Y,Z) from PG's cubic.
  - W(P1) = −A/3, and W is equivariant on the orbit, so each rendering carries its Ernst line directly.
  - Its derivative has rank 4 on the orbit and rank 6 on the full 16-dimensional chart, so a generic compromise need not be an Ernst point.
- **Exact pair.** det[O₁ O₂] = 764411904/130321, reproduced in exact rational arithmetic. The two eight-parameter families meet in an isolated plane.
- **Transverse variation.** For the neighbouring line (H, 1, b), B(dX, dX) = 2dH db/n − (H db + b dH)²/n², with n = 1 + 2Hb.
  - At b = 0 the kinetic term vanishes for every H.
  - Its variation in b gives Laplace's equation for H.
- **Distance weights.** The weighted mean H* obeys ΔH* = −2∇log W·∇H*. Its Laplacian at the stated test point is −5/27, so it is not harmonic.
- **Real-form fit.** C* = M̄^{−1/2}(M̄^{1/2}MM̄^{1/2})^{1/2}M̄^{−1/2}.
  - It solves C M̄ C = M, satisfies C C̄ = I, and its square root is complex orthogonal.
  - Its cost is (‖ZᵀZ‖_* − w_Σ)/2, readable from line comparisons alone. All 160 rival real forms tested cost more.
- **Several poles on the round reference.** H = 1 + Σ(M_i/ℓ)K_i with K = cos2χ/sinχ about each pole.
  - It satisfies (Δ_h + 3k)(H − 1) = 0.
  - For two unequal poles, the metric solves Einstein–Maxwell with Λ and exactly the collection's isotropic charged fluid: 8πp = Λ − k/H², 8πρ = 3k/H² − Λ − 2Δ_hH/H³, ρ_e = −Δ_hH/(4πH³).
- **One pole.**
  - The enclosed charge is M cosχ(1 + 2sin²χ), largest (√2 M) at the quarter turn.
  - The static observer's circular speed is v² = μ(1/x + 2x)/(1 − 4μx): 3μ/(1 − 4μ) at the equator, against 3μ/(1 + 2μ) for P1's neutral lapse.
  - The radial coefficient's linear self term is μ sinχ cos2χ, the old coefficient.

**Corrections to my previous note, accepted.**
- Null subspaces of indefinite quadratic forms are not kernels.
- A leaf space with a Lorentzian transverse metric needs more than finite holonomy.
- A bracket of internal hops is not O'Neill's horizontal bracket unless a connection links them.
- Distance-weighted averaging is not harmonic; Laplace's equation has to come from the transverse variation.

**Open.** The collection reproduced r498 byte for byte but did not have the r499–r502 scripts. Sending them would let the reviewer check those eigenvalues.

---

## 3. Entry 815: the Machian background

**The selection [exact].**
- Minimizing (ℓ²/2)Σw|ṅ − Ωn|² over the six rigid motions gives ΩC + CΩ = J.
- In the eigenbasis of C it is solved by Ω_ij = J_ij/(c_i + c_j).
- Flipping any records to their antipodes changes nothing, so the selection is projective, as Law I(a) requires.
- Records in 1, 2, 3, 4 or 9 independent directions leave 3, 1, 0, 0, 0 rigid motions free. One centrade fixes its own motion but not the rotations about itself.

**The flat limit [exact].**
- The selected rotation solves 𝓘ω = L.
- A rotating shell alone is corotated exactly. A static isotropic background reduces this to I_s/(I_s + I_b).
- The minimized cost is ½Σw|v − V|² − ½L·𝓘⁻¹L.
- Its translational part depends only on relative velocities, giving the reduced mass for two bodies.

**Precedent [literature].** This is Barbour–Bertotti best matching. Lynden-Bell and Katz showed that such a relational mechanics equals Newtonian mechanics in a universe of zero net angular momentum.

**Against general relativity [numerical].**
- Inside a rotating shell, Thirring's dragging fraction is 4GM/(3Rc²). Brill and Cohen found perfect dragging only as the shell approaches the black-hole limit. Gravity Probe B measured Earth's frame dragging at −37.2 ± 7.2 mas/yr, against GR's −39.2.
- **Mass weights are excluded.** The dragging fraction grows like MR²: doubling R quadruples it, where GR's halves.
- **Potential weights work.** With weights m/r³ about the observer, the fraction is (M/R)/(M/R + Σ_bg m/r). That is Thirring's value exactly when Σ_bg Gm/(rc²) = 3/4 (checked: 1.333156×10⁻⁴ against 1.333333×10⁻⁴).
- Read the other way, this fixes G = (3/4)c²/Σ_bg(m/r), a relation of the kind Sciama proposed.
- **The galaxy reading.** A galaxy's own share of its inertial background is about (4/3)(v/c)² ≈ 6×10⁻⁷. Its stars help set that background only at the millionth level; the rest must come from distant matter.

---

## 4. Entry 816: can ℓ and G drop out?

**The Einstein-static relation [exact].**
- The Einstein-static leaf on RP³ (checked numerically) with dust and a tuned Λ = 1/ℓ² gives ℓ = 4GM/(πc²).
- Then M_i/ℓ = (π/4)m_i/M: the cubic's coefficient becomes a mass fraction.

**What can and cannot drop out [exact].**
- G and ℓ already drop out of the selection, because PG only ever uses μ = GM/(c²ℓ).
- By the same token, the selection can fix only that one number, not G and ℓ separately. One dimensional input must remain (a total mass, or a scale from another sector).

**Three normalizations that disagree.** The potential sum is computed with the projective kernel 1/(ℓ sinχ), whose mean over RP³ is 4/(πℓ).

| Condition | GM/(c²ℓ) | ΣGm/(rc²) |
|---|---|---|
| Einstein static, tuned Λ | π/4 | 1 |
| Clock tension (cuscuton), no Λ | 3π/8 | 1.5 |
| Matching Thirring's dragging | 3π/16 | 0.75 |

**Positivity under a full mass budget (Σf_i = 1) [exact].**
- Since K ≥ −1, the π/4 normalization keeps H ≥ 1 − π/4 > 0 everywhere.
- The 3π/8 normalization does not: poles all orthogonal to one point give H = 1 − 3π/8 = −0.178 there.

**Scale relations [exact].**
- The trace identity tr₆𝓘 = 3Mℓ² is an identity, not a prediction.
- The orbital plateau reads (v/c)² = (3π/4)m/M, so 200 km/s needs m/M ≈ 1.89×10⁻⁷ (1.26×10⁻⁷ under clock tension).
- That is the same order as the dragging share: the participating background must be roughly 10⁶–10⁷ galaxy masses.

---

## 5. Entry 817: a static leaf without fine tuning

**The clock (cuscuton) construction [exact/numerical].** The action is −μ²∫√−g √X with X = −(∂T)².
- Its stress is T_ab = −μ²√X (g_ab + u_a u_b): zero energy density and isotropic tension. This was checked by numerically varying the inverse metric.
- Its T equation is ∇·u = 0. For a closed homogeneous metric ∇·u = 3ȧ/a, so the clock freezes the expansion with no radius and no Λ in the action.
- The static closed leaf solves Einstein's equations with dust ρ = 3/(8πℓ²) and tension p = −ρ/3, giving ℓ = 8GM/(3πc²) on RP³.
- μ is arbitrary, because the clock rate adjusts to the matter.

**Already in the collection [exact].** This is exactly the Λ = 0, H = 1 member of the collection's round-reference family (8πp = −k, 8πρ = 3k). The supporting medium there already was the scaffolding.

**Caveats [open].**
- The clock violates the null energy condition.
- A rotating flow has no scalar clock, because hypersurface orthogonality u ∧ du = 0 fails.
- The 3π/8 normalization breaks the positivity guarantee under a full mass budget.
- ℓ is still set by GM.

---

## 6. The reviewer's response to this round

The reviewer read the r502 summary and judged it encouraging. The reviewer did not rerun r502, since the scripts were not attached. The points it adds or sharpens:

- **Selection must include the whole scaffolding.** The saddle in §1 (frozen 0.0993, relaxed −0.0625) shows that the projector being stable on its own is not enough once the centrade orientations can also vary.
- **The potential appears inside the inertia.** With weights w ∝ m/r³, the rotational-inertia factor r² leaves w r² ∝ m/r. The Newtonian potential therefore sits directly in the collective inertial selection. **[open]** Derive this weighting from the projective geometry itself, for example from the kernel K = cos2χ/sinχ or from 1/(ℓ sinχ), instead of choosing it to match Thirring.
- **Same stress, not the same theory.** The clock-supported leaf and the Λ = 0, H = 1 round-reference member agree on their background stress tensors. Their actions and perturbation dynamics can still differ, so the identification in §5 holds at the level of the background only.
- **A factor of two among the normalizations.** 3π/8 = 2 · (3π/16): the clock-tension value is exactly twice the dragging-matched value. The double cover, the ordinary–ortho pairing and the distinction between participation and gravitational identity are candidate sources of a factor of two. **[open]** No interpretation is assigned yet. The dragging calibration is a weak-field, flat-patch result; it needs a justified extension to the whole curved projective background before the three values can be treated as competing predictions.
- **The galaxy reading, reconsidered.** The strength of a galaxy's dragging and the orientation it imposes are different selection questions. A galaxy contributing about 10⁻⁶ of the strength of inertia may still fix much of the local structure and orientation of its rendered background. A small anisotropic contribution can choose among options that a nearly isotropic distant distribution leaves open. **[proposal]**

**Priority it sets, and I agree with it.** Find a projectively intrinsic Machian weighting law. Then test whether one surrounding matter distribution can account at once for inertial dragging, staticity, ℓ and G. That single calculation would join four branches that are currently independent.

## 7. Entry 819: the Machian background is one's own galaxy

**The proposal [the author's].** Entry 819 holds that the Machian background is one's own galaxy, unrelated to other galaxies. Under the projection-view-as-galaxies reframe, each galaxy is its own realization of ordinary space. The reviewer's reply:
- The selection becomes galaxy-specific: each galaxy A has its own stationary structure S_A = (W_A, Π_A, J_A, ℓ_A, Ω_A, …).
- Other galaxies are other renderings, related by maps T_AB. This is where hopscotch and reindexing would act on astronomical scales.
- My estimate that a galaxy supplies only about 10⁻⁶ of its own inertial background assumed that distant matter sets the normalization. That assumption is exactly what Entry 819 rejects.

**The tension the reviewer identifies [exact, from §4].** If the galaxy is the whole background, the staticity models need GM_gal/(c²ℓ) ~ 1. An ordinary galaxy has GM/(c²ℓ) ~ (v/c)² ~ 10⁻⁶. The reviewer's way out is that the scaffolding's stiffness need not be proportional to the stars' rest mass. Pair and triple terms in the selection could make the galaxy's realization rigid even where its Newtonian potential is small. The ambition is ℓ_A = ℓ[C_A] and G_A = G[C_A], with G effectively universal across galaxies and ℓ allowed to vary. **[proposal; open]**

**A sharp test of the galaxy-local version (r503) [numerical].**
- **Mass weights corotate with the disk.** The reviewer's selection 𝓘ω = L, applied to the galaxy alone with mass weights, picks a background that turns with the disk. For a flat-curve exponential disk, ω = v/(3h_R) = 24.4 km/s/kpc ≈ **5.2 mas/yr** (v = 220 km/s, h_R = 3 kpc). The Sun's own orbital rate is 5.7 mas/yr.
- **That is the size the tests probe.** Gravity Probe B measured gyroscope frame dragging as −37.2 ± 7.2 mas/yr relative to a guide star tied to the quasar frame. Lunar laser ranging and VLBI show only a small relative drift between the planetary dynamical frame and the extragalactic frame. Gaia's analyses assume that the Solar System's local inertial frame does not rotate relative to distant quasars.
- **Potential weights don't rescue it.** With m/r³ weights and only galactic matter, there is no large outside sum in the denominator. The dragging fraction is then of order one, not Thirring's ~(v/c)², so the frame corotates again.
- **A non-rotating component would.** A non-rotating halo holding 50% of the mass (uniform, 20 kpc) cuts the selected rate to 1.3 mas/yr; one holding 90% (30 kpc) cuts it to 0.08 mas/yr.
- **So the galaxy-local version must pick ω ≈ 0.** The galaxy's stars carry a large net angular momentum, so the participating weights must give zero net angular momentum, which is Lynden-Bell and Katz's condition. A large non-rotating scaffolding or halo component would do it; the stars' own mass weights do not.
- This is a concrete, restrictive target for the scaffolding action. It also connects with the reviewer's point (§6) that a galaxy may set the orientation of its background while contributing little to its strength.

## 8. Status

| statement | status |
|---|---|
| wider-action formulas (δH, τ, Schur, fluctuation term) | exact / numerical |
| at ordinary configurations gravity enters only through residues or τ | exact |
| τ's invisible part is conserved dust | numerical |
| the compromise is a saddle in centrade orientations | numerical |
| hops change log det K at fixed value; critical hop 0.436 | numerical |
| stiffness as inertia | negative in this model |
| Entry 811 numbers | independently reproduced |
| Machian selection matches Thirring only with potential weights, ΣGm/(rc²) = 3/4 | numerical |
| a galaxy's self-dragging share is about (v/c)² | estimate |
| ℓ and G enter only through GM/(c²ℓ); three normalizations disagree | exact |
| static leaf from clock tension, no Λ | exact (homogeneous); stability open |
| clock leaf = round-reference Λ = 0 member | same background stress; actions may differ |
| 3π/8 = 2·(3π/16) | exact; interpretation open |
| galaxy-local background with mass weights rotates at ~5 mas/yr | numerical; in tension with frame tests at that level |
| a non-rotating component (90%) brings it to 0.08 mas/yr | numerical |

## 9. Next steps

1. Derive a projectively intrinsic weighting law and use it to compute dragging, staticity, ℓ and G from one matter distribution, including whether the factor of two between 3π/8 and 3π/16 has a structural origin.
2. Dragging and staticity each fix GM/(c²ℓ), and they disagree unless the "participating mass" is less than the whole leaf. Deciding which identification survives is the sharpest test.
3. Derive the clock T from the real-form fit (W* → J* → u* → T*), and test hypersurface orthogonality on the Kerr-on-leaf geometry.
4. Add relational (mixed) terms and a dynamical law before reading stiffness as inertia.
5. For the galaxy-local hypothesis, find a scaffolding action that makes a weakly gravitating galaxy static on its own and leaves its local frame non-rotating relative to rendered quasars (zero net participating angular momentum).
6. Send calcs_r499–r503 to the reviewer.

## References

- H. Thirring (1918); D. R. Brill and J. M. Cohen, *Phys. Rev.* **143** (1966) 1011.
- C. W. F. Everitt et al., "Gravity Probe B: Final Results", *Phys. Rev. Lett.* **106** (2011) 221101.
- J. Barbour and B. Bertotti (1982); J. Barbour, arXiv:gr-qc/0211021.
- D. Lynden-Bell and J. Katz, "Classical Mechanics without Absolute Space", arXiv:astro-ph/9509158.
- N. Afshordi, D. J. H. Chung and G. Geshnizjani, "Cuscuton", arXiv:hep-th/0609150.
- A. H. Chamseddine and V. Mukhanov, *JHEP* **11** (2013) 135.

- B. Bertotti, I. Ciufolini and P. L. Bender, "New test of general relativity: measurement of de Sitter geodetic precession rate for lunar perigee", *Phys. Rev. Lett.* **58** (1987) 1062; "Constraining Mach's principle with high precision astrometry", arXiv:2105.05337.

*Calculations: `calcs_r502/`, `calcs_r503/`.*
