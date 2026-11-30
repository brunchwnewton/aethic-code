# Chunk 5: the verbatim footnotes of the three long papers

Part of Ajax Benander's chat-provenance deposit. Start with reading.md.

| File | What it is |
| --- | --- |
| reading.md | the reading: where each passage the long papers quote from his messages was sent, and how its date line compares |
| figures/timeline.* | Figure 1: each passage at the time it was sent, by paper |
| data/quotes.csv | each of the 188 passages, F001 to F188: its paper, line and section, its printed date line, its length, its opening words and the SHA-256 of its text |
| data/dates.csv | each passage's date line against the time it was sent |
| prov/chats.md | the chat log: each exchange that carries a passage, headed with it, and the exchange whose reply it answers |
| prov/prompts.md, prov/chats.jsonl | the same as prompts only, and as one JSON record per message |
| prov/log_crosswalk.csv | each passage: where it was found, the match, whether it is kept, and the other messages that hold it |
| prov/manifest.json | sources, settings, counts, and every left-out run with its SHA-256 |
| scripts/ | the code that lists the passages, checks the date lines and draws the figure |

The SVG is the master copy of the figure; PDF for print, PNG for preview.

In prov/ each passage is a log entry, E1 to E188, headed with its number in data/quotes.csv (F001 to F188), its kind, its paper, its line and its date line.

In prov/chats.md and prov/prompts.md, the 3 places where a website built with Jekyll would read the text as template code (two opening braces, or an opening brace and a percent sign) are set in raw blocks, so the site shows them as written. prov/manifest.json records this under after_build, and prov/chats.jsonl has the text unchanged.

## Rebuild (from this folder; needs Python 3 and matplotlib)

```
python3 scripts/inventory.py         # only in his folder: input/footnote_log.md and data/quotes.csv from the papers in input/
python3 scripts/date_check.py        # data/dates.csv from data/quotes.csv and prov/
python3 scripts/render_timeline.py   # Figure 1
```

The chat log in prov/ is rebuilt from the top folder with the chunk 5 command in its README.
