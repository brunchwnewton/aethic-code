# Sentences in the Aethic Grammar

These are sentences the naming grammar of the long Aethic paper makes sayable, from one-liners to long compounds. They use the paper's vocabulary as of round 1235, December 9, 2026. Every sentence about superpositions in general was checked by brute force over every superposition on attributes of one to four pins, which is 32,767 superpositions on four pins. Sentences marked *(paper)* restate claims the paper makes itself.

## How to read them

An attribute X has pins a, b, c, and so on. `I_ab` is the agreeing superposition of X over {a, b}: one term, the state [X : {a, b}] held with its irreducibility pin. A superposition is a sum of distinct terms at nonzero weights, such as `I_ab + I_c`.

The grammar names a superposition along five axes, also called families:

| Axis | Values | When left unsaid |
|---|---|---|
| Class | general, disagreeing, hybrid, plain, classical, agreeing, determinate | general |
| Coverage | determinate (one pin stated); blank (two or more), which is fullblank (every pin) or semiblank (not every pin) | nothing claimed |
| Completeness | complete, for the classes named for a relation: complete agreeing, complete disagreeing, complete hybrid | nothing claimed |
| Weight, for the classes of one term | Archimedean, non-Archimedean | Archimedean |
| Suffix | state, superposition | always written |

A set of two or more pins can stand in three relations to a superposition (the set sense). It is agreeing if, whenever any of its pins is stated, all are. It is disagreeing if, whenever one is stated, none of the others is. It is hybrid if neither. For two pins this means always together, never together, or sometimes together.

A single pin can be in three conditions (the pin sense). It is in agreeing superposition when every term states it, in disagreeing superposition when some terms do and some don't, and excluded when no term does.

**Coverage** counts the pins the terms state, taken together. Every term with nonzero weight counts, however small that weight is. One pin stated is determinate. Two or more is blank: fullblank when that is every pin of the attribute, so nothing is excluded, and semiblank when it is not. These are the grades of blankness the paper already uses for attributes, read off the pins a superposition's terms state. "Determinate in coverage" and "determinate in class" can come apart: a non-Archimedean determinate superposition is determinate in class, but its tiny-weight terms still count as stated, so its coverage is blank.

## 1. Identities

- Classical is complete disagreeing.
- Complete agreeing is the full agreeing state.
- Determinate is classical, agreeing and plain at once. Any two of the three already make it determinate.
- Blank is fullblank or semiblank.
- Determinate in coverage is determinate in class, Archimedean: if only one pin is stated, the only term there can be is that pin's.
- Hybrid is everything that is not disagreeing.
- An agreeing superposition is the disagreeing superposition of one set. *(paper)*
- The determinate superposition is the classical one in which one term alone carries weight. *(paper)*
- A plain superposition over one pin is determinate; over two or more pins it is hybrid.
- The fullblank plain superposition is the full state, the blank state of the attribute.
- The fullblank agreeing superposition is the full agreeing state.
- The fullblank classical superposition has a term at every pin.
- A partial-blank state is a semiblank plain state.
- An agreeing state is its own superposition, and so is a disagreeing state. *(paper)*
- A superposition is disagreeing exactly when no two of its pins are hybrid, and hybrid exactly when some two are.
- A superposition is classical exactly when every two pins it states disagree. *(paper)*
- A superposition is agreeing exactly when every pin it states is stated by every term.
- Fullblank means no pin is excluded.

## 2. Things that cannot happen

- No hybrid superposition is determinate in coverage: a pin in two distinct terms means one of them states a second pin.
- No hybrid superposition is classical, agreeing or determinate.
- No complete hybrid superposition is determinate in coverage. Complete hybrid always means blank.
- No complete agreeing superposition is semiblank.
- No Archimedean determinate superposition is blank, and no non-Archimedean one is determinate in coverage.
- Nothing on an attribute of two pins is semiblank: two pins stated there is every pin.
- Nothing on an attribute of one pin is blank. The only superposition there is `I_a`, determinate in class and in coverage.
- No disagreeing superposition of two or more terms has a pin stated by every term.
- No pair of pins that some term states is both agreeing and disagreeing.
- A classical superposition of two or more terms can never become agreeing. *(paper)*
- No fullblank superposition has an excluded pin.
- No superposition is both hybrid and disagreeing. That is the whole point of the name.

## 3. One-way streets

