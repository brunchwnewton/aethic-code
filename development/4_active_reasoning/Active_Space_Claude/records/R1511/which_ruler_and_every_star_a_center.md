# R1511: which ruler, every star a center, and the pole by the observer's clock (December 29, 2026, Claude Opus 5.6)

## What came in

A note of the Claude that keeps the author's site ("note 12") with a script of its own. The script was read and run here: 57 of its 57 checks pass, its tables included. Its points are taken over with one exception. It proposes that a Doppler shift, like the bending of light, is read by gravity's ruler. That does not survive the test below, and testing it uncovered a mistake of my own in Paper III.

Notation: the leaf is a three-sphere of radius l with the ruler h = l^2 (dx^2 + sin^2 x dO^2), the picture is flat with R = l tan x, and s = 1/cos x = sqrt(1 + R^2/l^2). The potential of a mass is Phi = -(GM/l) F3(x), F3 = cos 2x / sin x. V is the speed of the law, V^2 = (GM/l)(1 + 3t^2)/(t sqrt(1 + t^2)), t = R/l.

## 1. What is carried from the leaf to the picture (Paper III, Section 2; Paper IV, Subsection 1.1)

**A ring.** On the leaf its length is 2 pi l sin x and its curvature is cos x/(l sin x) = 1/(l tan x) = 1/R. In the picture its length is 2 pi R and its curvature 1/R. So the curvature agrees, and the lengths differ by s.

**A free body.** On the leaf it circles at the speed for which (speed)^2/R is the pull, and that is V. In the picture, with the same clock, it covers the longer ring in the same time, so its speed is s V. For t large s V grows like R, and no curve would be flat.

**So the law needs a premise that was not written down.** What is carried over is the curvature of a path: the pull on the leaf over the square of the speed, and twice that for light. Then a body circles in the picture with the speed V by the flat ruler.

**Test 1, 132 galaxies.** Let the speed in the picture be s^m V. With the constant from light, m = -0.05 (-0.10 to 0.05) at the stellar ratios 0.5, 0.6 and 0.7. The errors at m = -1, 0 and 1 are 67.6, 22.9, 149.3 km/s (ratio 0.5), 60.2, 21.7, 126.6 (0.6) and 54.2, 21.4, 109.5 (0.7).

**Test 2, our own galaxy.** A Doppler shift in another galaxy might be read by the ruler of the leaf, so test 1 alone does not decide. In our own galaxy distances and the motions across the line of sight are seen (Eilers and others 2019, 38 speeds from 5 to 25 kpc). With 38 solar masses per square parsec of stars near the Sun, k = 35 and l = 20.8 kpc:

| kpc | 8 | 15 | 20 | 25 |
|---|---|---|---|---|
| V | 219 | 196 | 191 | 190 |
| s V | 235 | 242 | 265 | 297 |
| measured | 229 | 217 | 201 | 198 |

The errors are 15.4 km/s for V and 46.0 for s V. With 34 to 42 solar masses and k = 30 to 40 the best m is 0.01 to 0.42, the error at m = 0 is 9 to 24 and at m = 1 it is 35 to 62 km/s. Beyond the Sun, within 30 degrees of the line to the center, only a tenth of the square of the rotation is seen along the line of sight, so this test is one of motions across it.

