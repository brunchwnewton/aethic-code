# Figure 1 of chunk 2: the howlong paper's structure as the prompts fixed it, drawn from data/structure.json.
# usage (from the chunk folder): python3 scripts/render_structure.py   ->  figures/structure.{svg,pdf,png}
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.path import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, GRAY, LIGHT, PANEL = "#222222", "#6b6b6b", "#b5b5b5", "#efeeeb"
BLUE, ORANGE = "#1f5fbf", "#d4670f"
FILL = {"reply": "#dbe5f3", "his": "#f6e1d6"}
EDGE = {"reply": BLUE, "his": ORANGE}
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "none", "svg.hashsalt": "chunk2"})

S = json.load(open(os.path.join(ROOT, "data", "structure.json"), encoding="utf-8"))
W, H = 1140, 1600
fig = plt.figure(figsize=(W / 160, H / 160))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(H, 0)
ax.axis("off")
pt = 72 / 160          # points of font per canvas unit


def text(x, y, s, size, color=INK, bold=False, ha="left", va="baseline"):
    ax.text(x, y, s, fontsize=size * pt, color=color, fontweight="bold" if bold else "normal", ha=ha, va=va, zorder=6)


text(36, 46, S["title"], 21, bold=True)
lx = 36
for who, lab in (("reply", "supplied by a reply"), ("his", "equation or argument supplied by him")):
    ax.plot([lx, lx + 18], [82, 82], color=EDGE[who], lw=3.2, solid_capstyle="butt")
    text(lx + 27, 88, lab, 16)
    lx += 27 + len(lab) * 8.9 + 50
text(lx, 88, "plain: fixed in a prompt, by exchange", 16, GRAY)

for p in S["panels"]:
    x0, y0, x1, y1 = p["box"]
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle="round,pad=0,rounding_size=14", fc=PANEL, ec="none", zorder=0))
    text(x1 - 12, y0 + 32, p["label"], 17, bold=True, ha="right")

for e in S["edges"]:
    who = e.get("who")
    col = EDGE[who] if who else LIGHT
    pts = e["path"]
    verts = [tuple(v) for v in pts]
    codes = [Path.MOVETO] + [Path.LINETO] * (len(verts) - 1)
    ax.add_patch(FancyArrowPatch(path=Path(verts, codes), arrowstyle="-|>,head_length=5,head_width=2.4", color=col, lw=1.4,
                                 shrinkA=0, shrinkB=0, zorder=2))
    for lab in e["labels"]:
        x, y = lab["at"]
        ax.plot([x, x + 16], [y, y], color=EDGE[lab["who"]], lw=3.2, solid_capstyle="butt", zorder=3)
        for i, line in enumerate(lab["text"]):
            text(x + 26, y + 6 + i * 24, line, 15.5)

for b in S["boxes"]:
    x0, y0, x1, y1 = b["box"]
    style = b.get("style")
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle="round,pad=0,rounding_size=10",
                                fc=FILL.get(style, "white"), ec=EDGE.get(style, LIGHT), lw=2.6 if style else 1.3, zorder=4))
    text(x0 + 24, y0 + 36, b["title"], 17.5, bold=True)
    for i, line in enumerate(b["lines"]):
        text(x0 + 24, y0 + 62 + i * 24, line, 15.5)

os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
for ext in ("svg", "pdf", "png"):
    kw = {"metadata": {"Date": None}} if ext == "svg" else ({"metadata": {"CreationDate": None}} if ext == "pdf" else {"dpi": 200})
    fig.savefig(os.path.join(ROOT, "figures", "structure." + ext), **kw)
print("figures/structure.svg, .pdf, .png")
