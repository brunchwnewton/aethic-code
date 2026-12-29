# A declared test of the law of galaxies on curves outside SPARC

Declared on December 25, 2026 (UTC), before any such curve was used. It belongs to Paper III, Subsection 3.10, and replaces the test that earlier rounds declared for the law with two pulls.

**The law.** Every star and every part of the gas pulls once through cos 2x / sin x on a leaf of radius l, with c H0 = k G M_b / l^2, as in `r520_leaf_law.py`. Fixed: k = 35, H0 = 70 km/s/Mpc, stellar mass-to-light ratio 0.5 at 3.6 micrometers for disks and 0.7 for bulges, gas mass 1.33 times the atomic hydrogen, density per volume read point to point (ring weight cos^4), each component at its cataloged mass. Nothing is adjusted to a speed.

**The sample.** All galaxies of one published survey of resolved rotation curves that has near-infrared photometry and maps of atomic hydrogen for each galaxy, that shares no galaxy with SPARC (or after removing the shared ones), with inclination of at least 30 degrees and at least nine speeds. The survey is named before its speeds are read. Galaxies may be dropped only for reasons written down before that.

**The score.** The error is the root mean square of predicted minus observed speed over the outer third of the speeds of each galaxy, each speed weighted equally, as in Table 1.

1. The law with nothing fitted, over the empirical relation of accelerations at its published constant 1.2e-10 m/s^2: the ratio of the errors.
2. The same with every curve scaled through the last speed of the inner two thirds.

**The decision.** The law passes if ratio 1 is at most 1.20 and ratio 2 at most 1.00, where a ratio counts as larger only if its 95 percent bootstrap interval over galaxies lies above the bound. It fails if either ratio is larger in this sense. On SPARC the two ratios are 1.09 (1.03 to 1.15) and 0.96 (0.84 to 1.09).

**A second test on the same sample.** With the density on the leaf left free (`free_matter` with `light=False`), the matter asked for inside each tenth of the last radius over the visible matter there should have a median between 0.8 and 1.2 at every tenth. On SPARC it lies between 0.95 and 1.01.

**Note of December 25, 2026, later the same day.** Paper III was divided, and the subsection that states this test is now 3.11. Nothing in the declaration has changed, and no curve outside SPARC has been used.

**Note of December 29, 2026 (R1508), before any curve outside SPARC was used.** The declaration and its decision stand as written. Because a small sample with wide intervals passes under it, the report will also say for each ratio: within the bound, if the whole 95 percent interval lies at or below it; outside, if the whole interval lies above it; undecided, if the interval holds it. The errors with every galaxy weighted equally will be given beside those by speed, as a second number. (After ChatGPT's review.)
