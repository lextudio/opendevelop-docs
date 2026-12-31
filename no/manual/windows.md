# Vinduer, paneler og oppsett

IDE-vinduet består av **paneler** rundt redigeringsprogrammet. Panelet Prosjekter, panelet Egenskaper og panelet Utdata er paneler. Et **oppsett** er en plassering av dem.

Deler av denne siden kommer fra lesing av kildekoden til OpenDevelop og ble ikke prøvd i IDE-en. De delene sier det.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Bli kjent med OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Vise og skjule et panel {#show-and-hide-a-pad}

**Vis**-menyen lister opp panelene: Verktøy, Disposisjon, Feil, Oppgaveliste, Utdata, Egenskaper (F4), Prosjekter, Pakkehåndteringskonsoll og Miniatyrvisning for WPF-designer. Elementet **Verktøy** under den har flere: Søkeresultater, Bokmerker, Definisjonsvisning, Enhetstester og XPath-spørring. Elementet **Feilsøking** har panelene for feilsøking: Stoppunkter, Kallstakk, Konsoll, Innlastede moduler, Lokale variabler, Tråder og Overvåking. **Terminal**, [C# Interactive og F# Interactive](interactive.md) finnes også på Vis-menyen.

Et panel som ikke er åpent, vises ikke i vinduet. Velg elementet for det på Vis-menyen for å vise det. Lukkeknappen på tittellinjen til et panel skjuler det igjen. Et panel du har skjult, åpnes på sin egen side igjen, for eksempel Terminal nederst. I et nytt vindu er panelet Disposisjon skjult til venstre, og panelene Søkeresultater, Bokmerker og Definisjonsvisning er skjult nederst.

Ifølge kildekoden har tittellinjen til et panel tre knapper:

- Pilen åpner en meny med kommandoene Float, Detach to window, Dock, Auto hide og Hide. Kontroller de nøyaktige navnene på skjermen.
- Nålen slår automatisk skjuling av og på. Et panel som skjules automatisk, slås sammen til kanten av vinduet.
- Krysset lukker panelet.

Dra et panel til en annen side av vinduet, eller la det flyte. Dokkingbiblioteket støtter dette, og ingenting i OpenDevelop slår det av; det ble ikke prøvd. Det finnes ingen kommando som tilbakestiller ett enkelt panel.

På macOS og Linux kan du også dra et panel eller et dokument ut i et flytende vindu, flytte det vinduet etter den eneste fanen og dokke det igjen, også inn i et annet flytende vindu. Med Wayland på Linux kan et program ikke velge hvor vinduene er. Et flytende panel åpnes derfor igjen på et sted som systemet velger; størrelsen, dokkingen og automatisk skjuling beholdes.

Når du lukker den siste fanen i en gruppe eller et vindu, blir dokumentet du brukte før, aktivt, så kommandoene på menyen **Vindu** forblir tilgjengelige.

## Oppsett {#layouts}

Et oppsett er plasseringen av panelene, lagret under et navn. Oppsettene finnes på menyen **Vindu** i OpenDevelop 6.0:

| Menyelement | Hva det gjør |
|---|---|
| **Lagre vindusoppsett** | Lagrer den nåværende plasseringen under et navn du skriver. |
| **Bruk vindusoppsett** | En undermeny. Den lister opp **Standardoppsett**, **Dekompilatoroppsett** og **Bare dokumenter**, og deretter oppsettene du har lagret. |
| **Administrer vindusoppsett** | Åpner et vindu for de lagrede oppsettene dine. |
| **Tilbakestill vindusoppsett** | Går tilbake til standardplasseringen. |

Fra 6.0.1 får du tilbake ditt eget oppsett etter **Bare dokumenter** eller et lagret vindusoppsett ved å velge oppsettet med hake på nytt. Endringer du har gjort i panelene i mellomtiden, går tapt.

Den eldre listen på verktøylinjen som sa **Standardoppsett**, og oppføringen **&lt;Edit&gt;** med vinduet **Edit layouts**, finnes ikke i denne versjonen.

Disse trinnene ble prøvd med en testversjon av 6.0.0 på macOS gjennom automatiseringen i IDE-en, som gjør det menyelementene gjør uten vinduene deres. Jeg åpnet ikke **Lagre vindusoppsett**, **Administrer vindusoppsett** eller undermenyen **Bruk vindusoppsett** med musen; navnene i undermenyen kommer fra menylisten til automatiseringen:

- Med panelene Prosjekter, Egenskaper og Oppgaveliste åpne lagret jeg oppsettet som `Mine`. Deretter skjulte jeg alle paneler. Vinduet viste bare verktøylinjene og området til redigeringsprogrammet. Å bruke `Mine` brakte tilbake de tre panelene der de var.
- **Bare dokumenter** skjulte alle paneler på samme måte.
- Å gi et oppsett nytt navn og å slette det virket, og den lagrede listen fulgte med. Å bruke et navn som ikke finnes, rapporterte en feil og endret ingenting.
- **Tilbakestill vindusoppsett** satte fanene Prosjekter, Enhetstester og Verktøy tilbake til venstre, panelet Egenskaper til høyre og beholdt Oppgavelisten nederst, som i standardoppsettet. Det åpne panelet Oppgaveliste forble åpent.

Mer fra samme versjon:

- Et oppsett jeg lagret, var fortsatt i listen etter at jeg lukket IDE-en og startet den på nytt med samme innstillingsmappe, og å bruke det rapporterte at det lyktes.
- Å bytte til **Dekompilatoroppsett** satte fanene Prosjekter, Verktøykasse og Enhetstester til venstre, panelet Søk over redigeringsprogrammet, fanene Egenskaper og Chat til høyre og panelene Analyser, Feilliste, Utdata og Oppgaveliste nederst.
- Jeg feilsøkte et lite konsollprogram til et stoppunkt. Under økten het det aktive oppsettet Debug, og etter at jeg stoppet økten, var det Default igjen.

Hva jeg ikke prøvde: å åpne **Lagre vindusoppsett** og **Administrer vindusoppsett** med musen. Da jeg kjørte disse kommandoene fra automatiseringen i IDE-en, dukket det ikke opp noe vindu, så jeg kunne ikke se hvordan de ser ut. Selve menyene er sprettoppvinduer som testverktøyet mitt ikke kan klikke på.

## Full skjerm {#full-screen}

**Vis > Full skjerm** får vinduet til å dekke hele hovedskjermen uten ramme. Velg det igjen for å gå ut. Det har ingen hurtigtast. Dette kommer fra kildekoden; hvordan det ser ut på macOS, ble ikke kontrollert.

## Hvor oppsettene lagres {#where-layouts-are-stored}

De lagrede oppsettene er filer i mappen `layouts/saved` i innstillingsmappen. Én fil, `Index.xml`, lister dem opp, og hvert oppsett er en fil med et generert navn, for eksempel `27bb7569974c484eadfeae97ace0019a.xml`. Den innebygde plasseringen er `layouts/Default.xml`.

| System | Innstillingsmappe |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

Jeg så på filene bare i innstillingsmappen til en testkjøring på macOS; mappene for Windows og Linux kommer fra kildekoden. Startalternativet `-configdir:<folder>` flytter hele innstillingsmappen.
