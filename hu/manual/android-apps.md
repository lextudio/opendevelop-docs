# Android-alkalmazások: összeállítás és futtatás az emulátorban

Ez a lap végigvezet egy kis Android-alkalmazáson a sablontól az Android-emulátorig, először a parancssorral, majd az OpenDevelop **Hibakeresés** funkciójával. Az Android SDK telepítéséről és az emulátorok létrehozásáról lásd: [Android SDK és emulátorok](android.md).

![A sablonalkalmazás fut az Android-emulátorban](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Az első mobilalkalmazása](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Amire előbb szüksége lesz {#what-you-need-first}

- A .NET **Android-számításifeladata**: `dotnet workload install android`.
- Az Android SDK (lásd: [Android SDK és emulátorok](android.md)) a sablon által megcélzott platformmal, valamint egy emulátor (AVD).
- Egy **JDK 17**. Az összeállítási eszközök egyes más verziókat elutasítanak; az itt használt gépre JDK 8, 11, 17 és 25 volt telepítve, és a 17-est használtuk.

## Az alkalmazás létrehozása és összeállítása {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**Ez először nem sikerült**, `error XA5207: Could not find android.jar for API level 37.0` hibával. A sablon a legújabb API-szintet célozza, és az összeállítás a `~/Library/Developer/Xamarin/android-sdk-macosx` mappában kereste az SDK-t, nem a `~/Library/Android/sdk` mappában, ahová az Android Studio és az OpenDevelop SDK-kezelője teszi. Az IDE saját összeállításai megtalálják ezt a mappát (lásd: [Melyik Android SDK-t használja](android.md#which-android-sdk-is-used)); parancssorban vagy telepítse az üzenetben megnevezett platformot, vagy adja meg az összeállításnak, hol van az SDK:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Az összeállítás körülbelül egy percig tartott, és létrehozta a `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk` fájlt. Az `EmbedAssembliesIntoApk` teszi az APK-t egyszerű `adb install` paranccsal telepíthetővé; enélkül a Debug-összeállítás az IDE gyors telepítését várja.

Indítson el egy emulátort (**Eszközök > Eszközkezelő** vagy `emulator -avd NAME`; ablak nélkülihez adja hozzá a `-no-window` kapcsolót), majd:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

A tevékenység (activity) nevében generált kivonat van; az `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` kiírja az Önét. Az alkalmazás a „Hello, Android!” szöveget jelenítette meg.

## Futtatás az OpenDevelopból {#run-it-from-opendevelop}

1. Válassza a **Fájl > Megnyitás** parancsot, és jelölje ki az `AndroidApp.csproj` fájlt; az OpenDevelop mellé hoz létre egy `AndroidApp.sln` fájlt.
2. Indítsa el az emulátort. A projekt eszközválasztója felkínálja az **Automatikus** lehetőséget és minden csatlakoztatott eszközt vagy emulátort (itt `emulator-5554`).
3. Válassza a **Hibakeresés > Futtatás** parancsot (F5). A **Hibakeresés** kimenet ezt írta: "Connecting to Android debug adapter...", majd az indítás után körülbelül egy perccel: "Connected to Android debug adapter", és az alkalmazás futott az emulátorban.

## Mit próbáltunk ki {#what-was-tried}

macOS-en (Apple-chip), a 37.2-es Android-számításifeladattal, egy arm64-es Android 15 emulátorral és az OpenDevelop 6.0-val: a parancssori összeállítást, telepítést és indítást, valamint a **Hibakeresés > Futtatás** parancsot, amely csatlakoztatta a hibakeresőadaptert és futtatta az alkalmazást. Az IDE-futtatás a fenti parancssori összeállítás után történt, ezért a **Hibakeresés** ablaktábla nem mutatott összeállítási kimenetet; azt **nem** ellenőriztük, hogy az IDE magától ugyanazzal az SDK-beállítással állít-e össze. **Nem próbáltuk ki:** töréspontokat Android-alkalmazásban, Hot Reloadot, valódi eszközöket, kiadási összeállításokat és aláírást, Windowst és Linuxot, MAUI Android-alkalmazásokat.
