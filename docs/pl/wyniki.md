[English](../findings.md) · **Polski**

# Wyniki

Stan: 22 grudnia 2026. Tylko pomiar archiwum (PL-0). Żadna hipoteza nie została jeszcze policzona.
Wszystkie liczby pochodzą ze skryptu `measure/pl0_measure.py`, wydruk w [`results/pl0_2026-12-21.txt`](../../results/pl0_2026-12-21.txt).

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
- Tego, jak bardzo sędziowie różnią się od siebie, tu nie liczę. To pierwsza hipoteza i najpierw powstaną jej progi.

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
