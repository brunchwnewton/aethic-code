# The author's dated writings before the record, as they bear on chunk 3's nodes.
# Web sources were read on Nov 28, 2026 through a text extraction (WebFetch); scrapbin files and the glossary's saved versions are
# local copies he attached that day.
import datetime


def dy(s):
    """A date as a decimal year, for Figure 2."""
    d = datetime.date.fromisoformat(s)
    a, b = datetime.date(d.year, 1, 1), datetime.date(d.year + 1, 1, 1)
    return round(d.year + (d - a).days / (b - a).days, 3)


SOURCES = {
 "GD": dict(short="Google Doc", title="Dinosaur Miracle Followup (a video script, a Google Doc)",
            url="https://docs.google.com/document/d/1IZV0cc4ZzykAlFZjk0S2M7wysmrNQK8n7GPjUjlRt64/edit?usp=sharing",
            written="June 9, 2020: begun at 11:00 AM, the passage posing the choice written by 11:41 AM; last edited October 5, 2020 "
                    "(its version history, in a screenshot he attached Nov 28, 2026); its text read that day through a text extraction"),
 "DR": dict(short="Drive record", title="his Google Drive activity record: a folder named Miracleism created",
            written="May 25, 2019, 7:28:37 AM (a screenshot he attached Nov 28, 2026)"),
 "YT": dict(short="videos", title="his videos, with transcripts (youtube_pre_2026.json, from his site, aethic-code/data/)",
            written="upload dates: the talk Does the Aethus Solve the Fermi Paradox? (October 19, 2023, as YouTube shows it; the record "
                    "gives October 20) and the Accordance Principle Series (November 4, 2023); transcripts by speech recognition, lexicon repaired; record attached Nov 28, 2026"),
 "GL": dict(short="glossary", title="Ajax Terms Glossary (a Google Sheet), 32 saved versions",
            written="December 8, 2021 to June 3, 2022, each version stamped by Google Sheets' version history; exported versions attached Nov 28, 2026"),
 "GI": dict(short="grade-school ideas page", title="Ajax's Math Ideas (his grade-school ideas page)",
            url="https://aethus.org/aethic-code/history/ajax-grade-school-ideas.html",
            written="around the end of 2021, by his account; its last entry (April 15, 2022) was added later"),
 "FJ": dict(short="journal", title="Foundational Journal Entries",
            url="https://aethus.org/aethic-code/development/journals/FoundationalJournalEntries/index.html",
            written="dated entries from March 2021 to July 2023, read in full on Nov 28, 2026 through a text extraction"),
 "GS": dict(short="Golden Science", title="Golden Science",
            url="https://aethus.org/aethic-code/history/GoldenScience_Nov2022.pdf",
            written="2022 (the title page, as extracted, reads August 2022; the file name says Nov 2022)"),
 "SB2": dict(short="scrapbin v2", title="Golden_Reasoning_scrapbin__v2.tex", md5="42825474240438d981f23abde2d35420",
             written="undated; between May 2023 (it uses his Aethic terms) and the record (it calls Nexic reasoning 'Nexusive', a name the record never uses)"),
 "SB3": dict(short="scrapbin v3", title="Golden_Reasoning_scrapbin__v3.tex", md5="2e96fbcc29e3e78f996b4f1294257076",
             written="undated; same span as v2 (it also says 'Nexusive')"),
 "SB1": dict(short="scrapbin v1", title="Golden_Reasoning_scrapbin__v1.tex", md5="dc6f8c34963f7b2a63d782731e1e73ab",
             written="assembled August 1, 2026; holds the model sections drafted with Claude, and quotes his journal entry of July 23, 2023"),
 "SB4": dict(short="scrapbin v4", title="Golden_Reasoning_scrapbin__v4.tex", md5="533fb1c56957302d91aa75dcb0e590fd",
             written="2026, at least in part after August 17 (it uses 'Route World', which the record names that day, E69)"),
}
SB_SPAN = (2023.40, 2026.57)   # where an undated v2 or v3 passage can sit
SB_AT = 2024.9                 # where Figure 2 draws them, inside that span (hollow markers)

