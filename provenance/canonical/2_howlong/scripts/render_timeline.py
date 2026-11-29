# Figure 2 of chunk 2: the thread by exchange, where each edge was fixed and where its equation came.
# usage (from the chunk folder): python3 scripts/render_timeline.py   ->  figures/timeline.{svg,pdf,png}
import csv, json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, GRAY, LIGHT, BLUE, ORANGE = "#222222", "#6b6b6b", "#b5b5b5", "#1f5fbf", "#d4670f"
BAND = ["#f4f3f0", "#ffffff"]
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "none", "font.size": 9, "svg.hashsalt": "chunk2t"})

E = json.load(open(os.path.join(ROOT, "data", "edges.json"), encoding="utf-8"))
X = list(csv.DictReader(open(os.path.join(ROOT, "data", "exchanges.csv"), encoding="utf-8")))
day = {}
last = None
for r in X:                                   # a left-out exchange takes the day of the prompt before it
    last = r["prompt_utc"][:10] or last
    day[int(r["exchange"])] = last
left = [int(r["exchange"]) for r in X if r["kept"] == "no"]
edges = E["edges"]
n = len(edges)

fig, ax = plt.subplots(figsize=(12.5, 7.4))
fig.subplots_adjust(left=0.30, right=0.985, top=0.80, bottom=0.12)
ax.set_xlim(0, 161)
ax.set_ylim(n + 0.9, -1.9)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(LIGHT)
ax.set_yticks([])
ax.tick_params(axis="x", colors=GRAY, labelsize=8)
ax.set_xticks([1, 20, 40, 60, 80, 100, 120, 140, 160])
ax.set_xlabel("exchange (prompt number)", color=GRAY, fontsize=8.5)

# days as bands
starts = {}
for e in range(1, 161):
    starts.setdefault(day[e], e)
names = {"2026-03-13": "Mar 13", "2026-03-14": "Mar 14", "2026-03-15": "Mar 15", "2026-03-16": "Mar 16", "2026-03-26": "Mar 26"}
ds = sorted(starts.items(), key=lambda kv: kv[1])
for i, (d, s) in enumerate(ds):
    e1 = ds[i + 1][1] if i + 1 < len(ds) else 161
    ax.axvspan(s - 0.5, e1 - 0.5, color=BAND[i % 2], zorder=0, lw=0)
    ax.text((s + e1 - 1) / 2, n + 0.55, names[d], ha="center", va="center", fontsize=8.5, color=GRAY, fontweight="bold")
# the six sharpenings
for sh in E["sharpenings"]:
    ax.add_line(Line2D([sh["from"] - 0.4, sh["to"] + 0.4], [-1.15, -1.15], color=ORANGE, lw=5, solid_capstyle="butt", alpha=0.55))
    ax.text((sh["from"] + sh["to"]) / 2, -1.55, str(sh["n"]), ha="center", va="bottom", fontsize=8.5, color=ORANGE, fontweight="bold")
ax.text(-1, -1.15, "the six sharpenings", ha="right", va="center", fontsize=8.5, color=ORANGE, fontweight="bold", clip_on=False)
# left-out exchanges
for e in left:
    ax.add_line(Line2D([e, e], [n + 0.05, n + 0.3], color=LIGHT, lw=1.2))
ax.text(-1, n + 0.18, "left out (10)", ha="right", va="center", fontsize=7.5, color=GRAY, clip_on=False)
# the edges
for i, x in enumerate(edges):
    y = i
    f0 = min(x["fixed"])
    sb = x.get("supplied_by", {})
    after = [s for s in sorted(x["supplied"]) if s >= f0]
    ax.add_line(Line2D([0.5, 160.5], [y, y], color="#e6e6e6", lw=0.8, zorder=1))
    ax.add_line(Line2D([f0, after[0]], [y, y], color=INK, lw=1.6, zorder=2))
    for f in x["fixed"]:
        ax.scatter([f], [y], marker="o", s=78, facecolor="white", edgecolor=INK, lw=1.2, zorder=4)
    for s in x["supplied"]:
        who = sb.get(str(s), x["by"] if x["by"] != "both" else "reply")
        ax.scatter([s], [y], marker="D", s=30, facecolor=BLUE if who == "reply" else ORANGE, edgecolor="white", lw=0.6, zorder=5)
    label = "%d  %s" % (x["row"], x["edge"])
    ax.text(-1, y, label if len(label) <= 58 else label[:56] + "…", ha="right", va="center", fontsize=8.6, color=INK, clip_on=False)

handles = [Line2D([], [], marker="o", ls="", markerfacecolor="white", markeredgecolor=INK, markersize=6, label="a prompt fixes the edge"),
           Line2D([], [], marker="D", ls="", color=BLUE, markersize=5.5, label="its equation, from a reply"),
           Line2D([], [], marker="D", ls="", color=ORANGE, markersize=5.5, label="an equation or argument from him")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.30, 0.875), ncol=3, frameon=False, fontsize=8.5)
fig.text(0.008, 0.955, "The howlong thread by exchange: where each edge was fixed, and where its equation came", fontsize=15,
         fontweight="bold", color=INK)
fig.text(0.008, 0.915, "In 11 of the 15 edges the equation came in the exchange whose prompt fixed the edge; the longest wait was "
         "1.3 hours (edge 7).", fontsize=9.5, color=GRAY)
fig.text(0.008, 0.02, "Source: prov/chats.jsonl (the export of November 28, 2026); the edges of the reading's table, data/edges.json. "
         "Exchange N is the N-th prompt with the replies that follow it.", fontsize=7.5, color=GRAY)
os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
for ext in ("svg", "pdf", "png"):
    kw = {"metadata": {"Date": None}} if ext == "svg" else ({"metadata": {"CreationDate": None}} if ext == "pdf" else {"dpi": 200})
    fig.savefig(os.path.join(ROOT, "figures", "timeline." + ext), **kw)
print("figures/timeline.svg, .pdf, .png")
