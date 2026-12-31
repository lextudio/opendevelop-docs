---
description: Maak, bouw en voer uw eerste C#-console-app uit in OpenDevelop, en open een project dat u al hebt.
---

# Uw eerste project

Op deze pagina maakt u een console-app, bouwt u deze en voert u deze uit.

De pagina gaat over de versie die u installeert. De [webversie](web.md) kan minder projecttypen uitvoeren en heeft [eigen stappen](web.md#make-a-project).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Een project openen dat u al hebt](walkthroughs/open-existing-project.md), [C# leren](walkthroughs/learn-csharp.md), [Uw eerste consoleprogramma](walkthroughs/first-console-program.md), [Visual Basic leren](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Het project maken {#create-the-project}

1. Kies **Bestand > Nieuw > Oplossing**. Het venster voor een nieuw project wordt geopend. Het kan even duren voordat de lijst met sjablonen is gevuld.
2. Typ `console` in het zoekvak, selecteer **Console App** en kies **Volgende**. De sjablonen komen uit de .NET SDK, dus sjablonen die u met `dotnet new install` hebt geïnstalleerd, staan ook in de lijst.
3. Voer de projectnaam `HelloWorld` in en kies een locatie. De oplossing krijgt dezelfde naam, tenzij u die wijzigt.
4. Laat **Map voor oplossing maken** geselecteerd en kies **Maken**.

OpenDevelop maakt een oplossingsbestand, `HelloWorld.slnx`, en een map voor het project, en opent de oplossing. Het venster **Projecten** toont de inhoud en `Program.cs` wordt in de editor geopend. Gebeurt dat niet, dubbelklik dan daar op het bestand; ik heb deze stap niet in de definitieve versie geprobeerd.

![De nieuwe oplossing in het venster Projecten en Program.cs in de editor](../../manual/images/first-project.png)

Een sjabloon kan eigen opties hebben, zoals het doelframework. Deze staan in de tweede stap van het venster, naast de naam. [Projecttypen en talen](templates.md) beschrijft beide stappen.

## Bouwen en uitvoeren {#build-and-run}

1. Kies **Bouwen > Oplossing bouwen** of druk op Ctrl+Shift+B (Cmd+Shift+B op macOS). Het venster **Uitvoer** toont wat de build doet. Als er fouten in de code worden gevonden, staan die in het venster **Foutenlijst**; dubbelklik op een fout om ernaartoe te gaan.
2. Kies **Foutopsporing > Uitvoeren zonder foutopsporing** of druk op Ctrl+F5 (Alt+F5 op macOS). Het programma start.
3. Druk op F5 om het in plaats daarvan in de debugger uit te voeren. [Foutopsporing](debugging.md) laat zien wat u daar kunt doen.

## Een project openen dat u al hebt {#open-a-project-you-already-have}

Kies **Bestand > Openen > Project/Oplossing** en selecteer een oplossing of een projectbestand. De projecten moeten [in SDK-stijl](projects.md#sdk-style) zijn; converteer oudere projecten eerst.

Als de map nieuw is voor OpenDevelop, vraagt het programma eerst of u de map vertrouwt. Bij het bouwen van een project, het openen van een designer of het uitvoeren van een analyzer kan code uit die map worden uitgevoerd. Kies daarom alleen **Map vertrouwen** als u weet waar de map vandaan komt. Kies anders **Beperkte modus**: u kunt de bestanden dan lezen en bewerken, met eenvoudige kleuring, maar niet bouwen, uitvoeren, debuggen of testen.

**Extra > Werkruimtevertrouwen** toont de mappen die u vertrouwt. U kunt daar de geopende map vertrouwen of het vertrouwen intrekken.

Een oplossing die u in OpenDevelop maakt, wordt vertrouwd: ik heb een consoleproject gemaakt en het meteen gebouwd.

## Toevoegen aan de oplossing {#add-to-the-solution}

- Een nieuw bestand of een nieuwe map: klik met de rechtermuisknop op het project in het venster **Projecten** en gebruik het menu **Toevoegen**.
- Nog een project: klik met de rechtermuisknop op de oplossing en kies **Toevoegen**.
- Een NuGet-pakket: kies **Project > Pakketten beheren**.

Als de oplossing meerdere projecten heeft die kunnen worden uitgevoerd, selecteer dan in het venster **Projecten** het project dat moet starten en kies **Project > Als startproject instellen**.
