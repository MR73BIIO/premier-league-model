**English** · [Polski](pl/metoda.md)

# Method

## Order of work

1. **Measure** the data: how many matches, what is missing, how much the numbers vary. Done, see [`findings.md`](findings.md).
2. **Write the hypothesis** with its thresholds, samples and verdict rules, and commit it.
3. **Count the matches** it needs.
4. **Calculate** once, and publish the result, whatever it is.
5. **Repeat in Ekstraklasa** as a separate test with its own thresholds.

The commit history shows the order: the file of a hypothesis is older than its result.

## How many matches

For two groups, at the 5% level and 80% power:

```
n per group = 16 * (standard deviation / difference)^2
```

The standard deviation comes from the measurement, not from memory. The difference is chosen before the calculation: the smallest effect that would matter.

## Status of a hypothesis

| Status | Meaning |
|---|---|
| IDEA | a question, no thresholds yet, nothing may be calculated |
| WRITTEN | thresholds and samples committed |
| NOT ENOUGH DATA | fewer matches than the test needs, it waits |
| PROMISING | passed the main threshold, not all of them |
| CONFIRMED | passed all thresholds |
| REFUTED | enough matches, thresholds not met |

Thresholds do not change after the result.

## Testing rules

- **Time split.** Fitted on older seasons, tested on seasons the model has not seen.
- **No look-ahead.** Averages of a referee or a team use only matches played before the one being predicted.
- **Season level.** The number of cards changes between seasons, so every test compares inside a season or corrects for it.
- **Baseline first.** A signal has to beat the league average, and a new signal has to beat the ones already accepted.
- **Two leagues, two tests.** Matches from England and Poland are never put in one sample.
