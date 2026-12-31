# Přechod z rozhraní API stromu AddIn

Do verze 5.9.8 používaly doplňky OpenDevelopu rozhraní API zděděné po SharpDevelopu: ručně psaný soubor `.addin`, který umisťuje třídy, jako je `AbstractMenuCommand`, do stromu AddIn. OpenDevelop 6.0.0 ho nahrazuje za `OpenDevelop.Extensibility` a označuje ho jako zastaralé.

Zastaralé znamená, že tyto třídy v 6.0.0 stále existují a že kompilátor na místě jejich použití ohlásí upozornění `OD0001`. Nezakládejte na nich nový doplněk a naplánujte přesun těch stávajících.

Některé jiné staré typy zmizely. Verze 6.0.0 odebrala 49 veřejných typů sestavení `ICSharpCode.SharpDevelop`, které nepoužíval ani OpenDevelop, ani jeho vlastní doplňky, například nepoužívaný engine NuGet a části starého modelu tříd. Doplněk, který některý z nich používá, se proti 6.0.0 už nezkompiluje. Nemají přímou náhradu; úlohu vyhledejte v tabulce níže.

## Co co nahrazuje {#what-replaces-what}

| Rozhraní API stromu AddIn | OpenDevelop.Extensibility |
|---|---|
| Ručně psaný soubor `.addin` | Třídy `[Contribution]`; soubor vytvoří sestavení |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` a `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) s `ClientContextKey` |
| `IDoozer` | Nemá přímý protějšek. `HostContribution` pokrývá některé body rozšíření IDE, pouze uvnitř procesu. |
| Příkaz, který se spouští s IDE | `RunAtStartup` v `CommandConfiguration` |
| Panel | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| Panel možností | [Nastavení](settings.md), nebo `OptionsPage` pro vlastní stránku |

Statické třídy služeb jsou také zastaralé. `Extensibility` funguje v obou modelech hostování. Kód, který běží v procesu IDE a nemá po ruce `Extensibility`, může používat objekty služeb z `SD`, které zastaralé nejsou.

| Statická třída | V části rozšíření | Uvnitř procesu bez `Extensibility` |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | `Setting` čtené přes `Extensibility.Settings()` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` a ostatní příkazy sestavení | `Workspaces().BuildAsync`, `RebuildAsync` nebo `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` nebo `RunAsync` | `SD.Debugger` |

## Přesun ve dvou krocích {#move-in-two-steps}

Nemusíte všechno přepisovat najednou.

1. **Nejdřív změňte příspěvky.** Nahraďte soubor `.addin` a třídy příkazů a v `ExtensionConfiguration` nastavte `RequiresInProcessHosting = true`. Rozšíření pak stále běží v procesu IDE, kde váš stávající kód může používat služby IDE.
2. **Potom opusťte proces IDE.** Volání služeb IDE nahraďte za `Extensibility` a odstraňte `RequiresInProcessHosting`. Tento krok vynechejte, pokud potřebujete něco, co funguje jen uvnitř procesu.

## Na co si dát pozor {#what-to-watch-for}

- **Vlákna:** `ExecuteCommandAsync` běží ve vlákně na pozadí. Staré příkazy běžely ve vlákně uživatelského rozhraní. Příkazy uvnitř procesu, které pracují s vlastními objekty IDE, mohou být odvozeny od `MainThreadCommand`.
- **Uživatelské zkratky:** zkratka, kterou uživatel změnil, patří k úplnému názvu třídy příkazu. Chcete-li zkratku zachovat, tento název zachovejte.
- **Id položek:** pokud jiné doplňky umisťují své položky vedle vašich, zachovejte staré id pomocí `ItemId`.
- **Identita:** identitu starého manifestu zachovejte jako první argument `ExtensionMetadata`, aby uživatelé dostali aktualizaci, a ne druhý doplněk.
- **Starší verze IDE:** přenesený doplněk neběží na verzi 5.9.8 ani starších. Nechte pro tyto uživatele dostupné poslední staré vydání.
