# Warum OpenDevelop fragt, ob Sie einem Ordner vertrauen

Wenn Sie eine Projektmappe aus einem Ordner öffnen, der für OpenDevelop neu ist, fragt es, ob Sie diesem Ordner vertrauen. Diese Seite erklärt, warum. Wie Sie antworten, steht in [Ihr erstes Projekt](first-project.md#open-a-project-you-already-have).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ein vorhandenes Projekt öffnen](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Das Öffnen eines Projekts kann seinen Code ausführen {#opening-a-project-can-run-its-code}

Eine Projektmappe ist mehr als Text. Mehreres, was eine IDE damit tut, führt Code aus, der mit der Projektmappe kam:

| Arbeit | Führt Code aus dem Ordner aus, weil |
|---|---|
| Wiederherstellen und Erstellen | MSBuild die Targets und Tasks ausführt, die die Projektdateien nennen |
| Codeanalyse | Roslyn-Analyzer und Quellgeneratoren in die IDE geladen werden |
| Ausführen, Debuggen und Testen | Das Programm und seine Tests gestartet werden |
| Designer | Die Entwurfsansicht die Assemblys des Projekts lädt und die Konstruktoren seiner Steuerelemente ausführt |
| Sprachdienste | Vervollständigung und Fehler die Verweise brauchen, was die Sprachhosts startet |
| Terminal | Eine Shell in dem Ordner startet |

Ein Ordner aus unbekannter Quelle kann daher auf Ihrem Computer alles tun, sobald eines davon startet.

## Eingeschränkter Modus {#restricted-mode}

Wenn Sie dem Ordner nicht vertrauen, öffnet OpenDevelop die Projektmappe im eingeschränkten Modus. Keine der obigen Arbeiten läuft: Sie können die Dateien lesen und bearbeiten, nur mit den Farben der Grammatik, und nichts wird erstellt oder gestartet. Das Terminal sagt das in der Statusleiste. **Pakete wiederherstellen** und **Ohne Debugger ausführen** prüfen das Vertrauen ebenfalls.

Eine Vertrauensentscheidung umfasst den Ordner und alles darunter. OpenDevelop lässt Sie nicht einem ganzen Laufwerk oder Ihrem Benutzerordner vertrauen, weil das viel zu viel umfassen würde.
