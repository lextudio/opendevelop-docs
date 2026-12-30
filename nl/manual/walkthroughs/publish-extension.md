<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Een invoegtoepassing publiceren

Pak uw invoegtoepassing in, test het pakket en laat anderen het vanaf GitHub installeren.

Dit is de rondleiding **Een invoegtoepassing publiceren** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Uw invoegtoepassing openen {#open}

Open de oplossing van een invoegtoepassing die werkt. De rondleiding "Schrijf een eenvoudige invoegtoepassing" laat zien hoe u er een schrijft.

## 2. De invoegtoepassing inpakken {#pack}

Klik met de rechtermuisknop op het project, kies "Openen in terminal" en voer deze opdracht in:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

In de map bin/odaddin staat nu een bestand met de naam van het project dat op .odaddin eindigt.

Markeer deze stap daarna als voltooid.

## 3. Het pakket testen {#test}

Open "Extra > Beheer van invoegtoepassingen", kies "Installeren vanuit archief" en selecteer het bestand. Start OpenDevelop opnieuw en probeer uw invoegtoepassing zoals uw gebruikers dat zullen doen.

Markeer deze stap daarna als voltooid.

## 4. De invoegtoepassing op GitHub publiceren {#release}

Zet de code in een openbare GitHub-opslagplaats. Maak daar een release met de tag v1.0.0 en voeg het bestand toe, op de website of met de GitHub CLI:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

De tag moet overeenkomen met de versie van het pakket.

Markeer deze stap daarna als voltooid.

## 5. Anderen vertellen hoe ze de invoegtoepassing installeren {#users}

Gebruikers voeren uw opslagplaats als owner/name in bij "Extra > Opties > Invoegtoepassingen > Vertrouwde opslagplaatsen". Daarna biedt "Beheer van invoegtoepassingen" uw invoegtoepassing en de updates ervan aan. Een invoegtoepassing heeft alle rechten van de gebruiker, dus vermeld wie u bent.

Markeer deze stap daarna als voltooid.

## 6. Verder leren {#more}

De handleiding vermeldt de regels voor versies en de andere manieren om te publiceren.

[Handleiding openen](../../../extensibility/publishing.md)

## Meer lezen {#read-more}

- [AddIns](../../../manual/addins.md)
