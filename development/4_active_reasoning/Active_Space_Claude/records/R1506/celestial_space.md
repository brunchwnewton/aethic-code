# Gravity in the space that we survey: the constant of a galaxy, what shows it, and many bodies

December 28, 2026. The statements are in Paper IV (active_iv, Subsection 1.1) and Paper III (active_iii, Proposition 4 with the paragraphs after it, and "What is seen of a body"). Points 3, 5, 6 and 8 are only here in full. "ChatGPT's first note" is its document Gnomonic-Gravity, "ChatGPT's kit" its Galactic-Curvature-Kit, both of December 28. Their formulas were derived or computed again here. The proposal to open Paper IV with the constant of one galaxy, read where it appears in the gnomonic picture and with no leaf assumed, is the author's.

## The constant of one galaxy

1. **What is assumed.** Gravity at rest obeys Einstein's equation. Free bodies run along the straight lines of the surveyed space. The visible mass is all the mass. Then the ruler of gravity is h = dR^2/s^4 + R^2 dOmega^2/s^2 with s^2 = 1 + K R^2, and K = Lambda/3. The curvature term and the constant cancel in the Einstein-Hilbert density, at every place. So Lambda is no separate term in the picture. It is in the ruler and the volume, and in the law delta^ij + Lambda x^i x^j/3 for the second derivatives.
2. **Numbers** (code/r520_galaxies.py). Lambda = V^4/(3 G^2 M_b^2). For 123 galaxies it is 8.9e9 to 3.3e13 times the constant of cosmology, 1.20e-52 per square meter. It goes as M_b to the power -0.94 (-1.00 to -0.89). For our galaxy it is 1.17e-41 per square meter from 6.0e10 solar masses and 217 km/s at 15 kpc, and 7.3e-42 from the bending of light by other galaxies. The product Lambda G M_b is common to the galaxies, 3cH_0/35 from light and 0.85 times that from the orbits. Two galaxies with different constants do not share a space of constant curvature.
3. **Lambda and matter.** Einstein's equation at rest fixes 8 pi G rho/c^2 + Lambda for a density that is the same everywhere. ChatGPT's kit therefore writes "effective". Matter with this curvature would have 9,200 solar masses per cubic parsec for our galaxy. Near the Sun 0.097 +- 0.013 are found (McKee and others 2015).

## What shows it, and what does not

4. **Distances.** ChatGPT's kit proposes a test that is free of any choice at infinity. For light and rods that keep to h, the distance by size D_A and the distance by parallax D_P of one body obey 1/D_A^2 - 1/D_P^2 = K. It calls the test one that is yet to be made. It has in effect been made, and for our galaxy the answer is zero:

   | Body | By size or motion | By parallax | If rods and light kept to h with the radius 20.8 kpc |
   |---|---|---|---|
   | Center of the galaxy | 8.275 +- 0.009 +- 0.033 kpc, orbit of a star (GRAVITY 2021) | 8.15 +- 0.15 kpc, masers (Reid and others 2019) | 7.59 +- 0.12 by size |
   | G007.47+00.05 | 20 +- 2 kpc, motion | 20.4 (+2.8, -2.2) kpc (Sanna and others 2017) | 14.6 +- 0.9 by motion |
   | RR Lyrae stars of the halo | beyond 100 kpc by brightness (Cohen and others 2017) | | nothing beyond 20.8 kpc |
   | Globular clusters | by motion, brightness and counts | the same to about 2 percent (Baumgardt and Vasiliev 2021) | |

   The first line gives K = -0.00045 +- 0.00057 per square kpc against 0.0023 from the orbits. A radius below 38 kpc is excluded at two errors, for rods and light and not for gravity.
5. **What follows.** Rods, lamps and parallaxes show the flat space of the survey. Orbits and the bending of light show h. This fits what Paper III says of a body that is held together by its own pull: it has to be seen in the picture about its own center. A star, a rod and a telescope are such bodies. But it gives up the one ruler of general relativity for all things, and no law is known here that gives one ruler to a rod and another to an orbit. That is the most important open point of the opening of Paper IV.
6. **What ChatGPT's kit has that was not used.** Its title, its sentence that the distance test is open, and its interactive page, which was not run or reviewed here.

## The law in the surveyed space

7. **Gauss's law, the term at infinity, the action** (after ChatGPT's first note). The flux of s^-4 (delta^ij + x^i x^j/l^2) d_j phi through a closed surface is 4 pi G times the sum of m cos(chi) of the masses inside. The square of the gradient on the leaf with the term of the held volume is the square of the gradient of phi with the weight s^-4 (delta + xx/l^2), plus a term at infinity, R times the integral of Phi^2 over all directions. The exact law of Proposition III.13 has an action with the weight N_0^2 sqrt(det h).
8. **Many bodies** (after ChatGPT's kit). The energy of a pair is -G m m' (B^2/D - D/l^2)/(s s'), with B = 1 + x.x'/l^2 and D^2 = |x - x'|^2 + |x cross x'|^2/l^2. In the time tau each body is pulled along the straight line to every other. For weak bodies the picture of Proposition III.13 changes at first order. With e_a = G m_a/(c^2 l), z_a the cosine of the angle to the body a and t = sqrt(1 - z^2),

   X = x + sum over a of e_a (s/s_a) k(z_a) (a - x),

   k = 3z + [(2/pi)((1 + 2t^2 - 4t^4) arcsin z + z t) - z (1 + 2t^2)]/t^3.

   Close to a body k goes to 1/(2t), so the picture is shifted toward the body by G m/2c^2. For the Sun that is 0.74 km. The formula was checked against the two equations of first order (residuals of 1e-37) and against the sum over the harmonics of the leaf (2e-6, up to one projective map). It says how small the dimple of a body in the picture is. It is no force beyond the law of Paper III.

## Scripts

code/r520_galaxies.py (points 1 and 2), code/r520_round1506.py (points 4, 7 and 8). Sources: GRAVITY Collaboration, Astron. Astrophys. 647, A59 (2021). Reid and others, Astrophys. J. 885, 131 (2019). Sanna and others, Science 358, 227 (2017). Cohen and others, Astrophys. J. 849, 150 (2017). Baumgardt and Vasiliev, Mon. Not. R. Astron. Soc. 505, 5957 (2021). McKee and others, Astrophys. J. 814, 13 (2015). They were read in abstract or summary.
