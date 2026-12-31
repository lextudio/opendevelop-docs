# Comandi

Un comando è qualcosa che l'utente può eseguire da un menu, da una barra degli strumenti o dalla tastiera. Deriva da `Command`, contrassegna la classe con `[Contribution]` e descrivila in `CommandConfiguration`.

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

Il codice completo è nell'esempio [InsertGuid](../../extensibility/samples/InsertGuid).

## Dove compare un comando {#where-a-command-appears}

`CommandPlacement.KnownPlacements` elenca i menu, i menu contestuali e le barre degli strumenti dell'IDE. Un comando può avere più posizionamenti.

| Per | Usa |
|---|---|
| Ordinare i tuoi comandi all'interno di un menu | `Order`, e `SeparatorBefore` per una riga sopra |
| Mettere un comando accanto a una delle voci dell'IDE | `InsertBefore` o `InsertAfter`, con l'id di quella voce |
| Usare un ordine diverso in un solo posizionamento | `placement.WithPriority(...)` o `placement.WithInsertPosition(...)` |
| Creare un sottomenu | `CommandPlacement.Submenu(...)`, o una `MenuConfiguration` con i relativi elementi figlio |

## Che aspetto ha {#how-it-looks}

- `Icon` accetta uno di `ImageMoniker.KnownValues`, o il nome di una risorsa immagine dell'IDE.
- `IconSettings` sceglie tra la sola icona e l'icona con il testo.
- `TooltipText` è la descrizione comando.

## Scorciatoie {#shortcuts}

Un `CommandShortcut` è un tasto con modificatori, o due in sequenza per una combinazione come `Ctrl+K, Ctrl+C`. I tasti hanno i nomi dell'enumerazione `Key` di WPF: `G`, `F8`, `D1`, `OemPlus`. Le scorciatoie sono solo valori predefiniti. Gli utenti le modificano in **Strumenti > Opzioni > Generale > Tastiera**.

Imposta l'`ActivationConstraint` di una scorciatoia quando il tasto deve eseguire il comando solo in alcuni contesti. Finché il vincolo non è soddisfatto, altri comandi possono usare il tasto. Una scorciatoia scelta dall'utente funziona sempre.

## Quando è disponibile {#when-it-is-available}

Usa `EnabledWhen` e `VisibleWhen` per le condizioni che l'IDE può valutare da solo; [Come funzionano le estensioni](concepts.md#5-constraints-are-data) le descrive. Se solo il tuo codice conosce la risposta, chiama `SetEnabledState` o `SetVisibilityState`. Entrambi prevalgono sul vincolo finché non passi `null`.

Imposta `DisableDuringExecution` per ignorare il comando mentre è ancora in esecuzione.

## Che cosa stava guardando l'utente {#what-the-user-was-looking-at}

L'`IClientContext` descrive il momento in cui l'utente ha eseguito il comando:

| Chiamata | Risultato |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | Il documento attivo |
| `context.GetSelectedPathAsync(...)` | L'elemento su cui si è fatto clic, ad esempio un file in Esplora soluzioni |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | Il testo, la selezione e il cursore dell'editor attivo |

Tutte restituiscono `null` se non esiste nulla del genere, quindi controllalo.

## Altri tipi di comandi {#other-kinds-of-commands}

- **Casella di controllo:** deriva da `ToggleCommand` e imposta `IsChecked`.
- **A ogni avvio:** imposta `RunAtStartup`. In questo modo l'IDE avvia il tuo processo ogni volta, quindi usalo con parsimonia.
- **Un elenco noto solo in fase di esecuzione:** vedi `DynamicCommandAnchor`.

I dettagli sono nel [riferimento](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md).
