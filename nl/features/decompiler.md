---
title: 'Gratis .NET-decompiler en -debugger voor Windows, macOS en Linux'
description: Open een DLL of een NuGet-pakket als alleen-lezen C#-project, vind uw weg door de typen en debug de gedecompileerde code met onderbrekingspunten. Gratis en open source.
---

# Een .NET-bibliotheek decompileren en debuggen

Open een gecompileerde bibliotheek in OpenDevelop en ze wordt een alleen-lezen C#-project naast uw eigen project. U leest het met dezelfde editor, doorzoekt het met dezelfde opdrachten en stopt erin met dezelfde debugger. De decompiler is de engine van [ILSpy](https://github.com/icsharpcode/ILSpy).

![Het programma is gestopt op een onderbrekingspunt in de gedecompileerde code van Newtonsoft.Json, met de typen links en de variabelen eronder](../../features/images/decompiled-debugging.jpg)

Deze pagina gaat over 6.0.0 en later.

## Een DLL als project openen {#open}

Kies **Bestand > Openen > Assembly...** en selecteer een `.dll`, een `.exe` of een NuGet-pakket. U hebt geen oplossing nodig en er is niets te exporteren of in te stellen. De assembly verschijnt in het venster **Projecten**.

Daar ziet u de naamruimten, typen en leden, met de basistypen en afgeleide typen van elk type. Dubbelklik op een ervan om de code te openen.

[Een assembly lezen zonder de broncode](../manual/assemblies.md) bevat de stappen.

## Code debuggen waarvan u de broncode niet hebt {#debug}

Wanneer uw programma stopt, opent u een frame van een bibliotheek in het venster **Aanroepstack**. OpenDevelop decompileert de bibliotheek en toont de instructie die wordt uitgevoerd. Van daaruit werkt het zoals in uw eigen code:

- Stel onderbrekingspunten in het gedecompileerde bestand in. Ze worden opnieuw bereikt wanneer u het programma de volgende keer start.
- Stap door de instructies.
- Bekijk de lokale variabelen.

Als de debugger de oorspronkelijke symbolen en broncode van de bibliotheek vindt, toont hij die in plaats daarvan. [Code zonder broncode debuggen](../manual/debugging.md#decompiled-code) vertelt hoe dat werkt en wat u kunt doen wanneer er geen code wordt geopend.

## De rest van de IDE gebruiken {#in-the-ide}

- **Ga naar definitie** op een type uit een bibliotheek opent de code ervan.
- **Verwijzingen zoeken** gaat van uw code naar een geopende assembly en terug.
- **Analyseren** toont waar een type of lid wordt gebruikt.
- **IL weergeven** opent de IL, ook met de C#-instructies tussen de instructies.
- **Opslaan als C#-project...** schrijft de code naar een map.

Ook de zoekfunctie, metagegevenstabellen, resources en vergelijking van twee assembly’s van de decompiler zijn aanwezig. Als u ILSpy kent, zie dan [OpenDevelop gebruiken als vervanging van ILSpy](../manual/ilspy.md).

## Goed om te weten {#good-to-know}

- De code wordt gemaakt uit het gecompileerde bestand. Ze kan er anders uitzien dan de oorspronkelijke broncode, en een opgeslagen project kan mogelijk niet zonder wijzigingen worden gebouwd.
- Een grote bibliotheek kost tijd wanneer u haar voor het eerst debugt. De kernbibliotheek van .NET kostte op mijn computer 20 tot 25 seconden.
- Programma’s voor .NET Framework kunnen worden gelezen, maar niet gedebugd.

Ik heb dit op macOS en Linux uitgeprobeerd, meestal via de automatisering van de IDE, en de ontwikkelaars hebben de foutopsporing op Windows uitgeprobeerd. De pagina’s van de handleiding vermelden wat niet is uitgeprobeerd.

Volgende stap: [OpenDevelop installeren](../manual/installation.md).
