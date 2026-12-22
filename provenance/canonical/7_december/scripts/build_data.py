# Build a ledger chunk's tables from its crosswalk (prov/crosswalk.csv), which places each ledger entry where it was written.
# usage (from the chunk folder): python3 scripts/build_data.py
#   writes data/by_month.csv, data/conversations.csv, data/evidence.csv, data/placements.csv
import collections, csv, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(ROOT, "prov", "crosswalk.csv"), encoding="utf-8")))
placed = [r for r in rows if r["status"] == "placed"]
conv = lambda r: re.sub(r" \[.*", "", r["written_in"])
cid = lambda r: (re.search(r"\[([0-9a-f-]{36})\]", r["written_in"]) or re.search(r"(.*)", "")).group(1)
os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
with open(os.path.join(ROOT, "data", "placements.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["entry", "kind", "written_utc", "conversation", "confidence"])
    for r in placed:
        w.writerow([r["round"], "pass" if r["round"].startswith("Pass") else "round", r["written_at"], conv(r), r["confidence"]])
by = collections.Counter((r["written_at"][:7], r["confidence"]) for r in placed)
kind = lambda e: ("marker" if e.startswith("round marker written") else "mention" if e.startswith("round mentioned")
                  else "prompt" if e.startswith("prompt quoted") else "many-round marker")
bk = collections.Counter((r["written_at"][:7], kind(r["evidence"])) for r in placed)
months = sorted(set(m for m, _ in by))
with open(os.path.join(ROOT, "data", "by_month.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["month", "placed", "high", "medium", "low", "by_marker", "by_mention", "by_prompt", "by_many_round_marker"])
    for m in months:
        w.writerow([m, sum(by[(m, c)] for c in ("high", "medium", "low")), by[(m, "high")], by[(m, "medium")], by[(m, "low")],
                    bk[(m, "marker")], bk[(m, "mention")], bk[(m, "prompt")], bk[(m, "many-round marker")]])
cs = collections.defaultdict(list)
for r in placed:
    cs[(conv(r), cid(r))].append(r["written_at"])
with open(os.path.join(ROOT, "data", "conversations.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["conversation", "id", "entries_written", "first_utc", "last_utc"])
    for (name, i), ts in sorted(cs.items(), key=lambda kv: min(kv[1])):
        w.writerow([name, i, len(ts), min(ts), max(ts)])
ev = collections.Counter("not placed on its own; it lies between placed entries" if r["evidence"].startswith("not placed on its own")
                         else r["evidence"] for r in rows)
with open(os.path.join(ROOT, "data", "evidence.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["evidence", "entries"])
    for k, n in ev.most_common():
        w.writerow([k, n])
nums = [int(m.group(1)) for r in rows for m in [re.match(r"R(\d+)$", r["round"])] if m]
npass = sum(1 for r in rows if r["round"].startswith("Pass"))
print("entries %d (passes %d, rounds %d, R%d to R%d); placed %d; between %d" % (len(rows), npass, len(rows) - npass, min(nums), max(nums),
      len(placed), len(rows) - len(placed)))
