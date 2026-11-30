# Chunk 1: the ledger along the conversations, July 1 to November 28, 2026

Part of Ajax Benander's chat-provenance deposit. Start with reading.md.

| File | What it is |
| --- | --- |
| reading.md | the reading: where each of the ledger's 1,301 entries was written, and how it was found |
| figures/timeline.* | Figure 1: the entries placed where they were written, by date and conversation |
| data/placements.csv | each placed entry: when, in which conversation, with what confidence |
| data/by_month.csv, data/conversations.csv, data/evidence.csv | the reading's tables |
| prov/chats.md, prov/prompts.md, prov/chats.jsonl | the kept exchanges, each stretch headed by its entry; prompts only; one JSON record per message |
| prov/crosswalk.csv | each entry: where it was written, its directing prompt, how it was found, with what confidence |
| prov/manifest.json | sources, settings, counts, and every left-out run with its SHA-256 |
| scripts/ | the code that builds the tables and draws the figure |

The SVG is the master copy of the figure; PDF for print, PNG for preview.

In prov/chats.md and prov/prompts.md, the 19 places where a website built with Jekyll would read the text as template code (two opening braces, or an opening brace and a percent sign) are set in raw blocks, so the site shows them as written. prov/manifest.json records this under after_build, and prov/chats.jsonl has the text unchanged.

In 172 replies whose export record holds only tool calls, the 3.0 build showed the export's placeholder line for each call ("This block is not supported on your current device yet."); scripts/scrub_fallback.py removed those lines on November 30, 2026, as version 3.3 of the tool does, and prov/manifest.json records it under after_build. No reply of this chunk carried Claude's hidden reasoning.

## Rebuild (from this folder; needs Python 3 and matplotlib)

```
python3 scripts/scrub_crosswalk.py   # once after a 3.0 build: quotes only directing prompts that are in the kept record
python3 scripts/scrub_fallback.py    # once after a 3.0 build: no placeholder lines for tool calls in the replies
python3 scripts/build_data.py        # data/*.csv from prov/crosswalk.csv
python3 scripts/render_timeline.py   # Figure 1
```
