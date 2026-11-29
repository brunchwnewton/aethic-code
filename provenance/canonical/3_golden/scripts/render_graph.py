# Figure 1 of chunk 3: data/graph.json -> figures/graph.dot -> graph.svg (dot) -> graph.pdf, graph.png (rsvg-convert).
# usage: python3 scripts/render_graph.py [OUTDIR] [LR|TB]   (default: figures/, TB)
import json, os, subprocess, sys, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = json.load(open(os.path.join(ROOT, "data", "graph.json"), encoding="utf-8"))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "figures")
RANKDIR = sys.argv[2] if len(sys.argv) > 2 else "TB"
FONT = "DejaVu Sans"
INK, GRAY, BLUE, AMBER = "#222222", "#6b6b6b", "#1f5fbf", "#d4670f"  # blue and orange validated (dataviz validator, all pairs)
FILL = {"him": "#ffffff", "outside": "#ececec"}
TINT = ["#fbe3c4", "#d7ecd9", "#ead9f2", "#fdf0b8", "#cfe8e6"]


def esc(s):
    return html.escape(s, quote=False)


def node_label(n):
    w, how, cite = n["held"][:3]
    when = {"his": f"held from {w} · his account, {cite}", "record": f"first explicit {w} · {cite}",
            "outside": f"held from {w} · {cite}"}[how]
    fill = FILL["outside"] if n.get("outside") else FILL["him"]
    rows = [f'<TR><TD ALIGN="LEFT" BGCOLOR="{TINT[n["strand"]]}"><B><FONT POINT-SIZE="12">{esc(n["name"])}</FONT></B></TD></TR>',
            f'<TR><TD ALIGN="LEFT"><I><FONT POINT-SIZE="9" COLOR="{GRAY}">{esc(when)}</FONT></I></TD></TR>']
    def row(glyph, gcol, text, tcol=INK):
        # one cell per row; rows without a mark carry an invisible one, so the text lines up
        return (f'<TR><TD ALIGN="LEFT"><FONT POINT-SIZE="9" COLOR="{gcol}">{glyph}</FONT>'
                f'<FONT POINT-SIZE="9.5" COLOR="{tcol}"> {text}</FONT></TD></TR>')
    for d, src, lab in sorted(n.get("pre", []))[:4]:
        yr = "v2/v3" if src in ("SB2", "SB3") else str(int(d))
        rows.append(row("◷", GRAY, f"{yr} · {esc(lab)}", GRAY))
    for e, lab, who in n["faces"]:
        g, c = {"reply": ("◆", BLUE), "dropped": ("✕", INK)}.get(who, ("◆", fill))
        rows.append(row(g, c, f"{e} · {esc(lab)}"))
    return '<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="0" CELLPADDING="1.5">' + "".join(rows) + "</TABLE>>"


EDGE = {
    "depends": dict(color=INK, style="solid", arrowhead="normal", penwidth="1.1"),
    "of": dict(color=INK, style="solid", arrowhead="empty", penwidth="1.4"),
    "held-strong": dict(color=AMBER, style="dashed", arrowhead="normal", penwidth="2.0"),
    "held-moderate": dict(color=AMBER, style="dashed", arrowhead="normal", penwidth="1.1"),
    "reply": dict(color=BLUE, style="solid", arrowhead="normal", penwidth="1.4"),
    "across": dict(color=GRAY, style="dotted", arrowhead="none", penwidth="1.4"),
}
GRADE = {"held-strong": "strong", "held-moderate": "moderate"}

L = ['digraph golden {',
     f'  graph [rankdir={RANKDIR}, splines=true, nodesep=0.30, ranksep=0.65, pad=0.3, fontname="{FONT}",',
     '         label=<<FONT POINT-SIZE="17"><B>The Golden prompts, July 31 to November 27, 2026: the structure he held</B></FONT><BR ALIGN="LEFT"/>'
     f'<FONT POINT-SIZE="10.5" COLOR="{GRAY}">Each box is one structure; the lines inside are its faces: by year in his earlier writing (gray), then by entry in the record. Box titles are his names.</FONT><BR ALIGN="LEFT"/>>,',
     '         labelloc=t, labeljust=l];',
     f'  node [shape=box, style="rounded,filled", fontname="{FONT}", color="{INK}", penwidth=1.1, margin="0.06,0.05"];',
     f'  edge [fontname="{FONT}", fontsize=9, fontcolor="{GRAY}", arrowsize=0.7];']
for n in G["nodes"]:
    fill = FILL["outside"] if n.get("outside") else FILL["him"]
    style = "rounded,filled,dashed" if n.get("dashed") else "rounded,filled"
    L.append(f'  {n["id"]} [label={node_label(n)}, fillcolor="{fill}", style="{style}"];')
for k, v in G["margin"].items():
    L.append(f'  {k.strip("@")} [shape=plaintext, style="", label="{v}", fontsize=10, fontcolor="{GRAY}"];')
for e in G["edges"]:
    a, b = e["from"], e["to"].strip("@")
    ents = "E" + e["entries"].replace(", ", ", E")
    lab = (GRADE[e["kind"]] + " · " if e["kind"] in GRADE else "") + ents
    attrs = ", ".join(f'{k}="{v}"' for k, v in EDGE[e["kind"]].items())
    L.append(f'  {a} -> {b} [{attrs}, label="{lab}", tooltip="{esc(e["label"])}"];')
rows = [('——▶', INK, "depends on: built from, needs or gates (entries on the line)"),
        ('——▷', INK, "is what it is of"),
        ('- - ▶', AMBER, "held in view when the target was made (inferred, graded)"),
        ('——▶', BLUE, "supplied by a reply"),
        ('· · · ·', GRAY, "the same structure in another paper of his"),
        ('◆', BLUE, "a face a reply supplied and he took up"),
        ('✕', INK, "a face he dropped or replaced"),
        ('gray box', INK, "a structure from his earlier papers or chunks"),
        ('◷ 2021', GRAY, "a face in his dated writing before the record, up to four (v2/v3: his scrapbin)")]
leg = '<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="2" CELLPADDING="2"><TR><TD ALIGN="LEFT" COLSPAN="2"><B>Legend</B></TD></TR>'
leg += "".join(f'<TR><TD ALIGN="LEFT"><FONT COLOR="{c}">{esc(m)}</FONT></TD><TD ALIGN="LEFT">{esc(t)}</TD></TR>' for m, c, t in rows)
leg += "".join(f'<TR><TD ALIGN="LEFT" BGCOLOR="{TINT[i]}"> </TD><TD ALIGN="LEFT">{esc(t)}</TD></TR>' for i, t in enumerate(G["strands"]))
leg += "</TABLE>>"
L.append(f'  legend [shape=box, style="rounded", color="#bdbdbd", fontsize=9.5, label={leg}];')
L.append("}")
open(f"{out}/graph.dot", "w").write("\n".join(L) + "\n")
subprocess.run(["dot", "-Tsvg", f"{out}/graph.dot", "-o", f"{out}/graph.svg"], check=True)
subprocess.run(["rsvg-convert", "-f", "pdf", "-o", f"{out}/graph.pdf", f"{out}/graph.svg"], check=True)
subprocess.run(["rsvg-convert", "-f", "png", "-z", "2", "-o", f"{out}/graph.png", f"{out}/graph.svg"], check=True)
print("ok")
