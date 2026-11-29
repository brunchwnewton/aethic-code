# Figure 1 of chunk 1: the ledger's entries placed where they were written, July 1 to November 28, 2026.
# usage (from the chunk folder): python3 scripts/render_timeline.py   ->  figures/timeline.{svg,pdf,png}
import csv, datetime as dt, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, GRAY, LIGHT, BLUE = "#222222", "#6b6b6b", "#b5b5b5", "#1f5fbf"
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "none", "font.size": 9, "svg.hashsalt": "chunk1"})
P = list(csv.DictReader(open(os.path.join(ROOT, "data", "placements.csv"), encoding="utf-8")))
C = list(csv.DictReader(open(os.path.join(ROOT, "data", "conversations.csv"), encoding="utf-8")))
t = lambda s: dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")
times = sorted(t(p["written_utc"]) for p in P)

fig, (ax, lx) = plt.subplots(2, 1, figsize=(12, 6.4), sharex=True, gridspec_kw={"height_ratios": [3, 1.35], "hspace": 0.08})
fig.subplots_adjust(left=0.355, right=0.97, top=0.82, bottom=0.11)
ax.step(times, range(1, len(times) + 1), where="post", color=BLUE, lw=2)
ax.set_ylim(0, 1300)
ax.set_ylabel("entries placed, cumulative", color=GRAY)
for a in (ax, lx):
    for s in ("top", "right"):
        a.spines[s].set_visible(False)
    a.spines["left"].set_color(LIGHT); a.spines["bottom"].set_color(LIGHT)
    a.tick_params(colors=GRAY)
ax.grid(axis="y", color="#e6e6e6", lw=0.8)
ax.text(times[-1], len(times) + 25, "1,231 placed by Nov 28", ha="right", va="bottom", fontsize=8.5, color=INK)
for i, c in enumerate(C):
    y = len(C) - 1 - i
    ts = [t(p["written_utc"]) for p in P if p["conversation"] == c["conversation"]]
    lx.vlines(ts, y - 0.32, y + 0.32, color=INK, lw=0.5)
    lx.text(-0.01, y, "%s (%s)" % (c["conversation"], c["entries_written"]), transform=lx.get_yaxis_transform(), ha="right",
            va="center", fontsize=8.5, color=INK)
lx.set_ylim(-0.7, len(C) - 0.3)
lx.set_yticks([])
lx.xaxis.set_major_locator(mdates.MonthLocator())
lx.xaxis.set_major_formatter(mdates.DateFormatter("%b %-d"))
fig.text(0.008, 0.95, "The ledger along the conversations: each entry placed where it was written", fontsize=15, fontweight="bold", color=INK)
fig.text(0.008, 0.905, "1,301 entries of FABLE_LEDGER.md (the passes of July, then R1 to R1094); 1,231 placed in four conversations, "
         "70 between placed entries. Each tick below is one entry.", fontsize=9.5, color=GRAY)
fig.text(0.008, 0.02, "Source: prov/crosswalk.csv, written by chat_provenance.py 3.0 from the Claude export of November 28, 2026.",
         fontsize=7.5, color=GRAY)
os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
for ext in ("svg", "pdf", "png"):
    kw = {"metadata": {"Date": None}} if ext == "svg" else ({"metadata": {"CreationDate": None}} if ext == "pdf" else {"dpi": 200})
    fig.savefig(os.path.join(ROOT, "figures", "timeline." + ext), **kw)
print("figures/timeline.svg, .pdf, .png")
