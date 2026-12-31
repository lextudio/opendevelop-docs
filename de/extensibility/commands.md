# Befehle

Ein Befehl ist etwas, das der Benutzer über ein Menü, eine Symbolleiste oder die Tastatur ausführen kann. Leiten Sie von `Command` ab, markieren Sie die Klasse mit `[Contribution]` und beschreiben Sie ihn in `CommandConfiguration`.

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

Der vollständige Code steht im Beispiel [InsertGuid](../../extensibility/samples/InsertGuid).

## Wo ein Befehl erscheint {#where-a-command-appears}

`CommandPlacement.KnownPlacements` listet die Menüs, Kontextmenüs und Symbolleisten der IDE auf. Ein Befehl kann mehrere Platzierungen haben.

| Um | Verwenden Sie |
|---|---|
| Ihre Befehle innerhalb eines Menüs zu ordnen | `Order` und `SeparatorBefore` für eine Linie darüber |
| Einen Befehl neben einen Eintrag der IDE zu setzen | `InsertBefore` oder `InsertAfter` mit der ID dieses Eintrags |
| Nur in einer Platzierung eine andere Reihenfolge zu verwenden | `placement.WithPriority(...)` oder `placement.WithInsertPosition(...)` |
| Ein Untermenü anzulegen | `CommandPlacement.Submenu(...)` oder eine `MenuConfiguration` mit ihren Unterelementen |

## Wie er aussieht {#how-it-looks}

- `Icon` nimmt einen Wert aus `ImageMoniker.KnownValues` oder den Namen einer Bildressource der IDE.
- `IconSettings` wählt zwischen dem Symbol allein und dem Symbol mit Text.
- `TooltipText` ist der Tooltip.

## Tastenkombinationen {#shortcuts}

Ein `CommandShortcut` ist eine Taste mit Zusatztasten oder zwei nacheinander für einen Akkord wie `Ctrl+K, Ctrl+C`. Die Tasten haben die Namen der WPF-Enumeration `Key`: `G`, `F8`, `D1`, `OemPlus`. Tastenkombinationen sind nur Standardwerte. Benutzer ändern sie unter **Extras > Optionen > Allgemein > Tastatur**.

Legen Sie das `ActivationConstraint` einer Tastenkombination fest, wenn die Taste den Befehl nur an manchen Stellen ausführen soll. Solange die Einschränkung nicht erfüllt ist, können andere Befehle die Taste verwenden. Eine Tastenkombination, die der Benutzer gewählt hat, funktioniert immer.

## Wann er verfügbar ist {#when-it-is-available}

Verwenden Sie `EnabledWhen` und `VisibleWhen` für Bedingungen, die die IDE selbst auswerten kann; [So funktionieren Erweiterungen](concepts.md#5-constraints-are-data) beschreibt sie. Wenn nur Ihr Code die Antwort kennt, rufen Sie `SetEnabledState` oder `SetVisibilityState` auf. Beide überschreiben die Einschränkung, bis Sie `null` übergeben.

Setzen Sie `DisableDuringExecution`, um den Befehl zu ignorieren, während er noch läuft.

## Was der Benutzer gerade betrachtet hat {#what-the-user-was-looking-at}

Der `IClientContext` beschreibt den Moment, in dem der Benutzer den Befehl ausgeführt hat:

| Aufruf | Ergebnis |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | Das aktive Dokument |
| `context.GetSelectedPathAsync(...)` | Das angeklickte Element, etwa eine Datei im Projektmappen-Explorer |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | Text, Auswahl und Einfügemarke des aktiven Editors |

Alle geben `null` zurück, wenn es so etwas nicht gibt, prüfen Sie also darauf.

## Andere Arten von Befehlen {#other-kinds-of-commands}

- **Kontrollkästchen:** Leiten Sie von `ToggleCommand` ab und setzen Sie `IsChecked`.
- **Bei jedem Start:** Setzen Sie `RunAtStartup`. Dadurch startet die IDE Ihren Prozess jedes Mal, verwenden Sie es also sparsam.
- **Eine erst zur Laufzeit bekannte Liste:** siehe `DynamicCommandAnchor`.

Die [Referenz](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md) enthält die Einzelheiten.