# outside faces: node -> [(date as a decimal year, source, label)]
PRE = {
 "gp":  [(dy("2021-12-08"), "GL", "glossary: Golden Point, Golden Trek, Golden Mission"), (2021.04, "GI", "defined, mid-January 2021"), (2022.60, "GS", "defined; Golden Biospheres; a horizon"),
         (SB_AT, "SB2", "Philosophical, Proactive, Expected Golden Point")],
 "dp":  [(dy("2021-12-19"), "GL", "glossary: Departure Point, against the Golden Point"), (2021.62, "GI", "named, mid-August 2021"), (2022.60, "GS", "defined; internal and external kinds"),
         (SB_AT, "SB2", "the inevitability of destruction; Departric Dichotomy Theorem")],
 "tot": [(dy("2021-05-29"), "FJ", "danger, the time derivative of risk (May 29, 2021)"), (dy("2021-12-08"), "GL", "glossary: Danger, μ = R′/(1 − R); Goodness to Progress"), (2021.12, "GI", "danger as risk over time, Feb 2021"), (2021.41, "GI", "danger inversely proportional to life expectancy"),
         (2022.53, "FJ", "danger, the log derivative of survival (Jul 12, 2022)"),
         (2022.60, "GS", "the hazard function of the Departure Point"), (SB_AT, "SB2", "Departric hazard rate; a random function")],
 "ext": [(dy("2022-02-09"), "FJ", "the Doomsday-Departure Background Danger, bounded (Feb 9, 2022)"), (dy("2022-03-03"), "FJ", "External Departure Points, asteroid to gamma ray burst (Mar 3, 2022)"), (dy("2021-12-12"), "GL", "glossary: Universal Doomsday Conjecture"), (2021.94, "FJ", "doomsday by a passing star (Dec 9, 2021)"), (dy("2022-03-12"), "FJ", "Background External Departure Danger (Mar 12, 2022)"),
         (2022.60, "GS", "background hazard of the external Departure Point"), (SB_AT, "SB2", "asteroids, supernovae, passing stars")],
 "int": [(dy("2022-01-12"), "FJ", "the Golden Point's internal danger, falling (Jan 12, 2022)"), (2022.60, "GS", "internal Departure Points"), (SB_AT, "SB2", "weaponry turned back; 'the Technoanatomy section'")],
 "x":   [(2021.75, "E226", "his 2021 or 2022 thought experiment")],
 "sq":  [(2023.56, "FJ", "square-cube analogue (Jul 23, 2023)")],
 "sch": [(dy("2022-01-06"), "FJ", "a perfect time for a Miracle to occur (Jan 6, 2022)"), (dy("2021-12-08"), "GL", "glossary: Prerequisite, Miracle; IMD; packaged prerequisites"), (2018.54, "GI", "Prerequisites, July 2018"), (2022.53, "FJ", "Nescecoin Built Golden Trek (Jul 12, 2022)"),
         (2022.60, "GS", "Prerequisite; Golden Trek; IMD"), (SB_AT, "SB2", "Aurutance, which brings it back at E41")],
 "lin": [(SB_AT, "SB2", "the Golden Tendency, a case of the Lindy effect")],
 "adv": [(2025.60, "E19", "his August 2025 principle")],
 "acc": [(dy("2021-09-18"), "FJ", "Rebetary to the optimality of the Miracle (Sep 18, 2021)"), (dy("2022-01-02"), "FJ", "which scenario is most eligible to generate me (Jan 2, 2022)"), (dy("2020-06-09"), "GD", "the asteroid branch by destiny, not chance"), (dy("2021-12-08"), "GL", "glossary: observer principles; Fluke, Fluekal Reference"), (2020.50, "E26", "by 2020, his account"), (2022.60, "GS", "a skew toward the time before the Golden Point"),
         (2023.35, "FJ", "'the accordance principle' (May 9, 2023)")],
 "asy": [(dy("2022-01-12"), "FJ", "immortality under exponentially falling danger (Jan 12, 2022)"), (dy("2022-02-07"), "FJ", "immortality iff danger's area to infinity is finite (Feb 7, 2022)"), (dy("2021-12-11"), "GL", "glossary: Golden conditioning; Sub-Golden Diminish; Immortal System"), (2021.50, "E140", "decided in 2021, his account"), (2022.60, "GS", "oneself in a random successful Golden Trek"),
         (SB_AT, "SB2", "Golden Filter; Golden Scores as survival limits")],
 "con": [(dy("2021-12-08"), "GL", "glossary: Auruman, Auruspective"), (2021.27, "GI", "the Soul Movie, April 2021"), (2022.60, "GS", "Auruman; 'we must choose to finish it'"),
         (SB_AT, "SB2", "at war with the Departure Point for billions of years")],
 "rw":  [(dy("2022-02-02"), "FJ", "Optimal Future Hypothesis (Feb 2, 2022)"), (dy("2021-12-08"), "GL", "glossary: Route, Optimal Route (earlier forms)"), (SB_AT, "SB2", "Golden Extrapolation")],
 "nex": [(dy("2022-05-22"), "FJ", "Optimation, a force pointing back in time (May 22, 2022)"), (dy("2022-06-08"), "FJ", "High Contrast Earth Hypothesis (Jun 8, 2022)"), (dy("2021-12-08"), "GL", "glossary: Optimality, Dark Era, Tenaxament, and 31 more"), (2021.12, "GI", "Dark Era danger, Feb 2021"), (2021.50, "GI", "Optimal Earth conjecture, mid-2021"),
         (2021.92, "FJ", "Fundamental Postulate of the Optimal (Dec 2, 2021)"), (2022.60, "GS", "Optimation; doomsday pacing")],
 "mir": [(dy("2019-05-25"), "DR", "a Drive folder named Miracleism"), (dy("2020-06-09"), "GD", "the Dinosaur Miracles (video script)"), (dy("2021-12-08"), "GL", "glossary: Miracle; Eventive Hierarchy; Dark Miracle"), (2018.54, "GI", "Miracles, July 2018"), (2019.50, "E156", "Miracleism coined, his account"),
         (2021.16, "FJ", "Monetary Value of a Miracle (Mar 1, 2021)"), (2022.60, "GS", "Miracle: a Prerequisite that is a Fluke")],
 "eth": [(dy("2022-01-11"), "FJ", "Golden Ethics (Jan 11, 2022)"), (dy("2022-01-26"), "FJ", "Golden Binary Weight: decisions by Aurutance (Jan 26, 2022)"), (2022.60, "GS", "Goodness: the probability of the Golden Point"), (SB_AT, "SB3", "Golden Obligation; automorality; Biotic Evil")],
 "psy": [(2026.00, "E63", "the January entry, his account")],
 "seq": [(2022.55, "FJ", "Task Human (Jul 22, 2022)"), (2022.60, "GS", "Task-Object"), (2026.20, "ch2", "the howlong thread, March 2026")],
 "aet": [(dy("2022-08-22"), "FJ", "the Ethus and the Anti-Ethus (Aug 22, 2022)"), (dy("2023-05-07"), "FJ", "parent and child Aethus (May 7, 2023)"), (dy("2021-12-08"), "GL", "glossary: Attribute, Attribute Set (earlier forms); Ethus"), (2022.60, "GS", "Attribute, Attribute Set"), (2023.03, "FJ", "the Ethus (Jan and Feb 2023)"), (2023.38, "FJ", "How I Found the Aethus (May 18, 2023)")],
}

