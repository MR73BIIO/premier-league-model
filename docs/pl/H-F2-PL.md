[English](../hypotheses/H-F2-PL.md) · **Polski**

# H-F2-PL: czy wyrównany mecz ma więcej kartek i fauli?

Zapisane 22 grudnia 2026, przed jakimkolwiek liczeniem. Progi poniżej nie zmieniają się po wyniku.

## Pytanie

Gdy jest wyraźny faworyt, czy w meczu jest mniej kartek i mniej fauli niż w meczu wyrównanym? Kartki i faule to dwa osobne testy z osobnymi werdyktami.

Czego ten test NIE robi: nie porównuje z kursami na kartki i nie szuka zakładów.

## Co wiedziałem przed zapisaniem progów

- Z PL-0 i PL-1: średnie, rozrzut i poziom kartek w sezonach. PL-1 liczyła te same sezony, ale bez kursów.
- Sprawdziłem kompletność i rozkład kursów 1X2 (są w każdym meczu). Nie zestawiałem ich z kartkami ani faulami.
- Badania z Anglii (dane z lat 1996–2003) wskazują, że w meczach wyrównanych kartek jest więcej. Kierunek jest więc oczekiwany, a nie odkryty.

## Dane

- football-data.co.uk, plik E0. Kartki = żółte + czerwone. Faule = suma obu drużyn.
- Kursy 1X2: średnia rynku sprzed meczu (kolumny BbAv do 2018/19, Avg od 2019/20). Kursów zamknięcia nie używam, bo nie ma ich we wcześniejszych sezonach.
- **Przewaga faworyta I** = |p(gospodarz) − p(gość)|, prawdopodobieństwa po usunięciu marży.
- Rozgrzewka: 2016/17 i 2017/18. **Test:** 2018/19–2025/26, 3040 meczów.
- **Sezon 2026/27 zostaje nietknięty** na test w przód.

## Jak liczę

- **Poziom ligi** jak w PL-1: mecze tego sezonu z wcześniejszych dni + 50 × średnia poprzedniego sezonu. Dla fauli tak samo.
- **Odchylenie** = wynik meczu minus poziom ligi. Sędziego nie odejmuję, bo PL-1 została odrzucona.
- W każdym sezonie układam mecze według I i biorę 126 najbardziej wyrównanych oraz 126 z najwyraźniejszym faworytem. Razem po 1008 meczów. Remisy w I rozstrzyga data, potem nazwa gospodarza.
- **Efekt** = średnie odchylenie w meczach z faworytem minus średnie odchylenie w meczach wyrównanych. Oczekuję wartości ujemnej.
- Przedział: losowanie całych dni meczowych, 10 000 losowań, ziarno 20261222. Testy są dwa, więc przedział ma 97,5%, a nie 95%.

## Progi

| | Kartki | Faule |
|---|---|---|
| **a. Efekt jest** | co najmniej 0,30 kartki mniej ORAZ cały przedział poniżej 0 | co najmniej 0,75 faula mniej ORAZ cały przedział poniżej 0 |
| **b. Efekt jest trwały** | właściwy kierunek w co najmniej 6 z 8 sezonów | tak samo |
| **c. Wystarcza sam** | prognoza z I ma MAE niższe o co najmniej 0,03 niż poziom ligi | MAE niższe o co najmniej 0,08 |

W punkcie c prognoza = poziom ligi + nachylenie × (I − średnie I). Nachylenie (metoda najmniejszych kwadratów na odchyleniach) i średnie I pochodzą ze wszystkich meczów wcześniejszych sezonów, od 2016/17.

## Werdykt, osobno dla kartek i fauli

- a i b spełnione: **POTWIERDZONA jako składnik**. Wchodzi do kolejki do wspólnego modelu, który dostanie własny test.
- a, b i c spełnione: **POTWIERDZONA, wystarcza sama**.
- a spełnione, b nie: **OBIECUJĄCA**.
- a niespełnione: **ODRZUCONA**, jeśli przedział wyklucza efekt progowy (0,30 kartki lub 0,75 faula). Jeśli go nie wyklucza: **ZA MAŁO DANYCH**.

Punkt c najpewniej nie przejdzie. Z rachunku: efekt 0,30 kartki poprawia MAE tylko o ok. 0,004, a zysk 0,03 wymagałby różnicy ok. 0,9 kartki między grupami. Dlatego c nie decyduje o tym, czy efekt istnieje.

## Ile meczów

Dwie grupy, poziom 2,5%, moc 80%: n na grupę ≈ 19 × (σ/δ)².

| | σ | δ | Potrzeba na grupę | Mamy |
|---|---|---|---|---|
| Kartki | 2,05 | 0,30 | ok. 890 | 1008 |
| Faule | 5,23 | 0,75 | ok. 920 | 1008 |
