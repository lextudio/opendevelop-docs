# OpenAvalon

[OpenAvalon](/no/openavalon/) er en distribusjon av WPF og Windows Forms med åpen kildekode, vedlikeholdt av LeXtudio. Den bringer en velkjent programmeringsmodell til mål på skrivebord, mobil og nettleser. OpenDevelop bruker OpenAvalon, og andre programmer kan bruke det uten OpenDevelop. Pakkene er forhåndsutgivelser, og kompatibiliteten avhenger av programmet og plattformen.

OpenAvalon samler koden fra tre prosjekter med åpen kildekode av Wiesław Šoltés, LibreWPF, LibreWinForms og ProGPU, og legger til vårt eget designarbeid og egne patcher. Vi er takknemlige for disse prosjektene: Vi tar inn det nye arbeidet deres og tilbyr endringene våre tilbake til dem. Pakkene heter `OpenAvalon.*` og passer til hverandre, så programmet ditt viser bare til dem.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Kjør et WPF- eller Windows Forms-program på alle systemer](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Hvordan tekst tegnes {#how-text-is-drawn}

Layout og plasseringen av glyfer kommer fra OpenAvalons egen grafikkmotor, så linjene brytes på de samme stedene i alle moduser. Bare pikslene i glyfene er forskjellige. De kan komme fra systemets rasteriserer, og ser da ut som teksten i andre programmer der, eller fra OpenAvalons egen (ProGPU), og ser da like ut på alle systemer.

På Windows handler dette om vinduer som OpenAvalons egen gjengiver tegner, en modus du må velge selv. Vanlige WPF-vinduer bruker WPFs egen gjengiver der.

| System | Modus | Egnet til | Begrensninger | Slik får du den |
|---|---|---|---|---|
| Windows | **ClearType**, med DirectWrite: rødt, grønt og blått dekkes hver for seg | Den skarpeste teksten på vanlige LCD-skjermer ved 100 %, og det WPF-programmer vanligvis viser | Krever et ugjennomsiktig vindu. Fargede kanter vises når teksten forstørres, også i skjermbilder | Standard hvis ClearType er på i Windows; `UseClearType` = `true` |
| Windows | **Gråtoner**, med DirectWrite: én dekning for hver piksel | Ingen fargede kanter. Riktig også på gjennomsiktige vinduer og i mellomlagrede lag. Utseendet i WinUI | Litt mykere enn ClearType ved 100 % | Standard hvis ClearType er av i Windows; `UseClearType` = `false` |
| macOS | **Core Text**, med skriftutjevning: én dekning for hver piksel | Nær innebygde Mac-programmer, med noe tyngre stammer. Ingen fargede kanter. Håndterer variable skrifter | Ser annerledes ut enn det samme programmet på andre systemer | `UseNativeGlyphRasterization` = `true` |
| Linux, 64-biters | **FreeType**, uten hinting, stammene litt forsterket | Nær andre Linux-programmer | Krever `libfreetype.so.6`. Variable skrifter tegnes av OpenAvalon | `UseNativeGlyphRasterization` = `true` |
| Alle | **OpenAvalons egen** | Det samme utseendet på alle systemer | Ser annerledes ut enn de andre programmene i systemet | Standard på macOS og Linux; på Windows `UseNativeGlyphRasterization` = `false`. Den eneste modusen så langt på iPad, Android og i nettleseren |

Hvilken du skal velge:

- **Ikke sett noe på Windows** for et vanlig skrivebordsprogram. **Velg gråtoner** der for gjennomsiktige vinduer, eller når du lager bilder av programmet ditt.
- **Slå på systemets rasteriserer** for macOS og Linux når programmet ditt skal se ut som de andre der. OpenDevelop gjør det på begge; på macOS slår **Tegn tekst på macOS-måten** i alternativene det av.
- **Velg OpenAvalons egen** når det må se likt ut overalt.

### Angi modusen {#set-the-text-mode}

I prosjektfilen:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

Eller i kode, med klassen `System.Windows.Media.ProGPU.ProGpuWpfTextRendering`:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` angis på de samme to måtene. En endring vises neste gang vinduet tegnes.

### Når en annen modus tar over {#when-another-mode-takes-over}

- Der ClearType ikke kan virke, tegnes teksten i gråtoner. `UseClearType` endrer ingenting utenfor Windows, og tekst som ber om ClearType der, tegnes av OpenAvalon selv.
- OpenAvalon tegner glyfene som systemets rasteriserer ikke tegner: rotert tekst på Windows, og på macOS og Linux fargeglyfer og størrelser under 6 eller over 48 fysiske piksler.
- `TextOptions.TextRenderingMode` på et element går foran innstillingene.
- Miljøvariabelen `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` slår av systemets rasteriserer på alle systemer. Bruk den til å sammenligne.

På Windows sammenlignet utviklerne modusene med DirectWrite, med skriften Inter ved 12 til 24 piksler, på en skala fra 0 til 255: ClearType avviker med høyst 4, gråtoner med høyst 2, og OpenAvalons egen tegning med 13 til 36 i gjennomsnitt.

Denne delen beskriver OpenAvalon 12.0.0-preview.242. Jeg bygget et program med begge innstillingene på macOS, men sammenlignet ikke modusene på hvert system. Tilgjengeligheten av skrifter og inndatametoder varierer fra plattform til plattform. Se [Skrifter, farger og temaer](/no/manual/appearance#editor-font) om tekstinnstillingene i OpenDevelop.

## WPF og Windows Forms i ett program {#wpf-and-windows-forms-in-one-program}

Et program kan bruke begge rammeverkene, og repositoriet har et eksempel på det (`WpfWinFormsHello`). De deler noe av stakken under seg og ennå ikke alt:

| Lag | Tilstand |
|---|---|
| Tekst og gjengivelse | Delt: begge rammeverkene tegner gjennom `OpenAvalon.Rendering` og `OpenAvalon.Text` (skrifter, forming, rasterisering av glyfer, rik tekst) |
| Inndatametode og fildialogbokser | Delt: én kopi av koden betjener WPF og Windows Forms |
| WebView2 | Delt: kontrollene for WPF og Windows Forms ligger på samme WebView2-kjerne |
| Tilgjengelighet på macOS | Delt: én bro til de innebygde tilgjengelighets-API-ene betjener begge |
| Kjøretidsassemblyer | Delt: én kopi av `System.Private.Windows.Core` og Accessibility |
| Utklippstavle og dra og slipp med andre programmer | Delt fra 12.0.0-preview.225. På Windows beholder WPF sin egen utklippstavlekode |
| Vinduer og sprettoppvinduer, skjermer, meldings-, farge- og skriftdialogbokser | Ikke delt ennå: hvert rammeverk har sine egne |
| `WindowsFormsHost` (Windows Forms inne i WPF) | Virker på macOS og Linux (arm64, Wayland og X11). På Windows vises det vertsbaserte skjemaet i WPF-vinduet; inndata, fokus og endring av størrelse inne i det ble ikke kontrollert |

Jeg leste dette fra støttematrisen i repositoriet, og jeg kjørte ikke eksemplene for denne siden. «Rik tekst er delt» er designet til tekststakken; jeg kontrollerte det ikke for seg.

## Brukt hver dag av et stort program {#used-every-day-by-a-large-program}

OpenDevelop er et stort WPF-program: en IDE med dokking, en koderedigerer, designere, en terminal, en feilsøker og mange verktøyvinduer. Det kjører på OpenAvalon på Windows, macOS og Linux, og de egne testene starter den virkelige IDE-en og styrer den: De kjører på Windows og Linux i kontinuerlig integrasjon, og på macOS på utviklerens egen Mac. Et problem med layout, inndata, tekst, sprettoppvinduer eller vinduer viser seg derfor først i OpenDevelop, og det rettes i OpenAvalon. Det er mer bruk enn det de egne eksemplene til et rammeverk får. Det erstatter ikke testing av ditt eget program på hvert mål.

## Hva OpenAvalon tilbyr {#what-openavalon-provides}

I tillegg til å kjøre WPF- og Windows Forms-programmer på skrivebordet tilbyr OpenAvalon:

| Funksjon | Hva den gir deg | Tilstand |
|---|---|---|
| XAML-kildegenerator | Kompilerer XAML til kode, med typede bindingsstier der en datatype er oppgitt | Kjørt på Windows, macOS, Linux, iOS og Android |
| C#, Visual Basic og F# på lik linje | SDK-en gir alle tre oppstartskoden. XAML-kildegeneratoren støtter Visual Basic med den samme generatoren, som skriver Visual Basic, og F# med et MSBuild-verktøy. F#-veien har verken C#-uttrykk eller hot reload | Eksempler for F#, og for Visual Basic med generatoren og med kompilert XAML (BAML), åpner vinduet sitt på macOS, Windows og Linux (x64 og ARM64). At de tegner riktig, ble bare kontrollert på macOS |
| NativeAOT | Kompilert XAML med innebygd publisering for støttede programstier | En prototype på macOS med Apple silicon; på iOS ble en app kompilert på forhånd og kjørt i simulatoren og på én iPad; planlagt ellers. Ikke alle WPF-funksjoner virker med trimming eller AOT |
| Mobil | Prosjekthoder for iOS og Android som kjører et delt program | Kjøringene var i iOS-simulatoren og Android-emulatoren, så telefoner er en forhåndsversjon. Bildetakten på en Android-enhet og et signert butikkbygg ble ikke prøvd |
| Nettleser | En nettleserhode: den samme WPF-visningen på et WebGPU-lerret i WebAssembly, på .NET 11, med Mono AOT ved publisering. Inndata, utklippstavlen, berøring, musepekeren og inndatametoder (gjennom TextCore) videresendes fra siden | En forhåndsversjon. Hodet har ingen tilgjengelighet, nettvisning, utskrift, fildialogbokser eller Windows Forms. Prøvd i Chromium og Safari på macOS og i Safari på en iPhone (første bilde etter omtrent 12 sekunder med Mono AOT og Brotli). Krever arbeidsbelastningen `wasm-tools` og en nettleser med WebGPU og WebAssembly exnref (Chrome 137 eller nyere). Ikke prøvd: Firefox, en virkelig Android-telefon og et Linux-skrivebord med en GPU. En nettleser har ingen systemskrifter, så et program for kinesisk, japansk eller koreansk serverer sin egen skrift |
| Nettinnhold | Kontrollen `WebBrowser`, med systemets nettvisning | Virker på macOS, iOS og Android; ikke på Linux. Den har ikke noe `Document`, og siden i den ligger over alt annet WPF tegner i vinduet |
| WebView2 | WebView2-API-et i Microsofts navneområder, som `OpenAvalon.Web.WebView2.*` (Core, WPF, Windows Forms) over systemets nettvisning. Det er en delmengde av Microsofts API (37 av 127 typer i kjernen), så kode kompileres uendret bare når den bruker den delmengden. `WebBrowser` i WPF og Windows Forms kjører på det | Fra preview.199: macOS, iOS-simulatoren, Android-emulatoren og Windows (x64 og ARM64), med informasjonskapsler, vertsobjekter, tillatelser, nedlastinger og nye vinduer. På Windows besto WPF-eksemplet 40 av 42 kontroller; de to som mislyktes, handler om nedlastinger, som er med, men ikke fullstendig kontrollert. Windows Forms-kontrollen ble ikke prøvd på Windows. Det finnes ingen bakende for Linux eller nettleseren |
| Utklippstavle og dra og slipp | Tekst, HTML, RTF, bilder, filer og egne formater, utvekslet med andre programmer, for WPF og Windows Forms | Fra 12.0.0-preview.225, på Windows, macOS og Linux. Draing til og fra andre programmer virker ikke på telefoner og i nettleseren. [Merknadene fra OpenAvalon](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md) lister opp begrensningene. Prøvd på Windows, med et WPF- og et Windows Forms-program: liming av et bilde fra Utklippsverktøyet og slipping av en fil fra Filutforsker. De andre formatene, draing ut av et program, macOS og Linux ble ikke prøvd |
| Utskrift i WPF | CUPS på macOS og Linux, systemets utskriftsskjerm på iOS og Android | Kjørt på disse systemene. Windows Forms skriver bare ut på Windows |
| Tilgjengelighet | Plattformbroer fra WPFs automatiseringsmotparter til de innebygde tilgjengelighets-API-ene | Delvis på Windows, macOS, iOS og Android, og fraværende på Linux og i nettleseren. Ingen skjermleser har godkjent den ennå. Test med hjelpeteknologien du støtter |
| `WindowsFormsHost` | Å ha Windows Forms inne i WPF | Virker på macOS og Linux (arm64). På Windows vises det vertsbaserte skjemaet; inndata, fokus og endring av størrelse ble ikke kontrollert |

Se [OpenAvalon-repositoriet](https://github.com/lextudio/openavalon/tree/main/samples) for gjeldende eksempler og konfigurasjonene de er testet med.

## Hente pakkene {#get-the-packages}

[Bruke OpenAvalon-pakkene](use-openavalon.md) forklarer pakkekilden, SDK-versjonen og XAML-kildegeneratoren.

## Rapportere et problem {#report-a-problem}

Opprett en sak i [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Ta med pakkeversjonen, operativsystemet og arkitekturen og et lite program som gjenskaper problemet.
