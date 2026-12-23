**English** · [Polski](../pl/H-F3.md)

# H-F3: does the starting eleven predict fouls? Ekstraklasa and Premier League

Written on 23 December 2026, before any calculation. The thresholds below do not change after the result.
Each league has its own test and its own verdict, the leagues are never mixed. The same text is in [ekstraklasa-model](https://github.com/MR73BIIO/ekstraklasa-model) and [premier-league-model](https://github.com/MR73BIIO/premier-league-model).

## Question

My fouls model knows the teams and the referee, but not who plays today. Does it get better when it knows that the line-up has more (or fewer) fouling players than usual?

What this test does NOT do: it does not compare with fouls prices and does not look for bets.

## What I knew before writing the thresholds

- H-F2F: the model alone (teams + referee) had an MAE of 4.19 fouls in Ekstraklasa, the league level 4.43.
- Fouls per 90 minutes of a player are fairly stable (Rounds 1 to 13, held in Round 14).
- I checked how much line-ups change in Ekstraklasa this autumn: the index D (below) has a standard deviation of about 1.06 fouls per match (95 matches). I did not put it next to the result of the same matches.

## Calculation

- **Model** = the engine's formula: mean fouls of both teams + referee effect (K = 5), from earlier days of the same season. A match counts when both teams have played at least 5 matches. The same formula in the Premier League.
- **Fouls per 90 of a player:** all his earlier matches in the collected data, pulled to the league mean with a weight of 360 minutes. A new player gets the league mean.
- **D of a team** = the sum of these values for today's eleven minus the mean of the same sum for the elevens of its earlier matches this season. D of a match = D home + D away.
- **Forecast with the line-up** = model + D. The weight is 1, nothing is fitted.
- Substitutes are not used, because nobody knows before the match who will come on.

## Matches

| Sample | Ekstraklasa | Premier League |
|---|---|---|
| Main: seasons 2022/23 to 2024/25 | 918, about 780 for the test | 1,140, about 990 for the test |
| Forward: autumn 2026/27, Rounds 1 to 18 | 162, about 115 for the test | about 180, about 130 for the test |

I do not have the player data of 2022/23 to 2024/25 yet. They have to be collected first.

## Thresholds, separately for each league

| Point | Sample | Threshold |
|---|---|---|
| **a. The line-up carries a signal** | main | slope of the model error on D at least 0.5 AND the whole 95% interval above 0 |
| **b. The forecast is better** | main | MAE lower by at least 0.05 fouls AND a gain in at least 2 of 3 seasons |
| **c. It works on new matches** | autumn 2026/27 | MAE not higher than without the line-up |

A slope of 1 means: when the line-up announces one foul more, there is one foul more. 0.5 is half of that. Interval: resampling match days, 10,000 draws, seed 20261223.

## How many matches

With a spread of the error of about 5.4 and a spread of D of about 1.06, a test with 80% power detects a slope of:

| Sample | Smallest slope |
|---|---|
| Ekstraklasa, 780 matches | about 0.51 |
| Premier League, 990 matches | about 0.45 |
| The autumn alone, 115 matches | about 1.3, not enough |

That is why the autumn is used for point c only. The spread of D in the Premier League is not known. I will check it before the calculation and write it here.

## Verdict

- a fails: **REFUTED** if the interval excludes 0.5. If it does not: **NOT ENOUGH DATA**.
- a passes, b fails: **the signal exists but is too small**.
- a and b pass, c fails: **PROMISING**.
- a, b and c pass: **CONFIRMED**. A change of the model is a separate decision before a round.

The line-up is known about an hour before the match. If the hypothesis passes, the engine needs a second forecast after the line-ups, next to the one sealed earlier.
