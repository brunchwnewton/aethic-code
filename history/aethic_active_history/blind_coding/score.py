#!/usr/bin/env python3
"""Freeze a first coder's list, or count a scored list.

    python3 score.py freeze stage1_A_coder.csv
    python3 score.py count stage1_A_coder.csv stage2_A_scorer.csv SHA256
"""
import csv, hashlib, sys

VERDICTS = ["same statement", "same commitment", "partly", "name only", "absent"]


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main(a):
    if len(a) == 2 and a[0] == "freeze":
        rows = read(a[1])
        kinds = {r["kind"].strip() for r in rows}
        if not kinds <= {"commitment", "construction"}:
            sys.exit("kind must be commitment or construction, found: %s" % sorted(kinds))
        if len({r["id"] for r in rows}) != len(rows):
            sys.exit("an id occurs twice")
        print("%d items, %d commitments, %d constructions" % (
            len(rows), sum(r["kind"].strip() == "commitment" for r in rows),
            sum(r["kind"].strip() == "construction" for r in rows)))
        print("SHA-256 %s" % sha256(a[1]))
        return
    if len(a) == 4 and a[0] == "count":
        if sha256(a[1]) != a[3].strip().lower():
            sys.exit("the list is not the frozen one: its SHA-256 is %s" % sha256(a[1]))
        kind = {r["id"]: r["kind"].strip() for r in read(a[1])}
        scored = read(a[2])
        score = {r["id"]: r["verdict"].strip().lower() for r in scored}
        standard = {r["id"] for r in scored if r["note"].strip().lower().startswith("standard")}
        missing = sorted(set(kind) - set(score))
        extra = sorted(set(score) - set(kind))
        bad = sorted(i for i, v in score.items() if v not in VERDICTS)
        if missing or extra or bad:
            sys.exit("not scored: %s; not in the list: %s; unknown verdict: %s" % (missing, extra, bad))
        wrong = sorted(i for i in kind if kind[i] == "construction" and score[i] == "same commitment")
        if wrong:
            sys.exit("a construction cannot have the verdict same commitment: %s" % wrong)
        for title, left_out in (("all items", set()), ("without items marked standard", standard)):
            print(title)
            print("%-13s %5s  %s" % ("kind", "items", "  ".join(VERDICTS)))
            for k in ("commitment", "construction"):
                ids = [i for i in kind if kind[i] == k and i not in left_out]
                n = [sum(score[i] == v for i in ids) for v in VERDICTS]
                print("%-13s %5d  %s" % (k, len(ids), "  ".join(str(c).rjust(len(v)) for c, v in zip(n, VERDICTS))))
                if ids:
                    line = "%-13s strict share %.1f%%" % ("", 100.0 * n[0] / len(ids))
                    if k == "commitment":
                        line += ", wide share %.1f%%" % (100.0 * (n[0] + n[1]) / len(ids))
                    print(line)
        return
    sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
