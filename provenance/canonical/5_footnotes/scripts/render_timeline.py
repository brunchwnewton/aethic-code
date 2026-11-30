# Figure 1 of chunk 5: each passage the three long papers quote from the author's messages, at the time it was sent.
# usage (from the chunk folder): python3 scripts/date_check.py; python3 scripts/render_timeline.py  ->  figures/timeline.{svg,pdf,png}
import csv, datetime as dt, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.lines import Line2D

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, GRAY, LIGHT, BLUE, ORANGE = "#222222", "#6b6b6b", "#b5b5b5", "#1f5fbf", "#d4670f"   # the pair of chunk 3's figures
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "none", "font.size": 9, "svg.hashsalt": "chunk5"})
D = list(csv.DictReader(open(os.path.join(ROOT, "data", "dates.csv"), encoding="utf-8")))
PAPERS = [("1_Aethic_Reasoning.tex", "long Aethic paper"), ("3_Nexic_Reasoning.tex", "long Nexic paper"),
          ("golden_reasoning.tex", "Golden reasoning paper")]
utc = lambda s: dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")
X0, X1 = dt.datetime(2026, 5, 15), dt.datetime(2026, 12, 3)
EXPORT = dt.datetime(2026, 11, 28, 16, 6)

fig, ax = plt.subplots(figsize=(12, 5.4))
fig.subplots_adjust(left=0.215, right=0.975, top=0.76, bottom=0.12)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(LIGHT)
ax.tick_params(colors=GRAY)
ax.set_xlim(X0, X1)
ax.set_ylim(-0.75, len(PAPERS) - 0.2)
ax.set_yticks([])
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %-d"))
ax.axvline(EXPORT, color=LIGHT, lw=0.9, ls=(0, (3, 2)), zorder=1)
ax.text(EXPORT, len(PAPERS) - 0.35, "export,\nNov 28", ha="right", va="top", fontsize=7.5, color=GRAY)
for i, (paper, name) in enumerate(PAPERS):
    y = len(PAPERS) - 1 - i
    rows = [r for r in D if r["paper"] == paper]
    found = [r for r in rows if r["found"] == "yes"]
    ax.axhline(y, color="#eeeeee", lw=0.8, zorder=0)
    ax.text(-0.012, y, "%s\n%d passages, %d found" % (name, len(rows), len(found)), transform=ax.get_yaxis_transform(),
            ha="right", va="center", fontsize=9, color=INK)
    for r in found:
        t = utc(r["sent_utc"])
        late = r["status"] == "sent later"
        color = GRAY if r["status"] == "placeholder" else (ORANGE if late else BLUE)
        ax.vlines(t, y - 0.27, y + 0.27, color=color, lw=0.9 if late else 0.7, zorder=3)
        if late:   # a line back to the date the footnote prints
            p = dt.datetime.fromisoformat(r["printed_date"]) + dt.timedelta(hours=12)
            yy = y + 0.38
            if p < X0:
                ax.annotate("", xy=(X0, yy), xytext=(t, yy), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=0.9, shrinkA=0, shrinkB=0), zorder=4)
                ax.text(X0 + dt.timedelta(days=1.5), yy + 0.06, "%s: dated %s" % (r["entry"], p.strftime("%b %-d, %Y")), fontsize=7.5, color=ORANGE, va="bottom")
            else:
                ax.plot([p, t], [yy, yy], color=ORANGE, lw=0.9, zorder=4)
                ax.plot([p], [yy], marker="o", ms=3.2, mfc="white", mec=ORANGE, mew=0.9, zorder=5)
            ax.plot([t, t], [y + 0.27, yy], color=ORANGE, lw=0.6, zorder=4)
lab = lambda x, y, s, c=ORANGE, ha="left": ax.text(x, y, s, fontsize=7.5, color=c, ha=ha, va="bottom")
lab(dt.datetime(2026, 11, 13), 2.47, "six passages of Nov 12,\npasted on Nov 13", ha="right")
lab(dt.datetime(2026, 10, 6), 2.47, "F075, Oct 5 for Oct 6", ha="right")
ax.text(dt.datetime(2026, 7, 20, 12), 1.69, "F078–F080:\nplaceholder date lines", fontsize=7.5, color=GRAY, ha="center", va="top")
ax.legend(handles=[Line2D([], [], color=BLUE, lw=1.2, label="sent on the day its footnote prints"),
                   Line2D([], [], color=ORANGE, lw=1.2, marker="o", mfc="white", ms=4, label="sent a day or more later, drawn back to that day"),
                   Line2D([], [], color=GRAY, lw=1.2, label="placeholder date line")],
          loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=3, frameon=False, fontsize=8.5, handlelength=2.2)
fig.text(0.008, 0.95, "The verbatim footnotes: each quoted passage at the time it was sent", fontsize=15, fontweight="bold", color=INK)
fig.text(0.008, 0.895, "188 passages the three long papers quote from the author's messages, 182 of them found in his Claude data export of "
         "November 28, 2026\nand in the session transcript of November 29. Each tick marks the time a passage was sent; passages sent in one message share a tick.", fontsize=9.5, color=GRAY, va="top")
fig.text(0.008, 0.02, "Source: data/dates.csv (scripts/date_check.py), from data/quotes.csv and prov/log_crosswalk.csv, written by "
         "chat_provenance.py 3.2.", fontsize=7.5, color=GRAY)
os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
for ext in ("svg", "pdf", "png"):
    kw = {"metadata": {"Date": None}} if ext == "svg" else ({"metadata": {"CreationDate": None}} if ext == "pdf" else {"dpi": 200})
    fig.savefig(os.path.join(ROOT, "figures", "timeline." + ext), **kw)
print("figures/timeline.svg, .pdf, .png")
