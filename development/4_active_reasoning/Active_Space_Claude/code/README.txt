What the papers use since rounds R1462 and R1463 (December 25, 2026). Paper IV holds what left Paper III: r520_one_function.py, r520_hubble_law.py,
r520_hidden_normal.py and r520_figures.py belong to it

  r520_leaf_law.py          the law of galaxies of Paper III, Section 3, with each star once, and beside it Milgrom's rule with the same function; its output, and the figures fig_matter, fig_leaf_law and fig_leaf_curves
  r520_galaxy_tree.py       Paper III, Subsection 3.9: galaxies blurred into groups that share one distribution of matter, each with its own stretch and zoom, up to a
                            single one; controls with mixed-up galaxies; the outer speeds of galaxies left out; the function that the groups share; where bulges end;
                            draws fig_leaf_tree.png with --figure FILE. Takes the tables of r520_leaf_law.py (--cache DIR), about seven minutes on two cores
  r520_galaxy_stretch.py    Paper III, Subsection 3.8: one radial function for each galaxy, as a stretch of its picture, as a factor on lengths and times and as a factor
                            on its density, for the leaf, Newton's law and the empirical relation; the light of one galaxy with the speeds of another; what the
                            stars would show; draws fig_leaf_stretch.png with --figure FILE. Takes the tables of r520_leaf_law.py (--cache DIR), about four minutes
  r520_celestial_law.py     the same law in the celestial space, the leaf in time, the orbit beyond infinity and the picture for every leaf; its output
  r520_static_sky.py        matter in a static sky (Paper IV, Subsection 2.4): the identities of its Proposition 4, the supernovae, the distances of DESI, two
                            lenses, and what the flat rotation curves of the galaxies add up to; its output, and the figure fig_static_sky (--figure FILE).
                            Needs the Pantheon+ files named under R1438 (--pantheon FOLDER), NumPy, SciPy, SymPy, Matplotlib; about 16 seconds
  r520_network_waves.py     active_network, Section 7: the field of a relation, relations of a body to itself, what is read and what is carried, twins, short waves,
                            a wave on a link, a fast body, lanes (20 checks, NumPy, about 20 seconds); draws fig_waves.png with --figure FILE (Matplotlib)
  r520_network_pool.py      active_network, Propositions 4(c), 5(b), (e), (f), 12(c) for light, and 13: ways to join line ends, the bounds on their number, a probe,
                            the action as the torsion of a lane, any matter at rest, the other networks as waves, the sums with a phase (17 checks, NumPy, seconds)
  r520_count_figure.py      active_count, Figure 1: the count at rest, from the two first panels of r520_network_figure.py (NumPy, SciPy, Matplotlib, seconds)
  r520_heat.py              active_count, Section 6 (Propositions 7 and 8): heat as the count at an edge, what it leaves open, the chance of an area (29 checks, NumPy,
                            SciPy, SymPy); draws fig_heat.png with a file name as its argument (Matplotlib)
  r520_across.py            active_count, Section 7 (Proposition 9): the relations across a sphere pair by pair, the closed leaf, a body on it, other dimensions, the time
                            of the count, edges that are not round, the leaves of galaxies (24 checks, NumPy, SciPy, SymPy, about ten seconds); draws fig_across.png
  r520_held.py              active_held, all propositions, and active_paradox (blocks 1, 12 and 14): records and unitarity, the clocks that held events leave, a body and its background, what pruned paths leave, the
                            split into creation and annihilation, heat as a count of turns, one click, diagrams with nothing held, black holes with the sum over edges,
                            time, scale (58 checks; NumPy, SciPy, two seconds)
  r520_held_figure.py       active_held, Figures 1 to 3 (NumPy, SciPy, Matplotlib)
  r520_network_mass.py      active_network, Section 9, and the last paragraph of Section 4 of active_count: the mass term of the links, the masses as sums over links,
                            the body's own propagator, events and observers from all views together (14 checks, NumPy and SymPy, seconds)
  r520_network_observers.py active_count, Sections 3 to 5, and active_network, Section 8: what all references agree on, lines from light, the count for observers who move, Einstein's action from the lines
                            of the two kinds (12 checks, NumPy, about 4 seconds); draws fig_observers.png with --figure FILE (Matplotlib)
  r520_vertex_networks.py   active_vertex, Section 6: counted networks as diagrams, one half and the spins, where one quantum lives (12 checks, NumPy, about 12 seconds)
  r520_network_motion.py    active_network, Section 6: blow-ups and the sum for each body in any motion, clocks, body and background, momentum on the links
                            (22 checks, NumPy, about 20 seconds); draws fig_motion.png with --figure FILE (Matplotlib)
  r520_network_space.py     active_network, Section 5: which tables are networks, links as boosts, cuts, necks and partings (20 checks, NumPy, seconds)
  r520_block.py, r520_network.py and their figure scripts belong to active_network since R1466; r520_split.py checks its Proposition 1
  declared_test.md          the test of that law on curves outside SPARC, fixed in advance
  r520_sparc_leaf_fits.py, r520_hidden_normal.py, r520_ellipticals.py, r520_figures.py are loaded by it
  r520_surface_density.py, r520_static_universe.py, r520_locked_leaf.py, r520_one_function.py, r520_hubble_law.py  the other statements of Paper III
