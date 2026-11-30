# Figure 1 of chunk 6: the thread of June 11 and 12, 2026, exchange by exchange, with the versions of the long paper
# uploaded to PhilArchive while it ran.
# usage (from the chunk folder): python3 scripts/build_data.py; python3 scripts/render_timeline.py  ->  figures/timeline.{svg,pdf,png}
import csv, datetime as dt, json, os
from zoneinfo import ZoneInfo
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.lines import Line2D

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, GRAY, LIGHT, BLUE, ORANGE = "#222222", "#6b6b6b", "#b5b5b5", "#1f5fbf", "#d4670f"   # the pair of chunk 3's figures
ET = ZoneInfo("America/New_York")
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "none", "font.size": 9, "svg.hashsalt": "chunk6"})
X = list(csv.DictReader(open(os.path.join(ROOT, "data", "exchanges.csv"), encoding="utf-8")))
V = list(csv.DictReader(open(os.path.join(ROOT, "data", "versions.csv"), encoding="utf-8")))
LEFT = [json.loads(l) for l in open(os.path.join(ROOT, "prov", "chats.jsonl"), encoding="utf-8") if '"omitted"' in l]
et = lambda s: dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).astimezone(ET).replace(tzinfo=None)

kept = [(et(r["prompt_utc"]), int(r["exchange"])) for r in X if r["kept"] == "yes"]
left = [et(r["from"]) for r in LEFT]
fig, ax = plt.subplots(figsize=(12, 5.6))
fig.subplots_adjust(left=0.07, right=0.975, top=0.74, bottom=0.13)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.spines["left"].set_color(LIGHT); ax.spines["bottom"].set_color(LIGHT)
ax.tick_params(colors=GRAY)
ax.grid(axis="y", color="#eeeeee", lw=0.8)
ax.set_xlim(dt.datetime(2026, 6, 10, 21, 0), dt.datetime(2026, 6, 12, 17, 0))
ax.set_ylim(-14, 132)
ax.set_ylabel("exchange", color=GRAY)
ax.xaxis.set_major_locator(mdates.HourLocator(byhour=[0, 6, 12, 18]))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %-d\n%-I %p"))
# each exchange at the time its prompt was sent
ax.scatter([t for t, n in kept], [n for t, n in kept], s=9, color=BLUE, zorder=3, linewidths=0)
for t, r in zip(left, LEFT):
    first = sum(1 for x in X if x["prompt_utc"] and et(x["prompt_utc"]) < t) + sum(1 for u in left if u < t) + 1
    for k in range(r["exchanges"]):
        ax.scatter([t], [first + k], s=11, facecolor="white", edgecolor=GRAY, linewidths=0.9, zorder=3)
# the versions of the long paper on PhilArchive
VT = [(dt.datetime.strptime(v["uploaded_et"], "%Y-%m-%d %H:%M"), v) for v in V]
VT = [(t, v) for t, v in VT if ax.get_xlim()[0] <= mdates.date2num(t) <= ax.get_xlim()[1]]
for i, (t, v) in enumerate(VT):
    ax.axvline(t, color=ORANGE, lw=0.9, ls=(0, (3, 2)), zorder=1, alpha=0.9 if v["while_thread_ran"] == "yes" else 0.45)
    close_next = i + 1 < len(VT) and (VT[i + 1][0] - t) < dt.timedelta(hours=1)
    close_prev = i > 0 and (t - VT[i - 1][0]) < dt.timedelta(hours=1)
    ax.text(t + dt.timedelta(minutes=12 if close_prev else (-12 if close_next else -6)), -11, "v" + v["version"], rotation=90,
            ha="left" if close_prev else "right", va="bottom", fontsize=7.5, color=ORANGE)
D = lambda d, h, m=0: dt.datetime(2026, 6, d, h, m)
at = dict((m, t) for t, m in kept)
note = lambda n, s, xy, ha="left": ax.annotate(s, xy=(at[n], n), xytext=xy, textcoords="data", fontsize=8, color=INK, ha=ha, va="center",
                                               arrowprops=dict(arrowstyle="-", color=LIGHT, lw=0.8, shrinkA=2, shrinkB=3))
note(15, "Ex. 15: the reply that changes course", (D(11, 4, 30), 16))
note(41, "Ex. 41: the reply he set in the long paper,\n\"a famous theory\", 2:52 AM ET", (D(11, 4, 30), 70))
note(107, "Ex. 107: a nine-page\nshort paper drafted", (D(12, 7, 0), 82), "right")
note(121, "Ex. 119 to 121: the counterfactual\nsemantics written into the paper", (D(12, 7, 0), 124), "right")
ax.legend(handles=[Line2D([], [], ls="", marker="o", ms=4.5, color=BLUE, label="exchange kept, at its prompt's time"),
                   Line2D([], [], ls="", marker="o", ms=4.5, mfc="white", mec=GRAY, label="left out at his choice"),
                   Line2D([], [], color=ORANGE, lw=1.1, ls=(0, (3, 2)), label="a version of the long paper uploaded to PhilArchive")],
          loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=3, frameon=False, fontsize=8.5, handlelength=2.2)
fig.text(0.008, 0.95, "The thread of June 11 and 12, 2026, exchange by exchange", fontsize=15, fontweight="bold", color=INK)
fig.text(0.008, 0.895, "The conversation 'Ajax Benander identity' along its main thread: 121 exchanges from June 10, 9:54 PM to June 12, "
         "3:08 PM ET (times in ET),\nwith six versions of the long paper deposited on PhilArchive while it ran and the next one after it.",
         fontsize=9.5, color=GRAY, va="top")
fig.text(0.008, 0.02, "Sources: prov/chats.jsonl (chat_provenance.py 3.3, from his Claude data export of November 28, 2026); PhilArchive's "
         "archival history of the paper (chunk 4, data/philarchive_versions.csv).", fontsize=7.5, color=GRAY)
os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
for ext in ("svg", "pdf", "png"):
    kw = {"metadata": {"Date": None}} if ext == "svg" else ({"metadata": {"CreationDate": None}} if ext == "pdf" else {"dpi": 200})
    fig.savefig(os.path.join(ROOT, "figures", "timeline." + ext), **kw)
print("figures/timeline.svg, .pdf, .png")
