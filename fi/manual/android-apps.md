# Android-sovellukset: koosta ja suorita emulaattorissa

Tämä sivu käy läpi pienen Android-sovelluksen mallista Android-emulaattoriin, ensin komentorivillä ja sitten OpenDevelopin **Virheenkorjaus**-toiminnolla. Android SDK:n asentaminen ja emulaattorien luominen kuvataan sivulla [Android SDK ja emulaattorit](android.md).

![Mallisovellus käynnissä Android-emulaattorissa](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Ensimmäinen mobiilisovelluksesi](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Mitä tarvitset ensin {#what-you-need-first}

- .NETin **Android-työkuorma**: `dotnet workload install android`.
- Android SDK (katso [Android SDK ja emulaattorit](android.md)), jossa on mallin kohdealusta, sekä emulaattori (AVD).
- **JDK 17**. Koontityökalut hylkäävät joitakin muita versioita; tässä käytetyllä koneella oli asennettuna JDK 8, 11, 17 ja 25, ja käytössä oli 17.

## Luo ja koosta sovellus {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**Tämä epäonnistui aluksi** virheeseen `error XA5207: Could not find android.jar for API level 37.0`. Mallin kohteena on uusin API-taso, ja koonti etsi SDK:ta kansiosta `~/Library/Developer/Xamarin/android-sdk-macosx` eikä kansiosta `~/Library/Android/sdk`, jonne Android Studio ja OpenDevelopin SDK Manager asentavat sen. IDE:n omat koonnit löytävät tuon kansion (katso [Mitä Android SDK:ta käytetään](android.md#which-android-sdk-is-used)); komentorivillä joko asenna ilmoituksessa mainittu alusta tai kerro koonnille, missä SDK on:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Tuo koonti kesti noin minuutin ja tuotti tiedoston `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`. `EmbedAssembliesIntoApk` tekee APK:sta asennettavan tavallisella `adb install` -komennolla; ilman sitä Debug-koonti olettaa IDE:n nopean käyttöönoton.

Käynnistä emulaattori (**Työkalut > Laitehallinta...** tai `emulator -avd NAME`; lisää `-no-window`, jos et halua ikkunaa) ja sitten:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

Aktiviteetin nimessä on luotu tiiviste; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` tulostaa omasi. Sovellus näytti tekstin "Hello, Android!".

## Suorita se OpenDevelopista {#run-it-from-opendevelop}

1. Valitse **Tiedosto > Avaa** ja sitten `AndroidApp.csproj`; OpenDevelop luo sen viereen tiedoston `AndroidApp.sln`.
2. Käynnistä emulaattori. Projektin laitevalinta tarjoaa vaihtoehdon **Automaattinen** sekä jokaisen liitetyn laitteen ja emulaattorin (tässä `emulator-5554`).
3. Valitse **Virheenkorjaus > Suorita** (F5). **Virheenkorjaus**-tulosteessa luki "Connecting to Android debug adapter..." ja sitten "Connected to Android debug adapter", noin minuutti käynnistyksen jälkeen, ja sovellus oli käynnissä emulaattorissa.

## Mitä kokeiltiin {#what-was-tried}

macOS:ssä (Apple-siru) Android-työkuormalla 37.2, arm64-emulaattorilla (Android 15) ja OpenDevelop 6.0:lla: komentorivikoonti, asennus ja käynnistys sekä **Virheenkorjaus > Suorita**, joka liitti virheenkorjaussovittimen ja suoritti sovelluksen. IDE-ajo tehtiin yllä olevan komentorivikoonnin jälkeen, joten **Virheenkorjaus**-ruudussa ei näkynyt koontitulostetta; sitä, koostaako IDE itse samalla SDK-asetuksella, **ei** tarkistettu. **Ei kokeiltu:** keskeytyskohtia Android-sovelluksessa, Hot Reload -toimintoa, oikeita laitteita, julkaisukoonteja ja allekirjoittamista, Windowsia ja Linuxia eikä MAUI-Android-sovelluksia.
