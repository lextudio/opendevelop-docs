# Skrifter, farger og temaer

## Temaet i IDE-en {#theme-of-the-ide}

Velg temaet for vinduer og menyer i **Verktøy > Alternativer > Generelt > IDE-tema**: Visual Studio Lys, Mørk eller Blå.

Tittellinjene i vinduet og dialogboksene følger temaet på Windows. På Windows 10 er de bare lyse eller mørke. På Linux følger de det der skrivebordsmiljøet lar programmet velge. Jeg prøvde ikke dette.

Tittellinjen i en dialogboks på macOS blir også lys eller mørk med temaet.

På macOS bestemmer **Verktøy > Alternativer > Generelt > macOS-vindu** om menyen ligger i menylinjen til macOS, og om vinduet er gjennomskinnelig.

## Spørsmål og advarsler {#message-boxes}

Boksene med spørsmål og advarsler følger temaet. Trykk på Y eller N for å svare på et ja-eller-nei-spørsmål, og Ctrl+C for å kopiere teksten, for eksempel til en feilrapport. Escape avbryter, men et spørsmål som bare har **Ja** og **Nei**, blir stående åpent. Jeg har ikke prøvd dette ennå.

## Skriften i redigeringsprogrammet {#editor-font}

Velg skriften og størrelsen i **Verktøy > Alternativer > Tekstredigeringsprogram > Generelt**. Den samme siden slår på ligaturer. Skriften i redigeringsprogrammet endrer ikke menyer og paneler.

Standarden er OpenMono, som følger med OpenDevelop, så den trenger ikke å være installert. Terminalen har sin egen skrift, i **Verktøy > Alternativer > Generelt > Terminal**.

For å bruke en annen skrift må du først installere den i operativsystemet:

- Windows: velg **Installer** i hurtigmenyen til skriftfilen.
- macOS: åpne filen i Skriftbok.
- Linux: kopier filen til `~/.local/share/fonts` og kjør `fc-cache`.

Start OpenDevelop på nytt hvis skriften ikke er i listen. Velg en skrift med fast bredde, ellers står ikke kolonnene i koden rett under hverandre. Tegn som skriften ikke har, for eksempel kinesiske tegn eller emoji, vises med en annen skrift.

Merk at

- På Windows bruker OpenDevelop ClearType.
- På macOS bruker OpenDevelop Core Text til liten tekst i redigeringsprogrammet, menyene og panelene.
- På Linux bruker OpenDevelop FreeType. Hvis FreeType-biblioteket i systemet mangler, bruker OpenDevelop den innebygde gjengiveren.

## Farger på koden {#colors-of-the-code}

**Verktøy > Alternativer > Tekstredigeringsprogram > Syntakstema** velger fargene på koden i alle filer som har farger, også C#. Du velger ett tema for de lyse IDE-temaene og ett for de mørke. Redigeringsprogrammet bytter mellom dem sammen med IDE-en, og et nytt valg gjelder med en gang.

| For | Temaer |
|---|---|
| Lyse IDE-temaer | AtomOneLight, HighContrastLight, Light, LightPlus (standard), QuietLight, SolarizedLight, VisualStudioLight |
| Mørkt IDE-tema | Abbys, AtomOneDark, Dark, DarkPlus (standard), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

Temaet farger også navnene som språktjenesten kjenner, for eksempel klasser, metoder, parametere og felt.

### Dine egne syntakstemaer {#your-own-syntax-themes}

Egendefinerte syntakstemaer er nytt i 6.0.0. De er på siden **Verktøy > Alternativer > Tekstredigeringsprogram > Egendefinerte syntakstemaer**. Hvert tema har et navn og beholdes til du sletter det. Det vises under **Syntakstema** som «*navn* (custom)», på den lyse eller den mørke siden.

For å endre noen farger i et tema du liker:

1. Velg temaet under **Syntakstema**.
2. I **Egendefinerte syntakstemaer** velger du **Kopier gjeldende** og gir kopien et navn.
3. Velg **Rediger farger**. Hvert element, for eksempel Comment, Keyword eller class name, har en farge (`#RRGGBB`), en boks for **Fet** og **Tilbakestill**. En tom farge beholder fargen fra temaet.
4. Velg kopien under **Syntakstema**.

For å hente inn et tema fra et annet redigeringsprogram velger du **Importer** i **Egendefinerte syntakstemaer** og gir temaet et navn. Hver import lager et nytt tema. Importen tar:

| Fil | Merknader |
|---|---|
| Visual Studio `.vssettings` | Fargene på koden. Bakgrunnen for Plain Text avgjør om det er lyst eller mørkt. Farger som er satt til automatisk, kommer fra temaet Visual Studio Lys eller Mørk. |
| Visual Studio `.vstheme` | Bare fargene for tekstredigeringsprogrammet. Formatet har ikke fet skrift, så ingenting er fet. |
| Fargetema for VS Code `.json` | `type` avgjør om det er lyst eller mørkt. En type kode som temaet ikke gir noen farge, får fargen fra Light+ eller Dark+, ikke fargen til vanlig tekst. |

En VS Code-utvidelse (`.vsix`) leses ikke. Pakk den ut og importer `.json`-filen fra mappen `themes`. En `.tmTheme`-fil leses heller ikke.

**Gi nytt navn** og **Slett** er på den samme siden; Slett spør først. Hvis du sletter temaet som er i bruk, går redigeringsprogrammet tilbake til LightPlus eller DarkPlus.

Disse trinnene ble kontrollert i en testversjon av 6.0.0 på macOS gjennom automatiseringen i IDE-en, ikke for hånd. Selve vinduet **Rediger farger** ble ikke åpnet.

**Verktøy > Alternativer > Tekstredigeringsprogram > Utheving** endrer fargene rundt koden: bakgrunnen og vanlig tekst, merkingen, linjenumre, markører og kolonnelinjalen. Importknappen der henter disse fargene fra en `.vssettings`-fil fra Visual Studio og ignorerer fargene på koden. Importen ble ikke prøvd.

Disse innstillingene endrer bare farger. Fullføring, feil og navigering avhenger ikke av dem.

## Hvis en fil ikke har farger {#if-a-file-has-no-colors}

Språket i en fil gjenkjennes ut fra filtypen, så kontroller den først. En løsning i begrenset modus har bare grunnleggende farging; se [Ditt første prosjekt](first-project.md#open-a-project-you-already-have).
