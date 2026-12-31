# Váš první program s OpenAvalon {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

Tato stránka vytvoří malé okno a spustí ho. Kroky jsou stejné ve Windows, macOS i Linuxu.

Potřebujete OpenDevelop 6.0.0 nebo novější a sadu .NET 10 SDK nebo novější; viz [Instalace OpenDevelopu](../manual/installation.md). Balíčky pocházejí z nuget.org, takže není potřeba nic dalšího nastavovat. Co je tento framework, říká stránka [OpenAvalon](openavalon.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Váš první program WPF](../manual/walkthroughs/first-wpf-program.md), [Zobrazte data v okně WPF](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Vytvoření projektu {#create-the-project}

1. Zvolte **Soubor > Nový > Řešení**.
2. Do pole hledání napište `openavalon` a vyberte C# **WPF Application** od OpenAvalon.
3. Zadejte název projektu `HelloWpf` a zvolte umístění.
4. Nastavte volbu **Framework** na verzi .NET, kterou máte.
5. Zvolte **Vytvořit**.

## Použití projektu Microsoft WPF místo toho {#switch-to-librewpf}

Druhá šablona **WPF Application** vytvoří projekt pro WPF od Microsoftu, který běží jen ve Windows. Jeden řádek to změní: klikněte pravým tlačítkem na projekt v panelu **Projekty**, zvolte **Upravit soubor projektu** a změňte první řádek z `<Project Sdk="Microsoft.NET.Sdk">` na:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Číslo za lomítkem je verze. Novější uvádí [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk). Víc o tom je na stránce [Migrace programu](migrating.md).

## Přidání textu {#add-some-text}

Otevřete `MainWindow.xaml` a nahraďte jeho poslední řádky, od `Title` dál, těmito:

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Sestavení a spuštění {#build-and-run}

1. Zvolte **Sestavení > Sestavit řešení**. První sestavení stáhne balíčky, což může trvat několik minut.
2. Vyberte kartu **Návrh** souboru `MainWindow.xaml`. Zobrazí okno s vaším textem:

   ![Návrhové zobrazení ukazuje okno s textem](../../ui-framework/images/first-program.png)

3. Zvolte **Ladění > Spustit bez ladění**. Okno se otevře.

Do prvního sestavení může editor označovat typy WPF a další názvy jako chyby. Sestavení stáhne balíčky a vytvoří chybějící kód a značky pak zmizí.

## Další kroky {#next-steps}

- [Migrujte program, který už máte](migrating.md).
- [Úpravy kódu](../manual/editor.md) a [ladění](../manual/debugging.md) fungují jako u každého jiného projektu.

Projekt z této šablony jsem vyzkoušel v testovací verzi 6.0.0 v macOS na čipu Apple s .NET 11 prostřednictvím automatizace IDE: otevřel se v návrháři a spustil. Projekt jsem vytvořil na příkazovém řádku, ne v dialogu. S OpenAvalon 12.0.0-preview.242 jsem ho v macOS jen sestavil. Ve Windows byl nový projekt sestaven a spuštěn s 12.0.0-preview.225. Linux jsem nezkoušel.
