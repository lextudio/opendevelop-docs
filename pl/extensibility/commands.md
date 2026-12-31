# Polecenia

Polecenie to coś, co użytkownik może uruchomić z menu, paska narzędzi lub klawiatury. Utwórz klasę pochodną od `Command`, oznacz ją atrybutem `[Contribution]` i opisz w `CommandConfiguration`.

```csharp
[Contribution]
public sealed class InsertGuidCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Insert New GUID") {
		Placements = [CommandPlacement.KnownPlacements.EditMenu, CommandPlacement.KnownPlacements.EditorContextMenu],
		Shortcuts = [new CommandShortcut(ModifierKey.Control | ModifierKey.Alt, "G")],
		EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, ".+"),
	};

	// ...
}
```

Pełny kod znajduje się w przykładzie [InsertGuid](../../extensibility/samples/InsertGuid).

## Gdzie pojawia się polecenie {#where-a-command-appears}

`CommandPlacement.KnownPlacements` zawiera listę menu, menu kontekstowych i pasków narzędzi środowiska IDE. Polecenie może mieć kilka miejsc.

| Aby to zrobić | Użyj |
|---|---|
| Ustalić kolejność swoich poleceń w menu | `Order`, a dla linii powyżej `SeparatorBefore` |
| Umieścić polecenie obok jednego z elementów środowiska IDE | `InsertBefore` lub `InsertAfter` z identyfikatorem tego elementu |
| Użyć innej kolejności tylko w jednym miejscu | `placement.WithPriority(...)` lub `placement.WithInsertPosition(...)` |
| Utworzyć podmenu | `CommandPlacement.Submenu(...)` albo `MenuConfiguration` z elementami podrzędnymi |

## Wygląd {#how-it-looks}

- `Icon` przyjmuje jedną z wartości `ImageMoniker.KnownValues` albo nazwę zasobu obrazu środowiska IDE.
- `IconSettings` wybiera między samą ikoną a ikoną z tekstem.
- `TooltipText` to etykietka narzędzia.

## Skróty klawiszowe {#shortcuts}

`CommandShortcut` to jeden klawisz z modyfikatorami albo dwa po kolei w przypadku akordu, takiego jak `Ctrl+K, Ctrl+C`. Klawisze mają nazwy z wyliczenia `Key` platformy WPF: `G`, `F8`, `D1`, `OemPlus`. Skróty są tylko wartościami domyślnymi. Użytkownicy zmieniają je w obszarze **Narzędzia > Opcje > Ogólne > Klawiatura**.

Ustaw `ActivationConstraint` skrótu, gdy klawisz ma uruchamiać polecenie tylko w niektórych miejscach. Dopóki ograniczenie nie jest spełnione, klawisza mogą używać inne polecenia. Skrót wybrany przez użytkownika działa zawsze.

## Kiedy jest dostępne {#when-it-is-available}

Do warunków, które środowisko IDE potrafi ocenić samo, używaj `EnabledWhen` i `VisibleWhen`; opisuje je strona [Jak działają rozszerzenia](concepts.md#5-constraints-are-data). Jeśli odpowiedź zna tylko Twój kod, wywołaj `SetEnabledState` lub `SetVisibilityState`. Obie metody zastępują ograniczenie, dopóki nie przekażesz `null`.

Ustaw `DisableDuringExecution`, aby ignorować polecenie, gdy jeszcze działa.

## Na co patrzył użytkownik {#what-the-user-was-looking-at}

`IClientContext` opisuje chwilę, w której użytkownik uruchomił polecenie:

| Wywołanie | Wynik |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | Aktywny dokument |
| `context.GetSelectedPathAsync(...)` | Kliknięty element, na przykład plik w Eksploratorze rozwiązań |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | Tekst, zaznaczenie i kursor aktywnego edytora |

Wszystkie zwracają `null`, jeśli czegoś takiego nie ma, więc to sprawdzaj.

## Inne rodzaje poleceń {#other-kinds-of-commands}

- **Pole wyboru:** utwórz klasę pochodną od `ToggleCommand` i ustaw `IsChecked`.
- **Przy każdym uruchomieniu:** ustaw `RunAtStartup`. Powoduje to, że środowisko IDE za każdym razem uruchamia Twój proces, więc używaj tego oszczędnie.
- **Lista znana dopiero w czasie działania:** zobacz `DynamicCommandAnchor`.

Szczegóły zawiera [dokumentacja interfejsu API](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md).
