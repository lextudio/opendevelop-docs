# Příkazy

Příkaz je něco, co uživatel může spustit z nabídky, panelu nástrojů nebo z klávesnice. Odvoďte třídu od `Command`, označte ji atributem `[Contribution]` a popište ji v `CommandConfiguration`.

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

Úplný kód je v ukázce [InsertGuid](../../extensibility/samples/InsertGuid).

## Kde se příkaz zobrazuje {#where-a-command-appears}

`CommandPlacement.KnownPlacements` uvádí nabídky, kontextové nabídky a panely nástrojů IDE. Příkaz může mít několik umístění.

| Chcete-li | Použijte |
|---|---|
| Seřadit své příkazy v nabídce | `Order` a `SeparatorBefore` pro čáru nad příkazem |
| Umístit příkaz vedle některé položky IDE | `InsertBefore` nebo `InsertAfter` s id této položky |
| Použít jiné pořadí jen v jednom umístění | `placement.WithPriority(...)` nebo `placement.WithInsertPosition(...)` |
| Vytvořit podnabídku | `CommandPlacement.Submenu(...)` nebo `MenuConfiguration` s jejími potomky |

## Jak vypadá {#how-it-looks}

- `Icon` přijímá jednu z hodnot `ImageMoniker.KnownValues` nebo název obrazového prostředku IDE.
- `IconSettings` volí mezi samotnou ikonou a ikonou s textem.
- `TooltipText` je popis tlačítka.

## Klávesové zkratky {#shortcuts}

`CommandShortcut` je jedna klávesa s modifikátory, nebo dvě po sobě pro kombinaci, jako je `Ctrl+K, Ctrl+C`. Klávesy mají názvy z výčtu `Key` ve WPF: `G`, `F8`, `D1`, `OemPlus`. Zkratky jsou jen výchozí hodnoty. Uživatelé je mění v části **Nástroje > Možnosti > Obecné > Klávesnice**.

Vlastnost `ActivationConstraint` zkratky nastavte, když má klávesa spouštět příkaz jen na některých místech. Dokud omezení neplatí, mohou klávesu používat jiné příkazy. Zkratka, kterou zvolil uživatel, funguje vždy.

## Kdy je dostupný {#when-it-is-available}

Pro podmínky, které IDE dokáže vyhodnotit samo, použijte `EnabledWhen` a `VisibleWhen`; popisuje je stránka [Jak rozšíření fungují](concepts.md#5-constraints-are-data). Pokud odpověď zná jen váš kód, zavolejte `SetEnabledState` nebo `SetVisibilityState`. Obě přepíší omezení, dokud nepředáte `null`.

Nastavte `DisableDuringExecution`, aby se příkaz ignoroval, dokud ještě běží.

## Na co se uživatel díval {#what-the-user-was-looking-at}

`IClientContext` popisuje okamžik, kdy uživatel příkaz spustil:

| Volání | Výsledek |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | Aktivní dokument |
| `context.GetSelectedPathAsync(...)` | Položka, na kterou se kliklo, například soubor v Průzkumníku řešení |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | Text, výběr a kurzor aktivního editoru |

Všechna vracejí `null`, pokud nic takového neexistuje, takže to ověřte.

## Další druhy příkazů {#other-kinds-of-commands}

- **Zaškrtávací políčko:** odvoďte třídu od `ToggleCommand` a nastavte `IsChecked`.
- **Při každém spuštění:** nastavte `RunAtStartup`. IDE pak váš proces spouští pokaždé, proto to používejte střídmě.
- **Seznam známý až za běhu:** viz `DynamicCommandAnchor`.

Podrobnosti jsou v [referenční dokumentaci](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md).
