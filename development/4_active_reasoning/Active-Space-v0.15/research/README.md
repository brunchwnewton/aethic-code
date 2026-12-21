# Original rotation-curve experiments

Run from this directory in an extracted copy. The Python research files, original tables, logs and figures are preserved. The README, dependency list and verify_saved.py were added on recovery. Running the experiments overwrites result files in the working copy.

## Quick verification

    python -m pip install -r requirements.txt
    python verify_saved.py

This independently joins the saved forecasts to rotation.csv by galaxy and radius. The first two thirds of each eligible curve are training data. The last third holds 1,079 measurements across 132 galaxies. The complete sample has 3,391 measurements in 175 galaxies.

## Refit

    python soft.py

This repeats the mass-label optimization from the saved inner fits in roots.csv and the cached quadrature in grid.npz. The recovery run regenerated soft.csv and soft_predictions.csv byte for byte. The unconstrained repeat, soft fourth-power relation and trial Hubble normalization yield 13.989532, 12.547449 and 12.470352 km/s. Several slopes performed similarly. These are exploratory tests on withheld radii in known galaxies. They do not demonstrate a preferred exponent or a cosmological measurement.

## Full pipeline

In a fresh copy run the following in order. The first step rebuilds the supplied grid and can be skipped. The entire pipeline was not rerun during recovery.

    python kernels.py
    python curves.py
    python sky.py
    python roots.py
    python profile.py
    python diagnostics.py
    python active.py
    python soft.py
    python figures.py
    python spiral.py
    python verify_saved.py

The header of kernels.py mentions an old working directory. Keep all scripts together here. curves.py reads the SPARC inputs and fits the catalogue, hybrid and halo controls. roots.py fits the single and paired exponential disks, and creates the calibration table. profile.py includes the Milky Way and light-profile checks. diagnostics.py tests hard constraints. active.py tests the lift-overlap idea. soft.py adds a scatter penalty to the asymptotic speed. sky.py is the separate diagonal-only distance test. geometry.py and closed.py can be run independently for the exact field checks.

## Data

SPARC by Lelli, McGaugh and Schombert (2016), https://doi.org/10.5281/zenodo.16284118 via https://huggingface.co/datasets/scidata-hub/sparc-rotation-curves and https://huggingface.co/datasets/scidata-hub/sparc-galaxies . rotation.csv holds the radial observations. catalog.csv supplies photometric properties and flat speeds. Units are kpc, km/s and billions of solar masses. milky.csv holds the archive's 38 Eilers et al. bins (https://arxiv.org/abs/1810.09466). supernova.csv contains selected Pantheon+ data columns (https://github.com/PantheonPlusSH0ES/DataRelease). See the galaxy notes §§53–56 for the model definitions and limitations.
