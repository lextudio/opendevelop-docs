# Kommandon

Ett kommando är något som användaren kan köra från en meny, ett verktygsfält eller tangentbordet. Ärv från `Command`, markera klassen med `[Contribution]` och beskriv den i `CommandConfiguration`.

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

Den fullständiga koden finns i exemplet [InsertGuid](../../extensibility/samples/InsertGuid).

## Var ett kommando visas {#where-a-command-appears}

`CommandPlacement.KnownPlacements` listar utvecklingsmiljöns menyer, snabbmenyer och verktygsfält. Ett kommando kan ha flera placeringar.

| För att | Använd |
|---|---|
| Ordna dina kommandon inom en meny | `Order`, och `SeparatorBefore` för en linje ovanför |
| Placera ett kommando bredvid ett av utvecklingsmiljöns objekt | `InsertBefore` eller `InsertAfter`, med det objektets id |
| Använda en annan ordning i endast en placering | `placement.WithPriority(...)` eller `placement.WithInsertPosition(...)` |
| Skapa en undermeny | `CommandPlacement.Submenu(...)`, eller en `MenuConfiguration` med sina underobjekt |

## Hur det ser ut {#how-it-looks}

- `Icon` tar ett av `ImageMoniker.KnownValues`, eller namnet på en bildresurs i utvecklingsmiljön.
- `IconSettings` väljer mellan enbart ikonen och ikonen med texten.
- `TooltipText` är knappbeskrivningen.

## Kortkommandon {#shortcuts}

En `CommandShortcut` är en tangent med modifierare, eller två i följd för ett ackord som `Ctrl+K, Ctrl+C`. Tangenterna har namnen från WPF:s uppräkning `Key`: `G`, `F8`, `D1`, `OemPlus`. Kortkommandon är bara standardvärden. Användarna ändrar dem under **Verktyg > Alternativ > Allmänt > Tangentbord**.

Ange en `ActivationConstraint` för ett kortkommando när tangenten bara ska köra kommandot på vissa ställen. Så länge villkoret inte uppfylls kan andra kommandon använda tangenten. Ett kortkommando som användaren har valt fungerar alltid.

## När det är tillgängligt {#when-it-is-available}

Använd `EnabledWhen` och `VisibleWhen` för villkor som utvecklingsmiljön kan utvärdera själv; [Så fungerar tillägg](concepts.md#5-constraints-are-data) beskriver dem. Om bara din kod vet svaret anropar du `SetEnabledState` eller `SetVisibilityState`. Båda åsidosätter villkoret tills du skickar `null`.

Ange `DisableDuringExecution` för att bortse från kommandot medan det fortfarande körs.

## Vad användaren tittade på {#what-the-user-was-looking-at}

`IClientContext` beskriver ögonblicket då användaren körde kommandot:

| Anrop | Resultat |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | Det aktiva dokumentet |
| `context.GetSelectedPathAsync(...)` | Objektet som det klickades på, till exempel en fil i Solution Explorer |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | Texten, markeringen och insättningspunkten i den aktiva redigeraren |

Alla returnerar `null` om det inte finns något sådant, så kontrollera det.

## Andra slags kommandon {#other-kinds-of-commands}

- **Kryssruta:** ärv från `ToggleCommand` och ange `IsChecked`.
- **Vid varje start:** ange `RunAtStartup`. Det får utvecklingsmiljön att starta din process varje gång, så använd det sparsamt.
- **En lista som är känd först vid körning:** se `DynamicCommandAnchor`.

[Referensen](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md) har detaljerna.
