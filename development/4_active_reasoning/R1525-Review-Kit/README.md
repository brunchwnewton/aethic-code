# R1525 review kit

Open `R1525-Response-for-Claude.md`. It contains the mathematical review, the response to the revised R1578 note 21, and three appendices. `R1525-Reference-Selection.png` illustrates §§5–6. The paths below are relative to this directory.

## Reproduce the mathematics

Use Python 3 with NumPy, SciPy and SymPy. Matplotlib is needed only to regenerate the chart. The local versions used were Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, Matplotlib 3.10.8. The checks use assertions. Leave Python optimization disabled.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -I -B record_law.py --plot
python -I -B parity_response.py
python -I -B cov/square_response.py
python -I -B phot/check_photon.py
python -I -B archive-reruns/r520_round1524.py
python -I -B archive-reruns/r520_round1525.py
```

The first four files are independent checks. See the matching logs. The last two scripts are unchanged copies from the uploaded series and their local outputs are in `archive-reruns`. Printed rounding can depend on platform. The original scripts' interpretation of an identity can be stronger than the identity they test. Read the report alongside the logs. The package checksum file covers review-kit contents only. The archive verification log refers to files in the source collection.

## Optional manuscript revisions

The `optional` folder contains four complete revised TeX files and compiled reading PDFs plus a unified diff against the supplied R1525 originals. Use either the files or the patch. In a separate copy of the original active_space_papers source tree, replace those four TeX files, or run the following from that tree with the actual path to the patch.

```sh
patch --dry-run -p1 < /path/to/optional/R1525_optional.patch
patch -p1 < /path/to/optional/R1525_optional.patch
```

Use the original project's build procedure to regenerate the collection and cross-references. Bibliography and figures still belong to the original tree. For a new release regenerate manifests and update the release notes. The source ZIP, deployment and other seven manuscripts have not been changed. These edits are proposals for review, without a new release number. They do not insert all the new research. The network conclusion and its seven questions have also been tightened to leave space for a different TeX installation. See `build-audit.txt` for the tested page counts and scope.

The historical coding materials were not part of this work. No fresh coding or website publication was performed.
