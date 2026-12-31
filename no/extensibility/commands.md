# Kommandoer

En kommando er noe brukeren kan kjøre fra en meny, en verktøylinje eller tastaturet. Arv fra `Command`, merk klassen `[Contribution]` og beskriv den i `CommandConfiguration`.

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

Den fullstendige koden finnes i eksemplet [InsertGuid](../../extensibility/samples/InsertGuid).

## Hvor en kommando vises {#where-a-command-appears}

`CommandPlacement.KnownPlacements` lister opp menyene, hurtigmenyene og verktøylinjene i IDE-en. En kommando kan ha flere plasseringer.

| For å | Bruk |
|---|---|
| Ordne kommandoene dine i en meny | `Order`, og `SeparatorBefore` for en strek over |
| Plassere en kommando ved siden av et av elementene i IDE-en | `InsertBefore` eller `InsertAfter`, med id-en til det elementet |
| Bruke en annen rekkefølge i bare én plassering | `placement.WithPriority(...)` eller `placement.WithInsertPosition(...)` |
| Opprette en undermeny | `CommandPlacement.Submenu(...)`, eller en `MenuConfiguration` med underelementene |

## Hvordan den ser ut {#how-it-looks}

- `Icon` tar en av `ImageMoniker.KnownValues`, eller navnet på en bilderessurs i IDE-en.
- `IconSettings` velger mellom ikonet alene og ikonet med tekst.
- `TooltipText` er verktøytipset.

## Hurtigtaster {#shortcuts}

En `CommandShortcut` er én tast med spesialtaster, eller to etter hverandre for en akkord som `Ctrl+K, Ctrl+C`. Tastene har navnene fra opplistingen `Key` i WPF: `G`, `F8`, `D1`, `OemPlus`. Hurtigtastene er bare standardverdier. Brukere endrer dem under **Verktøy > Alternativer > Generelt > Tastatur**.

Sett `ActivationConstraint` på en hurtigtast når tasten bare skal kjøre kommandoen noen steder. Så lenge betingelsen ikke er oppfylt, kan andre kommandoer bruke tasten. En hurtigtast som brukeren har valgt, virker alltid.

## Når den er tilgjengelig {#when-it-is-available}

Bruk `EnabledWhen` og `VisibleWhen` for betingelser som IDE-en kan evaluere selv; [Slik virker utvidelser](concepts.md#5-constraints-are-data) beskriver dem. Hvis bare koden din kjenner svaret, kaller du `SetEnabledState` eller `SetVisibilityState`. Begge overstyrer betingelsen til du sender inn `null`.

Sett `DisableDuringExecution` for å ignorere kommandoen mens den fortsatt kjører.

## Hva brukeren så på {#what-the-user-was-looking-at}

`IClientContext` beskriver øyeblikket da brukeren kjørte kommandoen:

| Kall | Resultat |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | Det aktive dokumentet |
| `context.GetSelectedPathAsync(...)` | Elementet som ble klikket, for eksempel en fil i Løsningsutforsker |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | Teksten, merkingen og markøren i det aktive redigeringsprogrammet |

Alle returnerer `null` hvis det ikke finnes noe slikt, så kontroller dette.

## Andre typer kommandoer {#other-kinds-of-commands}

- **Avmerkingsboks:** arv fra `ToggleCommand` og sett `IsChecked`.
- **Ved hver oppstart:** sett `RunAtStartup`. Da starter IDE-en prosessen din hver gang, så bruk det med måte.
- **En liste som bare er kjent ved kjøretid:** se `DynamicCommandAnchor`.

[Referansen](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md) har detaljene.
