# The author's glossary, Dec 8, 2021 to Jun 3, 2022: data/glossary_history.csv, Figure 3 (its own term network, figures/glossary.*) and
# Figure 4 (its entries in the structures of chunk 3, figures/glossary_total.*). usage: python3 scripts/render_glossary.py
import csv, html, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from glossary_map import MAP, OPT_FAMILY, HIST_FAMILY, UNMAPPED, PHASES
out = os.path.join(ROOT, "figures"); D = os.path.join(ROOT, "data", "glossary")
V = json.load(open(os.path.join(D, "versions.json"), encoding="utf-8")); H = json.load(open(os.path.join(D, "term_history.json"), encoding="utf-8"))
GG = json.load(open(os.path.join(D, "glossary_graph.json"), encoding="utf-8")); T = json.load(open(os.path.join(ROOT, "data", "graph.json"), encoding="utf-8"))
E = GG["entries"]; EDGES = GG["edges"]
first = {k.split(" :: ", 1)[1]: v for k, v in H["first"].items()}
nchg = {k.split(" :: ", 1)[1]: len(v) for k, v in H["changes"].items()}
FONT = "DejaVu Sans"; INK, GRAY = "#222222", "#6b6b6b"
RAMP = ["#0f4a96", "#2370cd", "#6aabf1", "#9dc8f7", "#cce3fd"]          # reference sequential blue, earliest darkest
def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def contrast(a, b): la, lb = sorted((lum(a), lum(b)), reverse=True); return (la + 0.05) / (lb + 0.05)
TEXT = [("#ffffff" if contrast(c, "#ffffff") >= 4.5 else INK) for c in RAMP]
assert all(contrast(c, t) >= 4.5 for c, t in zip(RAMP, TEXT)), [round(contrast(c, t), 2) for c, t in zip(RAMP, TEXT)]
def phase(d):
    for i, (a, b, _) in enumerate(PHASES):
        if a <= d[:10] <= b: return i
    raise ValueError(d)
esc = lambda s: html.escape(s, quote=False)
nid = {n: "g%d" % i for i, n in enumerate(sorted(E))}
nodes = {n["id"]: n for n in T["nodes"]}
TINT = ["#fbe3c4", "#d7ecd9", "#ead9f2", "#fdf0b8", "#cfe8e6"]
def short_date(d):
    import datetime; x = datetime.datetime.fromisoformat(d); return x.strftime("%b %-d, %Y")

