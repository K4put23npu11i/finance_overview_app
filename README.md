# Finance Overview App

Eine lokale Streamlit-App, um private Kontostände manuell zu erfassen, den letzten
Stand je Konto einzusehen und frühere Erfassungen nachzuverfolgen. Die Anwendung
importiert keine Bankdaten und erstellt keine Buchungen.

## Voraussetzungen und Installation

- Pixi ≥ 0.81
- Python 3.13 (wird durch Pixi bereitgestellt)

```powershell
git clone https://github.com/K4put23npu11i/finance_overview_app.git
cd finance_overview_app
pixi install
pixi run run
```

Anschließend ist die App unter <http://localhost:8501> erreichbar. Das
Produktiv-Environment lässt sich mit `pixi install -e prod` und
`pixi run -e prod run` verwenden.

## Funktionen

- Übersicht der aktuellen Kontostände, Gesamtsumme und Erfassungsfrische
- Manuelle Erfassung von Kontoständen in Euro; gespeichert werden ganze Cent
- Verlauf pro Konto, einschließlich inzwischen deaktivierter Konten
- Teilsummen nach Kontoinhaber und Konto

Personen, Kontotypen und Konten werden in `src/config/config.py` gepflegt.
Konto-IDs sind dauerhaft den historischen Einträgen zugeordnet und sollten nach
dem ersten Start nicht geändert werden. Deaktivierte Konten mit einem Saldo von
0 € werden in der Übersicht und Erfassung ausgeblendet.

## Datenhaltung

Die SQLite-Datenbank wird standardmäßig unter `data/finanzen.db` im
Projektverzeichnis angelegt. Der Ordner `data` wird bei Bedarf erstellt.
Ein abweichender Speicherort kann über `FINANZ_DB_PATH` festgelegt werden, zum
Beispiel:

```powershell
$env:FINANZ_DB_PATH = "C:\Users\me\Documents\finanzen.db"
pixi run run
```

Die Datenbank enthält Kontostand-Aufnahmen und wird nicht automatisch mit
Konfigurationsänderungen gelöscht. Vor Änderungen an Konto-IDs sollte sie
gesichert werden.

## Entwicklung und Qualitätssicherung

```powershell
pixi run test
pixi run lint
pixi run format-check
pixi run typecheck
pixi run check
```

`pixi run format` formatiert den Code. Einzelne Tests lassen sich zum Beispiel
mit `pixi run pytest tests/test_services.py` ausführen. Die verfügbaren Tasks
und Abhängigkeiten sind in `pyproject.toml` definiert.

## Projektstruktur

```text
data/                       # lokale SQLite-Datenbank (nicht versioniert)
src/
├── app.py                  # Streamlit-Einstiegspunkt und Navigation
├── app/pages/              # App-Seiten
├── config/config.py        # Personen- und Kontokonfiguration
└── services/               # Kontenlogik, Betragsformatierung, SQLite
tests/                      # automatisierte Tests
pyproject.toml              # Pixi-Umgebungen und Tool-Konfiguration
pixi.lock                   # aufgelöste Abhängigkeiten
```
