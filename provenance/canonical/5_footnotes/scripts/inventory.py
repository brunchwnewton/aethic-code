"""Chunk 5: every passage the three long papers quote verbatim from the author's messages, as one list.

Reads input/1_Aethic_Reasoning.tex, input/3_Nexic_Reasoning.tex, input/golden_reasoning.tex (the papers as of
November 29, 2026) and writes
  input/footnote_log.md   one entry per quoted passage under a "## " heading, in plain text, for
                          chat_provenance.py --log (never deposited: it is the papers' own text)
  data/quotes.csv         one row per entry: where it stands, its printed date line, its length, its opening words
                          and the SHA-256 of its plain text.

What counts as an entry, in four kinds:
  prompt    every typewriter passage of five or more words in a footnote. By the papers' rule typewriter type is
            kept for the author's messages to the AI, so each is a prompt as he sent it.
  note      a footnote that opens with a date line and gives the author's note in the text font, unless the
            paper marks the note as written by the AI or in its own voice (listed in NOT_HIS below).
  words     a footnote that quotes the author verbatim in the text font without a date line: "in the author's
            words", or an entry of his journal reproduced verbatim.
  body      a passage the Golden paper sets down verbatim in its body, and the footnotes inside it.
Footnotes the papers write in the author's first person as part of their own text are not quotations and are
not entries. Standard library only.
"""
import csv, hashlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHUNK = os.path.dirname(HERE)
PAPERS = [("1_Aethic_Reasoning.tex", "long Aethic paper"), ("3_Nexic_Reasoning.tex", "long Nexic paper"),
          ("golden_reasoning.tex", "Golden reasoning paper")]
# dated footnotes in the text font that are not the author's words, identified by their opening
NOT_HIS = [("1_Aethic_Reasoning.tex", r"\textit{August 19, 2026}. This paragraph is the canonical landing", "the paper's own voice"),
           ("1_Aethic_Reasoning.tex", r"\textit{An AI-generated note, marked as such", "written by the AI, marked so"),
           ("1_Aethic_Reasoning.tex", r"\textit{A prospect, recorded (unpacked by Claude", "written by the AI, marked so")]
WORDS_MARK = re.compile(r"^\s*(?:Provenance, in the author's words:|In the author's words\.|Original journal entry:)")
BODY_OPEN = [r"\noindent I have suspected since at least 2021 that Donald Trump",
             r"\noindent An example of where I might use Departric invalidity explicitly"]


def live_text(path):
    """The source with comment lines blanked and trailing comments cut, line numbers kept."""
    out = []
    for line in open(path, encoding="utf-8").read().split("\n"):
        if line.lstrip().startswith("%"):
            out.append("")
            continue
        m = re.search(r"(?<!\\)%", line)
        out.append(line[:m.start()] if m else line)
    return "\n".join(out)


def group_end(t, k):
    """Index just past the brace that closes the group opened before position k."""
    d, p = 1, k
    while d > 0 and p < len(t):
        c = t[p]
        if c == "\\":
            p += 2
            continue
        if c == "{":
            d += 1
        elif c == "}":
            d -= 1
        p += 1
    return p


def groups(t, opener):
    res, i = [], 0
    while True:
        j = t.find(opener, i)
        if j < 0:
            return res
        k = j + len(opener)
        res.append((j, k, group_end(t, k)))
        i = k


SYM = [(r"\textbackslash{}", "\\"), (r"\textasciicircum{}", "^"), (r"\textasciitilde{}", "~"), (r"\textbar{}", "|"),
       (r"\textless{}", "<"), (r"\textgreater{}", ">"), (r"\{", "{"), (r"\}", "}"), (r"\_", "_"), (r"\&", "&"),
       (r"\%", "%"), (r"\$", "$"), (r"\#", "#"), ("``", '"'), ("''", '"'), ("---", "\u2014"), ("--", "\u2013")]


