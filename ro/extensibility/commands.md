# Comenzi

O comandă este ceva ce utilizatorul poate rula dintr-un meniu, o bară de instrumente sau de la tastatură. Derivați din `Command`, marcați clasa cu `[Contribution]` și descrieți-o în `CommandConfiguration`.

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

Codul complet se află în exemplul [InsertGuid](../../extensibility/samples/InsertGuid).

## Unde apare o comandă {#where-a-command-appears}

`CommandPlacement.KnownPlacements` listează meniurile, meniurile contextuale și barele de instrumente ale IDE-ului. O comandă poate avea mai multe plasări.

| Pentru a | Folosiți |
|---|---|
| Ordona comenzile într-un meniu | `Order` și `SeparatorBefore` pentru o linie deasupra |
| Pune o comandă lângă unul dintre elementele IDE-ului | `InsertBefore` sau `InsertAfter`, cu id-ul acelui element |
| Folosi o altă ordine într-o singură plasare | `placement.WithPriority(...)` sau `placement.WithInsertPosition(...)` |
| Crea un submeniu | `CommandPlacement.Submenu(...)` sau un `MenuConfiguration` cu elementele sale copil |

## Cum arată {#how-it-looks}

- `Icon` primește una dintre `ImageMoniker.KnownValues` sau numele unei resurse de imagine a IDE-ului.
- `IconSettings` alege între pictograma singură și pictograma cu text.
- `TooltipText` este sfatul ecran.

## Comenzi rapide {#shortcuts}

Un `CommandShortcut` este o tastă cu modificatori sau două în succesiune pentru o combinație de tipul `Ctrl+K, Ctrl+C`. Tastele au numele din enumerarea `Key` din WPF: `G`, `F8`, `D1`, `OemPlus`. Comenzile rapide sunt doar valori implicite. Utilizatorii le modifică în **Instrumente > Opțiuni > General > Tastatură**.

Setați `ActivationConstraint` pentru o comandă rapidă când tasta trebuie să ruleze comanda numai în unele locuri. Cât timp constrângerea nu este îndeplinită, alte comenzi pot folosi tasta. O comandă rapidă aleasă de utilizator funcționează întotdeauna.

## Când este disponibilă {#when-it-is-available}

Folosiți `EnabledWhen` și `VisibleWhen` pentru condițiile pe care IDE-ul le poate evalua singur; [Cum funcționează extensiile](concepts.md#5-constraints-are-data) le descrie. Dacă numai codul dumneavoastră știe răspunsul, apelați `SetEnabledState` sau `SetVisibilityState`. Ambele au prioritate față de constrângere până când transmiteți `null`.

Setați `DisableDuringExecution` pentru a ignora comanda cât timp încă rulează.

## La ce se uita utilizatorul {#what-the-user-was-looking-at}

`IClientContext` descrie momentul în care utilizatorul a rulat comanda:

| Apel | Rezultat |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | Documentul activ |
| `context.GetSelectedPathAsync(...)` | Elementul pe care s-a făcut clic, de exemplu un fișier din Solution Explorer |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | Textul, selecția și cursorul editorului activ |

Toate returnează `null` dacă nu există așa ceva, așa că verificați acest caz.

## Alte tipuri de comenzi {#other-kinds-of-commands}

- **Casetă de selectare:** derivați din `ToggleCommand` și setați `IsChecked`.
- **La fiecare pornire:** setați `RunAtStartup`. Acest lucru face ca IDE-ul să pornească procesul dumneavoastră de fiecare dată, așa că folosiți-l cu măsură.
- **O listă cunoscută numai la rulare:** consultați `DynamicCommandAnchor`.

[Referința](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md) conține detaliile.
