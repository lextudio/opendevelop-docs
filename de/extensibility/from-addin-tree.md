# Umstieg von der AddIn-Tree-API

Bis Version 5.9.8 verwendeten Add-Ins für OpenDevelop die von SharpDevelop geerbte API: eine von Hand geschriebene `.addin`-Datei, die Klassen wie `AbstractMenuCommand` in den AddIn-Tree einhängt. OpenDevelop 6.0.0 ersetzt sie durch `OpenDevelop.Extensibility` und erklärt sie für veraltet.

Veraltet bedeutet, dass diese Klassen in 6.0.0 noch vorhanden sind und der Compiler dort, wo Sie sie verwenden, die Warnung `OD0001` meldet. Beginnen Sie kein neues Add-In damit, und planen Sie den Umstieg bestehender ein.

Einige andere alte Typen sind verschwunden. 6.0.0 hat 49 öffentliche Typen der Assembly `ICSharpCode.SharpDevelop` entfernt, die weder OpenDevelop noch seine eigenen Add-Ins verwendet haben, etwa eine unbenutzte NuGet-Engine und Teile des alten Klassenmodells. Ein Add-In, das einen davon verwendet, lässt sich nicht mehr gegen 6.0.0 kompilieren. Sie haben keinen direkten Ersatz; suchen Sie die Aufgabe in der Tabelle unten.

## Was ersetzt was {#what-replaces-what}

| AddIn-Tree-API | OpenDevelop.Extensibility |
|---|---|
| Eine von Hand geschriebene `.addin`-Datei | `[Contribution]`-Klassen; der Build erzeugt die Datei |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` und `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) mit `ClientContextKey` |
| `IDoozer` | Kein direktes Gegenstück. `HostContribution` deckt einige Erweiterungspunkte der IDE ab, nur prozessintern. |
| Ein Befehl, der mit der IDE startet | `RunAtStartup` in der `CommandConfiguration` |
| Ein Bereich (Pad) | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| Eine Optionsseite | [Einstellungen](settings.md), oder `OptionsPage` für eine eigene Seite |

Die statischen Dienstklassen sind ebenfalls veraltet. `Extensibility` funktioniert in beiden Hostingmodellen. Code, der im IDE-Prozess läuft und kein `Extensibility` zur Hand hat, kann die Dienstobjekte von `SD` verwenden, die nicht veraltet sind.

| Statische Klasse | In einem Erweiterungsteil | Prozessintern, ohne `Extensibility` |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | Ein `Setting`, gelesen über `Extensibility.Settings()` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` und die anderen Build-Befehle | `Workspaces().BuildAsync`, `RebuildAsync` oder `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` oder `RunAsync` | `SD.Debugger` |

## In zwei Schritten umsteigen {#move-in-two-steps}

Sie müssen nicht alles auf einmal neu schreiben.

1. **Stellen Sie zuerst die Beiträge um.** Ersetzen Sie die `.addin`-Datei und die Befehlsklassen und setzen Sie `RequiresInProcessHosting = true` in Ihrer `ExtensionConfiguration`. Die Erweiterung läuft dann weiterhin im IDE-Prozess, wo Ihr vorhandener Code die Dienste der IDE verwenden kann.
2. **Verlassen Sie dann den IDE-Prozess.** Ersetzen Sie die Aufrufe von IDE-Diensten durch `Extensibility` und entfernen Sie `RequiresInProcessHosting`. Überspringen Sie diesen Schritt, wenn Sie etwas brauchen, das nur prozessintern funktioniert.

## Worauf Sie achten sollten {#what-to-watch-for}

- **Threads:** `ExecuteCommandAsync` läuft in einem Hintergrundthread. Alte Befehle liefen im UI-Thread. Prozessinterne Befehle, die mit den eigenen Objekten der IDE arbeiten, können von `MainThreadCommand` ableiten.
- **Tastenkombinationen der Benutzer:** Eine Tastenkombination, die ein Benutzer geändert hat, gehört zum vollständigen Klassennamen des Befehls. Behalten Sie diesen Namen bei, um die Tastenkombination zu erhalten.
- **Eintrags-IDs:** Wenn andere Add-Ins ihre Einträge neben Ihren platzieren, behalten Sie die alte ID mit `ItemId` bei.
- **Identität:** Behalten Sie die Identität des alten Manifests als erstes Argument von `ExtensionMetadata` bei, damit die Benutzer ein Update erhalten und kein zweites Add-In.
- **Ältere Versionen der IDE:** Das portierte Add-In läuft nicht unter 5.9.8 oder früher. Halten Sie Ihr letztes altes Release für diese Benutzer verfügbar.
