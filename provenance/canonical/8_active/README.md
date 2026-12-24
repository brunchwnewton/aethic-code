# Chunk 8: the active reasoning prompts, to December 21, 2026

Part of Ajax Benander's chat-provenance deposit: his own log of 999 prompts on active reasoning, September 1 to December 21, 2026, the exchanges with Claude behind the 671 of them that his Claude export holds, and what his journals of 1,172 entries, May 5, 2025 to November 17, 2026, date before and beside them. Start with reading.md.

| File | What it is |
| --- | --- |
| reading.md | the reading: a framework taken to language models before its axioms were settled, what stood before, and who put each term down first |
| prompts_deposit.md | Ajax's log, each entry under his own heading, with a line saying where it was sent |
| figures/first_use.* | Figure 1: the entries and prompts of each week, and the first use of 28 terms |
| data/first_use.csv | where each term stands first, read by hand from the search and from dated papers and videos |
| data/first_use_search.csv | the search behind it: each term's first place in each kind of source, with the pattern used |
| data/antecedents.csv | statements of the papers beside Ajax's earlier words, with date and source |
| data/journal_entries.csv, data/journal_clock.csv | Ajax's journals' entries with their times; the test of those times against the platform's |
| data/suppositions.csv | how often his own paragraphs of May 2025 to May 2026 use a word of supposing, by quarter |
| data/entries.csv, data/entries_by_week.csv | each entry of the log: date, where it was sent; and the count by week |
| prov/chats.md, prov/prompts.md, prov/chats.jsonl | the kept exchanges, each logged prompt headed with its entry; prompts only; one JSON record per message |
| prov/log_crosswalk.csv | each entry of the log: where it was found and how |
| prov/manifest.json | sources, settings, counts, and every left-out run with its SHA-256 |
| scripts/ | the code that reads the journals, finds the first uses, counts the entries and draws the figure |

E1 to E999 in prov/ count the log's entries in order. His own numbers, in the headings of prompts_deposit.md, skip nine and repeat seven, so the two differ from Entry 229 on.

Text pasted into a prompt or attached to it is named by its size and SHA-256 and not shown. In the Markdown files, the places where a website built with Jekyll would read the text as template code are set in raw blocks, so the site shows them as written. prov/manifest.json records this under after_build, and prov/chats.jsonl has the text unchanged.

## Rebuild (from this folder; needs Python 3, and matplotlib for the figure)

```
python3 scripts/entries_by_week.py                       # data/entries*.csv from prov/log_crosswalk.csv
python3 scripts/journal.py JOURNAL1.docx JOURNAL2.docx JOURNAL3.docx JOURNAL4.docx   # data/journal_entries.csv; add --export EXPORT.zip for data/journal_clock.csv
python3 scripts/first_use.py --export EXPORT.zip --log LOG.md --journal JOURNAL1.docx JOURNAL2.docx JOURNAL3.docx JOURNAL4.docx   # data/first_use_search.csv
python3 scripts/suppositions.py JOURNAL1.docx JOURNAL2.docx   # data/suppositions.csv
python3 scripts/render_first_use.py                      # Figure 1
```

EXPORT.zip and LOG.md are private. All four journal files are on the site, in development/journals/, since December 22, 2026, and their SHA-256 values are at the end of reading.md. On December 23, 2026 Ajax added an entry of December 9, 2026 at the end of the fourth, so the file there now has 33 entries, and a run of the scripts on it will not give the counts of this folder. The version read here is in the repository's history, at commits 809bdbd to c653188.
