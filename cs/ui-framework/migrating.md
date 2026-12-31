# Migrace programu WPF nebo Windows Forms

U mnoha programů je migrace na [OpenAvalon](openavalon.md) jeden řádek v souboru projektu. Tato stránka ji provádí v OpenDevelopu na dvou malých ukázkách. Obrázky jsou z macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Spusťte program WPF nebo Windows Forms v každém systému](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Než začnete {#before-you-start}

- Použijte OpenDevelop 6.0.0 nebo novější.
- Potvrďte (commit) svou práci, abyste se mohli vrátit.
- Soubor projektu musí být ve stylu SDK: jeho první řádek jmenuje `Sdk`. Starý projekt nejdřív [převeďte](../manual/projects.md#sdk-style) ve Windows.
- Projekt musí cílit na .NET 10 nebo .NET 11. Pokud cílí na .NET Framework nebo starší .NET, nejdřív ho ve Windows upgradujte a zkontrolujte, že stále funguje.
- Vyhledejte části uvedené v oddílu [Co vyžaduje další práci](#what-needs-more-work).

## WPF {#wpf}

Ukázka je [TipCalculator](../../ui-framework/samples/TipCalculator), okno s textovým polem, posuvníkem a datovou vazbou.

### 1. Otevření projektu {#1-open-the-project}

Zvolte **Soubor > Otevřít > Projekt/řešení** a vyberte `TipCalculator.csproj`. V macOS a Linuxu návrhové zobrazení `MainWindow.xaml` hlásí, že nemůže zobrazit projekt pro WPF od Microsoftu:

![Návrhové zobrazení hlásí, že projekt používá Microsoft WPF, který běží jen ve Windows](../../ui-framework/images/wpf-before.png)

**Sestavení > Sestavit řešení** tam také selže. Panel **Seznam chyb** hlásí, že projekt, který cílí na Windows, nelze na tomto operačním systému sestavit. Ve Windows funguje obojí.

### 2. Změna sady SDK {#2-change-the-sdk}

Klikněte pravým tlačítkem na projekt v panelu **Projekty** a zvolte **Upravit soubor projektu**. Změňte první řádek a nic jiného:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Soubor uložte. OpenDevelop projekt znovu načte.

![Soubor projektu s novým prvním řádkem a pod ním chyby z posledního sestavení](../../ui-framework/images/wpf-project-file.png)

Cílová architektura zůstává `net10.0-windows` a `UseWPF` také zůstává. Program přesto běží na všech systémech.

### 3. Sestavení a pohled na okno {#3-build-and-look-at-the-window}

Zvolte **Sestavení > Sestavit řešení**. První sestavení stáhne OpenAvalon. Návrhové zobrazení `MainWindow.xaml` pak ukáže okno a řádek pod ním jmenuje OpenAvalon:

![Návrhové zobrazení ukazuje okno kalkulačky spropitného](../../ui-framework/images/wpf-after.png)

### 4. Spuštění {#4-run-it}

Zvolte **Ladění > Spustit bez ladění**. Soubory XAML a C# jsou stále stejné jako předtím.

## Windows Forms {#windows-forms}

Ukázka je [Notes](../../ui-framework/samples/Notes), formulář s textovým polem, tlačítkem a seznamem. Kroky jsou stejné a je to stejný řádek:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` a cílová architektura zůstávají, jak jsou.

Po sestavení ukazuje návrhové zobrazení formulář:

![Návrhové zobrazení ukazuje formulář programu s poznámkami](../../ui-framework/images/winforms-after.png)

## Řešení s několika projekty {#solutions-with-several-projects}

Verzi napište jednou, do souboru `global.json` ve složce řešení:

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

Projekty pak používají `Sdk="OpenAvalon.Sdk"` bez verze. Pokud už `global.json` máte, přidejte do něj část `msbuild-sdks`. Změňte každý projekt, který používá WPF nebo Windows Forms. Projekty, které nepoužívají ani jedno, zůstanou, jak jsou.

## Pokud editor stále zobrazuje chyby {#if-the-editor-still-shows-errors}

Sestavte řešení. Editor může označovat typy nové sady SDK a další názvy jako chyby, dokud sestavení nestáhne balíčky a nevytvoří chybějící kód.

## Co vyžaduje další práci {#what-needs-more-work}

Program, který se sestaví, ještě není hotový. Tyto části závisejí na Windows, proto je projděte jednu po druhé:

| Váš program používá | Co očekávat |
|---|---|
| Funkce Windows přes `DllImport`, popisovače oken (`HWND`) nebo COM | V macOS a Linuxu neexistují. Nahraďte je, nebo je volejte jen ve Windows. |
| `D3DImage`, Direct3D nebo nativní ovládací prvky uvnitř okna | Nepřenositelné. Naplánujte náhradu. |
| Tisk v programu WPF | V macOS a Linuxu používá CUPS. Otestujte ho s vlastními dokumenty. |
| Tisk v programu Windows Forms | Funguje jen ve Windows. Od 12.0.0-preview.225 se náhled tisku otevírá i v macOS a Linuxu, ale jeho tlačítko **Print** tam selže. |
| `NotifyIcon`, ikonu v oznamovací oblasti | Program v macOS a Linuxu běží, ale žádná ikona se tam nezobrazí. Nedělejte z ní jediný způsob, jak otevřít nebo zavřít okno. |
| `RenderTargetBitmap`, například k uložení okna jako obrázku | V malém programu v macOS fungovalo. Otestujte ho na ostatních systémech. |
| Čtečky obrazovky a další nástroje přístupnosti | Částečné ve Windows a macOS, v Linuxu zatím nic. |
| Knihovny jiných firem | Mnoho jich funguje beze změny. Otestujte každou, hlavně pokud sama volá Windows. |
| Cesty k souborům | Používejte `Path.Combine`. Názvy souborů ve většině linuxových systémů rozlišují velikost písmen. |

Stav jednotlivých částí uvádí oddíl [Co OpenAvalon poskytuje](openavalon.md#what-openavalon-provides).

Potom program otestujte na všech systémech, které chcete podporovat.

Pokud něco funguje s verzí od Microsoftu a zde ne, [otevřete prosím issue](README.md#getting-help) s malým programem, který to ukazuje.

Obě ukázky jsem vyzkoušel v testovací verzi 6.0.0 v macOS na čipu Apple prostřednictvím automatizace IDE: s .NET 11 se sestavily, otevřely v návrháři a spustily. S .NET 10 se sestavily a spustily. Bylo to s 12.0.0-preview.220. S 12.0.0-preview.242 jsem je jen sestavil. Windows a Linux jsem nezkoušel.
