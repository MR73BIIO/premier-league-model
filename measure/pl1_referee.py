#!/usr/bin/env python3
"""PL-1: does the referee predict cards in the Premier League?

Follows docs/hypotheses/PL-1.md, committed before this script was run. Season files as in pl0_measure.py.

  python3 measure/pl0_measure.py --download    # once
  python3 measure/pl1_referee.py
"""
import argparse
import collections
import itertools
import math
import pathlib
import random
import statistics as st

import pl0_measure as pl0

WARM_UP = ("2016/17", "2017/18")
UNTOUCHED = "2026/27"
WEIGHT_SEASON, WEIGHT_REFEREE = 50, 10
MIN_GAIN, MIN_SEASONS = 0.03, 6
DRAWS, SEED = 10_000, 20261222


def forecasts(matches):
    """Adds 'level' and 'referee_forecast' to every match, from matches of earlier days only."""
    seasons = sorted({m["season"] for m in matches})
    average = {s: st.mean(m["cards"] for m in matches if m["season"] == s) for s in seasons}
    cards_of, levels_of = collections.Counter(), collections.Counter()
    for i, season in enumerate(seasons):
        prior = average[seasons[i - 1]] if i else average[season]
        cards = played = 0
        games = sorted((m for m in matches if m["season"] == season), key=lambda m: m["date"])
        for _, day in itertools.groupby(games, key=lambda m: m["date"]):
            day = list(day)
            level = (cards + WEIGHT_SEASON * prior) / (played + WEIGHT_SEASON)
            for m in day:
                r = m["referee"]
                factor = (cards_of[r] + WEIGHT_REFEREE * level) / (levels_of[r] + WEIGHT_REFEREE * level)
                m["level"], m["referee_forecast"] = level, level * factor
            for m in day:
                cards_of[m["referee"]] += m["cards"]
                levels_of[m["referee"]] += level
                cards += m["cards"]
                played += 1


def interval(test):
    """95% interval of the mean gain, resampling whole referees."""
    by_referee = collections.defaultdict(list)
    for m in test:
        by_referee[m["referee"]].append(m["gain"])
    groups = [(sum(g), len(g)) for _, g in sorted(by_referee.items())]
    rng = random.Random(SEED)
    means = []
    for _ in range(DRAWS):
        pick = rng.choices(groups, k=len(groups))
        means.append(sum(s for s, _ in pick) / sum(n for _, n in pick))
    means.sort()
    return means[int(0.025 * DRAWS)], means[int(0.975 * DRAWS) - 1], len(groups)


def main():
    ap = argparse.ArgumentParser(description="PL-1: referee and cards")
    ap.add_argument("--data", type=pathlib.Path, default=pl0.ROOT / "data")
    a = ap.parse_args()
    matches, skipped = pl0.load(a.data, None)
    matches = [m for m in matches if m["season"] != UNTOUCHED]
    forecasts(matches)
    test = [m for m in matches if m["season"] not in WARM_UP]
    for m in test:
        m["gain"] = abs(m["cards"] - m["level"]) - abs(m["cards"] - m["referee_forecast"])

    mae = lambda ms, key: st.mean(abs(m["cards"] - m[key]) for m in ms)
    gain = st.mean(m["gain"] for m in test)
    low, high, referees = interval(test)
    print(f"test: {len(test)} matches, {min(m['date'] for m in test)} to {max(m['date'] for m in test)}, "
          f"{referees} referee names, skipped rows {len(skipped)}")
    print(f"\nMAE, cards per match\n  league level  {mae(test, 'level'):.4f}\n  referee       {mae(test, 'referee_forecast'):.4f}")
    print(f"  gain          {gain:+.4f}  95% interval [{low:+.4f}, {high:+.4f}], {gain / mae(test, 'level'):.1%} of the error")

    print("\nseason   matches   level  referee     gain")
    positive = 0
    for season in sorted({m["season"] for m in test}):
        g = [m for m in test if m["season"] == season]
        d = st.mean(m["gain"] for m in g)
        positive += d > 0
        print(f"{season}  {len(g):7d}  {mae(g, 'level'):6.4f}   {mae(g, 'referee_forecast'):6.4f}  {d:+.4f}")

    sd = st.stdev(m["gain"] for m in test)
    needed = 7.85 * (sd / MIN_GAIN) ** 2
    passed_a = gain >= MIN_GAIN and low > 0
    passed_b = positive >= MIN_SEASONS
    print(f"\nspread of the gain per match {sd:.3f}, matches needed for {MIN_GAIN}: {math.ceil(needed)}, available {len(test)}")
    print(f"PL-1a gain >= {MIN_GAIN} and interval above 0: {'yes' if passed_a else 'no'}")
    print(f"PL-1b gain above 0 in at least {MIN_SEASONS} of 8 seasons: {'yes' if passed_b else 'no'} ({positive} of 8)")
    if passed_a:
        verdict = "CONFIRMED" if passed_b else "PROMISING"
    else:
        verdict = "NOT ENOUGH DATA" if needed > len(test) else "REFUTED"
    print(f"VERDICT: {verdict}")


if __name__ == "__main__":
    main()
