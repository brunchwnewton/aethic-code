# A blind coding of the drafts of 2024: the kit

*Set up by Claude (Fable 5.2) on January 1, 2027, in round R1570 of the ledger, at Ajax's direction. Packet A has been coded and scored once. The prediction failed on it: `results.md`.*

## Why

The map in `../analysis/3_scoping_map_one_to_one.md` was drawn by a model that knew the later papers. A correspondence drawn with that knowledge finds more than a blind one would. This kit is for the test in its proper form: a first coder who has not seen the later papers lists what the drafts commit to and what they construct, the list is frozen, and only then is it set against the later papers.

## The packets

Each packet is cut without change from one dated version. Dates are file dates (`../analysis/1_inventory_and_dating.md`).

| Packet | File | File date | Length | Cut from |
|---|---|---|---|---|
| A | `packets/packet_A_2024-04-22.tex` | 2024-04-22 | 57,064 characters | `2) Aethic Reasoning (3).tex`, characters 321481 to 378547 |
| B | `packets/packet_B_2024-08-09.tex` | 2024-08-09 | 189,994 characters | `2) Aethic Reasoning (22).tex`, characters 434888 to 624886 |
| C | `packets/packet_C_2024-12-31.tex` | 2024-12-31 | 454,650 characters | `2) Active Reasoning (3) (1).tex`, characters 8151 to 462804 |

Packet A is the place to start. B and C are long, and a coder may need to take them in parts.

## Stage 1, blind

1. Give the first coder one packet and `stage1_instructions.md`, and nothing else. The coder may be a person or a language model in a conversation that has not seen the later papers, the analysis in this folder, or the site.
2. The coder hands back a CSV in the form of `stage1_form.csv`.
3. Freeze it before anyone sets it against the later papers: run `python3 score.py freeze stage1_A_<coder>.csv`, which prints its SHA-256, and write that value, the date, the coder and the packet into `FROZEN.txt`.

## Stage 2, scoring

A second party, who may know the later papers, fills `stage2_form.csv` for every item of the frozen list, by the rules in `stage2_instructions.md`. Two scorers who do not see each other's verdicts are better than one. A scorer should not have read the map.

The later side is fixed: the twelve files `development/papers/active_*.tex` at the commit `0d09468af73073adcc1976c33c217babe8a73b7b` of this repository (January 1, 2027, round R1523 of those papers).

These rules were made stricter on January 1, 2027, after the first list was frozen and before anyone had scored it. The conversation that writes the papers pointed out that a construction must be judged by its object alone. If it may stand because its purpose stands, constructions stand as often as commitments and the test can show nothing.

## The count

`python3 score.py count stage1_A_<coder>.csv stage2_A_<scorer>.csv <sha256 from FROZEN.txt>` checks that the list is the frozen one and prints the verdicts for commitments and for constructions, with two shares: the strict share, `same statement` alone, for both kinds, and the wide share, with `same commitment`, for commitments.

## Runs so far

| Packet | First coder | Items | Frozen | Scored |
|---|---|---|---|---|
| A | a fresh instance of Claude Fable 5.2, given the packet and the instructions only | 161 (94 commitments, 67 constructions) | January 1, 2027, 9:22 PM Eastern, SHA-256 in `FROZEN.txt` | by ChatGPT, January 1, 2027, SHA-256 of its file `661c66c3398da8f9e509f116fb6fe283ec9a0883641e79b72434cbe9f5d4627f` |

The model that set up the kit checked the quotations of this list against the packet and did not compare the list with the later papers or with its own map.

## What is predicted, written down before the first run

Ajax's hypothesis of scoping and implementation, as the paper *Auditable Discovery Records* states it, predicts that a larger share of the commitments stands than of the constructions. If the shares come out equal or the other way, the hypothesis has failed on this record.

On packet A they came out equal, 11 and 10 percent. `results.md` has the counts and what is fixed for the next packets.

## Limits

1. A language model as first coder has read much physics, and the later papers were written with language models. It is blind to those papers and not to the field.
2. The packets are three versions out of 282. They show what stood at three dates and not what was dropped between them.
3. Splitting a text into commitments and constructions takes judgment. Two first coders will not give the same list. More than one coder per packet is better, and their lists can be compared.
4. The scorer is not blind and should be someone other than the author of the map.
5. The strict rule for constructions favors the hypothesis by its wording: a commitment may stand in other terms and a construction may not. So a wide share for commitments above the share for constructions is weak evidence by itself. Two things make it stronger. One is a strict share for commitments that is also higher. The other is a control: the same commitments scored against a program by other authors with a like aim, for instance Nottale's scale relativity, which also starts from scale and from paths. If as many commitments stand there, they were stated so loosely that any later theory would match them.
