# Brukerhåndbok for OpenDevelop

Denne håndboken er for deg som bruker OpenDevelop til å skrive programmer. Den beskriver versjon 6.0.2 på Windows, macOS og Ubuntu, som er de [støttede systemene](installation.md#supported-systems). Andre Linux-distribusjoner støttes etter beste evne.

## Begynn her {#start-here}

1. [Installere OpenDevelop](installation.md): Last det ned, start det og velg en .NET SDK.
2. [Ditt første prosjekt](first-project.md): Opprett, bygg og kjør en konsollapp.
3. [Prosjekter og løsninger](projects.md): Åpne en løsning, legg til filer og referanser, og velg oppstartsprosjektet.

Sidene nedenfor er gruppert etter hva du trenger: Opplæringer lærer deg noe mens du gjør det, veiledninger hjelper deg med en oppgave, og referansesider har fakta du kan slå opp.

## Opplæringer {#tutorials}

- [Ditt første prosjekt](first-project.md): Opprett, bygg og kjør en konsollapp.
- [Flere prosjekter i én løsning](several-projects.md): Legg til et klassebibliotek, referer til det og kjør.
- [Gjennomganger](walkthroughs.md): korte veiledninger for C#, skrivebords-, web- og mobilprogrammer, feilsøking, Git, Chat og tillegg.

## Veiledninger {#everyday-work}

### Klargjøre {#setting-up-the-ide}

- [Installere OpenDevelop](installation.md): Last det ned, start det og velg en .NET SDK.
- [OpenDevelop i nettleseren](web.md): Bruk utviklingsmiljøet i Chrome eller Edge uten å installere det (forhåndsversjon), og se hvor filene dine er.
- [Legge nettversjonen på din egen server](web-server.md): Tilby den fra din egen adresse.
- [Skrifter, farger og temaer](appearance.md): temaet i utviklingsmiljøet, skriften i redigeringsprogrammet og fargene i koden.
- [Vinduer, paneler og oppsett](windows.md): Vis og skjul paneler, lagre og bruk oppsett, og se hvor oppsett lagres.
- [Tillegg](addins.md): Installer, oppdater og fjern tillegg med Tilleggsadministrasjon.
- [Ekstra tillegg (forhåndsversjon)](extra-addins.md): tilleggene i repositoriet opendevelop-addins.
- [HTML IntelliSense](html-intellisense.md): Installer språkserveren for HTML-filer.
- [Utheving og fullføring for Dockerfile](dockerfile.md): Fargelegg Dockerfiler og installer språkserveren for dem.

### Skrive kode {#write-code}

- [Prosjekter og løsninger](projects.md): Åpne en løsning, legg til filer og referanser, og velg oppstartsprosjektet.
- [Redigere kode](editor.md): fullføring, navigering, søk, refaktorering og formatering.
- [Bokmerker](bookmarks.md): Merk linjer og hopp mellom dem.
- [Chat og kodefullføring med KI](chat.md): Arbeid med en kodeagent som du installerer selv.
- [Oversette .resx-filer](translator.md): Rediger oversettelser og kontroller dem.
- [Oversette mange filer sammen](translation-projects.md): én liste, med de samme termene, for alle filene i en app.
- [Søk](search.md): Finn tekst i filer og les panelet Søkeresultater.
- [NuGet-pakker](packages.md): Legg til, fjern og gjenopprett pakkene i et prosjekt.
- [Tekstmaler (T4)](text-templates.md): Kjør `.tt`-maler som skriver kode eller tekst.
- [Visuelle designere](designers.md): designvisningen av XAML-filer og skjemaer.
- [F#-prosjekter](fsharp.md): hva som virker i F#, rekkefølgen på filer, skript, tester og feilsøking.
- [Visual Basic og F# med WPF og Windows Forms](vb-fsharp-desktop.md): maler, designeren og en begrensning i byggingen.
- [C++-prosjekter](cpp-projects.md): hva du må installere på Windows, og hva feilmeldingene betyr.
- [Python](python.md): fullføring, kjøring, feilsøking og tester for Python (tillegg i forhåndsversjon).
- [PowerShell](powershell.md): skriv, kjør og feilsøk skript og Pester-tester (tillegg i forhåndsversjon).
- [.NET MAUI-designer](maui-designer.md): design MAUI-sider på macOS, Windows og Linux (tillegg i forhåndsversjon).

### Bygge, kjøre og teste {#build-run-and-test}

- [Bygging](building.md): byggekommandoer, konfigurasjoner, feil og pakker.
- [Feil og oppgaver](problems.md): panelene Feilliste og Oppgaveliste.
- [Feilsøking](debugging.md): stoppunkter, trinnvis kjøring, variabler og startprofiler.
- [Enhetstesting](unit-testing.md): Finn, kjør og feilsøk tester med panelet Enhetstester.
- [Webprosjekter](web-projects.md): Opprett og kjør ASP.NET Core-prosjekter: Web API, Razor Pages, MVC, Blazor, gRPC.
- [Android SDK og emulatorer](android.md): Android SDK Manager og Enhetsbehandling.
- [Android-apper](android-apps.md): Bygg en Android-app og kjør den i emulatoren, fra kommandolinjen og med Feilsøking.
- [iOS-apper](ios-apps.md): Bygg en iOS-app og kjør den i Simulator, fra kommandolinjen og med Feilsøking.
- [Publisere et program](publishing.md): Lag et diskbilde, en pakke, en Android-app eller en mappe for en webserver.
- [Lese en assembly uten kildekoden](assemblies.md): Åpne en .dll eller .exe som et skrivebeskyttet prosjekt med C#-filer.
- [Bruke OpenDevelop i stedet for ILSpy](ilspy.md): søk, Analyser, metadata, IL, sammenligning og PDB-filer.

### Andre verktøy {#other-tools}

- [Git](git.md): Se endrede filer og linjer, commit, sammenlign og les historikken.
- [GitHub](github.md): Logg på, og klon og åpne et repositorium.
- [Terminalen](terminal.md): en kommandolinje i utviklingsmiljøet.
- [C# og F# Interactive](interactive.md): Kjør kode mens du skriver den inn, uten et prosjekt.
- [Google Cloud](google-cloud.md): Se Cloud Run-tjenester og logger, og distribuer til Cloud Run med `gcloud` (tillegg i forhåndsversjon).
- [AWS Lambda](aws-lambda.md): Se Lambda-funksjoner og logger, og distribuer til Lambda med `dotnet lambda` (tillegg i forhåndsversjon).
- [Azure Functions](azure-functions.md): Opprett og kjør Azure Functions-prosjekter lokalt med Core Tools (tillegg i forhåndsversjon).

### Løse problemer {#fix-problems}

- [Problemløsing](troubleshooting.md): hva du gjør når en bygging, designeren, testene eller redigeringsprogrammet ikke virker.

## Referanse {#reference}

- [Prosjekttyper og språk](templates.md): vinduet Nytt prosjekt, og hvilken mal som passer til hvilken oppgave.
- [Hurtigtaster](shortcuts.md): hurtigtastene i menyene på ett sted.
- [Alternativer-vinduet](options.md): hva hver side i Verktøy > Alternativer er til, med lenker til sidene som forklarer dem.
- [Startsiden og Hjelp-menyen](start-page.md): Åpne nylige løsninger igjen, og se Web-lenkene og Om-vinduet.

## Forklaringer {#explanation}

- [.NET-kjøretiden og .NET SDK](dotnet-sdks.md): hvilken .NET som kjører utviklingsmiljøet, og hvilken som bygger prosjektene dine.
- [Hvorfor OpenDevelop spør om du stoler på en mappe](workspace-trust.md): hva begrenset modus stopper, og hvorfor.
- [Hvordan kode får fargene sine](coloring.md): grammatikken, språktjenesten og innstillingene for hver av dem.

## Skrive en side {#write-a-page}

Hvis en side mangler eller er feil, kan du se [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Få hjelp {#getting-help}

Spørsmål, ideer og feilrapporter er alle velkomne som [GitHub-saker](https://github.com/lextudio/OpenDevelop/issues). Oppgi hvilken versjon du bruker, fra **Hjelp > Om**, og hvilket operativsystem.

## Skrivemåter {#conventions}

**Bygg > Bygg løsning** betyr: Åpne menyen **Bygg** og velg **Bygg løsning**. **Verktøy > Alternativer** åpner alternativvinduet; navnene etter det er kategorien og siden i det vinduet.

Hurtigtaster er skrevet for Windows og Linux. På macOS virker Command i stedet for Ctrl, så Ctrl+S er også Command+S. macOS beholder noen hurtigtaster for seg selv, så noen få kommandoer har en annen tast der: **Kjør uten feilsøker** er Alt+F5. Du kan endre alle hurtigtaster i **Verktøy > Alternativer > Generelt > Tastatur**.

Fra 6.0.1 er tastene de samme som i Visual Studio, med mindre du velger et annet [tastoppsett](shortcuts.md).
