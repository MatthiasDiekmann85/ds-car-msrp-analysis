# Explorative Analyse eines Fahrzeugdatensatzes

![Tests](https://github.com/MatthiasDiekmann85/car-msrp-analysis/actions/workflows/tests.yml/badge.svg)

Dieses Portfolio-Projekt bereinigt, transformiert und analysiert einen Datensatz mit technischen Fahrzeugmerkmalen, Verbrauchsangaben, Popularität und unverbindlichen Preisempfehlungen (MSRP). Im Mittelpunkt stehen eine nachvollziehbare Datenaufbereitung, Feature Engineering und die Frage, wie Leistung, Fahrzeuggröße, Antrieb und Verbrauch mit dem Preis zusammenhängen.

## Aufgabenstellung, Lösung und Ergebnispräsentation

Die drei zentralen Projektartefakte gehören fachlich zusammen:

1. [Aufgabenstellung](notebooks/python_data_analysis_assignment.ipynb) – beschreibt Datensatz, Analysefragen und erwartete Arbeitsschritte.
2. [Finales Analyse-Notebook](notebooks/python_data_analysis.ipynb) – dokumentiert Datenbereinigung, Feature Engineering, Auswertungen und Interpretation.
3. [Ergebnispräsentation](presentation/analyse_des_fahrzeugdatensatzes.pdf) – fasst Problem, Vorgehen, wichtigste Visualisierungen und Handlungsempfehlungen auf neun Seiten zusammen.

Die Präsentation entstand im Fortbildungsteam von Claudia Tagbo, Matthias Diekmann und Sadiq Qais. Diese sichtbare Team-Attribution bleibt als fachlich korrekte Urheberangabe erhalten.

## Zentrale Ergebnisse

| Kennzahl | Ergebnis |
| --- | ---: |
| Analysierte Fahrzeuge ab Baujahr 1995 | **11.090** |
| Zeitraum | 1995–2017 |
| Hersteller | 48 |
| Median MSRP | 31.302,50 USD |
| Mittlere Motorleistung | 256,53 HP |
| Spearman-Korrelation Motorleistung–MSRP | **0,83** |
| Spearman-Korrelation Stadt–Highway-MPG | **0,95** |

Die stärkste fachlich relevante Beziehung ist der monotone Zusammenhang zwischen Motorleistung und MSRP: Die Spearman-Korrelation von `0,83` ist deutlich höher als die lineare Pearson-Korrelation von `0,65`. Das spricht dafür, dass der Preis mit zunehmender Leistung stark, aber nicht rein linear steigt. Stadt- und Highway-Verbrauch hängen erwartungsgemäß sehr eng zusammen.

![Spearman-Korrelationsmatrix](results/correlation_spearman.png)

## Fachliches Ziel

Die Analyse überführt einen unbereinigten Fahrzeugdatensatz in einen auswertbaren Stand und beantwortet vier Fragen:

1. Welche fehlenden Werte und ungeeigneten Datentypen müssen behandelt werden?
2. Welche zusätzlichen Merkmale unterstützen die Interpretation von Verbrauch und Preis?
3. Wie unterscheiden sich MSRP und Popularität nach Antrieb, Fahrzeuggröße und Zylinderzahl?
4. Welche linearen und rangbasierten Beziehungen bestehen zwischen Leistung, Preis, Popularität und Verbrauch?

## Datenquelle

Die lokale Projektdatei ist bytegleich mit `data.csv` aus dem Kaggle-Datensatz [Car Features and MSRP](https://www.kaggle.com/datasets/CooperUnion/cardataset) von CooperUnion/Jeffrey Shih. Kaggle beschreibt die Daten als aus Edmunds- und Twitter-Informationen zusammengestellt, weist die Lizenz aber als **Unknown** aus. Deshalb enthält dieses Repository weder die Rohdaten noch die beiden zeilenweisen bereinigten Exporte.

Download, SHA-256, Schema und Ablagehinweise stehen in [data/README.md](data/README.md).

## Methodik und Pipeline

1. Struktur, Datentypen und fehlende Werte prüfen.
2. Fehlende Kraftstoff-, Marktsegment-, Leistungs-, Zylinder- und Türwerte fachlich beziehungsweise per Median ergänzen.
3. Text- und numerische Datentypen vereinheitlichen.
4. Fahrzeuge vor 1995 ausschließen und ausgewählte Kategorien kleinschreiben.
5. `Total MPG` als Mittelwert aus Stadt- und Highway-MPG sowie `Price per HP` als MSRP je HP erzeugen.
6. Deskriptive Statistiken und gruppierte Mittelwerte berechnen.
7. Histogramm, Balken-, Streu- und Boxplot erstellen.
8. Pearson-, Spearman- und Kendall-Korrelationen vergleichen.

## Modellwahl

Das Projekt trainiert bewusst **kein Vorhersagemodell**. Ziel ist eine explorative Datenanalyse, nicht Preisprognose oder Kausalinferenz. Gruppenanalysen und drei Korrelationsmaße sind für diese Fragestellung transparenter als ein zusätzliches Modell ohne saubere Holdout-Strategie und fachlich definierte Zielmetrik.

## Interpretation und Trade-offs

- Motorleistung und MSRP zeigen einen starken positiven Zusammenhang. Die Differenz zwischen Pearson (`0,65`) und Spearman (`0,83`) stützt die im Notebook beschriebene nichtlineare Preissteigerung.
- City MPG und Highway MPG sind über alle drei Verfahren sehr stark positiv korreliert (`0,85` bis `0,95`).
- Leistung hängt negativ mit Verbrauchseffizienz zusammen; je nach Maß liegt die Korrelation zwischen Engine HP und City MPG bei `-0,38` bis `-0,63`.
- Die Median-Imputation für fehlende Leistungswerte hält alle Zeilen im Datensatz, kann aber Streuung und Korrelationen glätten.
- Die Analyse belässt Duplikate im Datensatz. Dadurch können häufig wiederholte Fahrzeugvarianten gruppierte Ergebnisse stärker gewichten.

Die vollständigen aggregierten Tabellen stehen unter [results](results/). Die Diagramme wurden unverändert aus den gespeicherten Notebook-Ausgaben extrahiert.

![Durchschnittlicher MSRP nach Fahrzeuggröße](results/average_msrp_by_vehicle_size.png)

## Projektstruktur

```text
.
├── .github/
│   └── workflows/
│       └── tests.yml
├── LICENSE
├── README.md
├── requirements.txt
├── notebooks/
│   ├── python_data_analysis_assignment.ipynb
│   └── python_data_analysis.ipynb
├── presentation/
│   └── analyse_des_fahrzeugdatensatzes.pdf
├── data/
│   └── README.md
├── results/
│   ├── metrics.json
│   ├── descriptive_statistics.csv
│   ├── grouped_vehicle_summary.csv
│   ├── correlation_*.csv
│   └── sieben gespeicherte Diagramme
└── tests/
    └── test_repository_contract.py
```

## Installation und Ausführung

Die festen Versions-Pins dienen als Reproduzierbarkeitsvorgabe. Die Stände für pandas, NumPy und Seaborn wurden aus einer gespeicherten Versionsausgabe im zugehörigen Projektbestand übernommen; Matplotlib `3.10.0` ist in den Metadaten der gespeicherten Abbildungen dokumentiert. PyMuPDF `1.27.2.3` ist ausschließlich die festgelegte und für den Audit tatsächlich verwendete Testabhängigkeit, mit der der Repository-Vertrag alle neun PDF-Seiten rendert und ihren extrahierten Text prüft. Eine Neuinstallation der vollständigen Kombination wurde für die Veröffentlichung nicht reproduziert.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -B -m unittest discover -s tests -v
```

Das finale Analyse-Notebook verwendet `google.colab.files.upload()` und ist daher für eine erneute Ausführung in Google Colab vorgesehen:

1. `data.csv` über die offizielle Kaggle-Seite beziehen.
2. [notebooks/python_data_analysis.ipynb](notebooks/python_data_analysis.ipynb) in Colab öffnen.
3. Beim Upload-Dialog `data.csv` auswählen.
4. Die Zellen von oben nach unten ausführen und die entstehenden Kennzahlen gegen [results/metrics.json](results/metrics.json) prüfen.

Die Aufgabenstellung dient als Problem- und Anforderungskontext. Für die Ausführung ist das finale Analyse-Notebook maßgeblich. Die Notebooks wurden für diese Veröffentlichung nicht erneut ausgeführt.

## Grenzen und nächste Schritte

- Die unbekannte Datensatzlizenz verhindert eine verantwortbare Rohdatenweitergabe.
- Die Quelle stammt aus dem Jahr 2016; Preise und Modellangebot repräsentieren keinen aktuellen Fahrzeugmarkt.
- Gespeicherte Ausgaben des finalen Colab-Artefakts enthalten einen `KeyboardInterrupt`, zwei Warnungen und keine Ausführungszähler. Eine vollständig reproduzierte, warnungsfreie Ausführung konnte deshalb nicht bestätigt werden.
- Das Analyse-Notebook enthält weiterhin drei Zellen mit zeilenbezogenen Tabellenausgaben und drei Colab-Laufzeitpfade unter `/tmp`; seine fachlichen Outputs wurden nicht verändert.
- In beiden Notebook-Kopien wurden ausschließlich der private Google-Drive-Freigabelink sowie technische Google-/Colab-Nutzer- und Datei-IDs verallgemeinert. Codezellen und gespeicherte Output-Payloads blieben identisch zu den jeweiligen Quellen.
- In der Präsentation wurden nur versteckte Dokumentmetadaten neutralisiert. Seiteninhalt, Diagramme und sichtbare Team-Attribution sind gegenüber der Quelle unverändert.
- Es wurden keine bekannten Secrets sowie keine absoluten Pfade zum privaten Windows-Arbeitsplatz oder Fortbildungsarchiv gefunden.
- Sinnvolle nächste Schritte sind eine fachlich begründete Duplikatstrategie, robustere Imputation, inflationsbereinigte Preise und ein separat validiertes Regressionsmodell.

## Veröffentlichungshinweis

Für die Veröffentlichung wurden Aufgabenstellung, finales Analyse-Notebook und Präsentation als zusammenhängendes Projekt aufgenommen. Die Sanitisierung ist eng begrenzt: Private Google-Drive-Freigaben, Google-/Colab-Identitäts- und Datei-IDs sowie versteckte Canva-Accountmetadaten wurden neutralisiert. Bewertung, separate Kurslink-Dateien, Rohdaten und zeilenweise CSV-Exporte wurden nicht übernommen. Der Repository-Vertrag prüft die unveränderten Code- und Output-Hashes sowie die mit dem festgelegten Renderer erzeugten Bild- und Texthashes aller neun Präsentationsseiten.
