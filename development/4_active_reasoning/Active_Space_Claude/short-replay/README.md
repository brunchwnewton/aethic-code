# R1425 review calculations

Run from the extracted directory with Python and the packages in requirements.txt.

    OPENBLAS_NUM_THREADS=1 python review.py

The tested tables are the recovered SPARC catalogue and radial observations. Their source is Lelli, McGaugh and Schombert (2016), https://doi.org/10.5281/zenodo.16284118 via https://huggingface.co/datasets/scidata-hub/sparc-rotation-curves and https://huggingface.co/datasets/scidata-hub/sparc-galaxies . The adapter supplies them to the original r520_sparc_leaf_fits.py module from the submitted archive. Use review.py for this replay. Running the original module as a standalone program requires separate raw data. The tmp folder contains the response grids rebuilt for this review. Remove the folder before running to compute them afresh.

- projection.csv gives pooled forecasts. j3 preserves ring masses and j0 preserves the density shape with separate component normalizations. False uses the soft reconstruction total and True restores the exact catalogue component totals. F0 and F3 are the historical kernel names.
- replay.csv gives galaxy name, variant, fitted radius in kpc, number of withheld points, sum of squared speed residuals and ratio of recovered to catalogue mass.
- gas.csv gives the ratio of effective to original gas half-mass radius, fraction of effective gas mass inside the original half-mass radius, and fraction retained before renormalization. These are model diagnostics for the F0_j0False fit. The integration uses logarithmically spaced radii and the same mass-normalized exponential and ring families. Both radii are reported in the image coordinate.
- report.txt captures the replay. The first row lists shared-centre RMS forecasts. sc0 and sc1 indicate projective weights, hd the disk-scale core, Re the effective-radius core, emp the empirical relation and _s the additional inner speed scale. The 49.56 value next to 1079 is the pooled error with the population point-source radius imposed on the F0 density readout.

The source manuscripts and the original archive were left unchanged. The audit covers selected claims, not every calculation in the papers.
