# Áttérés az AddIn-fa API-járól

Az 5.9.8-as verzióig az OpenDevelop kiegészítői a SharpDevelopból örökölt API-t használták: egy kézzel írt `.addin` fájlt, amely olyan osztályokat helyez el az AddIn-fában, mint az `AbstractMenuCommand`. Az OpenDevelop 6.0.0 ezt az `OpenDevelop.Extensibility` API-ra cseréli, és elavulttá nyilvánítja.

Az elavult azt jelenti, hogy ezek az osztályok a 6.0.0-ban még léteznek, és a fordító `OD0001` figyelmeztetést ad ott, ahol használja őket. Új kiegészítőt ne kezdjen velük, a meglévőket pedig tervezze áttelepíteni.

Néhány más régi típus megszűnt. A 6.0.0 eltávolította az `ICSharpCode.SharpDevelop` szerelvény 49 olyan nyilvános típusát, amelyet sem az OpenDevelop, sem a saját kiegészítői nem használtak, például egy használaton kívüli NuGet-motort és a régi osztálymodell egyes részeit. Az a kiegészítő, amely ezek valamelyikét használja, már nem fordítható le a 6.0.0-val. Nincs közvetlen helyettesítőjük; keresse meg a feladatot az alábbi táblázatban.

## Mi mit vált fel {#what-replaces-what}

| AddIn-fa API | OpenDevelop.Extensibility |
|---|---|
| Kézzel írt `.addin` fájl | `[Contribution]` osztályok; a fájlt az összeállítás hozza létre |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` és `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) a `ClientContextKey` értékeivel |
| `IDoozer` | Nincs közvetlen megfelelője. A `HostContribution` az IDE néhány bővítési pontját fedi le, csak folyamaton belül. |
| Az IDE-vel együtt induló parancs | `RunAtStartup` a `CommandConfiguration` példányban |
| Panel | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| Beállítási lap | [Beállítások](settings.md), vagy `OptionsPage` a saját laphoz |

A statikus szolgáltatásosztályok is elavultak. Az `Extensibility` mindkét futtatási modellben működik. Az IDE folyamatában futó kód, amelynek nincs kéznél `Extensibility` objektuma, használhatja az `SD` szolgáltatásobjektumait, amelyek nem avultak el.

| Statikus osztály | Bővítményrészben | Folyamaton belül, `Extensibility` nélkül |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | `Setting`, az `Extensibility.Settings()` segítségével olvasva | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` és a többi összeállítási parancs | `Workspaces().BuildAsync`, `RebuildAsync` vagy `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` vagy `RunAsync` | `SD.Debugger` |

## Áttérés két lépésben {#move-in-two-steps}

Nem kell mindent egyszerre átírnia.

1. **Először a hozzájárulásokat cserélje le.** Váltsa ki az `.addin` fájlt és a parancsosztályokat, és állítsa be a `RequiresInProcessHosting = true` értéket az `ExtensionConfiguration` példányban. A bővítmény ekkor még az IDE folyamatában fut, ahol a meglévő kódja használhatja az IDE szolgáltatásait.
2. **Azután hagyja el az IDE folyamatát.** Cserélje le az IDE-szolgáltatások hívásait az `Extensibility` hívásaira, és távolítsa el a `RequiresInProcessHosting` beállítást. Hagyja ki ezt a lépést, ha olyasmire van szüksége, ami csak folyamaton belül működik.

## Amire figyelni kell {#what-to-watch-for}

- **Szálak:** az `ExecuteCommandAsync` háttérszálon fut. A régi parancsok a felhasználói felület szálán futottak. Az IDE saját objektumain dolgozó, folyamaton belüli parancsok származhatnak a `MainThreadCommand` osztályból.
- **Felhasználói billentyűparancsok:** a felhasználó által módosított billentyűparancs a parancs teljes osztálynevéhez tartozik. A billentyűparancs megtartásához tartsa meg ezt a nevet.
- **Elemazonosítók:** ha más kiegészítők az Öné mellé helyezik az elemeiket, tartsa meg a régi azonosítót az `ItemId` segítségével.
- **Azonosító:** a régi jegyzékfájl azonosítóját tartsa meg az `ExtensionMetadata` első argumentumaként, hogy a felhasználók frissítést kapjanak, ne pedig egy második kiegészítőt.
- **Az IDE régebbi verziói:** az áttelepített kiegészítő nem fut az 5.9.8-as vagy korábbi verziókon. Az azokat használóknak hagyja elérhetően az utolsó régi kiadást.
