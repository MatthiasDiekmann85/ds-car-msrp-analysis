# Daten

Dieses Repository enthält bewusst keine Rohdaten oder zeilenweisen bereinigten Exporte.

## Offizielle Quelle und Lizenzhinweis

Verwendet wurde `data.csv` aus dem Kaggle-Datensatz [Car Features and MSRP](https://www.kaggle.com/datasets/CooperUnion/cardataset) von CooperUnion/Jeffrey Shih. Die im Projektarchiv verwendete Datei stimmt bytegenau mit der offiziellen Kaggle-Datei überein:

| Merkmal | Wert |
| --- | --- |
| Dateiname | `data.csv` |
| Größe | 1.475.504 Bytes |
| Zeilen | 11.914 |
| Spalten | 16 |
| SHA-256 | `26e39d3e902246d01a93ae390f51129a288079aefad2cb3292751a262ffd62d8` |

Kaggle nennt als Herkunft Edmunds und Twitter, führt die Lizenz aber als **Unknown**. Aus diesem Grund wird die Datei hier nicht weiterverteilt. Vor einer eigenen Nutzung sind die aktuelle Kaggle-Datensatzseite, die Kaggle-Nutzungsbedingungen und gegebenenfalls die Rechte der ursprünglichen Quellen zu prüfen.

## Benötigte Datei

1. Den Datensatz über Kaggle herunterladen.
2. `data.csv` im Upload-Dialog des Colab-Notebooks auswählen.
3. Die Datei nicht committen; `.gitignore` schließt sie aus.

## Schema

| Spalte | Im Rohdatensatz | Bedeutung |
| --- | --- | --- |
| `Make` | Text | Hersteller |
| `Model` | Text | Modellbezeichnung |
| `Year` | Ganzzahl | Baujahr |
| `Engine Fuel Type` | Text | Kraftstoffart |
| `Engine HP` | Fließkomma | Motorleistung in HP |
| `Engine Cylinders` | Fließkomma | Zylinderzahl |
| `Transmission Type` | Text | Getriebeart |
| `Driven_Wheels` | Text | Antriebsart |
| `Number of Doors` | Fließkomma | Türanzahl |
| `Market Category` | Text | Marktsegment |
| `Vehicle Size` | Text | Fahrzeuggröße |
| `Vehicle Style` | Text | Karosserieform |
| `highway MPG` | Ganzzahl | Highway-Verbrauch in MPG |
| `city mpg` | Ganzzahl | Stadtverbrauch in MPG |
| `Popularity` | Ganzzahl | Popularitätswert |
| `MSRP` | Ganzzahl | Unverbindliche Preisempfehlung in USD |

Der Rohdatensatz enthält 715 vollständig doppelte Zeilen. Das Notebook filtert auf Baujahre ab 1995, ergänzt fehlende Werte und erzeugt `Total MPG` sowie `Price per HP`. Die daraus entstandenen Exporte `cars_cleaned_english.csv` und `cars_cleaned_german.csv` enthalten jeweils 11.090 Zeilen und 18 Spalten, sind wertgleich und ebenfalls nicht Teil des öffentlichen Repositorys.
