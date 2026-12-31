# Opdrachten

Een opdracht is iets wat de gebruiker kan uitvoeren vanuit een menu, een werkbalk of het toetsenbord. Leid af van `Command`, markeer de klasse met `[Contribution]` en beschrijf de opdracht in `CommandConfiguration`.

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

De volledige code staat in het voorbeeld [InsertGuid](../../extensibility/samples/InsertGuid).

## Waar een opdracht verschijnt {#where-a-command-appears}

`CommandPlacement.KnownPlacements` bevat de menu’s, contextmenu’s en werkbalken van de IDE. Een opdracht kan meerdere plaatsingen hebben.

| Om | Gebruik |
|---|---|
| Uw opdrachten binnen een menu te ordenen | `Order`, en `SeparatorBefore` voor een lijn erboven |
| Een opdracht naast een item van de IDE te plaatsen | `InsertBefore` of `InsertAfter`, met de id van dat item |
| In slechts één plaatsing een andere volgorde te gebruiken | `placement.WithPriority(...)` of `placement.WithInsertPosition(...)` |
| Een submenu te maken | `CommandPlacement.Submenu(...)`, of een `MenuConfiguration` met de onderliggende items |

## Hoe het eruitziet {#how-it-looks}

- `Icon` accepteert een van `ImageMoniker.KnownValues`, of de naam van een afbeeldingsresource van de IDE.
- `IconSettings` kiest tussen alleen het pictogram en het pictogram met de tekst.
- `TooltipText` is de knopinfo.

## Sneltoetsen {#shortcuts}

Een `CommandShortcut` is één toets met wijzigingstoetsen, of twee na elkaar voor een toetsencombinatie zoals `Ctrl+K, Ctrl+C`. Toetsen hebben de namen van de opsomming `Key` van WPF: `G`, `F8`, `D1`, `OemPlus`. Sneltoetsen zijn alleen standaardwaarden. Gebruikers wijzigen ze onder **Extra > Opties > Algemeen > Toetsenbord**.

Stel de `ActivationConstraint` van een sneltoets in wanneer de toets de opdracht alleen op bepaalde plaatsen mag uitvoeren. Zolang niet aan de voorwaarde is voldaan, kunnen andere opdrachten de toets gebruiken. Een sneltoets die de gebruiker zelf heeft gekozen, werkt altijd.

## Wanneer de opdracht beschikbaar is {#when-it-is-available}

Gebruik `EnabledWhen` en `VisibleWhen` voor voorwaarden die de IDE zelf kan evalueren; [Hoe extensies werken](concepts.md#5-constraints-are-data) beschrijft ze. Als alleen uw code het antwoord weet, roept u `SetEnabledState` of `SetVisibilityState` aan. Beide overschrijven de voorwaarde totdat u `null` doorgeeft.

Stel `DisableDuringExecution` in om de opdracht te negeren zolang deze nog wordt uitgevoerd.

## Waar de gebruiker naar keek {#what-the-user-was-looking-at}

De `IClientContext` beschrijft het moment waarop de gebruiker de opdracht uitvoerde:

| Aanroep | Resultaat |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | Het actieve document |
| `context.GetSelectedPathAsync(...)` | Het item waarop is geklikt, zoals een bestand in de Solution Explorer |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | De tekst, selectie en cursor van de actieve editor |

Al deze aanroepen geven `null` terug als zoiets er niet is, dus controleer daarop.

## Andere soorten opdrachten {#other-kinds-of-commands}

- **Selectievakje:** leid af van `ToggleCommand` en stel `IsChecked` in.
- **Bij elke keer opstarten:** stel `RunAtStartup` in. Hierdoor start de IDE uw proces elke keer, dus gebruik dit spaarzaam.
- **Een lijst die pas tijdens het uitvoeren bekend is:** zie `DynamicCommandAnchor`.

De [naslaginformatie](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md) bevat de details.
