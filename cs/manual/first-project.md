---
description: Vytvořte, sestavte a spusťte v OpenDevelopu svou první konzolovou aplikaci v C# a otevřete projekt, který už máte.
---

# Váš první projekt

Na této stránce vytvoříte konzolovou aplikaci, sestavíte ji a spustíte.

Týká se verze, kterou si nainstalujete. [Webová verze](web.md) umí spouštět méně typů projektů a má [vlastní postup](web.md#make-a-project).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Otevřete projekt, který už máte](walkthroughs/open-existing-project.md), [Naučte se C#](walkthroughs/learn-csharp.md), [Váš první konzolový program](walkthroughs/first-console-program.md), [Naučte se Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Vytvoření projektu {#create-the-project}

1. Vyberte **Soubor > Nový > Řešení**. Otevře se okno Nový projekt. Naplnění seznamu šablon může chvíli trvat.
2. Do vyhledávacího pole napište `console`, vyberte **Konzolová aplikace** (Console App) a zvolte **Další**. Šablony pocházejí ze sady .NET SDK, takže v seznamu jsou i šablony, které jste nainstalovali příkazem `dotnet new install`.
3. Zadejte název projektu `HelloWorld` a vyberte umístění. Řešení dostane stejný název, pokud ho nezměníte.
4. Možnost **Vytvořit adresář pro řešení** nechte zaškrtnutou a zvolte **Vytvořit**.

OpenDevelop vytvoří soubor řešení `HelloWorld.slnx` a složku projektu a řešení otevře. Panel **Projekty** zobrazí jeho obsah a v editoru se otevře soubor `Program.cs`. Pokud se neotevře, klikněte na něj v panelu dvakrát; v konečné verzi tento krok vyzkoušen nebyl.

![Nové řešení v panelu Projekty a soubor Program.cs v editoru](../../manual/images/first-project.png)

Šablona může mít vlastní možnosti, například cílovou architekturu. Najdete je ve druhém kroku okna vedle názvu. Oba kroky popisuje stránka [Typy projektů a jazyky](templates.md).

## Sestavení a spuštění {#build-and-run}

1. Vyberte **Sestavení > Sestavit řešení** nebo stiskněte Ctrl+Shift+B (v macOS Cmd+Shift+B). Panel **Výstup** ukazuje, co se při sestavování děje. Chyby nalezené v kódu uvádí panel **Seznam chyb**; dvojitým kliknutím na chybu na ni přejdete.
2. Vyberte **Ladění > Spustit bez ladění** nebo stiskněte Ctrl+F5 (v macOS Alt+F5). Program se spustí.
3. Chcete-li ho spustit v ladicím programu, stiskněte F5. Co v něm můžete dělat, ukazuje stránka [Ladění](debugging.md).

## Otevření projektu, který už máte {#open-a-project-you-already-have}

Zvolte **Soubor > Otevřít > Projekt/řešení** a vyberte soubor řešení nebo projektu. Projekty musí být [ve stylu SDK](projects.md#sdk-style); starší nejdřív převeďte.

Pokud složku OpenDevelop ještě nezná, nejdřív se zeptá, zda jí důvěřujete. Sestavení projektu, otevření návrháře nebo spuštění analyzátoru může provést kód z této složky, proto zvolte **Důvěřovat složce** jen tehdy, když víte, odkud pochází. Jinak zvolte **Omezený režim**: soubory můžete číst a upravovat se základním obarvením, ale nemůžete je sestavit, spustit, ladit ani testovat.

Příkaz **Nástroje > Důvěryhodnost pracovního prostoru** zobrazí složky, kterým důvěřujete, a umožní označit otevřenou složku jako důvěryhodnou nebo jí důvěru odebrat.

Řešení, které v OpenDevelopu vytvoříte, je důvěryhodné: při zkoušce byl konzolový projekt vytvořen a hned sestaven.

## Přidání do řešení {#add-to-the-solution}

- Nový soubor nebo složka: klikněte pravým tlačítkem na projekt v panelu **Projekty** a použijte nabídku **Přidat**.
- Další projekt: klikněte pravým tlačítkem na řešení a zvolte **Přidat**.
- Balíček NuGet: zvolte **Projekt > Spravovat balíčky**.

Pokud řešení obsahuje několik projektů, které lze spustit, vyberte v panelu **Projekty** ten, který se má spouštět, a zvolte **Projekt > Nastavit jako spouštěný projekt**.
