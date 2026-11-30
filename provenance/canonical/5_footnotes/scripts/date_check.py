"""Chunk 5: each quoted passage's printed date line against the time the passage was sent.

usage (from the chunk folder): python3 scripts/date_check.py   ->  data/dates.csv, and a summary on the screen

Reads data/quotes.csv (the date line printed before each passage, as scripts/inventory.py parsed it),
prov/log_crosswalk.csv (where chat_provenance.py found each passage) and prov/chats.jsonl (the send times of the
other messages that carry the same text, its "also_in" column). A passage sent more than once is checked against the
send that agrees best with its date line: the same day first, then the nearest time.

A date line is read in the zone it prints (ET, UTC, Edinburgh time, or an offset); one that prints none is read in
Eastern time, where the author lives. Where the day differs in Eastern time, the line is also read in UTC and in
Edinburgh time, and a zone in which it agrees is named. A printed clock agrees with the send when it is within
CLOCK_SLACK minutes of it. Standard library only (zoneinfo needs the system's time-zone data).
"""
import csv, datetime as dt, json, os, re
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLOCK_SLACK = 5
ET, UK, UTC = ZoneInfo("America/New_York"), ZoneInfo("Europe/London"), dt.timezone.utc
ZONES = {"": ET, "ET": ET, "UTC": UTC, "Edinburgh": UK, "-04:00": dt.timezone(dt.timedelta(hours=-4))}
ZONE_NAME = {ET: "ET", UTC: "UTC", UK: "Edinburgh time"}

# What the record shows where a date line and the send disagree, checked by hand in the export and the papers.
NOTES = {
    "F005": "sent 38 minutes after midnight, Eastern time; the date line gives the evening before",
    "F027": "sent with F050, F059, F069, F071 and F184 in one message of November 13, 8:05 AM ET; the date lines give their times of November 12, and the export holds no earlier copy",
    "F050": "sent in the message of November 13, 8:05 AM ET, with F027 and four more",
    "F059": "sent in the message of November 13, 8:05 AM ET, with F027 and four more",
    "F069": "sent in the message of November 13, 8:05 AM ET, with F027 and four more",
    "F071": "sent in the message of November 13, 8:05 AM ET, with F027 and four more",
    "F184": "the same passage as F071, quoted again in the Golden paper; sent in the message of November 13, 8:05 AM ET",
    "F073": "first sent at 20:22:01 UTC in a message later edited away, and again at 20:23:07; the date line's 20:50:04 is the moment the footnote was installed, as the reply that installed it says (20:50:42 UTC); R1123 set it to the second send on November 29, 2026",
    "F009": "only inside the copies of the long Aethic paper he attached to later messages, the first on October 9, 2026; no message carries it",
    "F076": "only inside the copies of the long Aethic paper he attached to later messages, the first on October 9, 2026; no message carries it",
    "F097": "only inside the copies of the long Aethic paper he attached to later messages, the first on October 9, 2026; no message carries it",
    "F101": "in neither source: the export was made on November 28, 2026, and the session transcript read begins at 3:46 AM UTC on November 29",
    "F132": "a quotation of his talk Does the Aethus Solve the Fermi Paradox? (October 19, 2023, as YouTube shows it), not a message; set in the text font by R1123",
    "F133": "a quotation of his talk Does the Aethus Solve the Fermi Paradox? (October 19, 2023, as YouTube shows it), not a message; set in the text font by R1123",
    "F075": "a slip in the date line, one day and one minute before the send; corrected in the long paper by R1120 (November 29, 2026), after the copy in input/ was made",
    "F078": "a placeholder in the copy in input/; filled with this send time by R1120",
    "F079": "a placeholder in the copy in input/; filled with this send time by R1120",
    "F080": "a placeholder in the copy in input/; filled with this send time by R1120",
    "F083": "the date line gives two dates, the moment of the idea and the day it was developed; sent on the second, October 3, in a message that holds 77% of the quoted text",
    "F109": "the export has it only in a message of September 18, 7:46 AM ET",
    "F140": "sent at 6:21 PM ET in one message with F168, F180 and F182, headed by him \"Written up through 1:02 PM ET, October 2, 2026\"",
    "F168": "sent in the message of 6:21 PM ET with F140, F180 and F182",
    "F104": "his journal entry of February 8, 2023, given to Claude to set in LaTeX on May 28, 2026; the date line is the journal's",
    "F187": "his journal entry of January 8, 2026, Experimentalism; the export has it first in a message of August 11, 2026, 1:55 AM ET",
}


def clock_minutes(s):
    """'2:38 PM' -> 878; '20:50:04' -> 1250.07; '08:56' -> 536."""
    p = s.split()
    h, m, *sec = p[0].split(":")
    h, m = int(h), int(m)
    if len(p) > 1:
        h = h % 12 + (12 if p[1].upper() == "PM" else 0)
    return h * 60 + m + (int(sec[0]) / 60 if sec else 0)


