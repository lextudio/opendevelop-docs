# Android-apper: bygge og kjøre i emulatoren

Denne siden går gjennom en liten Android-app, fra malen til en Android-emulator, først på kommandolinjen og deretter med **Feilsøking** i OpenDevelop. Om installasjon av Android SDK og oppretting av emulatorer, se [Android SDK og emulatorer](android.md).

![Appen fra malen kjører i Android-emulatoren](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first mobile app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Hva du trenger først {#what-you-need-first}

- .NET-arbeidsbelastningen **Android**: `dotnet workload install android`.
- Android SDK (se [Android SDK og emulatorer](android.md)) med plattformen malen er rettet mot, og en emulator (AVD).
- En **JDK 17**. Byggeverktøyene avviser noen andre versjoner; maskinen som ble brukt her, hadde JDK 8, 11, 17 og 25 installert, og 17 ble brukt.

## Opprette og bygge appen {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**Dette mislyktes først** med `error XA5207: Could not find android.jar for API level 37.0`. Malen er rettet mot det nyeste API-nivået, og byggingen lette etter SDK-en i `~/Library/Developer/Xamarin/android-sdk-macosx`, ikke i `~/Library/Android/sdk`, der Android Studio og SDK-administratoren i OpenDevelop legger den. IDE-ens egne bygg finner den mappen (se [Hvilken Android SDK som brukes](android.md#which-android-sdk-is-used)); på kommandolinjen installerer du enten plattformen meldingen navngir, eller forteller byggingen hvor SDK-en ligger:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Byggingen tok omtrent ett minutt og laget `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`. `EmbedAssembliesIntoApk` gjør at APK-filen kan installeres med vanlig `adb install`; uten den forventer et Debug-bygg hurtigdistribusjonen til IDE-en.

Start en emulator (**Verktøy > Enhetsbehandling** eller `emulator -avd NAME`; legg til `-no-window` for en uten vindu), og deretter:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

Aktivitetsnavnet har en generert hashverdi; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` skriver ut din. Appen viste «Hello, Android!».

## Kjøre den fra OpenDevelop {#run-it-from-opendevelop}

1. Velg **Fil > Åpne** og velg `AndroidApp.csproj`; OpenDevelop lager en `AndroidApp.sln` ved siden av den.
2. Start emulatoren. Enhetsvalget for prosjektet tilbyr **Automatisk** og hver tilkoblede enhet eller emulator (her `emulator-5554`).
3. Velg **Feilsøking > Kjør** (F5). Utdataene for **Feilsøking** sa «Connecting to Android debug adapter...» og deretter «Connected to Android debug adapter», omtrent ett minutt etter starten, og appen kjørte i emulatoren.

## Hva som ble prøvd {#what-was-tried}

På macOS (Apple silicon) med Android-arbeidsbelastningen 37.2, en arm64-emulator med Android 15 og OpenDevelop 6.0: bygging, installasjon og start på kommandolinjen, og **Feilsøking > Kjør**, som koblet til feilsøkingsadapteren og kjørte appen. Kjøringen i IDE-en skjedde etter byggingen på kommandolinjen ovenfor, så panelet **Feilsøking** viste ingen byggeutdata; om IDE-en selv bygger med den samme SDK-innstillingen ble **ikke** kontrollert. **Ikke prøvd:** stoppunkter i en Android-app, Hot Reload, fysiske enheter, utgivelsesbygg og signering, Windows og Linux, MAUI-apper for Android.
