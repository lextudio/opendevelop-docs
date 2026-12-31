# Projecten en oplossingen

Een **oplossing** groepeert de projecten die bij elkaar horen, en een **project** bouwt één programma of bibliotheek. Het venster **Projecten** toont beide als structuur: de oplossing, de projecten ervan en de bestanden en afhankelijkheden van elk project. Als het venster niet zichtbaar is, opent u het via het menu **Weergave**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Een project openen dat u al hebt](walkthroughs/open-existing-project.md), [Werken met meerdere projecten](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Een oplossing openen {#open-a-solution}

Kies **Bestand > Openen > Project/Oplossing** (Ctrl+Shift+O) en selecteer een oplossingsbestand (`.sln` of `.slnx`) of een projectbestand. Een projectbestand wordt in een eigen oplossing geopend. Zie [Uw eerste project](first-project.md) als u een nieuwe wilt maken.

### Wanneer OpenDevelop al geopend is {#choose-a-window}

Vanaf 6.0.1: als u OpenDevelop opnieuw start met bestanden om te openen, bijvoorbeeld via een bestandsbeheerder of op de opdrachtregel, vraagt het **In welk venster wilt u** ze **openen**. Kies een van de geopende vensters of **Nieuw venster** en klik op **OK**. **Annuleren** opent niets. Een oplossing, project of map wordt altijd in een eigen venster geopend.

## Projecten moeten in SDK-stijl zijn {#sdk-style}

OpenDevelop ondersteunt alleen projecten in SDK-stijl. Het bestand van zo’n project noemt een SDK, meestal op de eerste regel:

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

Een oud projectbestand heeft een `ToolsVersion`, importeert zelf bestanden zoals `Microsoft.CSharp.targets` en vermeldt elk bronbestand. Vaak staat er een `packages.config` naast. Zo’n project wordt niet ondersteund, ook niet wanneer een deel ervan lijkt te werken. Converteer het eerst:

- **Met een hulpprogramma:** vraag in Visual Studio op Windows de moderniseringsagent van GitHub Copilot om uw projecten naar SDK-stijl te converteren. Deze zet ook `packages.config` om in pakketverwijzingen. Zie [Conversie naar SDK-stijl](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion) in de documentatie van Microsoft. De eerdere .NET Upgrade Assistant is verouderd.
- **Met de hand:** maak een nieuw project van hetzelfde type en voeg er uw bronbestanden, pakketten en verwijzingen aan toe. Microsoft beschrijft [het projectbestand](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files).

Ik heb het hulpprogramma niet geprobeerd.

C++-projecten (`.vcxproj`) zijn de uitzondering. Ze hebben een invoegtoepassing nodig en werken alleen op Windows: zie [C++-projecten](cpp-projects.md).

## Een map openen {#open-a-folder}

**Bestand > Openen > Map openen** opent een map waarvoor geen oplossing nodig is. Het venster **Projecten** toont dan een **Mapweergave** van de bestanden, zonder `node_modules`, en de titel van het venster geeft dit aan. Met de knop **Schakelen tussen oplossingen en beschikbare weergaven** van het venster wisselt u tussen de map en de oplossingen die erin zijn gevonden.

De mapweergave volgt bestanden en mappen die andere programma’s maken, hernoemen of verwijderen, dus u hebt **Vernieuwen** niet nodig. Ik heb dit gecontroleerd op macOS met Apple silicon, niet op Windows of Linux.

## Op bestanden gebaseerde C#-apps {#file-based-apps}

Een enkel `.cs`-bestand met `#:`-instructies, dat `dotnet run` zonder project uitvoert, werkt in de IDE. Open de map ervan en daarna het bestand: de editor analyseert het als zo’n programma. **Bouwen > Op bestanden gebaseerde app bouwen** bouwt het. **Bouwen > Op bestanden gebaseerde app naar project converteren** schrijft een project in een map naast het bestand en behoudt het bestand.

Het bestand heeft geen instructie nodig: een `.cs`-bestand met instructies op het hoogste niveau of een statische `Main`-methode werkt ook, tenzij de map of een bovenliggende map een C#-project heeft (`.csproj` of `.shproj`). Het bestand hoort dan bij dat project.

| Wat u wilt doen | Opdracht |
|---|---|
| Het bestand debuggen, met onderbrekingspunten | F5, of **Fouten opsporen in op bestanden gebaseerde app** in het contextmenu van de editor |
| Het uitvoeren in het venster **Terminal** | Ctrl+F5 (Alt+F5 op macOS), of **Op bestanden gebaseerde app uitvoeren** in het contextmenu van de editor |

De twee opdrachten van het contextmenu werken ook zonder geopende map of terwijl er een oplossing is geopend. Als er een oplossing is geopend, start F5 de oplossing.

In een geopende map starten F5 en Ctrl+F5 het bestand in de actieve editor. Als dat bestand niet zelfstandig kan worden uitgevoerd, wordt er een ander programma in de map gezocht, zoals het enige `.cs`-bestand van deze soort op het hoogste niveau. Zijn er meerdere, dan vraagt OpenDevelop u het bestand te openen dat u wilt uitvoeren.

Wilt u het programma argumenten of omgevingsvariabelen geven, kies dan **Foutopsporing > Startinstellingen van op bestanden gebaseerde app**. Hiermee wordt een bestand naast het programma geopend, zoals `hello.run.json` voor `hello.cs`. Stel daar `commandLineArgs` in. F5 en Ctrl+F5 gebruiken dit.

Ik heb dit geprobeerd met een klein programma in een testversie van 6.0.0 op macOS met Apple silicon: het onderbrekingspunt, de variabelen en de uitvoer werkten. De argumenten heb ik via de automatisering van de IDE geprobeerd. Windows en Linux heb ik niet geprobeerd.

## Node-projecten {#node-projects}

OpenDevelop heeft ook Node-projecten (`.nodeproj`). In een map met een `package.json` biedt **Schakelen tussen oplossingen en beschikbare weergaven** aan er een te maken.

Een nieuw project wordt op macOS geladen. Windows en Linux heb ik niet gecontroleerd.

## Toevoegen aan een project {#add-to-a-project}

Het menu **Project** en het contextmenu van het venster **Projecten** hebben dezelfde opdrachten onder **Toevoegen**:

| Wat u wilt doen | Opdracht |
|---|---|
| Een project in de oplossing maken | **Toevoegen > Nieuw project** |
| Een bestand maken op basis van een sjabloon, zoals een klasse | **Toevoegen > Nieuw item** |
| Een leeg bestand of een lege map maken | **Toevoegen > Nieuw bestand**, **Toevoegen > Nieuwe map** |
| Een bestand of map gebruiken die al bestaat | **Toevoegen > Bestaand bestand toevoegen**, **Toevoegen > Bestaande map toevoegen** |

Sommige opdrachten verschijnen alleen waar ze zinvol zijn. **Toevoegen > Nieuw project** is er bijvoorbeeld bij een oplossing.

Vanaf 6.0.1 heeft **Toevoegen > Nieuw item** sjablonen voor **WPF-venster**, **WPF-gebruikersbesturingselement**, **WPF-pagina** en **WPF-resourcewoordenlijst**, en voor **Windows-formulier** en **Windows Forms-gebruikersbesturingselement**, in C# en Visual Basic. Ze staan bovenaan in de lijst, en alleen in een project dat WPF of Windows Forms gebruikt (`UseWPF` of `UseWindowsForms`). Een nieuw C#-bestand krijgt de hoofdnaamruimte van het project, gevolgd door de namen van zijn mappen.

Een nieuwe map verschijnt meteen in het venster en u typt de naam in de rij ervan, net als wanneer u iets [hernoemt](#rename).

### Bestanden neerzetten, kopiëren en verplaatsen {#drop-and-paste}

U kunt bestanden met de muis of het klembord in een project plaatsen:

- **Vanuit Verkenner of Finder:** zet bestanden of mappen neer op een project, een map of een bestand in het venster **Projecten**, of kopieer ze daar en plak ze in het venster. OpenDevelop kopieert ze naar het project.
- **Binnen het venster:** sleep een bestand naar een andere map om het te verplaatsen. Houd Ctrl ingedrukt om het te kopiëren. Een bestand dat u naar een ander project sleept, wordt gekopieerd.
- **Met het toetsenbord:** Ctrl+X, Ctrl+C en Ctrl+V werken in het venster.

Wanneer u een bestand op een ander bestand van het project neerzet, vraagt OpenDevelop waar het naartoe gaat. Met **Onder dat bestand** gaat het bij dat bestand horen, zoals `Form1.Designer.cs` bij `Form1.cs` hoort. Met **In de map ervan** komt het naast het bestand.

Een bestand met dezelfde naam wordt pas na een vraag vervangen. Wanneer u een formulier of een venster verplaatst, hernoemt, kopieert, uitsluit, opneemt of verwijdert, gaan de designer- en resourcebestanden ervan mee.

Het venster toont ook elk bestand van een project, zoals Razor-pagina’s, opmaakmodellen en afbeeldingen.

Deze sectie is gebaseerd op de broncode en de releaseopmerkingen. Ik heb dit niet geprobeerd.

Het venster volgt bestanden die een ander programma in een projectmap maakt of verwijdert. U kunt ook met de rechtermuisknop in het venster klikken en **Vernieuwen** kiezen om de structuur opnieuw van de schijf te laden.

### Instellen hoe een bestand wordt gebouwd {#file-properties}

Selecteer een bestand in het venster **Projecten**. Het venster **Eigenschappen** bevat deze instellingen van het bestand:

- **Buildactie** geeft aan wat de build met het bestand doet, zoals `Compile`, `Content`, `Resource` of `None`. De lijst bevat de acties van het project.
- **Naar uitvoermap kopiëren** geeft aan of het bestand naast het programma wordt gekopieerd.
- **Aangepaste tool** en **Naamruimte van aangepaste tool** noemen het hulpprogramma dat code uit het bestand maakt, zoals bij [tekstsjablonen](text-templates.md).

Een wijziging wordt meteen in het projectbestand geschreven. Dit geldt niet voor C++-projecten. Ik heb dit nog niet geprobeerd.

## De typen en leden van een bestand bekijken {#types-in-a-file}

U kunt een C#-bestand van een project uitvouwen in het venster **Projecten**. Daaronder staan de typen ervan, en onder een type de leden.

- Dubbelklik op een type of lid om het bestand op die regel te openen. Met één klik wordt het alleen geselecteerd.
- Dubbelklik op het bestand zelf om het te openen, zoals voorheen.
- Enter opent het geselecteerde bestand ook. Deze toets heb ik nog niet geprobeerd.

De lijst volgt de editor: wanneer u de code wijzigt, is de lijst bijgewerkt kort nadat u stopt met typen. U hoeft het bestand niet op te slaan.

Code die `#if` in de huidige configuratie van het project weglaat, staat niet in de lijst. Een bestand met alleen instructies op het hoogste niveau heeft geen typen om te tonen. Bestanden die bij elkaar horen, zoals `Form1.Designer.cs`, blijven onder hun hoofdbestand staan, boven de typen.

Ik heb dit geprobeerd met klassen, records, enums en interfaces in een testversie van 6.0.0 op macOS met Apple silicon, via de automatisering van de IDE. De ontwikkelaars van OpenDevelop hebben het op Windows geprobeerd. Zie voor een gecompileerde assembly [Een type of een lid zoeken](assemblies.md#find-a-type).

## Bestanden verwijderen {#delete}

Klik met de rechtermuisknop op een bestand of map in het venster **Projecten** en kies **Verwijderen**. De eerste keer vraagt OpenDevelop ook waar verwijderde bestanden naartoe gaan: **Naar prullenbak** of **Definitief verwijderen**. Met **Annuleren** wordt niets verwijderd en komt de vraag de volgende keer terug. Op macOS en Linux is de prullenbak de prullenmand (Trash) van het systeem.

OpenDevelop onthoudt uw antwoord. Wilt u het wijzigen, gebruik dan **Bestanden verwijderen via de prullenbak** in **Extra > Opties > Algemeen > Laden/opslaan**. Als de prullenbak een bestand niet accepteert, blijft het bestand waar het is.

In de mapweergave werken **Naam wijzigen** en **Verwijderen** voor bestanden. In het menu van een map staan ze niet.

De Delete-toets doet hetzelfde voor wat u hebt geselecteerd, ook voor meerdere bestanden tegelijk. Op een Mac is dit de toets met het opschrift “delete”. Een map blijft in het venster staan wanneer het laatste bestand ervan is verwijderd.

**Alle bestanden tonen** op de werkbalk van het venster toont ook de bestanden die niet bij het project horen. Wilt u er een toevoegen, klik er dan met de rechtermuisknop op en kies **In project opnemen**. Ik heb de knop, en de opdracht van de Delete-toets met het laatste bestand van een map, geprobeerd in een testversie van 6.0.0 op macOS via de automatisering van de IDE. De toets zelf, meerdere bestanden en **In project opnemen** heb ik niet geprobeerd.

Ik heb **Verwijderen** in het menu geprobeerd op macOS met Apple silicon, niet op Windows of Linux.

## Een ontbrekend bestand verwijderen {#missing-files}

Een project kan een bestand noemen dat niet meer op de schijf staat. Wilt u het uit het project halen, klik er dan met de rechtermuisknop op in het venster **Projecten** en kies **Verwijderen** of **Uit project verwijderen**. Ik heb **Verwijderen** op macOS geprobeerd.

## Verwijzingen en pakketten {#references-and-packages}

**Project > Verwijzing toevoegen** voegt een ander project of een assembly toe aan het geselecteerde project. **Project > Pakketten beheren** installeert NuGet-pakketten; zie [Bouwen](building.md#packages).

## Het startproject {#the-startup-project}

Uitvoeren en debuggen starten het **startproject**. Klik met de rechtermuisknop op een project en kies **Als startproject instellen** om het te wijzigen. Als een oplossing meer dan één programma heeft, klikt u met de rechtermuisknop op de oplossing en kiest u **Startprojecten configureren**.

F5 (debuggen) en Ctrl+F5 (uitvoeren zonder de debugger) starten altijd het startproject, wat er ook in het venster **Projecten** is geselecteerd.

Op Windows houdt Ctrl+F5 het venster van een consoleprogramma open totdat u op een toets drukt. Ik heb dit niet geprobeerd. Op macOS en Linux draait het programma in het deelvenster **Terminal**, tenzij u **Consoleprogramma's uitvoeren in het venster Terminal, dat hun invoer ontvangt** uitschakelt in **Extra > Opties > Foutopsporing**.

F5 debugt elk project dat op **Starten** is ingesteld, niet alleen het eerste. **Stoppen** beëindigt ze allemaal, en **Opnieuw starten** bouwt en start ze allemaal weer. Zie [Meerdere programma’s debuggen](debugging.md#debug-several-programs). Per keer worden slechts één webpagina en één Android-app gedebugd; de andere pagina’s worden in uw gewone browser geopend, en een andere Android-app wordt zonder de debugger uitgevoerd. De uitvoer Foutopsporing noemt de pagina die niet wordt gedebugd.

Ik heb F5 en **Stoppen** geprobeerd met twee consoleprojecten op macOS met Apple silicon, en F5 en Ctrl+F5 met een geselecteerd bestand of de geselecteerde oplossing op Windows, met testversies van 6.0.0. **Opnieuw starten**, webpagina’s en Android-apps heb ik niet geprobeerd.

De opdrachten **Project uitvoeren** en **Project uitvoeren zonder foutopsporing** in hetzelfde menu starten één project, ongeacht welk project het startproject is.

## Dockerfile en Containerfile {#dockerfile-and-containerfile}

Een bestand met de naam `Dockerfile` of `Containerfile` is een van de bestanden van een project. Andere bestanden zonder extensie, zoals `README` en `Makefile`, zijn dat niet.

Een `Dockerfile` die ik buiten de IDE in de map van een consoleproject had geschreven, verscheen vanzelf.

## Gedeelde projecten {#shared-projects}

Een gedeeld project (`.shproj`) bevat bronbestanden die andere projecten compileren alsof het hun eigen bestanden zijn. Het heeft zelf geen uitvoer. OpenDevelop laadt het: het verschijnt met zijn bestanden in het venster **Projecten**, en een project dat het `.projitems`-bestand ervan importeert, bouwt die bestanden. Ik heb dit geprobeerd met een consoleproject op macOS; de bestanden waren met de hand geschreven, niet in de IDE gemaakt.

## Het projectbestand bewerken {#edit-the-project-file}

Klik met de rechtermuisknop op een project en kies **Projectbestand bewerken** om het `.csproj`-bestand in de editor te wijzigen. **Project > Projectopties** toont de instellingen van het project in een venster; zie [Opties van een project](building.md#project-options). Kies **Eigenschappen** om de eigenschappen van het geselecteerde item te zien.

Wanneer u een bestand wijzigt dat een project importeert, zoals `Directory.Build.props`, `Directory.Build.targets` of `Directory.Packages.props`, wordt de wijziging vanaf 6.0.1 van kracht zonder opnieuw te starten. Dit werkt ook voor een nieuw bestand met een van deze namen en voor een wijziging door Git of een andere editor. OpenDevelop bekijkt deze bestanden wanneer u naar het IDE-venster terugkeert, wanneer u er een opslaat en na een Git-opdracht in de IDE. Voor wijzigingen van buitenaf moet **Externe wijzigingen in bestanden detecteren** in **Extra > Opties > Algemeen > Laden/opslaan** ingeschakeld zijn, zoals standaard het geval is.

## De bestanden op de schijf zoeken {#find-the-files-on-disk}

Klik met de rechtermuisknop op een project of bestand voor deze opdrachten:

- **Map openen in Verkenner** toont de map in uw bestandsbeheer. Vanaf 6.0.1 heet dit op macOS **Map openen in Finder** en op Linux **Map openen in bestandsbeheer**.
- **Uitvoermap openen** toont waar de build het programma schrijft.
- **Openen in terminal** start een terminal in die map.

De eerste twee opdrachten gebruiken het bestandsbeheer van uw systeem. Ik heb ze niet op macOS en Linux geprobeerd.

## Naam wijzigen {#rename}

Klik met de rechtermuisknop op een bestand, een map, een project of een oplossingsmap in het venster **Projecten** en kies **Naam wijzigen**. F2 doet hetzelfde voor het geselecteerde item, en u kunt ook de oplossing hernoemen. Het instellingenbestand ervan krijgt dan ook de nieuwe naam.

U typt de nieuwe naam in de rij van de structuur:

- De huidige naam is geselecteerd, bij een bestand alleen het deel vóór de eerste punt.
- Met Enter wordt de nieuwe naam overgenomen, en met een klik ergens anders ook. Met Escape blijft de oude naam behouden.
- Een naam die niet mogelijk is, wordt tijdens het typen gemarkeerd, met de reden eronder. Enter doet dan niets. Als u de rij verlaat, blijft de oude naam behouden en vermeldt de statusbalk waarom.

Ik heb het typen daar nog niet geprobeerd.

Een bestand dat in de editor is geopend, blijft onder de nieuwe naam geopend, met de wijzigingen die u nog niet hebt opgeslagen. Een nieuwe naam die een ander bestand al heeft, verandert niets.

Alleen het bestand krijgt de nieuwe naam. Wilt u een klasse hernoemen in alle bestanden die deze gebruiken, zie dan [de editor](editor.md#rename).

Met testversies van 6.0.0 heb ik op macOS met Apple silicon een oplossing, een bestand, een geopend bestand met niet-opgeslagen wijzigingen en een map hernoemd, via de automatisering van de IDE. Linux heb ik niet geprobeerd.
