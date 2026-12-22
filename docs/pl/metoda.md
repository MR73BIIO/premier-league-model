[English](../method.md) · **Polski**

# Metoda

## Kolejność pracy

1. **Zmierzyć** dane: ile jest meczów, czego brakuje, jak bardzo liczby się wahają. Zrobione, zobacz [`wyniki.md`](wyniki.md).
2. **Zapisać hipotezę** z progami, próbami i regułami werdyktu i wgrać ją do repo.
3. **Policzyć, ile meczów** potrzebuje.
4. **Policzyć** raz i opublikować wynik, jakikolwiek będzie.
5. **Powtórzyć w Ekstraklasie** jako osobny test z własnymi progami.

Kolejność widać w historii commitów: plik hipotezy jest starszy niż jej wynik.

## Ile meczów

Dla dwóch grup, na poziomie 5% i przy mocy 80%:

```
n na grupę = 16 * (odchylenie standardowe / różnica)^2
```

Odchylenie standardowe pochodzi z pomiaru, nie z pamięci. Różnicę wybieram przed liczeniem: to najmniejszy efekt, który miałby znaczenie.

## Status hipotezy

| Status | W wersji angielskiej | Znaczenie |
|---|---|---|
| POMYSŁ | IDEA | pytanie bez progów, niczego nie wolno liczyć |
| ZAPISANA | WRITTEN | progi i próby są w repo |
| ZA MAŁO DANYCH | NOT ENOUGH DATA | meczów jest mniej, niż test potrzebuje, hipoteza czeka |
| OBIECUJĄCA | PROMISING | spełniła główny próg, ale nie wszystkie |
| POTWIERDZONA | CONFIRMED | spełniła wszystkie progi |
| ODRZUCONA | REFUTED | meczów wystarczyło, progi niespełnione |

Progi nie zmieniają się po wyniku.

## Zasady testów

- **Podział w czasie.** Dopasowanie na starszych sezonach, test na sezonach, których model nie widział.
- **Bez zaglądania w przyszłość.** Średnie sędziego i drużyny liczą tylko mecze rozegrane przed prognozowanym.
- **Poziom sezonu.** Liczba kartek zmienia się między sezonami, więc każdy test porównuje mecze w obrębie sezonu albo wprowadza poprawkę.
- **Najpierw punkt odniesienia.** Sygnał musi pobić średnią ligi, a nowy sygnał musi pobić te już przyjęte.
- **Dwie ligi, dwa testy.** Meczów z Anglii i Polski nigdy nie wkładam do jednej próby.
