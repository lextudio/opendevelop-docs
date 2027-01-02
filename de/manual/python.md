# Python

Das Python-Add-In ergänzt Vervollständigung, Prüfungen, Ausführen, Debuggen und Tests für Python-Dateien und -Projekte.

> **Neu und Vorschau.** Das Add-In ist Teil des Releases `v6.0.2` von [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) und funktioniert mit OpenDevelop 6.0.0 und neuer. Installieren Sie es über den **AddIn Manager**, wie in [Zusätzliche Add-Ins](extra-addins.md) beschrieben.

## Voraussetzungen {#what-you-need}

Das Add-In enthält weder Python noch dessen Tools. Installieren Sie sie selbst:

- **Python.**
- **ty** für Vervollständigung, Typprüfungen und Navigation: `uv tool install ty`. Ohne ty wird eine Python-Datei nur eingefärbt, und die **Fehlerliste** meldet, dass ty benötigt wird.
- **Ruff** für Lint-Korrekturen und Formatierung. Ohne Ruff arbeitet ty allein, und nichts weist darauf hin, dass Ruff fehlt.
- **debugpy** zum Debuggen, installiert in dem Python, das Ihr Programm ausführt: `python -m pip install debugpy`.
- **pytest** für Tests.

OpenDevelop verwendet die virtuelle Umgebung (`.venv` oder `venv`) neben Ihrer Datei oder darüber, andernfalls `python3` aus dem `PATH`. Eine andere wählen Sie unter **Extras > Optionen > Python**.

## Eine Datei ausführen und debuggen {#run-and-debug-a-file}

Öffnen Sie eine `.py`-Datei und wählen Sie **Debuggen > Run Python File**, um sie im Terminal auszuführen, oder **Debuggen > Debug Python File**, um sie mit Haltepunkten, Einzelschritten, **Aufrufliste**, **Lokale Variablen** und **Überwachen** zu debuggen. Beides steht auch im Kontextmenü des Editors.

**Debuggen > Attach to debugpy...** verbindet sich mit einem Programm, das Sie mit `python -m debugpy --listen 5678 app.py` gestartet haben.

Die Seite **Extras > Optionen > Python** enthält den Interpreter, die Argumente Ihres Programms, **Just My Code**, das Ziel der Ausgabe und die Einstellung, ob die Pakete eines Projekts beim Öffnen installiert werden.

## Projekte {#projects}

Das Fenster „Neues Projekt“ hat die Vorlage **Python Application**. Sie legt ein `.pyproj`-Projekt mit einer `main.py` an. **F5** debuggt es, **Ctrl+F5** führt es aus. Im Menü **Projekt** legt **Create Python Environment** eine virtuelle Umgebung an, und **Select Python Interpreter** wählt den Interpreter des Projekts.

## Tests {#tests}

Der Bereich **Unit-Tests** listet die pytest-Tests von Python-Projekten und von Ordnern auf, die eine pytest- oder Python-Projektdatei haben. Siehe [Unit-Tests](unit-testing.md).

## Was ausprobiert wurde {#what-was-tried}

Die Entwickler haben das Add-In mit dem AddIn Manager in OpenDevelop 6.0.2 unter Ubuntu (ARM64) installiert. Eine `.py`-Datei wurde farbig geöffnet, und ohne ty hat die **Fehlerliste** danach verlangt. Vervollständigung, Debuggen, Tests und die `.pyproj`-Vorlage wurden mit diesem Release nicht ausprobiert. Ich habe dieses Add-In nicht ausprobiert.
