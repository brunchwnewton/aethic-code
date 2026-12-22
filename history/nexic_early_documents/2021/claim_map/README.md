# A Call for Lower Science, claim by claim

*A Call for Lower Science* is an essay of 22 pages that Ajax Benander wrote in his last year of high school. Its version history dates it to December 14, 2021. This page lists 56 claims the essay makes and says what became of each: in his documents of November 2022 and May 2023, and in his papers as they stood on October 20, 2026.

| In the papers of October 2026 | Claims |
| --- | --- |
| the same claim | 29 |
| the claim with one part changed | 14 |
| a seed: two parts differ, and the later claim is wider or aims elsewhere | 7 |
| none found | 6 |

35 of the 56 stand in *Golden Science* (November 1, 2022) or in two manuscripts of May 23, 2023, before any language model had seen the work. 25 have a record earlier than the essay, in his journal, his glossary or the page of his grade-school ideas.

## The method: a key made of four parts

A file's hash changes completely when one letter changes. To follow a claim through rewriting one needs the opposite, a mark that stays when the wording changes and moves when the meaning does. So each claim is cut into four parts: the thing it is about, the condition, the relation, and the ground. Each part gets three characters of the SHA-256 of its text, and the four together are the claim's key. A later claim is written in the same four parts. Where a part has the same meaning, it keeps the same characters.

Claim 46 shows a change. The essay says that placental mammals existed before the impact, and that their fossils are missing because predators ate the carcasses. The paper keeps the claim and gives another reason for the missing fossils, that a young clade is rare.

| | Thing | Condition | Relation | Ground | Key |
| --- | --- | --- | --- | --- | --- |
| 2021 | placental mammals | before the impact | already existed | genetics outweighs fossils that predators destroyed | 708-7da-cc5-960 |
| 2026 | placental mammals | before the impact | already existed | genetics outweighs fossils that are rare while a clade is young | 708-7da-cc5-8b1 |

The file claims.csv has the parts and the keys of all 56, with the exact words of each text and where they stand. The keys only record a judgment. Whether two parts mean the same was decided by reading.

## Four that came through whole

**No decline before the impact (claim 43).** The essay's argument has five steps, and the paper has the same five in the same order.

| Step | 2021, page 16 | The Nexic paper, 2026 |
| --- | --- | --- |
| The impact was enough by itself | "all of this by itself was easily enough" | "sufficient to wipe out the non-avian dinosaurs to a high degree of likelihood" |
| A decline would have made no difference to us | "it would be pretty much Rebetary to the Miracle" | "due to the independence of H and A" |
| What makes no difference keeps its usual probability | "it is expected to have an unbiased probability" | "its occurrence probability matches its existence probability" |
| The usual course was dominance | "randomly dropping from that severity for no good reason" would be unlikely | "randomly and inexplicably dipping in their success just before the extinction event would be low" |
| So they were at their height | "the dinosaurs were at their height directly preceding the extinction" | "at their height rather than their low at the end of the Cretaceous" |

*Rebetary* is Ajax's word of 2021 for statistically independent. In between, *Golden Science* has the conclusion as "their eventual extinction hit them when they were at their height, not their low" (page 16).

**Why the dinosaurs had to exist (claim 49).** If their extinction was needed for us and was improbable, a history without dinosaurs would have been the cheaper one. We are not in such a history, so their rise was needed too. The essay gives this as "all of that flukeyness could have been avoided by never spawning the dinosaurs". The paper derives it in two stages and puts numbers on it.

**The converse (claim 18).** "If a Golden Trek Attribute has biased probability, then that attribute is related to the optimality of the Golden Trek." The paper states the same as the contrapositive of a theorem, and calls it "the detection principle every reading below runs on".

**The size of the impactor (claim 44).** The essay says that a larger one would have been rarer and a smaller one would have failed. The paper starts from the known law by which larger impactors are rarer, and derives from it that a smaller one must have served us worse, at least in proportion to its mass.

## One that changed its standing

The essay takes the Rare Earth hypothesis as a premise: "If it turns out to be wrong, I lose everything." In May 2023 the hypothesis is already a result, and the paper says that it works by "deriving the Rare Earth hypothesis rather than positing it" (claim 23).

## The mathematics

- **Danger as a rate (claims 40 and 41).** The essay defines danger as the derivative of risk with respect to time, which is the hazard rate of survival analysis. Ajax had derived the general law in his journal on May 29, 2021. The essay does not know the textbook name. *Golden Science* does. The essay's figures were recomputed: a median life of seven weeks gives about 14,000 micromorts a day, and its danger curve for a human life, which rises exponentially with age, is integrated correctly. That curve is Gompertz's law, which it does not name.
- **The star that passed (claims 53 and 54).** The essay finds that life carried from another star would have crossed "somewhere around four times the distance over which life is statistically expected to die", "no matter what that expected distance of death is". The number can be recovered. Let the number of stars at a distance grow as its square, and let half of the passengers die over each stretch h. Then the median distance of a transfer that succeeds is 3.86 h. By November 2022 Ajax had added a third factor, the chance of hitting the target, which falls as the square of the distance. The two squares cancel, and the mean becomes one mean life, as in the paper.

