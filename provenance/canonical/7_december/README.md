# Chunk 7: the ledger along the conversations, November 28 to December 21, 2026

Part of Ajax Benander's chat-provenance deposit. It carries chunk 1 on: the ledger's entries R1095 to R1432. Start with reading.md.

| File | What it is |
| --- | --- |
| reading.md | the reading: where each of the 338 entries was written, how it was found, and what the chunk dates |
| figures/timeline.* | Figure 1: the entries placed where they were written, by date |
| data/placements.csv | each placed entry: when, in which conversation, with what confidence |
| data/by_month.csv, data/conversations.csv, data/evidence.csv | the reading's tables |
| prov/chats.md, prov/prompts.md, prov/chats.jsonl | the kept exchanges, each stretch headed by its entry; prompts only; one JSON record per message |
| prov/crosswalk.csv | each entry: where it was written, its directing prompt, how it was found, with what confidence |
| prov/manifest.json | sources, settings, counts, and every left-out run with its SHA-256 |
| scripts/ | the code that builds the tables and draws the figure |

prov/chats.md is 1.5 MB, so an AI that reads web pages can take in the whole of it. Chunk 1's is 8 MB, and such readers stop about halfway.

In prov/chats.md and prov/prompts.md, the one place where a website built with Jekyll would read the text as template code is set in a raw block, so the site shows it as written. prov/manifest.json records this under after_build, and prov/chats.jsonl has the text unchanged.

## Rebuild (from this folder; needs Python 3 and matplotlib)

```
python3 scripts/build_data.py        # data/*.csv from prov/crosswalk.csv
python3 scripts/render_timeline.py   # Figure 1
```
