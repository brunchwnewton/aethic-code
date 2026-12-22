# data/journal_entries.csv: the entries of his four journal files, May 5, 2025 to November 17, 2026 (and two of September 30, 2024), with their times.
# data/journal_clock.csv:   the journal's clock against the platform's, where an entry quotes a conversation that is in his Claude export.
# usage (from the chunk folder):
#   python3 scripts/journal.py FILE1.docx FILE2.docx FILE3.docx FILE4.docx [--export conversations-000.zip]
# Files 1 and 2 are "Generally Crappy Intermediate Active Reasoning Attempts 1" and "2" (his titles), file 3 "Journal Records to Save |
# October 6, 2026", file 4 "Journal Records Fall 2026". File 3 is on his site, in development/journals/; the others are not.
# The export is private; without it only the first table is written.
# An entry's time is the one in its heading, Eastern time. For the clock, each paragraph that has at least 14 words, in an entry from
# August 15, 2025 on, is looked for in every message of the export sent up to three days after the last entry; it counts as
# found in a message that holds at least 60 percent of its nine-word phrases, and its time is that of the earliest such message.
# Standard library only.
import argparse
import codecs
import collections
import csv
import datetime as dt
import hashlib
import html
import json
import os
import re
import statistics
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
HEAD = re.compile(r"(?:([A-Z][a-z]{2})[a-z]* (\d+), (20\d\d),? )?(\d+):(\d+) ([AP]M)")
MARKUP = re.compile(r"\$|\*\*|^#+ |^\s*[*\-] |\\\(|^---|^\|")
ap = argparse.ArgumentParser()
ap.add_argument("journals", nargs="+")
ap.add_argument("--export")
a = ap.parse_args()


def paragraphs(path):
    xml = zipfile.ZipFile(path).read("word/document.xml").decode("utf-8")
    for p in re.findall(r"<w:p[ >].*?</w:p>", xml, re.S):
        style = re.search(r'<w:pStyle w:val="([^"]+)"', p)
        text = "".join(html.unescape(t) if t else ("\n" if br else "\t")
                       for t, br, tab in re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>|(<w:br[^>]*/>)|(<w:tab/>)", p) if t or br or tab)
        yield (style.group(1) if style else ""), re.sub("[\u00a0\u202f\u2009\u2007]", " ", text)


def utc(t):
    """Eastern time to UTC, with daylight time from the second Sunday of March to the first of November."""
    summer = [(dt.datetime(2024, 3, 10, 2), dt.datetime(2024, 11, 3, 2)), (dt.datetime(2025, 3, 9, 2), dt.datetime(2025, 11, 2, 2)), (dt.datetime(2026, 3, 8, 2), dt.datetime(2026, 11, 1, 2))]
    return t + dt.timedelta(hours=4 if any(x <= t < y for x, y in summer) else 5)


entries = []
for number, path in enumerate(a.journals, 1):
    section, day, first = "", None, len(entries)
    for style, text in paragraphs(path):
        if style == "Heading3":
            m = HEAD.search(text)
            if not m:
                assert not text.strip(), text
                continue
            if m.group(1):
                day = (int(m.group(3)), MONTHS.index(m.group(1)) + 1, int(m.group(2)))
            hour = int(m.group(4)) % 12 + (12 if m.group(6) == "PM" else 0)
            entries.append({"file": number, "section": section, "time": dt.datetime(*day, hour, int(m.group(5))), "text": []})
        elif style == "Heading2":
            section = text.strip() or section
        elif len(entries) > first:
            entries[-1]["text"] += text.split("\n")
    print("file %d:" % number, len(entries) - first, "entries, SHA-256", hashlib.sha256(open(path, "rb").read()).hexdigest())

os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
with open(os.path.join(ROOT, "data", "journal_entries.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["entry", "file", "time_eastern", "section", "words", "words_in_paragraphs_with_markup"])
    for i, e in enumerate(entries, 1):
        n = sum(len(p.split()) for p in e["text"])
        w.writerow([i, e["file"], e["time"].isoformat(timespec="minutes"), e["section"], n, sum(len(p.split()) for p in e["text"] if MARKUP.search(p))])
print(len(entries), "entries,", sum(len(p.split()) for e in entries for p in e["text"]), "words")
if not a.export:
    raise SystemExit


def phrases(s, n=9):
    words = re.sub(r"[^a-z0-9 ]", "", re.sub(r"\s+", " ", s.lower())).split()
    return [" ".join(words[i:i + n]) for i in range(len(words) - n + 1)]


def conversations(path):
    """The conversations of the export one at a time: the file is too large to load whole."""
    z = zipfile.ZipFile(path)
    name = [n for n in z.namelist() if n.endswith("conversations.json")][0]
    dec, utf, buf, begun = json.JSONDecoder(), codecs.getincrementaldecoder("utf-8")(), "", False
    with z.open(name) as f:
        while True:
            block = f.read(1 << 22)
            buf += utf.decode(block, not block)
            if not begun:
                buf, begun = buf[buf.index("[") + 1:], True
            pos = 0
            while True:
                while pos < len(buf) and buf[pos] in " \r\n\t,":
                    pos += 1
                if pos >= len(buf) or buf[pos] == "]":
                    break
                try:
                    c, pos = dec.raw_decode(buf, pos)
                except ValueError:
                    break
                yield c
            buf = buf[pos:]
            if not block:
                return


START = dt.datetime(2025, 8, 15)  # the export's first conversation on the framework is of August 22, 2025
index, pars = collections.defaultdict(set), []
for i, e in enumerate(entries):
    if e["time"] >= START:
        for p in e["text"]:
            g = phrases(p)
            if len(g) >= 6:
                pars.append((i, len(g)))
                for x in g:
                    index[x].add(len(pars) - 1)
times = sorted(utc(e["time"]) for e in entries if e["time"] >= START)
low, high = (times[0] - dt.timedelta(days=7)).isoformat(), (times[-1] + dt.timedelta(days=3)).isoformat()
found = {}
for c in conversations(a.export):
    for m in c.get("chat_messages") or []:
        t = m["created_at"][:19]
        if not low <= t < high:
            continue
        text = "\n".join(b.get("text") or "" for b in (m.get("content") or []) if isinstance(b, dict) and b.get("type") == "text")
        n = collections.Counter(k for x in set(phrases(text)) for k in index.get(x, ()))
        for k, v in n.items():
            if v >= 0.6 * pars[k][1] and (k not in found or t < found[k][0]):
                found[k] = (t, m["sender"], c.get("name") or "", hashlib.sha256(text.encode("utf-8")).hexdigest())
rows = collections.OrderedDict()
for k in sorted(found):
    rows.setdefault(pars[k][0], []).append(found[k])
lags = []
with open(os.path.join(ROOT, "data", "journal_clock.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["entry", "file", "heading_utc", "first_paragraph_found_utc", "minutes_after_heading", "paragraphs_found", "sender", "conversation", "message_sha256"])
    for i, hits in rows.items():
        head = utc(entries[i]["time"])
        t, sender, name, sha = hits[0]
        lag = (dt.datetime.fromisoformat(t) - head).total_seconds() / 60
        lags.append(lag)
        w.writerow([i + 1, entries[i]["file"], head.isoformat(timespec="minutes") + "Z", t + "Z", "%.1f" % lag, len(hits), {"human": "him", "assistant": "Claude"}[sender], name, sha])
print(len(lags), "entries found in the export; median", "%.1f" % statistics.median(lags), "minutes after the heading;",
      sum(1 for x in lags if -13 <= x <= 42), "between 13 minutes before it and 42 after")
