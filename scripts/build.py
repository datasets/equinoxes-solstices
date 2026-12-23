"""Build the date and time of every equinox, solstice, perihelion and aphelion from 1700 to 2100 from the
US Naval Observatory's Earth's Seasons data.

Reads archive/usno-seasons.jsonl (one saved API response per year; scripts/fetch.py downloads any that are missing).
Writes data/events.csv (one row per event) and data/years.csv (one row per year, with the length of each season).
Standard library only. Run: python3 scripts/build.py
"""
import csv
import json
from datetime import datetime
from pathlib import Path

import fetch

ROOT = Path(__file__).resolve().parent.parent
SEASONS = ["March equinox", "June solstice", "September equinox", "December solstice"]
NAMES = {("Equinox", 3): SEASONS[0], ("Solstice", 6): SEASONS[1], ("Equinox", 9): SEASONS[2],
         ("Solstice", 12): SEASONS[3], ("Perihelion", 1): "Perihelion", ("Perihelion", 12): "Perihelion",
         ("Aphelion", 6): "Aphelion", ("Aphelion", 7): "Aphelion"}


def days(a, b):
    return round((b - a).total_seconds() / 86400, 3)


def write(name, rows):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    fetch.main()
    responses = [json.loads(line) for line in fetch.OUT.read_text().splitlines()]
    assert [d["year"] for d in responses] == list(range(1700, 2101)), "years missing, repeated or out of order"
    events, when = [], {}
    for d in responses:
        assert d["tz"] == 0 and d["dst"] is False, d["year"]
        for e in d["data"]:
            assert e["year"] == d["year"], e
            name = NAMES[(e["phenom"], e["month"])]
            t = datetime(e["year"], e["month"], e["day"], *map(int, e["time"].split(":")))
            events.append((t, name))
            if name in SEASONS:
                assert (t.year, name) not in when, e
                when[(t.year, name)] = t
    events.sort()
    assert len(when) == 401 * 4 and len(set(events)) == len(events)
    # Perihelion and aphelion are about a year apart but can fall twice, or not at all, in one calendar year
    for name in ("Perihelion", "Aphelion"):
        ts = [t for t, n in events if n == name]
        assert all(360 < days(a, b) < 371 for a, b in zip(ts, ts[1:])), name
    write("events", [{"year": t.year, "event": n, "date": t.date().isoformat(), "time_ut": t.strftime("%H:%M")}
                     for t, n in events])

    years = []
    for y in range(1700, 2101):
        mar, jun, sep, dec = (when[(y, n)] for n in SEASONS)
        nxt = when.get((y + 1, SEASONS[0]))
        row = {"year": y, "leap_year": "true" if y % 4 == 0 and (y % 100 or y % 400 == 0) else "false",
               "march_equinox_date": mar.date().isoformat(), "march_equinox_time_ut": mar.strftime("%H:%M"),
               "march_equinox_day": round(days(datetime(y, 3, 1), mar) + 1, 3),
               "spring_days": days(mar, jun), "summer_days": days(jun, sep), "autumn_days": days(sep, dec),
               "winter_days": days(dec, nxt) if nxt else "", "summer_half_days": days(mar, sep),
               "winter_half_days": days(sep, nxt) if nxt else ""}
        assert 19 <= row["march_equinox_day"] < 22 and 185 < row["summer_half_days"] < 188, row
        years.append(row)
    write("years", years)
    print(f"{len(events)} events, {len(years)} years, {events[0][0]} to {events[-1][0]}")


if __name__ == "__main__":
    main()
