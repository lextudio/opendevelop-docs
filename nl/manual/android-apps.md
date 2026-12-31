# Android-apps: bouwen en in de emulator uitvoeren

Deze pagina loopt een kleine Android-app door, van het sjabloon tot een Android-emulator, eerst met de opdrachtregel en daarna met **Foutopsporing** in OpenDevelop. Zie [Android SDK en emulators](android.md) voor het installeren van de Android SDK en het maken van emulators.

![De sjabloon-app die in de Android-emulator draait](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Uw eerste mobiele app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Wat u eerst nodig hebt {#what-you-need-first}

- De .NET **Android-workload**: `dotnet workload install android`.
- De Android SDK (zie [Android SDK en emulators](android.md)) met het platform waarop het sjabloon is gericht, en een emulator (AVD).
- Een **JDK 17**. De bouwhulpprogramma’s weigeren sommige andere versies; op de hier gebruikte computer waren JDK 8, 11, 17 en 25 geïnstalleerd, en 17 is gebruikt.

## De app maken en bouwen {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**Dit mislukte eerst** met `error XA5207: Could not find android.jar for API level 37.0`. Het sjabloon is gericht op het nieuwste API-niveau, en de build zocht de SDK in `~/Library/Developer/Xamarin/android-sdk-macosx`, niet in `~/Library/Android/sdk`, waar Android Studio en de SDK Manager van OpenDevelop hem plaatsen. De eigen builds van de IDE vinden die map (zie [Welke Android SDK wordt gebruikt](android.md#which-android-sdk-is-used)); op de opdrachtregel installeert u het platform dat het bericht noemt, of vertelt u de build waar de SDK staat:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Die build duurde ongeveer een minuut en maakte `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`. `EmbedAssembliesIntoApk` maakt de APK installeerbaar met gewoon `adb install`; zonder dit verwacht een Debug-build de snelle implementatie van de IDE.

Start een emulator (**Extra > Apparaatbeheer...** of `emulator -avd NAME`; voeg `-no-window` toe voor een emulator zonder venster), en daarna:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

De naam van de activiteit bevat een gegenereerde hash; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` toont de uwe. De app toonde "Hello, Android!".

## Uitvoeren vanuit OpenDevelop {#run-it-from-opendevelop}

1. Kies **Bestand > Openen** en selecteer `AndroidApp.csproj`; OpenDevelop maakt er een `AndroidApp.sln` naast.
2. Start de emulator. De apparaatkeuze voor het project biedt **Automatisch** en elk aangesloten apparaat of emulator (hier `emulator-5554`).
3. Kies **Foutopsporing > Uitvoeren** (F5). In de uitvoer **Foutopsporing** stond "Connecting to Android debug adapter..." en daarna "Connected to Android debug adapter", ongeveer een minuut na de start, en de app draaide in de emulator.

## Wat is uitgeprobeerd {#what-was-tried}

Op macOS (Apple silicon) met de Android-workload 37.2, een arm64-emulator met Android 15 en OpenDevelop 6.0: de build, installatie en start vanaf de opdrachtregel, en **Foutopsporing > Uitvoeren**, dat de debugadapter verbond en de app uitvoerde. De uitvoering vanuit de IDE gebeurde na de bovenstaande build vanaf de opdrachtregel, dus het venster **Foutopsporing** toonde geen build-uitvoer; of de IDE uit zichzelf met dezelfde SDK-instelling bouwt, is **niet** gecontroleerd. **Niet uitgeprobeerd:** onderbrekingspunten in een Android-app, Hot Reload, echte apparaten, release-builds en ondertekening, Windows en Linux, MAUI-apps voor Android.
