# R1524 review kit

Prepared on 1 January 2027 for the author and Claude. Start with `R1524-Response-for-Claude.md`. The two appendices are included in that file. Sections 3–6 and the appendices contain proposed derivations and limitations. The event figure is supplied as `two-references.pdf` and `two-references.png`. No original manuscript or site was changed.

## Optional edits

The folder `optional/` includes revised working copies of I, II and the network paper, their compiled PDFs and a unified diff against R1524. The edits keep the original page counts. They focus on the argument already in the uploaded papers. The new results in the review are left for independent assessment.

To try the edits use a copy of the R1524 source folder and copy the three .tex files there or apply the diff, choosing one method. A dry run from that folder is

```sh
patch --dry-run -p1 < /path/to/optional/R1524_optional.patch
```

Use the existing series build procedure with that folder's figures and dependencies.

## Checks

From a fresh extraction, with Python 3 and NumPy, SymPy and Matplotlib installed, run

```sh
export OPENBLAS_NUM_THREADS=1
python -I -B check_even.py
python -I -B check_channels.py
python -I -B check_clock.py
python -I -B check_scope.py
python -I -B integrated_density.py
python -I -B fig.py
```

Outputs for the first five programs are in the corresponding text files. The first program uses complex Gram matrices, event moments and the Dirac commutant. The second checks mixed-axis photon packets, currents and likelihood. The third covers the determinant, the clock and the reference metric. The fourth restricts tomography to realizable probes and tests normalization and positivity. The fifth checks exact integrated coefficients. The final program regenerates both figure formats.

The two logs `log1523.txt` and `log1524.txt` are the outputs of running the respective round scripts in the R1524 package. All passed here. Floating-point residuals in the last digits may vary. These are finite checks and do not replace the proofs. The paper archive contains the original scripts.

The historical scoring exercise is separate. Nothing in the kit represents a blind score of the 2024 material.

