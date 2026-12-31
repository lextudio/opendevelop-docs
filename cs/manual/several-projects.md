# Několik projektů v jednom řešení

Skutečný program často tvoří víc než jeden projekt: aplikace a knihovna tříd, kterou používá. Tato stránka právě to sestaví a spustí. Ostatní příkazy panelu **Projekty** popisuje stránka [Projekty a řešení](projects.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Pracujte s několika projekty](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Začněte aplikací {#start-with-the-app}

Vytvořte **Console App** s názvem `App` jako na stránce [Váš první projekt](first-project.md). Její řešení je `App.slnx`.

## Přidání knihovny tříd {#add-a-class-library}

Klikněte pravým tlačítkem na řešení v panelu **Projekty** a zvolte **Přidat > Nový projekt...** pro přidání druhého projektu, například **Knihovna tříd** s názvem `Lib`. **Přidat > Existující projekt...** přidá projekt, který už je na disku. Pro tuto stránku byla knihovna vytvořena mimo IDE a přidána do `App.slnx`; krok **Nový projekt** spuštěn nebyl.

Dejte knihovně třídu:

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Knihovna musí cílit na stejnou verzi .NET jako aplikace nebo na starší. Pokud cílí na novější, sestavení se zastaví s `NU1201: Project Lib is not compatible with net10.0`. Změňte `TargetFramework` v souboru projektu knihovny na verzi aplikace. Šablona konzolové aplikace nabízí .NET 10, pokud je nainstalován jeho modul runtime, a šablona Knihovna tříd může nabízet .NET 11, proto to zkontrolujte.

## Přidání odkazu {#add-the-reference}

1. Klikněte pravým tlačítkem na projekt `App` a zvolte **Přidat odkaz**, nebo ho vyberte a zvolte **Projekt > Přidat odkaz**.
2. V okně **Add Reference - App** karta **Projekty** uvádí ostatní projekty řešení. Zaškrtněte políčko u `Lib`.
3. Zvolte **Přidat**.

V `App.csproj` je nyní řádek `<ProjectReference Include="../Lib/Lib.csproj" />`. Karta **Procházet** místo toho přidá sestavení z disku. Pokud řešení nemá žádný další projekt, karta **Projekty** to uvede.

## Použití a spuštění {#use-it-and-run}

Nahraďte kód souboru `Program.cs`:

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

Zvolte **Sestavení > Sestavit řešení**. Sestavení vytvoří nejdřív `Lib` a potom `App`, protože `App` na ni odkazuje. Spusťte `App` pomocí **Ladění > Spustit bez ladění**. Program vypíše `Hello, OpenDevelop!`.

## Který projekt se spouští {#which-project-starts}

Spuštění a ladění spouští spouštěný projekt, zde `App`. Knihovnu spustit nelze. Jak změnit spouštěný projekt nebo spustit několik programů najednou, popisuje oddíl [Spouštěný projekt](projects.md#the-startup-project).
