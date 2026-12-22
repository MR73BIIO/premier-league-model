[English](../data.md) · **Polski**

# Dane

## Źródło

[football-data.co.uk](https://www.football-data.co.uk), plik `E0` (Premier League) z sezonów 2016/17–2026/27. Jeden wiersz to jeden mecz: data, drużyny, wynik, sędzia, faule, kartki, rożne, strzały i kursy na wynik.

Pliki pobrałem 22 grudnia 2026. Ich sumy SHA-256 są w [`results/sources_2026-12-22.txt`](../../results/sources_2026-12-22.txt). Źródło dopisuje mecze do bieżącego sezonu, więc po następnej kolejce suma tego pliku będzie inna.

Strona udostępnia pliki za darmo do prywatnego użytku. Nie pozwala na użycie komercyjne ani na automatyczne pobieranie do produktów z danymi. Dlatego w repo nie ma danych meczowych, tylko moje obliczenia i skrypt, który pobiera jedenaście plików ze źródła.

## Definicje

| Nazwa | Kolumny | Znaczenie |
|---|---|---|
| Żółte kartki | HY + AY | obie drużyny |
| Kartki | HY + AY + HR + AR | żółte + czerwone, obie drużyny |
| Faule | HF + AF | faule popełnione, obie drużyny |
| Sezon | z pliku | 2016/17 to plik `1617` |

Kartki biorę dokładnie tak, jak liczy je źródło. Nie sprawdziłem, jak liczy drugą żółtą, więc tych liczb nie należy porównywać jeden do jednego z ekstraklasa-model, gdzie kartka to żółta kartka zawodnika.

## Znane problemy

- **Nazwiska sędziów z jednym meczem:** A Moss, K Kavanagh, O Langford, O Oliver, S Scott, S Singh, l Mason. Część wygląda na literówki: `l Mason` obok `L Mason` (83 mecze), `O Oliver` obok `M Oliver` (298). Są wypisane, ale nie poprawione. Test, który używa sędziego, musi powiedzieć, co z nimi robi.
- **Brak kursów na kartki.** W plikach są kursy na wynik, nie na kartki.
- **Brak składów i zawodników.** Są tylko sumy drużyn.
- **Nie wiadomo, kiedy ogłoszono sędziego.** W rzeczywistości nazwisko jest znane przed meczem, ale plik nie pokazuje od kiedy.
