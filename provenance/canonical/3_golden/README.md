# Chunk 3: the Golden prompts, July 31 to November 27, 2026

Part of Ajax Benander's chat-provenance deposit. Start with reading.md.

| File | What it is |
| --- | --- |
| reading.md | the reading: the structure he brought into the prompts, dated by his earlier writing, with the four figures |
| prompts_deposit.md | his log of 268 prompts, numbered E1 to E268, with the left-out text marked by its SHA-256 |
| prov/chats.md | the chat log: the conversations with Claude's replies, each logged prompt headed with its entry |
| prov/prompts.md, prov/chats.jsonl | the same as prompts only, and as one JSON record per message |
| prov/log_crosswalk.csv | for every entry: where it was sent, the match, whether it is kept |
| prov/manifest.json | sources, settings, counts, and every left-out run with its SHA-256 |
| figures/graph.* | Figure 1: the 20 structures and their faces |
| figures/lanes.* | Figure 2: each structure in time |
| figures/glossary.* | Figure 3: his glossary of December 2021 to June 2022 |
| figures/glossary_total.* | Figure 4: the glossary in the structures of the prompts |
| data/ | graph.json (Figures 1, 2), entry_dates.json, glossary_history.csv, glossary/*.json (the glossary's 32 versions), videos_2023.json (the transcripts of the four 2023 videos cited) |
| scripts/ | the code that draws the figures and checks the quotations |

The SVG files are the master copies of the figures; PDF for print, PNG for preview.

## Rebuild (from this folder; needs Python 3, graphviz, rsvg-convert, matplotlib, openpyxl)

```
python3 scripts/extract_glossary.py sources/glossary_edits data/glossary   # only with the glossary's .xlsx versions
python3 scripts/extract_videos.py      # only in his folder: copies the cited transcripts from ../../records/youtube/
python3 scripts/build_graph_json.py
python3 scripts/render_graph.py
python3 scripts/render_lanes.py
python3 scripts/render_glossary.py
python3 scripts/verify_quotes.py      # every quotation in reading.md against the log, the replies, the glossary, the scrapbin, the videos
```

graph_data.py holds the structures as read from the log; sources_data.py his dated writing before it; glossary_map.py how each glossary entry joins a structure.
