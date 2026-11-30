# Chunk 2: the howlong thread, March 13-26, 2026

Part of Ajax Benander's chat-provenance deposit. Start with reading.md.

| File | What it is |
| --- | --- |
| reading.md | the reading: the structure the prompts fixed, the equations the replies put on it, the six sharpenings |
| figures/structure.* | Figure 1: the howlong paper's structure as the prompts fixed it |
| figures/timeline.* | Figure 2: the thread by exchange, where each edge was fixed and where its equation came |
| data/structure.json | Figure 1's boxes and arrows |
| data/edges.json, data/edge_times.csv | the fifteen edges of the reading's table; when each was fixed and when its equation came |
| data/exchanges.csv | every exchange: its prompt's time, the words of prompt and replies, kept or left out |
| prov/chats.md, prov/prompts.md, prov/chats.jsonl | the conversation, with Claude's replies; prompts only; one JSON record per message |
| prov/manifest.json | sources, settings, counts, and every left-out run with its SHA-256 |
| scripts/ | the code that builds the data, draws the figures and checks the quotations |

The SVG files are the master copies of the figures; PDF for print, PNG for preview. figures/howlong_structure.png, the first drawing of Figure 1, is replaced by figures/structure.png and can be deleted.

The chat log was rebuilt with chat_provenance.py 3.3 on November 30, 2026. Two replies of March 15 (Ex. 106 and 110), which the 3.1 build had filled with Claude's hidden reasoning from the export's flattened text field, now show no text, as the export holds no visible reply text for them; nothing in the reading rested on them, and data/exchanges.csv counts their reply words without it.

## Rebuild (from this folder; needs Python 3 and matplotlib)

```
python3 scripts/build_data.py         # data/exchanges.csv and data/edge_times.csv from prov/chats.jsonl and data/edges.json
python3 scripts/render_structure.py   # Figure 1
python3 scripts/render_timeline.py    # Figure 2
python3 scripts/verify_quotes.py      # every quotation against the chat log, howlong.tex and the long paper (in input/, his folder only)
```
