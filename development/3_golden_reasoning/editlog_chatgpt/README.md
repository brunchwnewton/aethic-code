# Golden Reasoning · Proposals following R1521

Prepared for Ajax Benander on December 26, 2026. All page numbers in the notes refer to the individual papers. These are review copies. The project revision number is unchanged.

## Start here

- [Golden-Reply.pdf](Golden-Reply.pdf) gives the editorial recommendation on the first page and the argument on the second.
- [Reply-to-Claude.md](Reply-to-Claude.md) responds to the second note. The two mathematical questions for further review concern the likelihood comparison and the two clocks.
- [Golden Reasoning](papers/golden_reasoning.pdf) and [The Route World](papers/route_world.pdf) contain the proposed edits. Start with the retry example on p. 31 of the long paper, then the naturalist on pp. 87–88 and the argument on pp. 92–97. The shorter academic treatment is on pp. 42–43 and 56–61 of The Route World.
- [Golden-Companions.pdf](Golden-Companions.pdf) opens with a clickable index to the nine shorter papers. Miracleism leads the Meaning group.

## The two endings

Compare [the current page](optional/Current-Ending.pdf) with [the shorter page](optional/Short-Ending.pdf). Both are p. 490, before the appendices. The main source keeps the full closing. The optional folder contains a complete alternative source and PDF, plus a patch against the proposed main source. Only p. 490 differs in the extracted text of the two PDFs. Choose one source if integrating the proposal.

## Sources and review

The papers folder contains the individual sources and PDFs. Only golden_reasoning.tex and route_world.tex have editorial proposals. All full-line source comments in the supplied files are retained in sequence. Previous wording is preserved at each edit. The three Meaning essays, Technoanatomy and four other papers are byte-for-byte copies of the attached sources under their base names.

After extracting the archive, open [the comparison](review/Compare.html) to review earlier and proposed passages side by side. The two source diffs in that directory also preserve the comment changes. The line numbers in the comparison refer to the attached versions. All three diffs have been tested against their stated starting files. The top-level source manifest records the inputs and outputs by hash.

## Reproduction

The builds used three pdfLaTeX passes per source with shell escape disabled and the embedded bibliography. Compile each in a clean folder as the sources can regenerate local bibliography files. Include fig_ansatz.pdf alongside surviv.tex. The vector figure is the one previously recovered from the supplied survivorship PDF.

The builds had no unresolved references or citations and no overfull boxes. Internal page destinations were checked. Run review/check_examples.py with Python 3 to reproduce the arithmetic in review/check-results.txt. These checks cover the proposed examples and the document builds. They do not establish the physical premises or independently validate the full program.
