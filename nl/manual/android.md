# Android SDK en emulators

Twee vensters van OpenDevelop gaan over Android-hulpprogramma’s: de **Android SDK Manager** installeert en verwijdert de onderdelen van de Android SDK, en **Apparaatbeheer** toont de apparaten waarop de designers zich kunnen richten, inclusief Android-emulators. Beide starten de opdrachtregelprogramma’s van de Android SDK (`sdkmanager`, `avdmanager`) en tonen wat die melden.

Deze vensters zijn uitgeprobeerd op macOS (Apple silicon) met een Android SDK die al in `~/Library/Android/sdk` was geïnstalleerd, en met OpenDevelop 5.9.8 en een testversie van 6.0.0, zoals hieronder vermeld. Windows en Linux zijn niet uitgeprobeerd.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Uw eerste mobiele app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## De vensters openen {#open-the-windows}

Beide vermeldingen staan in het menu **Extra**: **Android SDK Manager...** en **Apparaatbeheer...**.

## Welke Android SDK wordt gebruikt {#which-android-sdk-is-used}

Builds en foutopsporing in de IDE gebruiken dezelfde SDK. De IDE neemt de eerste van deze:

1. `AndroidSdkDirectory`, als uw project dit instelt.
2. Een omgevingsvariabele `AndroidSdkDirectory` waarmee de IDE is gestart.
3. De map die u in de Android SDK Manager hebt gekozen.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. De gebruikelijke map van uw systeem, bijvoorbeeld `~/Library/Android/sdk` op macOS.

Voor de mappen in de punten 3 tot en met 6 wordt een map zonder `platform-tools/adb` of zonder `platforms` overgeslagen, en geen enkel bericht zegt dat. Een build op de opdrachtregel leest de keuze in de SDK Manager niet.

Op macOS met Apple silicon werd een nieuwe Android-app die in de IDE zonder SDK-instelling werd gebouwd, gebouwd, terwijl `dotnet build` op de opdrachtregel op dezelfde computer mislukte met XA5207. Ik heb de bovenstaande volgorde en de foutopsporing niet uitgeprobeerd.

## Android SDK Manager {#android-sdk-manager}

![Het venster Android SDK Manager](../../manual/images/android-sdk-manager.png)

De titel van het venster is **Android-SDK's en -tools**. Van boven naar beneden:

- **Android SDK Location** is een vak met een vervolgkeuzelijst en een knop **...** om naar de map te bladeren. De test-SDK, in `~/Library/Android/sdk`, werd zonder enige instelling gevonden.
- De tabbladen **Platforms** en **Tools**. Elk is een boom met de kolommen Naam, Versie, Grootte en Status. De hint boven de boom zegt "Check or uncheck items to install or remove."
- Linksonder een knop die bijvoorbeeld "2 Updates Available" zegt, de teller "Install: 0" en de knop **Wijzigingen toepassen**. **Wijzigingen toepassen** is in de schermafbeelding grijs, omdat er niets is aangevinkt.

Het tabblad **Platforms** heeft één knooppunt voor elk API-niveau, bijvoorbeeld "API Level 36" en "Android 15.0 (API 35)", en een knooppunt voor elke preview. Een gevuld vierkantje in het selectievakje betekent dat sommige, maar niet alle, pakketten onder het knooppunt zijn geïnstalleerd.

Op de testcomputer noemde het programma 613 pakketten, waarvan 13 geïnstalleerd: drie platforms, vier versies van Build-Tools, Platform-Tools, twee versies van Command-line Tools, de Emulator, één systeemimage en één NDK. Het lezen van de lijst duurt enkele seconden.

### Pakketten installeren en verwijderen {#install-and-remove-packages}

Vink het pakket aan, of verwijder het vinkje van een geïnstalleerd pakket, en druk op **Wijzigingen toepassen**. De kolom Status toonde tijdens de installatie "Wordt geïnstalleerd" en daarna "Geïnstalleerd". De tekst tijdens een verwijdering heb ik niet gezien.