The scripts of the withdrawn law with two pulls stay for the record: r520_events_and_rays.py (r520_one_function.py loads its data routines from it),
r520_each_star_once.py, r520_points_on_leaf.py, r520_strings_figure.py, r520_ring_diagnosis.py, r520_weight.py and r520_weight_family.py. So do
r520_axis.py's checks of jets, r520_event_medium.py and three_context_checks.py, whose statements left the papers in R1462.

Code for Paper III, "Galaxies on the Leaf" (active_iii.tex; formerly Section 6 of the companion), round r520.

r520_sparc_leaf_fits.py   fits, forecasts, controls and diagnostics; prints every number of the section
                          (also the readouts of the density and their weight scan, the shared center of ChatGPT's edition 0.15,
                          recomputed, the plateau control and the diagnostic of the gas)
r520_figures.py           draws every figure of the section (pass --out ../figures here)
r520_static_universe.py   the static response of the Einstein static universe, the projective weights, the cuscuton,
                          the family against the data, and the Solar System and wide-binary numbers (needs SymPy)
*_output.txt              the printed output of the two scripts, as cited in the paper
tables/                   per-galaxy fits and the table of prescriptions

Data, placed in ./data beside the scripts (not included here):
  SPARC_Lelli2016c.mrt and MassModels_Lelli2016c.mrt, the public SPARC release of Lelli, McGaugh & Schombert (2016), AJ 152, 157
  eilers2019_table1.csv, Table 1 of Eilers, Hogg, Rix & Ness (2019), ApJ 871, 120 (columns R_kpc, vc_kms, sigma_minus_kms, sigma_plus_kms)

Python 3 with NumPy, SciPy and Matplotlib (and SymPy for the third script). The first run builds the response grids and
fits every prescription (about twenty minutes on one core) and caches them in ./cache; later runs take seconds.
  python r520_sparc_leaf_fits.py
  python r520_figures.py --out ../figures
  python r520_static_universe.py

R1429: r520_event_medium.py checks Proposition prop:eventmap of Paper III (the map onto the events) and the requirement on a
mechanism of selection, with SymPy, in about a minute: python3 r520_event_medium.py (21 checks; output in
r520_event_medium_output.txt). The short reading edition is in active_short/ (compile active_short.tex with pdfLaTeX); its
code/ folder is ChatGPT's replay, kept as supplied, without its cached grids.

R1431: r520_ring_diagnosis.py (run after the fit script has filled its cache: python3 r520_ring_diagnosis.py --data DATA --cache
CACHE; seconds) computes why the reading by rings fails, tests the reading derived from the conservation of light, and (R1432) scores the reading of a thin layer; output in
r520_ring_diagnosis_output.txt.

