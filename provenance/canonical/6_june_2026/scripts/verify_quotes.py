# Check every quotation in reading.md against its source: this chunk's chat log (prov/chats.jsonl, prompts and replies),
# chunk 1's chat log (../1_ledger/prov/chats.jsonl, which keeps his prompt of July 25, 2026 about this thread), or the long
# Aethic paper (in his folder only: the copy in ../5_footnotes/input/). A quotation followed by "(Ex. N" must be in exchange N
# of this thread: its prompt or the replies that follow it.
# usage (from the chunk folder): python3 scripts/verify_quotes.py [reading.md]
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def norm(s):
    for a, b in (("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"'), ("\u00a0", " "), ("\u2014", "-"), ("\u2013", "-"),
                 ("``", '"'), ("''", '"'), ("---", "-"), ("--", "-"), ("\\%", "%"), ("\\&", "&"), ("\\_", "_"), ("~", " ")):
        s = s.replace(a, b)
    s = re.sub(r"\\(?:emph|textit|textbf|texttt|textsc)\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\cite\{[^{}]*\}", "", s)
    s = s.replace("*", "")            # emphasis in the replies' Markdown
    s = s.replace('"', "'")           # quotation marks inside a quotation: the reading writes them single
    return re.sub(r"\s+", " ", s).strip()


def unmd(s):
    return re.sub(r"\\([!*_#\[\]()\-+.`>|~\\])", r"\1", s)


R = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "reading.md"), encoding="utf-8").read()
EX = {}
for line in open(os.path.join(ROOT, "prov", "chats.jsonl"), encoding="utf-8"):
    if line.strip():
        m = json.loads(line)
        if m.get("exchange") is not None and m.get("text"):
            EX.setdefault(m["exchange"], []).append(norm(m["text"]))
EX = {k: " \n ".join(v) for k, v in EX.items()}
SRC = {}
p = os.path.join(ROOT, "..", "1_ledger", "prov", "chats.jsonl")
if os.path.exists(p):
    SRC["chunk 1's chat log"] = norm(" \n ".join(json.loads(l).get("text") or "" for l in open(p, encoding="utf-8") if l.strip()))
p = os.path.join(ROOT, "..", "5_footnotes", "input", "1_Aethic_Reasoning.tex")
if os.path.exists(p):
    SRC["long paper"] = norm(open(p, encoding="utf-8").read())
body = R.split("## Sources")[0]
bad, found, n, skipped = 0, {}, 0, 0
for m in re.finditer(r'"([^"\n]*?)"', body):
    q = m.group(1)
    if len(q.strip()) < 4:
        continue
    n += 1
    qn = norm(unmd(q))
    where = ["Ex. %d" % k for k, t in EX.items() if qn in t]
    where += [k for k, t in SRC.items() if qn in t]
    if not where:
        sent = body[max(0, body.rfind("\n", 0, m.start())):body.find("\n", m.end())]
        if "long paper" not in SRC and "long Aethic paper" in sent:
            skipped += 1                # the paper's own words, checked only where the paper's copy is at hand
            continue
        bad += 1
        print("NOT FOUND: " + q[:110])
        continue
    par = re.match(r"\s*[,.;:?!]?\s*\(([^)\n]*)\)", body[m.end():m.end() + 80])     # a citation right after the quotation
    if par and "Ex." in par.group(1):
        cited = set()
        for a, b in re.findall(r"(\d+)(?:\s+to\s+(\d+))?", par.group(1).split("Ex.", 1)[1]):
            cited |= set(range(int(a), int(b or a) + 1))
        if not any("Ex. %d" % c in where for c in cited):
            bad += 1
            print("MISCITED: cited (%s), found in %s: %s" % (par.group(1), ", ".join(where[:4]), q[:80]))
    kind = "chat log" if where[0].startswith("Ex.") else where[0]
    found[kind] = found.get(kind, 0) + 1
print("%d quotations checked; %d problems; found in: %s%s" % (n, bad, found,
      ("; %d from the long paper not checked here (its copy is in his folder only)" % skipped) if skipped else ""))
sys.exit(1 if bad else 0)
