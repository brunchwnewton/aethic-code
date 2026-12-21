# Active Space · Localization edition

Working drafts for Ajax Benander, 21 December 2026. These are proposed revisions for author review. Nothing has been registered, posted or submitted.

Start with **Entry-1001.md** for the terminology, then **active_short.pdf**. The six-page pocket guide has a worked example on each question and a final page of disputes and tests. The three longer papers carry the hypotheses and proofs. The guide is a standalone source. Its numbered references are to this edition.

| Document | Best places to review |
|---|---|
| active_i.pdf | Proposition 24 separates coherent addition from the Born argument in Theorem 26. Theorem 69 and §8.4 distinguish a common report from what matched reports jointly determine. |
| active_ii.pdf | §2.5, Propositions 7 and 8, give a trial action, its conservation identity, balancing condition and obstruction to radius selection. |
| active_iii.pdf | §2.2, Propositions 2 and 3, distinguish preservation of mass from transfer of a scalar and give the comparison-area argument. §3 and Figure 5 separate the internal replay, proposed primary question and resolved-ring diagnostic. |

## Changes in Entry 1001

The frame, the reduction and the reported endpoint are separate. The key passages are Paper I §1.3, Paper II §2.4 and the opening of the several-centre discussion, and Paper III’s introduction. Paper II §2.4 gives a scalar recovery result and a tensor counterexample. Run **python checks/check_localization.py** for finite checks. The galaxy data, scores and figure files carry over from the records edition. They were not refitted for this terminology revision.

## Earlier changes carried forward

**One record can carry the weight of many paths.** The dark port opening leads the guide. The long paper states what remains a physical assumption about the apparatus. Attenuation and differentiability together force addition given the single-input calibrations. The counterexample shows why observing an extinction alone would be insufficient. The conditional weight theorem is unchanged. A downstream isometry test checks an interpretation of equivalence once a candidate law is given. It cannot prove the assumptions used to obtain that law.

**Matching an occurrence is a real requirement.** A scalar inferred from either isolated event and continuous over all lifts must be constant for two distinct references. A calibrated triple away from one geodesic can recover the underlying line if its reports have already been paired. The finite graph test distinguishes shared labels, pooled labels and a proposed precedence relation. It does not build a relativistic causal order or match unrelated observations.

**The source is a trial physical field.** The new action uses one map with several comparison metrics. For the homogeneous solution the anisotropic parts have to balance. With three nonzero contributions this fixes their mutual angles and relative weights. A kinetic action and a Lorentzian base are postulates. No clock, radius, gravitational constant, compensation for signed charged dust or unique physical reference is inferred from the cubic alone. The earlier media remain examples of support under hypotheses.

**The new connection between the papers has limits.** For the aligned disk, integrating a scalar against the metric that loses the phase direction gives exactly the same radial weight as the thin limit of a scalar volume density. Combining the metrics into the isotropic background first gives the surface weight instead. An independent physical law for the emitting or receiving channel would be needed to choose one. The tilted comparison gives a constrained harmonic ratio for a squared area conversion. This is a conditional identity, with no fit of an axis or overlap to SPARC.

**Author decisions before an external test.** The draft gives the finite-core shared-centre rule priority because it fits no target speed. The surface and volume rules remain a matched secondary pair. This changes the proposed hierarchy and comparison family after seeing SPARC. The 10 percent tolerance remains a proposal. Select a catalogue and release, document overlap removal, justify the tolerance and power target, lock the pipeline and missing-data plan and independently date the manifest before examining new speeds. There is no registration or external validation in this package. The resolved-peak diagnostic requires its own design.

## Reproduction

From this directory, run **sh build.sh** with pdfLaTeX and BibTeX from a recent full TeX Live installation. The articles write their own bibliography databases from embedded material. Keep the four canonical filenames together for cross-references. The first pass on a clean directory may show unresolved references. The later passes resolve them. For the guide alone run **pdflatex active_short.tex** twice. Figures needed by the papers are included.

The four unified patches under **changes/** compare the corresponding TeX sources from the records edition to this edition. The patch paths use the canonical names. Source hashes are in **verification.txt**. Original provenance comments in the long sources and their historical computational statements refer to the earlier drafts. Reproducing the new work does not require every historical script.

The selected numerical checks use Python 3 with NumPy, pandas, SciPy and Matplotlib. The environment used here is in **checks/environment.txt**. From the directory containing this README run the following.

~~~sh
export OPENBLAS_NUM_THREADS=1
python checks/rehearsal.py
python checks/score.py
python checks/check_records.py
python checks/draw_contrast.py
python checks/check_short_table.py
python checks/check_weights.py
python checks/check_room_closure.py
~~~

**checks/internal_forecasts.csv** gives 1,079 withheld measurements across 132 galaxies. R is in kpc, y and predictions in km/s, ell fields in kpc. The resid_ columns are forecast minus observation. S and V denote the surface and volume scalar rules using F0. F3V is the volume version with F3. The suffix recon restores each reconstructed mass and cat restores the catalogue mass. R1 and arctan have the same core and fixed population calibration. The historical leave-one-galaxy-out estimates use a different calibration. The sample informed the choices of models, figure examples and scores.

**short-replay/** contains the earlier catalogue extracts, provenance, response grids and fit module. Rehearsal uses the two CSV inputs, the kernel grids and the historical component reconstruction and inner fit. The grids can be rebuilt in a working copy by moving short-replay/tmp aside before running rehearsal. See the historical README there for the catalogue source. The check of the inner gas mass shares reaggregates gas.csv from the earlier replay. No new observational data were acquired.

**checks/score.py** with no arguments uses the internal data and checks the withheld-point roster against rotation.csv. It prints descriptive intervals only. For a new prepared dataset the two arguments are a forecasts CSV and a separately locked roster CSV. Both need name and R, one row per outer point. The forecasts table also needs y and the seven keys in **checks/protocol.json**. The script rejects mismatched point sets, duplicates and nonfinite values. It scores supplied predictions. It does not check source eligibility, replace a fitting pipeline, or register a study. The draft protocol lists the design inputs still missing.

**Scope of verification.** The new results have finite examples, numerical recomputations and mathematical arguments. The older plots and literature statements are carried forward. Some historical scripts mentioned in the original declarations, including the full external audit rounds, are absent. No independent empirical replication or comprehensive historical citation audit is claimed. The paper changes and pocket guide were drafted by ChatGPT at the author's request. The author retains the decision on every proposed claim and protocol change.
