# R1513: how matter bends the radial fibers (December 29, 2026, Claude Opus 5.6)

For Paper III, the paragraph "The radial fibers" after Proposition 10, the text after Proposition 11 and the first open question, Paper I (after Theorem 43), Paper IV, Subsection 1.1, active_count and the guide. Checks: code/r520_round1513.py, parts F, G, H and L.

The question of the author, in his journal since Entries 15 and 158: when matter bends the leaf away from a perfect three-sphere, what is the rule for the fibers that lead from one leaf to the next?

## The rule

1. Every leaf bends evenly, by 1/l at every place and in every direction, as a sphere of the radius l does: K_ij = h_ij/l.
2. The fibers cross the leaves at right angles, and each carries its lift z from leaf to leaf.
3. The gap N dl between neighboring leaves obeys Lap N = 4 pi G rho N + 3(1 - N)/l^2. Where N changes along the leaf, the fiber bends, by -grad ln N, and this is the pull.

## The derivation

Let the four-space have the metric N^2 dl^2 + h_ij dx^i dx^j, with fibers x = const. Then K_ij = (dh_ij/dl)/(2N). For any such space (Gauss and Codazzi)

    R = K^2 - K_ij K^ij - 2 G_nn,                                  R the curvature of the leaf, G_nn Einstein's tensor along the fiber
    R_nn = -(1/N) dK/dl - K_ij K^ij - Lap N / N,
    R^(4)_ij = R_ij - (1/N) dK_ij/dl + 2 K_ik K^k_j - K K_ij - (1/N) D_i D_j N,
    R_ni = D^j K_ij - D_i K.

Put in K_ij = h_ij/l on the leaf and on its neighbor. Then K = 3/l, K_ij K^ij = 3/l^2, dK_ij/dl = (2N - 1) h_ij/l^2, and

    R = 6/l^2 - 2 G_nn,
    Lap N = -R_nn N + 3(1 - N)/l^2,
    R_ij - D_i D_j N / N = R^(4)_ij + (3/l^2 - 1/(l^2 N)) h_ij,     and nothing crosses, R_ni = 0.

Matter at rest on the leaf is a set of lines along the fibers. In imaginary time T_ab = -rho n_a n_b, so G_nn = -8 pi G rho, R_nn = -4 pi G rho and R^(4)_ij = 4 pi G rho h_ij. This gives

    R = 16 pi G rho + 6/l^2,
    Lap N = 4 pi G rho N + 3(1 - N)/l^2,
    R_ij - D_i D_j N / N = (4 pi G rho + 3/l^2 - 1/(l^2 N)) h_ij,

without a cosmological constant. The first two follow from the third and its trace as well. The script tests the general form for leaves of random shape, with a gap of random shape that changes from leaf to leaf.

**It is the law of the galaxies.** Paper III, Proposition 12, has a leaf at rest in time, with the constant Lambda and a pressure lambda/N that holds its volume. For Lambda = 3/l^2 and lambda = 1/(4 pi G l^2) its equations at rest are the same three, with N the rate of clocks. So the gap between leaves and the rate of clocks are one function. The operator Lap + 3/l^2 for weak matter, which gives cos 2chi/sin chi, needs no held volume in the four-space.

**The constant.** Lambda = K_ij K^ij = 3/l^2 is the bending of the leaf. So it can differ from galaxy to galaxy, and nothing has to supply it.

**The closing mass.** The curvature of a round leaf is 6/l^2 = K^2 - K_ij K^ij. Whoever reads it from inside as matter finds M = (1/16 pi G) times the integral of R, which is (3/8) pi l c^2/G on the events. For our galaxy, with l = 20.8 kpc, this is 5.1 x 10^17 suns, 8.5 million times the visible mass. It is no matter but the bending seen from inside. Times l it is the edge term (1/8 pi G) integral of K of the flat ball. Since it grows as l at one value of G, it cannot be what sets G.

## How exact it is

