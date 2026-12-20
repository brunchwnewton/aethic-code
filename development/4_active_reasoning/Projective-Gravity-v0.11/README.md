# Projective Gravity v0.11 — One galaxy, many realizations

Start with **One-Galaxy-Many-Realizations.md** for the new Part H. **projective_gravity_cubic_foundations_v0_11.md** is the integrated edition. Use a Markdown reader that supports dollar-delimited LaTeX. Both files are self-contained as text. The figures are separate so the chapters remain readable on their own.

- **one-galaxy-sky.png** shows the synthetic sky of §35.4. Read slots B, C and D at the same positions. All three are generated from one fixed eight-record comparison model.
- **galaxy-controls.png** compares reference displacement, the illustrative environmental selection, the 123-galaxy test and the two analytic Hubble curves.

## Reproduce the calculations

In the verification directory, run the following commands in a Python 3 environment with NumPy, SciPy, SymPy and Matplotlib. No network is needed. Run without the Python optimization flag so that assertions execute.

```sh
python exact.py
python check.py
python sky.py
python controls.py
```

The original run used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and Matplotlib 3.10.8. The saved text outputs allow comparison. The plotting programs create their figures in the working verification folder. The two reference images are at the top of the ZIP. sky.py also writes simulated_sky.csv and imports the assertions from check.py. Plot rendering and the final digits may differ with the platform. Exact.py checks the algebraic reductions explicitly named in its output. The other scripts are numerical diagnostics and examples. Earlier verification directories mentioned in v0.10 are historical references and are not bundled here.

## Tables

**diagnostics.csv** contains computed coordinates of the 123 selected SPARC systems. The upstream sources and selection are in §§33 and 36.4. Logs are base 10, speeds are in km/s, distances in Mpc, stellar lengths in kpc and masses and luminosities in solar units. Gas fraction includes a factor of 1.33. The two empty H I angular entries correspond to missing radii. Minimum openings and velocity splittings are conditional consequences of a fixed parent speed set to the largest reported speed, with the in-plane splitting convention of §33.2. They are not observed line widths. Quality and distance-class codes follow SPARC. This table supports the summary and checks without redistributing the full source catalog.

**reduce.py** is the optional raw-data step. It accepts a local copy of SPARC_Lelli2016c.mrt or the mirror's 18 numeric and identifier fields in the column order documented in the file, without the references column. Supply an optional second argument pointing to the v46.2 draft to verify the eight archived pilot tuples. Run in a separate folder to preserve the shipped diagnostics. The source rows were obtained from the [first](https://huggingface.co/datasets/scidata-hub/sparc-galaxies/viewer) and [second](https://huggingface.co/datasets/scidata-hub/sparc-galaxies/viewer/default/train?p=1) pages of the scidata-hub tabulation of [Lelli, McGaugh and Schombert](https://arxiv.org/abs/1606.09251). Different releases of the original table can differ. The public mirror was checked against the eight archived tuples, not every original row.

**simulated_sky.csv** has no measured entries. Positions x,y are in cell widths. Neighbors counts the other candidates in the cell. K and its powers are stipulated gains. The reference distance and axis come from the stationary solution. The color shift uses the weight-one trial. Vector and quadrupole are conditional harmonic coefficients. They are not assigned Hubble morphological classes.

All chapter and calculation additions are research material for the author's review. The supplied v0.10 source and the earlier archive remain unchanged.
