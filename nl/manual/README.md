# Gebruikershandleiding van OpenDevelop

Deze handleiding is voor mensen die OpenDevelop gebruiken om programma’s te schrijven. De handleiding beschrijft versie 6.0.0 op Windows, macOS en Ubuntu, de [ondersteunde systemen](installation.md#supported-systems). Andere Linux-distributies worden naar beste vermogen ondersteund.

## Begin hier {#start-here}

1. [OpenDevelop installeren](installation.md): downloaden, starten en een .NET SDK kiezen.
2. [Uw eerste project](first-project.md): een console-app maken, bouwen en uitvoeren.
3. [Projecten en oplossingen](projects.md): een oplossing openen, bestanden en verwijzingen toevoegen en het startproject kiezen.

De pagina’s hieronder zijn gegroepeerd op wat u nodig hebt: zelfstudies leren u iets door het te doen, instructies helpen bij een taak en naslagpagina’s bevatten feiten om op te zoeken.

## Zelfstudies {#tutorials}

- [Uw eerste project](first-project.md): een console-app maken, bouwen en uitvoeren.
- [Meerdere projecten in één oplossing](../../manual/several-projects.md): een klassenbibliotheek toevoegen, ernaar verwijzen en uitvoeren.
- [Rondleidingen](walkthroughs.md): korte handleidingen voor C#, desktop-, web- en mobiele programma’s, foutopsporing, Git, Chat en invoegtoepassingen.

## Instructies {#everyday-work}

### Inrichten {#setting-up-the-ide}

- [OpenDevelop installeren](installation.md): downloaden, starten en een .NET SDK kiezen.
- [OpenDevelop in de browser](../../manual/web.md): de IDE in Chrome of Edge gebruiken zonder deze te installeren (preview), en waar uw bestanden staan.
- [De webversie op uw eigen server zetten](../../manual/web-server.md): de webversie vanaf een eigen adres aanbieden.
- [Lettertypen, kleuren en thema’s](../../manual/appearance.md): het thema van de IDE, het lettertype van de editor en de kleuren van de code.
- [Vensters, hulpvensters en indelingen](../../manual/windows.md): hulpvensters tonen en verbergen, indelingen opslaan en toepassen, en waar indelingen worden opgeslagen.
- [Invoegtoepassingen](../../manual/addins.md): invoegtoepassingen installeren, bijwerken en verwijderen met Beheer van invoegtoepassingen.
- [Extra invoegtoepassingen (preview)](../../manual/extra-addins.md): de invoegtoepassingen van de opslagplaats opendevelop-addins.
- [HTML IntelliSense](../../manual/html-intellisense.md): de taalserver voor HTML-bestanden installeren.
- [Dockerfile-kleuring en -voltooiing](../../manual/dockerfile.md): Dockerfiles kleuren en de taalserver ervoor installeren.

### Code schrijven {#write-code}

- [Projecten en oplossingen](projects.md): een oplossing openen, bestanden en verwijzingen toevoegen en het startproject kiezen.
- [Code bewerken](../../manual/editor.md): voltooiing, navigatie, zoeken, herstructureren en opmaken.
- [Bladwijzers](../../manual/bookmarks.md): regels markeren en ertussen springen.
- [Chat en AI-codevoltooiing](../../manual/chat.md): werken met een codeeragent die u zelf installeert.
- [.resx-bestanden vertalen](../../manual/translator.md): vertalingen bewerken en controleren.
- [Veel bestanden samen vertalen](../../manual/translation-projects.md): één lijst, met dezelfde termen, voor alle bestanden van een app.
- [Zoeken](../../manual/search.md): tekst in bestanden zoeken en het venster Zoekresultaten lezen.
- [NuGet-pakketten](../../manual/packages.md): de pakketten van een project toevoegen, verwijderen en herstellen.
- [Tekstsjablonen (T4)](../../manual/text-templates.md): `.tt`-sjablonen uitvoeren die code of tekst schrijven.
- [Visuele designers](../../manual/designers.md): de ontwerpweergave van XAML-bestanden en formulieren.
- [F#-projecten](../../manual/fsharp.md): wat in F# werkt, de volgorde van bestanden, scripts, tests en foutopsporing.
- [Visual Basic en F# met WPF en Windows Forms](../../manual/vb-fsharp-desktop.md): sjablonen, de designer en een beperking bij het bouwen.
- [C++-projecten](../../manual/cpp-projects.md): wat u op Windows moet installeren en wat de foutberichten betekenen.

### Bouwen, uitvoeren en testen {#build-run-and-test}

- [Bouwen](../../manual/building.md): bouwopdrachten, configuraties, fouten en pakketten.
- [Fouten en taken](../../manual/problems.md): de vensters Foutenlijst en Takenlijst.
- [Foutopsporing](debugging.md): onderbrekingspunten, stappen, variabelen en startprofielen.
- [Unittests uitvoeren](../../manual/unit-testing.md): tests zoeken, uitvoeren en debuggen met het venster Unittests.
- [Webprojecten](../../manual/web-projects.md): ASP.NET Core-projecten maken en uitvoeren: Web API, Razor Pages, MVC, Blazor, gRPC.
- [Android SDK en emulators](../../manual/android.md): Android SDK Manager en Apparaatbeheer.
- [Android-apps](../../manual/android-apps.md): een Android-app bouwen en in de emulator uitvoeren, vanaf de opdrachtregel en met Foutopsporing.
- [iOS-apps](../../manual/ios-apps.md): een iOS-app bouwen en in de Simulator uitvoeren, vanaf de opdrachtregel en met Foutopsporing.
- [Een programma publiceren](../../manual/publishing.md): een schijfkopie, een pakket, een Android-app of een map voor een webserver maken.
- [Een assembly lezen zonder de broncode](../../manual/assemblies.md): een .dll of .exe openen als alleen-lezen project met C#-bestanden.
- [OpenDevelop gebruiken als vervanging van ILSpy](../../manual/ilspy.md): zoeken, Analyseren, metagegevens, IL, vergelijken en PDB-bestanden.

### Andere hulpprogramma’s {#other-tools}

- [Git](../../manual/git.md): gewijzigde bestanden en regels bekijken, committen, vergelijken en de geschiedenis lezen.
- [GitHub](../../manual/github.md): aanmelden, en een opslagplaats klonen en openen.
- [De terminal](../../manual/terminal.md): een opdrachtregel binnen de IDE.
- [C# en F# Interactive](../../manual/interactive.md): code uitvoeren zodra u die invoert, zonder project.
- [Google Cloud](../../manual/google-cloud.md): Cloud Run-services en logboeken bekijken, en met `gcloud` implementeren in Cloud Run (invoegtoepassing in preview).
- [AWS Lambda](../../manual/aws-lambda.md): Lambda-functies en logboeken bekijken, en met `dotnet lambda` implementeren in Lambda (invoegtoepassing in preview).
- [Azure Functions](../../manual/azure-functions.md): Azure Functions-projecten lokaal maken en uitvoeren met Core Tools (invoegtoepassing in preview).

### Problemen oplossen {#fix-problems}

- [Probleemoplossing](troubleshooting.md): wat u kunt doen wanneer een build, de designer, de tests of de editor niet werken.

## Naslag {#reference}

- [Projecttypen en talen](../../manual/templates.md): het venster voor een nieuw project en welk sjabloon bij welke taak past.
- [Sneltoetsen](../../manual/shortcuts.md): de sneltoetsen van de menu’s op één plaats.
- [Het optievenster](../../manual/options.md): waar elke pagina van Extra > Opties voor is, met koppelingen naar de pagina’s die ze uitleggen.
- [Startpagina en het menu Help](start-page.md): recente oplossingen opnieuw openen, de webkoppelingen en het infovenster.

## Uitleg {#explanation}

- [De .NET-runtime en de .NET SDK](../../manual/dotnet-sdks.md): welke .NET de IDE uitvoert en welke uw projecten bouwt.
- [Waarom OpenDevelop vraagt of u een map vertrouwt](../../manual/workspace-trust.md): wat de beperkte modus tegenhoudt, en waarom.
- [Hoe code kleuren krijgt](../../manual/coloring.md): de grammatica, de taalservice en de instellingen voor elk.

## Een pagina schrijven {#write-a-page}

Als een pagina ontbreekt of niet klopt, zie [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Hulp krijgen {#getting-help}

Vragen, ideeën en foutmeldingen zijn allemaal welkom als [GitHub-issues](https://github.com/lextudio/OpenDevelop/issues). Vermeld welke versie u gebruikt, uit **Help > Info**, en welk besturingssysteem.

## Conventies {#conventions}

**Bouwen > Oplossing bouwen** betekent: open het menu **Bouwen** en kies **Oplossing bouwen**. **Extra > Opties** opent het optievenster; de namen erna zijn de categorie en de pagina in dat venster.

Sneltoetsen zijn geschreven voor Windows en Linux. Op macOS werkt Command in plaats van Ctrl, dus Ctrl+S is ook Command+S. macOS houdt sommige sneltoetsen voor zichzelf. U kunt elke sneltoets wijzigen in **Extra > Opties > Algemeen > Toetsenbord**.
