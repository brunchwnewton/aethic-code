# Copy the transcripts of the 2023 videos the reading cites from the record of his videos into data/videos_2023.json.
# usage (from the chunk folder): python3 scripts/extract_videos.py   (reads ../../records/youtube/youtube_pre_2026.json)
import hashlib, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "records", "youtube", "youtube_pre_2026.json")
CITED = (2, 4, 5, 6)   # Does the Aethus Solve the Fermi Paradox? (Oct 19, 2023, as YouTube shows it; Oct 20 in the record); the Accordance Principle Series (Nov 4, 2023)
vids = json.load(open(SRC, encoding="utf-8"))["videos"]
out = {"source": "records/youtube/youtube_pre_2026.json", "sha256": hashlib.sha256(open(SRC, "rb").read()).hexdigest(),
       "note": "transcripts by speech recognition (Whisper large-v3-turbo, lexicon repaired); dates are upload dates",
       "videos": [dict(number=v["number"], upload_date=v["upload_date"], title=v["title"], duration=v["duration"],
                       url=v.get("url"), paragraphs=[{"time": p["time"], "text": p["text"]} for p in v["transcript"]["paragraphs"]])
                  for v in vids if v["number"] in CITED]}
json.dump(out, open(os.path.join(ROOT, "data", "videos_2023.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("data/videos_2023.json: %d videos" % len(out["videos"]))