- Every hybrid superposition is complete hybrid, but not every complete hybrid superposition is hybrid. On three pins, `I_ab + I_c` is disagreeing and `I_ab` is agreeing, and both are complete hybrid.
- Every classical superposition is disagreeing, but `I_ab + I_c` is disagreeing and not classical.
- Every agreeing superposition is disagreeing, of one set, but `I_a + I_b` is disagreeing and not agreeing.
- Every fullblank superposition is blank, but a semiblank one is blank without being fullblank.
- A fullblank superposition need not be the full one: `I_ab + I_c` is fullblank on three pins. *(paper)*
- Every pin of a classical superposition of two or more terms is in disagreeing superposition. But having every pin in disagreeing superposition does not make a superposition classical, or even disagreeing: in `I_ab + I_ac + I_bc` every pin is, and every pin is stated by two terms. *(paper)*
- In `I_ab + I_c` every pin is in disagreeing superposition, yet a and b agree. *(paper)*
- A hybrid superposition can hold an agreeing pair: in `I_abc + I_a`, b and c always go together.
- A hybrid superposition can have a pin stated by every term, like a in `I_ab + I_a`.
- A plain superposition over two or more pins is hybrid, but few hybrid superpositions are plain: of the 113 hybrid superpositions on three pins, 4 are plain.

## 4. Pairs and single pins

- Two pins agree when they are always together, disagree when they are never together, and are hybrid when they are together in one term and apart in another.
- In `I_ab + I_c`, a and b agree, while a and c disagree and b and c disagree: "ac disagreeing AND bc disagreeing", in the author's words.
- An excluded pin disagrees with every pin that is stated.
- Two excluded pins agree and disagree at once, vacuously. That is why the three relations are kept for pairs that some term states.
- Two pins that are each stated by every term agree.
- A pin stated by every term and a pin stated by only some are hybrid together. So any superposition that has both kinds of pin is hybrid.
- In a plain superposition over two or more pins, every two of its pins are hybrid, and each of its pins is stated by only some of the terms.
- In a classical superposition of two or more terms, every two stated pins disagree, and every stated pin is in disagreeing superposition.
- A disagreeing superposition is agreeing within each of its sets of two or more pins and disagreeing across its sets. *(paper)*
- In the hybrid superposition `I_ab + I_a`, the pin a is in agreeing superposition, b is in disagreeing superposition, and c is excluded. A pin can be in agreeing superposition without the superposition being agreeing.
- Where every term is `I_a`, the pin in agreeing superposition is determinate. *(paper)*

## 5. Completeness

- On an attribute of two or more pins, every superposition is exactly one of three things: classical, which is complete disagreeing; the full agreeing state, which is complete agreeing; or complete hybrid.
- Completeness narrows disagreeing down to classical and agreeing down to the full agreeing state, but it widens hybrid.
- On two pins, complete hybrid and hybrid are the same three superpositions. From three pins on they part: 6 disagreeing superpositions are complete hybrid on three pins, and 35 on four.
- A disagreeing superposition with a term over two or more pins is complete hybrid, unless that term is every pin.
- A complete disagreeing superposition can have any coverage. On three pins, `I_a` is determinate, `I_a + I_b` is semiblank, and `I_a + I_b + I_c` is fullblank.
- A complete agreeing superposition is always fullblank.
- A complete hybrid superposition is always blank.
- The full state is complete hybrid on two or more pins.
- The determinate superposition, Archimedean or not, is complete disagreeing on any attribute of two or more pins.

## 6. Coverage

- Coverage counts the pins the terms state together, with every term of nonzero weight counting however small. One pin is determinate, two or more is blank, every pin is fullblank, and fewer than every pin is semiblank.
- The coverage names are the grades of blankness, read over the pins the terms state. *(paper)*
- On two or more pins, a fullblank disagreeing superposition partitions the pins. *(paper)*
- On two or more pins, up to weights, there is exactly one fullblank classical superposition, one fullblank agreeing superposition and one fullblank plain superposition: a term at every pin, the full agreeing state, and the full state.
- Semiblank begins at three pins.
- An agreeing superposition proper is always blank, and it is fullblank exactly when it is the full agreeing state.
- A plain superposition has its set's grade: determinate over one pin, semiblank over two or more pins short of all, fullblank over all.
- A fullblank superposition has no excluded pin. On two or more pins, every other superposition has at least one.

## 7. Weight

- A plain superposition carries weight one on every term.
- Weight left unsaid is Archimedean: a determinate superposition written without a weight prefix has its other terms absent. *(paper)*
- At real weights Archimedean and non-Archimedean coincide. They come apart only where weights can be infinitesimal relative to others. *(paper)*
- A non-Archimedean determinate superposition is determinate in class and never determinate in coverage, because its measure-zero terms still have nonzero weight and so count as stated.
- A non-Archimedean determinate superposition at a, with measure-zero terms at every other pin, is fullblank. One outcome carries all the comparable weight while every alternative is still stated.
- Both kinds of determinate superposition are classical, and so complete disagreeing.
- A non-Archimedean agreeing superposition is a disagreeing superposition in which one term alone carries weight. *(paper)*
- An agreeing superposition admits no weights for its interior pins: a weight belongs to a term, and an agreeing superposition is one term. *(paper)*
- The values of the wavefunction, through their square magnitudes, are classical Aethic superposition weights. *(paper)*

