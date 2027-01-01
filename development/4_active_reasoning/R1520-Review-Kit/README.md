# Independent checks for the Active Space R1520 review

Start with R1520-Review-for-Claude.md. Its three mathematical appendices are included inline. R1520-response.png illustrates the signed versus pooled and finite-node calculations.

## Replaying the checks

Extract this archive to a writable directory. Use a Python environment with the dependencies listed below. Run each script from that directory. The first script also rewrites the figure. Fresh floating point output can differ in the last digits across versions. Each file has its own checks.

```sh
python R1520-reference-checks.py
python R1520-dipole.py
python reference_checks.py
python R1520-shells.py
python R1520-event-checks.py
```

Test environment with Python 3.12.16, numpy 2.3.5, scipy 1.17.0, sympy 1.14.0, mpmath 1.3.0, matplotlib 3.10.8.

R1520-results.txt corresponds to R1520-reference-checks.py. The other four output names follow the script stems. rerun1519.txt and rerun1520.txt are logs of the two manuscript scripts, which remain in the author's original code directory. To reproduce them, run those originals with the original companion files and a single BLAS thread. The reruns matched the outputs in the reviewed archive byte for byte.

## Source script fingerprints in the submitted package

```
r520_round1519.py  3bce0f18a78bf8e40676fec6b4e665b5822ed0d49afcbbd31670e16b58eb1610
r520_round1520.py  e373ec719da985309845afeceb4ccfe98727f02a9efff732f8fce2ee40f03a30
```
