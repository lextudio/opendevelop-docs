# Začínáme

Tento návod vytvoří rozšíření s jedním příkazem, spustí ho a ukáže, kam pokračovat.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Napište jednoduchý doplněk](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Než začnete {#before-you-start}

Potřebujete:

- OpenDevelop 6.0.0 nebo novější, který obsahuje rozhraní API a nástroje pro jeho sestavení;
- sadu .NET 11 SDK.

Zdrojový kód OpenDevelopu nepotřebujete.

## Vytvoření projektu {#create-the-project}

V OpenDevelopu zvolte **Soubor > Nový > Řešení** a vyberte šablonu **OpenDevelop Extension**. Vytvoří tři soubory:

| Soubor | Účel |
|---|---|
| Soubor projektu | Nastaví `OpenDevelopUseExtensibility` a najde nainstalovaný OpenDevelop, proti kterému se sestavuje |
| `ExtensionEntryPoint.cs` | Pojmenuje rozšíření, jeho verzi a vydavatele |
| `HelloCommand.cs` | Příkaz v nabídce **Nástroje** |

Můžete také začít z kopie ukázky [HelloCommand](../../extensibility/samples/HelloCommand). Ukázky mají sdílené nastavení projektu v souboru [Directory.Build.props](../../extensibility/samples/Directory.Build.props), takže zkopírujte i ten.

## Pohled na příkaz {#look-at-the-command}

```csharp
[Contribution]
public sealed class SayHelloCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Say Hello") {
		Placements = [CommandPlacement.KnownPlacements.ToolsMenu],
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		string document = await context.GetActiveDocumentPathAsync(cancellationToken) ?? "none";
		await Extensibility.Shell().ShowPromptAsync("Active document: " + document, PromptOptions.OK, cancellationToken);
	}
}
```

- `[Contribution]` říká sestavení, že tato třída do IDE něco přidává.
- `CommandConfiguration` říká, jak se příkaz jmenuje a kde se zobrazuje.
- `ExecuteCommandAsync` se spustí, když uživatel příkaz zvolí.
- `Extensibility` je cesta ke všem částem rozhraní API. `Shell()` je jedna z jeho oblastí.

Žádný manifest psát nemusíte. Sestavení vytvoří soubor `.addin` z vašich tříd `[Contribution]`.

## Spuštění a ladění {#run-and-debug-it}

V OpenDevelopu stiskněte **F5**. Spustí se druhý OpenDevelop s načteným vaším rozšířením a s vlastní konfigurací, takže vaše běžné nastavení zůstane nedotčeno. Zvolte **Nástroje > Say Hello**; příkaz ze šablony má podobný název.

Bez IDE sestavte projekt a spusťte OpenDevelop s výstupní složkou:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Ve Windows a Linuxu použijte cestu k vlastnímu OpenDevelopu.

## Když něco nefunguje {#if-something-does-not-work}

| Příznak | Příčina |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop není ve výchozím umístění. Nastavte `OPENDEVELOP_APP_PATH` na jeho spustitelný soubor. |
| Sestavení najde OpenDevelop, ale ne `OpenDevelop.Extensibility` | Tento OpenDevelop je příliš starý. Nainstalujte verzi 6.0.0 nebo novější. |
| Příkaz v nabídce chybí | Třída nemá atribut `[Contribution]`, nebo její konfigurace nemá umístění. |

## Další kroky {#next}

Přečtěte si [Jak rozšíření fungují](concepts.md) a potom příručku k části, kterou potřebujete.
