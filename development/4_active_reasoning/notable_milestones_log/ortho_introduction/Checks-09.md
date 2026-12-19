# Reproducing the joint geometry calculations

*19 December 2026 · Cubic foundation v0.9*

The [offline reading edition](Common-Geometry-09.html) contains the five new chapters and three controls. [Part F of the foundation](projective_gravity_cubic_foundations_v0_9.md) is their cumulative text version. [Observations 136–147](Projective-Gravity-Observations.html#obs136) record the additions.

## What is being checked

| Calculation | Status of the test | Source and recorded run |
|---|---|---|
| Round distance, calibrated rotations and projective metric | 200 numerical examples, including four-direction finite differences. The formula follows from orthogonal projection of the normalized state derivative. | [Program](checks/common_geometry_09.py) · [Results](checks/common_geometry_09.txt) |
| Closed fiber and propagation | 101 discretized phases, Haar averages via a finite quadrature, 12 noncommuting sequences with 512 paths each. The tetrahedral label projector has rank two. | [Program](checks/common_geometry_09.py) · [Results](checks/common_geometry_09.txt) |
| Joint spectrum | Direct algebraic substitution of 30 regular solutions, plus a separate variational calculation using a polynomial basis with Gaussian quadrature. Energy splitting, radial coupling and the conditional determinant example checked. | [Program](checks/common_geometry_09.py) · [Results](checks/common_geometry_09.txt) |
| Aethic reconstruction and spin sources | 200 pure-state tables, an inconsistent sign cycle, a cancellation derivative and a stationary compact spin profile integrated in three dimensions. | [Program](checks/node_records_09.py) · [Results](checks/node_records_09.txt) |
| Two markers and photon polarization | 181 tag settings, 2353 axial transformations, 200 random polarization checks, octant phases and a parallel transport around the projective geodesic. | [Program](checks/node_records_09.py) · [Results](checks/node_records_09.txt) |
| Collective compatibility | 56 small clouds, an obstructed four-cycle, the exact three-state optimum tested against 30,200 phases and 30,200 analyzers, and positive calibrations of two types. Global statements rely on the derivations. The numerical searches check consequences. | [Program](checks/collective_09.py) · [Results](checks/collective_09.txt) |
| Interactive controls | Node.js exercises formula outputs, buttons, labels, anchors, 201 settings on each of the fiber and triangle controls, and 72,561 helicity and relative-angle combinations. | [Program](checks/controls_09.py) · [Results](checks/controls_09.txt) |

From the extracted folder containing this file, use Python 3 with NumPy, SciPy, SymPy and lxml, plus Node.js for controls. Use assertions. Last digits can vary with numerical libraries.

```sh
python checks/common_geometry_09.py
python checks/node_records_09.py
python checks/collective_09.py
python checks/controls_09.py
```

The HTML pages use native MathML. Rebuild the edited chapters using Pandoc on the path. Run these in order.

```sh
python publishing/make_p1.py
python publishing/read_09.py
```

The optional flag --snapshots on the control test exports initial SVG diagrams in the working directory. For this edition the three diagrams were rendered and inspected separately. The full page was checked structurally and its scripts were exercised in a simulated document. Full graphical browser rendering was unavailable.

## Model boundaries

* The quote is a research hypothesis. The distance and three-reference calculations use the round spatial model. A calibrated reference at an event is additional matter data.
* The Aethic article references are to the supplied drafts. The archive references those manuscripts in [the record chapter](Aethic-Spin.html) without copying the separate paper collection. The record interpretation does not derive K1–K3. The inverse tests concern calibrated pure qubit data. The full reconstruction problems in the original manuscripts remain open.
* The comparison state, the positive section energy, the proposed response of a rotating frame, and the collective phase and reference costs are hypotheses. Conditional identities within them are not evidence that nature chooses those models.
* The optical stress check compares local classical plane waves of like intensity. The change of sign around the closed projective spatial geodesic is a transport calculation. It is not an observation of a gravitational effect from a measured photon.
* The continuation preserves the earlier editions and their qualified calculation records. The tests here do not re-audit the older external research rounds.

