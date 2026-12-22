# Figure 1 of a ledger chunk: the ledger's entries placed where they were written, drawn from data/placements.csv.
# usage (from the chunk folder): python3 scripts/render_timeline.py   ->  figures/timeline.{svg,pdf,png}
import csv, datetime as dt, json, os, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, GRAY, LIGHT, BLUE = "#222222", "#6b6b6b", "#b5b5b5", "#1f5fbf"
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "none", "font.size": 9, "svg.hashsalt": os.path.basename(ROOT)})
P = list(csv.DictReader(open(os.path.join(ROOT, "data", "placements.csv"), encoding="utf-8")))
X = list(csv.DictReader(open(os.path.join(ROOT, "prov", "crosswalk.csv"), encoding="utf-8")))
M = json.load(open(os.path.join(ROOT, "prov", "manifest.json"), encoding="utf-8"))
t = lambda s: dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")
times = sorted(t(p["written_utc"]) for p in P)
nums = [int(m.group(1)) for r in X for m in [re.match(r"R(\d+)", r["round"])] if m]
marks = []                                          # daily numbers of entries
days = sorted(set(x.date() for x in times))
per = {d: sum(1 for x in times if x.date() == d) for d in days}

fig, (ax, bx) = plt.subplots(2, 1, figsize=(12, 5.8), sharex=True, gridspec_kw={"height_ratios": [2.2, 1.2], "hspace": 0.12})
fig.subplots_adjust(left=0.07, right=0.97, top=0.82, bottom=0.11)
ax.step(times, range(1, len(times) + 1), where="post", color=BLUE, lw=2)
ax.set_ylim(0, len(times) * 1.12)
ax.set_ylabel("entries placed, cumulative", color=GRAY)
bx.bar([dt.datetime.combine(d, dt.time(12)) for d in days], [per[d] for d in days], width=0.8, color=BLUE)
bx.set_ylabel("entries a day", color=GRAY)
for a in (ax, bx):
    for s in ("top", "right"):
        a.spines[s].set_visible(False)
    a.spines["left"].set_color(LIGHT); a.spines["bottom"].set_color(LIGHT)
    a.tick_params(colors=GRAY)
    a.grid(axis="y", color="#e6e6e6", lw=0.8)
    a.set_axisbelow(True)
ax.text(times[-1], len(times) * 1.02, "%s placed by %s" % (format(len(times), ","), times[-1].strftime("%b %-d")), ha="right", va="bottom", fontsize=8.5, color=INK,
        bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5})
bx.xaxis.set_major_locator(mdates.DayLocator(interval=max(1, (days[-1] - days[0]).days // 8)))
bx.xaxis.set_major_formatter(mdates.DateFormatter("%b %-d"))
fig.text(0.008, 0.94, "The ledger along the conversations: each entry placed where it was written", fontsize=15, fontweight="bold", color=INK)
fig.text(0.008, 0.885, "%d entries of FABLE_LEDGER.md, R%d to R%d; %d placed, %d of them with high confidence." %
         (len(X), min(nums), max(nums), len(P), sum(1 for p in P if p["confidence"] == "high")), fontsize=9.5, color=GRAY)
fig.text(0.008, 0.02, "Source: prov/crosswalk.csv, written by chat_provenance.py %s from the Claude data export named in prov/manifest.json. Days in UTC." % M["version"],
         fontsize=7.5, color=GRAY)
os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
for ext in ("svg", "pdf", "png"):
    kw = {"metadata": {"Date": None}} if ext == "svg" else ({"metadata": {"CreationDate": None}} if ext == "pdf" else {"dpi": 200})
    fig.savefig(os.path.join(ROOT, "figures", "timeline." + ext), **kw)
print("figures/timeline.svg, .pdf, .png")
