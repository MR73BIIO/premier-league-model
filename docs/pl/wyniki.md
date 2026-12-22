[English](../findings.md) · **Polski**

# Wyniki

Stan: 22 grudnia 2026. Pomiar archiwum (PL-0) i jedna hipoteza (PL-1).
Liczby z PL-0 pochodzą ze skryptu `measure/pl0_measure.py`, wydruk w [`results/pl0_2026-12-21.txt`](../../results/pl0_2026-12-21.txt).

## PL-0: archiwum

3960 meczów, od 13 sierpnia 2016 do 21 grudnia 2026: dziesięć pełnych sezonów i 160 meczów sezonu 2026/27.

| Na mecz, obie drużyny | Średnia | Odchylenie standardowe |
|---|---|---|
| Żółte kartki | 3,53 | 2,00 |
| Żółte + czerwone | 3,65 | 2,05 |
| Faule | 21,54 | 5,23 |

### Poziom kartek nie jest stały
- Najniższy sezon: 2020/21, 2,99 kartki na mecz. Najwyższy pełny sezon: 2023/24, 4,32.
- Sezon 2026/27 ma po 160 meczach 4,38. Jeszcze trwa, więc ta liczba się zmieni.
- Mecze z więcej niż 4,5 kartki: 18% w 2020/21, 44% w 2023/24.
- Co z tego wynika: test musi porównywać mecze w obrębie sezonu albo wprowadzać poprawkę na sezon. Ten sam próg na surowych kartkach mierzyłby głównie rok.
- Nie sprawdzałem, dlaczego poziom się zmienia.

### Faule i kartki nie chodzą razem
- 2020/21: najmniej kartek (2,99), ale 21,77 faulu na mecz, trochę powyżej średniej z całego archiwum.
- 2021/22: najmniej fauli (20,21), a kartek więcej (3,51) niż sezon wcześniej.
- To porównanie jedenastu średnich sezonowych, a nie test.

### Sędziowie
- 50 nazwisk, 35 z co najmniej 10 meczami, 31 z co najmniej 30, 18 z co najmniej 100.
- Część nazwisk z jednym meczem wygląda na literówki w źródle, zobacz [`dane.md`](dane.md). Nie zmieniają one liczby sędziów z co najmniej 10 meczami.
- Tego, jak bardzo sędziowie różnią się od siebie, tu nie liczę. To, czy sędzia pomaga przewidzieć kartki, sprawdza PL-1 poniżej.

### Ile meczów potrzebuje test

Dwie grupy, poziom 5%, moc 80%: `n na grupę = 16 * (odchylenie standardowe / różnica)^2`.

| Różnica do wykrycia | Mecze na grupę |
|---|---|
| 0,3 kartki | 746 |
| 0,5 kartki | 269 |
| 1 kartka | 67 |
| 0,5 faulu | 1753 |
| 1 faul | 438 |
| 2 faule | 110 |

Przy 3960 meczach podział na dwie połowy pokaże 0,3 kartki. Rzadka sytuacja, na przykład derby, jest za mała nawet przy dziesięciu sezonach.

## PL-1: sędzia a kartki

Reguły: [`PL-1.md`](PL-1.md), wgrane przed liczeniem. Skrypt: `measure/pl1_referee.py`, wydruk w [`results/pl1_2026-12-22.txt`](../../results/pl1_2026-12-22.txt).

**Werdykt: ODRZUCONA.** Znajomość sędziego zmniejszyła błąd o 0,009 kartki na mecz, czyli o 0,6%, na 3040 meczach. Próg wynosił 0,03. Przedział 95%, od −0,006 do +0,025, obejmuje zero i leży poniżej progu.

Średni błąd bezwzględny, kartki na mecz:

| Sezon | Poziom ligi | Z sędzią | Zysk |
|---|---|---|---|
| 2018/19 | 1,500 | 1,475 | +0,025 |
| 2019/20 | 1,598 | 1,579 | +0,020 |
| 2020/21 | 1,390 | 1,369 | +0,021 |
| 2021/22 | 1,653 | 1,622 | +0,031 |
| 2022/23 | 1,582 | 1,564 | +0,018 |
| 2023/24 | 1,739 | 1,737 | +0,003 |
| 2024/25 | 1,785 | 1,813 | −0,028 |
| 2025/26 | 1,627 | 1,644 | −0,017 |
| **Razem** | **1,609** | **1,600** | **+0,009** |

- PL-1a, zysk co najmniej 0,03 i przedział powyżej 0: nie.
- PL-1b, zysk powyżej 0 w co najmniej 6 z 8 sezonów: tak, 6 z 8.
- Meczów wystarczyło: przy zmierzonym rozrzucie trzeba 742, było 3040.
- Informacyjnie: w Ekstraklasie 2025/26 sam sędzia zmniejszył błąd o 0,067 (SE 0,027, 297 meczów, inne źródło i trochę inne liczenie kartek).

Czego to nie mówi: że sędziowie się nie różnią. Mówi, że taki sposób użycia historii sędziego nie daje prawie nic ponad poziom ligi.

**Zauważone po wyniku, więc to nie jest wniosek:** zysk wynosił od 0,018 do 0,031 w każdym z pierwszych pięciu sezonów, a w trzech ostatnich był bliski zera albo ujemny. Jeśli zechcę sprawdzić dlaczego, potrzebna jest nowa hipoteza z własnymi progami i danymi, których tu nie użyłem.
