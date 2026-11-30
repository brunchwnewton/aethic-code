"""Chunk 6: the tables of the thread, from the chat log and PhilArchive's list of versions.

usage (from the chunk folder): python3 scripts/build_data.py  ->  data/exchanges.csv, data/versions.csv, data/sittings.csv

data/exchanges.csv  one row per exchange of the thread, 1 to 121: when the prompt was sent and first answered (UTC),
                    the words of the prompt and of the visible replies, the tools the replies used, the files attached,
                    and whether the exchange is kept (an exchange left out at the author's choice has only its run's span).
data/versions.csv   the versions of the long paper uploaded to PhilArchive from a day before the thread to a day after it
                    (from chunk 4's data/philarchive_versions.csv, PhilArchive's archival history); for each one uploaded
                    while the thread ran, the last exchange sent before it.
data/sittings.csv   the thread's sittings, runs of exchanges with no pause of more than two hours, in ET. Standard library only.
"""
import csv, datetime as dt, json, os, re
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ET = ZoneInfo("America/New_York")
N = 121                     # exchanges on the thread, the five left out included
words = lambda s: len(re.findall(r"\S+", s or ""))
utc = lambda s: dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)

recs = [json.loads(l) for l in open(os.path.join(ROOT, "prov", "chats.jsonl"), encoding="utf-8") if l.strip()]
ex = {}
for r in recs:
    if r.get("type") == "message":
        ex.setdefault(r["exchange"], []).append(r)
left = [r for r in recs if r.get("type") == "omitted"]
rows = []
for n in range(1, N + 1):
    ms = ex.get(n)
    if not ms:
        rows.append({"exchange": n, "prompt_utc": "", "first_reply_utc": "", "prompt_words": "", "reply_words": "", "tools": "",
                     "files": "", "kept": "no, left out at the author's choice"})
        continue
    h = [m for m in ms if m["sender"] == "human"]
    a = [m for m in ms if m["sender"] == "assistant"]
    assert len(h) == 1, n
    rows.append({"exchange": n, "prompt_utc": h[0]["time"], "first_reply_utc": a[0]["time"] if a else "",
                 "prompt_words": words(h[0]["text"]), "reply_words": sum(words(m["text"]) for m in a),
                 "tools": sum(sum((m.get("tools") or {}).values()) for m in a), "files": len(h[0].get("files") or []), "kept": "yes"})
assert sum(1 for r in rows if r["kept"] == "yes") == len(ex) and sum(r["exchanges"] for r in left) == N - len(ex)
os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
with open(os.path.join(ROOT, "data", "exchanges.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)

src = os.path.join(ROOT, "..", "4_aethic_2024", "data", "philarchive_versions.csv")
sent = [(utc(r["prompt_utc"]), r["exchange"]) for r in rows if r["prompt_utc"]]
start = min(utc(r["from"]) for r in left + [{"from": rows[1]["prompt_utc"]}])      # the thread's first message (Ex. 1, left out)
end = max(utc(m["time"]) for ms in ex.values() for m in ms)                        # its last reply
out = []
for v in csv.DictReader(open(src, encoding="utf-8")):
    t = utc(v["uploaded_utc"])
    if start - dt.timedelta(days=1) <= t <= end + dt.timedelta(days=1):
        during = start <= t <= end
        before = [e for s, e in sent if s <= t]
        out.append({"version": v["version"], "uploaded_utc": v["uploaded_utc"], "uploaded_et": t.astimezone(ET).strftime("%Y-%m-%d %H:%M"),
                    "while_thread_ran": "yes" if during else ("before" if t < start else "after"),
                    "last_exchange_before": before[-1] if during and before else ""})
with open(os.path.join(ROOT, "data", "versions.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)
# the sittings: runs of exchanges with no pause of more than two hours between prompts
kt = [(utc(r["prompt_utc"]), r["exchange"]) for r in rows if r["prompt_utc"]]
sit, cur = [], [kt[0]]
for x in kt[1:]:
    if x[0] - cur[-1][0] > dt.timedelta(hours=2):
        sit.append(cur); cur = [x]
    else:
        cur.append(x)
sit.append(cur)
last_reply = {n: max(utc(m["time"]) for m in ms) for n, ms in ex.items()}
srows = []
for i, sg in enumerate(sit, 1):
    a_, b_ = sg[0][1], sg[-1][1]
    vs = [o["version"] for o in out if o["while_thread_ran"] == "yes" and a_ <= int(o["last_exchange_before"]) <= b_]
    srows.append({"sitting": i, "first_exchange": a_, "last_exchange": b_, "exchanges_kept": len(sg),
                  "from_et": sg[0][0].astimezone(ET).strftime("%Y-%m-%d %H:%M"), "to_et": last_reply[b_].astimezone(ET).strftime("%Y-%m-%d %H:%M"),
                  "philarchive_versions": " ".join("v" + v for v in vs)})
with open(os.path.join(ROOT, "data", "sittings.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(srows[0]))
    w.writeheader()
    w.writerows(srows)
print("data/sittings.csv: %d sittings" % len(srows))
print("data/exchanges.csv: %d exchanges, %d kept; data/versions.csv: %d versions (%s)"
      % (len(rows), len(ex), len(out), ", ".join("v%s" % o["version"] for o in out)))
for o in out:
    print("  v%s %s ET, after exchange %s" % (o["version"], o["uploaded_et"], o["last_exchange_before"] or "-"))