## 8. State and superposition

- A state and its superposition are the same only up to validity equivalence. *(paper)*
- `[X : {a, b}]` is validity equivalent to `I_a + I_b + I_ab`: a plain state is its plain superposition, up to validity equivalence. *(paper)*
- Where every filling of two or more pins of S is invalid, the plain superposition over S is validity equivalent to the classical superposition over S. *(paper)*
- A plain state and an agreeing superposition differ by a pin. *(paper)*
- The irreducibility pin is what makes an agreeing superposition unable to collapse in any child: the plain state permits the breakup into children, and the pin forbids it. *(paper)*
- Distinct terms on one attribute are always disjoint as Aethae. A disagreeing superposition is one whose terms are disjoint in their pins as well. *(paper)*
- An agreeing superposition over two or more pins is exact: it is filled by all of its set and admits no narrower filling. It is not uncertainty among its pins. *(paper)*

## 9. Building superpositions

- Listing {a, b} and {c} in disagreeing superposition writes `I_ab + I_c`. *(paper)*
- Listing them in agreeing superposition with one another writes the one term `I_abc`. *(paper)*
- Listing {a, b} and {b, c} in superposition writes `I_ab + I_bc`, which is fullblank and hybrid on three pins.
- With no exclusion declared, what is left is the full agreeing state. *(paper)*
- Excluding {a, b} against c leaves `I_ab + I_c`. Excluding b against c leaves `I_ab + I_ac`, which is hybrid, with a in both terms. *(paper)*
- Excluding every two blocks of a carving from each other leaves its census, a fullblank disagreeing superposition. Excluding every two pins from each other leaves the classical superposition. *(paper)*

## 10. Counting

- An attribute of n pins has 2^n − 1 possible terms and 2^(2^n − 1) − 1 superpositions: 1 on one pin, 7 on two, 127 on three, 32,767 on four.
- Classical, agreeing and plain superpositions each number 2^n − 1, one for each nonempty set of pins, and determinate superpositions number n.
- Disagreeing superpositions number one less than the Bell number of n + 1: 1, 4, 14 and 51 on one to four pins. Add one marker pin to hold the excluded pins, and each disagreeing superposition becomes a partition of n + 1 things; the one partition left over would be the empty sum.
- On three pins, 113 superpositions are hybrid and 14 disagreeing. Of the disagreeing ones, 7 are classical and 7 agreeing (3 of them determinate, which are both), and the other 3 are a pair beside a single pin.
- On three pins, 109 are fullblank, 15 semiblank, and 3 determinate in coverage.
- On three pins, 119 are complete hybrid, 7 complete disagreeing, and 1 complete agreeing.
- On four pins, 32,297 are fullblank, 466 semiblank, and 4 determinate in coverage.
- On four pins, all but 51 of the 32,767 superpositions are hybrid. Hybrid is the generic case.

## 11. The old names

- The 2024 disagreeing superposition was the complete disagreeing one, the classical superposition. *(paper)*
- The 2024 Aethic superposition was the fullblank disagreeing superposition over the blocks of a carving. The name now covers every sum of agreeing superpositions on one attribute. *(paper)*
- Until December 9, 2026, "complete" named the covering of every pin. That is now fullblank, and complete now means the set sense held over every pin.
- The first hybrid was the 2022 attribute hybrid: a state pictured by the mixture of determinate and blank parts its attribute decomposes into. The paper calls a mixed-decomposable attribute semiblank, so the first hybrid, read in today's names, is a semiblank attribute, which is a different thing from today's hybrid superposition.

## 12. Physics and ontology *(paper)*

