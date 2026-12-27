# Golden Reasoning · December 27, 2026

Review copies for Ajax Benander, based on the four manuscripts supplied with note 4. The notes discuss the later R1527 report. The two site archives from that report were not supplied. Keep any subsequent site edits and compare passages before merging.

## Reading guide

- [Joe and Strong Accordance](Joe-and-Strong-Accordance.pdf) is a two-page explanation with charts. The [interactive tournament](Joes-Tournament.html) runs locally in a browser. Pick a fact, choose how to vary the odds, and try the limit button.
- [The horizon record](Horizon-Provenance.md) distinguishes the author’s recollection, the matching television dialogue and the dated writings.
- [The reply](Reply-to-Claude-4.md) addresses the two rounds of mathematical questions. It has not been sent.
- [Compare the four manuscripts](review/Compare.html) after extracting the archive. Each disclosure shows the earlier and proposed passages with line numbers from the supplied file. The four source diffs in review/ also preserve comments. They were tested against these exact inputs. Source-manifest.tsv records the file hashes.

## Papers

- [Golden Reasoning](papers/golden_reasoning.pdf) · 572 pages. The provenance is on pp. 56 and 134, the clocks and the rival on pp. 66, 89, 95 and 100, and the tournament on pp. 354–357. See p. 521 for its link to successive questions. The existing closing section is intact.
- [The Route World](papers/route_world.pdf) · 71 pages. Read pp. 1–2 and 10, then pp. 59, 63 and 67.
- [Survivorship Conditioning](papers/surviv.pdf) · 48 pages. See pp. 5–6.
- [Nexic Reasoning](papers/3_Nexic_Reasoning.tex) · Complete source with localized edits on the prior and Strong Accordance. [Reading copy](papers/Nexic-Excerpt.pdf) · Two pages from the argument with local numbering and a spelled-out cross-reference. The full manuscript depends on the project's refs.bib and 16 external images under Images/ and Nexic_Img/. Those assets were absent here.

## Checks

The three standalone manuscripts and the Nexic excerpt each ran through three passes of pdfLaTeX with shell escape disabled, in clean build directories. No unresolved citations or references, duplicate labels or overfull boxes remained. Keep fig_ansatz.pdf next to surviv.tex for its build. The figure came from the previously supplied survivorship PDF. The TeX sources include their original comment histories.

Run python3 checks/runall.py with Python 3.10 or later. No third-party packages are needed. The recorded output is [check-results.txt](checks/check-results.txt). The scripts compare two bracket algorithms, compute the leading weights exactly, and check examples for the clocks, the rival, the horizon and the agreement bound. The numbers illustrate consequences of the specified models. They are not measurements of the biosphere.
