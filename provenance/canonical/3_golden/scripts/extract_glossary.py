# The author's glossary (Google Sheets, "Ajax Terms Glossary"), 32 saved versions exported as .xlsx, Dec 8, 2021 to Jun 3, 2022.
# usage: python3 extract_glossary.py XLSX_FOLDER OUTDIR
# writes versions.json (every sheet of every version), term_history.json (when each entry first appears and when its definition
# changes) and glossary_graph.json (the entries of the last version, and an edge from an entry to each entry its definition names).
import datetime, json, os, re, sys
import openpyxl
src, out = sys.argv[1], sys.argv[2]
STAMP = re.compile(r"- (\w+ \d+, \d{4}), (\d+)_(\d\d)\s*([AP]M)\.xlsx$")   # the export puts U+202F before AM/PM
def stamp(fn):
    m = STAMP.search(fn); d, h, mi, ap = m.groups()
    return datetime.datetime.strptime(f"{d} {h}:{mi} {ap}", "%B %d, %Y %I:%M %p")
files = sorted((f for f in os.listdir(src) if f.endswith(".xlsx")), key=stamp)
V = []
for fn in files:
    wb = openpyxl.load_workbook(os.path.join(src, fn), data_only=True)
    sheets = {}
    for ws in wb.worksheets:
        rows = []
        for r in ws.iter_rows(values_only=True):
            cells = ["" if c is None else str(c).strip() for c in r]
            if any(cells): rows.append(cells)
        sheets[ws.title] = rows
    V.append({"stamp": stamp(fn).isoformat(), "file": fn, "sheets": sheets})
KIND = {"Sheet1": "term", "Terms": "term", "Tool Descriptions": "term", "Principles": "principle", "Tool Functions": "principle",
        "Translation Chart": "translation", "Eventive Hierarchy": "miracle"}
HEADER = {("Term", "Definition"), ("Principle", "Type"), ("Eventive Miracle", "Symbol")}
def entries(v):
    E = {}
    for sh, rows in v["sheets"].items():
        k = KIND[sh]
        for r in rows:
            if not r[0] or (r[0], r[1]) in HEADER: continue
            if k == "term": d = r[1]
            elif k == "principle": d = f"{r[1]} :: {r[2]}"
            elif k == "translation": d = r[1]
            else: d = f"{r[1]} :: {r[2]}"
            E[r[0]] = (k, d)
    return E
first, changes, gone, prev = {}, {}, {}, {}
for v in V:
    t = v["stamp"][:16]; E = entries(v)
    for n, (k, d) in E.items():
        key = f"{k} :: {n}"
        if key not in first: first[key] = t
        elif prev.get(key) != d: changes.setdefault(key, []).append(t)
        prev[key] = d
    for key in list(prev):
        if key.split(" :: ", 1)[1] not in E: gone.setdefault(key, t); prev.pop(key)
last = entries(V[-1])
names = sorted(last, key=len, reverse=True)
edges = []
for a, (k, d) in sorted(last.items()):
    text = d
    for b in names:                     # longest names first, each masked once found, so "Attribute Set" is not also "Attribute"
        if b == a: continue
        pat = re.compile(r"(?<![\w-])" + re.escape(b) + r"(?:s|es)?(?![\w-])")
        if pat.search(text):
            edges.append([a, b]); text = pat.sub(" ", text)
    # adjectives are uses of their entry: "Optimal", "Optimized", "Optimizing" of Optimality; "Miraculous" of Miracle
    for b, stem in (("Optimality", r"(?:Sub)?[Oo]ptim(?:al|iz|is)\w*"), ("Miracle", r"[Mm]iracul\w*")):
        if a != b and b in last and [a, b] not in edges and re.search(r"(?<![\w-])" + stem, text):
            edges.append([a, b])
json.dump(V, open(f"{out}/versions.json", "w"), ensure_ascii=False)
json.dump({"first": first, "changes": changes, "gone": gone}, open(f"{out}/term_history.json", "w"), ensure_ascii=False, indent=1)
json.dump({"entries": {n: list(last[n]) for n in sorted(last)}, "edges": sorted(edges)}, open(f"{out}/glossary_graph.json", "w"), ensure_ascii=False, indent=1)
print(len(V), "versions;", len(last), "entries;", len(edges), "edges")
