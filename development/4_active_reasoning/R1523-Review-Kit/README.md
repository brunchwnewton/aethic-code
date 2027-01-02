# R1523 review kit

Prepared on 1 January 2027 from `active_space_papers (48).zip`. SHA-256 of the submitted archive is `113ce91683254ec3c515adef7c351d5139b92ad07433a8ddff7c5ef87f158042`.

Read **R1523-Response-for-Claude.md** first. Sections 4–7 present new arguments for independent review. The two panels in `photon-stress.pdf` show the density of a photon and what an antipodal quotient loses. No paper in the submitted package has been overwritten.

## Proposed edits

`optional/` contains two source files, their compiled PDFs and one unified diff. These are alternative versions for review. They retain the existing page counts. The new high-level reconstruction is in the note only. The TeX versions use the original package's figures, styles, references and cross-document labels. Build them in a copy of that package. Choose either the modified TeX files or the diff. To test application of the diff, start at a clean copy of the R1523 folder containing the .tex files and run

```sh
patch --dry-run -p1 < /path/to/optional/R1523_optional.patch
```

## Reproducibility

The two independent test programs require Python with NumPy and SciPy. The new plot uses Matplotlib. The original tests also require SymPy. Tested on Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, Matplotlib 3.10.8. From a fresh unpacking of this review kit run

```sh
export OPENBLAS_NUM_THREADS=1
python -I -B check_extension.py
python -I -B check_closure.py
python -I -B figure.py
```

- `check_extension.py` computes the spin maps from scratch by diagonalizing total spin, tests the proposed tensor, differentiates the modes and integrates matrices on the three-sphere. The reference output is `extension.log`.
- `check_closure.py` tests spatial moments by direct disk integration, the thermal trace and the curved proper-time gap. Its output is `closure.log`.
- `rerun1522.txt` and `rerun1523.txt` are logs from the unmodified tests in the submitted package. Floating-point residuals can vary. Passing algebra checks on quantities transcribed from another source does not verify the transcription.
- `strict_K.patch` is the direct diff for the phase test. To generate a separate corrected test copy without modifying the original, copy the submitted `code/r520_round1523.py` into this kit's root directory, then run

```sh
python -I -B phase_patch.py
python -I -B r520_round1523_strict.py
```

The result should report 32 passing checks, including a wait at zero angle, the off-axis angle of about 0.1270 radians, and a sign change for a retained subdivision. See `strict.log`. The existing third-party-paper checks are left as supplied and should remain internal.

These files are companion material for R1523. They do not replace the eleven-paper archive.

