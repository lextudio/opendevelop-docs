---
description: Feilsøk et .NET-program i OpenDevelop. Stoppunkter, trinnvis kjøring, variabler, overvåking, tilknytning til en prosess og startprofiler, med hurtigtastene.
---

# Feilsøking

Denne siden bruker et lite program. Hvis du vil følge med, oppretter du en konsollapp som i [Ditt første prosjekt](first-project.md) og erstatter innholdet i `Program.cs`:

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Lær C#](walkthroughs/learn-csharp.md), [Ditt første konsollprogram](walkthroughs/first-console-program.md), [Skriv et TypeScript-program](walkthroughs/first-node-program.md), [Avansert feilsøking](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## Stoppe på en linje {#stop-at-a-line}

1. Klikk i margen til venstre for `total += i;`, eller sett markøren på linjen og trykk på F9. Et rødt merke viser stoppunktet.
2. Trykk på F5. Programmet starter og stopper før det kjører den linjen.
3. Se på panelet **Lokale variabler**: `total` er 0 og `i` er 1.
   ![Programmet er stoppet ved stoppunktet, og panelet viser variablene](../../manual/images/debugging.png)

4. Trykk på F10 for å kjøre linjen. `total` blir 1.
5. Trykk på F5 for å fortsette til stoppunktet nås igjen, eller på Shift+F5 for å avslutte programmet.

## Kommandoer {#commands}

| For å gjøre dette | Kommando | Hurtigtast |
|---|---|---|
| Starte i feilsøkeren | **Feilsøking > Kjør** | F5 |
| Starte uten feilsøkeren | **Feilsøking > Kjør uten feilsøker** | Ctrl+F5 (Alt+F5 på macOS) |
| Sette eller fjerne et stoppunkt | **Feilsøking > Sett/fjern stoppunkt** | F9 |
| Kjøre linjen | **Feilsøking > Gå over** | F10 |
| Gå inn i metoden som linjen kaller | **Feilsøking > Gå inn** | F11 |
| Fullføre metoden og stoppe der den ble kalt | **Feilsøking > Gå ut** | Shift+F11 |
| Kjøre til neste stoppunkt | **Feilsøking > Fortsett feilsøking** | F5 |
| Stoppe et program der det er mens det kjører | **Feilsøking > Pause** | |
| Avslutte programmet | **Feilsøking > Stopp prosessen** | Shift+F5 |
| Avslutte feilsøkingen og la programmet kjøre videre | **Feilsøking > Koble fra** | |

Mens programmet er stoppet, har hurtigmenyen i redigeringsprogrammet også **Kjør til markør** og **Sett som gjeldende setning**.

Fra 6.0.1 kjører Ctrl+F10 (Cmd+F10 på macOS) til linjen med markøren mens du feilsøker. Fra 6.0.1 blir dessuten dokumenter i egne vinduer og fanegrupper stående der de er når feilsøkingen starter eller slutter, og tastaturet går tilbake til dokumentet.

## Stoppunkter som gjør mer {#breakpoints-that-do-more}

Høyreklikk på et stoppunkt for å endre når det stopper:

- **Betinget**: bare hvis et uttrykk er sant, for eksempel `i == 2`.
- **Antall treff**: bare når linjen er nådd et visst antall ganger. Skriv `5`, `>=5` eller `%3` for hver tredje gang.
- **Logg**: ikke stopp, men skriv en melding til utdataene.

Panelet **Stoppunkter** viser alle stoppunktene. Der kan du deaktivere et stoppunkt uten å miste det.

## Se på programmet {#look-at-the-program}

Disse panelene er på menyen **Vis > Feilsøking**:

| Panel | Viser |
|---|---|
| **Lokale variabler** | Variablene i den gjeldende metoden |
| **Overvåking** | Uttrykk som du skriver inn |
| **Kallstakk** | Kallene som førte til den gjeldende linjen; dobbeltklikk på et kall for å gå til det |
| **Tråder** | Trådene i programmet |
| **Konsoll** | Evaluerer et uttrykk som du skriver |
| **Innlastede moduler** | Assemblyene som er lastet inn |

## Velge hva F5 starter {#choose-what-f5-starts}

F5 starter oppstartsprosjektet, som du angir med **Prosjekt > Sett som oppstartsprosjekt**. Listen på verktøylinjen for feilsøking har profilene fra `Properties/launchSettings.json` i prosjektet. De angir argumenter, miljøvariabler og URL-adresser. For et prosjekt med flere målplattformer bestemmer listen også hvilken som kjører.

