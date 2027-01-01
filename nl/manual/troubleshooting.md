# Probleemoplossing

Zoek het symptoom en volg de koppeling. Elk item beschrijft iets wat in de huidige versie van OpenDevelop gebeurt.

## De build start niet of mislukt meteen {#the-build-does-not-start-or-it-fails-at-once}

- **De oplossing staat in de beperkte modus.** Een oplossing die OpenDevelop niet vertrouwt, kan worden gelezen en bewerkt, maar niet worden gebouwd, uitgevoerd, gedebugd of getest. Kies **Extra > Werkruimtevertrouwen** om de map ervan te vertrouwen. Zie [Uw eerste project](first-project.md#open-a-project-you-already-have).
- **Het project heeft een nieuwere .NET nodig.** De build gebruikt de SDK die is geselecteerd in **Extra > Opties > Algemeen > .NET SDK**. Als het project een versie van .NET als doel heeft die deze SDK niet ondersteunt, selecteer dan een andere SDK, of kies **Aangepast pad toevoegen** voor een SDK in een map. Zie [OpenDevelop installeren](installation.md#choose-the-net-sdk) en [Bouwen](building.md).
- **Het projectbestand is oud.** OpenDevelop ondersteunt alleen projecten in SDK-stijl. Zie [hoe u een oud project herkent en converteert](projects.md#sdk-style).

## De build stopt met MSB3086 en al.exe {#al-exe}

Op Windows kan met de [MSBuild van Visual Studio](installation.md#build-tools) een project met resources in een tweede taal, zoals `Strings.de.resx`, stoppen met `MSB3086: Task could not find al.exe`. Het hulpprogramma `al.exe` hoort bij de .NET Framework SDK-hulpprogramma's. Met MSBuild buiten OpenDevelop gebeurt hetzelfde. Doe een van deze dingen:

- Installeer de .NET Framework SDK-hulpprogramma's met de Visual Studio Installer.
- Voeg dit toe aan het projectbestand. De .NET SDK schrijft deze bestanden dan zelf, zonder `al.exe`:

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## De eerste build duurt lang {#the-first-build-takes-a-long-time}

Bij de eerste build van een project worden de NuGet-pakketten ervan gedownload, wat een paar minuten kan duren. Bij een project dat OpenAvalon gebruikt, wordt ook dat gedownload. Latere builds zijn snel. Zie [Bouwen](building.md#packages).

## De editor markeert fouten die de build niet heeft {#the-editor-marks-errors-that-the-build-does-not-have}

Vóór de eerste build kan de editor typen en andere namen markeren die hij nog niet vindt. De build downloadt de pakketten en maakt de ontbrekende code, en daarna verdwijnen de markeringen. Bouw de oplossing. Zie [Uw eerste OpenAvalon-programma](../ui-framework/first-program.md).

## De ontwerpweergave is leeg of meldt dat er niet kan worden getekend {#the-design-view-is-empty-or-says-it-cannot-draw}

- **Een programma dat nog nooit is gebouwd, heeft niets om te tonen.** Bouw eerst de oplossing. Zie [Visuele designers](designers.md).
- **Op macOS en Linux kan een programma dat Microsoft WPF gebruikt niet worden getekend.** De ontwerpweergave meldt dit. Zet het project over naar OpenAvalon. Zie [Een WPF- of Windows Forms-programma migreren](../ui-framework/migrating.md).
- **Het project gebruikt een nieuwere OpenAvalon dan de IDE.** De ontwerpweergave vraagt u dan OpenDevelop bij te werken. Het programma bouwen en uitvoeren werkt nog wel. Zie [Updates](installation.md#updates).
- **Een Windows-formulier toont vakken in plaats van de besturingselementen.** Op een trage computer kan het eerste formulier dat u na het starten van de IDE opent een draadmodel blijven, in een project dat OpenAvalon gebruikt. Het ontwerp tekent het formulier vanzelf wanneer de afbeelding klaar is. Uw code verandert hierdoor niet.

## Een berichtvenster blijft op het scherm staan in Linux {#message-box-stays}

Met X11 kan een berichtvenster boven een dialoogvenster zichtbaar blijven nadat u **OK** hebt gekozen, totdat het volgende venster opent. Het doet niets meer en er gaat niets verloren. Dit is een bekende beperking van OpenDevelop 6.0.1.

## Vensters flikkeren of blijven zwart op Linux met Wayland {#wayland}

Vanaf 6.0.1 worden vensters op Wayland op een nieuwe manier weergegeven; dit is alleen getest op GNOME met de Mesa-stuurprogramma's. Als vensters flikkeren, zwart blijven of niet meer worden bijgewerkt, start OpenDevelop dan zo en [laat ons](https://github.com/lextudio/OpenDevelop/issues) uw stuurprogramma en bureaubladomgeving weten:

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Met Wayland brengt de knop **Live visuele structuur** van de Hot Reload-badge OpenDevelop niet naar voren. Schakel zelf naar het venster.

## Een menu of toets gedraagt zich vreemd op GNOME {#gnome}

- Een geopend menu blijft open na een klik op het bureaublad. Druk op Escape om het te sluiten.
- GNOME gebruikt Ctrl+Alt+F10 zelf. Kies voor **Uitvoeren tot cursor afdwingen** een andere toets in **Extra > Opties > Algemeen > Toetsenbord**.

## Het venster Unittests toont geen tests of kan ze niet uitvoeren {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

Het venster voert tests alleen uit via Microsoft.Testing.Platform. Een project dat met het xUnit-, MSTest- of NUnit-sjabloon van .NET 10 is gemaakt, gebruikt de oudere VSTest-runner. Zie [Microsoft.Testing.Platform gebruiken](unit-testing.md#microsoft-testing-platform).

## Een onderbrekingspunt wordt nooit bereikt {#a-breakpoint-is-never-hit}

Bouw de configuratie Debug, en bouw opnieuw als de code sinds de laatste build is gewijzigd. Zie [Foutopsporing](debugging.md#if-a-breakpoint-is-not-hit).

## Geen suggesties of geen kleuren in een bestand {#no-suggestions-or-no-colors-in-a-file}

De taal van een bestand wordt herkend aan de extensie. Controleer die eerst. Een oplossing in de beperkte modus heeft alleen eenvoudige kleuring. Zie [Lettertypen, kleuren en thema’s](appearance.md) en [HTML IntelliSense](html-intellisense.md).

<a id="known-problems-in-60-rc2"></a>

## Nog steeds niet opgelost {#still-stuck}

Open een issue op [GitHub](https://github.com/lextudio/OpenDevelop/issues). Vermeld welke versie u gebruikt, uit **Help > Info**, welk besturingssysteem, en wat u hebt gedaan. Ook vragen en ideeën zijn daar welkom.
