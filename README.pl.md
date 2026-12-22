[English](README.md) · **Polski**

# premier-league-model

[![DOI](https://zenodo.org/badge/github/1507328441.svg)](https://doi.org/10.5281/zenodo.25534077)

![Model meczów Premier League](docs/img/cover.pl.png)

Jak bardzo wahają się kartki i faule w Premier League, co da się o nich wiedzieć przed gwizdkiem i ile meczów trzeba, żeby odróżnić prawdziwy efekt od przypadku?

To siostrzany projekt [ekstraklasa-model](https://github.com/MR73BIIO/ekstraklasa-model). Ekstraklasa daje około 300 meczów na sezon i wiele pomysłów kończy się tam na „za mało danych”. Premier League ma dziesięć pełnych sezonów z sędzią, kartkami i faulami w każdym meczu. Dlatego pomysł sprawdzam najpierw tutaj, a potem osobno w Ekstraklasie. Obu lig nigdy nie łączę w jednej próbie.

**Stan: 22 grudnia 2026, wersja 0.1.** Archiwum jest zmierzone, a pierwsza hipoteza sprawdzona. Nie ma tu jeszcze modelu ani prognoz.

## W skrócie

- **3960 meczów**, od sierpnia 2016 do 21 grudnia 2026. W żadnym nie brakuje sędziego, kartek ani fauli.
- **Kartki: 3,65 na mecz, odchylenie standardowe 2,05.** Faule: 21,54, odchylenie 5,23.
- **Poziom kartek zmienia się między sezonami.** 2,99 na mecz w 2020/21, 4,38 w dotychczasowej części 2026/27. Średnia z dziesięciu lat to zły punkt odniesienia na dziś.
- **Więcej kartek nie znaczy po prostu więcej fauli.** W sezonie 2020/21 było najmniej kartek, a fauli tyle co zwykle.
- **Sędzia nie przeszedł testu.** Jego historia zmniejszyła błąd o 0,009 kartki na mecz, a próg wynosił 0,03 (3040 meczów). Hipoteza [PL-1](docs/pl/PL-1.md): ODRZUCONA.
- **Faworyt przeszedł test.** Mecze z wyraźnym faworytem mają o 0,65 kartki i o 2,43 faulu mniej niż mecze wyrównane, w każdym z 8 sezonów. Zysk w dokładności jest mały. Hipoteza [H-F2-PL](docs/pl/H-F2-PL.md): POTWIERDZONA dla fauli, składnik dla kartek.
- **Żeby zobaczyć różnicę pół kartki, trzeba około 270 meczów w każdej grupie.** Dla jednego faulu około 440.

![Kartki i faule na mecz według sezonów](docs/img/seasons.pl.png)

| Sezon | Mecze | Kartki na mecz | Powyżej 4,5 kartki | Faule na mecz | Sędziowie |
|---|---|---|---|---|---|
| 2016/17 | 380 | 3,74 | 33% | 22,72 | 20 |
| 2017/18 | 380 | 3,15 | 26% | 20,70 | 20 |
| 2018/19 | 380 | 3,33 | 26% | 20,46 | 18 |
| 2019/20 | 380 | 3,47 | 27% | 21,47 | 22 |
| 2020/21 | 380 | 2,99 | 18% | 21,77 | 20 |
| 2021/22 | 380 | 3,51 | 31% | 20,21 | 22 |
| 2022/23 | 380 | 3,66 | 30% | 21,53 | 23 |
| 2023/24 | 380 | 4,32 | 44% | 22,09 | 28 |
| 2024/25 | 380 | 4,19 | 41% | 22,07 | 26 |
| 2025/26 | 380 | 3,85 | 37% | 21,64 | 23 |
| 2026/27, do 21 grudnia | 160 | 4,38 | 45% | 23,38 | 22 |

Kartki = żółte + czerwone, obie drużyny.

## Co gdzie jest

| Plik | Co zawiera |
|---|---|
| [`docs/pl/wyniki.md`](docs/pl/wyniki.md) | co mówi pomiar, z liczbą meczów |
| [`docs/pl/dane.md`](docs/pl/dane.md) | źródło, definicje, znane problemy w danych |
| [`docs/pl/metoda.md`](docs/pl/metoda.md) | zasady dla każdej hipotezy, ile meczów potrzebuje test |
| [`docs/pl/hipotezy.md`](docs/pl/hipotezy.md) | lista pytań i ich status |
| [`measure/pl0_measure.py`](measure/pl0_measure.py) | skrypt, z którego pochodzą liczby o archiwum na tej stronie |
| [`measure/pl1_referee.py`](measure/pl1_referee.py) | test hipotezy PL-1 |
| [`measure/hf2_favourite.py`](measure/hf2_favourite.py) | test hipotezy H-F2-PL |
| [`results/`](results) | wydruki skryptów, tabela sezonów i sumy kontrolne plików źródłowych |

## Uruchom samodzielnie

Python 3.9 lub nowszy, bez dodatkowych pakietów.

```bash
python3 measure/pl0_measure.py --download
python3 measure/pl0_measure.py --until 2026-12-21
python3 measure/pl1_referee.py
python3 measure/hf2_favourite.py
```

Pierwsze polecenie pobiera pliki sezonów z football-data.co.uk do `data/`. Drugie wypisuje liczby o archiwum z tej strony, trzecie powtarza test PL-1, czwarte test H-F2-PL. Plik bieżącego sezonu rośnie po każdej kolejce, więc bez `--until` ostatni wiersz będzie inny. Oba testy nie używają bieżącego sezonu.

## Zasady, których się trzymam

- **Najpierw progi.** Każda hipoteza trafia do repo z progami i liczbą potrzebnych meczów, zanim cokolwiek policzę.
- **Za mało danych to też wynik.** Jeśli meczów jest mniej, niż test potrzebuje, status brzmi ZA MAŁO DANYCH, a nie „odrzucona”.
- **Bez zaglądania w przyszłość.** Do prognozy wchodzi tylko to, co wiadomo przed gwizdkiem.
- **Jedna liga, jedna próba.** Wynik z Anglii nie jest dowodem na Polskę. Tam trzeba go powtórzyć.

## Czego tu nie ma

- Surowych danych. Pliki sezonów należą do football-data.co.uk. Skrypt pobiera je ze źródła.
- Porad bukmacherskich. To projekt pomiarowy.

## Co dalej

1. Czy mecze z wyraźnym faworytem mają mniej kartek? Najpierw progi.
2. Zbierać kursy na kartki, żeby przyszły model dało się porównać z rynkiem. Pierwsze sprawdzenie: kurs zamknięcia linii 4,5 był we wszystkich 160 meczach sezonu 2026/27 rozegranych do 21 grudnia (jeden bukmacher, Superbet).

## Jak cytować

DOI wszystkich wersji: [10.5281/zenodo.25534077](https://doi.org/10.5281/zenodo.25534077). Wersja 0.1: [10.5281/zenodo.25534078](https://doi.org/10.5281/zenodo.25534078).

Zobacz [`CITATION.cff`](CITATION.cff) albo użyj „Cite this repository” na GitHubie.

Jeśli wersje językowe się różnią, obowiązuje angielska.

---

Marcin Ruszczak · PL · DE · RU · EN
