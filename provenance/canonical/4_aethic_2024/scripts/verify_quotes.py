# Check every quotation in reading.md against its source: the video transcripts (data/transcripts.json), the four paper
# versions' text (sources/philarchive/text/vN.txt, by pdftotext), the current paper's Section 3 (data/paper_definitions.json),
# or the archive's list of versions (input/philarchive_archival_history.txt, if present).
# usage (from the chunk folder): python3 scripts/verify_quotes.py [reading.md]
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def norm(s):
    s = s.replace(" ", " ").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("–", "-").replace("—", "-")
    return re.sub(r"\s+", " ", s).strip()


R = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "reading.md"), encoding="utf-8").read()
SRC = {}
for v in json.load(open(os.path.join(ROOT, "data", "transcripts.json"), encoding="utf-8"))["videos"]:
    SRC["video %d (%s)" % (v["number"], v["upload_date"])] = norm(" ".join(p["text"] for p in v["transcript"]["paragraphs"])) \
        if "transcript" in v else norm(" ".join(p["text"] for p in v["paragraphs"]))
for n in (1, 7, 8, 9):
    p = os.path.join(ROOT, "sources", "philarchive", "text", "v%d.txt" % n)
    if os.path.exists(p):
        SRC["v%d" % n] = norm(open(p, encoding="utf-8").read())
SRC["paper now"] = norm(" ".join(d["text"] for d in json.load(open(os.path.join(ROOT, "data", "paper_definitions.json"),
                                                                    encoding="utf-8"))["definitions"]))
h = os.path.join(ROOT, "input", "philarchive_archival_history.txt")
if os.path.exists(h):
    SRC["archive list"] = norm(open(h, encoding="utf-8").read())
body = R.split("## Sources")[0]
quotes = [m.group(1) for m in re.finditer(r'"([^"\n]*?)"', body) if len(m.group(1).strip()) >= 4]
bad, found = 0, {}
for q in quotes:
    qn = norm(q)
    where = [k for k, t in SRC.items() if qn in t]
    if not where:
        bad += 1
        print("NOT FOUND: " + q)
    for k in where[:1]:
        kind = "video" if k.startswith("video") else k
        found[kind] = found.get(kind, 0) + 1
print("%d quotations checked; %d problems; found in: %s" % (len(quotes), bad, found))
sys.exit(1 if bad else 0)
