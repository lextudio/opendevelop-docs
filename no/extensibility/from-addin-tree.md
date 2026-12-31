# Flytte fra AddIn-tre-API-et

Til og med versjon 5.9.8 brukte OpenDevelop-tillegg API-et arvet fra SharpDevelop: en håndskrevet `.addin`-fil som plasserer klasser som `AbstractMenuCommand` i AddIn-treet. OpenDevelop 6.0.0 erstatter det med `OpenDevelop.Extensibility` og avvikler det.

Avviklet betyr at disse klassene fortsatt finnes i 6.0.0, og at kompilatoren rapporterer advarselen `OD0001` der du bruker dem. Ikke start et nytt tillegg med dem, og planlegg å flytte eksisterende.

Noen andre gamle typer er borte. 6.0.0 fjernet 49 offentlige typer i `ICSharpCode.SharpDevelop`-assemblyen som verken OpenDevelop eller dets egne tillegg brukte, for eksempel en ubrukt NuGet-motor og deler av den gamle klassemodellen. Et tillegg som bruker en av dem, kompilerer ikke lenger mot 6.0.0. De har ingen direkte erstatning; se etter oppgaven i tabellen nedenfor.

## Hva som erstatter hva {#what-replaces-what}

| AddIn-tre-API-et | OpenDevelop.Extensibility |
|---|---|
| En håndskrevet `.addin`-fil | `[Contribution]`-klasser; byggingen oppretter filen |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` og `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) med `ClientContextKey` |
| `IDoozer` | Ingen direkte motpart. `HostContribution` dekker noen utvidelsespunkter i IDE-en, bare i prosessen. |
| En kommando som starter sammen med IDE-en | `RunAtStartup` i `CommandConfiguration` |
| Et panel | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| Et alternativpanel | [Innstillinger](settings.md), eller `OptionsPage` for en egen side |

De statiske tjenesteklassene er også avviklet. `Extensibility` virker i begge vertsmodellene. Kode som kjører i IDE-prosessen og ikke har noen `Extensibility` for hånden, kan bruke tjenesteobjektene i `SD`, som ikke er avviklet.

| Statisk klasse | I en utvidelsesdel | I prosessen, uten `Extensibility` |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | En `Setting`, lest gjennom `Extensibility.Settings()` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` og de andre byggekommandoene | `Workspaces().BuildAsync`, `RebuildAsync` eller `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` eller `RunAsync` | `SD.Debugger` |

## Flytt i to trinn {#move-in-two-steps}

Du trenger ikke skrive om alt på en gang.

1. **Endre bidragene først.** Erstatt `.addin`-filen og kommandoklassene, og sett `RequiresInProcessHosting = true` i `ExtensionConfiguration`. Utvidelsen kjører da fortsatt i IDE-prosessen, der den eksisterende koden din kan bruke tjenestene i IDE-en.
2. **Forlat deretter IDE-prosessen.** Erstatt kallene til IDE-tjenestene med `Extensibility`, og fjern `RequiresInProcessHosting`. Hopp over dette trinnet hvis du trenger noe som bare virker i prosessen.

## Vær oppmerksom på {#what-to-watch-for}

- **Tråder:** `ExecuteCommandAsync` kjører på en bakgrunnstråd. Gamle kommandoer kjørte på UI-tråden. Kommandoer i prosessen som arbeider med IDE-ens egne objekter, kan arve fra `MainThreadCommand`.
- **Brukerens hurtigtaster:** En hurtigtast som en bruker har endret, hører til det fullstendige klassenavnet til kommandoen. Behold navnet for å beholde hurtigtasten.
- **Element-id-er:** Hvis andre tillegg plasserer elementene sine ved siden av dine, beholder du den gamle id-en med `ItemId`.
- **Identitet:** Behold identiteten fra det gamle manifestet som det første argumentet til `ExtensionMetadata`, slik at brukerne får en oppdatering og ikke et tillegg nummer to.
- **Eldre versjoner av IDE-en:** Det flyttede tillegget kjører ikke på 5.9.8 eller eldre. La den siste gamle utgivelsen din være tilgjengelig for disse brukerne.
