"""Download the US Naval Observatory's Earth's Seasons data, one year per request, into archive/usno-seasons.jsonl.

One request at a time with a pause and retries. Each response is saved as soon as it arrives, as one line, and years
already saved are skipped, so nothing is fetched twice. Standard library only. Run: python3 scripts/fetch.py
"""
import json
import time
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "archive" / "usno-seasons.jsonl"
API = "https://aa.usno.navy.mil/api/seasons?year={}"
YEARS = range(1700, 2101)  # the full range the service offers


def get(year):
    req = urllib.request.Request(API.format(year), headers={"User-Agent": "DataHub (+https://datahub.io)"})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                d = json.load(r)
            assert d["year"] == year and d["tz"] == 0 and d["dst"] is False and "error" not in d, d
            return d
        except (OSError, ValueError) as e:
            print(year, "retry", attempt + 1, e, flush=True)
            time.sleep(5 * (attempt + 1))
    raise SystemExit(f"gave up at {year}")


def main():
    have = {json.loads(line)["year"] for line in OUT.read_text().splitlines()} if OUT.exists() else set()
    with open(OUT, "a") as f:
        for year in YEARS:
            if year not in have:
                f.write(json.dumps(get(year), sort_keys=True) + "\n")
                f.flush()
                time.sleep(1)
    print("complete:", len(YEARS), "years")


if __name__ == "__main__":
    main()