# ---------------------------------------------------------------- the history table
with open(os.path.join(ROOT, "data", "glossary_history.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["entry", "kind", "first saved version", "definition changes", "definition (June 3, 2022)", "structure of chunk 3", "relation"])
    for n in sorted(E, key=lambda n: (first[n], n)):
        m = MAP.get(n) or ([("nex", "face")] if n in OPT_FAMILY + HIST_FAMILY else [])
        w.writerow([n, E[n][0], first[n].replace("T", " "), nchg.get(n, 0), E[n][1],
                    "; ".join(nodes[s]["name"] for s, _ in m), "; ".join(r for _, r in m)])

# ---------------------------------------------------------------- G1: the glossary as a graph of its own
def node(n, sub=""):
    p = phase(first[n]); k = E[n][0]
    shape = {"term": "box", "principle": "note", "translation": "box", "miracle": "box"}[k]
    lab = f'<<FONT POINT-SIZE="10" COLOR="{TEXT[p]}"><B>{esc(n)}</B></FONT>'
    if k == "translation": lab += f'<BR/><FONT POINT-SIZE="8.5" COLOR="{TEXT[p]}">= {esc(E[n][1])}</FONT>'
    lab += f'<BR/><FONT POINT-SIZE="8" COLOR="{TEXT[p]}">{esc(short_date(first[n]))}</FONT>>'
    style = "filled,rounded" if shape == "box" else "filled"
    return f'  {nid[n]} [label={lab}, shape={shape}, style="{style}", fillcolor="{RAMP[p]}", color="{INK}", penwidth=0.8];'
L = ['digraph glossary {', f'  graph [rankdir=LR, splines=true, nodesep=0.12, ranksep=0.5, pad=0.3, fontname="{FONT}", labelloc=t, labeljust=l,',
     '    label=<<FONT POINT-SIZE="17"><B>His glossary, December 8, 2021 to June 3, 2022</B></FONT><BR ALIGN="LEFT"/>'
     f'<FONT POINT-SIZE="10.5" COLOR="{GRAY}">75 entries from 32 saved versions. An arrow runs from a term to each entry whose definition uses it; fill gives the version in which the entry first appears.</FONT><BR ALIGN="LEFT"/>>];',
     f'  node [fontname="{FONT}", margin="0.06,0.03"]; edge [color="#8a8a8a", arrowsize=0.55, penwidth=0.8];']
clusters = {"translation": "Translation Chart: his names and the standard ones", "miracle": "Eventive Hierarchy: the Miracles in order"}
for k, title in clusters.items():
    L.append(f'  subgraph cluster_{k} {{ label=<<B>{esc(title)}</B>>; fontsize=10; fontcolor="{GRAY}"; style="rounded,dashed"; color="#bdbdbd";')
    for n in E:
        if E[n][0] == k: L.append("  " + node(n))
    L.append("  }")
for n in E:
    if E[n][0] in ("term", "principle"): L.append(node(n))
order = ["Alpha Miracle", "Beta Miracle", "Gamma Miracle", "Delta Miracle", "Epsilon Miracle", "Dark Miracle", "Eta Miracle", "Theta Miracle"]
for a, b in zip(order, order[1:]): L.append(f'  {nid[a]} -> {nid[b]} [style=dotted, color="#bdbdbd", arrowhead=none];')
for a, b in EDGES: L.append(f"  {nid[b]} -> {nid[a]};")       # from the term used to the entry that uses it
leg = (f'<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="2" CELLPADDING="2"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>First saved version</B></TD></TR>'
       + "".join(f'<TR><TD BGCOLOR="{RAMP[i]}" WIDTH="22"> </TD><TD ALIGN="LEFT">{esc(lab)}</TD></TR>' for i, (_, _, lab) in enumerate(PHASES))
       + '<TR><TD ALIGN="LEFT">box</TD><TD ALIGN="LEFT">a term (Tool Descriptions)</TD></TR><TR><TD ALIGN="LEFT">note</TD><TD ALIGN="LEFT">a principle (Tool Functions)</TD></TR></TABLE>>')
L.append(f'  legend [shape=box, style="rounded", color="#bdbdbd", fontname="{FONT}", fontsize=9.5, label={leg}];')
L.append("}")
open(f"{out}/glossary.dot", "w").write("\n".join(L) + "\n")
for args in (["dot", "-Tsvg", f"{out}/glossary.dot", "-o", f"{out}/glossary.svg"],
             ["rsvg-convert", "-f", "pdf", "-o", f"{out}/glossary.pdf", f"{out}/glossary.svg"],
             ["rsvg-convert", "-f", "png", "-z", "2", "-o", f"{out}/glossary.png", f"{out}/glossary.svg"]):
    subprocess.run(args, check=True)

# ---------------------------------------------------------------- G2: the glossary in the structures of chunk 3
REL = {"same": dict(style="solid", penwidth="1.6"), "face": dict(style="solid", penwidth="1.0"), "precursor": dict(style="dashed", penwidth="1.0"),
       "repurposed": dict(style="dashed", penwidth="2.0")}
L = ['digraph glossary_total {', f'  graph [rankdir=LR, splines=true, nodesep=0.10, ranksep=1.6, pad=0.3, fontname="{FONT}", newrank=true, labelloc=t, labeljust=l,',
     '    label=<<FONT POINT-SIZE="17"><B>The glossary of 2021 in the structure of the Golden prompts</B></FONT><BR ALIGN="LEFT"/>'
     f'<FONT POINT-SIZE="10.5" COLOR="{GRAY}">Left: glossary entries by the version in which each first appears. Right: the 20 structures of the Golden prompts (2026), with the faces the glossary gives them.</FONT><BR ALIGN="LEFT"/>'
     f'<FONT POINT-SIZE="10.5" COLOR="{GRAY}">71 of the 75 entries are drawn; Mission, Linked, Rebetary and Positively-Linked are the general vocabulary the others are written in.</FONT><BR ALIGN="LEFT"/>>];',
     f'  node [fontname="{FONT}", margin="0.06,0.03"]; edge [color="{INK}", arrowsize=0.6];']
# structures ordered by the first glossary entry that reaches them, then the rest by strand; entries ordered by phase, then by that order
LATE_OPT = [n for n in OPT_FAMILY if phase(first[n]) >= 2]          # Suboptimality, Optimal Mission, Waste Route: entries of their own
MAP2 = dict(MAP, **{n: [("nex", "face")] for n in LATE_OPT})
FAMS = [("optfam", 1, "the rest of the Optimality vocabulary", [n for n in OPT_FAMILY if phase(first[n]) == 1]),
        ("histfam1", 1, "natural history: the Translation Chart and its terms", [n for n in HIST_FAMILY if phase(first[n]) == 1]),
        ("histfam2", 2, "natural history: the other Miracles, and the Dark Apocalypse", [n for n in HIST_FAMILY if phase(first[n]) == 2])]
assert sorted(x for f in FAMS for x in f[3]) + sorted(LATE_OPT) == sorted(OPT_FAMILY + HIST_FAMILY) or \
       sorted([x for f in FAMS for x in f[3]] + LATE_OPT) == sorted(OPT_FAMILY + HIST_FAMILY)
reach = {}
for n, tg in MAP2.items():
    for s_, _ in tg: reach[s_] = min(reach.get(s_, "9999"), first[n])
S_ORDER = sorted(reach, key=lambda s_: (reach[s_], [nd["id"] for nd in T["nodes"]].index(s_))) + [nd["id"] for nd in T["nodes"] if nd["id"] not in reach]
left = sorted(MAP2, key=lambda n: (phase(first[n]), min(S_ORDER.index(s_) for s_, _ in MAP2[n]), first[n], n))
HEAD = {}
for i, (_, _, lab) in enumerate(PHASES):
    members = [n for n in left if phase(first[n]) == i]
    fam = [(fid, title, names) for fid, ph, title, names in FAMS if ph == i]
    if not members and not fam: continue
    HEAD[i] = f"head{i}"   # a heading node in the column instead of a cluster, so that the column keeps its order
    L.append(f'  head{i} [shape=plaintext, margin="0,0.02", label=<<FONT POINT-SIZE="11" COLOR="{GRAY}"><B>{esc(lab)}</B></FONT>>];')
    for n in members:
        L.append(f'    {nid[n]} [shape=box, style="filled,rounded", fillcolor="{RAMP[i]}", label=<<FONT POINT-SIZE="10" COLOR="{TEXT[i]}">{esc(n)}</FONT>>];')
    for fid, title, names in fam:
        body = "<BR ALIGN=\"LEFT\"/>".join(esc(x) for x in names)
        L.append(f'    {fid} [shape=box, style="filled,rounded,dashed", fillcolor="#ffffff", label=<<FONT POINT-SIZE="9.5"><B>{esc(title)}</B></FONT><BR ALIGN="LEFT"/><FONT POINT-SIZE="8.5" COLOR="{GRAY}">{body}</FONT><BR ALIGN="LEFT"/>>];')
touched = {s for v in MAP2.values() for s, _ in v} | {"nex"}
for nd in T["nodes"]:
    s = nd["id"]; faded = s not in touched
    fill = TINT[nd["strand"]] if not faded else "#f4f4f4"
    col = INK if not faded else "#b0b0b0"
    cnt = sum(1 for v in MAP2.values() for t, _ in v if t == s) + (sum(len(f[3]) for f in FAMS) if s == "nex" else 0)
    sub = f"{cnt} glossary entries" if cnt else "no glossary entry"
    L.append(f'  s_{s} [shape=box, style="filled,rounded", fillcolor="{fill}", color="{col}", label=<<FONT POINT-SIZE="11.5" COLOR="{col}"><B>{esc(nd["name"])}</B></FONT><BR/><FONT POINT-SIZE="8.5" COLOR="{GRAY}">{sub}</FONT>>];')
L.append("  { rank=same; " + " ".join(f"s_{x};" for x in S_ORDER) + " }")
seq = []
for i in range(len(PHASES)):
    if i in HEAD: seq += [HEAD[i]]
    seq += [nid[n] for n in left if phase(first[n]) == i] + [fid for fid, ph, _, _ in FAMS if ph == i]
L.append("  { rank=same; " + " ".join(x + ";" for x in seq) + " }")
for a, b in zip(seq, seq[1:]): L.append(f"  {a} -> {b} [style=invis];")          # flat edges fix the order, earliest at the top
for a, b in zip(S_ORDER, S_ORDER[1:]): L.append(f"  s_{a} -> s_{b} [style=invis];")
for n, targets in MAP2.items():
    for s, r in targets:
        a = ", ".join(f'{k}="{v}"' for k, v in REL[r].items()); L.append(f"  {nid[n]} -> s_{s} [{a}];")
for fid, _, _, _ in FAMS: L.append(f'  {fid} -> s_nex [style="solid", penwidth="1.0"];')
leg = ('<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="2" CELLPADDING="2"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>Legend</B></TD></TR>'
       '<TR><TD ALIGN="LEFT">━━▶</TD><TD ALIGN="LEFT">the same structure, same name</TD></TR>'
       '<TR><TD ALIGN="LEFT">──▶</TD><TD ALIGN="LEFT">the same structure, another of his names (a face)</TD></TR>'
       '<TR><TD ALIGN="LEFT">- - ▶</TD><TD ALIGN="LEFT">an earlier form the structure takes up (moderate)</TD></TR>'
       '<TR><TD ALIGN="LEFT"><B>- - ▶</B></TD><TD ALIGN="LEFT">an earlier form he repurposed into it (his account)</TD></TR>'
       '<TR><TD ALIGN="LEFT">gray box</TD><TD ALIGN="LEFT">a structure with no glossary entry</TD></TR></TABLE>>')
L.append(f'  legend [shape=box, style="rounded", color="#bdbdbd", fontname="{FONT}", fontsize=9.5, label={leg}];')
L.append("}")
open(f"{out}/glossary_total.dot", "w").write("\n".join(L) + "\n")
for args in (["dot", "-Tsvg", f"{out}/glossary_total.dot", "-o", f"{out}/glossary_total.svg"],
             ["rsvg-convert", "-f", "pdf", "-o", f"{out}/glossary_total.pdf", f"{out}/glossary_total.svg"],
             ["rsvg-convert", "-f", "png", "-z", "2", "-o", f"{out}/glossary_total.png", f"{out}/glossary_total.svg"]):
    subprocess.run(args, check=True)
print("ok", [round(contrast(c, t), 2) for c, t in zip(RAMP, TEXT)])
