**English** · [Polski](pl/wyniki.md)

# Findings

State: 22 December 2026. The measurement of the archive (PL-0) and two hypotheses (PL-1, H-F2-PL).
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

## H-F2-PL: the favourite, cards and fouls

Rules: [`hypotheses/H-F2-PL.md`](hypotheses/H-F2-PL.md), committed before the calculation. Script: `measure/hf2_favourite.py`, output in [`results/hf2_2026-12-22.txt`](../results/hf2_2026-12-22.txt).

**Verdict for cards: CONFIRMED as a component. Verdict for fouls: CONFIRMED, enough on its own.** Matches with a clear favourite have fewer cards and fewer fouls than even matches.

| Per match | Cards | Fouls |
|---|---|---|
| Even matches, mean | 3.95 | 22.48 |
| Matches with a clear favourite, mean | 3.30 | 20.04 |
| Effect, after the league level | −0.65 | −2.43 |
| 97.5% interval | −0.85 to −0.45 | −2.93 to −1.93 |
| Threshold a | −0.30, passed | −0.75, passed |
| Threshold b, right direction in 6 of 8 seasons | 8 of 8, passed | 8 of 8, passed |
| MAE, league level alone | 1.609 | 4.193 |
| MAE gain (threshold c) | 0.016 (0.03), not passed | 0.105 (0.08), passed |

Effect and gain by season:

| Season | Cards: effect | Cards: MAE gain | Fouls: effect | Fouls: MAE gain |
|---|---|---|---|---|
| 2018/19 | −1.03 | +0.036 | −3.27 | +0.161 |
| 2019/20 | −0.83 | +0.038 | −3.89 | +0.171 |
| 2020/21 | −0.54 | +0.009 | −2.33 | +0.094 |
| 2021/22 | −0.71 | +0.033 | −2.92 | +0.132 |
| 2022/23 | −0.58 | +0.021 | −2.82 | +0.208 |
| 2023/24 | −0.62 | +0.013 | −2.28 | +0.135 |
| 2024/25 | −0.28 | −0.021 | −1.45 | +0.033 |
| 2025/26 | −0.64 | +0.002 | −0.48 | −0.094 |
| **All** | **−0.65** | **+0.016** | **−2.43** | **+0.105** |

- 1,008 matches in each group, the gain is measured on all 3,040.
- For comparison, the history of the referee (PL-1) gave cards a gain of 0.009.
- The gain is small in everyday terms: the forecast of fouls is wrong by 4.09 on average instead of 4.19.

What this does not say: that there is an edge over the bookmakers. The match odds are public, so the cards prices probably contain this already. It also does not say why the effect exists.

**Seen after the result, so not a finding:** the effect on fouls was smallest in the last two seasons, and in 2025/26 the forecast with the favourite was worse than the league level (−0.094). The untouched season 2026/27 is the place to check whether the effect still holds.
