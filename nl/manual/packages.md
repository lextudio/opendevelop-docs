# NuGet-pakketten

Een NuGet-pakket is een bibliotheek die u aan een project toevoegt. OpenDevelop voegt pakketten toe, werkt ze bij en verwijdert ze in het venster **Pakketten beheren** en schrijft het resultaat in het projectbestand.

Deze stappen zijn op macOS uitgeprobeerd met een Windows Forms-project en de pakketbron nuget.org.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Gebruik een NuGet-pakket](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Een pakket toevoegen {#add-a-package}

1. Selecteer het project in het venster **Projecten**.
2. Kies **Project > Pakketten beheren...**. Het venster wordt geopend met het tabblad **Beschikbaar** en een lijst met populaire pakketten.
3. Typ een naam in het zoekvak en druk op Enter, of kies een pakket uit de lijst. Het deelvenster rechts toont details van het geselecteerde pakket, zoals de auteur, de versie, de licentie en de afhankelijkheden.
4. Druk op **Toevoegen** op de rij van het pakket.

![Het venster Pakketten beheren met het tabblad Beschikbaar](../../manual/images/manage-packages.png)

OpenDevelop voegt een regel aan het projectbestand toe, bijvoorbeeld:

```xml
<PackageReference Include="Serilog" Version="4.4.2" />
```

Het pakket wordt hersteld bij de volgende build. **Project > Pakketten herstellen** downloadt de pakketten waarnaar een project verwijst zonder te bouwen. Tot die tijd zegt het tabblad **Geïnstalleerd** "Not restored yet" bij het pakket.

**Pakketten herstellen** gebruikt de SDK die u in **Extra > Opties > Algemeen > .NET SDK** hebt gekozen. Het wordt niet uitgevoerd in de [Beperkte modus](workspace-trust.md). Ik heb beide op macOS uitgeprobeerd.

## Een pakket verwijderen of bijwerken {#remove-or-update-a-package}

Het tabblad **Geïnstalleerd** toont de pakketten van het project. Druk op **Verwijderen** op een rij om een pakket eruit te halen; de regel ervan wordt uit het projectbestand verwijderd. Het tabblad **Updates** toont de pakketten die een nieuwere versie hebben. Het was leeg in de test, dus bijwerken is niet uitgeprobeerd.

Het venster heeft meer tabbladen: **Recent**, **Afhankelijkheden**, **Consolideren** en **Centrale pakketten**. Die zijn niet uitgeprobeerd.

## Pakketten van de hele oplossing {#solution-packages}

Vanaf 6.0.1 werkt **Pakketten beheren** ook op alle projecten tegelijk. Selecteer de oplossing in het venster **Projecten**, klik er met de rechtermuisknop op en kies **Pakketten beheren...**. Dit werkt op projecten in SDK-stijl. Een oplossing met één project telt als dat project.

- **Geïnstalleerd** heeft één rij voor elk pakket, met de hoogste versie die een project gebruikt. De details tonen de projecten en hun versies.
- **Updates** toont een pakket zodra één project achterloopt. **Alles bijwerken** werkt elk project bij dat achterloopt.
- **Beheren** op een rij toont de projecten, elk met een selectievakje. In **Geïnstalleerd** en **Beschikbaar** betekent een vinkje dat het project het pakket heeft: zet het vinkje om het pakket te installeren, haal het weg om het te verwijderen. Een project dat het pakket heeft, houdt zijn versie. Gebruik **Updates** of **Consolideren** om de versie te wijzigen. In **Updates** kunt u alleen projecten aanvinken die een oudere versie hebben.

Als uw oplossing de versies bijhoudt in `Directory.Packages.props`, wijzigt een update de gedeelde versie. Die geldt dan ook voor projecten die u niet hebt aangevinkt, en deze worden bij hun volgende build hersteld. Een project met `VersionOverride` wijzigt alleen zijn eigen versie. Deze versies worden ook getoond in de pakketbeheerder, het venster **Projecten** en het venster **Eigenschappen**.

Een project met meerdere `PackageReference`-vermeldingen voor één pakket, bijvoorbeeld één voor elk doelframework, wordt niet bijgewerkt. De melding zegt dat u het projectbestand moet bewerken. `packages.config` wordt hier niet ondersteund.

## Terwijl een bewerking wordt uitgevoerd {#package-operations}

Vanaf 6.0.1 geeft de regel onderaan het venster aan wat er gebeurt, met een voortgangsbalk erboven. De regel noemt elke wijziging en haar nummer, zoals **Serilog bijwerken naar 4.4.2 in Lib (2 van 4)**. Eerst worden alle projecten gewijzigd en daarna worden ze samen hersteld. Tijdens het herstellen toont de regel de tijd en de laatste regel van de uitvoer.

Druk op **Annuleren** naast de regel, of op Escape, om te stoppen. Wat op dat moment al hersteld is, blijft, en de rest wordt teruggedraaid. Het venster sluiten annuleert niet.

Als een project niet kan worden hersteld, wordt het bestand weer zoals het daarvoor was, net als in Visual Studio. De andere projecten blijven gewijzigd. In `Directory.Packages.props` worden de versies die het mislukte project gebruikt teruggezet, voor alle projecten. OpenDevelop overschrijft geen bestand dat andere wijzigingen bevat, en de melding zegt dat.

## Pakketbronnen {#package-sources}

De vervolgkeuzelijst boven het zoekvak kiest waar wordt gezocht. De lijst is die in **Extra > Opties > Pakketbeheer > Pakketbronnen**. Vink **Prereleases opnemen** aan om previewversies te zien; dit is niet uitgeprobeerd.

## De controle van handtekeningen {#signatures}

NuGet controleert de handtekening van een pakket voordat het wordt geïnstalleerd. Als deze controle op uw computer mislukt hoewel het pakket goed is, kunt u haar op macOS en Linux uitschakelen: vink **Handtekeningen van NuGet-pakketten niet controleren** aan in **Extra > Opties > Pakketbeheer > Algemeen**. Zonder de controle merkt niemand een vervalst of gewijzigd pakket op, dus laat haar aan, tenzij u dit nodig hebt. Op Windows controleert NuGet altijd. Deze optie heb ik niet uitgeprobeerd.

## De Package Manager Console {#the-package-manager-console}

**Weergave > Pakketbeheerconsole** opent een tabblad van het venster **Terminal** met de naam "Package Manager Console" met de naam van het project. Het werd geopend en toonde een lege prompt. Wat het accepteert, is niet uitgeprobeerd.
