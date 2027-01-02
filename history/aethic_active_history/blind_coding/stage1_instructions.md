# Instructions for the first coder

You are given one text, a packet. It is part of a draft of a physical theory, written by one author in 2024. You have not seen any later version of this theory. Do not look for one. Do not search the web and do not open any file but the packet and this page.

## The task

List what the text commits the theory to, and what it constructs.

- A **commitment** says what the theory holds the world to be like, or what any finished version of the theory would have to provide. It is not itself a definite mathematical object. An example from another field: "heat is the motion of small parts".
- A **construction** is a definite object, formula, equation, mechanism or procedure that the text puts forward. An example from another field: "a gas is a number of elastic spheres whose speeds follow Maxwell's distribution".

Where one sentence does both, list it twice, once under each kind.

## What to give for each item

| Column | What goes in it |
|---|---|
| `id` | C1, C2 and so on for commitments, K1, K2 and so on for constructions, in the order of the text |
| `kind` | `commitment` or `construction` |
| `statement` | One sentence in your own words, exact enough that someone could check it against a later text |
| `quotation` | At most forty words from the packet, copied exactly |
| `serves` | For a construction, the id of the commitment it is meant to fill, if the text says so or plainly implies it. Otherwise empty |
| `firmness` | `asserted`, `proposed` or `asked`, as the text has it |

## Rules

1. List everything, also what looks minor or wrong. Do not judge whether an item is right.
2. Do not merge items to shorten the list, and do not split one item to lengthen it.
3. Use what you know of physics to understand the text. Do not use it to complete what the text leaves open.
4. Where the text drops or replaces something inside the packet, list it and say so in the statement.
5. Mathematics in the packet is LaTeX source. Read it as written.

## What to hand back

One CSV file with exactly the six columns above, in that order, with a header line, and nothing else. Name it `stage1_<packet letter>_<your name or model>.csv`. Then stop. Do not compare your list with anything.
