# Build chunk 2's tables from the chat log and the reading's fifteen edges.
# usage (from the chunk folder): python3 scripts/build_data.py
#   reads  prov/chats.jsonl, data/edges.json
#   writes data/exchanges.csv (every exchange: its prompt's time, the words of prompt and replies, left out or not)
#          data/edge_times.csv (each edge: when its prompt fixed it, when its equation came, the hours between)
import csv, datetime as dt, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = [json.loads(l) for l in open(os.path.join(ROOT, "prov", "chats.jsonl"), encoding="utf-8") if l.strip()]
t = lambda s: dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")
prompt, reply, pw, rw = {}, {}, {}, {}
for r in rows:
    if r["type"] != "message":
        continue
    e = r["exchange"]
    if r["sender"] == "human":
        prompt.setdefault(e, r["time"]); pw[e] = pw.get(e, 0) + len((r["text"] or "").split())
    else:
        reply.setdefault(e, r["time"]); rw[e] = rw.get(e, 0) + len((r["text"] or "").split())
N = 160
left = [e for e in range(1, N + 1) if e not in prompt]
with open(os.path.join(ROOT, "data", "exchanges.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["exchange", "prompt_utc", "first_reply_utc", "prompt_words", "reply_words", "kept"])
    for e in range(1, N + 1):
        w.writerow([e, prompt.get(e, ""), reply.get(e, ""), pw.get(e, ""), rw.get(e, ""), "no" if e in left else "yes"])
E = json.load(open(os.path.join(ROOT, "data", "edges.json"), encoding="utf-8"))
out = []
for x in E["edges"]:
    f0 = min(x["fixed"])
    s_after = [s for s in sorted(x["supplied"]) if s >= f0]
    s0 = s_after[0]
    came = prompt[s0] if x["by"] == "his" else reply[s0]
    hours = (t(came) - t(prompt[f0])).total_seconds() / 3600
    out.append(dict(row=x["row"], edge=x["edge"], by=x["by"], fixed_ex=f0, fixed_utc=prompt[f0], equation_ex=s0, equation_utc=came,
                    hours=round(hours, 2), same_exchange="yes" if s0 == f0 else "no", before_fixed=",".join(str(s) for s in x["supplied"] if s < f0)))
with open(os.path.join(ROOT, "data", "edge_times.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader(); w.writerows(out)
days = {}
for e, s in prompt.items():
    days[s[:10]] = days.get(s[:10], 0) + 1
print("exchanges %d kept, %d left out; prompts by day %s" % (len(prompt), len(left), dict(sorted(days.items()))))
for o in out:
    print("%2d %-5s Ex.%-3d -> Ex.%-3d %7.2f h  %s" % (o["row"], o["by"], o["fixed_ex"], o["equation_ex"], o["hours"], o["edge"][:50]))
