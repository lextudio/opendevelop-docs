# OpenAvalon

[OpenAvalon](/nl/openavalon/) is een open-source distributie van WPF en Windows Forms, onderhouden door LeXtudio. Het brengt een vertrouwd programmeermodel naar desktop-, mobiele en browserdoelen. OpenDevelop gebruikt OpenAvalon, en andere toepassingen kunnen het zonder OpenDevelop gebruiken. Pakketten zijn previewreleases, en de compatibiliteit hangt af van de toepassing en het platform.

OpenAvalon brengt de code van drie open-source projecten van Wiesław Šoltés samen, LibreWPF, LibreWinForms en ProGPU, en voegt ons eigen ontwerpwerk en patches toe. We zijn dankbaar voor deze projecten: we nemen hun nieuwe werk over en bieden onze wijzigingen aan hen terug aan. De pakketten heten `OpenAvalon.*` en passen bij elkaar, dus uw programma verwijst alleen naar die pakketten.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Een WPF- of Windows Forms-programma op elk systeem uitvoeren](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Hoe tekst wordt getekend {#how-text-is-drawn}

De opmaak en de posities van glyphs komen van de eigen grafische engine van OpenAvalon, dus regels breken in elke modus op dezelfde plaatsen. Alleen de pixels van de glyphs verschillen. Ze kunnen van de rasterizer van het systeem komen en lijken dan op de tekst van andere programma’s daar, of van de eigen rasterizer van OpenAvalon (ProGPU), en zien er dan op elk systeem hetzelfde uit.

Op Windows gaat dit over vensters die de eigen renderer van OpenAvalon tekent, wat een optionele modus is. Gewone WPF-vensters gebruiken daar de eigen renderer van WPF.

| Systeem | Modus | Goed voor | Beperkingen | Hoe u die krijgt |
|---|---|---|---|---|
| Windows | **ClearType**, door DirectWrite: rood, groen en blauw worden apart afgedekt | De scherpste tekst op gewone LCD-schermen op 100 %, en wat WPF-programma’s normaal tonen | Heeft een ondoorzichtig venster nodig. Gekleurde randen zijn te zien wanneer de tekst wordt vergroot, ook in schermafbeeldingen | Standaard als ClearType in Windows aan staat; `UseClearType` = `true` |
| Windows | **Grayscale**, door DirectWrite: één dekking voor elke pixel | Geen gekleurde randen. Ook juist op transparante vensters en in gecachete lagen. De uitstraling van WinUI | Iets zachter dan ClearType op 100 % | Standaard als ClearType in Windows uit staat; `UseClearType` = `false` |
| macOS | **Core Text**, met lettertypevloeiend maken: één dekking voor elke pixel | Dicht bij native Mac-programma’s, met iets zwaardere stammen. Geen gekleurde randen. Verwerkt variabele lettertypen | Ziet er anders uit dan hetzelfde programma op andere systemen | `UseNativeGlyphRasterization` = `true` |
| Linux, 64-bits | **FreeType**, zonder hinting, stammen iets versterkt | Dicht bij andere Linux-programma’s | Heeft `libfreetype.so.6` nodig. Variabele lettertypen worden door OpenAvalon getekend | `UseNativeGlyphRasterization` = `true` |
| Alle | **De eigen van OpenAvalon** | Dezelfde uitstraling op elk systeem | Ziet er anders uit dan de andere programma’s van het systeem | Standaard op macOS en Linux; op Windows `UseNativeGlyphRasterization` = `false`. Tot nu toe de enige modus op iPad, Android en in de browser |

Welke u kiest:

- **Stel op Windows niets in** voor een normaal bureaubladprogramma. **Kies grayscale** daar voor transparante vensters of wanneer u afbeeldingen van uw programma maakt.
- **Schakel de rasterizer van het systeem in** voor macOS en Linux als uw programma daar op de andere moet lijken. OpenDevelop doet dat op beide; op macOS schakelt **Tekst tekenen op de macOS-manier** in de opties dit uit.
- **Kies de eigen van OpenAvalon** wanneer het overal hetzelfde moet uitzien.

### De modus instellen {#set-the-text-mode}

In het projectbestand:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

Of in code, met de klasse `System.Windows.Media.ProGPU.ProGpuWpfTextRendering`:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` wordt op dezelfde twee manieren ingesteld. Een wijziging is te zien wanneer het venster de volgende keer wordt getekend.

### Wanneer een andere modus het overneemt {#when-another-mode-takes-over}

- Waar ClearType niet kan werken, wordt de tekst in grijstinten getekend. `UseClearType` verandert buiten Windows niets, en tekst die daar om ClearType vraagt, wordt door OpenAvalon zelf getekend.
- OpenAvalon tekent de glyphs die de rasterizer van het systeem niet tekent: gedraaide tekst op Windows, en op macOS en Linux kleurenglyphs en groottes onder 6 of boven 48 fysieke pixels.
- `TextOptions.TextRenderingMode` op een element gaat voor de instellingen.
- De omgevingsvariabele `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` schakelt de rasterizer van het systeem op elk systeem uit. Gebruik haar om te vergelijken.

Op Windows hebben de ontwikkelaars de modi met DirectWrite vergeleken, met het lettertype Inter op 12 tot 24 pixels, op een schaal van 0 tot 255: ClearType verschilt hoogstens 4, grayscale hoogstens 2 en de eigen tekening van OpenAvalon gemiddeld 13 tot 36.

Deze sectie beschrijft OpenAvalon 12.0.0-preview.242. Ik heb een programma met beide instellingen op macOS gebouwd, maar de modi niet op elk systeem vergeleken. Beschikbaarheid van lettertypen en invoermethoden verschillen per platform. Zie [Lettertypen, kleuren en thema’s](/nl/manual/appearance#editor-font) voor de tekstinstellingen van OpenDevelop.

## WPF en Windows Forms in één programma {#wpf-and-windows-forms-in-one-program}

Een programma kan beide frameworks gebruiken, en de opslagplaats heeft daar een voorbeeld van (`WpfWinFormsHello`). Ze delen een deel van de stack eronder en nog niet alles:

| Laag | Staat |
|---|---|
| Tekst en rendering | Gedeeld: beide frameworks tekenen via `OpenAvalon.Rendering` en `OpenAvalon.Text` (lettertypen, vormgeving, rasterisatie van glyphs, opgemaakte tekst) |
| Invoermethode en bestandsdialoogvensters | Gedeeld: één exemplaar van de code bedient WPF en Windows Forms |
| WebView2 | Gedeeld: de besturingselementen van WPF en Windows Forms staan op dezelfde WebView2-kern |
| Toegankelijkheid op macOS | Gedeeld: één brug naar de native toegankelijkheids-API’s bedient beide |
| Runtime-assembly’s | Gedeeld: één exemplaar van `System.Private.Windows.Core` en Accessibility |
| Klembord, en slepen en neerzetten met andere programma’s | Gedeeld vanaf 12.0.0-preview.225. Op Windows houdt WPF eigen klembordcode |
| Vensters en pop-ups, monitors, bericht-, kleur- en lettertypedialoogvensters | Nog niet gedeeld: elk framework heeft eigen code |
| `WindowsFormsHost` (Windows Forms binnen WPF) | Werkt op macOS en Linux (arm64, Wayland en X11). Op Windows wordt het gehoste formulier in het WPF-venster getoond; invoer, focus en het wijzigen van de grootte daarbinnen zijn niet gecontroleerd |

Ik heb dit uit de ondersteuningsmatrix van de opslagplaats gehaald, en de voorbeelden voor deze pagina niet uitgevoerd. "Opgemaakte tekst wordt gedeeld" is het ontwerp van de tekststack; ik heb het niet apart gecontroleerd.

## Dagelijks gebruikt door een groot programma {#used-every-day-by-a-large-program}

OpenDevelop is een groot WPF-programma: een IDE met docking, een code-editor, designers, een terminal, een debugger en veel hulpvensters. Het draait op OpenAvalon op Windows, macOS en Linux, en de eigen tests ervan starten de echte IDE en besturen die: ze draaien op Windows en Linux in continue integratie en op macOS op de eigen Mac van de ontwikkelaar. Een probleem met opmaak, invoer, tekst, pop-ups of vensters komt daarom eerst in OpenDevelop aan het licht en wordt in OpenAvalon opgelost. Dat is meer gebruik dan de eigen voorbeelden van een framework krijgen. Het vervangt niet het testen van uw eigen programma op elk doel.

## Wat OpenAvalon biedt {#what-openavalon-provides}

Naast het uitvoeren van WPF- en Windows Forms-programma’s op de desktop biedt OpenAvalon:

| Functie | Wat ze u geeft | Staat |
|---|---|---|
| XAML-brongenerator | Compileert XAML naar code, met getypeerde bindingspaden waar een gegevenstype is opgegeven | Uitgevoerd op Windows, macOS, Linux, iOS en Android |
| C#, Visual Basic en F# gelijkelijk | De SDK geeft alle drie de opstartcode. De XAML-brongenerator ondersteunt Visual Basic met dezelfde generator, die Visual Basic schrijft, en F# met een MSBuild-hulpprogramma. De F#-route heeft geen C#-expressies en geen Hot Reload | Voorbeelden voor F#, en voor Visual Basic met de generator en met gecompileerde XAML (BAML), openen hun venster op macOS, Windows en Linux (x64 en ARM64). Dat ze correct tekenen, is alleen op macOS gecontroleerd |
| NativeAOT | Gecompileerde XAML met native publicatie voor ondersteunde toepassingspaden | Een prototype op macOS met Apple silicon; op iOS is een app vooraf gecompileerd en op de simulator en één iPad uitgevoerd; elders gepland. Niet elke WPF-functie werkt met trimming of AOT |
| Mobiel | Heads voor iOS en Android die een gedeelde toepassing uitvoeren | De uitvoeringen waren op de iOS-simulator en de Android-emulator, dus telefoons zijn een preview. Frametiming op een Android-apparaat en een ondertekende build voor de store zijn niet uitgeprobeerd |
| Browser | Een browserhead: dezelfde WPF-weergave op een WebGPU-canvas in WebAssembly, op .NET 11, met Mono AOT voor publicatie. Invoer, het klembord, aanraking, de muiscursor en invoermethoden (via TextCore) worden vanaf de pagina doorgestuurd | Een preview. De head heeft geen toegankelijkheid, webweergave, afdrukken, bestandsdialoogvensters of Windows Forms. Uitgeprobeerd in Chromium en Safari op macOS en in Safari op een iPhone (eerste frame na ongeveer 12 seconden met Mono AOT en Brotli). Heeft de workload `wasm-tools` en een browser met WebGPU en WebAssembly exnref (Chrome 137 of later) nodig. Niet uitgeprobeerd: Firefox, een echte Android-telefoon en een Linux-desktop met een GPU. Een browser heeft geen systeemlettertypen, dus een toepassing voor Chinees, Japans of Koreaans levert een eigen lettertype mee |
| Webinhoud | Het besturingselement `WebBrowser`, met de webweergave van het systeem | Werkt op macOS, iOS en Android; niet op Linux. Het heeft geen `Document`, en de pagina ervan ligt boven alles wat WPF verder in het venster tekent |
| WebView2 | De WebView2-API in de naamruimten van Microsoft, als `OpenAvalon.Web.WebView2.*` (Core, WPF, Windows Forms) boven de webweergave van het systeem. Het is een deelverzameling van de API van Microsoft (37 van de 127 typen van de kern), dus code compileert alleen ongewijzigd als ze die deelverzameling gebruikt. De `WebBrowser` van WPF en Windows Forms draait erop | Vanaf preview.199: macOS, de iOS-simulator, de Android-emulator en Windows (x64 en ARM64), met cookies, hostobjecten, machtigingen, downloads en nieuwe vensters. Op Windows slaagde het WPF-voorbeeld voor 40 van de 42 controles; de twee mislukte gaan over downloads, die inbegrepen maar niet volledig gecontroleerd zijn. Het Windows Forms-besturingselement is niet op Windows uitgeprobeerd. Er is geen backend voor Linux of de browser |
| Klembord en slepen en neerzetten | Tekst, HTML, RTF, afbeeldingen, bestanden en eigen indelingen, uitgewisseld met andere programma’s, voor WPF en Windows Forms | Vanaf 12.0.0-preview.225, op Windows, macOS en Linux. Slepen van en naar andere programma’s werkt niet op telefoons en in de browser. De [OpenAvalon-notities](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md) vermelden de beperkingen. Uitgeprobeerd op Windows, met een WPF- en een Windows Forms-programma: een afbeelding uit het Knipprogramma plakken en een bestand uit Verkenner neerzetten. De andere indelingen, slepen uit een programma, macOS en Linux zijn niet uitgeprobeerd |
| Afdrukken in WPF | CUPS op macOS en Linux, het afdrukscherm van het systeem op iOS en Android | Uitgevoerd op die systemen. Windows Forms drukt alleen op Windows af |
| Toegankelijkheid | Platformbruggen van WPF-automatiseringspeers naar de native toegankelijkheids-API’s | Gedeeltelijk op Windows, macOS, iOS en Android, en afwezig op Linux en in de browser. Nog geen schermlezer heeft het gekwalificeerd. Test met de ondersteunende technologie die u ondersteunt |
| `WindowsFormsHost` | Windows Forms binnen WPF hosten | Werkt op macOS en Linux (arm64). Op Windows wordt het gehoste formulier getoond; invoer, focus en het wijzigen van de grootte zijn niet gecontroleerd |

Zie de [OpenAvalon-opslagplaats](https://github.com/lextudio/openavalon/tree/main/samples) voor actuele voorbeelden en de geteste configuraties ervan.

## De pakketten ophalen {#get-the-packages}

[De OpenAvalon-pakketten gebruiken](use-openavalon.md) legt de pakketbron, de SDK-versie en de XAML-brongenerator uit.

## Een probleem melden {#report-a-problem}

Open een issue in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Vermeld de pakketversie, het besturingssysteem en de architectuur, en een klein programma dat het probleem reproduceert.
