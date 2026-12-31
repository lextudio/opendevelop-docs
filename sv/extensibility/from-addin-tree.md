# Flytta från AddIn-trädets API

Till och med version 5.9.8 använde OpenDevelops tillägg det API som ärvts från SharpDevelop: en handskriven `.addin`-fil som placerar klasser som `AbstractMenuCommand` i tilläggsträdet. OpenDevelop 6.0.0 ersätter det med `OpenDevelop.Extensibility` och markerar det som föråldrat.

Föråldrat betyder att dessa klasser fortfarande finns i 6.0.0, och att kompilatorn rapporterar varningen `OD0001` där du använder dem. Påbörja inte ett nytt tillägg med dem, och planera att flytta befintliga.

Vissa andra gamla typer är borta. 6.0.0 tog bort 49 publika typer i sammansättningen `ICSharpCode.SharpDevelop` som varken OpenDevelop eller dess egna tillägg använde, till exempel en oanvänd NuGet-motor och delar av den gamla klassmodellen. Ett tillägg som använder någon av dem kompileras inte längre mot 6.0.0. De har ingen direkt ersättning; leta efter uppgiften i tabellen nedan.

## Vad som ersätter vad {#what-replaces-what}

| AddIn-trädets API | OpenDevelop.Extensibility |
|---|---|
| En handskriven `.addin`-fil | Klasser med `[Contribution]`; bygget skapar filen |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` och `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) med `ClientContextKey` |
| `IDoozer` | Ingen direkt motsvarighet. `HostContribution` täcker vissa utökningspunkter i utvecklingsmiljön, endast i processen. |
| Ett kommando som startar med utvecklingsmiljön | `RunAtStartup` i `CommandConfiguration` |
| En panel | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| En inställningssida | [Inställningar](settings.md), eller `OptionsPage` för en egen sida |

De statiska tjänstklasserna är också föråldrade. `Extensibility` fungerar i båda värdmodellerna. Kod som körs i utvecklingsmiljöns process och inte har `Extensibility` till hands kan använda tjänstobjekten i `SD`, som inte är föråldrade.

| Statisk klass | I en tilläggsdel | I processen, utan `Extensibility` |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | En `Setting`, som läses via `Extensibility.Settings()` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` och de andra byggkommandona | `Workspaces().BuildAsync`, `RebuildAsync` eller `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` eller `RunAsync` | `SD.Debugger` |

## Flytta i två steg {#move-in-two-steps}

Du behöver inte skriva om allt på en gång.

1. **Ändra bidragen först.** Ersätt `.addin`-filen och kommandoklasserna, och ange `RequiresInProcessHosting = true` i din `ExtensionConfiguration`. Tillägget körs då fortfarande i utvecklingsmiljöns process, där din befintliga kod kan använda utvecklingsmiljöns tjänster.
2. **Lämna sedan utvecklingsmiljöns process.** Ersätt anropen till utvecklingsmiljöns tjänster med `Extensibility` och ta bort `RequiresInProcessHosting`. Hoppa över det här steget om du behöver något som bara fungerar i processen.

## Att se upp med {#what-to-watch-for}

- **Trådar:** `ExecuteCommandAsync` körs på en bakgrundstråd. Gamla kommandon kördes på UI-tråden. Kommandon i processen som arbetar med utvecklingsmiljöns egna objekt kan ärva från `MainThreadCommand`.
- **Användarnas kortkommandon:** ett kortkommando som en användare har ändrat hör till kommandots fullständiga klassnamn. Behåll namnet för att behålla kortkommandot.
- **Objekt-id:** om andra tillägg placerar sina objekt bredvid dina behåller du det gamla id:t med `ItemId`.
- **Identitet:** behåll identiteten från det gamla manifestet som första argument till `ExtensionMetadata`, så att användarna får en uppdatering och inte ett andra tillägg.
- **Äldre versioner av utvecklingsmiljön:** det porterade tillägget körs inte på 5.9.8 eller tidigare. Låt din sista gamla version finnas kvar för de användarna.
