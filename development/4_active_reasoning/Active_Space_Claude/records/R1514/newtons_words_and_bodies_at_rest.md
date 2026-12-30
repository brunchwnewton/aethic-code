# R1514: the leaf's law in Newton's words, bodies at rest, and mass that changes along a fiber (December 30, 2026, Claude Opus 5.6)

For Paper III, Subsection 3.2 ("In Newton's words", "Nothing stays at rest") and the paragraph "The radial fibers" after Proposition 10, and for page 5 of the guide. Checks: code/r520_round1514.py, 19 of 19. The occasion were two notes of ChatGPT, "How a small Sun sees a leaf of massive bodies" and "One gravitational address, many active records". Units with G = l = 1 where nothing else is said.

## 1. In Newton's words

The law of the leaf is (Lap + 3/l^2) Phi = 4 pi G rho. Written as Poisson's equation it is

    Lap Phi = 4 pi G (rho + rho_2),        rho_2 = -3 Phi/(4 pi G l^2).

So a second density stands beside the visible one. For a body of mass m, Phi = -(Gm/l) F_3 and rho_2 = 3 m F_3/(4 pi l^3), positive for x < 45 degrees and negative beyond. Out to the angle x it adds up to

    m [cos x (1 + 2 sin^2 x) - 1],

which has its maximum (sqrt2 - 1) m at 45 degrees and is -m at 90 degrees. (Proof: the pull is (Gm/l^2)(cos x/sin^2 x + 2 cos x), and Gauss's law on the sphere of the area 4 pi l^2 sin^2 x.) That the whole is -m needs no function at all: no flux can leave a closed space. So the pull of a body ends at a right angle.

In the picture with its flat ruler the unseen part inside R = l is (2 sqrt2 - 1) m (Proposition 2(b)). The factor two between 2 sqrt2 and sqrt2 is s^2 at 45 degrees, the ruler. Beyond R = l the apparent halo of the picture goes on, although the second density of the leaf pushes there. The circles of the picture keep the curvature 1/R, and those of the leaf lose theirs toward the equator.

**The tide.** By Proposition 4(a), -DD Phi = -(dd phi)/s + h Phi/l^2. The first part is the tide of the picture, which in empty space stretches one way as much as it squeezes across. The second is an even push Phi/l^2 away from every place, or a pull where Phi < 0. So on a leaf the potential itself can be felt, and not only its slope. The parts of the whole tide add up to 3 Phi/l^2.

## 2. Two to six bodies (ChatGPT)

About any center, with X = x/l, s^2 = 1 + X^2 and w_i = (1, X).q_i for the unit vector q_i of a body,

    phi = (G/l) sum m_i H(w_i),            H(w) = (s^2 - 2 w^2)/(s^2 - w^2)^(1/2),

also for a body at infinity. At places where all pulls cancel, in units of G m/l^3 (a plus carries apart):

| Bodies | Tide | 3 Phi/l^2 |
|---|---|---|
| 2 at a right angle, halfway | 11.314, -5.657, -5.657 | 0 |
| 3 at right angles, their middle | 3.980, 3.980, -4.287 | 3.674 |
| 4 at right angles, the place farthest from all | 2.309, 2.309, 2.309 | 6.928 |
| 5 at equal distances, the place farthest from all | 4.361, 4.361, -0.294 | 8.427 |
| 6 at the widest equal distances (not at rest) | 2.449, 2.449, 2.449 | 7.348 |

All were computed anew here. For the four bodies the picture has no tide at all at that place. Its potential begins there with a constant and the product X1 X2 X3, and what a small body feels is the even push Phi/l^2 = 4 G m/(sqrt3 l^3) alone. The product is there because four directions of a tetrahedron allow no other cubic function and no quadratic one except X^2, and X^2 is excluded by the equation. It has no link with the cubic of active space.

## 3. Nothing stays at rest

**Statement.** Let bodies m_a be at rest on a leaf, held by nothing but their pulls. The balance is unstable. The square of the fastest rate of growth is at least

    (80/27) sqrt(3/2) G/(l^3 M) sum_{a<b} m_a m_b = 1.81 (G/l^3) (M - sum m_a^2/M),        M = sum m_a.

**Proof.** The energy is E = -(G/l) sum m_a m_b F(p_ab) with p = q_a.q_b and F(p) = (2p^2 - 1)/(1 - p^2)^(1/2), even in p, so each q may be taken with either sign. Let S be a symmetric traceless matrix of R^4 and move q_a to e^{eS} q_a, brought back to length one. This carries lines to lines. With n = q_a.Sq_b, a = q_a.Sq_a, b = q_b.Sq_b one finds

    p' = 2n - p(a + b)   (S counted twice, once for each body),

and for an orthonormal basis of the nine S, with sum_S (x.Sy)(z.Sw) = [(x.z)(y.w) + (x.w)(y.z)]/2 - (x.y)(z.w)/4,

    sum_S p'^2 = 2 (1 - p^2)^2,          sum_S p'' = -2p (1 - p^2).

With F' = p(3 - 2p^2)/(1 - p^2)^(3/2) and F'' = 3/(1 - p^2)^(5/2),

    sum_S d^2F = 2 [3 - p^2(3 - 2p^2)]/(1 - p^2)^(1/2) = 2 (3 - 3p^2 + 2p^4)/(1 - p^2)^(1/2) > 0.

So the nine second derivatives of E add up to a negative number. At a balance the first derivatives vanish and these are values of the Hessian, so one of them is negative. For the rate: the moves of one body have squares that add up to 9/4 - 3/4 = 3/2, so the kinetic terms of the nine add up to (3/2) M l^2, and the last factor is at least (20/9) sqrt(3/2) = 2.72, at p^2 = 1/3. The fastest rate is at least the mean. QED

**Reading.** The sum over S is the Laplacian on the space of all leaves on which the same lines can be read, that is, of all round shapes of the leaf. The energy has a Laplacian of one sign there, so it has no least value. This is Earnshaw's argument with the shapes of the leaf in the place of the places of a body. The cost of Paper I, which selects a reference from records, is convex and has one least value. So a balance of pulls is no way to select anything, and the balance of records is.

**What is known.** For the potential cot x on the three-sphere, which is Newton's there with one body at each lift, balances at rest are called special central configurations, and five equal masses in the regular simplex are among them (F. Diacu, C. Stoica and S. Zhu, J. Nonlinear Sci. 28, 1999, 2018; read as arXiv:1603.03342 through a summary of its text). In that reading nothing is said on whether they are stable. For cot x Earnshaw's own argument is enough, since that potential is harmonic. For cos 2x/sin x it is not, because Lap Phi = -3 Phi can have either sign, and the nine changes of shape are needed. Paper III makes no claim that the statement is new.

**Numbers.** Four bodies at right angles are at rest for any masses, since F' vanishes at p = 0. For equal masses their six changes of shape grow with the square 6 G m/l^3 of the rate, where the bound gives 5.44. Five equal ones at equal distances (p = 1/4) have 59 sqrt15/90 = 2.54 four times and 512 sqrt15/225 = 8.81 five times, where the bound gives 7.26. Both spectra are ChatGPT's and were computed anew. A search from 400 random places with three to eight bodies, half of them with different masses, found 396 more balances. All are unstable and obey the bound, with a least ratio of 1.10.

For evenly spread matter the nine changes are the harmonics of the second degree, and the square of the rate is 6.4 pi G rho = (8/5) 4 pi G rho, as it follows from (Lap + 3) with Lap = -8.

For many small bodies the time for a growth by e is at most a fifth of a turn at R = l. In our own galaxy that is 135 million years.

**ChatGPT's remark on the balance.** Five of the unstable changes of the five bodies keep the sum of the lifts, to first order. So the balance of Proposition 11(d) does not make an arrangement stable. By the statement above nothing does. The balance selects the reference at each moment, and the bodies move.

**A small body in the middle of four** (ChatGPT): with the mass e m the four move out to (sqrt3 + 10 e/9) l in the picture, and at e = 1 to sqrt15 l, where the five are at equal distances. Checked.

## 4. A mass that changes along its fiber

The rule of Paper III: leaves that bend evenly, K_ij = h_ij/l, fibers at right angles, the gap N. Let the source be T_ab = -rho n_a n_b + S_ab with S along the leaf, and let m = rho sqrt(h) be the mass of a fiber. The conservation of T along the fiber is

    dm/d ln l = -N sqrt(h) h^ij S_ij,

so a mass that changes needs a tension along the leaf. The second equation of the text is then

    sqrt(h) Lap N = 4 pi G (N m - dm/d ln l) + 3 (1 - N) sqrt(h)/l^2,

exactly, for leaves and gaps of any shape. A leaf feels N m - dm/d ln l in the place of N m. For weak fields the sum over all leaves is

    integral (m - dm/d ln l) d ln l = integral m d ln l - [m at the ends].

In his journal the author asked how the source of gravity comes about as an integral over the stress along the meridian (Entry 667, December 6, 2026, also 460 and 657). This is the answer for leaves that bend evenly: leaf by leaf the mass and its change count, and in the sum over all leaves the integral. A body at rest has the same mass on every leaf, and nothing changes for it. The weak form is ChatGPT's, who also gives the whole tension for one family of metrics. The exact form was derived here.

**Matter that is spread out and at rest.** If the tension vanishes and the density does not, T is conserved only where the gap N is constant along the leaf. So evenly bending leaves with dust at rest are exact only without matter or with evenly spread matter (ChatGPT's remark). Otherwise the rule holds to first order in the masses, as Paper III says, and beyond it the fibers of the bodies are bent too.

## 5. Corrections to R1513

* "For one body the rule is exact" holds outside its Schwarzschild radius. The gap N is positive there and turns its sign at 2.0008 GM/c^2 for l = 100 GM/c^2, and ever closer to 2 for larger leaves. ChatGPT pointed out that the two turning points of a leaf have gaps of opposite sign. Paper III says it now.
* The three galaxies UGC 2953, UGC 6787 and ESO 563-G021 make 52 percent of the difference between the leaf with its constant from light and the relation with its constant from the curves. With both constants from the curves it is 42 percent. The sentence is gone from Paper III, and the record of R1513 says which is which.
* Newton's law misses the outer speeds by 79.8, 73.1 and 67.3 km/s at the three stellar ratios with the matter that the leaf is given, and by 78.4, 71.7 and 65.9 with the curves of SPARC as they are. Paper III had 78.4 beside the other numbers and now has one matter for all.

## 6. Not taken, and why

* **One arrangement or another for our own universe.** In the program each galaxy has one leaf. The examples show what the law does, and none is proposed as a picture of the sky.
* **A distinguished plane from five bodies** as an origin of the normal of a galaxy. Paper IV has the normal from the lane.
* **A common calibration of two records along one fiber.** It rests on the kinetic action that R1513 left out.
* **The tension for one family of metrics**, S^i_j = -[(Lap + 2) U' - D^i D_j U']/2l^3. It is right (its symbolic check was read, not run). The paper needs only its trace.
* **Unequal responses of the lapse as a constraint** (its Section 6). Not used.

## 7. Cut to make room (Paper III)

* From Proposition 1(a) and its proof: "For a point source and the metric of Proposition II.11 with V = 1 + mu F_3, the exact speed of Remark II.13 is this form, with f = 1 - 2 mu F_3, multiplied by 1 + mu(U - 3F_3) + O(mu^2)." "For the exact speed write P = mu U and expand P/(1 + mu F_3 - P) and mu U/(1 - 2 mu F_3) to second order in mu."
* From Subsection 3.5: "More than half of the difference to the first comes from three fast galaxies, UGC 2953, UGC 6787 and ESO 563-G021, for which both fall short." "With the curves of SPARC as they are the ratio would be 0.84. That is the gas and not the law, because the outer speeds do not follow every bump of the gas." (The caption of Table 1 has the errors with these curves.)
* From Subsection 3.9: "With three they are 4.2%, 12% and 9%, and with one 8.5%, 23% and 21%."
* From Subsection 3.10: "Several masses or a flat disk leave the leaf round at this order, and so the picture." "The growth of the leaf. With l ~ M_b^p the curves return p = 0.44 (0.40 to 0.48) at the stellar ratio 0.5 and 0.46 (0.42 to 0.50) at 0.6. One mass per unit area is p = 1/2." (Table 2 keeps the first.)
* After Proposition 10: "The phase circle joins opposite points as well, but gravity does not divide it out: a quarter turn along it is the farthest place (Example I.13)."
* From Subsection 4.2: "(Among all metrics with these angles J is bounded below only for matter of bounded density, since a small enough place can be magnified at no cost.)" "New, to our knowledge, is the use: that the cost which selects a reference is the action of its leaf, that F_3 is the response at a fixed volume". "What holds the leaf also sets its inertial frame."
* From the third open question: "Read by density they spread by 0.01 (per volume) or 0.03 (per area)."
* From the abstract: that second derivatives alone single the law out (it is Proposition 4(d)).