def utc(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def check(row, sends):
    """The best-agreeing send and the verdict: (send, local time, zone, days, minutes, status)."""
    zone = ZONES[row["printed_zone"]]
    pd = dt.date.fromisoformat(row["printed_date"]) if row["printed_date"] else None
    pc = clock_minutes(row["printed_clock"]) if row["printed_clock"] else None
    best = None
    for s in sends:
        loc = s.astimezone(zone)
        days = (loc.date() - pd).days if pd else 0
        mins = None
        if pc is not None and days == 0:
            mins = round(loc.hour * 60 + loc.minute + loc.second / 60 - pc)
        key = (abs(days), abs(mins) if mins is not None else 0, s)
        if best is None or key < best[0]:
            best = (key, s, loc, days, mins)
    _, s, loc, days, mins = best
    later = [dt.date.fromisoformat(d) for d in re.findall(r"\d{4}-\d{2}-\d{2}", row["date_line"])[1:]]
    if days > 0 and loc.date() in later:   # a date line that prints a second date, the day the passage was developed
        return s, loc, zone, days, None, "agrees", "the second date"
    if days > 0:
        status = "sent later"
    elif days < 0:
        status = "sent earlier"
    elif mins is not None and abs(mins) > CLOCK_SLACK:
        status = "clock differs"
    else:
        status = "agrees"
    other = ""
    if days != 0 and row["printed_zone"] == "":
        for z in (UTC, UK):
            if pd and s.astimezone(z).date() == pd:
                other = ZONE_NAME[z]
                break
    return s, loc, zone, days, mins, status, other


def main():
    Q = list(csv.DictReader(open(os.path.join(ROOT, "data", "quotes.csv"), encoding="utf-8")))
    X = {r["heading"].split()[0]: r for r in csv.DictReader(open(os.path.join(ROOT, "prov", "log_crosswalk.csv"), encoding="utf-8"))}
    sent = {}
    for line in open(os.path.join(ROOT, "prov", "chats.jsonl"), encoding="utf-8"):
        r = json.loads(line)
        if r.get("type") == "message" and r["sender"] == "human":
            sent[(r["conversation_id"], r["exchange"])] = r["time"]
    out = []
    for q in Q:
        x = X[q["entry"]]
        row = {"entry": q["entry"], "kind": q["kind"], "paper": q["paper"], "line": q["line"], "date_line": q["date_line"],
               "printed_date": q["printed_date"], "printed_clock": q["printed_clock"], "printed_zone": q["printed_zone"],
               "relation": q["printed_relation"], "found": x["found"], "sends": "", "sent_utc": "", "sent_local": "",
               "days": "", "minutes": "", "status": "", "agrees_in": "", "note": NOTES.get(q["entry"], "")}
        if x["found"] != "yes":
            row["status"] = "not found"
            out.append(row)
            continue
        sends = [(utc(x["time"]), x["conversation_id"], x["exchange"])]
        for part in filter(None, x["also_in"].split("; ")):
            cid, rest = part.split(" exchange ")
            ex = int(rest.split()[0])
            sends.append((utc(sent[(cid, ex)]), cid, str(ex)))
        sends.sort()
        row["sends"] = len(sends)
        times = [s[0] for s in sends]
        if q["printed_relation"] == "placeholder":
            row.update(status="placeholder", sent_utc=times[0].strftime("%Y-%m-%dT%H:%M:%SZ"))
        elif not q["printed_date"] and not q["printed_clock"]:
            row.update(status="no date line", sent_utc=times[0].strftime("%Y-%m-%dT%H:%M:%SZ"))
        else:
            if not q["printed_date"]:   # a clock without a date: compared on the day it was sent
                q = dict(q, printed_date=times[0].astimezone(ZONES[q["printed_zone"]]).date().isoformat())
            s, loc, zone, days, mins, status, other = check(q, times)
            row.update(sent_utc=s.strftime("%Y-%m-%dT%H:%M:%SZ"), sent_local=loc.strftime("%Y-%m-%d %H:%M ") + ZONE_NAME.get(zone, q["printed_zone"]),
                       days=days, minutes="" if mins is None else mins, status=status, agrees_in=other)
        out.append(row)
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", "dates.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    from collections import Counter
    print("data/dates.csv:", len(out), "passages;", dict(Counter(r["status"] for r in out)))
    clocks = sorted(r["minutes"] for r in out if r["minutes"] != "")
    print("printed clocks compared:", len(clocks), "| within %d minutes:" % CLOCK_SLACK, sum(abs(m) <= CLOCK_SLACK for m in clocks),
          "| differences in minutes:", clocks)
    for r in out:
        if r["status"] not in ("agrees",):
            print(" ", r["entry"], r["status"], "|", r["date_line"][:40], "| sent", r["sent_local"] or r["sent_utc"], "| days", r["days"],
                  "min", r["minutes"], r["agrees_in"], "|", r["note"][:60])
    missing = [k for k in NOTES if not any(r["entry"] == k and (r["status"] != "agrees" or r["agrees_in"]) for r in out)]
    assert not missing, ("a note for a passage whose date line agrees", missing)


if __name__ == "__main__":
    main()
