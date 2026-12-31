# OpenAvalon

[OpenAvalon](/sv/openavalon/) är en distribution med öppen källkod av WPF och Windows Forms, som underhålls av LeXtudio. Den tar en välbekant programmeringsmodell till skrivbord, mobiler och webbläsare. OpenDevelop använder OpenAvalon, och andra program kan använda det utan OpenDevelop. Paketen är förhandsversioner, och kompatibiliteten beror på programmet och plattformen.

OpenAvalon samlar koden från tre projekt med öppen källkod av Wiesław Šoltés, LibreWPF, LibreWinForms och ProGPU, och tillför vårt eget designarbete och våra egna patchar. Vi är tacksamma för dessa projekt: vi tar in deras nya arbete och erbjuder våra ändringar tillbaka till dem. Paketen heter `OpenAvalon.*` och passar ihop med varandra, så ditt program refererar bara till dem.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Kör ett WPF- eller Windows Forms-program på alla system](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Hur text ritas {#how-text-is-drawn}

Layout och glyfpositioner kommer från OpenAvalons egen grafikmotor, så rader bryts på samma ställen i alla lägen. Endast glyfernas bildpunkter skiljer sig åt. De kan komma från systemets rastreraren och ser då ut som text i andra program där, eller från OpenAvalons egen (ProGPU) och ser då likadana ut på alla system.

På Windows gäller detta fönster som ritas av OpenAvalons egen renderare, vilket är ett läge som man väljer till. Vanliga WPF-fönster använder WPF:s egen renderare där.

| System | Läge | Bra för | Begränsningar | Så får du det |
|---|---|---|---|---|
| Windows | **ClearType**, med DirectWrite: rött, grönt och blått täcks var för sig | Den skarpaste texten på vanliga LCD-skärmar vid 100 %, och det som WPF-program normalt visar | Kräver ett ogenomskinligt fönster. Färgade kanter syns när texten förstoras, även i skärmbilder | Standard om ClearType är på i Windows; `UseClearType` = `true` |
| Windows | **Gråskala**, med DirectWrite: en täckningsgrad för varje bildpunkt | Inga färgade kanter. Även rätt på genomskinliga fönster och i cachelagrade lager. Utseendet i WinUI | Lite mjukare än ClearType vid 100 % | Standard om ClearType är av i Windows; `UseClearType` = `false` |
| macOS | **Core Text**, med teckensnittsutjämning: en täckningsgrad för varje bildpunkt | Nära inbyggda Mac-program, med något kraftigare staplar. Inga färgade kanter. Hanterar variabla teckensnitt | Ser annorlunda ut än samma program på andra system | `UseNativeGlyphRasterization` = `true` |
| Linux, 64-bitars | **FreeType**, utan hinting, staplarna något förstärkta | Nära andra Linux-program | Kräver `libfreetype.so.6`. Variabla teckensnitt ritas av OpenAvalon | `UseNativeGlyphRasterization` = `true` |
| Alla | **OpenAvalons eget** | Samma utseende på alla system | Ser annorlunda ut än systemets andra program | Standard på macOS och Linux; på Windows `UseNativeGlyphRasterization` = `false`. Hittills det enda läget på iPad, Android och i webbläsaren |

Vilket du ska välja:

- **Ställ inte in något på Windows** för ett vanligt skrivbordsprogram. **Välj gråskala** där för genomskinliga fönster, eller när du tar bilder av ditt program.
- **Slå på systemets rastreraren** för macOS och Linux när ditt program ska se ut som de andra där. OpenDevelop gör det på båda; på macOS stänger **Rita text på macOS-sätt** i dess inställningar av det.
- **Välj OpenAvalons eget** när det måste se likadant ut överallt.

### Ställ in läget {#set-the-text-mode}

I projektfilen:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

Eller i kod, med klassen `System.Windows.Media.ProGPU.ProGpuWpfTextRendering`:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` ställs in på samma två sätt. En ändring syns nästa gång fönstret ritas.

### När ett annat läge tar över {#when-another-mode-takes-over}

- Där ClearType inte kan fungera ritas texten i gråskala. `UseClearType` ändrar ingenting utanför Windows, och text som begär ClearType där ritas av OpenAvalon självt.
- OpenAvalon ritar de glyfer som systemets rastreraren inte ritar: roterad text på Windows, och på macOS och Linux färgglyfer och storlekar under 6 eller över 48 fysiska bildpunkter.
- `TextOptions.TextRenderingMode` på ett element går före inställningarna.
- Miljövariabeln `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` stänger av systemets rastreraren på alla system. Använd den för att jämföra.

På Windows jämförde utvecklarna lägena med DirectWrite, med teckensnittet Inter i 12 till 24 bildpunkter, på en skala från 0 till 255: ClearType skiljer sig med högst 4, gråskala med högst 2 och OpenAvalons egen ritning med i genomsnitt 13 till 36.

Det här avsnittet beskriver OpenAvalon 12.0.0-preview.242. Jag byggde ett program med båda inställningarna på macOS men jämförde inte lägena på varje system. Tillgängliga teckensnitt och inmatningsmetoder varierar mellan plattformar. Se [Teckensnitt, färger och teman](/sv/manual/appearance#editor-font) för OpenDevelops textinställningar.

## WPF och Windows Forms i ett program {#wpf-and-windows-forms-in-one-program}

Ett program kan använda båda ramverken, och lagringsplatsen har ett exempel på det (`WpfWinFormsHello`). De delar en del av stacken under sig men ännu inte allt:

| Lager | Läge |
|---|---|
| Text och rendering | Delat: båda ramverken ritar genom `OpenAvalon.Rendering` och `OpenAvalon.Text` (teckensnitt, formning, glyfrastrering, formaterad text) |
| Inmatningsmetod och fildialogrutor | Delat: en enda kopia av koden betjänar WPF och Windows Forms |
| WebView2 | Delat: WPF- och Windows Forms-kontrollerna vilar på samma WebView2-kärna |
| Tillgänglighet på macOS | Delat: en brygga till de inbyggda tillgänglighets-API:erna betjänar båda |
| Körtidssammansättningar | Delat: en kopia av `System.Private.Windows.Core` och Accessibility |
| Urklipp, och dra och släpp med andra program | Delat från 12.0.0-preview.225. På Windows behåller WPF sin egen urklippskod |
| Fönster och popuper, bildskärmar, meddelande-, färg- och teckensnittsdialogrutor | Inte delat ännu: varje ramverk har sitt eget |
| `WindowsFormsHost` (Windows Forms inuti WPF) | Fungerar på macOS och Linux (arm64, Wayland och X11). På Windows visas det värdbaserade formuläret i WPF-fönstret; inmatning, fokus och storleksändring inuti det har inte kontrollerats |

Jag har läst detta i lagringsplatsens stödmatris och har inte kört exemplen för den här sidan. ”Formaterad text delas” är textstackens utformning; jag har inte kontrollerat det separat.

## Används varje dag av ett stort program {#used-every-day-by-a-large-program}

OpenDevelop är ett stort WPF-program: en utvecklingsmiljö med dockning, kodredigerare, designers, terminal, felsökare och många verktygsfönster. Det körs på OpenAvalon på Windows, macOS och Linux, och dess egna tester startar den riktiga utvecklingsmiljön och styr den: de körs på Windows och Linux i kontinuerlig integration och på macOS på utvecklarens egen Mac. Ett problem med layout, inmatning, text, popuper eller fönster visar sig därför först i OpenDevelop och rättas i OpenAvalon. Det är mer användning än ett ramverks egna exempel får. Det ersätter inte att testa ditt eget program på varje mål.

## Vad OpenAvalon erbjuder {#what-openavalon-provides}

Utöver att köra WPF- och Windows Forms-program på skrivbordet erbjuder OpenAvalon:

| Funktion | Vad den ger dig | Läge |
|---|---|---|
| XAML-källgenerator | Kompilerar XAML till kod, med typade bindningssökvägar när en datatyp anges | Körd på Windows, macOS, Linux, iOS och Android |
| C#, Visual Basic och F# lika | SDK:t ger alla tre startkoden. XAML-källgeneratorn stöder Visual Basic med samma generator, som skriver Visual Basic, och F# med ett MSBuild-verktyg. F#-vägen har inga C#-uttryck och ingen hot reload | Exempel för F#, och för Visual Basic med generatorn och med kompilerad XAML (BAML), öppnar sitt fönster på macOS, Windows och Linux (x64 och ARM64). Att de ritar korrekt har kontrollerats endast på macOS |
| NativeAOT | Kompilerad XAML med inbyggd publicering för programsökvägar som stöds | En prototyp på macOS med Apple silicon; på iOS förkompilerades en app och kördes i simulatorn och på en iPad; planerat på andra ställen. Inte varje WPF-funktion fungerar med trimning eller AOT |
| Mobil | Värdar för iOS och Android som kör ett delat program | Körningar har gjorts i iOS-simulatorn och Android-emulatorn, så telefoner är en förhandsversion. Bildrutetakten på en Android-enhet och ett signerat butiksbygge har inte provats |
| Webbläsare | En webbläsarvärd: samma WPF-vy på en WebGPU-rityta i WebAssembly, på .NET 11, med Mono AOT för publicering. Inmatning, urklipp, pekning, muspekaren och inmatningsmetoder (genom TextCore) vidarebefordras från sidan | En förhandsversion. Värden har ingen tillgänglighet, webbvy, utskrift, fildialogrutor eller Windows Forms. Provad i Chromium och Safari på macOS och i Safari på en iPhone (första bildrutan efter ungefär 12 sekunder med Mono AOT och Brotli). Kräver arbetsbelastningen `wasm-tools` och en webbläsare med WebGPU och WebAssembly exnref (Chrome 137 eller senare). Inte provat: Firefox, en riktig Android-telefon och ett Linux-skrivbord med GPU. En webbläsare har inga systemteckensnitt, så ett program för kinesiska, japanska eller koreanska levererar sitt eget teckensnitt |
| Webbinnehåll | Kontrollen `WebBrowser`, med systemets webbvy | Fungerar på macOS, iOS och Android; inte på Linux. Den har ingen `Document`, och dess sida ligger ovanför allt annat som WPF ritar i fönstret |
| WebView2 | WebView2-API:et i Microsofts namnrymder, som `OpenAvalon.Web.WebView2.*` (Core, WPF, Windows Forms) över systemets webbvy. Det är en delmängd av Microsofts API (37 av kärnans 127 typer), så kod kompileras oförändrad bara när den använder den delmängden. `WebBrowser` i WPF och Windows Forms körs på det | Från preview.199: macOS, iOS-simulatorn, Android-emulatorn och Windows (x64 och ARM64), med kakor, värdobjekt, behörigheter, nedladdningar och nya fönster. På Windows klarade WPF-exemplet 40 av 42 kontroller; de två som misslyckades gäller nedladdningar, som ingår men inte är fullständigt kontrollerade. Windows Forms-kontrollen provades inte på Windows. Det finns ingen backend för Linux eller webbläsaren |
| Urklipp och dra och släpp | Text, HTML, RTF, bilder, filer och egna format, utbytta med andra program, för WPF och Windows Forms | Från 12.0.0-preview.225, på Windows, macOS och Linux. Att dra till och från andra program fungerar inte på telefoner och i webbläsaren. [OpenAvalons anteckningar](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md) listar begränsningarna. Provat på Windows, med ett WPF- och ett Windows Forms-program: att klistra in en bild från Skärmklippverktyget och att släppa en fil från Utforskaren. De andra formaten, att dra ut ur ett program, macOS och Linux har inte provats |
| Utskrift i WPF | CUPS på macOS och Linux, systemets utskriftsskärm på iOS och Android | Kört på de systemen. Windows Forms skriver bara ut på Windows |
| Tillgänglighet | Plattformsbryggor från WPF:s automationspeers till de inbyggda tillgänglighets-API:erna | Delvis på Windows, macOS, iOS och Android, och saknas på Linux och i webbläsaren. Ingen skärmläsare har kvalificerat det ännu. Testa med den hjälpmedelsteknik som du stöder |
| `WindowsFormsHost` | Att bädda in Windows Forms i WPF | Fungerar på macOS och Linux (arm64). På Windows visas det värdbaserade formuläret; inmatning, fokus och storleksändring har inte kontrollerats |

För aktuella exempel och deras testade konfigurationer, se [OpenAvalons lagringsplats](https://github.com/lextudio/openavalon/tree/main/samples).

## Hämta paketen {#get-the-packages}

[Använd OpenAvalon-paketen](use-openavalon.md) förklarar paketkällan, SDK-versionen och XAML-källgeneratorn.

## Rapportera ett problem {#report-a-problem}

Öppna ett ärende i [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Ta med paketversionen, operativsystemet och arkitekturen samt ett litet program som återskapar problemet.
