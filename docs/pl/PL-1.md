[English](../hypotheses/PL-1.md) · **Polski**

# PL-1: czy sędzia przewiduje kartki w Premier League?

Zapisane 22 grudnia 2026, przed jakimkolwiek liczeniem. Progi poniżej nie zmieniają się po wyniku.

## Pytanie

Czy znajomość sędziego daje dokładniejszą prognozę kartek niż sam poziom ligi, i o ile?

Czego ten test NIE robi: nie porównuje z rynkiem i nie szuka zakładów. To osobna hipoteza.

## Dane

- football-data.co.uk, plik E0. Kartki = żółte + czerwone, tak jak liczy je źródło.
- **Rozgrzewka:** 2016/17 i 2017/18 (760 meczów), bez oceny.
- **Test:** 2018/19–2025/26 (8 sezonów, 3040 meczów).
- **Sezon 2026/27 zostaje nietknięty** na późniejszy test w przód. Znane są z niego tylko średnie z PL-0.
- Nazwisk z literówkami nie poprawiam: takie nazwisko jest traktowane jak nowy sędzia.

## Prognozy

Obie używają tylko meczów z wcześniejszych dni. Mecze z tego samego dnia nie wchodzą.

- **Poziom ligi** = (kartki w tym sezonie do tej pory + 50 × średnia poprzedniego sezonu) / (mecze w tym sezonie do tej pory + 50). Zmiana poziomu między sezonami nie powinna udawać sygnału sędziego. Pierwszy sezon rozgrzewki nie ma poprzednika, więc bierze własną średnią; nie jest oceniany.
- **Sędzia** = poziom ligi × współczynnik sędziego. Współczynnik = (kartki w jego wcześniejszych meczach + 10 × poziom) / (suma poziomów ligi z dni tych meczów + 10 × poziom), gdzie poziom to poziom ligi w dniu prognozy. Nowy sędzia ma współczynnik 1. Waga 10 pochodzi z wcześniejszej pracy nad Ekstraklasą i nie jest dobierana do wyniku.

## Progi

Zysk = średni błąd bezwzględny (MAE) poziomu ligi minus MAE prognozy z sędzią, na tych samych meczach.

- **PL-1a (sygnał jest):** zysk co najmniej 0,03 kartki na mecz ORAZ dolny koniec 95% przedziału powyżej 0. Przedział z losowania całych sędziów (bootstrap, 10 000 losowań, ziarno 20261222, percentyle 2,5 i 97,5), bo mecze jednego sędziego nie są niezależne.
- **PL-1b (sygnał jest trwały):** zysk powyżej 0 w co najmniej 6 z 8 sezonów.
- Informacyjnie, bez progu: zysk jako procent MAE obok Ekstraklasy 2025/26 (0,067 z 1,851, czyli 3,6%, SE 0,027, 297 meczów). Błąd po stronie Ekstraklasy jest za duży, żeby powiedzieć „większy czy mniejszy”, a oba źródła liczą kartki inaczej.

## Ile meczów

Rozrzut różnicy błędów na mecz, z Ekstraklasy: 0,027 × √297 ≈ 0,47. Test na parach, poziom 5%, moc 80%: n ≈ 7,85 × (0,47 / d)².

| Różnica d | Mecze |
|---|---|
| 0,067 (jak w Ekstraklasie) | ok. 390 |
| 0,03 (próg) | ok. 1930 |

Meczów jest 3040. Jeśli rozrzut zmierzony tutaj będzie tak duży, że n dla 0,03 przekroczy 3040, „nie” w PL-1a zmienia się w ZA MAŁO DANYCH.

## Werdykt

- a i b spełnione: POTWIERDZONA. Sędzia staje się punktem odniesienia dla następnych hipotez w tej lidze.
- a spełnione, b nie: OBIECUJĄCA, nie wchodzi do modelu.
- a niespełnione: ODRZUCONA albo ZA MAŁO DANYCH według reguły wyżej.