R1433: active_room_checks.py checks the statements of Paper I on the readout as an area, loops that reverse a comparison,
motions that keep the relative connection and stationary action in a dark port: python3 active_room_checks.py, NumPy, SciPy and
SymPy, seconds, 28 checks; output in active_room_checks_output.txt. R1434 relabeled it to the statements of the merged paper:
Section sec:cosine (Proposition prop:roomarea, the device of eq:complement, Theorem thm:weight, the room of sec:roomtest),
Propositions prop:signloop, prop:strictflow and prop:darkvariation, Remark rem:groupflow and Example ex:straight; rerun, 28 of 28 pass.

R1435: three_context_checks.py checks Paper I, Appendix app:three (Propositions prop:threechannel and prop:closurescore, the
numbers on radiation and on a linear term) and Paper II, Remark rem:halfreturn: python3 three_context_checks.py, NumPy and SciPy,
seconds, 12 checks; output in three_context_checks_output.txt.

R1436: records_checks.py recomputes the statements added in ChatGPT's records edition (Paper I: Proposition prop:adder,
the test of sec:neutral, Theorem thm:common; Paper II: Propositions prop:roundsource and prop:rigidity and the constraint on three
comparisons; Paper III: Propositions prop:grouping and prop:discmarker, the column weight, eq:transferexact and the diagnostic H)
by methods separate from the edition's checks/check_records.py: python3 records_checks.py, NumPy and SciPy, seconds, 21 checks;
output in records_checks_output.txt. The edition's own checks are in ../checks/. Its checks/rehearsal.py was also rerun with
this folder's r520_sparc_leaf_fits.py and the kernel grids of round r520 in place of the copies in ../short-replay/: the
forecasts agree with checks/internal_forecasts.csv to 1.4e-7 km/s, and checks/check_records.py and checks/score.py pass on them.

R1437: localization_checks.py checks Paper I, Subsection sec:centradedef (the test for a map between renderings) and Paper II,
Subsection sec:visibility (the scalar result and the tensor counterexample): python3 localization_checks.py, NumPy, seconds,
9 checks; output in localization_checks_output.txt.

R1438: four scripts for the round of 22 December 2026, run after the fit script has filled its cache (--cache CACHE) and with the
data files above (--data DATA).
  r520_hubble_law.py        Paper III, sec:hubble and fig_distance.png: the identities of Proposition prop:hubble (21, with SymPy),
                            the supernovae with the full covariance, the lens ratios, the sizes. Needs the Pantheon+ release files
                            PantheonSH0ES.dat and PantheonSH0ES_STATSYS.cov in a folder given with --pantheon (not included here).
                            About half a minute with --data, ten seconds without.
  r520_surface_density.py   Paper III, sec:a0 and tab:ratio: the scatter of the mass relation against the visible surface density.
  r520_hidden_normal.py     Paper III, sec:plane, the Milky Way with the matter measured near the Sun, and Paper II, prop:onewave.
                            About a minute.
  r520_events_and_rays.py   Paper III, sec:eventsrays, tab:eventsrays and fig_events_rays.png (--figure FILE). About half a minute.
Output in the *_output.txt files of the same names.

R1439: r520_one_function.py (needs the other r520 scripts beside it, the cache of the fit script and the data files above) proves the
identities behind Paper III, Propositions prop:rays, prop:poles and prop:where and Remark rem:small, and Paper II, Proposition
prop:equalfooting (20, with SymPy and by integration), scores the law of galaxies with the original function on SPARC, our own galaxy
and weak lensing, fits the constant that each data set returns with either function, places galaxies on the leaf, and draws
fig_events_rays.png and fig_one_function.png:  python3 r520_one_function.py --cache CACHE --data DATA --figures ../figures  (about a
minute; output in r520_one_function_output.txt). r520_events_and_rays.py is the earlier law with F0; active_iii_record.tex describes it.