En mappe som du [åpner uten en løsning](projects.md#open-a-folder), kan feilsøkes med `.vscode/launch.json` i mappen. Jeg prøvde én `node`-konfigurasjon: Knappen **Kjør** på verktøylinjen startet programmet med `args` og stoppet ved et stoppunkt. Dette krever Node.js. Andre konfigurasjonstyper er ikke prøvd.

## Feilsøke noe som allerede kjører {#debug-something-that-already-runs}

**Feilsøking > Koble til prosess** kobler feilsøkeren til et .NET-program som kjører. **Feilsøking > Feilsøk kjørbar fil** starter et program som ikke er en del av løsningen. Du kan også knytte feilsøkeren til et program mens du allerede feilsøker et annet.

Velg en av disse for å avslutte feilsøkingen:

| Kommando | Et program som du har knyttet feilsøkeren til | Et program som OpenDevelop har startet |
|---|---|---|
| **Feilsøking > Stopp prosessen** | Kjører videre | Avsluttes |
| **Feilsøking > Koble fra** | Kjører videre | Kjører videre |

Begge virker på alle programmene som du feilsøker. Et tilknyttet program kjører også videre når du lukker OpenDevelop. Jeg prøvde de to kommandoene på macOS med konsollapper, ikke på Windows eller Linux, og jeg prøvde ikke å lukke OpenDevelop.

**Feilsøking > Koble til prosess på nytt** knytter feilsøkeren til det siste programmet igjen, også når det er startet på nytt i mellomtiden. Jeg prøvde det med en konsollapp på macOS.

## Feilsøke flere programmer {#debug-several-programs}

Feilsøkeren kan feilsøke mer enn ett program om gangen, for eksempel flere [oppstartsprosjekter](projects.md#the-startup-project), tjenestene i en [Aspire](aspire.md)-app eller en prosess som du knytter til mens du feilsøker. Når ett program stopper, settes også de andre på pause, og **Fortsett** kjører alle videre. Hvis du vil la de andre kjøre, fjerner du merket for **Stopp alle programmer når ett av dem stopper** i **Verktøy > Alternativer > Feilsøking**. Jeg har ikke prøvd denne pausen.

Feilsøkingspanelene, **Fortsett** og kommandoene for trinnvis kjøring følger ett program. Du velger det i listen over prosesser på verktøylinjen for feilsøking, eller ved å dobbeltklikke på det i vinduet **Prosesser**. Hvis et annet program stopper mens du ser på et som er stoppet, viser utviklingsmiljøet det etter at du fortsetter.

**Stopp** avslutter feilsøkingen av alle. De som du har knyttet feilsøkeren til, kjører videre.

Jeg prøvde to oppstartsprosjekter og to tjenester i en Aspire-app på macOS med Apple silicon, gjennom automatiseringen i utviklingsmiljøet: Begge programmene sto i listen, hvert av dem kunne velges, og **Stopp** avsluttet dem. Jeg knyttet også feilsøkeren til et program nummer to: **Stopp** avsluttet det som var startet, og det tilknyttede kjørte videre. Jeg prøvde ikke hva som skjer når et annet program stopper mens du ser på ett.

## Gå inn i en pakke {#step-into-a-package}

Feilsøkeren kan åpne kildekoden til en NuGet-pakke gjennom SourceLink når pakken oppgir hvor kildekoden er. Kildekoden lastes ned når du går inn i pakken eller velger en av rammene i den. Jeg har ikke prøvd dette.

## Feilsøke kode uten kildekode {#decompiled-code}

Du kan feilsøke et bibliotek uten kildekoden. OpenDevelop dekompilerer det til C#.

1. Sett programmet på pause, for eksempel ved et stoppunkt.
2. Vinduet **Kallstakk** utelater rammene fra biblioteker. Høyreklikk i det og velg **Vis ekstern kode**. Den dekompilerte rammen som programmet stoppet i, er alltid i listen.
3. Dobbeltklikk på en ramme fra biblioteket. Den dekompilerte filen åpnes ved setningen som kjører.
4. Sett stoppunkter i den filen, se på de lokale variablene, eller kjør trinnvis.

Fanen har en lås og **[dekompilert]** etter navnet, og biblioteket vises i panelet **Prosjekter**. Du kan lese koden, men ikke endre den. Stoppunktene treffes også når du starter programmet på nytt. Når feilsøkeren finner de opprinnelige symbolene og den opprinnelige kildekoden til biblioteket, viser den dem og dekompilerer ikke.

Du kan også høyreklikke på et bibliotek i vinduet **Innlastede moduler** og velge **Åpne dekompilert kode**. Se [Lese en assembly uten kildekoden](assemblies.md).

**Gå inn** går inn i koden til et bibliotek bare når **Bruk 'Kun min kode' for trinnvis kjøring** er av i **Verktøy > Alternativer > Feilsøking**. Det er på som standard, og da blir **Gå inn** i din egen kode. Når alternativet er av, stopper feilsøkeren også i små hjelpemetoder i .NET; **Gå ut** tar deg tilbake.

Et stort bibliotek tar tid ved første gangs bruk: Kjernebiblioteket i .NET tok 20 til 25 sekunder på datamaskinen min, og over to minutter i en treg virtuell maskin. Statuslinjen viser fremdriften, og **Avbryt** stopper den. Koden er da ikke tilgjengelig før du starter feilsøkingen på nytt.

Hvis ingen kode åpnes:

- **Dekompiler kode uten symboler under feilsøking** kan være av i **Verktøy > Alternativer > Dekompilator**. Statuslinjen sier da fra om det.
- Noen biblioteker har ingen oppføring for feilsøkingskatalog (debug directory), og OpenDevelop kan ikke lage symboler for dem. Panelet **Utdata** sier fra om det.

Jeg prøvde dette på macOS og Linux, og utviklerne prøvde det på Windows, med biblioteker fra .NET og Newtonsoft.Json.

## Feilsøke C# og C++ sammen {#native-code}

På Windows x64 kan én feilsøkingsøkt dekke et C#-program og C++-bibliotekene som det kaller.

1. Bygg C++-biblioteket med feilsøkingsinformasjon, og behold `.pdb`-filen.
2. Åpne alternativene for C#-prosjektet med **Prosjekt > Prosjektalternativer**. Velg **Feilsøk også maskinkode (C++, på Windows x64)** på siden **Feilsøking**. Det er av som standard.
3. Sett stoppunkter i `.cs`- og `.cpp`-filene, og trykk på F5.

Vinduet **Kallstakk** viser da kallene i begge språkene i én liste. De lokale variablene og parameterne i C++-funksjoner vises med strukturene sine, og **Gå inn**, **Gå over** og **Gå ut** går fra C# inn i C++ og tilbake.

Alternativet er egenskapen `EnableUnmanagedDebugging` i prosjektet. Hvis du vil slå det på for bare én startprofil, skriver du dette i `Properties/launchSettings.json`:

```json
{
  "profiles": {
    "With native code": {
      "commandName": "Project",
      "nativeDebugging": true
    }
  }
}
```

Hva det ikke gjør:

- Det virker bare på Windows x64. På andre systemer feilsøkes bare C#-koden.
- Det er for programmer som du starter med F5, ikke for **Koble til prosess**.
- Du kan se på verdiene til C++-variabler, men ikke endre dem. En overvåking kan bare angi variabler, medlemmer og elementer, for eksempel `a.b->c[1]`.
- Et stoppunkt i C++-kode kan ikke ha noen betingelse.
- Hot Reload er av. Utdataene **Feilsøking** sier fra om det.
- Programmet avsluttes når du stopper feilsøkingen. Du kan ikke koble fra det.
- C++-kode uten symboler har ingen kildekode å stoppe i.

C++/CLI-biblioteker, som bygges med `/clr`, trenger ikke alternativet: Den administrerte koden i dem feilsøkes som C#.

Utviklerne prøvde dette i utviklingsmiljøet på Windows x64, med en testversjon av 6.0.0 og feilsøkeren som følger med. Jeg har ikke prøvd det.

Se [C++-prosjekter](cpp-projects.md) hvis du også vil åpne og bygge C++-biblioteket i OpenDevelop.

## Endre kode mens den kjører {#change-code-while-it-runs}

**Feilsøking > Start Hot Reload** starter programmet med Hot Reload hvis prosjekttypen støtter det. Rediger koden, og velg deretter **Feilsøking > Bruk Hot Reload-endringer**. Under **Verktøy > Alternativer > Feilsøking > Generelt** kan du velge at endringer brukes hver gang du lagrer. Hot Reload er av mens du [også feilsøker C++-kode](#native-code).

C# Hot Reload virker også etter **Feilsøking > Koble til prosess** hvis programmet ble startet med miljøvariabelen `DOTNET_MODIFIABLE_ASSEMBLIES=debug` og er versjonen som ligger i resultatmappen til prosjektet ditt. Jeg prøvde det på macOS med en konsollapp: En endring som ikke var lagret, ble tatt i bruk. Det har ikke vært kjørt på Linux. Når programmet ikke kan ta imot endringer, for eksempel fordi variabelen mangler, har utdataene **Feilsøking** en linje som begynner med «No Hot Reload:» og oppgir årsaken. For containere kan du se [Container Manager](extra-addins.md#container-manager).

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## Flere vinduer og kommandoer {#more-debugger-windows}

Jeg prøvde denne delen på en testversjon av 6.0.0 på macOS med Apple silicon, med en liten konsollapp, gjennom automatiseringen i utviklingsmiljøet. Det jeg ikke prøvde, er merket. Prosjektets egne tester av disse funksjonene kjører på Windows og macOS. På Linux kontrolleres bare grunnleggende feilsøking.

**Flere vinduer.** **Auto**, **Parallelle stakker**, **Minne**, **Registre** og **Disassemblering** er nye. **Hurtigovervåking** (Shift+F9) evaluerer et uttrykk og følger det mens du kjører trinnvis. I vinduet **Tråder** kan du fryse og bytte tråder og flagge dem som du vil finne igjen; flagg prøvde jeg ikke.

- **Oppgaver** viser de uferdige oppgavene i programmet: `async`-metodene som venter ved en `await`, og oppgavene som en tråd kjører. Listen øverst i **Parallelle stakker** bytter mellom tråder og oppgaver.
- **Parallell overvåking** viser verdiene til uttrykkene dine i hvert kall av den gjeldende metoden, på alle tråder.
- **Stakksporingsutforsker** tar imot en stakksporing som du limer inn, for eksempel fra en logg. Dobbeltklikk på en linje for å gå til koden i den åpne løsningen. En bane fra en annen datamaskin finnes igjen ved hjelp av filnavnet.
- **Levende visuelt tre** og **Levende egenskapsutforsker** viser elementene i et WPF-program som kjører, og egenskapene deres. Start programmet med Hot Reload. Med **Velg element** kan du klikke på et element i programmet for å finne det i treet, og der kan du endre en lokal verdi. Mens programmet er satt på pause, viser de ikke noe nytt. Jeg prøvde ikke disse to.

  Fra 6.0.1 vises to knapper for dem når du peker på Hot Reload-merket i tittellinjen til programmet som kjører. **Levende visuelt tre** henter frem IDE-en med det vinduet, og **Velg element** starter eller avslutter valg av et element.

Vinduet **Registre** har også vektorregistrene og kontrollregistrene for flyttall: `V0` til `V31` på ARM64 og `XMM0` til `XMM15` på x64. Et 32-biters x86-program har ingen. De vises bare mens den øverste rammen i kallstakken er valgt. Verktøytipset for et vektorregister viser det som double-, float- og heltallsverdier. Jeg så `V0` til `V31` på macOS med Apple silicon; x64 er ikke prøvd.

**Konsollprogrammer i terminalen.** Et konsollprogram som du feilsøker, kjører i panelet **Terminal**, der du kan skrive inndata til det. Panelet blir liggende øverst mens du feilsøker og etter at programmet er avsluttet. Hvis du heller vil se det programmet skriver, i utdataene **Feilsøking**, slår du av **Kjør konsollprogrammer i Terminal-vinduet, som tar imot inndataene deres** i **Verktøy > Alternativer > Feilsøking**. Hvis programmet ikke kunne startes, vises i stedet utdataene **Feilsøking** øverst, med årsaken. Jeg prøvde ikke et program som ikke kan startes.

På macOS og Linux kjører også et konsollprogram som du starter uten feilsøkeren (Ctrl+F5, på macOS Alt+F5), i panelet **Terminal**, etter det samme alternativet. I Windows beholder det sitt eget konsollvindu. **Stopp prosessen** (Shift+F5) er ikke tilgjengelig for et slikt program: trykk Ctrl+C i fanen til programmet, eller lukk fanen.

**Endre en verdi.** I vinduet **Lokale variabler** kan du gi en lokal variabel en ny verdi. Der kan du også endre medlemmene og matriseelementene i en utvidet verdi. Å endre dem i **Overvåking**, **Hurtigovervåking** og verktøytipset er ikke prøvd.

**Finne en verdi.** **Lokale variabler**, **Auto** og **Overvåking** har et søkefelt som leter etter et navn, en verdi eller en type, også inne i utvidede verdier. Det er skjult til du trenger det: Trykk på Ctrl+F (Cmd+F på macOS) i panelet, eller høyreklikk ved siden av radene og velg **Finn** på menyen. Escape lukker det og viser alle verdiene igjen. **Vis verdier heksadesimalt** på hurtigmenyen for en verdi endrer hvordan alle tall vises.

**Samlinger.** Visualiseringen av en liste eller matrise viser én rad for hvert element og én kolonne for hvert av medlemmene. Du kan filtrere og sortere radene og eksportere dem til en CSV-fil. Jeg prøvde ikke dette.

**Stoppunkter som gjør mer.** Høyreklikk på et stoppunkt for å gjøre det **Midlertidig**, slik at det fjernes når det har stoppet programmet, for å begrense det til en tråd eller prosess med **Filter**, eller for å få det til å vente på et annet stoppunkt med **Vent på**. Gi stoppunkter **Etiketter** for å gruppere dem i vinduet **Stoppunkter**. Avmerkingsboksen for en gruppe slår alle stoppunktene i den av eller på. **Eksporter stoppunkter** og **Importer stoppunkter** lagrer dem i en fil og leser dem inn igjen. Jeg prøvde ikke **Filter** og **Vent på**.

**Bevege seg gjennom programmet.** **Tving kjøring til markør** går til linjen med markøren og ignorerer stoppunkter på veien. **Vis neste setning** går tilbake til setningen som kjøres som den neste, etter at du har sett på annen kode. Verktøylinjen **Feilsøking** viser trådene og stakkrammene mens programmet er satt på pause. Jeg prøvde bare den første av disse tre.

**En forekomst til.** **Feilsøking > Start ny forekomst** på hurtigmenyen for et prosjekt starter det en gang til ved siden av programmene som du allerede feilsøker.

**Kildegeneratorer.** Et generator- eller analysatorprosjekt med en `DebugRoslynComponent`-startprofil starter med F5, og stoppunkter i det treffes. Jeg prøvde ikke dette.

**Stoppunkter og trinnvis kjøring.** Et funksjonsstoppunkt stopper i en metode ut fra navnet: **Feilsøking > Nytt funksjonsstoppunkt**. Et øyeblikksbildepunkt registrerer variablene uten å stoppe programmet, i vinduet **Øyeblikksbilder**. **Feilsøking > Gå inn i bestemt kall** viser kallene på linjen, og du velger hvilket du vil gå inn i. **Run to Click** viser en pil ved siden av en linje mens programmet er satt på pause, og et klikk kjører til den. Alternativet som holder de andre trådene stanset mens du kjører trinnvis, er ikke prøvd.

**I redigeringsprogrammet.** Mens programmet er satt på pause, vises verdiene til variablene i små fargede bobler etter linjene som bruker dem: blågrå for en verdi, oransje for en verdi som er endret siden forrige stopp, og lysegrønn for tiden et trinn tok. En verdi som ikke får plass i bredden på redigeringsprogrammet, forkortes eller utelates, så et bredere redigeringsprogram viser mer. Hvis du vil slå av verdiene, fjerner du merket for **Vis variabelverdier på slutten av linjene under feilsøking** i **Verktøy > Alternativer > Feilsøking**.

PerfTips viser hvor lang tid et trinn tok, og et datatips kan festes til linjen sin. JSON-strenger har en visualisering som viser dem som et tre. Visualiseringene for HTML og bilder er ikke prøvd.

**Unntak.** Når et unntak stopper programmet, viser et kort under linjen typen og meldingen, i stedet for en dialogboks.

**Biblioteker.** Feilsøkeren leter etter de opprinnelige symbolene til et bibliotek i symbolmappene dine og, når du slår det på, på symbolservere. Den viser den opprinnelige kildekoden før den går over til [dekompilering](#decompiled-code). Jeg prøvde dette med Newtonsoft.Json. Kildekode som er innebygd i en PDB, vises også; det er ikke prøvd.

**Minnedumper.** **Feilsøking > Feilsøk minnedump** åpner en dumpfil, slik at du kan lese trådene, stakkene og variablene i den. Dumpen må komme fra samme operativsystem og arkitektur som utviklingsmiljøet. Jeg åpnet en dump som .NET-kjøretiden skrev da et program krasjet (`DOTNET_DbgEnableMiniDump=1`), og en som jeg lagret ved et stoppunkt med **Feilsøking > Lagre dump som**.

**Kun min kode.** Alternativet i **Verktøy > Alternativer > Feilsøking** er på til å begynne med. Når alternativet er av, går **Gå inn** [inn i biblioteker](#decompiled-code).

## Hvis et stoppunkt ikke treffes {#if-a-breakpoint-is-not-hit}

- Bygg konfigurasjonen Debug. Release-kode er optimalisert, så det kan hende at en linje ikke lenger finnes for seg selv.
- Bygg på nytt hvis koden er endret siden forrige bygging.
