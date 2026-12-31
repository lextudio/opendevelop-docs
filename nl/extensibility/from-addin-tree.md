# Overstappen van de AddIn-tree-API

Tot en met versie 5.9.8 gebruikten invoegtoepassingen van OpenDevelop de API die van SharpDevelop was geërfd: een met de hand geschreven `.addin`-bestand dat klassen zoals `AbstractMenuCommand` in de AddIn-structuur plaatst. OpenDevelop 6.0.0 vervangt deze door `OpenDevelop.Extensibility` en markeert de oude API als verouderd.

Verouderd betekent dat deze klassen in 6.0.0 nog bestaan en dat de compiler waarschuwing `OD0001` meldt waar u ze gebruikt. Begin er geen nieuwe invoegtoepassing mee en plan de overstap van bestaande invoegtoepassingen.

Sommige andere oude typen zijn verdwenen. 6.0.0 heeft 49 openbare typen van de assembly `ICSharpCode.SharpDevelop` verwijderd die noch OpenDevelop noch de eigen invoegtoepassingen gebruikten, zoals een ongebruikte NuGet-engine en delen van het oude klassenmodel. Een invoegtoepassing die er een van gebruikt, compileert niet meer tegen 6.0.0. Er is geen directe vervanging; zoek de taak op in de tabel hieronder.

## Wat vervangt wat {#what-replaces-what}

| AddIn-tree-API | OpenDevelop.Extensibility |
|---|---|
| Een met de hand geschreven `.addin`-bestand | `[Contribution]`-klassen; de build maakt het bestand |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` en `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) met `ClientContextKey` |
| `IDoozer` | Geen directe tegenhanger. `HostContribution` dekt enkele uitbreidingspunten van de IDE, alleen binnen het proces. |
| Een opdracht die met de IDE start | `RunAtStartup` in de `CommandConfiguration` |
| Een venster (pad) | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| Een optiepaneel | [Instellingen](settings.md), of `OptionsPage` voor een eigen pagina |

De statische serviceklassen zijn ook verouderd. `Extensibility` werkt in beide hostingmodellen. Code die in het IDE-proces draait en geen `Extensibility` bij de hand heeft, kan de serviceobjecten van `SD` gebruiken, die niet verouderd zijn.

| Statische klasse | In een extensiedeel | Binnen het proces, zonder `Extensibility` |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | Een `Setting`, gelezen via `Extensibility.Settings()` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` en de andere bouwopdrachten | `Workspaces().BuildAsync`, `RebuildAsync` of `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` of `RunAsync` | `SD.Debugger` |

## In twee stappen overstappen {#move-in-two-steps}

U hoeft niet alles in één keer te herschrijven.

1. **Wijzig eerst de bijdragen.** Vervang het `.addin`-bestand en de opdrachtklassen, en stel `RequiresInProcessHosting = true` in uw `ExtensionConfiguration` in. De extensie draait dan nog in het IDE-proces, waar uw bestaande code de services van de IDE kan gebruiken.
2. **Verlaat daarna het IDE-proces.** Vervang de aanroepen van IDE-services door `Extensibility` en verwijder `RequiresInProcessHosting`. Sla deze stap over als u iets nodig hebt dat alleen binnen het proces werkt.

## Waar u op moet letten {#what-to-watch-for}

- **Threads:** `ExecuteCommandAsync` wordt uitgevoerd op een achtergrondthread. Oude opdrachten werden op de UI-thread uitgevoerd. Opdrachten binnen het proces die met de eigen objecten van de IDE werken, kunnen van `MainThreadCommand` worden afgeleid.
- **Sneltoetsen van gebruikers:** een sneltoets die een gebruiker heeft gewijzigd, hoort bij de volledige klassenaam van de opdracht. Behoud die naam om de sneltoets te behouden.
- **Item-id’s:** als andere invoegtoepassingen hun items naast de uwe plaatsen, behoud dan de oude id met `ItemId`.
- **Identiteit:** houd de identiteit van het oude manifest als het eerste argument van `ExtensionMetadata`, zodat gebruikers een update krijgen en geen tweede invoegtoepassing.
- **Oudere versies van de IDE:** de overgezette invoegtoepassing werkt niet op 5.9.8 of ouder. Laat uw laatste oude release beschikbaar voor die gebruikers.
