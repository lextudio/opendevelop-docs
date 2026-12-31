# OpenDevelop gebruiken als vervanging van ILSpy

[ILSpy](https://github.com/icsharpcode/ILSpy) is de open-source .NET-decompiler. OpenDevelop heeft de engine en de meeste functies ervan in de IDE, zodat u een gecompileerde bibliotheek kunt bestuderen zonder een ander programma.

Begin met [Een assembly lezen zonder de broncode](assemblies.md): daar staat hoe u een assembly opent, de code ervan leest en opslaat. Deze pagina gaat over de functies die u van ILSpy kent.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [In code kijken zonder de broncode](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Wat in 6.0 is verplaatst {#moved}

Vóór 6.0 had de decompiler van OpenDevelop een eigen venster **Assembly's**. Nu:

| In ILSpy en vóór 6.0 | Vanaf 6.0.0 |
|---|---|
| De boom met assembly’s | Het venster **Projecten**. Elke assembly is een alleen-lezen project |
| Naamruimten, typen en leden in de boom | [Onder de assembly](assemblies.md#find-a-type) in het venster **Projecten** |
| Basistypen en afgeleide typen in de boom | Onder elk type. Ook **Basissymbolen zoeken** en **Afgeleide symbolen zoeken** in het menu van de editor |
| **Metadata**, **Verwijzingen** en **Resources** | Onder de assembly in het venster **Projecten** |
| Het menu van een assembly | Het menu van de assembly in het venster **Projecten** |
| De vensters **Zoeken** en **Analyseren** | Dezelfde vensters |

De decompilerwerkbalk bevat het zoeken, de assemblylijsten, de taal, de C#-versie en **Opties...**. **Venster > Vensterindeling toepassen > Decompilerindeling** zet het venster **Zoeken** boven de code en het venster **Analyseren** eronder.

## Zoeken {#search}

Kies de zoekknop van de decompilerwerkbalk en typ een naam. Een voorvoegsel beperkt het zoeken:

| Voorvoegsel | Vindt |
|---|---|
| `t:` | typen, bijvoorbeeld `t:JsonConvert` |
| `m:` | leden |
| `n:` | naamruimten |
| `a:` | assembly’s |
| `c:` | constanten |
| `/.../` | namen die overeenkomen met een reguliere expressie |
| `inassembly:` en `innamespace:` | alleen in die assembly of naamruimte |

Voor de laatste rij hoeft u niet te typen: klik met de rechtermuisknop in de code en kies **Zoekopdracht beperken tot deze assembly** of **Zoekopdracht beperken tot deze naamruimte**. Dubbelklikken op een resultaat opent het bestand van het project op de juiste plek.

Het zoeken omvat de geopende assembly’s. Klik met de rechtermuisknop op de assembly en kies **Afhankelijkheden laden** om de bibliotheken op te nemen die een assembly gebruikt.

## IL lezen {#read-il}

Klik met de rechtermuisknop op een type of methode in de code en kies **IL weergeven**. Voor een methode zet **IL met C# weergeven** ook de C#-instructies tussen de instructies.

De talenlijst van de decompilerwerkbalk heeft ook **C#**, **IL** en **IL with C#**. Die geldt voor wat de decompiler zelf toont; de bestanden van een project blijven C#.

## Zoeken waar iets wordt gebruikt {#find-where-something-is-used}

Klik met de rechtermuisknop op een type of lid in de code en kies **Analyseren**. Het venster **Analyseren** toont groepen zoals **Used By**, **Uses**, **Implements** en **Implemented By**; welke dat zijn, hangt af van wat u hebt gekozen. Open een groep om de zoekopdracht ervan uit te voeren. De groep toont dan het aantal resultaten en de tijd, zoals **Used By (3 in 57ms)**. Een groep die niets vindt, blijft leeg en toont geen getal.

Dubbelklikken op een resultaat opent de code. Klik met de rechtermuisknop op een symbool en kies **Verwijderen** om het uit het venster te halen.

## Metagegevens en resources {#metadata}

Open de assembly in het venster **Projecten**. **Metadata** bevat de headers en tabellen van het bestand, en elk wordt als raster geopend. **Verwijzingen** vermeldt uit welk bestand elke bibliotheek is geladen. **Resources** bevat de ingesloten bestanden.

Een gecompileerde XAML-resource (`.baml`) wordt als XAML geopend, ook op macOS en Linux. Daar levert de .NET SDK de referentie-assembly’s van Microsoft voor WPF, en het kan ze de eerste keer van NuGet downloaden. U hebt de .NET SDK nodig, maar geen netwerk: zonder de referentie-assembly’s wordt de XAML nog steeds geopend, alleen met meer woorden dan het origineel.

Klik met de rechtermuisknop op een item en kies **Save Code...** om op te slaan wat één item toont. Voor meerdere geselecteerde verwijzingen toont **Decompile to new tab** ze in één document.

**Save Code...** in het menu van een `.baml`-resource slaat het gecompileerde bestand op, niet de XAML. Sla de assembly op als project om `.xaml`-bestanden te krijgen.

## Meer in het menu van een assembly {#assembly-menu}

| Menu-item | Wat het doet |
|---|---|
| **Vergelijken met...** | Vergelijkt de assembly met een ander bestand. Selecteer bij twee geopende assembly’s beide en kies **Vergelijken** |
| **Diagram maken...** | Schrijft een diagram van de typen als webpagina |
| **Draagbare PDB genereren** | Schrijft symbolen voor een assembly die er geen heeft |
| **PDB selecteren...** | Gebruikt de PDB die u kiest, en lokale variabelen krijgen de namen ervan |
| **Doelframework instellen...** en **Doelframework opnieuw instellen** | Vermeldt voor welk framework de verwijzingen van de assembly worden opgezocht |
| **Alle pakketvermeldingen uitpakken** | Schrijft de bestanden in een programma dat uit één bestand bestaat naar een map. **Extract package entry** schrijft er één |
| **Bevattende map openen in Verkenner** en **Openen in terminal** | Gaan naar de map van het bestand |
| **Opnieuw laden** | Leest het bestand opnieuw, bijvoorbeeld na een build |

## Assemblylijsten en opties {#toolbar}

Een assemblylijst is een benoemde verzameling geopende assembly’s. Kies er een in de decompilerwerkbalk, en OpenDevelop sluit de assembly’s die er niet in staan. **Assemblylijsten beheren** voegt lijsten toe en verwijdert ze.

**Opties...** opent **Extra > Opties** op de pagina **Decompiler**.

## Opties van de decompiler {#options}

**Extra > Opties > Decompiler** heeft de C#-versie en elke schakelaar van de decompiler, in groepen op de C#-versie die de functie heeft ingevoerd, gevolgd door verdere groepen. Typ in het vak **Filter** om een schakelaar te vinden. **Standaardwaarden herstellen** zet de standaardwaarden van de decompiler in de pagina, en **OK** slaat ze op. Na **OK** worden geopende assembly’s opnieuw gedecompileerd.

**Extra > Opties > Decompiler > Weergave** bevat:

- **Inspringen**: tabs of spaties, de tabgrootte en de inspringgrootte;
- **Weergaveopties voor decompilatie**: informatie uit foutopsporingssymbolen, de onbewerkte offsets en bytes vóór elke instructie en gedecodeerde blobs van aangepaste kenmerken;
- **Opties voor boomstructuurweergave**: metadatatokens, lege metadatatabellen en geneste naamruimten;
- **Overige opties**: sorteren van zoekresultaten op geschiktheid.

Regelnummers, regelterugloop en vergelijkbare instellingen van ILSpy zijn er niet. Gedecompileerde code wordt in de editor van de IDE geopend, die eigen opties heeft.

## De taal van de interface kiezen {#language}

OpenDevelop neemt de taal van uw systeem over; u kunt deze ook kiezen in **Extra > Opties**. De functies van de decompiler volgen die. De vertalingen zijn machinaal gemaakt en geen moedertaalspreker heeft ze nagekeken.

## Niet uitgeprobeerd {#not-tried}

Ik heb de functies op macOS en Linux uitgeprobeerd, meestal via de automatisering van de IDE. Niet uitgeprobeerd: de knoppen voor assemblylijsten en de metagegevenstabellen op Windows.

## Zie ook {#see-also}

- [Een assembly lezen zonder de broncode](assemblies.md)
- [Code zonder broncode debuggen](debugging.md#decompiled-code)
