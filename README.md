**English** · [Polski](README.pl.md)

# premier-league-model

![Premier League match model](docs/img/cover.png)

How much do cards and fouls vary in the Premier League, what can be known about them before kick-off, and how many matches does it take to tell a real effect from luck?

This is the sister project of [ekstraklasa-model](https://github.com/MR73BIIO/ekstraklasa-model). The Polish league gives about 300 matches a season, and many ideas there end with "not enough data". The Premier League has ten full seasons with the referee, cards and fouls of every match. So an idea is tested here first, and then separately in Ekstraklasa. The two leagues are never mixed in one sample.

**State: 22 December 2026, version 0.1.** The archive is measured. There is no model, no prediction and no result of a hypothesis here yet.

## Short version

- **3,960 matches**, from August 2016 to 21 December 2026. No missing referee, card or foul count.
- **Cards: 3.65 per match, standard deviation 2.05.** Fouls: 21.54, standard deviation 5.23.
- **The level of cards moves between seasons.** 2.99 per match in 2020/21, 4.38 in 2026/27 so far. An average over ten years is a bad baseline for today.
- **More cards does not simply mean more fouls.** 2020/21 had the fewest cards and an average number of fouls.
- **To see a difference of half a card, a test needs about 270 matches in each group.** For one foul, about 440.

![Cards and fouls per match by season](docs/img/seasons.png)

| Season | Matches | Cards per match | Over 4.5 cards | Fouls per match | Referees |
|---|---|---|---|---|---|
| 2016/17 | 380 | 3.74 | 33% | 22.72 | 20 |
| 2017/18 | 380 | 3.15 | 26% | 20.70 | 20 |
| 2018/19 | 380 | 3.33 | 26% | 20.46 | 18 |
| 2019/20 | 380 | 3.47 | 27% | 21.47 | 22 |
| 2020/21 | 380 | 2.99 | 18% | 21.77 | 20 |
| 2021/22 | 380 | 3.51 | 31% | 20.21 | 22 |
| 2022/23 | 380 | 3.66 | 30% | 21.53 | 23 |
| 2023/24 | 380 | 4.32 | 44% | 22.09 | 28 |
| 2024/25 | 380 | 4.19 | 41% | 22.07 | 26 |
| 2025/26 | 380 | 3.85 | 37% | 21.64 | 23 |
| 2026/27, to 21 December | 160 | 4.38 | 45% | 23.38 | 22 |

Cards = yellow + red, both teams.

## What is where

| File | What |
|---|---|
| [`docs/findings.md`](docs/findings.md) | what the measurement says, with sample sizes |
| [`docs/data.md`](docs/data.md) | source, definitions, known problems in the data |
| [`docs/method.md`](docs/method.md) | rules for every hypothesis, how many matches a test needs |
| [`docs/hypotheses/`](docs/hypotheses/README.md) | the list of questions and their status |
| [`measure/pl0_measure.py`](measure/pl0_measure.py) | the script behind every number on this page |
| [`results/`](results) | its output, the season table and the hashes of the source files |

## Run it yourself

Python 3.9 or newer, no extra packages.

```bash
python3 measure/pl0_measure.py --download
python3 measure/pl0_measure.py --until 2026-12-21
```

The first command gets the season files from football-data.co.uk into `data/`. The second prints the numbers from this page. The file of the current season grows after every round, so without `--until` the last row will differ.

## Rules I keep

- **Thresholds first.** Every hypothesis is committed with its thresholds and the number of matches it needs, before any calculation.
- **Not enough data is a result.** If there are fewer matches than the test needs, the status is NOT ENOUGH DATA, not "rejected".
- **No look-ahead.** Only what is known before kick-off goes into a prediction.
- **One league, one sample.** A result from England is not evidence about Poland. It has to be repeated there.

## What is not here

- No raw data. The season files belong to football-data.co.uk. The script downloads them from the source.
- No betting advice. This is a measurement project.

## Next

1. How strong is the referee signal in the Premier League, compared with Ekstraklasa? Thresholds first.
2. Do matches with a clear favourite have fewer cards?
3. Collect the prices of the cards market, so that a future model can be compared with it. First check: a closing price for the 4.5 line was found in 31 of 31 matches played from 3 to 21 December 2026 (one bookmaker, Superbet).

## How to cite

See [`CITATION.cff`](CITATION.cff), or use "Cite this repository" on GitHub.

If the language versions differ, the English one applies.

---

Marcin Ruszczak · PL · DE · RU · EN
