# data/suppositions.csv: how often his own paragraphs in journal files 1 and 2 (May 5, 2025 to May 25, 2026) use a word of supposing, by quarter.
# usage (from the chunk folder): python3 scripts/suppositions.py FILE1.docx FILE2.docx
# Words counted: maybe, perhaps, suppose, what if, could we, we could. Paragraphs with markup are left out, since most of them are pasted replies.
import collections, csv, html, os, re, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORDS = re.compile(r"\b(?:maybe|perhaps|suppose|what if|could we|we could)\b", re.I)
MARKUP = re.compile(r"\$|\*\*|^#+ |^\s*[*\-] |\\\(|^---|^\|")
HEAD = re.compile(r"([A-Z][a-z]{2})[a-z]* (\d+), (20\d\d)")
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
n = collections.OrderedDict()
for path in sys.argv[1:]:
    xml = zipfile.ZipFile(path).read("word/document.xml").decode("utf-8"); q = None
    for p in re.findall(r"<w:p[ >].*?</w:p>", xml, re.S):
        style = re.search(r'<w:pStyle w:val="([^"]+)"', p)
        text = re.sub("[\u00a0\u202f\u2009\u2007]", " ", "".join(html.unescape(t) if t else ("\n" if br else "\t") for t, br, tab in re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>|(<w:br[^>]*/>)|(<w:tab/>)", p) if t or br or tab))
        if style and style.group(1) == "Heading3":
            m = HEAD.search(text)
            if m:
                q = "%s Q%d" % (m.group(3), MONTHS.index(m.group(1)) // 3 + 1)
        elif q and not (style and style.group(1) == "Heading2"):
            for line in text.split("\n"):
                if not MARKUP.search(line):
                    a = n.setdefault(q, [0, 0]); a[0] += len(WORDS.findall(line)); a[1] += len(line.split())
with open(os.path.join(ROOT, "data", "suppositions.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["quarter", "words_of_supposing", "words_in_paragraphs_without_markup", "per_thousand"])
    for q, (a, b) in n.items():
        w.writerow([q, a, b, "%.1f" % (1000 * a / b)])
        print(q, a, b, "%.1f" % (1000 * a / b))
print("all", "%.1f" % (1000 * sum(a for a, _ in n.values()) / sum(b for _, b in n.values())))
