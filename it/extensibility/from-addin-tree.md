# Migrare dall'API dell'albero dei componenti aggiuntivi

Fino alla versione 5.9.8, i componenti aggiuntivi di OpenDevelop usavano l'API ereditata da SharpDevelop: un file `.addin` scritto a mano che colloca classi come `AbstractMenuCommand` nell'albero dei componenti aggiuntivi. OpenDevelop 6.0.0 la sostituisce con `OpenDevelop.Extensibility` e la depreca.

Deprecata significa che queste classi esistono ancora nella 6.0.0 e che il compilatore segnala l'avviso `OD0001` dove le usi. Non iniziare un nuovo componente aggiuntivo con esse e pianifica la migrazione di quelli esistenti.

Alcuni altri tipi vecchi non ci sono più. La 6.0.0 ha rimosso 49 tipi pubblici dell'assembly `ICSharpCode.SharpDevelop` che né OpenDevelop né i suoi componenti aggiuntivi usavano, come un motore NuGet inutilizzato e parti del vecchio modello di classi. Un componente aggiuntivo che ne usa uno non si compila più con la 6.0.0. Non hanno un sostituto diretto; cerca l'attività nella tabella seguente.

## Che cosa sostituisce che cosa {#what-replaces-what}

| API dell'albero dei componenti aggiuntivi | OpenDevelop.Extensibility |
|---|---|
| Un file `.addin` scritto a mano | Classi `[Contribution]`; la compilazione crea il file |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` e `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) con `ClientContextKey` |
| `IDoozer` | Nessun equivalente diretto. `HostContribution` copre alcuni punti di estensione dell'IDE, solo in-process. |
| Un comando che si avvia con l'IDE | `RunAtStartup` in `CommandConfiguration` |
| Un riquadro | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| Un pannello delle opzioni | [Impostazioni](settings.md), oppure `OptionsPage` per una pagina propria |

Anche le classi di servizio statiche sono deprecate. `Extensibility` funziona in entrambi i modelli di hosting. Il codice eseguito nel processo dell'IDE che non ha a disposizione `Extensibility` può usare gli oggetti di servizio di `SD`, che non sono deprecati.

| Classe statica | In una parte di estensione | In-process, senza `Extensibility` |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | Una `Setting`, letta tramite `Extensibility.Settings()` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` e gli altri comandi di compilazione | `Workspaces().BuildAsync`, `RebuildAsync` o `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` o `RunAsync` | `SD.Debugger` |

## Migrare in due passaggi {#move-in-two-steps}

Non è necessario riscrivere tutto in una volta.

1. **Cambia prima i contributi.** Sostituisci il file `.addin` e le classi dei comandi, e imposta `RequiresInProcessHosting = true` nella tua `ExtensionConfiguration`. L'estensione continua allora a essere eseguita nel processo dell'IDE, dove il codice esistente può usare i servizi dell'IDE.
2. **Poi esci dal processo dell'IDE.** Sostituisci le chiamate ai servizi dell'IDE con `Extensibility` e rimuovi `RequiresInProcessHosting`. Salta questo passaggio se ti serve qualcosa che funziona solo in-process.

## A che cosa fare attenzione {#what-to-watch-for}

- **Thread:** `ExecuteCommandAsync` viene eseguito su un thread in background. I vecchi comandi venivano eseguiti sul thread dell'interfaccia utente. I comandi in-process che operano sugli oggetti propri dell'IDE possono derivare da `MainThreadCommand`.
- **Scorciatoie dell'utente:** una scorciatoia che un utente ha modificato appartiene al nome completo della classe del comando. Mantieni quel nome per conservare la scorciatoia.
- **ID delle voci:** se altri componenti aggiuntivi collocano le proprie voci accanto alle tue, conserva il vecchio id con `ItemId`.
- **Identità:** mantieni l'identità del vecchio manifesto come primo argomento di `ExtensionMetadata`, in modo che gli utenti ricevano un aggiornamento e non un secondo componente aggiuntivo.
- **Versioni precedenti dell'IDE:** il componente aggiuntivo migrato non funziona sulla 5.9.8 o precedenti. Lascia disponibile l'ultima vecchia versione per quegli utenti.
