**English** · [Polski](../pl/PL-1.md)

# PL-1: does the referee predict cards in the Premier League?

Written on 22 December 2026, before any calculation. The thresholds below do not change after the result.

## Question

Does knowing the referee make the forecast of cards more accurate than the level of the league alone, and by how much?

What this test does NOT do: it does not compare with the market and does not look for bets. That is a separate hypothesis.

## Data

- football-data.co.uk, file E0. Cards = yellow + red, as the source counts them.
- **Warm-up:** 2016/17 and 2017/18 (760 matches), not scored.
- **Test:** 2018/19 to 2025/26 (8 seasons, 3,040 matches).
- **2026/27 stays untouched** for a later forward test. Only its averages from PL-0 are known.
- Names with typos are not corrected: such a name is treated as a new referee.

## Forecasts

Both use only matches played on earlier days. Matches of the same day are not used.

- **League level** = (cards in this season so far + 50 × average of the previous season) / (matches in this season so far + 50). A change of level between seasons should not look like a referee signal. The first warm-up season has no previous one, so its own average is used there; it is not scored.
- **Referee** = league level × referee factor. Factor = (cards in his earlier matches + 10 × level) / (sum of the league levels on the days of those matches + 10 × level), where level is the league level on the day of the forecast. A new referee has factor 1. The weight 10 comes from the earlier Ekstraklasa work and is not tuned to the result.

## Thresholds

Gain = mean absolute error (MAE) of the league level minus MAE of the referee forecast, on the same matches.

- **PL-1a (the signal exists):** gain of at least 0.03 cards per match AND the lower end of the 95% interval above 0. The interval comes from resampling whole referees (bootstrap, 10,000 draws, seed 20261222, percentiles 2.5 and 97.5), because matches of one referee are not independent.
- **PL-1b (the signal lasts):** gain above 0 in at least 6 of 8 seasons.
- For information, no threshold: the gain as a percentage of MAE next to Ekstraklasa 2025/26 (0.067 of 1.851, that is 3.6%, SE 0.027, 297 matches). The error on the Ekstraklasa side is too large to say "bigger or smaller", and the two sources count cards differently.

## How many matches

Spread of the difference in errors per match, from Ekstraklasa: 0.027 × √297 ≈ 0.47. Paired test, 5% level, 80% power: n ≈ 7.85 × (0.47 / d)².

| Difference d | Matches |
|---|---|
| 0.067 (as in Ekstraklasa) | about 390 |
| 0.03 (the threshold) | about 1,930 |

There are 3,040. If the spread measured here is so large that n for 0.03 goes above 3,040, a "no" on PL-1a becomes NOT ENOUGH DATA.

## Verdict

- a and b pass: CONFIRMED. The referee becomes the baseline for the next hypotheses in this league.
- a passes, b fails: PROMISING, it does not enter the model.
- a fails: REFUTED, or NOT ENOUGH DATA by the rule above.
