# Golden Reasoning · Review copy after R1518

These are proposals for Ajax Benander. The starting point is the ten LaTeX files attached with Claude’s note. The review applies only to those papers.

Read [the editorial note](Golden-Review.pdf) for the proposed shorter close, the distinction between a live route and a secured future, and the three source checks. Its page numbers refer to each paper’s printed pages. [The collected companions](Revised-Companions.pdf) have clickable contents. The long paper is [here](papers/golden_reasoning.pdf). The closing page is unchanged, including its comments.

## Compare the edits

Open [the comparison](review/Compare.html) in a browser after extracting the archive. Each row holds an earlier and a proposed passage. Full source diffs in the same folder include the earlier comments. Each diff was applied to the corresponding R1518 source in a scratch directory and reproduced the new file exactly. The archive uses the papers’ ordinary filenames, with download suffixes removed.

Four sources carry proposals.

- The Real Human Exceptionalism has a revised comparison on p. 6 and source pinpoints. The author’s political judgment is unchanged.
- The Route World distinguishes the chance of reaching a secured state from already possessing that security. See pp. 7–10, 41, 56 and 59.
- Technoanatomy specifies the assumption at zero surviving weight and places the repair before the last chance has closed. See pp. 35 and 51.
- Golden Reasoning carries the distinction into the glossary, Golden Imperative, fixed points, hazard model, mixture bound and later uses. See pp. 31, 44–46, 86, 92 and 95.

Six sources are byte-for-byte copies of the new attachments. They are Miracleism, Is Civilization Anti-Nature?, Conditioning a Record on Its Own Future, Does Capacity Predict Failure?, Survivorship Conditioning for Hazard Rates Driven at the Log-Derivative Level, and Exponential Killing of Integrated Brownian Motion. The four revised files preserve all existing full-line source comments in order and add the previous text at each change. These edits do not claim a new project revision number.

## Rebuild and checks

Each PDF is beside its source in the papers folder. Run pdfLaTeX three times on an individual source in a fresh directory. For surviv.tex also copy fig_ansatz.pdf alongside it. The vector figure is the one previously recovered from the supplied survivorship PDF. The sources may regenerate their own bibliography files. Work in a clean directory to avoid overwriting a separately maintained database.

The ten PDFs were built using the embedded bibliography path, with shell escape disabled. All ten compiled with no unresolved citations, references or overfull boxes. The checks verify internal links, the presence of original comments, and the formal examples. They do not independently establish every scientific or historical claim.

Run the included check_departure.py with Python 3 to repeat the finite examples. Its companion text file captures the output. The two infinite products telescope algebraically. The script checks their finite formulas through 500 terms. The finite check makes no empirical claim about Earth.
