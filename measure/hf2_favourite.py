#!/usr/bin/env python3
"""H-F2-PL: do even matches have more cards and fouls than matches with a clear favourite?

Follows docs/hypotheses/H-F2-PL.md, committed before this script was run. Season files as in pl0_measure.py.

  python3 measure/pl0_measure.py --download    # once
  python3 measure/hf2_favourite.py
"""
import argparse
import collections
import csv
import itertools
import pathlib
import random
import statistics as st
import sys

import pl0_measure as pl0

WARM_UP = ("2016/17", "2017/18")
UNTOUCHED = "2026/27"
WEIGHT_SEASON, GROUP, MIN_SEASONS = 50, 126, 6
DRAWS, SEED, COVER = 10_000, 20261222, 0.975
THRESHOLDS = {"cards": (0.30, 0.03), "fouls": (0.75, 0.08)}  # effect, gain in MAE


def load(folder):
    matches = []
    for path in sorted(folder.glob("E0_*.csv")):
        season = path.stem[3:].replace("-", "/")
        if season == UNTOUCHED:
            continue
        raw = path.read_bytes()
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeDecodeError:
            text = raw.decode("cp1252")
        for row in csv.DictReader(text.splitlines()):
            if not (row.get("HomeTeam") or "").strip():
                continue
            prefix = "Avg" if row.get("AvgH") else "BbAv"
            home, draw, away = (1 / float(row[prefix + x]) for x in "HDA")
            matches.append({
                "season": season, "date": pl0.parse_date(row["Date"]), "home": row["HomeTeam"].strip(),
                "edge": abs(home - away) / (home + draw + away),
                "cards": sum(int(row[k]) for k in ("HY", "AY", "HR", "AR")),
                "fouls": int(row["HF"]) + int(row["AF"])})
    return matches


def add_deviation(matches, key):
    """Result minus the league level, the level from earlier days only (as in PL-1)."""
    prior = None
    for season in sorted({m["season"] for m in matches}):
        games = sorted((m for m in matches if m["season"] == season), key=lambda m: m["date"])
        average = st.mean(m[key] for m in games)
        prior = average if prior is None else prior
        total = played = 0
        for _, day in itertools.groupby(games, key=lambda m: m["date"]):
            day = list(day)
            level = (total + WEIGHT_SEASON * prior) / (played + WEIGHT_SEASON)
            for m in day:
                m["deviation"] = m[key] - level
            total += sum(m[key] for m in day)
            played += len(day)
        prior = average


def groups(matches):
    """Per season: the most even matches ('even') and the clearest favourites ('favourite')."""
    out = {}
    for season in sorted({m["season"] for m in matches}):
        games = sorted((m for m in matches if m["season"] == season), key=lambda m: (m["edge"], m["date"], m["home"]))
        out[season] = games[:GROUP], games[-GROUP:]
    return out


def interval(even, favourite):
    days = collections.defaultdict(lambda: [0.0, 0, 0.0, 0])
    for i, group in ((0, favourite), (2, even)):
        for m in group:
            days[m["date"]][i] += m["deviation"]
            days[m["date"]][i + 1] += 1
    days = [days[d] for d in sorted(days)]
    rng = random.Random(SEED)
    effects = []
    for _ in range(DRAWS):
        a, n, b, k = (sum(c) for c in zip(*rng.choices(days, k=len(days))))
        effects.append(a / n - b / k)
    effects.sort()
    tail = round((1 - COVER) / 2 * DRAWS)
    return effects[tail], effects[DRAWS - tail - 1], len(days)


def gain(matches, season):
    """MAE of the league level minus MAE of the forecast with the edge, slope from earlier seasons."""
    past = [m for m in matches if m["season"] < season]
    centre = st.mean(m["edge"] for m in past)
    mean = st.mean(m["deviation"] for m in past)
    slope = (sum((m["edge"] - centre) * (m["deviation"] - mean) for m in past)
             / sum((m["edge"] - centre) ** 2 for m in past))
    return [abs(m["deviation"]) - abs(m["deviation"] - slope * (m["edge"] - centre))
            for m in matches if m["season"] == season], slope


def test(matches, key):
    min_effect, min_gain = THRESHOLDS[key]
    add_deviation(matches, key)
    split = {s: g for s, g in groups(matches).items() if s not in WARM_UP}
    mean = lambda g: st.mean(m["deviation"] for m in g)
    even = [m for e, _ in split.values() for m in e]
    favourite = [m for _, f in split.values() for m in f]
    effect = mean(favourite) - mean(even)
    low, high, days = interval(even, favourite)

    print(f"\n=== {key} ===\nseason     even  favourite   effect    slope  MAE gain")
    right, gains = 0, []
    for season, (e, f) in split.items():
        g, slope = gain(matches, season)
        gains += g
        right += mean(f) < mean(e)
        print(f"{season}  {mean(e):+6.3f}     {mean(f):+6.3f}   {mean(f) - mean(e):+6.3f}   {slope:+6.3f}   {st.mean(g):+7.4f}")
    raw = [st.mean(m[key] for m in g) for g in (even, favourite)]
    print(f"raw mean: even {raw[0]:.3f}, favourite {raw[1]:.3f}, {len(even)} and {len(favourite)} matches, {days} match days")
    print(f"effect {effect:+.3f}, {COVER:.1%} interval [{low:+.3f}, {high:+.3f}]")

    a, b, c = effect <= -min_effect and high < 0, right >= MIN_SEASONS, st.mean(gains) >= min_gain
    word = lambda x: "yes" if x else "no"
    print(f"a. effect of at least -{min_effect:.2f} and interval below 0: {word(a)}")
    print(f"b. right direction in at least {MIN_SEASONS} of 8 seasons: {word(b)} ({right} of 8)")
    print(f"c. MAE gain of at least {min_gain}: {word(c)} ({st.mean(gains):+.4f} on {len(gains)} matches, "
          f"MAE of the level {st.mean(abs(m['deviation']) for m in matches if m['season'] not in WARM_UP):.4f})")
    if a:
        verdict = ("CONFIRMED, enough on its own" if c else "CONFIRMED as a component") if b else "PROMISING"
    else:
        verdict = "REFUTED" if low > -min_effect else "NOT ENOUGH DATA"
    print(f"VERDICT {key}: {verdict}")


def main():
    ap = argparse.ArgumentParser(description="H-F2-PL: favourite, cards and fouls")
    ap.add_argument("--data", type=pathlib.Path, default=pl0.ROOT / "data")
    a = ap.parse_args()
    matches = load(a.data)
    if not matches:
        sys.exit(f"no season files in {a.data}, run pl0_measure.py --download first")
    print(f"matches: {len(matches)}, {min(m['date'] for m in matches)} to {max(m['date'] for m in matches)}, "
          f"warm-up {' and '.join(WARM_UP)}")
    for key in THRESHOLDS:
        test(matches, key)


if __name__ == "__main__":
    main()
