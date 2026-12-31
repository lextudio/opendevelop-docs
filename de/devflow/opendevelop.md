# OpenDevelop automatisieren

OpenDevelop enthält einen DevFlow-Agent. Ein Skript kann die IDE starten, ein Projekt öffnen, es erstellen und das Ergebnis lesen. Die Dokumentation von OpenDevelop nutzt das, um ihre Screenshots aufzunehmen und zu prüfen, ob jeder Menübefehl und jede Tastenkombination, die das Handbuch nennt, existiert. Die Skripte liegen im Ordner `tests` des [Dokumentationsrepositorys](https://github.com/lextudio/opendevelop-docs).

## Die IDE für ein Skript starten {#start-the-ide-for-a-script}

Starten Sie das Programm mit diesen Einstellungen:

| Einstellung | Warum |
|---|---|
| Umgebungsvariable `DEVFLOW_AGENT_PORT=<port>` | Der Port des Agents. Standard ist 9299. |
| Umgebungsvariable `OD_TEST_MODE=1` | Überspringt den Startbildschirm und die Fragen beim ersten Start. |
| Argument `-configdir:<folder>` | Ein neuer Ordner für die Einstellungen, sodass Ihre eigenen Einstellungen weder gelesen noch geändert werden. |
| Argument `-addindir:<folder>` | Lädt ein weiteres Add-In aus einem Ordner. Optional. |

Wählen Sie einen freien Port, warten Sie, bis der Agent auf `GET /api/v1/agent/status` antwortet, und warten Sie noch einige Sekunden: Eine Anfrage während des Startens kann die IDE blockieren.

## Aktionen der IDE {#actions-of-the-ide}

Die IDE bietet mehr als 500 benutzerdefinierte Aktionen. `GET /api/v1/invoke/actions` listet sie auf. Ihre Namen beginnen mit `od.`. Einige von denen, die diese Seiten verwendet haben:

| Aktion | Was sie tut |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Das Fenster „Neues Projekt“ öffnen sowie ausfüllen und absenden. |
| `od.open-solution`, `od.open-file` | Eine Projektmappe und eine Datei öffnen. |
| `od.build-solution` | Erstellen und die Fehler zurückgeben. |
| `od.run-project`, `od.run-output` | Das Startprojekt ausführen und seine Konsolenausgabe lesen. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Debuggen. |
| `od.menu.describe-path` | Die Menüeinträge unter einem AddIn-Tree-Pfad auflisten, etwa `/SharpDevelop/Workbench/MainMenu/Build`. |
| `od.unit-test.tree`, `od.unit-test.run` | Der Bereich „Unit-Tests“. |
| `od.forms-designer.*`, `od.wpf-designer.*` | Die visuellen Designer bedienen. |

Eine Aktion wird mit `POST /api/v1/invoke/actions/<name>` und dem Body `{"args":[...]}` aufgerufen. Prüfen Sie in der Antwort `success` und `returnValue`; Schweigen bedeutet keinen Erfolg.

Der Fenster- und Steuerelementbaum der IDE befindet sich unter `GET /api/v1/ui/tree`. Seine Abmessungen sind relativ zum Inhalt des Fensters. Menüs und andere Popups sind eigene Knoten vom Typ `PopupRoot`. `GET /api/v1/ui/screenshot?id=<id>` nimmt ein Bild eines Fensters anhand seiner ID auf. Unter macOS zeigt es nur die Fenster des Programms selbst, und bei gesperrtem Bildschirm entstehen leere Bilder.

## Der Lease in der IDE {#the-lease-in-the-ide}

Die IDE verlangt den Lease wie jeder andere Agent: Eine verändernde Anfrage ohne einen Lease, den Sie halten, erhält die Antwort „Another DevFlow session is driving this app“, selbst wenn niemand sonst einen hält. Siehe [Die HTTP-API](http-api.md#lease). Die IDE schaltet die Prüfung nur ab, wenn sie mit `OD_TEST_MODE=1` startet, was die Dokumentationsskripte tun, daher beanspruchen sie nie einen Lease. Ohne diese Variable beanspruchen Sie zuerst den Lease.
