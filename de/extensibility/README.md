# Erweiterbarkeit

Dokumentation und Beispiele für `OpenDevelop.Extensibility`, die API zum Schreiben von Add-Ins für [OpenDevelop](https://github.com/lextudio/OpenDevelop).

Die API ist durchgehend asynchron, und standardmäßig läuft eine Erweiterung in einem eigenen Prozess, sodass sie die IDE nicht zum Absturz bringen oder einfrieren kann. Ihr Entwurf folgt dem Modell VisualStudio.Extensibility von Microsoft, sie ist aber eine eigene API: [Von Visual Studio kommend](from-visual-studio.md) erklärt die Unterschiede.

Die API ist ab OpenDevelop 6.0.0 verfügbar. Diese Version erklärt außerdem die von SharpDevelop geerbte AddIn-Tree-API (`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` und andere) für veraltet. Wenn Sie ein solches Add-In haben, lesen Sie [Umstieg von der AddIn-Tree-API](from-addin-tree.md).

## Anleitungen {#guides}

### Tutorial {#tutorial}

- [Erste Schritte](getting-started.md): Ihre erste Erweiterung anlegen, ausführen und debuggen.

### Anleitungen für einzelne Aufgaben {#how-to-guides}

- [Befehle](commands.md): Menüs, Symbolleisten, Tastenkombinationen und Kontext.
- [Die Projektmappe und ihre Projekte](projects.md): die Projektmappe lesen und ändern, erstellen und ausführen.
- [Editor und Dokumente](editor.md): Text lesen und ändern.
- [Toolfenster und Dialoge](tool-windows.md): eine eigene Benutzeroberfläche anzeigen.
- [Einstellungen](settings.md): Optionen, die OpenDevelop für Sie speichert und anzeigt.
- [Packen und veröffentlichen](publishing.md): ein `.odaddin`-Paket herausgeben.
- [Umstieg von der AddIn-Tree-API](from-addin-tree.md): ein bestehendes Add-In für SharpDevelop oder OpenDevelop portieren.
- [Von Visual Studio kommend](from-visual-studio.md): Namen und Unterschiede.

### Erklärungen {#explanation}

- [So funktionieren Erweiterungen](concepts.md): Beiträge, Prozesse, Momentaufnahmen und Einschränkungen.

### Referenz {#reference}

Die [API-Referenz](../../extensibility/reference/README.md) listet jeden öffentlichen Typ auf. Sie deckt auch Bereiche ab, für die es noch keine Anleitung gibt, etwa Sprachserver, Debugger-Schnellansichten, Editorränder, CodeLens, benutzerdefinierte Editoren und Projektabfragen.

## Beispiele {#samples}

| Beispiel | Zeigt |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | Einen Befehl im Menü Extras, eine Eingabeaufforderung und eine Einstellung |
| [InsertGuid](../../extensibility/samples/InsertGuid) | Das Bearbeiten des aktiven Dokuments, eine Tastenkombination und eine Aktivierungseinschränkung |
| [WordCount](../../extensibility/samples/WordCount) | Ein Toolfenster mit Datenkontext und Schaltfläche |

Erstellen Sie sie gegen ein installiertes OpenDevelop mit dem .NET 11 SDK:

```bash
dotnet build extensibility/samples/Samples.slnx
```

Wenn sich OpenDevelop nicht am Standardspeicherort befindet, setzen Sie zuerst `OPENDEVELOP_APP_PATH` auf seine ausführbare Datei.
