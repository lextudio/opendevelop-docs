# OpenAvalon

[OpenAvalon](/cs/openavalon/) je open-source distribuce WPF a Windows Forms, kterou udržuje LeXtudio. Přináší známý programovací model na desktop, mobilní zařízení a do prohlížeče. OpenDevelop používá OpenAvalon a jiné aplikace ho mohou používat bez OpenDevelopu. Balíčky jsou verze Preview a kompatibilita závisí na aplikaci a platformě.

OpenAvalon spojuje kód tří open-source projektů, jejichž autorem je Wiesław Šoltés, LibreWPF, LibreWinForms a ProGPU, a přidává naši vlastní návrhovou práci a opravy. Za tyto projekty jsme vděční: přebíráme z nich novou práci a nabízíme jim zpět své změny. Balíčky se jmenují `OpenAvalon.*` a hodí se k sobě, takže váš program odkazuje jen na ně.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Spusťte program WPF nebo Windows Forms v každém systému](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Jak se vykresluje text {#how-text-is-drawn}

Rozložení a polohy glyfů pocházejí z vlastního grafického enginu OpenAvalon, takže se řádky ve všech režimech lámou na stejných místech. Liší se jen pixely glyfů. Mohou pocházet z rasterizéru systému, a pak vypadají jako text ostatních programů tam, nebo z vlastního rasterizéru OpenAvalon (ProGPU), a pak vypadají na všech systémech stejně.

Ve Windows se to týká oken, která kreslí vlastní vykreslovací modul OpenAvalon, což je režim, který se musí zapnout. Běžná okna WPF tam používají vykreslovací modul WPF.

| Systém | Režim | K čemu se hodí | Omezení | Jak ho získat |
|---|---|---|---|---|
| Windows | **ClearType** přes DirectWrite: červená, zelená a modrá se pokrývají zvlášť | Nejostřejší text na běžných LCD obrazovkách při 100 % a to, co programy WPF obvykle ukazují | Potřebuje neprůhledné okno. Při zvětšení textu jsou vidět barevné okraje, i na snímcích obrazovky | Výchozí, pokud je ClearType ve Windows zapnutý; `UseClearType` = `true` |
| Windows | **Odstíny šedé** přes DirectWrite: jedno pokrytí pro každý pixel | Bez barevných okrajů. Správné i na průhledných oknech a v mezipaměťových vrstvách. Vzhled WinUI | O něco měkčí než ClearType při 100 % | Výchozí, pokud je ClearType ve Windows vypnutý; `UseClearType` = `false` |
| macOS | **Core Text** s vyhlazováním písem: jedno pokrytí pro každý pixel | Blízké nativním programům pro Mac, s poněkud silnějšími tahy. Bez barevných okrajů. Zvládá variabilní písma | Vypadá jinak než stejný program na jiných systémech | `UseNativeGlyphRasterization` = `true` |
| Linux, 64bitový | **FreeType** bez hintingu, tahy mírně zesílené | Blízké ostatním programům v Linuxu | Potřebuje `libfreetype.so.6`. Variabilní písma kreslí OpenAvalon | `UseNativeGlyphRasterization` = `true` |
| Všechny | **Vlastní režim OpenAvalon** | Stejný vzhled na všech systémech | Vypadá jinak než ostatní programy systému | Výchozí v macOS a Linuxu; ve Windows `UseNativeGlyphRasterization` = `false`. Zatím jediný režim na iPadu, Androidu a v prohlížeči |

Který zvolit:

- Ve Windows pro běžný desktopový program **nic nenastavujte**. **Zvolte odstíny šedé** tam pro průhledná okna nebo když z programu pořizujete obrázky.
- **Zapněte rasterizér systému** v macOS a Linuxu, když má váš program vypadat jako ostatní programy tam. OpenDevelop to dělá na obou; v macOS to v jeho možnostech vypne **Vykreslovat text způsobem macOS**.
- **Zvolte vlastní režim OpenAvalon**, když musí vypadat všude stejně.

### Nastavení režimu {#set-the-text-mode}

V souboru projektu:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

Nebo v kódu pomocí třídy `System.Windows.Media.ProGPU.ProGpuWpfTextRendering`:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` se nastavuje stejnými dvěma způsoby. Změna se projeví při příštím vykreslení okna.

### Kdy převezme jiný režim {#when-another-mode-takes-over}

- Kde ClearType nemůže fungovat, kreslí se text v odstínech šedé. `UseClearType` mimo Windows nic nemění a text, který tam o ClearType požádá, kreslí OpenAvalon sám.
- OpenAvalon kreslí glyfy, které rasterizér systému nekreslí: otočený text ve Windows a v macOS a Linuxu barevné glyfy a velikosti pod 6 nebo nad 48 fyzických pixelů.
- `TextOptions.TextRenderingMode` na elementu má přednost před nastavením.
- Proměnná prostředí `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` vypne rasterizér systému na všech systémech. Použijte ji k porovnání.

Ve Windows vývojáři porovnali režimy s DirectWrite s písmem Inter od 12 do 24 pixelů na stupnici od 0 do 255: ClearType se liší nejvýše o 4, odstíny šedé nejvýše o 2 a vlastní kreslení OpenAvalon v průměru o 13 až 36.

Tento oddíl popisuje OpenAvalon 12.0.0-preview.242. Sestavil jsem program s oběma nastaveními v macOS, ale režimy jsem na jednotlivých systémech neporovnával. Dostupnost písem a metody vstupu se liší podle platformy. Nastavení textu v OpenDevelopu popisuje oddíl [Písma, barvy a motivy](/cs/manual/appearance#editor-font).

## WPF a Windows Forms v jednom programu {#wpf-and-windows-forms-in-one-program}

Program může používat oba frameworky a repozitář má jeho ukázku (`WpfWinFormsHello`). Sdílejí část zásobníku pod sebou, ale zatím ne celý:

| Vrstva | Stav |
|---|---|
| Text a vykreslování | Sdíleno: oba frameworky kreslí přes `OpenAvalon.Rendering` a `OpenAvalon.Text` (písma, tvarování, rasterizace glyfů, formátovaný text) |
| Metoda vstupu a dialogy pro soubory | Sdíleno: jedna kopie kódu slouží WPF i Windows Forms |
| WebView2 | Sdíleno: ovládací prvky WPF a Windows Forms stojí na stejném jádru WebView2 |
| Přístupnost v macOS | Sdíleno: jeden most k nativním rozhraním API pro přístupnost slouží oběma |
| Sestavení modulu runtime | Sdíleno: jedna kopie `System.Private.Windows.Core` a Accessibility |
| Schránka a přetahování s jinými programy | Sdíleno od 12.0.0-preview.225. Ve Windows si WPF ponechává vlastní kód schránky |
| Okna a vyskakovací okna, monitory, dialogy zpráv, barev a písem | Zatím nesdíleno: každý framework má vlastní |
| `WindowsFormsHost` (Windows Forms uvnitř WPF) | Funguje v macOS a Linuxu (arm64, Wayland a X11). Ve Windows se hostovaný formulář zobrazí v okně WPF; vstup, fokus a změna velikosti uvnitř něj ověřeny nebyly |

Toto jsem přečetl z tabulky podpory v repozitáři a ukázky jsem pro tuto stránku nespouštěl. „Formátovaný text je sdílený“ je návrh textového zásobníku; samostatně jsem to neověřoval.

## Denně používaný velkým programem {#used-every-day-by-a-large-program}

OpenDevelop je velký program WPF: IDE s dokováním, editorem kódu, návrháři, terminálem, ladicím programem a mnoha okny nástrojů. Běží na OpenAvalon ve Windows, macOS a Linuxu a jeho vlastní testy spouštějí skutečné IDE a ovládají ho: ve Windows a Linuxu běží v průběžné integraci a v macOS na vlastním Macu vývojáře. Problém v rozložení, vstupu, textu, vyskakovacích oknech nebo oknech se tak nejdřív projeví v OpenDevelopu a opraví se v OpenAvalon. To je víc použití, než dostávají vlastní ukázky frameworku. Nenahrazuje to testování vašeho programu na každém cíli.

## Co OpenAvalon poskytuje {#what-openavalon-provides}

Kromě spouštění programů WPF a Windows Forms na desktopu OpenAvalon poskytuje:

| Funkce | Co vám dá | Stav |
|---|---|---|
| Generátor zdrojového kódu XAML | Kompiluje XAML do kódu, s typovanými cestami vazeb, pokud je zadán datový typ | Spuštěno ve Windows, macOS, Linuxu, iOS a Androidu |
| C#, Visual Basic i F# stejně | SDK dává všem třem spouštěcí kód. Generátor zdrojového kódu XAML podporuje Visual Basic stejným generátorem, který zapisuje Visual Basic, a F# pomocí nástroje MSBuild. Cesta pro F# nemá výrazy C# ani hot reload | Ukázky pro F# a pro Visual Basic s generátorem i se zkompilovaným XAML (BAML) otevřou své okno v macOS, Windows a Linuxu (x64 a ARM64). Správnost vykreslení byla ověřena jen v macOS |
| NativeAOT | Zkompilovaný XAML s nativním publikováním pro podporované cesty aplikace | Prototyp v macOS na čipu Apple; na iOS byla aplikace zkompilována předem a spuštěna na simulátoru a jednom iPadu; jinde je v plánu. Ne každá funkce WPF funguje s ořezáváním (trimming) nebo AOT |
| Mobilní zařízení | Hlavní projekty pro iOS a Android, které spouštějí sdílenou aplikaci | Běhy proběhly na simulátoru iOS a emulátoru Androidu, takže pro telefony jde o verzi Preview. Plynulost snímků na zařízení s Androidem a podepsané sestavení pro obchod vyzkoušeny nebyly |
| Prohlížeč | Hlavní projekt pro prohlížeč: stejné zobrazení WPF na plátně WebGPU ve WebAssembly, na .NET 11, s Mono AOT pro publikování. Vstup, schránka, dotyk, kurzor myši a metody vstupu (přes TextCore) se předávají ze stránky | Verze Preview. Nemá přístupnost, webové zobrazení, tisk, dialogy pro soubory ani Windows Forms. Vyzkoušeno v Chromiu a Safari v macOS a v Safari na iPhonu (první snímek asi po 12 sekundách s Mono AOT a Brotli). Potřebuje úlohu `wasm-tools` a prohlížeč s WebGPU a WebAssembly exnref (Chrome 137 nebo novější). Nevyzkoušeno: Firefox, skutečný telefon s Androidem a desktopový Linux s GPU. Prohlížeč nemá systémová písma, takže aplikace pro čínštinu, japonštinu nebo korejštinu poskytuje vlastní písmo |
| Webový obsah | Ovládací prvek `WebBrowser` s webovým zobrazením systému | Funguje v macOS, iOS a Androidu; v Linuxu ne. Nemá `Document` a jeho stránka leží nad vším ostatním, co WPF kreslí v okně |
| WebView2 | Rozhraní WebView2 API v oborech názvů Microsoftu jako `OpenAvalon.Web.WebView2.*` (Core, WPF, Windows Forms) nad webovým zobrazením systému. Je to podmnožina API od Microsoftu (37 ze 127 typů jádra), takže se kód zkompiluje beze změny jen tehdy, když používá tuto podmnožinu. Na něm běží `WebBrowser` pro WPF i Windows Forms | Od preview.199: macOS, simulátor iOS, emulátor Androidu a Windows (x64 a ARM64), s cookies, hostitelskými objekty, oprávněními, stahováním a novými okny. Ve Windows prošla ukázka WPF 40 ze 42 kontrol; dvě neúspěšné se týkají stahování, které je zahrnuto, ale není plně ověřeno. Ovládací prvek Windows Forms ve Windows vyzkoušen nebyl. Pro Linux ani prohlížeč žádný backend není |
| Schránka a přetahování | Text, HTML, RTF, obrázky, soubory a vlastní formáty, vyměňované s jinými programy, pro WPF a Windows Forms | Od 12.0.0-preview.225 ve Windows, macOS a Linuxu. Přetahování z jiných programů a do nich nefunguje na telefonech a v prohlížeči. Omezení uvádějí [poznámky OpenAvalon](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md). Vyzkoušeno ve Windows s programem WPF a Windows Forms: vložení obrázku z nástroje Výstřižky a přetažení souboru z Průzkumníka souborů. Ostatní formáty, přetahování z programu, macOS a Linux vyzkoušeny nebyly |
| Tisk ve WPF | CUPS v macOS a Linuxu, systémová tisková obrazovka na iOS a Androidu | Spuštěno na těchto systémech. Windows Forms tiskne jen ve Windows |
| Přístupnost | Mosty platforem od automatizačních partnerů (automation peers) WPF k nativním rozhraním API pro přístupnost | Částečná ve Windows, macOS, iOS a Androidu a chybí v Linuxu a v prohlížeči. Žádná čtečka obrazovky ji zatím neověřila. Testujte s asistenční technologií, kterou podporujete |
| `WindowsFormsHost` | Hostování Windows Forms uvnitř WPF | Funguje v macOS a Linuxu (arm64). Ve Windows se hostovaný formulář zobrazí; vstup, fokus a změna velikosti ověřeny nebyly |

Aktuální ukázky a jejich testované konfigurace najdete v [repozitáři OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples).

## Získání balíčků {#get-the-packages}

Stránka [Použití balíčků OpenAvalon](use-openavalon.md) vysvětluje zdroj balíčků, verzi SDK a generátor zdrojového kódu XAML.

## Nahlášení problému {#report-a-problem}

Otevřete issue v [OpenDevelopu](https://github.com/lextudio/OpenDevelop/issues/new/choose). Uveďte verzi balíčku, operační systém a architekturu a malý program, který problém reprodukuje.
