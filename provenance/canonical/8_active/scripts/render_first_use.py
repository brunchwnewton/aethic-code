# Figure 1 of chunk 8: the entries and prompts of each week, and where each term of the program stands first.
# usage (from the chunk folder): python3 scripts/render_first_use.py   ->  figures/first_use.{svg,pdf,png}
# reads data/journal_entries.csv, data/entries_by_week.csv and data/first_use.csv; needs matplotlib
import collections
import csv
import datetime as dt
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, GRAY, LIGHT = "#222222", "#6b6b6b", "#c4c4c4"
HIS, MID, PALE, REPLY, PASTE = "#1f5fbf", "#a9c1e8", "#d9b45b", "#c2571a", "#7a7a7a"
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "none", "font.size": 9, "svg.hashsalt": "chunk8"})


def rows(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def when(s):
    return dt.datetime.fromisoformat(s.replace("Z", ""))


START, END = dt.datetime(2025, 4, 28), dt.datetime(2026, 12, 27)
F = rows("first_use.csv")
fig, (ax, bx) = plt.subplots(2, 1, figsize=(12, 10.2), sharex=True, gridspec_kw={"height_ratios": [1.25, 3.6], "hspace": 0.05})
fig.subplots_adjust(left=0.285, right=0.975, top=0.872, bottom=0.062)

week = lambda d: d - dt.timedelta(days=d.weekday())
J = collections.Counter(week(when(r["time_eastern"]).date()) for r in rows("journal_entries.csv") if r["time_eastern"] >= "2025")
C = {dt.date.fromisoformat(r["week_from_monday"]): int(r["to_claude"]) for r in rows("entries_by_week.csv")}
O = {dt.date.fromisoformat(r["week_from_monday"]): int(r["not_in_the_claude_export"]) for r in rows("entries_by_week.csv")}
for d in sorted(set(J) | set(C) | set(O)):
    x, base = dt.datetime.combine(d, dt.time()) + dt.timedelta(days=3.5), 0
    for n, c in ((J.get(d, 0), PALE), (C.get(d, 0), HIS), (O.get(d, 0), MID)):
        if n:
            ax.bar(x, n, width=5.8, bottom=base, color=c, edgecolor="white", linewidth=0.4)
            base += n
ax.set_ylabel("a week", color=GRAY)
ax.set_ylim(0, 330)
for d, y, text in ((dt.datetime(2025, 6, 14), 150, "Jun 14\nthree active\npostulates\ntried"), (dt.datetime(2025, 9, 22), 150, "Sep 22\nfirst question\nto a model"),
                   (dt.datetime(2026, 1, 25), 215, "Jan 25\nasks what space\npaired points\nof the sphere give"), (dt.datetime(2026, 7, 10), 262, "Jul 10\nopening move\narchived, Claude\ntold of it"),
                   (dt.datetime(2026, 9, 1), 165, "Sep 1\nAjax's log\nbegins"), (dt.datetime(2026, 12, 19), 275, "Dec 19\nfirst draft\nof the paper")):
    right = d > dt.datetime(2026, 12, 1)
    if not right:
        ax.plot([d, d], [0, y], color=GRAY, lw=0.8, zorder=0)
    ax.text(d - dt.timedelta(days=12) if right else d + dt.timedelta(days=4), y, text, fontsize=8, color=INK, va="top", ha="right" if right else "left", linespacing=1.25)
ax.legend(handles=[Patch(color=PALE, label="journal entries"), Patch(color=HIS, label="logged prompts to Claude"), Patch(color=MID, label="logged prompts not in the Claude export (mostly ChatGPT)")],
          loc="upper left", bbox_to_anchor=(0, 1.02), frameon=False, fontsize=8.5, ncol=3, columnspacing=1.4, handlelength=1.2)

mine = [r for r in F if r["first_in"] == "his words"]
other = [r for r in F if r["first_in"] != "his words"]
order = [(r, len(F) + 1 - i) for i, r in enumerate(mine)] + [(r, len(F) - i) for i, r in enumerate(other, len(mine))]
for r, y in order:
    t = when(r["first_utc"])
    color, mark = {"his words": (HIS, "o"), "Claude reply": (REPLY, "D"), "pasted text": (PASTE, "s"), "ChatGPT reply not in the record": (PASTE, "s")}[r["first_in"]]
    src = r["source"]
    kind = ("draft video" if "video" in src else "journal" if src.startswith("journal") else "the long paper" if "paper" in src else "log" if src.startswith("log") else
            "prompt" if src.startswith("his prompt") else "")
    if t < START:
        bx.annotate("", (START, y), xytext=(START + dt.timedelta(days=19), y), arrowprops={"arrowstyle": "-|>", "color": color, "lw": 1.4, "shrinkA": 0, "shrinkB": 0})
        bx.text(START + dt.timedelta(days=23), y, t.strftime("%b %-d, %Y") + ", " + kind, fontsize=8, color=GRAY, va="center")
    else:
        bx.plot(t, y, mark, color=color, ms=7.5, mec="white", mew=1, clip_on=False)
        label = kind if r["first_in"] == "his words" else ("reply" if "Claude" in r["first_in"] else "seen in his next prompt" if "ChatGPT" in r["first_in"] else "pasted")
        flip = t > dt.datetime(2026, 9, 25)
        bx.text(t + dt.timedelta(days=-8 if flip else 8), y, label, fontsize=8, color=GRAY, va="center", ha="right" if flip else "left")
    bx.text(-0.012, y, r["term"], transform=bx.get_yaxis_transform(), ha="right", va="center", fontsize=8.8, color=INK)
bx.set_ylim(0.2, len(F) + 1.9)
bx.set_yticks([])
bx.set_xlim(START, END)
bx.xaxis.set_major_locator(mdates.MonthLocator(bymonth=(1, 4, 7, 10)))
bx.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
for q in (ax, bx):
    for s in ("top", "right"):
        q.spines[s].set_visible(False)
    q.spines["left"].set_color(LIGHT)
    q.spines["bottom"].set_color(LIGHT)
    q.tick_params(colors=GRAY)
    q.grid(axis="x", color="#ececec", lw=0.8)
    q.set_axisbelow(True)
fig.legend(handles=[Line2D([], [], marker="o", ls="", color=HIS, ms=7.5, label="first in Ajax's words"), Line2D([], [], marker="D", ls="", color=REPLY, ms=7, label="first in a Claude reply"),
                    Line2D([], [], marker="s", ls="", color=PASTE, ms=7, label="first in another model's text, as he passed it on")],
           loc="upper left", bbox_to_anchor=(0.277, 0.913), ncol=3, frameon=False, fontsize=8.8, handletextpad=0.3, columnspacing=1.8)
fig.text(0.008, 0.962, "Active reasoning: who put each term down first", fontsize=15, fontweight="bold", color=INK)
fig.text(0.008, 0.932, "The names and objects of the ontology stand first in Ajax's own words, 19 of 28 terms. Most of the standard mathematics stands first in a reply or in text he passed on.", fontsize=9.6, color=GRAY)
fig.text(0.008, 0.012, "Sources: Ajax's journal (1,172 entries, two of them of 2024 and not shown), his log (999 prompts), his Claude export of December 21, 2026, the long paper's archive, a video of 2024. A first use is not an origin.", fontsize=7.5, color=GRAY)
os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
for ext in ("svg", "pdf", "png"):
    kw = {"metadata": {"Date": None}} if ext == "svg" else ({"metadata": {"CreationDate": None}} if ext == "pdf" else {"dpi": 170})
    fig.savefig(os.path.join(ROOT, "figures", "first_use." + ext), **kw)
print("figures/first_use.svg, .pdf, .png")
