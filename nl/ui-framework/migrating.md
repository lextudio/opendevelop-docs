# Een WPF- of Windows Forms-programma migreren

Voor veel programma’s is de migratie naar [OpenAvalon](openavalon.md) één regel in het projectbestand. Deze pagina doet het in OpenDevelop met twee kleine voorbeelden. De afbeeldingen komen van macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Een WPF- of Windows Forms-programma op elk systeem uitvoeren](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Voordat u begint {#before-you-start}

- Gebruik OpenDevelop 6.0.0 of nieuwer.
- Commit uw werk, zodat u terug kunt.
- Het projectbestand moet in de SDK-stijl zijn: de eerste regel ervan noemt een `Sdk`. [Zet een oud project eerst om](../manual/projects.md#sdk-style) op Windows.
- Het project moet op .NET 10 of .NET 11 zijn gericht. Als het op .NET Framework of een oudere .NET is gericht, werk het dan eerst op Windows bij en controleer of het nog werkt.
- Zoek naar de onderdelen in [Wat meer werk vraagt](#what-needs-more-work).

## WPF {#wpf}

Het voorbeeld is [TipCalculator](../../ui-framework/samples/TipCalculator), een venster met een tekstvak, een schuifregelaar en gegevensbinding.

### 1. Het project openen {#1-open-the-project}

Kies **Bestand > Openen > Project/Oplossing** en selecteer `TipCalculator.csproj`. Op macOS en Linux zegt de ontwerpweergave van `MainWindow.xaml` dat ze een project voor Microsoft WPF niet kan tonen:

![De ontwerpweergave zegt dat het project Microsoft WPF gebruikt, dat alleen op Windows draait](../../ui-framework/images/wpf-before.png)

**Bouwen > Oplossing bouwen** mislukt daar ook. Het venster **Foutenlijst** zegt dat een project dat op Windows is gericht niet op dit besturingssysteem kan worden gebouwd. Op Windows werken beide.

### 2. De SDK wijzigen {#2-change-the-sdk}

Klik met de rechtermuisknop op het project in het venster **Projecten** en kies **Projectbestand bewerken**. Wijzig de eerste regel en niets anders:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Sla het bestand op. OpenDevelop laadt het project opnieuw.

![Het projectbestand met de nieuwe eerste regel en de fouten van de laatste build eronder](../../ui-framework/images/wpf-project-file.png)

Het doelframework blijft `net10.0-windows`, en `UseWPF` blijft ook. Het programma draait nog steeds op elk systeem.

### 3. Bouwen en het venster bekijken {#3-build-and-look-at-the-window}

Kies **Bouwen > Oplossing bouwen**. De eerste build downloadt OpenAvalon. De ontwerpweergave van `MainWindow.xaml` toont dan het venster, en de regel eronder noemt OpenAvalon:

![De ontwerpweergave toont het venster van de fooiencalculator](../../ui-framework/images/wpf-after.png)

### 4. Uitvoeren {#4-run-it}

Kies **Foutopsporing > Uitvoeren zonder foutopsporing**. De XAML- en C#-bestanden zijn nog gelijk aan voorheen.

## Windows Forms {#windows-forms}

Het voorbeeld is [Notes](../../ui-framework/samples/Notes), een formulier met een tekstvak, een knop en een lijst. De stappen zijn gelijk, en het is dezelfde regel:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` en het doelframework blijven zoals ze zijn.

Na de build toont de ontwerpweergave het formulier:

![De ontwerpweergave toont het formulier van het notitieprogramma](../../ui-framework/images/winforms-after.png)

## Oplossingen met meerdere projecten {#solutions-with-several-projects}

Schrijf de versie één keer, in een bestand `global.json` in de map van de oplossing:

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

De projecten gebruiken dan `Sdk="OpenAvalon.Sdk"` zonder versie. Als u al een `global.json` hebt, voegt u het deel `msbuild-sdks` eraan toe. Wijzig elk project dat WPF of Windows Forms gebruikt. Projecten die geen van beide gebruiken, blijven zoals ze zijn.

## Als de editor nog fouten toont {#if-the-editor-still-shows-errors}

Bouw de oplossing. De editor kan de typen van de nieuwe SDK en andere namen als fouten markeren totdat een build de pakketten heeft gedownload en de ontbrekende code heeft gemaakt.

## Wat meer werk vraagt {#what-needs-more-work}

Een programma dat bouwt, is niet af. Deze onderdelen zijn afhankelijk van Windows, dus bekijk ze een voor een:

| Uw programma gebruikt | Wat u kunt verwachten |
|---|---|
| Windows-functies via `DllImport`, vensterhandles (`HWND`) of COM | Ze bestaan niet op macOS en Linux. Vervang ze of roep ze alleen op Windows aan. |
| `D3DImage`, Direct3D of native besturingselementen binnen een venster | Niet overdraagbaar. Plan een vervanging. |
| Afdrukken in een WPF-programma | Gebruikt CUPS op macOS en Linux. Test het met uw eigen documenten. |
| Afdrukken in een Windows Forms-programma | Werkt alleen op Windows. Vanaf 12.0.0-preview.225 wordt het afdrukvoorbeeld ook op macOS en Linux geopend, maar de knop **Print** ervan mislukt daar. |
| `NotifyIcon`, een pictogram in het systeemvak | Het programma draait op macOS en Linux, maar daar wordt geen pictogram getoond. Maak het niet de enige manier om een venster te openen of te sluiten. |
| `RenderTargetBitmap`, bijvoorbeeld om een venster als afbeelding op te slaan | Werkte in een klein programma op macOS. Test het op de andere systemen. |
| Schermlezers en andere toegankelijkheidshulpmiddelen | Gedeeltelijk op Windows en macOS, en nog niets op Linux. |
| Bibliotheken van andere bedrijven | Veel werken zonder wijziging. Test elk ervan, vooral als het zelf Windows aanroept. |
| Bestandspaden | Gebruik `Path.Combine`. Bestandsnamen zijn op de meeste Linux-systemen hoofdlettergevoelig. |

[Wat OpenAvalon biedt](openavalon.md#what-openavalon-provides) bevat de staat van elk onderdeel.

Test daarna het programma op elk systeem dat u wilt ondersteunen.

Als iets met de versie van Microsoft werkt en hier niet, [open dan een issue](README.md#getting-help) met een klein programma dat het laat zien.

Ik heb beide voorbeelden in een testversie van 6.0.0 op macOS met Apple silicon uitgeprobeerd, via de automatisering van de IDE: met .NET 11 bouwden ze, werden ze in de designer geopend en startten ze. Met .NET 10 bouwden en startten ze. Dat was met 12.0.0-preview.220. Met 12.0.0-preview.242 heb ik ze alleen gebouwd. Ik heb Windows en Linux niet uitgeprobeerd.
