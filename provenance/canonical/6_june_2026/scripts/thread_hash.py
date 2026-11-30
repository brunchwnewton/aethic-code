"""Chunk 6: the thread's SHA-256 by the method of his own provenance record of July 25, 2026.

usage (from the chunk folder, in his folder only, where ../../export/ holds the Claude data export):
    python3 scripts/thread_hash.py

On July 25, 2026 he pasted into the conversation "Aethic reasoning and counterfactual implications" a provenance record
of this thread (chunk 1's chat log keeps that prompt). Its header gives the thread's SHA-256, 8c49b57c..., computed as the
SHA-256 of json.dumps of a list of {id, parent, sender, created_at, text}, one per message in thread order, with
sort_keys=True, separators=(',', ':'), ensure_ascii=False, encoded UTF-8. This recomputes it from the export of November 28,
2026, following the parent pointers back from the thread's last message. Standard library only.
"""
import glob, hashlib, json, os, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONV, LEAF = "cc391ea6-0d61-4a4e-9c76-ab11b2d3c1e4", "019ebd3a-ff2c-7a7c-8f8b-9f882d09e65e"
JULY = "8c49b57c6cc3425a56e07daa0472324d5bbff83bb05663323e721f89e4583eb5"
zips = sorted(glob.glob(os.path.join(ROOT, "..", "..", "export", "conversations-*.zip")))
if not zips:
    sys.exit("the export is not here: this check runs only in his folder, with ../../export/")
for zp in zips:
    data = json.load(zipfile.ZipFile(zp).open("conversations.json"))
    conv = next((c for c in data if c.get("uuid") == CONV), None)
    if conv:
        break
else:
    sys.exit("the conversation is not in the export")
by = {m["uuid"]: m for m in conv["chat_messages"]}
thread, u = [], LEAF
while u in by:
    thread.append(by[u])
    u = by[u].get("parent_message_uuid")
thread.reverse()
recs = [{"id": m["uuid"], "parent": m.get("parent_message_uuid"), "sender": m["sender"], "created_at": m["created_at"],
         "text": m.get("text") or ""} for m in thread]
h = hashlib.sha256(json.dumps(recs, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()
print("%d messages, %s to %s" % (len(thread), thread[0]["created_at"], thread[-1]["created_at"]))
print("SHA-256 %s: %s" % (h, "the same as his record of July 25, 2026" if h == JULY else "NOT the hash of his record of July 25, 2026"))
sys.exit(0 if h == JULY else 1)