def plain(s):
    """LaTeX of a quoted passage to plain text, near enough for phrase matching and for reading."""
    s = re.sub(r"\\(?:url|nolinkurl)\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\href\{[^{}]*\}\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\(?:ref|autoref|eqref|label|cite|citep|citet)(?:\[[^\]]*\])?\{[^{}]*\}", " ", s)
    s = re.sub(r"\\providecommand\{\\[a-zA-Z]+\}\{(?:[^{}]|\{[^{}]*\})*\}", " ", s)
    s = re.sub(r"\\setlength\{\\?[a-zA-Z]+\}\{[^{}]*\}|\\[vh]space\*?\{[^{}]*\}|\\(?:begin|end)\{[^{}]*\}", " ", s)
    for a, b in SYM:
        s = s.replace(a, b)
    s = re.sub(r"\\\\(\[[^\]]*\])?|\\par\b|\\newline\b", "\n", s)
    for _ in range(4):
        s = re.sub(r"\\(?:emph|textit|textbf|texttt|textup|textsf|textsc|mbox|text|mathrm|mathbf|underline|ul)\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\(?:scriptsize|footnotesize|small|ttfamily|nopagebreak|noindent|medskip|smallskip|bigskip|normalfont|itshape|upshape)\b", " ", s)
    s = re.sub(r"\\[a-zA-Z]+\*?", " ", s)
    s = s.replace("{", "").replace("}", "").replace("~", " ").replace("$", "")
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r" *\n *", "\n", s)
    return s.strip()


def nwords(s):
    return len(re.sub(r"\\[a-zA-Z]+", " ", s).split())


def headings(t):
    """(position, title) of every sectioning command, for naming where an entry stands."""
    return [(m.start(), re.sub(r"\s+", " ", m.group(2)).strip())
            for m in re.finditer(r"\\(section|subsection|subsubsection|paragraph)\*?\{((?:[^{}]|\{[^{}]*\})*)\}", t)]


def where(heads, pos):
    last = ""
    for p, title in heads:
        if p > pos:
            break
        last = title
    return plain(last)[:90]


def date_lines(text):
    """The date lines printed before a passage, in order: italic groups that carry a date, a time or a placeholder."""
    found = []
    for m in re.finditer(r"\\textit\{((?:[^{}]|\{[^{}]*\})*)\}", text):
        g = m.group(1)
        if re.search(r"20\d\d|\d{1,2}:\d\d|later|continued|same day|TIMESTAMP", g):
            found.append(plain(g))
    return found


def date_line(text):
    lines = date_lines(text)
    return lines[-1] if lines else ""


