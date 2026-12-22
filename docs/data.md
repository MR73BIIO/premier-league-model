**English** · [Polski](pl/dane.md)

# Data

## Source

[football-data.co.uk](https://www.football-data.co.uk), file `E0` (Premier League) for the seasons 2016/17 to 2026/27. One row per match: date, teams, result, referee, fouls, cards, corners, shots and match odds.

The files used here were downloaded on 22 December 2026. Their SHA-256 hashes are in [`results/sources_2026-12-22.txt`](../results/sources_2026-12-22.txt). The current season is updated by the source, so its hash will be different after the next round.

The site offers the files free of charge for private use and does not allow commercial use or automated scraping for data products. This repository therefore holds no match data, only my own calculations and a script that gets eleven files from the source.

## Definitions

| Name | Columns | Meaning |
|---|---|---|
| Yellow cards | HY + AY | both teams |
| Cards | HY + AY + HR + AR | yellow + red, both teams |
| Fouls | HF + AF | fouls committed, both teams |
| Season | from the file | 2016/17 is the file `1617` |

Cards are used exactly as the source counts them. I have not checked how it counts a second yellow card, so numbers from here should not be compared one to one with ekstraklasa-model, where a card is a yellow card of a player.

## Known problems

- **Referee names with one match:** A Moss, K Kavanagh, O Langford, O Oliver, S Scott, S Singh, l Mason. Some look like typos: `l Mason` next to `L Mason` (83 matches), `O Oliver` next to `M Oliver` (298). They are listed, not corrected. A test that uses the referee has to say what it does with them.
- **No prices for the cards market.** The files have odds for the result, not for cards.
- **No line-ups and no players.** Only team totals.
- **Referee appointment time is not in the file.** The name is known before the match in reality, but the file does not show when.
