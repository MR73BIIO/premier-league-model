#!/usr/bin/env python3
"""PL-0: measure the Premier League archive before any hypothesis.

Reads the season files of football-data.co.uk (E0) and prints how much cards and fouls vary, how many
referees there are, and how many matches a test needs. No model, no hypothesis, no verdict.

  python3 measure/pl0_measure.py --download          # get the season files into data/ (once)
  python3 measure/pl0_measure.py                     # measure what is in data/
  python3 measure/pl0_measure.py --until 2026-12-21  # the state published in results/

Standard library only. The season files are not part of this repository.
"""
import argparse
import collections
import csv
import datetime as dt
import hashlib
import pathlib
import statistics as st
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = "https://www.football-data.co.uk/mmz4281/{}/E0.csv"
SEASONS = range(2016, 2027)


def label(year):
    return f"{year}-{(year + 1) % 100:02d}"


def download(folder):
    folder.mkdir(parents=True, exist_ok=True)
    for year in SEASONS:
        code = f"{year % 100:02d}{(year + 1) % 100:02d}"
        with urllib.request.urlopen(URL.format(code), timeout=60) as r:
            body = r.read()
        if b"HomeTeam" not in body[:200]:
            sys.exit(f"{label(year)}: this is not a season file, stopping")
        (folder / f"E0_{label(year)}.csv").write_bytes(body)
        print(f"{label(year)}  {len(body)} bytes  sha256 {hashlib.sha256(body).hexdigest()}")


def parse_date(text):
    for fmt in ("%d/%m/%Y", "%d/%m/%y"):
        try:
            return dt.datetime.strptime(text.strip(), fmt).date()
        except ValueError:
            pass
    return None


def load(folder, until):
    matches, skipped = [], []
    for path in sorted(folder.glob("E0_*.csv")):
        raw = path.read_bytes()
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeDecodeError:
            text = raw.decode("cp1252")
        season = path.stem[3:].replace("-", "/")
        for n, row in enumerate(csv.DictReader(text.splitlines()), 2):
            if not (row.get("HomeTeam") or "").strip():
                continue
            try:
                num = {k: int(row[k]) for k in ("HY", "AY", "HR", "AR", "HF", "AF")}
                date = parse_date(row["Date"])
                referee = " ".join(row["Referee"].split())
                if date is None or not referee:
                    raise ValueError("no date or referee")
            except (KeyError, TypeError, ValueError) as e:
                skipped.append(f"{path.name} line {n}: {e}")
                continue
            if until and date > until:
                continue
            yellow = num["HY"] + num["AY"]
            matches.append({"season": season, "date": date, "referee": referee, "yellow": yellow,
                            "cards": yellow + num["HR"] + num["AR"], "fouls": num["HF"] + num["AF"]})
    return matches, skipped


def main():
    ap = argparse.ArgumentParser(description="PL-0: measure the Premier League archive")
    ap.add_argument("--data", type=pathlib.Path, default=ROOT / "data")
    ap.add_argument("--download", action="store_true")
    ap.add_argument("--until", type=dt.date.fromisoformat, help="use matches up to this date (YYYY-MM-DD)")
    ap.add_argument("--csv", type=pathlib.Path, help="write the season table to this file")
    a = ap.parse_args()
    if a.download:
        download(a.data)
        return
    matches, skipped = load(a.data, a.until)
    if not matches:
        sys.exit(f"no season files in {a.data}, run with --download first")

    dates = [m["date"] for m in matches]
    print(f"matches: {len(matches)}, {min(dates)} to {max(dates)}, skipped rows: {len(skipped)}")
    for s in skipped:
        print("  " + s)
    print("\nper match         mean     sd")
    for key, name in (("yellow", "yellow cards"), ("cards", "yellow + red"), ("fouls", "fouls")):
        v = [m[key] for m in matches]
        print(f"{name:14s} {st.mean(v):7.2f} {st.pstdev(v):6.2f}")

    rows = []
    for season in sorted({m["season"] for m in matches}):
        g = [m for m in matches if m["season"] == season]
        c, f = [m["cards"] for m in g], [m["fouls"] for m in g]
        rows.append([season, len(g), f"{st.mean(c):.2f}", f"{st.pstdev(c):.2f}", f"{sum(x > 4.5 for x in c) / len(c):.3f}",
                     f"{st.mean(f):.2f}", f"{st.pstdev(f):.2f}", len({m["referee"] for m in g})])
    head = ["season", "matches", "cards_mean", "cards_sd", "share_over_4.5", "fouls_mean", "fouls_sd", "referees"]
    print("\n" + "  ".join(head))
    for r in rows:
        print("  ".join(str(x).rjust(len(h)) for x, h in zip(r, head)))
    if a.csv:
        with open(a.csv, "w", newline="") as fh:
            csv.writer(fh, lineterminator="\n").writerows([head] + rows)

    count = collections.Counter(m["referee"] for m in matches)
    print(f"\nreferee names: {len(count)}; with at least 10 matches {sum(v >= 10 for v in count.values())}, "
          f"30 matches {sum(v >= 30 for v in count.values())}, 100 matches {sum(v >= 100 for v in count.values())}")
    print("names with one match (check for typos in the source): " + ", ".join(sorted(k for k, v in count.items() if v == 1)))

    print("\nmatches needed per group, n = 16 * (sd / difference)^2")
    for key, name, diffs in (("cards", "yellow + red", (0.3, 0.5, 1.0)), ("fouls", "fouls", (0.5, 1.0, 2.0))):
        sd = st.pstdev([m[key] for m in matches])
        print(f"{name:14s}" + "".join(f"  {d}: {16 * (sd / d) ** 2:.0f}" for d in diffs))


if __name__ == "__main__":
    main()
