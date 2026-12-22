# data/first_use_search.csv: the first place each term of the program stands in each kind of source: his four journal files, his log,
# what he typed to Claude, Claude's replies (with the text of tool calls), and text he pasted or attached, in every conversation of
# his Claude export. These are pattern hits. data/first_use.csv is the table read from them, by hand: a hit in another sense of the
# word, or in pasted text of his own, is set aside there, and dated sources outside the search (videos, papers) are added.
# usage (from the chunk folder):
#   python3 scripts/first_use.py --export conversations-000.zip --log LOG.md --journal FILE1.docx FILE2.docx FILE3.docx FILE4.docx
# The export and the log as he keeps it are private; the log's public form is prompts_deposit.md. Standard library only.
import argparse
import csv
import datetime as dt
import html
import json
import os
import re
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TERMS = [
    ("active space", r"\bactive space"),
    ("Hopf fibration", r"\bhopf"),
    ("Koide relation", r"\bkoide"),
    ("centrade", r"\bcentrades?\b"),
    ("centron", r"\bcentrons?\b"),
    ("rotrade", r"\brotrad"),
    ("galaxies as our own light around a 3-sphere", r"same galaxy at two|own galaxy-shaped|wrapping around the 3-sphere"),
    ("Kerr-Newman", r"kerr[-–— ]newman"),
    ("opposite points of the 3-sphere as one", r"opposite points on a 3-sphere|space of lines passing|RP\^?3|\\mathbb\{RP\}\^3"),
    ("spaciousness", r"\bspacious"),
    ("Boltzmannian space", r"boltzmannian[- ](space|like)"),
    ("order-three counterpart of gravity", r"order[- ]three analogue|order 3 counterpart|3-verse"),
    ("ortho-middle space", r"ortho[-–—]middle"),
    ("bi-electromagnetism", r"\bbi-?electromagnet"),
    ("reflectron", r"\breflectron"),
    ("non-alignability", r"non[-–—]?alignab"),
    ("lanes", r"\blanes?\b"),
    ("closing-block", r"closing[-–— ]block"),
    ("Bargmann", r"\bbargmann"),
    ("gnomonic projection", r"\bgnomonic"),
    ("SU(2,1)", r"SU\(2, ?1\)"),
    ("Schur complement", r"\bschur[- ]complement"),
    ("Weinberg angle", r"\bweinberg angle"),
    ("Heisenberg group", r"heisenberg group|nilmanifold"),
    ("Dirac completion", r"\bdirac completion"),
    ("complex hyperbolic geometry", r"complex hyperbolic"),
    ("dark port", r"\bdark port"),
    ("cubic form", r"\bcubic (form\b|norm\b)|trace of cube|\bcubic\b[^.]{0,40}\bdeterminant|determinant[^.]{0,30}\bcubic\b"),
]
KINDS = ["journal", "log", "typed to Claude", "Claude reply", "pasted or attached"]
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
HEAD = re.compile(r"(?:([A-Z][a-z]{2})[a-z]* (\d+), (20\d\d),? )?(\d+):(\d+) ([AP]M)")
LOGHEAD = re.compile(r"(\d+):(\d+) ([AP]M), (\w{3})\w* (\d+), (2026)")
ap = argparse.ArgumentParser()
ap.add_argument("--export", required=True)
ap.add_argument("--log", required=True)
ap.add_argument("--journal", nargs="+", required=True)
a = ap.parse_args()
RX = [(n, re.compile(p, re.I)) for n, p in TERMS]
best = {}


def utc(y, mo, d, h, mi):
    t = dt.datetime(y, mo, d, h, mi)
    summer = [(dt.datetime(2024, 3, 10, 2), dt.datetime(2024, 11, 3, 2)), (dt.datetime(2025, 3, 9, 2), dt.datetime(2025, 11, 2, 2)), (dt.datetime(2026, 3, 8, 2), dt.datetime(2026, 11, 1, 2))]
    return (t + dt.timedelta(hours=4 if any(x <= t < y2 for x, y2 in summer) else 5)).strftime("%Y-%m-%dT%H:%M:%SZ")


