# The structure graph of chunk 3 (the Golden prompts, Jul 31 to Nov 27, 2026) as data.
# Entry numbers are the record's (E1 to E268). Writes graph.json.
#
# held = (where he held it from, how that is known, entries)
#   how: "his"      a date he gives himself, in the entry cited
#        "record"   first explicit in the record
#        "outside"  from his earlier papers or an earlier chunk, as the entry cited says
#        "inferred-strong" / "inferred-moderate" / "inferred-weak": placed by the improbable-join inference (guide, Step 6)
# slot = position on the time axis of Figure 2: a pre-record year label, or "rec" (first explicit entry)
# faces = (entry, label, whose): whose is "him", "reply" (a reply supplied it and he took it up), or "dropped" (he dropped or revised it)
import json

STRANDS = ["The survivorship model", "The conditioning", "Meaning and ethics", "Minds and achievement", "Aethic reasoning"]

N = [
 # ---------------- the survivorship model
 dict(id="x", strand=0, name="Technostrength x", slot="2021-22",
      held=("2021 or 2022", "his", "E226", "E226: his go-to thought experiment of 2021 or 2022 has technostrength and technoanatomy; E1: section one already has x"),
      faces=[(1, "x, and mu its time derivative", "him"), (2, "strength = exp(x)", "him"), (4, "section one's x: integrated Brownian motion", "him"),
             (5, "R, Theta: a reply's names for his E4 split", "reply"), (13, "named technostrength", "him"),
             (17, "R, Theta dropped", "dropped"), (245, "Brownian x chosen for Lindy", "him"), (256, "x_j, one per index j", "him")]),
 dict(id="tot", strand=0, name="Departure hazard rate", slot="2024",
      held=("2024", "his", "E95", "E95: the 2024 paper outlined the hazard concept"),
      faces=[(34, "what the hazard rate is OF", "him"), (41, "a third term besides external and internal", "him"),
             (59, "biotic hazard rate generalizes hazard of death", "him"), (86, "implies the Departure Point, not biconditional", "him"),
             (189, "the Golden Point lowers the total", "him"), (239, "one large unit term washes out the rest", "him")]),
 dict(id="ext", strand=0, name="External hazard", slot="2024",
      held=("2024", "his", "E95", "E95 (2024 outline); E158 'my original idea behind external and internal hazard rates'"),
      faces=[(1, "B: n exponentials of Brownian motion, added", "him"), (9, "crest channel B/(1+e^x), logistic", "him"),
             (178, "background hazard in Nexic doomsday pacing", "him"), (242, "sech^2(x) replaces the logistic", "dropped"),
             (256, "product of sech^2(x_j) over j", "him")]),
 dict(id="int", strand=0, name="Internal hazard, technoanatomy", slot="2021-22",
      held=("2021 or 2022", "his", "E226", "E226; E16 'my classic thought experiment'; E158 'my original idea'"),
      faces=[(1, "anatomy, with a sign", "him"), (9, "trough channel; rho; waiting room k", "him"), (13, "named technoanatomy", "him"),
             (16, "not turning technostrength back on itself", "him"), (19, "net anatomy, a sum of exponentials", "him"),
             (181, "lanes", "him"), (184, "Gamma_eff b^x", "him"), (238, "sinh^2(x/tau) replaces the sign", "dropped"),
             (256, "sum of sinh^2(x_j/tau_j)", "him")]),
 dict(id="sq", strand=0, name="Square-cube law", slot="rec",
      held=("Jul 31", "record", "E1", "E1: the names are 'a play on the square-cube law for giants'"),
      faces=[(1, "the names strength and anatomy", "him"), (13, "an elephant-sized ant", "him"), (16, "scaled to a galaxy, it collapses", "him"),
             (197, "Miracleism's anti-fanaticism argument", "him"), (198, "Upscaling Theorem", "him"), (216, "the zero mark shifts with scale", "him")]),
 dict(id="sch", strand=0, name="Schedule, the third hazard term", slot="rec",
      held=("before E41", "his", "E41", "E41: 'brought back a whole other thing for me that I forgot to mention until now'; moderate: in view at E1"),
      faces=[(41, "Schedule", "him"), (43, "completing it stops x decaying", "him"), (48, "internal danger as schedule events", "him"),
             (50, "derives HCEH", "reply"), (98, "Golden causality IS this term", "him"), (131, "prerequisites to the Golden Point", "him"),
             (246, "'itinerary thing'", "him"), (248, "a chimpanzee graph decays", "him")]),
 dict(id="lin", strand=0, name="Lindy effect", slot="pre",
      held=("when x was first chosen", "his", "E245", "E245: 'in the first place'"),
      faces=[(71, "flukes amassed to q predict q^2", "him"), (198, "Aethic Lindy principle", "him"), (240, "trend survivorship", "him"),
             (249, "one premise gives Brownian x and the Lindy law", "reply"), (250, "pacing by Lindy filtering", "him")]),
 dict(id="adv", strand=0, name="Adversity, institutions", slot="2025-08",
      held=("Aug 2025", "his", "E19", "E19: 'my August 2025 principle'"),
      faces=[(19, "net adversivity sums to zero", "him"), (20, "balance theory; graph theory", "reply"), (22, "Heider term", "reply"),
             (183, "adversivity-like structure for lanes", "him"), (256, "the indices j as institutions", "him")]),
 # ---------------- the conditioning
 dict(id="gp", strand=1, name="Golden Point", slot="school",
      held=("grade school", "his", "E104", "E104: link to his grade-school doc"),
      faces=[(13, "event horizon; Golden Biosphere", "him"), (16, "no regress past that point", "him"), (26, "the program's conditioning, early 2021", "him"),
             (27, "a property of a biosphere", "him"), (70, "marks a new era", "him"), (225, "Golden Eon: why he chose 'Golden'", "him"),
             (226, "bounce back (2021 or 2022)", "him")]),
 dict(id="dp", strand=1, name="Departure Point", slot="2021",
      held=("2021", "his", "E26", "E26: the 2021 Continuity Principle, as he states it; E35 'classically'"),
      faces=[(34, "what the hazard is OF", "him"), (35, "human extinction, classically", "him"), (36, "implied, like a third-postulate label", "him"),
             (39, "a dichotomy with Aethic weights", "him"), (79, "Departure versus Golden, not death versus life", "him"),
             (187, "Paradox of Departures", "him"), (198, "a fixed-point object", "him")]),
 dict(id="acc", strand=1, name="Accordance Principle, retrocausal accordance", slot="2020",
      held=("2020", "his", "E26, E192", "E26 'by 2020'; retrocausal accordance E192 '2021 or early 2022'"),
      faces=[(25, "Alexander's plot armor", "him"), (26, "flukes summed into a weight-Aethus", "him"), (71, "retrocausal accordance", "him"),
             (162, "discharge", "him"), (191, "scoping your own Aethus", "him"), (194, "stat sheet", "him"), (210, "Alexander again", "him")]),
 dict(id="asy", strand=1, name="Asymptotic survival conditioning", slot="2021",
      held=("2021", "his", "E140", "E140: 'I decided in 2021'"),
      faces=[(1, "the survivorship asymptotic case, kept fixed", "him"), (24, "derives Optimation", "him"), (45, "the primitive conditioning", "him"), (87, "the Golden Aethus", "him"),
             (97, "implies the Golden Point", "him"), (141, "a threshold in survival time", "him"), (185, "the Golden Axiom", "him"),
             (186, "deduces Nexic reasoning's deductions", "him"), (189, "his intuitive theorem", "him")]),
 dict(id="con", strand=1, name="Continuity Principle", slot="2021",
      held=("2021", "his", "E26", "E26"),
      faces=[(26, "our ancestors' fight is continuous with ours", "him"), (28, "humans not privileged", "him"),
             (48, "internal danger as schedule events", "him"), (70, "against an Anthropocene boundary", "him"),
             (225, "against the technosphere", "him")]),
 dict(id="rw", strand=1, name="Route World", slot="rec",
      held=("Aug 5", "record", "E45", "E45: the extrapolation principle; named E69"),
      faces=[(45, "the extrapolation principle", "him"), (69, "named; Golden Optimation", "him"), (71, "credence", "him"),
             (78, "the mattering residue", "him"), (102, "a test: Mimas", "him"), (186, "by contradiction", "him")]),
 dict(id="nex", strand=1, name="Nexic reasoning, Optimation", slot="2021", outside=True,
      held=("2021", "outside", "E130", "E130: built in 2021; the Nexic papers"),
      faces=[(24, "Optimation", "him"), (32, "joint optimization; the coal example", "reply"), (42, "'internal danger'", "him"),
             (50, "Optimal Earth conjecture", "him"), (82, "finale paradox, the relay", "him"), (83, "Dark Era", "him"),
             (136, "prerequisite attributes", "him"), (196, "the coal example dropped", "dropped")]),
 # ---------------- meaning and ethics
 dict(id="mir", strand=2, name="Miracleism", slot="2019",
      held=("2019", "his", "E156", "E156: 'in 2019 when I coined'"),
      faces=[(89, "the introduction's plotline, since Aug 2", "him"), (89, "After Virtue", "reply"), (91, "humanity is not yet self-aware", "him"),
             (101, "named; Miracles the source of meaning", "him"), (107, "a greater cause by deduction", "him"),
             (197, "anti-fanaticism", "him"), (203, "a low-pressure area", "him")]),
 dict(id="eth", strand=2, name="Golden ethics", slot="rec",
      held=("Aug 6", "record", "E53", "E53"),
      faces=[(53, "Golden obligation", "him"), (54, "Golden Tendency", "him"), (56, "automorality", "him"), (144, "procedural meaning", "him"),
             (152, "the 'moral predicates' line", "reply"), (154, "faculty-denial fallacy", "him"), (165, "biotic evil", "him")]),
 # ---------------- minds and achievement
 dict(id="psy", strand=3, name="Psychaethus, submind", slot="2026-01",
      held=("Jan 2026", "his", "E63, E65", "E63, E65: 'the January entry'"),
      faces=[(57, "psychaethus", "him"), (59, "biotic hazard rate", "him"), (65, "awareness; consciousness as correction flux", "him"),
             (120, "moved into Golden reasoning", "him"), (200, "submind; association graph", "him")]),
 dict(id="seq", strand=3, name="Task-humans, sequential achievement", slot="2026-03", outside=True,
      held=("Mar 2026", "outside", "chunk 2", "the howlong thread (chunk 2); E95, E201"),
      faces=[(26, "task-object", "him"), (161, "task-human", "him"), (172, "two regimes, from a reply's twist", "reply"),
             (176, "potential energy", "him"), (201, "low-pressure region (note of Oct 5)", "him"), (215, "classroom n", "him")]),
 # ---------------- Aethic reasoning
 dict(id="aet", strand=4, name="Aethic reasoning", slot="2023-05", outside=True,
      held=("May 2023", "outside", "E83", "E83: 'I developed Aethic reasoning by May 2023'"),
      faces=[(36, "third postulate", "him"), (78, "Departure as two-generation invalidity", "him"), (185, "parent Aethus, first postulate", "him"),
             (194, "quotient attribute", "him"), (264, "validity equivalence up to positive scale", "him"), (266, "phi sharing formula", "reply")]),
]

