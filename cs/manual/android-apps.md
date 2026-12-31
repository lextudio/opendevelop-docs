# Aplikace pro Android: sestavení a spuštění v emulátoru

Tato stránka projde malou aplikaci pro Android od šablony po emulátor Androidu, nejdřív z příkazového řádku a potom pomocí **Ladění** v OpenDevelopu. Instalaci sady Android SDK a vytváření emulátorů popisuje stránka [Android SDK a emulátory](android.md).

![Aplikace ze šablony běžící v emulátoru Androidu](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Vaše první mobilní aplikace](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Co nejdřív potřebujete {#what-you-need-first}

- **Úlohu .NET Android**: `dotnet workload install android`.
- Sadu Android SDK (viz [Android SDK a emulátory](android.md)) s platformou, na kterou šablona cílí, a emulátor (AVD).
- **JDK 17**. Nástroje pro sestavení některé jiné verze odmítají; na zde použitém počítači byly nainstalovány JDK 8, 11, 17 a 25 a použila se verze 17.

## Vytvoření a sestavení aplikace {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**Zpočátku to selhalo** s chybou `error XA5207: Could not find android.jar for API level 37.0`. Šablona cílí na nejnovější úroveň API a sestavení hledalo sadu SDK v `~/Library/Developer/Xamarin/android-sdk-macosx`, ne v `~/Library/Android/sdk`, kam ji ukládá Android Studio a SDK Manager OpenDevelopu. Vlastní sestavení IDE tuto složku najdou (viz [Která sada Android SDK se používá](android.md#which-android-sdk-is-used)); na příkazovém řádku buď nainstalujte platformu, kterou zpráva jmenuje, nebo sestavení sdělte, kde sada SDK je:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Toto sestavení trvalo asi minutu a vytvořilo `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`. `EmbedAssembliesIntoApk` umožní nainstalovat APK obyčejným `adb install`; bez něj sestavení Debug očekává rychlé nasazení z IDE.

Spusťte emulátor (**Nástroje > Správce zařízení...** nebo `emulator -avd NAME`; pro emulátor bez okna přidejte `-no-window`) a potom:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

Název aktivity obsahuje vygenerovaný hash; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` vypíše ten váš. Aplikace zobrazila „Hello, Android!“.

## Spuštění z OpenDevelopu {#run-it-from-opendevelop}

1. Zvolte **Soubor > Otevřít** a vyberte `AndroidApp.csproj`; OpenDevelop vedle něj vytvoří `AndroidApp.sln`.
2. Spusťte emulátor. Volba zařízení u projektu nabízí **Automaticky** a každé připojené zařízení nebo emulátor (zde `emulator-5554`).
3. Zvolte **Ladění > Spustit** (F5). Výstup **Ladění** asi minutu po startu uvedl „Connecting to Android debug adapter...“ a potom „Connected to Android debug adapter“ a aplikace běžela v emulátoru.

## Co bylo vyzkoušeno {#what-was-tried}

V macOS (čip Apple) s úlohou Android 37.2, emulátorem arm64 s Androidem 15 a OpenDevelopem 6.0: sestavení, instalace a spuštění z příkazového řádku a **Ladění > Spustit**, které připojilo ladicí adaptér a spustilo aplikaci. Spuštění v IDE proběhlo po výše uvedeném sestavení z příkazového řádku, takže panel **Ladění** nezobrazil žádný výstup sestavení; zda IDE sestavuje se stejným nastavením sady SDK samo, **nebylo** ověřeno. **Nezkoušeno:** zarážky v aplikaci pro Android, Hot Reload, skutečná zařízení, sestavení release a podepisování, Windows a Linux, aplikace pro Android v MAUI.
