Latest shell question: start with Shell-and-the-Outside.md. Run python Shell-Checks.py with SymPy 1.14 for the 13 additional symbolic identities.

Research supplements to Active Space R1514
30 December 2026

Start with Gravity-Before-the-Mean.md, especially section 5 on the
rotating shell. Active-Space-R1514.md reviews the supplied edit
and the second classical limit. For particle physics, read
Ortho-Charge-and-Handedness.md and then Anomalies-and-Three-Records.md.

This is a supplement. The original 11 manuscripts are unchanged.

Run from the extracted directory with
    OPENBLAS_NUM_THREADS=1 python R1514-Checks.py

Tested with Python 3.12, NumPy 2.3.5, SciPy 1.17.0 and mpmath 1.3.0.
No input data or network needed. The script prints 174 comparison
groups, supplementary diagnostics and a seeded simulation. Expect
small platform differences in floating-point output. The simulation
is illustrative. The integrability thresholds are analytic.

R1514-Checks-output.txt is the captured output.
R1514-submitted-replay.txt is the output from running the submitted
code/r520_round1514.py in the source archive. It reproduced the
submitted output. Its 19 checks are counted separately.