* **One body: exact.** Schwarzschild's four-space f dt^2 + dr^2/f + r^2 dOmega^2, f = 1 - 2M/r, with imaginary time is cut by the leaves r_s^2 = f - r^2/l^2 (s the length along the leaf). Their normal has the part r/l along r, so K = 1/l across, and d(r/l)/dr = 1/l along. They exist for l > 3 sqrt(3) M.
* **Many bodies: to first order.** Let bodies m_i lie on lines u_i through one point of flat four-space, with p_i = u_i.z. The linear field is h = sum 2 m_i (1 - 2 u_i u_i)/rho_i. The points

      x(l, z) = l z + 2 sum_i m_i [ arcsin(p_i) u_i - sqrt(1 - p_i^2) z ]

  give the metric (1 + 2 Phi) dl^2 + l^2 (1 - 2 Phi) dOmega^2 without a mixed part, with Phi = -sum_i (m_i/l) F_3. (The vector form is ChatGPT's. It is the pair of moves in the proof of Proposition 10(e).) So z = const is a fiber at right angles to the leaves, and since Phi goes as 1/l the leaves bend evenly. In these coordinates the fiber is a straight line that misses the point by about 2 G M/c^2. What bends it is the metric.
* **Beyond.** Bodies that pull on each other shear the leaves in the second order. The rule is then that each leaf has one mean bending K = 3/l, and Lap N = (4 pi G rho - s^2) N + 3(1 - N)/l^2 with the shear s. If all leaves were evenly bent, the traceless part of their curvature would have to be the same tensor on all of them, up to one factor at each place. That holds for one body and not in general. In a galaxy this is a part in a million of the effect.
* **On the events** the leaves near a round one exist and are the only ones, because Lap + 3/l^2 has no zero mode among even functions (ChatGPT's remark). On the lifts its zero modes are the four moves of the origin.

## Cosmology has the same equation

Let the size of a closed space be any function a(r), with r a time or a direction of space. For matter at rest Einstein's equations say to first order

    d_chi (Phi' + (a'/a) Phi) = 0,          (Lap + 3) Phi = 4 pi G a^2 (rho - mean) on the unit sphere.

The first gives Phi ~ 1/a. The second is the equation of cosmology for matter at rest in a closed space, with 3 = 3K and K = 1 (W. Hu, astro-ph/0402060). The leaf at rest has a = l, the leaves of the four-space a = r. A closed space asks for a density that goes as (1 + a'^2)/a^2 if r is a time and as (1 - a'^2)/a^2 if it is a direction of space. For a = r this is zero: the growth of the leaves balances their curvature, so nothing has to fill them. In this form the open question is how large the space is when we look, and not what holds it. (The remark is the other Claude's, note 13. Part F of the script checks the equation for a size that changes in any way.)

## In our galaxy

The bending of a fiber is V^2/(c^2 R) with the flat ruler R = l tan chi. Over the length l this turns it by 1.5 x 10^-6 at the Sun (229 km/s, 8.2 kpc) and by about 4 x 10^-7 at R = l. Every star bends the fibers around it by the same rule. At a fixed bending the volume of the leaf falls by the share 4m/(pi l), which is the constant in Proposition 11(c).

## Half a line

A body at one lift alone is half a line. Its potential is (1/pi) times the integral of 1/|x - tu|^2 over t > 0, (1 - chi/pi)/(r sin chi). With the factor of spin two it is (1 - chi/pi) F_3, and

    (Lap + 3)[(1 - chi/pi) F_3] = (8/pi) cos chi

away from the body, a linear function. The two halves of a line add up to F_3. The divergence of the field of half lines from one point is sum_i m_i u_i/(pi |x|^2). Einstein's equations ask that it vanish. So half lines can start at one point only if their momenta add up to zero there, sum m_i z_i = 0. This is the balance that selects the reference in Paper I (Theorem 43) and lets lifts have a response in Paper III (Proposition 11(d)). So the reference that records select is the point at which the lines of all bodies can meet. One body alone has to go through the point, and so it has a closed leaf exactly if opposite lifts are one event.

## What is still put in

* That the four-space obeys Einstein's equations, that the bodies of a galaxy are lines through one point, and that all are read at one distance from it.
* The size. Nothing here says why l^2 goes with the visible mass. One way: the lines of a galaxy have the action M c l from the point to the leaf. If only the sum of the volumes of all leaves is held, and empty flat space counts for nothing, then the sum of M l is stationary where M/l^2 is one number for all, which is the law of Tully and Fisher with its four. With the sum of the four-volumes held it would be M/l^3, and a three. The stationary point is a maximum of the sum. ChatGPT has another way, a count of steps in proportion to the edge term, which goes as l^2. Its unit is free, and one Hubble time for it would give k = 0.85 and not 35.
