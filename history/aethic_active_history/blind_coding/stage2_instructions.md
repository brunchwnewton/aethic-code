# Instructions for the scorer

You are given a frozen list of items, each a commitment or a construction found in a draft of 2024, and the later papers on active reasoning. You say for each item whether the later papers have it. You may know the later papers. Do not read the folder `analysis`, which has another model's map of the same question, and do not look at another scorer's verdicts.

The later side is the twelve files `development/papers/active_*.tex` at the commit `0d09468af73073adcc1976c33c217babe8a73b7b` and nothing newer.

## Verdicts

| `verdict` | For a commitment | For a construction |
|---|---|---|
| `same statement` | The later papers say it in the same terms, or in terms that translate word for word | The later papers have this object, up to notation |
| `same commitment` | The later papers are committed to the same thing and state it with other objects | Not allowed |
| `partly` | A part corresponds and a part does not | A part of the object is there |
| `name only` | The word or the question is still there and means something else | The name is there for another object |
| `absent` | The later papers do not have it, or say the opposite | The object is not there, also if its purpose is |

## Rules

1. Judge a construction by its object alone. That the later papers serve the same purpose with another object is `absent`, and you may say so in the note.
2. Every verdict but `absent` needs a quotation of at most forty words from the later papers, copied exactly, and the file and section it is from.
3. Where you hesitate between two verdicts, take the lower one and say so in the note.
4. Known physics that any paper in the field would state counts as it stands. Write `standard` in the note, so that it can be counted apart.

## What to hand back

One CSV file with the columns of `stage2_form.csv`, `id,verdict,later_quotation,later_source,note`, one row for every id of the frozen list. Name it `stage2_<packet letter>_<your name or model>.csv`.