Ik heb dit uitgeprobeerd met het kleine pakket `sources;android-30` ("Sources for Android 30"). Het toonde "Wordt geïnstalleerd" en na ongeveer 20 seconden "Geïnstalleerd", en de map `~/Library/Android/sdk/sources/android-30` bestond. Ik heb het op dezelfde manier weer verwijderd, en de map was weg. Dit was in een testversie van 6.0.0. De ontwikkelaars van OpenDevelop zeggen dat het installeren van een pakket in 5.9.8 kon mislukken met "Broken pipe"; dat heb ik in 5.9.8 niet uitgeprobeerd. Grotere pakketten en systeemimages zijn niet uitgeprobeerd.

Niet uitgeprobeerd: het tabblad **Tools**, de knop **...**, een andere SDK-locatie kiezen en de knop "Updates Available".

## Apparaatbeheer {#device-manager}

![Het venster Apparaatbeheer](../../manual/images/android-device-manager.png)

De titel van het venster is **Apparaten beheren**. Het heeft één lijst voor elk soort apparaat:

- **Deze computer**,
- **iOS-simulators**, met hun runtime en status,
- **Android-emulators**, met hun API-niveau en status.

Een regel boven de lijst vermeldt of elke bron gereed is, bijvoorbeeld "iOS simulators: ready   Android emulators: ready". De lijst met Android-emulators verschijnt enkele seconden nadat het venster is geopend. Het venster leest deze door `avdmanager list avd` uit te voeren. Op de testcomputer toonde het het enige virtuele apparaat dat bestond, `maui_preview_35`, met de runtime "Android API 35" en de status Shutdown. Ik heb gecontroleerd dat `avdmanager` hetzelfde apparaat vermeldt.

De knoppen rechts zijn **Starten**, **Stoppen**, **Bewerken...**, **Verwijderen...** en **Verbergen in keuzelijsten**, daarna **New iOS simulators...** en **Nieuwe Android-emulator...**, en **Vernieuwen**. De eerste vijf werken op de geselecteerde regel en zijn grijs zolang er niets is geselecteerd. **Vernieuwen** leest alle bronnen opnieuw; dit is uitgeprobeerd en de lijst bleef gelijk.

Ik kon in de test geen regel met de muis selecteren, dus **Starten**, **Stoppen**, **Bewerken...**, **Verwijderen...** en **Verbergen in keuzelijsten** zijn niet uitgeprobeerd.

### Nieuwe Android-emulator {#new-android-emulator}

![Het venster Create Android Virtual Device](../../manual/images/android-new-emulator.png)

**Nieuwe Android-emulator...** opent het venster **Create Android Virtual Device**:

- Links: **Naam**, **Base Device**, **Processor**, **OS** en de selectievakjes **Google APIs** en **Google Play Store**.
- In het midden: een tabel met eigenschappen met voor elk een waarde (Battery, camera’s, CPU-kernen, GPS, GPU-emulatiemodus, LCD-dichtheid, geheugen (RAM), grootte van de SD-kaart en meer), een knop aan het einde van elke rij om deze te verwijderen en **Add Property** met een knop **Toevoegen** voor meer.
- Rechts: **Details**.
- **Annuleren** en **Opslaan** onderaan.

In de test waren de vakken **Base Device** en **OS** leeg toen het venster werd geopend, en **Processor** toonde `x86_64`, hoewel de Mac een arm64-processor heeft en de geïnstalleerde systeemimage voor arm64 is. De enige geïnstalleerde image was `arm64-v8a`; ik heb niet gecontroleerd of het venster deze aanbiedt. Ik heb het formulier niet ingevuld, niet op **Opslaan** gedrukt en geen emulator gestart.

## Wat niet is uitgeprobeerd {#what-was-not-tried}

- Een virtueel apparaat maken, bewerken, starten, stoppen en verwijderen.
- Apparaatbeheer op Windows en Linux, en de Android SDK Manager op een ander systeem dan macOS.
- Een programma op een emulator of telefoon uitvoeren.
