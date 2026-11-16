# Tool-Name

> Kurze Beschreibung in 1–2 Sätzen: Was macht das Tool, für wen ist es gedacht?

<!-- Optional: Badges (Pipeline-Status, Coverage) -->

## Inhalt

- [Überblick](#überblick)
- [Voraussetzungen](#voraussetzungen)
- [Installation](#installation)
- [Environments](#environments)
- [Nutzung](#nutzung)
- [Entwicklung](#entwicklung)
- [Projektstruktur](#projektstruktur)
- [Konfiguration](#konfiguration)
- [Troubleshooting](#troubleshooting)
- [Kontakt](#kontakt)

---

## Überblick

- **Zweck:** …
- **Hauptfunktionen:** …
- **Technologie:** Python 3.13, Streamlit, verwaltet mit [Pixi](https://pixi.sh)

## Voraussetzungen

- **Pixi** ≥ 0.81 ([Installationsanleitung](https://pixi.sh/latest/#installation))
- Unterstützte Plattformen: `win-64`, `linux-64`

Pixi-Version prüfen:

```bash
pixi --version
```

## Installation

```bash
git clone https://github.com/K4put23npu11i/finance_overview_app.git
cd finance_overview_app
pixi install            # installiert das default-(dev-)Environment
```

Pixi installiert alle Abhängigkeiten exakt so, wie sie in der `pixi.lock` festgelegt sind.
Eine separate Python-Installation oder ein venv ist **nicht** nötig.

## Environments

| Environment | Zweck | Enthält | `APP_ENV` |
|---|---|---|---|
| `default` | Entwicklung | Runtime + pytest, ruff, mypy | `dev` |
| `prod` | Produktivbetrieb | nur Runtime-Abhängigkeiten | `prod` |

Beide Environments nutzen dieselbe Solve-Group. Die gemeinsamen Pakete haben also
**identische Versionen**: Getestet wird, was auch produktiv läuft.

## Nutzung

### Entwicklung (lokal)

```bash
pixi run run
```

### Produktiv

```bash
pixi install -e prod
pixi run -e prod run
```

Die App ist anschließend unter http://localhost:8501 erreichbar.

### Shell im Environment öffnen

```bash
pixi shell              # dev
pixi shell -e prod      # prod
```

## Entwicklung

### Verfügbare Tasks

| Task | Befehl | Beschreibung |
|---|---|---|
| `run` | `pixi run run` | Startet die Streamlit-App |
| `test` | `pixi run test` | Tests mit Coverage |
| `lint` | `pixi run lint` | Ruff-Linting |
| `format` | `pixi run format` | Code formatieren |
| `format-check` | `pixi run format-check` | Formatierung prüfen (ohne Änderung) |
| `typecheck` | `pixi run typecheck` | Statische Typprüfung mit mypy |
| `check` | `pixi run check` | Alle Prüfungen ohne Änderungen (CI) |
| `quality` | `pixi run quality` | Formatieren + alle Prüfungen (lokal) |

Alle Tasks anzeigen: `pixi task list`

### Vor jedem Commit

```bash
pixi run quality
```

### Tests

```bash
pixi run test                         # alle Tests mit Coverage
pixi run pytest tests/test_xyz.py     # einzelne Datei
pixi run pytest --no-cov              # ohne Coverage (z. B. zum Debuggen in VS Code)
```

Den HTML-Coverage-Report findest du unter `htmlcov/index.html`.

### Abhängigkeiten verwalten

```bash
pixi add <paket>                      # Runtime-Abhängigkeit (dev + prod)
pixi add --feature dev <paket>        # nur Entwicklung
pixi update                           # Lockfile aktualisieren
```

> ⚠️ Abhängigkeiten **nicht** unter `[project].dependencies` eintragen, sonst
> behandelt Pixi sie als PyPI-Pakete. Die `pixi.lock` wird immer mit committet.

### VS Code

Als Interpreter `.pixi/envs/default/bin/python` (Linux) bzw.
`.pixi\envs\default\python.exe` (Windows) auswählen.

## Projektstruktur

```text
tool-name/
├── src/
│   └── tool_name/
│       ├── __init__.py
│       └── app.py          # Streamlit-Einstiegspunkt
├── tests/
│   └── test_*.py
├── docs/
├── pyproject.toml          # Projekt-, Pixi- und Tool-Konfiguration
├── pixi.lock               # Lockfile (committen!)
└── README.md
```

## Konfiguration

| Variable | Werte | Beschreibung |
|---|---|---|
| `APP_ENV` | `dev` / `prod` | Wird von Pixi je nach Environment gesetzt |

Weitere Konfigurationsoptionen: …

## Troubleshooting

- **Channel nicht erreichbar:** VPN/Netzwerkzugang prüfen.
- **Lockfile veraltet:** `pixi install` aktualisiert sie. In der CI `pixi install --locked` verwenden.
- **Environment kaputt:** `.pixi/`-Ordner löschen, danach `pixi install`.

## Kontakt

- **Maintainer:** K4put23npu11i (K4put23npu11i@gmail.com)
