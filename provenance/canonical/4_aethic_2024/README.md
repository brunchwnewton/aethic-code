# Chunk 4: Aethic Reasoning in 2024

Part of Ajax Benander's provenance deposit. Start with reading.md.

| File | What it is |
| --- | --- |
| reading.md | the reading: the paper's first versions and the Aethus videos, the 2024 formalism beside the current one |
| figures/timeline.* | Figure 1: the Aethus videos and the paper's 544 PhilArchive versions in time |
| data/paper_versions.csv | v1, v7, v8, v9: upload and PDF dates, pages, words, SHA-256, counts of key terms |
| data/paper_headings.csv | every numbered heading of the four versions, with its page |
| data/philarchive_versions.csv | all 544 versions on PhilArchive with their upload times (GMT) |
| data/videos.csv, data/term_counts.csv | the 24 Aethus videos, October 20, 2023 to April 27, 2025, and counts of key terms in each |
| data/transcripts.json | their transcripts, from the record on his site |
| data/paper_definitions.json | the current paper's Section 3 definitions that the reading compares |
| scripts/ | the code that builds the data, draws the figure and checks the quotations |

The SVG is the master copy of the figure; PDF for print, PNG for preview.

## Rebuild (from this folder; needs Python 3 and matplotlib)

```
python3 scripts/build_data.py        # reads ../../records/youtube/, input/ and sources/philarchive/ (in his folder only)
python3 scripts/render_timeline.py
python3 scripts/verify_quotes.py     # every quotation in reading.md against the transcripts, the versions, the paper
```

The versions' text in sources/philarchive/text/ was made with `pdftotext -enc UTF-8 vN.pdf text/vN.txt` (poppler).