# edges: (from, to, kind, entries, label)
# kinds: depends (solid), of (solid, open head), held-strong / held-moderate (dashed), reply (blue), across (dotted)
E = [
 ("sch", "x", "depends", "41, 43", "stops x decaying"),
 ("sch", "x", "held-moderate", "1, 41, 43", "E1's decay slot"),
 ("lin", "x", "held-strong", "245, 249", "chosen for Lindy"),
 ("asy", "x", "held-strong", "1, 24", "what I have in store"),
 ("ext", "tot", "depends", "41, 189", "term"),
 ("int", "tot", "depends", "41, 189", "term"),
 ("sch", "tot", "depends", "41, 189", "third term"),
 ("tot", "dp", "of", "34, 86", "hazard OF"),
 ("sq", "int", "depends", "13, 16, 216", "collapse at scale"),
 ("adv", "int", "depends", "183, 256", "j = institutions"),
 ("acc", "sch", "depends", "98", "IS that third term"),
 ("con", "sch", "depends", "48", "schedule events"),
 ("con", "dp", "depends", "26", "the same fight"),
 ("asy", "gp", "depends", "97, 189", "implies it"),
 ("gp", "tot", "depends", "189", "lowers it"),
 ("gp", "x", "depends", "16", "fitted to a point of no regress"),
 ("acc", "gp", "depends", "25", "a second leg"),
 ("asy", "nex", "depends", "186", "deduces its deductions"),
 ("nex", "asy", "depends", "136, 140", "space travel argument"),
 ("asy", "nex", "held-strong", "82", "finale designed as relay"),
 ("asy", "rw", "depends", "186", "by contradiction"),
 ("sch", "nex", "reply", "50", "derives HCEH"),
 ("sch", "nex", "across", "42", "Nexic internal danger"),
 ("ext", "nex", "across", "178", "doomsday pacing"),
 ("dp", "aet", "depends", "36, 78, 86", "third postulate"),
 ("asy", "aet", "depends", "185", "parent Aethus"),
 ("gp", "mir", "depends", "101", "actualizes meaning"),
 ("sq", "mir", "depends", "197", "anti-fanaticism"),
 ("seq", "mir", "depends", "203", "low-pressure area"),
 ("rw", "eth", "depends", "78", "mattering residue"),
 ("psy", "tot", "depends", "59", "biotic hazard rate"),
 ("aet", "@evidence", "across", "264", "third tier"),
 ("seq", "@howlong", "across", "200, 201, 215", ""),
]
MARGIN = {"@evidence": "evidence.tex\n(Theorem 2, third tier)", "@howlong": "the howlong paper\n(chunk 2)"}

