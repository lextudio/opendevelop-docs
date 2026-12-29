# Commands

A command is something the user can run from a menu, a toolbar or the keyboard. Derive from `Command`, mark the class
`[Contribution]` and describe it in `CommandConfiguration`.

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

The complete code is in the [InsertGuid](samples/InsertGuid) sample.

## Where a command appears {#where-a-command-appears}

`CommandPlacement.KnownPlacements` lists the menus, context menus and toolbars of the IDE. A command can have several
placements.

| To | Use |
|---|---|
| Order your commands within a menu | `Order`, and `SeparatorBefore` for a line above |
| Put a command next to one of the IDE's items | `InsertBefore` or `InsertAfter`, with the id of that item |
| Use a different order in one placement only | `placement.WithPriority(...)` or `placement.WithInsertPosition(...)` |
| Create a submenu | `CommandPlacement.Submenu(...)`, or a `MenuConfiguration` with its children |

## How it looks {#how-it-looks}

- `Icon` takes one of `ImageMoniker.KnownValues`, or the name of an image resource of the IDE.
- `IconSettings` chooses between the icon alone and the icon with the text.
- `TooltipText` is the tooltip.

## Shortcuts {#shortcuts}

A `CommandShortcut` is one key with modifiers, or two in sequence for a chord such as `Ctrl+K, Ctrl+C`. Keys have the names
of WPF's `Key` enumeration: `G`, `F8`, `D1`, `OemPlus`. Shortcuts are only defaults. Users change them under
**Tools > Options > General > Keyboard**.

Set a shortcut's `ActivationConstraint` when the key should run the command only in some places. While the constraint does not
hold, other commands can use the key. A shortcut that the user chose always works.

## When it is available {#when-it-is-available}

Use `EnabledWhen` and `VisibleWhen` for conditions the IDE can evaluate by itself;
[How extensions work](concepts.md#5-constraints-are-data) describes them. If only your code knows the answer, call
`SetEnabledState` or `SetVisibilityState`. Both override the constraint until you pass `null`.

Set `DisableDuringExecution` to ignore the command while it is still running.

## What the user was looking at {#what-the-user-was-looking-at}

The `IClientContext` describes the moment the user ran the command:

| Call | Result |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | The active document |
| `context.GetSelectedPathAsync(...)` | The item that was clicked, such as a file in the Solution Explorer |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | The text, selection and caret of the active editor |

All of them return `null` if there is no such thing, so check for it.

## Other kinds of commands {#other-kinds-of-commands}

- **Check box:** derive from `ToggleCommand` and set `IsChecked`.
- **At every startup:** set `RunAtStartup`. It makes the IDE start your process every time, so use it sparingly.
- **A list known only at run time:** see `DynamicCommandAnchor`.

The [reference](reference/OpenDevelop.Extensibility.Commands.md) has the details.
