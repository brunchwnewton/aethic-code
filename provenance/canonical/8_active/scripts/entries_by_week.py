# data/entries.csv and data/entries_by_week.csv from his log (prompts_deposit.md) and prov/log_crosswalk.csv.
# usage (from the chunk folder): python3 scripts/entries_by_week.py
import collections, csv, datetime as dt, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
X = list(csv.DictReader(open(os.path.join(ROOT, "prov", "log_crosswalk.csv"), encoding="utf-8")))
MON = {"Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12}
rows, last = [], None
for x in X:
    m = re.search(r"(Sep|Oct|Nov|Dec)\w* (\d+), 2026", x["heading"])
    d = dt.date(2026, MON[m.group(1)], int(m.group(2))) if m else (dt.date.fromisoformat(x["time"][:10]) if x["time"] else last)
    last = d
    rows.append([x["entry"], x["heading"].split(",")[0], d.isoformat() if d else "", "Claude" if x["found"] == "yes" else "not in the Claude export", x["exchange"], x["time"]])
os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
with open(os.path.join(ROOT, "data", "entries.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["e_number", "entry", "date", "where", "exchange", "sent_utc"]); w.writerows(rows)
wk = collections.Counter()
for r in rows:
    d = dt.date.fromisoformat(r[2]); wk[((d - dt.timedelta(days=d.weekday())).isoformat(), r[3])] += 1
weeks = sorted(set(k for k, _ in wk))
with open(os.path.join(ROOT, "data", "entries_by_week.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["week_from_monday", "to_claude", "not_in_the_claude_export"])
    for k in weeks:
        w.writerow([k, wk[(k, "Claude")], wk[(k, "not in the Claude export")]])
print(len(rows), "entries,", sum(1 for r in rows if r[3] == "Claude"), "to Claude")
