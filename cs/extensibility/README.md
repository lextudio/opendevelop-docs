# Rozšiřitelnost

Dokumentace a ukázky k `OpenDevelop.Extensibility`, rozhraní API pro psaní doplňků pro [OpenDevelop](https://github.com/lextudio/OpenDevelop).

Rozhraní API je celé asynchronní a rozšíření ve výchozím nastavení běží ve vlastním procesu, takže nemůže IDE shodit ani zablokovat. Jeho návrh vychází z modelu VisualStudio.Extensibility od Microsoftu, ale jde o samostatné rozhraní API: rozdíly vysvětluje stránka [Přicházíte z Visual Studia](from-visual-studio.md).

Rozhraní API je dostupné od verze OpenDevelop 6.0.0. Tato verze také označuje jako zastaralé rozhraní API stromu AddIn zděděné po SharpDevelopu (`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` a další). Pokud takový doplněk máte, přečtěte si [Přechod z rozhraní API stromu AddIn](from-addin-tree.md).

## Příručky {#guides}

### Kurz {#tutorial}

- [Začínáme](getting-started.md): vytvořte, spusťte a laďte své první rozšíření.

### Návody {#how-to-guides}

- [Příkazy](commands.md): nabídky, panely nástrojů, zkratky a kontext.
- [Řešení a jeho projekty](projects.md): čtěte a měňte řešení, sestavujte a spouštějte.
- [Editor a dokumenty](editor.md): čtěte a měňte text.
- [Okna nástrojů a dialogová okna](tool-windows.md): zobrazte vlastní uživatelské rozhraní.
- [Nastavení](settings.md): možnosti, které OpenDevelop ukládá a zobrazuje za vás.
- [Balení a publikování](publishing.md): vydejte balíček `.odaddin`.
- [Přechod z rozhraní API stromu AddIn](from-addin-tree.md): přeneste stávající doplněk pro SharpDevelop nebo OpenDevelop.
- [Přicházíte z Visual Studia](from-visual-studio.md): názvy a rozdíly.

### Vysvětlení {#explanation}

- [Jak rozšíření fungují](concepts.md): příspěvky, procesy, snímky a omezení.

### Referenční informace {#reference}

[Referenční dokumentace rozhraní API](../../extensibility/reference/README.md) uvádí všechny veřejné typy. Pokrývá také oblasti, které zatím nemají příručku, například jazykové servery, vizualizéry ladicího programu, okraje editoru, CodeLens, vlastní editory a dotazy na projekty.

## Ukázky {#samples}

| Ukázka | Ukazuje |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | Příkaz v nabídce Nástroje, výzvu a nastavení |
| [InsertGuid](../../extensibility/samples/InsertGuid) | Úpravy aktivního dokumentu, zkratku a omezení povolení |
| [WordCount](../../extensibility/samples/WordCount) | Okno nástrojů s datovým kontextem a tlačítkem |

Sestavte je proti nainstalovanému OpenDevelopu se sadou .NET 11 SDK:

```bash
dotnet build extensibility/samples/Samples.slnx
```

Pokud OpenDevelop není ve výchozím umístění, nastavte nejdřív `OPENDEVELOP_APP_PATH` na jeho spustitelný soubor.
