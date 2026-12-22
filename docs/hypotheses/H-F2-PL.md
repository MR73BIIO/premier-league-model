**English** · [Polski](../pl/H-F2-PL.md)

# H-F2-PL: do even matches have more cards and fouls?

Written on 22 December 2026, before any calculation. The thresholds below do not change after the result.

## Question

When there is a clear favourite, does the match have fewer cards and fewer fouls than an even match? Cards and fouls are two separate tests with separate verdicts.

What this test does NOT do: it does not compare with cards prices and does not look for bets.

## What I knew before writing the thresholds

- From PL-0 and PL-1: means, spread and the level of cards in the seasons. PL-1 used the same seasons, but without match odds.
- I checked that the 1X2 odds are complete and how they are distributed (every match has them). I did not put them next to cards or fouls.
- Research on England (data from 1996 to 2003) points to more cards in even matches. So the direction is expected, not discovered.

## Data

- football-data.co.uk, file E0. Cards = yellow + red. Fouls = both teams together.
- 1X2 odds: market average before the match (columns BbAv up to 2018/19, Avg from 2019/20). Closing odds are not used, because the earlier seasons do not have them.
- **Edge of the favourite I** = |p(home) − p(away)|, probabilities with the margin removed.
- Warm-up: 2016/17 and 2017/18. **Test:** 2018/19 to 2025/26, 3,040 matches.
- **Season 2026/27 stays untouched** for a forward test.

## Calculation

- **League level** as in PL-1: matches of this season from earlier days + 50 × the average of the previous season. The same for fouls.
- **Deviation** = result of the match minus the league level. The referee is not removed, because PL-1 was refuted.
- In every season I sort the matches by I and take the 126 most even ones and the 126 with the clearest favourite. Together 1,008 matches each. Ties in I are settled by date, then by the name of the home team.
- **Effect** = mean deviation in matches with a favourite minus mean deviation in even matches. I expect a negative value.
- Interval: resampling whole match days, 10,000 draws, seed 20261222. There are two tests, so the interval is 97.5%, not 95%.

## Thresholds

| | Cards | Fouls |
|---|---|---|
| **a. The effect is there** | at least 0.30 cards fewer AND the whole interval below 0 | at least 0.75 fouls fewer AND the whole interval below 0 |
| **b. The effect is stable** | the right direction in at least 6 of 8 seasons | the same |
| **c. Enough on its own** | the forecast with I has an MAE lower by at least 0.03 than the league level | MAE lower by at least 0.08 |

In point c the forecast = league level + slope × (I − mean I). The slope (least squares on the deviations) and the mean I come from all matches of earlier seasons, from 2016/17 on.

## Verdict, separately for cards and fouls

- a and b pass: **CONFIRMED as a component**. It joins the queue for a combined model, which gets its own test.
- a, b and c pass: **CONFIRMED, enough on its own**.
- a passes, b fails: **PROMISING**.
- a fails: **REFUTED** if the interval excludes the threshold effect (0.30 cards or 0.75 fouls). If it does not: **NOT ENOUGH DATA**.

Point c will most likely fail. By calculation, an effect of 0.30 cards improves the MAE by only about 0.004, and a gain of 0.03 would need a difference of about 0.9 cards between the groups. That is why c does not decide whether the effect exists.

## How many matches

Two groups, 2.5% level, 80% power: n per group ≈ 19 × (sd / difference)².

| | sd | Difference | Needed per group | Available |
|---|---|---|---|---|
| Cards | 2.05 | 0.30 | about 890 | 1,008 |
| Fouls | 5.23 | 0.75 | about 920 | 1,008 |
