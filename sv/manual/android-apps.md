# Android-appar: bygg och kör i emulatorn

Den här sidan går igenom en liten Android-app, från mallen till en Android-emulator, först med kommandoraden och sedan med **Felsök** i OpenDevelop. Hur du installerar Android SDK och skapar emulatorer beskrivs i [Android SDK och emulatorer](android.md).

![Mallappen som körs i Android-emulatorn](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first mobile app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Vad du behöver först {#what-you-need-first}

- .NET-**arbetsbelastningen för Android**: `dotnet workload install android`.
- Android SDK (se [Android SDK och emulatorer](android.md)) med den plattform som mallen har som mål, och en emulator (AVD).
- En **JDK 17**. Byggverktygen avvisar vissa andra versioner; datorn som användes här hade JDK 8, 11, 17 och 25 installerade, och 17 användes.

## Skapa och bygg appen {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**Detta misslyckades först** med `error XA5207: Could not find android.jar for API level 37.0`. Mallen har den nyaste API-nivån som mål, och bygget letade efter SDK:t i `~/Library/Developer/Xamarin/android-sdk-macosx`, inte i `~/Library/Android/sdk` där Android Studio och OpenDevelops SDK-hanterare lägger det. Utvecklingsmiljöns egna byggen hittar den mappen (se [Vilket Android SDK som används](android.md#which-android-sdk-is-used)); på kommandoraden installerar du antingen den plattform som meddelandet anger eller talar om för bygget var SDK:t finns:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Det bygget tog ungefär en minut och skapade `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`. `EmbedAssembliesIntoApk` gör att APK-filen kan installeras med vanlig `adb install`; utan det förväntar sig ett felsökningsbygge utvecklingsmiljöns snabbdistribution.

Starta en emulator (**Verktyg > Enhetshanteraren...** eller `emulator -avd NAME`; lägg till `-no-window` för en utan fönster) och sedan:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

Aktivitetsnamnet har en genererad hash; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` skriver ut ditt. Appen visade ”Hello, Android!”.

## Kör den från OpenDevelop {#run-it-from-opendevelop}

1. Välj **Arkiv > Öppna** och markera `AndroidApp.csproj`; OpenDevelop skapar en `AndroidApp.sln` bredvid.
2. Starta emulatorn. Enhetsvalet för projektet erbjuder **Automatisk** och varje ansluten enhet eller emulator (här `emulator-5554`).
3. Välj **Felsök > Kör** (F5). Utdata för **Felsök** visade ”Connecting to Android debug adapter...” och sedan ”Connected to Android debug adapter”, ungefär en minut efter starten, och appen kördes i emulatorn.

## Vad som har provats {#what-was-tried}

På macOS (Apple silicon) med Android-arbetsbelastningen 37.2, en arm64-emulator med Android 15 och OpenDevelop 6.0: bygge, installation och start från kommandoraden, och **Felsök > Kör**, som anslöt felsökningsadaptern och körde appen. Körningen i utvecklingsmiljön gjordes efter bygget på kommandoraden ovan, så panelen **Felsök** visade ingen byggutdata; om utvecklingsmiljön bygger med samma SDK-inställning på egen hand kontrollerades **inte**. **Inte provat:** brytpunkter i en Android-app, Hot Reload, fysiska enheter, utgivningsbyggen och signering, Windows och Linux, MAUI-appar för Android.
