# Build chunk 4's data from the video record, the PhilArchive archival history and the current paper.
# usage (from the chunk folder): python3 scripts/build_data.py
#   reads  ../../records/youtube/youtube_pre_2026.json, input/philarchive_archival_history.txt, input/1_Aethic_Reasoning.tex
#   writes data/videos.csv, data/term_counts.csv, data/transcripts.json, data/philarchive_versions.csv,
#          data/paper_definitions.json
import csv, hashlib, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOP = os.path.dirname(os.path.dirname(ROOT))
VIDEOS = os.path.join(TOP, "records", "youtube", "youtube_pre_2026.json")
HISTORY = os.path.join(ROOT, "input", "philarchive_archival_history.txt")
PAPER = os.path.join(ROOT, "input", "1_Aethic_Reasoning.tex")
READ = [1, 2, 3] + list(range(7, 28))      # the Aethus videos: 2023 presentations, the 2024 drafts, the 2025 talk
TERMS = [("stated attribute", r"\bstated[- ]attributes?\b"), ("blank", r"\bblanks?\b"), ("static Aethus", r"\bstatic (aethus|aethae|aethi|evis)\b"),
         ("retrieval", r"\bretriev\w*"), ("intersection", r"\bintersect\w*"), ("union", r"\bunions?\b"), ("invalid", r"\binvalid\b"),
         ("superposition", r"\bsuperpositions?\b"), ("pin", r"\bpins?\b")]
PTERMS = TERMS[:6] + [("pin", r"\bpins?\b"), ("filling", r"\bfillings?\b"), ("postulate", r"\bpostulates?\b"),
                      ("extrusion", r"\bextrusion\b"), ("Nexus", r"\bnex(us|ic)\b")]
EXCERPTS = [("The Set of Weighted Aethae as a Commutative Semiring, its opening",
             "We can show that the set of weighted Aethae is actually a commutative semiring", "for such a procedure"),
            ("His footnote on learning abstract algebra in a college class",
             "To be clear, I think the clear culprit of this subtle forgetting", "which is multiplication in the commutative ring")]