R1440: r520_one_function.py also checks Paper III, Proposition prop:views (the turn between the lanes, the one event that two views share,
the tilt of a carried plane), computes the numbers of Section sec:ourselves, fits the one-number rule for the types of galaxies in clusters to
the tables of Dressler et al. (1997), and draws fig_crossover.png and fig_types.png. r520_figures.py: American spelling in the labels only.

R1449: r520_event.py checks every statement of active_event.tex (11 checks, a few seconds; output in r520_event_output.txt).

R1450: r520_centron.py gives the count of an isolated node for N bodies and reads it for one and for two (9 checks).

R1451: r520_split.py checks Paper II, Proposition prop:split, and the count of the electron (14 checks, a few seconds); r520_motion.py checks Proposition prop:motion (7 checks, under a minute; it imports r520_split.py, so keep the two together). r520_centrades_figure.py draws Figure fig:centrades. They need NumPy, mpmath and Matplotlib.

R1452: r520_axis.py checks what Paper II, Subsection sec:spinbeside, says of a spin measured twice and of a magnetic field (6 checks, a few seconds). r520_vertex.py checks the statements collected in records/vertex_paper_brief.md for a paper on Feynman vertices (23 checks, about 20 seconds). They need NumPy, SciPy and mpmath.

R1453: r520_imprint.py checks the two paragraphs at the opening of Section 5 of Paper II, Proposition 45(f) there, and the paragraph on null directions in Paper I, Subsection 2.3 (14 checks, a few seconds; NumPy and SciPy). r520_vertex_figure.py draws figures/fig_vertex.png for active_vertex from r520_vertex.py (Matplotlib). r520_vertex.py is now the check of active_vertex.tex. r520_block.py checks Propositions 50 and 51 of Paper II with the paragraphs after them (27 checks, a few seconds; NumPy, SciPy and mpmath), and r520_block_figure.py draws figures/fig_passage.png.

R1454: r520_network.py checks Propositions 52 to 54 of Paper II with the paragraphs after them, and the paragraph "Any number of legs" in Section 5 of active_vertex (29 checks, about ten seconds; NumPy, SciPy and mpmath). r520_network_figure.py draws figures/fig_network.png (Matplotlib).

R1457: r520_locked_leaf.py checks Proposition 8 of Paper III and the sentences after it (14 checks, about fifteen seconds; NumPy, SciPy and SymPy; output in r520_locked_leaf_output.txt). r520_strings_figure.py draws figures/fig_strings.png: python3 r520_strings_figure.py --figures ../figures. r520_one_function.py now also takes the lens galaxies and the far speeds with the extent of the matter (sections 3, 4 and 6 of its output) and runs for about two minutes.

R1458: r520_points_on_leaf.py --cache DIR puts the function of the leaf on the events as well and compares the outer errors (about a minute; output in r520_points_on_leaf_output.txt).

