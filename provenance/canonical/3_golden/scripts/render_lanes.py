# Figure 2 of chunk 3: each structure as a lane in time, from its earliest dated evidence through the record.
# data/graph.json + data/entry_dates.json -> figures/lanes.svg (master), lanes.pdf, lanes.png. usage: python3 scripts/render_lanes.py [OUTDIR]
import json, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from matplotlib.lines import Line2D

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "figures")
G = json.load(open(os.path.join(ROOT, "data", "graph.json"), encoding="utf-8"))
ENT = json.load(open(os.path.join(ROOT, "data", "entry_dates.json"), encoding="utf-8"))
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "none", "font.size": 9, "svg.hashsalt": "chunk3"})
INK, GRAY, LIGHT, BLUE, ORANGE = "#222222", "#6b6b6b", "#b5b5b5", "#1f5fbf", "#d4670f"   # blue/orange validated as a pair
TINT = ["#fbe3c4", "#d7ecd9", "#ead9f2", "#fdf0b8", "#cfe8e6"]

Y0, Y1 = 2018.0, 2026.58            # the years before the record
R0, R1 = 9.25, 21.6                 # the record, by entry number
def xr(n): return R0 + (n - 1) * (R1 - R0) / 267
def xp(yr): return yr - Y0
nodes = {n["id"]: n for n in G["nodes"]}
SHORT = {"acc": "Accordance Principle"}
order = G["lanes"]
# lane positions, with a gap between strands
y, ypos, prev = 0.0, {}, None
for nid in order:
    s = nodes[nid]["strand"]
    if prev is not None and s != prev:
        y += 0.55
    ypos[nid] = y; y += 1.0; prev = s
H = y

fig = plt.figure(figsize=(18, 11.2))
ax = fig.add_axes([0.175, 0.125, 0.815, 0.745])
ax.set_xlim(-0.15, R1 + 0.25); ax.set_ylim(H + 0.45, -1.75)
for sp in ax.spines.values(): sp.set_visible(False)
ax.set_yticks([])

# strand bands and labels
for s in range(len(G["strands"])):
    ys = [ypos[n] for n in order if nodes[n]["strand"] == s]
    ax.axhspan(min(ys) - 0.5, max(ys) + 0.5, color=TINT[s], alpha=0.35, lw=0, zorder=0)
    fig.text(0.006, 0.0, "", transform=fig.transFigure)
    ax.text(-0.15, min(ys) - 0.62, G["strands"][s].upper(), ha="left", va="bottom", fontsize=7.5, color=GRAY,
            fontweight="bold", transform=ax.transData, clip_on=False)
# the break between the zones
ax.axvspan(Y1 - Y0 + 0.08, R0 - 0.08, color="white", zorder=1)
for xx in (Y1 - Y0 + 0.08, R0 - 0.08):
    ax.axvline(xx, color=LIGHT, lw=0.8, ls=(0, (2, 2)), zorder=1)
# where an undated scrapbin v2/v3 passage can sit
a, b = G["sb_span"]
ax.add_line(Line2D([xp(a), xp(b)], [H + 0.05, H + 0.05], color=GRAY, lw=1.0, zorder=2))
for xx in (xp(a), xp(b)):
    ax.add_line(Line2D([xx, xx], [H - 0.08, H + 0.18], color=GRAY, lw=1.0, zorder=2))
ax.text((xp(a) + xp(b)) / 2, H - 0.1, "scrapbin v2, v3: undated, written in this span (◇ drawn at its middle)",
        ha="center", va="bottom", fontsize=7.5, color=GRAY)

# lanes
for nid in order:
    n, yy = nodes[nid], ypos[nid]
    pre = sorted(n["pre"])
    first_at = [p_[0] for p_ in pre] + [g[0] for g in n.get("glossary", [])]
    start = xp(min(first_at)) if first_at else R0
    ax.add_line(Line2D([start, Y1 - Y0 + 0.08], [yy, yy], color=LIGHT, lw=2.0, solid_capstyle="round", zorder=2))
    ax.add_line(Line2D([R0 - 0.08, R1], [yy, yy], color=INK, lw=0.9, zorder=2))
    for d in sorted(set(g[0] for g in n.get("glossary", []))):      # his glossary: each date an entry reaching this structure appears
        ax.scatter([xp(d)], [yy], marker="s", s=24, facecolor=GRAY, edgecolor="white", lw=0.6, zorder=4)
    for d, src, lab in pre:
        if src == "GL":
            continue
        if src in ("SB2", "SB3"):
            ax.scatter([xp(d)], [yy], marker="D", s=26, facecolor="white", edgecolor=GRAY, lw=1.1, zorder=4)
        elif src.startswith("E") or src == "ch2":
            ax.scatter([xp(d)], [yy], marker="o", s=30, facecolor="white", edgecolor=INK, lw=1.1, zorder=4)
        else:
            ax.scatter([xp(d)], [yy], marker="o", s=30, facecolor=GRAY, edgecolor="white", lw=0.8, zorder=4)
    for e, lab, who in n["faces"]:
        if who == "reply":
            ax.scatter([xr(e)], [yy], marker="D", s=30, facecolor=BLUE, edgecolor="white", lw=0.6, zorder=5)
        elif who == "dropped":
            ax.scatter([xr(e)], [yy], marker="x", s=30, color=INK, lw=1.3, zorder=5)
        else:
            ax.scatter([xr(e)], [yy], marker="o", s=16, facecolor=INK, edgecolor="white", lw=0.5, zorder=5)
    w, how, cite = n["held"]
    ax.text(-0.35, yy, SHORT.get(nid, n["name"]), ha="right", va="center", fontsize=9.2, color=INK, fontweight="bold", clip_on=False)
    ax.text(-0.35, yy + 0.36, f"from {w}", ha="right", va="center", fontsize=7.2, color=GRAY, clip_on=False)

