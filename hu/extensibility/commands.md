# Parancsok

A parancs olyasmi, amit a felhasználó menüből, eszköztárról vagy billentyűzetről futtathat. Származtasson a `Command` osztályból, jelölje meg az osztályt a `[Contribution]` attribútummal, és írja le a `CommandConfiguration` segítségével.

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

A teljes kód az [InsertGuid](../../extensibility/samples/InsertGuid) mintában található.

## Hol jelenik meg a parancs {#where-a-command-appears}

A `CommandPlacement.KnownPlacements` felsorolja az IDE menüit, helyi menüit és eszköztárait. Egy parancsnak több elhelyezése is lehet.

| Cél | Megoldás |
|---|---|
| A saját parancsok sorrendje egy menün belül | `Order`, a fölé húzott vonalhoz pedig `SeparatorBefore` |
| Parancs elhelyezése az IDE egyik eleme mellett | `InsertBefore` vagy `InsertAfter`, az adott elem azonosítójával |
| Eltérő sorrend csak egyetlen elhelyezésben | `placement.WithPriority(...)` vagy `placement.WithInsertPosition(...)` |
| Almenü létrehozása | `CommandPlacement.Submenu(...)`, vagy egy `MenuConfiguration` a gyermekeivel |

## Megjelenés {#how-it-looks}

- Az `Icon` az `ImageMoniker.KnownValues` egyik értékét vagy az IDE egyik képerőforrásának nevét fogadja el.
- Az `IconSettings` választja ki, hogy csak az ikon, vagy az ikon a szöveggel együtt jelenjen meg.
- A `TooltipText` az elemleírás.

## Billentyűparancsok {#shortcuts}

A `CommandShortcut` egy billentyű módosítókkal, vagy kettő egymás után egy akkordhoz, például `Ctrl+K, Ctrl+C`. A billentyűk neve megegyezik a WPF `Key` felsorolásában szereplőkkel: `G`, `F8`, `D1`, `OemPlus`. A billentyűparancsok csak alapértelmezések. A felhasználók az **Eszközök > Beállítások > Általános > Billentyűzet** lapon módosíthatják őket.

Állítsa be a billentyűparancs `ActivationConstraint` tulajdonságát, ha a billentyű csak bizonyos helyeken futtassa a parancsot. Amíg a megszorítás nem teljesül, más parancsok használhatják a billentyűt. A felhasználó által választott billentyűparancs mindig működik.

## Mikor érhető el {#when-it-is-available}

Az IDE által önállóan kiértékelhető feltételekhez használja az `EnabledWhen` és a `VisibleWhen` tulajdonságot; [A bővítmények működése](concepts.md#5-constraints-are-data) leírja őket. Ha a választ csak az Ön kódja ismeri, hívja meg a `SetEnabledState` vagy a `SetVisibilityState` metódust. Mindkettő felülbírálja a megszorítást, amíg `null` értéket nem ad át.

Állítsa be a `DisableDuringExecution` tulajdonságot, hogy a parancs figyelmen kívül maradjon, amíg még fut.

## Amit a felhasználó éppen nézett {#what-the-user-was-looking-at}

Az `IClientContext` azt a pillanatot írja le, amikor a felhasználó a parancsot futtatta:

| Hívás | Eredmény |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | Az aktív dokumentum |
| `context.GetSelectedPathAsync(...)` | A kattintott elem, például egy fájl a Megoldáskezelőben |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | Az aktív szerkesztő szövege, kijelölése és kurzora |

Mindegyik `null` értéket ad vissza, ha nincs ilyen, ezért ellenőrizze.

## További parancsfajták {#other-kinds-of-commands}

- **Jelölőnégyzet:** származtasson a `ToggleCommand` osztályból, és állítsa be az `IsChecked` tulajdonságot.
- **Minden indításkor:** állítsa be a `RunAtStartup` tulajdonságot. Ettől az IDE minden alkalommal elindítja az Ön folyamatát, ezért használja takarékosan.
- **Csak futásidőben ismert lista:** lásd: `DynamicCommandAnchor`.

A részletek a [referenciában](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md) találhatók.
