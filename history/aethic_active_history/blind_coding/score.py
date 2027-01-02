#!/usr/bin/env python3
"""Freeze a first coder's list, or count a scored list.

    python3 score.py freeze stage1_A_coder.csv
    python3 score.py count stage1_A_coder.csv stage2_A_scorer.csv SHA256
"""
import csv, hashlib, sys

STANDS = {"same statement", "same commitment"}
VERDICTS = STANDS | {"partly", "name only", "absent"}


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
        score = {r["id"]: r["verdict"].strip().lower() for r in read(a[2])}
        missing = sorted(set(kind) - set(score))
        extra = sorted(set(score) - set(kind))
        bad = sorted(i for i, v in score.items() if v not in VERDICTS)
        if missing or extra or bad:
            sys.exit("not scored: %s; not in the list: %s; unknown verdict: %s" % (missing, extra, bad))
        print("%-13s %6s %7s %7s %6s" % ("kind", "items", "stand", "partly", "not"))
        for k in ("commitment", "construction"):
            ids = [i for i in kind if kind[i] == k]
            st = sum(score[i] in STANDS for i in ids)
            pa = sum(score[i] == "partly" for i in ids)
            no = len(ids) - st - pa
            share = (" (%.0f%% stand)" % (100.0 * st / len(ids))) if ids else ""
            print("%-13s %6d %7d %7d %6d%s" % (k, len(ids), st, pa, no, share))
        return
    sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
