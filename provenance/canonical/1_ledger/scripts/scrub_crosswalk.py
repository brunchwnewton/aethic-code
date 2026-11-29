# Keep prov/crosswalk.csv to the kept record: a directing prompt that is not in prov/chats.jsonl is not quoted.
# chat_provenance.py 3.0 and 3.1 wrote the opening of every directing prompt into crosswalk.csv, the prompts of exchanges
# the omit list removed from chats.md included; version 3.2 no longer does. This applies the same rule to chunk 1, which
# was built with 3.0: a directing prompt that is not in the kept record (prov/chats.jsonl) is left empty, and
# prov/manifest.json records the change and the crosswalk's new SHA-256. Running it again changes nothing.
# usage (from the chunk folder): python3 scripts/scrub_crosswalk.py
import csv, hashlib, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROV = os.path.join(ROOT, "prov")
NOTE = ""


def norm(s):
    return re.sub(r"\s+", " ", s or "").strip()


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


kept = []
for line in open(os.path.join(PROV, "chats.jsonl"), encoding="utf-8"):
    if line.strip():
        m = json.loads(line)
        if m.get("type") == "message" and m.get("sender") == "human":
            kept.append(norm(m.get("text")))
kept = "\n".join(kept)
path = os.path.join(PROV, "crosswalk.csv")
with open(path, encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
changed = []
for r in rows:
    d = r["directing_prompt"]
    if r["status"] == "placed" and d and d not in (NOTE, "(not in the sources)") and norm(d)[:200] not in kept:
        r["directing_prompt"] = NOTE
        changed.append(r["round"])
if changed:
    before = sha(path)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    mpath = os.path.join(PROV, "manifest.json")
    m = json.load(open(mpath, encoding="utf-8"))
    m["outputs"]["crosswalk.csv"] = sha(path)
    m.setdefault("after_build", []).append({
        "file": "crosswalk.csv", "by": "scripts/scrub_crosswalk.py", "sha256_before": before,
        "what": "the directing-prompt cell left empty for %s, whose directing exchange is not in the kept record"
                % ", ".join(changed)})
    with open(mpath, "w", encoding="utf-8") as f:
        f.write(json.dumps(m, ensure_ascii=False, indent=2))
print("crosswalk.csv: %d directing prompt%s left out%s" % (len(changed), "" if len(changed) == 1 else "s",
                                                           (" (" + ", ".join(changed) + ")") if changed else ""))