def look(kind, when, where, text):
    for n, rx in RX:
        if (n, kind) in best and best[(n, kind)][0] <= when:
            continue
        m = rx.search(text)
        if m:
            words = re.sub(r"\s+", " ", text[max(0, m.start() - 50):m.end() + 50]).strip()
            best[(n, kind)] = (when, where, words if kind in ("journal", "log") else "")


for number, path in enumerate(a.journal, 1):
    xml = zipfile.ZipFile(path).read("word/document.xml").decode("utf-8")
    day = when = None
    title = ""
    for p in re.findall(r"<w:p[ >].*?</w:p>", xml, re.S):
        style = re.search(r'<w:pStyle w:val="([^"]+)"', p)
        text = re.sub("[\u00a0\u202f\u2009\u2007]", " ", html.unescape("".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", p))))
        if style and style.group(1) == "Heading2":  # a section title goes with the entry that follows it
            title = text
            continue
        if style and style.group(1) == "Heading3":
            m = HEAD.search(text)
            if not m:
                assert not text.strip(), text
                continue
            if m.group(1):
                day = (int(m.group(3)), MONTHS.index(m.group(1)) + 1, int(m.group(2)))
            when = utc(*day, int(m.group(4)) % 12 + (12 if m.group(6) == "PM" else 0), int(m.group(5)))
            look("journal", when, "journal file %d" % number, title)
            title = ""
        elif when:
            look("journal", when, "journal file %d" % number, text)

X = {x["entry"]: x for x in csv.DictReader(open(os.path.join(ROOT, "prov", "log_crosswalk.csv"), encoding="utf-8"))}
last = "2026-09-01T00:00:00Z"
for i, part in enumerate(re.split(r"(?m)^## ", open(a.log, encoding="utf-8").read())[1:], 1):
    head, _, text = part.partition("\n")
    m = LOGHEAD.search(head)
    if m:
        last = utc(2026, MONTHS.index(m[4]) + 1, int(m[5]), int(m[1]) % 12 + (12 if m[3] == "PM" else 0), int(m[2]))
    else:
        last = X["E%d" % i]["time"] or last
    look("log", last, head.split(",")[0].strip(), text.replace("\\", ""))


def conversations(path):
    """The conversations of the export one at a time: the file is too large to load whole."""
    import codecs
    z = zipfile.ZipFile(path)
    name = [n for n in z.namelist() if n.endswith("conversations.json")][0]
    dec, dc, buf, begun = json.JSONDecoder(), codecs.getincrementaldecoder("utf-8")(), "", False
    with z.open(name) as f:
        while True:
            block = f.read(1 << 22)
            buf += dc.decode(block, not block)
            if not begun:
                buf, begun = buf[buf.index("[") + 1:], True
            pos = 0
            while True:
                while pos < len(buf) and buf[pos] in " \r\n\t,":
                    pos += 1
                if pos >= len(buf) or buf[pos] == "]":
                    break
                try:
                    c, pos = dec.raw_decode(buf, pos)
                except ValueError:
                    break
                yield c
            buf = buf[pos:]
            if not block:
                return


for c in conversations(a.export):
    where = "conversation " + c["uuid"][:8]
    for m in c.get("chat_messages") or []:
        when = m["created_at"][:19] + "Z"
        blocks = [b for b in (m.get("content") or []) if isinstance(b, dict)]
        text = "\n".join(b.get("text") or "" for b in blocks if b.get("type") == "text")
        if m["sender"] == "human":
            look("typed to Claude", when, where, text)
            for x in m.get("attachments") or []:
                look("pasted or attached", when, where, x.get("extracted_content") or "")
        else:
            calls = "\n".join(json.dumps(b.get("input"), ensure_ascii=False) for b in blocks if b.get("type") == "tool_use")
            look("Claude reply", when, where, text + "\n" + calls)

with open(os.path.join(ROOT, "data", "first_use_search.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["term", "pattern", "kind_of_source", "first_utc", "where", "words_around_it"])
    for n, p in TERMS:
        for k in KINDS:
            if (n, k) in best:
                w.writerow([n, p, k, *best[(n, k)]])
print(len(TERMS), "terms,", len(best), "first places")