# joins in the record, at the entry that states them
off = {}
for e in G["edges"]:
    if e["to"].startswith("@") or e["kind"].startswith("held"):
        continue
    ent = int(e["entries"].split(",")[0])
    k = off.get(ent, 0); off[ent] = k + 1
    xx = xr(ent) + 0.035 * k
    y_a, y_b = ypos[e["from"]], ypos[e["to"]]
    sty = {"depends": dict(color=INK, ls="-", head="-|>"), "of": dict(color=INK, ls="-", head="-|>"),
           "reply": dict(color=BLUE, ls="-", head="-|>"), "across": dict(color=GRAY, ls=(0, (1, 2)), head="-")}[e["kind"]]
    arr = FancyArrowPatch((xx, y_a), (xx, y_b), arrowstyle=sty["head"], mutation_scale=7, color=sty["color"],
                          lw=0.8, linestyle=sty["ls"], zorder=3, shrinkA=2, shrinkB=3,
                          fill=e["kind"] != "of")
    ax.add_patch(arr)
# held in view: drawn back in time, from the entry that shows it to where it was held
for fr, ent, to, at, grade in G["arcs"]:
    x_a, y_a = xr(ent), ypos[fr]
    x_b = xr(at) if isinstance(at, int) else Y1 - Y0 - 0.25
    y_b = ypos[to]
    rad = -0.18 if x_a - x_b > 4 else (-0.12 if abs(y_a - y_b) > 3 else -0.3)
    arr = FancyArrowPatch((x_a, y_a), (x_b, y_b), connectionstyle=f"arc3,rad={rad}", arrowstyle="-|>", mutation_scale=9,
                          color=ORANGE, lw=1.6 if grade == "strong" else 1.0, linestyle=(0, (4, 2)), zorder=6, shrinkA=3, shrinkB=3)
    ax.add_patch(arr)
    ax.text(x_a + 0.08, y_a - 0.22, f"{grade} · E{ent}", fontsize=7.2, color=ORANGE, ha="left", va="bottom", zorder=7)

# axes
yrs = list(range(2018, 2027))
ticks = [xp(v) for v in yrs]; labels = [str(v) for v in yrs]
months = [(1, "Jul 31")]
seen = set()
for e in ENT:
    m = e["date"][:7]
    if m not in seen and m not in ("2026-07", "2026-08") and e["n"] > 1:
        seen.add(m); months.append((e["n"], {"2026-08": "Aug", "2026-09": "Sep", "2026-10": "Oct", "2026-11": "Nov"}[m]))
months.append((268, "Nov 27"))
ticks += [xr(n) for n, _ in months]; labels += [f"{lab}\nE{n}" for n, lab in months]
ax.set_xticks(ticks); ax.set_xticklabels(labels, fontsize=8, color=GRAY)
ax.tick_params(axis="x", length=3, color=LIGHT)
ax.text(xp(2018.0), -1.45, "BEFORE THE RECORD: HIS DATED WRITING", fontsize=8.5, color=GRAY, fontweight="bold", va="center")
ax.text(R0, -1.45, "THE RECORD: 268 PROMPTS, JULY 31 TO NOVEMBER 27, 2026 (BY ENTRY NUMBER)", fontsize=8.5, color=GRAY,
        fontweight="bold", va="center")
fig.text(0.008, 0.965, "The Golden prompts in time: each structure from its earliest dated evidence", fontsize=15, fontweight="bold", color=INK)
fig.text(0.008, 0.94, "Left: his writing before the record, by year. Right: the record, by entry, with its faces and the joins it states. "
         "Orange arcs point back to where a later entry shows a structure was already held.", fontsize=9.5, color=GRAY)
# legend
handles = [Line2D([], [], marker="o", ls="", color=GRAY, markersize=6, label="dated writing or record (ideas page, journal, a Google Doc, Golden Science, Drive, videos)"),
           Line2D([], [], marker="o", ls="", markerfacecolor="white", markeredgecolor=INK, markersize=6, label="a date he gives in the record (or chunk 2)"),
           Line2D([], [], marker="s", ls="", color=GRAY, markersize=5, label="his glossary, Dec 2021 to Jun 2022 (an entry's first version)"),
           Line2D([], [], marker="D", ls="", markerfacecolor="white", markeredgecolor=GRAY, markersize=5, label="scrapbin v2, v3 (undated)"),
           Line2D([], [], marker="o", ls="", color=INK, markersize=4, label="a face in the record"),
           Line2D([], [], marker="D", ls="", color=BLUE, markersize=5, label="a face a reply supplied"),
           Line2D([], [], marker="x", ls="", color=INK, markersize=6, label="a face he dropped or replaced"),
           Line2D([], [], color=INK, lw=0.9, label="a join the entry states (arrow to what depends on it)"),
           Line2D([], [], color=BLUE, lw=0.9, label="a join a reply supplied"),
           Line2D([], [], color=GRAY, lw=1.2, ls=(0, (1, 2)), label="the same structure in another paper"),
           Line2D([], [], color=ORANGE, lw=1.6, ls=(0, (4, 2)), label="held in view (graded), drawn back in time")]
fig.legend(handles=handles, loc="lower center", ncol=4, fontsize=8, frameon=False, bbox_to_anchor=(0.55, 0.0))
for ext in ("svg", "pdf", "png"):
    meta = {"svg": {"Date": None}, "pdf": {"CreationDate": None, "ModDate": None}, "png": {}}[ext]   # the same bytes on every run
    fig.savefig(f"{out}/lanes.{ext}", dpi=200 if ext == "png" else None, facecolor="white", metadata=meta)
print("ok")
