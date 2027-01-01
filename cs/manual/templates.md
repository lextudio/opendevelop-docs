# Typy projektů a jazyky

**Soubor > Nový > Řešení** otevře okno Nový projekt. Jeho šablony pocházejí ze sady .NET SDK vybrané v **Nástroje > Možnosti > Obecné > .NET SDK**, takže seznam je ten, který pro tuto sadu SDK zobrazí `dotnet new list`. Objeví se i šablony, které přidáte pomocí `dotnet new install`.

Okno má dva kroky: nejdřív zvolíte šablonu a potom pojmenujete a nastavíte projekt. Tato stránka popisuje okno OpenDevelopu 6.0 v macOS. Starší verze měly jedinou stránku.

## Krok 1: volba šablony {#step-1-choose-a-template}

![První krok okna Nový projekt s hledáním zúženým na Console App](../../manual/images/new-project.png)

Každá šablona je uvedena se svou ikonou, popisem a řádkem s jazyky a štítky, například `C# · F# · VB · Common · Console`. Řádek pod seznamem říká, kolik šablon se zobrazuje.

- **Pole hledání.** Napište část názvu, krátký název, popis nebo štítek, například `console` nebo `blazor`. Pole ukazuje zkratku Ctrl+E, kterou jsem nezkoušel. S `console` řádek hlásil „1 of 238 template(s) match.“ Když IDE běží v jiném jazyce, mají šablony ze sady SDK názvy v tomto jazyce, pokud je sada SDK má. Pole pak anglický název nenajde, ale krátký název, například `console`, `classlib`, `xunit` nebo `webapi`, stále ano.
- **Levá strana.** **Typ projektu** zúží seznam na jednu skupinu: **Konzola**, **Desktop**, **Web**, **Mobilní**, **Knihovna**, **Test**, **Cloud a služby**, **AI** nebo **Ostatní**. **Platforma** ho zúží na šablony pro **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Prohlížeč** nebo **Tizen**. **Všechny typy projektů** zobrazí všechno; na sestavení použitém pro tuto stránku to bylo 55 položek. Po vytvoření projektu položka **Nedávné** nahoře uvádí šablony, které jste použili. Okno si také pamatuje skupinu, kterou jste zvolili naposledy.
- **Pole jazyka.** Pole vedle pole hledání filtruje podle jazyka. Začíná na **Všechny jazyky**. Které volby nabízí, jsem nemohl ověřit, protože testovací nástroj neumí číst jeho otevřený seznam.

Vyberte šablonu a zvolte **Další**.

## Krok 2: nastavení projektu {#step-2-set-up-the-project}

![Druhý krok okna Nový projekt pro Console App](../../manual/images/new-project-configure.png)

Nadpis uvádí šablonu a její jazyk, například „Configure your new project: Console App (C#)“.

1. Zadejte **Název projektu** a zkontrolujte **Umístění**, zejména poprvé. **Název řešení** se řídí názvem projektu, dokud ho nezměníte. Řádek dole, **Create in**, ukazuje složku, která se vytvoří.
2. Ponechte vybrané **Vytvořit adresář pro řešení**, aby se soubor řešení umístil do vlastní složky.
3. **Jazyk** zobrazuje jazyk šablony s verzí .NET, například `C# (.NET 10)`.
4. V případě potřeby nastavte **Možnosti šablony**. Jsou to možnosti samotné šablony. Console App například nabízí **Framework**, **Target framework override**, **Language version**, **Skip restore**, **Do not use top-level statements** a **Enable native AOT publish**. **Další možnosti šablony (pokročilé)** přijímá libovolné další volby, jak byste je napsali za `dotnet new`.
5. Zvolte **Vytvořit**. S prázdným názvem projektu je tlačítko neaktivní. **Zpět** vrátí k prvnímu kroku.

Když jsem zvolil **Vytvořit**, OpenDevelop zapsal `HelloWorld.slnx` a složku projektu. Než otevřel řešení, zeptal se, zda složce důvěřuji; viz [Váš první projekt](first-project.md#open-a-project-you-already-have).

## Projekty, které nejsou pro .NET {#folder-projects}

Od verze 6.0.1 může okno Nový projekt vytvořit i projekt, který řešení nemůže obsahovat, například projekt Lazarus. OpenDevelop sám takovou šablonu nemá; pochází z rozšíření, nebo jste ji přidali pomocí `dotnet new install`.

U takové šablony OpenDevelop nezapisuje žádné řešení a skryje pole řešení. Nový projekt se otevře jako složka, stejně jako při [otevření složky](projects.md#open-a-folder). Ponechte zaškrtnuté **Vytvořit adresář pro projekt**, aby byl projekt ve složce se svým názvem; bez zaškrtnutí se soubory uloží přímo do zvoleného umístění. Tyto šablony se nenabízejí, když přidáváte projekt do otevřeného řešení.

Pokud takovou šablonu píšete, přidejte do jejího `template.json` značku `"opens": "folder"`.

## Která šablona se k čemu hodí {#which-template-for-which-job}

| Chcete | Hledejte |
|---|---|
| Program příkazového řádku | **Console App** |
| Knihovnu pro sdílení kódu | **Class Library** |
| Desktopovou aplikaci pro Windows | **WPF Application** nebo **Windows Forms App**; viz [frameworky uživatelského rozhraní](../ui-framework/README.md) |
| Aplikaci WPF pro Windows, macOS a Linux | **WPF Application (OpenAvalon)**. Vyzkoušeno v macOS: sestaví se, spustí klávesou F5 a otevře v návrháři |
| Web nebo službu | Šablony **ASP.NET Core**, **Blazor Web App**, **Web API**, **Worker Service** |
| Testy | Testovací projekty **xUnit**, **MSTest** nebo **NUnit**; viz [Testování jednotek](unit-testing.md) |
| Aplikaci pro telefon nebo multiplatformní | **.NET MAUI**, **Avalonia**, **Uno Platform** |

Od verze 6.0.1 jsou v macOS a Linuxu šablony WPF a Windows Forms od Microsoftu na konci seznamu, jsou označeny **Jen Windows** a uvádějí šablonu OpenAvalon, která běží všude. Když tam takový projekt vytváříte, OpenDevelop se zeptá, zda přidat `EnableWindowsTargeting`, který projekt potřebuje, aby se sestavil mimo Windows. **Zrušit** se vrátí do okna.

Návrháře pro WPF a Windows Forms popisuje stránka [Vizuální návrháři](designers.md).
