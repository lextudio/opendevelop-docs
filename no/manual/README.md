# Brukerhåndbok for OpenDevelop

Denne håndboken er for deg som bruker OpenDevelop til å skrive programmer. Den beskriver versjon 6.0.0 på Windows, macOS og Ubuntu, som er de [støttede systemene](installation.md#supported-systems). Andre Linux-distribusjoner støttes etter beste evne.

## Begynn her {#start-here}

1. [Installere OpenDevelop](installation.md): Last det ned, start det og velg en .NET SDK.
2. [Ditt første prosjekt](first-project.md): Opprett, bygg og kjør en konsollapp.
3. [Prosjekter og løsninger](projects.md): Åpne en løsning, legg til filer og referanser, og velg oppstartsprosjektet.

Sidene nedenfor er gruppert etter hva du trenger: Opplæringer lærer deg noe mens du gjør det, veiledninger hjelper deg med en oppgave, og referansesider har fakta du kan slå opp.

## Opplæringer {#tutorials}

- [Ditt første prosjekt](first-project.md): Opprett, bygg og kjør en konsollapp.
- [Flere prosjekter i én løsning](../../manual/several-projects.md): Legg til et klassebibliotek, referer til det og kjør.
- [Gjennomganger](walkthroughs.md): korte veiledninger for C#, skrivebords-, web- og mobilprogrammer, feilsøking, Git, Chat og tillegg.

## Veiledninger {#everyday-work}

### Klargjøre {#setting-up-the-ide}

- [Installere OpenDevelop](installation.md): Last det ned, start det og velg en .NET SDK.
- [OpenDevelop i nettleseren](../../manual/web.md): Bruk utviklingsmiljøet i Chrome eller Edge uten å installere det (forhåndsversjon), og se hvor filene dine er.
- [Legge nettversjonen på din egen server](../../manual/web-server.md): Tilby den fra din egen adresse.
- [Skrifter, farger og temaer](../../manual/appearance.md): temaet i utviklingsmiljøet, skriften i redigeringsprogrammet og fargene i koden.
- [Vinduer, paneler og oppsett](../../manual/windows.md): Vis og skjul paneler, lagre og bruk oppsett, og se hvor oppsett lagres.
- [Tillegg](../../manual/addins.md): Installer, oppdater og fjern tillegg med Tilleggsadministrasjon.
- [Ekstra tillegg (forhåndsversjon)](../../manual/extra-addins.md): tilleggene i repositoriet opendevelop-addins.
- [HTML IntelliSense](../../manual/html-intellisense.md): Installer språkserveren for HTML-filer.
- [Utheving og fullføring for Dockerfile](../../manual/dockerfile.md): Fargelegg Dockerfiler og installer språkserveren for dem.

### Skrive kode {#write-code}

- [Prosjekter og løsninger](projects.md): Åpne en løsning, legg til filer og referanser, og velg oppstartsprosjektet.
- [Redigere kode](../../manual/editor.md): fullføring, navigering, søk, refaktorering og formatering.
- [Bokmerker](../../manual/bookmarks.md): Merk linjer og hopp mellom dem.
- [Chat og kodefullføring med KI](../../manual/chat.md): Arbeid med en kodeagent som du installerer selv.
- [Oversette .resx-filer](../../manual/translator.md): Rediger oversettelser og kontroller dem.
- [Oversette mange filer sammen](../../manual/translation-projects.md): én liste, med de samme termene, for alle filene i en app.
- [Søk](../../manual/search.md): Finn tekst i filer og les panelet Søkeresultater.
- [NuGet-pakker](../../manual/packages.md): Legg til, fjern og gjenopprett pakkene i et prosjekt.
- [Tekstmaler (T4)](../../manual/text-templates.md): Kjør `.tt`-maler som skriver kode eller tekst.
- [Visuelle designere](../../manual/designers.md): designvisningen av XAML-filer og skjemaer.
- [F#-prosjekter](../../manual/fsharp.md): hva som virker i F#, rekkefølgen på filer, skript, tester og feilsøking.
- [Visual Basic og F# med WPF og Windows Forms](../../manual/vb-fsharp-desktop.md): maler, designeren og en begrensning i byggingen.
- [C++-prosjekter](../../manual/cpp-projects.md): hva du må installere på Windows, og hva feilmeldingene betyr.

### Bygge, kjøre og teste {#build-run-and-test}

- [Bygging](../../manual/building.md): byggekommandoer, konfigurasjoner, feil og pakker.
- [Feil og oppgaver](../../manual/problems.md): panelene Feilliste og Oppgaveliste.
- [Feilsøking](debugging.md): stoppunkter, trinnvis kjøring, variabler og startprofiler.
- [Enhetstesting](../../manual/unit-testing.md): Finn, kjør og feilsøk tester med panelet Enhetstester.
- [Webprosjekter](../../manual/web-projects.md): Opprett og kjør ASP.NET Core-prosjekter: Web API, Razor Pages, MVC, Blazor, gRPC.
- [Android SDK og emulatorer](../../manual/android.md): Android SDK Manager og Enhetsbehandling.
- [Android-apper](../../manual/android-apps.md): Bygg en Android-app og kjør den i emulatoren, fra kommandolinjen og med Feilsøking.
- [iOS-apper](../../manual/ios-apps.md): Bygg en iOS-app og kjør den i Simulator, fra kommandolinjen og med Feilsøking.
- [Publisere et program](../../manual/publishing.md): Lag et diskbilde, en pakke, en Android-app eller en mappe for en webserver.
- [Lese en assembly uten kildekoden](../../manual/assemblies.md): Åpne en .dll eller .exe som et skrivebeskyttet prosjekt med C#-filer.
- [Bruke OpenDevelop i stedet for ILSpy](../../manual/ilspy.md): søk, Analyser, metadata, IL, sammenligning og PDB-filer.

### Andre verktøy {#other-tools}

- [Git](../../manual/git.md): Se endrede filer og linjer, commit, sammenlign og les historikken.
- [GitHub](../../manual/github.md): Logg på, og klon og åpne et repositorium.
- [Terminalen](../../manual/terminal.md): en kommandolinje i utviklingsmiljøet.
- [C# og F# Interactive](../../manual/interactive.md): Kjør kode mens du skriver den inn, uten et prosjekt.
- [Google Cloud](../../manual/google-cloud.md): Se Cloud Run-tjenester og logger, og distribuer til Cloud Run med `gcloud` (tillegg i forhåndsversjon).
- [AWS Lambda](../../manual/aws-lambda.md): Se Lambda-funksjoner og logger, og distribuer til Lambda med `dotnet lambda` (tillegg i forhåndsversjon).
- [Azure Functions](../../manual/azure-functions.md): Opprett og kjør Azure Functions-prosjekter lokalt med Core Tools (tillegg i forhåndsversjon).

### Løse problemer {#fix-problems}

- [Problemløsing](troubleshooting.md): hva du gjør når en bygging, designeren, testene eller redigeringsprogrammet ikke virker.

## Referanse {#reference}

- [Prosjekttyper og språk](../../manual/templates.md): vinduet Nytt prosjekt, og hvilken mal som passer til hvilken oppgave.
- [Hurtigtaster](../../manual/shortcuts.md): hurtigtastene i menyene på ett sted.
- [Alternativer-vinduet](../../manual/options.md): hva hver side i Verktøy > Alternativer er til, med lenker til sidene som forklarer dem.
- [Startsiden og Hjelp-menyen](start-page.md): Åpne nylige løsninger igjen, og se Web-lenkene og Om-vinduet.

## Forklaringer {#explanation}

- [.NET-kjøretiden og .NET SDK](../../manual/dotnet-sdks.md): hvilken .NET som kjører utviklingsmiljøet, og hvilken som bygger prosjektene dine.
- [Hvorfor OpenDevelop spør om du stoler på en mappe](../../manual/workspace-trust.md): hva begrenset modus stopper, og hvorfor.
- [Hvordan kode får fargene sine](../../manual/coloring.md): grammatikken, språktjenesten og innstillingene for hver av dem.

## Skrive en side {#write-a-page}

Hvis en side mangler eller er feil, kan du se [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Få hjelp {#getting-help}

Spørsmål, ideer og feilrapporter er alle velkomne som [GitHub-saker](https://github.com/lextudio/OpenDevelop/issues). Oppgi hvilken versjon du bruker, fra **Hjelp > Om**, og hvilket operativsystem.

## Skrivemåter {#conventions}

**Bygg > Bygg løsning** betyr: Åpne menyen **Bygg** og velg **Bygg løsning**. **Verktøy > Alternativer** åpner alternativvinduet; navnene etter det er kategorien og siden i det vinduet.

Hurtigtaster er skrevet for Windows og Linux. På macOS virker Command i stedet for Ctrl, så Ctrl+S er også Command+S. macOS beholder noen hurtigtaster for seg selv. Du kan endre alle hurtigtaster i **Verktøy > Alternativer > Generelt > Tastatur**.
