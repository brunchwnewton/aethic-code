# Golden Reasoning and nine companions

Working revision for Ajax Benander, 26 December 2026

Start with the three pages of reading notes. The first two use the PDF counter in the collected companion volume. Printed numbers restart for each paper. The third page refers to the master. Page 2 of the master has clickable routes through its five parts.

## Files

Each paper in the table has a PDF with the same stem beside its LaTeX source.

| Paper | Editable source | Pages |
| --- | --- | ---: |
| Miracleism | `papers/miracleism.tex` | 19 |
| Is Civilization Anti-Nature? | `papers/civ.tex` | 16 |
| The Real Human Exceptionalism | `papers/exceptional_gold.tex` | 8 |
| Conditioning a Record on Its Own Future | `papers/accord_gold.tex` | 14 |
| Does Capacity Predict Failure? | `papers/gold_risk.tex` | 10 |
| Technoanatomy | `papers/techno.tex` | 65 |
| Survivorship Conditioning for Hazard Rates | `papers/surviv.tex` | 47 |
| Exponential Killing of Integrated Brownian Motion | `papers/softwall_gold.tex` | 10 |
| The Route World | `papers/route_world.tex` | 67 |
| Golden Reasoning | `papers/golden_reasoning.tex` | 562 |

## Review

Open [the local comparison](review/Compare.html) after extracting the archive. It shows earlier and revised passages side by side, including edits to mathematical claims. The headings identify nearby sections. Each paper also has a unified source diff in `review/diffs/`. The compared baseline removes whole comment lines and trailing whitespace from the submitted source, strips blank space around the file and adds one final newline. Earlier revision comments are still in the original submissions. Applying each diff to its normalized baseline reproduced the revised file exactly.

The trip from a clearing to the street in *Miracleism*, the schoolgirl reading the minutes in *Is Civilization Anti-Nature?*, and the person trying to stop a plane in *The Real Human Exceptionalism* are good places to check the proposed voice. The distinction between a lost guarantee and inevitable extinction is the most consequential interpretive choice. See the master on page 44 and *The Route World* on pages 8–10.

## Rebuild

Use a fresh working directory for each paper. Copy the desired `.tex` file there. For `surviv.tex`, also copy `fig_ansatz.pdf` from `papers/` beside it. That vector figure was recovered from page 42 of the supplied survivorship PDF because the separate graphic was missing from the source archive. Other papers need no separate figure files.

Run pdfLaTeX three times on the chosen source with a current full TeX distribution. For example, in a fresh directory containing the master, run the following command three times.

~~~sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error golden_reasoning.tex
~~~

The default build has self-contained references. Several sources write bibliography files from embedded data at compile time, replacing same-named files. Change the embedded records if you revise a reference. The six technical companions and the master retain an optional Biber path if the macro `\UseBiber` is defined before the preamble and the packages are installed. The checked PDFs used the default pdfLaTeX path. The master's printable bibliography includes references recovered from its own embedded database.

## Scope of the checks

All ten manuscripts compiled with no unresolved references or citations. This checks internal links between labels and text. It does not establish the truth of a claim, the accuracy of every bibliography entry or the soundness of every proof.

Run `python3 review/check_tournament.py` to reproduce Joe’s example. The script sums over bracket splits and match outcomes and uses floating-point probabilities. The output is in `review/tournament-results.txt`. The research simulation programs referenced in the papers were absent from the supplied materials. Their results were not rerun. The soft-wall proof remains a candidate for specialist review.
