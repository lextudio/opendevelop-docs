# Řešení potíží

Najděte příznak a potom použijte odkaz. Každá položka popisuje něco, co se v dnešním OpenDevelopu stává.

## Sestavení se nespustí nebo hned selže {#the-build-does-not-start-or-it-fails-at-once}

- **Řešení je v omezeném režimu.** Řešení, kterému OpenDevelop nedůvěřuje, lze číst a upravovat, ale ne sestavit, spustit, ladit ani testovat. Příkazem **Nástroje > Důvěryhodnost pracovního prostoru** označte jeho složku jako důvěryhodnou. Viz [Váš první projekt](first-project.md#open-a-project-you-already-have).
- **Projekt potřebuje novější .NET.** Sestavení používá sadu SDK vybranou v části **Nástroje > Možnosti > Obecné > .NET SDK**. Pokud projekt cílí na verzi .NET, kterou tato sada SDK nepodporuje, vyberte jinou sadu SDK nebo zvolte **Přidat vlastní cestu** a určete sadu ve složce. Viz [Instalace OpenDevelopu](installation.md#choose-the-net-sdk) a [Sestavování](building.md).
- **Soubor projektu je starého typu.** OpenDevelop podporuje jen projekty ve stylu SDK. Viz [jak rozpoznat a převést starý projekt](projects.md#sdk-style).

## Sestavení se zastaví s chybou MSB3086 a al.exe {#al-exe}

Ve Windows se může při použití [MSBuild sady Visual Studio](installation.md#build-tools) projekt se zdroji ve druhém jazyce, například `Strings.de.resx`, zastavit s chybou `MSB3086: Task could not find al.exe`. Nástroj `al.exe` patří k nástrojům .NET Framework SDK. Totéž se stane s MSBuild mimo OpenDevelop. Udělejte jednu z těchto věcí:

- Nainstalujte nástroje .NET Framework SDK pomocí instalačního programu Visual Studio.
- Přidejte do souboru projektu následující. Sada .NET SDK pak tyto soubory zapíše sama, bez `al.exe`:

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## První sestavení trvá dlouho {#the-first-build-takes-a-long-time}

První sestavení projektu stáhne jeho balíčky NuGet, což může trvat několik minut. Projekt, který používá OpenAvalon, stáhne i ten. Další sestavení jsou rychlá. Viz [Sestavování](building.md#packages).

## Editor označuje chyby, které sestavení nehlásí {#the-editor-marks-errors-that-the-build-does-not-have}

Před prvním sestavením může editor označit typy a další názvy, které zatím nenašel. Sestavení stáhne balíčky a vytvoří chybějící kód a označení potom zmizí. Sestavte řešení. Viz [Váš první program s OpenAvalonem](../ui-framework/first-program.md).

## Návrhové zobrazení je prázdné nebo oznamuje, že nemůže vykreslovat {#the-design-view-is-empty-or-says-it-cannot-draw}

- **Program, který ještě nebyl sestaven, nemá co zobrazit.** Nejdřív sestavte řešení. Viz [Vizuální návrháři](designers.md).
- **V macOS a Linuxu nelze vykreslit program, který používá WPF od Microsoftu.** Návrhové zobrazení to oznámí. Převeďte projekt na OpenAvalon. Viz [Migrace programu WPF nebo Windows Forms](../ui-framework/migrating.md).
- **Projekt používá novější OpenAvalon než IDE.** Návrhové zobrazení vás potom požádá, abyste OpenDevelop aktualizovali. Sestavení a spuštění programu dál fungují. Viz [Aktualizace](installation.md#updates).
- **Formulář Windows Forms zobrazuje místo ovládacích prvků rámečky.** Na pomalém počítači může první formulář, který otevřete po spuštění IDE, v projektu používajícím OpenAvalon zůstat jako drátový model. Návrh formulář sám vykreslí, jakmile bude jeho obraz připraven. Vašeho kódu se to netýká.

## Okno se zprávou zůstává v Linuxu na obrazovce {#message-box-stays}

V X11 může okno se zprávou nad dialogem zůstat viditelné i po volbě **OK**, dokud se neotevře další okno. Už nic nedělá a nic se neztratí. Je to známé omezení OpenDevelopu 6.0.1.

## Okna v Linuxu s Waylandem blikají nebo zůstávají černá {#wayland}

Od verze 6.0.1 se okna ve Waylandu zobrazují novým způsobem, vyzkoušeným jen v GNOME s ovladači Mesa. Pokud okna blikají, zůstávají černá nebo se přestanou překreslovat, spusťte OpenDevelop takto a [napište nám](https://github.com/lextudio/OpenDevelop/issues), jaký máte ovladač a desktopové prostředí:

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Ve Waylandu tlačítko **Živý vizuální strom** na odznaku Hot Reload nepřenese OpenDevelop do popředí. Přepněte do jeho okna sami.

## Nabídka nebo klávesa se v GNOME chová podivně {#gnome}

- Otevřená nabídka zůstane po kliknutí na plochu otevřená. Zavřete ji klávesou Escape.
- GNOME používá Ctrl+Alt+F10 pro sebe. Pro příkaz **Vynutit spuštění ke kurzoru** zvolte jinou klávesu v části **Nástroje > Možnosti > Obecné > Klávesnice**.

## Panel Testy jednotek nezobrazuje žádné testy nebo je nemůže spustit {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

Panel spouští testy jen přes Microsoft.Testing.Platform. Projekt vytvořený ze šablony .NET 10 pro xUnit, MSTest nebo NUnit používá starší spouštěč VSTest. Viz [Použití platformy Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform).

## Program se na zarážce nikdy nezastaví {#a-breakpoint-is-never-hit}

Sestavte konfiguraci Debug, a pokud se kód od posledního sestavení změnil, sestavte ho znovu. Viz [Ladění](debugging.md#if-a-breakpoint-is-not-hit).

## V souboru chybí návrhy nebo barvy {#no-suggestions-or-no-colors-in-a-file}

Jazyk souboru se rozpoznává podle přípony. Nejdřív zkontrolujte ji. Řešení v omezeném režimu má jen základní obarvení. Viz [Písma, barvy a motivy](appearance.md) a [HTML IntelliSense](html-intellisense.md).

<a id="known-problems-in-60-rc2"></a>

## Pokud nic nepomohlo {#still-stuck}

Založte problém (issue) na [GitHubu](https://github.com/lextudio/OpenDevelop/issues). Uveďte, kterou verzi používáte (najdete ji v části **Nápověda > O aplikaci**), jaký máte operační systém a co jste dělali. Vítány jsou tam i otázky a nápady.