## What the papers do not have

Six claims were not found in the papers of October 2026. They are Infitism, by which anything conceivable exists somewhere in an unlimited universe (3); the closeness of our time to the Golden Point (14); the bubble, a bias that fades with distance from us (21); the failure of designed monsters (30); archetypes with a root in ancestral experience (38); and the danger of the Dark Era as a number (41). The closeness of our time was still a principle of *Golden Science* in 2022: "Humanity is remarkably close to the Golden Point temporally". The division of science into an upper and a lower half is gone as well. What is left of it is the claim that natural history has principles of its own (50).

## How far this can be trusted

- The essay's file was fixed by its hash before the comparison, and its claims were listed before the papers were searched. Four rows were added during the comparison (19, 30, 31, 32), and a second and fuller reading of the papers changed ten verdicts, all of them toward a closer match.
- The reader was a Claude model that knew the later papers, and so the verdicts are not blind. A second reader with the essay and the papers, and without this table, should repeat them.
- On October 20, 2026 none of the twelve papers searched mentioned the essay. The Nexic paper does quote other documents of Ajax's from 2021, and four of its passages here come from those quotations (27, 28, 40 and 42). They are not independent returns of the claim.
- Models drafted much of the papers' text in 2026 from Ajax's manuscripts. The column for 2022 and 2023 is free of that.
- A match says that Ajax held the claim in December 2021. It does not say that he was the first to. The Rare Earth hypothesis, the Great Filter, observation selection, the nocturnal life of early mammals, hazard rates and Gompertz's law all have a literature, and the essay names the first two.

## All 56 claims

GS is *Golden Science*, W and H are the two manuscripts of May 2023, with pages. The papers are given with a line of their LaTeX files at commit 8e54a6e: Nexic is 3_Nexic_Reasoning.tex, Golden is golden_reasoning.tex, Optimal Earth is optimal_earth.tex, Survival is surviv.tex, Scores is dark_era_score_analysis.tex.

