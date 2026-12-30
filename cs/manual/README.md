# Uživatelská příručka OpenDevelopu

Tato příručka je určena lidem, kteří v OpenDevelopu píší programy. Popisuje verzi 6.0.0 ve Windows, macOS a Ubuntu, což jsou [podporované systémy](installation.md#supported-systems). Ostatní distribuce Linuxu jsou podporovány podle možností.

## Začněte zde {#start-here}

1. [Instalace OpenDevelopu](installation.md): stáhněte ho, spusťte a vyberte sadu .NET SDK.
2. [Váš první projekt](first-project.md): vytvořte, sestavte a spusťte konzolovou aplikaci.
3. [Projekty a řešení](projects.md): otevřete řešení, přidejte soubory a odkazy a vyberte spouštěný projekt.

Stránky níže jsou seskupeny podle toho, co potřebujete: kurzy učí na praktických příkladech, návody pomáhají s konkrétním úkolem a referenční stránky uvádějí fakta k vyhledání.

## Kurzy {#tutorials}

- [Váš první projekt](first-project.md): vytvořte, sestavte a spusťte konzolovou aplikaci.
- [Několik projektů v jednom řešení](../../manual/several-projects.md): přidejte knihovnu tříd, odkažte na ni a spusťte program.
- [Průvodci](walkthroughs.md): krátké návody pro C#, desktopové, webové a mobilní programy, ladění, Git, Chat a doplňky.

## Návody {#everyday-work}

### Příprava {#setting-up-the-ide}

- [Instalace OpenDevelopu](installation.md): stáhněte ho, spusťte a vyberte sadu .NET SDK.
- [OpenDevelop v prohlížeči](../../manual/web.md): používejte IDE v prohlížeči Chrome nebo Edge bez instalace (Preview) a zjistěte, kde jsou vaše soubory.
- [Umístění webové verze na vlastní server](../../manual/web-server.md): poskytujte ji z vlastní adresy.
- [Písma, barvy a motivy](../../manual/appearance.md): motiv IDE, písmo editoru a barvy kódu.
- [Okna, panely a rozložení](../../manual/windows.md): zobrazte a skryjte panely, uložte a použijte rozložení a zjistěte, kde jsou rozložení uložena.
- [Doplňky](../../manual/addins.md): instalujte, aktualizujte a odebírejte doplňky ve Správci doplňků.
- [Další doplňky (Preview)](../../manual/extra-addins.md): doplňky z repozitáře opendevelop-addins.
- [HTML IntelliSense](../../manual/html-intellisense.md): nainstalujte jazykový server pro soubory HTML.
- [Zvýrazňování a doplňování v souborech Dockerfile](../../manual/dockerfile.md): obarvěte soubory Dockerfile a nainstalujte jejich jazykový server.

### Psaní kódu {#write-code}

- [Projekty a řešení](projects.md): otevřete řešení, přidejte soubory a odkazy a vyberte spouštěný projekt.
- [Úpravy kódu](../../manual/editor.md): doplňování, navigace, hledání, refaktoring a formátování.
- [Záložky](../../manual/bookmarks.md): označte řádky a přecházejte mezi nimi.
- [Chat a doplňování kódu pomocí AI](../../manual/chat.md): pracujte s programovacím agentem, kterého si sami nainstalujete.
- [Překlad souborů .resx](../../manual/translator.md): upravujte překlady a kontrolujte je.
- [Společný překlad mnoha souborů](../../manual/translation-projects.md): jeden seznam se stejnými termíny pro všechny soubory aplikace.
- [Hledání](../../manual/search.md): najděte text v souborech a čtěte panel Výsledky hledání.
- [Balíčky NuGet](../../manual/packages.md): přidávejte, odebírejte a obnovujte balíčky projektu.
- [Textové šablony (T4)](../../manual/text-templates.md): spouštějte šablony `.tt`, které zapisují kód nebo text.
- [Vizuální návrháři](../../manual/designers.md): návrhové zobrazení souborů XAML a formulářů.
- [Projekty F#](../../manual/fsharp.md): co v F# funguje, pořadí souborů, skripty, testy a ladění.
- [Visual Basic a F# s WPF a Windows Forms](../../manual/vb-fsharp-desktop.md): šablony, návrhář a jedno omezení při sestavování.
- [Projekty C++](../../manual/cpp-projects.md): co nainstalovat ve Windows a co znamenají chybové zprávy.

### Sestavení, spuštění a testování {#build-run-and-test}

- [Sestavování](../../manual/building.md): příkazy pro sestavení, konfigurace, chyby a balíčky.
- [Chyby a úkoly](../../manual/problems.md): panely Seznam chyb a Seznam úkolů.
- [Ladění](debugging.md): zarážky, krokování, proměnné a spouštěcí profily.
- [Testování jednotek](../../manual/unit-testing.md): hledejte, spouštějte a laďte testy v panelu Testy jednotek.
- [Webové projekty](../../manual/web-projects.md): vytvářejte a spouštějte projekty ASP.NET Core: webové rozhraní API, Razor Pages, MVC, Blazor, gRPC.
- [Android SDK a emulátory](../../manual/android.md): správce sady Android SDK a správce zařízení.
- [Aplikace pro Android](../../manual/android-apps.md): sestavte aplikaci pro Android a spusťte ji v emulátoru, z příkazového řádku i pomocí ladění.
- [Aplikace pro iOS](../../manual/ios-apps.md): sestavte aplikaci pro iOS a spusťte ji v simulátoru, z příkazového řádku i pomocí ladění.
- [Publikování programu](../../manual/publishing.md): vytvořte obraz disku, balíček, aplikaci pro Android nebo složku pro webový server.
- [Čtení sestavení bez zdrojového kódu](../../manual/assemblies.md): otevřete soubor .dll nebo .exe jako projekt se soubory C# jen pro čtení.
- [OpenDevelop jako náhrada za ILSpy](../../manual/ilspy.md): hledání, analýza, metadata, IL, porovnávání a soubory PDB.

### Další nástroje {#other-tools}

- [Git](../../manual/git.md): zobrazte změněné soubory a řádky, vytvářejte commity, porovnávejte a čtěte historii.
- [GitHub](../../manual/github.md): přihlaste se a naklonujte a otevřete repozitář.
- [Terminál](../../manual/terminal.md): příkazový řádek uvnitř IDE.
- [C# Interactive a F# Interactive](../../manual/interactive.md): spouštějte kód hned při zadávání, bez projektu.
- [Google Cloud](../../manual/google-cloud.md): zobrazte služby a protokoly Cloud Run a nasazujte do Cloud Run pomocí `gcloud` (doplněk ve verzi Preview).
- [AWS Lambda](../../manual/aws-lambda.md): zobrazte funkce a protokoly Lambda a nasazujte do služby Lambda pomocí `dotnet lambda` (doplněk ve verzi Preview).
- [Azure Functions](../../manual/azure-functions.md): vytvářejte projekty Azure Functions a spouštějte je místně pomocí Core Tools (doplněk ve verzi Preview).

### Řešení problémů {#fix-problems}

- [Řešení potíží](troubleshooting.md): co dělat, když nefunguje sestavení, návrhář, testy nebo editor.

## Referenční informace {#reference}

- [Typy projektů a jazyky](../../manual/templates.md): okno Nový projekt a která šablona se k čemu hodí.
- [Klávesové zkratky](../../manual/shortcuts.md): zkratky z nabídek na jednom místě.
- [Okno Možnosti](../../manual/options.md): k čemu slouží jednotlivé stránky v části Nástroje > Možnosti, s odkazy na stránky, které je vysvětlují.
- [Úvodní stránka a nabídka Nápověda](start-page.md): znovu otevřete poslední řešení a prohlédněte si webové odkazy a okno O aplikaci.

## Vysvětlení {#explanation}

- [Modul runtime .NET a sada .NET SDK](../../manual/dotnet-sdks.md): který .NET spouští IDE a který sestavuje vaše projekty.
- [Proč se OpenDevelop ptá, zda složce důvěřujete](../../manual/workspace-trust.md): čemu Omezený režim brání a proč.
- [Jak kód získává barvy](../../manual/coloring.md): gramatika, jazyková služba a nastavení pro každou z nich.

## Napište stránku {#write-a-page}

Pokud některá stránka chybí nebo je chybná, přečtěte si [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Jak získat pomoc {#getting-help}

Otázky, nápady i hlášení chyb jsou vítány jako [problémy (issues) na GitHubu](https://github.com/lextudio/OpenDevelop/issues). Uveďte, kterou verzi používáte (najdete ji v části **Nápověda > O aplikaci**) a jaký máte operační systém.

## Konvence {#conventions}

**Sestavení > Sestavit řešení** znamená: otevřete nabídku **Sestavení** a zvolte **Sestavit řešení**. **Nástroje > Možnosti** otevře okno možností; názvy, které následují, označují kategorii a stránku v tomto okně.

Klávesové zkratky jsou uvedeny pro Windows a Linux. V macOS funguje místo klávesy Ctrl klávesa Command, takže Ctrl+S je také Command+S. Některé zkratky si macOS vyhrazuje pro sebe. Kteroukoli zkratku můžete změnit v části **Nástroje > Možnosti > Obecné > Klávesnice**.