# held from: the earliest dated evidence (when, how, cite)
HELD = {
 "gp": ("Jan 2021", "outside", "grade-school ideas page"), "dp": ("Aug 2021", "outside", "grade-school ideas page"),
 "tot": ("Feb 2021", "outside", "grade-school ideas page"), "ext": ("Dec 2021", "outside", "journal"),
 "int": ("Jan 2022", "outside", "journal; Golden Science"), "x": ("2021 or 2022", "his", "E226"),
 "sq": ("Jul 2023", "outside", "journal"), "sch": ("Jul 2018", "outside", "grade-school ideas page"),
 "lin": ("before the record", "outside", "scrapbin v2; E245"), "adv": ("Aug 2025", "his", "E19"),
 "acc": ("Jun 2020", "outside", "a Google Doc's version history; E26"), "asy": ("Dec 2021", "outside", "glossary; E140"),
 "con": ("Apr 2021", "outside", "grade-school ideas page"), "rw": ("Dec 2021", "outside", "glossary, an earlier form; named E69"),
 "nex": ("Feb 2021", "outside", "grade-school ideas page"), "mir": ("Jul 2018", "outside", "grade-school ideas page"),
 "eth": ("Jan 2022", "outside", "journal; Golden Science; scrapbin v3"), "psy": ("Jan 2026", "his", "E63, E65"),
 "seq": ("Jul 2022", "outside", "journal"), "aet": ("May 2023", "outside", "journal; E83"),
}

# his videos (records/youtube/youtube_pre_2026.json; data/videos_2023.json holds the four cited)
for _k, _items in {
    "dp":  [(dy("2023-10-19"), "YT", "the departure from continued optimization (talk, Oct 19, 2023)")],
    "ext": [(dy("2023-10-19"), "YT", "external Departure Point, a nonzero hazard rate (talk, Oct 19, 2023)")],
    "int": [(dy("2023-10-19"), "YT", "internal Departure Point, from within the biosphere (talk, Oct 19, 2023)")],
    "acc": [(dy("2023-10-19"), "YT", "the Accordance Principle, toward the Fermi Paradox (talk, Oct 19, 2023)"),
            (dy("2023-11-04"), "YT", "the Accordance Principle Series, three videos (Nov 4, 2023)")],
    "nex": [(dy("2023-10-19"), "YT", "Nexus, Dark Era, High Contrast Earth, Optimal Earth, Optimation (talk, Oct 19, 2023)")],
    "mir": [(dy("2023-10-19"), "YT", "two miracles of a planetary scale (talk, Oct 19, 2023)")],
}.items():
    PRE[_k] = PRE[_k] + _items
