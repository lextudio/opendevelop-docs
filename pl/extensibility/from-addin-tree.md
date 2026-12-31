# Przejście z interfejsu API drzewa dodatków

Do wersji 5.9.8 dodatki OpenDevelop używały interfejsu API odziedziczonego po SharpDevelop: ręcznie pisanego pliku `.addin`, który umieszcza klasy takie jak `AbstractMenuCommand` w drzewie dodatków. OpenDevelop 6.0.0 zastępuje go interfejsem `OpenDevelop.Extensibility` i oznacza jako przestarzały.

Przestarzały oznacza, że te klasy nadal istnieją w 6.0.0, a kompilator zgłasza ostrzeżenie `OD0001` w miejscach, w których ich używasz. Nie zaczynaj z nimi nowego dodatku i zaplanuj przeniesienie istniejących.

Niektórych innych starych typów już nie ma. W wersji 6.0.0 usunięto 49 typów publicznych zestawu `ICSharpCode.SharpDevelop`, których nie używał ani OpenDevelop, ani jego własne dodatki, takich jak nieużywany silnik NuGet i części starego modelu klas. Dodatek, który używa któregoś z nich, nie kompiluje się już z 6.0.0. Nie mają one bezpośredniego zamiennika; poszukaj zadania w poniższej tabeli.

## Co co zastępuje {#what-replaces-what}

| Interfejs API drzewa dodatków | OpenDevelop.Extensibility |
|---|---|
| Ręcznie pisany plik `.addin` | Klasy `[Contribution]`; plik tworzy kompilacja |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` i `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) z `ClientContextKey` |
| `IDoozer` | Brak bezpośredniego odpowiednika. `HostContribution` obejmuje niektóre punkty rozszerzeń środowiska IDE, tylko w tym samym procesie. |
| Polecenie, które uruchamia się razem ze środowiskiem IDE | `RunAtStartup` w `CommandConfiguration` |
| Panel | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| Panel opcji | [Ustawienia](settings.md) albo `OptionsPage` dla własnej strony |

Statyczne klasy usług także są przestarzałe. `Extensibility` działa w obu modelach hostowania. Kod, który działa w procesie środowiska IDE i nie ma pod ręką `Extensibility`, może używać obiektów usług z `SD`, które nie są przestarzałe.

| Klasa statyczna | W części rozszerzenia | W tym samym procesie, bez `Extensibility` |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | `Setting` odczytywane przez `Extensibility.Settings()` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` i inne polecenia budowania | `Workspaces().BuildAsync`, `RebuildAsync` lub `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` lub `RunAsync` | `SD.Debugger` |

## Przenoszenie w dwóch krokach {#move-in-two-steps}

Nie musisz przepisywać wszystkiego naraz.

1. **Najpierw zmień wkłady.** Zastąp plik `.addin` i klasy poleceń oraz ustaw `RequiresInProcessHosting = true` w swoim `ExtensionConfiguration`. Rozszerzenie nadal działa wtedy w procesie środowiska IDE, gdzie istniejący kod może korzystać z usług środowiska IDE.
2. **Następnie opuść proces środowiska IDE.** Zastąp wywołania usług środowiska IDE wywołaniami `Extensibility` i usuń `RequiresInProcessHosting`. Pomiń ten krok, jeśli potrzebujesz czegoś, co działa tylko w tym samym procesie.

## Na co uważać {#what-to-watch-for}

- **Wątki:** `ExecuteCommandAsync` działa w wątku w tle. Stare polecenia działały w wątku interfejsu użytkownika. Polecenia działające w tym samym procesie, które pracują na własnych obiektach środowiska IDE, mogą dziedziczyć po `MainThreadCommand`.
- **Skróty użytkowników:** skrót zmieniony przez użytkownika należy do pełnej nazwy klasy polecenia. Zachowaj tę nazwę, aby zachować skrót.
- **Identyfikatory elementów:** jeśli inne dodatki umieszczają swoje elementy obok Twoich, zachowaj stary identyfikator za pomocą `ItemId`.
- **Tożsamość:** zachowaj tożsamość ze starego manifestu jako pierwszy argument `ExtensionMetadata`, aby użytkownicy otrzymali aktualizację, a nie drugi dodatek.
- **Starsze wersje środowiska IDE:** przeniesiony dodatek nie działa w wersji 5.9.8 ani wcześniejszych. Pozostaw swoje ostatnie stare wydanie dostępne dla tych użytkowników.