- Interference is what the agreeing regime looks like, and decoherence is what the classical regime looks like.
- Where records separate every pin of an attribute from every other, the disagreeing superposition they leave is classical. The classical regime is complete disagreeing.
- In the quantum case no record separates the alternatives, and the attribute stays in agreeing superposition.
- An agreeing superposition and an eventual access to its which-way record are jointly invalid.
- No observer is ever in an agreeing superposition. Observers hold agreeing superpositions of systems, stand relative to one another in disagreeing superposition, and only disagreeing superpositions are ever selected among.
- Predetermination per Aethus, randomness over Aethae.
- What is permanently uncertain performs every possible action at once.
- Empiricism wants lost past events in complete disagreeing superposition. Suppose agreeing superposition instead: for empiricism to hold, the third postulate must invalidate the supposition, which it does when every proper child of one's Aethus leaves some avenue to finding the event out. That is a fractal condition, not a cumulative one.
- The wavefunction is derived bookkeeping. The ontic commitment attaches to the agreeing superposition and never to its wavefunction.
- The outcomes a measurement leaves unsaid have bases that are ontologically irrelevant relative to the Aethae in which they are unsaid.
- Quantum mechanics is formally incomplete, as Einstein held, until the conditioning Aethae are accounted for. That is incomplete in Einstein's sense, not the grammar's.

## 13. Long sentences

- `I_ab + I_c` on three pins is a fullblank disagreeing superposition that is complete hybrid. In it, a and b agree, each disagrees with c, and every pin is in disagreeing superposition.
- `I_ab` on three pins is a semiblank agreeing superposition that is complete hybrid. It is an agreeing superposition proper whose pair agrees and whose excluded pin c disagrees with both. Completeness counts it hybrid because its one term states two pins while c goes unstated.
- The full state on three pins, `I_abc + I_ab + I_ac + I_bc + I_a + I_b + I_c` at weight one, is a fullblank plain superposition that is hybrid and complete hybrid. Every two of its pins are hybrid, and every pin is stated by only some of its terms. It is validity equivalent to the plain state [X : {a, b, c}], the blank state of the attribute.
- A non-Archimedean determinate superposition at a, with measure-zero terms at b and c, is determinate in class, fullblank in coverage, classical and complete disagreeing. One outcome carries all the comparable weight while every alternative is still stated. At real weights the same sum is just `I_a`, Archimedean and determinate in coverage too.
- `I_abc + I_a` is a fullblank hybrid superposition and complete hybrid. In it, a is stated by every term, b and c agree with each other, and each of them is hybrid with a.
- `I_ab + I_ac + I_bc` is fullblank, hybrid and complete hybrid. Every pair in it is hybrid, and every pin is in disagreeing superposition and stated by two terms. It is the paper's example that a superposition is not disagreeing just because each of its pins is in disagreeing superposition.
- `I_ab + I_a` on three pins is a semiblank hybrid superposition. a is in every term, b in only one, and c in none; a and b are hybrid, and c disagrees with both.
- The census of a carving, one agreeing term for each block, is a fullblank disagreeing superposition, agreeing within blocks and disagreeing across them. It is classical, and so complete disagreeing, exactly when every block is a single pin.
- The semiblank classical superposition `I_a + I_b` on three pins is complete disagreeing: it excludes c and lets a and b never meet.
- On an attribute of two or more pins, a superposition that is neither classical nor the full agreeing state is complete hybrid, whatever its class.
- The plain superposition over {a, b}, `I_ab + I_a + I_b` at weight one, is semiblank and hybrid on three pins and fullblank and hybrid on two. On two pins it is the full state, so the same sum changes its coverage with the attribute it is read on, and not its class.
- `I_ab` is complete agreeing on two pins and complete hybrid on three. Completeness, like coverage, depends on the attribute a sum is read on; class does not.

## 14. Phrasebook: every superposition on two and three pins

Each row is one superposition, standing for all the superpositions that are the same up to renaming pins. "How many" is the number of those. Weights are left unsaid, which makes the plain rows weight one and the determinate rows Archimedean.

### Two pins, a and b: 7 superpositions

| Superposition | How many | Class | Coverage | Complete | Pairs | Pins stated by every, some or no term |
|---|---|---|---|---|---|---|
| `I_a` | 2 | determinate (also classical, agreeing, plain) | determinate | disagreeing | ab disagree | every: a · none: b |
| `I_ab` | 1 | agreeing, the full agreeing state | fullblank | agreeing | ab agree | every: a, b |
| `I_a + I_b` | 1 | classical | fullblank | disagreeing | ab disagree | some: a, b |
| `I_ab + I_a` | 2 | hybrid | fullblank | hybrid | ab hybrid | every: a · some: b |
| `I_ab + I_a + I_b` | 1 | plain, hybrid: the full state | fullblank | hybrid | ab hybrid | some: a, b |

### Three pins, a, b and c: 127 superpositions

