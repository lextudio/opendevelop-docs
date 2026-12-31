# Een assembly lezen zonder de broncode {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

OpenDevelop toont een gecompileerd .NET-programma of -bibliotheek als C#-code. Gebruik het om te zien hoe een bibliotheek die u gebruikt werkt, of om in een programma te kijken dat u hebt gebouwd. De decompiler is de engine van [ILSpy](https://github.com/icsharpcode/ILSpy).

Een assembly wordt geopend als alleen-lezen project in het venster **Projecten**. Het venster **Assembly's** van eerdere versies is verdwenen. Zie [OpenDevelop gebruiken als vervanging van ILSpy](ilspy.md) voor meer functies van de decompiler, zoals **Analyseren**, metagegevenstabellen en vergelijken.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [In code kijken zonder de broncode](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Een assembly openen {#open-an-assembly}

1. Kies **Bestand > Openen > Assembly...**.
2. Kies een of meer `.dll`- of `.exe`-bestanden, een NuGet-pakket (`.nupkg`) of een programma dat als één bestand is gepubliceerd.

Hiervoor hebt u geen oplossing nodig. Als er een geopend is, verschijnt de assembly naast de projecten ervan.

Een pakket kan dezelfde bibliotheek voor meerdere versies van .NET bevatten. OpenDevelop vraagt dan welke **Te openen assembly's** u wilt, en die voor de nieuwste .NET is al geselecteerd. Als u er twee opent, hebben beide dezelfde naam in het venster **Projecten**; de eerste regels van elk bestand vermelden uit welke het komt.

### Andere manieren {#other-ways-in}

- **Bestand > Openen > Openen vanuit actief proces...** toont de .NET-programma’s die onder uw account draaien. Selecteer er een om de assembly’s te zien en voeg de gewenste toe, of kies **Startassembly toevoegen**.
- **Bestand > Openen > Assembly openen vanuit GAC...** is alleen op Windows aanwezig.
- **Ga naar definitie** op een type of lid van een bibliotheek opent de code wanneer er geen broncode is.
- Open tijdens het debuggen een frame zonder broncode. Zie [Code zonder broncode debuggen](debugging.md#decompiled-code).

De assembly’s die u zelf hebt geopend, worden bij de volgende start weer geopend. Die welke OpenDevelop voor een definitie heeft geopend, niet. Klik er met de rechtermuisknop op in het venster **Projecten** en kies **Sluiten** om er een te sluiten.

## Een type of lid zoeken {#find-a-type}

Vouw de assembly in het venster **Projecten** uit om de naamruimten te zien. Vouw een naamruimte uit om de typen te zien, en een type om de leden te zien. Een type heeft ook **Basistypen** en, als andere typen ervan kunnen worden afgeleid, **Afgeleide typen**.

- Klik één keer op een type of lid om te zien welk bestand de code bevat. De map **Bron** wordt geopend en een kader markeert het bestand. Wat u hebt aangeklikt, blijft geselecteerd, en er wordt geen bestand geopend.
- Dubbelklik op een type of lid om de code op de juiste regel te openen.
- Klik er met de rechtermuisknop op en kies **Weergeven in broncode** om naar het bestand in het venster te gaan. Hetzelfde menu bevat **Analyseren**, **Decompile to new tab** en **Save Code...**.

De map **Bron** bevat alle C#-bestanden van de assembly, één voor elk type, en is eerst gesloten. Ook het bestand dat u in de editor hebt, is daar gemarkeerd.

<a id="the-toolbar"></a>

## De code lezen {#read-the-code}

Open een type of een bestand in **Bron**. Het tabblad ervan heeft een slot en **[decompiled]** achter de naam. U kunt de code lezen en kopiëren, maar niet wijzigen.

De eerste regels vermelden waar de code vandaan komt: de assembly en de versie ervan, het bestand of het pakket, en de versies van de decompiler-engine en van OpenDevelop. Wanneer de assembly een PDB heeft, behouden lokale variabelen de namen uit de broncode.

- **Ga naar definitie** en **Verwijzingen zoeken** werken zoals in uw eigen code. **Verwijzingen zoeken** gaat ook tussen uw code en een geopende assembly, in beide richtingen.
- **Basissymbolen zoeken** en **Afgeleide symbolen zoeken** tonen de typen boven en onder een type.
- **Microsoft Docs doorzoeken...** opent de documentatie van een .NET-type of -lid in uw webbrowser.
- **IL weergeven** opent de [IL](ilspy.md#read-il) van een type of methode.

Deze items staan in het menu dat met een rechtermuisklik op een naam wordt geopend. De eerste keer kan het menu **Ga naar definitie**, **Verwijzingen zoeken** en de twee erna missen, omdat OpenDevelop de naam nog opzoekt. Open het menu opnieuw.

## Opslaan als project {#save-as-a-project}

Klik met de rechtermuisknop op de assembly in het venster **Projecten**, kies **Opslaan als C#-project...** en kies een map. OpenDevelop maakt daarin een map met de naam van de assembly. Als die map bestaat en niet leeg is, wordt niets opgeslagen. Selecteer meerdere assembly’s en kies **Opslaan als oplossing...** om ze samen op te slaan.

Een bericht vermeldt hoeveel delen niet konden worden gedecompileerd. Ook resources worden opgeslagen, en gecompileerde XAML wordt weer `.xaml`-bestanden.

De opgeslagen code is een begin en kan mogelijk niet zonder wijzigingen worden gebouwd. Het project van een .NET Standard-bibliotheek kan verwijzen naar bestanden van de .NET-runtime op uw computer. Als het niet wordt gebouwd, vervangt u deze verwijzingen door de NuGet-pakketten die de bibliotheek gebruikt.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Opties {#options}

**Extra > Opties > Decompiler** stelt de C#-versie en de stijl van de code in. Na **OK** worden geopende assembly’s opnieuw gedecompileerd. Zie [de opties van de decompiler](ilspy.md#options).

Schakel **Code zonder symbolen decompileren tijdens foutopsporing** uit als u tijdens een foutopsporingssessie geen gedecompileerde code wilt.

## Uitgeprobeerd en niet uitgeprobeerd {#tried-and-not-tried}

Ik heb deze stappen op macOS en Linux uitgeprobeerd met Newtonsoft.Json, Serilog, de bibliotheken van .NET en eigen programma’s, meestal via de automatisering van de IDE. Op Windows hebben de ontwikkelaars het openen vanuit de GAC en vanuit een actief proces uitgeprobeerd.

Ik heb de typen en leden in het venster **Projecten** met Newtonsoft.Json uitgeprobeerd in een testversie van 6.0.0 op macOS, via de automatisering, niet met een echte muis.