| No. | Page | Claim | 2022 or 2023 | 2026 | Verdict | What changed or was added |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | The mental abilities of mammals are a step that life elsewhere fails to take. | GS 9 | Nexic 3739 | same claim | The later text names the limbic system. |
| 2 | 1 | Civilizations are too rare for one to meet another. | H 7 | Nexic 645 | same claim | Assumed in 2021, derived later (claim 23). |
| 3 | 1 | With unlimited space, time and randomness, whatever can be conceived exists somewhere. |  |  | none found |  |
| 4 | 2 | Among runs that end in an improbable win, the conditions are skewed toward those that favor the win. |  | Golden 7371 | same claim | A tournament in 2021, a conditional measure later. |
| 5 | 2 | The skew has a high point, the most favorable set of conditions, and actual wins cluster near it without reaching it. | GS 43 | Nexic 643 | one part changed | Changed: the relation. In 2021 a win resembles the optimum and is never equal to it. The later sentence says our history is the path of greatest weight. The formal principle is again about single attributes. |
| 6 | 3 | Our Earth can be treated as a random draw from all the Earths that succeeded. | GS 17 | Nexic 938 | one part changed | Changed: what is drawn. An Earth in 2021, the situation of an observer later. |
| 7 | 3 | The draw shares the traits of the typical success in proportion to how much each trait mattered. |  | Nexic 938 | same claim | The later version is a principle stated for one attribute at a time. |
| 8 | 3 | A change to a trait that mattered costs orders of magnitude. | GS 17 | Golden 5063 | same claim | The name is the same, Imperfection Magnitude Drop. |
| 9 | 3 | So planets unlike ours, super-Earths and planets of red dwarfs, are far less likely to have civilizations. | GS 18 | Optimal Earth 904 | same claim | Both examples are kept. The later text marks the ground as a hypothesis. |
| 10 | 3 | The question about such planets is how common they are, and not whether they can occur. |  | Nexic 711 | seed | How common becomes one of three weightings, beside how likely a state is to be observed. |
| 11 | 3 | The number of civilizations can be found by counting planets that share the traits of our system. |  | Nexic 5051 | seed | The later text uses the frequency of such traits as factors in a bound, and counts no planets. |
| 12 | 3 | Every biosphere tied to one planet is wiped out in the end. | GS 14 | Survival 458 | same claim | The later text adds what the essay does not have: the same power is a hazard from within. |
| 13 | 4 | There is a point past which a biosphere can preserve itself so well that it cannot fall back. | GS 13 | Golden 5240 | same claim |  |
| 14 | 4 | That we live within centuries of this point, and not three billion years earlier, asks for an explanation. | GS 14 |  | none found |  |
| 15 | 4 | A society has two ends and no third: it wipes itself out, or it passes the point and spreads. | GS 14 | Golden 4448 | same claim | Asserted in 2021. Later it follows from the definitions, as the complement of two fixed points. |
| 16 | 4 | One bit, that the improbable outcome occurred, is enough to infer much of how it came about. | GS 3 | Nexic 690 | same claim |  |
| 17 | 4 | A trait that made no difference to our existence should look as it does anywhere in the universe. | GS 15 | Golden 7371 | same claim | Later a theorem, the Theorem of Aimless Optimation. |
| 18 | 5 | Conversely, a trait whose probability looks biased had something to do with our existence. |  | Nexic 752 | same claim | The later text calls it the contrapositive, and the principle its readings run on. |
| 19 | 5 | A trait of another planet that could be otherwise without touching us is irrelevant, like oxygen on Venus. | GS 16 | Optimal Earth 926 | same claim | Later a definition, outward insignificance. |
| 20 | 5 | Dependence can pass through a common cause: Venus has our minerals because both planets formed from one cloud. | GS 16 | Nexic 3847 | seed | The later text uses the common cause to keep factors from being counted twice. |
| 21 | 5 | The bias fades with distance from us, so that it forms a bubble. |  |  | none found |  |
| 22 | 5 | What looks like design is what an observer sees who stands where the selection was strongest. |  | Nexic 690 | same claim |  |
| 23 | 6 | All of this is conditional: if the Rare Earth hypothesis holds, these are the next steps. | W 2 | Nexic 645 | one part changed | Changed: the standing of the hypothesis. A premise in 2021, a conclusion later. |
| 24 | 6 | The place where the asteroid struck puts a ceiling on the probability that it would do its work. | GS 7 | Nexic 1602 | one part changed | Changed: the number and its source. A guess at the share of shallow sea in 2021, a published estimate later. |
| 25 | 6 | Ceilings of this kind multiply along a history, and ten of them already leave one planet in ten trillion. | W 2 | Nexic 645 | same claim | About 10⁻¹³ in 2021 from ten equal factors. Later 10⁻²⁷ from named ones. |
| 26 | 6 | A Miracle and a Great Filter are the same step, seen from after it and from before it. | GS 8 | Nexic 791 | one part changed | Changed: the relation. One step under two names in 2021. Later the filter is a label put on once, and the framework's inference runs on from it. |
| 27 | 7 | The past should also be described from the ground our ancestors stood on. |  | Nexic 6110 | same claim | The later text keeps the practice and drops the word. |
| 28 | 7 | Humankind can be extended backward to every direct ancestor. |  | Nexic 6110 | same claim |  |
| 29 | 8 | The Mesozoic, seen this way, is one era of predation, the Dark Era. | GS 9 | Nexic 724 | same claim |  |
| 30 | 9 | A monster designed by people would fail, because evolution tests its designs and people do not. |  |  | none found |  |
| 31 | 9 | How deadly an animal is can be put on one scale. |  | Scores 40 | one part changed | Changed: where the numbers come from. A thousand by decree in 2021, a model fitted to 4,494 recorded matchups later. |
| 32 | 10 | The animals behind theropod bones are misdrawn, and were far more formidable than the pictures. |  | Scores 40 | same claim | Later a factor with an uncertainty, elicited and marked as a hypothesis. |
| 33 | 10 | The rise of the theropods was itself an improbable step that human existence required. | GS 9 | Nexic 2445 | same claim | Later derived in two stages, from the extinction back to the origin. |
| 34 | 11 | The event was terrible for those who lived it and good for what came of it, so that one word, bad, does not fit. |  | Nexic 3767 | same claim | The essay announces two categories and names neither. The later text names the first, wretched evolution. |
| 35 | 11 | Predation by theropods is what drove the evolution of mammalian minds. | GS 10 | Nexic 724 | same claim |  |
| 36 | 12 | Fear and memory are one capacity, and intelligence began as an answer to predators. | GS 9 | Nexic 3726 | one part changed | Changed: what is named. Fear and memory in 2021, the limbic system later. |
| 37 | 12 | Small size, burrows, night life and warm blood were forced on mammals by the Dark Era. | W 19 | Nexic 962 | same claim | The later text adds that the same traits outlived the impact. |
| 38 | 13 | Archetypes, such as fear of red eyes, have a root in the experience of ancestors. |  |  | none found |  |
| 39 | 13 | Mammals under theropods stood in a relation that ecology has no word for, in which breeding feeds the predator. |  | Nexic 3742 | one part changed | Changed: the mechanism. The severity stays, and breeding as a supply of food is gone. |
| 40 | 14 | Danger is the rate at which risk accrues. | GS 10 | Nexic 5948 | same claim | The textbook name, hazard rate, is learned between the two. |
| 41 | 14 | The Dark Era's danger can be read off the age of sexual maturity, about 14,000 micromorts a day. |  |  | none found |  |
| 42 | 14 | Danger is relative to what is known and unknown, and there is no absolute danger. |  | Nexic 5953 | same claim | The later text quotes the statement and calls it the first sight of the operation behind Aethic reasoning. |
| 43 | 15 | Dinosaurs were not in decline before the impact. A decline would have been irrelevant to us, so its probability is the usual one, and the usual course was dominance. | GS 16 | Nexic 4664 | same claim | The same argument in the same order, set out later as a constraint, a lemma and an application of the theorem in claim 17. |
| 44 | 16 | The impactor's size was held between two failures. | W 7 | Nexic 4096 | same claim | Later a derivation: larger impactors are rarer by a known law, so by the principle a smaller one must have served us worse, at least in proportion. A second bound from above, the death of the mammals, is added. |
| 45 | 16 | Our ancestors should have been among the animals the impact harmed least. | W 19 | Nexic 960 | one part changed | Changed: the ground. A prediction from the optimum in 2021, the traits themselves later. |
| 46 | 17 | Placental mammals are older than the impact, as the genetics says. The missing fossils do not count against it. | W 16 | Nexic 4236 | one part changed | Changed: why the fossils are missing. Carcasses eaten in 2021, small early numbers later. |
| 47 | 17 | Predation varied from place to place, and where it was lower, mammals grew larger and left more fossils. | GS 26 | Optimal Earth 857 | seed | The later hypothesis names one such place, Hațeg Island, and looks for the fossils there. |
| 48 | 18 | Plant-eating dinosaurs never turned predator, because every such niche was held. | H 6 | Nexic 964 | one part changed | Changed: who is locked in place. Plant-eating dinosaurs in 2021, mammals later. |
| 49 | 18 | If the extinction was needed and improbable, the rise of the dinosaurs was needed too. Otherwise a history without dinosaurs would have been the cheaper one. | GS 8 | Nexic 2445 | same claim | Later the two-node application, with numbers. |
| 50 | 18 | Science has two parts, the stage and the script, and the second has not had its Enlightenment. |  | Nexic 616 | seed | The division into two sciences is gone. The later paper offers itself as the missing machinery. |
| 51 | 19 | The constants of physics may follow from what observers required. |  | Nexic 1003 | seed | The later text treats constants and events alike, and derives no constant. |
| 52 | 19 | That we have seen one inhabited planet among eight says nothing on how many there are. The mediocrity principle cannot be applied to it. | GS 14 | Nexic 690 | one part changed | Changed: what is done with the principle. Set aside in 2021, moved later to the space of histories, where it can be used. |
| 53 | 20 | A star that passed life to us would have passed at the distance that best balances survival on the way against the rarity of close passes. | GS 43 | Nexic 4676 | same claim |  |
| 54 | 20 | That distance is about four times the one at which half the passengers have died. | GS 42 | Nexic 4700 | one part changed | Changed: one factor. By November 2022 the chance of hitting a target is added. It falls as the square of the distance and cancels the growing number of stars. |
| 55 | 21 | If life came from elsewhere, starting it here must have been the costlier way. |  | Nexic 4674 | seed | The later section draws the consequences of a transfer and argues this point more briefly. |
| 56 | 21 | The world of origin had no complex life and no oxygen, because we did not need it to. | GS 43 | Nexic 4732 | one part changed | Changed: the ground for the oxygen. Irrelevance to us in 2021, the improbability of photosynthesis later. Irrelevance is used later for the fate of that world. |

## Sources

- [A Call for Lower Science](../A%20Call%20for%20Lower%20Science.pdf), SHA-256 8414cf00b2ebde718089… , with a [screenshot of its version history](../../version_history_screenshots/a%20call%20for%20lower%20science.png).
- [Golden Science](../../../GoldenScience_Nov2022.pdf), PDF created on November 1, 2022.
- The two manuscripts of May 23, 2023, in history/freeze_folder_2023.
- The papers in development/papers at commit 8e54a6e, October 20, 2026.
- Earlier records: the [page of grade-school ideas](../../../ajax-grade-school-ideas.html) and the [foundational journal](../../../../development/journals/FoundationalJournalEntries/index.html). Ajax typed their dates himself.

Drafted by Claude (Opus 5.6) at Ajax's direction, December 22, 2026.