R1459: r520_each_star_once.py --cache DIR counts each star once (Paper III, Subsection 3.6): the identities, the outer speeds, the lensing, our own galaxy and the functions of other weights (about two minutes once its tables exist, about eight more to build them; output in r520_each_star_once_output.txt).
R1498: r520_time.py now also checks Proposition 45 of Paper I, what the phases do to the cost (11 checks). r520_event.py has the lists that nobody has matched, the running totals and the chance of a false match (18). r520_held.py has the entanglement of two masses with marks of their places (59). r520_locked_leaf.py has the leaves of the references beside the metrics that keep the angles (17), r520_network_pool.py the count with the ends of one kind alike and the exact gap (19), r520_vertex.py the closed forms for three equal legs (25), r520_one_hole.py copies whose starts agree in part (58), and r520_leaf_law.py the plateau far out and the spread of one mass for each reading of the rings (Section 14).
R1499: r520_time.py has the shorter proof of Proposition 45(b) of Paper I, the least value over all frames, and the planes on which the function depends on the null lines alone (14 checks). r520_event.py has three references, how stably they fix a list, and sums of functions of the events (22). r520_network_pool.py has the operator that the table of relations gives by itself, with charge, by integration on the sphere (22). r520_locked_leaf.py has a leaf whose scale responds, for even and uneven matter, and the mean over a shell (20). r520_vertex.py has the vertex of two spins one half and a photon (26), and r520_held.py a common mode that both masses push (61).
R1500: r520_angle.py is new. It checks Proposition 30 of Paper II, two meanings of one phase, with the curvature of active space computed from its metric, the horizons, the cubic, and what the two paragraphs after it say of the electroweak theory (21 checks), and draws its figure.
R1501: r520_neutrino.py is new. It checks Section 9 of active_held: names at the ends, the passage as three tilts, the pure limit, the hundred kilometers and the Sun, the cubic, and the two demands (19 checks). New parts in r520_angle.py (the four leptons as a count, pure and mixed renderings, the cloud of a node), r520_time.py (Proposition 45(d) of Paper I and times known in part), r520_centron.py (chains of references and the angle S/hbar), r520_locked_leaf.py (the scale on the events, and any amount of matter; about two minutes) and r520_network_pool.py (the shares as chances of a wandering path).
R1502: new parts in r520_time.py (the length of a null vector in every frame, the equality for open times, the two balances, a dated record among undated ones; 19 checks), r520_angle.py (the disagreement of renderings, the order of the mean and the square, the frames under the four turns, the Z as part of the other photon, fields of turns from one, two and several references; 42), r520_neutrino.py (a common part of the masses, three names behind one large matrix, what keeps and what breaks the pattern, the protected combination; 24), r520_network_pool.py (cylinder, sphere and throat of two blow-ups, and what a balance fixes; 26) and r520_locked_leaf.py (the direction in which a reference slides; 24, about two minutes).
R1503: new parts in r520_time.py (one dated record for every share, by a search over all planes; several dated records; a date that is not reported; two records that are one ray and still tip the frame; 26 checks, SciPy), r520_angle.py (how a turn of the lifts acts on a frame, the three cases, charges in thirds, the anomalies, the cube roots of unity, a Higgs field of two departures, twenty circling references; 51), r520_neutrino.py (names, rays and amplitudes; 25) and r520_network_pool.py (the radius that a probe reads; 28).
R1504: r520_round1504.py is new. It has one check or two for each statement added in the round: the two parts of the leaf's function and what each gives to the circular speed, the chance of the fit to the clustering distances, the dust that compensates a center for the two kernels, two rates that keep a readout, the second variation of the count and what happens at half of the ends, the number of networks as a permanent with van der Waerden's bound, a state of two copies that the exchange of the amplitudes alone changes, three massless legs, and a qubit with one record (13 checks; NumPy, SciPy and SymPy; seconds). r520_event.py has the statement of Theorem 8 for measures: what the two reflections do to the number h, the set that meets every chain once, totals over parts of it, and two reports without atoms that pass every chain and have no measure in common (25 checks).
R1505: new part in r520_time.py: the matrix of dated records and its square in active space, its determinant as a sum over triples with its bound, the phase of a departure as a date, which of the five turns keep a frame as a set, up to dates and with determinant one, a doublet with the charges of the Higgs field for every clock, ChatGPT's example of eight records in exact arithmetic with a test that its frame is the minimum of the cost, the anomaly equation n(2k - 3) = 3 and the two radii of 253 and 505 AU (34 checks; SymPy as well).
R1506: r520_round1506.py is new. It checks the statements added in the round, paper by paper: the constant for three references, the halves at the endpoint and what one, two and three references leave open; the conditions, the stiffness and the exact probe of the count at one half; the cost of a frame for a body at rest and two populations with one cost for every frame; mass ratios, the clock of determinant one and the anomalies; Gauss's law, the action, many bodies and the dimple in the celestial space; and the distances to the center of our galaxy by size and by parallax (39 checks; NumPy, SciPy, SymPy and mpmath; seconds). r520_galaxies.py is new. It has the four lens speeds, the outer speeds of 132 galaxies counted by speed and by galaxy, the identities of Paper IV, Proposition 1, and the cosmological constant of 123 galaxies and our own, with Figure 1 of Paper IV. Run it with --data ../short-replay --cache DIR; the two tables of the kernel are built in DIR first, in some minutes. Its tables galaxy_outer_speeds.csv, galaxy_scores.csv and galaxy_constants.csv are here. r520_static_sky.py has the clustering distances up to z = 1.5 and the pair at 2.33 by themselves, the three ways to carry the pole along, and a new Figure 3 of Paper IV.
R1507: r520_round1507.py is new (33 checks). A: the rule for stops, its general solution, the exchange of the steps, the Lorentz invariant case and the envelope over the weight. B: a small bend in de Sitter space and in a vacuum plane wave, with exact proper times. C: three events of active space (cubic and bracket, the rule, invariance, uniqueness, chains, the small triangle, the front of light, the reduction along the common phase). D: the common and the relative variation. E: the levels of Lambda(E + pC), the sums of the charge for N names, B - L, the two counts of Weinberg's angle, three null records for any mean record, and the group S(U(2) x U(3)). F: mixing as a comparison of groups of records. It needs NumPy, SciPy and SymPy and runs in a few seconds.
R1508: r520_round1508.py is new (20 checks). A: three events and the journey they do not see. B: the proper time from the turns of a step over all axes of the common phase. C: three names, the counts of Weinberg's angle, the first response. D: the product of three comparisons. E: the pressure, and sizes and parallaxes by gravity's ruler. r520_flavor_trials.py holds the equations of the trials on flavor, with solutions and residuals (used in no paper). Both need NumPy; the first also SymPy, the second SciPy.
R1509: r520_round1509.py is new (27 checks). A: the step as one matrix, its clock and its momentum. B: the amplitude of a step, its chances and its mean over all axes. C: every helicity. D: the chance and the action of a leaf. E: what a record leaves of the sum over all places. F: three counts of names. r520_flavor_inverted.py tests ChatGPT's three conditions on the neutrinos and solves the quark recipe for the inverted ordering (used in no paper; it needs r520_flavor_trials.py beside it). r520_round1508.py has two stricter checks (20 as before). Numbers 37 to 53 of Paper I are higher by two since this round; the notes above keep the old ones.
R1510: r520_round1510.py is new (15 checks). A: what crosses a surface cannot jump, and two states differ in it. B: two states differ as much at every date, and for its own reference a state is alike at all events. C: a mixture gives back its list of references and chances, and the heat of one quantum is a shell of references. D: the mean chance of two states is even at the reference halfway between them for equal chances and at none otherwise. E: the relation of a body to itself that a mean adds. F: the lean of the heat of N quanta. It needs NumPy and SciPy and runs in ten seconds. In the paper on records the neutrino's Proposition 18 is now 19; the notes above keep the old number.
R1511: r520_round1511.py is new (38 checks). A: a ring on the leaf and in the picture, and the leaf stretched into hyperbolic space, with its pull, its potential and its equation. B: a ray of light that is free on the leaf against twice the pull in the picture, and the constant that the four lens speeds then give. C: the speed in the picture as a power of the factor between the two rulers, for the 132 galaxies and our own. D: the sum of the stars on hyperbolic space, star for star. E: the same law as a force between two bodies in flat space (used in no paper). F: the second pole read by the observer's clock, nine forms, with the supernovae and the clustering of galaxies (only with --pantheon). G: the amplitude of a step around a chain, the powers of the pairing, the spacing of the axes, blurred dates, and the motions that keep an event. H: both ends held. I: the leaf in flat four-space, the function of a galaxy as gravity between straight lines through one point, and its 2 as the spin. J: the sum of D for a field of another spin (only with --spin, some minutes). Run it with --cache DIR --pantheon DIR (as r520_leaf_law.py and r520_static_sky.py; the tables of the kernel are built in DIR first if they are not there), in about a minute once they are. It needs NumPy, SciPy and SymPy.
R1512: r520_round1512.py is new (37 checks, a few seconds; NumPy and SciPy). A: two groups of records with two and with three names. B: a probe among three bodies, and the tables at the edge of one half. C: the steps of the proof for small errors in lists of events. D: four gluons in one order of the colors. E: the distances of the clustering of galaxies at a free and at the critical density, written to clustering_fits.csv. F: the 132 galaxies with any one left out, the flat speeds, and the four lens masses, written to lensing_four_masses.csv. G: the meridians of a four-sphere and the lines through one point. H: a record and the entropy it adds. Run it where galaxy_scores.csv and galaxy_constants.csv lie beside it. declared_test.md must not be changed any more: Paper III names its SHA-256.
R1513: r520_round1513.py is new (58 checks, a few seconds; NumPy and SciPy). A: active space as eight functions on the four-space, with their brackets. B: the lines T + x as all centrades, and one clock for the phase circle and the radius. C: light with a radius, what a place forgets, and the likelihood as a sum over the radius. D: the turn between two frames. E: the four-space made complex, and the turns that active space lacks. F: Einstein's equations on leaves that bend evenly, for leaves and gaps of any shape, one body exactly, many lines to first order, and matter at rest in a closed space of any size. G: the numbers of our own galaxy. H: half a line, and momentum at the point. I: how well records tell two references apart, and the two halves of a response with both ends held. J: small errors in lists of events, with the inverse maps, an upper bound for the power, and the traces of products of two groups. K: the clustering distances with a ruler for each depth, written to clustering_shapes.csv. L: leaves whose volumes are held together. r520_same_matter.py scores the law of Paper III and the empirical relation with one matter for both, and says how far the reading of the density hangs on the outer gas; it writes same_matter_scores.csv and needs the tables of r520_leaf_law.py (python r520_same_matter.py --data ../short-replay --cache DIR --out .). declared_test.md must not be changed any more: Paper III names its SHA-256.
R1514: r520_round1514.py is new (19 checks, a few seconds; NumPy and SciPy). A: the leaf's law as Poisson's equation with a second density. B: the potential of any number of bodies in the picture, and the tides where the pulls of two to six bodies cancel. C: bodies at rest, the sum of the second derivatives of their energy over nine changes of shape, the bound for the rate, and a search for balances from 400 random places. D: a mass that changes along its fiber, for leaves and gaps of any shape. E: where the leaves of one body stop being apart. declared_test.md must not be changed any more: Paper III names its SHA-256.
R1515: r520_round1515.py is new (34 checks, under a minute; NumPy and SciPy; it needs r520_round1514.py beside it). A: the frames of a closed leaf, a shell alone, two shells, Brill and Cohen's dragging, a medium with a flow. B: two groups of records and the reference that they select. C: the phase of four alternatives. D: inside a hole. E: the second charge, the two hands and the anomalies. F: two sums of the same three records. G: one record and the law of the distance; the link and the correlation. H: the second density, and the tides of a leaf summed. I: two constants of ChatGPT's test at short distance. declared_test.md must not be changed any more: Paper III names its SHA-256.
R1516: r520_round1516.py is new (13 checks, a few seconds; NumPy and SciPy). A: the two hands on the exterior algebra of the lifts. B: the charges of a family, the hypercharge and the fifteen states, the second charge with the names complemented. C: the angle as a count, and the area of two lifts. D: ChatGPT's model in which records select a hand. declared_test.md must not be changed any more: Paper III names its SHA-256.
R1517: r520_round1517.py is new (34 checks, about a minute; NumPy and SciPy). A to E: the correlation of a massless quantum by integration, on the sphere of lifts and on the leaf of lines; the second charge as an operation on the names and the anomalies of the fifteen states; matter that its pressure holds at rest, with ChatGPT's smooth example checked in another coordinate; a share of the records. F to K: the hands of a family from its anomalies; the one connection of the lifts; three counted lines and the contrast of a phase, the weight of three records; the sum over all counts; potentials from six and from sixteen frames; the profile of a record. L: one mass on two admitted spaces that turn. M: three reports and the bounds on the power. N: the trace of the heat of one quantum. r520_round1515.py and r520_round1516.py: three printed labels corrected, the checks are the same.
