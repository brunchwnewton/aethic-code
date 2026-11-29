# Check every quotation in reading.md against its source: the log (prompts_deposit.md), the chat log (prov/chats.jsonl: the
# replies and the prompts as sent), his glossary (data/glossary/versions.json), the scrapbin (sources/scrapbin), the transcripts
# of his 2023 videos (data/videos_2023.json, which must carry "as transcribed" in the same sentence), or the web extracts, which
# cannot be checked here and must carry "as extracted" in the same sentence.
# usage: python3 scripts/verify_quotes.py [reading.md]
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "reading.md"), encoding="utf-8").read()
def norm(s):
    s = s.replace("\u00a0", " ")
    return re.sub(r"\s+", " ", s).strip()
def clean(b):
    return norm(re.sub(r"\\([!*_#\[\]()\-+.`>|~])", r"\1", b))
dep = open(os.path.join(ROOT, "prompts_deposit.md"), encoding="utf-8").read()
LOG = {}
for part in re.split(r"(?m)^## E(?=\d+ · )", dep)[1:]:
    n, _, rest = part.partition(" · ")
    LOG[int(n)] = clean(rest.split("\n", 1)[1] if "\n" in rest else "")
SB = {v: norm(open(os.path.join(ROOT, "sources", "scrapbin", "Golden_Reasoning_scrapbin__v%d.tex" % v), encoding="utf-8").read()) for v in (1, 2, 3, 4)}
GL = []
for v in json.load(open(os.path.join(ROOT, "data", "glossary", "versions.json"), encoding="utf-8")):
    for rows in v["sheets"].values():
        for r in rows:
            GL.append(norm(" ".join(r)))
GL = "\n".join(sorted(set(GL)))
CH = [norm(json.loads(l).get("text") or "") for l in open(os.path.join(ROOT, "prov", "chats.jsonl"), encoding="utf-8") if l.strip()]
VID = {v["upload_date"]: [] for v in json.load(open(os.path.join(ROOT, "data", "videos_2023.json"), encoding="utf-8"))["videos"]}
for v in json.load(open(os.path.join(ROOT, "data", "videos_2023.json"), encoding="utf-8"))["videos"]:
    VID[v["upload_date"]].append(norm(" ".join(p["text"] for p in v["paragraphs"])))
WEB = ["basically my independent version of the Great Filter", "inversely proportional to life expectancy",
       "Background External Departure Danger", "the skill of a biosphere in preventing its own Departure Point is inversely proportional to its hazard function",
       "an internal, and an external", "the background hazard function of the external Departure Point", "Miracleist study",
       "only some of them were miraculous and had their dinosaurs wiped out",
       "So either we just happened to be in this section against all the odds, or we had to be in this section",
       "a high chance that we got into it by destiny", "Dinosaur Miracle Followup",
       "Rewording of Theorem originally proposed June 9, 2020, 11:41 AM EST", "Danger is the derivative of Risk with respect to time.",
       "Rebetary to the optimality of the Miracle", "the negative logarithmic derivative of chance of Survival",
       "the Doomsday-Departure Background Danger", "Anything External Departure Point related, ranging from an asteroid, to a gamma ray burst",
       "the Golden Point internal-danger acting as an exponential decrease", "there exists, like, a perfect time for a Miracle to occur",
       "What are the odds of the Golden Point if you miss the perfect time for a Miracle to happen?",
       "revisit my original Dark Era Theorem from 2020", "any danger curve whose area from one point through infinity is FINITE",
       "the remaining path to the Golden Point is near-Optimal with respect to this very moment as a starting point",
       "I didn’t just discover the Dark Era in 2020 using the Optimal Earth Conjecture",
       "Evolution actually has a buddy partner force which points backwards in time",
       "furthering the pursuit to bring about the Golden Point is something that a person ought to do",
       "the Aurutance of the high decision minus the Aurutance of the low decision",
       "the set of all possible things which are Rebetary", "which scenario is most eligible to generate me?"]
body = R.split("## Sources")[0]
spans = [(m.start(), m.group(1)) for m in re.finditer(r'"([^"\n]{3,}?)"', body)]
covered = [(m.start(), m.end()) for m in re.finditer(r'"([^"\n]{3,}?)"', body)]
for m in re.finditer(r"“([^”\n]{3,}?)”", body):
    if not any(a <= m.start() < b for a, b in covered):
        spans.append((m.start(), m.group(1)))
bad, kinds = 0, {}
for pos, q in sorted(spans):
    qn = norm(q)
    if qn.startswith("![") or len(qn) < 4:
        continue
    where = ["E%d" % n for n, t in LOG.items() if qn in t]
    where += ["v%d" % v for v, t in SB.items() if qn in t]
    if qn in GL:
        where.append("glossary")
    if any(qn in t for t in CH):
        where.append("chat log")
    sent = body[max(0, body.rfind("\n", 0, pos)):body.find("\n", pos)]
    if not where and any(qn in t for ts in VID.values() for t in ts):
        if "as transcribed" not in sent:
            bad += 1; print("NOT MARKED as transcribed:", qn[:100]); continue
        where = ["video (as transcribed)"]
    if not where:
        if any(qn in w or w in qn for w in WEB) and "as extracted" in sent:
            where = ["web (as extracted)"]
        else:
            bad += 1
            print("NOT FOUND:", qn[:110]); continue
    for w in where:
        kinds[w if not w.startswith("E") else "log"] = kinds.get(w if not w.startswith("E") else "log", 0) + 1
    tail = body[pos:pos + len(q) + 40]
    cite = re.search(r"\(E(\d+)", tail)
    if cite and "E%s" % cite.group(1) not in where and not any(w.startswith(("v", "web", "glossary", "chat")) for w in where):
        bad += 1; print("MISCITED: cited E%s, found in %s: %s" % (cite.group(1), where[:4], qn[:80]))
print(len(spans), "quotations checked;", bad, "problems;", "found in:", dict(sorted(kinds.items())))
