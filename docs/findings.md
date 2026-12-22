**English** · [Polski](pl/wyniki.md)

# Findings

State: 22 December 2026. The measurement of the archive (PL-0) and one hypothesis (PL-1).
The numbers of PL-0 come from `measure/pl0_measure.py`, output in [`results/pl0_2026-12-21.txt`](../results/pl0_2026-12-21.txt).

## PL-0: the archive

3,960 matches, 13 August 2016 to 21 December 2026: ten full seasons and 160 matches of 2026/27.

| Per match, both teams | Mean | Standard deviation |
|---|---|---|
| Yellow cards | 3.53 | 2.00 |
| Yellow + red cards | 3.65 | 2.05 |
| Fouls | 21.54 | 5.23 |

### The level of cards is not constant
- Lowest season: 2020/21 with 2.99 cards per match. Highest full season: 2023/24 with 4.32.
- 2026/27 stands at 4.38 after 160 matches. The season is not finished, so this number will move.
- Matches with more than 4.5 cards: 18% in 2020/21, 44% in 2023/24.
- What follows: a test has to compare matches inside a season, or correct for the season. The same threshold on raw cards would mostly measure the year.
- I have not tested why the level moves.

### Fouls and cards do not move together
- 2020/21: fewest cards (2.99), but 21.77 fouls per match, slightly above the average of the whole archive.
- 2021/22: fewest fouls (20.21) and more cards (3.51) than the season before.
- This is a comparison of eleven season averages, not a test.

### Referees
- 50 names, 35 of them with at least 10 matches, 31 with at least 30, 18 with at least 100.
- Some names with a single match look like typos in the source, see [`data.md`](data.md). They do not change the count of referees with at least 10 matches.
- How much the referees differ from each other is not calculated here. PL-1 below tests whether the referee helps to predict cards.

### How many matches a test needs

Two groups, 5% level, 80% power: `n per group = 16 * (standard deviation / difference)^2`.

| Difference to detect | Matches per group |
|---|---|
| 0.3 cards | 746 |
| 0.5 cards | 269 |
| 1.0 card | 67 |
| 0.5 fouls | 1,753 |
| 1 foul | 438 |
| 2 fouls | 110 |

With 3,960 matches a split into two halves can show 0.3 cards. A rare situation, for example a derby, stays too small even with ten seasons.

## PL-1: the referee and cards

Rules: [`hypotheses/PL-1.md`](hypotheses/PL-1.md), committed before the calculation. Script: `measure/pl1_referee.py`, output in [`results/pl1_2026-12-22.txt`](../results/pl1_2026-12-22.txt).

**Verdict: REFUTED.** Knowing the referee lowered the error by 0.009 cards per match, 0.6% of the error, on 3,040 matches. The threshold was 0.03. The 95% interval, from −0.006 to +0.025, includes zero and lies below the threshold.

Mean absolute error, cards per match:

| Season | League level | With the referee | Gain |
|---|---|---|---|
| 2018/19 | 1.500 | 1.475 | +0.025 |
| 2019/20 | 1.598 | 1.579 | +0.020 |
| 2020/21 | 1.390 | 1.369 | +0.021 |
| 2021/22 | 1.653 | 1.622 | +0.031 |
| 2022/23 | 1.582 | 1.564 | +0.018 |
| 2023/24 | 1.739 | 1.737 | +0.003 |
| 2024/25 | 1.785 | 1.813 | −0.028 |
| 2025/26 | 1.627 | 1.644 | −0.017 |
| **All** | **1.609** | **1.600** | **+0.009** |

- PL-1a, gain of at least 0.03 and interval above 0: no.
- PL-1b, gain above 0 in at least 6 of 8 seasons: yes, 6 of 8.
- The sample was large enough: the measured spread needs 742 matches, there were 3,040.
- For information: in Ekstraklasa 2025/26 the referee alone lowered the error by 0.067 (SE 0.027, 297 matches, a different source and a slightly different way of counting cards).

What this does not say: that referees do not differ. It says that this way of using a referee's history gives almost nothing on top of the league level.

**Seen after the result, so not a finding:** the gain was 0.018 to 0.031 in each of the first five seasons and close to zero or negative in the last three. If I want to test why, it needs a new hypothesis with its own thresholds and data that were not used here.
