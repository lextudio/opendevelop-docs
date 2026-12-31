<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Een project openen dat u al hebt

Neem een oplossing of een map uit een andere editor mee, bouw die en voer het programma uit.

Dit is de rondleiding **Een project openen dat u al hebt** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Het project openen {#open}

Kies een oplossing (.sln of .slnx) of een projectbestand. OpenDevelop werkt met projecten in SDK-stijl: in hun eerste regel staat een Sdk. Oudere projecten moeten eerst worden omgezet.

Knop in de IDE: **Project/Oplossing openen**

## 2. Beslissen of u het project vertrouwt {#trust}

Bij het bouwen van een project kan code uit de map worden uitgevoerd, daarom vraagt OpenDevelop het eerst. Kies "Map vertrouwen" als u weet waar de code vandaan komt. In "Beperkte modus" kunt u lezen en bewerken, maar niet bouwen of uitvoeren. Met "Extra > Werkruimtevertrouwen" wijzigt u uw beslissing. Markeer deze stap daarna als voltooid.

## 3. Het project bouwen {#build}

Druk op F8. Als er iets mis is, staat het in het venster "Foutenlijst". Dubbelklik op een regel om naar de plaats te gaan. Als de .NET SDK ontbreekt of niet de juiste is, kies dan een andere in "Extra > Opties > .NET SDK". Markeer deze stap daarna als voltooid.

## 4. Voer het uit {#run}

Als de oplossing meerdere programma's bevat, klik dan in het venster "Projecten" met de rechtermuisknop op het programma dat u wilt starten en kies "Als startproject instellen". Druk daarna op F5.

Knop in de IDE: **Foutopsporing starten**

## 5. Of een map openen {#folder}

"Bestand > Openen > Map openen" opent een map zonder oplossing, net als andere editors. Het venster "Projecten" toont de bestanden, en een Node.js-programma of een webpagina in .vscode/launch.json kan worden gestart. Markeer deze stap daarna als voltooid.

## 6. Verder {#more}

De handleiding vertelt meer over oplossingen, mappen en oudere projecten.

[Handleiding openen](../projects.md)

## Meer lezen {#read-more}

- [Uw eerste project](../first-project.md)
- [Why OpenDevelop asks whether you trust a folder](../../../manual/workspace-trust.md)
- [The .NET runtime and the .NET SDK](../../../manual/dotnet-sdks.md)
