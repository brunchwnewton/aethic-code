#!/usr/bin/env python3
"""Save every file's created and modified dates into a text file and a CSV.

Run it inside the folder you want recorded (or pass the folder as an argument):

    python3 save_file_dates.py
    python3 save_file_dates.py "/path/to/Active Reasoning Version History"

It only reads. It writes two files into the folder it recorded:
    file_dates.txt   (easy to read, oldest modification first)
    file_dates.csv   (for a spreadsheet or a script)

Git and GitHub do not keep these dates, so run this on the ORIGINAL files on your
own computer, before copying or re-downloading them (a copy can reset the dates).

"Created" is the true creation time on macOS and Windows. Linux usually does not
store one; there the column says "unknown".
"""
import csv
import hashlib
import os
import platform
import sys
from datetime import datetime, timezone

OUT_TXT, OUT_CSV = "file_dates.txt", "file_dates.csv"
SKIP = {OUT_TXT, OUT_CSV, os.path.basename(__file__), ".DS_Store"}


def stamp(seconds):
    """Local time with its UTC offset, e.g. 2025-09-23 11:34:05 -0400."""
    return datetime.fromtimestamp(seconds, timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S %z")


def created(st):
    if hasattr(st, "st_birthtime"):          # macOS, BSD, newer Windows Pythons
        return stamp(st.st_birthtime)
    if platform.system() == "Windows":       # on Windows st_ctime is the creation time
        return stamp(st.st_ctime)
    return "unknown"                         # Linux: st_ctime is not a creation time


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main():
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    rows = []
    for folder, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d != ".git")
        for name in sorted(files):
            if name in SKIP:
                continue
            path = os.path.join(folder, name)
            try:
                st = os.stat(path)
                rows.append({
                    "path": os.path.relpath(path, root).replace(os.sep, "/"),
                    "modified": stamp(st.st_mtime),
                    "created": created(st),
                    "bytes": st.st_size,
                    "md5": md5(path),
                    "_sort": st.st_mtime,
                })
            except OSError as err:
                print("could not read", path, "-", err)

    rows.sort(key=lambda r: (r["_sort"], r["path"]))
    made = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S %z")

    with open(os.path.join(root, OUT_CSV), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["path", "modified", "created", "bytes", "md5"])
        for r in rows:
            w.writerow([r["path"], r["modified"], r["created"], r["bytes"], r["md5"]])

    with open(os.path.join(root, OUT_TXT), "w", encoding="utf-8") as f:
        f.write("File dates as recorded by the file system\n")
        f.write("Folder: %s\n" % os.path.basename(root))
        f.write("Recorded: %s (%s)\n" % (made, platform.system()))
        f.write("Files: %d, oldest modification first. The md5 ties each line to the exact file.\n\n" % len(rows))
        for r in rows:
            f.write("modified %s | created %s | %10d bytes | %s | %s\n"
                    % (r["modified"], r["created"], r["bytes"], r["md5"], r["path"]))

    print("%d files recorded in %s and %s" % (len(rows), OUT_TXT, OUT_CSV))
    if rows:
        print("oldest modification:", rows[0]["modified"], rows[0]["path"])
        print("newest modification:", rows[-1]["modified"], rows[-1]["path"])


if __name__ == "__main__":
    main()
