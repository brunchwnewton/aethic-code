# Keep the placeholder lines of the export out of the replies. chat_provenance.py 3.0 to 3.2 took a reply whose export blocks
# hold no text (one of tool calls only) from the export's flattened text field, which writes "This block is not supported on
# your current device yet." in a code block for each tool call; version 3.3 leaves such a reply without text. This applies the
# same rule to chunk 1, which was built with 3.0 (its replies of this kind carry no hidden reasoning, only the placeholders):
# a reply whose text is nothing but those placeholders is left without text in prov/chats.md and prov/chats.jsonl, and
# prov/manifest.json records the change and the files' new SHA-256. Running it again changes nothing.
# usage (from the chunk folder): python3 scripts/scrub_fallback.py
import hashlib, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROV = os.path.join(ROOT, "prov")
PH = re.compile(r"```\nThis block is not supported on your current device yet\.\n```")
HEAD = re.compile(r"\*\*Claude\*\*(?: \([^)\n]*\))?\n\n")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


jpath, mdpath = os.path.join(PROV, "chats.jsonl"), os.path.join(PROV, "chats.md")
recs = [json.loads(l) for l in open(jpath, encoding="utf-8") if l.strip()]
targets, mixed = [], 0
for r in recs:
    if r.get("type") == "message" and r.get("sender") == "assistant" and PH.search(r.get("text") or ""):
        if PH.sub("", r["text"]).strip():
            mixed += 1                      # placeholders beside real text: left as they are
        else:
            targets.append(r)
md = open(mdpath, encoding="utf-8").read()
out, pos, done = [], 0, 0
for r in targets:
    t = r["text"]
    while True:
        h = HEAD.search(md, pos)
        assert h, "reply not found in chats.md"
        if md.startswith(t + "\n\n", h.end()):
            out.append(md[pos:h.end()]); pos = h.end() + len(t) + 2; done += 1
            break
        out.append(md[pos:h.end()]); pos = h.end()
out.append(md[pos:])
assert done == len(targets)
if targets:
    before_md, before_j = sha(mdpath), sha(jpath)
    open(mdpath, "w", encoding="utf-8").write("".join(out))
    for r in targets:
        r["text"] = ""
    with open(jpath, "w", encoding="utf-8") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    mpath = os.path.join(PROV, "manifest.json")
    m = json.load(open(mpath, encoding="utf-8"))
    m["outputs"]["chats.md"] = sha(mdpath)
    m["outputs"]["chats.jsonl"] = sha(jpath)
    what = ("the text of %d replies left empty: each was nothing but the export's placeholder line for a tool call "
            "(\"This block is not supported on your current device yet.\"), which chat_provenance.py 3.0 took from the "
            "export's flattened text field and version 3.3 no longer does" % len(targets))
    m.setdefault("after_build", []).extend([
        {"file": "chats.md", "by": "scripts/scrub_fallback.py", "sha256_before": before_md, "what": what},
        {"file": "chats.jsonl", "by": "scripts/scrub_fallback.py", "sha256_before": before_j, "what": what}])
    with open(mpath, "w", encoding="utf-8") as f:
        f.write(json.dumps(m, ensure_ascii=False, indent=2))
print("chats.md, chats.jsonl: %d replies of placeholders only left without text; %d with placeholders beside text left as they are"
      % (len(targets), mixed))