**Light.** Let a ray run free on the leaf in the metric -(1 + 2 Phi) dt^2 + (1 - 2 Phi) h. Across the ray the displacement d obeys d'' + d = 2 (gradient of Phi across the ray), with the angle y along it from -pi/2 to pi/2. At the ends it is the integral of cos y times that gradient. The ray meets the equator, the infinity of the picture, at a slant, and this turns its direction there by d/cos a, where tan a = p is the distance of closest approach in units of l. The whole turn is

    4 p (GM/l c^2) times the integral from 0 to pi/2 of (-F3'(c)) cos y / sin c dy,   cos c = cos y cos a.

For p large -F3'(c) is 3 cos c, and the turn is 12 (pi/4) = 3 pi, in GM/l c^2. Twice the pull along a straight line of the picture gives 6 pi. Following the ray over the sphere by a numerical integration agrees with the formula to one part in 10^4. The ratio of the two is 0.70, 0.58 and 0.50 at p = 0.5, 1 and 10.

The four lens speeds of Subsection 3.4 then ask for k = 9.0 (8.0 to 10.5) for a free ray, and for 34.8 (30.2 to 40.2) with twice the pull. With k = 9 all far speeds are higher by 1.40.

**What was wrong.** Paper III said that light and orbits feel one potential on the leaf, "so" the leaf bends light as its apparent halo would. A ray that is free on the leaf bends half as much. The sentence needed the premise above. All fitted numbers were made with twice the pull in the picture, so none of them changes.

**The three statements of note 12** that exclude one another (all that is seen keeps to the flat ruler; bodies are free by h; light goes by h) are resolved by giving up the third, and with it the second as a statement about what is seen. The leaf sets the size of the pull and nothing else.

## 2. Every star a center (Paper III, Subsection 3.2 and question 3)

**The space.** Stretch the ruler of the leaf by s. With d sigma = dx/cos x, that is tan x = sinh sigma, it is s^2 h = l^2 (d sigma^2 + sinh^2 sigma dO^2), hyperbolic space of the radius l. Its spheres have the size they have in the picture, R = l sinh sigma, and all its places are alike. Lengths along the radius are shorter than in the picture.

**The pull of a mass.** Let Psi = -(GM/l)(coth sigma - 3 sigma). Then the pull is GM/(l^2 sinh^2 sigma) + 3 GM/l^2 = GM/R^2 + 3GM/l^2: Newton's pull and a constant one. A free body circles with the square of the speed l tanh sigma times the pull, which is (GM/l)(1 + 3 sinh^2 sigma)/(sinh sigma cosh sigma), exactly V^2.

**The equation.** coth sigma is harmonic away from the mass, and the Laplacian of sigma is 2 coth sigma/l^2. So Lap Psi = 4 pi G M delta + 6 GM coth sigma/l^3, and Lap Lap Psi = 4 pi G (Lap - 6/l^2) rho.

**The sum.** Each ring of stars and gas pulls from its own place, with sigma the hyperbolic distance and its mass that of the catalog. Nothing is read from a density. The table has the error in km/s over the 1,079 outer speeds of the 132 galaxies, with both constants from the bending of light.

| stellar ratio | 0.5 | 0.6 | 0.7 |
|---|---|---|---|
| hyperbolic space, star for star | 24.5 | 22.3 | 21.1 |
| leaf, density read from the picture | 22.9 | 21.7 | 21.4 |
| empirical relation | 22.7 | 23.2 | 24.4 |
| hyperbolic over leaf | 1.07 (0.98 to 1.15) | 1.03 (0.94 to 1.11) | 0.99 (0.90 to 1.06) |
| one speed given: hyperbolic, leaf, empirical | 11.9, 9.2, 9.8 | 10.6, 9.1, 9.2 | 10.5, 9.9, 9.2 |
| its own best constant k | 28 (24 to 34) | 34 (30 to 40) | 40 (34 to 46) |

Counted star for star the leaf itself misses by 35.7 km/s. With every galaxy counted once the errors are 20.9 (hyperbolic), 20.7 (leaf) and 22.4 (empirical). For our own galaxy the sum gives 211, 193 and 189 km/s at 8, 15 and 25 kpc, with an error of 19.2 km/s, and a pull toward the plane of 76 solar masses per square parsec, where 68 +- 4 are measured.

**What it gains and what it does not.** The input that a density is read from the picture, the least motivated of the four, is not needed there. The shape of a single curve comes out less well. Light is not free on this space: images of galaxies reach far beyond l, where a straight line of the picture is far from a straight line of the hyperbolic space, and for a source beyond l the parallax would not fall below 48 microarcseconds in our own galaxy.

## 3. One force between two bodies in flat space (not in the papers)

The same law of a point can be taken as a force between any two bodies of flat space,

    (G m m'/r^2) (1 + 3 r^2/l^2)/sqrt(1 + r^2/l^2),   potential (G m m'/l)(3 arsinh(r/l) - sqrt(1 + l^2/r^2)).

There is one ruler for everything and nothing to be carried over. Star for star it gives 25.7, 23.2 and 21.7 km/s at the three stellar ratios and 14.3, 12.6 and 12.1 with one speed given. Its own best constant is 26 (22 to 30), 30 (26 to 35) and 38 (32 to 41). Inside extended disks its curves rise too slowly, which is why it is not in the papers.

## 4. The pole by the observer's clock (Paper IV, Subsection 2.4)

Lengths in c/H0. The static metric -N^2 dt^2 + dl^2 + r^2 dO^2 with the density rho and the stresses S obeys r'' = (1 - r'^2)/(2r) - 4 pi G rho r and N'' + 2 N' r'/r = 4 pi G (rho + S) N. Without matter the pole has 8 pi G rho_p = 4/r and 4 pi G (rho_p + S_p) = -2/r, with N^2 = 1 - 2r. In the paper both keep these forms when matter is added. The new form keeps rho_p N^2 in place of rho_p, that is 8 pi G rho_p = (4/r)(1 - 2r)/N^2, and rho_p + S_p as before.

| form | density of matter with both | supernovae, against the flat model | 13 distances |
|---|---|---|---|
| flat model | 0.304 | +2.5 | 11.2 |
| paper | 1.28 | +8.1 | 40.7 |
| pole by the observer's clock | 1.25 | +2.4 | 21.4 |

For the new form alone: the 13 distances give 1.26 +- 0.04 (chance 0.029), those up to z = 1.5 give 1.05 +- 0.08 with 9.8 (chance 0.37), and the supernovae give 1.20 +- 0.15. It was picked from nine forms after the fit, namely the density times q^n and the push times q^j with q = sqrt(1 - 2r)/N. The others with both sets of data have, for (n, j): (1,0) 32.4, (3,0) 23.4, (4,0) 39.6, (2,2) 42.0, (2,1) 27.4, (0,2) 44.3, (0,1) 36.6, where the new form (2,0) has 23.8, the paper's (0,0) 48.8 and the flat model 13.7. So the paper calls it a hint. The newer value of DESI at z = 2.33 leaves it at 21.7.

Not in the paper: a density that grows with depth does not help.

## 5. Both ends held (paper on records, Section 8)

Let the amplitude from S to T be a = <T| U |S>, and change the evolution by dU on one side. Then d ln a = da/a has the real part d ln p/2 with p = |a|^2, and the imaginary part is the change of the phase. Sum over a complete set of ends T, each with its chance p_T = |a_T|^2. The sum of p_T da_T/a_T is <S| U^+ dU |S>, which has no real part because U is unitary, and its imaginary part is the expectation value of the change of the action. So the real halves cancel in the sum and the imaginary ones leave the expectation value.

In active space the amplitude is <T,S>^(-2), and for a motion X it changes by -2 <T,XS>/<T,S>. If both ends are one reference, <T,XT>/<T,T> is imaginary, so there is no real half. Between two ends the imaginary half can lie outside of all values that a measurement finds: with S at |t| = 1/2 and T opposite, the mean level is the sum of d (d+1) x^d over the sum of (d+1) x^d at x = -1/4, which is 2x/(1 - x) = -0.4, while every level is zero or more.

**Where this comes from.** The author's long paper on a real framework asks for a source of gravity that is real and keeps both nodes, rejects the complex weak value, and says that its own prescription loses the first node. The half that goes with the phase is real, keeps both ends, and has the expectation value as its mean over the ends. The size p of Proposition 17(d) is in the other half. Which of them gravity reads, or both, is left to the author.

## 6. The amplitude of a step (Paper I, Proposition 38), made exact

* "None is missing" is now derived. If the amplitude does no more with a change of the reference than its pairing does, it is homogeneous in the pairing, so a power (1 - zeta)^(-p). Its first coefficient is p, and the rule c_1^2 = 2 c_1 leaves p = 2 or p = 0.
* Part (b) holds for a date blurred by Cauchy's curve. A date blurred by Gauss's curve is no reference. At best it holds 0.96 of one.
* The order around a chain is that of steps from Z_(i+1) to Z_i.
* Equal weight for all axes need not be put in. As a function of the normal N the amplitude is (N^+ M N)^(-2). Under another spacing g of the normals the sum for this power changes by |det g|^(-2), one factor for all events, and for no other power.

## 7. Why the source is zero if nothing is held (paper on records, Proposition 17(c))

The motions of active space, U(2,1), have nine dimensions and take every event to every other, so five of them keep a given event. Their linear parts there leave one symmetric tensor of the weight of the metric, the metric itself, and none of the weight of a stress tensor. This replaces an argument with the larger group SU(2,2).

## 8. What was cut to keep the page counts

* **Paper III:** the held volume said in another way, the last sentences of "As an action" and of "What is seen of a body", the dimple that a body leaves in the picture (0.7 km for the Sun), the empirical relation turned round, a common factor with five numbers, the function nearly free, young and old stars in the disks and halos of 21 galaxies, a stretch taken backward, a sentence on Milgrom 1989, and the mean of F3 over a round shell.
* **Paper IV:** the parallax of the Galactic Center (it does not decide yet), some numbers on the empty sky, the two other ways to carry the pole, now in one sentence, the densities fitted apart, a dwarf galaxy without a halo, and the numbers of question 1, which are in Subsection 2.2.
* **Paper I:** two sentences on the angle of three events, one on the clock of a step, the equations of question 5, a second test in the conclusion, and three details in the appendix.
* **Paper on records:** sentences on black holes that the paper on the paradox has in full, one on a body whose step falls off as 1/t, one on discrete frequencies, a third way for two masses, and four closing sentences.

All of it is in the diffs in changes_R1511.

## What is put in, and what is open

Put in for galaxies: the held volume, one mass per unit area for all leaves, the curvature of a path as what is carried over, and the reading of a density or, in its place, the hyperbolic space. Open: why a path is bent by the pull of a space of which nothing else is seen, which of the two sums is right, why the far sky would be simplest by the observer's clock, and which half gravity reads between two held ends.

The numbers are from code/r520_round1511.py (30 of 30 checks).
