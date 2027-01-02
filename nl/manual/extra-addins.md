# Extra invoegtoepassingen (preview)

De opslagplaats [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) publiceert invoegtoepassingen die niet in het OpenDevelop-pakket zitten. Installeer ze via **Beheer van invoegtoepassingen** wanneer u ze nodig hebt.

> **Minder stabiel, minder ondersteuning.** Deze invoegtoepassingen zijn minder stabiel dan de invoegtoepassingen die met OpenDevelop worden geleverd. Ze krijgen ook minder ondersteuning. Reken op ontbrekende delen, niet-vertaalde labels en functies die niet op elk platform werken. Meld problemen in de [issues van OpenDevelop](https://github.com/lextudio/OpenDevelop/issues).

## Installeren {#install-them}

OpenDevelop 6.0 vertrouwt `lextudio/opendevelop-addins` vanaf het begin. De invoegtoepassingen ervan staan onder **Beschikbaar** in **Extra > Beheer van invoegtoepassingen**. Ze komen als `.odaddin`-bestanden uit de GitHub-releases van die opslagplaats.

1. Open **Extra > Beheer van invoegtoepassingen**.
2. Selecteer een invoegtoepassing in **Beschikbaar** en kies **Installeren**. Er verschijnt geen bevestigingsvenster.
3. Start OpenDevelop opnieuw. De invoegtoepassing wordt na de herstart geladen.

Het beheerprogramma biedt de nieuwste release van de opslagplaats aan. Als het nog een oudere toont, of een nieuwe invoegtoepassing niet toont, kiest u **Vernieuwen**: de lijst kan van een eerder bezoek komen.

De huidige release is `v6.0.2` en die werkt met OpenDevelop 6.0.0 en later. Ze voegt negen invoegtoepassingen toe: Python, PowerShell, de Firefox-debugger, de .NET MAUI-designer, Aspire, Azure Functions, AWS Lambda, Google Cloud en Copilot CLI for Chat. De andere invoegtoepassingen zijn dezelfde als in `v6.0.1`. De releaseopmerkingen van [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) en [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) noemen de wijzigingen en de bekende problemen.

Een invoegtoepassing die uw systeem niet ondersteunt, wordt niet geïnstalleerd. Op macOS toont **C++ Binding** "Cpp Binding cannot be installed here: it supports only windows, and this is macos." Ook **File Type Registerer** wordt op macOS niet geïnstalleerd.

De 29 invoegtoepassingen van `v6.0.2` zijn samen een download van ongeveer 330 MB. De designer voor Uno en WinUI is daarvan 117 MB, de .NET MAUI-designer 87 MB en Stride Game Studio 70 MB.

## De invoegtoepassingen {#the-addins}

Ik heb 14 invoegtoepassingen van `v6.0.1` geïnstalleerd in OpenDevelop 6.0.1 op macOS (Apple silicon): alle behalve Profiler, Codedekking, Container Manager, File Type Registerer, Stride Game Studio en C++ Binding. Ze werden allemaal geladen. Waar de laatste kolom `v6.0.1` noemt, heb ik het daar gezien. De rest komt van eerdere testbuilds en release candidates, op macOS als geen ander systeem wordt genoemd. Op Windows hebben de ontwikkelaars drie invoegtoepassingen van release `v6.0.0-rc12` geïnstalleerd met Beheer van invoegtoepassingen, in een late testversie van 6.0.0: C++ Binding, Reporting en Workflow Designer. Alle drie werden geladen. Iets oudere builds van de andere werden daar ook geladen. Onder Ubuntu hebben de ontwikkelaars Workflow Designer en Code Coverage geïnstalleerd met Beheer van invoegtoepassingen: Workflow Designer is gebruikt, met zijn dialoogvensters boven een zwevend venster, en Code Coverage is alleen geladen.

| Invoegtoepassing | Wat deze doet | Waar u deze vindt | Wat is gezien |
|---|---|---|---|
| [Python](python.md) | Codeaanvulling, uitvoeren, foutopsporing en tests voor Python | Open een `.py`-bestand | Kleuren en de melding over ty |
| [PowerShell](powershell.md) | Codeaanvulling, uitvoeren en foutopsporing van scripts | Open een `.ps1`-bestand | Codeaanvulling werkt |
| [Firefox-debugger](web-projects.md#debug-in-firefox) | Spoort fouten op in pagina's in Firefox | Een `launch.json`-configuratie van het type `firefox` | Wordt aangeboden voor een map |
| [.NET MAUI-designer](maui-designer.md) | Ontwerpt MAUI-pagina's | Open een MAUI-`.xaml`-bestand | Werkt, met hiaten |
| [Copilot CLI for Chat](chat.md#github-copilot) | Voegt GitHub Copilot toe aan Chat | **Weergave > Chat** | Staat als agent in de lijst |
| HTTP Client | Verzendt aanvragen uit `.http`-bestanden | **Extra > HTTP Client** | Werkt |
| Resource Editor | Bewerkt `.resx`-bestanden | Open een `.resx`-bestand | Werkt |
| Toolkit voor reguliere expressies | Test reguliere expressies | **Extra > Toolkit voor reguliere expressies** | Werkt |
| [Hex Editor](#hex-editor) | Toont binaire bestanden als hex | **Openen met...** op een bestand in **Projecten** | Werkt |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Ontwerpt activiteiten voor Windows Workflow Foundation (CoreWF) | Open een workflow-`.xaml`-bestand | Werkt |
| MewUI Designer | Ontwerpt vensters voor Aprillz.MewUI | Open een `.mxaml`-bestand | Werkt |
| [GTK Designer](#gtk-designer) | Ontwerpt vensters voor GTK 4 | Open een `.ui`-bestand voor GTK 4 | Werkt op Windows; `v6.0.1` ook op macOS |
| [Uno and WinUI Designer](#uno-and-winui-designer) | Ontwerpt XAML voor Uno Platform en WinUI | Open een `.xaml`-bestand van zo'n project | Nieuw in `v6.0.1` |
| Klassendiagram | Tekent de typen van een project | **Klassendiagram** in het contextmenu van het project | Werkt, met hiaten |
| Profiler | Legt CPU- en toewijzingsprofielen vast | **Analyse > Profiler** | Werkt, met hiaten |
| Codedekking | Toont welke code de tests hebben uitgevoerd | **Analyse > Test > Alle tests met codedekking uitvoeren** | Werkt, met hiaten |
| Container Manager | Toont containers en images | **Weergave > Containers** | Gedeeltelijk |
| [Google Cloud](google-cloud.md) | Toont `gcloud`, Cloud Run-services en logboeken, en implementeert in Cloud Run | **Extra > Google Cloud...** | Wordt geopend |
| [AWS Lambda](aws-lambda.md) | Toont `aws`, Lambda-functies en logboeken, en implementeert in Lambda | **Extra > AWS Lambda...** | Wordt geopend |
| [Azure Functions](azure-functions.md) | Maakt Azure Functions-projecten en voert ze lokaal uit | **Extra > Azure Functions...** | Wordt geopend |
| [Aspire](aspire.md) | Maakt Aspire-apps, voert de AppHost uit en koppelt de debugger | **Extra > Aspire...** | Werkt, met hiaten |
| Database Explorer | Bladert door databaseverbindingen | **Weergave > Database Explorer** | Venster wordt geopend |
| Codekwaliteit | Toont afhankelijkheidsmatrices van assembly’s | **Analyse > Codekwaliteit analyseren** | Wordt geopend |
| Icon Editor | Bewerkt `.ico`-bestanden | Open een `.ico`-bestand | Werkt op Windows; `v6.0.1` toont ook op macOS een pictogram |
| AddIn Scout | Bladert door de geladen AddIn-structuur | **Extra > AddIn Scout** | Werkt in `v6.0.1` |
| File Type Registerer | Registreert bestandstypen van OpenDevelop | **Extra > Opties > Algemeen > Bestandskoppelingen** | Alleen Windows |
| [Reporting](#report-designer) | Ontwerpt rapporten | Open een `.srd`-bestand | Werkt op Windows, met hiaten; `v6.0.1` opent er een op macOS |
| [Stride Game Studio](#stride-game-studio) | Host de asset- en scène-editors van Stride | Open het `.sdpkg`-bestand van een Stride-game | Werkt, met hiaten |
| [C++ Binding](cpp-projects.md) | Opent en bouwt C++-projecten | Open een `.vcxproj`-bestand | Werkt op Windows, met hiaten. Alleen Windows |

Voor de negen invoegtoepassingen die nieuw zijn in `v6.0.2`, hebben de ontwikkelaars alle negen met Beheer van invoegtoepassingen geïnstalleerd in OpenDevelop 6.0.2 onder Ubuntu (ARM64). Ze werden allemaal vermeld en geladen. De laatste kolom zegt wat daar is gezien. De pagina's van de invoegtoepassingen vertellen meer.

## Opmerkingen per invoegtoepassing {#notes-per-addin}

### HTTP Client {#http-client}

`.http`-bestanden krijgen syntaxiskleuring. Zet de cursor op een aanvraag en kies **Extra > HTTP Client > HTTP-aanvraag verzenden**, of dezelfde opdracht in het snelmenu. Het antwoord wordt geopend in een nieuw document met de statusregel, de headers en de body.

Alle opdrachten van deze invoegtoepassing staan in **Extra > HTTP Client**.

Dit werkt goed met een ASP.NET Core-project. Het sjabloon `webapi` maakt `Api.http` met een aanvraag `GET {{Api_HostAddress}}/weatherforecast/`:

1. Voer het project uit met **Project uitvoeren zonder foutopsporing**. Het venster Uitvoer toont het adres, zoals `Now listening on: http://localhost:5104`. `@Api_HostAddress` bovenaan `Api.http` heeft hetzelfde adres.
2. Zet de cursor op de regel met `GET` en verzend deze. Het antwoord toont `HTTP/1.1 200 OK` en de JSON-weersverwachting.

Het antwoorddocument wordt ongewijzigd geopend, dus **Alles opslaan** en builds vragen u niet om het op te slaan.

Een aanvraag die mislukt, toont een foutvenster met de reden, zoals "Request failed: Connection refused (127.0.0.1:18766)". Kies **Doorgaan** om het te sluiten.

### Resource Editor {#resource-editor}

Deze toont de **Naam**, het **Type**, de **Inhoud** en de **Opmerking** van elke resource, met een vak **Filter**.

### Hex Editor {#hex-editor}

Een binair bestand wordt in de teksteditor geopend. Om het als hex te zien, klikt u er in het venster **Projecten** met de rechtermuisknop op, kiest u **Openen met...** en vervolgens **Hex editor**.

De hex-editor toont de offset, de bytes en de tekst, 16 bytes per rij, met kolomlabels `0` tot en met `F`. Wanneer de editor smal is, verplaatst een horizontale schuifbalk de bytes en de tekst, en blijft de offsetkolom op zijn plaats.

De tekstkolom toont één teken voor elke byte: afdrukbare ASCII-tekens zoals ze zijn, en een punt voor elke andere byte.

Sleep over bytes in een van beide kolommen om ze te selecteren. De selectie wordt in die kolom gemarkeerd en in de andere omlijnd. Klikken op een byte zet de cursor erop, en een stippelkader markeert dezelfde byte in de andere kolom. Beide werken als de weergave is verschoven. Het kopiëren van bytes is niet uitgeprobeerd.

### Workflow Designer en MewUI Designer {#workflow-designer-and-mewui-designer}

Beide openen met een **Ontwerp**- en een bronweergave naast elkaar, en een werkset.

- **Workflow Designer:** maak een workflow van een van de sjablonen, of open een `.xaml`-bestand dat er een heeft. In een consoleproject toont de werkset van `v6.0.1` 43 activiteiten, en de statusregel meldt het aantal activiteiten in de workflow.
- **MewUI Designer:** het voorbeeld tekent het venster.

Met `v6.0.1` op macOS heb ik een workflow uit de sjabloon aan een consoleproject toegevoegd, een **WriteLine**-activiteit toegevoegd en de workflow tot het einde uitgevoerd. Ik heb ook een `.mxaml`-bestand geopend.

**Een fout in een workflow zoeken.** Selecteer een activiteit, kies de knop **Onderbrekingspunt** boven het ontwerp (Ctrl+E, B) en daarna **Uitvoeren**. De knoppen ernaast gaan verder:

| Knop | Wat deze doet | Toetsen |
|---|---|---|
| **Doorgaan** | Gaat door tot het volgende onderbrekingspunt | Ctrl+E, D |
| **Step** | Gaat naar de volgende activiteit, ook een binnenste | Ctrl+E, S |
| **Step Over** | Gaat naar de volgende activiteit op hetzelfde niveau en voert de binnenste uit zonder te stoppen | |
| **Step Out** | Gaat door totdat de activiteit rond deze wordt verlaten | |

Een onderbrekingspunt stopt voordat de activiteit wordt uitgevoerd, en het blijft bij de activiteit wanneer u de workflow wijzigt. Stappen van een stroomdiagram die niet zijn verbonden, worden ook getoond. De ontwikkelaars hebben een onderbrekingspunt en **Step Over** uitgeprobeerd met release `v6.0.0-rc12` op Windows. De andere knoppen en de rest van deze alinea volgen de opmerkingen bij de release en de broncode.

Het ontwerp toont de activiteit waarbij een uitvoering stopt.

De engine die de workflow uitvoert, komt van [Rehosted Workflow Designer](/nl/openavalon/showcase#rehosted-workflow-designer) van Andrei Oros.

### GTK Designer {#gtk-designer}

Deze voegt een tabblad **Ontwerp** toe aan `.ui`-bestanden die voor GTK 4 zijn gemaakt. Bestanden voor GTK 3 worden alleen in de teksteditor geopend. GTK 4 moet op uw computer zijn geïnstalleerd.

Een object dat u in de designer hernoemt, krijgt ook in de code de nieuwe naam, en **Ongedaan maken** neemt beide terug. De ontwikkelaars hebben een venster met de designer op Windows geopend. Ik heb het niet uitgeprobeerd.

Terwijl u een besturingselement binnen een box sleept, toont een lijn waar het terechtkomt. Hiervoor is OpenDevelop 6.0.1 nodig.

### Designer voor Uno en WinUI {#uno-and-winui-designer}

Het is de XAML-designer voor Uno Platform-projecten op Windows, macOS en Linux, en voor WinUI-projecten op Windows, met Hot Reload. Bouw het project voordat u de XAML ervan opent. Het voorbeeld van een WinUI-project is altijd licht. Behoud in **Extra > Opties** de Surface-host, de standaardinstelling: de Microsoft WinUI-host maakt geen deel uit van de invoegtoepassing. Ik heb deze invoegtoepassing geïnstalleerd, maar er geen project mee geopend.

### Rapportdesigner {#report-designer}

De invoegtoepassing **Reporting** ontwerpt rapporten, dat zijn `.srd`-bestanden. Kies **Bestand > Nieuw > Bestand** en zoek op `report` om een leeg rapport te maken. Een rapport heeft drie tabbladen: het ontwerp, de XML ervan in **XmlView** en een voorbeeld in **WpfPreview**.

U werkt met de muis:

- **Een item toevoegen:** sleep het uit het venster **Werkset** op een sectie, of selecteer het daar en teken het. Er zijn `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` en `Image`.
- **Wijzigen:** verplaats het, ook naar een andere sectie, of sleep aan de grepen. Teken een kader om meerdere items om ze te selecteren. Het venster **Eigenschappen** toont wat ze gemeen hebben.
- **Meer opdrachten:** klik met de rechtermuisknop op een item voor **Knippen**, **Kopiëren**, **Plakken**, **Verwijderen** en **Code weergeven**. Op een lege plek van een sectie is alleen **Plakken** aanwezig. De secties zelf kunnen niet worden verwijderd.

Een rapport uit SharpDevelop 4 behoudt bij het opslaan wat deze designer niet kent.

**Groepen en sortering** worden bewerkt in **Eigenschappen** of in een dialoogvenster. Het voorbeeld toont voorbeeldrijen, geen gegevens uit uw database, en het exporteert naar PDF.

Wat niet werkt zoals u misschien verwacht:

- `sum()` in de paginavoettekst telt alle rijen van het rapport op, niet die van de pagina, zoals in SharpDevelop 4.
- Een item met een tekst van meer dan 200 tekens kan mogelijk niet worden verwijderd.
- **Bestand > Openen** met de toetsen Ctrl+O doet niets zolang het ontwerp de focus heeft. Klik eerst in een ander venster.

Met `v6.0.1` op macOS heb ik een rapport dat op basis van de sjabloon was gemaakt, in de designer geopend. Ik heb het niet bewerkt.

De ontwikkelaars hebben de rest op Windows uitgeprobeerd met eigen builds van OpenDevelop en de invoegtoepassing. Met release `v6.0.0-rc12` hebben ze een item verplaatst, het rapport opgeslagen en het snelmenu geopend. De laatste twee punten van de lijst zijn met die release waargenomen.

### Stride Game Studio {#stride-game-studio}

De ontwikkelaars van OpenDevelop hebben met release `v6.0.0-rc9` op macOS scènes geopend. Er kan maar één Stride-game tegelijk geopend zijn.

Een game die met een oudere versie van Stride is gemaakt, moet worden geüpgraded, bijvoorbeeld van 4.3 naar 4.4. OpenDevelop vraagt eerst en somt op wat er verandert:

- **Overslaan** wijzigt niets. De game wordt niet geopend.
- **Upgrade** wijzigt het project en opent de game. Het oorspronkelijke projectbestand wordt bewaard in een map `.stride-backup-` met het tijdstip, naast de game.

Een upgrade kan assets kapotmaken, dus commit of kopieer de game eerst. Start OpenDevelop na **Overslaan** opnieuw: in release `v6.0.0-rc9` wordt tot dan geen Stride-game geopend, hoewel het bericht zegt dat u het bestand kunt sluiten en opnieuw openen.

Ik heb beide antwoorden uitgeprobeerd met een kleine game zonder assets, in een testversie van OpenDevelop 6.0.0 op macOS met Apple silicon.

### Klassendiagram {#class-diagram}

Kies **Klassendiagram** in het contextmenu van een project in het venster **Projecten**. Het maakt `<project>.cd` en tekent de typen van het project. De statusregel telt de typen en hun relaties.

Eigenschappen die een `record` in zijn primaire constructor declareert, worden niet getoond. Alleen de eigenschappen in de body van de record verschijnen.

### Profiler {#profiler}

**Analyse > Profiler > Huidig project profileren (CPU)** start het startproject en toont een klein venster, "Collecting samples...". Gebruik het programma en kies daarna **Stoppen en rapport tonen**. Het rapport wordt geopend als `cpu.nettrace`, met een tijdlijn en een **Aanroepboom**. De bestanden ervan worden bewaard in de map `.od/profiling` van de oplossing.

Bij een ASP.NET Core-project was het grootste deel van de aanroepboom het proces `dotnet run` (`Microsoft.DotNet.Cli...`), niet de webtoepassing. De profiler is niet uitgeprobeerd met een console- of desktopproject.

### Codedekking {#code-coverage}

**Analyse > Test > Alle tests met codedekking uitvoeren** bouwt de tests, voert ze uit met AltCover en opent het venster **Codedekking**.

Bij een xUnit-project uit het sjabloon `xunit` somde het venster de assembly’s van het testframework op (`xunit.core`, `Microsoft.TestPlatform...`) en meldde geen van hun code als bezocht. Het sjabloon heeft geen project dat wordt getest. De dekking van een afzonderlijk project onder test is niet uitgeprobeerd.

### Container Manager {#container-manager}

Het venster **Containers** vond het opdrachtregelprogramma `container` van Apple en toonde de versie en een aantal, zoals "1 containers (1 running), 8 images". De lijst zelf bleef leeg. **Extra > Container Manager...** is niet uitgeprobeerd.

De invoegtoepassing kleurt ook Dockerfiles. Zie [Dockerfile-kleuring en -voltooiing](dockerfile.md).

**Een .NET-project in een container debuggen.** Dit heb ik niet uitgeprobeerd. Het project moet op .NET 10 of nieuwer zijn gericht.

- **Add Container Launch Profile** in het contextmenu van een project schrijft een startprofiel met `"commandName": "Docker"`. Met dat profiel debugt F5 het project in een nieuwe Linux-container, en Ctrl+F5 voert het daar uit. De container wordt verwijderd wanneer het programma eindigt.
- **Attach Debugger** in de lijst met containers koppelt de debugger aan een .NET-programma in een actieve container.
- C# [Hot Reload](debugging.md#change-code-while-it-runs) werkt in een container. Met F5 is niets extra nodig. Met **Attach Debugger** moet de container zijn gestart met `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug`, en moet hij dezelfde build uitvoeren als in de uitvoermap van het project staat. Zo niet, dan bevat de uitvoer **Foutopsporing** een regel die begint met "No Hot Reload:" en de reden geeft, en kunt u zonder debuggen.
- Direct nadat u een project opent, worden de verwijzingen ervan nog geladen. OpenDevelop kan u dan vragen de wijziging even later opnieuw toe te passen.

Hot Reload is getest met een .NET 10-console-app in Apple's `container` op macOS met Apple silicon. Webprojecten, Docker, Podman, Windows en Linux zijn niet getest.

### Database Explorer {#database-explorer-and-chat}

Het venster toont **Verbinding toevoegen...** en een knooppunt **Databases**. De ontwikkelaars hebben op Linux en macOS een verbinding met SQLite gemaakt. Ik heb er geen uitgeprobeerd.

[Chat](chat.md) is onderdeel van OpenDevelop en geen invoegtoepassing die u installeert.

### Codekwaliteit {#code-quality}

Deze opent de **Code Quality Analyzer** met een tabblad **Afhankelijkheidsmatrix**, de knoppen **Assembly toevoegen** en **Assembly van huidig project toevoegen**, en "Please select an assembly". Het laden van een assembly is niet uitgeprobeerd.

### Toolkit voor reguliere expressies {#regular-expressions-toolkit}

Deze wordt geopend als documenttabblad. Typ een patroon in **Regex** en wat tekst in het vak eronder en kies **Zoeken**. De overeenkomsten worden vermeld met hun **Waarde**, **Index**, **Einde**, **Lengte** en **Groepen**. Alleen **Zoeken** is uitgeprobeerd.

### AddIn Scout {#addin-scout}

Het tabblad wordt geopend met links de lijst met invoegtoepassingen en hun paden en rechts details.

### Icon Editor {#addins-that-did-not-work}

Deze toont de afbeeldingen van een pictogram in alle formaten en kleurdiepten. De ontwikkelaars hebben het op Windows uitgeprobeerd, en ik heb met `v6.0.1` op macOS een pictogram geopend.

### StyleCop-regels {#stylecop}

De invoegtoepassing Source Analysis, die code met StyleCop controleerde, wordt niet meer uitgebracht. Als u haar hebt, verwijder haar dan in **Beheer van invoegtoepassingen**. Ze is niet nodig: [voeg het NuGet-pakket](packages.md#add-a-package) `StyleCop.Analyzers` aan uw C#-project toe. Wanneer u bouwt, meldt de compiler de regels als waarschuwingen met nummers zoals SA1300. Ik heb versie 1.2.0-beta.556 van het pakket uitgeprobeerd met een klein consoleproject op macOS en `dotnet build`, niet in de IDE.

## Een invoegtoepassing verwijderen {#remove-an-addin}

Selecteer haar in **Geïnstalleerd**, kies **Verwijderen** of **Uitschakelen** en start opnieuw. Zie [Invoegtoepassingen](addins.md).