DEFS = ["Pin", "Attribute", "State", "Representation", "Aethus", "Grades of blankness", "Retrieval", "Aethic Contradiction",
        "Invalid Aethus", "The meet", "The join", "The dichotomy, decomposition form"]


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def plain(tex):
    s = re.sub(r"\\label\{[^}]*\}", "", tex)
    s = re.sub(r"\\(emph|textit|textbf|mathrm)\{([^{}]*)\}", r"\2", s)
    s = re.sub(r"~?\\(ref|eqref)\{[^}]*\}", "", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def main():
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    vids = {v["number"]: v for v in json.load(open(VIDEOS, encoding="utf-8"))["videos"]}
    with open(os.path.join(ROOT, "data", "videos.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["number", "date", "title", "group", "listed", "duration", "words"])
        for n in READ:
            v = vids[n]
            w.writerow([n, v["upload_date"], v["title"], v.get("group") or "", "yes" if v["listed"] else "no", v["duration"],
                        sum(len(p["text"].split()) for p in v["transcript"]["paragraphs"])])
    with open(os.path.join(ROOT, "data", "term_counts.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["number", "date"] + [t for t, _ in TERMS])
        for n in READ:
            text = " ".join(p["text"] for p in vids[n]["transcript"]["paragraphs"])
            w.writerow([n, vids[n]["upload_date"]] + [len(re.findall(p, text, re.I)) for _, p in TERMS])
    out = {"source": "records/youtube/youtube_pre_2026.json", "sha256": sha(VIDEOS),
           "note": "transcripts by speech recognition (Whisper large-v3-turbo, lexicon repaired); upload dates",
           "videos": [dict([(k, vids[n][k]) for k in ("number", "upload_date", "title", "duration")],
                           paragraphs=[{"time": p["time"], "text": p["text"]} for p in vids[n]["transcript"]["paragraphs"]])
                      for n in READ]}
    json.dump(out, open(os.path.join(ROOT, "data", "transcripts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    rows = re.findall(r"Version (\d+)\s+Uploaded: (\d\d)/(\d\d)/(\d{4}), (\d\d:\d\d:\d\d) GMT\s+Format:\s+(\w+)(?:\s+Restored from v(\d+))?",
                      open(HISTORY, encoding="utf-8").read())
    with open(os.path.join(ROOT, "data", "philarchive_versions.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["version", "uploaded_utc", "format", "restored_from"])
        for v, mo, da, yr, hms, fmt, rest in rows:
            w.writerow([int(v), "%s-%s-%sT%sZ" % (yr, mo, da, hms), fmt, ("v" + rest) if rest else ""])
    lines = open(PAPER, encoding="utf-8").read().split("\n")
    defs = []
    for i, l in enumerate(lines):
        m = re.match(r"\s*\\begin\{(defin|proposition|theorem)\}\[([^\]]*)\]", l)
        if m and m.group(2) in DEFS and not any(d["name"] == m.group(2) for d in defs):
            j = i
            while "\\end{%s}" % m.group(1) not in lines[j]:
                j += 1
            body = "\n".join(x for x in lines[i:j + 1] if not x.lstrip().startswith("%"))
            body = re.sub(r"^\s*\\begin\{\w+\}\[[^\]]*\]", "", body)
            body = re.sub(r"\\end\{\w+\}\s*$", "", body)
            defs.append({"name": m.group(2), "kind": m.group(1), "lines": [i + 1, j + 1], "text": plain(body)})
    for name, start, end in EXCERPTS:                 # passages outside Section 3, from the live (uncommented) text
        k = next(i for i, l in enumerate(lines) if start in l and not l.lstrip().startswith("%"))
        seg = lines[k][lines[k].index(start):]
        seg = seg[:seg.index(end) + len(end)]
        defs.append({"name": name, "kind": "text", "lines": [k + 1, k + 1], "text": plain(seg.replace("``", '"').replace("''", '"'))})
    sec = next(i for i, l in enumerate(lines) if "\\subsubsection{Retrievals as Fillings}" in l)
    note = next(l for l in lines[sec:sec + 12] if l.startswith("\\noindent The 2024 presentation"))
    defs.append({"name": "Retrievals as Fillings (the paragraph after the definition)", "kind": "text",
                 "lines": [lines.index(note) + 1, lines.index(note) + 1], "text": plain(note.replace("\\noindent", ""))})
    json.dump({"source": "1_Aethic_Reasoning.tex (the current paper)", "sha256": sha(PAPER), "definitions": defs},
              open(os.path.join(ROOT, "data", "paper_definitions.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # the four paper versions he sent: sources/philarchive/vN.pdf, their text by pdftotext in sources/philarchive/text/vN.txt
    up = {int(v): "%s-%s-%sT%sZ" % (yr, mo, da, hms) for v, mo, da, yr, hms, fmt, rest in rows}
    pv = os.path.join(ROOT, "sources", "philarchive")
    ptext = {}
    with open(os.path.join(ROOT, "data", "paper_versions.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["version", "uploaded_utc", "pdf_created_utc", "pages", "words", "sha256"] + [t for t, _ in PTERMS])
        for n in (1, 7, 8, 9):
            pdf = os.path.join(pv, "v%d.pdf" % n)
            raw = open(pdf, "rb").read()
            m = re.search(rb"/CreationDate\s*\(D:(\d{4})(\d\d)(\d\d)(\d\d)(\d\d)(\d\d)", raw)
            created = "%s-%s-%sT%s:%s:%sZ" % tuple(x.decode() for x in m.groups())
            t = open(os.path.join(pv, "text", "v%d.txt" % n), encoding="utf-8").read()
            ptext[n] = t
            flat = re.sub(r"\s+", " ", t)
            w.writerow([n, up[n], created, t.count("\f"), len(t.split()), hashlib.sha256(raw).hexdigest()] +
                       [len(re.findall(p, flat, re.I)) for _, p in PTERMS])
    with open(os.path.join(ROOT, "data", "paper_headings.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["version", "page", "number", "heading"])
        for n, t in ptext.items():
            # a heading: its number alone on a line, its title on the next (pdftotext's default output)
            page = 1
            flatl = []
            for l in t.split("\n"):
                flatl.append((page, l))
                page += l.count("\f")
            for k in range(len(flatl) - 3):
                p, a = flatl[k]
                a = a.replace("\f", "").strip()
                if not re.fullmatch(r"\d+(?:\.\d+){1,3}", a):
                    continue
                b = next((x[1].replace("\f", "").strip() for x in flatl[k + 1:k + 4] if x[1].replace("\f", "").strip()), "")
                if re.fullmatch(r"[A-Z][^.]{2,85}", b) and len(b.split()) <= 12:
                    w.writerow([n, p, a, b])
    print("videos %d, versions %d, definitions %d, paper versions %d" % (len(READ), len(rows), len(defs), len(ptext)))


main()