| Superposition | How many | Class | Coverage | Complete | Pairs | Pins stated by every, some or no term |
|---|---|---|---|---|---|---|
| `I_a` | 3 | determinate (also classical, agreeing, plain) | determinate | disagreeing | ab, ac disagree · bc unstated | every: a · none: b, c |
| `I_ab` | 3 | agreeing | semiblank | hybrid | ab agree · ac, bc disagree | every: a, b · none: c |
| `I_abc` | 1 | agreeing, the full agreeing state | fullblank | agreeing | ab, ac, bc agree | every: a, b, c |
| `I_a + I_b` | 3 | classical | semiblank | disagreeing | ab, ac, bc disagree | some: a, b · none: c |
| `I_ab + I_a` | 6 | hybrid | semiblank | hybrid | ac, bc disagree · ab hybrid | every: a · some: b · none: c |
| `I_ab + I_ac` | 3 | hybrid | fullblank | hybrid | bc disagree · ab, ac hybrid | every: a · some: b, c |
| `I_ab + I_c` | 3 | disagreeing | fullblank | hybrid | ab agree · ac, bc disagree | some: a, b, c |
| `I_abc + I_a` | 3 | hybrid | fullblank | hybrid | bc agree · ab, ac hybrid | every: a · some: b, c |
| `I_abc + I_ab` | 3 | hybrid | fullblank | hybrid | ab agree · ac, bc hybrid | every: a, b · some: c |
| `I_a + I_b + I_c` | 1 | classical | fullblank | disagreeing | ab, ac, bc disagree | some: a, b, c |
| `I_ab + I_a + I_b` | 3 | plain, hybrid | semiblank | hybrid | ac, bc disagree · ab hybrid | some: a, b · none: c |
| `I_ab + I_a + I_c` | 6 | hybrid | fullblank | hybrid | ac, bc disagree · ab hybrid | some: a, b, c |
| `I_ab + I_ac + I_a` | 3 | hybrid | fullblank | hybrid | bc disagree · ab, ac hybrid | every: a · some: b, c |
| `I_ab + I_ac + I_b` | 6 | hybrid | fullblank | hybrid | bc disagree · ab, ac hybrid | some: a, b, c |
| `I_ab + I_ac + I_bc` | 1 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_abc + I_a + I_b` | 3 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_abc + I_ab + I_a` | 6 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | every: a · some: b, c |
| `I_abc + I_ab + I_ac` | 3 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | every: a · some: b, c |
| `I_abc + I_ab + I_c` | 3 | hybrid | fullblank | hybrid | ab agree · ac, bc hybrid | some: a, b, c |
| `I_ab + I_a + I_b + I_c` | 3 | hybrid | fullblank | hybrid | ac, bc disagree · ab hybrid | some: a, b, c |
| `I_ab + I_ac + I_a + I_b` | 6 | hybrid | fullblank | hybrid | bc disagree · ab, ac hybrid | some: a, b, c |
| `I_ab + I_ac + I_b + I_c` | 3 | hybrid | fullblank | hybrid | bc disagree · ab, ac hybrid | some: a, b, c |
| `I_ab + I_ac + I_bc + I_a` | 3 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_abc + I_a + I_b + I_c` | 1 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_abc + I_ab + I_a + I_b` | 3 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_abc + I_ab + I_a + I_c` | 6 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_abc + I_ab + I_ac + I_a` | 3 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | every: a · some: b, c |
| `I_abc + I_ab + I_ac + I_b` | 6 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_abc + I_ab + I_ac + I_bc` | 1 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_ab + I_ac + I_a + I_b + I_c` | 3 | hybrid | fullblank | hybrid | bc disagree · ab, ac hybrid | some: a, b, c |
| `I_ab + I_ac + I_bc + I_a + I_b` | 3 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_abc + I_ab + I_a + I_b + I_c` | 3 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_abc + I_ab + I_ac + I_a + I_b` | 6 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_abc + I_ab + I_ac + I_b + I_c` | 3 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_abc + I_ab + I_ac + I_bc + I_a` | 3 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_ab + I_ac + I_bc + I_a + I_b + I_c` | 1 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_abc + I_ab + I_ac + I_a + I_b + I_c` | 3 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_abc + I_ab + I_ac + I_bc + I_a + I_b` | 3 | hybrid | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |
| `I_abc + I_ab + I_ac + I_bc + I_a + I_b + I_c` | 1 | plain, hybrid: the full state | fullblank | hybrid | ab, ac, bc hybrid | some: a, b, c |

## How these were checked

Each sentence about every superposition was tested by a short program that lists every superposition on attributes of one to four pins and computes its class, coverage, completeness, pair relations and pin conditions. The program is r1236/grammar_check.py in the outputs folder. The sentences on weight follow from the paper's definition of determinate superposition and its weight axis, which a list of unweighted sums can't test. The sentences marked *(paper)* restate the paper; where the paper's words came before today's renamings, they are restated in the current names.
