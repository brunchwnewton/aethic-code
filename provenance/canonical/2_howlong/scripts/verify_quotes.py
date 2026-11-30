# Check every quotation in reading.md against its source: the chat log (prov/chats.jsonl, prompts and replies), the paper
# (input/howlong.tex), the long paper (input/1_Aethic_Reasoning.tex), or the export's placeholder line for a tool call. A quotation followed by "(Ex. N" must be in
# exchange N: its prompt or the replies that follow it.
# usage (from the chunk folder): python3 scripts/verify_quotes.py [reading.md]
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def norm(s):
    for a, b in (("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"'), ("\u00a0", " "), ("\u2014", "-"), ("\u2013", "-"),
                 ("``", '"'), ("''", '"'), ("---", "-"), ("--", "-"), ("\\%", "%"), ("\\&", "&"), ("\\_", "_"), ("~", " ")):
        s = s.replace(a, b)
    s = re.sub(r"\\(?:emph|textit|textbf|texttt|textsc)\{([^{}]*)\}", r"\1", s)
    s = s.replace('"', "'")          # quotation marks inside a quotation: the reading writes them single
    s = s.replace("$", "")           # inline math in the papers and the replies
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
for name, fn in (("howlong.tex", "howlong.tex"), ("long paper", "1_Aethic_Reasoning.tex")):
    p = os.path.join(ROOT, "input", fn)
    if os.path.exists(p):
        SRC[name] = norm(open(p, encoding="utf-8").read())
# the export's placeholder line for a tool call, which the reading quotes from his July record; chat_provenance.py 3.3 keeps
# it out of the chat log
SRC["export placeholder"] = norm("This block is not supported on your current device yet.")
body = R.split("## Sources")[0]
bad, found, n = 0, {}, 0
for m in re.finditer(r'"([^"\n]*?)"', body):
    q = m.group(1)
    if len(q.strip()) < 4:
        continue
    n += 1
    qn = norm(unmd(q))
    where = ["Ex. %d" % k for k, t in EX.items() if qn in t]
    where += [k for k, t in SRC.items() if qn in t]
    if not where:
        bad += 1
        print("NOT FOUND: " + q[:110])
        continue
    par = re.match(r"\s*[,.;:]?\s*\(([^)\n]*)\)", body[m.end():m.end() + 80])     # a citation right after the quotation
    if par and "Ex." in par.group(1):
        cited = set()
        for a, b in re.findall(r"(\d+)(?:\s+to\s+(\d+))?", par.group(1).split("Ex.", 1)[1]):
            cited |= set(range(int(a), int(b or a) + 1))
        if not any("Ex. %d" % c in where for c in cited):
            bad += 1
            print("MISCITED: cited (%s), found in %s: %s" % (par.group(1), ", ".join(where[:4]), q[:80]))
    kind = "chat log" if where[0].startswith("Ex.") else where[0]
    found[kind] = found.get(kind, 0) + 1
print("%d quotations checked; %d problems; found in: %s" % (n, bad, found))
sys.exit(1 if bad else 0)
