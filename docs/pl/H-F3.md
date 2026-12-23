[English](../hypotheses/H-F3.md) · **Polski**

# H-F3: czy wyjściowa jedenastka przewiduje faule? Ekstraklasa i Premier League

Zapisane 23 grudnia 2026, przed jakimkolwiek liczeniem. Progi poniżej nie zmieniają się po wyniku.
Każda liga ma osobny test i osobny werdykt, lig nie mieszam. Ten sam tekst (po angielsku) jest w [ekstraklasa-model](https://github.com/MR73BIIO/ekstraklasa-model).

## Pytanie

Nasz model fauli zna drużyny i sędziego, ale nie wie, kto dziś gra. Czy poprawia go informacja, że w składzie jest więcej (albo mniej) faulujących zawodników niż zwykle?

Czego ten test NIE robi: nie porównuje z kursami na faule i nie szuka zakładów.

## Co wiem przed zapisaniem progów

- H-F2F: sam model (drużyny + sędzia) mylił się w Ekstraklasie średnio o 4,19 faula, poziom ligi o 4,43.
- Faule na 90 minut są u zawodników dość stabilne (K1–K13 potwierdzone w K14).
- Sprawdziłem, jak bardzo zmieniają się składy jesienią w Ekstraklasie: wskaźnik D (niżej) ma rozrzut ok. 1,06 faula na mecz (95 meczów). Nie zestawiałem go z wynikiem tych samych meczów.

## Jak liczę

- **Model** = wzór silnika: średnie faule obu drużyn + efekt sędziego (K=5), z wcześniejszych dni tego samego sezonu. Mecz wchodzi, gdy obie drużyny mają za sobą co najmniej 5 meczów. W Premier League ten sam wzór.
- **Faule zawodnika na 90 minut:** wszystkie jego wcześniejsze mecze w zebranych danych, ściągnięte do średniej ligi wagą 360 minut. Nowy zawodnik ma średnią ligi.
- **D drużyny** = suma tych wartości dla dzisiejszej jedenastki minus średnia taka suma dla jedenastek z jej wcześniejszych meczów w sezonie. D meczu = D gospodarzy + D gości.
- **Prognoza ze składem** = model + D. Waga wynosi 1, niczego nie dopasowuję.
- Zmienników nie uwzględniam, bo przed meczem nie wiadomo, kto wejdzie.

## Mecze

| Próba | Ekstraklasa | Premier League |
|---|---|---|
| Główna: sezony 2022/23–2024/25 | 918, do testu ok. 780 | 1140, do testu ok. 990 |
| W przód: jesień 2026/27, K1–K18 | 162, do testu ok. 115 | ok. 180, do testu ok. 130 |

Sezonów 2022/23–2024/25 z zawodnikami jeszcze nie mamy. Najpierw trzeba je zebrać.

## Progi, dla każdej ligi osobno

| Punkt | Próba | Próg |
|---|---|---|
| **a. Skład niesie sygnał** | główna | nachylenie błędu modelu względem D co najmniej 0,5 ORAZ cały przedział 95% powyżej 0 |
| **b. Prognoza jest lepsza** | główna | średni błąd mniejszy o co najmniej 0,05 faula ORAZ zysk w co najmniej 2 z 3 sezonów |
| **c. Działa na nowych meczach** | jesień 2026/27 | średni błąd nie większy niż bez składu |

Nachylenie 1 znaczy: gdy skład zapowiada o 1 faul więcej, pada o 1 faul więcej. 0,5 to połowa tego. Przedział: losowanie dni meczowych, 10 000 razy, ziarno 20261223.

## Ile meczów

Przy rozrzucie błędu ok. 5,4 i rozrzucie D ok. 1,06 test z mocą 80% wykrywa nachylenie:

| Próba | Najmniejsze wykrywalne nachylenie |
|---|---|
| Ekstraklasa, 780 meczów | ok. 0,51 |
| Premier League, 990 meczów | ok. 0,45 |
| Sama jesień, 115 meczów | ok. 1,3, czyli za mało |

Dlatego jesień wystarcza tylko na punkt c. Rozrzut D w Premier League jest nieznany, sprawdzę go przed liczeniem i wpiszę.

## Werdykt

- a niespełnione: **ODRZUCONA**, jeśli przedział wyklucza 0,5. Jeśli nie wyklucza: **ZA MAŁO DANYCH**.
- a spełnione, b nie: **sygnał jest, ale za mały**.
- a i b spełnione, c nie: **OBIECUJĄCA**.
- a, b i c spełnione: **POTWIERDZONA**. Zmiana modelu to osobna decyzja przed kolejką.

Skład jest znany ok. godzinę przed meczem. Gdyby hipoteza przeszła, silnik potrzebuje drugiej prognozy po ogłoszeniu składów, obok tej zapieczętowanej wcześniej.