MONTHS = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def parse_date_line(s, prev=None):
    """A printed date line as (date, clock, zone, relation): date YYYY-MM-DD, clock as printed (H:MM AM/PM or
    HH:MM:SS), zone as printed (ET, UTC, Edinburgh, an offset, or '' for none), relation 'later' where the line
    dates a note by the one before it. prev is the parse of the line before, inside the same footnote."""
    date = clock = zone = rel = ""
    if not s:
        return date, clock, zone, rel
    if "TIMESTAMP" in s and "TODO" in s:
        return "", "", "", "placeholder"
    m = re.search(r"\b(20\d\d)-(\d\d)-(\d\d)T(\d\d:\d\d(?::\d\d)?)(?:\.\d+)?(Z|[+-]\d\d:\d\d)?", s)
    if m:
        return "%s-%s-%s" % m.group(1, 2, 3), m.group(4), ("UTC" if m.group(5) == "Z" else (m.group(5) or "")), ""
    m = re.search(r"\b(20\d\d)-(\d\d)-(\d\d)\b", s)
    if m:
        date = "%s-%s-%s" % m.group(1, 2, 3)
    else:
        m = re.search(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+(\d{1,2}),?\s+(20\d\d)", s)
        if m:
            date = "%s-%02d-%02d" % (m.group(3), MONTHS[m.group(1).lower()], int(m.group(2)))
        else:
            m = re.search(r"\b(\d{1,2})/(\d{1,2})/(20\d\d)\b", s)
            if m:
                date = "%s-%02d-%02d" % (m.group(3), int(m.group(1)), int(m.group(2)))
    c = re.search(r"\b(\d{1,2}:\d\d)\s*([AP]M)\b", s)
    if c:
        clock = "%s %s" % (c.group(1), c.group(2))
    z = re.search(r"\b(ET|EST|EDT|UTC)\b|Edinburgh", s)
    if z:
        zone = z.group(0)
    if re.search(r"later|continued|same day", s):
        rel = "later"
        if not date and prev:
            date = prev[0]
    return date, clock, zone, rel


def printed(text):
    """Parse every date line before a passage, carrying each line's date to the 'later' lines after it."""
    prev = None
    for line in date_lines(text):
        prev = parse_date_line(line, prev)
    return prev or ("", "", "", "")


def collect():
    entries, skipped = [], []
    for fname, pname in PAPERS:
        path = os.path.join(CHUNK, "input", fname)
        t = live_text(path)
        heads = headings(t)
        notes = sorted(groups(t, "\\footnote{") + groups(t, "\\footnotetext{"))
        line_of = lambda pos: t.count("\n", 0, pos) + 1
        for j, k, p in notes:
            body = t[k:p - 1]
            tts = []
            for m in re.finditer(r"\\texttt\{|\{\\ttfamily", body):
                kk = m.end() if m.group(0).startswith("\\texttt") else m.start() + 1
                pp = group_end(body, kk)
                seg = body[kk:pp - 1]
                if nwords(seg) >= 5:
                    tts.append((kk, pp, seg))
            if tts:
                for kk, pp, seg in tts:
                    entries.append(dict(kind="prompt", paper=fname, pname=pname, line=line_of(k + kk), section=where(heads, j),
                                        date=date_line(body[:kk]), parsed=printed(body[:kk]), tex=seg))
                continue
            opening = body.lstrip()
            if re.match(r"\\textit\{[^}]*20\d\d", opening):
                why = [w for f, start, w in NOT_HIS if f == fname and opening.startswith(start)]
                if why:
                    skipped.append((fname, line_of(k), why[0]))
                    continue
                m = re.match(r"\\textit\{((?:[^{}]|\{[^{}]*\})*)\}", opening)
                rest = opening[m.end():]
                entries.append(dict(kind="note", paper=fname, pname=pname, line=line_of(k), section=where(heads, j),
                                    date=plain(m.group(1)), parsed=parse_date_line(plain(m.group(1))), tex=rest))
            elif WORDS_MARK.match(opening):
                entries.append(dict(kind="words", paper=fname, pname=pname, line=line_of(k), section=where(heads, j),
                                    date=date_line(opening[:600]), parsed=printed(opening[:600]), tex=opening))
        if fname == "golden_reasoning.tex":
            for start in BODY_OPEN:
                i = t.find(start)
                assert i >= 0, start
                end = t.find("\n", i)
                para = t[i:end]
                # the paragraph without its footnotes (each footnote, being the author's words too, is its own entry)
                stripped, q = "", 0
                for jj, kk, pp in sorted(groups(para, "\\footnote{")):
                    stripped += para[q:jj]
                    entries.append(dict(kind="body", paper=fname, pname=pname, line=line_of(i + kk),
                                        section=where(heads, i), date="", parsed=("", "", "", ""), tex=para[kk:pp - 1]))
                    q = pp
                stripped += para[q:]
                intro = t[max(0, i - 900):i]
                d = re.findall(r"as written on (20\d\d-\d\d-\d\d)", intro)
                entries.append(dict(kind="body", paper=fname, pname=pname, line=line_of(i), section=where(heads, i),
                                    date=d[-1] if d else "", parsed=parse_date_line(d[-1] if d else ""), tex=stripped))
    order = {f: n for n, (f, _) in enumerate(PAPERS)}
    entries.sort(key=lambda e: (order[e["paper"]], e["line"]))
    return entries, skipped


def main():
    entries, skipped = collect()
    log = ["# Chunk 5: the passages the three long papers quote verbatim from the author's messages",
           "",
           "Made by scripts/inventory.py from the papers in input/. One entry per passage, in the papers' order.", ""]
    rows = []
    for n, e in enumerate(entries, 1):
        text = plain(e["tex"])
        e["n"] = n
        e["id"] = "F%03d" % n
        # the heading gives the printed date in ISO form and no month name, so the provenance tool reads no date from it
        # and sets no date filter: where a printed date is wrong, the message that carries the passage is still found
        date, clock, zone, rel = e["parsed"]
        stamp = " ".join(x for x in (date, clock, zone) if x) or ("a placeholder" if rel == "placeholder" else "none")
        if rel == "later":
            stamp += ", a later note"
        head = "%s %s, %s, line %d, date line %s" % (e["id"], e["kind"], e["pname"], e["line"], stamp)
        assert not re.search(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d", head), head
        log += ["## " + head, "", text, ""]
        words = re.findall(r"\S+", text)
        rows.append({"entry": e["id"], "kind": e["kind"], "paper": e["paper"], "line": e["line"], "section": e["section"],
                     "date_line": e["date"], "printed_date": date, "printed_clock": clock, "printed_zone": zone,
                     "printed_relation": rel, "words": len(words), "opening": " ".join(words[:12]),
                     "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest()})
    with open(os.path.join(CHUNK, "input", "footnote_log.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(log))
    with open(os.path.join(CHUNK, "data", "quotes.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    by = {}
    for r in rows:
        by[(r["paper"], r["kind"])] = by.get((r["paper"], r["kind"]), 0) + 1
    print("entries", len(rows), by)
    print("not the author's words, left out:", skipped)


if __name__ == "__main__":
    main()
