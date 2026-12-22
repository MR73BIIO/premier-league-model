**English** · [Polski](pl/wyniki.md)

# Findings

State: 22 December 2026. Only the measurement of the archive (PL-0). No hypothesis has been calculated yet.
All numbers come from `measure/pl0_measure.py`, output in [`results/pl0_2026-12-21.txt`](../results/pl0_2026-12-21.txt).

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
- How much the referees differ from each other is not calculated here. That is the first hypothesis, and its thresholds come first.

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