if __name__ == "__main__":
    ids = {n["id"] for n in N}
    for a, b, *_ in E:
        assert a in ids and (b in ids or b in MARGIN), (a, b)
    json.dump({"strands": STRANDS, "nodes": N, "margin": MARGIN,
               "edges": [dict(zip(("from", "to", "kind", "entries", "label"), e)) for e in E]},
              open("graph.json", "w"), indent=1, ensure_ascii=False)
    print(len(N), "nodes;", sum(len(n["faces"]) for n in N), "faces;", len(E), "edges")

# ---------------- Figure 2 (lanes): lane order, pre-record positions, and the held-in-view arcs drawn back in time
LANES = ["gp", "acc", "con", "asy", "nex", "rw", "dp", "tot", "ext", "int", "sch", "x", "lin", "sq", "adv", "mir", "eth", "psy", "seq", "aet"]
PRE = {"school": 0.35, "2019": 1, "2020": 2, "2021": 3, "2021-22": 3.5, "2023-05": 5.4, "2024": 6, "2025-08": 7.6,
       "2026-01": 8.0, "2026-03": 8.2, "pre": 8.55}
# (from lane, evidence entry, to lane, where on the to lane: an entry number or a pre-record slot, grade)
ARCS = [("asy", 24, "x", 1, "strong"), ("lin", 245, "x", 1, "strong"), ("sch", 43, "x", 1, "moderate"), ("asy", 82, "nex", "pre", "strong")]
if __name__ == "__main__":
    d = json.load(open("graph.json"))
    d.update(lanes=LANES, pre=PRE, arcs=ARCS)
    json.dump(d, open("graph.json", "w"), indent=1, ensure_ascii=False)
    assert sorted(LANES) == sorted(n["id"] for n in N)
