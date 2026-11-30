# Figure 1 of chunk 4: the Aethus videos and the paper's PhilArchive versions in time.
# usage (from the chunk folder): python3 scripts/render_timeline.py   ->  figures/timeline.{svg,pdf,png}
import csv, datetime as dt, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, GRAY, LIGHT, BLUE, ORANGE = "#222222", "#6b6b6b", "#b5b5b5", "#1f5fbf", "#d4670f"
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "none", "font.size": 9, "svg.hashsalt": "chunk4"})

vers = list(csv.DictReader(open(os.path.join(ROOT, "data", "philarchive_versions.csv"), encoding="utf-8")))
vids = list(csv.DictReader(open(os.path.join(ROOT, "data", "videos.csv"), encoding="utf-8")))
vt = [dt.datetime.strptime(v["uploaded_utc"], "%Y-%m-%dT%H:%M:%SZ") for v in vers]
vn = [int(v["version"]) for v in vers]
day = lambda s: dt.datetime.strptime(s, "%Y-%m-%d")

fig, ax = plt.subplots(figsize=(12, 5.6))
fig.subplots_adjust(left=0.07, right=0.97, top=0.80, bottom=0.17)
ax.step(vt, vn, where="post", color=BLUE, lw=2, zorder=3)
ax.set_ylim(-60, 600)
ax.set_xlim(dt.datetime(2023, 9, 1), dt.datetime(2027, 1, 15))
ax.set_ylabel("PhilArchive versions, cumulative", color=GRAY)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
for s in ("left", "bottom"):
    ax.spines[s].set_color(LIGHT)
ax.tick_params(colors=GRAY)
ax.grid(axis="y", color="#e6e6e6", lw=0.8, zorder=0)
ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=(1, 7)))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))

# the videos: one tick per upload, on a rug below the zero line
groups = {"Presentation, 2023": "2023 presentations", "Aethus Series Rough Draft Videos": "the 20 Aethus Series drafts, May 6 to Aug 3, 2024",
          "Presentation, 2025": "the RIT Math Club talk, Apr 27, 2025"}
for v in vids:
    ax.plot([day(v["date"])] * 2, [-48, -14], color=ORANGE, lw=1.6, solid_capstyle="butt", zorder=4)
ax.axhspan(-52, -10, color="#fbe3c4", alpha=0.45, lw=0, zorder=1)
ax.text(day("2026-12-20"), -31, "videos (upload dates)", color=ORANGE, fontsize=8, va="center", ha="right", fontweight="bold")
ax.annotate("2023 presentations\n(Oct 19 and Nov 13, 2023)", xy=(day("2023-10-20"), -12), xytext=(day("2023-09-10"), 185),
            fontsize=8, color=INK, arrowprops=dict(arrowstyle="-", color=LIGHT, lw=0.8))
ax.annotate("20 Aethus Series drafts,\nMay 6 to Aug 3, 2024", xy=(day("2024-06-20"), -12), xytext=(day("2024-04-10"), 95),
            fontsize=8, color=INK, arrowprops=dict(arrowstyle="-", color=LIGHT, lw=0.8))
ax.annotate("RIT Math Club talk,\nApr 27, 2025", xy=(day("2025-04-27"), -12), xytext=(day("2025-04-05"), 150),
            fontsize=8, color=INK, arrowprops=dict(arrowstyle="-", color=LIGHT, lw=0.8))

# the four versions he linked
for k in (1, 7, 8, 9):
    t = vt[vn.index(k)]
    ax.plot([t], [k], "o", ms=5, color=BLUE, mec="white", mew=1.2, zorder=5)
ax.annotate("v1 Nov 14, 2024 · v7 Dec 26, 2024\nv8 Jan 21, 2025 · v9 Feb 18, 2025", xy=(vt[0], 1), xytext=(day("2024-08-25"), 230),
            fontsize=8, color=INK, arrowprops=dict(arrowstyle="-", color=LIGHT, lw=0.8))
ax.annotate("v544, Nov 27, 2026", xy=(vt[-1], 544), xytext=(day("2026-06-20"), 560), fontsize=8, color=INK, ha="right",
            arrowprops=dict(arrowstyle="-", color=LIGHT, lw=0.8))
ax.text(day("2023-09-10"), 470, "versions uploaded: 7 in 2024, 115 in 2025, 422 in 2026", fontsize=8.5, color=GRAY)

fig.text(0.008, 0.955, "Aethic Reasoning in time: the Aethus videos and the paper's 544 versions", fontsize=15, fontweight="bold", color=INK)
fig.text(0.008, 0.905, "Upload dates of the 24 Aethus videos (the record on his site) and of every version on PhilArchive (its archival "
         "history, times in GMT).", fontsize=9.5, color=GRAY)
fig.text(0.008, 0.865, "The 2024 drafts state the formalism in stated attributes, blanks, static Aethae and retrievals; the paper "
         "states it now in pins and fillings.", fontsize=9.5, color=GRAY)
fig.text(0.008, 0.02, "Sources: records/youtube/youtube_pre_2026.json; PhilArchive's archival history of BENARA-5, copied Nov 28, 2026.",
         fontsize=7.5, color=GRAY)
os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
for ext in ("svg", "pdf", "png"):
    kw = {"metadata": {"Date": None}} if ext == "svg" else ({"metadata": {"CreationDate": None}} if ext == "pdf" else {"dpi": 200})
    fig.savefig(os.path.join(ROOT, "figures", "timeline." + ext), **kw)
print("figures/timeline.svg, .pdf, .png")
